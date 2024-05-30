# 2024-05-26 · cs.LG · Part 1/1

> 论文数：64 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑05‑26  cs.LG（机器学习）日度研究动态报告**  
**共 64 篇论文**（第 1/1 部分），涵盖强化学习、图神经网络、大语言模型（LLM）加速、生成模型理论、优化方法、联邦学习、时间序列与医疗、以及多种方法论与系统性综述。下面按**热点方向**进行归类，先概括总体趋势，再逐篇给出核心贡献、方法要点、实验任务与应用场景，最后指出**值得关注的趋势**与**潜在研究机会**。所有专有名词、模型名称、数据集等保留原文英文。

---

## 1. 热点方向概览

| 热点方向 | 涉及篇数 | 关键关键词 |
|----------|----------|------------|
| **强化学习与 RL‑HF** | 9 (1,2,17,18,32,46,41,12,50) | on‑policy replay, 多智能体技能发现, Jump‑Diffusion RL, 程序化 RL, 多状态 TD, 终身 RL, RLHF 过度优化, 离线模仿学习 |
| **图神经网络 & 图结构学习** | 9 (7,11,24,27,43,44,45,57,58) | 文本层面图注入攻击, 离散节点标识, 因果图 NAS, 图检索增强生成 (GRAG), 双视角超图网络, 可解释 GNN, 边依赖图模型, 双注意力 Transformer |
| **大模型效率与量化** | 7 (8,15,33,55,56,62,63) | 旋转量化 (SpinQuant), KV‑Cache 融合 (CacheBlend), 低秩适配器量化 (LoQT), 混合 SSM‑Transformer (Zamba), 主动因果干预 (CAASL), 子空间节点剪枝, Telecom‑数据驱动移动预测 |
| **生成模型与扩散理论** | 4 (3,10,23,14) | 可组合性核理论, 高斯混合平滑性, 幻觉信息论分析, 统计流匹配 (SFM) |
| **二阶与自适应优化** | 3 (6,46,36) | Fisher 信息二阶 (AdaFisher), 参数无调节终身 RL 优化 (TRAC), Transformer 高阶导数显式学习界限 |
| **联邦学习与分布式协同** | 5 (21,38,39,53,40) | 多层加法模型 (FeMAM), 公平 FL, 成本感知多 LLM 选择 (C2MAB‑V), 联邦生成模型综述, 正则化投影矩阵聚类 |
| **时间序列、健康监测与缺失值** | 5 (4,34,45,60,64) | 多源运动传感器转移学习, 可扩展数值嵌入 (SCANE / SUMMIT), 误差上界 Bregman 鲁棒性, 营养因素解释 AD 死亡, 临床缺失掩码设计 |
| **模块化/混合专家 & 低秩方法** | 4 (51,47,48,52) | TensorPoly / TLoRA, MoE 剪枝, Kolmogorov‑Arnold 算法加速 Grokking, SSM/Transformer 复杂度限制 |
| **系统综述与方法论** | 3 (5,53,49) | BPM 中的机器学习系统综述, 联邦生成模型系统综述, Friedman's 类分布估计评论 |
| **理论分析与新数学框架** | 4 (20,30,31,41) | 球面对比学习 (vMF), SE(3) 超图学习, Fourier 切片 Wasserstein 嵌入, 元安全 RL CMDP‑online |

> **总体趋势**  
> 1. **强化学习** 正在向 **离线/多任务**、**层次化技能**、**安全性**（RLHF、约束）以及 **连续时间**（jump‑diffusion）方向快速扩展。  
> 2. **图结构学习** 关注 **可解释性**（节点标识、因果 NAS）与 **攻击防御**（文本层面图注入）以及 **跨模态检索**（GRAG）。  
> 3. **大型语言模型** 的 **加速、量化、缓存复用** 成为硬件受限环境的核心技术，出现了 **旋转量化**、**KV‑Cache 融合**、**低秩适配器**等创新。  
> 4. **生成模型** 与 **扩散过程** 仍然是理论焦点：从 **可组合性** 的核视角到 **高斯混合平滑性** 再到 **信息论幻觉界限**，为评估与改进提供了更严谨的数学工具。  
> 5. **联邦学习** 正在向 **层次化知识共享**、**公平性**、**成本感知** 与 **生成模型联邦化** 方向深化，使得跨机构协同更具可行性。  

下面对每篇论文作 **核心要点** 描述，按上述热点方向排列，便于快速定位。

---

## 2. 代表性工作与核心贡献（按热点方向）

### 2.1 强化学习 & RL‑HF（9篇）

| # | 题目 | 核心贡献 | 方法亮点 | 任务/实验 | 应用场景 |
|---|------|----------|----------|-----------|----------|
| **1** | **Rewarded Region Replay (R3) for Policy Learning with Discrete Action Space** | 在 **PPO** 基础上加入 **成功轨迹回放**（reward > 阈值）并通过 **重要性采样裁剪** 降低方差。 | 1) Replay buffer 只保存高奖励轨迹；2) 剔除重要性采样比率过大的样本；3) 进一步提出 **Dense R3 (DR3)** 适用于稠密奖励。 | 在 **MiniGrid** 的 **DoorKeyEnv / CrossingEnv**（稀疏奖励）以及 **CartPole‑V1**（稠密）上显著超越 PPO 与 **DDQN**。 | 离散动作、稀疏或稠密奖励的强化学习环境。 |
| **2** | **Variational Offline Multi‑agent Skill Discovery** | 首次在 **离线多任务** 数据上自动发现 **子群协同模式** 与 **时间抽象**，形成可迁移的 **多智能体技能**。 | 两种 **auto‑encoder**：`VO‑MASD‑3D`（捕获 3‑D 子群‑时间抽象）与 `VO‑MASD‑Hier`（层次化）；核心 **动态分组函数** 自动检测潜在子群；技能可跨任务 **零再训练** 迁移。 | 在 **StarCraft** 微观对战任务上显著超越现有层次化 MARL 方法，特别在 **延迟/稀疏奖励** 环境中表现优异。 | 多智能体协同、离线数据利用、跨任务技能迁移。 |
| **17** | **Reinforcement Learning for Jump‑Diffusions, with Financial Applications** | 将 **Entropy‑regularized** RL 推广到 **跳跃‑扩散** 动态，并证明 **policy evaluation / q‑learning** 仍可直接复用，无需额外判断。 | 理论上展示 **跳跃** 对 **actor/critic 参数化** 影响；在 **均值‑方差** 投资组合与 **期权对冲** 两大金融案例中验证不变性。 | 金融 **资产配置** 与 **期权对冲** 场景。 | 金融时间序列控制、风险管理。 |
| **18** | **Synthesizing Programmatic Reinforcement Learning Policies with Large Language Model Guided Search** | 通过 **LLM‑guided** 随机搜索，将 **自然语言任务描述** 转化为 **Pythonic‑DSL** 程序，再用 **Scheduled Hill Climbing** 优化。 | 1) LLM 先生成 Python 代码；2) 自动转换为 DSL；3) 搜索策略提升样本效率。 | 在 **Karel** 编程任务以及两个新设自然语言‑驱动任务上，大幅降低所需交互次数（相较于传统 PRL）。 | 程序化 RL、可解释策略、无编程经验用户。 |
| **32** | **Multi‑State TD Target for Model‑Free Reinforcement Learning** | 将 **TD target** 从单一步状态扩展到 **多个后续状态**（MSTD），并在 **DDPG**、**SAC** 中实现完整 **actor‑critic** 框架。 | 两种 **replay buffer** 管理模式；在 **MSTD** 中组合多个后续价值，提高价值估计的鲁棒性。 | 在若干经典控制任务上显著提升收敛速度与最终收益。 | 通用模型自由 RL、价值函数改进。 |
| **46** | **Fast TRAC: A Parameter‑Free Optimizer for Lifelong Reinforcement Learning** | 通过 **online convex optimization** 理论，提出 **参数自由** 的 **TRAC** 优化器，自动适应 **分布漂移** 与 **非凸** 环境。 | 无需超参数调节；在 **Procgen、Atari、Gym‑Control** 中显著抑制 **塑性丧失**，快速适应新任务。 | 终身学习场景：连续任务序列。 | 长期 RL 系统、机器人自适应。 |
| **41** | **A CMDP‑within‑online framework for Meta‑Safe Reinforcement Learning** | 首次在 **元安全 RL** 中加入 **约束 CMDP**；给出 **任务平均 regret** 与 **约束违规** 的理论上限。 | 采用 **梯度元学习** + **离线分布校正**；支持 **自适应学习率** 与 **动态竞争 Oracle**。 | 在若干安全约束任务（如机器人避碰）上验证约束满足率提升。 | 高安全需求的 RL（自动驾驶、工业机器人）。 |
| **12** | **Provably Mitigating Overoptimization in RLHF** | 将 **SFT loss** 视作 **对抗正则化**，提出 **Regularized Preference Optimization (RPO)**：组合 **直接偏好优化 (DPO)** 与 **监督微调 (SFT)**。 | 通过 **奖励惩罚项** 抑制代理奖励异常高的动作；提供 **理论样本效率** 保证。 | 对 **LLM** 对齐实验显示 RPO 超越 DPO 基线。 | 大语言模型对齐、安全生成。 |
| **50** | **Provably Efficient Off‑Policy Adversarial Imitation Learning with Convergence Guarantees** | 证明 **离线 AIL** 在复用 **最近 K^{o(√K)}** 策略产生的样本时仍保持收敛，且 **分布漂移误差** 被更多数据优势抵消。 | 不使用重要性采样；提供 **样本复杂度** 与 **收敛** 的理论界。 | 通过实验验证离线 AIL 的样本效率。 | 模仿学习、机器人行为克隆。 |

**趋势解读**  
- **离线+层次化**：从离线多任务技能（论文 2）到离线模仿学习（论文 50），表明 *数据效率* 与 *跨任务迁移* 成为关键。  
- **安全与对齐**：RLHF 过度优化（12）与元安全 RL（41）共同体现了 *约束保证* 正在被系统化。  
- **多状态价值估计**（32）和 **参数自由终身优化**（46）显示 *价值函数的多样化* 与 *自适应学习率* 正在突破传统单步 TD 与手动调参的局限。  

---

### 2.2 图神经网络、图结构学习 & 可解释性（9篇）

| # | 题目 | 核心贡献 | 方法亮点 | 实验/数据 | 应用 |
|---|------|----------|----------|-----------|------|
| **7** | **Intruding with Words: Towards Understanding Graph Injection Attacks at the Text Level** | 首次在 **文本层面** 对 **Graph Injection Attacks (GIAs)** 进行研究，提出 **WTGIA**（基于词频）以及两种更复杂的文本注入方案。 | 通过理论与实证证明 **文本可解释性** 对攻击力度的影响；展示使用 **定制文本嵌入** 或 **LLM‑预测器** 可显著提升防御。 | 在 **文本属性图 (TAG)** 上的对抗实验。 | 社交网络安全、知识图谱防御。 |
| **11** | **Node Identifiers: Compact, Discrete Representations for Efficient Graph Learning** | 将 **GNN** 连续嵌入经 **向量量化** 压缩为 **int4**（6‑15 维）离散码，形成 **Node IDs**。 | 支持 **自监督/监督** 双模式；显著提升 **推理速度、内存占用**，且保持 SOTA 性能。 | 在 **34** 个图数据集（节点分类、图分类、链接预测、属性聚类）上验证。 | 大规模图推理、边缘计算。 |
| **24** | **Causal‑aware Graph Neural Architecture Search under Distribution Shifts** | 提出 **CARNAS**，在 **NAS** 过程中发现 **因果子图**（stable across distributions）并在潜在空间 ** intervene** 以消除 spurious 关联。 | 三大模块：*Disentangled Causal Subgraph Identification*、*Graph Embedding Intervention*、*Invariant Architecture Customization*。 | 在多种 OOD 图基准上实现领先的 **Out‑of‑Distribution** 泛化。 | 自动化 GNN 设计、跨域图学习。 |
| **27** | **GRAG: Graph Retrieval‑Augmented Generation** | 将 **RAG** 扩展到 **文本子图** 检索；提出 **线性时间** 的 **divide‑and‑conquer** 子图检索算法及 **双视图（文本+图）** 融合方式。 | 通过 **Graph‑aware** 提示提升 LLM 对 **多跳图推理** 的能力。 | 在 **图推理基准**（如 citation, social, knowledge graphs）上显著超越传统 RAG。 | 文本图检索、问答系统、知识增强生成。 |
| **43** | **DPHGNN: A Dual Perspective Hypergraph Neural Networks** | 结合 **拓扑感知空间+谱学习**，通过 **等变算子学习** 同时捕获 **低阶（图）** 与 **高阶（超图）** 语义。 | 动态融合图特征到超图结构；理论上突破 **1‑GWL** 表达力。 | 在 **8** 个超图数据集上实现显著提升；在电商 RTO 任务上提升 **7%** macro‑F1。 | 超图建模、推荐系统、社交网络。 |
| **44** | **Graph neural networks with configuration cross‑attention for tensor compilers** | 将
