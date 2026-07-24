# One Attention Is Not Enough

Working repository for a research paper / literature survey on the thesis:

> **Attention as currently formulated — a single softmax dot-product QKV operator, replicated
> as homogeneous multi-heads — is not enough. Multiple, qualitatively different attention
> mechanisms operating together are needed.**

## Status

Literature survey in progress. Findings are being collected across 14 dimensions of the
literature, every citation adversarially re-verified against primary sources, and then
synthesised into a taxonomy plus a novelty/positioning assessment.

## Layout

| Path | Contents |
| --- | --- |
| `survey/` | The survey itself, by section |
| `bib/` | Verified bibliography (metadata confirmed against arXiv / proceedings) |
| `notes/` | Positioning, gap analysis, candidate research and product directions |

## Survey dimensions

1. Theoretical and expressivity limits of standard softmax attention
2. Multi-head attention anatomy — redundancy vs. specialization
3. Mixture-of-experts and routed attention
4. Hybrid architectures running different sequence mixers together
5. Differential, contrastive and multi-map attention
6. Multi-scale, multi-axis and composite sparse attention patterns
7. Iterative, multi-hop and recurrent-depth attention
8. Co-attention, cross-attention and multimodal plural attention
9. Memory and retrieval as a second attention system
10. Mechanistic-interpretability evidence on attention head function
11. Non-attention sequence mixers and their failure modes
12. Biological and cognitive multiple-attention systems
13. Prior surveys, taxonomies and position papers
14. 2025–2026 frontier sweep

## Ground rules for this repository

- No citation enters `bib/` without its metadata confirmed against a primary source
  (arXiv abstract page, proceedings page, or DOI).
- Evidence *against* the thesis is recorded alongside evidence for it.
