# 2023-03-07 · cs.LG · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑03‑07  cs.LG（机器学习）日度研究动态报告**  
**共计 48 篇论文（第 1/1 部分）**  

> 本报告严格依据各篇摘要撰写，所有专有名词、模型、数据集均保持原文英文。对非专业读者我们加入了简要的科普解释，使其能够快速把握每项工作的核心贡献、技术亮点以及可能的应用场景。报告按 **研究热点 → 代表性工作 → 新颖方法 → 值得关注的趋势** 四个层次展开，尽可能覆盖每篇论文的要点，并在同一方向下先给出共性概述，再细化各篇差异与创新。

---

## 1. 热点方向概览

| 方向 | 关键主题 | 代表性论文（编号） |
|------|----------|-------------------|
| **强化学习（RL）** | 离线 RL、模型‑基 RL、RLHF、探索、元学习、多阶段游戏、自动驾驶决策 | 10, 12, 14, 19, 21, 23, 38, 41 |
| **图神经网络 & 图表示学习** | 图池化、图表示 probing、图结构决策 transformer、图神经网络不确定性 | 7, 10, 17, 22 |
| **隐私、安全、鲁棒性** | 数据投毒、成员推断否认、去中心化学习鲁棒性、差分隐私、不可学习数据、私有回归、多任务隐私 | 3, 6, 15, 30, 44, 45, 32 |
| **资源受限 / 边缘部署** | 工业 IoT 异常检测、Kubernetes 自动伸缩、梯度‑自由剪枝、跨层适配（InCA） | 4, 5, 30, 24 |
| **因果推断 & 处方式决策** | 业务流程处方式监控、因果依赖图、因果生成模型、DR‑VIDAL | 1, 37, 34, 34 |
| **自监督与通用特征学习** | 掩码增广子空间 (MAST)、Flow‑Guided Density Ratio Learning (FDRL)、TR‑ACT、Transformer 对主题结构的学习 | 8, 9, 41, 40 |
| **不确定性量化 & 探索** | 轨迹不确定性、贝叶斯/概率 GNN、epistemic value estimation | 21, 22, 18 |
| **理论分析 / 统计学习** | 过度拟合（benign overfitting）、等价网络隐式偏置、价值展开收益递减、样本复杂度、对称网络的隐式偏差 | 26, 33, 18, 43, 20 |
| **多模态 / 混合建模** | 多视角核矩阵分解（AD）、深度混合模型（卫星影像+需求），可解释的混合潜空间 | 27, 36 |
| **拓扑 / 形状分析** | 基于同调的记忆模型、拓扑分类器（脑状态） | 35, 39 |
| **生成模型加速 & 优化** | 采样效率提升（TRACT）、零阶排序优化（ZO‑RankSGD） | 41, 11 |
| **模式挖掘 / 聚类** | 粒度模糊聚类、CubeScope 高阶张量流挖掘 | 2, 13 |

---

## 2. 代表性工作详细解读

### 2.1 强化学习与决策模型

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|------|----------|----------|-----------|
| **10** | *Graph Decision Transformer* | 将离线 RL 中的序列建模提升为 **因果图** 表示，显式捕获跨概念依赖。 | 引入 **Graph Transformer** + 可选的视觉序列 Transformer，提升长期依赖学习。 | 在 Atari 与 OpenAI Gym 图像基准上匹配或超越 SOTA。 |
| **12** | *Curiosity CEM* | 在模型‑基 RL 中加入 **好奇心驱动的奖励**，使 CEM 规划既考虑外部收益也考虑探索价值。 | 通过 **state‑action Q** 累计实现内外奖励的统一最大化，配合 **对比学习** 获得紧凑潜表示。 | 在 DeepMind Control 套件的视觉连续控制任务上显著提升样本效率。 |
| **14** | *Environment Transformer* | 将 **Transformer** 直接用于环境动力学建模，统一捕获 aleatoric 与 epistemic 不确定性（后者作为可学习噪声参数）。 | 采用 **注意力序列建模** 替代传统 ensemble NN，显著降低计算成本。 | 与 **Conservative Q‑Learning** 结合后，在多个离线 RL 基准上达或超越 SOTA。 |
| **19** | *Structured State Space Models for In‑Context RL* | 将 **S4（结构化状态空间）** 加速的长序列模型用于 RL，支持 **并行初始化/重置**，克服 RNN 的串行瓶颈。 | 通过 **并行化隐藏状态**，在部分可观测环境中超越 RNN，且比 Transformer 快 5×。 | 在 meta‑learning 连续控制任务（随机投影的观测/动作）上表现强劲，具备 OOD 泛化。 |
| **21** | *Exploration via Epistemic Value Estimation (EVE)* | 为探索提供 **后验参数分布**，可直接从神经网络中高效计算 **epistemic** 不确定性。 | 将 **贝叶斯后验** 与 **Q‑Learning** 结合，形成 EVE‑Q，兼容深度函数逼近。 | 在多项硬探索基准（如 Montezuma’s Revenge）中实现竞争性能。 |
| **23** | *Mastering Strategy Card Game …* | 端到端的两阶段卡牌游戏策略学习，结合 **Optimistic Smooth Fictitious Play** 求解两玩家纳什均衡。 | 解决不同阶段 **状态/动作空间截然不同** 的难题，提出 **多阶段策略网络**。 | 在 COG2022 比赛夺得双冠，验证方法的实战有效性。 |
| **38** | *Deep Occupancy‑Predictive Representations for Autonomous Driving* | 学习 **占用概率地图** 作为任务相关特征，构建 **图‑结构编码器** 以适配任意道路网络。 | 通过 **map‑aware graph** 抽象，提升 RL 代理在城市交通场景中的决策性能。 | 与基线相比在城市交通模拟中显著提升下游 RL 任务成功率。 |
| **41** | *TRACT* | 将 **Transitive Closure Time‑Distillation** 融入 **去噪扩散模型**，在单步生成时实现极低 FID。 | 在保持同一网络结构下，以 **一次前向传播** 代替多次迭代，提升采样速度 2–3 倍。 | 在 ImageNet‑64、CIFAR‑10 达到 7.4 / 3.8 的 SOTA 单步 DDIM 分数。 |

#### 趋势解读
- **因果图／结构化序列** 正在成为离线 RL 与决策 transformer 的新主流；传统的纯序列 transformer 逐渐被 **图‑Transformer**、**S4** 等能显式建模依赖关系的结构所取代。  
- **探索激励** 从基于置信上限 (UCB) 向 **epistemic value** 与 **好奇心奖励** 双向融合演进，提升在高维视觉任务中的探索效率。  
- **模型‑基 RL 的不确定性建模** 从 **ensemble** 迁移到 **Transformer** 与 **贝叶斯后验**，显著降低资源消耗并提升长滚动误差鲁棒性。  

---

### 2.2 图神经网络与图表示学习

| 编号 | 题目 | 关键贡献 | 方法要点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **7** | *MPool: Motif‑Based Graph Pooling* | 首次在 **图池化** 中引入 **Motif（子结构）** 作为高阶拓扑信息。 | 两路并行：① 基于 **Motif 邻接** 的节点选择；② 基于 **Motif 谱聚类** 的块聚合；最终融合。 | 8 个图分类基准均优于现有池化方法。 |
| **10** | *Graph Decision Transformer* | 前文已述，使用 **因果图** 视角处理离线 RL 中的图结构。 | 通过 **graph transformer** 捕获跨节点关系，兼容视觉序列。 | Atari、Gym 图像基准。 |
| **17** | *Probing Graph Representations* | 首次对 **GNN**、**Graph Transformer**、**Message Passing** 等表示进行 **Probe** 分析，量化化学信息捕获程度。 | 对比 **skip connections、virtual nodes** 等设计对化学属性的影响。 | 分子数据集实验表明 **Transformer** 捕获更丰富的化学特征。 |
| **22** | *Uncertainty Quantification of Spatiotemporal Travel Demand with Probabilistic GNN* | 在 **GNN** 中引入 **概率分布假设（截断高斯、Laplace）**，实现 **时空需求不确定性** 量化。 | 区分 **确定性模块** 与 **概率模块**，在 **COVID 前后** 的需求变化上保持稳健。 | 芝加哥公共交通/共享出行需求预测实验。 |

#### 趋势解读
- **高阶结构（Motif）** 正逐渐被视为提升图池化与表示学习的关键，突破了传统仅靠 1‑hop 邻居的局限。  
- **不确定性建模** 与 **概率图网络** 结合，为城市交通、药物发现等时空预测任务提供了更可靠的风险评估。  
- **Probe 框架**（类似于 NLP 中的 probing）正在成为评估图模型“到底学到了什么”的标准方法，帮助研究者定位模型设计对特定领域知识的捕获程度。

---

### 2.3 隐私、数据安全与鲁棒学习

| 编号 | 题目 | 主要创新 | 方法细节 | 关键实验 |
|------|------|----------|----------|----------|
| **3** | *Exploring the Limits of Model‑Targeted Indiscriminate Data Poisoning Attacks* | 引入 **model poisoning reachability** 与 **阈值相变** 理论，解释 **poisoning ratio** 必须跨越的临界点。 | 基于 **Gradient Canceling** 改进，利用 **参数级目标** 进行攻击。 | 在多模型、多数据集上显著提升攻击成功率，验证相变阈值可预测。 |
| **6** | *Can Membership Inferencing be Refuted?* | 提出 **repudiation proof**，让模型所有者在 **成员推断攻击** 后提供可验证的“此样本未被训练”证明。 | 构造 **反证算法** 对所有训练样本生成证明；在 MNIST、CIFAR‑10 上实现。 | 实验显示可在不牺牲模型性能的情况下抵消 MI 攻击的可信度。 |
| **15** | *Can Decentralized Learning be more robust than Federated Learning?* | 设计 **两类新型拜占庭攻击**，展示在 **去中心化学习（DL）** 环境下攻击者可强行控制模型或剔除用户。 | 对比 **Self‑Centered Clipping**（DL SOTA） 的鲁棒性，证明 **DL** 在最坏情况永远劣于 **FL**。 | 实验证明攻击成功率高，提出对 DL 安全性的警示。 |
| **30** | *Gradient‑Free Structured Pruning with Unlabeled Data* | 完全 **无标签**、**梯度自由** 的结构化剪枝方案，仅依赖 **预训练权重 + 未标记数据**。 | 基于 **权重统计 + 层级重要度评分**，在几分钟内完成 40% FLOPs 削减。 | 在 GLUE/SQuAD 上对 BERT‑BASE、DistilBERT 进行评估，精度下降 < 4%。 |
| **44** | *Amplitude‑Varying Perturbation for Balancing Privacy and Utility in Federated Learning* | 提出 **时间可变噪声幅度**（几何级数）以在 **DP‑FL** 中平衡隐私/效用。 | 解析噪声幅度与全局聚合次数、$(\epsilon,\delta)$ 的关系，在线调整防止过早收敛。 | 四个公开数据集实验表明相较于恒定高斯噪声，收敛更快且精度提升。 |
| **45** | *CUDA: Convolution‑based Unlearnable Datasets* | 通过 **类内卷积过滤**（使用私钥随机滤波器）生成 **不可学习数据**，对抗常规 ERM、对抗训练、迁移学习均有效。 | 理论证明对高斯混合数据的 Bayes 分类器产生显著性能下降；实验覆盖 ResNet‑18、ViT、EfficientNet 等。 | 在 ImageNet‑100 上，ER M 只剩 8.96% 准确率，且只需对部分样本进行扰动即有效。 |
| **32** | *PRIMO: Private Regression in Multiple Outcomes* | 针对 **多任务回归** 场景设计 **私人回归** 框架，避免 $ \sqrt{l}$ 的误差放大（$l$ 为任务数）。 | 结合 **足够统计量扰动 (SSP)** 与 **几何投影**，当任务数大时误差不随 $l$ 增长。 | 在基因组风险预测多表型实验
