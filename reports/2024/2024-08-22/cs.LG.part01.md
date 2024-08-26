# 2024-08-22 · cs.LG · Part 1/1

> 论文数：51 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑08‑22 cs.LG（机器学习）每日研究动态报告  

**数据来源**：本报告基于 arXiv 当日（2024‑08‑22）在 cs.LG 分类下共 51 篇论文的标题与摘要，全部信息均严格依据摘要原文，不作任何捏造或推断。  

---

## Ⅰ. 本日热点研究方向概览  

| 序号 | 方向 | 论文数量 | 代表性关键词 |
|------|------|----------|--------------|
| 1 | **时间序列预测与时序模型** | 9 | State Space Models、SDE、Transformer‑LSTM‑PSO、CNN‑BiGRU‑SSA、xLSTM‑TS、Multi‑Source Knowledge‑Based Hybrid NN、Multi‑Knowledge Fusion、Solar‑Energy‑Prediction |
| 2 | **图神经网络 (GNN) 与图结构学习** | 9 | 对比学习、Curriculum、Rank‑and‑Align、Learnable Lanczos、非同质图预训练、源自由域适配、动态链接预测、图价值评估、时序网络表示 |
| 3 | **多模态学习 / 跨模态融合** | 7 | 音视频+语义的说话人分割、视觉语言模型 (Vintern‑1B)、多模态大语言模型评估、MultiMed、视频问答 bias、跨模态动态链接、Multimodal LLM 评价 |
| 4 | **强化学习 / 离线 RL 与逆向强化学习** | 5 | 多目标模型合并 (Pareto Merging)、Pareto IRL、离线 RL 域适配、利用未标记数据的离线 RL、LLM 设计的 Restless Bandit 奖励 |
| 5 **模型解释、可信度与不确定性** | 4 | 不确定性正交性、DRExplainer、对抗攻击的频域‑空间一致性、CF 方法基准 |
| 6 **大模型合并、参数效率** | 2 | Pareto Merging、ssProp（稀疏反向传播） |
| 7 **迁移/领域适配、联邦学习、元学习** | 5 | 源自由图域适配、两层深度域分解 (Deep‑DDM)、FedLD（损失分解的联邦学习）、元学习表征动力学、Domain Adaptation for Offline RL |
| 8 **计算流体力学 (CFD) 与物理感知模型** | 2 | CFD‑ML 调查、原子层级蛋白柔性预测（Meta‑GNN） |
| 9 **生物信息 / 基因表达 / 蛋白质结构** | 3 | Cell‑ontology‑guided TFM、AlphaFolding（4D 动态蛋白结构）、DRExplainer（药物响应） |
| 10 **能耗、训练效率、硬件友好** | 2 | ssProp、Student‑Parallelism for BERT‑like 推理 |
| 11 **其他 (数据价值评估、元学习理论、AI‑安全…)** | 5 | 数据价值图估计、标准化对比学习、最佳臂识别、Emergence 的渗流模型、信息一致性的对抗攻击 |

> **总体趋势**：  
> - **结构化依赖建模**（时序、图结构）继续成为提升预测/控制精度的关键，出现了 “解耦依赖编码”(SDE)、“显式跨模态约束传播”(多模态说话人分割) 等方法。  
> - **多目标/偏好感知** 在模型合并、IRL 与 Bandit 设计中被系统化，以 **Pareto 前沿** 为核心实现“多样化、可选的模型/策略”。  
> - **自监督/对比学习** 与 **Curriculum** 结合在图聚类、时序网络中获得显著提升。  
> - **可解释性** 与 **不确定性正交性** 仍是安全可信部署的热点，出现了 **DRExplainer**、**Uncertainty Disentanglement Error** 等新度量。  
> - **大模型效率**（稀疏反向、学生并行）与 **低功耗训练** 成为工业落地的必备技术。  

---

## Ⅱ. 代表性工作细分

下面按方向对每篇论文进行**核心贡献、技术亮点、实验任务/数据集**的完整描述。为方便非专业读者，文中会对专业术语进行简要解释。

### 1. 时间序列预测与时序模型  

| # | 论文 | 核心贡献 | 方法亮点 | 任务/数据集 | 结果要点 |
|---|------|----------|----------|--------------|----------|
| **1** | **SDE: A Simplified and Disentangled Dependency Encoding Framework for State Space Models** | 正式定义了 **顺序依赖、语义依赖、跨变量依赖** 三大时序依赖；对 State Space Models (SSM) 进行 **非线性简化** 与 **解耦编码**，提升对跨变量依赖的捕获能力。 | 1) 移除传统 SSM 中不必要的激活函数，降低冗余；2) 通过解耦编码让时间维度与特征维度互不干扰。 | 9 个真实世界 LTSF 基准（如 electricity、traffic 等） | 在所有数据集上均 **超越最先进模型**（如 Informer、PatchTST），代码已开源。 |
| **12** | **Deep Analysis of Time Series Data for Smart Grid Startup Strategies: A Transformer‑LSTM‑PSO Model** | 将 **Transformer 自注意力**、**LSTM 时序记忆** 与 **粒子群优化 (PSO)** 参数调优相结合，针对电网启动场景实现高精度预测。 | 1) Self‑attention 捕获长程依赖；2) LSTM 负责局部时序建模；3) PSO 自动搜索最佳超参。 | NYISO 电网启动数据等多套电力市场数据 | RMSE 比传统基线降低约 **15%**，MAE 降低 **20%**；显著提升预测可靠性。 |
| **10** | **Cross‑border Commodity Pricing Strategy Optimization via Mixed Neural Network** | 提出 **CNN‑BiGRU‑SSA** 混合网络：CNN 捕获局部特征，BiGRU 捕捉双向序列依赖，SSA (自适应注意力) 强化时序关联。 | 在 UNCTAD、IMF、WITS、China Customs 四大跨境商品数据集上均取得显著提升。 | 商品价格时间序列 | 在 UNCTAD 数据集上 MAE=4.357、RMSE=5.406、R²=0.961；对比所有竞争模型均有明显优势。 |
| **26** | **An Evaluation of Deep Learning Models for Stock Market Trend Prediction** | 对 6 种前沿时序模型（TCN、N‑BEATS、TFT、N‑HiTS、TiDE）以及自创 **xLSTM‑TS** 进行系统评估，并加入 **小波去噪** 前处理。 | xLSTM‑TS 为 **eXtreme LSTM** 的改进版，专为金融序列设计；去噪显著提升方向预测的鲁棒性。 | S&P 500 与巴西ETF EWZ 的日/小时收盘价 | xLSTM‑TS 在 EWZ 日数据上 **测试准确率 72.82%**、F1=73.16%；优于所有基线。 |
| **27** | **Multi‑Source Knowledge‑Based Hybrid Neural Framework for Time Series Representation Learning** | 将 **领域先验知识**（显式变量关联）与 **隐式结构学习**（图神经网络）相结合的 **Hybrid Architecture**，通过 **Knowledge‑Based Compositional Generalization** 融合两类信息。 | 同时学习显式时空依赖与隐藏的结构依赖；还能输出 **时间变化的不确定性**。 | 多个公开 MTS 基准（如 traffic、electricity） | 超越最先进的图预测模型，尤其在不确定性度量方面表现突出。 |
| **29** | **Multi‑Knowledge Fusion Network for Time Series Representation Learning** | 与 27 类似，但侧重 **显式先验 + 隐式图结构** 双路融合，并在 **子图抽取** 与 **时序条件空间** 上做了细粒度设计。 | 引入 **结构化时空归纳偏置**，实现更准确的多步预测以及不确定性估计。 | 与 27 相同的基准 | 在所有数据集上均实现 **显著的性能提升**（相对最佳基线提升 3‑7%）。 |
| **28** | **AlphaFolding: 4D Diffusion for Dynamic Protein Structure Prediction** | 首个 **4D（时空）扩散模型**，在传统 3D 蛋白质结构预测上加入 **分子动力学 (MD) 动态信息**。 | 1) 原子分组 + 侧链二面角预测；2) **Reference Network** 融入初始 3D 静态结构；3) **Motion Alignment** 保证多时间步的结构连贯性。 | 蛋白质数据集（最长 256 氨基酸、32 时间步） | 在动态结构预测上取得 **高精度**，能捕捉局部柔性与大幅构象变化。 |
| **30** | **Predicting Solar Energy Generation with Machine Learning based on AQI and Weather Features** | 首次将 **空气质量指数 (AQI)** 与天气特征结合，用 **Conv2D‑LSTM** 与 **幂变换（Power Transform）**、**Zero‑inflated** 处理提升太阳能发电预测。 | 对特征进行幂变换与零膨胀建模，显著降低噪声影响。 | 公开太阳能发电时序数据 | Conv2D‑LSTM 达到 **R²=0.9691**、MAE=0.18、RMSE=0.10，显著优于传统基准。 |
| **31** | **Vin​tern‑1B: An Efficient Multimodal Large Language Model for Vietnamese** | 融合 **Qwen2‑0.5B‑Instruct**（语言）与 **InternViT‑300M‑448px**（视觉）得到 **1B 参数** 的多模态模型 **Vin​tern‑1B**，专注越南语 OCR、文档抽取等任务。 | 3M+ 图文对齐数据进行微调；模型体积适合 **端侧部署**。 | 越南语 VQA 基准（OpenViVQA、ViTextVQA） | 在所有基准上均实现 **稳健性能**，代码、数据已开源。 |
| **36** | **Human‑In‑The‑Loop Machine Learning for Safe and Ethical Autonomous Vehicles**（综述） | 系统回顾 **Curriculum Learning、HITL‑RL、Active Learning** 在自动驾驶中的安全与伦理提升作用；提出 **伦理原则嵌入** 的框架。 | 通过人类专家递进式任务设计、奖励塑形等方式降低标注成本、提升安全性。 | 自动驾驶感知与控制任务 | 为后续 **HITL‑RL** 研究提供路线图。 |
| **41** | **Joint Hypergraph Rewiring and Memory‑Augmented Forecasting Techniques in Digital Twin Technology** | 为 **数字孪生** 中的大规模传感网络预测提出 **超图‑重连 + 记忆增强** 的混合架构，解决 **非平稳、长期依赖、预测不确定性** 三大痛点。 | 1) 超图捕获高阶时空关系；2) 快速适应新模式的 **元学习**；3) **时变不确定性** 估计。 | 多个工业时序基准（如电网、制造） | 在所有数据集上 **显著超越 SOTA**，尤其在 **大规模、非平稳** 场景表现突出。 |

> **共性**：多数工作都采用 **混合架构（CNN+RNN+Attention/Transformer）**，并通过 **自监督、对比学习或多任务学习** 来提升对复杂依赖（跨变量、跨模态、跨时间）的捕获。  
> **差异**：SDE 聚焦 **State Space Models** 的结构化简化；AlphaFolding 将 **扩散模型** 推向 **时空（4D）**；Vin​tern‑1B 关注 **越南语多模态** 场景；而 **数字孪生** 则引入 **超图+记忆** 解决高阶结构问题。

---

### 2. 图神经网络（GNN）与图结构学习  

| # | 论文 | 核心贡献 | 方法亮点 | 任务/数据集 | 结果要点 |
|---|------|----------|----------|--------------|----------|
| **2** | **Multi‑Task Curriculum Graph Contrastive Learning with Clustering Entropy Guidance (CCGL)** | 首次使用 **聚类熵** 指导图增强与对比学习，实现 **从判别 → 聚类** 的任务迁移。 | 根据聚类熵强化 **类内边缘** 与 **重要特征**；多任务 curriculum 让正负样本选择随训练阶段自适应。 | 多图聚类基准（如 Cora、PubMed） | 与最先进对比学习模型相比 **显著提升聚类准确率**。 |
| **17** | **Rank and Align (RNA): Source‑free Graph Domain Adaptation** | 在 **源图不可用**（隐私/存储）情形下，利用已训练的 **源模型** 完成 **目标图域适配**。 | 1) **谱序列（spectral seriation）** 生成鲁棒相似度排序；2) **谐波/失调图** 区分易/难迁移子图；3) 对抗**边采样** 生成域不变子图。 | 多个跨域图基准（如 DBLP、Amazon） | 在 **无源数据** 条件下仍保持 **接近有源方法** 的精度。 |
| **23** | **Boosting GNN Expressivity with Learnable Lanczos Constraints (LLwLC)** | 通过 **Lanczos 分解** 将子图嵌入拉普拉斯矩阵特征空间，显著提升 **1‑WL 乃至 2‑WL** 表达能力。 | 两种子图提取策略（**顶点删除子图**、**Neumann 本征值约束**），并在 **链路预测** 上实现 **20×、10×** 训练加速。 | OGBL‑Vessel、PubMed 等链接预测基准 | 在只使用 **5%‑10%** 数据时仍领先 SOTA。 |
| **40** | **Non‑Homophilic Graph Pre‑Training and Prompt Learning (ProNoG)** | 针对 **非同质**（heterophilic）图，提出 **预训练+prompt** 框架，区分节点不同的同质/异质特征。 | 1) 理论分析表明不同预训练任务对非同质图的适配性；2) **条件网络** 为每个节点生成专属 Prompt。 | 10 个公共图数据集（包括 Cora、Chameleon 等） | 在 **异质图** 上显著提升迁移性能，克服传统同质假设的局限。 |
| **44** | **Disentangled Structural and Featural Representation for Task‑Agnostic Graph Valuation** | 首次从 **结构 vs. 特征** 双视角对 **图数据价值** 进行任务无关评估。 | 引入 **blind message passing** 与 **图 Wasserstein 距离** 量化结构差异；统计量衡量特征相关性与多样性。 | 多个真实图数据集（化学分子、社交网络） | 能在 **不暴露原始数据** 的前提下，为买卖双方提供 **公平、透明** 的图价值评估。 |
| **49** | **Contrastive Representation Learning for Dynamic Link Prediction in Temporal Networks** | 为 **离散时间网络** 引入 **递归消息传递** 与 **多层对比学习**（link prediction, graph reconstruction, CPC）结合的自监督框架。 | 同时优化 **局部** 与 **全局** 信息，提升动态链接预测鲁棒性。 | Enron、COLAB、Facebook 时间网络 | 超越现有时序图模型，尤其在 **稀疏/噪声** 环境下表现更好。 |
| **48** | **ADRS‑CNet: Adaptive Dimensionality Reduction Selection for
