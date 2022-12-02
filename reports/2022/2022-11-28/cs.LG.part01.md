# 2022-11-28 · cs.LG · Part 1/1

> 论文数：66 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑11‑28 cs.LG 每日研究动态报告**  
（共 66 篇论文，全部基于摘要原文撰写，未加入任何推测）

---

## Ⅰ 整体概览

本日的 cs.LG 版块呈现出 **四大研究热点**：

| 热点 | 关键技术/关键词 | 代表性论文（序号） |
|------|----------------|-------------------|
| **强化学习（RL）及其变体** | 约束 RL、离线 RL、元学习、策略加速、量化约束、层次 RL、稀疏奖励、离散‑连续控制、RL 与因果推断 | 1、4、5、9、17、21、23、27、34、35、38、42、45、47、51、61 |
| **图神经网络（GNN）与图结构学习** | 过拟合缓解、层式推理、异常检测、图结构搜索、稀疏子网、曲率重连、图核、无权重训练等 | 11、12、15、16、18、19、29、30、31、32、33、39、55、60 |
| **联邦学习 / 分布式学习** | 个人化 FL、跨域迁移、隐私保护、能源/碳排放评估、异构数据、无标签数据 | 24、25、31、36、40、41、46、48、59 |
| **机器学习中的优化与可解释性** | 稀疏回归树、动态规划、超参数优化、时间序列、决策生成、生成模型对齐、模型鲁棒性、算法可解释性 | 2、3、6、7、8、10、13、14、20、22、26、28、44、49、54、56、57、58、62、63、64、65、66 |

其余论文聚焦 **数据驱动的设计、因果学习、资源分配、金融预测、医学与健康等应用**，体现了机器学习方法向实际领域渗透的趋势。

以下为 **每篇论文的核心贡献、方法特点、实验任务/数据集** 的详细归纳，按上述四大热点进行分组。为方便阅读，摘要中的专有名词、模型、数据集均保留原英文。

---

## Ⅱ 强化学习（RL）及相关变体

| 序号 | 标题 | 核心贡献 & 方法 | 实验场景 / 评估 |
|------|------|----------------|----------------|
| **[1] QLAMMP** | 提出 **QLAMMP**（Q‑Learning Agent for Market Making Protocols），在 AMM（Automated Market Maker）中学习 **最优手续费率** 与 **杠杆系数**，在多种市场波动情形下显著优于固定费率的静态 DEX。 | 通过离线模拟的多市场条件验证，费用收益 consistently 超过基准。 |
| **[4] AcceRL** | 构建 **AcceRL**：将 **神经网络压缩**（如剪枝、量化）嵌入强化学习的 **Actor‑Learner‑Compressor‑Corrector‑Monitor** 五组件框架，实现 **并行经验采集** 与 **Off‑Policy 纠正**（V‑trace、Retrace）。 | 在 OpenAI gym 环境中，Actor 计算时间 加速 2‑4.13×，整体训练时间下降 29.8‑40.3%。 |
| **[5] Quantile Constrained RL (QCRL)** | 首次把 **分位数（quantile）约束** 引入约束 RL，为 **累计成本的 outage 概率** 提供必要且充分的理论保障；提出 **QCPO**（Quantile Constrained Policy Optimization），并结合 **LDP**（Large Deviation Principle）估计分位数与尾概率。 | 在标准约束 RL 基准上演示满足 outage 概率约束的学习效果。 |
| **[9] State‑Aware Proximal Pessimism (SA‑PP)** | 通过 **discounted stationary state distribution ratios**（使用 **DualDICE** 估计）对 **行为正则化** 进行状态级别调节，实现**状态感知的悲观**；基于此提出 **SA‑CQL**（State‑Aware Conservative Q‑Learning）。 | 在 offline RL 基准（如 D4RL）上取得最高平均回报，显著优于传统 CQL。 |
| **[17] Offline Q‑Learning on Diverse Multi‑Task Data** | 重新审视离线 Q‑learning 的 **网络深度、分布式 backup、特征归一化**，在 **40 游戏的 Atari 多任务** 数据上训练 **80M 参数 ResNet**，实现 **接近人类** 的表现，且在 **只含 400M 低质量转移数据** 的情况下仍能超越基于回报的监督方法。 | 对 40 种 Atari 游戏的离线学习进行规模化实验，展示了跨任务的表示学习和快速迁移能力。 |
| **[21] Continuous Episodic Control (CEC)** | 将 **非参数 episodic memory** 扩展至 **连续动作空间**，实现 **Continuous Episodic Control**；在稀疏奖励的连续控制环境中学习速度快于最新 model‑free 与 memory‑augmented RL。 | 在多个连续控制基准（如 MuJoCo）上比较学习曲线。 |
| **[23] CIM** | 设计 **Constrained Intrinsic Motivation**：利用任务先验构造 **约束的内在奖励**，并通过 **拉格朗日乘子** 在 **最大化内外目标的同时** 动态平衡；对比传统 **加法式** 内在奖励，显著提升稀疏奖励连续控制的样本效率。 | 在多个稀疏奖励连续控制任务上取得 SOTA 表现。 |
| **[27] MEM (Multi‑view Exploration Maximization)** | 首个将 **多视角表示学习** 与 **基于熵的内在奖励** 结合的框架；先用 **视角分离网络** 抽取共享 & 特定信息，再通过 **熵最大化** 生成探究奖励，提升 **样本效率** 与 **跨任务泛化**。 | 在 DeepMind Control Suite 与 Procgen 游戏中实现显著提升。 |
| **[34] Causal Deep RL with Observational Data** | 采用因果推断 **重要度重新加权 / 重抽样** 来 **去除混淆变量** 对离线数据的偏置，兼容 **SAC、DQN** 等模型；提供理论保证并在实验中验证去混淆的效果。 | 在常用离线 RL 基准上对比去混淆前后的性能提升。 |
| **[35] Hypernetworks for Zero‑shot Transfer** | 训练 **hypernetwork** 来映射 **任务描述（MDP 参数）** → **近 optimal value‑function / policy**，使用 **TD‑based 目标** 与一组近最优解做监督，实现 **零样本迁移**。 | 在 DeepMind Control Suite 的连续控制任务中，零样本表现显著优于多任务/元学习基线。 |
| **[38] Beyond CAGE** | 在 **CAGE 2.0** 网络防御挑战中，基于 **PPO** 构建 **层次 RL、动作掩码、定制训练、ensemble** 四套方案；**ensemble** 取得第二名；评估 **对未知网络 / 攻击策略的泛化**，表现随环境变化而下降。 | CAGE 2.0 公开赛成绩与跨域实验。 |
| **[42] Inapplicable Actions Learning** | 将 **STRIPS 前提**（不可行动作）体系化为 RL 的 **可学习部分**；提出 **partial action model** 与 **policy** 联合学习框架，并在 **转移学习** 场景中复用已学前提，提升样本效率。 | 在若干离散与连续环境中证明显著加速。 |
| **[45] Shared Individual Trajectories (SIT)** | 针对 **offline multi‑agent RL**，采用 **注意力式奖励分解** 与 **GAT‑critic**，在离线数据中 **优先重放** 高质量的 **单体轨迹**，并让不同智能体共享好的轨迹。 | 在 StarCraft II、Multi‑agent Particle、Multi‑agent MuJoCo 环境中明显提升。 |
| **[47] Decision‑Making via Conditional Generative Modeling** | 把 **policy** 视为 **return‑conditional diffusion model**，直接生成动作序列，摆脱 DP 与价值迭代；进一步加入 **约束 / 技能** 作为条件，实现 **多约束/技能组合**。 | 在离线 RL 标准基准上超越现有离线 RL 方法。 |
| **[51] Malign Overfitting** | 理论证明 **插值学习规则** 不能满足 **不变性**（公平、鲁棒），并提出 **非插值、可证不变** 的算法；在 **Waterbirds** 数据集上实证。 | 主要是理论分析与小规模实验验证。 |
| **[61] Provably Efficient RL in Leader‑Follower MDP** | 为 **双智能体（leader‑follower）线性 MDP** 设计 **model‑free** 算法，改进 **LSVI‑UCB**，使用 **soft‑max** 代替 greedy；得到 **\tilde{O}(√{d^3 H^3 T})** 次 regret，首次处理 **非 myopic follower**。 | 在线性 MDP 基准上提供理论与实验验证。 |

### 关键趋势

1. **约束与安全**：分位数约束（[5]），状态感知悲观（[9]），因果去混淆（[34]）等，显示 RL 正在从「最大化回报」向「满足可靠性/安全约束」演进。  
2. **离线/大规模学习**：从 **离线 Q‑learning 的容量扩展**（[17]）到 **多任务数据共享**（[45]），以及 **离线 MARL**（[45]）的新范式，凸显数据规模化与跨任务泛化的重要性。  
3. **元学习/零样本迁移**：**Hypernetworks**（[35]）和 **Conditional Diffusion**（[47]）展示了 **任务描述驱动的零样本策略生成**，为 RL 向更高效的快速调适迈进。  
4. **以因果/结构信息提升离线学习**：**Causal DRL**（[34]）与 **Inapplicable Actions**（[42]）将 **显式结构 prior**（因果图、动作前提）植入学习过程，提升样本利用率。  
5. **计算加速**：**AcceRL**（[4]）通过 **网络压缩** 大幅降低 actor 计算，表明 **硬件感知的 RL 框架** 正在成为实际部署的关键。

---

## III 图神经网络（GNN）与图结构学习

| 序号 | 标题 | 核心贡献 & 方法 | 实验/数据 |
|------|------|----------------|----------|
| **[11] Mitigating Overfitting in GNNs** | 基于 **特征 & 超平面扰动**（翻转特征 + 翻转超平面）进行 **数据增强**，针对特征稀疏导致的维度过拟合问题，提升节点分类 **相对 46.5%**。 | 多个真实图数据集。 |
| **[12] DGI** | 开发 **Deep Graph Inference** 系统，自动把训练代码转为 **层式推理**，支持 **out‑of‑core** 大图，速度提升 **> 1,000×**。 | 各类公开图数据，对比手工层式实现。 |
| **[15] LoNe Sampler** | 提出 **Local Neighborhood Sampling** 系列离散节点嵌入算法，提供 **理论分析** 与 **近似显式向量映射**（避免 Gram 矩阵），兼具 **可解释性、可扩展性**。 | 基准图数据集实验验证。 |
| **[16] Interval Quasimetric Embedding (IQE)** | 为 **asymmetrical distance（quasimetric）学习** 设计 **四大属性** 并提出 **IQE**，在三类任务上实现更好 **近似、泛化、效率**。 | 对比已有 quasimetric 方法的实验。 |
| **[18] Data‑driven Multinomial Random Forest (DMRF)** | 将 **随机森林** 的 **弱一致性** 证明升级为 **强一致性（概率 1）**，保持 **BreimanRF** 相同复杂度，实验显示在 **分类** 上常优于 BreimanRF。 | 多个分类/回归基准。 |
| **[19] GraphPNAS** | 将 **NAS** 视为 **图生成分布学习**，使用 **GNN‑based graph generator** 学习 **良好网络的分布**（而非单点），通过 **RL** 训练生成器，提升 **RandWire、ENAS、NAS‑Bench‑101/201** 上的性能。 | 与 RNN 生成器、随机搜索对比。 |
| **[29] ARISE** | 在 **属性网络** 中加入 **子结构感知**：使用 **region proposal** 检测高密度子结构，再用 **节点对相似度** 估计拓扑异常，配合 **图对比学习** 捕捉属性异常。 | 多个属性网络异常检测基准，AUC / AUPRC 提升显著。 |
| **[30] Establishment of Neural Networks Robust to Label Noise** | 提出 **转移矩阵估计器** 评估其对 **LeNet / AlexNet** 在 **FashionMNIST** 上的噪声鲁棒性；受限于计算资源，未充分调参。 | 主要是方法验证而非强实验。 |
| **[31] Flow** | 在 **Federated Learning** 中实现 **Per‑instance personalization**：学习 **路由网络** 决定每条样本是使用 **全局模型** 还是 **本地模型**，实现 **无状态** 个人化。 | 在 StackOverflow、Reddit、EMNIST 上显著提升准确率。 |
| **[32] Transductive Kernels for Gaussian Processes on Graphs** | 通过 **双 Hilbert 空间正则化** 设计 **Transductive Graph Kernel**，可在 **少样本** 场景下提升半监督学习效果，并提供 **图拉普拉斯多项式** 的灵活实现。 | 合成数据与多种同质/异质图的半监督分类实验。 |
| **[33] You Can Have Better GNNs by Not Training Weights at All** | 发现 **未训练的稀疏子网络**（通过 **Lottery Ticket** 思路）在 **初始化** 即可匹配 **全训练密集 GNN**，并显著缓解 **over‑smoothing**，提升 **OOD 检测、鲁棒性**。 | 各种 GNN 架构、OGB 数据集实验。 |
| **[39] Graph Neural Networks for Breast Cancer Data Integration** | 构造 **癌症多模态图**（患者‑基因‑临床），使用 **无监督 GNN / VGAE / DGI** 生成低维嵌入，再进行 **亚型分类**；在 METABRIC 与合成数据上展示 **同质性水平对表现的影响**。 | 真实 METABRIC 数据集（13‑80% 准确率）与合成数据。 |
| **[55] Confidence‑Aware GNN for Reliability Assessment Commitments** | 提出 **RACLearn**：GNN 预测 **发电机提交** 与 **线路约束**，同时输出 **置信度**，选取高置信度子集做 **可行性修复** 并用于 **MISO 大规模 RAC** 优化，加速 2‑4 倍，几乎无质量损失。 | 大规模电网（8965 线路、670
