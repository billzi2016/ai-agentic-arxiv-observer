# 2021-11-29 · cs.LG · Part 1/1

> 论文数：54 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2021‑11‑29  cs.LG （机器学习）每日研究动态报告  
**共计 54 篇论文**（第 1/1 部分），本文按照主题聚类、提炼共性、再逐篇阐述核心贡献，力求让 **非专业读者** 也能把握每项技术的“到底是干啥的、有什么新意、能用在哪儿”。所有专有名词、模型/数据集名称均保留原文。

---

### Ⅰ. 热点方向概览

| 方向 | 代表性论文（编号） | 关键技术点 | 应用场景 |
|------|-------------------|------------|----------|
| **安全‑鲁棒‑隐私** | 2、28、45、41、54 | Influence Graph、Backdoor Gradient定位、差分隐私下的网络结构、联邦学习数据分布对公平/鲁棒性的影响 | 计算机视觉、自然语言、物联网、航空、金融等安全关键系统 |
| **联邦学习（FL） & 异构模型** | 5、7、25、54、41、48 | 参数显著性过滤、知识蒸馏软标签、低秩分解、异构模型聚合、隐私保护的时序数据 | AIoT、边缘设备、跨组织协作 |
| **强化学习（RL）与离线/在线策略评估** | 4、6、9、18、23、36 | 结合“gain+need”的经验回放、悲观模型选择、玩家中心的多玩家学习、鲁棒on‑policy采样、相似度函数（GSF）提升零‑shot 泛化、因果表示提升分布外鲁棒性 | 自动驾驶、游戏、机器人、交通调度 |
| **小样本/噪声数据学习** | 1、11、12、14 | Tsallis‑统计损失过滤噪声、主动搜索稀有交通标志、半空间自训练、二元压缩感知最小二乘解码 | 个人移动设备、自动驾驶、图像分类、二进制感知 |
| **公平、因果与不公平消除** | 3、8、21、30、54 | 安全‑ML 现状调查、边缘不公平优先级、部分标注组标签的伪标签、宏观变量信息瓶颈、数据分布对公平/鲁棒的冲击 | 安全关键系统、执法决策、机器学习模型审计 |
| **图神经网络（GNN）解释 / 迁移** | 24、31、40、32 | 多目标解释的Pareto 前沿、基于多元高斯的犯罪预测、去中心化节点分类、动态推断框架 | 城市安全、社交网络、动态决策系统 |
| **大规模基准与物理模拟** | 26、52、53、44 | 气候辐射转移基准ClimART、恶意软件家庭标注数据 MOTIF、可解释的 Prophet 继任者 NeuralProphet、基于张量GP的高维仿真优化 | 天气/气候模型、网络安全、时间序列预测 |
| **模型压缩、量化与低位表示** | 14、34、39、45、47 | 低维生成式二进制采样、适应性一/二阶优化、ADMM 低比特 RNNLM 量化、DP 对网络结构的影响、COVID‑19 期间航空客行为分布漂移 | 资源受限端、深度学习训练加速、业务预测 |
| **自动机器学习 & 超参数优化** | 15、33、35、43、44、50 | Naive AutoML的“孤立优化”、基准驱动的 HPO 设计、组合 GP‑Bandit 带组约束、ANN 对集合预报不确定性的学习、复合贝叶斯优化 | 数据科学平台、工业仿真、天气预报、空间天气 |

> **趋势解读**  
> - **安全‑公平双线并进**：从后门防御（2、28）到公平对抗（8、21、54）再到差分隐私与网络结构的关系（45），标志着 ML 进入真实安全关键领域后，**“安全+公平”** 成为不可分割的研究闭环。  
> - **联邦学习向异构、轻量化演进**：SPATL、FedHM、DFL、p2pGNN 等工作共同点是**只传输关键信息/降维模型**，降低带宽、适配不同算力设备，预示 FL 将在 **AIoT、边缘计算** 场景快速落地。  
> - **小样本 / 噪声鲁棒** 通过 **Tsallis‑统计 loss**、**主动搜索**、**半空间自训练**等手段，凸显 **“在数据不足或噪声严重时还能学得稳”** 的需求，这与个人移动、自动驾驶等实际部署场景高度吻合。  
> - **因果视角渗透到公平、迁移、运动预测**：从 **Unfair Edge Prioritization** 到 **Encoding Causal Macrovariables** 再到 **因果表示的运动预测**，因果模型被当作 **解释、约束、提升泛化** 的统一语言。  
> - **大模型与基准数据集建设**（ClimART、MOTIF、NeuralProphet）显示社区已意识到 **可复现、统一评测** 的重要性，未来会有更多“**从数据到基准再到标准化评估**”的完整链路。

---

### Ⅱ. 代表性工作详细解读（按方向）

#### 1. 安全、后门与鲁棒防御
| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|----------|-----------|
| **2** | *A General Framework for Defending Against Backdoor Attacks via Influence Graph* | 引入 **Influence Graph**（训练样本→节点，删去一个样本对另一样本预测的影响为边）来捕捉后门样本之间的相互放大效应。 | 使用 **influence function** 近似边权，求最大平均子图实现后门样本抽取；兼容 CV 与 NLP 多任务。 | 在多项 CV（CIFAR‑10/100）与 NLP（SST‑2）基准上显著降低攻击成功率。 |
| **28** | *Anomaly Localization in Model Gradients Under Backdoor Attacks Against Federated Learning* | 通过 **梯度层级分析** 发现**后门异常主要出现在最后一层 bias**；给出理论与实验验证。 | 设计 **Confidence‑based Group Label (CGL)** 方案用于异常检测，兼容不同攻击强度、学习率、恶意客户端比例。 | 在 FEMNIST、CIFAR‑10 等联邦数据集上定位异常梯度，并提出对应的检测阈值。 |
| **45** | *Architecture Matters: Investigating the Influence of Differential Privacy on Neural Network Design* | 实证证明 **DP（差分隐私）训练** 中，传统的“好结构”不一定仍好；需要重新审视网络深度、宽度、正则化等设计。 | 迁移大量已有架构（ResNet、MobileNet、Transformer）到 DP 环境，系统评估 **Accuracy‑DP Trade‑off**。 | 在 CIFAR‑10/100、ImageNet 子集上测得 DP 下的准确率下降与网络结构显著相关。 |
| **41** | *Evaluating Privacy‑Preserving Machine Learning in Critical Infrastructures* | 对 **加密、差分隐私、联邦学习** 在时序数据（能源、医疗）上的可用性进行系统评估。 | 对比 **Homomorphic Encryption**（低效）与 **DP**（强依赖数据分布）以及 **FL**（兼容性好）。 | 实验显示 FL 是目前最具实用性的隐私方案。 |
| **54** | *The Impact of Data Distribution on Fairness and Robustness in Federated Learning* | 研究 **本地数据分布差异** 对 **公平性、鲁棒性** 的影响，发现准确率受影响小，但 **偏差、攻击易感性显著升高**。 | 使用多种数据不均衡度量、攻击模型（梯度投毒）进行实验。 | 在 FEMNIST、Shakespeare 等联邦基准上验证。 |

> **对非专业读者的解释**：后门攻击就像在模型里植入“隐形病毒”，只要给出特定的触发器模型就会产生错误输出。文章 2 把所有训练样本之间的“相互影响”画成网络，找出最“受影响”的子网络，即可定位潜在后门。文章 28 更细致地指出，“异常往往藏在模型最后的偏置项”，帮助防御系统只盯这一块。文章 45/41/54 把 **隐私（差分隐私）**、**公平** 与 **模型结构** 之间的关系揭露出来，提醒研发者在保护数据的同时，别把模型的“公平”和“安全”在无形中削弱。

#### 2. 联邦学习（FL）与异构模型压缩
| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|----------|-----------|
| **5** | *SPATL: Salient Parameter Aggregation and Transfer Learning for Heterogeneous Clients in FL* | **显著参数选择**（只传关键参数）+ **共享 encoder + 本地 predictor** 框架；加入 **梯度控制机制** 加速收敛。 | 参数通信削减 **86.45%**，VGG‑11 FLOPs 降 **39.7%**，ResNet‑20 通信降低 **7.4×**。 | 在 CIFAR‑10/100、EMNIST 上对比 FedAvg、FedProx。 |
| **7** | *Efficient Federated Learning for AIoT Applications Using Knowledge Distillation* | 将 **KD（软目标）** 融入 FL，软目标几乎不占网络带宽；提出 **动态 loss 权重调节**。 | 同时使用硬标签 + 软目标，显著提升 **IID / non‑IID** 环境下模型精度。 | 在 FEMNIST、CIFAR‑10/100 上对比传统 FL。 |
| **25** | *FedHM: Efficient Federated Learning for Heterogeneous Models via Low-rank Factorization* | 利用 **低秩分解** 为不同硬件设备提供 **异构模型**，聚合时恢复全秩模型并给出 **收敛理论**。 | 低秩模型通信开销大幅下降，支持 **模型大小不一致** 场景。 | 在 FEMNIST、Sent140 等数据集上对比 HeteroFL、FedAvg。 |
| **48** | *Privacy‑Preserving Serverless Edge Learning with Decentralized Small Data* | 结合 **Serverless 边缘架构** 与 **小规模数据本地训练**，通过 **gossip‑based** 通讯实现低延迟分布式学习。 | 兼容多种深度模型，显著降低通信功耗。 | 在图像分类与语音识别边缘场景下实验。 |
| **41** | 同上（对 FL 隐私的评估） | 说明 **FL 在关键基础设施** 中的实际可行性，强化本方向的落地价值。 |
| **54** | 同上（数据分布对公平/鲁棒的影响） | 揭示 **FL 场景下不均衡数据** 会放大公平偏差。 | — | — |

> **通俗化**：传统 FL 需要每台设备把完整模型参数上传，带宽和算力不够时会卡壳。SPATL、FedHM、DFL 等方法只发送“**最重要的**”参数或用 **低秩/软标签** 替代完整模型，从而把 **数据安全** 和 **通信成本** 两条线同时压低，让 **智能手机、车载、工业传感器** 这些算力弱的边缘端也能参与联合学习。

#### 3. 强化学习、离线/在线策略评估与因果表示
| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|----------|------|
| **4** | *Improving Experience Replay with Successor Representation* | 将 **need（需求）** 与 **gain（收益）** 结合进 **Prioritized Experience Replay**，引入 **Successor Representation** 估计“需求”。 | 在 Dyna‑Q 迷宫、Atari游戏上显著提升学习速度。 |
| **6** | *Pessimistic Model Selection for Offline Deep Reinforcement Learning* | 提出 **PMS（悲观模型选择）**，在离线 RL 中没有真实环境评估时提供 **理论保证** 的模型挑选框架。 | 两种 **偏差校正** 方案进一步提升。 | 对比 CQL、BCQ 等离线 RL 基准。 |
| **9** | *Final Adaptation Reinforcement Learning for N‑Player Games* | 引入 **FARL（Final Adaptation RL）** 机制，使 **玩家‑中心视图** 能在多玩家游戏中收敛到近完美策略。 | 在 Othello、ConnectFour、Hex 等 1‑3 玩家游戏上表现优。 |
| **18** | *Robust On‑Policy Sampling for Data‑Efficient Policy Evaluation* | 证明 **非 i.i.d. off‑policy 采样** 能更快收敛到期望的 on‑policy 分布，从而提升 **策略评估** 的数据效率。 | 提供理论收敛证明与 Monte‑Carlo 误差分析。 |
| **23** | *Improving Zero‑shot Generalization in Offline RL using Generalized Similarity Functions* | 通过 **GSF（Generalized Similarity Functions）** 训练离线 RL，使相似观测在 **期望未来行为** 层面上聚合，提升 **零样本泛化**。 | 在 **offline Procgen** 基准上显著超越已有 SSL‑RL 方法。 |
| **36** | *Towards Robust and Adaptive Motion Forecasting: A Causal Representation Perspective* | 采用 **因果图结构** 将运动预测的 **不变因素、风格混淆因子、噪声特征** 分离；加入 **style contrastive loss** 实现测试时自适应微调。 | 在真实交通数据集上实现 OOD（分布外）鲁棒提升。 |

> **非专业解释**：强化学习的核心是 **“在试错中学会做决定”**。  
> - 传统的经验回放只看 **“这次错误有多大”**（TD‑error），**4** 论文提醒我们还要看 **“这段经验在当下还有多需要”**（need），于是模型更聪明地挑选记忆。  
> - 离线 RL 只能靠历史数据，**6** 提出 “**最坏情况下**” 先挑出最靠谱的模型，防止过拟合。  
> - 多玩家游戏里每个人都要把自己的奖励往前追溯，**9** 通过 **FARL** 让这种追溯更稳。  
> - **18** 用 **非 i.i.d. 采样**（即有计划地挑选）来更快逼近真实的 on‑policy 数据分布。  
> - **23** 用 **相似度函数** 把“看起来相似的状态”在 **未来价值** 层面上对齐，帮助模型在 **从未见过的情景** 仍能表现。  
> - **36** 把因果
