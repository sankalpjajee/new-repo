"""E2/E3: train matched arms from scratch and find out if operator plurality pays.

This is the experiment the survey found nobody has published: arms identical in
parameters, FLOPs, tokens, data order and total head dimension, differing ONLY
in the composition of operators inside each attention layer.

    python3 experiments/matched_arms.py --corpus data.txt --steps 1500

Arms:
  A  all-softmax                     Rung 0 baseline -- what every LLM ships
  B  half softmax + half sigmoid     Rung 4 -- two normalizer families
  C  softmax + entmax + sigmoid      Rung 4 -- three normalizer families
  D  all-entmax                      single non-softmax operator (is plurality
                                     doing the work, or just entmax?)
  E  half softmax + half windowed    Rung 2 CONTROL -- plural masks, ONE operator

Arm E is the control that makes the experiment mean something. If B beats A but
E also beats A by the same margin, then the gain comes from heads having
different receptive fields, not from having different operators -- and the
plural-attention thesis gets no support from it.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import time

import torch
import torch.nn as nn
import torch.nn.functional as F

from plural_attention import HeadGroup, PluralAttention, assert_matched, measure, report

SEQ = 128


class Block(nn.Module):
    def __init__(self, d_model, head_dim, groups, depth):
        super().__init__()
        self.ln1 = nn.LayerNorm(d_model)
        self.attn = PluralAttention(d_model, head_dim, groups, causal=True, depth=depth)
        self.ln2 = nn.LayerNorm(d_model)
        self.mlp = nn.Sequential(
            nn.Linear(d_model, 4 * d_model), nn.GELU(), nn.Linear(4 * d_model, d_model)
        )

    def forward(self, x):
        x = x + self.attn(self.ln1(x))
        return x + self.mlp(self.ln2(x))


class TinyLM(nn.Module):
    def __init__(self, vocab, d_model, head_dim, groups_fn, n_layer):
        super().__init__()
        self.tok = nn.Embedding(vocab, d_model)
        self.pos = nn.Embedding(SEQ, d_model)
        self.blocks = nn.ModuleList(
            [Block(d_model, head_dim, groups_fn(), d + 1) for d in range(n_layer)]
        )
        self.ln_f = nn.LayerNorm(d_model)
        self.head = nn.Linear(d_model, vocab, bias=False)
        self.head.weight = self.tok.weight  # tied
        # GPT-2 style init. Without this the default N(0,1) embedding, tied to the
        # output head, produces enormous logits and the run diverges immediately.
        self.apply(self._init)
        for n, p in self.named_parameters():
            if n.endswith("o_proj.weight") or n.endswith("mlp.2.weight"):
                nn.init.normal_(p, mean=0.0, std=0.02 / math.sqrt(2 * n_layer))

    @staticmethod
    def _init(m):
        if isinstance(m, nn.Linear):
            nn.init.normal_(m.weight, mean=0.0, std=0.02)
            if m.bias is not None:
                nn.init.zeros_(m.bias)
        elif isinstance(m, nn.Embedding):
            nn.init.normal_(m.weight, mean=0.0, std=0.02)

    def forward(self, idx):
        t = idx.shape[1]
        x = self.tok(idx) + self.pos(torch.arange(t, device=idx.device))
        for b in self.blocks:
            x = b(x)
        return self.head(self.ln_f(x))


ARMS = {
    "A all-softmax (Rung 0)": lambda: [HeadGroup("softmax", 4)],
    "B softmax+sigmoid (Rung 4)": lambda: [HeadGroup("softmax", 2), HeadGroup("sigmoid", 2)],
    "C softmax+entmax+sigmoid (Rung 4)": lambda: [
        HeadGroup("softmax", 2),
        HeadGroup("entmax", 1, kwargs={"n_iter": 12}),
        HeadGroup("sigmoid", 1),
    ],
    "D all-entmax (one non-softmax op)": lambda: [
        HeadGroup("entmax", 4, kwargs={"n_iter": 12})
    ],
    "E softmax+windowed (Rung 2 CONTROL)": lambda: [
        HeadGroup("softmax", 2),
        HeadGroup("softmax", 2, window=32),
    ],
}


def load_corpus(path):
    with open(path, "rb") as f:
        data = torch.tensor(list(f.read()), dtype=torch.long)
    n = int(0.9 * len(data))
    return data[:n], data[n:]


def batches(data, bs, seq, g, n=None):
    i = 0
    while n is None or i < n:
        ix = torch.randint(len(data) - seq - 1, (bs,), generator=g)
        yield (
            torch.stack([data[j : j + seq] for j in ix]),
            torch.stack([data[j + 1 : j + 1 + seq] for j in ix]),
        )
        i += 1


@torch.no_grad()
def evaluate(model, val, n_batches=30, bs=16):
    model.eval()
    g = torch.Generator().manual_seed(1234)  # identical batches for every arm
    tot = 0.0
    for k, (x, y) in enumerate(batches(val, bs, SEQ, g, n_batches), 1):
        logits = model(x)
        tot += F.cross_entropy(logits.view(-1, logits.size(-1)), y.reshape(-1)).item()
    return tot / k


def run_arm(name, groups_fn, tr, val, steps, bs, lr, d_model, head_dim, n_layer, seed):
    torch.manual_seed(seed)  # identical init stream for every arm
    model = TinyLM(256, d_model, head_dim, groups_fn, n_layer)
    n_params = sum(p.numel() for p in model.parameters())
    opt = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=0.1)
    sched = torch.optim.lr_scheduler.OneCycleLR(opt, max_lr=lr, total_steps=steps, pct_start=0.1)
    g = torch.Generator().manual_seed(0)  # identical data order for every arm

    t0 = time.time()
    model.train()
    for step, (x, y) in enumerate(batches(tr, bs, SEQ, g, steps), 1):
        logits = model(x)
        loss = F.cross_entropy(logits.view(-1, logits.size(-1)), y.reshape(-1))
        opt.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        opt.step()
        sched.step()
        if step % 250 == 0:
            print(f"    step {step:>5}/{steps}  loss {loss.item():.4f}  "
                  f"{time.time() - t0:.0f}s", flush=True)
        model.train()

    val_loss = evaluate(model, val)
    return {
        "arm": name,
        "params": n_params,
        "val_loss": val_loss,
        "val_ppl": math.exp(val_loss),
        "seconds": time.time() - t0,
        "config": model.blocks[0].attn.describe(),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus", required=True)
    ap.add_argument("--steps", type=int, default=1500)
    ap.add_argument("--batch-size", type=int, default=24)
    ap.add_argument("--lr", type=float, default=3e-4)
    ap.add_argument("--d-model", type=int, default=128)
    ap.add_argument("--head-dim", type=int, default=32)
    ap.add_argument("--n-layer", type=int, default=3)
    ap.add_argument("--seeds", type=int, nargs="+", default=[0])
    ap.add_argument("--arms", nargs="+", default=list(ARMS))
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "matched_arms.json"))
    args = ap.parse_args()

    torch.set_num_threads(os.cpu_count() or 4)
    tr, val = load_corpus(args.corpus)
    print(f"corpus: {len(tr):,} train / {len(val):,} val bytes\n")

    # Refuse to run unless the arms are actually comparable.
    budgets = [
        measure(PluralAttention(args.d_model, args.head_dim, ARMS[a]()), a) for a in args.arms
    ]
    print(report(budgets))
    assert_matched(budgets)
    print("\n-> arms are budget-matched on parameters and total head dimension.\n")

    results = []
    for seed in args.seeds:
        for name in args.arms:
            print(f"[seed {seed}] {name}")
            r = run_arm(name, ARMS[name], tr, val, args.steps, args.batch_size, args.lr,
                        args.d_model, args.head_dim, args.n_layer, seed)
            r["seed"] = seed
            results.append(r)
            print(f"    -> val loss {r['val_loss']:.4f}  ppl {r['val_ppl']:.2f}  "
                  f"({r['seconds']:.0f}s)\n", flush=True)

    print("\n" + "=" * 78)
    print(f"{'arm':<38}{'params':>10}{'val loss':>11}{'val ppl':>10}")
    print("-" * 78)
    base = None
    for name in args.arms:
        rs = [r for r in results if r["arm"] == name]
        loss = sum(r["val_loss"] for r in rs) / len(rs)
        ppl = math.exp(loss)
        if base is None:
            base = ppl
        spread = ""
        if len(rs) > 1:
            lo, hi = min(r["val_ppl"] for r in rs), max(r["val_ppl"] for r in rs)
            spread = f"  [{lo:.2f}-{hi:.2f}]"
        delta = "  (baseline)" if ppl == base else f"  ({ppl - base:+7.3f})"
        print(f"{name:<38}{rs[0]['params']:>10,}  {loss:>9.4f}  {ppl:>8.3f}{delta}{spread}")

    with open(args.out, "w") as f:
        json.dump({"args": vars(args), "results": results}, f, indent=2)
    print(f"\nwrote {args.out}")


if __name__ == "__main__":
    main()
