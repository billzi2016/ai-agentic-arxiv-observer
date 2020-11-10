# 2020-11-06 · cs.LG · Part 1/1

> 论文数：36 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑11‑06 机器学习（cs.LG）每日研究动态报告  

**数据来源**：本次报告覆盖 arXiv cs.LG 类别 2020‑11‑06 当天发布的全部 36 篇论文（标题+摘要），全部基于原文信息，未作任何捏造或推断。  

---

## 1. 本日热点方向概览  

| 序号 | 方向 | 涉及篇数 | 关键词（高频） |
|------|------|----------|----------------|
| ①   | 医疗健康与疫情预测 | 5 | COVID‑19 预测、医院资源规划、XAI、不确定性评估、私隐学习 |
| ②   | 联邦学习、隐私保护与分布式训练 | 7 | Federated Learning、Split Learning、异构标签/模型、NAS、自动调参、通信‑高效、容错 |
| ③   | 图神经网络（GNN）及其鲁棒性 | 5 | Heterogeneous GNN、功率控制、单点攻击、图查询、图表示学习并行化 |
| ④   | 深度学习模型结构创新 | 6 | 新激活函数（PFTS）、U‑Net 变体、Noise2Sim、时间‑频率表征、对象记忆、分子逻辑框架 |
| ⑤   | 优化与决策树/约束学习 | 4 | One‑Class Slab SVM、MIP‑决策树、Ridge‑FD、局部 SGD、控制收敛性 |
| ⑥   | 强化学习与模型‑价值等价 | 2 | Value‑Equivalence 原理、6G 中的多智能体 DRL |
| ⑦   | 不确定性、解释性与公平性 | 4 | Wasserstein‑公平解释、Feature‑Removal 统一视角、Underspecification、OOD 检测 |
| ⑧   | 领域特定预测（能源、交通、销售等） | 6 | 海面要素 U‑Net、AC‑OPF 推断、航空需求、销售预测、功率控制、牛只行为 |

> **整体趋势**：  
> - **隐私与分布式学习**继续成为主流，尤其在医疗、IoT 与移动设备上，出现了 **联邦 Split Learning、联邦 NAS、标签异构聚合** 等多样化方案。  
> - **图神经网络**的可解释性与安全性得到关注：从 **功率控制的异构 GNN 设计** 到 **单点对抗攻击**，以及 **复杂查询** 的神经链接预测。  
> - **模型解释与公平**的理论工具逐渐成熟，出现 **基于 Wasserstein 的偏差分解** 与 **特征移除统一框架**，对监管合规有直接支撑。  
> - 在 **医疗/疫情** 场景，**预测模型**、**不确定性评估** 与 **可解释性** 同时被强调，说明 AI 在高风险领域的落地仍需兼顾安全、透明。  
> - **结构创新**（激活函数、时频表征、U‑Net 变体）仍是提升模型性能的“低成本”路径。  

---

## 2. 代表性工作及核心贡献（按方向归类）

### 2.1 医疗健康与疫情预测  

| 编号 | 题目 | 主要贡献 | 任务场景 & 数据 |
|------|------|----------|-----------------|
| **[1]** | Predicting special care during the COVID‑19 pandemic | ① 两步模型：① 预测是否需要特殊护理（AU‑ROC 0.94），② 预测住院天数（RMSE 1.87，提升 77%）。② 使用 **Bayesian Optimisation** 自动挑选最佳机器学习模型。 | 巴西 COVID‑19 患者的实验室检查数据，面向医院容量规划。 |
| **[12]** | Explainable AI meets Healthcare: A Study on Heart Disease Dataset | 系统评估多种 **XAI** 技术（如 SHAP、LIME 等）在 **心脏病** 数据集上的可解释性与可信度，提供了在临床决策中选用解释方法的指引。 | 心血管疾病结构化数据，关注模型透明度。 |
| **[17]** | Trust Issues: Uncertainty Estimation Does Not Enable Reliable OOD Detection On Medical Tabular Data | 对 10 种 **不确定性估计** 方法在真实 **电子健康记录**（混合型表格）上的 **OOD** 检测进行系统实验，结果显示几乎所有方法均未能可靠识别异常患者。 | 医疗 Tabular 数据，强调实际 OOD 场景的挑战。 |
| **[11]** | Revisiting Model‑Agnostic Private Learning: Faster Rates and Active Learning | 引入 **Tsybakov Noise Condition** 为 **PATE** 框架提供更紧的学习速率；实验表明 **主动学习** 能显著节省隐私预算。 | 关注差分隐私学习的理论提升与实验验证。 |
| **[35]** | Curse of Small Sample Size in Forecasting of the Active Cases in COVID‑19 Outbreak | 通过 **特征选择**（相关系数、递归选择、Lasso）对比 **线性回归 / MLP / LSTM** 在活跃病例预测上的表现，指出 **样本量不足** 是导致中长期预测误差大的根本原因，仅能在 **3 天** 以内实现可靠预测。 | 全球 COVID‑19 切片数据，重点是样本规模对模型泛化的限制。 |

**共性与亮点**  
- **模型部署准备度**：① 通过高 ROC 与 RMSE 的指标直接提供医院决策支持；② 通过 **主动学习 + 隐私** 的组合探索更经济的隐私保护训练流程。  
- **不确定性与解释性**：两篇工作分别从 **不确定性估计**（[17]）和 **可解释性**（[12]）角度审视医疗模型的可靠性，提示在高风险领域仅追求准确率不足以获得临床信任。  
- **数据限制**：[#35] 明确指出 **样本规模** 对机器学习在疫情预测中的瓶颈，提醒后续工作在数据收集与共享上需要更多创新。

---

### 2.2 联邦学习、隐私保护与分布式训练  

| 编号 | 题目 | 创新点 | 场景/实验 |
|------|------|-------|-----------|
| **[9]** | FedSL: Federated Split Learning on Distributed Sequential Data in RNNs | 将 **Split Learning** 与 **Federated Learning** 结合，针对 **序列分段** 数据（如日志、时间序列）提出 **RNN‑split** 架构，保证隐私且在 **通信轮数** 更少的情况下达到更高精度。 | 合成与真实序列数据集，突出对 **多段序列** 的支持。 |
| **[13]** | Resource‑Constrained Federated Learning with Heterogeneous Labels and Models | 提出 **α‑加权聚合** 方案，兼顾 **标签异构** 与 **模型异构**，在 **Animals‑10** 上实现 **~16.7%** 的准确率提升，并在 **Raspberry Pi 2** 上验证了边缘部署可行性。 | 边缘设备、IoT 场景，强调低带宽与标签不一致。 |
| **[15]** | ASFGNN: Automated Separated‑Federated Graph Neural Network | 将 **GNN** 的 **消息传递** 与 **损失计算** 在客户端与服务器之间解耦，利用 **贝叶斯优化** 自动调参，显著提升 **非 IID** 图数据下的训练效率与准确率。 | 多种基准图数据集，展示 **分离‑联邦 GNN** 的优势。 |
| **[20]** | FDNAS: Improving Data Privacy and Model Diversity in AutoML | 结合 **Federated Learning** 与 **NAS**，提出 **Proxy‑less NAS** 在 **非 IID** 客户端上直接搜索网络结构；进一步的 **CFDNAS** 引入 **元学习** 使每个客户端得到专属模型。 | 多客户端、不同硬件限制的真实数据集，展示 **隐私‑高效–多样化** 的 NAS 流程。 |
| **[31]** | Highly Available Data Parallel ML training on Mesh Networks | 设计 **容错 all‑reduce** 方案在 **2‑D TPU mesh** 上绕过失效芯片，实验在 **ResNet‑50** 与 **BERT**（MLPerf v0.7）上显示 **几乎无性能损失**。 | 大规模 TPU 集群，关注 **硬件容错** 与 **训练可靠性**。 |
| **[16]** | Communication‑efficient Decentralized Local SGD over Undirected Networks | 将 **Local SGD** 与 **去中心化** 结合，对任意无向网络拓扑给出 **通信轮数** 与 **收敛误差** 的理论界限（仅需 **Ω(n)** 次通信即可实现 **O(1/(nT))** 收敛），并通过实验验证。 | 分布式学习理论与实证，突显 **通信‑效率**。 |
| **[32]** | Ridge Regression with Frequent Directions: Statistical and Optimization Perspectives | 证明 **Frequent Directions (FD)** 在 **Ridge 回归** 中对 **偏差/方差** 具 **常数因子相对误差**，并提出 **迭代 FD** 方案在优化层面保持高精度。 | 大规模线性回归，提供 **统计‑优化二合一** 的新视角。 |

**共性与亮点**  
- **隐私‑效率并重**：从 **FedSL**（序列隐私）到 **FDNAS**（端到端 NAS）再到 **ASFGNN**（图数据），所有方案都在 **降低通信/计算成本** 的同时保证 **数据不外泄**。  
- **异构性处理**：**标签异构**（[13]）和 **模型异构**（[15]）的显式设计凸显了真实联邦场景中 **数据分布不一致** 的难题。  
- **硬件容错**：**Mesh 网络容错**（[31]）为未来异构算力环境（TPU、GPU 互联）提供了实用的 **梯度聚合** 方案。  

---

### 2.3 图神经网络（GNN）及其安全、可解释性  

| 编号 | 题目 | 关键技术 | 实验/结论 |
|------|------|----------|-----------|
| **[6]** | Learning Power Control for Cellular Systems with Heterogeneous Graph Neural Network | 设计 **参数共享** 机制，使 **HetGNN** 满足 **功率控制** 的 **Permutation‑Invariant/Equivalent** 需求；显著降低样本与网络规模并保持相同的 **sum‑rate** 损失。 | 多用户多小区仿真，样本复杂度大幅下降。 |
| **[30]** | Single‑Node Attacks for Fooling Graph Neural Networks | 提出 **单节点攻击**：只扰动 **任意单一节点**（不必由攻击者自行选择）即可强制 GNN 对目标节点输出攻击者指定标签；对 **GCN、GraphSAGE、GAT、GIN** 以及多种鲁棒 GNN 均有效。 | 多真实图数据集，针对性攻击成功率显著高于已有方法。 |
| **[26]** | Complex Query Answering with Neural Link Predictors | 将 **神经链接预测器** 作为原子评估器，整体查询转化为 **可微分目标函数**；提供 **梯度搜索** 与 **组合搜索** 两种求解方案，在 **Hits@3** 上提升 **8‑40%**，且可解释中间原子解。 | 多知识图谱实验，未需大规模复杂查询训练数据。 |
| **[27]** | Massively Parallel Graph Drawing and Representation Learning | 开发 **MulticoreGEMPE**，利用 **OpenMP** (MIMD) 与 **AVX‑512** (SIMD) 实现 **图嵌入** 的 **信息熵最小化**；在 **多核 CPU** 上实现 **数十倍** 加速。 | 大规模图绘制与嵌入任务，展示 **并行化** 潜力。 |
| **[19]** | Deep learning architectures for inference of AC‑OPF solutions | 对 **AC‑Optimal Power Flow**（电网潮流优化）进行 **NN** 推断比较：全连接、卷积图、图卷积等；对 **回归**（发电机设定）与 **分类**（活跃约束集合）均提供 **显著计算加速**。 | 使用 IEEE 电网基准，展示 **图结构** 对电力系统推断的优势。 |

**共性与亮点**  
- **结构匹配**：在 **功率控制**（[6]）中指出 **任务的置换不变性** 与模型结构必须对应，否则性能急剧下降，这一原则也在 **单点攻击**（[30]）中被利用（攻击者利用模型对置换的敏感性）。  
- **安全与可解释并行**：**单节点攻击** 与 **复杂查询** 两篇共同聚焦 **GNN 的安全威胁** 与 **解释能力**，表明社区正在从 **攻击防御** 向 **可解释和防御统一** 方向迈进。  
- **并行计算**：**MulticoreGEMPE** 展示了 **CPU 向量化** 与 **多指令流** 在图嵌入上的价值，与 **去中心化 SGD**（[16]）形成互补，暗示未来 **大规模图学习** 将更加依赖 **硬件层面的并行优化**。  

---

### 2.4 深度学习模型结构创新  

| 编号 | 题目 | 创新结构 | 实验结果与意义 |
|------|------|----------|----------------|
| **[3]** | Parametric Flatten‑T Swish (PFTS) | 在 **ReLU** 基础上引入 **可参数化的 Flatten‑T** 与 **Swish** 组合，提升负向信息利用、降低偏置转移。 | 在 **SVHN** 多种 DNN 架构上提升 **0.31%‑71.83%** 分类精度，显示强大的 **非线性逼近能力**。 |
| **[18]** | Deep coastal sea elements forecasting using U‑Net based models | 提议 **三种 U‑Net 改进**：残差连接、并行卷积、非对称卷积；在 **荷兰海岸** 多步帧预测中，**并行+非对称** 结构取得最佳。 | 通过 2 年卫星观测（Copernicus）实现 **季节性** 预测，提升海面要素预报精度。 |
| **[23]** | Noise2Sim: Similarity‑based Unsupervised Deep Learning for CT Denoising | 首次
