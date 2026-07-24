# How this survey was produced, and what you may not trust yet

Read this before citing anything in `bib/bibliography.md`.

## Method

A fleet of 31 agents ran in three phases:

1. **Survey (14 agents).** One per dimension of the literature, each asked to return 15–25 papers
   with metadata, a contribution summary, and an explicit statement of how the paper bears on the
   thesis — including papers that *undercut* it.
2. **Verify (14 agents).** One adversarial citation-checker per dimension, tasked with re-finding
   every paper and correcting or deleting it.
3. **Synthesize (3 agents).** A taxonomy builder, a gap/opportunity analyst, and an adversarial
   novelty auditor instructed to argue that the paper has already been written.

Result: **497 references retained, 16 dropped as unverifiable.**

## The verification problem — important

The verification phase was substantially degraded by two environment failures:

- The session's **WebSearch budget (200 calls) was exhausted by the survey phase**, so most
  verifiers began with zero searches available.
- **Every scholarly host is blocked by this environment's egress policy** (HTTP 403 at CONNECT):
  `arxiv.org`, `export.arxiv.org`, `aclanthology.org`, `openreview.net`, `proceedings.mlr.press`,
  `papers.nips.cc`, `semanticscholar.org`, `crossref.org`, `openalex.org`, `dblp.org`,
  `transformer-circuits.pub`. No agent could read a single arXiv abstract page.

Verifiers split into two groups, and `bib/bibliography.md` labels every section accordingly:

| Provenance | Dimensions | Meaning |
| --- | --- | --- |
| `MIRROR` | 2, 4, 6, 8, 10, 11, 13, 14 | Metadata cross-checked via GitHub — arXiv RSS/daily-listing mirrors, `.bib` files, curated bibliographies, and authors' own repos, generally requiring two independent corroborating sources per entry. |
| `UNVERIFIED` | 1, 3, 5, 7, 9, 12 | **No external check of any kind.** Recalled from model knowledge. Treat as leads, not citations. |

## What was checked by hand

I independently verified 14 load-bearing citations against live web search from the main session
(where search still worked), prioritising the argument-critical ones and every 2026 arXiv ID, since
those postdate the model's knowledge cutoff and were the likeliest fabrications:

`2508.09834` · `2505.06708` · `2112.14936` · `2505.16333` · `2407.16153` · `2606.15378` ·
`2603.11487` · `2602.00861` · `2603.03993` · `2406.14909` · `2410.05258` · `2411.13676` ·
`2502.11089` · `2410.11842`

**14/14 exist and were accurately characterised**, including all four 2026 papers. Two corrections:

- **arXiv 2505.06708 (Gated Attention)** — the synthesis called this a NeurIPS 2025 *Best Paper*.
  The authors' own repository says **NeurIPS 2025 Oral**. Use "Oral"; the Best Paper claim is
  unconfirmed and the argument does not need it.
- **arXiv 2406.14909** — appears under two different titles because the paper was **retitled between
  versions**: "MoA: Mixture of Sparse Attention for Automatic LLM Compression" → "Mixture of
  Attention Spans: Optimizing LLM Inference Efficiency with Heterogeneous Sliding-Window Lengths".
  One paper, not two.

A mechanical audit of all 443 entries carrying arXiv IDs found **3 ID collisions** (two were title
truncations, one was the retitle above) and **1 year mismatch** (Recurrent Independent Mechanisms,
arXiv 2019 / ICLR 2021 — a venue-vs-preprint difference, not an error). No ID resolves to a
future or impossible date.

So the mirror-verified sections look sound, and the hand-checked sample came back clean. That is
evidence, not proof: the sample is 14 of 497, and it was chosen for importance rather than at
random, which biases it toward the entries most likely to be well-known and correct.

## What to do before writing a paper from this

1. Resolve all 497 entries against arXiv/OpenAlex/Crossref/DBLP from an unblocked network. Budget
   real time for it.
2. Treat the six `UNVERIFIED` sections as unwritten until then.
3. One concrete fabrication was already caught during collection: a survey titled *"Efficient
   Attention: A Survey"* attributed to Tay et al., which appears to be an LLM-generated conflation
   with *Efficient Transformers: A Survey* (2009.06732). Assume it is not the only one.
4. Every `~` and `??` marker in the bibliography is an entry a verifier was already unsure about.
