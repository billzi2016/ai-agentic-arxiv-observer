# 2023-08-16 · cs.LG · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑08‑16 **cs.LG** 研究动态报告  
（共 43 篇论文，按照主题聚类并逐篇概述，兼顾非专业读者的可读性）

---

## 1️⃣ 当日热点方向概览  

| 方向 | 涉及篇目 | 研究驱动因素 |
|------|----------|---------------|
| **① 图神经网络（GNN）表达能力、鲁棒性与持续学习** | 2、9、15、16、21、11、12、24、23 | ① 需求更强的子图计数、结构泛化；② 对抗攻击与分布漂移（OOD）威胁；③ 连续学习场景下的图结构演化；④ 隐私保护与不平衡数据 |
| **② 大模型压缩、量化与高效推理** | 3、7、14、40、43、30、31 | ① 资源受限设备的部署需求；② 对抗鲁棒性与容错性兼顾；③ 通过二阶梯度、稀疏化或混合专家提升算力效率 |
| **③ 自监督/迁移学习在科学预测中的应用** | 4、27、29、34、30 | ① 传统数值模拟成本高；② 缺乏标注数据的实验科学场景；③ 通过物理约束或大模型预训练提升样本效率 |
| **④ 联邦学习、去中心化优化与超参数调度** | 18、35、37、22 | ① 隐私法规与数据孤岛；② 异构设备资源差异；③ 超参数调优与收敛速度成为瓶颈 |
| **⑤ 可解释性、安全性与可靠性** | 8、10、13、14、19、28、38、42 | ① 对模型决策透明度的需求（医疗、能源、工业）；② 对抗、异常检测、信息共享等安全威胁的防御 |
| **⑥ 物理驱动机器学习（Physics‑Informed）** | 29、39、27、34、41 | ① 需要满足已知物理规律的预测；② 通过物理约束加速收敛与提升可信度 |

> **核心趋势**：从“单模型、离线训练”向 **“跨域、在线、可解释、资源受限”** 的多维度融合发展。图结构数据、时序/时空大模型与物理约束交叉成为创新热点。

---

## 2️⃣ 代表性工作细读（按方向分组）

### 2.1 图神经网络（GNN）系列

| 编号 | 论文标题 | 核心贡献 & 方法 | 任务/实验 |
|------|----------|----------------|-----------|
| **[2] S‑Mixup** | *Structural Mixup for Graph Neural Networks* | ① 在 **节点分类** 中引入结构感知的 mixup；② 通过 **pseudo‑label + confidence** 组建混合池；③ 使用 **梯度边选择** 将高梯度边接入 mixup 节点。 | 在 7 个真实基准（包括异质图）上显著提升鲁棒性，尤其在 **heterophilous**（同类节点不连通）情形。 |
| **[9] 表达能力与对抗鲁棒性** | *Expressivity of Graph Neural Networks Through the Lens of Adversarial Robustness* | ① 设计 **子图计数攻击** 来衡量 GNN 对特定结构的感知；② 发现即使是理论上更强的 GNN，面对微小结构扰动也会 **失效**。 | 在 Cora、PubMed 等数据上对比 GIN、PNA 等模型，展示计数准确率随扰动急剧下降。 |
| **[11] DeSCo** | *Towards Generalizable and Scalable Deep Subgraph Counting* | ① **Canonical partition** 将大图分解为不重叠子邻域；② 使用 **异构子图 GNN** 实现局部计数；③ **Gossip propagation** 通过可学习门聚合邻域计数。 | 在 8 大真实图数据上 **MSE 提升 137 倍**，且保持多项式时间复杂度。 |
| **[15] Survey** | *The Expressive Power of Graph Neural Networks: A Survey* | 系统归纳 **三大提升路线**：① 特征增强（如高阶特征）；② 拓扑增强（如子图计数、结构编码）；③ 架构增强（如注意力、可微分排序）。 | 为后续工作提供统一概念框架与开源代码仓。 |
| **[16] RAM‑CG** | *Graph Relation Aware Continual Learning* | ① **Relation‑discovery 模块** 自动挖掘边背后的潜在关系；② **Task‑awareness mask** 控制跨任务信息流；③ 通过 **参数共享 + 任务专有 mask** 解决模型膨胀。 | 在 CitationNet、OGBN‑arxiv、TWITCH 三数据集上分别提升 **2.2% / 6.9% / 6.6%**。 |
| **[21] OOD‑GMixup** | *Graph Out‑of‑Distribution Generalization with Controllable Data Augmentation* | ① 使用 **图 rationale** 去除噪声子结构；② 在 **metric 空间** 上进行 **可控混合** 产生虚拟 OOD 样本；③ 基于 **极值理论** 的 OOD 校准度量。 | 在 5 大图分类基准（如 MUTAG、PROTEINS）上克服规模/密度漂移，显著超越最先进的 OOD 方法。 |
| **[23] PVGAE** | *Private Variational Graph AutoEncoders* | ① 将 VGAE **拆分** 为 **敏感 / 非敏感** 两套编码器；② 引入 **独立分布正则化**（mutual‑information 视角）强制两编码器互相独立。 | 在 Cora、Citeseer、Pubmed 上同时提升 **节点分类精度** 与 **属性推断防御**。 |
| **[24] Dual‑TS** | *Dual‑Branch Temperature Scaling Calibration for Long‑Tailed Recognition* | ① 为 **少数类** 设计 **双分支温度标度**，分别学习全局与少数类温度；② 提出 **Esbin‑ECE** 解决传统 ECE 在长尾分布上偏向少数类的缺陷。 | 在 ImageNet‑LT、iNaturalist 等长尾数据集上取得 **SOTA** 校准分数。 |
| **[12] Epicure** | *Distilling Sequence Model Predictions into Patterns* | ① 将 **beam‑search 输出** 映射到 **pattern 格子**，逐层抽象得到更通用的 **命名模式**；② 在 **函数命名** 与 **异常命名检测** 两任务上，实现 **61%** 的相对提升。 | 适用于需要高精度、低召回的代码智能辅助场景。 |

**非专业解释**：这些工作大多在“把图（社交网络、分子结构等）喂给机器学习”时，尝试让模型**看懂结构细节**、**抵抗恶意扰动**、**在不断出现新图时保持记忆**，并且在数据不均衡、隐私受限的情况下仍然保持可靠。  

---

### 2.2 大模型压缩、量化与高效推理

| 编号 | 论文标题 | 创新点 |
|------|----------|--------|
| **[3] 双掩码 ECCT** | *How to Mask in Error Correction Code Transformer* | ① 基于 **系统编码** 设计 **两套 mask** 并行自注意力；② 降低计算量并提升 **ECC 译码** 性能。 |
| **[7] 对抗鲁棒性的压缩基准** | *Benchmarking Adversarial Robustness of Compressed Deep Learning Models* | 首次提供 **剪枝 + 多种攻击** 的全方位基准，发现 **剪枝不削弱** 对抗鲁棒性。 |
| **[14] Winograd 容错** | *Exploring Winograd Convolution for Cost‑effective Neural Network Fault Tolerance* | ① 系统评估 **Winograd** 在不同层/粒度的容错性；② 与 **TMR、故障感知再训练、受约束激活** 结合，可 **降低 55.77%** 设计开销。 |
| **[30] LLM4TS** | *Aligning Pre‑Trained LLMs as Data‑Efficient Time‑Series Forecasters* | ① 两阶段微调：**时间序列对齐** + **预测微调**；② **两层聚合** 捕获多尺度信息；③ 在 7 数据集上实现 **few‑shot** 最佳。 |
| **[40] BREATHE** | *Second‑Order Gradients and Heteroscedastic Emulation based Design Space Exploration* | ① 结合 **二阶梯度** 与 **异方差 surrogate** 实现 **向量/图结构** 的高效多目标搜索；② 在真实工程基准上比传统 BO 提升 **64%‑2100%**。 |
| **[43] FineQuant** | *Fine‑Grained Weight‑Only Quantization for LLMs* | ① 仅使用 **权重量化**（无需微调）即支持 **Mixture‑of‑Experts** 与稠密模型；② 动态寻找 **量化粒度** 与 **GPU GEMM** 实现 **3.65×** 吞吐提升。 |
| **[35] FedPop** | *Federated Population‑based Hyperparameter Tuning* | ① 将 **进化算法** 与 **联邦学习** 结合，实现 **在线** 超参数搜索；② 同时调优 **客户端/服务器** 超参数，在 **Non‑IID ImageNet‑1K** 上显著提升性能。 |
| **[37] pFedHR** | *Towards Personalized Federated Learning via Heterogeneous Model Reassembly* | ① **模型重组** 在服务器端为每个客户端生成专属子模型；② 动态生成多样化候选，降低公开数据偏差。 |
| **[22] 两层 Softmax‑ReLU 回归** | *Convergence of Two‑Layer Regression with Nonlinear Units* | ① 解析 **Hessian** 的闭式表达，证明 **Lipschitz** 与 **PSD** 性质；② 提出 **近似牛顿贪心** 收敛算法。 |
| **[18] DFedADMM / DFedADMM‑SAM** | *Dual Constraints Controlled Model Inconsistency for Decentralized Federated Learning* | ① 用 **ADMM** 引入 **对偶变量** 控制去中心化模型不一致；② **SAM** 进一步提升平坦性，缓解本地过拟合。 |

**非专业解释**：这些工作围绕 **“让大模型跑得更快、更省电、更适合边缘设备”** 展开。关键思路包括 **结构化剪枝、量化、对抗鲁棒性评估、以及在分布式环境下的协同超参数搜索**，都直接服务于工业、移动端与云端的部署需求。

---

### 2.3 自监督 / 迁移学习在科学预测中的应用

| 编号 | 论文标题 | 方法 & 关键发现 |
|------|----------|----------------|
| **[4] Self‑Supervised 在分子外推** | *Is Self‑Supervised Pretraining Good for Extrapolation in Molecular Property Prediction?* | 建立 **实验框架**，证明自监督可以学习 **相对趋势**（而非绝对值），从而在 **属性外推** 任务上提升 **相对误差**。 |
| **[27] 核心‑NN 预测废燃料特性** | *Fast Uncertainty Quantification of Spent Nuclear Fuel with Neural Networks* | 用 **CASMO5** 生成训练数据，构建 **全连接 NN** 预测 **衰变热 / 同位素浓度**，实现 **10×** 以上加速且保留高精度。 |
| **[29] PINN 训练指南** | *An Expert's Guide to Training Physics‑informed Neural Networks* | 系统 **最佳实践**（激活、采样、损失权衡）+ **JAX 库**，在 6 大基准上实现 **SOTA** 收敛速度。 |
| **[34] LSTM 预测 GRACE 加速度** | *LSTM‑Based Forecasting Model for GRACE Accelerometer Data* | ① 对 **GRACE/GRACE‑Follow‑On** 三轴加速度进行 **缺失填补** 与 **短期预测**；② LSTM 在 **MAE** 上优于线性基线。 |
| **[30] LLM4TS（同上）** | 同上 | 将 **大型语言模型** 迁移到 **时序** 任务，通过 **双层聚合** 捕获多尺度信息。 |

**非专业解释**：传统科学模拟往往耗时数小时甚至数天。通过 **自监督预训练** 与 **物理约束** 的深度网络，可以 **在几秒钟内** 给出近似
