# 2022-11-11 · cs.LG · Part 1/1

> 论文数：44 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑11‑11 cs.LG 研究动态报告  
（共 44 篇论文，按主题聚类并逐篇概述，兼顾非专业读者的科普解释）

---

## 1️⃣ 当日热点方向概览  

| 方向 | 论文数量 | 关键技术/模型 | 主要应用场景 |
|------|----------|----------------|--------------|
| **无监督 / 半监督表征学习** | 7 | Deep Equilibrium Models (DEQ)、Inverse Kernel Decomposition (IKD)、Variational Auto‑Encoder (VAE、CVAE、GAN)、Semi‑supervised VAE、Physically‑Consistent Neural ODEs、Predictive‑Processing PPO | 高维数据降维、软传感、工业网络流量、物理系统建模 |
| **图神经网络 & 图结构学习** | 9 | Graph‑VAE + ICNN、Total Variation GNN、Spatial‑Temporal GCN with self‑learning, Hyper‑graph Expansion NN, Distributed large‑scale GNN (DistGNN‑MB), 新的节点分类基准 (Placenta) | 神经网络架构搜索、早期轻度认知障碍检测、医学组织图、工业/社交网络、超大图训练 |
| **公平、可解释、可靠 AI** | 5 | FairCOCCO、Individual unfairness mitigation, Linearised Additive Models (LAM)、Rethinking Log Odds、WindowSHAP | 信贷风险、金融监管、临床模型解释、时间序列解释 |
| **强化学习 (RL) 与决策优化** | 6 | Asynchronous Advantage Actor‑Critic with replay, Predictive‑Processing PPO (P4O), Multi‑agent RL for e‑mobility rebalancing, Hierarchical RL emergency‑termination, Bandit‑based online calibration, RL for commercial cooling | 微电网调度、共享电动汽车调度、内容审查、建筑能耗、分层控制 |
| **贝叶斯 / 不确定性 / 可靠预测** | 4 | Bayesian NN (partial stochasticity), Comparison of uncertainty quantification, Hybrid EP‑VI for GP, Differentially‑private learning of thresholds | 金融时间序列、气象预测、隐私保护机器学习 |
| **自动化设计 / 逆向工程** | 4 | Transformer surrogate for UAV design, Deep‑learning inverse design of reconfigurable metasurfaces, P4O‑based RL, Multi‑fidelity Bayesian optimization | 航空器 CAD、光学/微波超材料、材料研发 |
| **多模态 / 多源学习** | 3 | DeepG2P (genomics‑环境‑管理), Deep‑G2P, Multi‑fidelity + async batch BO, Federated emoji prediction | 农业产量预测、工业网络流量、社交媒体表情预测 |
| **其它新颖方法** | 6 | Conv‑Recurrent model for missing EHR, Active‑learning annotation system (ALANNO), Equivariance via learned canonicalization, Spectral evolution in linear‑width nets, Multi‑level‑in‑layer training, Optimal DP thresholds | 医疗风险预测、数据标注平台、对称不变性学习、训练动力学分析、正则化策略 |

> **总体趋势**：  
> 1. **从“黑箱”到“可解释、可控”**——多数工作在模型可解释性（WindowSHAP、LAM、FairCOCCO）和公平性（个体/群体不公平）上投入；  
> 2. **图结构学习升级**——自学习图拓扑（Spatial‑Temporal GCN 自学习、Total Variation GNN）以及大规模并行训练（DistGNN‑MB）得到突破；  
> 3. **物理约束的深度学习**——将热力学、端口‑哈密顿系统等物理先验融入 NODE（PC‑NODE），以及通过 DEQ 分析统计模型；  
> 4. **强化学习向样本效率和安全性靠拢**——P4O 引入预测处理模型、层次化紧急终止、微电网与共享出行的实际部署案例；  
> 5. **隐私、数据效率、端到端设计**——差分隐私阈值学习、联邦表情预测、少样本高维表格学习（GCondNet）等方向并行发展。

---

## 2️⃣ 代表性工作细分（按主题逐篇阐述）

### 2.1 无监督 / 半监督表征学习

| # | 核心贡献 | 方法特点 | 任务/实验 | 价值解读 |
|---|----------|----------|-----------|----------|
| **[1] Deep equilibrium models as estimators for continuous latent variables** | 证明 DEQ 可以实现连续潜变量的 MAP 估计，建立 **激活函数‑统计假设** 的对应关系。 | 将 DEQ 看作隐式网络，直接求解潜变量和转换参数的后验；层结构、dropout 等映射到观测分布假设。 | 通过层级潜变量解释为深层图模型，DEQ 特征映射可微，适用于后续下游任务微调。 | 为 **无监督 DEQ** 提供统计学基础，帮助研究者设计符合特定观测分布的网络。 |
| **[4] Inverse Kernel Decomposition** | 提出一种基于 **特征协方差矩阵特征值分解** 的非线性降维方法，兼具闭式解速度和 GPLVM 的表达力。 | 两种噪声处理方案：块式（blockwise）和测地线（geodesic）利用局部相关性提升数值稳定性。 | 在合成数据及四个真实数据集上对标 GPLVM，速度显著提升。 | 为 **大规模降维** 提供一种无需迭代优化的高效方案。 |
| **[5] Semi-supervised Variational Autoencoder for Regression (SSVAER)** | 将 **VAE** 与 **半监督学习** 结合，实现 **软传感** 中少标记质量变量的预测并提供不确定度。 | 在 VAE 基础上加入额外正则化，使其同时利用标记和未标记数据；输出预测方差。 | 在两套基准软传感问题上比较 20 种方法，在 11/20 场景取得最优。 | 通过 **不确定性量化** 提升工业过程控制的可靠性。 |
| **[10] A Generative Approach for Production‑Aware Industrial Network Traffic Modeling** | 使用 **CVAE**、**VAE**、**GAN** 对 **激光切割机** 产生的网络流量进行 **生产状态‑条件建模**。 | 两步模型：生产过程 → 多状态半马尔可夫；再学习每状态下的包间隔 & 大小分布。 | CVAE 在 KL 散度上表现最佳，能够区分不同生产状态的流量特征。 | 为 **工业 5G** 网络规划提供真实、可生成的流量模型。 |
| **[12] Physically Consistent Neural ODEs for Learning Multi‑Physics Systems** | 将 **不可逆端口‑哈密顿系统 (IPHS)** 与 **Neural ODE** 结合，确保学习的动力学满足热力学第一、二定律。 | 通过 NODE 的连续求导特性直接嵌入 IPHS 的约束；可在训练中加入先验。 | 学习真实建筑热系统和仿真气体‑活塞系统，误差显著低于纯数据驱动模型。 | 为 **安全关键物理系统**（如能源、航空）提供 **物理可信** 的数据驱动模型。 |
| **[24] Towards Improved Learning in Gaussian Processes** | 为 **非共轭似然** 的 GP 设计 **Hybrid EP‑VI** 训练流程：VI 用于近似后验，EP‑like 边际似然用于超参数学习。 | 兼顾 VI 的下界可优化性与 EP 的超参数学习有效性。 | 在二分类基准上展示更好泛化。 | 为 **高斯过程** 在复杂 likelihood 下的 **更好学习** 提供新思路。 |
| **[25] Do Bayesian Neural Networks Need To Be Fully Stochastic?** | 实证表明 **仅对偏置层引入随机性**（部分随机 BNN）即可实现与全随机 BNN 同等或更好性能，且显著降低内存。 | 理论证明少量随机性足够表达任意预测分布；实验遍历 4 种推断方式、8 个数据集。 | 部分随机 BNN 在大多数实验中匹配或超越全随机 BNN。 | 为 **资源受限部署**（边缘设备）提供更轻量的 **贝叶斯** 方案。 |

> **科普要点**：这些工作的共同点是 **在没有完整标签或先验知识的情况下**，仍然能够让机器学习模型学到有意义的内部表示，并且往往还能提供 **预测不确定度** 或 **物理一致性**，这对于工业、医学等高风险领域尤为重要。

---

### 2.2 图神经网络（GNN）与图结构学习

| # | 主题 | 创新点 | 关键实验/数据 |
|---|------|--------|----------------|
| **[3] CR‑LSO** | **NAS** 中的 **潜空间优化** | 将 **Input Convex Neural Networks (ICNN)** 约束加入 **Graph‑VAE** 的潜空间，使 **架构性能映射** 成为 **凸函数**，从而可用梯度安全搜索。 | 在三大 NAS 基准（NAS‑Bench‑101/201, DARTS‑Space）上实现 **竞争性** 计算复杂度与性能。 |
| **[17] Spatial Temporal Graph Convolution with Graph Structure Self‑learning** | **早期轻度认知障碍 (EMCI)** 检测 | 直接使用 **BOLD** 时序作为节点特征，**自学习** 图拓扑并细化边权；兼顾空间‑时间卷积。 | 在 **ADNI** 数据集上超越现有 GNN 方法，提取的生物标记与文献一致。 |
| **[19] Total Variation Graph Neural Networks** | **图节点聚类** | 引入 **图总变差 (GTV)** 损失和 **ℓ₁** 消息传递层，实现 **更锐利的聚类边界**；避免 Spectral Clustering 的平滑化误差。 | 在多个聚类基准（CiteSeer、PubMed）以及图分类任务上显著提升。 |
| **[26] A New Graph Node Classification Benchmark: Placenta** | **新基准** | 首个对 **胎盘组织细胞图**（>2M 节点）进行节点分类的基准，包含 **高维、极度不平衡** 的真实医学图。 | 对 7 种可扩展 GNN（GraphSAGE、GAT 等）进行基准评测，突出大规模、异构图挑战。 |
| **[31] DistGNN‑MB** | **大规模分布式 GNN 训练** | **Historical Embedding Cache** + 计算‑通信重叠，解决 **minibatch 采样** 场景下的通信瓶颈。 | 在 32‑节点 Xeon 集群上，GraphSAGE 对 OGBN‑Papers100M 达到 2 s/epoch，速度比 DistDGL 快 5‑10 倍。 |
| **[38] Stable and Transferable Hyper‑Graph Neural Networks** | **超图处理** | **HENN** 通过 **图展开** 将超图信号映射到普通图上，提出 **谱相似性** 框架推导 **稳定性** 与 **可迁移性** 误差界。 | 在多个超图任务（社交、协同过滤）上展示对图结构变化的鲁棒性。 |
| **[39] Multilevel‑in‑Layer Training for Deep Neural Network Regression** | **正则化新范式** | 受 **Algebraic Multigrid** 启发，构造 **宽度层次**（宽‑层 → 更宽‑层）并在 **V‑cycle** 中交替训练，提升回归任务的泛化。 | 在 PDE 回归基准上显著降低误差，证明该多层正则化的有效性。 |
| **[41] Controlling Commercial Cooling Systems Using Reinforcement Learning**（虽是 RL，但与物理系统建模相近） | **真实建筑能耗控制** | 将 **DeepMind** 的 RL 框架适配商业制冷系统，解决离线数据、约束满足等实际难题。 | 在两座真实设施中实现 **9% / 13%** 能耗下降。 |
| **[43] SPADE4** | **疫情预测** | 使用 **随机特征 + 稀疏回归** 结合 **Takens 延迟嵌入**，在仅有单变量观测时捕捉系统动力学。 | 在模拟及真实流感/新冠数据上优于传统 SIR‑类模型。 |

> **科普要点**：图神经网络已经从 **“给定邻接矩阵”** 迈向 **“自动学习图结构”**，并且可以 **在数十亿节点规模** 上高效训练。这意味着我们可以用机器学习直接挖掘复杂网络（如脑功能网络、工业通信网络）中的潜在规律，而不必事先假设其拓扑。

---

### 2.3 公平、可解释与可靠 AI

| # | 贡献 | 方法核心 | 应用示例 |
|---|------|----------|----------|
| **[11] Identifying, measuring, and mitigating individual unfairness** | 两步训练：**学习公平相似度度量 → 在去除敏感特征后训练“公平分类器”**，并提供 **个体公平度量** 来评估。 | 适配任何已有公平算法；实验在信用评分任务上验证。 |
| **[15] Practical Approaches for Fair Learning with Multitype and Multivariate Sensitive Attributes** | 引入 **FairCOCCO**——基于 **核空间协方差算子** 的公平度量；提供 **FairCOCCO Score** 与正则化项，可直接嵌入任意学习目标。 | 在真实金融、招聘等数据集上实现 **预测性能‑公平性** 两手抓。 |
| **[30] Rethinking Log Odds: Linear Probability Modelling and Expert Advice in Interpretable Machine Learning** | **Linearised Additive Models (LAM)** 替代 GAM 的 sigmoid 链接，使得 **概率空间的全局/局部贡献** 直接可解释；**SubscaleHedge** 用专家建议组合子尺度模型。 | 金融风险建模实验显示 **AUC/校准** 与原模型相当，但解释性大幅提升。 |
| **[37] WindowSHAP** | 将 **Shapley 值** 计算划分为时间窗口，提出 **Stationary / Sliding / Dynamic WindowSHAP** 三种算法，显著降低计算成本并提升解释质量。 | 在创伤性脑损伤 (TBI) 与危重病 ICU 数据上，解释性提升且 CPU 时间下降 80%。 |
| **[7] Continuous Soft Pseudo‑Labeling in ASR** | 探索将 **软标签**（分布）用于 **连续伪标签** 的自动生成；发现**序列一致性**是防止模型退化的关键。 | 通过正则化手段部分抑制退化，提供未来软标签改进的实验框架。 |

> **科普要点**：在金融、医疗、招聘等高风险领域，仅追求 **预测准确率** 已不足以保证系统可信。上述工作提供 **公平度量、可解释模型、对不确定性的量化**，帮助监管机构与用户审查模型决策过程。

---

### 2.4 强化学习与决策优化

| # | 场景 | 方法亮点 | 实验/结果 |
|---|------|----------|------------|
| **[2] Deep Reinforcement Learning Microgrid Optimization Strategy** | 微电网（风电、热控负荷、储能、价格响应） | 使用 **异步 Advantage Actor‑Critic + 经验回放**，将 **离线+在线** 两阶段训练结合，提高学习效率；考虑 **TCL、ESS 响应优先级**。 | 在仿真环境中实现对 **柔性负荷** 的可靠供电并显著降低电力成本。 |
| **[13] Fleet Rebalancing for Expanding Shared e‑Mobility Systems** | 共享电动汽车（EV）再平衡 | 基
