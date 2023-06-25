# 2023-06-20 · cs.LG · Part 1/1

> 论文数：62 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑06‑20 cs.LG 每日研究动态报告  
**类别**: 机器学习 (Computer Science – Machine Learning)  
**篇目**: 62 篇（第 1/1 部分）  

> 本报告严格按照提供的论文标题与摘要撰写，所有信息均来源于原文；未出现的内容一律不作推断。  
> 为帮助非专业读者理解，每个技术点后附有简要的科普说明。  

---

## Ⅰ 热点方向概览  

| 方向 | 关键关键词（英文保留） | 代表性论文（编号） |
|------|------------------------|-------------------|
| **强化学习与决策优化** | Discount regularization, Hindsight Differentiable Policy Optimization (HDPO), Warm‑Start Actor‑Critic, Robust TD, Adaptive Ensemble Q‑learning, Koopman theory, Reward shaping via diffusion | [1],[4],[7],[22],[57],[59],[51] |
| **图神经网络 & 图结构学习** | Graph structure learning, Graph Transformer, Disentangled graph auto‑encoders, Directed multigraph GNN, Structure‑aware robustness certificates | [6],[13],[14],[18],[31],[56] |
| **模型压缩 & 低秩训练** | LoSparse, Incremental Low‑Rank Learning (InRank), Gradient Information Optimization (GIO), Inshrinkerator, Knowledge distillation, Token‑level Relationship Graph (TRG) | [3],[5],[36],[42],[62] |
| **因果推断 & 反事实** | CounterFactual GraphODE (CF‑GODE), Domain counterfactuals, Event Stream GPT, Continuous‑time causal inference | [2],[9],[28] |
| **联邦学习、隐私与安全** | Quantum Federated Learning (QFL), Federated Noisy benchmark (FedNoisy), Randomized Quantization Mechanism (RQM), Personalized FL with feature alignment | [10],[34],[55],[50] |
| **大模型 & Transformer 效率** | Mobile‑device Transformer benchmark, Deep Fusion, LoSparse, Event Stream GPT, Knowledge distillation (TRG) | [20],[53],[3],[28],[62] |
| **多智能体系统 & 协同学习** | Multi‑agent RL (MARL), Structured state abstraction, IMP‑MARL, Cooperative navigation, Intention‑based HRL (Int‑HRL) | [11],[15],[29],[25] |
| **鲁棒性、可解释性 & 可信 AI** | Topological Parallax, MoleCLUEs, Structure‑aware robustness certificates, Unsupervised rule ensembles, UMM (unsupervised mean‑difference maximization) | [46],[38],[56],[24],[45] |
| **数据选择 / 元学习 / 跨任务迁移** | Semantic Feature Net (SeFNet), Gradient Information Optimization (GIO), Dataset Ontology‑based Semantic Similarity (DOSS), FedNoisy benchmark | [33],[36],[34] |
| **理论分析 & 方法论** | Implicit bias of BatchNorm, Margins in contrastive learning, Geometry of optimization paths, Convergence of low‑rank trajectories, Weak‑label dynamics | [37],[27],[58],[5],[30] |

---

## Ⅱ 强化学习与决策优化  

### 1. 关键共性  
- **理论驱动**：多篇工作（[1],[7],[22],[57],[58]）在 **近似误差、偏差、收敛率** 上给出了显式的上/下界，为“为什么”而不是仅仅“怎么做”提供了解释。  
- **利用已知动力学**：HDPO（[4]）直接对系统的 **已知转移函数** 进行路径梯度求导，显著降低方差；Koopman‑based 动力学模型（[59]）把非线性系统线性化到高维空间，使长时域预测可并行化。  
- **对不完美数据的鲁棒**：针对 **重尾奖励**（[22]）和 **噪声标签**（[30]）的鲁棒 TD / 逐步选择算法，提供了 **样本复杂度** 的理论保证。  

### 2. 代表性工作  

| 编号 | 论文标题 | 核心贡献 | 方法特点 | 实验/应用场景 |
|------|----------|----------|----------|----------------|
| **[1]** | *The Unintended Consequences of Discount Regularization* | 证明 **折扣正则化** 等价于对转移矩阵的 **全局先验**，并指出在 **数据不均衡** 时会导致性能下降。提出 **state‑action‑specific 正则化** 公式。 | 等价定理 + 局部正则化参数调节 | 简单模拟、医学癌症模拟器 |
| **[4]** | *Deep Reinforcement Learning for Inventory Networks* | 首次在 **库存网络** 中引入 **Hindsight Differentiable Policy Optimization (HDPO)** 与 **GNN** 拓扑感知的策略网络。公开 **benchmark 环境**。 | 离线逆向路径梯度 + GNN 编码拓扑 | 实际时间序列库存数据、6 种库存问题 |
| **[7]** | *Warm‑Start Actor‑Critic* | 将 **Warm‑Start RL** 形式化为 **带扰动的牛顿法**，给出 **近似误差 → 子最优差距** 的上界与下界。 | 误差分解 + Newton‑视角 | 对 Actor‑Critic 的在线加速做理论分析 |
| **[22]** | *Provably Robust Temporal Difference Learning for Heavy‑Tailed Rewards* | 对 **重尾奖励** 提出 **动态梯度裁剪**，在 **线性函数逼近** 下证明 **TD** 与 **自然 Actor‑Critic** 的 **样本复杂度**。 | 动态裁剪 + 误差‑偏差权衡 | 合成重尾奖励实验 |
| **[57]** | *Adaptive Ensemble Q‑learning* | 推导 **估计偏差上下界** 并基于此设计 **自适应 ensemble 大小**（AdaEQ），结合 **Model Identification Adaptive Control**。 | 误差反馈 → 动态 ensemble 调整 | MuJoCo 连续控制基准 |
| **[59]** | *Efficient Dynamics Modeling in Interactive Environments with Koopman Theory* | 采用 **Koopman 线性化** + 卷积并行预测，提升长时域 **模型学习** 与 **梯度稳定性**。 | Koopman embedding + 卷积并行 | 多种交互式 RL 环境的模型预测 |
| **[51]** | *Reward Shaping via Diffusion Process in Reinforcement Learning* | 将 **随机热力学** 与 **扩散过程** 关联，用 **信息熵** 与 **系统动力学** 重新解释 **奖励 shaping**。 | 最大熵规划 + 信息成本 | 理论框架，未给出具体实验 |

### 3. 科普解释  
- **折扣正则化**：在强化学习中常用一个小于 1 的折扣因子 γ 来“淡化”远期奖励，作者发现这相当于在所有状态‑动作上加上同一先验，导致数据稀疏的情形出现 **偏差**。  
- **Hindsight Differentiable Policy Optimization**：普通的策略梯度需要采样产生高方差的估计；HDPO 直接把 **已知的库存转移方程** 当做可微分的计算图，像“回放”一样求导，误差更小。  
- **重尾奖励**：某些任务的奖励分布像“极端财富”一样偶尔出现巨额值，导致梯度的方差几乎无界。作者通过 **动态裁剪** 把异常值的影响限制在可控范围，确保学习仍然收敛。  

---

## Ⅲ 图神经网络 & 图结构学习  

### 1. 共同趋势  
- **从闭域到开域**：传统 GNN 结构学习假设 **训练图 = 测试图**（闭域），而 **GraphGLOW**（[6]）首次提出 **跨数据集通用的结构学习器**，实现 **无需微调的即插即用**。  
- **全局注意力**：在 **GTAGC**（[13]）和 **Disentangled Graph Auto‑Encoders**（[14]）中，引入 **Graph Transformer** 或 **多通道解耦**，克服了 **局部注意力** 对全局依赖捕获不足的问题。  
- **鲁棒证书**：针对 **结构扰动**，[56] 将 **各向异性噪声** 加入 **随机平滑**，得到更 **实际可用** 的 **鲁棒性证书**。  

### 2. 代表性工作  

| 编号 | 论文标题 | 核心创新 | 方法细节 | 实验/数据 |
|------|----------|----------|----------|-----------|
| **[6]** | *GraphGLOW: Universal and Generalizable Structure Learning for GNNs* | 定义 **“开放世界”** 图结构学习问题，提出 **统一结构学习器** + **多图特定 GNN** 框架。 | 概率生成模型 + 共享学习器 → 直接为未见图生成适配结构 | 多数据集跨图实验，性能≈最好模型且训练速度提升数位数 |
| **[13]** | *GTAGC: Graph Transformer‑based Auto‑Encoder for Graph Clustering* | 将 **Graph Transformer** 融入 **Graph Auto‑Encoder**，实现 **全局依赖捕获**。 | 交替 **图嵌入‑聚类** 步骤；全局多头注意力 | 多基准图聚类数据集，显著优于 GAT / GAE |
| **[14]** | *Variational Disentangled Graph Auto‑Encoders for Link Prediction* | 首次在 **链接预测** 中使用 **解耦图自编码器 (DGAE / VDGAE)**，并加入 **互信息正则化** 促进通道独立。 | 多通道潜在因子 → 每条边对应唯一因子 | 多真实图数据集，SOTA 链接预测 |
| **[18]** | *Contrastive Disentangled Learning on Graph for Node Classification* | 设计 **解耦图编码器** + 两个 **自监督信号**（节点特异性、通道独立），实现 **少标签** 下的节点分类。 | 对比学习 + 解耦 | 三个引用网络，显著提升 |
| **[31]** | *Provably Powerful GNNs for Directed Multigraphs* | 通过 **端口编号、ego‑IDs、逆向信息传播** 使普通 GNN 能 **检测任意有向子图模式**，理论上等价于 **WL‑多图** 判别器。 | 结构改造 + 多图实验 | 金融犯罪（洗钱）与钓鱼检测，F1 提升 15‑30% |
| **[56]** | *Structure‑Aware Robustness Certificates for Graph Classification* | 使用 **各向异性噪声** 的 **随机平滑**，在 **节点对** 重要性不均的情况下提供更 **细粒度** 的鲁棒证书。 | 预定义噪声结构 → 可变松弛的 l0 球 | 合成与真实图分类实验 |
| **[21]** | *Graph Neural Stochastic Differential Equations for Learning Brownian Dynamics* | 结合 **SDE** 与 **GNN**（BROGNET）学习 **布朗动力学**，保守 **线性动量**，具 **零样本迁移** 能力。 | SDE‐ODE 结合 + 动量守恒 | 线性/非线性弹簧系统，规模提升 2 个数量级 |

### 3. 科普解释  
- **结构学习**：传统 GNN 只能在已经给出的图上进行信息传播；**GraphGLOW** 学会像 “设计师” 一样 **自动重新连线**，让同一个 GNN 能在全新网络上直接使用。  
- **解耦图表示**：想象每一条边背后都有若干“隐形因素”（如共同兴趣、地理距离），**Disentangled Auto‑Encoder** 把这些因素拆分成 **独立频道**，既提升解释性，又防止噪声干扰。  

---

## Ⅳ 模型压缩、低秩训练与高效训练  

### 1. 共性趋势  
- **低秩 + 稀疏混合**（[3]）与 **增量低秩**（[5]）两种思路在 **保持表达能力** 的同时 **显著削减参数量**。  
- **数据子集选择**（[36]）与 **检查点压缩**（[42]）关注 **“只用最有价值的数据/权重”**，实现 **存储、通信、算力** 多方面节约。  
- **知识蒸馏** 方向进一步细化到 **Token‑level**（[62]），利用 **关系图** 捕获 **细粒度语义**，对 **不平衡**
