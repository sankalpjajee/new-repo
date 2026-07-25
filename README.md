# One Attention Is Not Enough?

Literature survey for a research paper on the thesis:

> **Attention as currently formulated — a single softmax dot-product QKV operator, replicated as
> homogeneous multi-heads — is not enough. Multiple, qualitatively different attention mechanisms
> operating together are needed.**

497 verified references across 14 dimensions of the literature, collected by a 31-agent research
fleet with an adversarial citation-verification pass and an adversarial novelty audit.

## Headline finding

**The thesis as stated is not supported by the 2026 evidence, and the survey as originally conceived
would be redundant.** But there is a real, unoccupied paper next door to it.

Three things to know before doing any more work:

1. **The strong claim is not a live question.** Nobody at the frontier ships a homogeneous attention
   stack, so "one attention is not enough" is either trivially true or, in its strong form, refuted
   — by Simple-HGN (a tuned single-operator GAT matching every heterogeneous graph-attention model),
   by MM1 and MaxViT, by DEX retrofitting Differential Transformer's gains onto a plain pretrained
   model, and by a NeurIPS 2025 Oral going to a *single-operator sigmoid gate* now shipped in
   Qwen3-Next.
2. **The obvious survey is taken.** "Speed Always Wins" (arXiv 2508.09834, 449 papers) already has a
   *Mixture of Attention* category and an inter/intra-layer hybrid taxonomy. So are the efficiency,
   hybrid, head-specialization, multi-axis and neuroscience framings. All three obvious names —
   "heterogeneous attention", "hybrid architecture", "mixture of attention" — are already claimed by
   other subfields and will misfile the paper.
3. **The gap is definitional.** Nobody has said what would *count* as a second attention mechanism.
   The literature applies one word to at least six structurally different things. Propose a
   falsifiable criterion, audit four literatures that do not cite each other, and report the honest,
   mostly deflationary result. See `notes/positioning.md`.

And the strongest single fact uncovered: **in seven years, nobody has run the decisive experiment** —
a parameter-, FLOP-, data- and token-matched comparison of heterogeneous operators against one
operator with proportionally more heads. Every positive result for plurality is confounded with
added capacity, gating, or normalization changes. That experiment is runnable on 8 GPUs
(`notes/open-problems.md`, E2/E3).

## Read in this order

| File | What it is |
| --- | --- |
| [`notes/positioning.md`](notes/positioning.md) | **Start here.** Novelty verdict, what is already taken, the recommended reframe, and the product options. |
| [`survey/02-evidence.md`](survey/02-evidence.md) | The case for and against the thesis, both stated as strongly as the literature supports. |
| [`survey/01-taxonomy.md`](survey/01-taxonomy.md) | 8 axes and 15 clusters, including the A5 "rung ladder" of how different two mechanisms really are. |
| [`notes/open-problems.md`](notes/open-problems.md) | 12 research directions and 12 experiments sized for 1–8 GPUs. |
| [`bib/bibliography.md`](bib/bibliography.md) | 497 references with per-entry contribution and bearing on the thesis. |
| [`notes/method-and-caveats.md`](notes/method-and-caveats.md) | **Read before citing anything.** How this was built and which sections are unverified. |

## Citation health — do not skip

The environment blocked every scholarly host (arXiv, ACL Anthology, OpenReview, Semantic Scholar,
Crossref, DBLP) and the search budget was exhausted mid-run. Consequently:

- **8 of 14 sections** were metadata-checked against GitHub-hosted arXiv mirrors, `.bib` files and
  authors' own repositories.
- **6 of 14 sections were never externally verified at all** and are labelled `UNVERIFIED` in the
  bibliography. Treat them as leads.
- **14 load-bearing citations were hand-verified** against live search, including every 2026 arXiv
  ID. All 14 exist and were accurately characterised; two metadata corrections are recorded in
  `notes/method-and-caveats.md`.
- A mechanical audit of all 443 arXiv IDs found no fabricated or impossible identifiers.

Full resolution against arXiv/OpenAlex/Crossref from an unblocked network is required before any of
this is submitted anywhere.

## Implementation

A reference implementation of a layer whose heads run **different operators**, not just
different projections.

```bash
pip install -r requirements.txt
python3 demo.py          # side-by-side diagnostics
python3 -m pytest tests/ -q
```

```python
from plural_attention import PluralAttention, HeadGroup

# Rung 0 -- what every production LLM has: one operator, 8 projections
vanilla = PluralAttention(256, 32, [HeadGroup("softmax", 8)])

# Rung 4 -- four operators in one layer
plural = PluralAttention(256, 32, [
    HeadGroup("softmax", 2),
    HeadGroup("sigmoid", 2),            # may decline to attend; needs no sink
    HeadGroup("entmax",  2),            # learnable alpha; emits exact zeros
    HeadGroup("softmax", 2, window=16), # Rung 2: a mask, not a new operator
])
```

Measured at init on random input, the operators are demonstrably not interchangeable:

| head group | row mass | mass sd | entropy | sink | exact zeros |
| --- | --- | --- | --- | --- | --- |
| softmax | 1.000 | 0.000 | 3.854 | 0.035 | 0.0% |
| sigmoid | 0.532 | 0.301 | 3.855 | **0.008** | 0.0% |
| entmax | 1.000 | 0.000 | **2.710** | 0.034 | **49.5%** |
| softmax w=16 | 1.000 | 0.000 | 2.689 | 0.070 | 0.0% |

Softmax row mass is pinned to exactly 1.0 with zero variance and cannot emit a single true
zero; sigmoid spends variable mass and drops sink mass 4x; entmax zeroes out half the visible
context. Statistics count **visible positions only** — masked entries are zero under every
operator, so including them would report the mask instead of the mechanism.

`plural_attention/budget.py` refuses to compare arms that are not matched on parameters and
total head dimension, because the survey's central methodological finding is that nobody runs
that control (`notes/open-problems.md`, E2/E3).

**This is the instrument, not a result.** Nothing here shows plural attention *works* — that
requires the matched training run, which may well come out negative.

## The 14 survey dimensions

Theoretical limits of softmax attention · multi-head anatomy (redundancy vs. specialization) ·
MoE and routed attention · cross-operator hybrids · differential and multi-map attention ·
composite sparse and multi-axis patterns · iterated and multi-hop attention · co-attention and
multimodal · memory as a second attention system · mechanistic-interpretability evidence ·
non-attention mixers · biological and cognitive attention systems · prior surveys and taxonomies ·
2025–26 frontier sweep

## Ground rules for this repository

- No citation is presented as verified unless its provenance is stated.
- Evidence *against* the thesis is recorded alongside evidence for it, and is currently stronger.
