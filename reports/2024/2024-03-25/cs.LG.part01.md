# 2024-03-25 · cs.LG · Part 1/1

> 论文数：54 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑03‑25 cs.LG 研究动态报告  

**数据来源**：本报告基于 arXiv 2024‑03‑25 cs.LG 分类下全部 54 篇论文的标题与摘要，严格忠实原文信息，未加入任何未出现的推断。  

---

## Ⅰ. 当日热点概览  

| 热点方向 | 参与论文数量 | 关键技术关键词 |
|----------|--------------|----------------|
| **联邦学习与分布式优化** | 9 | SignSGD‑FV、FedU2、FedAC、DP‑online‑FL、BHerd、FedFixer、FLIGAN、Differentially Private Online FL、Unsupervised Regret‑Loss |
| **图结构学习（图神经网络、图生成、图增强）** | 7 | GLIDER、GraphAug、GLAD、BOSouL、DMNS、CoDy、CADGL |
| **大规模生成模型与扩散模型** | 4 | Guided Diffusion Poisoning (GDP)、I‑Diff、I‑Diff (结构正则化)、Diffusion‑based Negative Sampling (DMNS) |
| **鲁棒性 / 对抗防御 & 解释性** | 6 | Ensemble Low‑Curvature, Explanation‑aware Backdoors, SCOD, The Anatomy of Adversarial Attacks, DeepKnowledge, Sanity Checks for Explanation Uncertainty |
| **分布外（OOD）与泛化** | 4 | GLIDER、Skews in Phenomenon Space、DeepKnowledge、SCOD |
| **强化学习 表征学习** | 2 | Action‑Bisimulation Encoding、Weak Convergence of Online Actor‑Critic |
| **弱监督 / 标签稀缺** | 3 | Reduced Label (长尾)、Determined Multi‑Label Learning、ProIn (Progressive Interaction) |
| **时空/交通预测** | 1 | LSTTN (Long‑Short Term Transformer) |
| **工业/物理仿真** | 3 | Style Filter (工业 Transfer Learning)、Symmetric Basis Convolutions (流体)、FOOL (卫星特征压缩) |
| **可解释性/评估/测试** | 3 | DeepKnowledge、Explanation Uncertainty Sanity Checks、Uncertainty Quantification for Gradient‑based Explanations |
| **其它理论与算法** | 5 | MaxSAT‑based Interpretable Rules、Slide‑loss SVM、Convergence of Entropy‑regularized IRL、Online Actor‑Critic Weak Convergence、Privacy‑Robustness Trade‑off |

> **总体趋势**：  
> 1. **联邦学习**仍是最活跃的子领域，围绕 **异构数据、标签噪声、通信压缩、隐私保护** 等痛点展开大量新算法。  
> 2. **图学习**从 **OOD 泛化** 到 **生成模型** 再到 **对抗防御**，表现出跨任务的统一关注——如何在 **结构信息** 与 **分布偏移** 中保持稳健。  
> 3. **生成模型** 的研究重点从 **提升图像质量** 逐步转向 **攻击/防御**（Guided Diffusion Poisoning）以及 **结构正则化**（I‑Diff）。  
> 4. **可解释性与鲁棒性** 结合成为热点，出现了 **解释‑aware 对抗防御**、**解释不确定性检查**、以及 **基于知识的测试准则**（DeepKnowledge）。  
> 5. **弱监督** 与 **标签稀缺** 场景（长尾、Multi‑Label、交互式轨迹）持续受到关注，提出了 **Reduced Label**、**Determined Multi‑Label** 与 **Progressive Interaction** 三种新标注范式。

---

##Ⅱ. 代表性工作细分与核心贡献  

### 1. 联邦学习与分布式优化  

| 编号 | 论文标题 | 核心贡献 | 方法特点 | 适用场景 |
|------|----------|----------|----------|----------|
| 【4】| **SignSGD with Federated Voting** | 提出 **signSGD‑FV**：在一位投票框架中加入 **可学习权重**，实现对算力异构（mini‑batch 大小不同）的设备的加权投票。 | 理论给出 **统一收敛率**（权重已知或不完全已知），实验表明在异构 mini‑batch 环境下收敛更快。 | 边缘设备算力不均、通信受限的分布式训练。 |
| 【8】| **Rethinking the Representation in Federated Unsupervised Learning with Non‑IID Data** | 面向 **FUSL**（无标签联邦学习）提出 **FedU2**，通过 **Flexible Uniform Regularizer (FUR)** 防止本地表示坍塌、并在服务器端使用 **Efficient Unified Aggregator (EUA)** 统一表征空间。 | 解决 **表示坍塌** 与 **表示空间不一致** 两大瓶颈。 | 非 IID、无标签的联邦环境（如跨设备图像聚类）。 |
| 【13】| **FedAC: An Adaptive Clustered Federated Learning Framework for Heterogeneous Data** | **FedAC** 在 **Clustered FL** 基础上：① **网络解耦 + 子模块不同聚合** 让全局知识渗透；② **基于降维的在线模型相似度度量**；③ **动态聚类数调节**。 | 在 CIFAR‑10/100 上提升 **≈1.8% – 12.7%** 准确率。 | 数据分布高度异质且聚类数未知的联邦场景。 |
| 【18】| **Differentially Private Online Federated Learning with Correlated Noise** | 在 **在线联邦学习** 中引入 **时序相关噪声**，在保证 \((\epsilon,\delta)\)-DP 的前提下提供 **动态 regret 上界**，并在 **准强凸** 条件下控制漂移误差。 | 将 DP 噪声的 **相关性** 用于提升效用，实现 **online‑DP** 的理论保证。 | 连续流式数据、隐私要求严格的联邦系统。 |
| 【19】| **Accelerating Federated Learning by Selecting Beneficial Herd of Local Gradients** | **BHerd**：通过 **Herding** 将本地梯度映射为 **排序**，选取最接近全局平均的前部梯度上报，减轻 Non‑IID 数据的负面影响。 | 只传递“有益”梯度，提高收敛速度，实验在多数据集上验证有效。 | 受 Non‑IID 影响显著的联邦学习。 |
| 【20】| **FedFixer: Mitigating Heterogeneous Label Noise in Federated Learning** | 引入 **个人化模型 + 全局模型** 双模型协同，用 **置信正则化** 与 **距离正则化** 抑制噪声标签导致的过拟合。 | 在高度异构标签噪声环境下显著提升鲁棒性。 | 客户端标签噪声分布不一致的联邦学习。 |
| 【24】| **Enhancing Industrial Transfer Learning with Style Filter** | **Style Filter**：在迁移前 **过滤源域数据**（无标签），降低数据量同时不牺牲或提升迁移性能。 | 与任何下游模型解耦，适用于工业少数据场景。 | 工业视觉、缺乏标注的迁移学习。 |
| 【28】| **FOOL: Addressing the Downlink Bottleneck in Satellite Computing with Neural Feature Compression** | **FOOL**：任务无关的 **特征压缩**，利用 **上下文嵌入** 与 **跨块依赖** 减少下行流量，数据量提升 **>100×**。 | 在低轨卫星网络中实现高效下行。 | 卫星影像、边缘计算。 |
| 【38】| **Do LLM Agents Have Regret?** | 对 **LLM‑Agent** 在在线学习与博弈中的 **regret** 进行实验与理论分析，提出 **Regret‑Loss**（无监督）提升无后悔行为。 | 将 **no‑regret** 理论引入 LLM 交互，提供 **通用的 regret‑loss** 优化框架。 | LLM 驱动的交互式系统、多人博弈。 |

> **共性**：所有工作均围绕 **通信/计算/隐私约束** 去改善 **模型收敛、鲁棒性或迁移效果**；方法上既有 **新型聚合/权重学习**（signSGD‑FV、FedAC），也有 **数据端预处理**（Style Filter、FOOL），以及 **理论指标**（DP regret、SCOD） 的严谨分析。

### 2. 图结构学习与图生成  

| 编号 | 论文标题 | 核心贡献 | 方法创新点 | 评估/实验 |
|------|----------|----------|-----------|----------|
| 【1】| **Graphs Generalization under Distribution Shifts** | 首个系统化 **OOD 图学习** 框架 **GLIDER**，在 **属性 + 拓扑** 双方向建模多域变异并最小化表示空间差异，针对 **节点层 OOD** 任务实现显著提升。 | 同时处理 **节点特征** 与 **图结构** 的分布漂移；引入 **不变域生成** 机制。 | 多基线实验显示在属性+结构双重偏移下的优势。 |
| 【27】| **Graph Augmentation for Recommendation** | 提出 **GraphAug**：基于 **Graph Information Bottleneck (GIB)** 的 **噪声消除型数据增强**，并使用 **自适应对比视图** 解决 **噪声对比学习** 与 **GNN 过平滑** 两大痛点。 | 通过 **信息瓶颈** 自动提取关键自监督信号；对比视图自适应生成。 | 在真实推荐数据上显著优于所有基线。 |
| 【40】| **GLAD: Improving Latent Graph Generative Modeling with Simple Quantization** | **GLAD**：在 **离散潜在空间** 中进行 **图生成**，采用 **Diffusion Bridge** 学习离散先验，避免连续潜空间的非自然假设。 | **离散潜空间 + 量化** 让图结构离散性得以保留；首次在 **等变** 潜在生成上取得 SOTA。 | 多图基准实验表明竞争或超越当前最优。 |
| 【35】| **Multiple-Source Localization from a Single-Snapshot Observation Using Graph Bayesian Optimization** | **BOSouL**：利用 **贝叶斯优化** 在 **潜在空间** 生成多源负样本，兼容任意扩散模型，实现单快照多源定位的高鲁棒性。 | 将 **BO** 扩展到 **集合输入**（节点集合），提升采样效率。 | 实验显示跨图结构、跨扩散模型的稳健表现。 |
| 【54】| **Diffusion‑based Negative Sampling on Graphs for Link Prediction** | **DMNS**：基于 **扩散模型的马尔可夫链** 产生 **可控硬度** 的负样本，遵循 **sub‑linear positivity principle**，提升对比学习的负样本质量。 | 从 **潜在空间** 而非已有子结构采样，硬度可调。 | 多基准数据集实验验证显著提升链接预测性能。 |
| 【39】| **CoDy: Counterfactual Explainers for Dynamic Graphs** | 提出 **CoDy**：结合 **Monte‑Carlo Tree Search** 与 **时空局部影响** 的启发式策略，搜索 **动态图** 的 **反事实子图**，实现对 **TGNN** 预测的实例级解释。 | **模型无关**、对 **时序/空间** 兼顾的搜索框架。 | 在多数据集上对比类方法提升 **16% AUFSC+**。 |
| 【49】| **CADGL: Context‑Aware Deep Graph Learning for Predicting Drug‑Drug Interactions** | 使用 **定制化 VGAE** 和双 **Context Preprocessor**（局部邻居、分子上下文）建模 **DDI**，在异构图上实现更强的特征抽取与预测。 | 结合 **局部+全局** 上下文，提升临床价值的 DDI 预测。 | 实验与案例研究均胜现有最优。 |

> **共性**：这些工作把 **图结构的多模态信息**（属性、拓扑、时序、上下文）与 **分布/噪声/生成** 的挑战结合，提出 **离散潜在、信息瓶颈、贝叶斯优化、对比增强** 等新工具，展示了 **图学习从预测→解释→生成** 的全链路进展。

### 3. 生成模型（Diffusion、对抗、结构正则）  

| 编号 | 论文标题 | 关键贡献 | 方法亮点 |
|------|----------|----------|----------|
| 【2】| **Generating Potent Poisons and Backdoors from Scratch with Guided Diffusion** | **Guided Diffusion Poisoning (GDP)**：利用 **引导扩散** 直接从噪声生成 **更具毒性的基样本**，可与任意后续攻击配合提升效果。 | 从 **零样本** 生成攻击样本，显著超越现有 SOTA。 |
| 【33】| **I‑Diff: Structural Regularization for High‑Fidelity Diffusion Models** | 在 **DDPM** 中加入 **结构正则化**（I‑Diff），显著提升 **密度与精度**（CIFAR‑100 上分别 +10% / +37%），且模型‑无关。 | 将 **数据结构信息** 注入噪声预测损失。 |
| 【29】| **Symmetric Basis Convolutions for Learning Lagrangian Fluid Mechanics** | 提出 **连续卷积 + 可分离基函数** 的 **SFBC** 框架，系统评估 **Fourier、奇偶对称** 基函数，在 1D/2D SPH 流体模拟中实现 **最高准确度与泛化**。 | 通过 **对称基函数** 强化数值稳定性，省去手工窗口函数。 |
| 【31】| **DeepKnowledge: Generalisation‑Driven Deep Learning Testing** | 基于 **knowledge generalisation** 理论，定义 **Transfer Knowledge Neurons**，提供 **generalisation‑aware coverage** 指标并在多数据集、对抗攻击下提升检测率至 **+10%**。 | 将 **测试覆盖** 与 **泛化能力** 直接关联，提供可量化的可信度。 |
| 【23】| **Bridging Privacy and Robustness for Trustworthy Machine Learning** | 在 **PAC 学习** 框架下系统化 **LDP、MBP、ABP** 的关系，证明 **隐私机制本身提供 PAC‑robustness**，给出 **privacy‑leakage → robustness** 的新上界。 | 从理论上把 **隐私** 与 **鲁棒性** 统一。 |
| 【32】| **The Anatomy of Adversarial Attacks: Concept‑based XAI Dissection** | 使用 **概念层解释 (XAI)** 分析 **对抗攻击** 对 CNN **概念空间** 的影响，发现攻击向量可线性分解为 **目标特定的概念组件**。 | 为 **概念层防御** 提供新视角。 |

> **共性**：从 **攻击生成**（GDP）到 **高保真生成**（
