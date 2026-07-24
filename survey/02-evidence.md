# The case for and against "one attention is not enough"

Both sides, stated as strongly as the literature supports. The against-case is stronger than the
thesis assumes, which is the single most important finding of this survey.

## The case for

**1. Formal limits on a single softmax operator are real.** Pure attention loses rank doubly
exponentially with depth (Dong, Cordonnier & Loukas 2103.03404). Hahn (TACL 2020) proved
fixed-layer attention cannot model PARITY or Dyck-2. Log-precision transformers sit in uniform TC⁰
(Merrill & Sabharwal, TACL 2023), tightened to DLOGTIME-uniform TC⁰ (Chiang 2409.13629) — so unless
TC⁰ = NC¹, no constant-depth transformer solves NC¹-hard state tracking. Multi-head attention
carries a structural low-rank tax: because `d_head = d_model/H`, adding heads shrinks per-head rank
(Bhojanapalli et al. 2002.07028).

**2. Softmax has its own pathology at scale.** Veličković et al. (2410.01104) prove softmax
attention *must* disperse as item count grows, so sharpness cannot generalise in size. Barbero et
al. (2406.04267) prove representational collapse of distinct long sequences. Attention sinks and
massive activations are now understood as softmax's compensatory hack — and Ran-Milo (2603.11487)
proves sinks are *necessary* under softmax for trigger-conditional behaviour and *absent* under
non-normalized ReLU attention. That is a clean case of one operator's normalizer forcing a
structural artifact that a different operator simply does not have.

**3. Independent convergence.** Between late 2024 and 2026, many unconnected groups added a second,
qualitatively different mechanism: differential/signed maps, entmax, kNN memory, SSM heads beside
attention heads. Convergence under independent selection pressure is weak evidence, but it is
evidence.

**4. Mechanism decomposition in hybrids.** Hymba assigns recall to attention heads and context
summarization to SSM heads within one layer and measures the division of labour. Longformer's
ablation drops 8.3 WikiHop points without global attention. The Sparse Frontier (2504.17768) finds
**no single sparse pattern wins universally** — the best choice is task- and phase-dependent, which
is exactly what a plural-mechanism view predicts.

**5. One complexity-class jump from heterogeneity.** Adding *one* attention layer to a recurrent
model provably lifts it to all poly-time problems with CoT. That is a capability jump obtained from
operator heterogeneity rather than from scale.

**6. Biology.** Attention in the system the name was borrowed from is irreducibly plural: distinct
networks, distinct neuromodulators, distinct lesion syndromes, largely uncorrelated efficiency
scores.

## The case against

**1. The in-domain refutation.** In the one field where "a single homogeneous attention operator is
inadequate" was settled doctrine — heterogeneous graphs — a rigorous standardized re-benchmark
found that a well-tuned **GAT with type embeddings, residual connections and L2 normalization
matches or beats HAN, HGT and MAGNN** (Simple-HGN, 2112.14936, KDD'21). The plural-attention
advantage was largely a benchmark and tuning artifact. This has exactly the structure of the thesis
and must be answered in the first two pages of any paper written here.

**2. The unification program, which is currently winning.** Structured State Space Duality
(2405.21060) proves masked attention and structured SSMs are two views of one semiseparable-matrix
family. Miras (2504.13173) casts softmax attention as one point in a four-dimensional design space.
Test-time regression (2501.12352) unifies attention, linear attention, SSMs and fast-weight
programmers as solutions to one regression problem. If these are right, the field's flagship
"two qualitatively different operators" pairing is *one operator in two parameterizations*, and the
thesis has no content.

**3. Every claimed need for a second operator keeps turning out to be repairable inside the first.**
Gated Attention (2505.06708, NeurIPS 2025 Oral, shipped in Qwen3-Next) adds **one per-head sigmoid
gate to a single softmax operator** and fixes attention sinks, training stability, sparsity and
long-context extrapolation. Forgetting Transformer folds the recurrent forget-gate bias *into*
softmax rather than running recurrence alongside it. Sigmoid attention (2409.04431) and ReLU
attention (2309.08586) each match softmax *individually*. The base rate for "this deficiency
requires a new mechanism" is now empirically poor.

**4. Emergent plurality may make architectural plurality redundant.** Induction, retrieval,
successor and copy-suppression heads all arise spontaneously from identical replicated operators —
including a head whose job is anti-copying, built out of a non-negative operator. Worse for the
thesis: the Hydra effect shows ablated heads are compensated by others, attention superposition
shows features cut across heads, and most heads are prunable. The substrate resists crisp module
boundaries, so hard-coding operator heterogeneity may be fighting the optimizer.

**5. Efficiency is the actual motivation, and it is a confound.** Every 2025–26 hybrid is justified
by KV-cache size and decode throughput, not representational insufficiency. SwitchHead *matches* its
baseline at lower compute; GQE matches GQA; MISA matches the dense indexer. And the winning ratios
are extreme — roughly 1 softmax layer per 7 linear layers in Jamba and MiniMax-01. That is the
signature of a compression scheme with a small exactness anchor, not of a mechanism thesis.

**6. The decisive ablation has never been run, and the partial ones went the wrong way.** No
parameter-, FLOP-, data- and token-matched study shows heterogeneous operators beating homogeneous
multi-head. Meanwhile DEX (2505.16333) retrofits most of Differential Transformer's gain onto an
*ordinary pretrained softmax model* with <0.01% adaptation data, attributing it partly to head
de-redundancy and learning dynamics rather than to the second map. MaxViT explicitly evaluated
parallel multi-branch attention and **rejected it** for sequential composition. MM1 found the
vision-language connector — precisely the plural-vs-single-operator choice — "of comparatively
negligible importance" up to 30B scale.

**7. A separation in the wrong direction.** Ye et al. (2602.01763) prove that (L+1) layers of plain
full attention solve sequential function composition while a hybrid with L−1 full-attention layers
plus 2^(3L²) linear-attention layers *cannot*. No quantity of the second operator substitutes for
softmax-attention depth. Heterogeneity can strictly *lose* expressive power.

**8. Plurality can actively hurt.** Qiao et al. (2606.15378) find hybrids converge to *comparable*
long-context performance given enough training — the efficient operator changes how fast the
capability emerges, not the ceiling — and that long-range retrieval is still carried by the full
attention layers. Their "Large-Window Laziness" result shows giving the second operator *more*
capacity **delays** retrieval-head formation.

**9. The looped-model literature contradicts operator plurality directly.** Universal Transformers,
Huginn, Ouro and Looped Transformers tie the *same* weights across iterations and work very well.
Tiny Recursive Model (2510.04871) explicitly *removes* HRM's two-module heterogeneity in favour of
one tiny recursed network and reports better results.

**10. Negative results are resource-bounded.** Yun et al. (1912.10077) give universal approximation;
Pérez et al. (JMLR 2021) give Turing-completeness; Chiang & Cholak (ACL 2022) **partially overturned
Hahn's PARITY impossibility** by construction. Transformers Learn Shortcuts to Automata (2210.10749)
shows O(log T)-depth transformers simulate T-step automata. The theory's own indicated fix is *more
serial depth*, not more operator kinds — and Merrill & Sabharwal (2503.03961) show Θ(log n)-depth
*homogeneous* transformers express regular languages and graph connectivity.

**11. Historical base rate.** The 2020–22 "x-former" wave produced dozens of attention variants,
nearly all of which underperformed well-tuned dense softmax once evaluation was fixed. "Never Train
from Scratch" (2310.02980) showed a large share of Long Range Arena superiority claims were
training-protocol artifacts, with vanilla Transformers matching S4.

## Where this leaves the thesis

The strong claim — *a single softmax operator is insufficient and qualitatively different attention
mechanisms are necessary* — is **not supported by the 2026 evidence**, and it faces a live, coherent
research program (unification) arguing the opposite.

It also faces a dilemma the paper must pre-empt: real transformers already interleave attention,
MLPs, residuals and normalization, and MoE-FFNs already supply conditional heterogeneity in the
channel-mixing half. So the thesis is either **trivially true** (nobody ever ran attention alone —
and note that Dong et al.'s rescue from rank collapse is MLPs and skip connections, *not* additional
attention types) or **false** (the existing heterogeneity already suffices). Any defensible version
must make a sharp claim about heterogeneity *within the token-mixing operator*, at matched compute,
with a stated falsification condition.

The genuinely open question is narrower and better: **is the apparent zoo one family or several?**
That question is live, unresolved, and has a well-defined adversary.
