# 2024-08-26 · cs.LG · Part 1/1

> 论文数：53 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑08‑26 cs.LG 每日研究动态报告  

**数据来源**：当日 arXiv cs.LG 类别共 53 篇论文（标题 + 摘要），全部内容均基于作者提供的摘要，未进行任何捏造或推断。  

---

## 1️⃣ 本日热点主题概览  

| 主题 | 关联论文数量 | 关键技术/概念 |
|------|--------------|---------------|
| **大语言模型（LLM）在非语言任务的迁移** | 5 | AgentMove、LLM‑enhanced heterophilic graph learning、Reprogramming LLMs for spatio‑temporal forecasting、CURLoRA（LLM 低秩微调）、LLM‑based agentic框架 |
| **持续学习 / 在线学习** | 4 | Dual‑CBA、Alternate Experience Replay (AER)、Incremental Batch Normalization (IBN)、FedTOGA（联邦+全局 SAM） |
| **联邦学习与去中心化协同** | 4 | Cached‑DFL、FedTOGA、Neighborhood‑&‑Global‑Perturbation SAM (FedTOGA), Hyperdimensional Computing for Federated Foundation Model |
| **图神经网络解释、图结构学习** | 4 | PAGE、RAG4DyG、Exploring LLMs for heterophilic graphs、Graph Prompt Learning Survey |
| **模型压缩、低比特量化与硬件感知 NAS** | 4 | 1‑Bit FQT、MONAS（MCU‑NAS）、Adaptive Resolution Inference (ARI)、TSAK（知识蒸馏） |
| **不确定性与可信 AI** | 4 | Uncertainties of latent representations (CV)、Implicit Quantile Network (IQN) for uncertainty、Function‑Space MCMC for Bayesian Wide NNs、Explanation evaluation for machine‑generated‑text detectors |
| **自监督/生成式学习与流模型** | 3 | Meta Flow Matching (MFM)、Score‑based change‑point detection、Learning Tree‑Structured Composition of Data Augmentation |
| **算法评估与元学习工具** | 3 | AIRT‑Module（基于 IRT 的算法组合分析）、FSDEM（特征选择动态评估）、FS‑dem (feature selection metric) |
| **时空/物理建模与多模态** | 4 | Sentinel‑2+LSTM 水质预测、Transient‑CoMLSim（PDE‑DL）、Multilateral‑Attention GRU（COVID‑19 预测）、Hybrid Deep CNN+Autoencoders（CHF 预测） |
| **理论与数学分析** | 3 | One‑layer transformer impossibility, Symmetry & Critical Points, Dual‑Path network for flame thermoacoustic response |

> **整体趋势**：2024‑08‑26 这一天的论文显著聚焦在 **LLM 的跨模态/跨任务迁移**、**持续学习与联邦学习的高效实现**、以及 **模型压缩‑硬件感知**（尤其面向边缘/资源受限设备）的方法创新。与此同时，对 **可信度/不确定性**、**解释性** 与 **理论可解释性** 的关注度也在提升，形成了“高效‑可解释‑跨域”三位一体的研究热点。

---

## 2️⃣ 主题分解与论文概览  

### 2.1 大语言模型在非语言任务的迁移与微调  
| 编号 | 题目 | 主要贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|------------|
| **[1]** | **AgentMove: A Large Language Model based Agentic Framework for Zero‑shot Next Location Prediction** | 将 LLM 系统化用于“下一地点预测”。提出**三模块**（空间‑时间记忆、世界知识生成、集体知识提取）并在最后阶段进行推理，显著提升 8/12 评价指标（+3.33%~+8.57%）。 | 1）任务分解 + 专用模块；2）跨 LLM 兼容性；3）减轻城市间地理偏差。 | 两套真实移动数据（城市轨迹），对比12个基准指标。 |
| **[13]** | **Exploring the Potential of Large Language Models for Heterophilic Graphs** | 利用 LLM 的开放世界知识提升**异质图**（相邻节点标签不同）上的节点分类。两阶段：LLM‑enhanced edge discriminator + LLM‑guided edge reweighting。 | 1）LLM 细调识别同质/异质边；2）边权自适应传播；3）模型蒸馏以降低推理成本。 | 多个异质图基准（arXiv、WebKB 等），展示与传统 GNN 的显著提升。 |
| **[30]** | **Reprogramming Foundational Large Language Models (LLMs) for Enterprise Adoption for Spatio‑Temporal Forecasting Applications** | 将开放源码 LLM 与传统时空预测相结合，提出 **动态提示 + grouped‑query 多头注意**，并使用 **LoRA‑AMR** 进行轻量化微调。 | 1）跨模态时间序列表征；2）低秩适配 + 激活内存压缩；3）在企业内部硬件上可直接部署。 | 多个真实行业时序数据，显著提升预测精度。 |
| **[42]** | **CURLoRA: Stable LLM Continual Fine‑Tuning and Catastrophic Forgetting Mitigation** | 通过 **CUR 矩阵分解 + LoRA** 设计低秩微调框架，解决 LLM 连续学习的遗忘问题，并大幅减少可训练参数。 | 1）倒概率列/行采样作正则化；2）仅微调 U 矩阵（零初始化）。 | 多数据集实验显示在连续微调情境下保持任务性能且参数更少。 |
| **[31]** | **Hyperdimensional Computing Empowered Federated Foundation Model over Wireless Networks for Metaverse** | 将 **超维计算 (HDC)** 与 **联邦拆分学习** 结合，用于资源受限的元宇宙边缘设备，降低通信/计算开销。 | 1）分层拆分 + HDC 编码；2）传输功率‑带宽联合优化。 | MNIST 仿真，收敛速度提升 3.7×，对非 IID 数据保持鲁棒。 |

> **共性**：这些工作皆把 LLM 视为 **“通用知识引擎”**，通过 **任务分解、轻量化微调、或与传统时空/图模型融合**，在 **零样本或少样本** 场景实现显著提升。区别在于：  
> - **AgentMove** 侧重**移动轨迹的空间‑时间记忆**；  
> - **LLM‑heterophilic** 关注 **图结构的边属性**；  
> - **Reprogramming LLM for forecasting** 引入 **动态 prompts 与多头注意** 以捕获跨序列关联；  
> - **CURLoRA** 关注 **持续微调的遗忘抑制**；  
> - **Hyperdimensional Computing** 将 LLM 的大模型概念迁移到 **极限低功耗边缘**。

---

### 2.2 持续学习（Continual / Online Learning）  

| 编号 | 题目 | 关键贡献 | 方法细节 | 实验 |
|------|------|----------|----------|------|
| **[2]** | **Dual‑CBA: Improving Online Continual Learning via Dual Continual Bias Adaptors** | 提出 **双层偏置适配器 (Dual‑CBA)**：类别特定 CBA + 类别无关 CBA，兼顾分布漂移适应与实时测试需求。并新增 **Incremental Batch Normalization (IBN)** 用于内部循环的特征偏置缓解。 | 双适配器分别聚合新旧任务后验概率；IBN 重新估计 population statistics。 | 在四个 rehearsal‑based 基线与三大 CL 基准上实现显著提升。 |
| **[23]** | **May the Forgetting Be with You: Alternate Replay for Learning with Noisy Labels** | 通过 **Alternate Experience Replay (AER)** 利用遗忘将 **噪声样本与干净样本自动区分**，并配合 **Asymmetric Balanced Sampling (ABS)** 在记忆池中保持纯度。 | 交替 replay 让“易忘”样本标记为噪声；ABS 兼顾当前任务纯度与历史样本保留。 | 多数据集实验显示相较于传统 loss‑based 净化提升 4.71% 准确率。 |
| **[14]** | **Neighborhood and Global Perturbations Supported SAM in Federated Learning** | 在联邦学习中引入 **FedTOGA**：将 **局部扰动** 与 **全局 SAM** 结合，实现 **全局锐度感知** 与 **动态正则化校正**，收敛速度提升 30%，精度提升 1%。 | 1）邻域扰动近似局部 SAM；2）全局更新被动下发，校正本地正则化器；3）理论证明 $O(1/T)$ 收敛速率。 | 多个非凸联邦基准实验验证。 |
| **[32]** | **Contextual Bandit with Herding Effects** | 将 **用户行为的从众效应** 纳入上下文化多臂赌博模型，提出 **TS‑Conf**（Thompson Sampling under Conformity）并给出 regret 上界。 | 通过用户反馈模型捕获偏差，后验采样平衡探索/利用。 | 四大基准实验显示对推荐系统学习速度与准确率的提升。 |

> **共性**：所有工作均在 **“分布漂移+实时测试”** 的在线学习场景下寻找 **高效、低偏差的适配机制**。  
> - **Dual‑CBA** 与 **FedTOGA** 通过 **参数/正则化的全局‑局部协同** 解决了传统 CL 中的 **灾难性遗忘** 与 **本地最优** 问题。  
> - **AER** 通过 **利用遗忘的自然信号** 把噪声标记从记忆中剔除，创新性地把 **噪声学习** 与 **记忆策略** 结合。  
> - **TS‑Conf** 则把 **行为从众** 视为系统性偏置，提供了 **理论上可证的 regret bound**，拓宽了上下文化 Bandit 的应用边界。

---

### 2.3 联邦学习 / 去中心化协同  

| 编号 | 题目 | 核心创新 | 技术要点 | 实验回顾 |
|------|------|----------|----------|----------|
| **[3]** | **Decentralized Federated Learning with Model Caching on Mobile Agents** | 引入 **模型缓存**（Cached‑DFL）使移动节点在不稳定接触情况下仍能实现模型传播。理论证明缓存导致的 **模型陈旧度** 对收敛的影响，并设计多种缓存策略。 | 每个节点缓存自身+最近遇到的模型；相遇时交换全部缓存；本地聚合使用全部缓存模型。 | 车联网仿真显示收敛速度显著快于无缓存 DFL。 |
| **[14]** (已列) | **FedTOGA** | 通过 **全局 SAM 与邻域扰动** 统一优化/泛化目标，通信开销极低（只被动接收全局更新）。 | - | - |
| **[31]** (已列) | **Hyperdimensional Computing Empowered Federated Foundation Model** | 用 **超维计算** 替代传统梯度传输，配合 **联邦拆分学习** 大幅降低带宽需求。 | - | - |
| **[9]** | **Hierarchical Learning and Computing over Space‑Ground Integrated Networks** | 提出 **分层学习框架**，利用 LEO 与 GEO 卫星的异构特性完成 **全球聚合**。把空天网络抽象为有向图，转化为 **Directed Steiner Tree (DST)** 能耗最小化问题，提出 **TAEER** 近似算法。 | - | 在真实空间‑地面网络仿真中显著降低能耗。 |

> **共性**：关注 **通信稀疏、模型陈旧、能耗约束** 三大痛点。  
> - **模型缓存** 与 **缓存‑DFL** 通过 **延时容忍** 把移动性的不确定性转化为 **局部模型冗余**；  
> - **FedTOGA** 与 **Hyperdimensional Computing** 则把 **全局锐度感知** 与 **超维压缩** 结合，突出 **极低上行开销**；  
> - **空间‑地面层级学习** 将 **卫星网络拓扑可预测性** 用图算法形式化，提供了 **能耗最优的聚合路由**。

---

### 2.4 图神经网络解释与图结构学习  

| 编号 | 题目 | 贡献 | 方法要点 | 数据/实验 |
|------|------|------|----------|-----------|
| **[7]** | **PAGE: Parametric Generative Explainer for Graph Neural Network** | 提出 **参数化生成式解释框架**，通过 **auto‑encoder + 额外判别器** 学习因果特征并映射回子图，解释粒度为 **样本级**（而非节点/边）。 | 1）潜在空间降维提升因果特征提取；2）判别器捕获因果关系；3）解码器生成解释子结构。 | 人工与真实图数据实验显示 **Faithfulness、Accuracy、Efficiency** 均领先基线。 |
| **[38]** | **Retrieval Augmented Generation for Dynamic Graph Modeling** | 将 **检索‑增强生成** 用于 **动态图** 预测，引入 **时空对比学习** 选取高质量示例并进行 **图融合**。 | 支持 **传导（transductive）** 与 **归纳（inductive）** 场景；检索模块提供外部上下文。 | 多真实动态图（社交、推荐）数据集实验表明预测精度显著提升。 |
| **[13]** | *已在 2.1* | 通过 LLM‑增强边判别 & 边重加权提升异质图学习。 |
| **[37]** | **Towards Graph Prompt Learning: A Survey and Beyond** | 系统综述 **图提示学习**（Prompt for Graphs），分类 100+ 章节，梳理 **Prompt 设计、对齐、应用** 的最新进展。 | 归纳 **异构特征、拓扑差异** 对提示有效性的影响。 | 提供研究路线图，标示未解决的挑战（如大规模预训练 GNN Prompt）。 |

> **共性**：强调 **解释性** 与 **跨任务适配**：  
> - **PAGE** 通过 *生成式* 方式直接生成可视化子图；  
> - **RAG4DyG** 则采用 *检索+生成* 的双模态策略提升 **时序图预测** 的鲁棒性；  
> - **LLM‑heterophilic** 与 **Graph Prompt Survey** 把 **自然语言知识** 融入图结构学习，开辟 **跨模态图** 新方向。

---

### 2.5 模型压缩、硬件感知与低比特训练  

| 编号 | 题目 | 关键技术 | 亮点 |
|------|------|----------|------|
| **[21]** | **1‑Bit FQT: Pushing the Limit of Fully Quantized Training to 1‑bit** | 提出 **Activation Gradient Pruning (AGP)** 与 **Sample Channel joint Quantization (SCQ)**，在 1‑bit 训练下实现 +6% 平均精度提升，训练加速最高 5.13×。 |
| **[31]** (已列) | **Hyperdimensional Computing …** | 超
