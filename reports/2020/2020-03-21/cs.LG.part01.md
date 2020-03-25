# 2020-03-21 · cs.LG · Part 1/1

> 论文数：16 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑03‑21  cs.LG  研究动态报告**  
（共 16 篇论文，覆盖强化学习、持续学习、联邦学习、图神经网络、模型压缩、鲁棒性、自动化机器学习等前沿方向）

---

## 一、热点方向概览

| 热点方向 | 涉及论文 | 主要研究目标 |
|---|---|---|
| **强化学习的稳健性与样本效率** | [1] Deep Reinforcement Learning with Robust and Smooth Policy、[11] Accelerating Deep Reinforcement Learning With the Aid of Partial Model | 通过正则化或利用部分已知模型，加速收敛并提升对噪声/预测误差的鲁棒性。 |
| **持续学习（Continual / Incremental Learning）** | [2] Adversarial Continual Learning | 在任务序列中保持旧任务的性能，同时学习新任务的表征。 |
| **联邦学习的通信压缩** | [5] Dynamic Sampling and Selective Masking for Communication‑Efficient Federated Learning | 动态挑选参与客户端与参数子集，降低上行/下行流量。 |
| **图神经网络（GNN）结构搜索与大规模图学习** | [7] An Uncoupled Training Architecture for Large Graph Learning、[10] Probabilistic Dual Network Architecture Search on Graphs | 用无耦合的 grid‑映射或可微分 NAS，突破 GCN 的递归邻接开销，实现大规模或更高效的 GNN 设计。 |
| **模型压缩与硬件加速** | [6] DP‑Net: Dynamic Programming Guided Deep Neural Network Compression | 动态规划求解权重量化最优解，并配合 FPGA 加速推理。 |
| **鲁棒异常检测（OOD / 对抗样本）** | [12] Robust Out‑of‑distribution Detection for Neural Networks、[16] Detecting Adversarial Examples in Learning‑Enabled CPS using Variational Autoencoder for Regression | 让模型在面对细微对抗扰动或分布外输入时仍能可靠检测异常。 |
| **自动化机器学习（AutoML）与数据增强** | [15] ARDA: Automatic Relational Data Augmentation for Machine Learning、[14] BoostTree and BoostForest for Ensemble Learning | 自动寻找关联特征、随机化提升树结构，实现 “少人工” 的提升模型。 |
| **理论与分析工具** | [9] On Information Plane Analyses of Neural Network Classifiers – A Review、[3] Black‑box Methods for Restoring Monotonicity、[4] Learning in Networked Control Systems | 从信息论、单调性恢复、上置信界等角度提供学习系统的可解释性与性能保证。 |
| **众包标签学习** | [8] NeuCrowd: Neural Sampling Network for Representation Learning with Crowdsourced Labels | 在标签稀缺且噪声大的情境下，利用神经采样网络生成高质量训练三元组。 |

---

## 二、代表性工作细致解读

### 1. 强化学习的稳健性与样本效率

#### (1) **SR²L – Smooth Regularized Reinforcement Learning**（论文 [1]）  
- **核心思路**：在连续状态空间中，环境的状态转移往往平滑。作者在策略网络的训练目标上加入 **smoothness‑inducing regularization**，强制策略对相邻状态的输出变化保持平滑。  
- **技术亮点**：  
  - 将平滑正则项嵌入 **TRPO**（on‑policy）和 **DDPG**（off‑policy）两类主流 RL 算法，实现统一框架 **SR²L**。  
  - 正则化降低了搜索空间的复杂度，从而提升 **sample efficiency**（更少交互次数即可收敛）。  
  - 额外的鲁棒性来源于对状态测量误差的容忍，可自然扩展到 **distributionally robust** 设置。  
- **实验**：在多个连续控制基准（MuJoCo、Roboschool）上对比，SR²L 在收敛速度与最终回报上均超过原始 TRPO/DDPG。  

#### (2) **Partial‑Model‑Assisted DDPG for Predictive Video Streaming**（论文 [11]）  
- **任务场景**：基站在移动网络中为视频流提供功率分配，目标是 **最小化累计能耗** 且 **避免播放卡顿**。  
- **创新点**：  
  - 将 **部分已知的系统模型**（如慢变的平均信道增益）融入 **DDPG**，通过 **安全层 (safety layer)**、**后决策状态 (post‑decision state)** 与 **虚拟经验 (virtual experiences)** 三个机制，引导探索过程安全、快速。  
  - 状态‑动作空间的设计仅依赖慢变信道统计量，大幅降低 **信令开销** 与学习难度。  
- **结果**：在仿真平台上对比 “先预测‑后优化” 方法，提出的端到端策略在相同预测误差下获得更低能耗，且收敛速度提升数倍，证明了 **利用部分模型可以显著加速深度 RL**。  

### 2. 持续学习（Continual Learning）

**Adversarial Continual Learning**（论文 [2]）  
- **问题**：在连续任务学习中，往往出现 **灾难性遗忘**（catastrophic forgetting）。  
- **假设**：不同任务共享的 **task‑invariant** 特征更易保持，而 **task‑specific** 特征需要独立的记忆。  
- **方法框架**：  
  - **结构增长**：为每个新任务动态增加子网络，用来捕获任务专有特征，防止被旧任务的梯度冲刷。  
  - **经验回放 (experience replay)**：保留共享特征的 **memory buffer**，在训练新任务时混合旧任务样本，维持共享知识。  
  - **对抗式学习**：通过对抗损失促进两类特征的分离。  
- **实验**：在 **单数据集的类别增量** 场景（如 CIFAR‑100）以及 **跨数据集序列**（MNIST → SVHN → CIFAR‑10）上，对比传统 **EWC、LwF、iCaRL** 等方法，显著降低忘记率，提升最终准确率。  

### 3. 联邦学习的通信压缩

**Dynamic Sampling & Top‑k Selective Masking**（论文 [5]）  
- **背景**：联邦学习需要在成千上万的边缘设备之间轮流上传模型参数，带宽成为瓶颈。  
- **两大技术**：  
  1. **动态采样 (Dynamic Sampling)**：在每轮训练中，根据前一次更新的收敛情况自适应调节 **参与客户端的比例**，避免不必要的全体同步。  
  2. **Top‑k 选择性遮蔽 (Top‑k Selective Masking)**：只传输 **差分值绝对值前 k 大** 的参数（即对模型变化最显著的权重），其余置零。  
- **实验**：在 **CIFAR‑10/100**（卷积）和 **PTB**（循环语言模型）上，分别采用 **FedAvg** 作为基线，通信量下降约 **40%–70%**，且模型精度下降不超过 **1%**。  
- **意义**：提供了 **在不改变联邦学习核心算法** 前提下，即插即用的通信节约方案。  

### 4. 图神经网络（GNN）的大规模学习与结构搜索

#### (1) **Node2Grids：无耦合的大图学习框架**（论文 [7]）  
- **痛点**：传统 GCN 在深层堆叠时会导致 **邻居爆炸**（邻接矩阵的指数增长），内存与计算需求快速飙升。  
- **解决思路**：  
  - **节点映射**：依据 **节点度** 排序，挑选 **影响力最大的 1‑hop 与 2‑hop 邻居**，并把这些离散邻居 **拼接成网格 (grid‑like) 数据**。  
  - **网格化后使用 CNN**：将映射得到的 grid 数据送入高效的 **卷积神经网络**（而非递归聚合），从而利用成熟的 **GPU 加速** 与 **分块并行**。  
  - **网格级注意力**：为不同邻居分配可学习的权重，保留结构信息。  
- **实验**：在 **Pubmed、Reddit、ogbn‑products** 等大规模图上，与 **GraphSAGE、GAT、FastGCN** 等最新方法对比，Node2Grids 在 **显存占用降低 30%–70%**、训练时间加速 **2×–5×** 的同时，保持相近或略优的分类准确率。  

#### (2) **PDNAS：可微分的图神经网络结构搜索**（论文 [10]）  
- **挑战**：GNN 的 **微观结构（aggregation、attention 等)** 与 **宏观连接（层数、跳连）** 同时决定性能，搜索空间呈指数级。  
- **核心贡献**：  
  - **双层搜索 (Dual NAS)**：同时学习 **micro‑architecture**（单个图块内部操作权重）和 **macro‑architecture**（图块之间的连通模式），形成 **两阶段可微分优化**。  
  - **概率化参数化**：对每个候选操作分配 **连续的概率变量**，利用梯度下降直接更新，避免传统 NAS 中的离散采样成本。  
  - **搜索效率**：一次前向‑反向传播即可完成 **整体架构的权重更新**，显著降低搜索时间。  
- **结果**：在 **PPI**、**Cora**、**Reddit** 等数据集上，PDNAS 训练得到的 GNN 在 **F1 分数** 上比手工设计的 **GraphSAGE、GAT** 提升 **0.1‑1.7**，且相比其他 NAS 方法（如 **AutoGNN、DARTS‑GNN**）搜索成本低 30% 以上。  

### 5. 模型压缩与硬件实现

**DP‑Net：动态规划驱动的网络压缩**（论文 [6]）  
- **技术路径**：  
  - **动态规划（Dynamic Programming）** 用于 **离散化权重量化** 的全局最优解，避免贪心式或迭代搜索的次优问题。  
  - **聚类友好训练**：在压缩前对网络进行 **特征聚类** 预训练，使权重自然聚向少数中心，便于 DP 求解。  
- **压缩效果**：在 **Wide‑ResNet‑28‑10** 上实现 **77×** 的压缩率（结合剪枝、低位量化），而 **Top‑1 准确率下降 < 0.5%**。  
- **硬件加速**：基于 **FPGA** 设计的专用加速器利用量化后的整数运算，推理延迟下降约 **6×**，功耗降低约 **70%**。  
- **扩展性**：同样适用于 **鲁棒网络**（如对抗训练模型），可在保持鲁棒性的同时压缩模型体积。  

### 6. 鲁棒异常检测

#### (1) **ALOE：鲁棒的 OOD 检测**（论文 [12]）  
- **现象**：现有 OOD 检测器（如 **MSP、ODIN、Mahalanobis**）在加入 **极小的对抗扰动**（不改变语义）后会出现 **大幅误判**。  
- **策略**：  
  - **对抗训练**：在训练阶段同时生成 **对抗性的 in‑lier** 与 **out‑lier** 样本，使模型学习到 **判别边界的稳健特征**。  
  - **兼容性**：ALOE 可与任何现有检测器 **叠加** 使用，只需要在损失函数中加入额外的对抗鲁棒项。  
- **实验**：在 **CIFAR‑10 / CIFAR‑100** 上，对比原始检测器的 **AUROC**（约 80%），加入 ALOE 后提升至 **≈ 96%（+58.4%）**；在 **ImageNet** 子集同样表现显著提升。  

#### (2) **VAE‑based Adversarial Detection for CPS**（论文 [16]）  
- **场景**：自动驾驶紧急制动系统中，DNN 负责 **障碍物距离估计**，对抗扰动会导致致命错误。  
- **方法核心**：  
  - **变分自编码器 (VAE) 回归**：同时学习 **输入特征** 与 **模型输出** 的潜在分布。  
  - **归纳共形预测 (Inductive Conformal Prediction)**：基于 VAE 的残差统计生成 **置信区间**，若当前样本的预测位于异常区则被标记为 **对抗/分布外**。  
  - **实时性**：检测延迟仅为 **几毫秒**，满足自动驾驶的严格时延要求。  
- **结果**：在 **CARLA** 仿真环境中，针对多种对抗攻击（FGSM、PGD）检测准确率 > **92%**，误报率 < **5%**。  

### 7. 自动化机器学习与数据增强

**ARDA：自动关系数据增强**（论文 [15]）  
- **目标**：在 **AutoML** 流程中自动寻找 **外部数据源**（如公开数据库）进行 **特征扩展**，减少人工特征工程。  
- **系统结构**：  
  1. **搜索‑连接模块**：基于输入数据的 schema 与语义，利用 **搜索策略** 自动 **join** 关联库中的表或视图。  
  2. **特征选择器**：使用 **基于梯度的稀疏正则** 与 **统计显著性检验** 剔除噪声特征，保持模型可解释性。  
- **评测**：在 **Kaggle** 与 **UCI** 多种回归/分类任务上，ARDA 增加的特征使 **预测性能提升 2%‑7%**，且搜索时间相较于全枚举下降 **≈ 80%**。  

**BoostForest：基于 BoostTree 的随机森林**（论文 [14]）  
- **创新点**：  
  - **BoostTree**：在每棵树内部使用 **梯度提升**（Gradient Boosting）并在 **节点划分** 时随机抽取 **切分点**（增加多样性）。  
  - **BoostForest**：对 **BoostTree** 进行 **Bagging**（自助法抽样），形成更具随机性的 **集成模型**。  
- **实验**：在 **35** 个公开回归/分类基准上，BoostForest 的 **平均准确率 / R²** 超过 **Random Forest、Extra‑Trees、XGBoost、LightGBM**，且只需 **随机抽样超参数池**，省去繁复
