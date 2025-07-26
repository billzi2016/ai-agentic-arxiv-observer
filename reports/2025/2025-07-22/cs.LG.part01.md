# 2025-07-22 · cs.LG · Part 1/1

> 论文数：61 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑07‑22 **cs.LG** 当日研究动态报告  
（共 61 篇论文，全部来源于 arXiv，摘要原文已完整解读，未做任何捏造）

---

## 一、热点方向概览  

| 序号 | 主题 | 涉及论文（标题） |
|------|------|-------------------|
| 1 | **医学/生物信息的个性化预测** | 1、6、11、14、46、60 |
| 2 | **大语言模型（LLM）数据、训练与安全** | 2、10、25、33、34、40、45、48、52、59 |
| 3 | **强化学习（RL）及其在新场景的扩展** | 3、7、9、35、36、41、49、54、57 |
| 4 | **图神经网络（GNN）与图结构学习** | 13、14、21、22、23、42、53 |
| 5 | **硬件/系统层面的资源优化** | 4、8、27、28、29、30、31、32、36 |
| 6 | **生成模型（Diffusion / Flow）与逆问题** | 10、39、51、59 |
| 7 **新基准／数据集／评测方法** | 4、5、12、18、22、31、45、53 |
| 8 | **可解释性、可靠性与安全** | 5、10、33、34、38、43、47、48、49、58 |
| 9 | **多模态语义通信与对齐** | 17、28、57 |
| 10| **理论与数学工具** | 15、37、44、55、56 |

> **核心趋势**：  
> 1. **从“大模型”向“可控、可解释、可安全”转型**——多篇工作在训练数据选择、微调安全、校准奖励、概念消融等层面提供了系统化方法。  
> 2. **跨模态与语义层面的对齐**——RIS‑辅助语义均衡、MIMO‑语义均衡、以及基于迭代多模态推理的 CIMR，显示了 AI‑native 通信系统的快速兴起。  
> 3. **硬件‑感知的系统级优化**——STAlloc、Flash‑ABFT、RealBench 等把模型设计与底层硬件、存储、容错紧密耦合，预示模型压缩与可靠性将在未来的加速器设计中占据核心地位。  
> 4. **统一化评测基准**——RealBench、METER、RMIS、RC‑PI 等面向真实工业/科学场景的基准不断出现，推动学术成果从“实验室小数据集”向“真实系统”迁移。  

下面按照 **主题** 逐层展开，每篇论文均给出 **核心贡献、方法要点、实验/应用场景**，并在同一方向内先归纳共性，再突出差异与亮点。

---

## 二、主题详细报告  

### 1️⃣ 医学/生物信息的个性化预测  

#### 1.1 共性概述  
- **目标**：利用机器学习捕捉疾病进展、分子性质或结构安全的细粒度动力学。  
- **数据**：多模态医学影像（MRI、PET）、生物标记物、临床记录或分子三维表面。  
- **方法倾向**：**几何感知（geometry‑aware）算子学习**、**点云/表面拓扑表征**、以及 **贝叶斯/不确定性量化**，强调 **可解释** 与 **可扩展**（数字孪生）。


| 编号 | 论文标题 | 核心方法 | 关键实验/结果 |
|------|----------|----------|----------------|
| **1** | Learning Patient‑Specific Spatial Biomarker Dynamics via Operator Learning for Alzheimer’s Disease Progression | - 基于 **Laplacian eigenfunction** 构造 **神经算子（Neural Operator）**；<br> - 直接学习 **patient‑specific disease operator**，取代预设微分方程；<br> - 集成多模态影像、标记物、临床数据。 | 在 AD 临床数据上实现 **90%+** 的多标记物预测准确率，显著优于现有时间序列模型。该框架被嵌入 **digital twin**，可模拟药物干预并进行 **in‑silico** 临床试验。 |
| **6** | Aligned Manifold Property and Topology Cloud Representation (AMPTCR) | - 将 **分子表面** 转化为 **aligned point‑cloud**；<br> - 每点携带 **Quantum‑derived scalar field**（Dual Fukui）+ **拓扑向量**；<br> - 采用 **Canonical参考框架** 使其兼容普通 **SE(3)‑sensitive** 网络（如 DGCNN）。 | 在 **分子量预测**（R²=0.87）和 **大肠杆菌抑制**（ROC‑AUC=0.912, R²=0.54）两项任务中，展示了 **架构无关** 的高表现。 |
| **11** | Perovskite‑R1: a domain‑specialized LLM for intelligent discovery of precursor additives | - 采集 **1,232** 篇高质量 perovskite 文献，构建 **33,269** 候选材料库；<br> - 基于 **QwQ‑32B** 进行 **instruction‑tuning**，加入 **Chain‑of‑Thought** 生成训练数据；<br> - 通过 **LLM‑guided** 设计前体添加剂。 | 实验验证了模型推荐的 **缺陷钝化** 与 **添加剂** 方案在 **稳定性 + 性能** 上均有提升，证明 **领域专化 LLM** 能显著加速材料发现。 |
| **14** | Bipartite Patient‑Modality Graph Learning with Event‑Conditional Modelling of Censoring (CenSurv) | - **双向患者‑模态二分图** 处理 **模态缺失**；<br> - **ECMC**（Event‑Conditional Modeling of Censoring）通过 **动量累积置信度** 动态挑选可靠的删失样本并转化为未删失进行训练。 | 在 5 大公开癌症数据集上 **C‑index 提升 3.1%**，并在各种 **模态缺失** 场景下保持鲁棒。 |
| **46** | Bayesian BiLO: Bilevel Local Operator Learning for Efficient UQ of Bayesian PDE Inverse Problems | - 上层 **Hamiltonian Monte Carlo** 抽样后验；<br> - 下层 **LoRA**（低秩适配）对 **solution operator** 进行局部微调；<br> - 通过 **误差分析** 保障后验精度。 | 在 **肿瘤生长 PDE** 逆问题上，显著降低了 **梯度采样成本**，实现了 **高效不确定性量化**。 |
| **60** | A Data‑Driven ML Approach for Predicting Axial Load Capacity in Steel Storage Rack Columns | - 完整的 **特征工程 + 多回归模型对比**，最终选取 **Gradient Boosting Regression**；<br> - 用 **SHAP** 解释特征重要性；<br> - 部署为 **Streamlit** 在线工具。 | R²、RMSE、MAE 均优于传统基于屈曲理论的解析模型，提供了 **可交互的工程决策平台**。 |

#### 1.2 差异化亮点  
- **算子学习 vs 表面点云**：论文 1 侧重 **时空算子**（连续动力学），而 6、46 则聚焦 **空间离散表示**（点云/低秩适配），两者在 **连续 vs 离散** 建模范式上互补。  
- **数字孪生 (digital twin) 与实际工程工具**：1、46 将模型直接用于 **模拟干预**、**后验采样**，而 14、60 则更偏向 **预测与风险评估**。  
- **跨学科数据融合**：11 把 **LLM** 与 **材料科学** 合并，展现了 **语言模型在科学发现** 中的可行性，开启“**LLM‑驱动实验设计**”的新路径。

---

### 2️⃣ 大语言模型（LLM）数据、训练与安全  

#### 2.1 方向共性  
- **动态数据加权 / 双层优化**（2） → 训练期间 **数据权重** 随模型学习动态更新。  
- **安全‑驱动的“去学习”**（10）和 **概念消融微调**（33）对 **后训练行为** 进行约束，以防止 **有害/偏差** 的再出现。  
- **校准奖励**（34）和 **元学习 Prompt‑Tuning**（25）聚焦 **模型输出可信度** 与 **冷启动个性化**。  
- **量化感知训练**（40）和 **合成数据上采样**（16）关注 **可部署性** 与 **数据稀缺** 场景。  
- **隐私泄漏基准**（48）对 **foundation model 在低数据合成** 中的 **成员推断风险** 进行量化。

| 编号 | 论文标题 | 核心方法 | 实验/结果 |
|------|----------|----------|-----------|
| **2** | LLM Data Selection and Utilization via Dynamic Bi‑level Optimization | - **Data Weighting Model (DWM)** 为每个 batch 动态调节样本权重；<br> - **Bi‑level 优化** 捕捉模型对数据的实时偏好。 | 对比随机抽样，DWM **提升整体性能**，且学习得到的权重模型可迁移至其他数据选择方法与不同规模模型。 |
| **10** | Towards Resilient Safety‑driven Unlearning for Diffusion Models | - 将 **下游微调** 建模为 **Moreau envelope** 优化；<br> - **元学习** 生成多样化微调情境的分布，以提升 **安全去学习** 的泛化。 | 在多数据集/微调设置上，ResAlign **显著保留安全性**，且对原有生成质量影响极小。 |
| **25** | Meta‑Learning for Cold‑Start Personalization in Prompt‑Tuned LLMs | - 采用 **Reptile (一阶)** 与 **MAML (二阶)** 进行 **软提示（soft‑prompt）** 的元学习；<br> - 每位用户视为单独任务。 | 在 MovieLens‑1M、Amazon Review、Recbole 上 **NDCG@10/HR@10/MRR** 均超基线，单次适配时延 **<300 ms**。 |
| **33** | Steering Out‑of‑Distribution Generalization with Concept Ablation Fine‑Tuning (CAFT) | - 通过 **linear projection** 将 LLM 潜在空间中 **不期望概念** 投影为零；<br> - 不修改原始微调数据。 | 在 **误调对齐**（emergent misalignment）任务中 **误答率降低 10×**，且 **原任务性能不受影响**。 |
| **34** | Beyond Binary Rewards: Training LMs to Reason About Their Uncertainty (RLCR) | - 结合 **binary correctness** 与 **Brier score**（校准奖励）进行 **RL** 优化；<br> - 证明**任何 bounded proper scoring rule** 都能保持 **accuracy + calibration**。 | 在多种 QA 数据集上 **显著提升校准度**（Brier 降低），且 **不牺牲准确率**。 |
| **40** | SiLQ: Simple Large Language Model Quantization‑Aware Training | - **端到端量化感知训练**，训练预算 **<0.1%** 增量；<br> - 支持 **权重、激
