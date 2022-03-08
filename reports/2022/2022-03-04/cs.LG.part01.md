# 2022-03-04 · cs.LG · Part 1/1

> 论文数：33 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑03‑04  cs.LG（机器学习）每日研究动态报告**  

> 本报告依据当日 arXiv cs.LG 版块的 33 篇论文标题与摘要撰写，严格忠实原文信息，不进行任何捏造。为帮助非专业读者理解，文中对核心概念、技术路线和可能的实际意义均进行了通俗解释。报告结构分为若干热点方向，每个方向先给出整体概览，再对所属论文逐一说明其独特贡献、实验设置或应用场景。  

---

## 一、热点方向总览

| 方向 | 涉及篇数 | 主要技术关键词 |
|------|----------|----------------|
| 隐私保护与成员推断攻击 | 3 | Differential Privacy、Split Learning、Membership Inference |
| 联邦学习 / 分布式训练创新 | 3 | Horizontal Federated Learning、Continual Learning、Cloud‑Edge DRL |
| 神经架构搜索（NAS）与模型高效搜索 | 3 | Weight‑Sharing、Predictor、Training‑Free搜索 |
| 图神经网络与图算法进展 | 6 | GCN、Graph‑Convolution、Boltzmann Machine、二阶优化 |
| 可解释性、可靠性与安全评估 | 7 | Counterfactual、Explanation, OOD, Uncertainty, Safety‑Critical Metrics |
| 强化学习、Sim‑to‑Real 与环境设计 | 3 | Cloud‑Edge DRL、AutoDIME、Neural SA |
| 领域应用与大规模数据集 | 6 | EEG、流媒体欺诈、驾驶行为、海洋污染、COVID‑19 突变、Water‑Sediment |
| 组合优化与高效求解 | 5 | Simulated Annealing、Sketch、K‑Means、ML4CO、Boltzmann Machine |
| 其他理论/方法创新 | 5 | Distributionally‑Robust BO、Causal Discovery、Matrix Completion、Label‑Proportion Learning、Random R‑GCN |

下面按方向展开细致阐述。

---

## 二、隐私保护与成员推断攻击

### 共同点与研究动机
- **核心问题**：在机器学习模型被外部实体访问或共享时，**训练数据的隐私**容易泄露。  
- **攻击手段**：**Membership Inference (MI)** 通过观察模型输出或梯度，推断某条样本是否参与过训练。  
- **防御思路**：利用 **Differential Privacy (DP)**、梯度扰动或其他噪声机制，使得攻击者难以获取有意义信息。  

### 逐篇论文解析

| 编号 | 论文标题 | 关键贡献 | 实验/数据特点 |
|------|----------|----------|----------------|
| **[1]** | **Differentially Private Label Protection in Split Learning** | - 提出 **TPSL（Transcript Private Split Learning）**：在 **Split Learning** 框架中，对模型权重与 **通信消息** 同时施加 DP 噪声。<br>- 采用 **梯度扰动** 方式，提供 **可证明的差分隐私** 保障。<br>- 在 **大规模真实数据集** 上验证，显著降低标签泄漏成功率，并在效用‑隐私权衡上优于已有基线。 | 使用真实业务级数据集（如金融/医疗）进行大规模实验，展示 **标签泄漏攻击** 的防御效果。 |
| **[2]** | **User‑Level Membership Inference Attack against Metric Embedding Learning** | - 将 MI 攻击的粒度从 **record‑level** 提升到 **user‑level**，即判断某用户的 **任意图片** 是否曾出现在训练集中。<br>- 针对 **Metric Embedding**（常用于 Person Re‑ID）设计攻击，利用 **距离分布差异** 进行推断。<br>- 在多个 Re‑ID 数据集上实现 **高准确率**，证明即使攻击者没有精确的训练样本，也能完成推断。 | 评估数据集包括 Market‑1501、DukeMTMC‑reID 等公开的行人重识别基准。 |
| **[3]** | **An Efficient Subpopulation‑based Membership Inference Attack** | - 创新 **subpopulation‑based** 思路：不需要训练大量 **shadow model**，而是比较目标样本与 **同子群体**（语义相似）的模型输出差异。<br>- 当子群体样本缺失时，仅训练 **单个生成模型** 生成相似样本，进一步降低计算成本。<br>- 在保持 **SOTA 攻击精度** 的同时，将计算开销从 **数十/百** 个 shadow model 降至 **1‑2** 个模型。 | 实验覆盖 CIFAR‑10、CIFAR‑100 以及几个真实业务数据集，展示 **计算效率提升** 与 **攻击成功率** 的双赢。 |

**趋势提示**：从 **record‑level** 向 **user‑level**、**subpopulation** 迁移的攻击思路表明，隐私风险正向更 **宏观** 的层面扩散。防御方向则倾向于 **整体通信链路的 DP**（如 TPSL），而非只在模型本身加噪。

---

## 三、联邦学习与分布式训练创新

### 研究背景
- **水平联邦学习 (HFL)** 传统上只利用 **共同特征**，导致 **客户端特有特征** 被浪费。  
- **Split Learning** 通过把模型切分在不同方之间实现 **特征不泄露**，但仍面临标签泄漏风险。  
- **Sim‑to‑Real DRL** 需要大规模真实交互数据，单机训练成本高，亟需 **云‑边协同** 的计算架构。

### 论文细节

| 编号 | 论文标题 | 主要创新 |
|------|----------|----------|
| **[1]** | **Differentially Private Label Protection in Split Learning** | 通过 DP 保障 **Split Learning** 中的 **标签** 与 **中间梯度** 隐私，间接推动安全的分布式学习。 |
| **[8]** | **Continual Horizontal Federated Learning for Heterogeneous Data** | - 引入 **CHFL**：模型分为 **公共特征列** 与 **独特特征列** 两部分。<br>- **公共列** 采用传统 HFL 进行全局同步；**独特列** 在本地利用 **侧向连接** 与公共列共享知识，但不干扰全局聚合。<br>- 在多真实数据集上表现出 **显著优于** 仅使用公共特征或仅在本地训练的效果。 | 数据集包括 FEMNIST、Shakespeare 等异构特征场景。 |
| **[17]** | **Cloud‑Edge Training Architecture for Sim‑to‑Real Deep Reinforcement Learning** | - 设计 **云‑边双层架构**：边缘设备负责 **实时推理**，云端负责 **离线大规模梯度更新**。<br>- 采用 **Sim‑to‑Real** 迁移策略，使预训练的模拟环境策略能够在真实倒立摆系统上继续微调。<br>- 实证显示该架构能够 **在数十分钟** 内完成真实环境的自适应，而无需大量现场采样。 | 实验平台为实际硬件倒立摆，验证了 **实时控制** 与 **离线训练** 的分离优势。 |

**趋势提示**：**隐私保护** 与 **异构特征协同** 正在成为分布式学习的两大驱动力；未来可能出现 **DP‑enhanced Federated Split Learning** 之类的跨界融合方案。

---

## 四、神经架构搜索（NAS）与高效模型搜索

### 研究动机
- 传统 NAS 需要 **大量 GPU 计算**，常用 **权重共享** 与 **预测器** 两类加速手段。  
- 对 **Transformer** 这类参数庞大的模型，**训练成本** 更是瓶颈；因此出现 **training‑free** 搜索方法。

### 论文概览

| 编号 | 论文标题 | 方法亮点 |
|------|----------|----------|
| **[4]** | **WPNAS: Neural Architecture Search by jointly using Weight Sharing and Predictor** | - 将 **Weight‑Sharing SuperNet** 与 **Few‑Shot Predictor** 统一在同一框架。<br>- 通过 **self‑critical policy gradient** 结合直接评估、预测分数与 **硬件成本**（如 FLOPs）作为奖励。<br>- 引入 **Weakly Weight Sharing**（额外 **HyperNet**）以降低权重共享的负面影响。<br>- 在 **CIFAR‑10/100**、**ImageNet** 以及 **NATS‑Bench**, **DARTS**, **MobileNet** 搜索空间上均取得 **SOTA** 性能。 |
| **[6]** | **LiteTransformerSearch: Training‑free Neural Architecture Search for Efficient Language Models** | - 观察到 **decoder 参数量** 与 **Perplexity** 高度相关，提出 **使用参数量作为性能代理** 的训练‑free NAS。<br>- 在目标硬件上直接测量 **内存占用** 与 **延迟**，利用 **Pareto 前沿** 搜索得到 **性能‑效率平衡** 的 Transformer 结构。<br>- 在 **ARM CPU、NVIDIA GPU** 上搜索 GPT‑2 与 Transformer‑XL，发现 **16‑层模型** 可在 **1.5‑2.5×** 运行加速、**1.2‑2.0×** 内存节省下保持相同 perplexity。<br>- 搜索过程 **≤3 小时**，且在普通笔记本上即可完成，显著降低 **碳足迹**。 |
| **[14]** | **Neural Simulated Annealing** | - 将 **Simulated Annealing** 的 **邻域生成** 视为 **强化学习策略**，使用 **小型等变神经网络** 学习更优的提议分布。<br>- 在 **Rosenbrock**、**Knapsack**、**Bin Packing**、**Traveling Salesperson** 等基准上超越传统 SA，并可 **迁移** 到规模更大的问题，性能接近业内高级求解器。 | 虽然侧重点是 **全局优化** 而非 NAS，但其“学习搜索策略”思路与 **预测器驱动的 NAS** 有共通之处。 |

**趋势提示**：**权重共享 + 预测器** 的 **混合式** 搜索正在成为主流；与此同时，**训练‑free** 搜索（如 LiteTransformerSearch）显示出 **大模型时代** 对 **资源友好** 方法的迫切需求。未来可能出现 **DP‑aware NAS**、**跨模态搜索**
