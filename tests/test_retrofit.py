"""The retrofit harness is only trustworthy if a softmax patch is a no-op.

Everything downstream -- every before/after perplexity number -- rests on the
invariant asserted here.
"""

import pytest
import torch

transformers = pytest.importorskip("transformers")
from transformers import GPT2Config, GPT2LMHeadModel  # noqa: E402

from plural_attention.retrofit import RetrofitPlan, n_heads_of, patch, unpatch  # noqa: E402

torch.manual_seed(0)


@pytest.fixture(scope="module")
def model():
    cfg = GPT2Config(
        n_layer=3, n_head=4, n_embd=64, vocab_size=256, n_positions=64,
        bos_token_id=0, eos_token_id=1, attn_pdrop=0.0, resid_pdrop=0.0, embd_pdrop=0.0,
    )
    m = GPT2LMHeadModel(cfg).eval()
    return m


@pytest.fixture(scope="module")
def ids():
    return torch.randint(0, 256, (2, 32))


def _logits(m, ids):
    with torch.no_grad():
        return m(ids).logits


def test_softmax_patch_is_a_no_op(model, ids):
    """The invariant. Patching with softmax must reproduce the model exactly."""
    model.config._attn_implementation = "eager"
    before = _logits(model, ids)

    patch(model, RetrofitPlan(op="softmax", heads="all"))
    after = _logits(model, ids)
    unpatch(model)

    assert torch.allclose(before, after, atol=1e-5), (
        f"softmax retrofit changed the model: max|delta| = "
        f"{(before - after).abs().max().item():.2e}"
    )


def test_passthrough_plan_is_a_no_op(model, ids):
    model.config._attn_implementation = "eager"
    before = _logits(model, ids)
    patch(model, None)
    after = _logits(model, ids)
    unpatch(model)
    assert torch.allclose(before, after, atol=1e-5)


def test_unpatch_restores_the_original(model, ids):
    model.config._attn_implementation = "eager"
    before = _logits(model, ids)
    patch(model, RetrofitPlan(op="entmax", heads="all", kwargs={"init_alpha": 2.0}))
    changed = _logits(model, ids)
    unpatch(model)
    restored = _logits(model, ids)

    assert not torch.allclose(before, changed, atol=1e-3), "sparsemax should change outputs"
    assert torch.allclose(before, restored, atol=1e-5), "unpatch must restore exactly"


def test_entmax_alpha_near_one_approximates_softmax(model, ids):
    """alpha -> 1 recovers softmax, so the swap should be nearly free.

    This is the calibration check: if it fails, the entmax path is wrong rather
    than the model being sensitive to the normalizer.
    """
    model.config._attn_implementation = "eager"
    before = _logits(model, ids)
    patch(model, RetrofitPlan(op="entmax", heads="all", kwargs={"init_alpha": 1.01}))
    after = _logits(model, ids)
    unpatch(model)
    assert torch.allclose(before, after, atol=0.05), (
        f"max|delta| = {(before - after).abs().max().item():.3e}"
    )


def test_patch_touches_only_requested_layers(model):
    touched = patch(model, RetrofitPlan(op="sigmoid", heads="all", layers=[1]))
    assert touched == [1]
    specs = [
        i for i, m in enumerate(model.transformer.h) if hasattr(m.attn, "_plural_spec")
    ]
    unpatch(model)
    assert specs == [1]


def test_partial_head_patch_leaves_other_heads_on_softmax(model, ids):
    """Head-level plurality: patched heads change, unpatched heads must not."""
    n = n_heads_of(model)
    patch(model, RetrofitPlan(op="sigmoid", heads="first_half"))
    with torch.no_grad():
        out = model(ids, output_attentions=True)
    w = out.attentions[0]
    unpatch(model)

    half = n // 2
    patched_mass = w[:, :half].sum(-1)
    untouched_mass = w[:, half:].sum(-1)
    assert torch.allclose(untouched_mass, torch.ones_like(untouched_mass), atol=1e-4)
    assert (patched_mass < 0.999).any(), "sigmoid heads should not carry unit mass"


def test_single_map_operators_run_end_to_end(model, ids):
    for op, kw in [
        ("softmax", {}), ("sigmoid", {}), ("relu", {}), ("entmax", {"init_alpha": 1.5}),
    ]:
        patch(model, RetrofitPlan(op=op, heads="all", kwargs=kw))
        out = _logits(model, ids)
        unpatch(model)
        assert torch.isfinite(out).all(), f"{op} produced non-finite logits"


def test_differential_cannot_be_retrofitted(model):
    """A pretrained checkpoint has one set of Q/K projections; diff needs two.

    This has to fail loudly rather than silently doing something wrong -- it is
    the reason DEX (2505.16333) applies the difference at the output instead.
    """
    with pytest.raises(ValueError, match="score maps"):
        patch(model, RetrofitPlan(op="diff", heads="all"))
    unpatch(model)
