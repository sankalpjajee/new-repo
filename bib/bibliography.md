# Bibliography

497 references collected across 14 survey dimensions, after 16 entries were dropped as unverifiable.

**Read `notes/method-and-caveats.md` before citing anything here.** Verification provenance varies by
section and is stated under each heading. Markers: `~` = metadata uncertain, `??` = low confidence,
`[HAND-VERIFIED]` = checked directly against live search by the author of this repo.

---


## 1. Theoretical and expressivity limits of standard softmax attention

*Verification: **not externally verified** — collected from model knowledge; arXiv/scholarly hosts were blocked and the search budget was exhausted.*


*Dropped as unverifiable (3):* Attention Sinks Are Provably Necessary in Softmax Transformers: Evidence from Trigger-Conditional Tasks (claimed Ran-Mil; Sink vs. diagonal patterns as mechanisms for attention switch and oversmoothing prevention (claimed Súkeník, López Amado; HydraHead: From Head-Level Functional Heterogeneity to Specialized Attention Hybridization (claimed Tan et al., 2026, ar


- **A Little Depth Goes a Long Way: The Expressive Power of Log-Depth Transformers** ~ — William Merrill, Ashish Sabharwal (2025), arXiv preprint. <https://arxiv.org/abs/2503.03961>  
  Shows transformers whose depth grows logarithmically in context length gain substantial expressive power over constant-depth ones, including for sequential state tracking.  
  *Bearing on the thesis:* Identifies depth scaling as one principled route past the constant-depth ceiling; a competing explanation to head plurality that the thesis must address.
- **Long-Context Generalization with Sparse Attention** ?? — Pavlo Vasylenko, Marcos V. Treviso, André F. T. Martins (with Pitorro) (2025), arXiv preprint (claimed ICLR 2026, unconfirmed). <https://arxiv.org/abs/2506.16640>  
  Argues alpha-entmax-style sparse attention avoids the dispersion softmax suffers as context grows, improving length generalization.  
  *Bearing on the thesis:* A direct constructive response to the softmax-dispersion limit; supports replacing or supplementing softmax rather than scaling it. Year corrected 2026 -> 2025; venue claim unverified.
- **Lower Bounds for Chain-of-Thought Reasoning in Hard-Attention Transformers** ~ — Alireza Amiri, Xinting Huang, Mark Rofin, Michael Hahn (2025), ICML 2025. <https://arxiv.org/abs/2502.02393>  
  Establishes lower bounds on the number of chain-of-thought steps hard-attention transformers need, showing CoT length cannot be traded away against depth or width.  
  *Bearing on the thesis:* Bounds the escape hatch: CoT extends reach but at a provable serial cost, so it is not a free substitute for a richer architecture.
- **On the Expressiveness of Softmax Attention: A Recurrent Neural Network Perspective** ?? — Gabriel Mongaras, Eric C. Larson (2025), arXiv preprint. <https://arxiv.org/abs/2507.23632>  
  Recasts softmax attention in recurrent form to analyze what its nonlinearity contributes relative to linear-attention approximations.  
  *Bearing on the thesis:* Helps explain why linear-attention substitutes underperform, clarifying which part of softmax attention is load-bearing.
- **The Serial Scaling Hypothesis** ~ — Yuxi Liu, Konpat Preechakul, Kananart Kuwaranancharoen, Yutong Bai (2025), arXiv preprint. <https://arxiv.org/abs/2507.12549>  
  Argues many important problems are inherently serial and resist parallel speedup, so parallel scaling alone cannot deliver the missing capabilities.  
  *Bearing on the thesis:* Positions the parallelism constraint as the root cause behind the individual limit theorems; useful framing, though it is a position paper rather than a proof.
- **Variance Sensitivity Induces Attention Entropy Collapse and Instability in Transformers** ?? — Hong and Lee (first names unconfirmed) (2025), EMNLP 2025 (Main). <https://aclanthology.org/2025.emnlp-main.421/>  
  Attributes attention entropy collapse to sensitivity of the softmax to logit variance, and analyzes the resulting training instability.  
  *Bearing on the thesis:* Sharpens the mechanism behind entropy collapse (cf. Zhai et al.), attributing it to an intrinsic property of the softmax operator. Author first names and page range 8360-8378 unverified.
- **When Attention Sink Emerges in Language Models: An Empirical View** — Xiangming Gu, Tianyu Pang, Chao Du, Qian Liu, Fengzhuo Zhang, Cunxiao Du, Ye Wang, Min Lin (2025), ICLR 2025 (Spotlight). <https://arxiv.org/abs/2410.10781>  
  Large-scale empirical study of when and why attention sinks emerge across optimization, data distribution, and architecture choices.  
  *Bearing on the thesis:* Establishes the sink as a systematic, near-universal artifact of softmax attention rather than an incidental quirk.
- **Why do LLMs attend to the first token?** ~ — Federico Barbero et al. (2025), COLM 2025 (unconfirmed). <https://arxiv.org/abs/2504.02732>  
  Argues attention sinks are a functional mechanism for avoiding over-mixing / representational collapse, giving the sink a purposive rather than pathological reading.  
  *Bearing on the thesis:* Reframes a known artifact as a compensatory device the architecture needs — evidence that plain attention requires a built-in escape valve.
- **Chain of Thought Empowers Transformers to Solve Inherently Serial Problems** — Zhiyuan Li, Hong Liu, Denny Zhou, Tengyu Ma (2024), ICLR 2024. <https://arxiv.org/abs/2402.12875>  
  Proves constant-depth transformers with CoT can solve problems requiring serial computation that constant-depth transformers without CoT provably cannot.  
  *Bearing on the thesis:* Independent confirmation that the single-forward-pass parallelism constraint, not attention's representational power, is the binding limit.
- **Differential Transformer** `[HAND-VERIFIED]` — Tianzhu Ye, Li Dong, Yuqing Xia, Yutao Sun, Yi Zhu, Gao Huang, Furu Wei (2024), arXiv 2024 (ICLR 2025). <https://arxiv.org/abs/2410.05258>  
  Computes attention as the difference of two softmax maps, cancelling common-mode noise and sharpening focus on relevant context.  
  *Bearing on the thesis:* A concrete plural-attention mechanism: two attention maps in opposition outperform one, directly instantiating the thesis.
- **Massive Activations in Large Language Models** — Mingjie Sun, Xinlei Chen, J. Zico Kolter, Zhuang Liu (2024), COLM 2024. <https://arxiv.org/abs/2402.17762>  
  Documents a few activations with vastly outsized magnitudes that act as fixed implicit bias terms in attention, and shows they are essential to model function.  
  *Bearing on the thesis:* Empirical evidence that working attention relies on degenerate side-channel structures, implying the mechanism as specified is not self-sufficient.
- **More Expressive Attention with Negative Weights** ~ — Ang Lv et al. (2024), arXiv preprint. <https://arxiv.org/abs/2411.07176>  
  Introduces Cog Attention, allowing negative attention weights so tokens can be actively suppressed rather than only weighted non-negatively.  
  *Bearing on the thesis:* Attacks the non-negativity constraint of softmax as an expressivity limit, arguing one non-negative attention map is structurally impoverished.
- **On Limitations of the Transformer Architecture** — Binghui Peng, Srinivasan Narayanan, Christos Papadimitriou (2024), COLM 2024. <https://arxiv.org/abs/2402.08164>  
  Uses communication-complexity arguments to show single-layer transformers cannot compose functions when domain sizes are large, offering a formal account of composition-related hallucination.  
  *Bearing on the thesis:* Gives an information-theoretic (not circuit-theoretic) reason a single attention layer fails at composition — a distinct and complementary limit argument.
- **On the Role of Attention Masks and LayerNorm in Transformers** ~ — Xinyi Wu, Amir Ajorlou, Yifei Wang, Stefanie Jegelka, Ali Jadbabaie (2024), NeurIPS 2024. <https://arxiv.org/abs/2405.18781>  
  Analyzes how masking and LayerNorm affect rank collapse / oversmoothing, showing LayerNorm can preserve richer equilibria than previously believed.  
  *Bearing on the thesis:* Refines the rank-collapse story: normalization and masking are additional mechanisms propping up single attention, reinforcing that raw attention alone is insufficient.
- **RNNs are not Transformers (Yet): The Key Bottleneck on In-context Retrieval** — Kaiyue Wen, Xingyu Dang, Kaifeng Lyu (2024), arXiv 2024 (ICLR 2025). <https://arxiv.org/abs/2402.18510>  
  Shows in-context retrieval is the specific bottleneck separating RNNs from transformers, and that augmenting RNNs with retrieval capability closes much of the gap.  
  *Bearing on the thesis:* Isolates retrieval as attention's irreplaceable contribution, supporting hybrid designs that pair it with cheaper mechanisms.
- **Repeat After Me: Transformers are Better than State Space Models at Copying** — Samy Jelassi, David Brandfonbrener, Sham Kakade, Eran Malach (2024), arXiv 2024 (ICML 2024). <https://arxiv.org/abs/2402.01032>  
  Proves and empirically confirms that fixed-state-size models are fundamentally limited at copying while transformers handle it, due to attention's random-access retrieval.  
  *Bearing on the thesis:* Establishes what attention uniquely provides, defining the capability any hybrid must retain — the complement to the limits results.
- **Superiority of Multi-Head Attention: A Theoretical Study in Shallow Transformers in In-Context Linear Regression** ~ — Yingqian Cui, Jie Ren, Pengfei He, Jiliang Tang, Yue Xing (2024), arXiv 2024 (AISTATS 2025, PMLR 258). <https://arxiv.org/abs/2401.17426>  
  Theoretically analyzes why multi-head attention outperforms single-head attention for in-context linear regression across noise and correlation regimes.  
  *Bearing on the thesis:* Rare direct theoretical proof that plural heads beat one head on a well-defined task — near-central to the thesis. Title given as the AISTATS camera-ready form.
- **The Expressive Capacity of State Space Models: A Formal Language Perspective** — Yash Sarrof, Yana Veitsman, Michael Hahn (2024), NeurIPS 2024. <https://arxiv.org/abs/2405.17394>  
  Characterizes SSM expressivity over formal languages, showing SSMs handle some tasks (e.g. flip-flop / bounded counting) that transformers struggle with, while lacking others.  
  *Bearing on the thesis:* Demonstrates complementary rather than nested capability profiles across mechanisms — the strongest formal case for heterogeneous hybrids.
- **The Expressive Power of Transformers with Chain of Thought** — William Merrill, Ashish Sabharwal (2024), ICLR 2024. <https://arxiv.org/abs/2310.07923>  
  Characterizes how intermediate decoding steps expand transformer expressive power, with logarithmic, polynomial and linear numbers of steps mapping to progressively larger complexity classes.  
  *Bearing on the thesis:* Shows serial computation added on top of attention breaks the TC0 ceiling — evidence that the limit is about one parallel pass, not about attention per se.
- **The Illusion of State in State-Space Models** — William Merrill, Jackson Petty, Ashish Sabharwal (2024), ICML 2024 (PMLR 235). <https://arxiv.org/abs/2404.08819>  
  Shows SSMs like Mamba sit in the same TC0-style complexity class as transformers and so cannot express inherently sequential state tracking, despite their recurrent appearance.  
  *Bearing on the thesis:* Complicates the thesis productively: swapping attention for a different single mechanism does not escape the ceiling, so the fix must be structural, not substitutional.
- **Theoretical limitations of multi-layer Transformer** ~ — Lijie Chen, Binghui Peng, Hongxun Wu (2024), arXiv preprint. <https://arxiv.org/abs/2412.02975>  
  Extends unconditional lower bounds from single-layer to multi-layer decoder-only transformers, including for composition-style tasks, via a communication-complexity framework.  
  *Bearing on the thesis:* Closes the 'just add layers' rebuttal to Peng et al.: stacking more homogeneous attention layers does not remove the barrier.
- **Transformers in DLOGTIME-Uniform TC0** ~ — David Chiang (2024), arXiv preprint (later TMLR). <https://arxiv.org/abs/2409.13629>  
  Tightens prior circuit-complexity upper bounds by showing transformer simulation holds under DLOGTIME-uniformity, a stricter uniformity condition than earlier results assumed.  
  *Bearing on the thesis:* Strengthens the TC0 ceiling, closing a loophole in the standard limits argument. Title normalized from a malformed dual-title in the source list; TMLR status unconfirmed.
- **Transformers need glasses! Information over-squashing in language tasks** — Federico Barbero, Andrea Banino, Steven Kapturowski, Dharshan Kumaran, João Araújo, Alex Vitvitskyi, Razvan Pascanu, Petar Veličković (2024), NeurIPS 2024. <https://arxiv.org/abs/2406.04267>  
  Shows representations of distinct long sequences converge (over-squashing / representational collapse), causing failures on counting and copying tasks.  
  *Bearing on the thesis:* Ties an information-flow bottleneck in single attention to concrete, reproducible LLM failure modes.
- **Transformers, parallel computation, and logarithmic depth** — Clayton Sanford, Daniel Hsu, Matus Telgarsky (2024), ICML 2024 (PMLR 235). <https://arxiv.org/abs/2402.09268>  
  Shows logarithmically many self-attention layers let transformers simulate massively parallel computation (MPC), with matching lower bounds for shallower models.  
  *Bearing on the thesis:* Positions attention depth as a parallel-computation resource, giving a resource-theoretic frame for why one shallow attention pass is limited. PMLR pages 43276-43327 unverified.
- **What Formal Languages Can Transformers Express? A Survey** — Lena Strobl, William Merrill, Gail Weiss, David Chiang, Dana Angluin (2024), TACL vol. 12. <https://arxiv.org/abs/2311.00208>  
  Systematic survey of transformer expressivity results, organizing them by attention variant, precision model, and uniformity assumption, and reconciling apparently conflicting findings.  
  *Bearing on the thesis:* The best single map of the limits landscape; essential for stating the single-attention ceiling without overclaiming. Page range 543-561 unverified.
- **Why are Sensitive Functions Hard for Transformers?** — Michael Hahn, Mark Rofin (2024), ACL 2024 (Long Papers). <https://aclanthology.org/2024.acl-long.800/>  
  Shows the transformer loss landscape is constrained by input-space sensitivity: high-sensitivity functions like PARITY sit in isolated sharp minima, making them hard to learn.  
  *Bearing on the thesis:* Shifts the limit from representability to learnability — attention can sometimes represent what it cannot be trained to find. Strong support for needing a different mechanism, not more optimization.
- **softmax is not enough (for sharp out-of-distribution generalisation)** ~ — Petar Veličković, Christos Perivolaropoulos, Federico Barbero, Razvan Pascanu (2024), arXiv 2024 (reported ICML 2025). <https://arxiv.org/abs/2410.01104>  
  Proves softmax attention provably disperses as input length grows, so sharp, near-hard attention learned at one scale cannot be maintained at larger scales; proposes adaptive temperature.  
  *Bearing on the thesis:* An impossibility result about the softmax operator itself — arguably the strongest single argument that one softmax attention cannot cover all regimes.
- **Exposing Attention Glitches with Flip-Flop Language Modeling** — Bingbin Liu, Jordan Ash, Surbhi Goel, Akshay Krishnamurthy, Cyril Zhang (2023), NeurIPS 2023. <https://arxiv.org/abs/2306.00946>  
  Introduces flip-flop language modeling and shows transformers exhibit sporadic long-range reasoning errors ('attention glitches') that persist despite scale, linking them to hallucination.  
  *Bearing on the thesis:* Empirical evidence that single softmax attention fails at exact state tracking in a way scaling does not fix.
- **Representational Strengths and Limitations of Transformers** — Clayton Sanford, Daniel Hsu, Matus Telgarsky (2023), NeurIPS 2023. <https://arxiv.org/abs/2306.02896>  
  Separates tasks attention handles efficiently (sparse averaging) from those needing large embedding dimension (triple detection), giving matching upper and lower bounds.  
  *Bearing on the thesis:* Precisely delineates where one attention head suffices and where it provably does not — the sharpest statement of the boundary the thesis targets.
- **Stabilizing Transformer Training by Preventing Attention Entropy Collapse** — Shuangfei Zhai, Tatiana Likhomanenko, Eric Littwin, Dan Busbridge, Jason Ramapuram, Yizhe Zhang, Jiatao Gu, Josh Susskind (2023), ICML 2023 (PMLR 202). <https://arxiv.org/abs/2303.06296>  
  Identifies entropy collapse of attention distributions as a training-instability mode and proposes sigma-Reparam to prevent it.  
  *Bearing on the thesis:* Documents a distinct pathology of the softmax attention operator itself, alongside rank collapse. PMLR pages 40770-40803 unverified.
- **The Parallelism Tradeoff: Limitations of Log-Precision Transformers** — William Merrill, Ashish Sabharwal (2023), TACL vol. 11, pp. 531-545. <https://aclanthology.org/2023.tacl-1.31/>  
  Proves log-precision transformers can be simulated by uniform TC0 circuits, so they cannot solve problems outside TC0 (e.g. NC1-hard problems) unless TC0 = NC1.  
  *Bearing on the thesis:* The sharpest complexity-theoretic ceiling on single-pass attention: whole problem classes are out of reach regardless of width or training.
- **The emergence of clusters in self-attention dynamics** — Borjan Geshkovski, Cyril Letrouit, Yury Polyanskiy, Philippe Rigollet (2023), NeurIPS 2023. <https://arxiv.org/abs/2305.05465>  
  Treats transformers as interacting particle systems and proves tokens asymptotically cluster into a small number of points as depth goes to infinity.  
  *Bearing on the thesis:* A dynamical-systems derivation of representational collapse, independent of the linear-algebraic rank arguments — convergent evidence for an intrinsic limit.
- **Transformers Learn Shortcuts to Automata** — Bingbin Liu, Jordan Ash, Surbhi Goel, Akshay Krishnamurthy, Cyril Zhang (2023), ICLR 2023 (oral). <https://arxiv.org/abs/2210.10749>  
  Shows shallow transformers can simulate automata over T steps using far fewer than T layers by learning algebraic 'shortcuts', but these shortcut solutions generalize poorly out of distribution.  
  *Bearing on the thesis:* Explains the gap between what attention can represent and what it reliably computes — the shortcut is a brittle substitute for genuine sequential state.
- **Overcoming a Theoretical Limitation of Self-Attention** — David Chiang, Peter Cholak (2022), ACL 2022 (Long Papers). <https://aclanthology.org/2022.acl-long.527/>  
  Shows Hahn's PARITY limitation can be circumvented with layer normalization and careful position encodings, constructing transformers that do recognize PARITY.  
  *Bearing on the thesis:* Important counterweight: some limits are artifacts of modelling assumptions, not intrinsic. Guards the thesis against overclaiming. Page range 7654-7664 unverified.
- **Signal Propagation in Transformers: Theoretical Perspectives and the Role of Rank Collapse** — Lorenzo Noci, Sotiris Anagnostidis, Luca Biggio, Antonio Orvieto, Sidak Pal Singh, Aurelien Lucchi (2022), NeurIPS 2022. <https://arxiv.org/abs/2206.03126>  
  Links rank collapse in depth to vanishing gradients of query/key parameters at initialization, and shows depth-scaled residuals mitigate it.  
  *Bearing on the thesis:* Connects the rank-collapse limit to concrete trainability failure, explaining why pure attention stacks are not merely expressively weak but hard to optimize. Page range 27198-27211 unverified.
- **Attention is Not All You Need: Pure Attention Loses Rank Doubly Exponentially with Depth** — Yihe Dong, Jean-Baptiste Cordonnier, Andreas Loukas (2021), ICML 2021 (PMLR 139). <https://arxiv.org/abs/2103.03404>  
  Shows that pure self-attention networks without skip connections or MLPs converge doubly exponentially fast with depth to a rank-1 matrix in which all tokens are identical; skip connections and MLPs are what counteract this.  
  *Bearing on the thesis:* Foundational limit result: a single stacked attention mechanism degenerates on its own. Motivates architectural plurality (residual paths, MLPs, multiple heads) as a necessity rather than a convenience.
- **Attention is Turing-Complete** — Jorge Pérez, Pablo Barceló, Javier Marinkovic (2021), JMLR 22(75):1-35. <https://jmlr.org/papers/v22/20-302.html>  
  Shows transformers with arbitrary precision and unbounded decoding steps are Turing-complete.  
  *Bearing on the thesis:* The other positive baseline. Its strong assumptions (infinite precision, unbounded steps) are exactly what the log-precision results relax, making it essential context.
- **Are Transformers universal approximators of sequence-to-sequence functions?** — Chulhee Yun, Srinadh Bhojanapalli, Ankit Singh Rawat, Sashank Reddi, Sanjiv Kumar (2020), ICLR 2020. <https://arxiv.org/abs/1912.10077>  
  Proves transformers with enough depth are universal approximators of continuous permutation-equivariant sequence-to-sequence functions on compact domains.  
  *Bearing on the thesis:* The positive baseline the limits literature qualifies: universality holds in the approximation sense yet says nothing about efficiency or learnability.
- **Limits to Depth Efficiencies of Self-Attention** ~ — Yoav Levine, Noam Wies, Or Sharir, Hofit Bata, Amnon Shashua (2020), NeurIPS 2020. <https://papers.nips.cc/paper/2020/hash/ff4dfdf5904e920ce52b48c1cef97829-Abstract.html>  
  Analyzes depth-to-width interplay in self-attention, showing depth efficiency holds only up to a width-dependent threshold beyond which added depth stops paying off.  
  *Bearing on the thesis:* Bounds what a single homogeneous attention stack buys from scale alone, motivating heterogeneity over pure depth. arXiv ID deliberately omitted rather than guessed.
- **Low-Rank Bottleneck in Multi-head Attention Models** — Srinadh Bhojanapalli, Chulhee Yun, Ankit Singh Rawat, Sashank Reddi, Sanjiv Kumar (2020), ICML 2020 (PMLR 119). <https://arxiv.org/abs/2002.07028>  
  Identifies that tying head dimension to embedding-dim/num-heads creates a low-rank bottleneck limiting each head's expressive power, and proposes decoupling head size from head count.  
  *Bearing on the thesis:* Directly quantifies the capacity cost of splitting one attention budget across many heads — a core tension for any plural-attention design.
- **On the Ability and Limitations of Transformers to Recognize Formal Languages** — Satwik Bhattamishra, Kabir Ahuja, Navin Goyal (2020), EMNLP 2020. <https://arxiv.org/abs/2009.11264>  
  Empirical and theoretical study of which counter and regular languages transformers can recognize; shows they handle certain counter languages but fail to generalize on others.  
  *Bearing on the thesis:* Supplies the empirical counterpart to Hahn's theory, showing the theoretical limits bite in practice. Page range 7096-7116 unverified.
- **Theoretical Limitations of Self-Attention in Neural Sequence Models** — Michael Hahn (2020), TACL vol. 8, pp. 156-171. <https://aclanthology.org/2020.tacl-1.11/>  
  Proves hard-attention transformers cannot model PARITY or Dyck-2, and that soft-attention transformers have vanishing cross-token influence, so they cannot robustly model these languages as input length grows.  
  *Bearing on the thesis:* The canonical impossibility result for single-attention sequence models; the baseline any 'attention is not enough' argument builds on.


## 2. The anatomy of multi-head attention: is replicating the same operator N times actually "multiple attention"?

*Verification: metadata cross-checked against GitHub-hosted arXiv mirrors, `.bib` files and author repos.*


- **Explicit Multi-head Attention for Inter-head Interaction in Large Language Models (MEA)** — Runyu Peng, Yunhua Zhou, Demin Song et al. (Shanghai AI Lab, Fudan) (2026), arXiv preprint (arXiv:2601.19611), announced 2026-01-28. <https://arxiv.org/abs/2601.19611>  
  Multi-head Explicit Attention adds a Head-level Linear Composition module (learnable linear mixing of K and V across heads) plus head-level Group Normalization; enables 50% KV-cache reduction by rebuilding heads as low-rank 'virtual heads'.  
  *Bearing on the thesis:* Treats inter-head redundancy as a resource: because heads are linearly recombinable, a smaller set of real heads can reconstruct the rest, which is a constructive measurement of how much genuine head diversity exists.
- **HydraHead: From Head-Level Functional Heterogeneity to Specialized Attention Hybridization** — Zhentao Tan, Wei Chen, Jingyi Shen et al. (Alibaba) (2026), arXiv preprint (arXiv:2606.20097), cs.CL, announced 2026-06-19. <https://arxiv.org/abs/2606.20097>  
  Interpretability analysis finds layers show block-wise functional similarity while heads within a layer are functionally distinct; HydraHead therefore hybridizes full and linear attention along the head axis, preserving full attention only for retrieval-critical heads, with a scale-normalized fusion module.  
  *Bearing on the thesis:* The sharpest recent statement that head-level heterogeneity is the right granularity: it shows layer-wise hybrid designs mix at the wrong axis, and grounds the architecture in measured head specialization rather than assumption.
- **Interleaved Head Attention** — Sai Surya Duvvuri, Chanakya Ekbote, Rachit Bansal et al. (2026), arXiv preprint (arXiv:2602.21371), announced 2026-02-24. <https://arxiv.org/abs/2602.21371>  
  Introduces IHA, an attention variant that interleaves head computation rather than running heads in isolated parallel; independently reproduced as a speedrun-record improvement in open training benchmarks.  
  *Bearing on the thesis:* Part of the 2026 cross-head interaction cluster alongside KHA and MEA. Notable for third-party replication, which is rare in this literature and worth more than most reported ablations.
- **Low-Rank Key Value Attention** — James O'Neill, Robert Clancy, Mariia Matskevichus, Fergal Reid (Intercom) (2026), arXiv preprint (arXiv:2601.11471), submitted 2026-01-16. <https://arxiv.org/abs/2601.11471>  
  LRKV learns head-dimension low-rank KV residuals during pretraining, subsuming MQA/GQA and remaining distinct from MLA; at 2.5B scale it beats standard attention with roughly half the KV cache and up to 20-25% less training compute.  
  *Bearing on the thesis:* Its head-structure analysis in operator space is the load-bearing claim: LRKV preserves nearly all functional head diversity, whereas aggressive KV sharing forces compensatory query specialization. Evidence that head diversity is a real, measurable, and preservable quantity.
- **Multi-Head Attention Is a Multi-Player Game** `[HAND-VERIFIED]` — Kushal Chakrabarti, Nirmal Balachundar (2026), arXiv preprint (arXiv:2602.00861), submitted 2026-01-31. <https://arxiv.org/abs/2602.00861>  
  Shows cross-entropy training induces an implicit potential game among heads, bounds the Price of Anarchy by the off-diagonal mass of a head-interaction matrix, and proves excess hallucination and excess head redundancy both scale with PoA; instantiated as GAME-LoRA.  
  *Bearing on the thesis:* The most ambitious unification on offer: redundancy is recast as an unpriced externality of independently optimizing heads, linking head duplication and hallucination to one mechanism. Ambitious enough that the bound's tightness deserves scrutiny.
- **Multi-Head Attention as Ensemble Nadaraya-Watson Estimation: Variance Reduction, Decorrelation, and Optimal Head Diversity** ~ — Ernest Fokoué (Rochester Institute of Technology) — authorship unverified (2026), arXiv preprint (arXiv:2605.20271), stat.ML, announced 2026-05-20. <https://arxiv.org/abs/2605.20271>  
  Proves MHA is a structured ensemble of H Nadaraya-Watson kernel regression estimators, derives a Bias-Variance-Covariance decomposition, introduces a spectral Head Diversity Index, and solves for the MSE-optimal (H*, d_k*) allocation under a fixed budget D = H·d_k.  
  *Bearing on the thesis:* Claims the first rigorous statistical explanation of head specialization: variance reduction depends on decorrelation (principal angles between key subspaces), not head count. Yields a scaling law where optimal per-head dimension grows logarithmically with training set size.
- **Prism Transformer: Progressive Head Schedules for Hierarchical Attention Processing** — Shubham Aggarwal (sole author) (2026), arXiv preprint (arXiv:2606.27449), cs.LG, announced 2026-06-29. <https://arxiv.org/abs/2606.27449>  
  Identifies uniform head allocation (d_h = d_model/h at every layer) as a structural bottleneck starving early-layer heads of dimension, and replaces it with a per-layer head-count schedule; weight matrices keep d_model × d_model shape and only the multi-head reshape stride varies.  
  *Bearing on the thesis:* Extends the rank-vs-count tradeoff across depth: the optimal degree of plurality may differ by layer, which no fixed-h analysis can capture. Caveat: solo-author preprint with no peer review or independent replication found.
- **Specialization of softmax attention heads: insights from the high-dimensional single-location model** `[HAND-VERIFIED]` — Margarita Sagitova, Odilon Duranthon, Lenka Zdeborová (EPFL) (2026), arXiv preprint (arXiv:2603.03993), v1 2026-03; v2 2026-06. <https://arxiv.org/abs/2603.03993>  
  Analyzes SGD training dynamics of multi-head softmax attention in a multi-index / single-location regression model, revealing an initial unspecialized phase followed by multi-stage sequential alignment of heads to latent signal directions; introduces Bayes-softmax attention.  
  *Bearing on the thesis:* The best theoretical account of the observed coexistence: it derives staged specialization AND persistent redundancy from the same dynamics, rather than treating them as competing empirical claims.
- **Knocking-Heads Attention** — Zhanchao Zhou, Xiaodong Chen, Haoxing Chen, Zhenzhong Lan, Jianguo Li (2025), arXiv preprint (arXiv:2510.23052), Oct 2025. <https://arxiv.org/abs/2510.23052>  
  Applies a shared, diagonally-initialized projection across all heads before scaled dot-product attention so heads 'knock' on each other; validated on a 6.1B MoE model (1.01B active) over 1T tokens.  
  *Bearing on the thesis:* States the tension explicitly: increasing head count weakens each head, and concatenating isolated heads forgoes interaction. Diagonal init preserves specialization at t=0 while learning integration.
- **Native Sparse Attention: Hardware-Aligned and Natively Trainable Sparse Attention** `[HAND-VERIFIED]` — Jingyang Yuan, Huazuo Gao, Damai Dai et al. (DeepSeek, PKU, UW) (2025), ACL 2025 Best Paper (arXiv:2502.11089; ACL Anthology 2025.acl-long.1126). <https://arxiv.org/abs/2502.11089>  
  A natively trainable sparse attention combining three parallel branches, coarse-grained token compression, fine-grained token selection, and a sliding window, with hardware-aligned kernels.  
  *Bearing on the thesis:* Plurality relocated from heads to attention pathways: a single head runs several qualitatively different retrieval strategies at once, an architectural analogue of head specialization.
- **Understanding Differential Transformer Unchains Pretrained Self-Attentions (DEX)** `[HAND-VERIFIED]` — Chaerin Kong, Jiho Jang, Nojun Kwak (2025), NeurIPS 2025 (arXiv:2505.16333). <https://arxiv.org/abs/2505.16333>  
  Analyzes why differential attention works and shows the benefit can be transferred to already-pretrained self-attention, recovering the gains without training a differential model from scratch.  
  *Bearing on the thesis:* Suggests the noise that Diff Transformer cancels is a property of ordinary trained attention, i.e. redundancy across heads is a correctable defect of the learned solution rather than of the architecture.
- **Attention Heads of Large Language Models: A Survey** ~ — Zifan Zheng, Yezhaohui Wang, Yuxin Huang et al. (IAAR-Shanghai) (2024), arXiv:2409.03752; journal version reported in Patterns (2025). <https://arxiv.org/abs/2409.03752>  
  Surveys functional attention heads under a four-stage cognitive framework (Knowledge Recalling, In-Context Identification, Latent Reasoning, Expression Preparation) and taxonomizes discovery methods as Modeling-Free vs Modeling-Required.  
  *Bearing on the thesis:* The field's most systematic catalogue of claimed head specializations; indispensable as a map, but its cognitive framing should be treated as an organizing device rather than an established finding.
- **DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model (Multi-head Latent Attention)** — DeepSeek-AI (2024), arXiv preprint (arXiv:2405.04434). <https://arxiv.org/abs/2405.04434>  
  Introduces Multi-head Latent Attention (MLA), which low-rank joint-compresses keys and values into a latent vector, drastically shrinking the KV cache while reportedly outperforming standard MHA.  
  *Bearing on the thesis:* Pushes the compression line past GQA: head plurality is preserved in the query path but the shared substrate is a single learned latent, suggesting inter-head information is highly compressible.
- **Differential Transformer** `[HAND-VERIFIED]` — Tianzhu Ye, Li Dong, Yuqing Xia et al. (Microsoft Research) (2024), arXiv:2410.05258; ICLR 2025 (oral). <https://arxiv.org/abs/2410.05258> *(also listed above)*  
  Computes attention as the difference of two separate softmax attention maps, cancelling common-mode attention noise and sharpening focus on relevant context.  
  *Bearing on the thesis:* Turns head plurality into an explicitly differential circuit: pairs of heads are useful precisely because their shared (redundant) component is subtracted away rather than summed.
- **Hymba: A Hybrid-head Architecture for Small Language Models** `[HAND-VERIFIED]` — Xin Dong, Yonggan Fu, Shizhe Diao et al. (NVIDIA) (2024), arXiv:2411.13676; ICLR 2025. <https://arxiv.org/abs/2411.13676>  
  Runs attention heads and SSM heads in parallel within the same layer on the same input, fusing their outputs, plus learnable meta tokens and KV sharing.  
  *Bearing on the thesis:* Generalizes plurality beyond homogeneous heads: if heads should be diverse, the strongest form of diversity is different computational primitives, not different projections of the same one.
- **Improving Transformers with Dynamically Composable Multi-Head Attention (DCMHA / DCFormer)** — Da Xiao, Qingye Meng, Shengping Li, Xingyuan Yuan (2024), ICML 2024 (oral), PMLR v235 (arXiv:2405.08553). <https://arxiv.org/abs/2405.08553>  
  Removes the fixed one-to-one binding between query/key projections and output projections by dynamically composing heads with an input-dependent Compose function.  
  *Bearing on the thesis:* Argues the redundancy is structural, not statistical: the fixed head binding wastes expressive power, and letting heads be recombined per input recovers it without adding heads.
- **MoH: Multi-Head Attention as Mixture-of-Head Attention** `[HAND-VERIFIED]` — Peng Jin, Bo Zhu, Li Yuan, Shuicheng Yan (2024), arXiv:2410.11842 (Oct 2024); ICML 2025. <https://arxiv.org/abs/2410.11842>  
  Recasts heads as experts with a per-token router and weighted (rather than equal-weight) summation, so a model can use fewer active heads at equal or better accuracy, including by continue-tuning existing checkpoints.  
  *Bearing on the thesis:* Exposes the hidden assumption in standard MHA that all heads are summed with weight 1. Making the weighting learned and sparse is a direct structural response to measured redundancy.
- **Multi-matrix Factorization Attention** ~ — Jingcheng Hu, Houyi Li, Yinmin Zhang et al. (StepFun) (2024), arXiv:2412.19255; Findings of ACL 2025 reported. <https://arxiv.org/abs/2412.19255>  
  MFA scales up both the number and dimension of heads via low-rank factorization in the QK circuit; MFA-KR further reuses the key cache as value, cutting KV cache by up to 56% and 93.7% respectively.  
  *Bearing on the thesis:* Operationalizes Bhojanapalli's rank argument at scale: the way to get real head plurality under a KV budget is to factorize, not to shrink per-head dimension.
- **On the Benefits of Rank in Attention Layers (ICLR 2025 title: Quality over Quantity in Attention Layers: When Adding More Heads Hurts)** `[HAND-VERIFIED]` — Noah Amsel, Gilad Yehudai, Joan Bruna (2024), arXiv:2407.16153; ICLR 2025, OpenReview y9Xp9NozPR. <https://arxiv.org/abs/2407.16153>  
  Constructs a target function representable by one full-rank head at any context length but requiring exponentially many low-rank heads to approximate, and shows depth can compensate at short context.  
  *Bearing on the thesis:* The sharpest formal statement of the rank-vs-count tradeoff: under a fixed budget, more heads can be strictly worse. Directly refutes 'more plurality is always better'.
- **Retrieval Head Mechanistically Explains Long-Context Factuality** — Wenhao Wu, Yizhong Wang, Guangxuan Xiao, Hao Peng, Yao Fu (2024), arXiv:2404.15574; ICLR 2025 (oral), OpenReview EytBpUGB1Z. <https://arxiv.org/abs/2404.15574>  
  Identifies a sparse, universal, intrinsic set of 'retrieval heads' that implement copy-paste from long context, and shows that masking them specifically breaks needle-in-a-haystack retrieval and CoT reasoning.  
  *Bearing on the thesis:* The most causally clean modern specialization result: a small identifiable head subset carries a specific capability, so redundancy claims cannot be applied uniformly across heads.
- **Superiority of Multi-Head Attention in In-Context Linear Regression** ~ — Yingqian Cui, Jie Ren, Pengfei He, Jiliang Tang, Yue Xing (2024), arXiv:2401.17426; extended version at AISTATS 2025 (PMLR v258). <https://arxiv.org/abs/2401.17426>  
  Exact theoretical analysis showing multi-head softmax attention with large embedding dimension beats single-head attention on in-context linear regression, with a smaller multiplicative constant in the O(1/D) loss.  
  *Bearing on the thesis:* A rare formal proof that plurality strictly helps, holding across noisy labels, local examples, correlated features, and prior knowledge. The main theoretical counterweight to the pruning literature.
- **Finding the Pillars of Strength for Multi-Head Attention (Grouped Head Attention)** ~ — Jinjie Ni, Rui Mao, Zonglin Yang, Han Lei, Erik Cambria (2023), ACL 2023 (arXiv:2305.14380; ACL Anthology 2023.acl-long.812). <https://arxiv.org/abs/2305.14380>  
  Trains heads under a self-supervised group constraint so each group captures an essential and distinctive feature subset, then applies a Voting-to-Stay procedure to drop redundant heads.  
  *Bearing on the thesis:* Explicitly frames MHA's problem as redundancy plus over-parameterization and imports minimum-redundancy feature selection as the fix, making 'enforced diversity' a training objective.
- **GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints** — Joshua Ainslie, James Lee-Thorp, Michiel de Jong et al. (2023), EMNLP 2023 (arXiv:2305.13245). <https://arxiv.org/abs/2305.13245>  
  Interpolates between MHA and MQA by sharing key/value heads within groups, and shows existing multi-head checkpoints can be uptrained into GQA cheaply.  
  *Bearing on the thesis:* Empirically locates the useful amount of KV plurality: neither one shared head nor h independent ones, but a small number of groups. A quantitative answer to 'how plural must attention be?'.
- **Mixture of Attention Heads: Selecting Attention Heads Per Token** — Xiaofeng Zhang, Yikang Shen, Zeyu Huang et al. (2022), EMNLP 2022 (arXiv:2210.05144; ACL Anthology 2022.emnlp-main.278). <https://arxiv.org/abs/2210.05144>  
  Combines multi-head attention with mixture-of-experts: a router selects a sparse top-k subset of independently parameterized heads per token.  
  *Bearing on the thesis:* Makes specialization conditional rather than static. Heads need not all be useful for every token, which dissolves part of the redundancy objection and yields interpretable head utilities.
- **Low-Rank Bottleneck in Multi-head Attention Models** — Srinadh Bhojanapalli, Chulhee Yun, Ankit Singh Rawat, Sashank J. Reddi, Sanjiv Kumar (2020), ICML 2020, PMLR v119 (arXiv:2002.07028). <https://arxiv.org/abs/2002.07028> *(also listed above)*  
  Proves that tying head dimension to d_model/h creates a low-rank bottleneck limiting the attention matrices each head can express, and proposes decoupling head size from head count.  
  *Bearing on the thesis:* Reframes the redundancy debate as a rank problem: apparent head similarity may be a capacity artifact of the d_model/h convention rather than evidence that plurality is unnecessary.
- **Multi-Head Attention: Collaborate Instead of Concatenate** — Jean-Baptiste Cordonnier, Andreas Loukas, Martin Jaggi (2020), arXiv preprint (arXiv:2006.16362); code at epfml/collaborative-attention. <https://arxiv.org/abs/2006.16362>  
  Observes that trained heads share common key/query projections and proposes a collaborative layer where heads draw from a shared projection pool with per-head mixing vectors, allowing re-parameterization of pretrained models.  
  *Bearing on the thesis:* Quantifies redundancy as literal parameter sharing already latent in trained models, and turns that redundancy into a compression method rather than a defect.
- **Talking-Heads Attention** — Noam Shazeer, Zhenzhong Lan, Youlong Cheng, Nan Ding, Le Hou (2020), arXiv preprint (arXiv:2003.02436). <https://arxiv.org/abs/2003.02436>  
  Inserts learned linear projections across the heads dimension immediately before and after the softmax, letting heads exchange information rather than run in isolation.  
  *Bearing on the thesis:* An early rejection of strict head independence: if heads must be plural, they should also communicate. Direct ancestor of the 2025-26 cross-head interaction line (KHA, MEA, IHA).
- **Analyzing Multi-Head Self-Attention: Specialized Heads Do the Heavy Lifting, the Rest Can Be Pruned** — Elena Voita, David Talbot, Fedor Moiseev, Rico Sennrich, Ivan Titov (2019), ACL 2019 (arXiv:1905.09418; ACL Anthology P19-1580). <https://arxiv.org/abs/1905.09418>  
  Characterizes heads by interpretable roles (positional, syntactic, rare-token) and shows via layerwise-relevance and L0 gating that a small specialized subset does most of the work while the rest prunes away.  
  *Bearing on the thesis:* The pivotal both/and result: specialization and redundancy coexist. Real specialization is concentrated in a minority of heads; plurality is real but far thinner than the architecture implies.
- **Are Sixteen Heads Really Better than One?** — Paul Michel, Omer Levy, Graham Neubig (2019), NeurIPS 2019 (arXiv:1905.10650). <https://arxiv.org/abs/1905.10650>  
  Shows that a large fraction of trained heads can be removed at test time with little or no performance loss, and that many layers can be reduced to a single head.  
  *Bearing on the thesis:* The canonical redundancy result. It is the strongest empirical counterweight to the specialization story and the reference point most later work must beat.
- **Fast Transformer Decoding: One Write-Head is All You Need (Multi-Query Attention)** — Noam Shazeer (2019), arXiv preprint (arXiv:1911.02150). <https://arxiv.org/abs/1911.02150>  
  Introduces multi-query attention: retain many query heads but share a single key/value head, collapsing KV cache size with modest quality loss.  
  *Bearing on the thesis:* An architectural bet that head plurality matters mainly on the query side; the key/value diversity that the original design implied turns out to be largely dispensable.
- **Information Aggregation for Multi-Head Attention with Routing-by-Agreement** — Jian Li, Baosong Yang, Zi-Yi Dou et al. (2019), NAACL-HLT 2019 (arXiv:1904.03100). <https://arxiv.org/abs/1904.03100>  
  Replaces the standard concatenate-then-project aggregation of head outputs with iterative capsule-style routing-by-agreement.  
  *Bearing on the thesis:* Attacks the aggregation side of plurality: if heads are genuinely heterogeneous, uniform concatenation is a poor readout, and dynamic routing should recover more of their distinct contributions.
- **Revealing the Dark Secrets of BERT** — Olga Kovaleva, Alexey Romanov, Anna Rogers, Anna Rumshisky (2019), EMNLP-IJCNLP 2019 (arXiv:1908.08593; ACL Anthology D19-1445). <https://arxiv.org/abs/1908.08593>  
  Finds a limited repeated repertoire of attention patterns across heads, evidence of overparameterization, and shows that manually disabling certain heads can improve fine-tuned performance.  
  *Bearing on the thesis:* The strongest redundancy-side evidence for encoders: not merely that extra heads are useless, but that they can be actively harmful, which is a genuine complication rather than a mild qualification.
- **What Does BERT Look At? An Analysis of BERT's Attention** — Kevin Clark, Urvashi Khandelwal, Omer Levy, Christopher D. Manning (2019), BlackboxNLP @ ACL 2019 (arXiv:1906.04341; ACL Anthology W19-4828). <https://arxiv.org/abs/1906.04341>  
  Probes BERT's heads and finds substantial linguistic structure (delimiter attention, direct objects, coreference) in individual heads, alongside broadly similar attention distributions across many heads.  
  *Bearing on the thesis:* Supplies the positive case for specialization in encoders while simultaneously documenting that many heads are near-duplicates, so it supports both halves of the tension.
- **Multi-Head Attention with Disagreement Regularization** — Jian Li, Zhaopeng Tu, Baosong Yang, Michael R. Lyu, Tong Zhang (2018), EMNLP 2018 (arXiv:1810.10183). <https://arxiv.org/abs/1810.10183>  
  Adds auxiliary regularization terms that explicitly push heads apart in subspace, attended positions, and output representation, improving NMT quality.  
  *Bearing on the thesis:* Direct evidence that head diversity does not emerge reliably on its own: plurality must be forced by an explicit objective, complicating the naive reading of Vaswani et al.
- **Attention Is All You Need** — Ashish Vaswani, Noam Shazeer, Niki Parmar et al. (2017), NeurIPS 2017 (arXiv:1706.03762). <https://arxiv.org/abs/1706.03762>  
  Introduces the Transformer and multi-head attention, arguing that h parallel heads let the model 'jointly attend to information from different representation subspaces at different positions'.  
  *Bearing on the thesis:* The origin of the plural-attention thesis: the claim that multiple heads specialize into different subspaces is asserted here as design motivation, and every later paper in this list either substantiates or attacks it.


## 3. Mixture-of-Experts over attention / routed and conditional attention

*Verification: **not externally verified** — collected from model knowledge; arXiv/scholarly hosts were blocked and the search budget was exhausted.*


*Dropped as unverifiable (6):* Mixture of Attention Schemes (MoAS): Learning to Route Between MHA, GQA, and MQA (claimed arXiv 2512.20650) — REMOVED as; Grouped Query Experts: Mixture-of-Experts on GQA Self-Attention (claimed arXiv 2606.20945) — REMOVED as unconfirmable. A; MISA: Mixture of Indexer Sparse Attention for Long-Context LLM Inference (claimed arXiv 2605.07363) — REMOVED as unconfi; Flux Attention: Context-Aware Hybrid Attention for Efficient LLMs Inference (claimed arXiv 2604.07394) — REMOVED as unco; Multi-Head Attention as a Source of Catastrophic Forgetting in MoE Transformers (claimed arXiv 2602.12587) — REMOVED as ; Neural Attention Search Linear: Towards Adaptive Token-Level Hybrid Attention Models (claimed arXiv 2602.03681) — REMOVE


- **Mixture of Sparse Attention: Content-Based Learnable Sparse Attention via Expert-Choice Routing** ~ — Piękos, Csordás, Schmidhuber (2025), arXiv. <https://arxiv.org/abs/2505.00315>  
  Gives each head an expert-choice router that picks which tokens it attends to, yielding learnable content-based sparsity per head.  
  *Bearing on the thesis:* Combines expert-choice routing with per-head sparsity — heads become genuinely differentiated attenders rather than redundant copies.
- **Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation** ~ — Sangmin Bae, Yujin Kim, Reza Bayat, et al. (2025), arXiv (NeurIPS 2025 claim unconfirmed). <https://arxiv.org/abs/2507.10524>  
  Routes tokens to different numbers of passes through a shared recursive block, with recursion-aware KV caching.  
  *Bearing on the thesis:* Token-level adaptive depth over shared parameters; complements width-routing by making the depth axis plural too.
- **MoBA: Mixture of Block Attention for Long-Context LLMs** — Enzhe Lu, Jiezhong Qiu, et al. (Moonshot AI) (2025), arXiv (technical report). <https://arxiv.org/abs/2502.13189>  
  Partitions the context into blocks and applies MoE-style top-k gating so each query attends to a selected subset of blocks.  
  *Bearing on the thesis:* Applies the MoE routing principle directly to the attention span, and reports production deployment at long context.
- **MoM: Linear Sequence Modeling with Mixture-of-Memories** ~ — Jusen Du, Weigao Sun, Disen Lan, et al. (2025), arXiv. <https://arxiv.org/abs/2502.13685>  
  Routes tokens to multiple independent memory states in a linear-attention model instead of one compressed recurrent state.  
  *Bearing on the thesis:* Carries the plurality argument into the linear/recurrent regime: one state is a bottleneck, several routed states are not.
- **Native Sparse Attention: Hardware-Aligned and Natively Trainable Sparse Attention** `[HAND-VERIFIED]` — DeepSeek-AI (Jingyang Yuan, et al.) (2025), arXiv. <https://arxiv.org/abs/2502.11089> *(also listed above)*  
  Combines coarse token compression, fine-grained token selection and a sliding window in parallel branches, trainable end-to-end and hardware-aligned.  
  *Bearing on the thesis:* Strongest form of the heterogeneous thesis: three structurally different attention mechanisms run together and are gated per token.
- **Speed Always Wins: A Survey on Efficient Architectures for Large Language Models** ~ `[HAND-VERIFIED]` — Weigao Sun, et al. (2025), arXiv. <https://arxiv.org/abs/2508.09834>  
  Survey covering linear and sparse sequence modelling, efficient full attention, sparse MoE, hybrid architectures and diffusion LLMs.  
  *Bearing on the thesis:* Provides the taxonomy that situates routed attention among competing efficiency strategies; useful as the organising frame for this dimension.
- **The Sparse Frontier: Sparse Attention Trade-offs in Transformer LLMs** — Nawrot, Li, Huang, Ruder, Marchisio, Ponti (2025), arXiv. <https://arxiv.org/abs/2504.17768>  
  Large-scale controlled comparison of sparse attention patterns across model scales, sequence lengths and compression ratios.  
  *Bearing on the thesis:* Necessary complication: shows no single sparse pattern dominates and that gains are task- and length-dependent, disciplining the plural-attention claim.
- **UMoE: Unifying Attention and FFN with Shared Experts** ~ — Yuanhang Yang, Chaozheng Wang, Jing Li (2025), arXiv. <https://arxiv.org/abs/2505.07260>  
  Reformulates attention so that it and the feed-forward layer can draw on a single shared expert pool.  
  *Bearing on the thesis:* Collapses the attention/FFN distinction into one routed substrate — the strongest unification claim in this dimension.
- **Hymba: A Hybrid-head Architecture for Small Language Models** ~ `[HAND-VERIFIED]` — Xin Dong, et al. (NVIDIA) (2024), arXiv (ICLR 2025 claim unconfirmed). <https://arxiv.org/abs/2411.13676> *(also listed above)*  
  Runs softmax attention heads and state-space (Mamba) heads in parallel within the same layer, plus learnable meta-tokens.  
  *Bearing on the thesis:* Head plurality across *mechanism types*, not just parameters — the clearest heterogeneous-hybrid datapoint in the set.
- **JetMoE: Reaching Llama2 Performance with 0.1M Dollars** — Yikang Shen, et al. (2024), arXiv. <https://arxiv.org/abs/2404.07413>  
  Trains a sparse model applying MoE to both the feed-forward and the attention (mixture-of-attention-heads) sublayers at low cost.  
  *Bearing on the thesis:* Empirical demonstration that routed attention scales to a competitive full model, not just ablation-scale experiments.
- **Mixture-of-Depths: Dynamically allocating compute in transformer-based language models** — Raposo, Ritter, Richards, et al. (Google DeepMind) (2024), arXiv. <https://arxiv.org/abs/2404.02258>  
  Uses a per-block router with a fixed capacity to let only a subset of tokens enter each transformer block, others taking the residual path.  
  *Bearing on the thesis:* Extends routing from the width axis to the depth axis, showing uniform per-token compute is an arbitrary default.
- **MoA: Mixture of Sparse Attention for Automatic Large Language Model Compression** ~ `[HAND-VERIFIED]` — Tianyu Fu, Haofeng Huang, Xuefei Ning, et al. (2024), arXiv (retitle to 'Mixture of Attention Spans' and CoLM 2025 claim both unconfirmed). <https://arxiv.org/abs/2406.14909>  
  Automatically searches per-head, per-layer heterogeneous sliding-window spans rather than applying one uniform sparse pattern.  
  *Bearing on the thesis:* Direct empirical case that heads want *different* receptive fields — uniform sparsity underuses the head bank.
- **MoA: Mixture-of-Attention for Subject-Context Disentanglement in Personalized Image Generation** ~ — Kuan-Chieh Wang, Daniil Ostashev, Yuwei Fang, et al. (2024), SIGGRAPH Asia 2024 Conference Papers. <https://arxiv.org/abs/2404.11565>  
  Splits attention into a frozen prior branch and a personalization branch, with a router blending them per pixel.  
  *Bearing on the thesis:* Cross-domain support that routed plural attention disentangles competing objectives. CAUTION: acronym collision — this is diffusion image generation, unrelated to the LLM 'MoA' at entry 14; keep only if the survey wants cross-domain evidence.
- **MoEUT: Mixture-of-Experts Universal Transformers** ~ — Csordás, Irie, Schmidhuber, Potts, Manning (2024), arXiv (NeurIPS 2024 claim unconfirmed). <https://arxiv.org/abs/2405.16039>  
  Makes parameter-shared Universal Transformers compute-competitive by using MoE in both feed-forward and attention layers plus layer grouping.  
  *Bearing on the thesis:* Shows routing can recover the capacity that weight sharing removes, linking plural experts to recursive/shared-depth architectures.
- **MoH: Multi-Head Attention as Mixture-of-Head Attention** ~ `[HAND-VERIFIED]` — Peng Jin, Bo Zhu, Li Yuan, Shuicheng Yan (2024), arXiv (ICML 2025 claim unconfirmed). <https://arxiv.org/abs/2410.11842> *(also listed above)*  
  Reframes standard multi-head attention as a mixture of heads with learned per-token weighted routing plus shared always-on heads.  
  *Bearing on the thesis:* Argues the ordinary MHA sum is already a degenerate uniform mixture, and that making the mixture explicit and sparse strictly improves it.
- **Multi-Head Mixture-of-Experts** ~ — Xun Wu, Shaohan Huang, Wenhui Wang, Furu Wei (2024), arXiv (NeurIPS 2024 claim unconfirmed). <https://arxiv.org/abs/2404.15045>  
  Splits each token into sub-tokens routed to different experts in parallel, then re-merges, improving expert activation density.  
  *Bearing on the thesis:* Imports the multi-head decomposition idea into MoE routing, tightening the structural analogy between heads and experts.
- **Quadratic Gating Functions in Mixture of Experts: A Statistical Insight** ~ — Pedram Akbarian, Huy Nguyen, Xing Han, Nhat Ho (2024), arXiv (title given as v2 retitle of 'Quadratic Gating Mixture of Experts: Statistical Insights into Self-Attention'). <https://arxiv.org/abs/2410.11222>  
  Analyses quadratic gating in MoE and derives sample-efficiency/convergence results connecting it to self-attention.  
  *Bearing on the thesis:* Rare theoretical footing for the attention-as-mixture equivalence that most of this dimension asserts only architecturally.
- **Router-Tuning: A Simple and Effective Approach for Enabling Dynamic-Depth in Transformers** ~ — Shwai He, et al. (2024), arXiv (EMNLP 2025 claim unconfirmed). <https://arxiv.org/abs/2410.13184>  
  Fine-tunes only a lightweight router on a small dataset to enable dynamic-depth skipping of attention layers in a pretrained model.  
  *Bearing on the thesis:* Evidence that attention layers are conditionally skippable post hoc — many are not doing per-token-necessary work.
- **SeerAttention: Learning Intrinsic Sparse Attention in Your LLMs** ~ — Yizhao Gao, et al. (Microsoft Research) (2024), arXiv. <https://arxiv.org/abs/2410.13276>  
  Learns a lightweight gate that predicts block-level attention sparsity intrinsic to the model, rather than imposing a handcrafted pattern.  
  *Bearing on the thesis:* Supports the claim that useful sparsity structure is already latent in trained attention and can be routed to explicitly.
- **SwitchHead: Accelerating Transformers with Mixture-of-Experts Attention** ~ — Csordás, Piękos, Irie, Schmidhuber (2024), NeurIPS 2024 (venue unconfirmed). <https://arxiv.org/abs/2312.07987>  
  Applies MoE to the value and output projections of attention, cutting the number of attention matrices computed while matching dense baselines.  
  *Bearing on the thesis:* Shows plurality can be introduced inside the attention projections rather than at the head level, decoupling head count from compute.
- **CoLT5: Faster Long-Range Transformers with Conditional Computation** — Ainslie, Lei, de Jong, et al. (2023), EMNLP 2023. <https://arxiv.org/abs/2303.09752>  
  Routes a small subset of important tokens through heavy attention and feed-forward branches while all tokens pass through light branches.  
  *Bearing on the thesis:* Heterogeneous attention by token importance — a single uniform attention budget is shown to be wasteful on long inputs.
- **Mixture of Attention Heads: Selecting Attention Heads Per Token** — Xiaofeng Zhang, Yikang Shen, Zeyu Huang, et al. (2022), EMNLP 2022, pp. 4150-4162. <https://arxiv.org/abs/2210.05144> *(also listed above)*  
  Treats attention heads as experts and routes each token to a sparse subset of them via a learned gate.  
  *Bearing on the thesis:* Direct statement of the plural-attention thesis: heads are not a fixed parallel bank but a pool from which each token selects.
- **Mixture-of-Experts with Expert Choice Routing** — Yanqi Zhou, Tao Lei, Hanxiao Liu, et al. (2022), NeurIPS 2022. <https://arxiv.org/abs/2202.09368>  
  Inverts MoE routing so experts select their top-k tokens rather than tokens selecting experts, giving exact load balance without auxiliary losses.  
  *Bearing on the thesis:* Supplies the routing primitive later reused inside attention (notably MoSA); shows the token-to-expert direction is a design choice, not a given.
- **Efficient Content-Based Sparse Attention with Routing Transformers** ~ — Roy, Saffar, Vaswani, Grangier (2021), TACL 2021, 9:53-68. <https://arxiv.org/abs/2003.05997>  
  Learns content-based sparse attention by online k-means clustering of queries and keys, so each query attends only within its routed cluster.  
  *Bearing on the thesis:* Earliest clean instance of routing *within* attention rather than around it — attention itself becomes a set of content-selected sub-problems.
- **Analyzing Multi-Head Self-Attention: Specialized Heads Do the Heavy Lifting, the Rest Can Be Pruned** ~ — Voita, Talbot, Moiseev, Sennrich, Titov (2019), ACL 2019. <https://arxiv.org/abs/1905.09418> *(also listed above)*  
  Identifies interpretable specialized head roles (positional, syntactic, rare-token) and prunes the remainder via a gated objective.  
  *Bearing on the thesis:* Establishes that heads spontaneously specialize — the empirical basis for treating them as an expert pool worth routing over.
- **Are Sixteen Heads Really Better than One?** ~ — Michel, Levy, Neubig (2019), NeurIPS 2019. <https://arxiv.org/abs/1905.10650> *(also listed above)*  
  Shows large fractions of attention heads can be pruned at test time with little performance loss.  
  *Bearing on the thesis:* The original evidence that uniform head plurality is largely redundant — the problem that routing later tries to solve.
- **Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer** — Shazeer, Mirhoseini, Maziarz, et al. (2017), ICLR 2017 / arXiv. <https://arxiv.org/abs/1701.06538>  
  Introduces the sparsely-gated MoE layer with top-k noisy gating and load-balancing losses, scaling to thousands of experts with near-constant per-token compute.  
  *Bearing on the thesis:* The foundational conditional-computation result the whole routed-attention line builds on: capacity can be plural and only sparsely engaged per token.


## 4. Hybrid architectures that run qualitatively different sequence-mixing operators together (attention + SSM/linear-recurrence/sliding-window), inter-layer and intra-layer, and the empirical studies of optimal attention:recurrence ratios

*Verification: metadata cross-checked against GitHub-hosted arXiv mirrors, `.bib` files and author repos.*


*Dropped as unverifiable (1):* No paper was dropped — all 28 candidate entries were confirmed to exist with the claimed arXiv IDs. One entry was restru


- **A Provable Expressiveness Hierarchy in Hybrid Linear-Full Attention** — Xiaowei Ye, Xiaoyu He, Chao Liao, Chen Wu, Pinyan Lu (2026), arXiv (cs.CC / cs.LG). <https://arxiv.org/abs/2602.01763>  
  Establishes the first provable separation between hybrid and full attention: for sequential function composition, an (L+1)-layer full-attention network suffices, whereas any hybrid interleaving L-1 full-attention layers with up to 2^(3L^2) linear-attention layers cannot solve it. Applies to any recurrence-expressible linear attention including Mamba and DeltaNet.  
  *Bearing on the thesis:* The most serious theoretical challenge to the thesis: adding arbitrarily many linear-attention layers cannot substitute for full-attention depth on multi-step reasoning. Plurality buys efficiency and recall, not unbounded expressivity.
- **Hybrid Associative Memories** — Leon Lufkin, Tomás Figliolia, Beren Millidge, Kamesh Krishnamurthy (2026), arXiv (cs.LG / cs.AI). <https://arxiv.org/abs/2603.22325>  
  Proposes the Hybrid Associative Memory (HAM) layer, where an RNN compresses the whole sequence and attention stores only what the RNN finds hard to predict, giving data-dependent KV-cache growth controlled by a single continuous threshold with a smooth loss/cache tradeoff.  
  *Bearing on the thesis:* Refines the thesis from static ratios to learned, content-dependent allocation: the attention budget is decided per token by predictive difficulty rather than fixed at design time.
- **Rethinking the Role of Efficient Attention in Hybrid Architectures** `[HAND-VERIFIED]` — Ziqing Qiao, Yinuo Xu, Chaojun Xiao et al. (Tsinghua / OpenBMB) (2026), arXiv (cs.CL). <https://arxiv.org/abs/2606.15378>  
  Three-part analysis of hybrids: efficient-attention design mainly controls how fast long-context ability emerges (hybrids converge to comparable performance given enough training); long-range retrieval is carried by full attention while efficient attention acts as an optimization prior; and applying NoPE only to full-attention layers of a small-window SWA hybrid substantially improves long-context performance.  
  *Bearing on the thesis:* Substantially complicates the thesis. It reframes the second mixer as shaping the optimization trajectory rather than adding capability, and identifies 'Large-Window Laziness' where bigger SWA windows delay retrieval-head formation.
- **Zamba2-VL Technical Report** ~ — Hassan Shapourian, Kasra Hejazi, Olabode M. Sule, Beren Millidge (Zyphra) (2026), arXiv. <https://arxiv.org/abs/2606.00390>  
  Extends the Zamba2 hybrid Mamba2-plus-transformer backbone to vision-language modeling, reporting competitive results against Molmo2, Qwen3-VL and InternVL3.5 with large time-to-first-token gains.  
  *Bearing on the thesis:* Evidence that the plural-mixer design transfers beyond text to multimodal settings, where long visual token sequences make the attention/SSM division of labor especially favorable.
- **A Systematic Analysis of Hybrid Linear Attention** — Dustin Wang, Rui-Jie Zhu, Steven Abreu et al. (2025), arXiv (cs.CL). <https://arxiv.org/abs/2507.06457>  
  Trains 72 models at 340M and 1.3B across six linear-attention variants and five linear-to-full ratios; finds standalone quality does not predict hybrid quality, language modeling is flat across ratios but RULER recall nearly doubles from 24:1 to 3:1, and recommends gated hierarchical backbones at 3:1-6:1.  
  *Bearing on the thesis:* The most decision-relevant empirical entry, and it complicates naive versions of the thesis: which mixer you pair with attention cannot be inferred from how good that mixer is alone.
- **Blending Complementary Memory Systems in Hybrid Quadratic-Linear Transformers** — Kazuki Irie, Morris Yau, Samuel J. Gershman (2025), arXiv (cs.LG); reported NeurIPS 2025. <https://arxiv.org/abs/2506.00744>  
  Studies how to blend fast-weight linear-attention memory with standard quadratic attention memory within hybrid transformers, treating the two as complementary memory systems rather than an efficiency compromise.  
  *Bearing on the thesis:* Directly argues the thesis's mechanism claim: the value of hybridization is complementary memory function, not just FLOP reduction. Official code at github.com/kazuki-irie/hybrid-memory.
- **Every Attention Matters: An Efficient Hybrid Architecture for Long-Context Reasoning** — Ling Team — Bin Han, Caizhi Tang, Chen Liang et al. (Ant Group) (2025), arXiv (cs.CL). <https://arxiv.org/abs/2510.19338>  
  Technical report for the Ring-linear series (Ring-mini-linear-2.0 at 16B/957M active, Ring-flash-linear-2.0 at 104B/6.1B active) integrating linear and softmax attention; systematically searches the ratio between mechanisms and reports ~10x inference cost reduction versus a 32B dense model.  
  *Bearing on the thesis:* Supports the thesis and adds the RL-stability angle: the hybrid ratio was chosen by systematic exploration, and operator alignment between training and inference engines is what makes the plural design trainable at scale.
- **Falcon-H1: A Family of Hybrid-Head Language Models Redefining Efficiency and Performance** — Jingwei Zuo, Maksim Velikanov, Ilyas Chahed et al. (TII) (2025), arXiv (cs.CL). <https://arxiv.org/abs/2507.22448>  
  Family from 0.5B to 34B running attention and Mamba2 heads in parallel within each layer, with the head ratio, channel allocation and training recipe systematically ablated; strong multilingual and long-context results.  
  *Bearing on the thesis:* Together with Hymba, the main scaled evidence for intra-layer (parallel-head) rather than inter-layer plurality, and it treats the attention/SSM channel split as a first-class capacity-allocation decision.
- **Hybrid Architectures for Language Models: Systematic Analysis and Design Insights** — Sangmin Bae, Bilge Acun, Haroun Habeeb et al. (FAIR at Meta / KAIST AI) (2025), arXiv (cs.CL). <https://arxiv.org/abs/2510.04800>  
  Head-to-head comparison of inter-layer (sequential) versus intra-layer (parallel) hybridization of Transformer and Mamba primitives at 1B scale, covering quality, long context and efficiency; intra-layer gives the best quality-efficiency tradeoff (up to +2.9% few-shot at fixed FLOPs), and ~1:5 Transformer:Mamba is recommended for inter-layer.  
  *Bearing on the thesis:* The taxonomy paper the dimension needs: it makes 'in parallel' versus 'in sequence' the explicit independent variable and finds parallel wins, which is the sharpest form of the plural-attention thesis.
- **Kimi Linear: An Expressive, Efficient Attention Architecture** — Kimi Team (Moonshot AI) (2025), arXiv (cs.CL). <https://arxiv.org/abs/2510.26692>  
  Introduces Kimi Delta Attention (KDA), a finer-grained gated extension of Gated DeltaNet with a DPLR-based chunkwise kernel, layered in a 3:1 hybrid with Multi-Head Latent Attention; 48B/3B-active model beats full MLA on all tasks with 75% less KV cache and up to 6x decode throughput at 1M context.  
  *Bearing on the thesis:* The strongest form of the thesis to date: the hybrid does not merely approach full attention under an efficiency budget, it outperforms it under fair comparison, including in RL scaling regimes.
- **MiniMax-01: Scaling Foundation Models with Lightning Attention** — MiniMax Team (corporate authorship) (2025), arXiv (cs.CL). <https://arxiv.org/abs/2501.08313>  
  456B-parameter MoE (45.9B active) that interleaves lightning (linear) attention with periodic softmax attention at a 7:1 ratio, training and serving 1M-token context.  
  *Bearing on the thesis:* Frontier-scale confirmation that a sparse residue of softmax attention amid linear-attention layers is the operating point, and that the ratio itself is a deliberately tuned hyperparameter.
- **Nemotron-H: A Family of Accurate and Efficient Hybrid Mamba-Transformer Models** — NVIDIA (Nemotron-H team) (2025), arXiv (cs.CL). <https://arxiv.org/abs/2504.03624>  
  8B/47B/56B models replacing most self-attention with Mamba2 layers at a fixed interleaving ratio, achieving comparable accuracy to same-size Transformers at up to 3x faster inference, plus an FP8 training recipe and compression to 47B.  
  *Bearing on the thesis:* Production-grade demonstration that the hybrid ratio is a stable, transferable recipe across a whole model family rather than a per-model tuning artifact.
- **RWKV-7 "Goose" with Expressive Dynamic State Evolution** — Bo Peng, Ruichong Zhang, Daniel Goldstein et al. (RWKV project) (2025), arXiv (cs.CL). <https://arxiv.org/abs/2503.14456>  
  Generalizes the delta rule with vector-valued gating and in-context learning rates, giving a linear-time RNN that provably recognizes all regular languages and exceeds TC0 in expressivity, with SOTA multilingual results at 3B.  
  *Bearing on the thesis:* Complicates the thesis from the other direction: a sufficiently expressive single recurrent mixer closes part of the state-tracking gap that motivated hybridization, though not the unbounded-recall gap.
- **RWKV-X: A Linear Complexity Hybrid Language Model** — Haowen Hou, Zhiyi Huang, Kaifeng Tan, Rongchang Lu, Fei Richard Yu (2025), arXiv (cs.CL). <https://arxiv.org/abs/2504.21463>  
  Combines RWKV-7 blocks for short-range modeling with a sparse (block-selection plus sliding-window) attention mechanism for long-range context, keeping linear training and constant-time decoding; near-perfect 64K passkey retrieval and stable decoding to 1M tokens.  
  *Bearing on the thesis:* Important refinement: the second mixer need not be quadratic. Sparse attention supplies the eidetic-recall role while preserving linear complexity, so the hybrid's cost argument no longer depends on a small attention budget.
- **Understanding and Enhancing Mamba-Transformer Hybrids for Memory Recall and Language Modeling** — Hyunji Lee, Wenhao Yu, Hongming Zhang et al. (2025), BabyLM Workshop (ACL Anthology 2025.babylm-main.27); arXiv 2510.26912. <https://arxiv.org/abs/2510.26912>  
  Analyzes sequential versus parallel integration of SSM and attention layers through a memory-utilization lens: sequential hybrids are better on short contexts, parallel hybrids on long contexts, and cross-attention-combined parallel hybrids are best overall; adds paraphrase-augmented continual training that beats architectural recall fixes.  
  *Bearing on the thesis:* Directly interrogates the 'in parallel' claim and qualifies it by context length, then shows a data-side intervention can substitute for architectural plurality — a genuine complication for the thesis.
- **An Empirical Study of Mamba-based Language Models** — Roger Waleffe, Wonmin Byeon, Duncan Riach et al. (NVIDIA) (2024), arXiv (cs.LG). <https://arxiv.org/abs/2406.07887>  
  Trains 8B-parameter Mamba, Mamba-2 and Transformer models on identical 3.5T-token data, finding pure SSMs lag on in-context learning and long-context recall while an 8B Mamba-2-Hybrid (with ~8% attention layers) exceeds the Transformer on all 12 tasks evaluated.  
  *Bearing on the thesis:* The cleanest controlled evidence for the thesis: same data, same scale, and the hybrid beats both pure architectures. Also pins down where the SSM deficit lives (copying, in-context learning).
- **B'MOJO: Hybrid State Space Realizations of Foundation Models with Eidetic and Fading Memory** — Luca Zancato, Arjun Seshadri, Yonatan Dukler et al. (AWS AI Labs) (2024), arXiv (cs.LG). <https://arxiv.org/abs/2407.06324>  
  Uses stochastic realization theory to build a module that natively combines eidetic memory (in-context and in-storage) with fading memory (in-state), showing Transformers, Mamba and Jamba are special cases; outperforms both on associative recall and extrapolates 4x beyond training length.  
  *Bearing on the thesis:* The strongest theoretical framing of the thesis: makes the eidetic/fading memory split the organizing principle and treats existing pure and hybrid architectures as points in one parameterized family.
- **Griffin: Mixing Gated Linear Recurrences with Local Attention for Efficient Language Models** — Soham De, Samuel L. Smith, Anushan Fernando et al. (Google DeepMind) (2024), arXiv (cs.LG). <https://arxiv.org/abs/2402.19427>  
  Introduces Hawk (pure gated linear recurrence, RG-LRU) and Griffin, which interleaves RG-LRU recurrent blocks with local (sliding-window) attention, matching Llama-2 quality on far fewer tokens with better throughput at long context.  
  *Bearing on the thesis:* Canonical instance of the plural-mixer thesis: a fixed-size recurrent state handles bulk sequence mixing while a small budget of local attention supplies precise recent-token access. Neither mixer alone reaches the hybrid's quality/efficiency point.
- **Hymba: A Hybrid-head Architecture for Small Language Models** `[HAND-VERIFIED]` — Xin Dong, Yonggan Fu, Shizhe Diao et al. (NVIDIA) (2024), arXiv (cs.CL); reported ICLR 2025 — venue not verified. <https://arxiv.org/abs/2411.13676> *(also listed above)*  
  Runs attention heads and SSM heads in parallel within the same layer (not alternating layers), adds learnable meta tokens, cross-layer KV sharing and partial sliding-window attention; Hymba-1.5B beats all sub-2B public models with 11.67x smaller cache.  
  *Bearing on the thesis:* The most literal instance of 'attention + other mixers in parallel'. Attention heads give high-resolution recall and SSM heads give context summarization inside a single fused layer, so the two mixers see identical input rather than composed representations.
- **Jamba-1.5: Hybrid Transformer-Mamba Models at Scale** — Jamba Team — Barak Lenz, Alan Arazi, Amir Bergman et al. (AI21 Labs) (2024), arXiv (cs.CL). <https://arxiv.org/abs/2408.12570>  
  Scales the Jamba hybrid to 94B active / 398B total parameters with a new ExpertsInt8 quantization scheme, sustaining 256K context on a single 8-GPU node.  
  *Bearing on the thesis:* Extends the scale evidence for hybrids by roughly an order of magnitude over Jamba, showing the attention/SSM ratio does not need rebalancing away as models grow.
- **Jamba: A Hybrid Transformer-Mamba Language Model** — Opher Lieber, Barak Lenz, Hofit Bata et al. (AI21 Labs) (2024), arXiv (cs.CL); ICLR 2025 claim not verified. <https://arxiv.org/abs/2403.19887>  
  First large-scale released hybrid: interleaves Transformer and Mamba layers with MoE, giving a 52B-parameter (12B active) model with 256K context and a drastically smaller KV cache.  
  *Bearing on the thesis:* Demonstrates the thesis holds at production scale, not just in controlled ablations, and that the attention:SSM layer ratio is an explicit, tunable architectural knob.
- **Mechanistic Design and Scaling of Hybrid Architectures** — Michael Poli, Armin W. Thomas, Eric Nguyen et al. (2024), arXiv (cs.LG); reported ICML 2024 (PMLR v235) — venue not verified. <https://arxiv.org/abs/2403.17844>  
  Proposes mechanistic architecture design: cheap synthetic probe tasks that predict scaling-law quality, then uses them to search over striped/hybrid combinations of attention, recurrences and convolutions at scale.  
  *Bearing on the thesis:* Methodological backbone for the thesis. Rather than asserting that mixing helps, it shows hybrid designs are systematically discoverable and that mixer composition is the design variable that predicts scaling behavior.
- **Repeat After Me: Transformers are Better than State Space Models at Copying** — Samy Jelassi, David Brandfonbrener, Sham M. Kakade, Eran Malach (2024), arXiv (cs.LG); reported ICML 2024 — venue not verified. <https://arxiv.org/abs/2402.01032> *(also listed above)*  
  Proves and empirically demonstrates that fixed-state-size sequence models cannot copy long strings, while two-layer transformers can, with large generalization gaps on copying and retrieval tasks.  
  *Bearing on the thesis:* Supplies the negative half of the thesis: a separation result showing the recurrent/SSM mixer has a capability ceiling attention does not. This is the theoretical reason hybrids retain some full attention rather than being pure SSMs.
- **Samba: Simple Hybrid State Space Models for Efficient Unlimited Context Language Modeling** — Liliang Ren, Yang Liu, Yadong Lu et al. (Microsoft) (2024), ICLR 2025; arXiv 2406.07522. <https://arxiv.org/abs/2406.07522>  
  Layer-wise interleaving of Mamba with sliding-window attention, trained at 3.8B parameters; extrapolates to 1M-token context with linear-time decoding and large throughput gains over full-attention baselines.  
  *Bearing on the thesis:* Shows the two mixers need not be attention-global plus SSM: local attention plus selective SSM already covers both precise short-range and compressed long-range roles.
- **Simple linear attention language models balance the recall-throughput tradeoff** — Simran Arora, Sabri Eyuboglu, Michael Zhang et al. (Stanford HazyResearch) (2024), arXiv (cs.CL); v2 Mar 2025. <https://arxiv.org/abs/2402.18668>  
  Identifies a state-size vs. recall tradeoff across architectures and proposes BASED, combining linear attention with sliding-window attention so the window size and feature dimension dial position on the recall-memory Pareto frontier.  
  *Bearing on the thesis:* Strong support: makes the plural-attention argument quantitative. A single mixer sits at one point on the recall/throughput frontier; combining two lets you traverse it. The tradeoff is presented as intrinsic, not an artifact of training.
- **The Zamba2 Suite: Technical Report** — Paolo Glorioso, Quentin Anthony, Yury Tokpanov et al. (Zyphra) (2024), arXiv (cs.LG). <https://arxiv.org/abs/2411.15242>  
  Documents the Zamba2 family (1.2B, 2.7B, 7B): Mamba2 backbone with shared attention blocks plus LoRA-adapted shared layers, reaching state-of-the-art small-model quality with low latency and memory.  
  *Bearing on the thesis:* The scaled successor to Zamba, showing the shared-attention-over-SSM recipe is stable across model sizes. Replaces the original entry's non-archival blog citation with the actual technical report.
- **Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality** — Tri Dao, Albert Gu (2024), ICML 2024; arXiv 2405.21060. <https://arxiv.org/abs/2405.21060>  
  Establishes structured state space duality (SSD), a theoretical framework connecting SSMs and attention variants through structured semiseparable matrices, and derives Mamba-2 with much faster training.  
  *Bearing on the thesis:* Complicates the thesis productively. If attention and SSMs are two faces of one algebraic family, 'plural attention' is less about combining alien mechanisms and more about spanning a spectrum of structured mixing matrices.
- **You Only Cache Once: Decoder-Decoder Architectures for Language Models** — Yutao Sun, Li Dong, Yi Zhu et al. (Microsoft Research) (2024), arXiv (cs.CL). <https://arxiv.org/abs/2405.05254>  
  YOCO splits the model into a self-decoder using efficient gated retention/sliding-window attention and a cross-decoder that reuses a single global KV cache, cutting memory and prefill latency substantially.  
  *Bearing on the thesis:* A structurally different way to be plural: instead of alternating mixers layer-by-layer, it partitions the network into two functional halves with different mixing and caching regimes.
- **Zamba: A Compact 7B SSM Hybrid Model** — Paolo Glorioso, Quentin Anthony, Yury Tokpanov et al. (Zyphra) (2024), arXiv (cs.LG). <https://arxiv.org/abs/2405.16712>  
  A 7B Mamba backbone with a single shared global attention block applied at regular intervals via parameter sharing, achieving competitive quality at low inference memory cost.  
  *Bearing on the thesis:* Sharpens the thesis toward a minimal claim: a very small amount of attention, even one shared block reused across depth, suffices to recover what the SSM backbone lacks.


## 5. Attention mechanisms that use more than one attention map, or change the softmax itself (differential / multi-map / normalizer-surgery attention)

*Verification: **not externally verified** — collected from model knowledge; arXiv/scholarly hosts were blocked and the search budget was exhausted.*


*Dropped as unverifiable (4):* Cog Attention (attention with negative weights) — REMOVED. Candidate supplied no title, no authors and only an arxiv.org; Scalable-Softmax Is Superior for Attention (SSMax) — REMOVED. Candidate self-flagged title, author (Ken M. Nakanishi) an; Softpick: rectified-softmax attention without sinks or massive activations — REMOVED. Candidate self-flagged title and a; Physics of Language Models, Part 4.1: Architecture Design and the Magic of Canon Layers — REMOVED. Candidate self-flagge


- **Forgetting Transformer: Softmax Attention with a Forget Gate** ?? — Lin, Nikishin, He, Courville (2025), ICLR 2025 claimed (arXiv Mar 2025) — venue UNVERIFIED. <https://arxiv.org/abs/2503.02130>  
  Adds a data-dependent forget gate that down-weights attention logits by distance, importing recurrent gating into softmax attention.  
  *Bearing on the thesis:* Hybrid of gated-recurrent and attention inductive biases; modulates a single map rather than adding a second one.
- **Gated Attention for Large Language Models: Non-linearity, Sparsity, and Attention-Sink-Free** ~ `[HAND-VERIFIED]` — Qiu et al. (Qwen team, Alibaba) (2025), arXiv preprint (May 2025). <https://arxiv.org/abs/2505.06708>  
  Systematically studies gating placements in attention and shows a head-specific sigmoid gate after SDPA adds non-linearity, induces sparsity and eliminates attention sinks.  
  *Bearing on the thesis:* Large-scale empirical confirmation that the forced-allocation property of a single softmax is removable, and that removing it helps.
- **Multi-Token Attention** ~ — Golovneva, Wang, Weston, Sukhbaatar (Meta AI) (2025), arXiv preprint (Apr 2025). <https://arxiv.org/abs/2504.00927>  
  Applies convolutions over the query, key and head dimensions of attention logits so weights depend on multiple neighbouring tokens and heads at once.  
  *Bearing on the thesis:* Directly multi-map: attention is computed by mixing across heads and positions instead of independent single-query-single-key scores.
- **Native Sparse Attention: Hardware-Aligned and Natively Trainable Sparse Attention** ~ `[HAND-VERIFIED]` — Yuan et al. (DeepSeek-AI) (2025), arXiv preprint (Feb 2025); ACL 2025 and best-paper status UNVERIFIED. <https://arxiv.org/abs/2502.11089> *(also listed above)*  
  Combines three parallel attention branches — coarse token compression, fine-grained selection and a sliding window — in a hardware-aligned, end-to-end trainable design.  
  *Bearing on the thesis:* A genuinely heterogeneous multi-branch attention: several structurally different maps composed per head rather than one map reshaped.
- **Differential Transformer** ~ `[HAND-VERIFIED]` — Ye, Dong, Xia, Sun, Zhu, Huang, Wei (Microsoft Research) (2024), arXiv preprint (Oct 2024); ICLR 2025 (and oral status) claimed but UNVERIFIED. <https://arxiv.org/abs/2410.05258> *(also listed above)*  
  Computes two separate softmax attention maps per head and takes their weighted difference, cancelling common-mode attention noise.  
  *Bearing on the thesis:* The central citation for this dimension: an explicitly plural, differential, contrastive attention operator, with claimed gains on long-context retrieval, in-context learning and activation-outlier reduction.
- **Efficient Streaming Language Models with Attention Sinks** ~ — Xiao, Tian, Chen, Han, Lewis (2024), ICLR 2024 (arXiv Sept 2023) — venue unverified. <https://arxiv.org/abs/2309.17453>  
  Identifies attention sinks (mass dumped on initial tokens) and exploits them for streaming inference with windowed KV cache.  
  *Bearing on the thesis:* The canonical empirical artefact of softmax normalisation: attention must sum to one, so models manufacture a dump site.
- **Selective Attention Improves Transformer** ?? — Leviathan, Kalman, Matias (Google Research) (2024), arXiv preprint (Oct 2024); ICLR 2025 claimed but UNVERIFIED. <https://arxiv.org/abs/2410.02703>  
  Lets tokens mask out earlier tokens via a learned parameter-free selection term subtracted from the attention logits.  
  *Bearing on the thesis:* A subtractive correction to a single map — the closest neighbour to differential attention, reached without a second full map.
- **Theory, Analysis, and Best Practices for Sigmoid Self-Attention** ~ — Ramapuram, Danieli, Dhekane et al. (Apple) (2024), arXiv preprint (Sept 2024). <https://arxiv.org/abs/2409.04431>  
  Analyses elementwise sigmoid attention, proves universal-approximation properties, and gives stability recipes plus a FlashSigmoid kernel.  
  *Bearing on the thesis:* Shows per-key independent gating is a viable replacement for competitive softmax normalisation across heads.
- **softmax is not enough (for sharp out-of-distribution)** ~ — Veličković, Perivolaropoulos, Barbero, Pascanu (Google DeepMind) (2024), arXiv preprint (Oct 2024). <https://arxiv.org/abs/2410.01104>  
  Proves softmax attention must disperse as the number of items grows, so sharp selection cannot generalise out of distribution; proposes adaptive temperature.  
  *Bearing on the thesis:* The sharpest theoretical statement of the single-softmax limit and a key motivation for differential and length-scaled alternatives.
- **Attention Is Off By One** ~ — Evan Miller (2023), Blog post, evanmiller.org (not peer reviewed). <https://www.evanmiller.org/attention-is-off-by-one.html>  
  Proposes softmax1 (adding one to the denominator) so attention heads can output near-zero and abstain.  
  *Bearing on the thesis:* Widely cited informal statement of the abstention problem; note it is a blog post, so cite it as commentary, never as a peer-reviewed result.
- **Quantizable Transformers: Removing Outliers by Helping Attention Heads Do Nothing** ~ — Bondarenko, Nagel, Blankevoort (Qualcomm) (2023), NeurIPS 2023. <https://arxiv.org/abs/2306.12929>  
  Traces activation outliers to heads forced to attend somewhere by softmax, and proposes clipped softmax and gated attention as fixes.  
  *Bearing on the thesis:* Strong limit-of-single-attention evidence: softmax's forced normalisation to one creates a no-op problem with measurable downstream cost.
- **Replacing Softmax with ReLU in Vision Transformers** ~ — Wortsman, Lee, Gilmer, Kornblith (Google DeepMind) (2023), arXiv preprint. <https://arxiv.org/abs/2309.08586>  
  Shows ReLU attention divided by sequence length can match softmax attention scaling behaviour in ViTs.  
  *Bearing on the thesis:* Removes the probability-simplex constraint entirely, permitting non-normalised and unbounded attention weights.
- **Stabilizing Transformer Training by Preventing Attention Entropy Collapse** ~ — Zhai, Likhomanenko, Littwin et al. (Apple) (2023), ICML 2023. <https://arxiv.org/abs/2303.06296> *(also listed above)*  
  Identifies entropy collapse of attention maps as a training-instability signature and proposes sigma-Reparam spectral reparameterisation.  
  *Bearing on the thesis:* Empirical pathology of the single softmax map — it degenerates toward peaked, low-entropy distributions and must be actively regularised.
- **Attention Is Not All You Need: Pure Attention Loses Rank Doubly Exponentially with Depth** ~ — Dong, Cordonnier, Loukas (2021), ICML 2021. <https://arxiv.org/abs/2103.03404> *(also listed above)*  
  Proves that self-attention without skip connections or MLPs converges doubly exponentially fast to a rank-1 token-uniform matrix.  
  *Bearing on the thesis:* Theoretical limit of single-map attention: the stacked softmax operator collapses on its own and needs counteracting structure.
- **RealFormer: Transformer Likes Residual Attention** ~ — He, Ravula, Kanagal, Ainslie (2021), Findings of ACL 2021 (arXiv Dec 2020). <https://arxiv.org/abs/2012.11747>  
  Adds a residual connection on raw attention logits across layers, so each layer refines the previous layer's attention map.  
  *Bearing on the thesis:* Multi-map composition along depth rather than width: attention maps are combined additively instead of recomputed independently.
- **Multi-Head Attention: Collaborate Instead of Concatenate** ~ — Cordonnier, Loukas, Jaggi (2020), arXiv preprint. <https://arxiv.org/abs/2006.16362> *(also listed above)*  
  Shows heads learn redundant projections and proposes a collaborative reparameterisation with shared, mixed key/query subspaces.  
  *Bearing on the thesis:* Complicates the naive plural thesis: more heads do not automatically mean more distinct maps: redundancy must be designed against.
- **Talking-Heads Attention** ~ — Shazeer, Lan, Cheng, Ding, Hou (2020), arXiv preprint. <https://arxiv.org/abs/2003.02436> *(also listed above)*  
  Inserts learned linear projections across the head dimension before and after the softmax, letting heads exchange information.  
  *Bearing on the thesis:* Core multi-map result: mixing attention logits across heads outperforms independent heads, showing single-map-per-head is suboptimal.
- **Adaptively Sparse Transformers** ~ — Correia, Niculae, Martins (2019), EMNLP-IJCNLP 2019. <https://arxiv.org/abs/1909.00015>  
  Learns the entmax sparsity parameter alpha per attention head, so different heads adopt different densities.  
  *Bearing on the thesis:* Direct evidence for plural attention: heads specialise when allowed to differ in their normalisation, rather than sharing one softmax regime.
- **Sparse Sequence-to-Sequence Models** ~ — Peters, Niculae, Martins (2019), ACL 2019. <https://arxiv.org/abs/1905.05702>  
  Generalises softmax/sparsemax via the alpha-entmax family, giving a tunable sparsity parameter for attention and output layers.  
  *Bearing on the thesis:* Provides the continuum between dense and sparse maps that later per-head heterogeneous schemes parameterise.
- **Attention Is All You Need** — Vaswani, Shazeer, Parmar et al. (2017), NeurIPS 2017 (NIPS 2017). <https://arxiv.org/abs/1706.03762> *(also listed above)*  
  Introduces the Transformer, replacing recurrence with scaled dot-product multi-head self-attention.  
  *Bearing on the thesis:* Origin of the multi-head design: attention is already plural at the head level, but every head shares one softmax normalisation, which is the constraint later differential and multi-map work attacks.
- **From Softmax to Sparsemax: A Sparse Model of Attention and Multi-Label Classification** — Martins, Astudillo (2016), ICML 2016. <https://arxiv.org/abs/1602.02068>  
  Replaces softmax with sparsemax, a Euclidean projection onto the simplex that can assign exactly zero probability.  
  *Bearing on the thesis:* First principled demonstration that softmax's strictly-positive support is a design choice, not a necessity — the enabling move for zeroing-out and subtractive attention schemes.
- **Neural Machine Translation by Jointly Learning to Align and Translate** — Bahdanau, Cho, Bengio (2015), ICLR 2015 (arXiv Sept 2014). <https://arxiv.org/abs/1409.0473>  
  Introduces additive/content-based attention as a learned soft alignment for encoder-decoder NMT.  
  *Bearing on the thesis:* The single-softmax-map formulation that the whole plural-attention literature inherits and later contests.


## 6. Architectures that combine several distinct attention patterns in one model (composite sparse attention, multi-axis / multi-scale / multi-branch attention, and 2025-2026 trainable sparse attention)

*Verification: metadata cross-checked against GitHub-hosted arXiv mirrors, `.bib` files and author repos.*


- **Attend Locally, Remember Linearly: Linear Attention as Cross-Frame Memory for Autoregressive Video Diffusion** — Kunyang Li, Mubarak Shah, Yuzhang Shang (2026), arXiv:2605.16579. <https://arxiv.org/abs/2605.16579>  
  ARL2 splits self-attention into an intra-frame softmax branch for spatial detail and an inter-frame gated recurrent linear branch holding a fixed-size streaming state, converting a pretrained autoregressive video diffusion model into a hybrid via two-stage training; with 75% of layers replaced it reports up to 2.26x speedup and 54% memory reduction.  
  *Bearing on the thesis:* Axis-aligned mechanism plurality: the spatial axis keeps quadratic softmax while the temporal axis becomes a recurrent linear state, on the argument that the two axes have genuinely different memory requirements. A strong recent instance of the multi-axis thesis outside language modelling.
- **DeepSeek-V3.2-Exp: Boosting Long-Context Efficiency with DeepSeek Sparse Attention** ~ — DeepSeek-AI (2025), Technical report released with the model (GitHub, Sept 2025). <https://github.com/deepseek-ai/DeepSeek-V3.2-Exp>  
  Introduces DeepSeek Sparse Attention (DSA), built on a lightning indexer that scores and selects tokens for fine-grained sparse attention, deployed in a production frontier model.  
  *Bearing on the thesis:* The strongest deployment evidence that composite sparse attention is production-viable at frontier scale, not merely a research efficiency trick. Repo existence and exact title confirmed via the official repository and its BibTeX block; no arXiv ID exists, so cite the technical report.
- **Hardware-aligned Hierarchical Sparse Attention for Efficient Long-term Memory Access** — Xiang Hu, Jiaqi Leng, Jun Zhao et al. (2025), NeurIPS 2025 (arXiv:2504.16795). <https://arxiv.org/abs/2504.16795>  
  Hierarchical Sparse Attention gives RNNs long-range random access via two-level chunk-then-token retrieval with hardware-aligned kernels, letting a Mamba-based model retrieve any historical token while keeping linear cost.  
  *Bearing on the thesis:* Hierarchy used as the mechanism for random access rather than for efficiency alone. The authors' own follow-up caveat is valuable to the survey: Mamba+HSA lost its extrapolation ability at trillion-token scale, and they now recommend HSA paired with a sliding window - a concrete instance of one composite failing and being replaced by another. Authors and NeurIPS 2025 acceptance confirmed; arXiv v1 was titled 'Random Long-Context Access for Mamba via Hardware-aligned Hierarchical Sparse Attention'.
- **InfLLM-V2: Dense-Sparse Switchable Attention for Seamless Short-to-Long Adaptation** — Weilin Zhao, Zihan Zhou, Zhou Su et al. (OpenBMB) (2025), arXiv:2509.24663. <https://arxiv.org/abs/2509.24663>  
  Shares one KV cache between dense and sparse attention paths and switches between them by sequence length, fusing selected and sliding attention and dropping NSA's compressed-attention output, with no extra parameters.  
  *Bearing on the thesis:* A deliberate simplification of NSA's three-branch design down to two, arguing the compression branch is redundant when the KV cache is shared - a direct, empirically grounded challenge to maximal plurality. Deployed in MiniCPM4 and the MiniCPM-SALA hybrid. Title corrected from the candidate's placeholder; first author identified.
- **LServe: Efficient Long-sequence LLM Serving with Unified Sparse Attention** — Shang Yang, Junxian Guo, Haotian Tang et al. (2025), MLSys 2025. <https://arxiv.org/abs/2502.14866>  
  Unifies static (streaming-head) and dynamic (query-aware page selection) sparsity in a single serving system, applying block sparsity to both prefill and decode within one kernel framework.  
  *Bearing on the thesis:* Systems-level evidence that plural patterns compose multiplicatively rather than conflicting: the two sparsity types are shown to be orthogonal and stackable. MLSys 2025 acceptance confirmed in the mit-han-lab/omniserve README.
- **Mixture of Sparse Attention: Content-Based Learnable Sparse Attention via Expert-Choice Routing** — Piotr Piekos, Robert Csordas, Jurgen Schmidhuber (2025), arXiv:2505.00315. <https://arxiv.org/abs/2505.00315> *(also listed above)*  
  Each head selects its own distinct subset of tokens via expert-choice routing, giving a content-based rather than position-based sparse pattern, and is designed to be hybridised with dense or local heads.  
  *Bearing on the thesis:* Pushes plurality to its limit - every head gets a different, learned, content-dependent pattern - and the released implementation explicitly supports mixing MoSA heads with dense or local heads.
- **MoBA: Mixture of Block Attention for Long-Context LLMs** — Enzhe Lu, Zhejun Jiang, Jingyuan Liu et al. (Moonshot AI) (2025), arXiv:2502.13189. <https://arxiv.org/abs/2502.13189> *(also listed above)*  
  Applies MoE-style top-k routing over blocks of keys/values, letting each query attend to a learned subset of blocks, and supports switching between full and sparse attention without retraining.  
  *Bearing on the thesis:* Plurality as routing rather than as fixed geometry: the composite pattern is chosen per-query at run time, which is a distinct mechanism for achieving the same multi-scale coverage.
- **Native Hybrid Attention for Efficient Sequence Modeling** — Jusen Du, Jiaxi Hu, Tao Zhang, Weigao Sun, Yu Cheng (2025), ACL 2026 (arXiv:2510.07019, Oct 2025). <https://arxiv.org/abs/2510.07019>  
  Combines linear and full attention natively within a single layer, using a sliding-window mechanism so that only a small number of full-attention layers are needed for strong recall.  
  *Bearing on the thesis:* Quantifies how little full attention a hybrid actually needs - the reported result is that recall peaks with roughly four full-attention layers - which sharpens the thesis from 'plural is better' to a claim about optimal mixing ratios. Venue corrected: accepted to ACL 2026 per the official JusenD/NHA repo.
- **Native Sparse Attention: Hardware-Aligned and Natively Trainable Sparse Attention** `[HAND-VERIFIED]` — Jingyang Yuan, Huazuo Gao, Damai Dai et al. (DeepSeek-AI) (2025), arXiv:2502.11089. <https://arxiv.org/abs/2502.11089> *(also listed above)*  
  Three parallel attention branches - coarse token compression, fine-grained token selection, and a sliding window - whose outputs are fused by a learned gate, with kernels designed for the arithmetic intensity of modern accelerators and trainable end-to-end from scratch.  
  *Bearing on the thesis:* The clearest modern statement of the thesis: a compression scale, a selection scale, and a local scale are kept as separate branches and gated, on the explicit argument that one pattern cannot serve all three roles. Reported as an ACL 2025 best paper; that award claim is NOT verified here.
- **SeerAttention-R: Sparse Attention Adaptation for Long Reasoning** — Yizhao Gao, Shuming Guo, Shijie Cao et al. (2025), arXiv:2506.08889. <https://arxiv.org/abs/2506.08889>  
  Extends the learned attention-gating approach to the decode phase of long chain-of-thought reasoning, where query-length-1 decoding breaks the block-sparsity assumptions that prefill-oriented methods rely on.  
  *Bearing on the thesis:* Shows the composite pattern that works for prefill is the wrong one for reasoning-time decode, i.e. the right plurality is workload-dependent. A useful complication of the thesis.
- **Star Attention: Efficient LLM Inference over Long Sequences** — Shantanu Acharya, Fei Jia, Boris Ginsburg (NVIDIA) (2025), ICML 2025. <https://arxiv.org/abs/2411.17116>  
  Two-phase block-sparse scheme: context is processed with blockwise-local attention sharded across hosts, then query and response tokens attend globally to all cached tokens.  
  *Bearing on the thesis:* Phase-dependent plurality - the pattern changes between context encoding and query answering, showing the composite can be temporal as well as spatial. ICML 2025 confirmed via the NVIDIA repo BibTeX; PMLR volume and page range unverified.
- **The Sparse Frontier: Sparse Attention Trade-offs in Transformer LLMs** — Piotr Nawrot, Robert Li, Renjie Huang et al. (2025), arXiv:2504.17768. <https://arxiv.org/abs/2504.17768> *(also listed above)*  
  Large-scale controlled comparison of sparse attention methods across model scales, sequence lengths and sparsity levels, establishing isoFLOPS trade-offs and showing no single method dominates across tasks.  
  *Bearing on the thesis:* The key empirical check on the thesis. It supports plurality (different patterns win in different regimes) while warning that sparse attention is not uniformly safe - some tasks degrade badly at any sparsity. Cite this when claiming a composite pattern is 'free'.
- **VideoNSA: Native Sparse Attention Scales Video Understanding** — Enxin Song, Wenhao Chai, Shusheng Yang et al. (2025), arXiv:2510.02295. <https://arxiv.org/abs/2510.02295>  
  Adapts NSA's three-branch design (compression, selection, sliding window) to video-language models, learning the branch mixture end-to-end over long video token sequences.  
  *Bearing on the thesis:* Tests whether the compression/selection/local decomposition transfers to a modality with different redundancy structure - useful cross-modal evidence for the generality of the plural design. The candidate's 'ICLR 2026' claim is UNVERIFIED and has been dropped; arXiv metadata is exact.
- **DuoAttention: Efficient Long-Context LLM Inference with Retrieval and Streaming Heads** ~ — Guangxuan Xiao, Jiaming Tang, Jingwei Zuo et al. (2024), arXiv:2410.10819; reported at ICLR 2025. <https://arxiv.org/abs/2410.10819>  
  Partitions heads into 'retrieval heads' that need the full KV cache and 'streaming heads' that only need recent tokens plus attention sinks, identified by a lightweight optimisation, and caches each type differently.  
  *Bearing on the thesis:* A two-population account of attention heads: plurality here is a discrete typology rather than a continuum of scales, and the split is measured rather than assumed. Author list confirmed via mit-han-lab/duo-attention BibTeX, which itself says 'arXiv, 2024'; the ICLR 2025 venue claim is unverified, hence medium.
- **Hymba: A Hybrid-head Architecture for Small Language Models** `[HAND-VERIFIED]` — Xin Dong, Yonggan Fu, Shizhe Diao et al. (NVIDIA) (2024), arXiv:2411.13676. <https://arxiv.org/abs/2411.13676> *(also listed above)*  
  Runs attention heads and Mamba state-space heads in parallel within the same layer, plus learnable meta-tokens, combining attention's high-resolution recall with SSM efficiency.  
  *Bearing on the thesis:* Extends plurality beyond sparse-pattern choice to mechanism choice: the two head types have different inductive biases, and the paper argues parallel fusion beats the usual sequential stacking of hybrid layers.
- **MInference 1.0: Accelerating Pre-filling for Long-Context LLMs via Dynamic Sparse Attention** — Huiqiang Jiang, Yucheng Li, Chengruidong Zhang et al. (2024), NeurIPS 2024. <https://arxiv.org/abs/2407.02490>  
  Identifies three recurring sparse patterns in attention heads - A-shape, Vertical-Slash, and Block-Sparse - assigns the best-fitting pattern to each head offline, then builds the sparse index dynamically at inference.  
  *Bearing on the thesis:* Direct empirical support for heterogeneity across heads: the paper's core finding is that different heads want structurally different patterns, so a single global pattern is provably leaving speed or accuracy on the table. Spotlight status and pages 52481-52515 unverified.
- **Mixture of Attention Spans: Optimizing LLM Inference Efficiency with Heterogeneous Sliding-Window Lengths** `[HAND-VERIFIED]` — Tianyu Fu, Haofeng Huang, Xuefei Ning et al. (2024), COLM 2025 (arXiv:2406.14909, June 2024). <https://arxiv.org/abs/2406.14909>  
  Automatically searches per-head and per-layer sliding-window lengths from a profiled sensitivity analysis, producing a heterogeneous mixture of attention spans instead of one uniform window.  
  *Bearing on the thesis:* Argues the plurality should be fitted, not designed: the optimal composite is model-specific and recovered by search. Directly targets the assumption that one window length is right for all heads. NOTE: originally titled 'MoA: Mixture of Sparse Attention for Automatic Large Language Model Compression' - cite the new title, the arXiv ID is unchanged.
- **SeerAttention: Learning Intrinsic Sparse Attention in Your LLMs** — Yizhao Gao, Zhichen Zeng, Dayou Du et al. (Microsoft) (2024), arXiv:2410.13276. <https://arxiv.org/abs/2410.13276> *(also listed above)*  
  Adds a lightweight learnable gate that predicts block-level attention sparsity from the model's own attention behaviour, rather than imposing a hand-designed pattern; the gate is distilled from full attention.  
  *Bearing on the thesis:* Evidence that the useful composite pattern is latent in trained models and can be discovered rather than designed - which both supports plurality and questions whether hand-built multi-axis geometries are necessary. The candidate's claimed retitled NeurIPS version could not be verified; the official repo still cites this title.
- **LongNet: Scaling Transformers to 1,000,000,000 Tokens** — Jiayu Ding, Shuming Ma, Li Dong et al. (2023), arXiv:2307.02486 (Microsoft Research, TorchScale). <https://arxiv.org/abs/2307.02486>  
  Dilated attention with exponentially increasing dilation rates; different heads use different dilation rates in parallel, and the mixture is summed with learned weights, giving linear complexity.  
  *Bearing on the thesis:* Explicitly multi-scale: the model runs a bank of dilation scales simultaneously rather than picking one, making scale-plurality an architectural primitive. Author list confirmed exactly via microsoft/torchscale BibTeX.
- **Neighborhood Attention Transformer / Dilated Neighborhood Attention Transformer** — Ali Hassani, Steven Walton, Jiachen Li et al.; Hassani & Shi (DiNAT) (2023), CVPR 2023 (NAT, arXiv:2204.07143); DiNAT arXiv:2209.15001 (2022). <https://arxiv.org/abs/2204.07143>  
  NAT localises attention to each token's nearest neighbours, preserving translational equivariance without the window-partition artefacts of Swin; DiNAT adds dilated neighbourhoods and interleaves local and dilated layers.  
  *Bearing on the thesis:* DiNAT is the load-bearing citation: it shows that alternating local and dilated neighbourhoods outperforms either used alone, at matched cost. Note DiNAT is 2022, not 2023 as originally listed.
- **MaxViT: Multi-Axis Vision Transformer** — Zhengzhong Tu, Hossein Talebi, Han Zhang et al. (2022), ECCV 2022. <https://arxiv.org/abs/2204.01697>  
  Decomposes attention into blocked local attention plus dilated grid global attention, giving a linear-complexity block that sees both local and global context at every stage.  
  *Bearing on the thesis:* The most explicit multi-axis formulation in vision - the paper's own framing is that local and global axes must be interleaved in every block rather than separated across depth.
- **CrossViT: Cross-Attention Multi-Scale Vision Transformer for Image Classification** — Chun-Fu (Richard) Chen, Quanfu Fan, Rameswar Panda (2021), ICCV 2021. <https://arxiv.org/abs/2103.14899>  
  Dual-branch architecture processing small and large image patches in parallel, fused by an efficient token-based cross-attention module.  
  *Bearing on the thesis:* Multi-scale realised as parallel branches with explicit cross-scale exchange, rather than as a sequential pyramid - a distinct architectural answer to the same plurality problem.
- **Focal Self-attention for Local-Global Interactions in Vision Transformers** — Jianwei Yang, Chunyuan Li, Pengchuan Zhang et al. (2021), arXiv:2107.00641 (Focal Transformer). <https://arxiv.org/abs/2107.00641>  
  Each token attends at fine granularity to nearby tokens and at progressively coarser granularity to distant ones, so resolution decays with distance within a single attention operation.  
  *Bearing on the thesis:* Multi-scale within one head rather than across heads - the composite is a smooth granularity gradient, which is an alternative to the discrete-branch designs elsewhere in this list.
- **Multiscale Vision Transformers** — Haoqi Fan, Bo Xiong, Karttikeya Mangalam et al. (2021), ICCV 2021. <https://arxiv.org/abs/2104.11227>  
  Creates a hierarchy of channel-resolution stages via pooling attention, expanding channel capacity while reducing spatial resolution; MViTv2 (CVPR 2022, arXiv:2112.01526) adds decomposed relative position embeddings and a residual pooling connection.  
  *Bearing on the thesis:* Multi-scale as an intrinsic property of the attention operator itself (pooled queries/keys/values) rather than an external pyramid, showing scale-plurality can live inside a single attention op.
- **Scatterbrain: Unifying Sparse and Low-rank Attention Approximation** — Beidi Chen, Tri Dao, Eric Winsor et al. (2021), NeurIPS 2021 (vol. 34). <https://arxiv.org/abs/2110.15343>  
  Approximates the attention matrix as the sum of a sparse component (locality-sensitive hashing) and a low-rank component (random features), showing the two error profiles are complementary.  
  *Bearing on the thesis:* The cleanest theoretical case for composition: sparse captures spiky local structure, low-rank captures diffuse global structure, and the union beats either alone at matched cost. The NeurIPS proceedings version drops 'Approximation' from the title; the arXiv title retains it.
- **Swin Transformer: Hierarchical Vision Transformer using Shifted Windows** — Ze Liu, Yutong Lin, Yue Cao et al. (2021), ICCV 2021. <https://arxiv.org/abs/2103.14030>  
  Alternates regular-window and shifted-window self-attention across consecutive blocks, within a hierarchical feature pyramid built by patch merging.  
  *Bearing on the thesis:* Both multi-scale (pyramid) and composite (the window/shifted-window alternation). The shift exists purely to fix the cross-window blindness of the single pattern - a textbook instance of the thesis.
- **Twins: Revisiting the Design of Spatial Attention in Vision Transformers** — Xiangxiang Chu, Zhi Tian, Yuqing Wang et al. (2021), NeurIPS 2021. <https://arxiv.org/abs/2104.13840>  
  Interleaves locally-grouped self-attention (LSA) with global sub-sampled attention (GSA), showing this simple pairing matches or beats more elaborate spatial-attention designs.  
  *Bearing on the thesis:* An ablation-driven argument for exactly two complementary patterns: the paper's contribution is largely the demonstration that the LSA/GSA pair is what matters, not the sophistication of either half.
- **Axial-DeepLab: Stand-Alone Axial-Attention for Panoptic Segmentation** — Huiyu Wang, Yukun Zhu, Bradley Green et al. (2020), ECCV 2020. <https://arxiv.org/abs/2003.07853>  
  Builds a stand-alone backbone from height-axis and width-axis attention with position-sensitive attention terms, removing convolutions entirely.  
  *Bearing on the thesis:* Demonstrates that a purely multi-axis composite can carry an entire vision backbone, not merely supplement one - strong evidence that axis-plurality is sufficient rather than auxiliary.
- **Big Bird: Transformers for Longer Sequences** — Manzil Zaheer, Guru Guruganesh, Kumar Avinava Dubey et al. (2020), NeurIPS 2020 (vol. 33). <https://arxiv.org/abs/2007.14062>  
  Composes three pattern families - random attention, sliding-window local attention, and global tokens - and proves the result is a universal approximator of sequence functions and Turing complete.  
  *Bearing on the thesis:* The strongest theoretical support for plurality: the paper shows the composite is expressive precisely because of the combination, and that dropping components costs provable expressivity.
- **ETC: Encoding Long and Structured Inputs in Transformers** — Joshua Ainslie, Santiago Ontanon, Chris Alberti et al. (2020), EMNLP 2020. <https://arxiv.org/abs/2004.08483>  
  Two-level global-local attention over a separate global memory of auxiliary tokens plus a long input sequence, with relative position encodings that let structure (sections, sentences) be injected into the sparsity pattern.  
  *Bearing on the thesis:* Multi-scale by construction: a coarse global scale and a fine local scale attend in different spaces and are bridged explicitly, rather than being merged into one pattern. Confirmed EMNLP 2020 via the official google-research/etcmodel README; pages 268-284 unverified.
- **Longformer: The Long-Document Transformer** — Iz Beltagy, Matthew E. Peters, Arman Cohan (2020), arXiv:2004.05150. <https://arxiv.org/abs/2004.05150>  
  Combines three distinct attention patterns in one model: sliding-window local attention, dilated sliding windows for enlarged receptive field, and task-motivated global attention on selected tokens.  
  *Bearing on the thesis:* Canonical composite pattern. The local/dilated/global triple is explicitly plural, and the paper argues each component covers a failure mode of the others.
- **Axial Attention in Multidimensional Transformers** — Jonathan Ho, Nal Kalchbrenner, Dirk Weissenborn, Tim Salimans (2019), arXiv:1912.12180. <https://arxiv.org/abs/1912.12180>  
  Factorizes attention over multidimensional tensors into a sequence of attentions along single axes, so that a stack of axial layers achieves a full receptive field at far lower cost.  
  *Bearing on the thesis:* The seminal multi-axis paper. Full coverage emerges only from composing attention along different axes - a single axis is provably insufficient - which is the geometric core of the thesis. Confirmed via the official google-research/axial README.
- **CCNet: Criss-Cross Attention for Semantic Segmentation** — Zilong Huang, Xinggang Wang, Yunchao Wei et al. (2019), ICCV 2019 (extended TPAMI version). <https://arxiv.org/abs/1811.11721>  
  Each position attends only to others in its row and column; two successive criss-cross passes propagate information to every position, achieving dense context at O(n*sqrt(n)) cost.  
  *Bearing on the thesis:* Multi-axis with an explicit recurrence argument: one criss-cross pass is not enough, and the paper quantifies exactly what the second pass buys. Author list corrected - the candidate omitted one of the three Huangs.
- **Generating Long Sequences with Sparse Transformers** — Rewon Child, Scott Gray, Alec Radford et al. (2019), arXiv (OpenAI). <https://arxiv.org/abs/1904.10509>  
  Introduces factorized sparse attention, decomposing full O(n^2) attention into strided and fixed patterns spread across separate heads/layers so that any two positions remain connected through a short chain of sparse steps.  
  *Bearing on the thesis:* The origin point for composite sparse patterns: it establishes that no single sparse pattern suffices and that coverage must be assembled from complementary factorized patterns. Everything downstream is a variation on this move.
- **Hierarchical Attention Networks for Document Classification** — Zichao Yang, Diyi Yang, Chris Dyer et al. (2016), NAACL-HLT 2016. <https://aclanthology.org/N16-1174/>  
  Two levels of attention - word-level within sentences, then sentence-level within documents - mirroring the hierarchical structure of the input.  
  *Bearing on the thesis:* Pre-Transformer ancestor of multi-scale attention. Establishes the idea that attention should operate at multiple granularities matched to the data's compositional structure, which the sparse-attention literature later rediscovers under efficiency pressure.


## 7. Iterated / multi-hop / adaptive-depth attention — "attend more than once"

*Verification: **not externally verified** — collected from model knowledge; arXiv/scholarly hosts were blocked and the search budget was exhausted.*


*Dropped as unverifiable (2):* Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models (STARS) -- claimed Xiao; Parcae: Scaling Laws For Stable Looped Language Models -- claimed Hayden Prairie, Zachary Novack, Taylor Berg-Kirkpatric


- **Hierarchical Reasoning Model** ~ — Guan Wang, Jin Li, Yuhao Sun, et al. (2025), arXiv:2506.21734 (v3 Aug 2025). <https://arxiv.org/abs/2506.21734>  
  Two coupled recurrent modules running at different timescales, a slow abstract planner and a fast detailed solver, trained without CoT supervision on puzzle tasks.  
  *Bearing on the thesis:* A heterogeneous version of the thesis: not just more iterations but iterations at multiple distinct rates, brain-inspired in framing.
- **Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer** ?? — Wenquan Lu, Yuechuan Yang, Kyle Lee, et al. (2025), arXiv:2507.02199; claimed COLM 2025 workshop (NOT verified). <https://arxiv.org/abs/2507.02199>  
  Probes whether depth-recurrent transformers actually perform interpretable step-by-step reasoning in their latent iterations, using logit-lens style decoding of intermediate states.  
  *Bearing on the thesis:* An important sceptical check on the thesis: tests whether latent recurrence genuinely implements serial reasoning or merely refines a single guess. LOW-CONFIDENCE ENTRY, see verification_notes.
- **Less is More: Recursive Reasoning with Tiny Networks** ~ — Alexia Jolicoeur-Martineau (2025), arXiv:2510.04871. <https://arxiv.org/abs/2510.04871>  
  TRM: a ~7M-parameter two-layer network applied recursively that reportedly outperforms the far larger Hierarchical Reasoning Model on ARC-AGI and Sudoku-style puzzles.  
  *Bearing on the thesis:* Pushes the thesis to its limit: if recursion supplies the reasoning depth, the per-step network can be almost trivially small.
- **Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation** ~ — Sangmin Bae, Yujin Kim, Reza Bayat, et al. (2025), arXiv:2507.10524 (v1 Jul 2025); reported NeurIPS 2025 (venue NOT verified). <https://arxiv.org/abs/2507.10524> *(also listed above)*  
  Unifies parameter sharing and adaptive computation by routing each token to its own number of recursion steps through a shared block, with recursion-aware KV caching.  
  *Bearing on the thesis:* The current synthesis of the two threads in this dimension: weight-tied recurrence plus learned per-token depth in one system.
- **Multi-Token Attention** ~ — Olga Golovneva, Tianlu Wang, Jason Weston, Sainbayar Sukhbaatar (Meta FAIR) (2025), arXiv:2504.00927. <https://arxiv.org/abs/2504.00927> *(also listed above)*  
  Applies convolution over query, key and head dimensions of attention logits so that attention weights are conditioned on multiple neighbouring tokens rather than a single query-key pair.  
  *Bearing on the thesis:* Argues single query-key attention is an information bottleneck, supporting the plural-attention thesis along the mechanism axis rather than the depth axis.
- **Reasoning with Latent Thoughts: On the Power of Looped Transformers** ~ — Nikunj Saunshi, Nishanth Dikkala, Zhiyuan Li, Sanjiv Kumar, Sashank J. Reddi (2025), ICLR 2025 (arXiv:2502.17416). <https://arxiv.org/abs/2502.17416>  
  Argues many reasoning problems need depth rather than parameters, shows k-layer models looped L times match kL-layer models on reasoning, and links looping to latent thought generation.  
  *Bearing on the thesis:* Supplies the depth-versus-parameters scaling law that makes the case for recurrence quantitative rather than anecdotal.
- **Scaling Latent Reasoning via Looped Language Models** ~ — Rui-Jie Zhu, et al. (2025), arXiv:2510.25741. <https://arxiv.org/abs/2510.25741>  
  Ouro: looped language models pretrained at scale with entropy-regularised adaptive exit, reporting that 1.4B/2.6B looped models match much larger standard LMs on reasoning.  
  *Bearing on the thesis:* Provides the pretraining-scale evidence that latent looping is a viable alternative to parameter scaling, not only a small-model curiosity. NOTE: the claimed 'v5 (2026-07-01)' revision could not be checked.
- **Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach** ~ — Jonas Geiping, Sean McLeish, Neel Jain, et al. (2025), arXiv:2502.05171 (v1 Feb 2025); reported NeurIPS 2025 (venue NOT verified). <https://arxiv.org/abs/2502.05171>  
  Huginn: a 3.5B model pretrained with a randomly sampled number of recurrent block iterations, so test-time depth can be scaled arbitrarily without any chain-of-thought tokens.  
  *Bearing on the thesis:* The flagship modern proof of concept for this dimension: test-time compute scaling in latent depth rather than token space.
- **Better & Faster Large Language Models via Multi-token Prediction** — Fabian Gloeckle, Badr Youbi Idrissi, Baptiste Roziere, David Lopez-Paz, Gabriel Synnaeve (2024), ICML 2024 (arXiv:2404.19737). <https://arxiv.org/abs/2404.19737>  
  Trains multiple independent output heads to predict several future tokens from a shared trunk, improving both sample efficiency and inference speed at scale.  
  *Bearing on the thesis:* Plurality in the output head rather than in depth; a useful contrast case showing not all 'more heads' arguments are about iteration.
- **Chain of Thought Empowers Transformers to Solve Inherently Serial Problems** — Zhiyuan Li, Hong Liu, Denny Zhou, Tengyu Ma (2024), ICLR 2024 (arXiv:2402.12875). <https://arxiv.org/abs/2402.12875> *(also listed above)*  
  Proves constant-depth transformers with T CoT steps can express any problem solvable by size-T circuits, escaping TC0 with enough steps.  
  *Bearing on the thesis:* Establishes that serial iteration, not model size, is what buys the missing expressivity. Load-bearing theory citation.
- **Let's Think Dot by Dot: Hidden Computation in Transformer Language Models** — Jacob Pfau, William Merrill, Samuel R. Bowman (2024), COLM 2024 (arXiv:2404.15758). <https://arxiv.org/abs/2404.15758>  
  Shows filler tokens with no semantic content recover the gains of CoT on certain hard problems, but only under dense supervision that is hard to obtain.  
  *Bearing on the thesis:* Separates 'extra serial compute' from 'verbalised reasoning', supporting latent-depth approaches over token-space CoT specifically.
- **Looped Transformers are Better at Learning Learning Algorithms** — Liu Yang, Kangwook Lee, Robert Nowak, Dimitris Papailiopoulos (2024), ICLR 2024 (arXiv:2311.12424, v1 Nov 2023). <https://arxiv.org/abs/2311.12424>  
  Shows a looped transformer matches a much deeper standard transformer on in-context learning of function classes at a fraction of the parameters.  
  *Bearing on the thesis:* Empirical parameter-efficiency argument: iteration substitutes for depth without paying for it in weights.
- **Medusa: Simple LLM Inference Acceleration Framework with Multiple Decoding Heads** ~ — Tianle Cai, Yuhong Li, Zhengyang Geng, et al. (2024), ICML 2024 (arXiv:2401.10774). <https://arxiv.org/abs/2401.10774>  
  Adds several lightweight decoding heads to a frozen backbone to propose candidate continuations verified in parallel by a tree-attention scheme.  
  *Bearing on the thesis:* Weakest fit in this set: it is an inference-acceleration method, not an iterative-reasoning one. Consider reassigning or dropping on relevance grounds even though the metadata is sound.
- **Mixture-of-Depths: Dynamically allocating compute in transformer-based language models** — David Raposo, Sam Ritter, Blake Richards, et al. (DeepMind) (2024), arXiv:2404.02258. <https://arxiv.org/abs/2404.02258> *(also listed above)*  
  A top-k router per layer selects which tokens are processed and which bypass the block, giving a static total FLOP budget with dynamic per-token depth.  
  *Bearing on the thesis:* Shows depth can be allocated per token at scale without the training instability of halting-based ACT variants.
- **MoEUT: Mixture-of-Experts Universal Transformers** ~ — Robert Csordas, Kazuki Irie, Jurgen Schmidhuber, Christopher Potts, Christopher D. Manning (2024), NeurIPS 2024 (arXiv:2405.16039). <https://arxiv.org/abs/2405.16039> *(also listed above)*  
  Combines MoE feed-forward and attention layers with layer grouping and peri-layernorm to make shared-layer Universal Transformers competitive on language modelling compute-for-compute.  
  *Bearing on the thesis:* Removes the long-standing parameter-compute obstacle that kept Universal Transformers out of frontier LM practice.
- **Relaxed Recursive Transformers: Effective Parameter Sharing with Layer-wise LoRA** ~ — Sangmin Bae, Adam Fisch, Hrayr Harutyunyan, et al. (2024), arXiv:2410.20672 (v1 Oct 2024); ICLR 2025. <https://arxiv.org/abs/2410.20672>  
  Converts pretrained LLMs into looped models with a shared block plus per-depth LoRA deltas, relaxing exact weight tying while keeping most of the parameter saving.  
  *Bearing on the thesis:* Practical bridge from existing pretrained checkpoints to recurrent-depth models, plus a continuum between tied and untied depth.
- **Scaling LLM Test-Time Compute Optimally Can Be More Effective Than Scaling Model Parameters** — Charlie Snell, Jaehoon Lee, Kelvin Xu, Aviral Kumar (2024), arXiv:2408.03314 (v1 Aug 2024); ICLR 2025. <https://arxiv.org/abs/2408.03314>  
  Studies verifier search and sequential revision as test-time compute strategies and shows a compute-optimal allocation can beat a 14x larger model on some problem difficulties.  
  *Bearing on the thesis:* The economic case for this whole dimension: iterated computation at test time trades favourably against pretraining scale.
- **The Expressive Power of Transformers with Chain of Thought** — William Merrill, Ashish Sabharwal (2024), ICLR 2024 (arXiv:2310.07923, v1 Oct 2023). <https://arxiv.org/abs/2310.07923> *(also listed above)*  
  Characterises how expressive power grows as a function of the number of intermediate decoding steps, with logarithmic, polynomial and linear regimes.  
  *Bearing on the thesis:* Gives the exchange rate between serial steps and computational class, letting latent recurrence and CoT be compared on a common scale.
- **Think before you speak: Training Language Models With Pause Tokens** — Sachin Goyal, Ziwei Ji, Ankit Singh Rawat, et al. (2024), ICLR 2024 (arXiv:2310.02226, v1 Oct 2023). <https://arxiv.org/abs/2310.02226>  
  Inserts learnable pause tokens so the model performs extra attention passes before committing to an output, with gains only when pauses are present during pretraining.  
  *Bearing on the thesis:* Empirical demonstration that widening the compute budget per output token helps, and that it must be trained in rather than bolted on.
- **Training Large Language Models to Reason in a Continuous Latent Space** ~ — Shibo Hao, Sainbayar Sukhbaatar, Yuandong Tian, et al. (Meta / UC San Diego) (2024), arXiv:2412.06769; reported COLM 2025 (venue NOT verified). <https://arxiv.org/abs/2412.06769>  
  Coconut feeds the last hidden state back as the next input embedding instead of decoding a token, letting reasoning proceed in continuous latent space and encode multiple alternatives at once.  
  *Bearing on the thesis:* The clearest demonstration that latent iteration is not merely a cheaper CoT but can represent a breadth-first superposition of reasoning paths that token CoT cannot.
- **CoTFormer: A Chain-of-Thought Driven Architecture with Budget-Adaptive Computation Cost at Inference** ~ — Amirkeivan Mohtashami, Matteo Pagliardini, Martin Jaggi (2023), arXiv:2310.10845 (v1 Oct 2023); ICLR 2025. <https://arxiv.org/abs/2310.10845>  
  Interleaves repeated application of a block with attention over previous-iteration representations, mimicking CoT in the depth dimension with an adjustable inference budget.  
  *Bearing on the thesis:* Explicitly builds the CoT/recurrent-depth analogy into the architecture. NOTE: arXiv v1 carried the earlier title 'CoTFormer: More Tokens With Attention Make Up For Less Depth'.
- **Faith and Fate: Limits of Transformers on Compositionality** — Nouha Dziri, Ximing Lu, Melanie Sclar, et al. (2023), NeurIPS 2023 (arXiv:2305.18654). <https://arxiv.org/abs/2305.18654>  
  Reduces compositional tasks to computation graphs and shows transformer accuracy collapses as graph depth grows, with models relying on memorised subgraph patterns.  
  *Bearing on the thesis:* The strongest empirical evidence that single-pass attention degrades precisely along the depth axis this dimension proposes to fix.
- **Looped Transformers as Programmable Computers** ~ — Angeliki Giannou, Shashank Rajput, Jy-yong Sohn, et al. (2023), ICML 2023, PMLR v202 (arXiv:2301.13196). <https://proceedings.mlr.press/v202/giannou23a.html>  
  Constructs explicit weight assignments under which a looped transformer emulates a general-purpose computer, including instruction fetch and memory operations.  
  *Bearing on the thesis:* Constructive proof that looping alone confers universality; the strongest theory anchor for recurrent-depth attention. NOTE: arXiv ID 2301.13196 is stated from recall and was not verifiable this session.
- **Sparse Universal Transformer** ~ — Shawn Tan, Yikang Shen, Zhenfang Chen, Aaron Courville, Chuang Gan (2023), EMNLP 2023 (arXiv:2310.07096). <https://arxiv.org/abs/2310.07096>  
  Replaces the Universal Transformer's shared dense block with sparse mixture-of-experts feed-forward and attention, cutting the compute cost of weight tying.  
  *Bearing on the thesis:* Addresses the main practical objection to Universal Transformers, that parameter sharing forfeits capacity, by making the looped block conditionally sparse.
- **The Parallelism Tradeoff: Limitations of Log-Precision Transformers** — William Merrill, Ashish Sabharwal (2023), TACL 2023 (arXiv:2207.00729, v1 Jul 2022). <https://arxiv.org/abs/2207.00729> *(also listed above)*  
  Proves log-precision transformers can be simulated by constant-depth uniform threshold circuits, placing them in uniform TC0.  
  *Bearing on the thesis:* The hard complexity-theoretic ceiling on a fixed-depth single forward pass, and therefore the formal motivation for adding depth or serial iteration. NOTE: the arXiv listing was originally titled 'Log-Precision Transformers are Constant-Depth Uniform Threshold Circuits' and later renamed; both titles refer to this one paper.
- **Towards Revealing the Mystery behind Chain of Thought: A Theoretical Perspective** — Guhao Feng, Bohang Zhang, Yuntian Gu, et al. (2023), NeurIPS 2023 (Oral) (arXiv:2305.15408). <https://arxiv.org/abs/2305.15408>  
  Proves bounded-depth transformers cannot solve arithmetic and dynamic-programming problems directly, but can with chain-of-thought, via circuit-complexity arguments.  
  *Bearing on the thesis:* Formalises CoT as externalised serial depth, the token-space counterpart to latent recurrent depth.
- **Confident Adaptive Language Modeling** — Tal Schuster, Adam Fisch, Jai Gupta, Mostafa Dehghani, et al. (2022), NeurIPS 2022 (Oral) (arXiv:2207.07061). <https://arxiv.org/abs/2207.07061>  
  Early-exit decoding for LLMs with calibrated confidence measures that provably bound the deviation from full-depth outputs.  
  *Bearing on the thesis:* Shows depth allocation can be made adaptive at inference with statistical guarantees; the 'how many passes are enough' question made rigorous.
- **Transformers Learn Shortcuts to Automata** ~ — Bingbin Liu, Jordan T. Ash, Surbhi Goel, Akshay Krishnamurthy, Cyril Zhang (2022), arXiv:2210.10749 (v1 Oct 2022); ICLR 2023. <https://arxiv.org/abs/2210.10749> *(also listed above)*  
  Shows shallow transformers can simulate T steps of an automaton in far fewer than T layers by learning algebraic shortcuts, but that these shortcut solutions are brittle out of distribution.  
  *Bearing on the thesis:* Complicates the thesis productively: fixed depth sometimes fakes iteration, but the resulting solutions fail to generalise, arguing for genuine recurrence.
- **PonderNet: Learning to Ponder** — Andrea Banino, Jan Balaguer, Charles Blundell (2021), arXiv:2107.05407 (ICML 2021 workshop track). <https://arxiv.org/abs/2107.05407>  
  Reformulates adaptive computation time as a probabilistic halting distribution over steps, giving a lower-variance, unbiased gradient and a principled complexity prior.  
  *Bearing on the thesis:* Fixes the optimisation pathologies of ACT and is the halting mechanism most reused by modern recurrent-depth LMs.
- **Deep Equilibrium Models** — Shaojie Bai, J. Zico Kolter, Vladlen Koltun (2019), NeurIPS 2019 (arXiv:1909.01377). <https://arxiv.org/abs/1909.01377>  
  Represents an effectively infinite-depth weight-tied network as the fixed point of a single layer, solved by root-finding with constant-memory implicit backpropagation.  
  *Bearing on the thesis:* Provides the mathematical framing of recurrent depth as fixed-point iteration, the formal substrate later reused by latent-reasoning and looped-LM work.
- **Depth-Adaptive Transformer** — Maha Elbayad, Jiatao Gu, Edouard Grave, Michael Auli (2019), arXiv:1910.10073 (v1 Oct 2019); ICLR 2020. <https://arxiv.org/abs/1910.10073>  
  Trains a decoder whose output can be emitted from any layer, with learned per-token exit classifiers allocating depth non-uniformly across a sequence.  
  *Bearing on the thesis:* Empirical evidence that different tokens need genuinely different numbers of attention passes, undercutting the fixed-depth assumption.
- **Deterministic Non-Autoregressive Neural Sequence Modeling by Iterative Refinement** — Jason Lee, Elman Mansimov, Kyunghyun Cho (2018), EMNLP 2018 (arXiv:1802.06901). <https://arxiv.org/abs/1802.06901>  
  Generates a full sequence in parallel then repeatedly refines it with a denoising decoder, trading autoregressive steps for a fixed number of refinement passes.  
  *Bearing on the thesis:* Decouples 'number of tokens' from 'number of computation passes', a key move for treating depth as the reasoning budget.
- **Universal Transformers** — Mostafa Dehghani, Stephan Gouws, Oriol Vinyals, Jakob Uszkoreit, Lukasz Kaiser (2018), arXiv:1807.03819 (v1 Jul 2018); ICLR 2019. <https://arxiv.org/abs/1807.03819>  
  Applies a single weight-tied transformer block recurrently in depth with ACT-style per-position dynamic halting.  
  *Bearing on the thesis:* The pivotal paper unifying attention with recurrent depth; makes the transformer's attention plural in time rather than only in heads. Central citation for this dimension.
- **Deliberation Networks: Sequence Generation Beyond One-Pass Decoding** ?? — Yingce Xia, Fei Tian, Lijun Wu, et al. (2017), NIPS 2017. <https://papers.nips.cc/paper/2017/hash/c6036a69be21cb660499b75718a3ef24-Abstract.html>  
  A second-pass decoder attends jointly to the source and to the first-pass draft, polishing the output rather than emitting it in one shot.  
  *Bearing on the thesis:* Early demonstration that a second attention pass over a model's own draft outperforms one-pass decoding: iteration as revision. WARNING: the NIPS proceedings hash in this URL could not be checked and may be wrong; the paper itself is well attested.
- **Adaptive Computation Time for Recurrent Neural Networks** — Alex Graves (2016), arXiv:1603.08983 (no formal venue). <https://arxiv.org/abs/1603.08983>  
  Lets an RNN learn how many ponder steps to take per input token via a halting unit and a differentiable ponder-cost penalty.  
  *Bearing on the thesis:* The origin of learned, per-token variable depth; every later adaptive-depth transformer (PonderNet, CALM, MoD, MoR) descends from this halting formulation.
- **Hybrid computing using a neural network with dynamic external memory** — Alex Graves, Greg Wayne, Malcolm Reynolds, et al. (DeepMind) (2016), Nature 538(7626), 471-476. <https://doi.org/10.1038/nature20101>  
  The Differentiable Neural Computer: extends the NTM with dynamic memory allocation and temporal link tracking, enabling multi-step traversal of stored structure.  
  *Bearing on the thesis:* Demonstrates that iterated attention over an addressable memory solves graph and relational tasks a single feed-forward read cannot.
- **Neural GPUs Learn Algorithms** ~ — Lukasz Kaiser, Ilya Sutskever (2016), ICLR 2016 (arXiv:1511.08228, v1 Nov 2015). <https://arxiv.org/abs/1511.08228>  
  A parallel, weight-tied convolutional-gated architecture applied for a number of steps proportional to input length, learning algorithms that generalise beyond training length.  
  *Bearing on the thesis:* Establishes input-dependent recurrent depth (rather than width or parameters) as the axis that buys algorithmic generalisation. NOTE: original arXiv v1 is Nov 2015, not 2016 as originally listed.
- **Ask Me Anything: Dynamic Memory Networks for Natural Language Processing** — Ankit Kumar, Ozan Irsoy, Peter Ondruska, et al. (2015), arXiv:1506.07285 (v1 Jun 2015); ICML 2016. <https://arxiv.org/abs/1506.07285>  
  An episodic memory module that makes multiple gated passes over input representations, attending to different facts on each pass conditioned on the question.  
  *Bearing on the thesis:* Direct evidence that the number of attention episodes must scale with reasoning depth; transitive-inference tasks require more passes than lookup tasks.
- **End-To-End Memory Networks** — Sainbayar Sukhbaatar, Arthur Szlam, Jason Weston, Rob Fergus (2015), NIPS 2015 (arXiv:1503.08895). <https://arxiv.org/abs/1503.08895>  
  Makes memory addressing fully differentiable via stacked soft-attention 'hops', trained end-to-end without per-hop supervision.  
  *Bearing on the thesis:* The canonical multi-hop attention architecture; explicitly shows that stacking attention reads over the same memory improves multi-step inference. Core supporting citation.
- **Memory Networks** — Jason Weston, Sumit Chopra, Antoine Bordes (2014), arXiv:1410.3916 (v1 Oct 2014); ICLR 2015. <https://arxiv.org/abs/1410.3916>  
  Introduces a class of models pairing a long-term memory array with a learned inference component that reads from it, supporting multiple sequential retrieval steps per query.  
  *Bearing on the thesis:* Foundational statement that a single retrieval pass is insufficient: reasoning is framed as repeated addressing of memory, the direct ancestor of multi-hop attention.
- **Neural Turing Machines** — Alex Graves, Greg Wayne, Ivo Danihelka (2014), arXiv:1410.5401 (no formal venue). <https://arxiv.org/abs/1410.5401>  
  Couples a neural controller to an external memory matrix through differentiable content- and location-based addressing, read and written iteratively over time.  
  *Bearing on the thesis:* Establishes iterative differentiable addressing as a computational primitive; the read/write heads are an early instance of plural, specialised attention channels.


## 8. Co-attention and cross-modal plural attention (VQA co-attention → two-stream VLM co-attentional layers → latent-bottleneck asymmetric attention → gated cross-attention / Q-Former → 2024-2026 any-to-any designs), plus heterogeneous graph attention (GAT → HAN/HGT/MAGNN) as the subfield where "one attention operator is not enough" is settled doctrine.

*Verification: metadata cross-checked against GitHub-hosted arXiv mirrors, `.bib` files and author repos.*


- **EVEv2: Improved Baselines for Encoder-Free Vision-Language Models** — Haiwen Diao et al. (BAAI / Dalian University of Technology) (2025), ICCV 2025 (Highlight); arXiv 2502.06788. <https://arxiv.org/abs/2502.06788>  
  Divide-and-conquer encoder-free VLM: modality-specific weights for each self-attention, feed-forward and layernorm inside one decoder-only model, with progressive training.  
  *Bearing on the thesis:* Goes further than MoT by splitting the attention projections themselves per modality — the strongest current instance of literally plural attention in one stack.
- **Emerging Properties in Unified Multimodal Pretraining** — Chaorui Deng, Deyao Zhu, Kunchang Li et al. (ByteDance Seed) (2025), arXiv 2505.14683 (submitted 2025-05-20). <https://arxiv.org/abs/2505.14683>  
  BAGEL: a decoder-only unified model with a Mixture-of-Transformer-Experts design over trillions of interleaved text/image/video/web tokens, reporting emergent multimodal reasoning.  
  *Bearing on the thesis:* Scale evidence that modality-expert parameterisation (rather than cross-attention) is the currently favoured route to plurality; 'BAGEL' is the model name, not part of the paper title.
- **Janus: Decoupling Visual Encoding for Unified Multimodal Understanding and Generation** — Chengyue Wu, Xiaokang Chen, Zhiyu Wu et al. (DeepSeek-AI) (2025), CVPR 2025 (CVF Open Access); arXiv 2410.13848 (Oct 2024). Follow-up Janus-Pro: arXiv 2501.17811. <https://arxiv.org/abs/2410.13848>  
  Uses two separate visual encoding pathways — one for understanding, one for generation — feeding a single unified autoregressive transformer.  
  *Bearing on the thesis:* Supports plurality at the encoder rather than the attention layer: the conflict is between task roles, not modalities, and is resolved by duplication.
- **Qwen2.5-Omni Technical Report** — Jin Xu, Zhifang Guo, Jinzheng He et al. (Qwen Team, Alibaba) (2025), arXiv 2503.20215 (submitted 2025-03-26). <https://arxiv.org/abs/2503.20215>  
  Thinker-Talker architecture for end-to-end text, image, audio and video input with streaming speech output, using TMRoPE for audio-video temporal alignment.  
  *Bearing on the thesis:* Plurality as separated cognitive roles (thinker vs. talker) rather than separated modalities; a useful extension case for the taxonomy.
- **Cambrian-1: A Fully Open, Vision-Centric Exploration of Multimodal LLMs** — Shengbang Tong, Ellis Brown, Penghao Wu et al. (2024), NeurIPS 2024 (Oral); arXiv 2406.16860. <https://arxiv.org/abs/2406.16860>  
  Vision-centric study of MLLMs introducing the Spatial Vision Aggregator (a dynamic, spatially-aware connector) and the CV-Bench benchmark.  
  *Bearing on the thesis:* Supplies controlled evidence on connector design specifically, partially rebutting MM1's 'connector doesn't matter' finding.
- **Chameleon: Mixed-Modal Early-Fusion Foundation Models** — Chameleon Team (Meta FAIR) (2024), arXiv 2405.09818. <https://arxiv.org/abs/2405.09818>  
  Token-based early-fusion models that treat image and text as one discrete sequence in a single transformer, with stability fixes (QK-norm, norm reordering) for mixed-modal training.  
  *Bearing on the thesis:* The strongest architectural counterargument: a single undifferentiated self-attention over a mixed token stream, with no cross-attention at all, remains competitive.
- **Emu3: Next-Token Prediction is All You Need** — Xinlong Wang, Xiaosong Zhang, Zhengxiong Luo et al. (BAAI) (2024), arXiv 2409.18869. <https://arxiv.org/abs/2409.18869>  
  Trains a single transformer purely by next-token prediction over discretised image, video and text tokens, dropping diffusion and CLIP-style components entirely.  
  *Bearing on the thesis:* Reinforces the Chameleon counterargument from an independent lab: no cross-attention, no modality-specific attention, still state-of-the-art on several tasks.
- **MM1: Methods, Analysis & Insights from Multimodal LLM Pre-training** ~ — Brandon McKinzie, Zhe Gan, Jean-Philippe Fauconnier et al. (Apple) (2024), arXiv 2403.09611; also reported as ECCV 2024. <https://arxiv.org/abs/2403.09611>  
  Large ablation study of MLLM pretraining, finding image resolution and visual token count dominate, while the vision-language connector design matters comparatively little.  
  *Bearing on the thesis:* COMPLICATES the thesis: if connector architecture (cross-attention vs. simple projection) is second-order, the case for elaborate plural attention weakens. Venue attribution is secondary-source only.
- **Mixture-of-Transformers: A Sparse and Scalable Architecture for Multi-Modal Foundation Models** — Weixin Liang, Lili Yu, Liang Luo et al. (through Xi Victoria Lin; Meta AI / Stanford) (2024), TMLR 2025 (OpenReview Nu6N69i8SB); arXiv 2411.04996 (Nov 2024). <https://arxiv.org/abs/2411.04996>  
  MoT decouples all non-attention parameters (FFN, layernorms, projections) by modality while keeping global self-attention over the full mixed sequence.  
  *Bearing on the thesis:* Sharpens the thesis by negation: it finds the gains come from modality-specific feed-forward parameters, with attention deliberately left shared and global.
- **MoH: Multi-Head Attention as Mixture-of-Head Attention** ~ `[HAND-VERIFIED]` — Peng Jin, Bo Zhu, Li Yuan, Shuicheng Yan (2024), arXiv 2410.11842; reported as ICML 2025 (secondary source). <https://arxiv.org/abs/2410.11842> *(also listed above)*  
  Recasts multi-head attention as a mixture-of-experts over heads with a learned router and weighted (rather than uniform) head summation, activating a subset per token.  
  *Bearing on the thesis:* Makes plurality explicit and conditional inside a single attention layer: heads become routed experts. The clearest bridge from multi-head to genuinely plural attention. Venue still not confirmed from an authoritative source.
- **NExT-GPT: Any-to-Any Multimodal LLM** — Shengqiong Wu, Hao Fei, Leigang Qu, Wei Ji, Tat-Seng Chua (2024), ICML 2024 (Oral); arXiv 2309.05519 (2023). <https://arxiv.org/abs/2309.05519>  
  Connects an LLM core to multiple modality encoders and diffusion decoders via lightweight projection/alignment layers, enabling any-to-any generation with minimal tuning.  
  *Bearing on the thesis:* Pushes plurality to the periphery: many modality-specific adapters around one shared attention core. A partial counterweight to per-modality attention.
- **NVLM: Open Frontier-Class Multimodal LLMs** — Wenliang Dai, Nayeon Lee, Boxin Wang et al. (NVIDIA) (2024), arXiv 2409.11402 (submitted 2024-09-17). <https://arxiv.org/abs/2409.11402>  
  Systematically compares decoder-only (NVLM-D), cross-attention-based (NVLM-X) and hybrid (NVLM-H) multimodal architectures under matched training data.  
  *Bearing on the thesis:* The single most directly on-thesis controlled comparison: it is the paper that actually pits cross-attention against concatenation head-to-head and proposes a hybrid.
- **The Llama 3 Herd of Models** — Aaron Grattafiori, Abhimanyu Dubey et al. (Llama Team, Meta AI) (2024), arXiv 2407.21783. <https://arxiv.org/abs/2407.21783>  
  Technical report for the Llama 3 family; the multimodal extension attaches vision and speech via compositional cross-attention adapters onto the pretrained language model.  
  *Bearing on the thesis:* Frontier-scale endorsement of the adapter/cross-attention route over early fusion, useful as a scale datapoint against Chameleon.
- **mPLUG-Owl3: Towards Long Image-Sequence Understanding in Multi-Modal Large Language Models** — Jiabo Ye, Haiyang Xu, Haowei Liu et al. (2024), ICLR 2025 (accepted Jan 2025); arXiv 2408.04840 (Aug 2024). <https://arxiv.org/abs/2408.04840>  
  Hyper-attention blocks that fuse vision and language in a parallel cross-attention branch sharing the LLM's query projections, targeting long interleaved image sequences.  
  *Bearing on the thesis:* Concrete recent design where a second attention pathway runs alongside (not inside) self-attention; also introduces a distractor-resistance evaluation.
- **BLIP-2: Bootstrapping Language-Image Pre-training with Frozen Image Encoders and Large Language Models** — Junnan Li, Dongxu Li, Silvio Savarese, Steven Hoi (2023), ICML 2023 (PMLR, pp. 19730-19742); arXiv 2301.12597. <https://arxiv.org/abs/2301.12597>  
  Q-Former: a lightweight querying transformer with learned queries that cross-attend to a frozen image encoder and bridge to a frozen LLM in two pretraining stages.  
  *Bearing on the thesis:* Isolates cross-attention into a small trainable module between two frozen towers — the strongest efficiency argument for keeping attention plural and modular.
- **Multimodal Learning with Transformers: A Survey** — Peng Xu, Xiatian Zhu, David A. Clifton (2023), IEEE TPAMI 2023; arXiv 2206.06488 (2022). <https://arxiv.org/abs/2206.06488>  
  Systematic survey of multimodal transformers, including a taxonomy of fusion schemes (early, cross-attention, cross-attention-to-concatenation, hierarchical).  
  *Bearing on the thesis:* Provides the existing taxonomy the plural-attention thesis must either adopt or supersede; the best single citation for prior art on fusion typology.
- **CoCa: Contrastive Captioners are Image-Text Foundation Models** — Jiahui Yu, Zirui Wang, Vijay Vasudevan et al. (2022), TMLR 2022 (ISSN 2835-8856, OpenReview Ee277P3AYC); arXiv 2205.01917. <https://arxiv.org/abs/2205.01917>  
  Splits the text decoder into a unimodal half (no cross-attention, for contrastive loss) and a multimodal half (with cross-attention, for captioning), trained jointly.  
  *Bearing on the thesis:* Explicit architectural evidence that cross-attention should be present in some layers and absent in others — plurality realised as a within-model partition.
- **Flamingo: a Visual Language Model for Few-Shot Learning** — Jean-Baptiste Alayrac, Jeff Donahue, Pauline Luc et al. (2022), NeurIPS 2022 (vol. 35, pp. 23716-23736); arXiv 2204.14198. <https://arxiv.org/abs/2204.14198>  
  Interleaves gated cross-attention-dense layers into a frozen LLM, with a Perceiver Resampler converting variable numbers of visual features to a fixed token count.  
  *Bearing on the thesis:* Shows plural attention can be retrofitted: cross-attention is added as a separate, gated mechanism while the host self-attention stack stays frozen.
- **Perceiver IO: A General Architecture for Structured Inputs & Outputs** — Andrew Jaegle, Sebastian Borgeaud, Jean-Baptiste Alayrac et al. (2022), ICLR 2022; arXiv 2107.14795 (2021). <https://arxiv.org/abs/2107.14795>  
  Generalises Perceiver with a decoder cross-attention driven by output queries, enabling arbitrary structured outputs from the same latent bottleneck.  
  *Bearing on the thesis:* Completes the three-attention taxonomy (encode / process / decode), giving the plural-attention thesis a concrete architectural vocabulary.
- **Are we really making much progress? Revisiting, benchmarking, and refining heterogeneous graph neural networks** `[HAND-VERIFIED]` — Qingsong Lv, Ming Ding, Qiang Liu et al. (2021), KDD 2021, doi 10.1145/3447548.3467350; arXiv 2112.14936 (posted Dec 2021, after publication). <https://arxiv.org/abs/2112.14936>  
  Introduces the HGB benchmark and shows that a properly tuned simple GAT baseline (Simple-HGN) matches or beats most bespoke heterogeneous attention architectures.  
  *Bearing on the thesis:* COMPLICATES the thesis. The main adversarial datapoint in this set: much apparent benefit of typed/plural graph attention dissolves under fair evaluation. Must be cited alongside HAN/HGT, not omitted.
- **Attention Bottlenecks for Multimodal Fusion** — Arsha Nagrani, Shan Yang, Anurag Arnab et al. (2021), NeurIPS 2021; arXiv 2107.00135. <https://arxiv.org/abs/2107.00135>  
  MBT restricts cross-modal flow to a small set of shared fusion bottleneck tokens rather than allowing dense pairwise cross-attention between modalities.  
  *Bearing on the thesis:* Argues plural attention should be sparse and mediated: unrestricted cross-attention is both costlier and worse than a narrow bottleneck.
- **Perceiver: General Perception with Iterative Attention** — Andrew Jaegle, Felix Gimeno, Andrew Brock et al. (2021), ICML 2021 (PMLR 139, pp. 4651-4664); arXiv 2103.03206. <https://arxiv.org/abs/2103.03206>  
  Asymmetric cross-attention distils a very large byte array into a small latent array, then applies deep latent self-attention, decoupling depth from input size.  
  *Bearing on the thesis:* Splits attention into two functionally distinct kinds (cross-attention for ingestion, self-attention for computation) — plurality by role, not by modality.
- **Heterogeneous Graph Transformer** — Ziniu Hu, Yuxiao Dong, Kuansan Wang, Yizhou Sun (2020), WWW 2020 (The Web Conference, pp. 2704-2710); arXiv 2003.01332. <https://arxiv.org/abs/2003.01332>  
  HGT parameterises attention by node and edge type (type-dependent Q/K/V projections), adds relative temporal encoding, and HGSampling for web-scale training.  
  *Bearing on the thesis:* The cleanest formal statement of heterogeneous attention: the attention function itself is indexed by type, i.e. genuinely plural rather than shared-with-different-inputs.
- **MAGNN: Metapath Aggregated Graph Neural Network for Heterogeneous Graph Embedding** — Xinyu Fu, Jiani Zhang, Ziqiao Meng, Irwin King (2020), WWW 2020 (pp. 2331-2341), doi 10.1145/3366423.3380297; arXiv 2002.01680. <https://arxiv.org/abs/2002.01680>  
  Adds intra-metapath aggregation over intermediate nodes (not just endpoints) plus inter-metapath attention, correcting HAN's information loss.  
  *Bearing on the thesis:* Refines the plural-attention claim: which things you attend over (nodes, paths, path interiors) matters as much as how many attention stages you have.
- **Deep Modular Co-Attention Networks for Visual Question Answering** — Zhou Yu, Jun Yu, Yuhao Cui, Dacheng Tao, Qi Tian (2019), CVPR 2019; arXiv 1906.10770. <https://arxiv.org/abs/1906.10770>  
  Builds MCAN by cascading modular self-attention and guided cross-attention units into a deep encoder-decoder, rather than using a single shallow co-attention layer.  
  *Bearing on the thesis:* Key evidence that depth of composed attention modules (self + guided cross) matters, i.e. plurality is compositional, not just parallel.
- **Heterogeneous Graph Attention Network** — Xiao Wang, Houye Ji, Chuan Shi et al. (2019), WWW 2019 (The Web Conference, pp. 2022-2032); arXiv 1903.07293. <https://arxiv.org/abs/1903.07293>  
  HAN uses a two-level hierarchy: node-level attention within a metapath and semantic-level attention across metapaths.  
  *Bearing on the thesis:* Strong support: attention at two semantically different granularities is shown necessary; a single flat attention cannot weigh metapaths against neighbours.
- **LXMERT: Learning Cross-Modality Encoder Representations from Transformers** — Hao Tan, Mohit Bansal (2019), EMNLP-IJCNLP 2019 (pp. 5100-5111); arXiv 1908.07490. <https://arxiv.org/abs/1908.07490>  
  Three encoders (object relationship, language, cross-modality), where the cross-modality encoder alternates cross-attention and self-attention sublayers.  
  *Bearing on the thesis:* Contemporaneous, independently-derived confirmation of the ViLBERT design; strengthens the claim that plural attention is convergent rather than incidental.
- **Set Transformer: A Framework for Attention-based Permutation-Invariant Neural Networks** — Juho Lee, Yoonho Lee, Jungtaek Kim et al. (2019), ICML 2019 (PMLR, pp. 3744-3753); arXiv 1810.00825 (Oct 2018). <https://arxiv.org/abs/1810.00825>  
  Introduces induced set attention blocks (ISAB) and pooling by multihead attention (PMA), using a small set of learned inducing points to mediate attention over a large set.  
  *Bearing on the thesis:* The inducing-point/latent-bottleneck idea is the structural ancestor of Perceiver-style cross-attention; shows attention can be factored through a second, smaller attention stage.
- **ViLBERT: Pretraining Task-Agnostic Visiolinguistic Representations for Vision-and-Language Tasks** — Jiasen Lu, Dhruv Batra, Devi Parikh, Stefan Lee (2019), NeurIPS 2019 (vol. 32, pp. 13-23); arXiv 1908.02265. <https://arxiv.org/abs/1908.02265>  
  Two-stream transformer with separate visual and linguistic encoders connected by co-attentional transformer layers that swap key/value streams.  
  *Bearing on the thesis:* The archetypal two-tower plural-attention architecture: modality-specific self-attention plus explicit cross-attention bridges.
- **Bilinear Attention Networks** — Jin-Hwa Kim, Jaehyun Jun, Byoung-Tak Zhang (2018), NeurIPS 2018 (vol. 31, pp. 1564-1574); arXiv 1805.07932. <https://arxiv.org/abs/1805.07932>  
  Extends co-attention to bilinear attention maps that model every pairwise channel interaction between two input sequences, with low-rank residual stacking.  
  *Bearing on the thesis:* Formalises multi-way attention as a bilinear (rather than additive) interaction, making 'plurality' a property of the joint attention tensor rather than of separate heads.
- **Bottom-Up and Top-Down Attention for Image Captioning and Visual Question Answering** — Peter Anderson, Xiaodong He, Chris Buehler et al. (2018), CVPR 2018 (oral); winner, VQA Challenge 2017; arXiv 1707.07998 (2017). <https://arxiv.org/abs/1707.07998>  
  Combines a bottom-up region proposal mechanism (Faster R-CNN over salient objects) with a top-down, task-conditioned attention over those regions.  
  *Bearing on the thesis:* Directly argues for two qualitatively different attention processes operating at different levels, the clearest pre-transformer instance of heterogeneous plural attention.
- **Graph Attention Networks** — Petar Veličković, Guillem Cucurull, Arantxa Casanova et al. (2018), ICLR 2018; arXiv 1710.10903 (2017). <https://arxiv.org/abs/1710.10903>  
  Masked self-attention over graph neighbourhoods with multi-head aggregation, assigning learned per-edge weights without needing the full graph structure up front.  
  *Bearing on the thesis:* Background for the graph branch of the argument; multi-head aggregation here is homogeneous, which is exactly what the heterogeneous successors reject.
- **Modeling Relational Data with Graph Convolutional Networks** — Michael Schlichtkrull, Thomas N. Kipf, Peter Bloem et al. (2018), ESWC 2018 (Springer, pp. 593-607), doi 10.1007/978-3-319-93417-4_38; arXiv 1703.06103 (2017). <https://arxiv.org/abs/1703.06103>  
  R-GCN gives each relation type its own transformation matrix, with basis/block decomposition to control parameter growth across many edge types.  
  *Bearing on the thesis:* Pre-attention precedent for typed, per-relation parameters; establishes the heterogeneity problem that heterogeneous graph attention later solves with attention.
- **Dual Attention Networks for Multimodal Reasoning and Matching** — Hyeonseob Nam, Jung-Woo Ha, Jeonghee Kim (2017), CVPR 2017; arXiv 1611.00471 (Nov 2016). <https://arxiv.org/abs/1611.00471>  
  Dual attention networks that alternately attend over visual and textual features via multiple steps, in both a reasoning (r-DAN) and a matching (m-DAN) variant.  
  *Bearing on the thesis:* Shows two named, structurally distinct attention mechanisms can be composed, and that the right composition depends on task (reasoning vs. retrieval).
- **Hierarchical Question-Image Co-Attention for Visual Question Answering** — Jiasen Lu, Jianwei Yang, Dhruv Batra, Devi Parikh (2016), NIPS 2016 (vol. 29, pp. 289-297); arXiv 1606.00061. <https://arxiv.org/abs/1606.00061>  
  Proposes co-attention that jointly reasons about 'where to look' (image attention) and 'what words to listen to' (question attention), at word, phrase and question levels.  
  *Bearing on the thesis:* Canonical statement of plural attention: two coupled attention streams over distinct modalities outperform a single visual attention stream.
- **Stacked Attention Networks for Image Question Answering** — Zichao Yang, Xiaodong He, Jianfeng Gao et al. (2016), CVPR 2016 (pp. 21-29); arXiv 1511.02274 (Nov 2015). <https://arxiv.org/abs/1511.02274>  
  Introduces a multi-layer ('stacked') attention network that queries an image repeatedly, refining the attended region over successive reasoning steps to answer a question.  
  *Bearing on the thesis:* Early demonstration that a single attention pass is insufficient for compositional grounding; supports the thesis by showing gains from iterated/multiple attention rather than one monolithic map.


## 9. Long-term memory and retrieval as a separate, second attention system

*Verification: **not externally verified** — collected from model knowledge; arXiv/scholarly hosts were blocked and the search budget was exhausted.*


- **ATLAS: Learning to Optimally Memorize the Context at Test Time** ?? — Ali Behrouz, Zeman Li, Praneeth Kacham et al. (2025), arXiv 2505.23735 (Google Research). <https://arxiv.org/abs/2505.23735>  
  Optimises memory over a sliding window of tokens rather than one at a time, with higher-capacity feature maps.  
  *Bearing on the thesis:* Refines test-time memorisation by attacking the online-update bottleneck, showing how the memory system's write rule limits the whole approach.
- **Cartridges: Lightweight and general-purpose long context representations via self-study** ?? — Sabri Eyuboglu et al. (Stanford Hazy Research) (2025), arXiv 2506.06266. <https://arxiv.org/abs/2506.06266>  
  Trains a small reusable KV-cache artifact per corpus via self-generated data, replacing repeated long-context prefill at serving time.  
  *Bearing on the thesis:* Memory as a compiled, amortised object rather than a runtime lookup — a distinct third position between parametric and retrieval memory.
- **Continual Learning via Sparse Memory Finetuning** ?? — Jessy Lin, Luke Zettlemoyer, Barlas Oguz (Meta / UC Berkeley) (2025), arXiv 2510.15103. <https://arxiv.org/abs/2510.15103>  
  Updates only sparsely-activated memory-layer slots during finetuning to absorb new knowledge with less catastrophic forgetting.  
  *Bearing on the thesis:* Connects the memory pathway to continual learning: a separate memory system is also where new knowledge can be written safely. Author list was elided in the source and needs completion.
- **From Human Memory to AI Memory: A Survey on Memory Mechanisms in the Era of LLMs** ?? — Yaxiong Wu, Xinyue Wang, Yue Zhang et al. (2025), arXiv 2504.15965. <https://arxiv.org/abs/2504.15965>  
  Surveys LLM memory mechanisms with a taxonomy organised along object, form and time, drawing analogies to human memory.  
  *Bearing on the thesis:* Provides the taxonomy vocabulary for the dimension and a map of what has been tried; useful for structuring but not itself evidence.
- **It's All Connected: A Journey Through Test-Time Memorization, Attentional Bias, Retention, and Online Optimization (Miras)** ?? — Ali Behrouz, Meisam Razaviyayn, Peilin Zhong et al. (2025), arXiv 2504.13173 (Google Research). <https://arxiv.org/abs/2504.13173>  
  Frames sequence models via attentional bias, retention gate and memory objective, deriving existing designs as special cases.  
  *Bearing on the thesis:* Theoretical backbone: recasts attention and memory as points in one design space, which both unifies and partly dissolves the two-system framing.
- **MoM: Linear Sequence Modeling with Mixture-of-Memories** ?? — Jusen Du, Weigao Sun, Disen Lan et al. (2025), arXiv 2502.13685. <https://arxiv.org/abs/2502.13685> *(also listed above)*  
  Routes tokens to multiple independent memory states, mixing their outputs, to raise capacity while keeping linear complexity.  
  *Bearing on the thesis:* Argues plurality should be internal to the memory system too — many memories rather than one, reducing interference.
- **Nested Learning: The Illusion of Deep Learning Architectures (HOPE)** ?? — Ali Behrouz, Meisam Razaviyayn, Peilin Zhong et al. (2025), NeurIPS 2025 (Google Research). <https://neurips.cc/virtual/2025>  
  Casts models as nested optimisation problems at multiple update frequencies, yielding a continuum of memory rather than discrete modules.  
  *Bearing on the thesis:* Most radical reframing: memory systems differ only in update frequency, so 'two systems' is a special case of a spectrum. WEAKEST CITATION IN THE LIST — no arXiv ID and the URL is a generic NeurIPS landing page, not a paper URL. Re-check first.
- **Test-time regression: a unifying framework for designing sequence models with associative memory** ?? — Ke Alexander Wang, Jiaxin Shi, Emily B. Fox (2025), arXiv 2501.12352. <https://arxiv.org/abs/2501.12352>  
  Shows many sequence layers, attention included, are solving a regression problem at test time, differing in weighting and solver.  
  *Bearing on the thesis:* The sharpest theoretical challenge to the thesis: if attention is already associative memory, 'two systems' may be one mechanism twice.
- **Titans: Learning to Memorize at Test Time** ?? — Ali Behrouz, Peilin Zhong, Vahab Mirrokni (2025), arXiv 2501.00663 (Google Research); venue contested (ICML 2025 and NeurIPS 2025 both reported). <https://arxiv.org/abs/2501.00663>  
  A neural long-term memory module updated at test time by a surprise-based rule, combined with short-term attention and persistent memory.  
  *Bearing on the thesis:* The canonical modern statement of the thesis: short-term attention plus long-term memory plus persistent memory as three cooperating systems. Venue unresolved — do not assert one.
- **A failed attempt to reproduce Infini-attention (Hugging Face engineering report)** ?? — Phuc Nguyen, Leandro von Werra, Thomas Wolf (2024), Hugging Face blog (source in huggingface/blog repository). <https://github.com/huggingface/blog/blob/main/infini-attention.md>  
  Reports a careful but unsuccessful reproduction of Infini-attention, with ablations on gating and memory compression.  
  *Bearing on the thesis:* Essential negative evidence against entry 15's claims; a survey asserting compressive memory works must address this. Could not be fetched — the huggingface/blog repo is outside this session's allowed repositories.
- **HMT: Hierarchical Memory Transformer for Efficient Long Context Language Processing** ~ — He et al. (UCLA) (2024), NAACL 2025 (arXiv 2405.06067). <https://arxiv.org/abs/2405.06067>  
  Imposes a human-inspired hierarchy of sensory, short-term and long-term memory over segment recurrence, as a wrapper around existing models.  
  *Bearing on the thesis:* Directly instantiates multiple memory systems with different timescales, framing plurality as hierarchy. Existence and NAACL 2025 venue corroborated via the official repo OswaldHe/HMT-pytorch; that repo's title omits 'Efficient'.
- **HippoRAG: Neurobiologically Inspired Long-Term Memory for Large Language Models** ?? — Bernal Jimenez Gutierrez, Yiheng Shu, Yu Gu et al. (2024), arXiv 2405.14831; NeurIPS 2024 (reported). <https://arxiv.org/abs/2405.14831>  
  Builds a knowledge-graph index and runs personalised PageRank over it, modelling hippocampal indexing for multi-hop retrieval.  
  *Bearing on the thesis:* Biological grounding for a separate indexing system, and evidence that single-step embedding retrieval fails on multi-hop queries. Title string corroborated only via a third-party reproduction repo.
- **Human-like Episodic Memory for Infinite Context LLMs (EM-LLM)** ?? — Zafeirios Fountas, Martin A. Benfeghoul, Adnan Oomerjee et al. (2024), arXiv 2407.09450 (Huawei Noah's Ark / UCL); ICLR 2025 reported. <https://arxiv.org/abs/2407.09450>  
  Segments context into episodic events via surprise, then retrieves them by a two-stage similarity and temporal-contiguity process, training-free.  
  *Bearing on the thesis:* Imports the episodic/semantic distinction from cognitive science, giving a biological argument that memory is structurally separate from attention.
- **Learning to (Learn at Test Time): RNNs with Expressive Hidden States** ?? — Yu Sun, Xinhao Li, Karan Dalal et al. (2024), arXiv 2407.04620; ICML 2025 (reported). <https://arxiv.org/abs/2407.04620>  
  Makes the recurrent hidden state itself a model updated by self-supervised gradient steps at test time (TTT-Linear, TTT-MLP).  
  *Bearing on the thesis:* Reframes memory as online learning rather than lookup, offering an alternative to attention instead of a companion to it.
- **Leave No Context Behind: Efficient Infinite Context Transformers with Infini-attention** ?? — Tsendsuren Munkhdalai, Manaal Faruqui, Siddharth Gopal (2024), arXiv 2404.07143 (Google); COLM 2024 reported by third parties, unverified. <https://arxiv.org/abs/2404.07143>  
  Adds a compressive associative memory into each attention layer and combines local and long-term retrieval with a learned gate.  
  *Bearing on the thesis:* The strongest architectural claim of two coexisting attention pathways gated together — but see the reproduction failure report in this list.
- **Memory Layers at Scale** ?? — Vincent-Pierre Berges, Barlas Oguz, Daniel Haziza et al. (Meta FAIR) (2024), arXiv 2412.09764 (Meta FAIR); ICLR 2025 reported by third parties. <https://arxiv.org/abs/2412.09764>  
  Scales trainable product-key memory layers to modern LLM sizes, reporting gains on factual tasks at matched compute.  
  *Bearing on the thesis:* Scaling evidence that a sparse memory pathway adds capacity attention-plus-FFN does not, especially for factual recall.
- **Memory3: Language Modeling with Explicit Memory** ?? — Hongkang Yang, Zehao Lin, Wenjin Wang et al. (2024), arXiv 2407.01178 (IAAR Shanghai). <https://arxiv.org/abs/2407.01178>  
  Proposes a third memory form between model parameters and retrieved text — explicit sparse KV memory — arguing for a memory hierarchy by cost.  
  *Bearing on the thesis:* Explicitly argues plurality is the right frame: implicit parametric, explicit KV, and external retrieval as three distinct systems.
- **Retrieval Head Mechanistically Explains Long-Context Factuality** ?? — Wenhao Wu, Yizhong Wang, Guangxuan Xiao et al. (2024), arXiv 2404.15574. <https://arxiv.org/abs/2404.15574> *(also listed above)*  
  Identifies a sparse, intrinsic set of 'retrieval heads' that drive copying from context; pruning them causes hallucination.  
  *Bearing on the thesis:* Strong mechanistic support: a retrieval subsystem already emerges inside ordinary attention, specialised and localised.
- **TransformerFAM: Feedback attention is working memory** ?? — Hwang et al. (Google) (2024), arXiv 2404.09173. <https://arxiv.org/abs/2404.09173>  
  Introduces a feedback loop letting the model attend to its own latent representations, producing a working memory without added weights.  
  *Bearing on the thesis:* Argues the second system can emerge from feedback within existing attention rather than a separate store. Author field incomplete.
- **Focused Transformer: Contrastive Training for Context Scaling** ?? — Szymon Tworkowski, Konrad Staniszewski, Mikolaj Pacek et al. (2023), NeurIPS 2023 (arXiv 2307.03170); LongLLaMA models. <https://arxiv.org/abs/2307.03170>  
  Identifies a distraction problem as memory grows and uses contrastive training to keep relevant and irrelevant keys separable.  
  *Bearing on the thesis:* Complicates the thesis: a larger memory does not help unless the retrieval channel is explicitly trained to stay discriminative at scale.
- **Landmark Attention: Random-Access Infinite Context Length for Transformers** ?? — Amirkeivan Mohtashami, Martin Jaggi (2023), NeurIPS 2023 (arXiv 2305.16300). <https://arxiv.org/abs/2305.16300>  
  Trains landmark tokens that summarise blocks so attention can first select blocks then attend within them, giving random access to long context.  
  *Bearing on the thesis:* A two-stage coarse-then-fine attention: the retrieval step is learned inside the attention mechanism rather than bolted on outside it.
- **Lost in the Middle: How Language Models Use Long Contexts** ?? — Nelson F. Liu, Kevin Lin, John Hewitt et al. (2023), TACL vol. 12 (2024); arXiv 2307.03172. <https://arxiv.org/abs/2307.03172>  
  Documents a U-shaped positional accuracy curve: models reliably use information at the start and end of context but degrade in the middle.  
  *Bearing on the thesis:* The empirical motivation for the whole dimension — attention over a long window is not uniform access, so a real memory system is needed.
- **MemGPT: Towards LLMs as Operating Systems** ?? — Charles Packer, Sarah Wooders, Kevin Lin et al. (2023), arXiv 2310.08560 (UC Berkeley; later Letta). <https://arxiv.org/abs/2310.08560>  
  Applies OS virtual-memory ideas, letting the model page data between a limited context window and external storage via tool calls.  
  *Bearing on the thesis:* Locates the second memory system outside the weights entirely, as an explicit control policy — memory as systems design, not architecture.
- **Retrieval meets Long Context Large Language Models** ?? — Peng Xu, Wei Ping, Xianchao Wu et al. (NVIDIA) (2023), arXiv 2310.03025 (NVIDIA); ICLR 2024 reported. <https://arxiv.org/abs/2310.03025>  
  Compares retrieval augmentation against context-window extension at matched scale and finds the two are complementary, not substitutes.  
  *Bearing on the thesis:* Direct empirical test of the core question — retrieval still helps even with a long window, supporting genuinely separate systems.
- **Scaling Transformer to 1M tokens and beyond with RMT** ?? — Aydar Bulatov, Yuri Kuratov, Mikhail S. Burtsev (2023), arXiv 2304.11062. <https://arxiv.org/abs/2304.11062>  
  Scales the recurrent memory token approach to sequences of up to a million tokens on synthetic retrieval-style benchmarks.  
  *Bearing on the thesis:* Evidence on how far a recurrent memory channel stretches, and a caution that synthetic long-context wins may not transfer to natural text.
- **Unlimiformer: Long-Range Transformers with Unlimited Length Input** ?? — Amanda Bertsch, Uri Alon, Graham Neubig, Matthew R. Gormley (2023), NeurIPS 2023 (arXiv 2305.01625). <https://arxiv.org/abs/2305.01625>  
  Offloads encoder hidden states to a kNN index so each cross-attention head retrieves its own top-k keys, wrapping pretrained models unchanged.  
  *Bearing on the thesis:* Recasts attention itself as retrieval — each head issues its own query to an external index, blurring the line between the two systems.
- **Why do Nearest Neighbor Language Models Work?** ?? — Frank F. Xu, Uri Alon, Graham Neubig (2023), ICML 2023 (arXiv 2301.02828). <https://arxiv.org/abs/2301.02828>  
  Ablates kNN-LM to find the gains come mainly from softmax bottleneck relief and ensembling effects, not memorisation per se.  
  *Bearing on the thesis:* Complicates the thesis: the retrieval channel may help for reasons unrelated to being a memory, cautioning against the two-system reading.
- **Improving Language Models by Retrieving from Trillions of Tokens (RETRO)** ?? — Sebastian Borgeaud, Arthur Mensch, Jordan Hoffmann et al. (DeepMind) (2022), ICML 2022, PMLR v162, pp. 2206-2240 (arXiv 2112.04426). <https://arxiv.org/abs/2112.04426>  
  Conditions an LM on chunk-level neighbours retrieved from a trillion-token database via a dedicated chunked cross-attention pathway.  
  *Bearing on the thesis:* Architecturally separates retrieval cross-attention from self-attention, letting a small model match much larger ones — strong support for plural attention.
- **Memorizing Transformers** ?? — Yuhuai Wu, Markus N. Rabe, DeLesley Hutchins, Christian Szegedy (2022), ICLR 2022 (arXiv 2203.08913). <https://arxiv.org/abs/2203.08913>  
  Adds a non-differentiable kNN lookup over cached (key, value) pairs at a single layer, extending effective context without retraining the memory.  
  *Bearing on the thesis:* Shows a kNN memory can be grafted onto standard attention at one layer, i.e. the second system is a modular add-on rather than a redesign.
- **Recurrent Memory Transformer** ?? — Aydar Bulatov, Yuri Kuratov, Mikhail S. Burtsev (2022), NeurIPS 2022 (arXiv 2207.06881). <https://arxiv.org/abs/2207.06881>  
  Carries information across segments using special memory tokens appended to the input, requiring no change to the Transformer block itself.  
  *Bearing on the thesis:* Memory as dedicated tokens rather than a separate module — tests whether a second system needs separate machinery or just reserved capacity.
- **Generalization through Memorization: Nearest Neighbor Language Models** ?? — Urvashi Khandelwal, Omer Levy, Dan Jurafsky et al. (2020), ICLR 2020 (arXiv 1911.00172). <https://arxiv.org/abs/1911.00172>  
  Interpolates a parametric LM's next-token distribution with a k-nearest-neighbour lookup over a datastore of cached context representations.  
  *Bearing on the thesis:* A pure non-parametric retrieval channel running in parallel with the parametric model — the cleanest instance of a second, distinct memory system.
- **Compressive Transformer for Long-Range Sequence Modelling** ?? — Jack W. Rae, Anna Potapenko, Siddhant M. Jayakumar, Timothy P. Lillicrap (2019), ICLR 2020 (arXiv 1911.05507). <https://arxiv.org/abs/1911.05507>  
  Extends Transformer-XL with a second, compressed memory tier that retains coarse older activations rather than discarding them; introduces PG-19.  
  *Bearing on the thesis:* Explicitly two-tier memory with different retention rates — a concrete heterogeneous memory hierarchy attended alongside local context. NOTE: title likely should be plural 'Transformers'.
- **Large Memory Layers with Product Keys** ?? — Guillaume Lample, Alexandre Sablayrolles, Marc'Aurelio Ranzato (2019), NeurIPS 2019 (arXiv 1907.05242). <https://arxiv.org/abs/1907.05242>  
  A sparsely-accessed key-value memory layer with product-key decomposition enabling fast top-k lookup over very large memory at low compute cost.  
  *Bearing on the thesis:* Memory access as a learned sparse attention over parameters rather than tokens — capacity added along an axis orthogonal to the attention stack.
- **Transformer-XL: Attentive Language Models Beyond a Fixed-Length Context** ?? — Zihang Dai, Zhilin Yang, Yiming Yang et al. (2019), ACL 2019 (arXiv 1901.02860). <https://arxiv.org/abs/1901.02860>  
  Adds segment-level recurrence with a cached hidden-state memory plus relative positional encoding so context persists across segments.  
  *Bearing on the thesis:* The minimal version of the thesis: a cached memory the model attends to alongside the current segment, showing single-window attention is insufficient.
- **End-To-End Memory Networks** ?? — Sainbayar Sukhbaatar, Arthur Szlam, Jason Weston, Rob Fergus (2015), NeurIPS 2015 (arXiv 1503.08895). <https://arxiv.org/abs/1503.08895> *(also listed above)*  
  A recurrent attention mechanism over an explicit external memory, trainable end-to-end with multiple hops of soft memory lookup.  
  *Bearing on the thesis:* Establishes soft attention over an external memory store as a trainable primitive distinct from sequence attention — the direct ancestor of retrieval-as-attention.
- **Neural Turing Machines** ?? — Alex Graves, Greg Wayne, Ivo Danihelka (2014), arXiv (DeepMind). <https://arxiv.org/abs/1410.5401> *(also listed above)*  
  Couples a neural controller to an external differentiable memory matrix addressed by content- and location-based attention, trained end-to-end.  
  *Bearing on the thesis:* The origin point for the thesis: separates fast in-network computation from a slow addressable store, establishing memory access as its own attention-like read/write mechanism.


## 10. Mechanistic interpretability evidence about attention head function and its limits

*Verification: metadata cross-checked against GitHub-hosted arXiv mirrors, `.bib` files and author repos.*


- **Circuit Tracing: Revealing Computational Graphs in Language Models** — Ameisen, Lindsey, Pearce, Gurnee et al. (Anthropic) (2025), Transformer Circuits Thread (Anthropic, non-archival). <https://transformer-circuits.pub/2025/attribution-graphs/methods.html>  
  Presents attribution-graph methodology using cross-layer transcoders to trace computational graphs of a production model on specific prompts, with validation via perturbation.  
  *Bearing on the thesis:* Scales circuit analysis past toy settings; head roles appear as nodes in larger graphs, testing whether head-level plurality survives at frontier scale. Author order verified.
- **On the Biology of a Large Language Model** — Lindsey, Gurnee, Ameisen et al. (Anthropic) (2025), Transformer Circuits Thread (Anthropic, non-archival). <https://transformer-circuits.pub/2025/attribution-graphs/biology.html>  
  Applies attribution graphs to Claude 3.5 Haiku across multi-step reasoning, planning in poetry, multilingual circuits, and unfaithful chain-of-thought.  
  *Bearing on the thesis:* Companion case-study evidence that distinct mechanisms coexist and interact within one model, the strongest scaled-up illustration of computational plurality. Author order verified.
- **When Attention Sink Emerges in Language Models: An Empirical View** ~ — Gu, Pang, Du, Liu, Zhang, Du, Wang, Lin (2025), ICLR 2025 (Spotlight); arXiv Oct 2024. <https://arxiv.org/abs/2410.10781> *(also listed above)*  
  Systematically studies when attention sinks emerge across optimization, data distribution, loss and architecture, showing they appear after sufficient training on enough data.  
  *Bearing on the thesis:* Provides the empirical boundary conditions for the sink confound, strengthening claims that other head specializations are genuine rather than sink artifacts. Full author list verified.
- **Attention Heads of Large Language Models: A Survey** — Zheng, Wang, Huang, Song, Tang, Xiong, Li (2024), arXiv 2024. <https://arxiv.org/abs/2409.03752> *(also listed above)*  
  Surveys identified attention head types and their functions, organizing them into a four-stage cognitive framework and cataloguing experimental methodologies for discovering them.  
  *Bearing on the thesis:* The natural taxonomy anchor for the dimension — collects the scattered evidence that heads occupy distinct functional classes. Use with care: survey taxonomies are interpretive, not empirical results.
- **Differential Transformer** `[HAND-VERIFIED]` — Ye, Dong, Xia, Sun, Zhu, Huang, Wei (Microsoft Research) (2024), arXiv 2024; ICLR 2025 (Oral). <https://arxiv.org/abs/2410.05258> *(also listed above)*  
  Computes attention as the difference of two separate softmax attention maps, cancelling common-mode attention noise and sharpening focus on relevant context.  
  *Bearing on the thesis:* An architectural instantiation of plural attention: two attention mechanisms composed subtractively outperform one, suggesting single-softmax attention is a limiting design choice.
- **DuoAttention: Efficient Long-Context LLM Inference with Retrieval and Streaming Heads** ~ — Xiao, Tang, Zuo et al. (MIT Han lab) (2024), arXiv 2024 (ICLR 2025 acceptance claimed but NOT verified). <https://arxiv.org/abs/2410.10819> *(also listed above)*  
  Splits heads into 'retrieval heads' needing full KV cache and 'streaming heads' needing only recent+sink tokens, then exploits the split for memory-efficient long-context inference.  
  *Bearing on the thesis:* Supports the thesis with engineering payoff: the two-population structure of heads is real enough to be exploited for systems gains, not merely an interpretability narrative.
- **Efficient Streaming Language Models with Attention Sinks** — Xiao, Tian, Chen, Han, Lewis (2024), ICLR 2024 (arXiv Sep 2023). <https://arxiv.org/abs/2309.17453> *(also listed above)*  
  Identifies the 'attention sink' phenomenon — heads dumping probability mass on initial tokens — and exploits it to enable stable streaming inference with a bounded KV cache.  
  *Bearing on the thesis:* Complicates naive head-function readings: a large share of attention mass is a no-op/bias term rather than information routing, so raw attention weights overstate functional engagement.
- **Function Vectors in Large Language Models** — Todd, Li, Sharma, Mueller, Wallace, Bau (2024), ICLR 2024 (arXiv Oct 2023). <https://arxiv.org/abs/2310.15213>  
  Finds that a small set of attention heads transports a compact vector encoding an in-context task, which can be extracted and injected to trigger the task in unrelated contexts.  
  *Bearing on the thesis:* Supports plurality: specific heads carry transferable task-level abstractions, a role qualitatively different from token-level retrieval or copying.
- **Interpreting Attention Layer Outputs with Sparse Autoencoders** ~ — Kissane, Krzyzanowski, Bloom, Conmy, Nanda (2024), arXiv 2024 (ICML 2024 Mechanistic Interpretability workshop claimed but NOT verified). <https://arxiv.org/abs/2406.17759>  
  Trains SAEs on attention layer outputs, decomposing them into interpretable features and using them to identify head roles and previously unnoticed head behaviours.  
  *Bearing on the thesis:* Methodological bridge: shows head-level plurality can be recovered at feature granularity, addressing the superposition objection to clean head attributions.
- **Is This the Subspace You Are Looking for? An Interpretability Illusion for Subspace Activation Patching** — Makelov, Lange, Nanda (2024), ICLR 2024 (arXiv Nov 2023). <https://arxiv.org/abs/2311.17030>  
  Demonstrates that subspace activation patching can produce the intended behavioural change by activating a dormant parallel pathway, giving an illusory sense of having localized a feature.  
  *Bearing on the thesis:* A direct methodological threat to localization claims: apparent head/subspace specialization can be an artifact of the intervention rather than the model. Title uses lowercase 'for'.
- **Massive Activations in Large Language Models** ~ — Sun, Chen, Kolter, Liu (2024), COLM 2024 (arXiv Feb 2024). <https://arxiv.org/abs/2402.17762> *(also listed above)*  
  Documents a few activations with vastly outsized magnitudes that act as fixed, input-independent bias terms and are tightly linked to attention-sink behaviour.  
  *Bearing on the thesis:* Refines the mechanism behind sinks, showing part of attention's apparent structure is implementing implicit bias rather than head-specific computation.
- **Retrieval Head Mechanistically Explains Long-Context Factuality** — Wu, Wang, Xiao, Peng, Fu (2024), arXiv 2024; ICLR 2025 (Oral). <https://arxiv.org/abs/2404.15574> *(also listed above)*  
  Identifies a small, sparse, intrinsic set of 'retrieval heads' responsible for copying information from long contexts; masking them causes hallucination while masking other heads does not.  
  *Bearing on the thesis:* Strong support: capability is concentrated in a tiny identifiable head subset, implying attention is functionally partitioned rather than uniformly distributed. Author order verified as Wenhao Wu, Yizhong Wang, Guangxuan Xiao, Hao Peng, Yao Fu.
- **Successor Heads: Recurring, Interpretable Attention Heads In The Wild** — Gould, Ong, Ogden, Conmy (2024), ICLR 2024 (arXiv Dec 2023). <https://arxiv.org/abs/2312.09230>  
  Identifies heads that increment ordinal sequence elements (numbers, days, months) and shows they arise across model scales and architectures via a shared abstract 'numeric' representation.  
  *Bearing on the thesis:* Supports plurality and universality: a distinct head type recurs across independently trained models, arguing that head specialization is convergent rather than incidental.
- **Transcoders Find Interpretable LLM Feature Circuits** — Dunefsky, Chlenski, Nanda (2024), NeurIPS 2024. <https://arxiv.org/abs/2406.11944>  
  Introduces transcoders that approximate MLP sublayers with sparse interpretable maps, enabling input-invariant circuit analysis spanning attention and MLP components.  
  *Bearing on the thesis:* Complicates a head-only thesis by making MLP contributions legible, clarifying which parts of a circuit heads actually own.
- **Vision Transformers Need Registers** — Darcet, Oquab, Mairal, Bojanowski (2024), ICLR 2024 (Oral; Outstanding Paper Award) — award status VERIFIED; arXiv Sep 2023. <https://arxiv.org/abs/2309.16588>  
  Identifies high-norm artifact tokens in ViT feature maps used by the model as scratch storage, and fixes them by adding dedicated 'register' tokens.  
  *Bearing on the thesis:* Cross-modal evidence that attention spontaneously allocates distinct token roles (computation vs. storage), supporting functional differentiation inside attention beyond language models.
- **Copy Suppression: Comprehensively Understanding an Attention Head** — McDougall, Conmy, Rushing, McGrath, Nanda (2023), arXiv 2023; published at 7th BlackboxNLP Workshop (EMNLP 2024) under the revised title 'Copy Suppression: Comprehensively Understanding a Motif in Language Model Attention Heads'. <https://arxiv.org/abs/2310.04625>  
  Gives a near-complete account of GPT-2 head L10H7, showing it suppresses the logit of tokens already present in context, explaining a large fraction of its behaviour on the full distribution.  
  *Bearing on the thesis:* Supports plurality with unusual rigour — a head whose function is negative/regulatory rather than retrieval, showing head roles are not merely variations on 'attend and copy'.
- **Does Circuit Analysis Interpretability Scale? Evidence from Multiple Choice Capabilities in Chinchilla** — Lieberum, Rahtz, Kramár, Nanda, Irving, Shah, Mikulik (2023), arXiv 2023. <https://arxiv.org/abs/2307.09458>  
  Applies circuit-analysis techniques to 70B Chinchilla on multiple-choice questions, finding recognizable head types (e.g. correct-letter heads) but only partial mechanistic accounts.  
  *Bearing on the thesis:* Tests scalability of head-level plurality; partially supports it while showing identified heads generalize imperfectly. AUTHOR LIST CORRECTED — the claimed 'Rajamanoharan, Conmy' are not authors of this paper.
- **In-Context Learning Creates Task Vectors** — Hendel, Geva, Globerson (2023), Findings of EMNLP 2023. <https://arxiv.org/abs/2310.15916>  
  Shows in-context learning compresses a demonstration set into a single task vector in hidden state, which then conditions the model's behaviour on the query.  
  *Bearing on the thesis:* Complicates a purely head-centric story: the locus of the mechanism is a residual-stream vector, so head plurality must be read as the machinery that writes such vectors, not the endpoint.
- **Interpretability in the Wild: a Circuit for Indirect Object Identification in GPT-2 small** — Wang, Variengien, Conmy, Shlegeris, Steinhardt (2023), ICLR 2023. <https://arxiv.org/abs/2211.00593>  
  Reverse-engineers a 26-head circuit in GPT-2 small for indirect object identification, assigning distinct roles (name movers, S-inhibition, duplicate token, previous token, backup name movers).  
  *Bearing on the thesis:* Directly supports plurality: a single behaviour is implemented by many heads with non-interchangeable, mutually dependent roles. Title corrected — published form uses lowercase 'small'.
- **The Hydra Effect: Emergent Self-repair in Language Model Computations** — McGrath, Rahtz, Kramár, Mikulik, Legg (2023), arXiv 2023. <https://arxiv.org/abs/2307.15771>  
  Shows that ablating one attention head causes other heads to compensate, so single-head ablation systematically understates that head's true causal contribution.  
  *Bearing on the thesis:* Seriously complicates the thesis: redundancy and self-repair mean head roles are not cleanly separable, and ablation-based specialization claims are biased downward. Title corrected — published form is 'Computations' (plural), not 'Computation'.
- **In-context Learning and Induction Heads** — Olsson, Elhage, Nanda et al. (Anthropic) (2022), Transformer Circuits Thread (Anthropic, non-archival); also arXiv:2209.11895. <https://arxiv.org/abs/2209.11895>  
  Identifies induction heads as a specific, recurring head type implementing prefix-matching-and-copying, and argues they drive the bulk of in-context learning, with a phase-change signature during training.  
  *Bearing on the thesis:* Strongest single piece of evidence that a named, specialized head type carries a distinct capability — the canonical existence proof for functionally differentiated attention.
- **Toy Models of Superposition** — Elhage, Hume, Olsson et al. (Anthropic) (2022), Transformer Circuits Thread (Anthropic, non-archival); also arXiv:2209.10652. <https://arxiv.org/abs/2209.10652>  
  Shows networks represent more features than dimensions by placing them in superposition, and characterizes when features are monosemantic vs. polysemantic.  
  *Bearing on the thesis:* Complicates the thesis: if heads/neurons superpose many features, clean 'one head = one function' attributions may be an artifact of privileged bases rather than true modularity.
- **A Mathematical Framework for Transformer Circuits** — Elhage, Nanda, Olsson et al. (Anthropic) (2021), Transformer Circuits Thread (Anthropic, non-archival). <https://transformer-circuits.pub/2021/framework/index.html>  
  Decomposes attention-only transformers into interpretable circuits via the QK/OV factorization, residual-stream-as-communication-channel view, and identifies composition of heads across layers.  
  *Bearing on the thesis:* Foundational for the plural-attention thesis: establishes that heads are individually analyzable computational units with distinct read/write roles rather than an undifferentiated pooled mechanism.
- **Attention is not all you need: pure attention loses rank doubly exponentially with depth** — Dong, Cordonnier, Loukas (2021), ICML 2021. <https://arxiv.org/abs/2103.03404> *(also listed above)*  
  Proves that self-attention without skip connections or MLPs converges doubly exponentially to a rank-1 matrix, and that skip connections and MLPs counteract this collapse.  
  *Bearing on the thesis:* Theoretical limit of attention alone: attention is insufficient in isolation, motivating hybrid/plural designs rather than more of the same mechanism.
- **Talking-Heads Attention** — Shazeer, Lan, Cheng, Ding, Hou (2020), arXiv 2020. <https://arxiv.org/abs/2003.02436> *(also listed above)*  
  Inserts learned linear projections across the heads dimension before and after softmax, letting heads exchange information instead of operating independently.  
  *Bearing on the thesis:* Architectural evidence that strict head independence is suboptimal — plurality benefits from explicit inter-head communication, not just more parallel heads.
- **Analyzing Multi-Head Self-Attention: Specialized Heads Do the Heavy Lifting, the Rest Can Be Pruned** — Voita, Talbot, Moiseev, Sennrich, Titov (2019), ACL 2019. <https://arxiv.org/abs/1905.09418> *(also listed above)*  
  Characterizes head roles (positional, syntactic, rare-token) in NMT transformers and shows most heads can be pruned with little loss once specialized heads are retained.  
  *Bearing on the thesis:* Early and direct support: heads are demonstrably non-equivalent, with a specialized minority carrying the functional load.
- **Are Sixteen Heads Really Better than One?** — Michel, Levy, Neubig (2019), NeurIPS 2019. <https://arxiv.org/abs/1905.10650> *(also listed above)*  
  Shows large fractions of heads can be removed at test time with minimal performance degradation, and that many layers function with a single head.  
  *Bearing on the thesis:* Complicates the thesis: heavy redundancy means multiplicity of heads is partly overcapacity, so plurality must be argued functionally rather than by head count.
- **Attention is not Explanation** — Jain, Wallace (2019), NAACL 2019. <https://arxiv.org/abs/1902.10186>  
  Shows attention weights correlate poorly with gradient-based importance and that adversarial attention distributions can yield identical predictions.  
  *Bearing on the thesis:* Central methodological caution: functional claims about heads cannot rest on attention maps alone and require causal intervention.
- **Attention is not not Explanation** — Wiegreffe, Pinter (2019), EMNLP-IJCNLP 2019. <https://arxiv.org/abs/1908.04626>  
  Rebuts the prior result by arguing the adversarial distributions are not achievable under proper training and proposing stricter baselines for explanation claims.  
  *Bearing on the thesis:* Frames the debate the mechanistic-interpretability literature answers with causal methods, motivating patching/ablation over attention inspection.
- **Is Attention Interpretable?** — Serrano, Smith (2019), ACL 2019. <https://arxiv.org/abs/1906.03731>  
  Uses intermediate-representation erasure to test whether high-attention components are the ones that matter, finding attention magnitude is only a weak guide to importance.  
  *Bearing on the thesis:* Reinforces that head-level claims need ablation-based evidence; supports the shift to circuit-style methodology.
- **What Does BERT Look At? An Analysis of BERT's Attention** — Clark, Khandelwal, Levy, Manning (2019), BlackboxNLP Workshop @ ACL 2019. <https://arxiv.org/abs/1906.04341> *(also listed above)*  
  Finds individual BERT heads attending to identifiable linguistic relations (direct objects, coreferent mentions, determiners) and quantifies syntactic probing accuracy of heads.  
  *Bearing on the thesis:* Early evidence of per-head linguistic specialization, and the origin of the caveat that many heads attend broadly to [SEP] or delimiters.


## 11. Alternatives to attention entirely, and what their failure modes reveal (linear/kernel/low-rank attention, token-mixing MLPs and Fourier mixing, long convolutions and SSMs, modern linear RNNs — RWKV, RetNet, Mamba/Mamba-2, GLA, DeltaNet, TTT — and the recall–throughput tradeoff literature)

*Verification: metadata cross-checked against GitHub-hosted arXiv mirrors, `.bib` files and author repos.*


- **Mamba-3: Improved Sequence Modeling using State Space Principles** — Aakash Lahoti, Kevin Y. Li, Berlin Chen, Caitlin Wang, Aviv Bick, J. Zico Kolter, Tri Dao, Albert Gu (2026), ICLR 2026; arXiv 2603.15569 (submitted 16 Mar 2026). <https://arxiv.org/abs/2603.15569>  
  An inference-first SSM adding trapezoidal (higher-order) discretization, a complex/rotational state transition enabling state tracking, and a MIMO formulation that shifts decoding from memory-bound to compute-bound.  
  *Bearing on the thesis:* Latest iteration: directly addresses the state-tracking limitation identified by Merrill et al. and Grazzi et al. from within the SSM family, testing whether a single mechanism can absorb the capabilities plurality was invoked to supply.
- **DeltaProduct: Improving State-Tracking in Linear RNNs via Householder Products** ~ — Julien Siems, Timur Carstensen, Arber Zela, Frank Hutter, Massimiliano Pontil, Riccardo Grazzi (2025), arXiv 2502.10297 (v1 was titled 'DeltaProduct: Increasing the Expressivity of DeltaNet Through Products of Householders'). <https://arxiv.org/abs/2502.10297>  
  Generalizes DeltaNet's rank-1 state transition to a product of n_h Householder matrices per token, giving a tunable dial between expressivity and cost and provably stronger state-tracking.  
  *Bearing on the thesis:* Shows expressivity is a continuous knob within one mechanism family rather than a binary attention/no-attention choice — arguing for a spectrum rather than a discrete plurality.
- **Gated Delta Networks: Improving Mamba2 with Delta Rule** — Songlin Yang, Jan Kautz, Ali Hatamizadeh (2025), ICLR 2025; arXiv 2412.06464 (Dec 2024). <https://arxiv.org/abs/2412.06464>  
  Combines Mamba2's scalar decay gating with DeltaNet's targeted delta-rule update, plus an efficient chunkwise kernel; the resulting Gated DeltaNet outperforms both parents.  
  *Bearing on the thesis:* Explicit demonstration that two memory-management mechanisms are complementary rather than redundant — plurality operating inside a single layer. Now shipping in Qwen3-Next.
- **Kimi Linear: An Expressive, Efficient Attention Architecture** — Kimi Team (Moonshot AI) (2025), arXiv 2510.26692. <https://arxiv.org/abs/2510.26692> *(also listed above)*  
  Introduces Kimi Delta Attention (KDA), a fine-grained gated delta-rule variant, in a 3:1 KDA-to-MLA hybrid; reports 75% KV-cache reduction and up to 6x decoding throughput at 1M context.  
  *Bearing on the thesis:* Recent frontier evidence that the hybrid ratio has stabilized around 3:1-8:1 across independent labs, suggesting a converged empirical answer to 'how much attention is needed'.
- **Log-Linear Attention** ~ — Han Guo, Songlin Yang, Tarushii Goel, Eric P. Xing, Tri Dao, Yoon Kim (2025), arXiv 2506.04761. <https://arxiv.org/abs/2506.04761>  
  Replaces the fixed-size state with a logarithmically growing set of hierarchical hidden states (Fenwick-tree partitioning), giving O(log n) memory and O(n log n) training — between linear attention and full attention.  
  *Bearing on the thesis:* Reframes the debate as a continuum: state size need not be O(1) or O(n). This partially dissolves the binary that motivates hybrids, suggesting a single well-designed mixer might suffice.
- **MiniMax-01: Scaling Foundation Models with Lightning Attention** ~ — MiniMax (Aonian Li et al.) (2025), arXiv 2501.08313. <https://arxiv.org/abs/2501.08313> *(also listed above)*  
  Scales lightning (linear) attention to a 456B-parameter MoE model with a 7:1 linear-to-softmax layer ratio, supporting 1M-token training and 4M-token inference context.  
  *Bearing on the thesis:* Largest-scale evidence that the hybrid ratio survives at frontier scale; the retained 1-in-8 softmax layers are a deliberate, empirically-tuned admission that linear attention alone is insufficient.
- **MoM: Linear Sequence Modeling with Mixture-of-Memories** — Jusen Du, Weigao Sun, Disen Lan, Jiaxi Hu, Yu Cheng (2025), arXiv 2502.13685. <https://arxiv.org/abs/2502.13685> *(also listed above)*  
  Uses a router to direct tokens to multiple independent memory states (with a shared always-active memory), expanding total memory capacity without the quadratic cost of attention.  
  *Bearing on the thesis:* Direct instantiation of plurality *within* the recurrent mechanism — many memories instead of one — explicitly motivated by hippocampal theta-gamma multiplexing.
- **Titans: Learning to Memorize at Test Time** — Ali Behrouz, Peilin Zhong, Vahab Mirrokni (2025), arXiv 2501.00663 (submitted Dec 2024); no proceedings version confirmed in searches. <https://arxiv.org/abs/2501.00663> *(also listed above)*  
  Introduces a neural long-term memory module trained at test time with a surprise-based update and momentum/forgetting, composed with short-term attention in three architectural variants.  
  *Bearing on the thesis:* Directly architecturalizes plurality: short-term attention, long-term neural memory, and persistent memory are three explicitly separate subsystems rather than one mixer.
- **Understanding the Skill Gap in Recurrent Language Models: The Role of the Gather-and-Aggregate Mechanism** — Aviv Bick, Eric Xing, Albert Gu (2025), arXiv 2504.18574. <https://arxiv.org/abs/2504.18574>  
  Identifies a two-stage Gather-and-Aggregate circuit implemented by a small number of heads in both Transformers and SSMs, and shows recurrent models' in-context deficits localize to weak G&A heads.  
  *Bearing on the thesis:* Mechanistic evidence that the gap is carried by a few specialized heads rather than being diffuse — which is precisely why sparse hybridization (a handful of attention layers) works so well.
- **Unlocking State-Tracking in Linear RNNs Through Negative Eigenvalues** — Riccardo Grazzi, Julien Siems, Arber Zela, Jörg K. H. Franke, Frank Hutter, Massimiliano Pontil (2025), ICLR 2025 (Oral); arXiv 2411.12537 (Nov 2024). <https://arxiv.org/abs/2411.12537>  
  Identifies the [0,1] eigenvalue restriction on state-transition matrices as the cause of linear RNNs' state-tracking failure and shows extending the range to [-1,1] enables parity and modular counting at no cost.  
  *Bearing on the thesis:* Important complication: a claimed fundamental limit turned out to be a parameterization choice. Cautions against treating any current empirical gap as evidence a second mechanism is required.
- **An Empirical Study of Mamba-based Language Models** — Roger Waleffe, et al. (NVIDIA) (2024), arXiv 2406.07887. <https://arxiv.org/abs/2406.07887> *(also listed above)*  
  Trains 8B-parameter Mamba, Mamba-2, hybrid, and Transformer models on identical 1.1T/3.5T-token data, finding pure SSMs lag on in-context learning and recall while an 8%-attention hybrid matches or exceeds the Transformer.  
  *Bearing on the thesis:* The best-controlled large-scale evidence for the thesis: at matched data and scale, plurality wins and pure single-mechanism models lose on exactly the predicted capabilities.
- **Gated Linear Attention Transformers with Hardware-Efficient Training** — Songlin Yang, Bailin Wang, Yikang Shen, Rameswar Panda, Yoon Kim (2024), ICML 2024; arXiv 2312.06635 (Dec 2023). <https://arxiv.org/abs/2312.06635>  
  Adds data-dependent per-key-dimension forget gates to linear attention and supplies FLASHLINEARATTENTION, a chunkwise-parallel kernel that is competitive with FlashAttention on short sequences.  
  *Bearing on the thesis:* Shows gating (selective forgetting) is the ingredient that lifts linear attention to Transformer-competitive quality, isolating a specific axis along which mixers differ.
- **Griffin: Mixing Gated Linear Recurrences with Local Attention for Efficient Language Models** — Soham De, Samuel L. Smith, Anushan Fernando, Aleksandar Botev, et al. (Google DeepMind) (2024), arXiv 2402.19427. <https://arxiv.org/abs/2402.19427> *(also listed above)*  
  Introduces the RG-LRU gated linear recurrent unit and two models: Hawk (pure recurrent) and Griffin (RG-LRU interleaved with local attention), with Griffin-14B matching Llama-2 on far less training data.  
  *Bearing on the thesis:* Large-lab confirmation that recurrence plus *local* attention extrapolates beyond training length while pure attention does not — plurality buying a capability neither part has alone.
- **Hymba: A Hybrid-head Architecture for Small Language Models** `[HAND-VERIFIED]` — Xin Dong, Yonggan Fu, Shizhe Diao, Wonmin Byeon, Zijia Chen, et al. (NVIDIA) (2024), arXiv 2411.13676. <https://arxiv.org/abs/2411.13676> *(also listed above)*  
  Runs attention heads and SSM heads in *parallel within the same layer* (rather than interleaving layers), adds learnable meta-tokens, and combines with cross-layer KV sharing and sliding-window attention.  
  *Bearing on the thesis:* The purest architectural statement of the thesis: two mechanisms operating simultaneously on the same input, with attention giving high-resolution recall and SSM giving efficient summarization.
- **Jamba: A Hybrid Transformer-Mamba Language Model** ~ — Opher Lieber, et al. (AI21 Labs) (2024), arXiv 2403.19887. <https://arxiv.org/abs/2403.19887> *(also listed above)*  
  Releases the first production-scale hybrid: 52B total / 12B active parameters interleaving Transformer, Mamba, and MoE layers at a 1:7 attention-to-Mamba ratio, with 256K context on a single 80GB GPU.  
  *Bearing on the thesis:* Production validation of the thesis, and its ablations report that pure Mamba fails in-context-learning formats that the hybrid handles — attributed to attention's induction-head capability.
- **Just read twice: closing the recall gap for recurrent language models** — Simran Arora, Aman Timalsina, Aaryan Singhal, Benjamin Spector, Sabri Eyuboglu, Xinyi Zhao, Ashish Rao, Atri Rudra, Christopher Ré (2024), arXiv 2407.05483. <https://arxiv.org/abs/2407.05483>  
  Shows recurrent models' recall failures depend on data *ordering* relative to the query, and that simply repeating the context (JRT) or using a non-causal prefix-LM variant recovers much of the gap.  
  *Bearing on the thesis:* Complicates the thesis productively: part of the recall gap is an inference-protocol artifact, not an irreducible architectural limit — so the case for a second mechanism must be argued carefully.
- **Learning to (Learn at Test Time): RNNs with Expressive Hidden States** — Yu Sun, Xinhao Li, Karan Dalal, Jiarui Xu, Arjun Vikram, et al. (2024), arXiv 2407.04620. <https://arxiv.org/abs/2407.04620> *(also listed above)*  
  Makes the RNN hidden state itself a model (linear layer or MLP) updated by self-supervised gradient steps at test time, so state capacity grows with model size rather than being a fixed matrix.  
  *Bearing on the thesis:* Reframes sequence mixing as online learning, adding a genuinely distinct mechanism family to the taxonomy and attacking the fixed-state bottleneck from a new direction.
- **Mechanistic Design and Scaling of Hybrid Architectures** — Michael Poli, Armin W. Thomas, Eric Nguyen, Pragaash Ponnusamy, et al. (2024), arXiv 2403.17844. <https://arxiv.org/abs/2403.17844> *(also listed above)*  
  Introduces MAD, a suite of six synthetic unit tests (in-context/fuzzy/noisy recall, selective copying, compression, memorization) that correlate with scaling-law performance, then runs 500+ models to derive hybrid design rules.  
  *Bearing on the thesis:* Provides the design methodology for plural architectures: it shows different primitives score on disjoint synthetic tasks, so the optimal stack is provably heterogeneous rather than uniform.
- **Never Train from Scratch: Fair Comparison of Long-Sequence Models Requires Data-Driven Priors** — Ido Amos, Jonathan Berant, Ankit Gupta (2024), ICLR 2024 (Oral); arXiv 2310.02980 (Oct 2023). <https://arxiv.org/abs/2310.02980>  
  Shows that self-supervised pretraining on only the downstream task's own data closes nearly the entire SSM-vs-Transformer gap on Long Range Arena, with vanilla Transformers matching S4.  
  *Bearing on the thesis:* The most serious methodological challenge in this collection: much of the apparent architectural advantage was a random-initialization artifact. Any plurality claim resting on LRA numbers must be re-examined.
- **Parallelizing Linear Transformers with the Delta Rule over Sequence Length** — Songlin Yang, Bailin Wang, Yu Zhang, Yikang Shen, Yoon Kim (2024), NeurIPS 2024; arXiv 2406.06484. <https://arxiv.org/abs/2406.06484>  
  Gives a chunkwise-parallel algorithm (via WY/Householder representation) for DeltaNet's sequential delta rule, enabling scaling to 1.3B parameters; DeltaNet beats Mamba/GLA on recall-intensive tasks.  
  *Bearing on the thesis:* Demonstrates that the recall gap is partly an artifact of *write rule*, not of constant-state memory per se — a key complication for simple 'attention vs. RNN' framings.
- **RNNs are not Transformers (Yet): The Key Bottleneck on In-context Retrieval** ~ — Kaiyue Wen, Xingyu Dang, Kaifeng Lyu (2024), arXiv 2402.18510 (only arXiv/CoRR listing found; reported ICLR acceptance not confirmed). <https://arxiv.org/abs/2402.18510> *(also listed above)*  
  Proves chain-of-thought improves RNNs but does not close the Transformer gap, with in-context retrieval as the specific bottleneck; adding retrieval augmentation or a single attention layer restores parity.  
  *Bearing on the thesis:* Theory-side counterpart to Zoology, and notable for the constructive half: *one* attention layer suffices, which is the minimal form of the plural-mechanism claim.
- **Repeat After Me: Transformers are Better than State Space Models at Copying** — Samy Jelassi, David Brandfonbrener, Sham M. Kakade, Eran Malach (2024), ICML 2024; arXiv 2402.01032. <https://arxiv.org/abs/2402.01032> *(also listed above)*  
  Proves a two-layer Transformer can copy strings of length exponential in its width while any fixed-state GSSM is information-theoretically bounded, and confirms the gap empirically in pretrained models.  
  *Bearing on the thesis:* The cleanest separation result: a constant-size state is a hard information bottleneck for verbatim copying, so no amount of training fixes it — a genuine limit requiring a second mechanism.
- **Samba: Simple Hybrid State Space Models for Efficient Unlimited Context Language Modeling** — Liliang Ren, Yang Liu, Yadong Lu, Yelong Shen, Chen Liang, Weizhu Chen (Microsoft) (2024), arXiv 2406.07522. <https://arxiv.org/abs/2406.07522> *(also listed above)*  
  Layer-wise interleaves Mamba with sliding-window attention and MLPs; the 3.8B model trained on 4K context extrapolates to 256K with perfect passkey retrieval and linear-time decoding.  
  *Bearing on the thesis:* Shows the division of labor concretely — Mamba as compressed recurrent memory, sliding-window attention as precise recent recall — with length extrapolation as the emergent payoff.
- **Simple linear attention language models balance the recall-throughput tradeoff** — Simran Arora, Sabri Eyuboglu, Michael Zhang, Aman Timalsina, Silas Alberti, Dylan Zinsley, James Zou, Atri Rudra, Christopher Ré (2024), ICML 2024; arXiv 2402.18668. <https://arxiv.org/abs/2402.18668> *(also listed above)*  
  Proves a recall-memory tradeoff frontier and introduces BASED, mixing Taylor-approximation linear attention (global, low-precision recall) with small sliding-window attention (local, exact recall).  
  *Bearing on the thesis:* Among the strongest direct evidence for plurality: it shows the two mechanisms occupy different points on a *provable* frontier, so combining them is principled rather than empirical patching.
- **The Expressive Capacity of State Space Models: A Formal Language Perspective** — Yash Sarrof, Yana Veitsman, Michael Hahn (2024), NeurIPS 2024; arXiv 2405.17394. <https://arxiv.org/abs/2405.17394> *(also listed above)*  
  Characterizes which regular languages diagonal SSMs can recognize, showing they handle star-free languages and bounded counting but not modular counting, and identifies a gating-related optimization barrier.  
  *Bearing on the thesis:* Refines the Merrill et al. picture with a fine-grained formal-language map of where SSM and attention capabilities diverge, giving the plural argument precise boundaries rather than slogans.
- **The Hedgehog & the Porcupine: Expressive Linear Attentions with Softmax Mimicry** — Michael Zhang, Kush Bhatia, Hermann Kumbong, Christopher Ré (2024), ICLR 2024; arXiv 2402.04347. <https://arxiv.org/abs/2402.04347>  
  Attributes linear attention's quality gap to loss of low-entropy spikiness and monotonic score ordering, and learns an MLP feature map trained to match softmax attention weights.  
  *Bearing on the thesis:* Locates the deficiency in a concrete distributional property of the attention weights rather than in capacity, and enables cheap conversion of pretrained Transformers into linear-attention models.
- **The Illusion of State in State-Space Models** ~ — William Merrill, Jackson Petty, Ashish Sabharwal (2024), ICML 2024 (one secondary source lists COLM 2024 — venue not fully resolved); arXiv 2404.08819. <https://arxiv.org/abs/2404.08819> *(also listed above)*  
  Shows S4/Mamba-style SSMs lie in the complexity class L-uniform TC0 and therefore, like Transformers, cannot solve inherently sequential state-tracking problems such as permutation composition.  
  *Bearing on the thesis:* Refutes the naive 'SSMs are recurrent so they track state' claim: the recurrence is linear/diagonal and buys no expressivity over attention on this axis. Both mechanisms share this ceiling.
- **The Mamba in the Llama: Distilling and Accelerating Hybrid Models** — Junxiong Wang, Daniele Paliotta, Avner May, Alexander M. Rush, Tri Dao (2024), arXiv 2408.15237. <https://arxiv.org/abs/2408.15237>  
  Distills pretrained Transformers into hybrid Mamba models by reusing attention projection weights, retaining ~25% of attention layers, plus a hardware-aware speculative decoding algorithm for the hybrid.  
  *Bearing on the thesis:* Shows the plural architecture can be reached by conversion rather than pretraining, and empirically locates the retained-attention fraction (~25%) at which chat-benchmark quality is preserved.
- **Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality** — Tri Dao, Albert Gu (2024), ICML 2024; arXiv 2405.21060. <https://arxiv.org/abs/2405.21060> *(also listed above)*  
  Establishes structured state space duality (SSD), showing masked attention and SSMs are two views of semiseparable matrices, and derives Mamba-2 with 2-8x faster training.  
  *Bearing on the thesis:* The strongest theoretical unification: it reframes attention and SSMs as one algebraic family, which both supports plurality (many instantiations) and complicates it (they are not truly different mechanisms).
- **Zoology: Measuring and Improving Recall in Efficient Language Models** — Simran Arora, Sabri Eyuboglu, Aman Timalsina, Isys Johnson, Michael Poli, James Zou, Atri Rudra, Christopher Ré (2024), ICLR 2024; arXiv 2312.04927 (Dec 2023). <https://arxiv.org/abs/2312.04927>  
  Attributes nearly all of the gattentionless-model quality gap to multi-query associative recall (MQAR), introduces the MQAR synthetic probe, and shows required state size scales with the number of key-value pairs.  
  *Bearing on the thesis:* The empirical backbone of the whole debate: it converts a vague quality gap into one measurable capability with a state-size lower bound, explaining *why* a second mechanism is needed.
- **Hungry Hungry Hippos: Towards Language Modeling with State Space Models** — Daniel Y. Fu, Tri Dao, Khaled K. Saab, Armin W. Thomas, Atri Rudra, Christopher Ré (2023), ICLR 2023; arXiv 2212.14052 (Dec 2022). <https://arxiv.org/abs/2212.14052>  
  Diagnoses that SSMs fail at associative recall and token comparison, introduces the H3 layer with a shift-SSM plus multiplicative interactions, and shows two attention layers close most of the remaining gap.  
  *Bearing on the thesis:* Pivotal for the thesis: the first paper to isolate *which* capability SSMs lack and to demonstrate that a tiny hybrid attention budget repairs it — the empirical origin of the hybrid consensus.
- **Hyena Hierarchy: Towards Larger Convolutional Language Models** — Michael Poli, Stefano Massaroli, Eric Nguyen, Daniel Y. Fu, Tri Dao, et al. (2023), ICML 2023; arXiv 2302.10866. <https://arxiv.org/abs/2302.10866>  
  Builds a subquadratic attention replacement from interleaved implicit long convolutions and data-controlled elementwise gating, matching Transformer quality at moderate scale.  
  *Bearing on the thesis:* Shows a third mechanism class (long convolution + gating) reaching parity, reinforcing that no single mixing primitive is uniquely necessary.
- **Mamba: Linear-Time Sequence Modeling with Selective State Spaces** — Albert Gu, Tri Dao (2023), COLM 2024 (Oral); arXiv 2312.00752 (Dec 2023). <https://arxiv.org/abs/2312.00752>  
  Makes SSM parameters input-dependent (selective), sacrificing convolutional computability, and recovers speed with a hardware-aware parallel scan; matches Transformers up to ~3B parameters.  
  *Bearing on the thesis:* The central non-attention challenger. Selectivity gives content-dependence — previously attention's exclusive property — while keeping constant-size state, sharpening rather than dissolving the recall tradeoff.
- **RWKV: Reinventing RNNs for the Transformer Era** — Bo Peng, Eric Alcaide, Quentin Anthony, Alon Albalak, et al. (2023), Findings of EMNLP 2023; arXiv 2305.13048. <https://arxiv.org/abs/2305.13048>  
  Introduces a linear-attention-style architecture with time-decay weighted key-value mixing that trains in parallel like a Transformer and infers as an RNN, scaled to 14B parameters.  
  *Bearing on the thesis:* First large-scale demonstration that a non-attention mixer can be trained at foundation-model scale, moving the debate from toy benchmarks to production systems.
- **Retentive Network: A Successor to Transformer for Large Language Models** — Yutao Sun, Li Dong, Shaohan Huang, Shuming Ma, Yuqing Xia, Jilong Xue, Jianyong Wang, Furu Wei (2023), arXiv 2307.08621 (Microsoft Research). <https://arxiv.org/abs/2307.08621>  
  Proposes retention, a decay-weighted linear attention admitting three equivalent forms — parallel (training), recurrent (O(1) inference), and chunkwise recurrent (long sequences).  
  *Bearing on the thesis:* Crystallizes the parallel/recurrent duality that makes plural mixers practical; the three-form equivalence is the engineering precondition for hybrid stacks.
- **Efficiently Modeling Long Sequences with Structured State Spaces** — Albert Gu, Karan Goel, Christopher Ré (2022), ICLR 2022; arXiv 2111.00396 (Oct 2021). <https://arxiv.org/abs/2111.00396>  
  Introduces S4, a structured (normal-plus-low-rank) parameterization of state space models making them computable as long convolutions, with breakthrough Long Range Arena results including Path-X.  
  *Bearing on the thesis:* The seminal non-attention long-range mixer; establishes an entirely separate lineage (continuous-time SSMs) from which most subsequent plural-mixer work descends.
- **FNet: Mixing Tokens with Fourier Transforms** — James Lee-Thorp, Joshua Ainslie, Ilya Eckstein, Santiago Ontanon (2022), NAACL 2022 (aclanthology 2022.naacl-main); arXiv 2105.03824 (May 2021). <https://arxiv.org/abs/2105.03824>  
  Replaces the self-attention sublayer with an unparameterized 2D Fourier transform, retaining 92-97% of BERT GLUE accuracy at substantially higher throughput.  
  *Bearing on the thesis:* Strong support: a mixer with zero learned parameters and no content-dependence recovers most of the benefit, implying much of what attention contributes is generic token mixing, not selection.
- **The Devil in Linear Transformer** — Zhen Qin, Xiaodong Han, Weixuan Sun, Dongxu Li, Lingpeng Kong, Nick Barnes, Yiran Zhong (2022), EMNLP 2022; arXiv 2210.10340. <https://arxiv.org/abs/2210.10340>  
  Diagnoses unbounded gradients from attention-normalization and attention dilution over long sequences as the causes of linear attention's degradation, and proposes TransNormer to fix both.  
  *Bearing on the thesis:* Early, precise failure analysis showing linear attention's problems are partly numerical/normalization pathologies rather than pure capacity limits — a recurring complication for the thesis.
- **Linear Transformers Are Secretly Fast Weight Programmers** — Imanol Schlag, Kazuki Irie, Jürgen Schmidhuber (2021), ICML 2021; arXiv 2102.11174. <https://arxiv.org/abs/2102.11174>  
  Identifies linear attention with Schmidhuber's fast weight programmers, diagnoses capacity collapse from unbounded sum updates, and introduces the delta rule as a bounded write operation.  
  *Bearing on the thesis:* Theoretical bridge that reframes mixing as memory writing; the delta rule it introduced is the ancestor of DeltaNet/Gated DeltaNet and thus of most modern plural-mixer designs.
- **Long Range Arena: A Benchmark for Efficient Transformers** — Yi Tay, Mostafa Dehghani, Samira Abnar, Yikang Shen, Dara Bahri, et al. (2021), ICLR 2021; arXiv 2011.04006 (Nov 2020). <https://arxiv.org/abs/2011.04006>  
  Introduces six long-context tasks (ListOps, byte-level text/retrieval, image, Pathfinder, Path-X) with a standardized protocol for comparing efficient attention variants.  
  *Bearing on the thesis:* The evaluation substrate the entire field standardized on; the S4 Path-X result on this benchmark is what launched the SSM lineage. Its validity is directly challenged by 'Never Train from Scratch'.
- **MLP-Mixer: An all-MLP Architecture for Vision** ~ — Ilya Tolstikhin, Neil Houlsby, Alexander Kolesnikov, et al. (2021), NeurIPS 2021; arXiv 2105.01601. <https://arxiv.org/abs/2105.01601>  
  Shows a pure-MLP architecture alternating token-mixing and channel-mixing MLPs matches ViT on image classification at scale.  
  *Bearing on the thesis:* Evidence that the transformer's power lies in the alternating mix/channel block structure rather than attention specifically — a core premise of the plural-mixer thesis.
- **Nyströmformer: A Nyström-Based Algorithm for Approximating Self-Attention** — Yunyang Xiong, Zhanpeng Zeng, Rudrasis Chakraborty, Mingxing Tan, Glenn Fung, Yin Li, Vikas Singh (2021), AAAI 2021; arXiv 2102.03902. <https://arxiv.org/abs/2102.03902>  
  Applies the Nyström method to landmark-subsample the softmax attention matrix, reconstructing it in linear time without a kernel feature map.  
  *Bearing on the thesis:* Another distinct approximation family (sampling rather than kernelization), showing the space of viable mixers is broad rather than a single alternative.
- **Pay Attention to MLPs** ~ — Hanxiao Liu, Zihang Dai, David R. So, Quoc V. Le (2021), NeurIPS 2021; arXiv 2105.08050. <https://arxiv.org/abs/2105.08050>  
  Proposes gMLP, a gated spatial-projection MLP block, and finds it matches Transformers on vision and most NLP but needs a small attention component (aMLP) for tasks requiring cross-token alignment.  
  *Bearing on the thesis:* Directly supports plurality: the paper's own finding is that a static mixer suffices almost everywhere but a *small amount* of attention is needed for the residual alignment-heavy cases.
- **Rethinking Attention with Performers** — Krzysztof Choromanski, Valerii Likhosherstov, David Dohan, et al. (2021), ICLR 2021; arXiv 2009.14794 (Sept 2020). <https://arxiv.org/abs/2009.14794>  
  Introduces FAVOR+, an unbiased random-feature estimator of the softmax kernel giving linear-time/space attention with provable approximation guarantees.  
  *Bearing on the thesis:* Supports the thesis that softmax attention is not privileged — it can be unbiasedly estimated by a cheaper mixer — while its quality gap on recall tasks later became evidence that the approximation is not free.
- **Linformer: Self-Attention with Linear Complexity** — Sinong Wang, Belinda Z. Li, Madian Khabsa, Han Fang, Hao Ma (2020), arXiv 2006.04768 (no conference version found in any citation index searched). <https://arxiv.org/abs/2006.04768>  
  Argues the attention matrix is approximately low-rank and projects keys/values to a fixed dimension k, yielding O(n) attention.  
  *Bearing on the thesis:* A low-rank alternative mixer; its fixed projection breaks causal/autoregressive use, which is itself evidence that one mixer cannot serve all regimes.
- **Transformers are RNNs: Fast Autoregressive Transformers with Linear Attention** — Angelos Katharopoulos, Apoorv Vyas, Nikolaos Pappas, François Fleuret (2020), ICML 2020 (PMLR v119); arXiv 2006.16236. <https://arxiv.org/abs/2006.16236>  
  Replaces softmax attention with a kernel feature map so attention becomes a linear-time associative sum, and shows the resulting autoregressive model is exactly an RNN with a matrix-valued hidden state.  
  *Bearing on the thesis:* Foundational for the plural view: it establishes that 'attention' is one point in a family of mixers, and that the recurrent form is a genuine alternative rather than an approximation artifact.


## 12. Neuroscience and cognitive science of multiple attention systems

*Verification: **not externally verified** — collected from model knowledge; arXiv/scholarly hosts were blocked and the search budget was exhausted.*


- **Semi-supervised multimodal representation learning through a global workspace** ?? — Devillers, Maytié & VanRullen (2024), IEEE Transactions on Neural Networks and Learning Systems (arXiv 2023). <https://arxiv.org/abs/2306.15711>  
  Trains a shared global workspace linking modality-specific encoders using cycle-consistency, requiring only limited paired multimodal data.  
  *Bearing on the thesis:* Working implementation of the VanRullen-Kanai blueprint: multiple heterogeneous specialists coordinated through one workspace.
- **Transformers and cortical waves: encoders for pulling in context across time** ?? — Muller, Churchland & Sejnowski (2024), Trends in Neurosciences (arXiv preprint). <https://arxiv.org/abs/2401.14267>  
  Suggests travelling cortical waves encode temporal context in a manner functionally comparable to the transformer's wide input context window.  
  *Bearing on the thesis:* Proposes a non-attentional biological mechanism achieving what attention achieves in transformers — an alternative route to the same function.
- **Building transformers from neurons and astrocytes** ~ — Kozachkov, Kastanenka & Krotov (2023), PNAS 120(34). <https://doi.org/10.1073/pnas.2219150120>  
  Proposes that tripartite neuron-astrocyte synapses can implement the normalization and multiplicative operations required for transformer self-attention.  
  *Bearing on the thesis:* Offers a candidate biological substrate for transformer-style attention, bearing on whether ML attention has any neural analogue at all.
- **Consciousness in Artificial Intelligence: Insights from the Science of Consciousness** ~ — Butlin, Long, Elmoznino, et al. (19 authors) (2023), arXiv preprint. <https://arxiv.org/abs/2308.08708>  
  Derives indicator properties from leading neuroscientific theories of consciousness, including global workspace theory, and assesses current AI systems against them.  
  *Bearing on the thesis:* Provides the checklist that distinguishes genuine workspace architectures from superficial attention-based imitations of them.
- **Coordination Among Neural Modules Through a Shared Global Workspace** ~ — Goyal, Didolkar, Lamb, et al. (incl. Mozer & Bengio) (2022), ICLR 2022 (arXiv preprint 2021). <https://arxiv.org/abs/2103.01197>  
  Introduces a limited-capacity shared workspace through which specialist neural modules communicate via attention, enforcing a bottleneck on inter-module bandwidth.  
  *Bearing on the thesis:* The clearest ML instantiation of plural-modules-plus-shared-bottleneck, importing global workspace theory into deep architectures.
- **Relating transformers to models and neural representations of the hippocampal formation** ~ — Whittington, Warren & Behrens (2022), ICLR 2022. <https://arxiv.org/abs/2112.04035>  
  Shows transformers with recurrent positional encodings reproduce hippocampal-entorhinal representations such as place and grid cells.  
  *Bearing on the thesis:* Argues transformer attention maps onto a specific biological memory circuit rather than onto attention systems per se — a caution about loose analogies.
- **The Perceiver Architecture is a Functional Global Workspace** ?? — Juliani, Kanai & Sasai (2022), Proceedings of the Annual Meeting of the Cognitive Science Society (CogSci 2022). <https://cognitivesciencesociety.org/cogsci-2022/>  
  Argues the Perceiver's latent bottleneck and iterative cross-attention functionally implement the core properties of a global workspace.  
  *Bearing on the thesis:* Explicitly identifies an existing attention architecture as a workspace, linking the ML bottleneck design to the biological plural-modules account.
- **Deep learning and the Global Workspace Theory** ~ — VanRullen & Kanai (2021), Trends in Neurosciences 44(9):692-704 (arXiv 2020). <https://arxiv.org/abs/2012.10390>  
  Proposes building a global workspace as a shared latent space linking multiple pretrained unimodal deep networks via translation and broadcast.  
  *Bearing on the thesis:* Concrete blueprint for wiring heterogeneous specialized networks through one workspace — plural specialists, single shared representation.
- **Guided Search 6.0: An updated model of visual search** ?? — Wolfe (2021), Psychonomic Bulletin & Review 28:1060-1092. <https://doi.org/10.3758/s13423-020-01859-9>  
  Extends Guided Search with multiple parallel guiding forces — bottom-up salience, top-down feature guidance, scene syntax/semantics, history and value.  
  *Bearing on the thesis:* An explicitly heterogeneous architecture: several distinct guidance sources combine into a priority map, a direct model of hybrid plural attention.
- **Perceiver: General Perception with Iterative Attention** ~ — Jaegle, Gimeno, Brock, et al. (2021), ICML 2021. <https://arxiv.org/abs/2103.03206> *(also listed above)*  
  Uses asymmetric cross-attention to project very large inputs into a small latent array, then applies latent self-attention, decoupling compute from input size.  
  *Bearing on the thesis:* Introduces two structurally different attention operations in one model (cross into bottleneck, self within it) — heterogeneity of attention type by design.
- **Recurrent Independent Mechanisms** ~ — Goyal, Lamb, et al. (incl. Bengio & Schölkopf) (2021), ICLR 2021 (arXiv preprint 2019). <https://arxiv.org/abs/1909.10893>  
  Decomposes a recurrent model into sparsely interacting mechanisms that compete via attention for input and communicate only intermittently.  
  *Bearing on the thesis:* Demonstrates that a plurality of competing, sparsely-coupled attention-mediated mechanisms improves out-of-distribution generalization.
- **A domain-general cognitive core defined in multimodally parcellated human cortex** ?? — Assem, Glasser, Van Essen & Duncan (2020), Cerebral Cortex 30(8):4361-4380. <https://doi.org/10.1093/cercor/bhaa023>  
  Uses HCP multimodal parcellation to delineate a core set of multiple-demand parcels with a surrounding penumbra, at high anatomical precision.  
  *Bearing on the thesis:* Gives the domain-general system sharp anatomical boundaries, letting plural specialized systems and the general core be distinguished empirically.
- **Attention in psychology, neuroscience, and machine learning** ~ — Lindsay (2020), Frontiers in Computational Neuroscience 14:29. <https://doi.org/10.3389/fncom.2020.00029>  
  Reviews attention across the three fields, mapping psychological and neural attention types onto machine-learning attention mechanisms and noting where the correspondence breaks.  
  *Bearing on the thesis:* The essential bridging survey: shows biological attention is plural while ML attention largely is not, which is the core of the thesis.
- **Conscious processing and the global neuronal workspace hypothesis** ~ — Mashour, Roelfsema, Changeux & Dehaene (2020), Neuron 105(5):776-798. <https://doi.org/10.1016/j.neuron.2020.01.026>  
  Consolidates two decades of evidence for global neuronal workspace theory, including ignition dynamics and its dissociation from unconscious processing.  
  *Bearing on the thesis:* Current authoritative statement of the workspace architecture that AI global-workspace models cite as their biological warrant.
- **A rhythmic theory of attention** ~ — Fiebelkorn & Kastner (2019), Trends in Cognitive Sciences 23(2):87-101. <https://doi.org/10.1016/j.tics.2018.11.009>  
  Proposes attention is intrinsically rhythmic, alternating at theta frequency between sampling the attended location and shifting to alternatives.  
  *Bearing on the thesis:* Reframes plurality in time: rather than parallel systems, one system time-multiplexes between competing states — a serious alternative reading.
- **Towards Interpretable Reinforcement Learning Using Attention Augmented Agents** ?? — Mott, Zoran, Chrzanowski, Wierstra & Rezende (2019), NeurIPS 2019. <https://arxiv.org/abs/1906.02500>  
  Adds a query-based spatial attention bottleneck to RL agents, yielding attention maps that expose what the policy relies on, including top-down and bottom-up queries.  
  *Bearing on the thesis:* Separates query-driven from salience-driven selection inside an agent, mirroring the biological dorsal/ventral distinction.
- **How biological attention mechanisms improve task performance in a large-scale visual system model** ~ — Lindsay & Miller (2018), eLife 7:e38105. <https://doi.org/10.7554/eLife.38105>  
  Applies biologically observed attentional gain modulations at different layers of a CNN and measures the resulting performance changes on challenging visual tasks.  
  *Bearing on the thesis:* Rare direct test of whether biological attention mechanisms actually help artificial systems — evidence bearing on transferability of plural attention.
- **Thalamic functions in distributed cognitive control** ?? — Halassa & Kastner (2017), Nature Neuroscience 20(12):1669-1679. <https://doi.org/10.1038/nn.4658>  
  Argues the thalamus, especially mediodorsal and pulvinar nuclei, actively regulates cortical communication rather than merely relaying signals.  
  *Bearing on the thesis:* Introduces a subcortical arbitration layer that coordinates among cortical attention systems — the routing substrate plurality requires.
- **The Consciousness Prior** ~ — Bengio (2017), arXiv preprint. <https://arxiv.org/abs/1709.08568>  
  Posits that a low-dimensional conscious state, extracted by attention from a large unconscious representation, supports sparse factorized predictions expressible in language.  
  *Bearing on the thesis:* Frames the attentional bottleneck as an inductive bias rather than a resource limit, motivating much of the subsequent modular-plus-workspace ML work.
- **Rhythms for cognition: communication through coherence** ~ — Fries (2015), Neuron 88(1):220-235. <https://doi.org/10.1016/j.neuron.2015.09.034>  
  Develops the communication-through-coherence hypothesis: effective connectivity is gated by rhythmic phase alignment between sending and receiving populations.  
  *Bearing on the thesis:* Supplies a routing mechanism by which distinct systems can be selectively coupled — how plural modules could share a channel without interference.
- **Show, Attend and Tell: Neural Image Caption Generation with Visual Attention** ~ — Xu, Ba, Kiros, et al. (incl. Bengio) (2015), ICML 2015. <https://arxiv.org/abs/1502.03044>  
  Introduces soft and hard visual attention for image captioning and compares them directly within one model family.  
  *Bearing on the thesis:* Presents two distinct attention mechanisms side by side with different training regimes — early evidence of mechanism plurality within ML itself.
- **Dorsal and ventral attention systems: distinct neural circuits but collaborative roles** ?? — Vossel, Geng & Fink (2014), The Neuroscientist 20(2):150-159. <https://doi.org/10.1177/1073858413494269>  
  Reviews evidence that the dorsal and ventral systems are anatomically distinct yet functionally interdependent rather than strictly segregated.  
  *Bearing on the thesis:* Complicates naive plurality: the systems are separable but collaborative, arguing against fully modular independence.
- **Recurrent Models of Visual Attention** ~ — Mnih, Heess, Graves & Kavukcuoglu (2014), NeurIPS 2014. <https://arxiv.org/abs/1406.6247>  
  Formulates visual attention as a sequential decision problem in which an RNN selects glimpse locations, trained with REINFORCE since the choice is non-differentiable.  
  *Bearing on the thesis:* The hard-attention lineage: selection as discrete action rather than soft weighting, a genuinely different mechanism class from transformer attention.
- **The attention system of the human brain: 20 years after** ~ — Petersen & Posner (2012), Annual Review of Neuroscience 35:73-89. <https://doi.org/10.1146/annurev-neuro-062111-150525>  
  Updates the three-network account with two decades of imaging evidence, refining the executive network into separable frontoparietal and cingulo-opercular components.  
  *Bearing on the thesis:* Shows the plural account surviving and subdividing further under evidence, rather than collapsing back to a unitary mechanism.
- **Top-down versus bottom-up attentional control: a failed theoretical dichotomy** ~ — Awh, Belopolsky & Theeuwes (2012), Trends in Cognitive Sciences 16(8):437-443. <https://doi.org/10.1016/j.tics.2012.06.010>  
  Argues the two-way top-down/bottom-up split is inadequate and adds selection history as an irreducible third category of control.  
  *Bearing on the thesis:* Directly shows a two-mechanism account failing and requiring a third — evidence that the right number of attention systems is greater than commonly assumed.
- **A taxonomy of external and internal attention** ~ — Chun, Golomb & Turk-Browne (2011), Annual Review of Psychology 62:73-101. <https://doi.org/10.1146/annurev.psych.093008.100427>  
  Organizes attention research along an external (perceptual) versus internal (memory, response, task-set) division with subtypes under each.  
  *Bearing on the thesis:* The explicit taxonomy of attention kinds — the single most useful organizing reference for arguing attention is plural by type of target.
- **Value-driven attentional capture** ~ — Anderson, Laurent & Yantis (2011), PNAS 108(25):10367-10371. <https://doi.org/10.1073/pnas.1104047108>  
  Demonstrates that previously reward-associated features capture attention even when task-irrelevant and physically non-salient.  
  *Bearing on the thesis:* Empirically instantiates a control source reducible to neither goals nor salience, supporting the third-category argument.
- **Visual attention: The past 25 years** ?? — Carrasco (2011), Vision Research 51(13):1484-1525. <https://doi.org/10.1016/j.visres.2011.04.012>  
  Comprehensive review of covert attention, separating endogenous from exogenous attention and cataloguing their differing effects on early vision.  
  *Bearing on the thesis:* Documents systematic behavioural and physiological differences between two covert attention types, resisting their unification.
- **Attention, uncertainty, and free-energy** ~ — Feldman & Friston (2010), Frontiers in Human Neuroscience 4:215. <https://doi.org/10.3389/fnhum.2010.00215>  
  Casts attention as the optimization of precision (inverse variance) on prediction errors within a predictive-coding free-energy framework.  
  *Bearing on the thesis:* The strongest unificationist alternative: attention is not a mechanism at all but precision-weighting, which would dissolve the plurality question.
- **The multiple-demand (MD) system of the primate brain: mental programs for intelligent behaviour** ~ — Duncan (2010), Trends in Cognitive Sciences 14(4):172-179. <https://doi.org/10.1016/j.tics.2010.01.004>  
  Identifies a domain-general frontoparietal system recruited across diverse demanding tasks, proposed to assemble task-specific mental programs.  
  *Bearing on the thesis:* The domain-general counterpoint: alongside specialized attention systems there is a general-purpose controller, implying a mixed rather than purely modular architecture.
- **The normalization model of attention** ~ — Reynolds & Heeger (2009), Neuron 61(2):168-185. <https://doi.org/10.1016/j.neuron.2009.01.002>  
  Unifies apparently contradictory attentional gain effects (contrast vs response gain) under a divisive normalization computation.  
  *Bearing on the thesis:* The strongest unificationist challenge: one canonical computation reproduces many attention phenomena, pressuring claims of mechanistic plurality.
- **The reorienting system of the human brain: from environment to theory of mind** ~ — Corbetta, Patel & Shulman (2008), Neuron 58(3):306-324. <https://doi.org/10.1016/j.neuron.2008.04.017>  
  Elaborates the ventral reorienting system as a circuit-breaker interacting with the dorsal system, extending its role beyond perception.  
  *Bearing on the thesis:* Specifies the interaction protocol between two attention systems — plurality requires coordination, not just coexistence.
- **Top-down versus bottom-up control of attention in the prefrontal and posterior parietal cortices** ~ — Buschman & Miller (2007), Science 315(5820):1860-1862. <https://doi.org/10.1126/science.1138071>  
  Simultaneous recordings show top-down search is led by prefrontal cortex while bottom-up pop-out is led by parietal cortex, with different synchrony bands.  
  *Bearing on the thesis:* Neurophysiological evidence that two control modes run on physically different substrates and frequency channels.
- **Feature-based attention in visual cortex** ~ — Maunsell & Treue (2006), Trends in Neurosciences 29(6):317-322. <https://doi.org/10.1016/j.tins.2006.04.001>  
  Reviews evidence that attention to features operates globally across the visual field, independently of spatial attention.  
  *Bearing on the thesis:* Establishes feature-based attention as a mechanism with different spatial scope from spatial attention — plurality along the dimension of what is selected.
- **Control of goal-directed and stimulus-driven attention in the brain** ~ — Corbetta & Shulman (2002), Nature Reviews Neuroscience 3(3):201-215. <https://doi.org/10.1038/nrn755>  
  Distinguishes a dorsal frontoparietal system for goal-directed selection from a ventral system for stimulus-driven reorienting.  
  *Bearing on the thesis:* The dorsal/ventral split is the second major axis of plurality: two anatomically distinct attention systems with different computational jobs.
- **Testing the efficiency and independence of attentional networks** ~ — Fan, McCandliss, Sommer, Raz & Posner (2002), Journal of Cognitive Neuroscience 14(3):340-347. <https://doi.org/10.1162/089892902317361886>  
  Introduces the Attention Network Test, a single behavioural paradigm yielding separate efficiency scores for alerting, orienting, and executive control.  
  *Bearing on the thesis:* Direct behavioural evidence that the putative networks are dissociable and largely independent — the empirical backbone of the plural claim.
- **Computational modelling of visual attention** ~ — Itti & Koch (2001), Nature Reviews Neuroscience 2:194-203. <https://doi.org/10.1038/35058500>  
  Reviews saliency-map models in which multiple feature channels are computed in parallel and combined into a single topographic priority map.  
  *Bearing on the thesis:* Architecturally important: many parallel specialized channels feeding one bottleneck — the template for plural-input/single-selection designs.
- **Feature-based attention influences motion processing gain in macaque visual cortex** ~ — Treue & Martinez-Trujillo (1999), Nature 399:575-579. <https://doi.org/10.1038/21176>  
  Shows attention to a motion direction multiplicatively scales MT neuron responses across the field, supporting a feature-similarity gain account.  
  *Bearing on the thesis:* The key single-unit evidence that feature-based selection is a distinct, spatially global mechanism.
- **Predictive coding in the visual cortex: a functional interpretation of some extra-classical receptive-field effects** ~ — Rao & Ballard (1999), Nature Neuroscience 2:79-87. <https://doi.org/10.1038/4580>  
  Shows a hierarchical predictive-coding network with feedback carrying predictions and feedforward carrying residual errors reproduces end-stopping and other extra-classical effects.  
  *Bearing on the thesis:* Background for the precision/attention account; establishes the generative-model substrate on which unificationist theories of attention rest.
- **A neuronal model of a global workspace in effortful cognitive tasks** ~ — Dehaene, Kerszberg & Changeux (1998), PNAS 95(24):14529-14534. <https://doi.org/10.1073/pnas.95.24.14529>  
  Simulates a workspace of long-range cortical neurons that ignite to broadcast information among otherwise encapsulated specialized processors.  
  *Bearing on the thesis:* The canonical architecture pairing many specialized modules with one narrow shared broadcast channel — the biological template for plural-modules-plus-bottleneck.
- **Neural mechanisms of selective visual attention** ~ — Desimone & Duncan (1995), Annual Review of Neuroscience 18:193-222. <https://doi.org/10.1146/annurev.ne.18.030195.001205>  
  Advances biased competition: attention emerges from competitive interactions among stimulus representations biased by top-down signals, not a separate spotlight module.  
  *Bearing on the thesis:* A partial counterweight — derives attentional effects from a single competitive principle, so plurality must be argued at the level of biasing sources.
- **Shifting visual attention between objects and locations: evidence from normal and parietal lesion subjects** ?? — Egly, Driver & Rafal (1994), Journal of Experimental Psychology: General 123(2):161-177. <https://doi.org/10.1037/0096-3445.123.2.161>  
  Demonstrates same-object advantages in cueing, dissociating object-based from purely space-based attentional selection, with asymmetric parietal lesion effects.  
  *Bearing on the thesis:* Adds object-based selection as a further distinct selection format alongside spatial and feature-based.
- **The attention system of the human brain** ~ — Posner & Petersen (1990), Annual Review of Neuroscience 13:25-42. <https://doi.org/10.1146/annurev.ne.13.030190.000325>  
  Proposes that attention is not a single faculty but an organ system comprising separable networks for alerting, orienting, and executive control, each with distinct anatomy.  
  *Bearing on the thesis:* The foundational statement of plural attention in biology: the field's canonical rejection of a single monolithic attention mechanism.
- **A feature-integration theory of attention** ~ — Treisman & Gelade (1980), Cognitive Psychology 12(1):97-136. <https://doi.org/10.1016/0010-0285(80)90005-5>  
  Proposes that features are registered preattentively in parallel while focal attention is required to bind them into objects.  
  *Bearing on the thesis:* Establishes two qualitatively different processing regimes (parallel preattentive vs serial attentive) — plurality of mode, not just of network.


## 13. Prior surveys, taxonomies and position papers on attention (survey-of-surveys / gap analysis for a "plural attention" survey)

*Verification: metadata cross-checked against GitHub-hosted arXiv mirrors, `.bib` files and author repos.*


- **Efficient Attention Mechanisms for Large Language Models: A Survey** — Yutao Sun, Zhenyu Li, Yike Zhang, Tengyu Pan, Bowen Dong, Yuyi Guo, Jianyong Wang (2025), arXiv 2025 (submitted 25 Jul 2025). <https://arxiv.org/abs/2507.19595>  
  Recent survey of linear and sparse attention families and their integration into large-scale LLMs, including hybrid deployments.  
  *Bearing on the thesis:* Documents the current state of the mechanism zoo and, importantly, the emergence of hybrids that mix linear and softmax attention — an existence proof for the plural architecture the thesis advocates.
- **Native Sparse Attention: Hardware-Aligned and Natively Trainable Sparse Attention** `[HAND-VERIFIED]` — Jingyang Yuan, Huazuo Gao, Damai Dai, et al. (15 authors, DeepSeek) (2025), arXiv 2025; ACL 2025. <https://arxiv.org/abs/2502.11089> *(also listed above)*  
  Combines three parallel attention branches — coarse token compression, selective fine-grained tokens, and a sliding window — with learned gating, trainable end to end and hardware-aligned.  
  *Bearing on the thesis:* Production-scale evidence for the thesis: three structurally different attention pathways run concurrently and are gated per token, rather than one mechanism being chosen.
- **Speed Always Wins: A Survey on Efficient Architectures for Large Language Models** `[HAND-VERIFIED]` — Weigao Sun, Jiaxi Hu, Yucheng Zhou, et al. (15 authors) (2025), arXiv 2025. <https://arxiv.org/abs/2508.09834> *(also listed above)*  
  Survey of 449 papers on efficient LLM architectures covering linear sequence modelling, sparse sequence modelling, efficient full attention, sparse mixture-of-experts, hybrid architectures, and diffusion LLMs.  
  *Bearing on the thesis:* Its 'hybrid architectures' category is an explicit, up-to-date taxonomy slot for heterogeneous mixers running together, making it the best single reference for positioning the thesis against 2025 practice.
- **The Sparse Frontier: Sparse Attention Trade-offs in Transformer LLMs** — Piotr Nawrot, Robert Li, Renjie Huang, Sebastian Ruder, Kelly Marchisio, Edoardo M. Ponti (2025), arXiv 2025. <https://arxiv.org/abs/2504.17768> *(also listed above)*  
  Large-scale controlled comparison of training-free sparse attention patterns across model scales, sequence lengths and task types, mapping where each pattern degrades.  
  *Bearing on the thesis:* Directly supports the thesis: no single sparse attention pattern is best across tasks and lengths, and the isolated failure modes differ by pattern — an empirical argument for running several patterns together.
- **A Survey of Mamba** ~ — Haohao Qu, Liangbo Ning, Rui An, Wenqi Fan, Tyler Derr, Xin Xu, Qing Li (2024), arXiv 2024. <https://arxiv.org/abs/2408.01129>  
  Survey of Mamba/selective state-space models: architectural foundations, adaptation techniques, and applications across modalities.  
  *Bearing on the thesis:* Consolidates the leading non-attention mixer family, supplying the comparison baseline needed to argue that plural attention outperforms replacing attention wholesale.
- **A Survey on Efficient Inference for Large Language Models** — Zixuan Zhou, Xuefei Ning, Ke Hong, et al. (15 authors) (2024), arXiv 2024. <https://arxiv.org/abs/2404.14294>  
  Surveys LLM inference efficiency across data-level, model-level and system-level optimisations, including attention and KV-cache optimisation.  
  *Bearing on the thesis:* Supplies the deployment-cost frame: plural attention must be justified against system-level alternatives that achieve similar gains without architectural change.
- **Attention Heads of Large Language Models: A Survey** — Zifan Zheng, Yezhaohui Wang, Yuxin Huang, Shichao Song, Bo Tang, Feiyu Xiong, Zhiyu Li (2024), arXiv 2024. <https://arxiv.org/abs/2409.03752> *(also listed above)*  
  Surveys mechanistic-interpretability findings on specialised attention heads, organised by a four-stage cognitive framework (knowledge recalling, in-context identification, latent reasoning, expression preparation), plus a taxonomy of discovery methods.  
  *Bearing on the thesis:* The single most important survey for the thesis: it catalogues empirically identified, functionally distinct head types, showing plural attention already emerges inside homogeneous multi-head layers and could be designed for explicitly.
- **Beyond the Limits: A Survey of Techniques to Extend the Context Length in Large Language Models** — Xindi Wang, Mahsa Salmani, Parsa Omidi, Xiangyu Ren, Mehdi Rezagholizadeh, Armaghan Eshaghi (2024), arXiv 2024; IJCAI 2024 (Survey Track, proceedings/2024/917). <https://arxiv.org/abs/2402.02244>  
  Reviews context-extension techniques categorised by architectural modification (position encoding, altered attention) and by pipeline phase (training, fine-tuning, inference).  
  *Bearing on the thesis:* Its phase-based taxonomy shows attention modifications are routinely combined with non-attention interventions, weakening any claim that a single mechanism change suffices.
- **Differential Transformer** `[HAND-VERIFIED]` — Tianzhu Ye, Li Dong, Yuqing Xia, Yutao Sun, Yi Zhu, Gao Huang, Furu Wei (2024), arXiv 2024; ICLR 2025. <https://arxiv.org/abs/2410.05258> *(also listed above)*  
  Computes attention as the difference between two separate softmax attention maps, cancelling common-mode attention noise and sharpening focus on relevant context.  
  *Bearing on the thesis:* Demonstrates that two attention maps composed by subtraction outperform one, making it the cleanest minimal proof that plural attention within a head yields real gains.
- **Hymba: A Hybrid-head Architecture for Small Language Models** `[HAND-VERIFIED]` — Xin Dong, Yonggan Fu, Shizhe Diao, et al. (13 authors, NVIDIA) (2024), arXiv 2024; ICLR 2025. <https://arxiv.org/abs/2411.13676> *(also listed above)*  
  Runs attention heads and Mamba SSM heads in parallel within the same layer, plus learnable meta-tokens and KV-cache sharing, for strong small-model efficiency.  
  *Bearing on the thesis:* The clearest existing realisation of the thesis: qualitatively different mixers operate side by side inside one layer rather than in alternating blocks, and the paper reports complementary roles for each head type.
- **Mamba-360: Survey of State Space Models as Transformer Alternative for Long Sequence Modelling: Methods, Applications, and Challenges** — Badri Narayana Patro, Vijay Srinivas Agneeswaran (2024), arXiv 2024; Engineering Applications of Artificial Intelligence 159:111279, 2025. <https://arxiv.org/abs/2404.16112>  
  Categorises state-space models by foundational structure (gating, structural, recurrent) and benchmarks them across long-sequence domains including vision, speech and time series.  
  *Bearing on the thesis:* Provides the cross-domain evidence base for where SSMs beat and lose to attention, which the thesis needs to argue for heterogeneous rather than substitutive design.
- **Repeat After Me: Transformers are Better than State Space Models at Copying** — Samy Jelassi, David Brandfonbrener, Sham M. Kakade, Eran Malach (2024), arXiv 2024; ICML 2024. <https://arxiv.org/abs/2402.01032> *(also listed above)*  
  Theoretical and empirical demonstration that fixed-size-state models fail at copying and retrieval from long context, while attention-based models succeed.  
  *Bearing on the thesis:* Identifies the specific capability attention provides that recurrent mixers cannot, giving a principled criterion for which mechanism belongs in a heterogeneous stack.
- **State Space Model for New-Generation Network Alternative to Transformers: A Survey** — Xiao Wang, Shiao Wang, Yuhe Ding, et al. (16 authors, Anhui University) (2024), arXiv 2024 (v1 15 Apr 2024). <https://arxiv.org/abs/2404.09516>  
  Reviews the principle of state space models, their relationship to RNNs and Transformers, and downstream applications, maintained alongside the Event-AHU Mamba paper list.  
  *Bearing on the thesis:* Frames SSMs as a wholesale replacement for attention — the strongest form of the position the thesis argues against, and therefore necessary to engage directly.
- **The Illusion of State in State-Space Models** — William Merrill, Jackson Petty, Ashish Sabharwal (2024), arXiv 2024; ICML 2024 (PMLR v235). <https://arxiv.org/abs/2404.08819> *(also listed above)*  
  Proves state-space models are confined to TC0 like Transformers, so they cannot solve permutation composition or other genuine state-tracking problems despite their recurrent appearance.  
  *Bearing on the thesis:* Refutes the substitution position: SSMs do not escape the expressivity ceiling of attention, so plurality cannot be achieved simply by swapping in a recurrent mixer.
- **Transformers are Multi-State RNNs** — Matanel Oren, Michael Hassid, Nir Yarden, Yossi Adi, Roy Schwartz (2024), arXiv 2024; EMNLP 2024 (2024.emnlp-main.1043). <https://arxiv.org/abs/2401.06104>  
  Reframes decoder Transformers as unbounded multi-state RNNs and introduces TOVA, a training-free KV-cache compression policy based on attention scores.  
  *Bearing on the thesis:* Reframing attention as unbounded-state recurrence clarifies that the real axis of difference is state capacity, suggesting plural mechanisms should be differentiated by memory budget rather than operator form.
- **Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality** — Tri Dao, Albert Gu (2024), arXiv 2024; ICML 2024. <https://arxiv.org/abs/2405.21060> *(also listed above)*  
  Establishes structured state space duality connecting attention and SSMs through structured semiseparable matrices, and introduces Mamba-2.  
  *Bearing on the thesis:* Complicates the thesis by showing attention and SSMs are two views of one algebraic family — plurality may be a matter of parameterisation within a unified space rather than genuinely different mechanisms.
- **Were RNNs All We Needed?** — Leo Feng, Frederick Tung, Mohamed Osama Ahmed, Yoshua Bengio, Hossein Hajimirsadeghi (2024), arXiv 2024. <https://arxiv.org/abs/2410.01201>  
  Strips LSTMs and GRUs of hidden-state dependence in their gates to yield minGRU/minLSTM, fully parallelisable during training and competitive with recent sequence models.  
  *Bearing on the thesis:* Evidence against architectural necessity claims generally: much of the apparent gain from novel mixers is recoverable from simplified classical recurrence, raising the bar for justifying plural attention.
- **Advancing Transformer Architecture in Long-Context Large Language Models: A Comprehensive Survey** — Yunpeng Huang, Jingwei Xu, Zixu Jiang, et al. (10 authors) (2023), arXiv 2023 (revised 2024). <https://arxiv.org/abs/2311.12351>  
  Holistic taxonomy of long-context Transformer methods spanning efficient attention, long-term memory, extrapolative position encodings, context processing, and evaluation.  
  *Bearing on the thesis:* Its separation of 'efficient attention' from 'long-term memory' as distinct architectural categories is direct taxonomic support for treating memory/retrieval as a second attention system alongside the primary one.
- **Length Extrapolation of Transformers: A Survey from the Perspective of Position Encoding** — Liang Zhao, Xiaocheng Feng, Xiachong Feng, Bing Qin, Ting Liu (2023), arXiv 2023 (later revisions 2024). <https://arxiv.org/abs/2312.17044>  
  Survey of length-extrapolation techniques organised around position encoding design, including additive-bias, rotary, and interpolation-based approaches.  
  *Bearing on the thesis:* Shows that a component orthogonal to the attention operator (position encoding) governs a failure mode often blamed on attention — a useful caution against attributing every limit to the softmax operator itself.
- **A General Survey on Attention Mechanisms in Deep Learning** — Brauwers, Frasincar (2022), arXiv 2022; IEEE TKDE 35(4):3279-3298, 2023 (DOI 10.1109/TKDE.2021.3126456). <https://arxiv.org/abs/2203.14263>  
  General attention model framework plus a taxonomy of mechanisms by feature, general, and query characteristics, with an evaluation-measures survey.  
  *Bearing on the thesis:* Provides a domain-agnostic framework in which heterogeneous attention operators can be described in one notation — useful scaffolding for arguing that plural mechanisms are compositions within a single formal space.
- **Efficient Methods for Natural Language Processing: A Survey** — Treviso, Ji, Lee, van Aken, Cao, et al. (18 authors) (2022), arXiv 2022; TACL 11, 2023 (DOI 10.1162/tacl_a_00577). <https://arxiv.org/abs/2209.00099>  
  Wide survey of efficiency methods across the NLP pipeline: data, model design, training, inference, and evaluation under resource constraints.  
  *Bearing on the thesis:* Situates attention-operator choice inside a larger efficiency design space, providing context for why architectural plurality has been pursued for cost reasons rather than for representational reasons.
- **Mixture of Attention Heads: Selecting Attention Heads Per Token** — Xiaofeng Zhang, Yikang Shen, Zeyu Huang, Jie Zhou, Wenge Rong, Zhang Xiong (2022), arXiv 2022; EMNLP 2022 (2022.emnlp-main.278). <https://arxiv.org/abs/2210.05144> *(also listed above)*  
  Combines multi-head attention with mixture-of-experts: each head has its own parameters and a router selects k heads per token, scaling head count while preserving efficiency.  
  *Bearing on the thesis:* A direct instantiation of plural attention — heads become distinct routed experts rather than homogeneous replicas — and reports that head utilities automatically differentiate.
- **Pretraining Without Attention** ~ — Junxiong Wang, Jing Nathan Yan, Albert Gu, Alexander M. Rush (2022), arXiv 2022 (BiGS); journal/conference version not verified in this session. <https://arxiv.org/abs/2212.10544>  
  Shows BERT-quality pretraining is achievable using bidirectional gated SSMs (BiGS) with no attention at all, matching BERT on GLUE.  
  *Bearing on the thesis:* Evidence against the thesis at the pretraining level — attention is not strictly necessary for masked-LM quality — which the survey must confront rather than omit.
- **A Practical Survey on Faster and Lighter Transformers** — Fournier, Marceau Caron, Aloise (2021), arXiv (CoRR abs/2103.14636) 2021; ACM Computing Surveys 2023. <https://arxiv.org/abs/2103.14636>  
  Practitioner-oriented survey of methods that reduce Transformer cost, comparing approximation quality against compute and memory trade-offs.  
  *Bearing on the thesis:* Its trade-off framing supports the argument that no single attention approximation dominates across regimes — motivating deployment of several mechanisms together rather than choosing one.
- **A Survey of Transformers** — Lin, Wang, Liu, Qiu (2021), arXiv 2021; AI Open 3, 2022. <https://arxiv.org/abs/2106.04554>  
  Broad survey of Transformer variants organised by architectural modification site: attention module, position encoding, layer normalisation, and feed-forward network.  
  *Bearing on the thesis:* Its module-level decomposition shows attention is only one of several mixers in the block, supporting the framing that the attention slot itself can host plural, differentiated operators.
- **Attention Mechanisms in Computer Vision: A Survey** — Guo, Xu, Liu, et al. (2021), arXiv 2021; Computational Visual Media 8:331-368, 2022 (DOI 10.1007/s41095-022-0271-y). <https://arxiv.org/abs/2111.07624>  
  Survey of vision attention grouped by the axis attended over: channel, spatial, temporal, branch, and their combinations (channel-and-spatial, spatial-and-temporal).  
  *Bearing on the thesis:* Strongest supporting survey for the thesis: computer vision routinely composes qualitatively different attention operators over different axes in one network, which is precisely the plural design language sequence models lack.
- **Attention in Natural Language Processing** — Galassi, Lippi, Torroni (2021), IEEE Transactions on Neural Networks and Learning Systems 32(10), 2021 (DOI 10.1109/TNNLS.2020.3019893; online Sept 2020). <https://doi.org/10.1109/TNNLS.2020.3019893>  
  Unified formal notation for attention in NLP and a taxonomy separating compatibility function, distribution function, and multiplicity (multiple inputs, multiple outputs, multiple levels).  
  *Bearing on the thesis:* Its explicit 'multiplicity' dimension is the closest prior formalism to the thesis: it names co-attention, multi-head and hierarchical attention as distinct kinds of plurality rather than lumping them together.
- **Attention is Not All You Need: Pure Attention Loses Rank Doubly Exponentially with Depth** — Yihe Dong, Jean-Baptiste Cordonnier, Andreas Loukas (2021), arXiv 2021; ICML 2021 (PMLR v139). <https://arxiv.org/abs/2103.03404> *(also listed above)*  
  Proves that without skip connections and MLPs, self-attention output converges doubly exponentially to a rank-1 matrix ('token uniformity'), and that skips and MLPs prevent this degeneration.  
  *Bearing on the thesis:* The foundational theoretical result that pure softmax attention is degenerate on its own and requires heterogeneous components to function — the strongest formal support for the thesis.
- **Attention is Turing-Complete** — Jorge Pérez, Pablo Barceló, Javier Marinkovic (2021), JMLR 22(75):1-35, 2021. <http://jmlr.org/papers/v22/20-302.html> *(also listed above)*  
  Shows the Transformer with hard attention and arbitrary precision is Turing-complete, and analyses which architectural components are necessary for that result.  
  *Bearing on the thesis:* Complicates the thesis: in the limit, a single attention mechanism is computationally universal, so the argument for plurality must rest on learnability, efficiency and inductive bias rather than expressivity.
- **Attention, please! A survey of Neural Attention Models in Deep Learning** — de Santana Correia, Colombini (2021), arXiv 2021; Artificial Intelligence Review 55, 2022 (DOI 10.1007/s10462-022-10148-x). <https://arxiv.org/abs/2103.16775>  
  Critical analysis of roughly 650 works on neural attention across convolutional, recurrent and generative models, with an automated review methodology and a map of application subgroups.  
  *Bearing on the thesis:* The broadest census of attention mechanism diversity available; its catalogue of structurally distinct attention forms is direct evidence that 'attention' is already plural in practice even where architectures are not.
- **Attention in Psychology, Neuroscience, and Machine Learning** — Grace W. Lindsay (2020), Frontiers in Computational Neuroscience 14:29, 2020 (DOI 10.3389/fncom.2020.00029). <https://doi.org/10.3389/fncom.2020.00029> *(also listed above)*  
  Reviews attention across psychology, neuroscience and machine learning, comparing biological attention types (spatial, feature-based, object-based, top-down vs bottom-up) with ML attention.  
  *Bearing on the thesis:* Foundational support for the thesis from biology: attention in the brain is explicitly multiple distinct systems with different substrates and timescales, not one replicated operator.
- **Efficient Transformers: A Survey** — Tay, Dehghani, Bahri, Metzler (2020), arXiv 2020; ACM Computing Surveys 55(6), Article 109, 2022 (DOI 10.1145/3530811). <https://arxiv.org/abs/2009.06732>  
  Canonical taxonomy of efficient/sparse attention variants (fixed patterns, learnable patterns, low-rank, kernels, recurrence, downsampling) covering the 'x-former' explosion.  
  *Bearing on the thesis:* Documents that dozens of qualitatively different attention operators already exist, but treats them as interchangeable efficiency substitutes rather than as complementary mechanisms to be composed — the exact gap the thesis targets.
- **An Attentive Survey of Attention Models** — Chaudhari, Polatkan, Ramanath, Mithal (2019), arXiv (CoRR abs/1904.02874) 2019; ACM TIST 12(5), Article 53, 2021. <https://arxiv.org/abs/1904.02874>  
  Taxonomy of attention models along four axes (number of sequences, number of abstraction levels, number of positions, number of representations), with a survey of applications and interpretability uses.  
  *Bearing on the thesis:* Its 'multiple representations' and 'multi-level' axes are the earliest taxonomic acknowledgement that one attention map is often insufficient, giving the plural-attention thesis a pre-existing vocabulary to build on.
- **Analyzing Multi-Head Self-Attention: Specialized Heads Do the Heavy Lifting, the Rest Can Be Pruned** — Elena Voita, David Talbot, Fedor Moiseev, Rico Sennrich, Ivan Titov (2019), arXiv 2019; ACL 2019. <https://arxiv.org/abs/1905.09418> *(also listed above)*  
  Identifies interpretable head roles (positional, syntactic, rare-token) and shows a small specialised subset carries most of the work while the remainder prunes away with minimal loss.  
  *Bearing on the thesis:* The strongest single piece of evidence for the thesis: useful heads are those that spontaneously specialise into different functions, implying specialisation should be an architectural commitment rather than an emergent accident.
- **Are Sixteen Heads Really Better than One?** — Paul Michel, Omer Levy, Graham Neubig (2019), arXiv 2019; NeurIPS 2019. <https://arxiv.org/abs/1905.10650> *(also listed above)*  
  Shows large fractions of attention heads can be pruned at test time with little performance loss, and that many layers can operate with a single head.  
  *Bearing on the thesis:* Core evidence that homogeneous multi-head attention is redundant rather than genuinely plural — the empirical wedge the thesis uses to argue for qualitatively different heads instead of more of the same.
- **Attention is not Explanation** — Sarthak Jain, Byron C. Wallace (2019), arXiv 2019; NAACL 2019. <https://arxiv.org/abs/1902.10186> *(also listed above)*  
  Shows attention weights correlate poorly with gradient-based feature importance and that adversarial attention distributions can produce identical predictions.  
  *Bearing on the thesis:* Cautions against reading head specialisation off attention maps alone; the thesis's specialisation claims need causal or ablation evidence, not weight inspection.
- **Attention is not not Explanation** — Sarah Wiegreffe, Yuval Pinter (2019), arXiv 2019; EMNLP-IJCNLP 2019, pp. 11-20. <https://arxiv.org/abs/1908.04626> *(also listed above)*  
  Rebuts Jain and Wallace by proposing stricter tests, showing adversarial attention distributions are constrained and that attention does carry explanatory signal under proper baselines.  
  *Bearing on the thesis:* Partially restores the evidential value of attention analysis, which the thesis relies on when citing head-specialisation findings.
- **Is Attention Interpretable?** — Sofia Serrano, Noah A. Smith (2019), arXiv 2019; ACL 2019. <https://arxiv.org/abs/1906.03731> *(also listed above)*  
  Uses intermediate-representation erasure to test whether high-attention components are decision-critical, finding attention magnitude is only a weak indicator of importance.  
  *Bearing on the thesis:* Third pillar of the interpretability caution: functional differentiation of heads must be established by intervention, tightening the evidential standard for the plural-attention argument.
- **An Introductory Survey on Attention Mechanisms in NLP Problems** — Dichao Hu (2018), arXiv 2018; Proc. SAI IntelliSys 2019, pp. 432-448. <https://arxiv.org/abs/1811.05544>  
  Introductory survey of attention formulations in NLP, covering multi-dimensional, hierarchical, self- and memory-based attention variants.  
  *Bearing on the thesis:* An early source explicitly enumerating structurally different attention types side by side, establishing that the plural view predates the homogeneous multi-head convention becoming default.
- **Attention Is All You Need** — Vaswani, Shazeer, Parmar, Uszkoreit, Jones, Gomez, Kaiser, Polosukhin (2017), NeurIPS 2017 (Advances in Neural Information Processing Systems 30); arXiv 2017. <https://arxiv.org/abs/1706.03762> *(also listed above)*  
  Introduces the Transformer: scaled dot-product attention replicated as homogeneous multi-head self-attention, with no recurrence or convolution.  
  *Bearing on the thesis:* The object of critique. Its multi-head design — identical operators differing only in learned projections — is exactly the homogeneity assumption the thesis argues is insufficient.


## 14. Frontier sweep (2025-01 → 2026-07): recent work directly proposing plural, heterogeneous, or multiple co-operating attention mechanisms

*Verification: metadata cross-checked against GitHub-hosted arXiv mirrors, `.bib` files and author repos.*


- **Attention Residuals** ~ — Kimi Team (Guangyu Chen, Yu Zhang, Jianlin Su, et al.; Moonshot AI) (2026), arXiv (2603.15031, Mar 2026); code at MoonshotAI/Attention-Residuals. <https://arxiv.org/abs/2603.15031>  
  Replaces fixed unit-weight PreNorm residual accumulation with softmax attention over preceding layer outputs (plus a blockwise variant), validated by scaling laws and a 48B/3B Kimi Linear pretrain on 1.4T tokens.  
  *Bearing on the thesis:* Extends plural attention to the depth axis: layers attend over earlier layers' outputs, so 'which representation to read' becomes a learned, input-dependent choice.
- **Do Transformers Need Three Projections? Systematic Study of QKV Variants** — Ali Kayyam, Anusha Madan Gopal, M Anthony Lewis (BrainChip) (2026), ICML 2026 (arXiv 2606.04032). <https://arxiv.org/abs/2606.04032>  
  Systematic ablation of Q/K/V projection variants, testing whether all three projections are necessary for attention to work.  
  *Bearing on the thesis:* Probes the minimal internal structure of a single attention operator, setting a floor for what 'one attention mechanism' even means before plurality is added.
- **Elastic Attention: Test-time Adaptive Sparsity Ratios for Efficient Transformers** — Zecheng Tang, Quantong Qiu, Yi Yang, et al. (2026), arXiv (2601.17367). <https://arxiv.org/abs/2601.17367>  
  Adapts the sparsity ratio per input at test time rather than fixing one global sparsity budget for all sequences.  
  *Bearing on the thesis:* Answers the Sparse Frontier critique from the mechanism side: if optimal sparsity is task-dependent, make the mechanism choose it dynamically.
- **How Much Dense Attention is Necessary? Oracle-Guided Sparse Prefill for Full/GQA Layers in Hybrid Long-Context Models** — Hongxing Wang, Harenome Razanajato, Zhen Zhang, Yujie Yuan, Hongsheng Liu (2026), arXiv (2606.07703, submitted 9 Jun 2026). <https://arxiv.org/abs/2606.07703>  
  Uses oracle-guided analysis to measure how much dense prefill attention the remaining full/GQA layers of a hybrid model actually require.  
  *Bearing on the thesis:* Directly interrogates the load-bearing question of the thesis: how little full attention a plural stack can retain before recall collapses.
- **MiniMax Sparse Attention** — Xunhao Lai, Weiqi Xu, Yufeng Yang, et al. (MiniMax) (2026), arXiv (2606.13392); code at github.com/MiniMax-AI/MSA. <https://arxiv.org/abs/2606.13392>  
  MiniMax's trainable sparse-attention design with FlashAttention/block-sparse kernels released as an open implementation.  
  *Bearing on the thesis:* Shows the 2026 frontier converging on learned sparse attention plus dedicated kernels, i.e. plurality that is co-designed with hardware.
- **Raven: High-Recall Sequence Modeling with Sparse Memory Routing** ~ — Arshia Afzal, Aviv Bick, Eric P. Xing, Volkan Cevher, Albert Gu (2026), Preprint, no arXiv ID; PDF hosted at github.com/goombalab/raven/blob/main/raven.pdf; implemented in flash-linear-attention. <https://github.com/goombalab/raven>  
  Routing-slot-memory recurrence: instead of one SSM state with uniform decay, tokens are routed to sparse memory slots so stored associations do not interfere.  
  *Bearing on the thesis:* Frames exact recall as an interference problem in a single compressed state, and solves it with a plurality of routed memories rather than by adding softmax attention layers.
- **A Comprehensive Survey on Long Context Language Modeling** — Jiaheng Liu, Dawei Zhu, Zhiqi Bai, et al. (LCLM-Horizon) (2025), arXiv (2503.17407). <https://arxiv.org/abs/2503.17407>  
  Broad survey of long-context LM data, architectures (including efficient/sparse/hybrid attention), workflow design, evaluation and analysis.  
  *Bearing on the thesis:* Provides the long-context framing in which plural attention is motivated, and its companion repo is a continuously updated index of the primary literature.
- **A Systematic Analysis of Hybrid Linear Attention** — Dustin Wang, Rui-Jie Zhu, Steven Abreu, et al. (2025), arXiv (2507.06457). <https://arxiv.org/abs/2507.06457> *(also listed above)*  
  Controlled sweep over linear-attention variants and hybrid ratios, isolating which recurrent-memory properties (selective gating, decay) actually matter in hybrids.  
  *Bearing on the thesis:* Supplies the controlled evidence behind the folk 3:1 / 4:1 hybrid ratios and shows standalone linear-attention quality does not predict hybrid quality.
- **Every Attention Matters: An Efficient Hybrid Architecture for Long-Context Reasoning** — Ling Team (Bin Han, Caizhi Tang, Chen Liang, et al.; Ant Group) (2025), arXiv (2510.19338). <https://arxiv.org/abs/2510.19338> *(also listed above)*  
  Ring-linear hybrid architecture combining linear attention and softmax attention for long-context reasoning models, with an empirically tuned hybrid ratio.  
  *Bearing on the thesis:* Another independent frontier-lab convergence on a fixed hybrid ratio, and it explicitly frames the design question as which attention goes where.
- **Falcon-H1: A Family of Hybrid-Head Language Models Redefining Efficiency and Performance** — Jingwei Zuo, Maksim Velikanov, Ilyas Chahed, et al. (TII) (2025), arXiv (2507.22448). <https://arxiv.org/abs/2507.22448> *(also listed above)*  
  Family of models running attention heads and Mamba-2 SSM heads in parallel within the same layer, with independently tunable channel allocation between the two head types.  
  *Bearing on the thesis:* Intra-layer plurality: two qualitatively different sequence-mixing mechanisms coexist inside one layer, and the paper ablates the mixing ratio directly.
- **Forgetting Transformer: Softmax Attention with a Forget Gate** — Zhixuan Lin, Evgenii Nikishin, Xu Owen He, Aaron Courville (2025), ICLR 2025 (arXiv 2503.02130). <https://arxiv.org/abs/2503.02130> *(also listed above)*  
  Adds a data-dependent forget gate that down-weights attention scores by elapsed distance, giving softmax attention an explicit recency mechanism.  
  *Bearing on the thesis:* Shows a property usually obtained by adding a second (recurrent/decay) mechanism can instead be folded into softmax attention — a partial counterweight to hybrid designs.
- **Gated Attention for Large Language Models: Non-linearity, Sparsity, and Attention-Sink-Free** `[HAND-VERIFIED]` — Zihan Qiu, Zekun Wang, Bo Zheng, et al. (Qwen Team, Alibaba) (2025), NeurIPS 2025 (arXiv 2505.06708); reported as a best-paper award. <https://arxiv.org/abs/2505.06708> *(also listed above)*  
  Systematic study of gating positions in softmax attention; a head-specific sigmoid gate after SDPA improves stability and scaling and eliminates attention sinks.  
  *Bearing on the thesis:* Diagnoses a concrete pathology of plain single-softmax attention (the sink) and fixes it with per-head modulation — evidence that heads need individually controllable output paths.
- **Kimi Linear: An Expressive, Efficient Attention Architecture** — Yu Zhang, Zongyu Lin, Xingcheng Yao, et al. (Moonshot AI / Kimi Team) (2025), arXiv (2510.26692). <https://arxiv.org/abs/2510.26692> *(also listed above)*  
  Introduces Kimi Delta Attention (KDA), a refined Gated DeltaNet with a finer-grained gating mechanism, deployed in a 3:1 hybrid stack with full MLA attention layers.  
  *Bearing on the thesis:* A frontier-lab architecture whose headline result is that the best attention is plural — a fixed ratio of linear-delta layers to full-attention layers beats either alone.
- **LoLA: Low-Rank Linear Attention With Sparse Caching** — Luke McDermott, Robert W. Heath Jr., Rahul Parhi (2025), arXiv (2505.23666). <https://arxiv.org/abs/2505.23666>  
  Distributes KV pairs across three complementary memory systems — a low-rank linear-attention state, a sliding window, and a sparse exact cache for hard-to-memorize pairs.  
  *Bearing on the thesis:* An explicit triage argument: different key-value pairs belong in different memory mechanisms, which is the plural-attention thesis stated as a storage-allocation problem.
- **Log-Linear Attention** ~ — Han Guo et al. (6 authors) (2025), arXiv (2506.04761); code at HanGuo97/log-linear-attention. <https://arxiv.org/abs/2506.04761> *(also listed above)*  
  Replaces the fixed-size RNN state of linear attention with a logarithmically growing set of hidden states; instantiated on top of Mamba-2 and Gated DeltaNet.  
  *Bearing on the thesis:* Attacks the same recall bottleneck as hybrids but by growing a plurality of memory states inside one mechanism, rather than adding a second mechanism.
- **MiniMax-01: Scaling Foundation Models with Lightning Attention** — MiniMax (Aonian Li, Bangwei Gong, Bo Yang, et al.) (2025), arXiv (2501.08313). <https://arxiv.org/abs/2501.08313> *(also listed above)*  
  Technical report for a 456B-parameter MoE foundation model built on lightning (linear) attention interleaved with periodic softmax attention layers, scaled to 1M+ token contexts.  
  *Bearing on the thesis:* Production-scale evidence that a single uniform attention operator is not what frontier labs ship: the model deliberately mixes two different attention mechanisms at different layer positions.
- **Mixture of Sparse Attention: Content-Based Learnable Sparse Attention via Expert-Choice Routing** — Piotr Piękos, Róbert Csordás, Jürgen Schmidhuber (2025), arXiv (2505.00315). <https://arxiv.org/abs/2505.00315> *(also listed above)*  
  Expert-choice routing lets each head select a fixed budget of tokens to attend to, making sparsity content-based and learnable rather than positional.  
  *Bearing on the thesis:* Shows heads can specialize to different token subsets under a shared budget — plurality achieved by routing rather than by architectural heterogeneity.
- **Mixture of Weight-shared Heterogeneous Group Attention Experts for Dynamic Token-wise KV Optimization** — Guanghui Song, Dongping Liao, Yiren Zhao, et al. (2025), arXiv (2506.13541). <https://arxiv.org/abs/2506.13541>  
  Weight-shared heterogeneous group-attention experts that dynamically choose per-token KV grouping, trading KV-cache size against fidelity at token granularity.  
  *Bearing on the thesis:* Plurality applied to the KV/grouping axis rather than the score-pattern axis: different tokens get different attention-group structure.
- **MoBA: Mixture of Block Attention for Long-Context LLMs** — Enzhe Lu, Zhejun Jiang, Jingyuan Liu, et al. (Moonshot AI) (2025), arXiv (2502.13189). <https://arxiv.org/abs/2502.13189> *(also listed above)*  
  Applies MoE-style top-k routing to key-value blocks so each query attends only to a learned subset of blocks; supports switching between sparse and full attention.  
  *Bearing on the thesis:* Recasts attention itself as a routing problem over multiple attention experts, and demonstrates it at production scale in Kimi.
- **MoM: Linear Sequence Modeling with Mixture-of-Memories** — Jusen Du, Weigao Sun, Disen Lan, Jiaxi Hu, Yu Cheng (2025), arXiv (2502.13685). <https://arxiv.org/abs/2502.13685> *(also listed above)*  
  Replaces the single recurrent state of linear attention with multiple independent memory states plus a router, reducing memory interference on recall tasks.  
  *Bearing on the thesis:* Transfers the mixture idea to the memory axis: a single compressed state is the bottleneck, several routed states recover much of softmax attention's recall.
- **NVIDIA Nemotron Nano 2: An Accurate and Efficient Hybrid Mamba-Transformer Reasoning Model** — NVIDIA (Aarti Basant, Abhijit Khairnar, Abhijit Paithankar, et al.) (2025), arXiv (2508.14444). <https://arxiv.org/abs/2508.14444>  
  Hybrid Mamba-Transformer reasoning model with a small fraction of self-attention layers, trained and compressed for high-throughput reasoning workloads.  
  *Bearing on the thesis:* Independent industrial confirmation that a small minority of full-attention layers suffices, which is the quantitative heart of the hybrid-ratio literature.
- **Native Hybrid Attention for Efficient Sequence Modeling** — Jusen Du, Jiaxi Hu, Tao Zhang, Weigao Sun, Yu Cheng (2025), ACL 2026 (arXiv 2510.07019, Oct 2025). <https://arxiv.org/abs/2510.07019> *(also listed above)*  
  Unifies intra- and inter-layer hybridization in one layer: linear-RNN-maintained KV slots are concatenated with sliding-window tokens and a single softmax runs over both.  
  *Bearing on the thesis:* Argues plurality need not mean separate modules — one softmax over heterogeneous key sources gives per-token, per-head context-dependent weighting for free.
- **Native Sparse Attention: Hardware-Aligned and Natively Trainable Sparse Attention** `[HAND-VERIFIED]` — Jingyang Yuan, Huazuo Gao, Damai Dai, et al. (DeepSeek) (2025), arXiv (2502.11089). <https://arxiv.org/abs/2502.11089> *(also listed above)*  
  Trainable sparse attention with three parallel branches per query — compressed coarse tokens, selected fine blocks, and a sliding window — fused by a learned gate.  
  *Bearing on the thesis:* Direct instance of plural attention within a single head group: three attention pathways at different granularities, learned end-to-end rather than post-hoc.
- **Neural Attention Search** ~ — Difan Deng, Marius Lindauer (2025), arXiv (2502.13251). <https://arxiv.org/abs/2502.13251>  
  NAS-style framework that automatically searches attention configurations / token-importance policies instead of fixing one attention design by hand.  
  *Bearing on the thesis:* Treats the choice among attention mechanisms as a search problem, which is the automated counterpart to hand-designed plural stacks.
- **Speed Always Wins: A Survey on Efficient Architectures for Large Language Models** `[HAND-VERIFIED]` — Weigao Sun, Jiaxi Hu, Yucheng Zhou, Jusen Du, Disen Lan, et al. (2025), arXiv (2508.09834); companion repo weigao266/Awesome-Efficient-Arch. <https://arxiv.org/abs/2508.09834> *(also listed above)*  
  449-paper survey taxonomizing linear sequence modeling, sparse sequence modeling, efficient full attention, sparse MoE, hybrid architectures, and diffusion LLMs.  
  *Bearing on the thesis:* The best available map of the field, and its taxonomy independently carves out 'mixture of attention' and 'hybrid architectures' as first-class categories.
- **The Sparse Frontier: Sparse Attention Trade-offs in Transformer LLMs** — Piotr Nawrot, Robert Li, Renjie Huang, Sebastian Ruder, Kelly Marchisio, Edoardo M. Ponti (2025), arXiv (2504.17768). <https://arxiv.org/abs/2504.17768> *(also listed above)*  
  Large isoFLOPS comparison of six training-free sparse attention patterns across Qwen 2.5 7B-72B up to 128k, with scaling-law fits and per-task tolerable-sparsity analysis.  
  *Bearing on the thesis:* Complicates the thesis usefully: no single sparse pattern wins universally, optimal choice is task- and phase-dependent, and moderate sparsity already breaks sensitive tasks.
- **TransMamba: Flexibly Switching between Transformer and Mamba** ~ — Tencent Hunyuan team (authors incl. Shuaipeng Li, Xingwu Sun, Ruobing Xie; ordering not verified) (2025), arXiv 2503.24067 (31 Mar 2025); a later version is retitled "TransMamba: A Sequence-Level Hybrid Transformer-Mamba Language Model". <https://arxiv.org/abs/2503.24067>  
  Shares QKV/CBx parameters between attention and SSM and switches between them at designated TransPoints, using a Memory Converter for lossless state transfer.  
  *Bearing on the thesis:* Pushes plurality from a static layer layout to a dynamic, per-segment choice of mechanism under shared parameters.
- **Differential Transformer** `[HAND-VERIFIED]` — Tianzhu Ye, Li Dong, Yuqing Xia, et al. (Microsoft) (2024), arXiv (2410.05258); subsequently ICLR 2025. <https://arxiv.org/abs/2410.05258> *(also listed above)*  
  Computes two separate softmax attention maps per head and takes their difference, cancelling common-mode attention noise.  
  *Bearing on the thesis:* Literally two attention operators where there was one, motivated by a failure mode of the single map — strong support for plurality even at the level of a single head.
- **Hymba: A Hybrid-head Architecture for Small Language Models** `[HAND-VERIFIED]` — Xin Dong, Yonggan Fu, Shizhe Diao, et al. (NVIDIA) (2024), ICLR 2025 (arXiv 2411.13676, Nov 2024). <https://arxiv.org/abs/2411.13676> *(also listed above)*  
  Small LMs with parallel attention heads and SSM heads in each layer plus learnable meta-tokens; attention gives high-resolution recall, SSM heads give efficient context summarization.  
  *Bearing on the thesis:* The canonical statement of the hybrid-head idea: attention and SSM heads are complementary rather than substitutable, which is the structural core of the plural-attention thesis.
- **MoA: Mixture of Sparse Attention for Automatic Large Language Model Compression** `[HAND-VERIFIED]` — Tianyu Fu, Haofeng Huang, Xuefei Ning, et al. (Tsinghua NICS) (2024), arXiv 2406.14909 (Jun 2024); published at COLM 2025 retitled "Mixture of Attention Spans: Optimizing LLM Inference Efficiency with Heterogeneous Sliding-Window Lengths". <https://arxiv.org/abs/2406.14909> *(also listed above)*  
  Automatically searches per-head, per-layer heterogeneous sliding-window sizes rather than applying one uniform sparse pattern across the model.  
  *Bearing on the thesis:* Empirical case that the optimal attention span is head-specific and layer-specific — uniform sparsity leaves substantial accuracy on the table.
- **MoH: Multi-Head Attention as Mixture-of-Head Attention** `[HAND-VERIFIED]` — Peng Jin, Bo Zhu, Li Yuan, Shuicheng Yan (2024), arXiv (2410.11842). <https://arxiv.org/abs/2410.11842> *(also listed above)*  
  Reinterprets the heads of multi-head attention as experts, routing each token to a subset of heads with learned weights, plus shared always-on heads.  
  *Bearing on the thesis:* The cleanest formal statement that standard MHA is already a (uniformly weighted) mixture, and that letting the weights vary per token is strictly better.
- **Retrieval Head Mechanistically Explains Long-Context Factuality** — Wenhao Wu, Yizhong Wang, Guangxuan Xiao, Hao Peng, Yao Fu (2024), arXiv (2404.15574); subsequently ICLR 2025. <https://arxiv.org/abs/2404.15574> *(also listed above)*  
  Identifies a small, sparse, universal set of 'retrieval heads' that are causally responsible for copying information from long contexts; masking them destroys retrieval.  
  *Bearing on the thesis:* The strongest mechanistic evidence that heads are already functionally heterogeneous in trained models — plurality is discovered, not just designed.
- **SwitchHead: Accelerating Transformers with Mixture-of-Experts Attention** — Róbert Csordás, Piotr Piękos, Kazuki Irie, Jürgen Schmidhuber (2024), NeurIPS 2024 (arXiv 2312.07987, Dec 2023). <https://arxiv.org/abs/2312.07987> *(also listed above)*  
  MoE applied to the value and output projections of attention, cutting compute and memory while matching dense baselines at equal parameter count.  
  *Bearing on the thesis:* The precursor that established mixture-of-experts attention as viable, and which the 2025-2026 routed-attention papers build on.
