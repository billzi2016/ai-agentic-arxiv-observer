# 2026-02-02 · cs.LG · Part 1/1

> 论文数：235 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑02 cs.LG 每日研究动态报告  
（共 235 篇论文，依据摘要撰写，未加入任何未出现的信息）

---

## 一、热点概览  

| 方向 | 近期关键议题 | 代表性论文（摘要关键词） |
|------|--------------|---------------------------|
| **LLM 与传统科学计算** | 利用大语言模型（LLM）进行 PDE 求解、算子推断、代码生成以及物理约束学习 | OpInf‑LLM、The Inlet Rank Collapse in INRs、Physics‑Informed Multi‑Phase Consensus (PIMPC‑GNN)、Unsupervised Physics‑Informed Operator Learning |
| **强化学习 + LLM 推理** | 单时间尺度 Actor‑Critic、相对‑预算理论、低‑维流匹配、Latent Diffusion RL、相对‑预算在 LLM 推理中的样本效率 | Optimal Sample Complexity for Single Time‑Scale Actor‑Critic, A Relative‑Budget Theory for RL with Verifiable Rewards, FLAME, LaDi‑RL |
| **参数高效微调 & 低秩适配** | LoRA 极端低秩（rank‑1）初始化、几何引导、跨任务/跨模态对齐、联邦学习中的低秩更新 | When Is Rank‑1 Enough?；Gap‑Init；Rethinking LoRA for Data‑Heterogeneous Federated Learning；FedGaLore；Muscle loss + FedMuscle |
| **模型压缩、量化与稀疏化** | Tensor‑Network、Tucker/TT/TR、结构化残差、适配器、低秩压缩、稀疏块剪枝、量化误差重建 | Minima, MSign, Preserve‑Then‑Quantize, VQRound, Adaptive Rounding with Vectorized Re‑parameterization |
| **长上下文 & 高效注意力** | 线性注意力的可解释性、全局竞争的恢复、混合注意力、稀疏结构、KV‑Cache 位置无关、状态秩动态 | Softmax Linear Attention、STILL、State Rank Dynamics in Linear‑Attention LLMs、CoMeT, PENCIL |
| **时序预测 & 预测模型新范式** | 统一的 “Agentic TSF” 视角、时间‑频率融合、特征交互、预测‑后‑优化、主动学习与业务实验设计 | Position: The Inevitable End of One‑Architecture‑Fits‑All‑Domains, Back to the Future, T‑LLM, AR‑Opt, SpecTF, LSINet |
| **图神经网络 & 稀疏/多相图学习** | 多相共识、物理信息注入、对称结构、稀疏注意力、图‑Transformer 体系结构 | PIMPC‑GNN, MGKAN, HopFormer, Cardinality‑Preserving Attention Channels, Digi‑Graph Transformers |
| **生成式扩散模型与离散扩散** | 生成式搜索、“一步 Flow Matching”、噪声‑感知采样、离散 Diffusion 的 Test‑time Scaling、约束‑驱动采样 | FLAME, LaDi‑RL, Prism, OeMDM/LoMDM, Search‑Augmented Masked Diffusion, Sparsely Supervised Diffusion |
| **安全、隐私与可解释性** | 长期记忆中的偏见累积、机器擦除、内部流签名、自检与细化、对齐‑感知正则化、L‑LM 解释度量 | How Implicit Bias Accumulates…, Dynamic Memory Tagging, AGT⁽ᴬᴼ⁾, Internal Flow Signatures, Wasserstein Policy Regularization |
| **不确定性、可靠性与统计学习** | Conformal 预测的认知误差、信息‑瓶颈的 Token‑层正则、贝叶斯主动学习、Epistemic Uncertainty、最大熵原理 | Quantifying Epistemic Predictive Uncertainty, InfoTok, Observation‑dependent Bayesian Active Learning, Maximum von Neumann Entropy Principle |
| **理论分析 & 基础框架** | 注意力表达能力层级、几何‑驱动初始化、相对‑预算、流‑匹配的对偶性、随机矩阵视角的 Diffusion 稳定性 | A Provable Expressiveness Hierarchy in Hybrid Linear‑Full Attention, Geometry‑Guided Initialization for PEFT, Relative‑Budget Theory, On the Limits of Layer Pruning for Generative Reasoning, A Random Matrix Theory Perspective on the Consistency of Diffusion Models |

> **整体趋势**：2026 年的 cs.LG 研究正围绕 **LLM 与传统数值方法的深度融合**、**高效算力利用（稀疏化、低秩、压缩）**、**长上下文/大规模生成模型的可控性与安全性**、以及 **理论层面的可解释性与极限分析** 形成交叉。多数工作在 **实验层面提供大幅度的算力/精度提升**（如 10‑100× 加速、2‑3 dB 误差降低），并辅以 **系统化的评估基准**（如 AgroFlux、AICD Bench、TSFM Redundancy、Time‑Series A/B Testing）来验证通用性。

---

## 二、代表性工作细分

下面按照主题对每篇论文进行 **核心贡献、技术要点、实验场景** 的简要阐述（保留所有专有名词，尽量不省略）。

### 1️⃣ LLM + 科学计算与 PDE 求解  

| 编号 | 论文 | 核心贡献 | 方法要点 | 实验/评估 |
|------|------|----------|----------|------------|
| 1 | **OpInf‑LLM: Parametric PDE Solving with LLMs via Operator Inference** | 将 LLM 与 **Operator Inference**（算子推断）结合，实现少量求解数据下的 **参数化 PDE** 预测，并支持自然语言任务说明。 | ① 通过少量数值解生成特征向量；② LLM 负责特征参数化与代码生成；③ 统一的低计算管线提升成功率。 | 在多类 PDE（含未见参数/边界）上实现高精度预测，执行成功率显著高于纯代码生成基线。 |
| 8 | **The Inlet Rank Collapse in Implicit Neural Representations** | 解析 INRs 第一次层的 **低维输入坐标无法填满高维嵌入空间**（Inlet Rank Collapse），并统一解释 Positional Encoding、SIREN、BN 为不同的 **rank‑restoration** 手段。 | 提出 **Rank‑Expanding Initialization**：仅通过初始化确保每层 NTK 的秩随宽度线性增长，无需改网络结构。 | 在 3D 场景重建、图像函数拟合上，标准 MLP 在未经处理时出现细节缺失，使用 Rank‑Expanding Init 后恢复高保真重建。 |
| 140 | **Unsupervised Physics‑Informed Operator Learning through Multi‑Stage Curriculum Training** | 为 **无监督** 学习偏微分算子提供 **多阶段课程**：先强制边界约束，后加入内部残差，逐阶段重置优化器提升收敛稳定性。 | 采用 **Physics‑Informed Spline Fourier Neural Operator (PhIS‑FNO)**，结合 Hermite spline 核与 Fourier 层。 | 在标准 PDE 基准（Poisson、Navier–Stokes）上，已达接近监督学习的误差，仅使用边界少量数据。 |

### 2️⃣ 强化学习、RLHF 与 LLM 推理  

| 编号 | 论文 | 核心贡献 | 方法要点 | 实验/评估 |
|------|------|----------|----------|------------|
| 2 | **Optimal Sample Complexity for Single Time‑Scale Actor‑Critic with Momentum** | 证明 **单时间尺度 AC** 在无限 horizon 折扣 MDP 中的 **ε‑optimal** 样本复杂度可达 **O(ε⁻²)**，比原先的 O(ε⁻³) 更优。 | 引入 **STORM** 动量方差削减 + 近期样本缓冲区均匀抽样；兼容现有深度网络。 | 在离散状态‑动作空间的 Atari‑style 环境中实现理论样本上限。 |
| 7 | **A Relative‑Budget Theory for RL with Verifiable Rewards in LLM Reasoning** | 提出 **相对预算 ξ = H/ E[T]**（生成长度 / 第一次正确解的期望 token 数），解释 **缺乏‑预算、平衡‑预算、充裕‑预算** 三种样本效率 regimes。 | 给出有限样本保证，理论分析 ξ 与奖励方差、信息轨迹的关系。 | 在数学推理与代码生成任务中实验验证，发现 ξ≈1.5‑2.0 时学习最有效。 |
| 9 | **Plain Transformers are Surprisingly Powerful Link Predictors** | 只用 **PENCIL**（Encoder‑only plain Transformer）和 **局部子图抽样**，在无显式结构先验下实现链路预测媲美 GNN + 启发式方法。 | 注意力直接在抽样子图上学习，省去结构编码与大内存。 | 在 Cora、PubMed、Ogb‑lsc 等基准上超过 GNN + 记忆基线，且参数更轻。 |
| 20 | **Boosting Maximum Entropy RL via One‑Step Flow Matching (FLAME)** | 将 **Flow Matching**（一次性生成）与 **Maximum Entropy RL** 结合，解决能量‑基分布的分区函数估计难题。 | ① Q‑Reweighted FM 目标；② 去偏差的 **entropy estimator**；③ **MeanFlow** 用于一‑step 控制。 | 在 MuJoCo 连续控制任务中跑出比多步 diffusion 与 Gaussian baselines 更低的采样延迟且保持最优回报。 |
| 21 | **What Do Agents Learn from Trajectory‑SFT: Semantics or Interfaces?** | 通过 **PIPE** 测试集成环境改写，发现 **Trajectory‑SFT** 主要学习 **接口快捷方式**，在接口轻微改动时性能急剧下降。 | 设计了 **Interface Reliance (IR)** 指标，系统评估 16 种 AgentBench/AgentGym 环境。 | 结果显示，更强的 SFT 并不保证跨接口鲁棒性。 |
| 39 | **LaDi‑RL: Latent Diffusion Reasoning Prevents Entropy Collapse in RL** | 将 **Diffusion Model** 用于生成 **latent 推理轨迹**，并通过 **层级 latent‑text rollout** 消除 “latent‑vs‑text” 信号混淆。 | 对每条 latent 轨迹多次解码并聚合 reward，降低方差。 | 在代码生成与数学推理的 Pass@1 中分别提升 9.4% 与 5.7%。 |
| 47 | **A Provable Expressiveness Hierarchy in Hybrid Linear‑Full Attention** | 理论上证明 **Hybrid Attention**（少量全注意力层 + 大量线性层）在 **多步函数组合** 任务上严格弱于全 **Full‑Attention** 网络。 | 建立 **(L+1) 层 Full‑Attention** 可解决任务，而要用 **2^{3L²}** 线性层仍不行。 | 为保持表达能力提供了明确的层数与注意力种类的设计指引。 |
| 56 | **DOGMA: Data‑centric Structured Single‑cell Transcriptomics Analysis** | 用 **Cell Ontology、Phylogenetic、Gene Ontology** 进行多层次先验注入，构建 **跨物种、跨组织** 图结构。 | 传统图‑构造 + 结构化源码；显著降低 GPU 需求且在 zero‑shot 细胞类型识别上领先。 | 在 3 大跨物种 benchmark 中取得最高准确率。 |

### 3️⃣ 参数高效微调（PEFT）与低秩适配  

| 编号 | 论文 | 核心贡献 | 方法要点 | 实验/评估 |
|------|------|----------|----------|------------|
| 6 | **When Is Rank‑1 Enough? Geometry‑Guided Initialization for Parameter‑Efficient Fine‑Tuning** | 解释 **rank‑1 LoRA** 不稳定根源在于 **模态‑gap 方向** 主导梯度；提出 **Gap‑Init** 对齐该方向。 | 从少量校准数据估计模态‑gap 向量，初始化 LoRA 并保持零更新。 | 在多模态视觉‑语言任务上，rank‑1 训练收敛速度与 rank‑8 相当或更好。 |
| 13 | **Nearly Optimal Active Preference Learning and Its Application to LLM Alignment** | 为 **偏好学习** 设计算法，提供 **实例依赖的标签复杂度上界** 与实用 **greedy** 方案。 | 基于 **preference‑specific design** 而非传统 G/D‑optimality。 | 在真实人类偏好数据集上显著提升标注效率。 |
| 15 | **A Lightweight Sparse Interaction Network for Time Series Forecasting (LSINet)** | 在时间序列中通过 **Multi‑head Sparse Interaction Mechanism (MSIM)** 直接学习稀疏时序关联，替代自注意力的全连接。 | 采用 Bernoulli 采样稀疏性 + 自适应正则化；共享交互学习 (SIL) 进一步提升收敛。 | 在 30+ 公共 TSF 数据集上比线性模型与 Transformer 更准且更快。 |
| 18 | **Adaptive Rollout Allocation for Online RL with Verifiable Rewards (VIP)** | 用 **Gaussian Process** 预测每个 prompt 的成功概率，形成 **方差感知 rollout 分配**，最小化梯度方差。 | 通过二次规划在固定算力预算下分配 rollout 数。 | 在多种 RLVR 基准上提升采样效率，跑出更高回报。 |
| 22 | **A Practical Tensor‑Network Compression Pipeline for Production‑Scale LLMs (Minima)** | 结合 **轻量卷积预测器** 与 **Tucker/TT/TR** 混合分解，实现 **8k‑token** 上的显存从 64 GiB → 40 GiB，推理吞吐 50→75 token/s。 | 预训练感知层‑敏感度，混合结构化压缩 + 短期微调 + 自研 Triton/CUDA kernel。 | 在 Qwen3‑32B 上测试，方案在高并发下仍保持 30‑% 加速。 |
| 41 | **MSign: Optimizer Preventing Training Instability in LLMs via Stable Rank Restoration** | 发现 **Stable Rank** 与 **相邻层 Jacobian 对齐** 是梯度爆炸的根源，提出 **MSign** 通过 **矩阵符号** 定期恢复 stable rank。 | 仅 < 7% 额外算力，适用于 5M‑3B 参数模型。
