# 2021-11-17 · cs.LG · Part 1/1

> 论文数：38 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑11‑17 cs.LG 每日研究动态报告  

**数据来源**：本日 arXiv cs.LG 分类下 38 篇论文的标题与摘要。  
**编写原则**  
- 完全基于摘要，严禁捏造。  
- 保留所有专有名词、模型、数据集等英文原文。  
- 结构化、层次清晰，兼顾专业深度与科普可读性。  
- 对同一研究方向先概括共性，再分别指出每篇论文的创新点与区别。  

---

## 一、全局热点概览

| 研究主题 | 涉及篇目（序号） | 关键关键词 |
|----------|------------------|------------|
| **公平性、可解释性与可信预测** | 2, 6, 13, 18, 20, 23 | fairness testing, CONFAIR, Trustworthy Long‑tailed Classification, Membership Inference Attacks, uncertainty quantification, Pairwise Permutation Algorithm |
| **隐私保护 + 联邦学习** | 14, 27, 30, 36 | vertical federated learning (MICS), DP‑FedAvg, DP‑SCAFFOLD, FLSys |
| **鲁棒性、可验证性、OOD** | 10, 25, 29, 31 | ReLU polytope traversal, OOD test paradigm, SmoothMix, Fast BATLLNN |
| **高效学习（资源受限）** | 4, 11, 12, 17, 35 | label‑efficient two‑sample test, fast machine unlearning, post‑silicon self‑learning tuning, surrogate‑assisted GA, low‑precision decentralized training |
| **强化学习与层次结构** | 3, 24, 25 | SEIHAI (MineRL), Aggressive Q‑Learning with Ensembles (AQE), online learning fast rates |
| **图神经网络 & 时空建模** | 8, 26, 32 | GNN‑RNN crop yield, IV‑GNN (interval‑valued), GAETS (battery) |
| **代码理解与生成模型** | 5, 28 | GN‑Transformer, GFlowNet Foundations |
| **大型数据集 & 平台建设** | 33, 34, 37, 38 | The People’s Speech, personalized FL via local memorization, NBA outcome prediction, health‑inequality ML platform |
| **其他新颖方向** | 1, 7, 9, 15, 16, 19, 21, 22 | ordinal regression (CORN), random‑graph neuromorphic NN, non‑parametric online learning, outlier‑robust aggregation, protocol analysis, DP graph generation, data‑representation impact, airport taxi prediction |

从整体来看，**“可信 AI”**（公平、隐私、鲁棒、可解释）仍是主流驱动力；与此同时，**资源受限的高效学习**（少标签、少计算、低精度）得到持续关注；**图结构建模**在时空预测、参数估计等实际任务中继续扩展；**联邦学习**与**差分隐私**的结合进入更多细分应用（信用评分、负荷预测、移动端）。下面逐主题展开。

---

## 二、主题深度解析

### 2.1 公平性、可解释性与可信预测  

#### 共同挑战  
- **偏差检测与纠正**：在图像、人脸、长尾分类等高风险场景，传统指标（准确率）不足以衡量模型是否对不同子群体一视同仁。  
- **解释可信度**：生成的解释（特征重要性、局部解释）往往缺少不确定性度量，导致决策者难以判断解释是否可靠。  
- **隐私与安全的交叉**：模型的过度自信会在一定程度上抵御成员推断攻击（MIAs），但也会导致错误预测的风险加大。

#### 代表性工作  

| 序号 | 论文标题 | 方法核心 | 亮点/差异 |
|------|----------|----------|-----------|
| **2** | **Fairness Testing of Deep Image Classification with Adequacy Metrics**（DeepFAIT） | ① 通过神经元选择定位“公平相关”神经元 ② 多粒度**adequacy metrics**量化模型公平性 ③ 测试选择算法高效修复不公平 | 首个专门针对高维视觉模型的公平性测试框架，提供了从神经元层面到全局公平度的完整闭环。 |
| **6** | **CONFAIR: Configurable and Interpretable Algorithmic Fairness** | 将用户自定义**公平约束**直接嵌入模型优化过程；通过特征重要性解释实现**可解释性** | 解决了现有公平算法缺少用户可指定公平标准的问题，兼顾透明度与可配置性。 |
| **13** | **Trustworthy Long‑tailed Classification**（TLC） | 在 **Ensemble + Dempster‑Shafer Evidence Theory** 中融合每个专家的 **Evidence‑based Uncertainty (EvU)**；**动态专家参与**降低计算 | 兼顾长尾分类的 **性能** 与 **可信度**，首次把不确定性评估与专家调度结合，适用于安全关键场景。 |
| **18** | **To Trust or Not To Trust Prediction Scores for Membership Inference Attacks** | 通过 **GAN** 生成大量“似是而非”的样本，展示深度模型的**过度自信**反而是 **MIAs** 的天然防御 | 揭示了 “模型置信度高” 与 “隐私泄露风险低” 之间的 **负相关**，对安全评估提供了新视角。 |
| **20** | **Uncertainty Quantification of Surrogate Explanations: an Ordinal Consensus Approach** | 对多个 **bootstrap surrogate 解释器** 进行 **ordinal consensus**，构建不确定性评分并可视化 | 首次将 **序数共识** 引入解释器集合，帮助使用者辨别解释的可靠区间。 |
| **23** | **Interpretable Models via Pairwise permutations algorithm**（PPA） | 基于 **Permutation Importance** 的 **pairwise permutation** 设计，抑制特征间相关性对重要性估计的干扰 | 通过 **配对置换** 消除相关特征的偏置，提升解释的统计可靠性，已在微生物组数据上验证。 |

**综合评价**  
- **方法层面**：从 **神经元层面**（DeepFAIT）到 **全局约束层面**（CONFAIR）再到 **集合证据融合**（TLC），方向多样但目标统一——**让模型行为可度量、可调控**。  
- **创新点**：DeepFAIT 的“公平神经元”概念、CONFAIR 的**用户可配置公平约束**、TLC 的**证据理论+动态专家**、PPA 的**配对置换**，均填补了对应细分子领域的空白。  
- **趋势**：未来研究或会进一步 **将公平约束与不确定性评估统一到同一优化框架**，并探讨 **跨模态（图像+文本）公平评估** 的可行性。

---

### 2.2 隐私保护 + 联邦学习  

#### 共同挑战  
- **数据孤岛**：不同行业、不同公司拥有互补特征，却受 **数据隐私法规** 限制难以直接共享。  
- **模型与通信的隐私风险**：在联邦学习中，服务器既是聚合者也是潜在的窥探者，需要 **端到端差分隐私** 以及 **安全聚合**。  
- **异构数据**（横向 vs. 纵向）和 **非独立同分布（non‑IID）** 对算法收敛与性能的冲击。

#### 代表性工作  

| 序号 | 论文标题 | 场景/数据 | 隐私技术 | 主要贡献 |
|------|----------|----------|----------|----------|
| **14** | **A Vertical Federated Learning Method For Multi‑Institutional Credit Scoring: MICS** | 跨行业信用评分（横向/纵向混合） | **MICS 框架**：在不泄露原始特征的前提下共享 **模型中间表示** | 首次在 **多机构、跨行业** 场景下演示可行的 **垂直联邦学习**，在多个数值数据集上实现了显著精度提升。 |
| **27** | **Privacy‑preserving Federated Learning for Residential Short Term Load Forecasting** | 智能电表负荷数据 | **差分隐私 + Secure Aggregation** | 实证表明 **DP‑FedAvg** 与 **Secure Aggregation** 的组合在 **负荷预测** 中几乎不牺牲精度，同时实现了近乎 **完整的隐私保护**。 |
| **30** | **Differentially Private Federated Learning on Heterogeneous Data**（DP‑SCAFFOLD） | 异构用户数据（非 IID） | **DP‑SCAFFOLD**：在 **SCAFFOLD** 基础上加入 **DP** 噪声，适用于 “honest‑but‑curious” 服务器 | 理论证明了 **凸/非凸目标** 的收敛率，实验显示在 **高异构** 环境下优于 **DP‑FedAvg**。 |
| **34** | **Personalized Federated Learning through Local Memorization** | 多客户端图像/文本任务 | **全局模型 + 本地 k‑NN 记忆**（基于全局特征空间） | 在 **个性化** 场景下显著提升 **准确率** 与 **公平性**，给出 **二分类的泛化界**。 |
| **36** | **FLSys: Toward an Open Ecosystem for Federated Learning Mobile Apps** | 移动端感知数据（HAR、情感分析） | **模块化 FL 框架 + 隐私保护机制**（如 DP、加密） | 通过 **Android + AWS** 实现了 **多模型并发**、**资源感知** 的联邦学习系统，展示了真实手机上的 **可用性** 与 **隐私**。 |
| **19** | **Network Generation with Differential Privacy** | 图数据生成 | **DP‑SGD + Wasserstein GAN**（边列表生成） | 第一次把 **差分隐私** 与 **生成对抗网络** 结合，用 **边‑差分隐私** 生成 **高保真度** 的合成网络。 |

**综合评价**  
- **技术层面**：从 **模型参数共享**（MICS）到 **全局‑本地混合记忆**（34），再到 **端到端差分隐私 + 安全聚合**（27、30），研究呈现 **“隐私保留 + 任务协同”** 的多元路径。  
- **创新点**：MICS 通过 **特征对齐层** 把横纵向数据桥接；DP‑SCAFFOLD 在 **控制方差** 的基础上加入 **DP**，解决了 **异构数据下的隐私‑效用权衡**；FLSys 的 **开放生态** 促进了 **产业落地**。  
- **趋势**：我们预计 **纵向联邦学习** 会结合 **安全多方计算（MPC）** 与 **同态加密** 进一步提升跨机构协同；同时 **差分隐私** 将向 **任务感知**（如只保护关键特征）方向细化。

---

### 2.3 鲁棒性、可验证性、与 OOD（Out‑of‑Distribution）  

#### 共同挑战  
- **对抗扰动** 与 **分布漂移** 仍是深度模型在安全关键领域的主要威胁。  
- **验证** 与 **可解释性** 需要对模型输入空间的几何结构有更细粒度的了解。  

#### 代表性工作  

| 序号 | 论文标题 | 方法要点 | 评估目标 |
|------|----------|----------|----------|
| **10** | **Traversing the Local Polytopes of ReLU Neural Networks** | 构建 **ReLU 网络的局部多面体（polytope）邻接图**，遍历全部相邻多面体 | **网络属性验证**（稳健性、可解释性），提供完整 **输入空间映射** |
| **31** | **Fast BATLLNN: Fast Box Analysis of Two‑Level Lattice Neural Networks** | 针对 **Two‑Level Lattice (TLL) NN** 的 **盒形输出约束**，利用结构特性实现 **400×** 加速 | **快速区域验证**，适用于 **实时安全评估** |
| **29** | **SmoothMix: Training Confidence‑calibrated Smoothed Classifiers for Certified Robustness** | **Self‑mixup**：在 adversarial 方向上混合样本，抑制 **过度自信** 的 near‑off‑class 样本 | 提升 **ℓ₂ 认证鲁棒半径**，
