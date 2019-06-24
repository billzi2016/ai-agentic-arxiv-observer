# 2019-06-19 · cs.LG · Part 1/1

> 论文数：47 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2019‑06‑19  cs.LG（机器学习）每日研究动态报告**  
（共 47 篇论文，按研究主题归类、逐篇概述核心贡献，并提炼出近期的热点趋势）

---

## Ⅰ 热点方向概览

| 方向 | 代表性工作 | 关键技术/概念 |
|------|------------|--------------|
| **公平与偏差消除** | GANsan、Adversarial Representation Learning、Variational Fair Clustering、Inherent Tradeoffs in Learning Fair Representations | 生成式对抗网络（Cycle‑GAN）本地去偏、对抗属性遮蔽、变分公平聚类、理论下界 + 统计公平‑精度权衡 |
| **对抗鲁棒性 & 安全** | Convergence of Adversarial Training、Global Adversarial Attacks、SemanticAdv、A Unified View on Differential Privacy & Robustness | 过参数网络的鲁棒收敛分析、全局对抗对（远离训练分布的对）示例、基于语义属性的“无限制”对抗、隐私‑鲁棒性等价性 |
| **内在动机 / 探索** | Survey & Empirical Study of Intrinsic Reward、Reward Prediction Error as Exploration Objective、Control‑What‑You‑Can, Intrinsically Motivated Task‑Planning、Adaptive TD/MC、Experience Replay Optimization | “学习量”作为内在奖励、利用 RPE 驱动探索、任务层面的惊奇驱动、状态‑依赖的 TD/MC 切换、自动学习回放策略 |
| **主动学习 & 批量采样** | Batch Active Learning via DPP、BatchBALD、Efficient Set‑Valued Prediction、Determinantal Point Processes, etc. | 基于 DPP 的多样性采样、信息增益的批量互信息近似、集合预测的效用最大化 |
| **神经架构搜索 (NAS) 与迁移** | XNAS、Transfer NAS、SwiftNet (GRAM) | 预测‑专家‑建议框架、Transformer 编码的搜索空间迁移、图传播元知识的细粒度搜索 |
| **表示学习 / 可解释性 / 生成模型** | LIA for GANs、Gen‑RKM、Disentangled Timbre‑Pitch VAE, Gaussian‑Mixture VAE、Functional Neural Process、Disentangling Feature & Lazy Training、TAPE (蛋白质向量) | 逆向可编码 GAN、核机‑共享子空间生成、分离音色‑音高、函数式神经过程、宽度极限下的特征/懒惰训练、蛋白质自监督嵌入 |
| **图模型、聚类与多视图学习** | Gaussian Graphical Interaction Model、Constrained Bilinear Factorization MSC、Variational Fair Clustering | 有向高斯图、双线性因子约束、KL‑公平聚类正则 |
| **强化学习理论与变体** | Restless Multi‑Armed Bandits, Adaptive Sequencing Rules、Wasserstein Adversarial Imitation Learning、Model‑Based Policy Optimization、Calibrated Model‑Based RL | 对手臂序列的对数后悔、OT‑视角的模仿学习、短期模型 roll‑out、预测不确定性校准 |
| **模型压缩、效率提升** | Joint Regularization on Activations & Weights (JPnet)、BinaryDenseNet、Scalable & DP Distributed Aggregation、Safe & Near‑Optimal MPC via Primal‑Dual NN、Voltage Prediction with Partial Smart‑Meter Data | 同时稀疏权重‑激活、极简二值网络、Shuffle‑model DP 聚合、显式 MPC 证书、稀疏感知的电压预测 |
| **跨学科理论与应用** | Physics Discovery from Data (SINDy)、Unsupervised State Representation Learning in Atari、Steinhaus Filtration & Stable Paths、Provable Gradient Variance Guarantees | 自动化物理律发现、互信息驱动的 Atari 状态嵌入、拓扑数据分析的稳路径、变分推断梯度方差上界 |

> **总体趋势**：公平/隐私、对抗鲁棒、内在动机、以及 **端到端可解释/可迁移** 的模型设计正成为热点；在方法层面，**生成式对抗框架、信息论/最优传输视角、以及宽度极限分析** 被频繁引用；工业落地（高效推理、分布式隐私聚合、医学/电网等）继续快速渗透。

---

## Ⅱ  代表性方向深度解析

### 1️⃣ 公平与偏差消除

| 论文 | 主要贡献 | 方法亮点 | 实验/验证 |
|------|----------|----------|-----------|
| **Adversarial training approach for local data debiasing**（GANsan） | 提出 **GANsan**：在原始数据空间直接去除敏感属性及其关联，保留可解释性。| 受 **Cycle‑GAN** 启发，仅修改非敏感特征；可本地（个人）在发布前实时清洗。| 在真实数据集上展示了公平‑效用的可调 trade‑off。 |
| **Trade‑offs and Guarantees of Adversarial Representation Learning for Information Obfuscation** | 通过 **min‑max** 对抗学习框架，对属性信息进行最坏情况保护，给出 **信息论下界** 解释公平‑准确度的根本权衡。| 将属性遮蔽形式化为 **属性隐匿的对抗学习**，并给出 **推断保证**（worst‑case）。| 两个真实数据集实验验证了理论下界，证明对抗学习在准确度‑信息泄露上表现最佳。 |
| **Variational Fair Clustering** | 将 **KL‑公平正则** 融入任意聚类目标（原型或图式），并给出 **紧上界** 供联合优化。| 使用 **凹凸分解 + Lipschitz 梯度 + Pinsker 不等式**，实现 **分布式、可扩展** 的迭代更新；无需谱分解。| 在多套公平聚类基准上实现了在公平性与聚类质量之间的显著平衡。 |
| **Inherent Tradeoffs in Learning Fair Representations** | 给出 **统计学不可能性**：在基准率不同的群体中，满足统计平等必然导致某一群体的大误差。| 提供 **下界**（组误差之和）并通过 **TV‑Barycenter** 线性规划求解近似最优公平‑准确度。| 实验验证下界紧致，并展示在多值受保护属性情形下的计算方法。 |

**科普解读**：这些工作共同探讨“在不泄露性别、种族等敏感信息的前提下，机器学习还能保持多高的预测准确度”。从 **生成式对抗网络**、**对抗优化**、到 **变分公平正则**，研究者提供了 **算法层面**（如何训练）和 **理论层面**（公平‑准确度不可兼得的下界）两条路线。

---

### 2️⃣ 对抗鲁棒性与安全

| 论文 | 核心贡献 | 新颖点 | 实验要点 |
|------|----------|--------|----------|
| **Convergence of Adversarial Training in Overparametrized Neural Networks** | 证明在 **NTK** 框架下，针对 **ℓ∞‑攻击** 的对抗训练收敛到 **ε‑最优** 的鲁棒解；说明 **更宽的网络** 更易实现鲁棒插值。| 结合 **神经切线核** 与 **在线学习** 的分析技巧；给出 **模型容量需求** 的理论解释。| 用多种数据集验证更宽网络的鲁棒提升。 |
| **Global Adversarial Attacks for Assessing Deep Learning Robustness** | 定义 **全局对抗示例对**（两张相近却被模型给出不同标签），并提出两大 **全局攻击** 方法，能够在训练/测试分布之外生成对抗。| 对比 **局部**（PGD）攻击，展示即使经强局部对抗训练的模型也会被全局攻击突破。| 实验证明 **PGD‑trained** 网络仍易受全局对抗，呼吁更全面的鲁棒评估。 |
| **SemanticAdv: Generating Adversarial Examples via Attribute‑conditional Image Editing** | 通过 **属性条件编辑**（如发型、表情）生成 **无限制对抗**，不依赖 Lp‑扰动；攻击目标包括 **人脸验证、关键点检测、黑盒云服务**。| 使用 **可解耦语义因子**（如 StyleGAN）实现精细的语义修改；迁移至 **街景**。| 在 Azure 人脸 API 等真实黑盒服务上取得高成功率，验证了 **语义层攻击** 的危害。 |
| **A unified view on differential privacy and robustness to adversarial examples** | 通过 **Renyi divergence** 将 **差分隐私** 与 **对抗鲁棒性** 抽象为同一概率映射框架，指出两者可相互迁移工具。| 把 **随机化映射** 与 **鲁棒性定义** 用同一数学语言统一，提供 **跨域方法** 的理论依据。| 归纳已有 DP 与鲁棒性结果，提出未来方向。 |

**科普角度**：传统的对抗攻击只在**局部噪声**范围内扰动图片，而这些工作展示了两类更具挑战性的攻击——**全局**（在训练分布外）和**语义层**（改变物体属性而非像素噪声）。同时，理论上**对抗训练的收敛**与**模型宽度**的关系被正式证明，为构建更安全的模型提供了数学依据。

---

### 3️⃣ 内在动机、探索与经验回放

| 论文 | 目标/问题 | 方法核心 | 关键实验 |
|------|-----------|----------|----------|
| **Adapting Behaviour via Intrinsic Reward: A Survey and Empirical Study** | 系统性评估 **内在奖励** 在稀疏或缺失环境奖励时的表现。 | 在 **多臂带奖励的并行学习** 测试床中，对 **14 种内在奖励**（RL 与主动学习）进行比较；提出 **自省学习者**（学习率随学习进度调节）。| 实验证明 **基于学习量的内在奖励** 在大多数设置下产生最有用的行为。 |
| **Reward Prediction Error as an Exploration Objective in Deep RL**（QXplore） | 在 **奖励稀疏且与新状态不相关** 的任务中，传统新颖度奖励失效。 | 把 **RPE（奖励预测误差）** 设为探索目标，利用 **Q‑函数 TD‑误差** 来驱动采样。| 在 MuJoCo、Atari 上均超过基于新颖度的基线，尤其在目标导向任务表现显著。 |
| **Control What You Can: Intrinsically Motivated Task‑Planning Agent** | 让智能体从 **零经验** 学会快速控制可操作对象。 | 基于 **惊奇（surprise）驱动的任务图搜索**，结合 **概率路标** 与 **搜索资源分配**。| 在合成与机器人操作环境中显示出更低样本复杂度与更高成功率。 |
| **Adaptive Temporal‑Difference Learning for Policy Evaluation with Per‑State Uncertainty Estimates** | TD 与 MC 的偏差‑方差权衡在不同状态下不一致。 | 通过 **每状态置信区间** 检测 TD 偏差，主动 **在高置信区间切换至 MC**；实现 **状态自适应的 TD/MC**。| 在多种策略评估任务中接近事后最佳混合方法的表现。 |
| **Experience Replay Optimization** | 传统经验回放要么均匀，要么基于经验价值的手工规则。 | **双策略交替学习**：学习 **Replay Policy** 以挑选最有价值的经验，同时更新 **Agent Policy**。| 在多种连续控制基准上提升了离线 RL 的最终回报。 |

**科普说明**：当环境奖励稀少时，学习者需要 **自我激励**（intrinsic motivation），类似人类在探索未知时会感到“好奇”。这些工作提供了 **量化好奇心**（学习进度、奖励预测误差）的方法，并展示了 **自动调节**（TD/MC 切换、经验回放）如何让学习更高效。

---

### 4️⃣ 主动学习、批量采样与集合预测

| 论文 | 问题 | 方法 | 成果 |
|------|------|------|------|
| **Batch Active Learning Using Determinantal Point Processes** | 批量主动学习需同时满足 **样本质量** 与 **多样性**，且计算代价高。 | 用 **Determinantal Point Processes (DPP)** 产生 **高多样性** 的批次；提出 **近似模式** 与 **迭代贪心** 两套算法并给出近似保证。| 在多个数据集上超越现有批量基线，证明 DPP 能有效平衡信息量与冗余。 |
| **BatchBALD: Efficient and Diverse Batch Acquisition for Deep Bayesian Active Learning** | 传统批量采集忽视 **样本间信息互依**，导致冗余。 | 近似 **批量互信息（mutual information）**，提供 **可贪心线性时间** 的近似算法。| 在标准主动学习基准实现 **SOTA**，显著提升数据利用率。 |
| **Efficient Set‑Valued Prediction in Multi‑Class Classification** |
