"""Retrofit plural attention onto an already-trained HuggingFace model.

This swaps the *normalizer* of chosen heads in chosen layers while leaving every
pretrained weight untouched -- no new parameters, no surgery on Q/K/V/O.

The correctness invariant this module is built around:

    patching every head with `softmax` must reproduce the original model exactly.

If that does not hold, the harness is broken and every "after" number is noise.
`tests/test_retrofit.py` asserts it to within float tolerance.

WHAT A ZERO-SHOT SWAP ACTUALLY MEASURES
---------------------------------------
A pretrained model's weights were fit under softmax's constraints: unit row
mass, no exact zeros, a sink column available to dump probability on. Swapping
in sigmoid or entmax at inference violates those assumptions, so degradation is
the *expected* result and does not by itself say anything about whether plural
attention is a good idea.

What the graded sweep here does tell you:
  - how much of the model's behaviour is load-bearing on softmax specifically;
  - which layers tolerate a different normalizer and which collapse;
  - whether a calibrated swap (alpha -> 1, temperature rescaling) recovers.

Recovering quality after a swap requires adaptation -- cf. DEX (arXiv 2505.16333),
which retrofits Differential Transformer's benefit onto a pretrained model with
<0.01% adaptation data. Judging plural attention on a zero-shot swap alone would
be a strawman.

Usage:
    from plural_attention.retrofit import RetrofitPlan, patch, unpatch
    plan = RetrofitPlan(op="entmax", heads="first_half", layers=[6, 7, 8],
                        kwargs={"init_alpha": 1.2})
    patch(model, plan)
    ...evaluate...
    unpatch(model)
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Sequence

import torch

from .operators import NEG_INF, build_op

_ATTN_NAME = "plural_attention"


@dataclass
class RetrofitPlan:
    """Which heads of which layers get a different operator."""

    op: str
    heads: str | Sequence[int] = "all"  # "all" | "first_half" | "second_half" | explicit indices
    layers: Sequence[int] | None = None  # None = every layer
    kwargs: dict = field(default_factory=dict)

    def head_indices(self, n_heads: int) -> list[int]:
        if self.heads == "all":
            return list(range(n_heads))
        if self.heads == "first_half":
            return list(range(n_heads // 2))
        if self.heads == "second_half":
            return list(range(n_heads // 2, n_heads))
        return list(self.heads)

    def describe(self, n_heads: int = 0) -> str:
        where = "all layers" if self.layers is None else f"layers {list(self.layers)}"
        kw = "".join(f", {k}={v}" for k, v in self.kwargs.items())
        return f"{self.op}{kw} on {self.heads} heads, {where}"


def _keep_from_additive_mask(mask, scores) -> torch.Tensor:
    """HF passes an *additive* mask (0 = visible, large negative = hidden).

    We convert to a boolean keep mask rather than adding it, because -inf * (alpha-1)
    inside entmax produces NaN. Column 0 is forced visible so no row is fully
    masked (a fully -inf softmax row is NaN).
    """
    if mask is None:
        b, h, t, s = scores.shape
        keep = torch.ones(t, s, dtype=torch.bool, device=scores.device).tril()
        keep[:, 0] = True
        return keep
    keep = mask[..., : scores.shape[-1]] > -1.0
    keep[..., 0] = True
    return keep


def plural_attention_forward(module, query, key, value, attention_mask, scaling=None, dropout=0.0, **kw):
    """Drop-in replacement registered into transformers' attention registry."""
    if scaling is None:
        scaling = query.size(-1) ** -0.5

    scores = torch.matmul(query, key.transpose(-1, -2)) * scaling
    keep = _keep_from_additive_mask(attention_mask, scores)

    spec = getattr(module, "_plural_spec", None)
    if spec is None:  # untouched layer -> plain softmax, identical to eager
        weights = torch.softmax(scores.masked_fill(~keep, NEG_INF), dim=-1)
    else:
        op, head_idx = spec["op"], spec["heads"]
        weights = torch.softmax(scores.masked_fill(~keep, NEG_INF), dim=-1)
        if head_idx:
            sub = scores[:, head_idx]
            weights = weights.clone()
            weights[:, head_idx] = op(sub, keep)

    weights = weights.type(value.dtype)
    weights = torch.nn.functional.dropout(weights, p=dropout, training=module.training)
    out = torch.matmul(weights, value).transpose(1, 2)
    return out, weights


def _attention_modules(model):
    """Yield (layer_index, attention_module) for a decoder-only HF model."""
    for name, mod in model.named_modules():
        # attention modules own both a head count and a scaling/dropout config
        if mod.__class__.__name__.endswith("Attention") and hasattr(mod, "num_heads"):
            idx = next((int(p) for p in name.split(".") if p.isdigit()), -1)
            yield idx, mod
        elif mod.__class__.__name__.endswith("Attention") and hasattr(mod, "config"):
            idx = next((int(p) for p in name.split(".") if p.isdigit()), -1)
            yield idx, mod


def n_heads_of(model) -> int:
    cfg = model.config
    for attr in ("num_attention_heads", "n_head", "num_heads"):
        if hasattr(cfg, attr):
            return getattr(cfg, attr)
    raise AttributeError("cannot determine head count from config")


def patch(model, plan: RetrofitPlan | None) -> list[int]:
    """Install plural attention. `plan=None` installs the softmax passthrough only.

    Returns the list of layer indices actually modified.
    """
    from transformers.modeling_utils import ALL_ATTENTION_FUNCTIONS

    ALL_ATTENTION_FUNCTIONS[_ATTN_NAME] = plural_attention_forward
    model.config._attn_implementation = _ATTN_NAME
    if hasattr(model.config, "_attn_implementation_internal"):
        model.config._attn_implementation_internal = _ATTN_NAME

    n_heads = n_heads_of(model)
    touched = []
    mods = list(_attention_modules(model))
    for idx, mod in mods:
        if hasattr(mod, "_plural_spec"):
            del mod._plural_spec
        if plan is None:
            continue
        if plan.layers is not None and idx not in plan.layers:
            continue
        heads = plan.head_indices(n_heads)
        if not heads:
            continue
        op = build_op(plan.op, len(heads), getattr(mod, "head_dim", 64), **plan.kwargs)
        if op.n_score_maps > 1:
            raise ValueError(
                f"{plan.op!r} needs {op.n_score_maps} score maps per head, i.e. "
                f"{op.n_score_maps}x the Q/K projection width. A pretrained checkpoint "
                "has only one set of Q/K projections, so this operator cannot be "
                "retrofitted without adding parameters -- which would break the "
                "matched-budget comparison this harness exists to protect.\n"
                "To get differential attention onto a trained model, apply the "
                "difference at the attention OUTPUT and reuse the single score map "
                "(DEX, arXiv 2505.16333), or train it in from scratch with "
                "PluralAttention(HeadGroup('diff', ...))."
            )
        op.to(next(model.parameters()).device)
        mod._plural_spec = {"op": op, "heads": heads}
        touched.append(idx)
    return touched


def unpatch(model) -> None:
    for _, mod in _attention_modules(model):
        if hasattr(mod, "_plural_spec"):
            del mod._plural_spec
    model.config._attn_implementation = "eager"
    if hasattr(model.config, "_attn_implementation_internal"):
        model.config._attn_implementation_internal = "eager"
