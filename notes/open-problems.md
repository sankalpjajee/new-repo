# Open problems and experiments

## The single most important fact in this survey

In seven years, across every one of these literatures, **nobody has run a parameter-, FLOP-, data-
and token-matched comparison of (a) k heterogeneous attention operators, (b) one operator with
k-fold head count, and (c) one operator with type-conditioned parameters.** Every positive result
for plurality is confounded with added capacity, gating, normalization changes, or training
stability. NVLM (2409.11402) is the closest and still confounds topology with training recipe.

A 150M–1B-scale run would be the first controlled evidence in *either* direction, and would make a
survey citable as a benchmark protocol rather than as an opinion.

## Research directions

1. **A separation theorem for heterogeneous vs. homogeneous multi-head attention** — the thesis's
   missing theorem. Fix parameters, FLOPs, depth, precision and total head-dimension: is there a
   function family computable by one layer with k different operators that needs ω(k) homogeneous
   softmax heads? The route exists in pieces — Amsel/Yehudai/Bruna (2407.16153) separate one
   full-rank head from exponentially many low-rank heads; Bhojanapalli (2002.07028) couples head
   count to rank. The unclaimed step is moving the separation axis from **rank** to **operator
   class**. *Risk: high — the likelier outcome is a simulation theorem, which would falsify the
   strong thesis. That is still publishable, but the paper must be ready to reframe.*
2. **A simulation-based criterion for "qualitatively different"** — see `notes/positioning.md`.
   Low technical risk, high rhetorical risk. This is the recommended core contribution.
3. **Learnability and division of labour** — does SGD actually allocate work across heterogeneous
   operators? Extend Sagitova/Duranthon/Zdeborová (2603.03993) from homogeneous to operator-typed
   heads. Validate against the field's recurring failures: NSA must *isolate* its sliding-window
   branch or local patterns dominate; the Infini-attention reproduction reports gates that never
   converge; Large-Window Laziness delays retrieval-head formation. **This is where the thesis most
   plausibly lives if the expressivity separation fails.**
4. **What is lost when attention stops being a convex combination** — DIFF, Cog Attention, Softpick,
   sigmoid and ReLU attention all abandon row-stochasticity and nobody has analysed the consequence.
   Cheap and tractable.
5. **The minimal sufficient no-op** — removing attention sinks without losing global competition.
   Four groups, four fixes, no head-to-head.
6. **Destructive interference** — a theory of when a second operator cannibalizes the first.
7. **Does a third operator family ever pay?** Every shipped system is 2-way: one cheap operator plus
   a softmax/MLA anchor. NSA's three branches are three *sparsity patterns over one primitive*, not
   three operator families. Whether returns collapse after the first pair is **untested**.
8. **A genuinely serial attention-like operator as the missing third kind.**
9. **Operator heterogeneity across loop iterations** in recurrent-depth models — the loop literature
   has varied weights but never the mechanism.
10. **The Simple-HGN test for sequence models** — how much hybrid advantage survives a maximally
    tuned homogeneous baseline?
11. **Is head-role attribution reliable enough to guide operator assignment?**
12. **Non-content-based routing** — operators that select by channel, phase or history rather than
    by query-key similarity.

## Experiments runnable on 1–8 GPUs

Ordered by value per GPU-hour.

**E1 — State-tracking rescue with one serial head (~1 GPU, decisive).** On S5 word-problem, parity,
Dyck-2 and flip-flop, add exactly *one* non-parallel serial head per layer (Householder-product
recurrence with eigenvalues in [−1,1], or a small learned automaton scan) to a fixed-depth
transformer. Compare against equal-param plain transformer, plain + CoT tokens, and a log-depth
homogeneous transformer at matched params. **The cleanest available test of "one qualitatively
different operator changes the capability class", and it costs almost nothing.**

**E2 — Mixed-normalizer layer (~8 GPUs, days) — the most defensible unclaimed experiment.** At 150M
and 400M on 10–20B tokens, arms identical except head composition *within every layer*:
(a) all-softmax; (b) ½ softmax + ½ sigmoid-with-−log n bias; (c) ⅓ softmax + ⅓ α-entmax (learnable
per-head α) + ⅓ sigmoid; (d) all-entmax; (e) all-sigmoid. Match params, FLOPs, tokens **and total
head-dimension**. Nobody has ever mixed normalizer *families* in one layer — Adaptively Sparse
Transformers (2019) varied α *within* one family at small scale, and that is the entire prior art.
Metrics: perplexity, MAD/MQAR, needle at 4–16× training length, entropy vs. length, sink mass.
*Falsification: if (a) matches the mixtures within noise, say so — the strong thesis is in trouble.*

**E3 — The heterogeneity-vs-capacity control (~1–2 GPU-weeks on top of E2).** For every
heterogeneous arm, a matched control that keeps one operator but spends the budget on decoupled head
dimension at fixed head count, or fewer-but-full-rank heads. **This is the control no published
plural-attention paper runs**, and without it every positive result is confounded with effective
rank.

**E4 — The Simple-HGN control (~4–8 GPUs, 2–3 weeks).** Build the strongest possible *homogeneous*
softmax baseline — QK-norm + per-head sigmoid gate + per-head learnable temperature + adaptive
temperature + Talking-Heads mixing + decoupled head dim — and pit it against DIFF Transformer, a 3:1
linear hybrid, and a 3-branch NSA-lite at matched budget. **High risk to the thesis, which is
exactly why it should be run and published first.**

**E5 — DIFF Transformer decomposition (~1 GPU-week per arm).** Isolate what DEX conflates:
(i) subtraction of two softmax maps; (ii) a general learned head-mixing matrix (Talking-Heads, which
*subsumes* subtraction and was never reported as transformative); (iii) the added GroupNorm alone;
(iv) 2× heads at half rank. **If (ii) matches (i), the "second different map" framing is wrong and
the real finding is about combination rule, not operator plurality.**

**E6 — Branch-necessity ablations NSA never published.** NSA-minus-compression / -selection /
-window, and each branch alone, at matched total FLOPs. Measure per-branch gate mass per task to
detect a branch that is paid for and never used.

**E7 — Staged vs. joint introduction (the interference experiment).** Train an attention+linear
hybrid three ways at ~200M: joint from scratch; second operator introduced at 50% with a zero-init
tanh gate (Flamingo's fix); and with a plain gate. Track retrieval-head emergence step and gate mass.
Directly tests the Large-Window Laziness / gradient-cannibalization hypothesis.

**E8 — Sink-removal bake-off with downstream consequences (~1–2 GPUs).** Six matched 150M arms:
vanilla softmax, softmax1, learned register token, additive per-head key bias, per-head sigmoid gate,
ReLU/L. Measure INT8 quantization error, prompt-perturbation robustness, massive-activation
magnitude and long-context needle — not just sink mass. Adjudicates "sinks are a bug" vs. "sinks are
a feature".

**E9 — Fixed heterogeneity vs. learned routing at matched compute.** MoA gets large gains from
*offline-searched static* per-head spans with no router, while MoAS's per-token routing among
MHA/GQA/MQA buys ~0.002 nats. If searched-static matches learned-routing, **the routing machinery in
the entire MoE-over-attention line is unnecessary overhead.**

**E10 — Operator-diversity collapse measurement (free — logging only).** Instrument any run above
with per-head principal angles between projection subspaces plus KL between head output
distributions. Do qualitatively different operators *stay* differentiated, or does one absorb the
others' function?

**E11 — Heterogeneous operators across loop iterations (~2–4 GPUs).** Weight-tied homogeneous loop
vs. weight-untied loop vs. operator-heterogeneous loop (local → global softmax → kNN by iteration
index). The untied-homogeneous arm is the essential control.

**E12 — Modality-plurality control in a small VLM (~8 GPUs, 1–2 weeks).** NVLM's three topologies
under strictly matched data and parameters.

## Watchlist — likely already done inside frontier labs

Hybrid attention:linear ratio scaling laws; MoE-over-attention at 10B+; trainable sparse-attention
kernels; KV-cache-optimal head sharing; single-operator gating fixes (Qwen already shipped this).
**Do not build a paper whose core result is one of these unless you have the control the labs skip —
which is, reliably, the parameter- and FLOP-matched homogeneous baseline.**

## Coverage this survey did not reach

Speech/audio and time-series attention; RL and decision transformers; diffusion-model attention
(including recent diffusion LLMs); attention in protein/genomics models; hardware-level co-design
beyond NSA; the neuro-symbolic and slot-attention line (Slot Attention, object-centric models);
federated/privacy-preserving attention; and non-English/multilingual head specialization.
