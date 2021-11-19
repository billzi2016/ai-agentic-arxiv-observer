# 2021-11-15 · cs.LG · Part 1/1

> 论文数：39 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑11‑15 cs.LG 研究动态报告**  
（共 39 篇论文，按主题划分，兼顾非专业读者的科普解释）

---

## 一、热点方向概览  

| 热点方向 | 关键技术/模型 | 代表性任务/应用 | 近期趋势 |
|---|---|---|---|
| **联邦学习 & 边缘计算** | 图卷积电力分配、量化神经网络、梯度无损压缩 | 无中心化的 IoT 数据训练、资源受限设备 | **资源‑精度‑能耗三者协同**的系统层面设计正快速成熟。 |
| **图神经网络 & 大规模图计算** | Graph Convolution / Graph Attention / Framelet 变换 / 动态稀疏映射 | 交通预测、异常检测、跨芯片稀疏图映射、动态图建模 | **可伸缩的谱/随机 SVD 结合**以及 **强化学习驱动的映射** 成为突破口。 |
| **强化学习（RL）安全、元学习、跨任务** | 约束 RL、技能链、模型‑基‑元 RL、离线 RL 结构正则化 | 机器人长程装配、交通信号控制、离线策略学习 | **安全证书+控制策略联训**、**终端状态正则化**正在提升可靠性。 |
| **时序模型与生成/预测** | VAE、NeuralPDE、时空图网络、合成轨迹、对抗式点过程 | 多变量时间序列、城市车辆轨迹、合成交通数据、流行病模拟 | **模型可解释性 + 不确定性估计**（如 GLUE）逐步融入工业应用。 |
| **压缩、优化与理论算法** | 生成式梯度压缩、强 DR‑子模函数、最优电力分配、在线多类学习 | 分布式训练、资源受限无线网络、在线学习 | **利用结构先验**（如 GenNorm、强 DR‑子模）实现 **更少通信/更快收敛**。 |
| **持续学习 & 模块化** | 局部模块组合（LMC）、Cramer‑Wold 正则化 | 跨任务学习、避免灾难性遗忘 | **结构化模块选择**与 **统计分布约束** 成为保持记忆的关键。 |
| **可解释性 & 自证学习** | 快速公理归因、PAC‑Bayes 自证、线性阈值网络 | 解释网络决策、在小样本下提供风险上界 | **一次前向/反向即可得到理想归因**让可解释性更实用。 |
| **其它创新** | 计量学的对抗点过程、数据隔离模型、视觉仿真环境、活跃学习在科学模拟中 | 对策实验、边缘数据完整性、强化学习环境、科研数值模拟 | **跨学科融合**（如物理信息、医学、天体物理）正在推动算法新需求。 |

---

## 二、代表性工作详细拆解  

### 1. 联邦学习与边缘计算  

| 论文 | 核心贡献 | 方法要点 | 任务/实验 | 亮点 |
|---|---|---|---|---|
| **[1] Power Allocation for Wireless Federated Learning using Graph Neural Networks** | 首次将 **图卷积网络 (GCN)** 用于 **FL 场景的功率分配**，并通过 **原始-对偶 (primal‑dual)** 求解约束优化。 | - 将无线网络的拓扑映射为图；<br>- GCN 预测每个设备的发射功率；<br>- 目标是最大化 FL 期间的有效信息传输。 | 在干扰受限的仿真无线网络上，与三种基线比较。 | 在 **传输成功率** 与 **全局模型精度** 上均显著提升。 |
| **[3] Federated Learning for Internet of Things: Applications, Challenges, and Opportunities** | 综述性论文，系统梳理 **FL 在 IoT** 中的七大挑战（通信、隐私、异构性等）并列举最新 **解决方案**。 | - 归纳挑战；<br>- 对比中心化学习；<br>- 引入最新文献的技术路线图。 | 主要为文献调研，无实验。 | 为后续 **FL‑IoT** 研究提供 **清晰的研究蓝图**。 |
| **[23] On the Tradeoff between Energy, Precision, and Accuracy in Federated Quantized Neural Networks** | 设计 **量化 FL 框架**，在 **本地训练** 与 **上行传输** 均使用 **定点（Quantized）** 形式，给出 **能耗‑精度‑收敛** 的理论分析并求解最优量化位宽。 | - 用 **Q‑NN** 表示本地模型；<br>- 推导能耗模型；<br>- 通过 **线搜索** 求最优位宽。 | 在多个公开数据集上模拟，能耗降低 **最高 53%**。 | 为 **资源受限设备** 部署 FL 提供 **可量化的设计准则**。 |
| **[6] DNN gradient lossless compression: Can GenNorm be the answer?** | 针对 **分布式/联邦训练** 中梯度通信，提出 **GenNorm（广义正态）** 分布建模并使用 **霍夫曼编码** 实现 **无损压缩**。 | - 通过均值场理论推导梯度近似为独立随机量；<br>- 实证表明 **GenNorm** 更贴合尾部；<br>- 与传统拉普拉斯/正态模型比较。 | 在典型 CNN/Transformer 训练任务上测压缩率，压缩率提升约 **10‑15%**。 | 为 **FL 系统** 的 **带宽瓶颈** 提供 **低复杂度** 的解决方案。 |

> **趋势解读**：从**模型层面**（量化、压缩）到**系统层面**（功率分配、能耗模型），FL 正在从“算法好玩”转向 **端到端系统优化**，尤其在 **无线/边缘** 场景的实际部署中展现出可行性。

---

### 2. 图神经网络与大规模图计算  

| 论文 | 核心贡献 | 方法要点 | 任务/实验 | 亮点 |
|---|---|---|---|---|
| **[5] A Comparative Study on Basic Elements of Deep Learning Models for Spatial‑Temporal Traffic Forecasting** | 对 **RNN、Attention、Graph Conv、Graph Attn** 四种基本模块在 **四类真实交通数据** 上进行系统对比。 | - 替换空间特征层为 **GCN / GAT**；<br>- 统一训练/评估框架；<br>- 记录显存、误差。 | 高速公路/城市路段速度、流量四数据集。 | 发现 **Attention 在长预测上优势**，且 **GCN/GAT 对 RNN 影响更大**；提出 **改进版 GMAN** 显存下降。 |
| **[7] Spectral Transform Forms Scalable Transformer** | 引入 **Spectral Window Unit (SWINIT)**：利用 **随机 SVD + MLP + Framelet 卷积** 替代传统 **self‑attention**，实现 **O(N d log d)** 复杂度。 | - 将序列缓存为 **边特征矩阵**；<br>- 通过 **近似 SVD** 捕获长程依赖；<br>- **Framelet** 捕获多尺度图结构。 | 多个连续时间动态图数据集（社交、蛋白质交互等）。 | 参数量 **比基线少 7 倍**，仍保持 **SOTA 精度**。 |
| **[15] AutoGMap: Learning to Map Large‑scale Sparse Graphs on Memristive Crossbars** | 通过 **强化学习 (REINFORCE) + LSTM 动态决策**，在 **memristive crossbar PIM** 上实现 **稀疏图映射** 的 **面积利用率** 大幅提升。 | - 将映射过程抽象为 **序列决策**；<br>- LSTM 生成 **动态填充** 方案；<br>- 训练时奖励是 **存储/计算面积**。 | 小规模基准图、两套大规模矩阵（qh882、qh1484）。 | 小图 **面积降低 43%**，大图 **22.5% / 17.1%**，显示 **稀疏感知映射** 的潜力。 |
| **[25] Fully Linear Graph Convolutional Networks for Semi‑Supervised Learning and Clustering** | 提出 **FLGC**：所有层均为 **线性**，采用 **闭式解** 训练（不使用梯度下降），实现 **超高速、易解释** 的图学习框架。 | - 通过 **全局最小二乘** 求解；<br>- 支持 **半监督** 与 **无监督** 两种模式；<br>- 引入残差策略防止 **过平滑**。 | 多个图分类/聚类基准（Cora、Citeseer、Pubmed 等）。 | 与 GCN/GCN‑II 等 **SOTA** 方法在 **准确率、鲁棒性、训练时长** 上均占优。 |
| **[34] Learning Graph Neural Networks for Multivariate Time Series Anomaly Detection** | 构建 **GLUE**（Graph Deviation Network + 局部不确定性估计），在捕获 **变量间复杂依赖** 的同时输出 **预测不确定性**，用于异常阈值设定。 | - 自动学习 **传感器嵌入**；<br>- 通过 **负高斯对数似然** 同时优化 **MSE + 不确定性**。 | 两个真实传感器网络数据集。 | 与原 GDN 相当甚至更好，同时提供 **置信区间**，利于 **工业监控**。 |
| **[34] 与 [2]**（城市车辆轨迹）和 **[33] ModelLight**（交通信号）形成 **智能交通** 生态链：从 **轨迹预测 → 交通流量预测 → 信号控制**，均依赖 **图结构** 与 **时空建模**。 |

> **趋势解读**：**图‑时空建模** 正从 **深度注意力** 向 **谱/线性闭式** 迁移，原因在于 **大规模动态图** 需要 **更低的时间/空间复杂度**；同时 **硬件‑感知映射**（memristive crossbars）正把 GNN 推向 **专用加速器**。

---

### 3. 强化学习安全、元学习与多任务  

| 论文 | 核心贡献 | 方法要点 | 任务/实验 | 亮点 |
|---|---|---|---|---|
| **[10] Optimism and Delays in Episodic Reinforcement Learning** | 给出 **延迟反馈** 对 **乐观算法** 的理论上界（额外的 **additive regret**），并区分 **即时更新** 与 **延迟批量更新** 两种策略。 | - 在 **UCRL2 / UCBVI** 框架下加入延迟；<br>- 分析 **状态·动作·时间** 四因子对 regret 的贡献。 | 合成延迟分布实验验证理论。 | 为 **实际系统**（网络、机器人）中不可避免的 **通信/传感延迟** 提供 **理论指导**。 |
| **[11] Versatile Inverse Reinforcement Learning via Cumulative Rewards** | 提出 **累积奖励 (cumulative reward) 判别器** 逐层训练的 **IRL** 方法，克服传统 **单模** 生成模型的局限。 | - 将奖励函数写成 **若干 discriminator** 之和；<br>- 采用 **交叉熵 + 奖励累计** 训练。 | 模拟任务（gridworld、连杆系统）。 | 在 **多样化专家行为** 场景下，恢复的奖励质量与 **行为克隆** 相当。 |
| **[16] Joint Synthesis of Safety Certificate and Safe Control Policy using Constrained Reinforcement Learning** | 同时学习 **能量函数安全证书** 与 **安全策略**，使用 **外层损失** 最小化能量上升次数，并嵌入 **拉格朗日约束 RL**。 | - 通过 **外环优化** 更新证书参数；<br>- **内环** 使用 **CRL**（Lagrangian）学习策略。 | 多个安全关键基准（倒立摆、航天器等）。 | 实现 **无安全约束违背** 的学习，证书本身也可数值验证。 |
| **[28] Adversarial Skill Chaining for Long‑Horizon Robot Manipulation via Terminal State Regularization** | 在 **模型‑自由 RL** 中引入 **终端状态正则化的对抗学习**，让技能链在 **未知起始状态** 下仍能成功连接。 | - 对每个子技能学习 **终端分布**；<br>- 使用 **GAN‑style 对手** 强化终端匹配。 | 两个 **家具装配** 长时序任务。 | 首次在 **纯模型‑自由** 环境下完成 **十余步** 装配，突破了以往 **短技能链** 的局限。 |
| **[30] Modular Networks Prevent Catastrophic Interference in Model‑Based Multi‑Task Reinforcement Learning** | 在 **模型‑基** 多任务 RL 中指出 **单一动力学模型** 会导致 **任务混淆**，提出 **子网络模块化** 训练每个任务的动力学。 | - 采用 **任务标签** 对动态模型进行 **硬分配**；<br>- 比较 **单模型 vs. 多子模型**。 | gridworld、ViZDoom 多任务。 | 子网络方案在 **相同参数量** 下显著提升 **累计奖励**，验证 **模型结构化** 的必要性。 |
| **[33] ModelLight: Model‑Based Meta‑Reinforcement Learning for Traffic Signal Control** | 利用 **模型‑基元学习**（元
