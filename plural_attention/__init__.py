"""Plural attention: mixing genuinely different attention operators in one layer.

    from plural_attention import PluralAttention, HeadGroup

    layer = PluralAttention(
        d_model=256, head_dim=32,
        groups=[HeadGroup("softmax", 4), HeadGroup("sigmoid", 2), HeadGroup("entmax", 2)],
    )

See survey/01-taxonomy.md for what "genuinely different" is supposed to mean,
and notes/open-problems.md for the experiments this code exists to run.
"""

from .budget import Budget, BudgetMismatch, assert_matched, measure, report
from .diagnostics import profile
from .layer import HeadGroup, PluralAttention, vanilla
from .operators import build_op, entmax_bisect

__all__ = [
    "PluralAttention",
    "HeadGroup",
    "vanilla",
    "build_op",
    "entmax_bisect",
    "measure",
    "assert_matched",
    "report",
    "profile",
    "Budget",
    "BudgetMismatch",
]
