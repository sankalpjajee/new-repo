"""Attention operators, separated by what makes them genuinely different.

Every operator here takes raw scores (QK^T / sqrt(d)) and turns them into the
weights applied to V. The point of the module is that these are NOT
interchangeable knobs: they differ in properties that change what a head can
represent at all.

    operator     non-negative?  rows sum to 1?  can inhibit?  needs a sink?
    softmax      yes            yes             no            yes
    sigmoid      yes            no              no            no
    relu_l       yes            no              no            no
    entmax       yes            yes             no            yes
    differential no             no (approx 0-1) YES           no

`differential` is the only one that can assign negative weight, i.e. actively
subtract a token's value from the output. On the A5 ladder in
survey/01-taxonomy.md, swapping softmax->sigmoid/entmax is Rung 4; a sliding
window is only Rung 2 (same operator, different mask).

References:
  softmax       Vaswani et al., Attention Is All You Need, 1706.03762
  sigmoid       Ramapuram et al., Sigmoid Self-Attention, 2409.04431
  relu_l        Wortsman et al., 2309.08586
  entmax        Peters, Niculae & Martins, alpha-entmax, 1905.05702
  differential  Ye et al., Differential Transformer, 2410.05258
"""

from __future__ import annotations

import math

import torch
import torch.nn as nn
import torch.nn.functional as F

NEG_INF = -1e30


def entmax_bisect(scores: torch.Tensor, alpha=1.5, n_iter: int = 30) -> torch.Tensor:
    """alpha-entmax over the last dim, by bisection on the threshold tau.

    p_i = [(alpha-1) * z_i - tau]_+ ^ (1/(alpha-1)), with tau chosen so sum(p) = 1.
    alpha -> 1 recovers softmax; alpha = 2 is sparsemax. For alpha > 1 the output
    contains exact zeros, which softmax can never produce.

    `alpha` may be a float or a tensor broadcastable against `scores` (e.g. one
    alpha per head), in which case gradients flow to it.

    Gradient note: the bisection itself runs under no_grad and the resulting
    threshold is treated as a constant in the backward pass. Gradients w.r.t.
    `scores` and `alpha` then flow through the final closed-form expression.
    That is exact for `scores` given the support, and an approximation for
    `alpha` (which also moves tau). The renormalization keeps sum(p) = 1
    regardless, so the approximation cannot violate the simplex constraint.
    """
    if not torch.is_tensor(alpha):
        if alpha <= 1.0:
            return torch.softmax(scores, dim=-1)
        alpha = torch.tensor(float(alpha), device=scores.device, dtype=scores.dtype)

    alpha = alpha.clamp_min(1.0 + 1e-3)
    am1 = alpha - 1.0
    exponent = 1.0 / am1
    d = scores.shape[-1]

    with torch.no_grad():
        x = scores * am1
        max_val = x.max(dim=-1, keepdim=True).values
        # f(tau) = sum_i [x_i - tau]_+^(1/(alpha-1)) - 1 is decreasing in tau.
        tau_lo = max_val - 1.0
        tau_hi = max_val - torch.pow(
            torch.tensor(1.0 / d, device=scores.device, dtype=scores.dtype), am1
        )
        f_lo = (torch.clamp(x - tau_lo, min=0.0) ** exponent).sum(-1, keepdim=True) - 1.0

        for _ in range(n_iter):
            tau_m = (tau_lo + tau_hi) / 2.0
            f_m = (torch.clamp(x - tau_m, min=0.0) ** exponent).sum(-1, keepdim=True) - 1.0
            same_sign = (f_m * f_lo) >= 0
            tau_lo = torch.where(same_sign, tau_m, tau_lo)
            tau_hi = torch.where(same_sign, tau_hi, tau_m)
            f_lo = torch.where(same_sign, f_m, f_lo)
        tau = ((tau_lo + tau_hi) / 2.0).detach()

    p = torch.clamp(scores * am1 - tau, min=0.0) ** exponent
    return p / p.sum(dim=-1, keepdim=True).clamp_min(1e-12)


class AttentionOp(nn.Module):
    """Base class. `n_score_maps` is how many QK maps one head of this type needs.

    Only `differential` needs 2, which is why it costs twice the Q/K projection
    width per head. budget.py accounts for that so comparisons stay honest.
    """

    n_score_maps: int = 1
    produces_negative_weights: bool = False

    def forward(self, scores: torch.Tensor, keep: torch.Tensor) -> torch.Tensor:
        """scores: [B, H, T, S] (already scaled). keep: [T, S] bool, True = visible."""
        raise NotImplementedError


class SoftmaxOp(AttentionOp):
    """The operator every production LLM uses, in every head."""

    def forward(self, scores, keep):
        return torch.softmax(scores.masked_fill(~keep, NEG_INF), dim=-1)


class SigmoidOp(AttentionOp):
    """Element-wise sigmoid with a -log(n) bias (Ramapuram et al. 2409.04431).

    No competition between positions and no forced unit mass: this head is
    allowed to attend to *nothing*, which is exactly the escape hatch that
    removes the need for an attention sink.
    """

    def __init__(self, bias_scale: float = 1.0):
        super().__init__()
        self.bias_scale = bias_scale

    def forward(self, scores, keep):
        # -log(n) with n the number of positions this query can actually see.
        # Using the per-row count rather than the full sequence length keeps the
        # bias correct under causal and windowed masks, and makes this operator
        # agnostic to the shape of `keep` (2-D [T,S] or broadcast [B,1,T,S]).
        n = keep.sum(dim=-1, keepdim=True).clamp_min(1).to(scores.dtype)
        w = torch.sigmoid(scores - self.bias_scale * torch.log(n))
        return w.masked_fill(~keep, 0.0)


class ReLUOp(AttentionOp):
    """relu(x)/L (Wortsman et al. 2309.08586). Unnormalized, no sink."""

    def forward(self, scores, keep):
        w = F.relu(scores).masked_fill(~keep, 0.0)
        return w / max(scores.shape[-1], 1)


class EntmaxOp(AttentionOp):
    """alpha-entmax with a learnable per-head alpha, clamped to [1.01, 2.0].

    Adaptively Sparse Transformers (1909.00015) learned alpha within this family
    in 2019 at small scale. That remains the entire prior art.
    """

    def __init__(
        self,
        n_heads: int,
        init_alpha: float = 1.5,
        learnable: bool = True,
        n_iter: int = 30,
    ):
        super().__init__()
        self.n_iter = n_iter
        a = torch.full((n_heads,), float(init_alpha))
        if learnable:
            self.alpha = nn.Parameter(a)
        else:
            self.register_buffer("alpha", a)

    def forward(self, scores, keep):
        # Masked positions get a very negative score, which entmax maps to exact 0.
        scores = scores.masked_fill(~keep, NEG_INF)
        alpha = self.alpha.clamp(1.01, 2.0).view(1, -1, 1, 1)
        return entmax_bisect(scores, alpha=alpha, n_iter=self.n_iter)


class DifferentialOp(AttentionOp):
    """softmax(S1) - lambda * softmax(S2)  (Ye et al. 2410.05258).

    The only operator here that can produce a negative weight. Note the
    deflationary reading from survey/02-evidence.md: both maps are the *same*
    softmax operator, so this is a change of combination rule (Rung 3), not a
    genuinely different operator. It is included precisely so that claim can be
    tested rather than asserted -- see notes/open-problems.md, experiment E5.
    """

    n_score_maps = 2
    produces_negative_weights = True

    def __init__(self, n_heads: int, head_dim: int, depth: int = 1):
        super().__init__()
        # lambda re-parameterization from the paper; lambda_init depends on depth.
        # The paper ties lambda across heads; here each head gets its own, which
        # is a strict generalization (set them equal to recover the paper).
        self.lambda_init = 0.8 - 0.6 * math.exp(-0.3 * max(depth - 1, 0))
        shape = (n_heads, head_dim)
        self.lambda_q1 = nn.Parameter(torch.zeros(shape).normal_(0, 0.1))
        self.lambda_k1 = nn.Parameter(torch.zeros(shape).normal_(0, 0.1))
        self.lambda_q2 = nn.Parameter(torch.zeros(shape).normal_(0, 0.1))
        self.lambda_k2 = nn.Parameter(torch.zeros(shape).normal_(0, 0.1))

    def forward(self, scores, keep):
        # scores arrives as [B, 2H, T, S]; even indices are map 1, odd are map 2.
        b, two_h, t, s = scores.shape
        h = two_h // 2
        scores = scores.view(b, h, 2, t, s)
        a1 = torch.softmax(scores[:, :, 0].masked_fill(~keep, NEG_INF), dim=-1)
        a2 = torch.softmax(scores[:, :, 1].masked_fill(~keep, NEG_INF), dim=-1)
        lam = (
            torch.exp((self.lambda_q1 * self.lambda_k1).sum(-1))
            - torch.exp((self.lambda_q2 * self.lambda_k2).sum(-1))
            + self.lambda_init
        )  # [n_heads]
        return a1 - lam.view(1, h, 1, 1) * a2


def build_op(name: str, n_heads: int, head_dim: int, depth: int = 1, **kw) -> AttentionOp:
    name = name.lower()
    if name == "softmax":
        return SoftmaxOp()
    if name == "sigmoid":
        return SigmoidOp(**kw)
    if name in ("relu", "relu_l"):
        return ReLUOp()
    if name == "entmax":
        return EntmaxOp(n_heads, **kw)
    if name in ("diff", "differential"):
        return DifferentialOp(n_heads, head_dim, depth=depth)
    raise ValueError(f"unknown operator {name!r}")
