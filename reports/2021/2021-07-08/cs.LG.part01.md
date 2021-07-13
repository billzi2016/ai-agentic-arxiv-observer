# 2021-07-08 · cs.LG · Part 1/1

> 论文数：40 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑07‑08 cs.LG 研究动态报告**  
（共 40 篇论文，全文中文撰写，所有模型、数据集、方法名保持原文）

---

## 1. 当日热点方向概览

| 热点方向 | 涉及篇数 | 关键关键词 |
|----------|----------|------------|
| **不确定性与鲁棒预测** | 1、24、36 | imprecise lab tests、Gaussian‑process derivatives、Physics‑informed generative net |
| **生成模型理论 & 训练稳定性** | 2、11、40、31 | GAN generalization、output randomization、selective data matching、硬件加速对网络结构的影响 |
| **强化学习 / 机器人** | 3、20、21、22、23、30 | POMDP regret、offline meta‑RL、跨模态 Transformer、光幕安全包、Rapid Motor Adaptation |
| **时间序列 & 预测** | 8、12、28、36 | Implicit Quantile Networks、Prophet+Tree Ensemble、随机化 NN ensemble、PGnet 气象预测 |
| **神经架构搜索 (NAS) 与效率** | 6、31、35、45（35 为 Core‑set NAS） | “Bag of Tricks”、硬件‑specific 加速、Core‑set采样、搜索时间大幅缩减 |
| **聚类、相似度与高维几何** | 7、16、25、26 | Three Ensemble Clustering、双几何‑概率维度估计、Cosine 三角不等式、加速 Spherical k‑Means |
| **对抗防御与鲁棒学习** | 11、33、38 | Output Randomization、Latent Manifold Adversarial Examples、噪声标签样本选择 |
| **弱监督、数据增强、隐私保护** | 4、14、15、29 | WeaSuL 研讨会、数据增强‑辅助聚类、样本擦除 (SSSE)、联邦学习平台 Fedlearn‑Algo |
| **无监督域适应 & 数据毒化** | 17、34 | 下界‑驱动的负迁移分析、参数选择对实验结论的影响 |
| **科学机器学习 & 物理建模** | 9、24、32、37 | TAGI 隐状态推断、GP‑derivative VI、Hamiltonian Annealing、稀疏贝叶斯 PDE 发现 |
| **其他应用** | 5、10、13、18、27、39、40 | 传感笔手写识别、深度度量学习故障诊断、仅观测模仿学习、PAC‑Bayes 边界、GNN 对抗解释、装配功能分类、条件 GAN 稳定性 |

> **总览**：本日的 cs.LG 论文聚焦在 **不确定性/鲁棒性**（实验室检测、GP 导数、物理感知）、**生成模型的理论与训练技巧**（GAN 泛化、随机化、选择性匹配）、**强化学习的可扩展性与机器人自治**（POMDP、元学习、光幕安全、快速电机适配）、**时间序列混合模型**（Implicit Quantile、Prophet+树、随机化 NN）以及 **神经架构搜索的效率提升**（tricks、core‑set、硬件加速）等多个前沿方向。

---

## 2. 代表性工作与核心贡献

### 2.1 不确定性建模与鲁棒预测
| 论文 | 核心贡献 | 任务场景 | 实验/数据 |
|------|----------|----------|-----------|
| **[1] Predicting Disease Progress with Imprecise Lab Test Results** | 提出 **Imprecision Range loss (IR loss)**，将实验室检测结果的容差区间视为分布，利用积分形式的误差计算并在 LSTM 中实现。 | 医疗时间序列预测（疾病进展） | 在真实临床实验数据上验证，结果比传统单点回归更稳定、一致。 |
| **[24] Scaling Gaussian Processes with Derivative Information Using Variational Inference** | 引入 **inducing directional derivatives**，在变分推断框架下稀疏化 **\(O(N^3D^3)\)** 的导数信息，使 GP 同时利用 **标签 + 导数** 高维任务可扩展。 | 高维回归（如聚变装置建模、图卷积网络超参数调优） | 在星体聚变回归和 Pubmed GCN 超参数搜索两类任务上均实现可伸缩且提升预测效果。 |
| **[36] Physics‑informed generative neural network: an application to troposphere temperature prediction** | **PGnet** 结合物理‑驱动的生成网络与掩码机制，利用**mask‑loss** 与 **jump pattern** 训练两阶段网络，显著降低数值误差累积。 | 气象数值预报（500 hPa 温度） | 在 ERA5 重分析数据上超越最先进数值模型的预测精度。 |

> **科普说明**：传统机器学习往往把“观测值”当成唯一真实值。实际测量（如医学化验、物理模拟）往往有误差区间或可直接提供**导数信息**。这些工作通过把误差区间或导数视作**额外约束**，让模型在训练时“看见”更多信息，从而得到更稳健的预测。

### 2.2 生成模型理论与训练稳定性
| 论文 | 核心贡献 | 任务场景 | 实验/数据 |
|------|----------|----------|-----------|
| **[2] Generalization Error of GAN from the Discriminator's Perspective** | 从 **判别器** 角度分析 GAN 泛化，证明 **早停** 可在 Wasserstein 距离下避免维度诅咒；并给出 **WGAN** 学习难度的下界。 | 理论 GAN 泛化 | 通过简化模型证明，提供对记忆现象的数学解释。 |
| **[11] Output Randomization: A Novel Defense for both White‑box and Black‑box Adversarial Models** | 两种防御：① **测试时随机化输出** 阻止黑盒梯度估计（ZOO 攻击成功率 0%）；② **训练时随机化**（不在测试时使用）抵御白盒 PGD（成功率降至 12%）。 | 对抗样本防御 | 在 CIFAR‑10、CelebA、AwA2 上验证，且实现开销低、易与其他防御组合。 |
| **[40] Enhancing Stability in Training Conditional GANs via Selective Data Matching** | **Selective Focusing Learning**：在每个 mini‑batch 中挑选判别器条件得分最高的样本，只做条件匹配，其余样本做联合匹配，从而加速收敛并提升 FID（最高提升 35.18%）。 | 条件图像生成（ImageNet、CIFAR） | 大规模实验显示对噪声标签和混合高斯均有效。 |
| **[31] Does Form Follow Function? … Hardware‑Specific Acceleration** | 实证研究 **网络宏结构** 对 **OpenVINO** 与 GPU 加速的影响，发现 **depthwise bottleneck** 可获 550% 加速，而 **DARTS** 结构在硬件加速下提升最高达 1200%。 | 推理加速评估 | 在多种手工与 NAS 生成的网络上测得 FLOPs、L3 缓存、延迟等指标的细粒度关系。 |

> **科普说明**：GAN 的“判别器”好比法官，它的学习方式决定了模型是不是在“记忆”训练数据。早停、判别器正则化、输出随机化等技巧都在“让法官更宽容”，防止模型过度记忆；而 **Selective Matching** 通过“挑重点样本”让训练更专注，提升生成质量并降低不稳定性。

### 2.3 强化学习、元学习与机器人自治
| 论文 | 核心贡献 | 任务场景 | 实验/数据 |
|------|----------|----------|-----------|
| **[3] Sublinear Regret for Learning POMDPs** | 首个在 **部分可观测马尔可夫决策过程**（POMDP）上实现 **\(O(T^{2/3}\sqrt{\log T})\)** 次 regret 的模型‑基算法，结合 **谱方法‑时刻估计**、**信念误差控制** 与 **UCB**。 | 通用 POMDP（无限时域平均奖励） | 理论证明 + 合成实验展示次线性 regret。 |
| **[20] Offline Meta‑RL with Online Self‑Supervision** | 将 **离线元强化学习** 与 **在线无标签自监督** 相结合，利用离线奖励数据进行元训练，随后收集未标记的在线轨迹弥合分布转移。 | 机器人步态与操控任务 | 在仿真机器人 locomotion 与 manipulation 上，表现匹配全在线元 RL，显著降低数据标注成本。 |
| **[21] Learning Vision‑Guided Quadrupedal Locomotion End‑to‑End with Cross‑Modal Transformers** | **LocoTransformer**：使用 **Transformer** 统一 **本体感知**（proprioception）与 **深度视觉**（depth）输入，实现前瞻性跨模态步态控制。 | 四足机器人在不平坦地形的自主行走 | 在模拟环境中超越基线，且实现 **sim‑to‑real** 迁移，真实机器人室内/野外实验取得显著成功。 |
| **[22] Active Safety Envelopes using Light Curtains with Probabilistic Guarantees** | 用 **可编程光幕**（light curtain）代替昂贵 LiDAR，提出 **随机光幕采样 + 机器学习预测** 的安全包围体估计框架，并给出 **概率安全保证**。 | 移动机器人/自动驾驶的障碍检测 | 在仿真城市与真实行人场景中展示高效安全包围体估计。 |
| **[23] RMA: Rapid Motor Adaptation for Legged Robots** | **RMA** 包含 **base policy** 与 **适配模块**，在 **0.1 s** 内完成对未知地形、负载、磨损的在线适配，全部在 **模拟** 中训练，直接部署到 **A1** 机器人上无需微调。 | 四足机器人跨越岩石、砂土、阶梯等复杂地形 | 大规模真实‑仿真对比验证，展示业界最优的实时适配能力。 |
| **[30] Learning to Delegate for Large‑scale Vehicle Routing** | 将 **Transformer** 用于 **子问题选择**（regression），在 **局部搜索** 框架中“委派”子问题给黑盒求解器，实现 10‑100× 加速、保持竞争质量，适用于 **500‑3000** 城市规模 VRP。 | 大规模车辆路径规划 | 在多种 VRP 变体与基线求解器上实现显著加速与保持解的质量。 |

> **科普说明**：强化学习往往需要 **大量交互** 才能学会任务。上述工作从 **理论保证**（POMDP 次线性 regret）到 **离线元学习**、**跨模态感知**、**快速在线适配**、**子任务委派**，展示了 **如何在数据不足、实时性或大规模约束下** 让机器学习系统仍然高效可靠。

### 2.4 时间序列预测与混合模型
| 论文 | 核心贡献 | 任务场景 | 实验/数据 |
|------|----------|----------|-----------|
| **[8] Probabilistic Time Series Forecasting with Implicit Quantile Networks** | 将 **自回归 RNN** 与 **Implicit Quantile Networks** 结合，可学习 **任意分布**（无需显式密度），在点预测和分布估计上均优于现有概率模型。 | 通用时间序列（真实与仿真数据） | 在多个基准数据集上点误差和分布拟合均领先。 |
| **[12] Short‑term Renewable Energy Forecasting in Greece using Prophet Decomposition and Tree‑based Ensembles** | **Hybrid**：先用 **Prophet** 对季节/趋势进行分解，再用 **树集成（XGBoost/LightGBM）** 进行短期预测。 | 希腊光伏、风电短期功率预测 | 与持久模型、单纯树集成、纯 Prophet 对比，误差更低且误差分布更友好。 |
| **[28] Ensembles of Randomized NNs for Pattern‑based Time Series Forecasting** | 基于 **随机化神经网络**（快速生成权重）构建 **多样性控制的集成**，配合 **模式化时间序列表示** 处理多季节性；提出 6 种多样性策略。 | 多季节、非平稳时间序列（4 个真实案例） | 相比统计模型、SOTA 机器学习模型，预测精度显著提升，且训练极快。 |
| **[36] Physics‑informed generative neural network (PGnet) – troposphere temperature** | 参见 2.1 中的 **PGnet**，这里侧重于 **气象时间序列** 的生成式建模。 | 500 hPa 温度预测（ERA5） | 在长期演化上误差累积更低，展示物理‑先验 + 生成网络的协同效应。 |

> **科普说明**：传统时间序列模型（ARIMA、Prophet）侧重点预测，而 **深度概率模型** 需要把 **预测分布** 也搞清楚。上述工作通过 **隐式
