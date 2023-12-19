# 2023-12-15 · cs.LG · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑12‑15 cs.LG 每日研究动态报告**  

---

## Ⅰ. 研究全景与热点概览  

本日 cs.LG（机器学习）分区共收录 **73 篇** 论文，整体可以划分为以下七大热点方向：

| 序号 | 热点方向 | 主要议题 | 代表性工作（论文编号） |
|------|----------|----------|------------------------|
| 1 | **模型压缩与自动化训练** | 结构化剪枝、一次性训练、搜索空间自动构建 | [2] OTOv3、[1] 稀有事件预测（权重约束） |
| 2 | **高阶图与图结构学习** | 可微邻居采样、相对熵强化、超图无消息传递 | [5] Neural Gaussian Similarity、[17] GraphRARE、[24] Hypergraph‑MLP、[6] Combinatorial Complexes |
| 3 | **因果推断与因果图学习** | 转移熵构图、GNN 因果能力强化、假不变性诊断 | [3] CGAD、[12] Rethinking Causal Relationships、[21] Diagnosing Fake OOD Invariance |
| 4 | **时序模型、异常检测与雷达信号** | 多变量异常检测、雷达脉冲分割、分段学习 | [4] Multi‑stage Radar Pulse Segmentation、[3] CGAD、[1] 稀有事件预测 |
| 5 | **噪声标签学习 / 弱监督** | 部分标签学习+负学习、自动标签消歧、对比正则 | [7] NPN、[8] 对抗鲁棒 k‑means、[11] 可靠预测区间 |
| 6 | **安全、可靠性与可验证性** | 验证友好网络、SOTIF 误差模型、置信区间、对抗防御 | [20] VNN、[10] STEAM & MoSAFE、[11] 可靠预测区间、[31] Fragility/Robustness/Antifragility |
| 7 | **联邦学习、分布式与多模态** | 参数/预测后验融合、模型聚合、跨模态对齐、可持续 AI | [30] β‑Predictive Bayes、[41] FedMLP、[40] OT‑MoE、[57] FuseMix、[48] GreenLightningAI、[42] Simple Weak Coresets |

其余论文遍及 **强化学习新范式、科学机器学习、材料属性预测、数字孪生、医学影像、自然语言处理等**，形成了跨学科、跨应用的丰富研究生态。

---

## Ⅱ. 详细方向分析与代表性工作  

### 1️⃣ 模型压缩与自动化训练  

| 编号 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|----------|
| **[2] OTOv3** | 第三代 **Only‑Train‑Once** 框架，实现一次性训练‑压缩，无需后期微调。 | (i) 自动构建搜索空间（依赖图分析）<br>(ii) **Dual Half‑Space Projected Gradient (DHSPG)** 与层次化 **H2SPG** 解层次结构稀疏化问题<br>(iii) 通过 DHSPG/H2SPG 结果与依赖图自动生成子网络 | 在结构化剪枝与 NAS 基准上均达到或超过 SOTA，代码即将开源 |
| **[1] Prediction of rare events** | 针对家庭设备失效的**罕见事件预测**，提出加权自回归逻辑回归模型，显式处理不平衡数据。 | 通过时间序列的 **co‑evolution** 引入权重约束，提升稀有事件的召回率。 | 在合成数据与真实家庭设备数据上均优于现有家电故障预测方法。 |

*趋势*：压缩技术正从手工剪枝向 **全自动、端到端、一遍训练** 迁移，主要功力在 **搜索空间的自动化** 与 **可微稀疏优化**（如 DHSPG）。  

---

### 2️⃣ 高阶图、图结构学习与超图  

| 编号 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|----------|
| **[5] Neural Gaussian Similarity (NeuralGauSim)** | 用 **可微采样** 替代最近邻非可微采样，实现端到端 **差分图结构学习**。 | 引入 **Bell‑shaped Gaussian Similarity (GauSim)** 与可学习的 **NeuralGauSim**；利用 **重参数化技巧** 进行梯度传播；提出转移图降低大规模图复杂度。 | 在多领域图数据上证明了采样非最近邻仍能提升结构学习效果。 |
| **[17] GraphRARE** | 通过 **相对熵 (relative entropy)** 与 **深度强化学习** 优化图拓扑，解决 **异质图**（节点特征差异大）上的表达不足。 | 定义节点相对熵度量并利用强化学习挑选信息节点、剔除噪声节点；在 7 个真实数据集上提升节点分类。 | 适用于异质图、远跳邻关系稀疏的场景。 |
| **[24] Hypergraph‑MLP** | **无消息传递** 的超图学习方案，使用 **超图平滑损失** 直接监督 MLP。 | 将超图结构信息嵌入损失函数，避免模型在推理时依赖结构，显著提升推理速度并增强对结构扰动的鲁棒性。 | 超图节点分类实验表明性能与消息传递基线相当，且推理快数十倍。 |
| **[6] Combinatorial Complexes** | 重新审视 **cell complexes** 与 **hypergraphs** 的差异，提出 **combinatorial complex** 兼容两者的集合型与层次型关系。 | 通过理论对比阐明两种高阶结构的优势场景，并给出小规模数值实验展示其在学习任务中的灵活性。 | 为后续高阶图神经网络提供统一建模框架。 |

*趋势*：图学习正从 **邻居采样** 向 **可微、结构可调**（强化学习、相对熵）演进，且 **高阶表示（超图、cell/combinatorial complex）** 获得更多关注，以捕获多体或层次关系。

---

### 3️⃣ 因果推断、因果图与 OOD 泛化  

| 编号 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|----------|
| **[3] CGAD** | 用 **Transfer Entropy** 构建多变量时间序列的 **因果图**，结合 **加权图卷积网络** 与 **因果卷积** 完成异常检测。 | 通过 **median absolute deviation** 正规化提升异常分数的鲁棒性；显著提升 9%（三指标平均）相较于 SOTA。 | 多个真实多变量时间序列异常检测数据集。 |
| **[12] Rethinking Causal Relationships Learning in GNNs** | 构造 **可控因果数据集**（已知因果结构），系统评估现有 GNN 在因果学习上的局限。随后提出 **轻量可适配 GNN 模块** 以提升因果捕获能力。 | 通过理论保障的合成数据验证模块有效；在真实数据上进一步实验。 |
| **[21] Diagnosing and Rectifying Fake OOD Invariance** | 揭示 **Invariant Representation Learning (IRL)** 中的 **假不变性 (fake invariance)**，并提出基于 **条件互信息** 的 **重结构因果模型 (RS‑SCM)** 来同时捕获 spurious 与 fake invariant 特征。 | 在 IRL 家族 (InvRat) 基础上插入 **feature selection subnet**，交替优化实现假不变性纠正。 | 多个 OOD 基准实验表明方法优于现有因果校正手段。 |
| **[55] Towards Context‑Aware Domain Generalization** | 将 **上下文（同域样本集合的置换不变表示）** 引入 **Marginal Transfer Learning**，给出理论 **必要条件** 用于判断何时可提升 DG。 | 通过实验验证可区分有益与有害的分布漂移场景，提供模型选择准则。 | 多任务 DG 实验。 |

*趋势*：对 **因果结构的显式建模** 成为提升 **异常检测、OOD 泛化** 的关键手段，尤其是 **Transfer Entropy、条件互信息** 等信息论工具被广泛采用；同时，**假不变性** 的诊断与纠正成为安全可靠 AI 的新热点。

---

### 4️⃣ 时序模型、雷达信号与多变量异常检测  

| 编号 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|----------|
| **[4] Multi‑stage Learning for Radar Pulse Activity Segmentation** | 首个针对 **交错雷达信号** 的 **端到端多阶段分割** 框架，逐层细化 **脉冲活动掩码**。 | 简单且有效的多阶段架构，兼顾 **多通道定位**；提供全新雷达数据集的基准。 | 在新建雷达数据集上显著优于若干参考模型。 |
| **[3] CGAD**（同上） | 关注多变量时间序列异常检测，利用因果图提升检测精度。 |
| **[1] 稀有事件预测**（同上） | 通过 co‑evolution 时间序列预测家庭设备罕见故障。 |
| **[36] Deep Unsupervised Domain Adaptation for Time Series Classification** | 建立 **7 个时序 UDA 基准**，提供统一评估平台（Inception 预训练等）。 | 为时序 UDA 研究提供标准化数据集和代码。 | 多领域时序分类任务。 |

*趋势*：在 **雷达信号** 与 **多变量时序** 领域，**端到端分割** 与 **因果图结合的异常检测** 正在取代传统单通道、短序列处理，强调 **跨通道、跨时段的全局建模**。

---

### 5️⃣ 噪声标签学习、弱监督与自适应标签消歧  

| 编号 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|----------|
| **[7] NPN** | 将 **Partial Label Learning (PLL)** 与 **Negative Learning (NL)** 融合，**自适应划分候选/补充标签**，提供硬/软消歧机制并加入 **一致性正则**。 | 通过全数据驱动的标签空间划分，无需预设干净样本比例；在合成及真实噪声数据上超越 SOTA。 |
| **[8] Adversarial Robustness on Image Classification with k‑means** | 探索 **k‑means** 对抗攻击的脆弱性，引入 **对抗训练** 并分析 **增量攻击强度、参数初始化、连续学习** 对稳健性的影响。 | 将无监督聚类与对抗防御相结合，提供新颖的安全评估视角。 |
| **[11] Reliable Prediction Intervals with Regression Neural Networks** | 将 **Conformal Prediction** 与回归 NN 结合，生成在 **TEC 预测** 等实际任务中 **可靠且紧凑** 的置信区间。 | 在四个基准以及 11 年 TEC 数据上验证校准性。 |
| **[43] Reliable Probabilistic Classification with Neural Networks** | 基于 **Venn Prediction** 提出五种 NN 版 VP 方法，显著提升概率预测的校准度。 | 四个基准实验验证。 |
| **[31] Fragility, Robustness and Antifragility in Deep Learning** | 通过 **synaptic filter** 定量评估网络参数在干净/对抗样本上的 **脆弱/鲁棒/抗脆弱** 特性，并利用筛选后的鲁棒/抗脆弱参数进行再训练提升鲁棒性。 | 在 ResNet、ShuffleNet 等网络上实现对抗精度提升。 |

*趋势*：**标签噪声** 与 **模型不确定性** 研究正向 **可解释的消歧 / 可靠区间** 迁移，**对抗鲁棒** 与 **概率校准** 成为评估新模型的重要维度。

---

### 6️⃣ 安全、可验证性与可靠推断  

| 编号 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|----------|
| **[20] VNN** | 提出 **Verification‑Friendly Neural Networks**，通过 **后训练优化** 在保持预测性能的同时提升形式化验证的可行性。 | 兼容现有 DNN，显著降低验证时的 over‑approximation。 |
| **[10] STEAM & MoSAFE** | 在 **SOTIF** 框架下细化 **Temporal Error and Failure Model (STEAM)**，并提供 **Model‑based SOTIF Analysis (MoSAFE)** 通过 **最弱前件（weakest pre‑condition）** 推导模块级错误序列。 | 案例：自动速度控制功能的安全分析。 |
| **[11] (同上)** | Conformal Prediction 为实际工程（TEC）提供 **可校准置信区间**。 |
| **[31] (同上)** | 通过 **fragility/robustness/antifragility** 指标实现对网络参数的安全属性量化。 |
| **[72] Fast Decision Boundary based OOD Detector** | 利用 **决策边界距离的闭式下界** 进行 OOD 检测，无需额外辅助模型，计算开销极低。 | 在多尺度实验中匹配或超过 SOTA。 |

*趋势*：**形式化安全 (formal verification)、SOTIF、置信区间** 等手段正被系统化，引入 **可解释的错误序列模型** 与 **高效 OOD 检测**，为 **AI‑enabled 关键系统** 提供理论与工具支撑。

---

### 7️⃣ 联邦学习、分布式与多模态协同  

| 编号 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|----------|
| **[30] Calibrated One Round Federated Learning** | 提出 **β‑Predictive Bayes**：在全局预测后验上 **插值** (β) 介于 **乘积 与 混合** 之间，显著提升全局模型的 **校准度**。 | 一轮聚合后再 **蒸馏** 为单模型；在回归+分类任务上验证。 |
| **[41] Dynamic Heterogeneous Federated Learning (FedMLP)** | 引入 **多层原型 (multi‑level
