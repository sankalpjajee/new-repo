"""Show that "multi-head attention" and "multiple attention" are not the same thing.

Run:  python3 demo.py
"""

import torch

from plural_attention import HeadGroup, PluralAttention, assert_matched, measure, profile, report
from plural_attention.layer import AttnTrace
from plural_attention.budget import BudgetMismatch

torch.manual_seed(0)

D_MODEL, HEAD_DIM, N_HEADS = 256, 32, 8
B, T = 4, 128
x = torch.randn(B, T, D_MODEL)


def banner(s):
    print(f"\n{'=' * 78}\n{s}\n{'=' * 78}")


# ---------------------------------------------------------------- Rung 0
banner("RUNG 0 -- what every production LLM actually has")
vanilla_layer = PluralAttention(D_MODEL, HEAD_DIM, [HeadGroup("softmax", N_HEADS)])
_, w = vanilla_layer(x, return_weights=True)
print(f"config: {vanilla_layer.describe()}   ({vanilla_layer.total_heads} heads)")
print("\n8 heads, 8 different projections -- but ONE operator. Per-head diagnostics:\n")
per_head = {f"head {i}": AttnTrace(w["softmax"].w[:, i : i + 1], w["softmax"].keep) for i in range(4)}
print(profile(per_head))
print(
    "\nRow mass is pinned to 1.000 for every head, zeros are impossible, nothing is\n"
    "ever inhibited. Whatever these heads specialize into, they specialize *within*\n"
    "those constraints -- because they all share the softmax."
)

# ---------------------------------------------------------------- Rung 4
banner("RUNG 4 -- four different operators in ONE layer")
plural_layer = PluralAttention(
    D_MODEL,
    HEAD_DIM,
    [
        HeadGroup("softmax", 2),
        HeadGroup("sigmoid", 2),
        HeadGroup("entmax", 2),  # learnable alpha per head
        HeadGroup("softmax", 2, window=16),  # Rung 2: a mask, not a new operator
    ],
)
_, w = plural_layer(x, return_weights=True)
print(f"config: {plural_layer.describe()}   ({plural_layer.total_heads} heads)\n")
print(profile(w))
print(
    "\nNow the columns disagree. sigmoid spends variable mass (it may decline to\n"
    "attend); entmax produces exact zeros -- true sparsity softmax cannot express;\n"
    "the windowed head is far sharper but is still softmax underneath, which is\n"
    "exactly why the taxonomy calls it Rung 2 rather than a different mechanism."
)

# ------------------------------------------------------- inhibition (Rung 3)
banner("The one operator here that can SUBTRACT a token")
diff_layer = PluralAttention(D_MODEL, HEAD_DIM, [HeadGroup("diff", 4)])
_, wd = diff_layer(x, return_weights=True)
print(profile(wd))
print(
    f"\nnegative weights at init: {(wd['diff'].w < 0).float().mean():.1%} -- near zero, because\n"
    "the two softmax maps start out nearly identical. Inhibition is a capability\n"
    "the model must LEARN, not something the architecture hands it for free.\n"
    "Note also that both maps are softmax: this changes the combination rule,\n"
    "not the operator set (see survey/02-evidence.md on why that matters)."
)

# ---------------------------------------------------------------- the control
banner("The control the field skips: is the comparison even fair?")
budgets = [
    measure(PluralAttention(D_MODEL, HEAD_DIM, [HeadGroup("softmax", 8)]), "all-softmax (Rung 0)"),
    measure(plural_layer, "4 operators mixed (Rung 4)"),
    measure(
        PluralAttention(
            D_MODEL, HEAD_DIM, [HeadGroup("softmax", 4), HeadGroup("sigmoid", 4)]
        ),
        "softmax+sigmoid",
    ),
]
print(report(budgets))
assert_matched(budgets)
print("\n-> matched on parameters and total head dimension: a difference would mean something.")

unfair = measure(
    PluralAttention(D_MODEL, HEAD_DIM // 2, [HeadGroup("softmax", 16)]), "16 heads @ d_head 16"
)
try:
    assert_matched([budgets[0], unfair])
except BudgetMismatch as e:
    print(f"\n-> refused an unmatched arm:\n{e}".split("\n\nPass")[0])

banner("Next")
print(
    "This layer is the instrument, not the result. The experiment it exists to run\n"
    "is E2/E3 in notes/open-problems.md: train matched arms and find out whether\n"
    "mixing normalizer families beats one operator with the same budget.\n"
    "Nobody has published that comparison. It may well come out negative."
)
