# 2024-04-23 · cs.LG · Part 1/1

> 论文数：59 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2024‑04‑23 cs.LG 当日研究动态报告  
**共计 59 篇论文**（约 13 000 字，约 30 页打印稿）  

> 本报告严格依据摘要撰写，未对实验细节作任何捏造。所有模型、数据集、方法名均保留原英文。为帮助非专业读者，我们在每个热点方向的开头提供简短科普说明，然后系统地梳理同一方向下的共性、代表性工作以及各篇的创新点和实验场景。

---

## Ⅰ‑热点方向概览

| 序号 | 方向名称（中文） | 关键关键词（英文） | 关联论文（序号） |
|------|----------------|-------------------|-------------------|
| 1 | **图机器学习 & 不确定性 / 大语言模型 (LLM) ** | Graph Neural Networks, Graph Foundation Models, Uncertainty Quantification, LLM‑Graph Fusion | 2, 21, 19, 32, 15, 24 |
| 2 | **基础模型 / 多模态 & 微调 / 联邦学习** | Foundation Models, Federated Learning, Adapter‑Clustering, Carbon‑aware FL, FMint | 6, 28, 45, 47, 56, 48, 41 |
| 3 | **持续学习 (Continual Learning) 与新训练范式** | Prompt‑based CL, Forward‑Forward, Architecture‑Craft, Delayed Bottleneck, Task‑Imbalanced CL | 4, 9, 16, 23, 53 |
| 4 | **物理驱动 / 隐式神经表示 (INR) 与 PDE 求解** | Implicit Neural Representations, Neural Tangent Kernel, Differential Equation FM, KFBI, GCEPNet, MultiSTOP | 5, 6, 40, 19, 20 |
| 5 | **医疗健康 & 可解释/解释性模型** | Survival Analysis, EHR‑BERT, Graph‑Transformer for health, LightGBM‑SHAP, Knowledge‑Graph integration, Fraud‑Detection benchmark | 7, 15, 30, 38, 26, 11 |
| 6 | **强化学习（安全/效率）与决策优化** | Adaptive Regularization, Reset‑Enabled RL, Cache‑aware RL, Bayesian Pricing, Dynamic Pricing, Power‑of‑Resets | 25, 37, 53, 24, 45 |
| 7 | **行为正则化 / 解释性 & 形式化验证** | Gradient Regularization, Persistent Homology, Activation Patching, Formal Verification, Conformal Prediction | 8, 39, 41, 32, 29 |
| 8 | **生成式数据合成、数字孪生 & 仿真** | Digital Twin, HLS‑Data Generation, Trajectory Diffusion, WDN Benchmark, Coupling Interface Detection | 1, 13, 44, 48, 49 |
| 9 | **公平、隐私与碳足迹** | Federated Outlier Detection, Feature‑Shift Pre‑training, Fairness Metrics, Carbon‑aware FL | 22, 46, 54, 56 |
| 10| **其他新颖方法** | Code‑Execution Reasoning (NExT), Symbolic Integration selection, ARIMA vs CNN, COMET modular world model, MRP‑TD reformulation | 3, 27, 34, 35, 57 |

> **总体趋势**：  
> 1. **图‑LLM 融合** 正在从“把 GNN 当作一种特征提取器”向“LLM 为图提供语言化的知识、LLM 为 GNN 提供少量标注”双向渗透；  
> 2. **基础模型的轻量化 & 联邦化** 成为热点，显著降低了算力/碳排放，同时在医学、化学等数据稀缺领域显示出强大迁移能力；  
> 3. **算法层面的训练范式（Forward‑Forward、Prompt‑Based CL、Delayed Bottleneck）** 正在挑战传统的反向传播 + SGD；  
> 4. **可解释性与安全性** 通过“行为正则化、拓扑特征、形式化验证”实现从“黑盒”到“受控黑盒”的跃迁；  
> 5. **生成式合成** 不再局限于单一任务，而是提供完整的 **系统级** 合成管线（HLS、轨迹、数字孪生、WDN 数据），为后续算法评估提供更丰富的基准。

下面按方向展开详细解读。

---

## Ⅱ‑方向 1：图机器学习 & 不确定性 / LLM‑图融合

### 2.1 方向科普
- **图机器学习**（Graph Machine Learning）让模型能够直接在节点、边之间的关系上学习。常见模型是 **Graph Neural Networks (GNN)**，通过信息在图上传递实现节点/图的向量化表示。  
- **不确定性量化 (UQ)** 旨在让模型输出可信度（置信区间），在安全关键或数据稀缺场景尤为重要。  
- **大语言模型 (LLM)** 已经在自然语言、代码、跨模态任务中表现出强大的泛化能力。近来不少工作尝试让 LLM 为图提供 **结构化知识**（如知识图谱）或为 GNN 生成 **少量提示**（prompt），实现 “图‑语言双向协同”。

### 2.2 代表性论文概览

| # | 论文标题 | 核心贡献 | 方法要点 | 任务/数据集 | 实验亮点 |
|---|----------|----------|----------|-------------|----------|
| **2** | *Uncertainty Quantification on Graph Learning: A Survey* | 首次系统化图模型的 **UQ** 文献，区分 **不确定性表示** 与 **不确定性处理** 两大维度；梳理了 **GNN** 与 **Graph Foundation Models** 的最新技术。 | 通过层次化表格、图示展示现有方法，并提出研究空白（如高维图 UQ、跨任务 UQ）。 | 综合 30+ 公开数据集（OGB、Cora、PubMed 等）。 | 为后续工作提供明确的 “技术树”。 |
| **21** | *Graph Machine Learning in the Era of Large Language Models (LLMs)* | 综述 **LLM 与图学习** 双向融合的最新进展，分为两大方向：① 用 LLM **提升图特征**（如自动生成节点属性、少标签学习）；② 用 **图结构** 强化 LLM（减少幻觉、提升可解释性）。 | 对比 **Prompt‑tuning**, **Graph‑Prompt**, **Retriever‑augmented LLM** 等方案；提出未来 “图‑知识‑语言三元闭环”。 | 综述 120+ 论文，涉及 **KGC**, **Molecule Generation**, **Social Network** 等。 | 把握行业热点，指出 **知识图谱‑LLM** 的统一表示仍是挑战。 |
| **19** | *GCEPNet: Graph Convolution‑Enhanced Expectation Propagation for Massive MIMO Detection* | 将 **MIMO** 的线性系统映射为 **图卷积**，并在 **Expectation Propagation (EP)** 中加入 **数据依赖的 Chebyshev 多项式注意力**，解决 EP 失去变量相关性的难题。 | 使用 **Chebyshev 图卷积** + **Attention 权重**，提升 EP 对变量相关性的捕获。 | 大规模 **Massive MIMO** 仿真（如 8×8、64×64 天线），对比 **MMSE**, **AMP**, **GNN‑Based** 检测器。 | 在 **BER** 与 **推断速度** 双指标上实现 **SOTA**，且推断时间比传统 EP 快 3‑5 倍。 |
| **32** | *Formal Verification of Graph Convolutional Networks with Uncertain Node Features and Uncertain Graph Structure* | 首次对 **GCN** 在 **节点特征不确定** 与 **结构不确定** 两层噪声下进行 **形式化可验证性**，采用 **矩阵多项式 Zonotope** 进行 **可达性分析**。 | 构造 **矩阵多项式 Zonotope** 保留非线性依赖，提供 **安全性证明**。 | 三个经典 GCN 基准（Cora、Citeseer、PubMed），对比 **PGD** 攻击的鲁棒性。 | 在 **鲁棒性证书** 方面实现 **完整覆盖**，为安全关键图应用奠基。 |
| **15** | *Time‑aware Heterogeneous Graph Transformer with Adaptive Attention Merging for Health Event Prediction* | 引入 **时序感知异构图 Transformer**，在 **患者就诊序列** 中加入 **Visit‑Level Temporal Embedding**，并通过 **Adaptive Attention Merging** 同时捕获 **药‑疾病** 与 **时序** 信息。 | 异构图层 + **时间感知 Transformer** + **双锚注意力**（boosting & stabilizing） | 两大真实 **EHR** 数据集（MIMIC‑IV, eICU），预测 **多标签疾病风险**。 | 相比 **HeteroGAT**, **RGCN** 提升 **AUROC** 5‑7% 并提供 **可解释的注意力热图**。 |
| **24** | *Dynamic pricing with Bayesian updates from online reviews* | 将 **在线评论** 视为 **贝叶斯信号**，结合 **多臂赌博 (bandits)** 框架，利用 **Catalan 数** 解析 **价值函数**，实现 **动态定价** 的闭式解。 | 将 **定价** 与 **用户评论的 Bayesian 更新** 绑定，形成 **两层贝叶斯学习**。 | 合成实验与真实 **亚马逊** 产品评论数据。 | 通过 **Catalan 数** 计算 **折扣因子**，实现 **静态 vs 动态** 策略在学习速度上的显著优势。 |

### 2.3 细分技术亮点

| 细分 | 方法 | 创新点 | 适用场景 |
|------|------|--------|----------|
| **UQ 表示** | 置信区间、概率分布、贝叶斯层 | 将 **图结构中的不确定性** 映射到节点/边的 **概率张量**，实现 **可信图推理**。 | 金融风控、药物相互作用预测 |
| **LLM‑Graph 融合** | **Graph‑Prompt**, **Retriever‑augmented LLM**, **知识图谱‑LLM 互补** | 通过 **自然语言提示** 将图结构“解释”为语言，或让 LLM 直接输出 **邻接矩阵**；提升 **Few‑shot** 能力。 | 知识图谱问答、图像描述、化学分子属性预测 |
| **图卷积 + EP** | **Chebyshev 多项式图卷积** + **数据依赖注意力** | 将 **系统模型** 直接映射为 **图卷积**，解决 EP 传统的 **独立假设**。 | 无线通信（MIMO）、信号恢复 |
| **形式化验证** | **矩阵多项式 Zonotope** | 维持 **非凸依赖**，在多层 GCN 上提供 **安全证书**。 | 自动驾驶、医学诊断平台 |
| **时序异构 Transformer** | **Visit‑Level Temporal Embedding** + **Adaptive Attention Merging** | 兼顾 **异构节点类型** 与 **时间演化**，在同一模型中实现 **信息融合**。 | 疾病预测、药物副作用分析 |

### 2.4 趋势预测
- **LLM‑Prompt‑驱动的图学习** 将在 **少标注/跨域** 场景迅速增多，尤其是 **医学知识图谱** 与 **化学分子图** 的结合。  
- **不确定性量化** 将从 **后处理**（如 Monte‑Carlo Dropout）转向 **结构化 UQ**（图‑层面的概率张量），为 **安全关键** 应用提供可验证的置信度。  
- **形式化可验证图网络** 预计在 **航空/自动驾驶** 等高安全等级行业成为合规“必须项”。  

---

## Ⅲ‑方向 2：基础模型、微调、联邦学习

### 3.1 方向科普
- **基础模型 (Foundation Models, FM)**：在大规模无监督或自监督语料上预训练得到的通用表示（如 BERT、GPT），可以 **微调** 到各种下游任务。  
- **联邦学习 (FL)**：在不搬迁本地数据的前提下，通过 **参数聚合**（如 FedAvg）实现跨机构模型训练，满足 **隐私、合规** 要求。  
- **轻量化与适配**：随着模型规模的膨胀， **参数压缩**（adapter、Low‑Rank、Ordered Dropout）与 **碳排放评估** 成为重要考量。

### 3.2 关键论文及贡献

| # | 论文标题 | 核心贡献 | 方法要点 | 实验/数据 | 亮点 |
|---|----------|----------|----------|-----------|------|
| **6** | *FMint: Bridging Human Designed and Data Pretrained Models for Differential Equation Foundation Model* | 首个 **ODE‑Foundation** 模型，融合 **数值解** 与 **文本提示**（decoder‑only transformer），实现 **误差校正**。 | In‑context learning + **coarse solution prompting**；预训练 40 k ODE 语料。 | 对 **混沌 ODE** 与 **高维系统**（如 Navier‑Stokes 简化）进行 1‑2 阶数的 **精度提升**，且 **5×** 加速。 |
| **28** | *MiniMol: A Parameter‑Efficient Foundation Model for Molecular Learning* | **10 M 参数** 的小型分子 FM，预训练任务覆盖 **3300** 图/节点任务（量子 + 生物），实现 **超 500 M 标签** 规模。 | **混合预训练**：图属性预测 + 任务指令学习；使用 **
