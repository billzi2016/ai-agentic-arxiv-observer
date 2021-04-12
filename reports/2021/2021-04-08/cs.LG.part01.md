# 2021-04-08 · cs.LG · Part 1/1

> 论文数：31 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2021‑04‑08 cs.LG 研究动态报告  
**，共 31 篇论文**  

---

### 一、热点方向概览  

| 方向 | 涉及篇目 | 主要技术关键词 |
|------|----------|----------------|
| **边缘/远端自适应学习** | 1、4、5、10、14、20 | on‑device 轻量模型、模拟/模拟聚合、主动学习、无标签自适应、后置域适配、元学习、联邦贝叶斯推断、模型“忘记” |
| **图结构学习与图神经网络 (GNN)** | 2、7、8、12、27 | 自动图结构学习、图卷积、强化学习分区、知识蒸馏、后门攻击解释、同构密度特征 |
| **时序 / 连续事件模型** | 2、6、15、9、31 | 多元时间序列异常检测、神经时间点过程、稀疏时间序列建模、剩余寿命预测、加权时序逻辑 |
| **泛化度量、鲁棒性与不确定性** | 3、9、10、13、19、22、30 | Gi‑Score / Pal‑Score、深度高斯过程、数据同质化、Score‑Based 采样调参、精确二阶优化、单步攻击、噪声标签理论 |
| **强化学习在控制/金融场景的落地** | 17、25、26、5（RL 视角） | 作业车间调度、细粒度时间离散、做市商、主动学习中的探索激励 |
| **其他创新方法** | 16、18、23、24、28、29、31 | 多保真高斯过程、线性上下文 Bandit、逆向生成网络、逆向模拟人类行为、量子特征选择、LISTA 设计空间、神经‑符号 STL 网络 |

从整体来看，**资源受限的边缘自适应**、**图结构的自学习**、**时序/事件建模的深度化**以及**模型可信度（泛化/不确定性）评估**是本日最为活跃的研究主题。下面逐篇展开说明，并在同方向内部先给出共性概括，再点出各篇的独特贡献。

---

## 二、代表性工作与详细解读  

### 1️⃣ 边缘/远端自适应学习  

#### 共同挑战  
- 需要 **轻量且快速** 的模型，以适配 **资源受限、功耗受限** 的硬件（如便携式仪器、移动电话）。  
- 由于 **标签难以获取**（尤其是远程部署），模型必须实现 **无监督或弱监督的在线适应**。  
- 在联邦学习场景下，**通信成本** 与 **隐私约束** 对算法设计形成硬性限制。

#### 论文亮点  

| 论文 | 方法概述 | 关键实验/结果 |
|------|----------|----------------|
| **[1] Semi‑supervised on‑device neural network adaptation for remote and portable LIBS** | 采用 **轻量 MLP**，在设备端通过 **无标签自适应**（基于在线数据流的统计更新）实现模型微调。 | 在 Google Pixel2 上实现 **89.3%** 平均精度，较不适应的基线提升 **2.1%**，且给出推理与再训练时延评估。 |
| **[4] Joint Optimization of Communications and Federated Learning Over the Air** | 将 **模拟聚合（analog aggregation）** 融入联邦学习，推导 **闭式收敛速率**，并提出 **工人选择 + 功率缩放** 的混整数优化。 | 在真实无线信道模拟中，所提方案 **接近噪声自由基准**，显著优于已有基线。 |
| **[5] A Neural Pre‑Conditioning Active Learning Algorithm** | 提出 **NPC (Neural Pre‑Conditioning)**：基于 **Neural Tangent Kernel** 分析，将 **不确定性** 与 **冗余惩罚** 融入主动学习的批采样。 | 与最先进的 SSL 结合，可在 **极少标注** 情况下达到高精度；理论上证明在 **宽网络** 条件下提升泛化。 |
| **[10] Post‑Hoc Domain Adaptation via Guided Data Homogenization** | 将 **模型内部的隐式训练数据分布** 用于学习 **域迁移函数**，实现 **不改动模型参数** 的后置适配。 | 在 **CIFAR‑10、MNIST** 上验证，保持模型原有安全认证的同时适应新域。 |
| **[14] Towards Enabling Meta‑Learning from Target Models** | 引入 **S/T 协议**：用 **目标模型**（已在任务上调优的最佳模型）作为评价，用 **知识蒸馏** 将其信息转移至元学习的任务解算器。 | 在 **few‑shot** 场景中，仅在少量有目标模型的任务上即可显著提升元学习性能。 |
| **[20] Bayesian Variational Federated Learning and Unlearning** | 在 **去中心化网络** 中使用 **变分推断** 与 **指数族** 本地自由能最小化，实现 **联邦贝叶斯推断** 与 **可删权（unlearning）**。 | 通过 **本地 gossip** 通信实现高效的 **删除贡献**，满足 “被遗忘权”。 |

**趋势解读**：  
- **端侧自适应** 正在从单一模型微调向 **通信‑感知联合优化**（如模拟聚合）迁移；  
- **元学习** 与 **知识蒸馏** 为 **少量高质量目标模型** 的高效利用提供新思路；  
- **后置数据同质化** 与 **贝叶斯不确定性** 为 **安全合规**（不改动已认证模型）提供技术路线。

---

### 2️⃣ 图结构学习与图神经网络  

#### 共同挑战  
- **传感器拓扑未知** 或 **图结构难以获取**，导致传统 GNN 的邻接矩阵不可直接使用。  
- **对抗/后门安全** 与 **跨模态融合** 需要在 **图结构层面** 考虑鲁棒性。  
- 大规模图的 **特征提取** 仍受限于计算成本。

#### 论文亮点  

| 论文 | 创新点 | 实验/数据集 |
|------|--------|--------------|
| **[2] Learning Graph Structures with Transformer for Multivariate Time Series Anomaly Detection in IoT** | 使用 **Gumbel‑softmax** 学习 **双向边**，提出 **Influence Propagation Convolution** 与 **多分支注意力**（替代原始多头自注意力）以降低 **二次复杂度**。 | 在四个公开异常检测基准上显著优于最新方法。 |
| **[7] Graph Partitioning and Sparse Matrix Ordering using Reinforcement Learning and Graph Neural Networks** | 采用 **SAGE** 图卷积 + **Advantage Actor‑Critic** 递归划分粗图，实现 **边分割** 与 **点分割** 两种目标，并通过 **METIS/SCOTCH** 对比验证。 | 在 **SuiteSparse** 数据集上，分割质量与 METIS/SCOTCH 相当；在 **SuperLU** 求解器中展示更少 fill‑in。 |
| **[8] GKD: Semi‑supervised Graph Knowledge Distillation for Graph‑Independent Inference** | 引入 **teacher‑student** 框架：teacher 结合 **标签传播 + 深度网络** 在训练阶段利用图信息，student 在 **无图** 测试时仅依赖 **软伪标签**。 | 在 **自闭症谱系 & 老年痴呆** 两个医学数据集上，取得 **准确率、AUC、Macro‑F1** 全面领先。 |
| **[12] Explainability‑based Backdoor Attacks Against Graph Neural Networks** | 将 **GraphLIME** 与 **GNNExplainer** 用作 **触发点选择**，实现 **高攻击成功率** 与 **低干净准确率下降** 的权衡。 | 在节点分类任务上，使用 GraphLIME 可达 **84%** 成功率且 **≤2.5%** 准确率下降。 |
| **[27] Scaling up graph homomorphism for classification via sampling** | 通过 **Bloom filter** 实现 **同态密度** 采样，提供 **线性模型** 与 **GNN** 相当的分类性能，并验证对 **超大图** 的可扩展性。 | 在标准图分类基准上，线性模型的表现接近最先进的 GNN。 |

**趋势解读**：  
- **自动图结构学习**（Gumbel‑softmax、RL）正逐步取代手工构造的邻接矩阵，尤其在 **IoT 多变量异常** 与 **大规模稀疏矩阵排序** 场景。  
- **图‑独立推断**（GKD）与 **解释驱动的后门** 研究显示，模型在 **无图** 推断或 **对抗** 条件下的安全性仍是重要挑战。  
- **采样‑加速的同态特征** 为 **可解释、轻量化** 的图分类提供了新思路。

---

### 3️⃣ 时序 / 连续事件建模  

| 论文 | 任务 & 数据 | 方法核心 |
|------|------------|----------|
| **[2]**（同上） | 多元时间序列异常检测（IoT） | Transformer + 自动图结构 + Influence Propagation 卷积 |
| **[6] Neural Temporal Point Processes: A Review** | 综述神经化 TPP（事件序列） | 系统化梳理 **模型设计选择**、**应用场景**（如社交、金融）并提出 **开放挑战** |
| **[15] CARRNN** | 稀疏、非同步的多元时间序列（阿尔茨海默病、ICU 预测） | **CAR（连续自回归）** 与 **GRU** 融合的端到端可训练模型，显著降低预测误差。 |
| **[9] Uncertainty‑aware Remaining Useful Life predictor** | 飞机发动机 RUL 预测（NASA N‑CMAPSS） | 使用 **Deep Gaussian Processes** 进行 **高精度 + 不确定性** 估计，实验显示在大数据集上保持 **可靠性**。 |
| **[31] Neural Network for Weighted Signal Temporal Logic** | 时间序列分类（占用检测） | **wSTL‑NN**：每个神经元对应 wSTL 子公式，端到端学习 **可解释** 的时序逻辑特征。 |

**共同点**：  
- **非均匀、稀疏** 的时间序列（如医疗、工业传感）需要 **连续时间建模**（CAR、TPP）或 **对不确定性** 的显式估计（DGP）。  
- **Transformer** 与 **图卷积** 的结合（[2]）展示了 **空间‑时间依赖** 的统一建模。  
- **神经‑符号**（[31]）为 **可解释性** 开辟了新的方向，将传统形式化时序逻辑与深度学习桥接。

---

### 4️⃣ 泛化度量、鲁棒性与不确定性  

| 论文 | 核心概念 | 主要实验/结论 |
|------|----------|--------------|
| **[3] Gi and Pal Scores** | 类似 **Gini / Palma** 的 **网络不平等度量**，用于预测 **generalization gap**。 | 通过 **扰动不变性** 实验验证两分数对 **训练/测试精度差** 的预测能力。 |
| **[9]**（同上） | **Deep Gaussian Processes** 为 **RUL** 估计提供 **不确定性**，并在 **大规模 NASA 数据** 上验证其准确性与可靠性。 |
| **[10]**（同上） | **Guided Data Homogenization**：利用模型内部的 **隐式训练分布** 学习 **域迁移函数**，实现 **后置适配**。 |
| **[13] On tuning consistent annealed sampling for denoising score matching** | 对 **Score‑Based 生成模型** 的 **consistent annealed sampling** 超参数进行边界分析并提供调参公式。 |
| **[19] Exact Stochastic Second Order Deep Learning** | 推导 **随机 Hessian** 与 **精确特征值**，给出 **二阶 Newton** 步的闭式表达，并通过 **正则化** 促使模型收敛至 **flat minima**。 |
| **[22] A single gradient step finds adversarial examples on random two‑layers neural networks** | 证明 **单步梯度下降** 已足以在 **随机宽度网络**（over‑complete）上生成对抗样本。 |
| **[30] A Theoretical Analysis of Learning with Noisily Labeled Data** | 从 **理论角度** 解释 **先学习干净样本** 与 **噪声阈值阶段转变** 两大现象。 |

**趋势解读**：  
- **可解释的泛化度量**（Gi/Pal）正在与 **不确定性估计**（DGP、Score‑Based）互补，帮助研究者在 **安全关键** 场景（如航空 RUL）做出可信决策。  
- **二阶优化** 的精确化（[19]）与 **单步对抗攻击**（[22]）提醒我们，即使是 **高维随机网络** 也可能在 **极低计算成本** 下暴露脆弱性。  
- **理论分析**（[30]）为 **噪声标签学习
