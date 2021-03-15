# 2021-03-11 · cs.LG · Part 1/1

> 论文数：38 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑03‑11 cs.LG 当日研究动态报告**  
（共 38 篇论文，依据摘要原文组织，避免任何杜撰推断）

---

## 一、热点方向概览

| 方向 | 代表性论文 | 关注点 |
|------|------------|--------|
| **强化学习 (RL) 与表征学习** | ① Analyzing the Hidden Activations of Deep Policy Networks ② Generalizable Episodic Memory ④ A Quadratic Actor Network ⑲ Policy Search with Rare Significant Events ⑳ Understanding the Origin of Information‑Seeking Exploration | 如何通过更好的状态表征、记忆结构或网络单元提升样本效率、收敛速度以及对稀疏奖励的鲁棒性。 |
| **对抗安全 & 鲁棒性** | ⑦ Adversarial Laser Beam ⑫ Beta‑CROWN ③³ Improving Adversarial Robustness via Channel‑wise Activation Suppressing ⑯ Fair Mixup ⑴⁸ Wasserstein Robust Classification with Fairness Constraints | 物理世界光束攻击、神经网络验证加速、通道层激活抑制、以及公平性约束下的鲁棒分类。 |
| **联邦学习 / 分布式算法** | ② Distributed Principal Subspace Analysis ⑤ Multi‑Task Federated Reinforcement Learning with Adversaries ⑨ Federated Functional Gradient Boosting ⑭ BODAME (模型提取防御) | 资料分布在多节点、缺乏中心服务器时的协同学习、攻击防御与收敛理论。 |
| **可解释/混合模型** | ⑨ Implicit energy regularization of neural ODE control ⑮ Hybrid Physics and Deep Learning Model for Interpretable Vehicle State Prediction ⑬ Causal Learner | 将物理先验、因果结构或能量正则化嵌入深度模型，以提升可解释性与可靠性。 |
| **维度约简 & 表示学习** | ② Distributed PSA/PCA ⑳ Modern Dimension Reduction ⑲ Scaffold Embeddings ⑳⁴ For Manifold Learning, Deep Neural Networks can be Locality Sensitive Hash Functions | 从大规模分布式主成分分析到化学碎片超图、再到 LSH 风格的流形学习，覆盖理论与工程实现。 |
| **自动机器学习 (AutoML) 与 NAS** | ⑩ Learning by Teaching (NAS) ⑽ HSCoNAS (硬件‑软件协同 NAS) ⑾ Boosted Genetic Algorithm + ML (交通控制) | 通过教师‑学生三层优化、硬件感知搜索或把 GA 与梯度树结合，实现更高效的模型搜索与实时决策。 |
| **产业化系统与工具** | ⑧ Data Collection and Utilization Framework for Edge AI ⑲⁶ System Call Arguments for Trace Analysis ⑲⁷ Linnaeus Log Classification ⑰⁸ Integration of Convolutional Neural Networks in Mobile Applications | 边缘数据采集、系统调用序列建模、日志自动分类以及移动端模型部署的全链路实践。 |
| **其他新颖研究** | ③ Recent Advances on Neural Network Pruning at Initialization ⑭ Inference for Generative Capsule Models ⑲⁰ Policy Search with Rare Significant Events ⑲¹ Should Graph Neural Networks Use Features, Edges, Or Both? ⑲³ Learning with Partially Separable Data ⑲⁴ ReinforceBug (文本对抗) | 从网络剪枝、胶囊网络推断到稀缺奖励的进化搜索、GNN 输入结构探讨、以及非全可分数据的聚类学习等。 |

> **整体趋势**：2021 年 3 月的 cs.LG 论文呈现出**“从核心算法向安全、可解释、系统化落地”**的转变。强化学习仍是热点，但重点从单纯提高奖励转向**状态表征、记忆模块以及稀疏奖励的处理**；对抗鲁棒性研究突破了传统的纯数字空间，**物理光束攻击、激活层面抑制**等更加贴近真实部署；分布式与联邦学习不再只关注通信压缩，而是**兼顾安全防御与异构数据分布**；可解释性方法通过**物理模型融合、因果学习、能量正则化**进入深度学习主流。

---

## 二、代表性工作细分解读

### 1. 强化学习与表征学习

| 论文 | 核心贡献 | 方法亮点 | 实验任务 / 场景 |
|------|----------|----------|------------------|
| **[1] Analyzing the Hidden Activations of Deep Policy Networks** | 通过分析策略网络的隐藏激活，提出**“初始表征决定学习速度”**的实验性结论。 | - 使用辅助模型学习高维状态的潜在表征。<br>- 在 PyBullet Kuka 环境中对机器人抓取任务进行可视化分析。 | 机器人手爪抓取 (高维视觉/姿态状态)。 |
| **[4] Generalizable Episodic Memory for Deep Reinforcement Learning** | 提出 **GEM**，在连续控制（状态从未重复）下组织 **非参数记忆**，实现跨轨迹的隐式规划。 | - 双估计器降低价值传播的过估计。<br>- 记忆结构支持“一般化”而非单一轨迹复现。 | MuJoCo 连续控制任务 + Atari 离散动作基准。 |
| **[11] A Quadratic Actor Network for Model‑Free Reinforcement Learning** | 将 **二次神经元** 融入策略网络，实现 **更强的函数逼近**，在参数更少的情况下提升 5.8% 奖励并提升 21% 采样效率。 | - 二次神经元直接建模二次函数。<br>- 对噪声鲁棒，保持优势。 | 多个 MuJoCo 连续控制任务。 |
| **[19] Policy Search with Rare Significant Events** | 对 **稀有唯一正奖励** 环境进行分析，比较 **梯度策略搜索** 与 **进化直接搜索** 的表现。 | - 两种搜索：基于梯度的强化学习 vs. 进化策略。<br>- 证明稀疏奖励导致梯度信息匮乏，进化方法优势明显。 | 合作伙伴选择类稀有正奖励任务（连续状态/动作空间）。 |
| **[21] Understanding the Origin of Information‑Seeking Exploration in Probabilistic Objectives for Control** | 将信息‑获取驱动的探索解释为 **“divergence objectives”**（最小化期望与目标分布的散度），并将其与传统 **evidence objectives**（奖励最大化）形成二分。 | - 数学证明信息驱动源于散度最小化。<br>- 为解释性探索提供新理论框架。 | 抽象控制问题的理论分析。 |
| **[5] Multi‑Task Federated Reinforcement Learning with Adversaries** | 分析在 **多任务联邦 RL** 场景下的 **对手攻击**，提出 **自适应攻击** 与 **鲁棒联邦 RL 改进**。 | - 通过攻击实验展示普通攻击难以破坏多任务联邦 RL。<br>- 新的防御机制在有无对手时均能逼近最优。 | 小至中规模 RL 环境多任务实验。 |

**共性与亮点**  
- **状态表征是性能瓶颈**：① 与 ④、⑪ 都表明如果能够在学习前提供结构化或二次表征，策略网络能更快收敛。  
- **记忆/经验复用**：GEM 将 episodic memory 由离散任务扩展到连续域，解决了“状态从未重复”的难题。  
- **稀疏奖励的算法选择**：⑲ 的实验说明在极度稀疏的正奖励环境下，**进化搜索** 更可靠。  
- **安全视角**：⑤ 把对手模型引入联邦 RL，提醒我们在真实部署中必须考虑**多任务协同**的安全风险。  

---

### 2. 对抗安全与鲁棒性

| 论文 | 核心贡献 | 方法亮点 | 实验验证 |
|------|----------|----------|----------|
| **[7] Adversarial Laser Beam** | 首次在 **物理光束** 条件下展示 DNN 的对抗失效，提出 **AdvLB** 通过调节激光的功率、焦距等参数实现攻击。 | - 将激光参数映射为对抗扰动。<br>- 同时在数字与真实光束环境中验证。 | 多种视觉 DNN（分类、目标检测）在实验室激光照射下的错误率提升。 |
| **[12] Beta‑CROWN** | 为 **神经网络鲁棒性完整验证** 引入 **β‑split 约束**，在 GPU 上实现与 CROWN 同等并行度，却能处理 BaB 产生的 neuron‑split。 | - 通过可优化的 β 参数在原始/对偶空间编码 split。<br>- 与 LP、SDP 相比，速度提升 10⁲‑10³ 倍，低超时率。 | VNN‑COMP 2021 完整验证基准，显著提升 verified accuracy。 |
| **[33] Improving Adversarial Robustness via Channel‑wise Activation Suppressing** | 发现对抗样本在 **通道激活** 上更均匀，提出 **CAS** 抑制冗余通道激活，提升防御效果。 | - 在训练期间加入通道激活正则化。<br>- 可与现有对抗训练无缝集成。 | 在 CIFAR‑10、ImageNet 等数据集上与基准防御对比，显著提升鲁棒性。 |
| **[6] Fair Mixup** | 将 **mixup** 数据增强用于 **公平约束**，在各类模态（表格、视觉、语言）上提升 **公平性泛化**。 | - 在不同群体之间插值，形成“公平路径”。<br>- 实证证明准确率与公平度均有提升。 | 多个公开公平基准（Adult、CelebA、COMPAS 等）实验。 |
| **[18] Wasserstein Robust Classification with Fairness Constraints** | 使用 **∞‑Wasserstein** 模糊集合建模分布不确定性，加入 **机会平等** 约束并给出混合二进制/凸模型。 | - 提供可扩展的 convex hinge‑loss 近似，适用于大规模。<br>- 兼顾鲁棒性与公平性。 | 合成与真实数据集实验，显示公平度提升且预测精度几乎不下降。 |
| **[17] BODAME** | 将模型提取防御表述为 **双层非凸优化**，对 **核模型** 给出 **1‑QCQP** 全局求解方案；对更复杂模型给出可行的近似算法。 | - 在攻击者分布与服务提供者分布差异大时表现更佳。 | 与已有防御（PRUNING、NOISE）对比，提取精度显著下降。 |

**共性与趋势**  
- **从数字空间到物理空间**：AdvLB 将光束加入对抗攻击库，提醒我们**光照、光学硬件**也需纳入安全评估。  
- **验证层面突破**：Beta‑CROWN 通过 β‑split 大幅提升 **完整验证** 的计算效率，使大模型可行。  
- **激活层面的新防御思路**：CAS 以及 Fair Mixup 都在 **内部特征分布**（通道激活／群体插值）上直接约束，开启了“自适应特征正则化”路线。  
- **公平性与鲁棒性的统一框架**：Fair Mixup 与 Wasserstein‑Robust 都在 **约束层面** 兼顾公平与对抗稳健，显示出 **多目标鲁棒优化** 的上升趋势。  

---

### 3. 联邦学习、分布式算法与安全

| 论文 | 核心贡献 | 方法亮点 | 实验/验证 |
|------|----------|----------|-----------|
| **[2] Distributed Principal Subspace Analysis for Partitioned Big Data** | 在 **任意拓扑** 无中心服务器的网络中，提出 **两套分布式 PSA/PCA**（样本划分、特征划分），并证明 **线性收敛**。 | - MPI 实现、网络拓扑与 straggler 机器效应实验。<br>- 支持 **样本‑/特征‑分区** 两种常见大数据场景。 | 合成数据与真实数据集（如 ImageNet 子集）实验。 |
| **[5] Multi‑Task Federated Reinforcement Learning with Adversaries** | 详述 **对手攻击** 对多任务联邦 RL 的影响，提出 **自适应攻击** 与 **鲁棒联邦算法**。 | - 改进的聚合规则在有/无对手时均能稳定收敛。 | 多任务仿真 (CartPole、MountainCar 等) 中的攻击实验。 |
| **[29] Federated Functional Gradient Boosting** | 首次在联邦学习中 **功能空间梯度提升**，分别针对 **半异构**（相同特征分布）与 **全异构**（特征分布不同）情形给出 **FFGB**、**FFGB.C**、**FFGB.L**。 | - 证明收敛到全局最小或受 TV/Wasserstein‑1 距离限制的邻域。<br>- 对方差损失提供额外收敛半径分析。 | 小规模联邦回归实验，展示优于 FedAvg、FedProx。 |
| **[17] BODAME** | 防止 **模型提取** 的 **双层优化** 框架，针对 kernel 与非线性模型提供 **全局最优/近似** 求解。 | - 将非凸约束转化为 1‑QCQP，利用多项式时间算法。<br>- 对 SGD‑trained 深度模型给出可行的近似策略。 | 在 MNIST、CIFAR
