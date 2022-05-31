# 2022-05-27 · cs.LG · Part 1/1

> 论文数：99 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑05‑27   cs.LG（机器学习）每日研究动态报告**  

> 本报告基于当天 arXiv（cs.LG）共 99 篇论文的标题与摘要，严格依据原文信息撰写，未进行任何捏造或推断。为帮助非专业读者快速把握前沿进展，报告在保留所有专有名词、模型/数据集名称的同时，对每篇工作进行了**核心贡献、方法要点、实验场景与主要结论**的逐条概括，并在同一方向中先归纳共性，再指出各篇的差异与亮点。  

---  

## Ⅰ. 热点方向概览  

| 方向 | 代表性子主题 | 关键技术/模型 | 关注点 |
|------|---------------|--------------|--------|
| **安全/保守学习** | - 安全约束的多臂赌博<br>- 对抗鲁棒性 | Safety‑aware Changepoint Detection、EvenNet、Decision‑stump ensembles、(De‑)Randomized Smoothing、Sharpness‑Aware Training for Free | 在保证安全/鲁棒的同时不牺牲学习效率 |
| **联邦学习（FL）** | - 传统 FedAvg 与细调<br>- 注意力式模型聚合<br>- 异构数据、半监督、采样策略、控制理论 | FedAvg with Fine‑Tuning、FedFormer、AsyncFedED、ProtoFSSL、DELTA、FedControl、Targeted Adaptive Design | 隐私保护、通信效率、异构数据表征学习、算法收敛 |
| **图神经网络（GNN）** | - 超越同质性（heterophily）<br>- 稳健性、解释性、对抗<br>- 高阶依赖、图对抗生成 | ES‑GNN、EvenNet、Personalized PageRank GAT、Deep Ensembles for Graphs、Bayesian Robust Graph Contrastive Learning、Hypo‑Elliptic Diffusions、Graph Anomaly Detection、Spurious Explanation Mitigation | 结构多样性、鲁棒性、可解释性、复杂依赖 |
| **强化学习（RL）** | - 离线RL不确定性估计<br>- 多智能体联邦RL<br>- 采样复杂性、控制硬件、局部动态分离 | MSG、FedFormer、Iso‑Dream、Deep Q‑Networks for Wizard、Deep Reinforcement Learning for Cognitive Radios、RL with Side Information, etc. | 安全探索、样本效率、跨任务迁移、对抗与可解释 |
| **生成模型 / 扩散** | - 非线性扩散、最大似然训练<br>- 蛋白质序列预测、时序生成 | Implicit Nonlinear Diffusion Model (INDM)、Tranception、COSCI‑GAN、Normalizing Flow for Intraday Electricity Prices | 逼近真实分布、提升样本质量、跨域适用 |
| **隐私保护 & 差分隐私** | - DP 机制的理论界限<br>- 高维审计、噪声 SGD、DP‑PCA、Blessing of Dimensionality | DP‑PCA、Privacy of Noisy SGD、Auditing DP with Kernel Rényi Divergence、A Blessing of Dimensionality in Membership Inference | 精细噪声注入、统计效率、DP 证明新技巧 |
| **优化理论 & 训练技巧** | - 结合优化视角的 Transformer、梯度方法通用界、随机梯度噪声、块坐标 Frank‑Wolfe、L‑B步骤自适应等 | Transformers from an Optimization Perspective、Generalization Bounds for Gradient Methods、Block‑coordinate Frank‑Wolfe for Semi‑Relaxed OT、Incorporating Barzilai‑Borwein Step Size, etc. | 解释模型可训练性、收敛速度、泛化界、计算复杂度 |
| **可解释性 / 公平性** | - 图模型解释、算法回溯、因果公平、对抗解释、解释型模型 | Towards Faithful Explanations for GNNs、Counterfactual Fairness with Partially Known Causal Graph、Don’t Explain Noise、Neural Basis Models, etc. | 解释的可信度、因果视角、用户感知、模型可调 |
| **统计学习 & 其他** | - 机器学习在医学影像、能源、统计因果、排序解释、硬件加速等 | Mandibular Canal DLS、Adaptive Random Forests on MCUs、Meta‑learning for Auxiliary Learning, etc. | 跨领域应用、系统实现、资源受限环境 |

> 下面将**逐篇**给出最核心的信息，按上述方向组织，方便读者快速定位感兴趣的工作。

---  

## Ⅱ. 详细论文梳理  

### 1. 安全/保守学习  
| # | 题目 | 核心贡献 | 方法亮点 | 实验/结论 |
|---|------|----------|----------|-----------|
| **1** | **Safety Aware Changepoint Detection for Piecewise i.i.d. Bandits** | 将 *安全约束*（累计奖励≥默认动作奖励的常数因子）引入分段 i.i.d. 多臂赌博；首次给出 **下界** 与 **上界** 皆匹配的 regret 结果。 | 两种 **主动自适应** 算法：能够在未知的变点数量与位置下检测变点并 **重启**；严格满足安全约束。 | 实验表明，安全感知算法的累计奖励几乎等价于不满足安全约束的最先进自适应算法。 |
| **36** | **EvenNet: Ignoring Odd‑Hop Neighbors Improves Robustness of Graph Neural Networks** | 从 **频谱** 角度提出只保留 **偶数跳邻居** 的图滤波器，理论证明其在同质/异质图上更稳健。 | 设计 **偶多项式图滤波**（Even polynomial）对应的 **spectral GNN**；无需额外计算开销。 | 在合成与真实数据集上，EvenNet 在抗结构攻击和跨同质/异质图的分类任务中均优于现有防御方法。 |
| **40** | **(De‑)Randomized Smoothing for Decision Stump Ensembles** | 对 **决策树 stump** 集成提供 **确定性** 证书（可同时处理数值与类别特征），并给出 **MLE‑optimal** 平滑训练方法。 | 利用 **动态规划** 精确计算随机化平滑后模型的输出概率，推出两种 **boosting** 方案提升证书鲁棒性。 | 在视觉与表格数据集上，证书的 **认证准确率** 明显高于之前的树模型方法。 |
| **66** | **Sharpness‑Aware Training for Free** (SAF) | 提出 **几乎零额外成本** 的锐度正则化方案，用 **KL‑散度** 量化模型在训练轨迹上的变化，从而逼近 **Flat Minimum**。 | 通过 **轨迹损失** 替代传统 SAM 中的两次前向/反向；无需额外梯度计算。 | 在 ImageNet 上获得与 SAM 相当甚至更好的泛化，同时保持基优化器的计算开销。 |
| **31** | **Why Robust Generalization in Deep Learning is Difficult: Perspective of Expressive Power** | 从 **表达能力** 给出理论解释：在二分类、数据线性可分的情况下，实现低 **鲁棒泛化误差** 需要 **指数级** 的网络规模（相对于数据维度），除非数据本身在低流形上。 | 通过 **VC 维** 与 **Nash 边界** 分析，给出上、下界及 **流形维度** 的依赖。 | 实验证明在高维、低流形数据上，网络规模增长对鲁棒性提升呈指数趋势。 |

### 2. 联邦学习（Federated Learning）  
| # | 题目 | 核心贡献 | 方法亮点 | 实验/结论 |
|---|------|----------|----------|-----------|
| **2** | **FedAvg with Fine Tuning: Local Updates Lead to Representation Learning** | 解释 **FedAvg** 在 **多任务线性表示** 环境下为何在少量微调后能 **很好迁移**。 | 形式化 **表示学习视角**：本地更新利用客户端分布多样性学习共享线性表示；给出 **迭代复杂度** 上界。 | 实验证明在异构图像分类任务中，FedAvg + 微调的表示学习能力显著优于基线。 |
| **3** | **FedFormer: Contextual Federation with Attention in Reinforcement Learning** | 将 **Transformer Attention** 引入 **多智能体联邦强化学习** 的模型聚合过程，实现 **情境感知的加权**。 | 用 **注意力** 根据每个智能体的环境状态与学习关系动态分配贡献；在 **Meta‑World** 环境实验中显著提升 Episodic Return。 | 对比传统 FedAvg 与单智能体 Soft Actor‑Critic，FedFormer 在扩大智能体池时仍能提升性能，而 FedAvg 却几乎不变。 |
| **20** | **AsyncFedED: Asynchronous Federated Learning with Euclidean Distance based Adaptive Weight Aggregation** | 首个 **基于模型时滞欧氏距离** 的权重聚合方案，兼顾 **本地训练轮数** 与 **模型陈旧度**。 | 在 **非凸** 损失下提供 **收敛证明**；实验在三种任务上显示收敛速度与精度均优于现有异步方法。 |
| **43** | **ProtoFSSL: Federated Semi‑Supervised Learning with Prototypical Networks** | 使用 **原型（prototype）** 进行知识共享，显著降低通信与计算成本；对 **未标记数据** 生成高质量 **伪标签**。 | 每轮 **轻量原型** 交换防止模型漂移；与基于权重共享的 FSSL 方法相比，实现 **更高精度** 与 **更低延迟**。 |
| **45** | **DELTA: Diverse Client Sampling for Fasting Federated Learning** | 提出 **无偏差且最优的** 客户端抽样策略，显式建模 **客户端多样性** 与 **本地方差**，最小化抽样方差。 | 理论证明 **最优无偏采样**，并给出实际可用的 **近似实现**；实验在合成与真实数据集上均提升收敛速率。 |
| **90** | **FedControl: When Control Theory Meets Federated Learning** | 将 **控制理论** 中的 **性能评估** 融入 FedAvg，依据本地学习效果对客户端贡献进行 **差分加权**。 | 在 IID 场景下显著提升分类准确率，超越传统 FedAvg。 |
| **95** | **Towards Communication‑Learning Trade‑off for Federated Learning at the Network Edge** | 针对 **边缘设备网络剪枝** 场景，联合 **剪枝比例** 与 **带宽分配** 优化 FL 的 **延迟‑精度** 权衡。 | 通过 **收敛速率** 分析得到闭式解；数值实验验证 **高剪枝率** 能降低通信开销但会牺牲一定精度。 |
| **11** | **Can Foundation Models Help Us Achieve Perfect Secrecy?** | 探索 **大语言模型的 in‑context learning** 能否在 **不设隐私参数** 的情况下提供 **完美保密（perfect secrecy）**。 | 在 6/7 隐私基准任务上，基于预训练模型的 **FOCUS** 方法与强基线持平且无需 DP 参数。 | 代码已开源。 |
| **94** | **NeuPSL: Neural Probabilistic Soft Logic** | 将 **神经网络** 与 **符号推理（Probabilistic Soft Logic）** 融合，形成 **能量‑基模型**，实现 **联合学习** 与 **推断**。 | 通过 **神经‑符号能量模型** 统一参数学习；在 **MNIST‑Addition** 与文献引用网络任务中提升 10%~30% 以上。 |

### 3. 图神经网络（GNN）及其变体  

| # | 题目 | 核心贡献 | 方法亮点 | 实验/结论 |
|---|------|----------|----------|-----------|
| **5** | **ES‑GNN: Generalizing Graph Neural Networks Beyond Homophily with Edge Splitting** | 动态 **边切分** 将图划分为 **任务相关** 与 **任务无关** 两子图，实现对 **异质/同质** 图的统一建模。 | 边划分通过 **学习** 完成，交替进行 **信息传播** 与 **边分割**；理论上视为 **图去噪** 的解。 | 在 11 个基准 + 1 人造数据集上表现领先，并提升对抗图鲁棒性、缓解过平滑。 |
| **36** | **EvenNet**（见安全学习章节） | 通过 **忽略奇数跳邻居** 的频谱滤波提升对 **同质/异质** 变化的鲁棒性。 |
| **55** | **Deep Ensembles for Graphs with Higher‑order Dependencies
