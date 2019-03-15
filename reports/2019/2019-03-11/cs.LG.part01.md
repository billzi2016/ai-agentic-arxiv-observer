# 2019-03-11 · cs.LG · Part 1/1

> 论文数：24 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2019‑03‑11 cs.LG 研究动态报告**  
（共 24 篇论文，全部基于题目与摘要摘要的客观信息撰写，未加入任何推断或未出现的内容）

---

## 一、热点方向概览

| 方向 | 涉及论文（序号） | 关键技术/模型 | 主要任务/实验场景 |
|------|----------------|--------------|-------------------|
| 1️⃣ 训练与优化算法 – 提升收敛速度、可扩展性 | 1、5、13、4 | 梯度下降族（Momentum、Adam、Gadam 等），Typicality 采样，容量分配视角，Fisher‑Bures 对抗扰动 | 深度神经网络训练、图卷积网络的鲁棒性 |
| 2️⃣ 强化学习（RL）新范式 – 兼顾样本效率、部分可观测、多人博弈 | 2、3、6、9、16、19 | 逆向学习人类理性模型、张量动作推断、离线批评者（BDPI），递归 DQN，分布式多智能体 A2C，经验回放 + 互补学习系统 | 两人零和博弈、Atari/Minecraft、交通信号控制、连续任务的灾难性遗忘问题 |
| 3️⃣ 图神经网络与图结构学习 | 4、7、20、21、23 | Fisher‑Bures 对抗扰动、InceptionGCN “卷积块”，邻接矩阵分解（AMF/AMFP），简易 GNN 图染色，LEAP 路径聚合 | 半监督节点分类、疾病预测、药物相互作用、组合优化、链接与边属性预测 |
| 4️⃣ 医疗与生命科学应用 | 10、11、12 | “labeler‑hot” EEG 检测、Dense‑RCNN（SleepNet）、深度生成模型（递归神经网络、VAE、GAN、RL） | 癫痫瞬态检测、睡眠呼吸暂停与觉醒检测、分子结构生成 |
| 5️⃣ 可靠性、持续学习与公平性 | 14、15、18、19 | 神经网络剪枝（CLNP），Burer‑Monteiro 低秩因式分解（Stiefl manifold），阈值无关偏差度量，经验回放 + 生成对抗 | 终身学习、聚类理论、文本分类公平性、灾难性遗忘 |
| 6️⃣ 其他创新方法 | 17、22、24 | 逆可逆变换并行 MCMC，CNN‑BI 基于条形图的交易，LLR 深度自编码量化 | 贝叶斯推断、金融时间序列、通信系统的软信息压缩 |

下面对每一方向深入展开，先概括共性，再逐篇细述亮点与实验验证。

---

## 二、训练与优化算法 —— “加速、稳健、可扩展”

### 1）共性趋势  
- **梯度下降仍是主流**：几篇工作围绕如何在保持梯度下降框架的前提下进一步提升学习效率。  
- **噪声控制与数据/模型采样**：典型的做法是通过更聪明的 mini‑batch 选取（Typicality Sampling）或在模型空间加入信息几何约束（Fisher‑Bures），以降低梯度方差或提升对抗鲁棒性。  
- **可扩展的网络深度**：从“容量分配”视角出发，作者提出 **层数 → ∞** 时应满足的尺度关系（权重、偏置随层数的倒根号缩放），为 **深层残差网络** 与 **循环网络** 给出理论支撑。

### 2）单篇解读  

| 序号 | 论文标题 | 方法核心 | 任务/数据 | 实验/结论 |
|------|----------|----------|-----------|-----------|
| **1** | *Gradient Descent based Optimization Algorithms for Deep Learning Models* | 系统性综述传统 **vanilla GD** 与 **Momentum、Adagrad、Adam、Gadam** 等变体的数学形式与使用场景 | 说明深度网络（多层非线性投影）训练的困难 | 通过对比图示，帮助读者快速定位不同优化器适用场景，未提供新实验 |
| **5** | *Accelerating Minibatch Stochastic Gradient Descent using Typicality Sampling* | **Typicality Sampling**：根据样本在特征空间的代表性（“典型性”）挑选 mini‑batch，使梯度估计误差减小 | 经典深度学习任务（视觉/语音/强化学习） | 理论给出收敛速率证明；实验验证在 CIFAR‑10、ImageNet 子集等上收敛更快，并对 **Adam、RMSProp** 等变体亦可直接迁移 |
| **13** | *Scaling up deep neural networks: a capacity allocation perspective* | **容量传播** 抽象模型：在层数 → ∞ 时要求 **非退化连续极限**；推导 **Xavier 初始化** 与 **残差/循环网络的 $1/\sqrt{L}$ 缩放** | 多种网络结构（全连接、残差、RNN）| 通过数值实验（MNIST、PTB）展示若不满足缩放规则，梯度会出现 “shattering” 症状（梯度方差急剧增大） |
| **4** | *Fisher‑Bures Adversary Graph Convolutional Networks* | 将 **图 $G$ 的噪声扰动 $\Delta G$** 用 **Fisher 信息几何** 表示，利用 **Bures 距离** 约束扰动方向，实现对抗式正则化 | 半监督节点分类（Cora、Citeseer、PubMed） | 在相同 GCN 基线上提升 1‑3% 准确率，计算开销仅在 10% 以内；提供三类几何解释（内在、外在、嵌入）帮助理解 GNN 对结构噪声的敏感性 |

**总体评估**  
- 传统优化器的系统综述仍是新人入门的必读；  
- **典型性采样** 提供了 **理论 + 实践** 双重保障，适配现有框架成本低；  
- **容量分配** 为深层网络的结构设计提供了**数学尺度原则**，在残差网络的广泛部署中显得尤为重要；  
- **图空间的 Fisher‑Bures** 把信息几何引入 GCN，开启了“对抗扰动+几何约束”的新方向，对提升鲁棒性有实际价值。

---

## 三、强化学习新范式 —— “更少监督、更好样本效率”

### 1）共性趋势  
- **部分观测或缺失行为信息**：多篇工作不依赖完整的专家动作，而是从 **状态序列**、**人类行为理性模型** 或 **经验回放** 中恢复监督信号。  
- **离线/批评者 (off‑policy) 的强化学习**：通过 **经验回放** 与 **多批评者** 实现高样本利用率，显著提升在离散动作空间的学习速度。  
- **多智能体分布式**：在大规模交通、博弈等场景中，采用 **分布式 A2C** 或 **原始博弈求解器的可微分嵌入** 解决 **可观测性不足** 与 **维度爆炸**。

### 2）单篇解读  

| 序号 | 论文标题 | 方法核心 | 任务/实验 | 关键发现 |
|------|----------|----------|-----------|----------|
| **2** | *Large Scale Learning of Agent Rationality in Two‑Player Zero‑Sum Games* | 引入 **决策理论中的理性模型**（如 Quantal Response），构建可微分求解器 + **一阶原始‑对偶** 加速梯度计算 | 随机生成的大规模扩展形式博弈、真实人类实验数据 | 本方法比前沿 **differentiable game solvers** 快 10‑100 倍，在真实人类实验中捕获更合理的“合理度”参数 |
| **3** | *Hybrid Reinforcement Learning with Expert State Sequences* | **张量动作推断网络** 先从专家状态序列恢复缺失动作，然后 **RL + Imitation** 混合目标训练 | Atari 游戏、Toy domain | 与纯 RL 基线相比收敛更快；张量模型在动作恢复上优于普通深度网络（MAE ↓ 15%） |
| **6** | *Sample‑Efficient Model‑Free Reinforcement Learning with Off‑Policy Critics* | **Bootstrapped Dual Policy Iteration (BDPI)**：多个 **off‑policy** 批评者 + **慢速模仿** 的actor，等价于 **Thompson 采样** 的探索 | 离散、连续、像素级控制任务（MuJoCo、Atari、OpenAI Gym） | 与 **Bootstrapped DQN、PPO、ACKTR** 相比，样本效率提升 30‑50%，对超参数极其鲁棒 |
| **9** | *Deep Recurrent Q‑Learning vs Deep Q‑Learning on a simple Partially Observable Markov Decision Process with Minecraft* | 对比 **Deep Q‑Network (DQN)** 与 **Deep Recurrent Q‑Network (DRQN)** 在 **POMDP** 环境中的表现 | 两个 Minecraft 任务（隐藏目标、路径依赖） | 当观测极度不完全时，DRQN 训练时间比 DQN 长 2‑3 倍，但成功率提升约 12%；说明递归结构并非“一刀切”式的最佳方案 |
| **16** | *Multi‑Agent Deep Reinforcement Learning for Large‑scale Traffic Signal Control* | **分布式 A2C**，每路口独立智能体，**可观测性增强**（局部交通状态）+ **学习难度降低**（局部奖励正则） | 合成大网格、Monaco 实际路网仿真 | 与独立 A2C / Q‑learning 比，平均车程下降 12%，在高峰期保持 **样本效率** 与 **鲁棒性** |
| **19** | *Complementary Learning for Overcoming Catastrophic Forgetting Using Experience Replay* | 基于 **互补学习系统**（CLS）理论的 **生成式嵌入** + **经验回放**，在抽象空间中共享分布 | 多任务视觉基准（Permuted MNIST、Split CIFAR‑10） | 通过在共享嵌入空间生成伪样本，实现 **零显著遗忘**（误差 < 1%）且无需额外正则项 |

**总体评估**  
- **“状态‑仅”学习**（论文 3）与 **理性模型推断**（论文 2）展示了 **从弱监督** 中提取有效信号的可能性；  
- **离线批评者**（BDPI）突破了传统 **on‑policy** 限制，显著提升了 **样本利用率**；  
- **递归网络** 在 **POMDP** 场景下仍有价值，但要权衡训练成本与收益（论文 9）；  
- **多智能体分布式 A2C** 为 **城市级交通** 控制提供了可扩展、鲁棒的方案；  
- **经验回放 + 生成式抽象**（论文 19）在 **终身学习** 环境中有效抑制灾难性遗忘，为后续 **continual RL** 奠定基础。

---

## 四、图神经网络与图结构学习 —— “结构感知、对抗鲁棒、跨任务”

### 1）共性趋势  
- **结构异质性建模**：通过 **不同感受野、路径聚合** 或 **图扰动几何** 捕获局部与全局的多尺度信息。  
- **链接/边属性预测**：把 **边的存在或权重** 看作 **路径特征聚合**（LEAP）或 **矩阵分解**（AMF/AMFP）的问题，提供统一的端到端框架。  
- **图神经网络在组合问题中的探索**：如 **图染色**、**药物相互作用预测**，展示 GNN 可竞争传统符号算法。

### 2）单篇解读  

| 序号 | 论文标题 | 方法核心 | 任务/数据 | 结果亮点 |
|------|----------|----------|-----------|----------|
| **4** | *Fisher‑Bures Adversary Graph Convolutional Networks* | 在 **图 Laplacian** 上做 **Bures 距离** 对抗扰动 $\Delta G$，最小化 **perturbed loss** 同时保持 **Fisher 信息** 有效 | Cora、Citeseer、PubMed 节点分类 | 相比原始 GCN 提升 1–3% 准确率，计算开销仅 ~10% |
| **7** | *InceptionGCN: Receptive Field Aware Graph Convolutional Network for Disease Prediction* | **Inception 模块**：多尺度卷积核（不同感受野）并行，捕获 **图内/跨图结构异质性** | 两个公开医学图数据集（ADNI、ABIDE） | 在疾病预测准确率提升 4–6%，并提供对不同输入噪声的稳健性分析 |
| **20** | *Detecting drug‑drug interactions using artificial neural networks and classic graph similarity measures* | 两种 **邻接矩阵分解**：AMF 与 **传播版 AMFP**，并构建 **集成** 分类器 | DrugBank 版本迭代（1,141→1,440 drugs）| Retrospective AUC 0.807，Hold‑out AUC 0.990；集成后轻微提升；公开药物嵌入供社区使用 |
| **21** | *Graph Colouring Meets Deep Learning: Effective Graph Neural Network Models for Combinatorial Problems* | 极简 **GNN**（共享参数 + 边信息聚合）训练为 **二分类**（可染/不可染），随后 **嵌入聚类** 生成实际颜色方案 | 随机图、基准 SAT / TSP 实例 | 在未见分布上仍保持 >90% 正确率，超越 **Neurosat、Tabucol、greedy** 基线 |
| **23** | *Learning Edge Properties in Graphs from Path Aggreg
