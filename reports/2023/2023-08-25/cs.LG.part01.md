# 2023-08-25 · cs.LG · Part 1/1

> 论文数：36 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑08‑25 cs.LG 当日研究动态报告  

**概览**  
本日 arXiv cs.LG 版块共收录 36 篇论文，涵盖 **大模型压缩、联邦学习、图神经网络、强化学习与控制、排序公平、微调与概念保持、资源受限训练、生成式质量‑多样性、以及若干基础模型创新** 等热点方向。整体来看，**模型压缩与资源效能**、**去中心化学习（联邦/分布式）**、以及 **把物理/几何先验引入深度学习** 是本日最为活跃的研究群体；在强化学习领域，**将语言模型与质量‑多样性方法结合** 以及 **在真实控制系统中探索近似模型的优势** 亦呈现出新的思路。以下按主题逐篇梳理核心贡献、技术要点、实验设置及可能的应用前景，并在每个主题末给出趋势性评述。

---

## 1️⃣ 大模型压缩与量化（Quantization for LLMs）

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/结果 |
|------|----------|----------|----------|-----------|
| **[1]** | **OmniQuant: Omnidirectionally Calibrated Quantization for Large Language Models** | 提出 **OmniQuant**——一种在保持 PTQ 高效性的前提下，实现 **全方向（权重、激活、不同位宽）** 量化的统一框架。 | - **Learnable Weight Clipping (LWC)**：对权重的极值进行可学习裁剪，以适配低位宽。<br>- **Learnable Equivalent Transformation (LET)**：将激活的离群点“迁移”到权重空间，通过等价变换降低激活量化难度。<br>- **块级误差最小化** 的可微分优化，使得仅用 128 条样本即可在 1–16 h 内完成 7B‑70B LLaMA‑2 系列模型的量化。 | 在 **W4A4、W6A6、W4A16、W3A16、W2A16** 等配置上均显著优于现有 PTQ 方法；在实际设备上实现 **推理速度提升 + 内存占用显著下降**。代码已开源。 |

### 研究趋势  
- **可学习量化参数** 正在取代传统的手工阈值，尤其在 **极低位宽 (≤4 bit)** 场景中展现出显著的鲁棒性。  
- 通过 **等价变换** 把难以量化的激活转化为权重，实现 “**量化重心迁移**” 的新思路，可能成为后续 LLM 部署的标准做法。

---

## 2️⃣ 联邦学习与去中心化学习（Federated / Decentralized Learning）

| 编号 | 论文标题 | 关注点 | 创新点 | 实验/结论 |
|------|----------|--------|--------|----------|
| **[2]** | **Federated Learning in IoT: a Survey from a Resource-Constrained Perspective** | 综合综述，聚焦 **IoT 端资源限制**（算力、存储、通信）对 FL 的影响。 | - 从 **客户端** 与 **服务器** 两层面分类现有解决方案。<br>- 提出 **新评估指标**（如能耗‑效率、通信时延、模型收敛速率）专用于资源受限设备。 | 梳理了 80+ 篇文献，为后续算法设计提供参考基准。 |
| **[3]** | **DAG-ACFL: Asynchronous Clustered Federated Learning based on DAG-DLT** | 将 **异步** 与 **聚类** 融合，解决 **非 IID** 客户端数据。 | - 基于 **DAG‑DLT**（有向无环图分布式账本）实现去中心化模型共享。<br>- **余弦相似度 tip 选择** 与 **变点检测自适应 tip 数量** 两大算法。 | 在多个公开数据集上对比同步 CFL，显示 **通信/存储开销更低且聚类效果更好**。 |
| **[8]** | **Heterogeneous Federated Learning via Personalized Generative Networks** | 通过 **生成式模型** 缓解 **统计异构**（概念漂移）问题。 | - 服务器为每个客户端训练 **专属生成器**，生成对齐数据以降低模型冲突。<br>- 通过 **理论证明** 表明降低客户端间分布差异可加速全局收敛。 | 在合成数据及真实数据集上验证，显著提升全局模型的 **泛化** 与 **收敛速度**。 |
| **[9]** | **Heterogeneous Decentralized Machine Unlearning with Seed Model Distillation** | 针对 **GDPR 等法规** 要求的 **机器忘记**，提供去中心化解方案。 | - 利用 **种子模型蒸馏** 构建 **可擦除的模型集合**（Ensemble）。<br>- 兼容 **异构本地模型**，提升实际部署的可扩展性。 | 在 3 个真实数据集上实现 **SOTA** 级的忘记效率与模型性能保留。 |
| **[14]** | **Federated Linear Bandit Learning via Over-the-Air Computation** | 将 **联邦线性 Bandit** 与 **空中计算 (AirComp)** 融合，降低通信开销。 | - 通过 **模拟信号叠加** 实现一次性聚合多个设备的梯度更新。<br>- 给出 **噪声扰动下的 regret 上界**。 | 理论证明 + 仿真实验显示在噪声信道下仍能保持竞争的 regret。 |
| **[32]** | **REFT: Resource-Efficient Federated Training Framework for Heterogeneous and Resource-Constrained Environments** | 关注 **异构设备的算力/存储限制**，提出 **Variable Pruning** 与 **知识蒸馏** 双管齐下。 | - **可变裁剪** 根据每个客户端的硬件能力自适应稀疏率。<br>- 通过 **蒸馏** 减少往返通信次数。 | 在图像分类任务中验证，显著降低 **带宽消耗** 同时保持精度。 |

### 综合评述  
- **去中心化账本 (DAG‑DLT)** 正在被探索用于 **安全、无中心化的模型聚合**，但仍受制于 **存储成本**；本月的 **DAG‑ACFL** 在 **tip 选择** 机制上做了有效的成本控制。  
- **生成式网络** 与 **蒸馏** 成为 **缓解数据异构** 与 **实现机器忘记** 的新工具。  
- **空中计算** 为 **大规模 FL** 提供了 **一次聚合** 的物理层面解决方案，开启了 **通信‑感知联合优化** 的新方向。  

---

## 3️⃣ 图神经网络（GNN）‑安全、效率与几何先验

| 编号 | 论文标题 | 关注点 | 创新点 | 实验/结论 |
|------|----------|--------|--------|----------|
| **[4]** | **SEGNO: Generalizing Equivariant Graph Neural Networks with Physical Inductive Biases** | 将 **二阶动力学** 与 **连续状态转移** 引入等变 GNN。 | - **Second‑order Equivariant GNN ODE (SEGNO)**：在保持 SE(3) 等变性的同时，使用 **二阶微分方程** 捕获加速度信息。<br>- 理论证明 **唯一轨迹学习** 与 **误差上界**。 | 在分子动力学与动作捕捉数据上显著超越 SOTA。 |
| **[11]** | **Hyperbolic Random Forests** | 将 **随机森林** 带入 **双曲空间** 处理层次结构数据。 | - 使用 **horo‑sphere** 重新定义划分超平面。<br>- 通过 **大间隔分类器** 近似全局最优划分；提出 **类合并（lowest common ancestor）** 与 **类平衡大间隔损失**，解决多类不平衡。 | 在标准层次数据集及新基准上均超越 **超平面 SVM** 与 **超曲面 logistic**。 |
| **[22]** | **Staleness-Alleviated Distributed GNN Training via Online Dynamic-Embedding Prediction** | 解决 **分布式 GNN 训练** 中因历史嵌入缓存导致的 **时滞 (staleness)**。 | - 将嵌入演化视作 **时序图**，训练 **预测模型** 估计未来嵌入；采用 **online 交替训练**。<br>- 给出 **收敛性分析**。 | 在大型图数据集上显著降低 **收敛所需 epochs** 与 **通信次数**。 |
| **[26]** | **Unveiling the Role of Message Passing in Dual-Privacy Preservation on GNNs** | 探索 **GNN 消息传递** 对 **节点/链接隐私泄漏** 的根本原因。 | - 通过理论与实验表明 **结构偏差** 是隐私泄漏的关键。<br>- 提出三模块框架：**敏感信息遮蔽、动态结构去偏、对抗学习**，实现 **双隐私**（节点+边）。 | 在四个基准图上实现 **隐私风险显著下降**，同时保持 **节点分类精度**。 |
| **[33]** | **Network Embedding Using Sparse Approximations of Random Walks** | 用 **稀疏近似** 加速 **基于通勤时间的网络嵌入**。 | - 改进 **diffusion wavelet** 生成稀疏扩散算子；利用 **低维 green function 采样** 进行 SGD 优化。 | 在聚类与多标签分类任务上相较于 DeepWalk/Node2Vec **效率提升 5‑10×**，精度保持。 |

### 综合评述  
1. **几何先验**（等变、双曲空间）正成为提升 **GNN 泛化** 与 **解释性** 的重要手段。  
2. **分布式训练时滞** 与 **隐私泄漏** 被统一视为 **信息传播过程的副作用**，对应的 **预测/去偏/对抗** 方法已初步形成体系。  
3. 未来可能出现 **统一的几何‑隐私‑可扩展 GNN 框架**，兼顾 **层次结构、时序演化** 与 **安全需求**。

---

## 4️⃣ 强化学习、控制与质量‑多样性（RL & Control & Quality‑Diversity）

| 编号 | 论文标题 | 任务场景 | 方法亮点 | 主要发现 |
|------|----------|----------|----------|----------|
| **[6]** | **Model-free Reinforcement Learning with Stochastic Reward Stabilization for Recommender Systems** | 推荐系统中的 **随机反馈**（同一用户对同一物品的奖励具有随机性）。 | - 两套 **Stochastic Reward Stabilization** 框架：使用 **监督模型** 学习平滑奖励后再喂给 RL 算法。<br>- 框架 **模型无关**，兼容多种 RL 方案。 | 在模拟器与工业级推荐系统上均显著提升 **点击率/转化率**，克服了直接使用随机奖励导致的性能崩溃。 |
| **[10]** | **Integrating LLMs and Decision Transformers for Language Grounded Generative Quality‑Diversity** | 将 **质量‑多样性 (QD)** 的策略库与 **语言描述** 结合，用于 **机器人路径生成**。 | - 利用 **LLM** 为每个策略生成 **自然语言行为描述**；训练 **Decision Transformer** 条件于这些描述。<br>- 同时提出 **LLM‑based 质量评价** 方法。 | 在 2D 迷宫导航基准上，能够通过 **文本提示** 生成未见的行为轨迹，显著提升 **可控性** 与 **多样性**。 |
| **[30]** | **Pretty darn good control: when are approximate solutions better than approximate models** | 经典 **渔业管理** 非线性三变量模型，探索 **近似模型 vs. 近似解** 的权衡。 | - 使用 **Deep RL（DDPG 等）** 直接在 **无模型** 环境中学习控制策略；不先拟合系统模型。 | 学到的策略在 **利润** 与 **可持续性** 上均优于传统 **常数捕捞率**，展示 **RL 可替代模型推导** 的潜力。 |
| **[31]** | **Go Beyond Imagination: Maximizing Episodic Reachability with World Models** | 强化学习中的 **稀疏奖励探索**。 | - 设计 **GoBI** 内在奖励：基于 **world model** 生成的未来状态与 **episodic memory** 的独特性。<br>- 同时保留 **lifelong novelty** 动机。 | 在 12 个 Minigrid 难任务及 DeepMind Control Suite 上显著超越 SOTA 探索方法，提升 **样本效率**。 |

### 综合评述  
- **奖励平滑** 与 **语言条件** 成为提升 **RL 在真实系统**（推荐、机器人）可用性的关键技巧。  
- **直接在原始系统上学习**（不建模）已在渔业、其他连续控制任务中展示出 **更优的全局绩效**，预示 **模型自由 RL** 将在更多工程领域得到尝试。  
- **质量‑多样性** 与 **语言 grounding** 的结合打开了 **“指令式”生成行为库** 的新路径，对机器人与游戏 AI 有重要意义。

---

## 5️⃣ 排序公平与学习排序（Fair Ranking）

| 编号 | 论文标题 | 关注点 | 方法要点 | 实验结论 |
|------|----------|--------|----------|----------|
| **[5]** | **Optimizing Group-Fair Plackett‑Luce Ranking Models for Relevance and Ex‑Post Fairness** | 同时优化 **相关性** 与 **后验公平**（实际排序后的曝光公平）。 | - 在 **Plackett‑Luce** 采样框架中加入 **表示约束**，只对满足公平约束的排序计算 **期望相关性**。<br>- 使用 **高效采样器** 生成满足约束的排序样本，实现 **端到端可微** 训练。 | 在 3 个真实数据集上相比基线 LTR 与后处理方法，**公平性** 与 **相关性** 均有提升；对 **隐式偏差**（训练数据中注入）亦表现更稳健。 |

### 综合评述  
- 将 **公平约束** 融入 **sampling‑based stochastic ranking** 而非事后处理，是提升 **公平性–相关性协同** 的新方向。  
- 未来可能出现 **多约束（群体、个体）** 与 **多目标（曝光、点击、转化）** 的统一优化框架。

---

## 6️⃣ 微调、概念保持与持续学习（Fine‑tuning & Concept Forgetting）

| 编号 | 论文标题 | 问题定位 | 方法核心 | 关键实验 |
|------|----------|----------|-----------|----------|
| **[16]** | **Fine-tuning can cripple your foundation model; preserving features may be the solution** | 发现 **微调会导致概念遗忘**（在非目标任务上表现下降）。 | - **LDIFS**：在微调时加入 **ℓ₂ 特征空间距离正则项**，约束新模型在特征层保持与预训练模型相近。 | 在 10 个下游任务上，LDIFS 与常规微调相比，**概念保持
