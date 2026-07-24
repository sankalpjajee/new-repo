# Positioning: what to actually write

**Verdict from the adversarial novelty audit: `novel_only_with_reframing`.**

Do not write the manifesto. Write the criterion paper.

## Why the manifesto fails

"Attention as currently formulated is not enough; we need plural attention" is not a live question
in 2026. **Nobody at the frontier ships a homogeneous attention stack.** The claim is therefore
either trivially true, or — in its strong form — refuted by Simple-HGN, MM1, MaxViT, DEX, and a
NeurIPS 2025 Oral going to a *single-operator gate*. A survey organized around it gets reviewed as
advocacy rather than assessment.

It is also crowded. The paper that most endangers a naive version is **"Speed Always Wins: A Survey
on Efficient Architectures for LLMs" (arXiv 2508.09834, 449 papers)** — it already has a first-class
category called *Mixture of Attention*, already splits hybrids into inter-layer vs. intra-layer, and
already has the exact model roster you would use. Any 2026 plural-attention survey that does not
differentiate itself from this **in the abstract** will be desk-rejected as redundant.

### Framings that are already taken

| Framing | Owned by |
| --- | --- |
| Efficiency taxonomy of attention variants | Tay 2009.06732, Fournier, Lin, Treviso, Sun 2507.19595, Sun 2508.09834 — **saturated** |
| Transformer + SSM hybrids, inter vs. intra-layer | Speed Always Wins; Bae et al. 2510.04800; Wang/Zhu 2507.06457; Waleffe 2406.07887 — taken four times over |
| Mixture of attention / routed experts | Already a section header in 2508.09834 |
| Heads spontaneously specialize | Voita, Michel, Olsson, Wu 2404.15574, Zheng et al. survey 2409.03752 — the most occupied framing in the space |
| Attention combined along multiple axes | Guo et al. 2111.07624 and two decades of vision work |
| "Biology says attention is plural" | Lindsay (2020) wrote exactly this, better |
| "Attention Is Not All You Need" as a title | Used repeatedly; now reads as cliché |

### Naming collisions — all three obvious names are taken

- **"heterogeneous attention"** → owned by heterogeneous-*graph* learning (HAN/MAGNN/HGT)
- **"hybrid architecture"** → owned by Transformer+SSM
- **"mixture of attention"** → already a survey section header

Each will misfile the paper.

## The reframe: write the criterion paper

The genuine, unoccupied contribution is **definitional and deflationary: nobody has said what would
count as a second attention mechanism.**

The literature applies one word to at least six structurally different things — different weights
(multi-head), different masks on one shared module (BLIP-2's Q-Former runs three regimes by masking
alone), different sparsity patterns over one primitive (NSA, MInference, MoBA), type-conditioned
parameters (HGT, Mixture-of-Transformers), different query provenance (Perceiver IO's
encode/process/decode), and different algebraic parameterizations of one family (attention vs. SSM
under SSD). **No falsifiable test distinguishes them.**

So:

1. **Propose an operational criterion.** For example: *two mechanisms are qualitatively distinct
   only if neither is simulable by the other with O(1) overhead in heads and parameters at fixed
   depth and precision.* Pre-register it against the evidence rather than fitting it to the
   conclusion you want — choosing the criterion effectively chooses the paper's answer.
2. **Apply it as an audit across four literatures that do not cite each other**: LLM linear/SSM
   hybrids, composite sparse attention, heterogeneous graph attention, and cross-modal co-attention.
3. **Let the punchline be honest and mostly negative.** Under any reasonable criterion most claimed
   plurality collapses to masking or parameter routing — and each of those four fields contains its
   own null result (Simple-HGN; MM1's connector-irrelevance; MaxViT's rejection of parallel
   branches; DEX's retrofit of Differential Transformer). A deflationary cross-domain audit nobody
   has run is more publishable, and far more durable, than another advocacy taxonomy.

Map every mechanism onto the **A5 rung ladder** in `survey/01-taxonomy.md`. The observation that
almost the entire literature sits at Rungs 0–3 while the thesis needs Rungs 5–6 is, on its own,
a paper-worthy result.

## Position against the unification program, not against vanilla transformers

The live 2026 question is not "is one softmax enough". It is **"is the apparent zoo one family or
several?"** The adversary worth engaging is SSD (2405.21060), Miras (2504.13173), test-time
regression (2501.12352), and Brauwers & Frasincar's general attention model — a coherent program
that dissolves plurality into parameterization. Engaging it makes the paper a contribution to an
open debate rather than a restatement of consensus.

## Non-negotiables

- **State a falsification condition in the abstract** — what result would show the plurality is not
  load-bearing. The reviewers who matter will otherwise supply one.
- **Pick a new name.** Not "heterogeneous", not "hybrid", not "mixture of attention".
- **Answer Simple-HGN in the first two pages.**
- **Verify the bibliography before writing a word** — see `notes/method-and-caveats.md`. Six of the
  fourteen sections were never externally checked.

## If you want a product instead of a paper

The strongest product options fall out of the same gap — see `notes/open-problems.md`. Ranked by
how much the survey evidence supports them:

1. **Matched-budget attention research harness** — an operator plug-in framework that *refuses to
   run an unmatched comparison*. Every dimension of this survey independently complained that this
   control does not exist.
2. **Heterogeneous-KV serving abstraction** for vLLM/SGLang-class engines. DuoAttention, HydraHead
   and MLA/GQA impose directly conflicting per-head cache policies and no serving stack expresses
   them. This is the missing runtime that currently makes head-level heterogeneity a paper-only
   result.
3. **Operator-assignment compiler for pretrained open-weights models** — profile head function,
   assign per-head operators, short distillation pass. Frontier labs do this for their own models;
   the product is doing it for everyone else's.
4. **Serving-time sparse-attention policy autotuner**, built directly on The Sparse Frontier's
   finding that no sparse method dominates and the best choice is task- and phase-dependent.

Option 1 is also the instrument you need to run the experiments in `notes/open-problems.md`, which
makes it the highest-leverage first build if you want to keep both the paper and the product open.
