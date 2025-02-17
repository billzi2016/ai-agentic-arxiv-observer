# 2025-02-13 · cs.LG · Part 1/1

> 论文数：114 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑02‑13 cs.LG（机器学习）每日研究动态报告**  

**报告编写原则**  
- 仅依据摘要中的信息撰写，严禁捏造或推断未出现的内容。  
- 所有专有名词、模型、数据集、方法名称均保留原英文（不翻译）。  
- 结构化呈现：先概括本日**热点方向**，随后对每类**代表性工作**进行细致归纳，最后列出**值得关注的趋势**。  
- 每篇论文均给出 **核心贡献、方法要点、研究任务/场景、实验对象或应用方向**。  

---  

## 1️⃣ 本日热点方向概览  

| 方向 | 论文数量 | 关键主题 |
|------|----------|----------|
| **生成模型与隐私/合成数据** | 3（[1], [9], [38]） | 交通表格数据生成、合成数据的 “崩溃” 现象、金融限价单生成基准 |
| **图神经网络（GNN）与图结构学习** | 10（[4], [8], [14], [15], [45], [47], [57], [63], [71]） | 半监督学习、异构图 Prompt、EDA 预训练、脑图小世界结构、图基准、药物‑基因关联、结构编码、逆向设计 |
| **时间序列与多模态** | 7（[2], [13], [17], [30], [69], [92], [94]） | Vision‑模型对时间序列、文本‑时间序列融合、因果动力建模、回归紧致性、关联时间序列不确定化、look‑back window 对比、医学时间序列预测 |
| **强化学习 / 近似动态规划** | 7（[3], [12], [41], [46], [55], [102], [98]） | 线性 bandit 随机探索、n‑step TD 分析、 高维 BO、 稀疏奖励组合臂、共享超参数空间的 BO、 多智能体 MARL 探索激励、 社会福利 RL 组合 |
| **大语言模型（LLM）/Prompt/微调** | 10（[9], [19], [25], [26], [44], [66], [70], [86], [91], [101]） | 合成数据强化、TabPFN 低维学习、量化感知微调 RoSTE、零样本概念瓶颈、嵌入范数、LoRA 收敛理论、心房动力模型、偏好跟随评估、扩散语言模型理论、非马尔科夫离散扩散 |
| **隐私保护机器学习** | 5（[7], [23], [24], [67], [70]） | 用户级 DP‑SCO、混合异常检测、端到端 PII 检测、树模型 MIA 预筛、心房动力建模（也兼顾隐私） |
| **理论与算法创新** | 12（[29], [31], [34], [36], [41], [49], [54], [56], [59], [71], [79], [84]） | SGD 缩放律、离散随机插值、无回放持续学习、稀疏正则化加速扩散、BO 变体、线性 RNN 不确定原理、深度网络层数下界、全 swap regret、时空点过程、逆向设计 DMD、 多指数模型鲁棒学习、交通场景滚动扩散 |
| **应用驱动（医学、能源、工业）** | 14（[6], [10], [20], [35], [40], [45], [58], [70], [96], [97], [99], [104], [105], [112]） | 等离子体 Tomography、社媒推荐审计、离线 MARL 多任务、Shortcut 学习对比、对抗正则化、异常检测 foundation model、解释性模型调查、心房动力、GPT‑4o 痴呆评估、低比特量化、医疗时间序列联邦、键盘声学攻击、能量收集边缘 AI、nanoML HAR |

> **总体观察**  
1. **生成模型与隐私** 仍是交叉热点：从交通表格数据的结构化评估到大规模金融 LOB 数据基准，再到合成数据导致的模型“崩溃”。  
2. **图学习的多样化**：从异构图 Prompt (CLEAR)、小世界脑图 Transformer (BioBGT) 到针对特定硬件（EDA）预训练的 DICE，展示了 **任务‑特化的图表征学习** 正在快速演进。  
3. **时间序列进入视觉模型时代**：Survey《Harnessing Vision Models for Time Series Analysis》与《Texts as Time Series (TaTS)》把图像/文本作为时间序列的编码手段，预示着 **跨模态时间序列** 将成为主流。  
4. **RL 与大规模决策**：从线性 bandit 的随机探索到高维 BO、从离线 MARL 多任务到多智能体激励探索，显示 **理论收敛率与实际大规模系统** 正在同步进步。  
5. **LLM 的可解释、可量化、可微调**：Zero‑shot CBM、RoSTE、LoRA 收敛分析、Diffusion LMs 的效能界限等，表明 **LLM 生态正从“规模”向“效率、可控、安全”转型**。  

---  

## 2️⃣ 代表性工作细分  

### 2.1 生成模型 & 隐私/合成数据  

| 编号 | 论文 | 核心贡献 | 方法特点 | 任务/场景 | 实验/数据 |
|------|------|----------|----------|-----------|------------|
| **[1]** | *A Systematic Evaluation of Generative Models on Tabular Transportation Data* | 首次对市政交通表格数据（NYC taxi）使用常见 **tabular generative models** 进行系统评估；提出 **graph‑based相似度指标** 与改进的 **privacy metric**。 | 传统分布相似度、覆盖率 + 新的 **graph metric**（比较生成网络结构与真实网络）；改进的 **privacy metric** 解决了常用 metric 的局限。 | 合成交通数据的 **隐私保护** 与 **实用性**（交通规划、政策制定）。 | NYCTaxi 实际数据；对比多种 Tabular GAN/VAEs；发现现有模型在图结构上表现差距大。 |
| **[9]** | *Escaping Collapse: The Strength of Weak Data for Large Language Model Training* | 将 **Boosting** 思想形式化为合成数据训练框架；证明 **弱数据 + 动态聚焦标注** 能避免 LLM “崩溃”。 | 理论框架基于 **boosting‑type error reduction**；实验验证 **动态样本难度加权** 可提升性能。 | 大规模 LLM 训练中的 **synthetic data curation**，防止性能停滞。 | 多种 LLM（大小不详）与合成数据生成方法对比；展示动态焦点比静态使用更优。 |
| **[38]** | *LOB‑Bench: Benchmarking Generative AI for Finance* | 构建金融 **Limit Order Book (LOB)** 生成评测基准；提供 **条件/无条件统计**、**market impact metrics** 与 **discriminator score**。 | 兼容 **autoregressive state‑space**, **(C)GAN**, **parametric LOB** 三类模型；统一评估 pipeline。 | 金融高频交易 **order‑by‑order** 数据合成 | LOBSTER 数据集；实验表明 **autoregressive** 方法在真实性上领先。 |

**趋势解读**  
- **结构化评估**（例：图 metric、market impact）正在取代仅靠分布相似度的粗粒度评估。  
- 合成数据的 **质量控制** 成为研究热点，尤其是 **动态难度分配** 类似 Boosting 的思路可在 LLM 训练中显著提升。

---

### 2.2 图神经网络（GNN）与图结构学习  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 任务/场景 | 实验/数据 |
|------|------|----------|----------|-----------|------------|
| **[4]** | *Robust Graph‑Based Semi‑Supervised Learning via p‑Conductances* | 引入 **p‑conductance** 框架，统一 **p‑Laplace** 与 **Poisson** 正则化；实现 **label‑scarce / corrupted** 场景的鲁棒半监督学习。 | 目标函数结合 **p‑Laplacian 近似** + **affine label relaxation**；提出 **概率最小割** 程序；求解算法为 **semismooth Newton‑CG** 并支持 **class‑size 估计**。 | 计算机视觉图像分割、文献引用网络的标签传播 | 多个视觉与 citation 数据集；在低标签率、噪声标签、部分标签配置下达到 **SOTA**。 |
| **[8]** | *CLEAR: Cluster‑based Prompt Learning on Heterogeneous Graphs* | 首个把 **cluster prompts** 与 **meta‑path** 融合的异构图 Prompt 方法；将 **下游任务** 重构为 **异构图重建**。 | **Cluster prompts** 对节点重构；注入 **meta‑path** 捕获高阶语义；统一预训练与下游目标。 | 异构图节点分类、链接预测 | 多大异构图基准（如 ACM, DBLP, Yelp）；F1 提升约 **5%**。 |
| **[14]** | *DICE: Device‑level Integrated Circuits Encoder with Graph Contrastive Pretraining* | 首个针对 **模拟+数字** 电路的 **device‑level** GNN 预训练；使用 **graph contrastive learning** 与两种 **graph augmentations**。 | 预训练不依赖电路仿真；对 **device‑level** 芯片图进行 **对比学习**。 | 电路级性能预测（如 timing、功耗） | 三个下游任务；显著提升性能。 |
| **[15]** | *Biologically Plausible Brain Graph Transformer* | 设计 **BioBGT**，显式建模 **小世界结构**（hubs、modules）在脑图上的 **node importance encoding** 与 **module‑aware self‑attention**。 | **Network entanglement** 编码节点重要性；模块感知注意力保持功能分离‑整合。 | 脑网络疾病检测（AD、ASD）等 | 三大基准数据集；超越 SOTA。 |
| **[45]** | *AnomalyGFM: Graph Foundation Model for Zero/Few‑shot Anomaly Detection* | 首个 **graph foundation model** 支持 **zero‑shot** 与 **few‑shot** 异常检测；学习 **normal/abnormal prototype** 并对 **节点残差** 进行对齐。 | 预训练对 **class‑agnostic** 正常/异常原型；使用 **节点残差** 进行统一异常度量；支持 **prompt‑tuning**。 | 各类异构图的异常检测 | 11 个公开 GAD 数据集；显著优于 SOTA。 |
| **[47]** | *Can Classic GNNs Be Strong Baselines for Graph‑level Tasks?* | 将 **六大技巧**（edge feature、norm、dropout、残差、FFN、positional encoding）整合形成 **GNN+** 框架；系统评估 **GCN / GIN / GatedGCN** 在 **14** 图‑level 基准的表现。 | 证明 **经典 GNN** 在 **图‑level** 任务上可匹配甚至超越 **Graph Transformers**。 | 分子属性预测、社会网络图分类 | 14 数据集；多次排名第一或前三。 |
| **[57]** | *Graph Diffusion Network for Drug‑Gene Prediction* | 提出 **GDNDGP**：利用 **meta‑path 同质图学习** + **并行 diffusion 网络** 产生 **硬负样本**，无需大规模负样本检索。 | **Meta‑path** 构造药‑药、基‑基相似性；**Parallel diffusion** 自动生成困难负例。 | 药‑基因关联预测（DGIdb 4.0） | 在 DGIdb 4.0 与三元药‑基‑病网络上显著提升。 |
| **[63]** | *Simple Path Structural Encoding for Graph Transformers* | 引入 **SPSE**（Simple Path Structural Encoding）—使用 **simple‑path 计数** 作为边特征；提供 **近似计数** 算法，兼容大规模图。 | 解决 **RWSE** 无法区分局部循环的缺陷；理论证明 **SPSE** 更具判别力。 | 分子属性预测、长距离图结构任务 | 多个基准（包括 OGB‑MolPCBA）表现显著提升。 |
| **[71]** | *Inverse Design with Dynamic Mode Decomposition* | 提出 **ID‑DMD**：基于 **低秩 DMD** 进行 **逆向设计**；只需 **最小二乘回归**，实现 **噪声鲁棒**、**不确定性量化** 与 **GPU‑级速度**。 | 通过 **低秩子空间** 近似多实验参数空间；可 **快速数字设计** 与 **优化**。 | 结构振动、流体动力学逆设计 | 与主流 ML 方法相比 **误差降低 1 量级**、**速度提升 10⁰‑10³**。 |
| **[84]** | *Rolling Ahead Diffusion for Traffic Scene Simulation* | 将 **diffusion** 与 **MPC** 结合，提出 **rolling diffusion**：一次采样生成 **当前一步** 与 **若干噪声未来步**，兼顾 **reactivity** 与 **效率**。 | 同时输出 **next‑step** 与 **partially‑noised future**；在 **MPC** 框架下实现 **实时再生成**。 | 自动驾驶仿真场景（NPC 交互） | 与纯 **diffusion‑AR** 比较， **效率提升 2‑3×**、保持逼真度。 |

**趋势解读**  
- **任务‑特化的图表征**（如异构图 Prompt、脑小世界 Transformer）正在突破通用 GNN 的表达上限。  
- **对比学习与结构编码**（DICE、SPSE、GDNDGP）正成为 **预训练** 与 **下游性能** 的关键驱动。  
- **经典 GNN 复活**：通过系统化技巧（GNN+）可以在图‑level 任务上匹配 Transformer，强调 **实现简洁与效率**。  

---

### 2.3 时间序列、因果建模与多模态  

| 编号 | 论文 | 核心贡献 | 方法要点 | 任务 | 数据/实验 |
|------|------|----------|----------|------|------------|
| **[2]** | *Harnessing Vision Models for Time Series Analysis: A Survey* | 首次系统化 **Vision Model**（包括 **LVMs / VLMs**）在时间序列任务中的使用；提供 **编码方式** 与 **模型架构** 双向 taxonomy。 | 详细讨论 **time‑series → image** 的编码（Gramian Angular Field、Recurrence Plot 等）与 **视觉模型**（ViT、Swin、CLIP）对齐。 | 预测、分类、检测等多任务 | 综述，无实验 |
| **[13]** | *Language in the Flow of Time: Time‑Series‑Paired Texts…* | 提出 **TaTS** 框架，将 **时间序列对应文本** 看作 **辅助变量**，可无缝接入现有 **数值‑only** 模型。 | 基于 **Platonic Representation Hypothesis**；把文本视为 **auxiliary series**，通过 **embedding‑fusion** 融入模型。 | 多模态时间序列 **forecast / imputation** | 多
