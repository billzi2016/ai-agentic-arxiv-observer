# 2024-02-06 · cs.LG · Part 1/1

> 论文数：121 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑02‑06  cs.LG（机器学习）每日研究动态报告**  
（共 121 篇论文，按主题归类并提炼核心贡献，兼顾非专业读者的科普说明）

---

## 一、热点方向概览

| 序号 | 主题 | 论文数量（大致） | 关键词/技术 |
|------|------|----------------|------------|
| 1 | **大模型（LLM）与检索/记忆增强** | 5 | Retrieval‑Augmented Planning、Self‑Reflective LLM、Cross‑Task Linearity、LLM‑Driven Bayesian Optimisation、LLM‑Generated Materials |
| 2 | **图机器学习、图生成与图表示** | 13 | 知识引导网络 Lens、PARD、CAMBranch、Similarity‑based Neighbor Selection、Partial Gromov‑Wasserstein、Mask‑ed Graph Auto‑Encoder、Graph‑LLM、FairWire、Dynamic Graph NN (PRES)、GNN 隐私攻击、超大规模图生成等 |
| 3 | **因果发现与 Granger‑Causality** | 4 | Bayesian VAR with Factorised Granger‑Causal Graphs、Instance‑wise Self‑Attentive Hawkes、COAT‑Causal‑Assistant、ISAHP |
| 4 | **强化学习（RL）与安全** | 7 | Transductive Reward Inference、SUB‑PLAY（部分观测 MARL 对抗）、Bagged Reward RL、No‑Regret RL in Smooth MDPs、Return‑Aligned Decision Transformer、Entropy‑regularised Diffusion Policy、In‑Context RL Safety |
| 5 | **隐私、差分隐私与安全压缩** | 5 | Disparate Impact of Linearization for Private Inference、PrivateLASSO（高维 DP‑Bandits）、Fed‑CVLC（可变码长压缩）、On Provable Privacy Vulnerabilities of Graph Representations、FediAC（网络内联邦学习） |
| 6 | **神经网络理论与可解释性** | 9 | Convex Relaxations of ReLU Nets、Cross‑Task Linearity、Neural Collapse & Low‑Rank Bias、Gauge Freedom in Diffusion Models、Symbol Correctness in Neuro‑Symbolic DNN、Linear Attention‑Hedgehog、Asymmetric Belief Updating、Neural Networks Learn Statistics、Neural Collapse vs Label Smoothing |
| 7 | **生成模型、扩散与离散扩散** | 6 | Unified Discrete Diffusion (USD3)、PARD（自回归‑扩散混合）、Entropy‑regularised Diffusion Policy、DDPM 6‑step教程、DM‑PINN（密集乘积 PINN）、QuIP# 量化 |
| 8 | **联邦学习、通信与压缩** | 5 | Fed‑CVLC、FediAC、Variable‑Length Code Compression、Compression for Training Data Attribution、Fed‑Truth / FRECA 客户端贡献评估 |
| 9 | **时序、时间序列与基础模型** | 3 | MOMENT（时序基础模型）、Scaling Laws for Surrogate Data、Temporal Label Noise Learning |
| 10| **科学/工程应用（网络流量、移动分析、空气质量、材料、药物、气象等）** | 15 | Lens、Digital‑Twin Mobility Profiling、AirPhyNet、Fine‑tuned LLM for Materials、R2E drug‑target, CasCast 气象、SPACE‑group Crystal Generation、Molecular Uncertainty‑CVs、等 |
| 11| **模型压缩、量化、硬件友好** | 4 | ReLU² 稀疏 LLM、BiLLM（1‑bit量化）、QuIP#（4‑bit+），LightHGNN（HGNN → MLP） |
| 12| **监督学习、数据噪声、异常检测** | 5 | Disparate Impact on Group Accuracy、Weakly‑Supervised Anomaly Detection (KDAlign)、Efficient Outlier Generation (BISECT)、Adversarial Unlearnable Data (AUE/AAP)、Confident Calibration for Conformal Prediction |

> **总体趋势**：  
> 1. **大模型的记忆/检索与可解释化** 正在快速成熟——从 **RAP** 的经验回放到 **Self‑Reflective LLM** 的自我解释，再到 **LLM‑BO** 的自然语言封装。  
> 2. **图学习** 不再局限于节点分类，出现 **知识‑导向的网络流量模型 Lens**、**Permutation‑Invariant Diffusion (PARD)**、**Partial Gromov‑Wasserstein** 等新型距离度量与生成框架，且 **公平/隐私** 议题同步升温。  
> 3. **因果推断** 结合 **深度点过程**（ISAHP）和 **贝叶斯 VAR**，实现了从宏观到实例层面的细粒度因果发现。  
> 4. **强化学习安全** 通过 **Transductive Reward Graph**、**Bagged Reward**、**Adversarial Partial‑Obs MARL** 等手段，向 “离线+安全” 方向迈进。  
> 5. **理论研究** （凸松弛、神经坍塌、线性注意力等）继续提供对深度网络为何有效的解释，为后续算法设计提供理论支撑。  

---

## 二、代表性工作详细解读（按主题划分）

### 1. 大模型（LLM） 与 检索/记忆 增强  
| 论文 | 核心贡献 | 方法特点 | 任务场景/实验 |
|------|----------|----------|---------------|
| **RAP: Retrieval‑Augmented Planning** | 首次把 **检索** 与 **规划** 结合，实现 LLM 在多模态环境下的“记忆回溯”。 | 动态检索过去经验，存入 **Contextual Memory**；兼容纯文字和视觉/机器人输入。 | 在文本基准取得 SOTA；在机器人/游戏等 **embodied** 任务显著提升。 |
| **Self‑Reflective Large Language Models for Explainable Stock Prediction (SEP)** | 通过 **自我反思 + PPO** 让 LLM 既预测股票涨跌，又生成可读解释，且无需人工标注解释数据。 | 代理在**Summarize‑Explain‑Predict**三阶段循环学习；奖励函数通过 **Proximal Policy Optimization** 调整。 | 超越传统深度学习与纯 LLM 基准的准确率和 Matthews Correlation；在组合投资任务中亦表现优秀。 |
| **On the Emergence of Cross‑Task Linearity (CTL)** | 发现从同一预训练检查点微调得到的模型之间的 **线性插值** 在特征空间也呈线性，这解释了 **模型合并/编辑** 的可行性。 | 大规模实验验证；提出 **参数空间 ↔ 特征空间线性映射** 的假设。 | 为模型合并、迁移学习提供理论依据。 |
| **LLM‑BO (LLAMBO)** | 将 **LLM** 直接嵌入 **贝叶斯优化** 环境，使用自然语言描述目标函数并让 LLM 产生候选点。 | 零‑shot warm‑starting、上下文驱动的 surrogate 建模；无需微调 LLM。 | 在超参数调优任务上显著提升样本效率。 |
| **Fine‑Tuned LLMs Generate Stable Inorganic Materials** | 把 **LLM** 细调到 **材料文本**（原子序列）上，实现 **90%** 以上的化学约束满足率，生成的结构在 **DFT**/ML‑Potentials 上表现优于扩散模型 CDVAE。 | 使用 **化学符号化** 的文本输入；规模化 LLM（LLaMA‑2 70B）提升对对称性的捕获。 | 材料发现、晶体结构推断。 |

**科普解释**：传统大语言模型在一次性生成答案时“忘记”过去的经验。RAP 像人类一样，在面对新情境时先去“回忆”相似的过去案例再做决策；SEP 则让模型在预测前先自我审视、解释自己为何这么判断，从而产生可读的理由。

---

### 2. 图机器学习与生成  
| 论文 | 核心贡献 | 方法亮点 | 任务与数据 |
|------|----------|----------|-----------|
| **Lens: A Knowledge‑Guided Foundation Model for Network Traffic** | 首个 **知识引导** 的网络流量“大模型”，在 **分类** 与 **生成** 双任务上均领先。 | **Knowledge‑Guided Mask Span Prediction**（保留端口数字等网络知识）； **Closed‑ended Generation** 重新定义分类为生成任务，实现对新类的快速适配。 | 在 12 项网络流量基准上 96.33% 平均准确率；生成任务提升 30%‑33% 评估指标。 |
| **PARD: Permutation‑Invariant Autoregressive Diffusion** | 将 **自回归** 与 **扩散** 融合，保持 **排列不变** 的优点，解决图生成对顺序敏感的问题。 | 引入 **Partial Order**（节点‑边块）并用 **Equivariant Transformer** 同时并行训练所有块；配合 **高阶 Graph Transformer**。 | 分子图、非分子大规模图（MOSES 1.9M）上 SOTA。 |
| **Partial Gromov‑Wasserstein (PGW) Metric** | 正式定义 **部分 GW** 为 **度量**（而非仅是差异），并给出 **Frank‑Wolfe** 求解等价算法。 | 可求 **barycenter**，在 **形状匹配/检索/插值** 上直接替代传统 GW。 | 形状匹配、检索实验显示显著提升。 |
| **CAMBranch: Contrastive Learning with Augmented MILPs for Branching** | 通过 **变量平移** 生成 **Augmented MILPs (AMILPs)**，在仅使用 10% 原始专家数据的情况下提升 **Branch‑and‑Bound** 分支策略。 | **对比学习** 捕捉 MILP 特征；扩充数据显著降低收集强分支样本的成本。 | MIXED‑INTEGER 线性规划求解基准。 |
| **Similarity‑based Neighbor Selection (SNS) for Graph LLMs** | 通过 **SimCSE** 生成语义相似的邻居，改善 **文本属性图**（TAG）在 LLM 中的节点分类表现。 | 训练‑免费、归纳式、适用于大模型；显著缓解 **over‑squashing** 与 **heterophily**。 | PubMed、Cora 等标准 TAG 基准，SOTA。 |
| **FairWire: Fair Graph Generation** | 分析并缓解 **生成图模型** 产生的结构偏差，提出 **公平正则项** 与 **FairWire 框架**。 | 在真实网络与合成图上均降低 **预测不公平性**，兼顾生成质量。 | 社交网络、金融交易网络。 |
| **On Provable Privacy Vulnerabilities of Graph Representations** | 给出 **相似度‑基于边重构攻击** 的非渐进上界，证明 **稀疏图** 极易被恢复。 | 同时分析 **Noisy Aggregation (NAG)** 对抗该攻击的效果。 | GNN 表示安全评估。 |

**科普解释**：图结构天然带有 **节点顺序/排列** 的不确定性。PARD 通过“部分有序”把图拆成块，既保留自回归的逐块生成优势，又用扩散的全局一致性；Lens 则在网络流量的“明文报文 + 加密负载”里插入 **域知识**（端口号、协议层），让模型对隐蔽流量也能“懂”。  

---

### 3. 因果发现与 Granger‑Causality  
| 论文 | 关键创新 | 方法细节 | 实验/应用 |
|------|----------|----------|-----------|
| **Bayesian VAR with Factorised Granger‑Causal Graphs** | 将 **Granger 因果图** 与 **VAR 系数** 完全分离，用 **层级因子化先验** 直接对二值因果图建模。 | 高效后验推断；少量超参数；在 **低数据** 环境下表现更好。 | 合成、半合成、气候时间序列实验。 |
| **Instance‑wise Self‑Attentive Hawkes Processes (ISAHP)** | 首个 **实例级**（每条事件）因果推断的神经点过程模型，满足 **Granger 因果** 的理论要求。 | 采用 **Transformer‑Self‑Attention** 逼近强度函数；可直接输出 **因果矩阵**。 | 在合成／真实多类型事件序列上实现 SOTA。 |
| **COAT (Causal representatiOn AssistanT)** | 使用 **LLM** 提取 **隐藏因果变量** 并通过 **Markov Blanket**/ **Partial Ancestral Graph** 迭代构建因果图。 | LLM 生成候选变量 → 与传统 CD 结果 **feedback** 循环；理论保证。 | 生物医学、社交文本等跨模态因果任务。 |
| **Learning Granger Causality from Instance‑wise Self‑attentive Hawkes Processes** (同上) | — | — | — |

**科普解释**：传统 Gr
