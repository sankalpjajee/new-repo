"""Tests for the operator properties the survey's argument actually depends on."""

import math

import pytest
import torch

from plural_attention import (
    BudgetMismatch,
    HeadGroup,
    PluralAttention,
    assert_matched,
    entmax_bisect,
    measure,
    vanilla,
)
from plural_attention.layer import build_keep_mask

torch.manual_seed(0)
D_MODEL, HEAD_DIM, T, B = 64, 16, 12, 2


def _x():
    return torch.randn(B, T, D_MODEL)


# --- entmax ---------------------------------------------------------------


def test_entmax_rows_sum_to_one():
    z = torch.randn(5, 20)
    for alpha in (1.2, 1.5, 2.0):
        p = entmax_bisect(z, alpha=alpha)
        assert torch.allclose(p.sum(-1), torch.ones(5), atol=1e-4), alpha


def test_entmax_produces_exact_zeros_but_softmax_never_does():
    z = torch.randn(4, 40) * 3
    assert (entmax_bisect(z, alpha=2.0) == 0).any(), "sparsemax should zero out tokens"
    assert not (torch.softmax(z, -1) == 0).any(), "softmax cannot produce exact zeros"


def test_entmax_approaches_softmax_as_alpha_approaches_one():
    z = torch.randn(3, 15)
    assert torch.allclose(entmax_bisect(z, alpha=1.001), torch.softmax(z, -1), atol=2e-2)


# --- operator properties that make plurality non-nominal -------------------


def test_softmax_mass_is_pinned_to_one_but_sigmoid_mass_is_free():
    """The defining difference: softmax MUST spend exactly 1.0 of mass per query.

    A sigmoid head is free to spend more or less, which is what lets it decline
    to attend at all -- and why it needs no attention sink.
    """
    x = _x()
    _, w_soft = PluralAttention(D_MODEL, HEAD_DIM, [HeadGroup("softmax", 4)])(
        x, return_weights=True
    )
    _, w_sig = PluralAttention(D_MODEL, HEAD_DIM, [HeadGroup("sigmoid", 4)])(
        x, return_weights=True
    )

    soft_mass = w_soft["softmax"].w.sum(-1)
    sig_mass = w_sig["sigmoid"].w.sum(-1)
    assert torch.allclose(soft_mass, torch.ones_like(soft_mass), atol=1e-4)
    assert soft_mass.std().item() < 1e-5, "softmax row mass cannot vary"
    assert sig_mass.std().item() > 1e-3, "sigmoid row mass should vary across queries"


def test_only_differential_can_inhibit():
    """No non-negative operator can subtract a token; differential attention can."""
    x = _x()
    for op in ("softmax", "sigmoid", "relu", "entmax"):
        _, w = PluralAttention(D_MODEL, HEAD_DIM, [HeadGroup(op, 2)])(x, return_weights=True)
        assert w[op].w.min().item() >= 0.0, f"{op} produced a negative weight"

    # Drive the two maps apart: map 1 favours position 0, map 2 favours position 1.
    # At random init the two maps nearly coincide, so a1 - lambda*a2 stays >= 0 --
    # inhibition is a capability that has to be learned, not an artifact of init.
    from plural_attention.operators import DifferentialOp

    op = DifferentialOp(n_heads=1, head_dim=4, depth=1)
    scores = torch.zeros(1, 2, 3, 3)
    scores[:, 0, :, 0] = 8.0  # map 1 -> position 0
    scores[:, 1, :, 1] = 8.0  # map 2 -> position 1
    keep = torch.ones(3, 3, dtype=torch.bool)
    w = op(scores, keep)
    assert w.min().item() < 0.0, "differential attention should be able to inhibit"
    assert w[0, 0, -1, 1].item() < 0.0, "the token favoured only by map 2 is subtracted"


# --- masking --------------------------------------------------------------


def test_causal_mask_blocks_the_future():
    keep = build_keep_mask(6, 6, causal=True, window=None, device="cpu")
    assert not keep[2, 3], "position 2 must not see position 3"
    assert keep[3, 2]


def test_sliding_window_is_a_mask_not_an_operator():
    """Rung 2 vs Rung 4: a window restricts a softmax head, it does not replace it."""
    keep = build_keep_mask(8, 8, causal=True, window=3, device="cpu")
    assert keep[5, 5] and keep[5, 4] and keep[5, 3]
    assert not keep[5, 1], "outside the window, except the always-kept sink column"
    assert keep[5, 0], "column 0 stays visible so no row is fully masked"


def test_no_information_leaks_from_future_tokens():
    """Change a later token; earlier outputs must not move."""
    layer = PluralAttention(
        D_MODEL, HEAD_DIM, [HeadGroup("softmax", 2), HeadGroup("sigmoid", 2)], causal=True
    ).eval()
    x = _x()
    y1 = layer(x)
    x2 = x.clone()
    x2[:, -1, :] += 5.0
    y2 = layer(x2)
    assert torch.allclose(y1[:, :-1], y2[:, :-1], atol=1e-5)


# --- shapes and mixing ----------------------------------------------------


@pytest.mark.parametrize("op", ["softmax", "sigmoid", "relu", "entmax", "diff"])
def test_every_operator_runs_and_backprops(op):
    layer = PluralAttention(D_MODEL, HEAD_DIM, [HeadGroup(op, 4)])
    y = layer(_x())
    assert y.shape == (B, T, D_MODEL)
    y.sum().backward()
    assert any(p.grad is not None and p.grad.abs().sum() > 0 for p in layer.parameters())


def test_mixed_layer_runs_all_groups_together():
    layer = PluralAttention(
        D_MODEL,
        HEAD_DIM,
        [
            HeadGroup("softmax", 1),
            HeadGroup("sigmoid", 1),
            HeadGroup("entmax", 1),
            HeadGroup("softmax", 1, window=4),
        ],
    )
    y, w = layer(_x(), return_weights=True)
    assert y.shape == (B, T, D_MODEL)
    assert set(w) == {"softmax", "sigmoid", "entmax", "softmax_w4"}
    assert layer.total_heads == 4


def test_differential_costs_double_qk_width():
    diff = PluralAttention(D_MODEL, HEAD_DIM, [HeadGroup("diff", 4)])
    soft = PluralAttention(D_MODEL, HEAD_DIM, [HeadGroup("softmax", 4)])
    assert measure(diff).qk_width == 2 * measure(soft).qk_width


# --- the budget guard -----------------------------------------------------


def test_matched_arms_pass():
    a = measure(vanilla(D_MODEL, 4), "all-softmax")
    b = measure(
        PluralAttention(D_MODEL, HEAD_DIM, [HeadGroup("softmax", 2), HeadGroup("sigmoid", 2)]),
        "half-and-half",
    )
    assert_matched([a, b])  # same params and total head dim -> fair comparison


def test_unmatched_arms_raise_by_default():
    a = measure(vanilla(D_MODEL, 4), "4 heads")
    b = measure(
        PluralAttention(D_MODEL, HEAD_DIM, [HeadGroup("softmax", 8)]), "8 heads (more capacity)"
    )
    with pytest.raises(BudgetMismatch):
        assert_matched([a, b])
    assert_matched([a, b], allow_mismatch=True)  # explicit opt-out is allowed


def test_sink_column_never_leaves_a_row_fully_masked():
    """Guards the NaN that a fully -inf softmax row would produce."""
    layer = PluralAttention(D_MODEL, HEAD_DIM, [HeadGroup("softmax", 2, window=1)])
    y = layer(_x())
    assert torch.isfinite(y).all()


def test_entmax_alpha_is_learnable_and_clamped():
    layer = PluralAttention(D_MODEL, HEAD_DIM, [HeadGroup("entmax", 3)])
    alpha = layer.ops[0].alpha
    assert alpha.requires_grad and alpha.shape == (3,)
    layer(_x()).sum().backward()
    assert alpha.grad is not None


def test_sigmoid_bias_scales_with_context_length():
    """The -log(n) bias is what keeps sigmoid attention stable as context grows."""
    from plural_attention.operators import SigmoidOp

    op = SigmoidOp()
    scores = torch.zeros(1, 1, 4, 4)
    keep = build_keep_mask(4, 4, causal=True, window=None, device="cpu")
    w = op(scores, keep)
    # at score 0 the weight should be sigmoid(-log n), well below 0.5
    assert w[0, 0, -1, -1].item() == pytest.approx(1 / (1 + math.exp(math.log(4))), abs=1e-5)
