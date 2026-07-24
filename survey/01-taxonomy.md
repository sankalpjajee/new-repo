# A taxonomy of plural attention

The phrase "multiple attention" is used in the literature for at least ten structurally different
things. Most disagreements about whether plural attention works are really disagreements about
which of those things is under discussion. This section separates them.

## Eight axes

**A1 — Locus of multiplicity: what is actually being replicated?**
The most discriminating axis. Canonical multi-head attention multiplies only the *linear
projections*. The strong form of the thesis requires multiplying the *operator*. Between those lie:
attention score maps combined arithmetically (Differential Transformer 2410.05258, Selective
Attention 2410.02703); sparsity patterns over one softmax (Longformer 2004.05150, BigBird
2007.14062, NSA 2502.11089, MInference 2407.02490); the normalizer family itself (sparsemax
1602.02068, α-entmax 1905.05702, sigmoid attention 2409.04431); sequence-mixing operator families
(Hymba 2411.13676, Jamba 2403.19887, Kimi Linear 2510.26692); passes of the same operator (MemN2N
1503.08895, Universal Transformers 1807.03819, Huginn 2502.05171); memory stores and their update
rules (Compressive Transformer 1911.05507, Infini-attention 2404.07143, Titans 2501.00663);
key/value populations attended over (RETRO 2112.04426, Memorizing Transformers 2203.08913,
Perceiver latents 2103.03206); and token/modality streams with type-indexed parameters (ViLBERT
1908.02265, HGT 2003.01332, Mixture-of-Transformers 2411.04996).

**A2 — Combination rule.** Concatenation (canonical MHA), learned head mixing (Talking-Heads
2003.02436, DCFormer 2405.08553), arithmetic subtraction (DIFF), gating (NSA, Flamingo's zero-init
tanh), routing (MoH 2410.11842, MoBA 2502.13189), union of supports (BigBird), sequential
composition (MaxViT 2204.01697), and iterative re-application (Universal Transformers).

**A3 — Conditioning.** Is the multiplicity static (fixed at design time) or input-dependent
(routed per token, per head, per layer)?

**A4 — Granularity.** Where does heterogeneity live: within a head, across heads in a layer, across
branches, across layers, or across whole loop iterations?

**A5 — Degree of heterogeneity.** The rung ladder that the field lacks and needs:
Rung 0, different projections (MHA) → Rung 1, different masks over one shared module (BLIP-2's
Q-Former runs three regimes by masking alone) → Rung 2, different sparsity patterns over one
primitive → Rung 3, different combination rules → Rung 4, different normalizer families → Rung 5,
different algebraic parameterizations of one family (attention vs. SSM under state space duality) →
Rung 6, genuinely different operators.

**A6 — Deficiency targeted.** Recall, long context, reasoning depth, attention noise, efficiency,
training stability, or quantization robustness. Much of the literature that reads as a mechanism
claim is an efficiency claim.

**A7 — Provenance.** Designed, architecture-searched, *emergent* (heads that specialize on their
own), or retrofitted onto a trained checkpoint.

**A8 — Evidential warrant.** Efficiency-at-parity, quality gain, capability the baseline cannot
reach, or a formal separation. Very little of the literature reaches the last two.

## Fifteen clusters

**C1 — Nominal plurality.** The 2017 default and its twenty-year audit. Heads are massively
prunable (Michel et al. 1905.10650: 38 of 48 encoder heads removable for 0.15 BLEU; Voita et al.
1905.09418), share a low-rank bottleneck (Bhojanapalli et al. 2002.07028), and are largely
redundant (Cordonnier et al. 2006.16362). But homogeneous plurality is *not* vacuous: Cui et al.
(2401.17426) prove multi-head strictly beats single-head for in-context linear regression, and
Amsel, Yehudai & Bruna (2407.16153) show adding heads at fixed rank can actively hurt.

**C2 — Deliberate de-pluralization.** The counter-current, and the strongest single body of
evidence against the thesis: MQA (1911.02150) collapses to one shared K/V, GQA (2305.13245) to a
handful, MLA (2405.04434) to a shared latent — and DeepSeek-V2 reports MLA *beating* full MHA. If
head plurality were load-bearing, this should have been expensive. It was not.

**C3 — Cross-head communication.** Six years of independently rediscovering that heads cannot
interact during attention computation and that letting them is a large win: Talking-Heads
(2003.02436), DCFormer (2405.08553, matching models at ~1.7–2.0× compute), Knocking-Heads
(2510.23052), Multi-Token Attention (2504.00927).

**C4 — Multi-map arithmetic and normalizer surgery.** Between late 2024 and mid-2025 at least five
labs converged on "compute more than one attention map and combine them non-uniformly": DIFF
Transformer, Selective Attention, Cog Attention's negative weights (2411.07176), Forgetting
Transformer (2503.02130). Note the deflation: DIFF's two maps are *the same softmax operator* with
different projections. It changes the combination rule, not the operator set.

**C5 — Composite sparse attention.** Several patterns, one operator. Longformer states the thesis
almost verbatim ("both attention types are essential") and drops 8.3 points on WikiHop without
global attention; BigBird supplies the theory; NSA runs compression + selection + sliding-window
branches in parallel behind a gate.

**C6 — Multi-axis and multi-scale vision attention.** Axial (1912.12180), Swin (2103.14030), MaxViT
(2204.01697), CrossViT (2103.14899). Guo et al.'s survey (2111.07624) is the only published
taxonomy organized by axis-of-attention with *combinations* as first-class categories — the closest
precedent for this survey's framing.

**C7 — Routed and conditional attention.** MoA (2210.05144), SwitchHead (2312.07987), MoH
(2410.11842), MoSA (2505.00315), MoBA (2502.13189), Mixture-of-Depths (2404.02258). SwitchHead's
own abstract carries the field's canonical negative result: prior MoE-over-attention attempts
*failed* to match parameter-matched baselines.

**C8 — Cross-operator hybrids.** The largest empirical base for plurality and the cleanest mechanism
story. Hymba explicitly assigns "high-resolution recall" to attention heads and "efficient context
summarization" to SSM heads *in the same layer*. Griffin (2402.19427), Jamba, Samba (2406.07522),
Falcon-H1 (2507.22448), MiniMax-01 (2501.08313), Kimi Linear, Nemotron-H (2504.03624).

**C9 — Iterated attention.** Multiplying passes rather than operators: MemN2N, Universal
Transformers, PonderNet (2107.05407), Mixture-of-Recursions (2507.10524), Huginn, Ouro
(2510.25741), and chain-of-thought as externalized iteration (Merrill & Sabharwal 2310.07923).

**C10 — A second memory system.** Keep local softmax; add a differently-parameterized operator over
an external store: Transformer-XL, Compressive Transformer, kNN-LM (1911.00172), RETRO,
Memorizing Transformers, Infini-attention, Titans. The most explicit architectural dualism in the
literature.

**C11 — Asymmetric and cross-modal attention.** Different queries, different keys. Lu et al. (2016)
argue in the abstract that modelling "where to look" is insufficient without modelling "what words
to listen to". Perceiver's two attentions differ in *asymptotic complexity*, not just parameters —
one of the few unambiguous Rung-6 cases.

**C12 — Type-indexed attention.** Heterogeneous graph attention (HAN, HGT 2003.01332, MAGNN) — the
only subfield where "one attention operator is not enough" was adopted as doctrine rather than
argued. See §Evidence for why that doctrine did not survive scrutiny.

**C13 — Emergent heterogeneity.** Induction heads, retrieval heads (2404.15574), successor heads,
copy-suppression heads, and the catalogue in Zheng et al.'s survey (2409.03752). Homogeneous stacks
*grow* their own functional plurality — including sign-inverted behaviour that softmax's
non-negativity supposedly forbids.

**C14 — Formal limits and separations.** Rank collapse (2103.03404), the TC⁰ ceiling (Merrill &
Sabharwal), Hahn's impossibility results, softmax dispersion (2410.01104), representational collapse
(2406.04267).

**C15 — Biological and cognitive plural attention.** Attention was never one operator in the system
the name was borrowed from: three networks with three neuromodulators and largely uncorrelated
efficiency scores, dorsal and ventral systems with different lesion syndromes.

## The one-line version

Almost everything the field calls "plural attention" sits at Rungs 0–3 of axis A5. The strong
thesis lives at Rungs 5–6, where the evidence is thinnest and the confounds are worst.
