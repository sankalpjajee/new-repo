# Experiments

Two experiments, answering two different questions. Keeping them apart matters,
because they are routinely conflated in the literature.

## 1. `retrofit_before_after.py` — can plural attention be bolted onto a trained model?

Trains a small byte-level GPT-2, then swaps the normalizer of chosen heads and
layers on the **frozen** weights and reports validation perplexity.

```bash
python3 experiments/retrofit_before_after.py --corpus tinyshakespeare.txt --steps 4000
```

**What a zero-shot swap can and cannot tell you.** A pretrained model's weights
were fit under softmax's constraints — unit row mass, no exact zeros, a sink
column to dump probability on. Swapping in sigmoid or entmax violates
assumptions baked into every matrix, so *degradation is the expected result* and
does not by itself say anything about whether plural attention is a good idea.

What it does measure: how load-bearing softmax specifically is, which layers
tolerate a swap, and whether calibration (α → 1) recovers the baseline. Getting
quality back after a swap requires adaptation — cf. DEX (arXiv 2505.16333),
which retrofits Differential Transformer's benefit onto a pretrained model with
<0.01% adaptation data.

The harness rests on one invariant, asserted in `tests/test_retrofit.py`:
**patching every head with softmax must reproduce the original model exactly.**
If that fails, every "after" number is noise.

One finding fell out of building it: **differential attention cannot be
retrofitted at all.** It needs two score maps per head, i.e. twice the Q/K
projection width, and a pretrained checkpoint has only one set. `patch()` raises
rather than silently doing something else. This is exactly why DEX applies the
difference at the attention *output* instead.

## 2. `matched_arms.py` — does operator plurality pay when trained in from scratch?

This is the experiment the survey found nobody has published (E2/E3 in
`../notes/open-problems.md`): arms identical in parameters, FLOPs, tokens, data
order, initialization stream and total head dimension, differing **only** in
which operators live inside each attention layer.

```bash
python3 experiments/matched_arms.py --corpus tinyshakespeare.txt --steps 1500 --seeds 0 1 2
```

| arm | composition | rung | what it isolates |
| --- | --- | --- | --- |
| A | 4× softmax | 0 | the baseline every LLM ships |
| B | 2× softmax + 2× sigmoid | 4 | two normalizer families |
| C | 2× softmax + 1× entmax + 1× sigmoid | 4 | three normalizer families |
| D | 4× entmax | — | is it *plurality*, or just entmax? |
| E | 2× softmax + 2× windowed softmax | 2 | **the control** |

**Arm E is what makes the experiment mean anything.** It gives heads different
receptive fields while keeping one operator. If B beats A but E beats A by the
same margin, the gain comes from heterogeneous *masks*, not heterogeneous
*operators*, and the plural-attention thesis gets no support from it.

Arm D is the second control: if D alone matches B, then mixing bought nothing
and the story is simply "entmax is good here".

`assert_matched()` refuses to run unless the arms are comparable.

## Honest limits of what is run here

- **Scale.** ~0.4–0.9M parameters on 1MB of Shakespeare, on CPU. Conclusions at
  this scale do not transfer to 1B+; operator choice is known to matter *less*
  at scale in at least one documented case (Wortsman et al. on ReLU attention).
- **Domain.** Byte-level Shakespeare rewards local character statistics. It is
  close to the worst case for showing off long-range mechanism differences, so a
  null result here is weak evidence against plurality, while a positive result
  would be interesting but would still need scale to be believed.
- **Weights.** No pretrained checkpoint was reachable from this environment
  (HuggingFace, `storage.googleapis.com` and Azure blob are all blocked), so the
  "existing LLM" in experiment 1 is a real GPT-2 *architecture* trained here
  rather than a downloaded checkpoint. The retrofit code is written against the
  stock `transformers` attention interface and runs unchanged on a downloaded
  GPT-2/Llama/Qwen the moment a network allows it.
- **Seeds.** Single-seed differences at this scale are mostly noise. Use
  `--seeds 0 1 2` and treat anything inside the seed spread as nothing.
