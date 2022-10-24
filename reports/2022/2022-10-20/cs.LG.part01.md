# 2022-10-20 · cs.LG · Part 1/1

> 论文数：56 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑10‑20  cs.LG 研究动态报告（共 56 篇）**  
*报告撰写原则：完整呈现每篇论文的核心贡献、方法特征、实验任务与应用场景；同一研究方向的工作先归纳共性，再逐篇对比亮点；所有专有名词、模型、数据集均保留英文原文；面向非专业读者提供概念性解释。*  

---

## 一、热点研究方向概览

| 方向 | 涉及论文（序号） | 主要技术/概念 |
|------|----------------|--------------|
| **1. 图神经网络与图结构学习** | 1, 6, 8, 47 | 图注意力正则化 (CAR)、磁性 Framelet (Framelet‑MagNet)、最大公共子图近似 (MCES / MCCS) 检索、框架独立 GNN 基准 (gSuite) |
| **2. 联邦学习、去中心化学习与数据异构** | 2, 13, 14, 15, 21 | 去中心化自监督 (Dec‑SSL)、垂直联邦上下文臂带 (O3M)、水平/垂直去中心化 FL 稳健性、噪声抑制的异常检测 |
| **3. 自监督学习 & 多模态表示** | 2, 10, 43 | 对比学习在去中心化情境、跨模态自监督方法综述、融合新闻与 Google Trends 的多模态需求预测 |
| **4. 贝叶斯方法、概率模型与不确定性** | 3, 4, 5, 11, 12, 19, 30, 40, 53 | 多样解的贝叶斯优化 (ROBOT)、非平稳异方差 GP、全贝叶斯变换 GP (BTG)、可微子模函数 (FLEXSUBNET)、反事实 CVR 学习 (ESCM²)、PAC‑Bayes 学习优化、SGD 全局收敛、Hessian 对角近似 (HesScale) |
| **5. 强化学习新基准、算法与安全** | 7, 18, 20, 26, 29, 32, 45, 48 | 任务分阶段 Curriculum (Task Phasing)、泵调度真实基准、Optimal‑Transport TRPO、约束 MDP 安全策略、模型基准 Counterfactual Data Augmentation (MoCoDA)、元学习 Hypernetworks、终身 RL 的贝叶斯探索、几乎无视 Horizon 的 LMDP |
| **6. 因果推断与结构学习** | 1, 9, 28 | 因果驱动的图注意力正则化、带测量误差的线性非高斯因果发现、结构假设检验与生成模型 |
| **7. 鲁棒性、对抗防御与噪声** | 16, 34, 41, 56, 51 | “Freeze‑then‑Train” 对抗虚假相关、特征学习在 spurious correlation 场景、手术式微调、混沌理论的对抗脆弱性、层级正交训练 (LOT) 认证 L2 鲁棒性 |
| **8. 可解释性与模型相似性** | 17, 37 | 多专家 GNN 解释框架 SCALE、基于对抗转移的神经结构相似度 (SAT) |
| **9. 优化理论、二阶方法、样本复杂度** | 19, 25, 30, 40, 53, 55, 48, 49 | PAC‑Bayes 优化、SGD 的扩散极限、难例加权的 PAC‑Bayes 上界、SGD 全局收敛 (Villani 函数)、Hessian 对角近似、贝叶斯迁移的知识转移、LMDP 近乎无视 Horizon 的 regret、全对称视角的链接预测 (RP) |
| **10. 应用案例与系统** | 42, 43, 44, 55, 57? (无) | 航空工程 ML 综述、新闻+历史的多模态需求预测、对抗训练的样本重加权、贝叶斯模型的目标跟踪、（无） |

> **提示**：下面的章节分别围绕上述十大热点展开，先给出方向的整体评述，再逐篇列出每篇论文的核心信息。为方便非专业读者，括号中提供简要概念解释。

---

## 二、详细论文拆解

### 1. 图神经网络与图结构学习

| 论文 | 核心贡献 | 方法关键点 | 任务/实验 | 亮点对比 |
|------|----------|------------|-----------|----------|
| **[1] Causally‑guided Regularization of Graph Attention (CAR)** | 提出 **CAR** 正则化框架，使图注意力网络的 attention 与 **因果干预** 对图连通性的影响保持一致，从而提升 **泛化** 与 **可解释性**。 | - 基于因果推断的正则项，使 attention 对 “真实” 结构特征（如同质性）更敏感。<br>- 与多种 Graph Attention Architecture 兼容（如 GAT、GATv2）。 | 节点分类任务（社交媒体规模图、Cora、PubMed 等），实验显示在同质性强的图上提升 2‑5% 的准确率。 | 相比仅使用注意力正则（例如 DropEdge），CAR 更能捕获导致预测的因果子图，且通过 **图重连** 可兼顾 GCN 的可扩展性。 |
| **[6] A Magnetic Framelet‑Based Convolutional Neural Network for Directed Graphs** | 首个针对 **有向图 (digraph)** 的 **磁性 Framelet** 谱卷积网络 **Framelet‑MagNet**。 | - 使用 **复值磁拉普拉斯** 构造方向敏感的 framelet；<br>- 同时在实部/虚部进行频域过滤。 | 节点分类、链接预测、图去噪等四类常用基准（Cora‑Di、PubMed‑Di 等），对比 GCN、GAT、GraRep 等模型，平均提升 3‑7% 的指标。 | 与大多数仅针对 **无向** 图的 Framelet 方法相比，MagNet 在保留方向信息的同时仍保持高效的频域计算。 |
| **[8] Maximum Common Subgraph Guided Graph Retrieval** | 两套 **神经化** 的 **MCES**（最大公共边子图）和 **MCCS**（最大公共连通子图）近似模型，分别对应 **后期交互** 与 **前期交互** 两种检索架构。 | - 将子图匹配问题松弛为 **连续对齐矩阵**；<br>- MCCS 采用新颖的可微分网络估计最大连通公共子图大小。 | 7 大公开图检索数据集（MUTAG、ENZYMES 等），在 **准确率** 与 **推理时间** 上均优于现有 late‑interaction 模型，且在 early‑interaction 场景接近 SOTA。 | 通过 **连续松弛** 兼顾了可训练性与近似精度；后期交互模型在大规模检索时 **线性** 可扩展。 |
| **[47] gSuite: A Flexible and Framework Independent Benchmark Suite for GNN Inference on GPUs** | 提供 **framework‑independent** 的 GNN 推理基准套件 **gSuite**，仅依赖 GPU 厂商库，便于在 **硬件模拟器** 中进行细粒度性能分析。 | - 双层稀疏求积、秩‑一矩阵代数等技术用于加速 **BTG**（见下文）<br>- 支持多种计算模型（消息传递、邻接矩阵乘法等）。 | 对 5 种主流 GNN（GCN、GAT、GraphSAGE、GIN、APPNP）在 Cora、Reddit、OGBN‑Products 等数据上进行 **GPU 实际卡** 与 **详细模拟** 对比。 | 与之前只在 PyTorch‑Geometric / DGL 上跑 benchmark 不同，gSuite 能直接在 **GPU 微架构模拟** 中评估 **硬件‑软件协同** 的瓶颈。 |

> **整体评述**：本轮图学习工作聚焦 **结构可解释性**（CAR、Framelet‑MagNet）、**检索效率**（MCES/MCCS）以及 **系统测评**（gSuite）。从有向图处理到因果正则，再到大规模检索的可扩展性，展示了图神经网络正在从“模型精度”向“结构因果解释”和“系统可部署性”跨越。

---

### 2. 联邦学习、去中心化学习与数据异构

| 论文 | 核心贡献 | 方法关键点 | 任务/实验 | 亮点 |
|------|----------|------------|-----------|------|
| **[2] Does Learning from Decentralized Non‑IID Unlabeled Data Benefit from Self Supervision?** | 首次系统评估 **去中心化对比学习**（Dec‑SSL），证明在 **非 IID**、**无标签** 环境下仍能学到高质量表征。 | - 多种对比学习算法（SimCLR、MoCo、BYOL）在 **联邦** 环境下的实验配置；<br>- 引入 **特征对齐 & 聚类** 技术提升非 IID 情况下的鲁棒性。 | 大规模 ImageNet‑100、MS‑COCO、以及新建 **机器人仓库** 数据集。结果显示 Dec‑SSL 与 **集中式 SSL** 性能相当，且在 **通信成本** 与 **参与率** 上显著下降。 | 为真实场景中的 **隐私‑安全** 数据提供了无需标签的有效利用路径。 |
| **[13] Vertical Federated Linear Contextual Bandits** | 设计 **垂直联邦** 场景下的 **上下文臂带**（Bandit）算法，提出轻量级 **正交矩阵掩码 (O3M)** 加密方案，避免传统同态加密的高开销。 | - 将 **LinUCB**、**LinTS** 与 O3M 结合，实现 **加密特征聚合**；<br>- 理论证明在 **通信/计算** 上与中心化等价。 | 合成与真实电商推荐数据集，指标包括累计奖励、隐私泄露率、运行时。 | 首批在 **垂直**（特征分布在不同机构）而非 **水平**（样本分布）场景实现 **高效 bandit**。 |
| **[14] Analyzing the Robustness of Decentralized Horizontal and Vertical Federated Learning Architectures in a Non‑IID Scenario** | 提出三种 **去中心化 FL** 架构：**HoriChain**（水平）、**VertiChain**、**VertiComb**（两种垂直），系统评估 **数据投毒**（水印、梯度投毒）下的鲁棒性。 | - 不同架构对应不同 **网络拓扑** 与 **模型并行** 方式；<br>- 通过 **MNIST 手写数字** 非 IID 分割实验比较鲁棒性。 | 在 **图像水印** 与 **梯度扰动** 两类攻击下，HoriChain 仍保持最高分类准确率（约 85%），表现出较好 **容错性**。 | 首次在 **去中心化**、**水平/垂直混合** 场景下提供 **对抗鲁棒性** 的系统性对比。 |
| **[15] Frequency of Interest‑based Noise Attenuation Method to Improve Anomaly Detection Performance** | 提出面向 **轮胎摩擦声** 异常检测的 **频率感兴趣噪声抑制** 方法，通过 **带通滤波** 去除风噪等不相关频段。 | - 依据 **目标频率** 构造多级 **频率滤波器**；<br>- 与原始时序模型（CNN‑LSTM）联用提升 **异常检测** 精度 8.5%。 | 实际道路运行数据，评估 **RMSE** 与 **检测率**。 | 为 **边缘计算** 中的声学异常检测提供了 **轻量化前处理**。 |
| **[21] Reproducibility of the Methods in Medical Imaging with Deep Learning** | 对 2018‑2022 年 **MIDL** 会议的 146 篇论文进行 **可重复性** 评估，提出改进 **代码仓库质量** 的 6 条指南。 | - 基于 **改进的 reproducibility checklist** 对每篇代码进行打分；<br>- 统计公开代码比例、数据集使用、可重复性通过率（仅 22%）。 | 医学影像 DL 领域的复现率现状报告。 | 为 **工业化部署** 与 **临床转化** 提供了社区层面的质量基准。 |

> **整体评述**：去中心化学习从 **无标签自监督**（Dec‑SSL）到 **垂直特征加密**（O3M）再到 **鲁棒性评估**（HoriChain/VertiChain），呈现出 **隐私保护**、**通信效率** 与 **安全耐受** 三条并行的发展脉络。尤其是 2 与 13 的工作，为实际跨组织协同提供了可落地的技术路径。

---

### 3. 自监督学习 & 多模态表征

| 论文 | 核心贡献 | 方法亮点 | 实验/数据集 | 备注 |
|------|----------|----------|-------------|------|
| **[2]**（已在 2 中出现） | 证明去中心化自监督在 **非 IID** 环境中的有效性。 | 对比学习 + 特征对齐/聚类 | ImageNet‑100、MS‑COCO、机器人仓库 | 与 **联邦学习** 交叉关联。 |
| **[10] A survey on Self Supervised learning approaches for improving Multimodal representation learning** | 对 **跨模态自监督** 方法进行系统综述，划分为 **跨模态生成、跨模态预训练、循环翻译、单模态标签生成** 四大类。 | 汇总 80+ 文献、对比实验平台、性能趋势图 | 多模态任务：视觉‑语言检索、音频
