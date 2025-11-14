# 2025-11-10 · cs.LG · Part 1/1

> 论文数：122 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑11‑10 cs.LG（机器学习）每日研究动态报告**  
（共 122 篇论文，全部基于标题+摘要撰写，未添加任何未出现的信息）

---  

## Ⅰ. 当日热点方向概览  

| 序号 | 主题 | 涉及篇数（≈） | 代表性论文（标题） |
|------|------|---------------|-------------------|
| 1 | **在线‑批处理（Online‑to‑Batch）与加速凸优化** | 1 | Optimistic Online-to-Batch Conversions for Accelerated Convergence and Universality |
| 2 | **图神经网络（GNN）提升与鲁棒性** | 9 | Adaptive Initial Residual Connections for GNNs…、Beyond Fixed Depth: Adaptive Graph Neural Networks…、Dual Mamba for Node‑Specific Representation Learning…、Correcting False Alarms from Unseen…、On the Mechanisms of Collaborative Learning in VAE Recommenders等 |
| 3 | **解释性/概率机器学习在行业应用** | 7 | Explainable Probabilistic Machine Learning for Predicting Drilling Fluid Loss…、A Weak Penalty Neural ODE for Learning Chaotic Dynamics…、Explainable Probabilistic ML for Lost‑Circulation…、Improving Asset Allocation…、An Adaptive Machine Learning Triage Framework for Predicting Alzheimer’s Disease Progression、ML‑EcoLyzer、CaberNet |
| 4 | **大模型（LLM）效率、低功耗与可持续性** | 12 | MobileLLM‑Pro、QUARK、ML‑EcoLyzer、Rank‑1 LoRAs Encode Interpretable Reasoning Signals、C3PO、CaberNet、TuckA、MMEA、Implicit Federated In‑Context Learning、Quantization‑Enabled Circuit Sharing (QUARK)、Environmental Sustainability Score (ESS) 等 |
| 5 | **参数高效微调（PEFT）与结构化压缩** | 5 | Magnitude‑Modulated Equivariant Adapter (MMEA)、TuckA、Rethinking Parameter Sharing as Graph Coloring、LoRA‑rank‑1 (Rank‑1 LoRAs) 、MI‑to‑Mid Distilled Compression (M2M‑DC) |
| 6 | **因果学习、稳健公平与数据价值** | 4 | Neyman‑Pearson Classification under Both Null and Alternative Distributions Shift、Fair Bayesian Data Selection via Generalized Discrepancy Measures、REACT‑LLM（LLM+因果特征基准） 、Explainable Probabilistic ML for Drilling（利用高斯过程捕捉因果结构） |
| 7 | **多模态自监督、跨域适应** | 5 | Dual‑branch Spatial‑Temporal Self‑supervised Representation for Enhanced Road Network Learning、CaberNet (跨域 HVAC 能耗预测) 、Data Trajectory Alignment for LLM Domain Adaptation、Cross‑Modal Unlearning via Influential Neuron Path Editing、Multi‑Modal Continual Learning via Cross‑Modality Adapters |
| 8 | **强化学习与动力系统建模** | 5 | A Weak Penalty Neural ODE (chaotic dynamics) 、Controllable Flow Matching for Online Reinforcement Learning、Learning Quantized Continuous Controllers for Integer Hardware、Diffusion Guided Adversarial State Perturbations、Robust Causal Discovery under Imperfect Structural Constraints |
| 9 | **模型安全、可删与隐私** | 5 | Data Value‑Weighted Unlearning、Cross‑Domain Unlearning (DVWU) 、Implicit Federated In‑Context Learning (IFed‑ICL) 、Privacy‑Breaking Federated Clustering (TAR) 、MIP‑Editor (跨模态机器忘记) |
| 10 | **理论分析：网络深度、激活函数、最小宽度、收敛等** | 4 | Minimum Width of Deep Narrow Networks for Universal Approximation、N‑ReLU: Zero‑Mean Stochastic Extension of ReLU、Understanding the role of depth in the neural tangent kernel、Breaking the Gradient Barrier (Mamba for GNN) |

> **总体趋势**：  
> 1. **GNN 进化**——从残差、深层信息流、可变聚合深度到使用 State‑Space（Mamba）建模，聚焦“防止过平滑”和“对异构图的自适应”。  
> 2. **大模型效率化**——量化、知识蒸馏、参数高效微调、级联推理（C3PO）以及环境成本度量（ML‑EcoLyzer），形成从硬件到算法的全链路可持续化。  
> 3. **解释性 + 概率推断**——在油气、医疗、金融等高风险行业采用 **Gaussian Process Regression + LIME** 等可解释概率模型，以提供不确定性度量和业务决策依据。  
> 4. **隐私与可删**——从数据值加权的机器删（DVWU）到跨模态的影响神经路径编辑（MIP‑Editor），以及对联邦聚合过程的隐私泄漏分析（TAR），体现“AI 可信” 的新需求。  
> 5. **多模态自监督 & 跨域**——道路网络、HVAC、LLM 领域都在尝试把 **自监督对比学习 + 可解释图/时间结构** 融入跨域迁移，解决数据稀缺和分布漂移。  

---  

## Ⅱ. 代表性工作细分解读  

### 1️⃣ Optimistic Online‑to‑Batch Conversions (Paper [1])  
- **核心贡献**：把乐观在线学习算法嵌入**在线‑批转换**框架，实现 **加速收敛**（与 Nesterov 加速梯度(NAG)等价）且 **一次梯度查询**即可。  
- **三大技术点**  
  1. 与 **普通在线梯度下降(OGD)** 结合仍可获得 NAG 的最优速率。  
  2. 对 **强凸光滑目标** 也实现了同样的加速（首次通过在线‑批视角得到）。  
  3. **通用性**：无需知道平滑常数即可自动适配光滑/非光滑目标。  
- **实验/理论**：在理论分析中给出 **严格的收敛率证明**，并通过 **对应 NAG 的精确映射** 展示等价性。  

### 2️⃣ Adaptive Initial Residual Connections for GNNs (Paper [2])  
- **核心贡献**：提出 **节点自适应残差系数**（每个节点残差强度可学习），并在理论上证明该机制 **阻止 Dirichlet 能量趋于零**，即防止 ** oversmoothing**。  
- **重要创新**：首次为 **静态残差（所有节点共享残差强度）** 以及 **激活函数** 给出 **严格的过平滑防护理论**。  
- **实验**：在**异构图**（强异质性）上显著优于标准 Message‑Passing GNN 与最新的基线。  

### 3️⃣ Beyond Fixed Depth: Adaptive Graph Neural Networks (Paper [4])  
- **核心思路**：不同节点的 **局部同质度** 决定其所需的聚合层数。通过 **局部结构/标签特征 → 信息传播动力学** 的理论映射，给出 **节点级最优聚合深度**。  
- **模型**：**自适应‑depth GNN**，在每一次消息传递前先计算一个 **深度度量**（理论上可微），再决定是否继续聚合。  
- **效果**：在 **同相** 与 **异相** 图上均提升标准 GNN Backbone（如 GCN、GraphSAGE） 的分类准确率，展示了 **统一适配** 的能力。  

### 4️⃣ Dual Mamba for Node‑Specific Representation Learning (Paper [21])  
- **技术亮点**：将 **Mamba（基于状态空间模型的高效序列建模器）** 融入 GNN，分别设计 **局部 LSEMba**（捕获节点‑层级表征演化）与 **全局 GCAMba**（全局注意力补偿全图信息）。  
- **解决**：传统残差/跳层只能粗粒度减缓过平滑，Mamba 的 **选择性状态空间建模** 能在每层 **显式追踪** 节点表征的动态变化，显著提升深层 GNN 的可分辨性。  
- **实验**：在多项常用节点分类基准（Cora、Citeseer、OGB‑Products 等）上均取得 **SOTA** 以上的准确率和 **更快的收敛**。  

### 5️⃣ Explainable Probabilistic ML for Drilling Fluid Loss (Paper [3])  
- **业务背景**：钻井中 **失循环**（Lost Circulation）导致巨额经济损失。  
- **模型**：基于 **高斯过程回归 (GPR)** 捕捉钻井参数间的非线性关联，并通过 **LBFGS** 优化超参以提升数值稳定性。  
- **可解释性**：采用 **LIME** 解释每个特征对预测的贡献，帮助工程师在 **设计失循环材料 (LCM)** 时进行 **因果因素** 的定量评估。  

### 6️⃣ A Weak Penalty Neural ODE (Paper [5])  
- **挑战**：在 **噪声观测** 下学习 **混沌系统**（小误差会指数放大）。  
- **创新**：引入 **弱形式损失**（weak‑penalty）代替传统 L2，利用 **测试函数 + 积分域** 对噪声进行自然滤波，相当于在 **过滤后数据** 上做拟合。  
- **成果**：对标准 **Neural ODE (NODE)** 在混沌基准（Lorenz、Rossler）以及真实气候数据上表现更 **稳健、精确**，且 **solver‑agnostic**、计算高效。  

### 7️⃣ CaberNet: Causal Representation Learning for Cross‑Domain HVAC Energy Prediction (Paper [8])  
- **目标**：跨建筑、跨气候区的 **HVAC 能耗** 预测，避免庞大的标注成本。  
- **方法**：  
  1. **全局特征门 (global feature gate)** 通过 **Bernoulli 正则** 学习区分“因果”与“非因果”特征。  
  2. **域‑平衡训练**：动态调节每个域的贡献，最小化跨域损失方差，并 **鼓励潜在因子独立**。  
- **结果**：在三座城市的真实建筑数据上 **NMSE** 降低 **22.9%**，显著优于所有基线。  

### 8️⃣ ML‑EcoLyzer: Quantifying Environmental Cost of ML Inference (Paper [15])  
- **贡献**：构建 **跨框架、跨硬件** 的碳、能量、热量和水资源消耗度量工具。  
- **指标**：提出 **Environmental Sustainability Score (ESS)**：每克 CO₂ 对应的 **有效参数量**。  
- **发现**：  
  - **量化 (Quantization)** 大幅提升 ESS。  
  - 大型加速器在 **轻量任务** 上往往低效。  
  - **实现细节**：对 1900+ 推理配置进行系统测量，为 **绿色模型选型** 提供实证依据。  

### 9️⃣ Rank‑1 LoRAs Encode Interpretable Reasoning Signals (Paper [20])  
- **背景**：大型语言模型的 **推理能力** 近年来通过 **Inference‑time compute**（如 LoRA）得到提升，但其内部机制不明。  
- **发现**：仅 **单秩 LoRA**（rank‑1）就能恢复 **73‑90%** 的推理基准性能，且其激活模式与 **MLP 神经元** 同样可解释，能对应**特定推理行为**。  
- **意义**：表明 **细粒度、极小参数调整** 已足以触发复杂推理，提示 **参数高效训练** 也是探索模型内部结构的有效“放大镜”。  

### 🔟 Dual‑branch Spatial‑Temporal Self‑supervised Representation for Road Networks (Paper [7])  
- **任务**：道路网络表征学习（Road Network Representation Learning）用于 **道路流量、路径规划** 等上游任务。  
- **两大创新**：  
  1. **Mix‑hop transition matrix**：在图卷积中加入 **轨迹驱动的动态关系**。  
  2. **空间‑自监督**：将 **原始路网** 与 **基于三种超边的超图** 对比学习；超图捕获 **长程关联**。  
  3. **时间‑自监督**：使用 **因果 Transformer** 进行 **next‑token 预测**，并区分 **工作日 / 周末** 两类交通模式。  
- **结果**：在 **零样本学习**（zero‑shot）与多模态任务上均超过现有最强基线。  

---

## Ⅲ. 新颖方法汇总（按技术层面划分）  

| 类别 | 方法名称（关键词） | 关键技术点 | 适用场景 |
|------|-------------------|------------|----------|
| **优化/加速** | Optimistic Online‑to‑Batch Conversion | 乐观在线算法 + 只需一次梯度查询 | 光滑/非光滑凸优化、强凸目标 |
| **GNN 结构** | Adaptive Initial Residual Connections | 节点级残差系数 + Dirichlet 能量下界 | 防止 GNN 过平滑，适用于异构图 |
| | Adaptive‑Depth GNN | 节点局部同质度 → 动态聚合深度 | 同相/异相图统一建模 |
| | Dual Mamba (LSEMba / GCAMba) | 局部/全局状态空间建模 + 选择性记忆 | 深层 GNN 防过平滑 |
| | DMbaGCN (Dual Mamba for GCN) | Mamba‑式局部演化 + 全局注意力 | 大规模节点分类 |
| **自监督/跨域** | DST (Dual‑branch Spatial‑Temporal) | Mix‑hop 迁移矩阵 + 超图对比 + 因果 Transformer | 道路流量、时空预测 |
| | CaberNet | 全局特征门 + 域平衡 + 因果特征学习 | 跨建筑 HVAC 能耗预测 |
| | DTA (Data Trajectory Alignment) | 两阶段生成 →
