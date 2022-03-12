# 2022-03-08 · cs.LG · Part 1/1

> 论文数：44 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑03‑08 cs.LG 每日研究动态报告**  
（共 44 篇论文，已按照研究主题进行归类、概括核心贡献、方法要点、实验场景，并配以面向非专业读者的科普解释）

---

## Ⅰ 热点方向概览

| 主题 | 代表性问题 | 主要技术路线 | 关键数据集 / 应用 |
|------|------------|--------------|-------------------|
| **资源受限深度学习** | 如何在只有几 KB 内存、数十 kB Flash 的微控制器上运行多个神经网络？ | 乘积量化 (Product Quantization, PQ) + 在线模型切换、模型压缩 | 物联网传感器任务（活动、语音、环境识别） |
| **连续学习 & 跨域泛化** | 当新类别或新数据分布出现时，模型如何避免灾难性遗忘？ | 经验回放 (Experience Replay)、对称更新、类相似度度量、指数移动平均 | Split‑MNIST、DomainNet、OfficeHome 等 |
| **数据中心化、隐私与鲁棒性** | 在数据噪声、恶意扰动或隐私泄露风险下，如何提升模型安全性？ | 噪声/对抗噪声增强；基于似然比的成员推断攻击；鲁棒性评估 | 医疗笔记、图像分类、对抗攻击基准 |
| **图神经网络 (GNN) 与时序建模** | 大规模交通/无线网络、稀疏/噪声时序数据该如何高效预测？ | 异构 GNN、局部邻域聚合、稀疏化+滤波、时序注意力 | 城市交通网络、无线资源分配、销售预测 |
| **强化学习新算法 & 探索机制** | 怎样在高维连续动作空间或上下文老虎机中保持有效探索？ | Measure‑Valued Derivative、R\'enyi 状态熵、RBMLE、策略贝叶斯实验设计 | 机器人控制、上下文老虎机、实验设计基准 |
| **多智能体学习与协作** | 多车/多灯系统或卡牌游戏中的协同策略如何快速适配新伙伴？ | 广义宽度学习 (Broad Learning System)、对手学习感知 (LOLA/ COLA)、自适应信念更新 | 交通灯控制、Hanabi 卡牌、无人机集群 |
| **自动化模型设计与搜索** | 网络结构与稀疏子网络的搜索成本如何进一步降低？ | Bayesian Optimisation、进化式 NAS、Lottery Ticket / Dual Ticket | ImageNet、CIFAR、无线定位数据 |
| **生成模型与数据增强** | 当真实微观结构数据稀缺时，如何利用生成模型补齐训练集？ | Style‑GAN、cGAN、混合生成+有限元仿真 | 生物软组织微结构、数字孪生、机械元模型 |
| **特征选择、统计方法与可解释性** | 高维特征中如何快速找出最具判别力的子集？ | Beam Search、模型无关稀疏选择 (SAFS)、张量列车 (Tensor Train) | 合成/真实表格数据、回归/分类基准 |
| **因果发现 & 贝叶斯实验设计** | 复杂系统的因果结构与实验最优设计如何在无显式似然的情形下求解？ | Score Matching、Jacobian 近似、RL‑DAD (Markov 决策过程) | 合成因果图、物理仿真、医疗实验 |

> **科普小结**：这些方向共同体现了机器学习在“**边缘计算**”（极端资源受限设备），“**持续学习**”（模型随时间演化而不忘旧知）以及“**安全可信**”（对抗噪声、隐私防护）三大趋势。技术上，**压缩/量化**、**对抗/噪声增强**、**图结构化建模**以及**自适应策略更新**等工具被频繁组合使用。

---

## Ⅱ 代表性工作详细拆解

下面按上述主题顺序，对每篇论文的 **核心贡献、关键方法、实验设置** 进行逐条说明。所有专有名词均保留原文。

### 1️⃣ 资源受限深度学习  
| 编号 | 论文 | 贡献要点 |
|------|------|----------|
| **[1]** | **YONO: Modeling Multiple Heterogeneous Neural Networks on Microcontrollers** | - 首次提出 **PQ（Product Quantization）** 用于 **多模型**（异构网络）权重压缩；<br>- 静态学习 codebook、在线运行时 **模型切换**，无需外部存储；<br>- 在 MCU 上实现 **12.37×** 压缩、**16–159 ms** 推理、模型加载/切换能耗降低约 **94%**；<br>- 通过在未见数据集上压缩仍保持性能，展示了 **泛化能力**。|
| **[14]** | **AdaPT: Fast Emulation of Approximate DNN Accelerators in PyTorch** | - 为近似乘法硬件提供 **PyTorch 插件**，支持 **近似推理** 与 **近似感知再训练**；<br>- 在 CNN、LSTM、GAN 上测试多种近似乘法位宽， **误差恢复** 显著，推理加速最高 **53.9×**。|

### 2️⃣ 连续学习 & 跨域泛化  
| 编号 | 论文 | 关键创新 |
|------|------|----------|
| **[2]** | **New Insights on Reducing Abrupt Representation Change in Online Continual Learning** | - 通过实验发现 **经验回放 (ER)** 会导致新类表征与旧类重叠，触发剧烈参数更新；<br>- 提出 **非对称更新规则**（让新类适应旧类），在 **任务边界** 大幅降低遗忘；<br>- 在标准 CL 基准上显著提升。 |
| **[9]** | **On Generalizing Beyond Domains in Cross‑Domain Continual Learning** | - 引入 **Mahalanobis 类相似度** 作为分类器可学习参数，促进 **语义一致特征**；<br>- 使用 **指数移动平均 (EMA)** 做知识蒸馏；<br>- 在 **DomainNet、OfficeHome** 等跨域 CL 数据集上比现有方法提升 **≈10%** 准确率。 |
| **[22]** | **Dual Lottery Ticket Hypothesis** | - 传统 LTH 关注 **赢票 (winning ticket)**，本工作提出 **对立的 Dual LTH**：随机子网络经 **随机稀疏网络转化 (RST)** 可被“转化”成可训练的**赢票**；<br>- 引入 **正则化项** 强化信息从被屏蔽权重中 extrude；<br>- 在多数据集上验证 RST 能在 **相同或更佳** 表现下显著降低参数量。 |

### 3️⃣ 数据中心化、隐私与鲁棒性  
| 编号 | 论文 | 主要方法 & 实验 |
|------|------|----------------|
| **[3]** | **Towards Efficient Data‑Centric Robust Machine Learning with Noise‑based Augmentation** | - 组合 **Gaussian**, **Salt‑and‑Pepper**, **PGD** 三种噪声进行 **数据增强**；<br>- 轻量化实现，计算成本低；<br>- 在黑盒攻击基准上提升 **鲁棒性**，并给出实验洞察。 |
| **[6]** | **Quantifying Privacy Risks of Masked Language Models Using Membership Inference Attacks** | - 采用 **似然比假设检验**，加入 **参考 MLM**，构造更强的 **membership inference attack**；<br>- 在医疗笔记上 AUC 从 **0.66→0.90**，在 **1% 假阳性** 下攻击力度提升 **51×**。 |
| **[12]** | **Data augmentation with mixtures of max‑entropy transformations for filling‑level classification** | - 引入 **最大熵变换族** 生成形状/颜色/光谱多样化的图像，用于容器填装量分类的 **分布迁移** 场景；<br>- 与迁移学习组合可进一步提升性能。 |

### 4️⃣ 图神经网络 & 时序建模  
| 编号 | 论文 | 贡献概述 |
|------|------|----------|
| **[4]** | **Designing Heterogeneous GNNs with Desired Permutation Properties for Wireless Resource Allocation** | - 系统化 **构造异构图 + 设计 HetGNN** 的方法，确保学习的 **置换不变性**；<br>- 给出 **三个充分条件**，在 **功率分配、混合预编码** 两个无线任务上验证。 |
| **[8]** | **Few‑Sample Traffic Prediction with Graph Networks using Locale as Relational Inductive Biases** | - 提出 **LocaleGN**：仅利用 **局部邻域** 信息，通过 **节点级 RNN** 与 **图聚合** 实现 **少样本** 交通预测；<br>- 在 6 组城市交通数据上 **超过所有 SOTA**，且能够 **跨城市迁移**。 |
| **[11]** | **Sparsification and Filtering for Spatial‑temporal GNN in Multivariate Time‑series** | - 在输入 GNN 前加入 **矩阵滤波** 产生 **逆相关图**，显式提升 **信噪比**；<br>- 在合成销售时间序列上表现优于 **全连通**、**未过滤** 基准。 |
| **[26]** | **CaSS: A Channel‑aware Self‑supervised Representation Learning Framework for Multivariate Time Series Classification** | - 设计 **Channel‑aware Transformer (CaT)** 捕获通道间依赖；<br>- 两个自监督任务 **Next Trend Prediction (NTP)** 与 **Contextual Similarity (CS)**；<br>- 在 LSST 等数据集上提升 **7.7%**，设为 **MTS 表征新基准**。 |
| **[31]** | **Cluster Head Detection for Hierarchical UAV Swarm With Graph Self‑supervised Learning** | - 使用 **GASSL**（图注意自监督）检测 UAV 群体的 **集群头**，并通过 **GRU‑度量学习** 进行多簇聚类；<br>- 在仿真中 **98%** 检测率，聚类纯度提升 **≥10%**。 |

### 5️⃣ 强化学习新算法 & 探索机制  
| 编号 | 论文 | 方法亮点 |
|------|------|----------|
| **[5]** | **An Analysis of Measure‑Valued Derivatives for Policy Gradients** | - 研究 **Measure‑Valued Derivative (MVD)**：无偏、低方差，可兼容 **非可微** 函数近似；<br>- 在 **Actor‑Critic** 设置下与 **Likelihood‑Ratio**、**Reparameterization** 相当。 |
| **[25]** | **R\'enyi State Entropy for Exploration Acceleration in Reinforcement Learning** | - 基于 **R\'enyi 熵** 设计 **内在奖励**；<br>- 引入 **k‑近邻** 估计及 **k‑搜索** 保证估计精度；<br>- 在多任务 RL 上实现 **更稳健且持久** 的探索。 |
| **[18]** | **Reward‑Biased Maximum Likelihood Estimation for Neural Contextual Bandits** | - 将经典 **RBMLE** 与 **神经网络** 结合，直接在参数空间加入偏置以实现探索；<br>- 两种实现：梯度上升的 **RBMLE** 与近似的 **索引策略**；<br>- 在真实非线性奖励数据集上 **~√T** 级别 regret 与 SOTA 相媲美。 |
| **[23]** | **Policy‑Based Bayesian Experimental Design for Non‑Differentiable Implicit Models** | - 将 **BOED** 表述为 **MDP**，奖励采用 **似然‑自由信息下界**；<br>- 通过 **深度强化学习** 预训练 **设计策略**，在线部署时即插即用；<br>- 在三个基准隐式模型上表现竞争。 |
| **[24]** | **Leveraging Initial Hints for Free in Stochastic Linear Bandits** | - 设定 **初始提示**（可能不准），提出 **自适应 regret** 上界：当提示精准时 **~√T**，最坏情况仍 **~d√T**；<br>- 给出 **Pareto 前沿** 与对应下界。 |
| **[30]** | **Multi‑Agent Broad Reinforcement Learning for Intelligent Traffic Light Control** | - 用 **Broad Learning System (BLS)** 替代深层网络，显著减少训练时间；<br>- 引入 **动态自循环交互机制** 控制 “**何时、哪些、传何**” 三要素；<br>- 在三个交通灯数据集上超越 6 种 MADRL 方法。 |
| **[15]** | **COLA: Consistent Learning with Opponent‑Learning Awareness** | - 分析 **LOLA** 不一致性根源，证明 **HOLA** 若收敛可解决；<br>- 纠正 **CGD** 并非 HOLA 的展开；<br>- 提出 **COLA**：只需二阶导数即可学习 **一致的更新函数**，在更宽学习率范围内收敛并实现 **亲社会解**。 |
| **[44]** | **On‑the‑fly Strategy Adaptation for ad‑hoc Agent Coordination** | - 将 **Gibbs Sampling** 用于 **后验信念** 更新，从而在未知伙伴策略下快速挑选已有策略库中的最优策略；<br>- 在 **Hanabi** 卡牌游戏中实现强 **跨玩** 能力，证明 **即插即用** 的自适应协作潜力。 |

### 6️⃣ 多智能体学习 & 协作（继续）  
| 编号 | 论文 | 关键点 |
|------|------|--------|
| **[31]**（已列） | **Cluster Head Detection...** | - 用 **自监督图注意** 解决 UAV 集群层级检测。 |
| **[30]**（已列） | **Multi‑Agent Broad Reinforcement Learning...** | - 用 BLS 替代深度网络，提升可解释性与训练效率。 |
| **[44]**（已列） | **On‑the‑fly Strategy Adaptation...** | - 通过 **Gibbs 采样** 实时估计伙伴策略，实现 **ad‑hoc 协调**。 |

### 7️⃣ 自动化模型设计与搜索  
| 编号 | 论文 | 创新要素 |
|------|------|----------|
| **[13]** | **Bayesian Optimisation‑Assisted Neural Network
