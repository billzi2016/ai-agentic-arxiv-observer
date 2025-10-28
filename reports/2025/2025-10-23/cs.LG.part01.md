# 2025-10-23 · cs.LG · Part 1/1

> 论文数：116 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑10‑23 cs.LG（机器学习）每日研究动态报告  

**本文仅依据各篇论文的标题与摘要撰写，未加入任何未出现的信息。**  
报告采用**中文**撰写，保留所有专有名词、模型/数据集/方法名称（原文不译），并对每篇论文的核心贡献、技术特点、所解决的任务以及实验对象或应用场景做完整阐述。对同一方向的多篇工作先进行共性概括，再分别指出差异与亮点。报告分为 **热点方向、代表性工作、创新方法、值得关注的趋势** 四大块，兼具科普性，帮助非专业读者快速捕捉当日机器学习前沿动态。

---

## 1. 当日热点方向概览  

| 方向 | 关键关键词 | 代表论文 (编号) |
|------|------------|----------------|
| **可解释/解释性机器学习** | Shapelet、Shapley、选择性分类、加权距离、原子性解释 | 1, 4, 19 |
| **因果发现与因果推断** | GES、GraN‑DAG、DDQN、游戏论、因果子图、分布不变性 | 3, 28 |
| **强化学习与安全/风险感知** | Suicide‑risk、Risk‑averse constrained RL、Max‑Min MORL、显式人类价值、任务推断 | 2, 11, 17, 10, 21 |
| **联邦学习、隐私与去中心化** | 贡献导向、元变分 dropout、差分隐私、统计校正、适应性噪声 | 14, 15, 8, 20, 55 |
| **图神经网络（GNN）与图结构学习** | 知识混合、结构不变性、重排/重连、跨模态图、药‑药相互作用 | 18, 48, 41, 64, 28 |
| **大模型对齐、RLHF 与奖励模型** | Direct Preference Optimization、RLHF、LLM‑judge、奖励不确定性、价值加权 RL | 37, 33, 10, 22 |
| **时间序列建模与预测** | Shapelet、TSFM、合成基准、极端事件、分层对齐、InvDec | 1, 6, 25, 61, 30 |
| **多模态学习与跨模态对齐** | LLM/LMM、变分 Dirichlet、负学习、光谱‑分子双向、MOF | 71, 81, 54, 92 |
| **应用驱动的机器学习** | tau 蛋白传播、癌症早筛、脑肿瘤分类、跑道检测、金融组合、药物相互作用 | 7, 13, 29, 32, 78, 41 |
| **理论与基础分析** | 可复制性、SGD 收敛、收敛理论、规模律、信息论下界 | 12, 51, 35, 60 |
| **评测、基准与系统工具** | ImpossibleBench、Explainable Benchmark、GPU ECC、CIF、KV‑Cache 管理 | 22, 40, 23, 116 |

> **总体趋势**：  
> 1. **解释性继续深入**，从传统的特征层面（Weighted KNN、Shapelet）向 **结构化、因果层面的解释**（ShapeX、Partial‑Collapse 诊断）迈进。  
> 2. **因果发现** 通过 **强化学习/游戏论**（DDQN 对抗 GES）实现了 **有限样本保证**，标志着理论与可扩展性的首次大规模融合。  
> 3. **强化学习** 趋向 **安全与风险感知**（风险规避约束、价值‑加权奖励、任务推断），以及 **多目标、最大‑最小** 视角的算法收敛性分析。  
> 4. **联邦学习** 正在从 **“统一聚合”** 向 **“贡献感知、统计校正、动态噪声”** 迁移，重点解决 **数据异质性** 与 **隐私‑效率** 的双重挑战。  
> 5. **大模型对齐** 的研究聚焦 **奖励模型的可靠性**（LLM‑judge 路由、DPO‑misspecification）和 **显式价值**（RLEV），并尝试 **低计算成本的对齐方案**。  
> 6. **时间序列领域** 通过 **Shapelet‑driven 解释、TS Foundation Model 重新定位、极端事件知识蒸馏** 等方式，努力弥合 **实验室‑真实世界** 的性能差距。  

---

## 2. 代表性工作细分

### 2.1 可解释 / 解释性机器学习  

| 编号 | 论文标题 | 核心贡献 & 方法 | 任务场景 / 数据集 | 亮点 |
|------|----------|------------------|-------------------|------|
| 1 | **ShapeX: Shapelet‑Driven Post Hoc Explanations for Time Series Classification Models** | 首次将 **shapelet**（关键子序列）与 **Shapley 值** 结合，提出 **Shapelet Describe‑and‑Detect (SDD)** 框架学习多样化 shapelet 集合；通过 shapelet 级别的解释提升因果可信度。 | 合成 & 真实时间序列分类数据（如 UCR 基准） | 注重 **因果关系** 而非仅相关性，显著提升解释精度。 |
| 4 | **On pattern classification with weighted dimensions** | 详细分析 **加权 Minkowski 距离** 对 KNN 的影响，提出 **新维度加权方案** 并将其嵌入 KNN；在基因表达等高维少样本数据上提升约 **10%** 准确率。 | 合成、基因表达（micro‑array）等高维小样本数据 | 通过 **调节距离度量的形状** 来实现更可靠的邻居选择。 |
| 19 | **What Does It Take to Build a Performant Selective Classifier?** | 首次给出 **selective‑classification gap** 的五项误差分解（噪声、近似、排名、统计、实现/迁移），证明 **单调后处理校准** 只能略微缩小 gap，需要 **重新排序** 的打分机制。 | 合成 two‑moons & 视觉、语言基准（CIFAR‑10、GLUE） | 为构建 **几乎理想的“拒绝”模型** 提供量化设计指南。 |
| 5 | **Why Prototypes Collapse: Diagnosing and Preventing Partial Collapse in Prototypical Self‑Supervised Learning** | 通过 **解耦训练**（Encoder 与 Gaussian‑Mixture Prototype）防止 **原型坍缩**，不需要额外正则化；实验显示可显著提升下游任务。 | 图像、文本自监督预训练数据 | 解释了 **joint optimization** 产生的 shortcut，提供 **原理性解决方案**。 |

> **共性**：这些工作均聚焦 **后验解释**，但从 **特征层面**（加权 KNN、Shapley）到 **结构层面**（原型合集、选择性排序）呈现 **层级递进**。  
> **差异**：ShapeX 强调 **时间序列子结构**，4 侧重 **距离度量的几何调节**，19 关注 **模型拒绝机制**，5 则从 **自监督原型设计** 入手。

---

### 2.2 因果发现与因果推断  

| 编号 | 论文标题 | 核心贡献 & 方法 | 任务/数据 | 亮点 |
|------|----------|----------------|------------|------|
| 3 | **Competition is the key: A Game Theoretic Causal Discovery Approach** | 将 **DDQN** 设为对手（GES/GraN‑DAG），以**竞争 + warm‑start** 方式学习因果图；提供 **有限样本一致性保证** 并在 30‑node 合成 SEM、Sachs、Hepar2、Dream、Andes 等大规模基准上均优于基线。 | 合成 SEM、真实基因调控网络（Sachs）等 | 第一次在 **RL + 强基准图** 中实现 **理论安全性 + 实际可扩展性**。 |
| 28 | **Quantifying Distributional Invariance in Causal Subgraph for IRM‑Free Graph Generalization** | 提出 **Invariant Distribution Criterion**：因果子图在不同环境下的分布变化显著小于非因果部分；基于 **范数引导的目标** 直接发现因果子图，无需环境标签。 | 图分类基准（OGB‑MolPCBA、PPIs） | **IRM‑free** 方法，显著提升 OOD 图泛化。 |
| 48 | **Structural Invariance Matters: Rethinking Graph Rewiring through Graph Metrics** | 系统分析 **七种图重连策略** 对 **局部/全局结构指标** 的影响，发现 **保留局部结构** 是性能提升的关键。 | 节点分类基准（Cora、Citeseer、Pubmed） | 为 **图重连** 提供 **量化设计原则**。 |

> **共性**：三篇均关注 **结构不变性** 与 **跨环境/跨图的一致性**，从不同角度（RL 对抗、范数约束、图度量）提供 **理论保证**。  
> **差异**：3 引入 **游戏论 + 强基线**，28 侧重 **无环境标签的因果子图挖掘**，48 则是 **图拓扑层面的实证研究**。

---

### 2.3 强化学习、风险感知与任务推断  

| 编号 | 论文标题 | 核心贡献 & 方法 | 任务/数据 | 亮点 |
|------|----------|----------------|------------|------|
| 2 | **Hierarchical Dual‑Head Model for Suicide Risk Assessment via MentalRoBERTa** | 基于 **MentalRoBERTa** 的 **双头**（CORAL 保序 + 标准分类）模型；加入 **时间间隔嵌入** 捕捉帖子发布节律；采用 **混合精度、层冻结** 提升计算效率。 | 社交媒体自杀风险四级划分（indicator‑ideation‑behavior‑attempt） | 同时解决 **类别不平衡、序列动态、序数关系**。 |
| 10 | **Every Question Has Its Own Value: Reinforcement Learning with Explicit Human Values** | **RLEV** 将 **人类价值标签** 直接嵌入奖励函数；在 **exam‑style** 数据上对比 **RLVR**（仅二元正确性奖励）表现更好，且学习 **价值‑感知停止策略**。 | LLM 生成任务（问答、代码） | 通过 **梯度放大** 实现 **价值敏感** 行为，验证了 **价值对齐** 的实效性。 |
| 11 | **Risk‑Averse Constrained Reinforcement Learning with Optimized Certainty Equivalents** | 引入 **Optimized Certainty Equivalents (OCE)** 进行 **风险‑约束**，在 **强 Lagrangian 双侧对偶** 框架下保持原约束等价性；可直接包裹在 **PPO** 等标准 RL 求解器上。 | 金融/机器人安全任务 | 提供 **尾部风险** 的显式控制，兼顾 **收敛理论**。 |
| 17 | **Multi‑Objective Reinforcement Learning with Max‑Min Criterion: A Game‑Theoretic Approach** | 将 **max‑min MORL** 重构为 **双玩家零和正则化连续博弈**，使用 **mirror descent** 求解；给出 **迭代/样本复杂度** 上界并加入 **自适应正则化**。 | Tabular MORL 环境 & 深度 MORL 基准 | **全局收敛** 与 **样本效率** 双保障。 |
| 21 | **Optimistic Task Inference for Behavior Foundation Models** | **OpTI‑BFM** 通过 **上置信度（optimistic）** 对奖励函数不确定性建模，引导 **行为基础模型** 在测试时主动收集数据；理论上给出 **线性 bandit** regret bound。 | 零‑shot RL 基准（Meta‑World、DM‑Control） | 在 **数个回合** 内实现 **任务推断**，显著降低算力需求。 |

> **共性**：这些工作均在 **强化学习** 中加入 **风险/价值/任务不确定性** 的显式建模，体现了 **从“最大化回报”向“安全、价值、任务推断”转变** 的趋势。  
> **差异**：2 关注 **自然语言社交媒体风险**，10 关注 **LLM 对齐的价值感知**，11、17 则在 **数值 RL** 中提供 **理论收敛与风险约束**，21 更偏向 **大模型零‑shot任务推断**。

---

### 2.4 联邦学习、隐私与去中心化  

| 编号 | 论文标题 | 核心贡献 & 方法 | 任务/数据 | 亮点 |
|------|----------|----------------|------------|------|
| 8 | **ADP‑VRSGP: Decentralized Learning with Adaptive Differential Privacy via Variance‑Reduced Stochastic Gradient Push** | 动态调节 **噪声方差 & 学习率**（分步衰减），结合 **历史梯度融合** 与 **push‑sum**，实现 **节点‑级别个性化隐私** 与 **时变拓扑** 的稳健收敛。 | 多客户端图/图像分类、时序预测 | 在 **强隐私保证** 下提升 **收敛速度** 与 **模型性能**。 |
| 14 | **CO‑PFL: Contribution‑Oriented Personalized Federated Learning** | **双子空间（梯度方向差异 & 预测偏差）** 评估客户端贡献，结合 **参数‑层面个性化** 与 **mask‑aware 动量**，显著提升 **个性化精度** 与 **收敛稳定性**。 | CIFAR‑10 系列 & Mini‑ImageNet | 克服传统 *等贡献* 假设，实现 **高质量个性化**。 |
| 15 | **Federated
