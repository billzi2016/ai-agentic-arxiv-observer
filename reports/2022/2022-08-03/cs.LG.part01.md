# 2022-08-03 · cs.LG · Part 1/1

> 论文数：37 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑08‑03  cs.LG 当日研究动态报告  

**数据来源**：本报告基于 arXiv cs.LG 类别在 2022‑08‑03 上传的 37 篇论文的标题与摘要撰写，所有阐述均严格来源于原始摘要，未作任何虚构或推断。  

---

## Ⅰ. 当日热点研究方向概览  

| 序号 | 方向 | 代表性论文（编号） | 主要关注点 |
|------|------|-------------------|------------|
| 1 | **图神经网络 (GNN) 的鲁棒性、攻击与异质图表示** | 1、2、5、13、19、20 | 节点注入对抗攻击、异构/多关系网络、噪声/攻击鲁棒性、梯度下降的极值性质 |
| 2 | **时间序列异常检测与建模** | 4、12、21、36 | 深度模型在污染训练数据下的稳健学习、带外生变量的连续模型、正则化的物理约束 |
| 3 | **联邦学习、隐私与边缘计算** | 11、14、32 | 异步更新、探索-利用平衡、Secure Aggregation 隐私上限 |
| 4 | **强化学习在通信/交通系统中的落地** | 3、29、14、34 | LoRaWAN 参数调度、V2I 网络选择、实时竞价探索、上下文强化学习 |
| 5 | **生成模型与概率建模的进展** | 8、9、28、27 | 生成式时间点过程、Flow‑AIS、可自适应离散化、量子灵感张量网络 |
| 6 | **优化算法与二阶/能量‑动量方法** | 17、25、33 | 多GPU 二阶牛顿‑共轭梯度、SGEM 能量‑动量、贝叶斯正则化的 MDP |
| 7 | **元学习、迁移学习与模型选择** | 6、10、35、31、24 | 线性回归协变量转移、少样本对抗模仿学习、激活层早停、层级课程学习、药物‑靶标双线性注意力 |
| 8 | **持续学习、记忆与数据高效** | 15、18、23、30、27 | 动态数据削减、中心匹配、SpanDrop 增强、网页图结构预训练、张量网络压缩 |
| 9 | **其他应用驱动的深度学习** | 7、13、24、22、37、28、26 | 燃烧系统失火检测、加密货币交易链路预测、解释性药物‑靶标、乳腺癌转移预测、小样本上下文模仿、风格迁移 |
| 10 | **理论分析与可解释性** | 20、34、36、33 | 梯度逃离鞍点、上下文强化学习、统一能守恒约束、贝叶斯 MDP 正则化 |

> **非专业读者提示**：  
> - **图神经网络**是把“图”这种数据结构（如社交网络、分子结构）映射到向量的技术；本天的工作多聚焦在如何让 GNN 对“攻击”“噪声”更不敏感，以及在节点之间关系极其复杂的异构图中如何更好地学习。  
> - **时间序列异常检测**指在连续随时间变化的数据里自动发现异常点，常用于工业监控、金融风控等；这里的研究关注在训练数据本身可能已经被污染的情形。  
> - **联邦学习**是让多个终端在本地训练模型后只发送模型更新的方式，旨在保护数据隐私。本日论文探讨了在移动车辆或实时广告竞价等高动态环境下的实现细节以及隐私理论上能保留多少信息。  
> - **强化学习**在这里被用于调度无线频段、自动驾驶车辆的网络选择以及实时竞价系统的探索策略。  

---

## Ⅱ. 代表性工作细分及核心贡献

### 1. 图神经网络及其鲁棒性 / 异构图学习  

| 编号 | 题目 | 关键贡献 |
|------|------|----------|
| **1** | *Adversarial Camouflage for Node Injection Attack on Graphs* | 提出 **CANA** 框架，使注入的恶意节点在 **ego‑network** 统计特征上与正常节点分布相似，从而躲避检测。创新点在于将“伪装度”形式化为分布相似度，并设计专用伪装度量。实验表明在防御/检测方法面前攻击成功率显著提升。 |
| **2** | *Link Prediction on Heterophilic Graphs via Disentangled Representation Learning* | 解决 **异质图（heterophilic）** 链路预测——节点相连并不一定相似。提出 **DisenLink**，对每个潜在因素学习 **disentangled** 向量，并在 **factor‑aware message passing** 中使用，显著提升同质和异质图的链接预测。 |
| **5** | *Robust Graph Neural Networks using Weighted Graph Laplacian* | 引入 **Weighted Laplacian GNN (RWL‑GNN)**，在学习过程中对边权进行优化，利用 **拉普拉斯矩阵的半正定性质** 实现噪声/对抗边的抑制。兼容所有 GNN 架构，实验显示在准确率和计算效率上均优于已有防御。 |
| **13** | *Graph Regularized Nonnegative Latent Factor Analysis Model for Temporal Link Prediction in Cryptocurrency Transaction Networks* | 针对 **加密货币交易网络** 的时间链路预测，提出 **SLF‑NMGRU** 与 **GrNLFA** 两层模型：基于非负分解的潜在因子、图正则化捕捉时序演化，提升预测精度并降低计算成本。 |
| **19** | *HybridGNN: Learning Hybrid Representation in Multiplex Heterogeneous Networks* | 在 **多层异构网络**（不同节点/边类型共存）中，引入 **随机跨关系探索模块** 与 **层次注意力**（metapath‑level + relationship‑level），实现跨关系信息的充分利用，显著提升推荐系统中边预测任务的表现。 |
| **20** | *Gradient descent provably escapes saddle points in the training of shallow ReLU networks* | 理论层面证明 **梯度下降** 在 **浅层 ReLU/Leaky ReLU** 网络中能够避开严格鞍点，即便常规的正则性假设不满足。提供显式的 **中心‑稳定流形** 条件和收敛到全局最小值的阈值。 |

**共性**：这些工作均围绕 **图结构的复杂性**（异构、时序、噪声、对抗）展开，使用 **数学正则化**（拉普拉斯、非负因子、分布相似度）或 **注意力/分解机制** 来提升表示的鲁棒性或表达能力。不同点在于：  
- 1 侧重 **攻击伪装**；  
- 2、19 关注 **异构/多关系信息融合**；  
- 5、20 提供 **理论/优化视角**（拉普拉斯特性、梯度动力学）；  
- 13 则把 **时序链路预测** 与 **加密货币** 业务结合。

### 2. 时间序列异常检测与物理约束模型  

| 编号 | 题目 | 核心创新 |
|------|------|----------|
| **4** | *Robust Learning of Deep Time Series Anomaly Detection Models with Contaminated Training Data* | 首次系统性评估 **深度 TSAD** 在 **训练集被污染** 情形下的鲁棒性，并提出 **模型无关的增强方法**（如噪声抑制）显著缓解性能下降。 |
| **12** | *EgPDE‑Net: Building Continuous Neural Networks for Time Series Prediction with Exogenous Variables* | 通过 **自注意力+门控 RNN** 参数化 **未知偏微分方程（PDE）**，实现 **任意时间步长预测** 并显式建模 **外生变量** 的交互。实验在 9 个基准上 RMSE、MAE 均领先 10% 以上。 |
| **21** | *Detecting Multivariate Time Series Anomalies with Zero Known Label* | 提出 **MTGFlow**：基于 **动态图结构学习** 与 **实体感知正则化流（entity‑aware normalizing flow）**，在 **无标签** 情形下利用密度稀疏性假设完成异常检测，超过 SOTA 5% AUROC。 |
| **36** | *Unifying physical systems' inductive biases in neural ODE using dynamics constraints* | 在 **Neural ODE** 中加入 **能量守恒或耗散约束** 作为正则项，统一处理保守与非保守系统，无需改动网络结构，可快速验证新物理假设。 |
| **7** | *A Deep Learning Approach to Detect Lean Blowout in Combustion Systems* | 将 **实验燃烧平台** 收集的准静态时序数据用于 **深度分类器**，并设计 **转折态指标** 实时预测 **lean blowout**（LBO），在准确率与计算速度上均优于传统基线，适用于低 NOx 发动机的在线监控。 |

**共性**：均关注 **时序数据**，强调 **异常/转折点检测** 或 **连续预测** 的 **模型稳健性**。  
- 4、21 直接面对 **标签缺失或噪声** 的现实难题；  
- 12、36 引入 **物理/外生变量** 的显式约束，使模型更具解释性和泛化能力；  
- 7 则把深度学习落地到 **工业燃烧** 场景。  

### 3. 联邦学习、隐私与边缘系统  

| 编号 | 题目 | 关键成果 |
|------|------|----------|
| **11** | *Asynchronous Federated Learning for Edge‑assisted Vehicular Networks* | 提出 **异步 FL** 框架，考虑车辆 **数据量、算力、移动性** 三因素，在 RSU 接收到任意单车模型后即刻更新全局模型，显著提升车联网中模型收敛速度与全局精度。 |
| **14** | *Exploration with Model Uncertainty at Extreme Scale in Real‑Time Bidding* | 在 **RTB** 系统中基于 **CTR 预测模型的不确定性** 设计大规模探索策略，在线 A/B 测试表明可提升点击率与收入，展示了 **不确定性驱动的探索** 在超低时延环境中的可行性。 |
| **32** | *How Much Privacy Does Federated Learning with Secure Aggregation Guarantee?* | 使用 **互信息（MI）上界** 定量评估 **Secure Aggregation** 对单用户数据泄露的理论极限。证明在 **FedSGD** 场景下，隐私泄漏随参与用户数线性下降，实验利用 **MI‑Neural Estimator** 在 MNIST/CIFAR10 上验证。 |

**共性**：关注 **分布式学习** 环境下的 **效率、鲁棒性、隐私**。  
- 11 将 **同步阻塞** 替换为 **异步更新** 解决车辆离线问题；  
- 14 将 **模型不确定性** 用于 **实时竞价探索**，展示了 ML 在经济决策中的策略价值；  
- 32 给出 **Secure Aggregation** 的 **信息论上限**，为隐私设计提供正式保障。

### 4. 强化学习在通信/交通/工业系统的应用  

| 编号 | 题目 | 亮点 |
|------|------|------|
| **3** | *A Lightweight Transmission Parameter Selection Scheme Using Reinforcement Learning for LoRaWAN* | 只用 **ACK** 信息与四次算术运算即可完成 **信道+扩频因子** 选择，显著降低计算/存储，实验表明碰撞率、帧成功率（FSR）均提升。 |
| **29** | *Reinforcement Learning for Joint V2I Network Selection and Autonomous Driving Policies* | 将 **多频 V2I（sub‑6 GHz + THz）** 与 **车辆动力学** 融合进 **MDP**，用 **Deep Q‑Learning** 同时决定 **加速/减速/换道** 与 **基站选择**，实现安全驾驶与高吞吐率的协同优化。 |
| **34** | *AACC: Asymmetric Actor‑Critic in Contextual Reinforcement Learning* | 通过 **上下文 MDP（CMDP）** 对环境因子进行显式建模，提出 **不对称 Actor‑Critic** 结构，提升在 **环境动态变化** 场景下的适应性。 |
| **14**（重复） | 同上 | 通过模型不确定性实现 **大规模探索**，与传统强化学习的**探索‑利用**平衡相呼应。 |

**共性**：**RL** 被用于 **资源调度**（LoRa、V2I）和 **策略安全**（AUTONOMOUS DRIVING），并且普遍追求 **轻量实现**（易部署在嵌入式设备）和 **多目标平衡**（安全、吞吐、能耗）。

### 5. 生成模型与概率建模新进展  

| 编号 | 题目 | 方法创新 |
|------|------|----------|
| **8** | *Exploring Generative Neural Temporal Point Process* | 构建 **GNTPP** 框架，将 **扩散/分数匹配** 等生成模型移植至 **时间点过程**，并在注意力层加入 **自适应重加权**，显著提升时间戳预测精度。 |
| **9** | *Flow Annealed Importance Sampling Bootstrap* | 将 **AIS** 与 **Normalizing Flow** 结合，最小化 **α‑divergence (α=2)** 以降低重要性权重方差；首次仅凭 **未归一化能量** 学习 **alanine dipeptide**的 Boltzmann 分布，样本利用率提升 100 倍。 |
| **28** | *AdaCat: Adaptive Categorical Discretization for Autoregressive Models* | 提出 **AdaCat**：在 **自回归模型** 中自适应离散化每个维度的区间，兼容 **categorical** 与 **quantile 回归**，在图像、音频、轨迹等多模态数据上提升密度估计与模型‑基规划性能。 |
| **27** | *Quantum‑Inspired Tensor Neural Networks for Partial Differential Equations* | 利用 **Tensor Network** 的张量
