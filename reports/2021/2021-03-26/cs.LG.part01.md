# 2021-03-26 · cs.LG · Part 1/1

> 论文数：34 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑03‑26 cs.LG 研究动态报告  

**信息来源**：当天 arXiv cs.LG 类别共 34 篇论文（标题 + 摘要）。  
**撰稿原则**  
- 仅依据摘要内容，禁止捏造或推测。  
- 专有名词、模型、数据集、方法名称全部保留原英文。  
- 面向非专业读者，提供科普式解释；同时兼顾学术深度。  
- 结构化呈现：热点方向 → 代表性工作 → 细分方法 → 研究趋势。

---

## 1. 热点方向概览

| 序号 | 方向 | 涉及论文（标题） |
|------|------|-------------------|
|①|**图神经网络 (GNN) 与结构化学习**|[1] Beyond Low‑Pass Filters…；[6] Rethinking Graph Neural Architecture Search…；[13] Self‑Supervised Learning in Multi‑Task Graphs…|
|②|**因果发现与结构学习**|[2] FRITL: A Hybrid Method for Causal Discovery…|
|③|**时间序列预测 / 分类**|[3] Evaluation of deep learning models for multi‑step ahead time series prediction；[15] Gated Transformer Networks for Multivariate Time Series Classification；[34] Multi‑source Transfer Learning for Financial Time Series Forecasting|
|④|**联邦学习、隐私保护与激励机制**|[4] Hierarchical Federated Learning with Quantization…；[10] Prior‑Independent Auctions for the Demand Side of Federated Learning；[7] Vulnerability Due to Training Order in Split Learning|
|⑤|**强化学习与模型‑基 RL**|[5] Character Controllers Using Motion VAEs；[12] Bellman: A Toolbox for Model‑Based Reinforcement Learning…；[14] SegVisRL: Visuomotor Development for a Lunar Rover…；[28] Increasing the Efficiency of Policy Learning for Autonomous Vehicles…|
|⑥|**模型压缩、资源受限训练**|[16] RCT: Resource Constrained Training for Edge AI；[33] Explore the Knowledge contained in Network Weights to Obtain Sparse Neural Networks|
|⑦|**对抗鲁棒性与防御**|[9] Combating Adversaries with Anti‑Adversaries|
|⑧|**可解释性、可视化与分析工具**|[11] Geometric Affinity Propagation for Clustering with Network Knowledge；[23] On UMAP's true loss function；[31] Categorical Representation Learning: Morphism is All You Need；[19] FeatureEnVi: Visual Analytics for Feature Engineering…|
|⑨|**物理模型与深度学习的融合**|[8] Online structural health monitoring by model order reduction and deep learning algorithms；[18] Model‑based Reconstruction with Learning…；[21] Elvet – a neural network‑based differential equation and variational problem solver|
|⑩|**随机化/集成学习在特定应用**|[25] Randomization‑based Machine Learning in Renewable Energy Prediction Problems；[27] Exploiting Adam‑like Optimization Algorithms to Improve the Performance of Convolutional Neural Networks|
|⑪|**理论分析与新算法**|[29] Almost Surely Stable Deep Dynamics；[30] Modeling the Nonsmoothness of Modern Neural Networks；[32] Backpropagation Through Time For Networks With Long‑Term Dependencies|
|⑫|**资源调度与无线网络**|[20] Deep Unsupervised Learning for Generalized Assignment Problems…|

下面分别对每个方向展开，首先概括共性，然后逐篇阐述各论文的核心贡献、技术要点、实验场景及创新点。

---

## 2. 结构化学习与图神经网络

### 2.1 方向共性

- **核心任务**：节点分类、图表示学习、跨任务协同学习。  
- **挑战**：传统 GNN 假设**局部同质性 (homophily)**，但实际图常出现**异质 (heterophilic)** 结构。  
- **技术趋势**：① 通过**谱域**自适应过滤或attention机制突破同质性限制；② 自动化搜索 **GNN 架构**（NAS）以发现更合适的消息传递深度；③ 引入**自监督**的图任务以降低标注成本。

### 2.2 代表性论文

| 编号 | 论文 | 关键创新 | 实验/数据 |
|------|------|----------|-----------|
| **[1]** | *Beyond Low‑Pass Filters: Adaptive Feature Propagation on Graphs* | - 引入 **多谱滤波器 (multiple learnable spectral filters)** 与 **节点注意力**，在谱域为每个图学习自适应的聚合方式。<br>- 能够在 **同质** 与 **异质** 图上统一工作。 | 8 个 benchmark 数据集的 **节点分类**；在异质图上取得 **所有 SOTA**，在同质图上表现相当。 |
| **[6]** | *Rethinking Graph Neural Architecture Search from Message‑passing* | - 提出 **Graph Neural Architecture Paradigm (GAP)**：树形计算流程 + 两类细粒度原子操作 **Feature Filtering**（自适应特征选择） 与 **Neighbor Aggregation**（结构统计）。<br>- 通过 NAS 自动搜索 **最优消息传递深度** 与 **混合机制**。 | 在 5 大规模数据集的 **三类图任务**（如节点分类、图分类、链接预测）上显著超越手工设计和已有搜索方法。 |
| **[13]** | *Self‑Supervised Learning in Multi‑Task Graphs through Iterative Consensus Shift* | - 将 **多任务图** 中每个节点视为 **任务**，边表示任务间的转换学习。<br>- 提出 **Consensus Shift**：利用图中多条路径的一致性生成 **伪标签**，实现 **完全自监督**。 | 在两个复杂数据集上进行多任务学习实验，显示 **逐轮迭代** 能显著提升性能，优于最新的有监督基线。 |

### 2.3 小结与趋势

- **谱域自适应** 与 **注意力机制** 正在取代单一低通滤波的传统 GNN 设计，能够直接针对 **异质图** 进行特征传播。  
- **NAS + 消息传递细粒度算子** 为 GNN 自动化设计提供了新的搜索空间，未来可能进一步融合 **结构搜索** 与 **谱滤波**。  
- **自监督图学习** 通过图内部的一致性生成标签，降低对标注数据的依赖，预计会在大规模工业图（如知识图谱）中获得更广泛应用。

---

## 3. 因果发现与结构学习

### 3.1 方向共性

- **任务**：在存在**潜在混杂变量 (latent confounders)** 的情况下恢复 **线性非高斯因果模型**。  
- **主要难点**：传统约束式方法（如 FCI）会把大多数边标记为“可能有混杂”，导致可辨识的直接因果关系太少；而噪声独立方法（如 ICA）在高维情况下计算开销大。

### 3.2 代表性论文

| 编号 | 论文 | 关键创新 | 实验/数据 |
|------|------|----------|-----------|
| **[2]** | *FRITL: A Hybrid Method for Causal Discovery in the Presence of Latent Confounders* | - **三阶段混合框架**：① 使用 **FCI** 获得整体结构（可容纳混杂）；② 在 **FCI** 给出的相邻对中，利用 **Triad 条件** 找到 **无混杂的直接因果边**；③ 再对 **残余子图** 施行 **ICA** 进行细粒度因果恢复。<br>- 在不使用 **overcomplete ICA** 的情况下实现 **唯一可辨识**。 | 在大量 **模拟数据** 与 **真实数据**（未指明）上验证，展示了 **正确性** 与 **有效性**。 |

### 3.3 小结与趋势

- **混合式因果发现** 正在成为解决潜在混杂的主流思路：先用保守的约束法确定可能结构，再在局部子图中使用更强的独立性假设。  
- 未来可能进一步 **自动化** 选择 **Triad 条件** 参数，或结合 **深度学习** 的因果表征（如因果GAN）以提升大规模数据的可扩展性。

---

## 4. 时间序列建模（预测 & 分类）

### 4.1 方向共性

- **预测目标**：**多步前瞻 (multi‑step ahead)** 预测或 **多变量分类**。  
- **模型竞争**：传统 **RNN/LSTM** 系列、**Encoder‑Decoder**、**Bidirectional LSTM**、 **CNN**，以及 **Transformer** 的轻量变体 **Gated Transformer Networks (GTN)**。  
- **评估重点**：预测 **准确度**、**训练效率**、对 **长序列** 的捕捉能力。

### 4.2 代表性论文

| 编号 | 论文 | 核心贡献 | 关键实验 |
|------|------|----------|----------|
| **[3]** | *Evaluation of deep learning models for multi‑step ahead time series prediction* | - 对 **5 类 LSTM 变体**（单向、双向、Encoder‑Decoder）以及 **CNN** 进行统一评估。<br>- 与 **SGD**、**Adam** 训练的 **简易前馈网络** 作对比。 | 在多个 **单变量基准数据集** 上的多步预测实验中，**双向 LSTM** 与 **Encoder‑Decoder LSTM** 达到最高精度。 |
| **[15]** | *Gated Transformer Networks for Multivariate Time Series Classification* | - 在 **Transformer** 基础上加入 **gate**，并行 **两条塔**：一条捕获 **通道间 (channel‑wise)** 关联，另一条捕获 **时间步 (step‑wise)** 关联。<br>- 通过 **gate** 动态融合两塔输出。 | 在 **13** 多变量时间序列分类数据集上进行 **全方位消融实验**，实现 **与 SOTA** 相当的性能；可解释的 **attention map** 也被展示。 |
| **[34]** | *Multi‑source Transfer Learning with Ensemble for Financial Time Series Forecasting* | - 提出 **Weighted Average Ensemble for Transfer Learning (WAETL)** 与 **Tree‑structured Parzen Estimator Ensemble Selection (TPEES)** 两种 **多源迁移学习** 框架。<br>- 通过 **加权平均** 与 **贝叶斯优化** 选取最优子模型。 | 在 **多个股票市场** 的金融时间序列上实验，**TPEES** 在多数任务中优于基线，显示 **多源迁移** 对短序列的有效性。 |

### 4.3 小结与趋势

- **双向 / 编码‑解码 LSTM** 仍在 **单变量多步预测** 中保持优势，说明 **时序记忆** 与 **上下文对称** 仍是关键。  
- **Transformer + gating** 结构在 **多变量分类** 中展示了对 **通道-时间双向依赖** 的高效建模，预示未来 **混合架构**（Transformer 与 RNN 的组合）将成为趋势。  
- **多源迁移** 对 **金融等短序列** 场景表现突出，尤其在 **集成学习** 与 **贝叶斯超参数搜索** 的结合上提供了新思路。

---

## 5. 联邦学习、隐私保护与激励机制

### 5.1 方向共性

- **核心需求**：在 **分布式** 环境下 **保护数据隐私**，并在 **通信、计算** 受限的条件下维持模型性能。  
- **技术点**：层次化聚合、模型 **量化**、**激励拍卖**、**训练顺序** 对模型偏差的影响、以及 **SplitFedv3** 等改进。

### 5.2 代表性论文

| 编号 | 论文 | 创新点 | 实验/验证 |
|------|------|--------|-----------|
| **[4]** | *Hierarchical Federated Learning with Quantization: Convergence Analysis and System Design* | - 对 **层次化 FL**（client → edge → cloud）进行 **严格收敛分析**，并首次将 **模型量化** 纳入理论框架。<br>- 推导出 **两级聚合间隔** 的最优调度规则：client‑edge 间隔 **缓慢衰减**，edge‑cloud 间隔随 **传播时延比例** 变化。 | 通过仿真验证理论指导设计的 **聚合策略** 能显著提升通信效率并保持收敛速度。 |
| **[7]** | *Vulnerability Due to Training Order in Split Learning* | - 揭示 **Split Learning** 的 **训练顺序依赖**：后训练的客户端对模型影响更大，导致 **早期客户端** 的性能下降。<br>- 实验显示该现象随 **客户端数量** 增加而加剧。<br>- 证明 **SplitFedv3** 能缓解此偏差并保持隐私优势。 | 在 **医疗数据** 场景模拟中定量评估偏差程度及 **SplitFedv3** 的改进效果。 |
| **[10]** | *Prior‑Independent Auctions for the Demand Side of Federated Learning* | - 设计 **FIPIA**，一种 **先验独立拍卖** 机制，用于在 **半可信模型** 中向自利客户端收取 **货币激励**。<br>- 机制不依赖服务器对客户端兴趣的先验，兼容 **异构模型需求**。 | 在 **MNIST、FashionMNIST、CIFAR‑10** 上实验，验证了 **模型质量** 与 **激励属性** 的有效性。 |

### 5.3 小结与趋势

- **层次化 + 量化** 的理论分析让 **联邦学习** 从经验调参走向 **可预测的系统设计**。  
- **训练顺序敏感** 的发现提醒研究者在 **Split Learning** 与 **SplitFed** 类方案中加入 **轮次平衡** 或 **随机化调度**。  
- **经济学视角**（拍卖机制）开始进入 **FL 激励设计**，为实际商业化部署提供了 **机制设计** 的理论支撑。

---

## 6. 强化学习与模型‑基 RL

### 6.1 方向共性

- **两大子方向**  
  1. **动作生成 / 角色控制**：基于 **Variational Auto‑Encoder (VAE)**、**深度强化学习 (DRL)** 的运动生成。  
  2. **模型‑基 RL 工具箱**：提供 **环境模型** 与 **样本高效** 的 RL 算法实现。

- **关键挑战**：**样本效率**、**高维感知**（视觉）、以及 **安全/鲁棒** 在真实机器人或嵌入式平台的实现。

### 6.2 代表性论文

| 编号 | 论文 | 贡献要点 | 实验/场景 |
|------|------|----------|----------|
| **[5]** | *Character Controllers Using Motion VAEs* | - 使用 **自回归条件变分自编码器 (Motion VAE)** 学习 **动作潜空间**（latent action space）。<br>- 将该潜空间交给 **深度强化学习** 训练 **目标导向的控制器**。 | 在多个 **人体运动任务**（如行走、跳跃）上展示效果，并分析 **系统设计选择** 与 **局限性**。 |
| **[12]** | *Bellman: A Toolbox for Model‑Based Reinforcement Learning in TensorFlow* | - 首个 **系统化的模型‑基 RL 工具箱**（TensorFlow 实现），提供 **环境模型** 与 **模型‑基代理** 的模块化组合。<br>- 支持 **不确定性感知模型** 与 **工业基准** 的对比实验。 | 提供 **实验套件**，对比 **模型‑自由 vs. 模型‑基** 在累计奖励、样本效率等指标上的差异。 |
| **[14]** | *SegVisRL: Visuomotor Development for a Lunar Rover for Hazard Avoidance using Camera Images* | - 通过 **纯视觉 (camera) 输入** 使用 **深度强化学习** 实现 **月球车** 的障碍规避。<br>- 对
