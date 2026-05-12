# 2026-05-08 · cs.LG · Part 1/1

> 论文数：258 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**cs.LG – Daily Research‐Dynamics Report (2026‑05‑08)**  
*258 papers (arXiv cs.LG, part 1)*  

---

## 1.  What is the overall pulse of the field?

| Hot topic | Number of papers | Key trends observed |
|-----------|-------------------|----------------------|
| **Causal / Counterfactual RL** | 12 |  · From “causal state construction” for deep RL to formal limits on alignment, the community is unifying causal graphs, Markov‑minimality, and reinforcement‑learning (RL). <br> · Both **offline** (e.g., ICRL, MOSE) and **online** (e.g., AISAC, HORA, GRPO extensions) methods are being evaluated on synthetic‑plus‑real‑world benchmarks. |
| **Differential‑privacy‑enhanced training** | 4 |  · Balanced‑iteration subsampling (BIS) proves that *structured* participation beats the canonical Poisson scheme. <br> · New accounting (Monte‑Carlo) removes the slack of RDP/PLD analysis, giving up‑to‑10 % noise reduction. |
| **LLM post‑training & alignment** | 18 |  · A wave of **data‑regularized** post‑training (Dr. Post‑Training) that reframes “general data” as a regularizer rather than a selection pool.<br> · Theoretical work on the *KL‑reward frontier* (Theorem 1) shows best‑of‑N almost reaches the optimal KL‑regularized gain, while PPO/GRPO remain far off.<br> · New RL‑style variance‑reduction tricks for LLM‑RLVR (CTPO, ROPD, vOPD, DUET, HTPO, etc.) are being released together with practical system‑level optimizations. |
| **Large‑scale model recommendation & routing** | 5 |  · **ModelLens** learns a performance‑aware latent space from noisy leaderboard data, enabling zero‑shot ranking of 47 k models on 9.6 k datasets. <br> · Routing studies (e.g., *Counterfactual Routing Analysis*, *When Experts Misrouted?*, *Graph‑based routing*) reveal that a sizable portion of “unsolvability” is an evaluation artifact. |
| **Diffusion & flow‑matching generative models** | 9 |  · Test‑time compositional generation is now possible without a pre‑built concept library (concept discovery by score‑ascent). <br> · The *robustness of support* theorem formalises why guided diffusion stays on‑manifold. <br> · Flux‑matching and its variants (Semi‑Discrete Flow Matching, Structured Coupling, Flow‑Matching with multiple steps) are being scaled to >1 B parameters, with theoretical guarantees on geometry and entropy‑based sample complexity. |
| **Matrix‑level / structured optimisation** | 7 |  · **PolarAdamW** isolates Muon’s spectral control from its Schur‑gauge equivariance. <br> · **OrScale** and **Mu​on‑LAMB hybrids** sharpen the interplay between orthogonalisation and trust‑ratio scaling. <br> · New analyses of Newton‑style adaptivity for attention (AdamFLIP, AdamFLIP‑style) and convergence of Newton’s method in the over‑parameterised limit (paper 201) appear. |
| **Graph & geometric deep learning** | 10 |  · Benchmarks (*GAD in the Wild*, *Arrow*, *Mask2Cause*) stress scalability, missing attributes, and multi‑modal causal discovery. <br> · Theoretical limits on *conditional graph inference* (Theorem 2) and *spectral ceilings* for MoE specialization are being quantified. |
| **New large‑scale datasets & benchmarks** | 6 |  · **CarCrashNet** (14 k component‑scale + 825 full‑vehicle crash sims) provides the first public high‑fidelity crash‑simulation suite. <br> · *ModelLens*’ 1.62 M evaluation records, *PosBench* (position‑curses), *BIS‑MC* datasets, and many synthetic benchmark suites (e.g., *Synthetic RLVR*, *Synthetic Causal Graphs*) are released to catalyse reproducibility. |
| **Theoretical foundations (convergence, approximation, scaling)** | 12 |  · Almost‑sure convergence rates for stochastic approximation (paper 10). <br> · Approximation lower/upper bounds for Hölder‑class functions with Transformers (paper 75). <br> · Scaling‑law invariance under data transforms (paper 87). <br> · New proofs of optimality for *least‑action* world models, *Newton‑method* convergence, *information‑theoretic* limits for alignment (paper 11). |

> **Takeaway:** The field is moving from *algorithmic isolation* (e.g., “better optimizer”) toward *systems‑level integration*: causal reasoning, privacy, alignment, and large‑scale recommendation are now viewed as inter‑dependent components of a unified ML pipeline.

---

## 2.  Deep‑dive by research cluster  

Below each cluster lists the **representative papers**, the **core contribution**, **methodological novelty**, **experimental scope**, and **emerging open questions**.

### 2.1 Causal & Counterfactual Reinforcement Learning  

| # | Paper (abbr.) | Core contribution |
|---|---------------|--------------------|
| 1 | **Integrating Causal DAGs in Deep RL** (MOSE) | Proposes a provably *minimal* Markovian state construction from a longitudinal causal DAG, then shows that *controlled redundancy* (Multi‑Order State Exposure) is required for deep Q‑learning to profit from the causal information. |
| 2 | **The Position Curse** (PosBench) | Empirically isolates a failure mode of LLMs on short lists; shows that LoRA fine‑tuning on a position‑focused dataset can improve but not solve the problem. |
| 3 | **Actor‑Critic with Active Importance Sampling** (AISAC) | Introduces a *behavior‑policy optimisation* to minimise variance of the policy‑gradient while keeping the estimator unbiased; evaluated on classic continuous‑control tasks. |
| 4 | **Where to Spend Rollouts** (HORA) | Formalises *hit‑utility* for verifiable‑reward RL (RLVR) and provides a *learning‑free* rollout allocation policy that outperforms uniform allocation on 4 math‑reasoning benchmarks. |
| 5 | **Conformal‑style Quantile Analyses** (ACP‑UCB1) | Extends UCB to the *upper‑quantile* objective using conformal statistics; delivers logarithmic quantile‑regret guarantees. |
| 6 | **Beyond Linear Attention: Softmax Transformers Implement ICRL** | Shows that a *softmax* Transformer can be exactly interpreted as a *weighted‑softmax TD* algorithm; the required parameters are global minima of a pre‑training loss. |
| 7 | **Convergence of Newton’s Method for Over‑parameterised Nets** | Proves that regularised Newton dynamics converge exponentially fast in the infinite‑width limit, beating the spectral bias of GD. |
| 8 | **Almost Sure Convergence Rates** (Stochastic Approx.) | Gives an *o(n^{1‑2η})* almost‑sure rate for power‑law learning rates, filling a long‑standing gap in SA theory. |
| 9 | **Theoretical Limits of LM Alignment** | Derives a closed‑form maximal reward‑gain under a KL budget, shows *Jeffreys divergence* drives the optimum, and demonstrates that best‑of‑N nearly attains the bound while PPO/GRPO lag. |
|10 | **CTPO – Cumulative‑Token Policy Optimisation** | Introduces *cumulative‑token IS ratios* (prefix‑corrected) and adaptive clipping; beats GRPO/GSPO on math‑reasoning. |
|11 | **RPO – Reinforcement Learning with Verifiable Rewards via Internal State Value** | Learns a *value estimator* from hidden states; provides variance reduction without a separate critic. |
|12 | **vOPD – On‑policy Distillation with a Control‑Variate Baseline** | Shows that a *closed‑form value* (negative reverse‑KL) is an unbiased baseline that stabilises OPD without extra cost. |

**Methodological patterns**  
* **State construction + redundancy:** MOSE demonstrates that a *purely minimal* Markov representation is insufficient; adding *multi‑order* histories (redundant information) restores learning signal.  
* **Variance‑reduction via importance‑sampling tricks:** AISAC, CTPO, and vOPD each redesign the IS ratio (per‑token, cumulative‑token, or baseline) to obtain *lower variance* while preserving unbiasedness.  
* **Quantile‑focused bandits:** ACP‑UCB1 opens a new class of *risk‑sensitive* bandits where the upper tail, not the mean, drives decisions.  

**Open questions**  
* Can *causal state* constructions be learned jointly with the policy (instead of a pre‑processing step)?  
* How do the new IS tricks scale to *offline RLVR* with millions of rollouts?  
* Is there a principled way to combine *hit‑utility* budgeting with *cumulative‑token* importance sampling?  

---

### 2.2 Differential‑Privacy & Sampling  

| # | Paper | Core contribution |
|---|-------|-------------------|
| 1 | **Less Random, More Private: BIS** | Proposes *Balanced Iteration Subsampling* (fixed per‑sample participation), proves optimal privacy amplification at σ→0 and σ→∞, and supplies a *Monte‑Carlo accountant* that removes RDP slack. Empirically improves DP‑SGD noise‑multiplier up to 9.6 %. |
| 2 | **Poisson vs. Balanced Subsampling** | Theoretical analysis shows variance in participation is the *critical* source of sub‑optimal amplification; balanced sampling eliminates this variance. |
| 3 | **DP‑SGD with Structured Subsampling** (extension of BIS) | Shows *practical* implementation on 60 + DP‑SGD configs; code released. |
| 4 | **DP‑SGD in high‑dimensional settings** (related work) | Empirical study confirming that *structured* subsampling yields tighter (ε,δ) guarantees in large‑scale image classification. |

**Trend:**  Privacy research is moving from *black‑box* privacy accounting towards *algorithm‑aware* designs where sampling structure is part of the privacy guarantee.

**Open question:**  Can *balanced* subsampling be combined with *client‑adaptive* learning rates in federated DP‑SGD, preserving the optimal amplification guarantees?  

---

### 2.3 LLM Post‑Training, Alignment, and RLVR  

| # | Paper | Core idea |
|---|-------|-----------|
| 1 | **Dr. Post‑Training** | Re‑interprets “general data” as a *data‑induced regularizer*; proposes a family of methods that interpolate between **SFT**, **Data‑selection**, and **Bias–Variance** extremes. |
| 2 | **Theoretical Limits of LM Alignment** | Shows optimal KL‑regularized reward gain depends on *Jeffreys divergence*; best‑of‑N attains it, PPO/GRPO do not. |
| 3 | **CTPO** | Cumulative‑token IS ratio + √t‑scaled clipping → best performance on math reasoning. |
| 4 | **vOPD** | Uses *reverse‑KL* as a *control‑variate baseline*; avoids full‑vocab KL computation. |
| 5 | **RPO** | Extracts a value function from hidden states, enabling on‑policy variance reduction with *zero extra inference* cost. |
| 6 | **Adaptive Negative Reinforcement (A‑NSR)** | Time‑dependent penalty schedule + confidence‑weighted negative reinforcement → stronger LLM reasoning on MATH and AIME. |
| 7 | **Graph‑based routing (Counterfactual Routing Analysis)** | Demonstrates that up to ~15 % of “unsolvable” queries are due to *judge bias* and *truncation* rather than true model incapacity. |
| 8 | **ModelLens** | Learns a *performance‑aware latent space* from 1.62 M noisy leaderboard records; can rank unseen models without any forward pass on the target data. |
| 9 | **Query‑efficient evaluation (DKPS)** | Uses *Data Kernel Perspective Space* to predict benchmark scores with far fewer queries than exhaustive evaluation. |
|10 | **GAD in the Wild** | Provides a *large‑scale* graph‑anomaly‑detection benchmark (million‑node graphs, extreme class imbalance). |
|11| **Mask2Cause** | End‑to‑end neural causal discovery for time‑series that jointly learns a causal graph during the forecasting forward pass. |
|12| **Arrow** | A *foundation model* for zero‑shot causal DAG discovery on tabular data, trained on synthetic graphs spanning many families. |
|13| **Bilinear Convergence (PolarAdamW)** | Decouples Muon’s *spectral‑norm control* from Schur‑gauge equivariance, achieving better performance on standard Vision‑Transformers while preserving the spectral benefits. |
|14| **OrScale** | Introduces *trust‑ratio scaling* that uses the *real‑update‑direction norm* as denominator, fixing failures of Muon‑LAMB hybrids. |
|15| **Hamilton‑Jacobi‑Bellman solvers (Stabilized Neural HJB)** | Provides a *finite‑difference* policy‑evaluation with a rigorous error bound for continuous‑time RL. |
|16| **Almost‑sure convergence** (SA) | Gives *almost‑sure* rates for stochastic approximation under Markovian noise, extending classic SA theory. |
|17| **Scaling Limits of Long‑Context Transformers** | Shows the *critical temperature* for selective attention scales as n^{2/(d‑1)}; provides a precise limiting law for ordered attention weights. |
|18| **Conformal‑style quantile analysis** (ACP‑UCB1) | Provides a *logarithmic* upper‑quantile regret bound for stochastic bandits; introduces a new *reward‑quantile concentration* argument. |
|19| **The convergence gap** | Demonstrates that instruction‑tuned LLMs converge later in the forward stack; *late MLPs* are the strongest levers for adjusting this behavior. |
|20| **Pre‑training induces a reusable spectral basis** | Shows that the leading singular vectors of pretrained models remain *stable* under fine‑tuning and that freezing them yields competitive performance with <0.2 % trainable parameters. |

**Emerging ecosystem:**  
* **Theoretical side:** rigorous limits on KL‑regularized alignment, quantile‑bandit analysis, almost‑sure SA rates.  
* **Algorithmic side:** data‑regularized post‑training, cumulative‑token IS, internal‑state value baselines, adaptive negative reinforcement.  
* **Systems side:** ModelLens (zero‑shot model‑ranking), DKPS (query‑efficient evaluation), GAD‑in‑the‑wild (large‑scale benchmark).  

**Open avenues**  
* Jointly training *causal graphs* and *policy* (e.g., end‑to‑end RLVR with Arrow as prior).  
* Exploring *multi‑objective* alignment: KL‑regularization plus *position‑cursed* token ordering.  
* Extending *ModelLens* to *modalities beyond vision‑language* (e.g., audio, graph).  

---

### 2.4 Graph & Geometric Deep Learning  

| # | Paper | Core advance |
|---|-------|--------------|
| 1 | **GAD in the Wild** | Multi‑dimensional benchmark (million‑node graphs, extreme anomaly sparsity). |
| 2 | **Mask2Cause** | End‑to‑end causal discovery for time series embedded in the forecasting pass (parameter‑efficient). |
| 3 | **Arrow** | Zero‑shot causal discovery transformer; demonstrates *skeleton + topological order* factorisation. |
| 4 | **Bilevel Graph Structure Learning (Revisited)** | Shows *inner‑channel* dynamics (training schedule) dominate gains, not just rewiring. |
| 5 | **Graph‑based routing (Counterfactual)** | Highlights evaluation artefacts inflating “unsolvability”. |
| 6 | **When Experts Misrouted?** | Shows standard MoE top‑k routing fails on fragile tokens; a simple router‑
