# 2020-10-23 · cs.LG · Part 1/1

> 论文数：54 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑10‑23 cs.LG 研究动态报告  

## 一、总体概览  

当天 54 篇论文横跨 **模型表达能力、图神经网络、强化学习、带约束的探索‑利用、生成模型、隐私安全、以及机器学习评估方法**等多个热点。  
从技术层面看，**“结构化几何 / 图表示学习”**、**“模型‑基强化学习与样本效率”**、**“带约束的在线学习（Bandits/MDPs）”**、**“生成‑符号混合模型”** 与 **“机器学习安全与可解释性”** 成为最为活跃的研究方向。  

下面按照主题对所有工作进行归类、概括核心贡献，并在每个主题内部指出共性、亮点与差异。

---

## 二、热点方向与代表性工作  

### 1. 图结构与几何的深度学习  
| 编号 | 题目 | 主要贡献 | 方法特征 | 实验/数据集 |
|------|------|----------|----------|-------------|
| **3** | *Graph Geometry Interaction Learning* | 同时利用欧氏与双曲空间的几何特性，实现低维、保形的图嵌入。 | 双几何交互学习（GIL）—节点自适应决定两种空间的重要性；双特征交互 + 概率组装机制。 | 5 个基准节点分类/链路预测数据集，显著提升指标。 |
| **7** | *BiTe‑GCN* | 通过 **拓扑‑特征双向卷积** 解决 GCN 过平滑与同质性限制，专为文本丰富网络设计。 | 将原网络转为双类型异构图，分别在拓扑与文本序列上做卷积；引入判别式卷积层。 | 文本网络基准、京东搜索数据（JD），突破性提升。 |
| **21** | *Graph‑Homomorphic Perturbations for Private Decentralized Learning* | 提出 **null‑space构造的噪声**，在保证隐私的同时对网络整体梯度几乎透明，提升分散学习性能。 | 对每个节点的噪声满足特定零空间条件，使其对全局中心影响为 1 阶小量；支持非凸损失。 | 多种机器学习/深度学习任务的实验，表现优于独立噪声方案。 |
| **26** | *On the Equivalence of Decoupled GCN and Label Propagation* | 从 **标签传播视角** 解析解耦 GCN（APPNP/SGCN）本质，提出 **Propagation‑then‑Training‑Adaptively (PTA)** 改进。 | 两步标签传播 + 结构/模型自适应权重；理论证明与噪声鲁棒性分析。 | 4 大公开图数据集，超越原始解耦 GCN。 |
| **33** | *Graph and graphon neural network stability* | 用 **graphon**（无限图极限对象）分析 GNN 对图结构扰动的稳定性，给出渐进行为界。 | 定义 graphon‑NN；误差界随图规模 $O(1/\sqrt{n})$ 收敛。 | 电影推荐实验验证理论收敛。 |
| **42** | *Not Half Bad: Exploring Half‑Precision in GCN* | 系统评估 **半精度（FP16）与 Tensor‑Core** 在 GCN 前向/后向的计算与显存占用；提供实用的实现策略。 | 在 PyTorch 中插入自动混合精度，比较 3 种 GPU（V100、RTX 2080Ti、GTX 1080） | 节点分类 & 链路预测基准，与全精度几乎等效且显存降低 2‑3 倍。 |
| **54** | *Incorporating Symbolic Domain Knowledge into GNN* | 将 **ILP 产生的符号关系** 通过 **vertex‑enrichment** 注入 GNN，显著提升小数据、强先验场景的表现。 | 5 种 GNN 变体 + 7 种 ILP 生成的关系；对 70+ 实际数据集做大规模对照实验。 | 所有变体均优于原始 GNN，提升幅度显著。 |
| **38** | *Iterative Graph Self‑Distillation* | 采用 **自监督对比学习 + EMA 教师网络** 的迭代蒸馏框架，提升图级表示质量。 | 图扩散增强 + 师生结构（Student → EMA Teacher）+ 同时监督/自监督损失。 | 多图数据集（unsupervised 与 semi‑supervised）均取得显著提升。 |
| **23** | *Learning Multi‑layer Graphs and a Common Representation for Clustering* | 在 **多视图** 场景下联合学习 **多层拉普拉斯矩阵** 与 **公共低维嵌入**，用于光谱聚类。 | 通过平滑假设约束 Laplacian 秩，交替最小化求解。 | 合成与真实多视图数据，优于最新多视图聚类方法。 |

**共性**：大量工作聚焦 **如何在图结构中融合多模态信息（文本、时空、符号）**，并在 **保持或提升计算效率**（半精度、噪声设计）或 **提升鲁棒性**（隐私、标签噪声）方面进行创新。  

**区别亮点**  
- **3** 把欧氏 & 双曲空间融合，用概率组装实现“几何自适应”。  
- **7** 引入 **拓扑‑特征双向卷积**，专为 **文本丰富** 网络设计，兼顾全局结构与局部序列。  
- **21** 与 **42**、**33** 均关注 **鲁棒性/隐私**，但 21 用 **null‑space 噪声** 直接在分散学习层面保证隐私，而 33 则从 **函数极限理论** 为 GNN 稳定性提供数学证据。  
- **54** 把 **ILP** 与 **GNN** 融合，实现 **符号‑深度混合**，为“数据稀缺 + 强先验”场景提供新范式。  

> **趋势提示**：2020 年底图学习正在从 **单一几何嵌入** 向 **多几何/多模态自适应**、**隐私‑鲁棒**、**符号‑深度混合** 方向快速扩展。后续可能看到 **统一的图‑几何抽象层（如 graphon‑NN）** 与 **可解释的符号强化** 结合的模型。

---

### 2. 样本效率与安全的强化学习（RL）  

| 编号 | 题目 | 核心创新 | 方法要点 | 关键实验 |
|------|------|----------|----------|----------|
| **4** | *Bridging Imagination and Reality for Model‑Based Deep RL* (BIRD) | 最大化 **想象轨迹与真实轨迹的互信息**，缓解模型过拟合导致的局部政策陷阱。 | 采用学习的世界模型生成“梦境”轨迹；通过 MI 约束提升虚实迁移；视觉控制基准。 | 在多种视觉控制任务上实现 SOTA，显著提升样本效率。 |
| **8** | *Improved Worst‑Case Regret Bounds for Randomized Least‑Squares Value Iteration* | 对 RLSVI 引入 **截断（clipping）**，得到 $\tilde O(H^2 S \sqrt{AT})$ 的最坏情况 regret，匹配最新 TS 上界。 | 结合 Thompson Sampling 思路、随机值函数、梯度截断。 | 理论证明 + 小规模 MDP 实验验证。 |
| **46** | *Towards Safe Policy Improvement for Non‑Stationary MDPs* | 第一次在 **平滑非平稳 MDP** 环境中给出 **高置信安全** 的策略改进框架。 | 将 **Seldonian** 安全约束与 **时间序列分析**、**野生 bootstrap** 结合；用序列假设检验保证安全。 | 合成非平稳任务实验，展示安全提升。 |
| **49** | *Stabilizing Transformer‑Based Action Sequence Generation For Q‑Learning* | 将 **Transformer** 与 **Deep Q‑Learning** 结合，并通过大规模搜索得到 **稳定的训练流程**。 | 采用 Transformer 编码器、经验回放、梯度裁剪等技巧；对 Atari 与控制基准进行评估。 | 在多数控制环境追平 DQN，部分 Atari 取得领先。 |
| **51** | *Learning Guidance Rewards with Trajectory‑space Smoothing* | 在轨迹空间引入平滑 **guidance reward**，无需额外网络即可缓解 **稀疏/延迟奖励**。 | 通过在目标 RL 目标中加入轨迹平滑项，得到可解释的指导奖励；可直接嵌入 Q‑Learning、Actor‑Critic、Distributional‑RL。 | 多单/多代理任务实验显示对稀疏奖励显著加速学习。 |

**共性**：所有工作均以 **提升样本效率或安全性** 为核心，**利用额外信息（模型、互信息、统计约束）** 来弥补传统基于纯经验的强化学习的不足。  

**差异**  
- **4 (BIRD)** 采用 **信息论（互信息）** 约束，专注于**模型‑基**场景的虚实迁移。  
- **8** 与 **RLSVI** 站在 **理论 regret** 视角，提供 **最坏情况** 保证。  
- **46** 关注 **非平稳环境**，引入 **安全假设检验**，是少数考虑 **时间变化** 与 **安全** 同时出现的工作。  
- **49** 则是 **架构创新**（Transformer 替代 RNN），解决 **训练不稳定** 的工程难题。  
- **51** 提供 **奖励重构** 方法，兼容现有算法，突出 **无额外网络开销**。  

> **趋势**：2020 年底强化学习正从 **单纯经验学习** 转向 **模型‑信息、理论‑安全** 与 **新型网络结构** 的多维度融合，未来可能出现 **统一的安全‑样本‑信息框架**（如安全信息‑驱动的模型基 RL）。  

---

### 3. 在线学习、Bandits 与 Regret（带约束的探索‑利用）  

| 编号 | 题目 | 关键贡献 | 方法亮点 | 实验/基准 |
|------|------|----------|----------|-----------|
| **8** | 同上（RLSVI） | 提供最坏情况 regret 界 | 截断 RLSVI | Tabular MDP |
| **9** | *Approximation Theory Based Methods for RKHS Bandits* | 通过 **逼近理论 + 线性带宽**，给出 **随机 RKHS bandit** 与 **对抗 RKHS bandit** 的高效算法。 | 近似线性化 + 误差控制 | 与 IGP‑UCB 对比，运行时间大幅提升 |
| **16** | *Coping with Label Shift via Distributionally Robust Optimisation* | 将 **DRO** 用于 **标签分布漂移**，一次训练即可鲁棒任意漂移。 | 梯度下降 + 近端镜像上升 | CIFAR‑100 / ImageNet 实验 |
| **17** | *An Asymptotically Optimal Primal‑Dual Incremental Algorithm for Contextual Linear Bandits* | 通过 **Lagrangian 剖分 + 增量原始‑对偶**，实现 **对数臂数** 的 regret，上界匹配最优。 | 上下文分布/探索策略解耦；去除强制探索 | 合成 & 真实数据验证 |
| **30** | *A Practical Guide of Off‑Policy Evaluation for Bandit Problems* | 将 OPE 条件细分为 **实际可满足的情形**，并提供 **元算法** 供策略选择使用。 | 分类 OPE 场景 → 组合已有估计器 | 合成 + 真实数据 |
| **45** | *Instance‑Wise Minimax‑Optimal Algorithms for Logistic Bandits* | 对 **Logistic Bandits** 给出 **实例级最优** 上下界，分为 **永久/短暂** 两个 regret 阶段。 | 细化非线性常数 $\kappa$ 的影响 | 与前沿算法对比，显著提升 |
| **52** | *Off‑Policy Evaluation of Bandit Algorithm from Dependent Samples under Batch Update Policy* | 在 **批量更新** 环境下，用 **马尔可夫差分（MDS）** 构造 **正态估计量**，同时解决支持不足。 | 不假设策略收敛；批量更新 + MDS | 基准与真实数据实验 |

**共性**：  
- **理论上限**：几乎每篇都给出 **问题依赖的 regret/误差上界**（8、17、45），体现 cs.LG 对 **可证明保证** 的关注。  
- **实际可行性**：9、30、52 明确 **算法实现的计算复杂度** 与 **实际数据适配**，标志着从 **纯理论** 向 **工程落地** 的转变。  
- **鲁棒性**：16 用 **DRO** 直接对 **标签漂移** 提供统一解决方案；30 与 52 关注 **OPE 条件的现实匹配**。  

**差异**  
- **9** 侧重 **核方法** 与 **近似线性化**，解决 **对抗** 环境；  
- **16** 把 **分布鲁棒优化** 引入 **分类** 场景的标签漂移；  
- **45** 则在 **Logistic Bandits** 里细化 **非线性常数 $\kappa$** 的双重影响；  
- **30** 与 **52** 均关注 **离线策略评估**，但 30 更偏 **情境分类**，52 强调 **依赖样本的马尔可
