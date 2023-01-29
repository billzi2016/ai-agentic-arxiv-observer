# 2023-01-24 · cs.LG · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑01‑24 cs.LG 研究动态报告  

## Ⅰ 整体概览  

2023 年 1 月 24 日 cs.LG（机器学习）板块共计 **45 篇** 论文，涵盖 **知识图谱对齐、结构健康监测、在线/离线优化、时间序列建模、图神经网络硬件与算法、医疗预测与公平、控制与强化学习、分布式/联邦学习、隐私安全、可解释性、模型压缩与通信、以及新型基础模型** 等多个热点方向。  

从这些工作可以提炼出以下 **四大趋势**：

| 趋势 | 关键关键词 | 代表性工作 |
|------|------------|------------|
| **1. 自监督 / 多任务预训练向决策任务迁移** | Self‑supervised, Control Transformer, Intrinsic Motivation, Multi‑task sequence‑to‑sequence | SMART (7)、SMART 的控制‑中心目标、Intrinsic Motivation Review (24) |
| **2. 大模型训练与推理的效率突破** | 3D Parallelism, Communication Compression, ActiveLR, Sparse GP inducing points, Edge‑NAS | Optimus‑CC (10)、ActiveLR (32)、Inducing Point Allocation (30)、Lightweight NAS for TCN (37) |
| **3. 鲁棒性 / 可解释性与安全性并重** | OOD Generalization, Sample Reweighting, Fine‑tuning Stability, Explainable DRL, Safe RL cost search, Watermark for LLMs | MAPLE (8)、A Stability Analysis of Fine‑Tuning (9)、AutoCost (41)、Watermark for LLM (35) |
| **4. 领域特定模型与数据创新** | 多视图 Kernel PCA、Koopman Neural Operator、ClimaX、Hybrid ROM、Synthetic Data Generation/Attack、Labeler Bias | Multi‑view Kernel PCA (4)、KNO (21)、ClimaX (42)、Attribute Inference Attack (22)、Investigating Labeler Bias (16) |

下面按 **主题** 对所有 45 篇论文进行 **细致归类、核心贡献、方法特征、实验场景** 的逐条解读，兼顾 **科普化说明** 与 **技术细节**。

---

## Ⅱ 主题专题与代表性工作  

### 1️⃣ 知识图谱与本体对齐  
| 论文 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|-----------|
| **[1] Truveta Mapper: A Zero‑shot Ontology Alignment Framework** | 首创将本体匹配视作 **源节点 → 目标路径** 的翻译任务；使用 **多任务 sequence‑to‑sequence Transformer** 在**零样本**情况下完成跨本体对齐。 | - 将本体图表示为节点‑边序列；<br>- 多任务学习隐式捕获本体间关系，免除显式标注；<br>- 复杂度 **log‑linear**，无需后处理（映射扩展/修复）。 | 在 OAEI‑22 基准上超越 **Edit‑Similarity、LogMap、AML、BERTMap**；在运行时延与对齐质量上均保持领先。代码已开源。 |

*科普*: 本体就像不同语言的词典，Truveta Mapper 学会把一种语言的词（节点）翻译成另一种语言的词组（路径），而且不需要事先提供配对实例。

---

### 2️⃣ 结构健康监测与工程预测  
| 论文 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|-----------|
| **[2] Quantification of Damage Using Indirect Structural Health Monitoring** | 通过 **加速度计 + FFT + 非线性主成分分析** 定量桥梁损伤；比较 **SVR** 与 **GPR** 两种回归模型的 MSE。 | - 车型桥梁实验：4 传感器、31 次实验、20 种损伤等级；<br>- 对原始加速度和频谱分别做 **Non‑Linear PCA**，抽取 3 个主成分；<br>- 构建多模型并基于 MSE 选优。 | 在实验桥梁模型上实现对不同重量（损伤程度）的精确估计，验证方法可迁移至真实桥梁现场。 |

*科普*: 把桥梁“敲一敲”，用手机加速度计记录震动，随后把信号转成频谱再压缩，最后用机器学习模型预测桥梁受损程度。

---

### 3️⃣ 在线/离线凸优化与约束学习  

| 论文 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|-----------|
| **[3] On Dynamic Regret and Constraint Violations in Constrained Online Convex Optimization** | 提出 **投影梯度** 算法，在每轮仅计算一次梯度的情况下，同步 **动态 regret** 与 **约束违背** 均被 **路径长度**（相邻最优解距离之和）上界控制，且该界是最优的。 | - 每轮先选动作，再揭示**损失函数**与**约束函数**（均光滑、强凸）；<br>- 同时获得局部 **可行集合** 信息并投影至其邻域。 | 理论上证明 **动态 regret** 与 **约束违背** 同时达到最优上界；未给出具体数值实验。 |

*科普*: 想象每天要在约束下做决策（比如广告预算），本算法只看一次梯度就能保证与最佳随时间变化的策略差距不超过累计的“移动距离”。

---

### 4️⃣ 多视图与核方法的时间序列预测  

| 论文 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|-----------|
| **[4] Multi‑view Kernel PCA for Time series Forecasting** | 将 **Restricted Kernel Machines** 的 **多视图** 框架用于时间序列；在 **输入视图** 与 **输出视图** 上分别构造核矩阵并做 **特征求和特征值分解**。 | - 当 **输出视图** 采用线性核时等价于 **Kernel Ridge Regression**；<br>- 非线性输出核需解决 **pre‑image** 问题。 | 在多个标准时间序列数据集（如 **UCR**）上进行对比实验，展示与 **KRR、RNN、CNN** 等基线的竞争力。 |
| **[34] WEASEL 2.0 – Random Dilated Dictionary Transform** | 重构 **WEASEL**：引入 **dilation** 与 **随机超参数集成**，实现 **固定内存**、更高 **准确率** 与 **速度**。 | - 基于 **dictionary‑based** 计数特征；<br>- 通过 **随机膨胀** 捕获不同尺度模式；<br>- 采用 **ensemble** 抗噪。 | 在 **UCR** 基准上对比 15 种 SOTA，取得 **最高中位数精度**，在 5/12 类别中最优。 |
| **[43] Parameterizing the cost function of Dynamic Time Warping** | 引入可调参数 **γ** 的 **λγ** 成本函数，系统研究 **γ** 对 **DTW** 对齐的偏好（大差异 vs 小差异）。 | - 通过 **梯度优化** 学习 **γ**，显著提升 **DTW‑Nearest‑Neighbor** 与 **Proximity Forest** 分类准确率。 | 在若干公开时间序列分类任务上验证，展示 **γ** 学习后误差率下降 3‑7%。 |

*科普*: 核方法把时间序列映射到高维空间，找出最能解释数据的“方向”；WEASEL 2.0 则是把时间序列切成“词汇”，用字典计数来分类；而 DTW 参数化让模型更懂“哪些时间点的差异更重要”。  

---

### 5️⃣ 图神经网络（GNN）与硬件加速  

| 论文 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|-----------|
| **[5] Slice‑and‑Forge: Making Better Use of Caches for GCN Accelerators** | 提出 **feature slicing** 作为新的 **tiling** 策略，动态调节 **tile size**，显著提升 **on‑chip缓存** 效率。 | - 将特征切成 **纵向切片**，在外循环重复相同计算模式；<br>- 通过 **实时调参** 消除对离线分析的依赖。 | 与已有 GCN 加速器相比，在 **多引擎** 环境下 **1.73×**（总体）与 **1.46×**（小模型）性能提升，且无需人工调参。 |
| **[12] Neighborhood Homophily‑based GCN (NHGCN)** | 设计 **Neighborhood Homophily (NH)** 度量，利用 **NH** 将邻居分组并在不同通道聚合，实现在 **同质/异质** 图上均优势。 | - 交替优化 **NH 估计** 与 **GCN 参数**；<br>- 多通道聚合对应不同 **NH** 区间。 | 在**同质**与**异质**基准（如 **Cora, Cornell, Texas**) 上，提升最多 **7.4%**，超越现有 SOTA。 |
| **[33] How Jellyfish Characterise Alternating Group Equivariant Neural Networks** | 完全刻画 **交替群 Aₙ** 不变网络的 **线性层基**，提供 **矩阵基底** 与 **本地对称** 的构造方法。 | - 给出 **Aₙ‑equivariant** 层的完整 **表示论** 证明；<br>- 推导可直接用于 **几何深度学习**。 | 理论工作，未提供实验，但为 **群不变网络** 的设计提供数学工具。 |

*科普*: GCN 需要访问大量不相邻的节点数据，缓存不够时速度会慢。Slice‑and‑Forge 把特征切块，让硬件“记住”重复的计算；NHGCN 通过衡量邻居标签一致程度来决定聚合方式，使得在标签相差大的图上也能表现好。

---

### 6️⃣ 医疗预测、标签偏差与公平  

| 论文 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|-----------|
| **[6] Mixed Effects Random Forests for Personalised Predictions of Clinical Depression Severity** | 将 **混合效应** 与 **随机森林** 结合，实现对 **HDRS₁₇** 分数的个体化预测；在 **31 名患者**、**8 周**数据上显著优于基线。 | - 通过 **随机森林** 捕获非线性特征；<br>- 混合效应层实现 **患者‑特定偏置**；<br>- 仅在 **已有标注患者** 时表现提升。 | 与 **个人平均** 基线比较，MAE 改进 **0.199‑0.276**（p<0.05）。 |
| **[16] Investigating Labeler Bias in Face Annotation for Machine Learning** | 实验量化 **标注者种族/性别偏见** 对人脸标签的影响；指出 **标注者人口统计** 会系统性改变标注分布。 | - 采用 **多族群/性别** 图像集合；<br>- 统计 **偏见指数** 与 **标注一致性**。 | 强调在 **AI 伦理** 训练流水线中保持 **高透明度** 与 **偏见检测**。 |
| **[45] Diagnosis of Covid‑19 Via Patient Breath Data Using Artificial Intelligence** | 构建基于 **梯度提升树** 的 **呼气 VOC** 检测模型，实现 **COVID‑19** 快速点检。 | - 采集 **294 份呼吸**（142 人）并用 **5 传感器** 转为特征；<br>- 采用 **SMOTE** 处理不平衡；<br>- 最高 **Recall 95%（正例）**，**Accuracy 96%（负例）**。 | 为 **POCT**（现场检测）提供低成本、机器学习驱动的方案。 |

*科普*: 医疗预测模型往往需要捕捉每位患者的独特差异，混合效应随机森林正是把“总体规律”与“个人特征”对应起来；而标注偏见实验提醒我们，数据背后的人为因素同样会影响模型公正性。

---

### 7️⃣ 自监督、控制与强化学习  

| 论文 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|-----------|
| **[7] SMART: Self‑supervised Multi‑task pretraining with contRol Transformers** | 为 **序列决策**（控制）任务提供统一 **控制‑Transformer** 预训练框架；引入 **控制‑中心目标**（短/长期控制信息）进行自监督学习。 | - 多任务 **序列‑to‑sequence** 预训练；<br>- 设计 **Control‑Transformer** 与 **控制‑
