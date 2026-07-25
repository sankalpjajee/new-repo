"""Budget matching -- the control the whole field skips.

Survey finding (notes/open-problems.md): in seven years nobody has published a
parameter-, FLOP- and total-head-dimension-matched comparison of heterogeneous
attention operators against one operator with proportionally more heads. Every
positive result for plurality is confounded with added capacity.

So this module makes an unmatched comparison raise by default. If you want to
run one anyway, you have to say so explicitly and it gets recorded.
"""

from __future__ import annotations

from dataclasses import dataclass

import torch.nn as nn


@dataclass
class Budget:
    label: str
    params: int
    total_heads: int
    head_dim: int
    total_head_dim: int
    qk_width: int  # total Q/K projection width; differential heads cost 2x here

    def __str__(self) -> str:
        return (
            f"{self.label:<34} params={self.params:>9,}  heads={self.total_heads:>3}  "
            f"d_head={self.head_dim:>3}  total_head_dim={self.total_head_dim:>5}  "
            f"qk_width={self.qk_width:>5}"
        )


def measure(layer, label: str = "") -> Budget:
    params = sum(p.numel() for p in layer.parameters() if p.requires_grad)
    qk_width = sum(
        g.n_heads * layer.head_dim * op.n_score_maps for g, op in zip(layer.groups, layer.ops)
    )
    return Budget(
        label=label or layer.describe(),
        params=params,
        total_heads=layer.total_heads,
        head_dim=layer.head_dim,
        total_head_dim=layer.total_head_dim,
        qk_width=qk_width,
    )


class BudgetMismatch(AssertionError):
    pass


def assert_matched(budgets: list[Budget], tol: float = 0.02, allow_mismatch: bool = False) -> None:
    """Refuse to proceed unless every arm matches on params and total head dim.

    tol is a fractional tolerance on parameter count (default 2%), because exact
    parity is often impossible when head counts must divide evenly.
    """
    if len(budgets) < 2:
        return
    ref = budgets[0]
    problems = []
    for b in budgets[1:]:
        drift = abs(b.params - ref.params) / max(ref.params, 1)
        if drift > tol:
            problems.append(
                f"  {b.label!r} params {b.params:,} vs {ref.label!r} {ref.params:,} "
                f"({drift:.1%} > {tol:.0%})"
            )
        if b.total_head_dim != ref.total_head_dim:
            problems.append(
                f"  {b.label!r} total_head_dim {b.total_head_dim} vs "
                f"{ref.label!r} {ref.total_head_dim}"
            )
    if problems:
        msg = "arms are not budget-matched, so any difference is confounded:\n" + "\n".join(problems)
        if not allow_mismatch:
            raise BudgetMismatch(
                msg + "\n\nPass allow_mismatch=True only if the mismatch is the thing "
                "you are studying, and report it."
            )
        print("WARNING (unmatched comparison, results are confounded):\n" + msg)


def report(budgets: list[Budget]) -> str:
    return "\n".join(str(b) for b in budgets)
