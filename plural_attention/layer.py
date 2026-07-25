"""A single attention layer whose heads may run *different operators*.

Standard multi-head attention is the special case where every head runs
`softmax` over a full causal mask -- Rung 0 on the A5 ladder. This layer lets
you write, e.g.

    groups=[HeadGroup("softmax", 4), HeadGroup("sigmoid", 4), HeadGroup("entmax", 4)]

which is Rung 4 (different normalizer families in one layer) and, per the
survey, essentially untried at scale.

Sliding windows are expressed as a *mask* on a softmax group rather than as a
separate operator, because that is what they are -- Rung 2, not Rung 4. Keeping
that distinction in the type system is the point of the whole repository.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import torch
import torch.nn as nn

from .operators import build_op


@dataclass
class AttnTrace:
    """Attention weights plus the mask they were computed under.

    Both are needed to say anything true about an operator: masked-out entries
    are exactly zero for every operator, so any sparsity statistic that ignores
    the mask mostly measures the mask.
    """

    w: torch.Tensor  # [B, H, T, S]
    keep: torch.Tensor  # [T, S] bool


@dataclass
class HeadGroup:
    """A block of heads that share an operator and a mask."""

    op: str
    n_heads: int
    window: int | None = None  # None = full context; int = sliding window of that size
    kwargs: dict = field(default_factory=dict)

    def __post_init__(self):
        if self.n_heads <= 0:
            raise ValueError("n_heads must be positive")
        if self.window is not None and self.window <= 0:
            raise ValueError("window must be positive or None")


def build_keep_mask(t: int, s: int, causal: bool, window: int | None, device) -> torch.Tensor:
    """[T, S] bool. True where a query position may see a key position."""
    q = torch.arange(t, device=device).unsqueeze(1)
    k = torch.arange(s, device=device).unsqueeze(0)
    keep = torch.ones(t, s, dtype=torch.bool, device=device)
    if causal:
        keep &= k <= q
    if window is not None:
        keep &= (q - k) < window
    # Never let a row be entirely masked: softmax of all -inf is NaN.
    keep[:, 0] = True
    return keep


class PluralAttention(nn.Module):
    def __init__(
        self,
        d_model: int,
        head_dim: int,
        groups: list[HeadGroup],
        causal: bool = True,
        depth: int = 1,
        bias: bool = False,
    ):
        super().__init__()
        self.d_model = d_model
        self.head_dim = head_dim
        self.causal = causal
        self.groups = groups
        self.total_heads = sum(g.n_heads for g in groups)
        self.total_head_dim = self.total_heads * head_dim
        self.scale = head_dim**-0.5

        self.ops = nn.ModuleList(
            [build_op(g.op, g.n_heads, head_dim, depth=depth, **g.kwargs) for g in groups]
        )
        self.q_projs, self.k_projs, self.v_projs = nn.ModuleList(), nn.ModuleList(), nn.ModuleList()
        for g, op in zip(groups, self.ops):
            qk_width = g.n_heads * head_dim * op.n_score_maps
            self.q_projs.append(nn.Linear(d_model, qk_width, bias=bias))
            self.k_projs.append(nn.Linear(d_model, qk_width, bias=bias))
            self.v_projs.append(nn.Linear(d_model, g.n_heads * head_dim, bias=bias))

        # Per-head output normalization, as Differential Transformer uses. It
        # matters here because operators disagree about output scale: sigmoid
        # and relu rows do not sum to 1.
        self.head_norm = nn.LayerNorm(head_dim)
        self.o_proj = nn.Linear(self.total_head_dim, d_model, bias=bias)

    def forward(self, x: torch.Tensor, return_weights: bool = False):
        b, t, _ = x.shape
        outs, all_weights = [], {}

        for g, op, qp, kp, vp in zip(
            self.groups, self.ops, self.q_projs, self.k_projs, self.v_projs
        ):
            m = op.n_score_maps
            q = qp(x).view(b, t, g.n_heads * m, self.head_dim).transpose(1, 2)
            k = kp(x).view(b, t, g.n_heads * m, self.head_dim).transpose(1, 2)
            v = vp(x).view(b, t, g.n_heads, self.head_dim).transpose(1, 2)

            scores = (q @ k.transpose(-2, -1)) * self.scale
            keep = build_keep_mask(t, t, self.causal, g.window, x.device)
            w = op(scores, keep)  # [B, n_heads, T, T]

            out = w @ v  # [B, n_heads, T, head_dim]
            outs.append(self.head_norm(out))
            if return_weights:
                key = f"{g.op}{'' if g.window is None else f'_w{g.window}'}"
                all_weights[key] = AttnTrace(w.detach(), keep)

        merged = torch.cat(outs, dim=1).transpose(1, 2).reshape(b, t, self.total_head_dim)
        y = self.o_proj(merged)
        return (y, all_weights) if return_weights else y

    def describe(self) -> str:
        parts = [
            f"{g.n_heads}x{g.op}" + (f"(w={g.window})" if g.window else "") for g in self.groups
        ]
        return " + ".join(parts)


def vanilla(d_model: int, n_heads: int, **kw) -> PluralAttention:
    """The baseline every LLM ships: one operator, replicated. Rung 0."""
    return PluralAttention(d_model, d_model // n_heads, [HeadGroup("softmax", n_heads)], **kw)
