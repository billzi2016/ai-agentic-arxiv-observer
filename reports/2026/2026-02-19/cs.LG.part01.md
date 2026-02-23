# 2026-02-19 · cs.LG · Part 1/1

> 论文数：105 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑19  cs.LG（机器学习）每日研究动态报告  

**数据来源**：当日 arXiv cs.LG 类别共计 105 篇论文的标题与摘要。  
**撰写原则**  

- 仅依据摘要阐述，严禁捏造或推断未出现的内容。  
- 所有专有名词、模型、数据集、方法名称均保留英文原词（不翻译）。  
- 结构层次清晰，先概括热点方向，再逐篇说明核心贡献、方法亮点与实验场景。  
- 对同一方向的多篇工作先归纳共性，再分别指出差异与创新点。  
- 兼顾科研深度与科普可读性，使非专业读者也能把握技术要点。  

---

## 一、热点方向概览

| 序号 | 方向 | 关键技术词汇 | 代表性论文（序号） |
|------|------|--------------|-------------------|
| 1 | **可扩展多智能体强化学习（Scalable MARL）与局部性理论** | Exponential Decay Property (EDP)、policy‑dependent locality、Action‑Graph Policies (AGP)、dual‑stage hypergraph、Flickering Multi‑Armed Bandits (FMAB) | 1、7、13、38 |
| 2 | **大语言模型（LLM）安全对齐与隐私泄露** | fail‑closed alignment、refusal mechanisms、Universal Activation Directions、Bloom‑filter heads、turn amplification、Statistical Watermarking | 3、4、53、71、77、62 |
| 3 | **训练效率、稀疏专家模型与新型优化器** | Mixture‑of‑Experts (MoE)、Soft‑clamped Momentum Expert Bias Updates (SMEBU)、Adam‑Muon、NAMO/NAMO‑D、ZO‑Muon、Grassmannian MoE (GrMoE)、Low‑rank Gram aggregation (FLoRG) | 6、15、27、30、46、59、64、79、19 |
| 4 | **时间序列基础模型与统一建模** | In‑Context Learning、Speculative Decoding、TIFO、TimeOmni‑VL、Reverso、MantisV2、Unified Latents (UL) | 9、10、23、26、68、91、34 |
| 5 | **可解释性、模型泄漏与记忆机制** | Grokking、commutator defect、sign‑lock‑in、PII leakage、memorization geometry、Bloom‑filter heads、early‑warning signals、UNiLeak | 2、12、4、85、53 |
| 6 | **图神经网络（GNN）鲁棒性与结构学习** | AdvSynGNN、Weakly‑Supervised GRPO、SIGOOD、RLGT、Contrastive Geometry、PCC plateau、Differentiable Symbolic Planning (DSP) | 14、41、45、94、105 |
| 7 | **联邦学习、隐私保护与分布式优化** | Multi‑Probe Zero Collision Hash (MPZCH)、Federated low‑rank Gram aggregation (FLoRG)、KD‑UFSL、JAX‑Privacy、ZorBA、ASFL、VCPO | 11、19、63、88、100、101、64 |
| 8 | **强化学习安全、离线/在线融合** | LexiSafe、Variance‑Controlled Policy Optimization (VCPO)、SMAC、Offline Safe RL、Online Safe RL、Adaptive Curriculum for Uncertainty | 37、64、66、45、40 |
| 9 | **生成模型的结构化与模块化** | Transport‑based generative models、Modular Generative Modeling、MePoly、Variational Grey‑Box Dynamics Matching、Diffusion Memorization Geometry | 17、57、83、47、85 |
| 10 | **AI 促进跨学科科学管道** | In‑Context Learning for neuroscience, i‑PhysGaussian, Adaptive tensor decomposition, AI‑enhanced simulation pipelines | 9、22、14、34 |

> **总体趋势**：  
> 1. **“政策依赖的局部性”**（Paper 1）让 MARL 的可扩展性不再仅靠环境假设，而是通过平滑策略实现指数衰减。  
> 2. **“失效闭环安全”**（Paper 3）提出把拒绝机制构建为冗余、因果独立的子空间，抵御 prompt‑based jailbreak。  
> 3. **“通用激活方向”**（Paper 4）首次用线性叠加的方式在模型内部发现可放大 PII 泄露的统一子空间。  
> 4. **“子空间梯度正交化”**（Paper 27）把 Zero‑Order 优化与 Muon 的光谱正交化结合，实现了梯度估计方差的大幅削减。  
> 5. **“统一时序建模”**（Paper 26）把时间序列的理解与生成以图像‑↔‑时间序列双向映射统一，开启跨模态时序大模型的新篇章。  
> 6. **“稀疏专家的几何路由”**（Paper 79）把 MoE 的路由操作提升到 Grassmann 流形层面，实现了可解释、可调的稀疏度。  

下面分方向展开说明，各项均依据摘要原文。

---

## 二、热点方向细分报告

### 1️⃣ 可扩展多智能体强化学习（MARL）与局部性理论  

**共性概括**  
- 所有工作都围绕 **如何在大规模多智能体系统中降低维度灾难**（状态‑动作空间爆炸）展开。  
- 传统做法通过 **环境的“局部性”**（值函数随距离指数衰减）来设计算法；本届出现 **策略依赖的局部性**、**显式动作依赖图**、以及 **时空超图** 等新视角。  

| 论文 | 核心贡献 | 方法亮点 | 实验/任务 |
|------|----------|----------|-----------|
| **1** “A Unified Framework for Locality in Scalable MARL” | 证明 **locality 可以是 policy‑dependent**；提出 **$H^{\pi}$ 分解** 将环境对状态/动作的敏感度 ($E^{s},E^{a}$) 与策略平滑度 $\Pi(\pi)$ 分离；给出 **光谱半径 $\rho(E^{s}+E^{a}\Pi(\pi))<1$** 的紧致条件。 | 基于该理论构建 **局部化块坐标策略改进框架**，并提供收敛保证。 | 在标准 MARL 基准上对比传统范数条件，展示更宽松且更具实际效用。 |
| **7** “Action‑Graph Policies (AGP)” | 引入 **coordination contexts** 捕捉 **agents 之间的动作共依赖**；理论证明 **AGP** 的联合策略表达力严格优于独立策略；在 **部分可观测、反协同惩罚** 环境中取得 **80‑95%** 成功率。 | 将 **动作依赖图** 直接嵌入策略网络，实现去中心化决策时的 **全局约束满足**。 | 多种经典协作/反协同任务（如 StarCraft 微观指挥）与部分可观测的交通控制案例。 |
| **13** “STDSH‑MARL” | 将 **双阶段超图注意力** 融入 **集中训练‑去中心化执行** 框架；提出 **离散+连续混合动作空间** 同时决定相位与绿灯时长。 | 超图分别建模 **空间** 与 **时间** 超边，捕捉跨时段的流量关联；实现 **多模态（公交、私家车）** 优先控制。 | 城市走廊交通信号控制实验（5 种流量情景），在公共交通优先指标上显著领先基线。 |
| **38** “Flickering Multi‑Armed Bandits (FMAB)” | 将 **动作可用性随上一步决定** 的约束抽象为 **在随机演化图上的局部移动**；提出 **两阶段惰性随机游走** 作为探索策略，给出 **子线性 regret** 上界并证明接近最优。 | 在 **Erdős‑Rényi** 与 **Edge‑Markovian** 随机图模型下进行理论分析，展示局部移动对信息获取的额外代价。 | 模拟机器人灾害响应场景，验证算法在移动受限环境中的稳健性。 |

**创新差异**  
- Paper 1 将 **policy 平滑度** 纳入局部性判定，突破了只看环境的保守假设。  
- Paper 7 把 **动作依赖图** 直接写进去中心化策略，是对 **决策层面的协同建模** 的首次系统化。  
- Paper 13 引入 **时空双层超图**，把 **时序信息** 与 **空间拓扑** 同时捕捉，适配 **人本多模态交通** 场景。  
- Paper 38 把 **局部行动可达性** 与 **多臂赌博** 结合，提供了 **带移动约束的在线学习理论**，为实际机器人导航提供了新范式。  

---

### 2️⃣ 大语言模型安全对齐与隐私泄露  

**共性概括**  
- LLM 安全仍被 **单点失效**（fail‑open）机制所困；同时模型内部出现 **可被线性叠加的泄露子空间**（PII、身份信息）。  
- 论文从 **机制设计**、**激活方向发现**、**系统级防御** 三个层面展开。  

| 论文 | 核心贡献 | 方法亮
