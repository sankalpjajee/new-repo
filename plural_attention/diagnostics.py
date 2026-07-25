"""Measurements that show whether two operators are actually doing different things.

These are the quantities the survey found scattered across papers as one-off
analyses: attention entropy (Zhai et al., entropy collapse), sink mass (Sun et
al., Barbero et al., Ran-Milo 2603.11487), exact sparsity (entmax), negative
mass (Differential Transformer, Cog Attention), and effective rank (rank
collapse, Dong et al. 2103.03404).

Every statistic here is computed over *visible* positions only. Masked entries
are exactly zero under every operator, so including them would mean reporting
the mask instead of the mechanism -- which would make softmax look 49% "sparse"
under a causal mask despite being unable to emit a single true zero.

If a "plural" design shows identical diagnostics across its head groups, the
plurality is nominal and you should say so.
"""

from __future__ import annotations

import torch

from .layer import AttnTrace


def _visible(trace: AttnTrace) -> torch.Tensor:
    """Weights at visible positions only, flattened to a 1-D tensor.

    Query row 0 is dropped: under a causal mask it can attend only to itself, so
    it is trivially one-hot and would skew every statistic.
    """
    w, keep = trace.w[:, :, 1:, :], trace.keep[1:, :]
    return w[:, :, keep]


def _visible_rows(trace: AttnTrace):
    """Yield per-row weight vectors over visible positions (ragged, so a list)."""
    w, keep = trace.w[:, :, 1:, :], trace.keep[1:, :]
    return [w[:, :, i, keep[i]] for i in range(w.shape[2])]


def row_mass(trace: AttnTrace) -> float:
    """Mean total weight per query. Softmax/entmax = 1.0; sigmoid/relu are free."""
    return torch.stack([r.sum(-1).mean() for r in _visible_rows(trace)]).mean().item()


def row_mass_std(trace: AttnTrace) -> float:
    """Spread of per-query total mass. Exactly 0 for softmax, by construction."""
    return torch.cat([r.sum(-1).flatten() for r in _visible_rows(trace)]).std().item()


def entropy(trace: AttnTrace) -> float:
    """Mean Shannon entropy (nats) over visible positions, after renormalizing.

    Renormalization makes unnormalized operators comparable in *shape*: this
    measures how spread out the attention is, independent of total mass.
    """
    vals = []
    for r in _visible_rows(trace):
        r = r.clamp_min(0)
        p = r / r.sum(-1, keepdim=True).clamp_min(1e-12)
        vals.append((-(p * p.clamp_min(1e-12).log()).sum(-1)).mean())
    return torch.stack(vals).mean().item()


def sink_mass(trace: AttnTrace) -> float:
    """Mean absolute weight on position 0 -- the attention sink."""
    return trace.w[:, :, 1:, 0].abs().mean().item()


def exact_zero_fraction(trace: AttnTrace) -> float:
    """Fraction of VISIBLE weights that are exactly zero.

    Softmax can never produce one; entmax with alpha > 1 can.
    """
    v = _visible(trace)
    return (v == 0).float().mean().item()


def negative_fraction(trace: AttnTrace) -> float:
    """Fraction of visible weights below zero -- tokens being actively inhibited."""
    return (_visible(trace) < 0).float().mean().item()


def effective_rank(trace: AttnTrace, eps: float = 1e-9) -> float:
    """Entropy-based effective rank of the attention matrix (Roy & Vetterli).

    A proxy for token uniformity / rank collapse: a matrix whose rows all agree
    has effective rank near 1.
    """
    sv = torch.linalg.svdvals(trace.w[0, 0].float())
    p = sv / sv.sum().clamp_min(eps)
    p = p[p > eps]
    return torch.exp(-(p * p.log()).sum()).item()


def profile(traces: dict[str, AttnTrace]) -> str:
    hdr = (
        f"{'head group':<18}{'row mass':>10}{'mass sd':>9}{'entropy':>9}"
        f"{'sink':>8}{'zeros':>8}{'neg':>7}{'eff.rank':>10}"
    )
    lines = [hdr, "-" * len(hdr)]
    for name, t in traces.items():
        lines.append(
            f"{name:<18}{row_mass(t):>10.3f}{row_mass_std(t):>9.3f}{entropy(t):>9.3f}"
            f"{sink_mass(t):>8.3f}{exact_zero_fraction(t):>8.1%}"
            f"{negative_fraction(t):>7.1%}{effective_rank(t):>10.2f}"
        )
    return "\n".join(lines)
