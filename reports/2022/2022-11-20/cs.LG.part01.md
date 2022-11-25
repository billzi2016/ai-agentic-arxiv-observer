# 2022-11-20 · cs.LG · Part 1/1

> 论文数：40 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑11‑20  cs.LG（机器学习）研究动态报告**  
*基于当日 40 篇论文的标题与摘要，全面梳理核心贡献、技术特点、实验场景以及可能的研究趋势。报告全程中文，专有名词、模型/数据集名称均保留英文原文。为帮助非专业读者，文中加入了适度的科普解释。*  

---

## 1. 当日热点方向概览  

| 方向 | 代表论文 (标题) | 研究动机 | 主流技术路线 |
|------|----------------|----------|--------------|
| **模型稳健性与可解释性** | Instability in clinical risk stratification models using deep learning；Multi‑head Ensemble of Smoothed Classifiers for Certified Robustness；Adversarial Cheap Talk；GRACE: Lifelong Model Editing；Spectral Adversarial Training for Robust GNN | 深度模型在高风险/安全敏感场景（医疗、交通、对抗攻击）往往出现不稳定或易被破坏，需要量化、提升或修复其行为。 | 稳定性度量、随机性抑制、对抗训练、模型权重不变的编辑、证书化鲁棒性、信息论分析。 |
| **图神经网络 & 图对比学习** | Single‑Pass Contrastive Learning Can Work for Both Homophilic and Heterophilic Graph；Towards Generalizable Graph Contrastive Learning: An Information Theory Perspective；Spectral Adversarial Training for Robust Graph Neural Network；RHCO；IIE‑GNN；Multi‑head Ensemble… (SOME) | 图数据的结构多样（同质/异质、稀疏/噪声）导致传统 GNN 失效，需要更通用的学习目标、鲁棒性机制和可扩展架构。 | 单遍对比损失、信息上界指导的 GCL、光谱域扰动、关系感知对比学习、自动化节点级 NAS、内部 head 互教。 |
| **联邦学习 & 隐私保护** | Learning to Generate Image Embeddings with User‑level Differential Privacy；DYNAFED: Tackling Client Data Heterogeneity with Global Dynamics；Scalable Collaborative Learning via Representation Sharing | 多方协同训练必须在保证用户数据隐私的前提下，克服数据分布不均、通信开销大等瓶颈。 | 用户级 DP + 联合预训练、伪数据合成的全局轨迹、对比蒸馏式特征共享（无服务器参与）。 |
| **强化学习新范式** | Efficient Meta Reinforcement Learning for Preference‑based Fast Adaptation；SafeLight: A Reinforcement Learning Method toward Collision‑free Traffic Signal Control；Deep Reinforcement Learning Guided Improvement Heuristic for Job Shop Scheduling；Q‑Ensemble for Offline RL…；Let Offline RL Flow… | 传统 RL 依赖奖励信号或大量交互；实际系统常只有偏好、离线数据或安全约束。 | 偏好‑查询信息增益、残差 RL + 多目标奖励、图网络表示的改进搜索、超大批量 Q‑ensemble、基于 Normalizing Flow 的保守动作空间。 |
| **数据质量与噪声标签** | Learning from Long‑Tailed Noisy Data with Sample Selection and Balanced Loss；When Noisy Labels Meet Long Tail Dilemmas: A Representation Calibration Method；SplitNet: Learnable Clean‑Noisy Label Splitting for Learning with Noisy Labels | 真实数据常同时出现类别不平衡和标注噪声，直接训练会导致模型偏差。 | 样本过滤 + 均衡损失、基于对比学习的高斯分布校准、可学习的清噪分割模块+动态阈值。 |
| **自动化模型构建 & 理论分析** | MEESO: A Multi‑objectiv​e End‑to‑End Self‑Optimized Approach for Automatically Building Deep Learning Models；Convexifying Transformers: Improving optimization and understanding of transformer networks；Diffeomorphic Information Neural Estimation；Discrete Lagrangian Neural Networks with Automatic Symmetry Discovery | 让模型设计更高效、可解释，同时将深层网络的优化与物理/信息理论相结合。 | 多目标搜索（准确率+不确定性）、凸优化视角的自注意力、可微同胚映射估计 MI/CMI、从离散观测自动发现 Lagrangian 与守恒量。 |
| **高效数据利用 & 真实应用** | Minimizing the Accumulated Trajectory Error to Improve Dataset Distillation；Estimating Task Completion Times for Network Rollouts…；Machine Learning Methods for Anomaly Detection in Nuclear Power Plant Power Transformers；Heterogenous Ensemble of Models for Molecular Property Prediction；Petroleum prices prediction using data mining techniques – A Review | 在数据昂贵或安全 critical 的场景（医学影像、通信网络、核电站、化学分子、能源经济）必须压缩、加速或提升模型效能。 | 平坦轨迹正则化的 Dataset Distillation、分区回归 + 统计模型、堆叠集成 + 多特征气体分析、跨模态分子特征融合、系统性综述并分类预测模型。 |

> **科普小贴士**：  
> *“对抗训练”*指在训练时故意加入扰动，让模型学会抵御恶意攻击；  
> *“图对比学习（Graph Contrastive Learning, GCL）”*则是让网络通过对同一个图的不同“视图”进行区分，从而学习有用的节点/图表征；  
> *“用户级差分隐私（User‑level DP）”*保证即使攻击者看到整个模型，也很难逆推出任何单个用户的原始数据。

---

## 2. 模型稳健性与可解释性

### 2.1 临床风险模型的不稳定性  
**论文**：*Instability in clinical risk stratification models using deep learning*  
- **核心发现**：同一电子健康记录（EHR）数据、相同网络结构，重复训练多次后患者层面的预测结果差异显著，尽管整体 AUC 等全局指标保持不变。  
- **提出方法**：两套**稳定性度量**（基于患者级预测差异与模型输出分布），以及**训练随机性抑制策略**（如固定随机种子、增加样本重采样、集成等），在多个门诊预测任务上显著提升了患者级一致性。  
- **实验场景**：包括药物使用预测、再入院风险等 4 项典型 EHR 任务，使用公开的 MIMIC‑III 数据集。  

### 2.2 认证鲁棒性与对抗训练  
**论文**：*Multi‑head Ensemble of Smoothed Classifiers for Certified Robustness*（SOME）  
- **思路**：在单个 DNN 中加入多个**平滑 head**（通过高斯噪声平滑），并在 head 之间建立**余弦约束 + 环形教学**，实现类似 ensemble 的方差降低，却仅增加极少计算。  
- **结果**：在 CIFAR‑10/100、ImageNet 等基准上，SOME 的认证半径（certified radius）超过传统 Randomized Smoothing（RS）ensemble，同时训练/认证时间下降 3–5 倍。  

**论文**：*Spectral Adversarial Training for Robust Graph Neural Network*（SAT）  
- **创新**：在图的拉普拉斯谱空间构造对抗扰动，避免对离散结构直接进行不可微的修改。  
- **实验**：在 Cora、PubMed、Reddit、ogbn‑arxiv 四个数据集上，对比传统结构/特征攻击，SAT 在保持原始分类精度的前提下显著提升鲁棒性。  

### 2.3 对抗攻击的新场景：Cheap Talk  
**论文**：*Adversarial Cheap Talk* & *ACT*  
- **场景设定**：对手只能在受害者的观测向量后附加**确定性信息**（不干扰真实状态），模型称为 **Cheap Talk MDP**。  
- **算法**：使用元学习训练的 **Adversarial Cheap Talk (ACT)**，在仅改动观测的情况下仍能显著影响受害者的学习曲线（消极或积极）。  
- **意义**：揭示了 RL 系统在训练阶段对“信息注入”极其敏感，提示未来需在训练数据验证和模型鲁棒性上做更细致的防御。  

### 2.4 模型编辑与持续改进  
**论文**：*Aging with GRACE: Lifelong Model Editing with Discrete Key‑Value Adaptors*  
- **目标**：在部署后的大语言模型上实现**局部、可逆的编辑**（例如纠正某个错误事实），且不干扰其它功能。  
- **技术**：将编辑映射写入离散 **键‑值适配器**（不改动原始权重），实现 **上千次连续编辑**仍保持原模型性能。  
- **实验**：在 T5、BERT、GPT‑2 上针对事实纠错、情感迁移等任务进行评估，编辑后保留率（retain rate）显著高于基线编辑器。  

### 2.5 物理驱动的可解释模型  
**论文**：*Discrete Lagrangian Neural Networks with Automatic Symmetry Discovery*  
- **贡献**：学习离散 Lagrangian \(\mathcal{L}_d\) 与其**对称群**（如能量、动量守恒）—无需速度或动量观测，直接从离散轨迹中恢复守恒量。  
- **机制**：结合 Lie 群理论与变分误差分析，引入正则化项防止数值失稳。  
- **实验**：在摆、摆-弹簧、双摆等动力系统上，学习到的守恒量即使在噪声环境下仍保持高精度。  

**论文**：*Interpretable Scientific Discovery with Symbolic Regression: A Review*  
- **综述**：系统梳理了从遗传编程到深度学习（如 Deep Symbolic Regression）的方法，阐明了可解释性的优势与目前仍面临的可扩展性、噪声敏感等挑战。  

---

## 3. 图神经网络 & 图对比学习的快速进展

### 3.1 单遍 vs 双遍对比学习  
**论文**：*Single‑Pass Contrastive Learning Can Work for Both Homophilic and Heterophilic Graph*（SP‑GCL）  
- **问题**：传统 GCL 需要 **双向前向传播**（两次采样同一节点的邻居），计算成本高且在异质图上表现不佳。  
- **解决**：理论分析表明 **单遍邻域聚合** 在同质/异质图上都满足特征集中度（concentration）性质。基于此提出 **单遍无增强对比损失**，并给出误差上界。  
- **实验**：在 14 个公开数据集（包括 Cora、Cornell、Texas 等）上，SP‑GCL 在精度与时间上均优于 SOTA 双遍方法（如 GraphCL、GRACE）。  

### 3.2 信息论驱动的通用 GCL  
**论文**：*Towards Generalizable Graph Contrastive Learning: An Information Theory Perspective*（InfoAdv）  
- **核心指标**：提出 **GCL‑GE**（Generalization Estimator），衡量对比学习在下游任务上的泛化能力。  
- **理论突破**：证明 **Mutual Information 上界** 与 GCL‑GE 相关，指明仅最大化 InfoMax 可能导致过拟合。  
- **模型**：在训练目标中加入 **InfoAdv** 项，使得对比学习同步优化 **上界** 与 **InfoMax**，在 OGB、PubMed、PPI 等基准上取得 **SOTA**。  

### 3.3 异构与大规模图的鲁棒学习  
| 论文 | 关键创新 | 主要实验 |
|------|----------|----------|
| *RHCO*（Relation‑aware Heterogeneous GNN with Contrastive Learning） | 在 **网络模式视图** 与 **正样本图视图** 之间做跨视图对比；正样本挑选基于 **关系感知相似度**；加入 **标签平滑** 提升大规模异构图（Academic) 的表现。 | 在 AMiner、MAG、OGB‑MAG 3 大数据集上均超过前沿 HGNN（HAN, HetGNN, RGCN）。 |
| *Spectral Adversarial Training*（SAT） | 在 **低秩光谱子空间** 产生对抗噪声，规避离散结构的不可微问题。 | 对 Cora、
