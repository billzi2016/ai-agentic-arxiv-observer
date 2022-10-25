# 2022-10-21 · cs.LG · Part 1/1

> 论文数：63 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑10‑21 cs.LG 每日研究动态报告  
（共 63 篇论文）

> 本报告严格依据各篇摘要撰写，所有专有名词、模型、数据集、方法均保留原英文名称，避免任何捏造或推断。为帮助非专业读者理解，报告在每个技术热点下先给出总体概览，再逐篇阐述核心贡献、方法特点、实验场景与评估结果。结构上分为 **热点方向 → 代表性工作 → 新颖方法 → 发展趋势** 四大块，信息密度高，力求覆盖全部论文。

---

## 一、热点方向概览

| 方向 | 涉及篇数 | 代表性主题 |
|------|----------|------------|
| 多任务/强化学习（MTRL、RL）| 13 | 参数组合、任务共享、解释、稳健性、连续学习 |
| 对比学习与聚类 | 5 | Twin Contrastive、GLCC、HCL、在线聚类、Few‑shot图聚类 |
| 图神经网络（GNN）可解释性 / 重写 | 7 | 全局/局部反事实解释、过压缩/过平滑、层次对比学习 |
| 隐私保护 / 安全 | 6 | 图相似度隐私、解释链路攻击、匿名 bandits、超大 batch 的 generalization、GAN 记忆抑制 |
| 优化、贝叶斯/黑盒搜索、稀疏/自适应激活 | 9 | 局部贝叶斯优化、随机优化、稀疏门、适应性激活、Adam‑style 优化器、序列估计、超参数搜索 |
| 大规模生成模型与数据蒸馏 | 4 | Diffuser（高效 Transformer）、数据蒸馏（RFAD）、非各向同性噪声扩散、GAN 记忆拒绝 |
| 理论分析与可解释性 | 8 | NTK 在对抗训练中的演化、窄网络可表达性、Large‑batch 泛化、函数正则化、目标一致性、贝叶斯‑优化理论、超参数的最优 regret |
| 其他跨域应用（气候、医疗、物理方程、自动化机器学习） | 7 | 天气极端多尺度预测、AutoPrognosis、PDE 近似、XAI 对风机功率曲线、语义通信、超参数元输入、GPU/TPU 对 GNN 性能对标 |

下面按照上述热点依次展开。

---

## 二、热点方向详解与代表性工作

### 1️⃣ 多任务 / 强化学习（MTRL、RL）

#### 1.1 共同挑战  
- **任务间差异**：任务内容、难度差异导致“哪些参数应共享”与“如何共享”两大难题。  
- **解释需求**：RL 代理的策略往往难以直观解释，尤其在复杂环境下的奖励延迟。  
- **稳健性与迁移**：面对时变偏好、任务缺失指示或资源约束，需要兼顾最差情况的鲁棒性与平均性能。  

#### 1.2 关键贡献

| 论文 | 核心创新 | 适用任务/实验 |
|------|----------|----------------|
| **PaCo** (1) | **Parameter‑Compositional** 框架：学习一个 **policy subspace**，单任务策略通过在子空间内线性插值得到，实现灵活参数共享与训练加速。 | 在 **Meta‑World** 多任务基准上实现 SOTA。 |
| **Integrating Policy Summaries with Reward Decomposition** (15) | 将 **Reward Decomposition**（局部解释）与 **HIGHLIGHTS**（全局摘要）结合，提供对 RL 代理的双层解释；用户实验表明局部解释帮助识别优先级，全局摘要在细微差别时提升理解。 | 通过两项用户研究验证；实验平台未指定，可迁移至任意 RL 环境。 |
| **Group Distributionally Robust RL with Hierarchical Latent Variables** (58) | 提出 **GDR‑MDP**：用 **latent mixture model** 表示任务组，求解 **worst‑case qualified belief** 的期望回报，实现鲁棒性与平均性能的平衡；提供价值‑基、策略‑基两套深度算法。 | 在 Box2D、MuJoCo、Google‑Football 上超越经典鲁棒训练。 |
| **Continual Vision‑based RL with Group Symmetries (COVERS)** (61) | 通过 **等变特征提取器** 与 **任务分组机制** 将视觉 RL 任务按 **群对称性** 合并，显著提升跨任务样本效率。 | 桌面操作的连续任务（仿真 + 真实机器人）。 |
| **Amos: An Adam‑style Optimizer with Adaptive Weight Decay** (7) | **Adam** 的变体，使用 **模型‑导向的学习率/权重衰减** 方案，在 **BERT/T5** 预训练中实现 ≤30% 步数、更低显存的加速。 | 大规模语言模型预训练。 |
| **Bridging the Gap Between Target Networks and Functional Regularization** (59) | 解释 **Target Networks** 为 **隐式正则化**，提出 **显式的凸函数正则化**（Functional Regularization），理论上更易调节且提升样本效率。 | 经典 DQN‑类深度 RL。 |
| **Epistemic MCTS (EMCTS)** (63) | 在 **AlphaZero / MuZero** 框架中加入 **epistemic uncertainty** 传播，通过搜索捕获模型不确定性，实现稀疏奖励环境下的显著加速。 | 汇编语言 SUBLEQ 编码任务、Deep Sea 探索基准。 |
| **Competing Bandits in Time Varying Matching Markets** (6) | 将 **非平稳匹配市场** 中玩家偏好变化建模为 **online bandit**，提供 $\widetilde{O}(\sqrt{L_T T})$ 次 regret，兼容任意偏好结构。 | 多方匹配场景（如招聘、广告）。 |
| **Learning Robust Dynamics through Variational Sparse Gating** (9) | 对 **World Models** 引入 **稀疏门（Variational Sparse Gating）**，在多对象像素环境中仅激活少量特征维度，提高鲁棒性与样本效率。 | **BringBackShapes (BBS)** 环境。 |
| **Optimal Contextual Bandits with Knapsacks under Realizability** (16) | **CBwK** 问题的通用框架：把 **上下文‑带约束的 bandit** 通过 **在线回归 oracle** 降维，获得 **函数类** 下的 **最优 regret**。 | 资源受限的在线决策（广告投放、预算分配）。 |
| **Local Bayesian Optimization via Maximizing Probability of Descent** (2) | 重新审视 **梯度期望** 与 **下降概率** 的关系，提出 **最大下降概率** 的优化策略，在合成 & 真实目标上优于传统方差‑最小化方案。 | 高维黑盒函数优化。 |
| **Structural Kernel Search via Bayesian Optimization and Symbolical Optimal Transport** (17) | 通过 **符号层次的 kernel‑kernel**（基于统计假设的符号表示）进行 **GP kernel** 搜索，突破函数空间度量的高计算成本。 | 高维 GP 模型的结构搜索。 |

#### 1.3 趋势与展望
- **子空间共享**（PaCo）与 **层次任务分组**（COVERS、GDR‑MDP）正成为解决 MTRL 任务差异的主流思路。  
- **解释+鲁棒** 双向融合（15、58）显示出在安全关键领域（自动驾驶、医疗）里对策略透明度的迫切需求。  
- **理论层面的正则化**（59、42）在提升算法收敛性和可调性方面提供了新的研究视角。  
- **时间变动的偏好学习**（6）与 **knapsack 约束**（16）表明强化学习正向更真实、约束复杂的工业场景逼近。

---

### 2️⃣ 对比学习与聚类（Contrastive Clustering）

| 论文 | 亮点 | 实验 |
|------|------|------|
| **Twin Contrastive Learning for Online Clustering (TCL)** (5) | 在 **实例层** 和 **簇层** 同时构造 **双向对比学习**，利用特征矩阵的行/列对应实例/簇；加入 **置信度伪标签** 再推敲假负对。 | 6 大图像/文本基准；在线场景下可即时预测。 |
| **GLCC: General Framework for Graph‑Level Clustering** (18) | 首个 **图‑层对比聚类框架**：自适应亲和图 + **实例‑层**（基于图拉普拉斯）+ **簇‑层**（邻居信息）；交替训练提升表示。 | 多种图数据集（蛋白质、基因等）显著优于基线。 |
| **HCL: Improving Graph Representation with Hierarchical Contrastive Learning** (23) | 引入 **自适应 L2Pool** 生成多尺度拓扑；**多通道伪孪生网络** 捕获每层互信息，提升节点/图分类。 | 12 个数据集，覆盖节点分类、聚类、图分类。 |
| **Graph Few‑shot Learning with Task‑specific Structures (GLITTER)** (38) | 为每个 **元任务** 学习 **任务特定图结构**（基于节点影响力 & 互信息），解决少样本下的表示偏差。 | 5 个少样本节点分类数据集（单图/多图），显著超越 SOTA。 |
| **FoSR: First‑order Spectral Rewiring** (12) | 通过 **谱扩张** 添加边，防止 **oversquashing**；结合 **关系层** 防止 **oversmoothing**；理论保证。 | 多个图分类数据集，对比其他重写方法。 |

#### 2.1 共同趋势
- **双层对比**（实例 vs 簇）和 **层次结构**（多尺度图）成为提升聚类鲁棒性和表示丰富度的关键手段。  
- **自适应图重写**（FoSR）与 **任务‑特定图结构**（GLITTER）表明在图数据上 **结构自适应** 是提升少样本学习的核心。  

---

### 3️⃣ 图神经网络可解释性与全局/局部反事实

| 论文 | 方法要点 | 结果 |
|------|----------|------|
| **Global Counterfactual Explainer for GNNs (GCFExplainer)** (8) | 使用 **顶点强化随机游走** 在 **编辑图映射** 上搜索 **全局代表性反事实图**；提供 **全局解释** 与 **覆盖率/代价** 优化。 | 相比局部解释提升 46.9% 覆盖率、9.5% 成本降低。 |
| **The privacy issue of counterfactual explanations** (27) | 定义 **解释链路攻击**；提出 **k‑匿名反事实** 与 **pureness** 评估指标。 | 通过匿名化提升解释安全性。 |
| **A Survey on Graph Counterfactual Explanations** (32) | 系统化 **14 种方法**，提供 **统一记号、数据集、评估指标**，在 **GRETEL** 框架下完成大规模实验对比。 | 指出当前方法局限，如可扩展性、评估统一性。 |
| **Privacy‑Preserved Neural Graph Similarity Learning (PPGM)** (10) | 不传递 **节点级表示**，使用 **多视角图表示** 与 **obfuscated features**；同时保留相似度测度。 | 在多个基准上兼顾 **准确性** 与 **隐私**（抵御重构攻击）。 |
| **Ollivier‑Ricci Curvature for Hypergraphs (ORCHID)** (26) | 将 **Ollivier‑Ricci curvature** 推广到 **超图**，提供 **可扩展、可解释** 的几何特征。 | 在合成与真实超图上展示在任务（聚类、社区检测）中的有效性。 |
| **Anonymous Bandits for Multi‑User Systems** (48) | 引入 **k‑匿名约束** 的 **bandit** 框架；首次给出 **sublinear regret** 与下界。 | 整体用户匿名化学习，适用于隐私敏感的在线推荐。 |
| **Graph Counterfactual Explanation (Survey)** (32) 与 **GCFExplainer** (8) 形成 **局部 vs 全局** 的完整视角。 |
