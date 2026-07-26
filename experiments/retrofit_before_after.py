"""Before/after: swap the normalizer of a trained GPT-2 and measure the damage.

Trains a small byte-level GPT-2 on tinyshakespeare, then retrofits different
attention operators onto the frozen weights and reports validation perplexity.

    python3 experiments/retrofit_before_after.py --steps 2000

The point is NOT to show plural attention wins. A zero-shot normalizer swap on
softmax-trained weights should hurt, and the interesting output is the shape of
the damage: which operators degrade gracefully, which collapse, which layers are
sensitive, and whether calibration (alpha -> 1) recovers the baseline.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import time

import torch
import torch.nn.functional as F
from transformers import GPT2Config, GPT2LMHeadModel

from plural_attention.retrofit import RetrofitPlan, patch, unpatch

HERE = os.path.dirname(os.path.abspath(__file__))
CKPT = os.path.join(HERE, "gpt2_tinyshakespeare.pt")
SEQ = 128


def load_corpus(path: str):
    with open(path, "rb") as f:
        data = torch.tensor(list(f.read()), dtype=torch.long)
    n = int(0.9 * len(data))
    return data[:n], data[n:]


def batches(data, batch_size, seq, generator, n_batches=None):
    """Deterministic batch stream: the same generator seed gives the same batches."""
    i = 0
    while n_batches is None or i < n_batches:
        ix = torch.randint(len(data) - seq - 1, (batch_size,), generator=generator)
        x = torch.stack([data[j : j + seq] for j in ix])
        y = torch.stack([data[j + 1 : j + 1 + seq] for j in ix])
        yield x, y
        i += 1


@torch.no_grad()
def evaluate(model, val, n_batches=40, batch_size=16):
    """Fixed seed => every arm is scored on byte-for-byte identical batches."""
    model.eval()
    g = torch.Generator().manual_seed(1234)
    total, count = 0.0, 0
    for x, y in batches(val, batch_size, SEQ, g, n_batches):
        logits = model(x).logits
        loss = F.cross_entropy(logits.view(-1, logits.size(-1)), y.reshape(-1))
        total += loss.item()
        count += 1
    return total / count


def build(n_layer=4, n_head=4, n_embd=128):
    cfg = GPT2Config(
        vocab_size=256, n_positions=SEQ, n_embd=n_embd, n_layer=n_layer, n_head=n_head,
        bos_token_id=0, eos_token_id=1,
        attn_pdrop=0.0, resid_pdrop=0.0, embd_pdrop=0.0,
    )
    m = GPT2LMHeadModel(cfg)
    m.config._attn_implementation = "eager"
    return m


def train(model, tr, val, steps, batch_size=32, lr=3e-4, log_every=200):
    opt = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=0.1)
    sched = torch.optim.lr_scheduler.OneCycleLR(opt, max_lr=lr, total_steps=steps, pct_start=0.1)
    g = torch.Generator().manual_seed(0)
    model.train()
    t0 = time.time()
    for step, (x, y) in enumerate(batches(tr, batch_size, SEQ, g, steps), 1):
        logits = model(x).logits
        loss = F.cross_entropy(logits.view(-1, logits.size(-1)), y.reshape(-1))
        opt.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        opt.step()
        sched.step()
        if step % log_every == 0 or step == steps:
            el = time.time() - t0
            print(
                f"  step {step:>5}/{steps}  train loss {loss.item():.4f}  "
                f"{el:.0f}s  ({el / step * 1000:.0f} ms/step)",
                flush=True,
            )
        model.train()
    return model


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus", required=True)
    ap.add_argument("--steps", type=int, default=2000)
    ap.add_argument("--retrain", action="store_true")
    ap.add_argument("--out", default=os.path.join(HERE, "results.json"))
    args = ap.parse_args()

    torch.manual_seed(0)
    torch.set_num_threads(os.cpu_count() or 4)
    tr, val = load_corpus(args.corpus)
    print(f"corpus: {len(tr):,} train bytes / {len(val):,} val bytes")

    model = build()
    n_params = sum(p.numel() for p in model.parameters())
    if os.path.exists(CKPT) and not args.retrain:
        model.load_state_dict(torch.load(CKPT))
        print(f"loaded checkpoint ({n_params:,} params)")
    else:
        print(f"training {n_params:,} params for {args.steps} steps ...")
        train(model, tr, val, args.steps)
        torch.save(model.state_dict(), CKPT)

    baseline = evaluate(model, val)
    print(f"\nBEFORE (softmax, as trained):  loss {baseline:.4f}   ppl {math.exp(baseline):.2f}\n")

    n_layer = model.config.n_layer
    plans: list[tuple[str, RetrofitPlan | None]] = [
        ("softmax (identity check)", RetrofitPlan("softmax", "all")),
        ("entmax a=1.01 (~softmax)", RetrofitPlan("entmax", "all", kwargs={"init_alpha": 1.01})),
        ("entmax a=1.10", RetrofitPlan("entmax", "all", kwargs={"init_alpha": 1.10})),
        ("entmax a=1.25", RetrofitPlan("entmax", "all", kwargs={"init_alpha": 1.25})),
        ("entmax a=1.50", RetrofitPlan("entmax", "all", kwargs={"init_alpha": 1.50})),
        ("entmax a=2.00 (sparsemax)", RetrofitPlan("entmax", "all", kwargs={"init_alpha": 2.0})),
        ("entmax a=1.50, half heads", RetrofitPlan("entmax", "first_half", kwargs={"init_alpha": 1.5})),
        ("sigmoid, all heads", RetrofitPlan("sigmoid", "all")),
        ("sigmoid, half heads", RetrofitPlan("sigmoid", "first_half")),
        ("relu/L, all heads", RetrofitPlan("relu", "all")),
    ]
    for L in range(n_layer):
        plans.append((f"entmax a=1.5, layer {L} only", RetrofitPlan("entmax", "all", layers=[L], kwargs={"init_alpha": 1.5})))
    for L in range(n_layer):
        plans.append((f"sigmoid, layer {L} only", RetrofitPlan("sigmoid", "all", layers=[L])))

    rows = []
    for label, plan in plans:
        patch(model, plan)
        loss = evaluate(model, val)
        unpatch(model)
        ppl = math.exp(min(loss, 20))
        rows.append({"variant": label, "loss": loss, "ppl": ppl,
                     "delta_ppl": ppl - math.exp(baseline)})
        print(f"  {label:<34} loss {loss:>7.4f}   ppl {ppl:>10.2f}   "
              f"delta {ppl - math.exp(baseline):>+10.2f}", flush=True)

    out = {"baseline_loss": baseline, "baseline_ppl": math.exp(baseline),
           "n_params": n_params, "steps": args.steps, "results": rows}
    with open(args.out, "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nwrote {args.out}")


if __name__ == "__main__":
    main()
