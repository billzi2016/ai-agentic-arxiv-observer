# 2026-02-22 · cs.LG · Part 1/1

> 论文数：44 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑22 cs.LG 每日研究动态报告  

**文献数量**：44 篇（第 1/1 部分）  
**报告目标**：在严格依据摘要的前提下，围绕核心贡献、方法创新、任务场景和实验验证，梳理当天的研究热点、代表性工作、技术亮点，并为非专业读者提供可读的科普解释。  

---

## 1️⃣ 报告概览  

本日的 44 篇论文覆盖了 **理论复杂度、模型安全、生成模型反馈、专用基础模型、强化学习微调、学习型优化器、图神经网络与联邦学习、逆扩散加速、以及可解释/知识编辑等** 多个前沿方向。  
可粗略划分为 **七大热点主题**（见下文 2），每个主题内部形成了 2–4 条**共性总结**，随后对每篇论文进行**细节补充**，帮助读者快速定位感兴趣的工作。

---

## 2️⃣ 当日热点方向与代表性工作  

> **注**：以下每个小节先给出该方向的**共性认识**（为何会受到关注，技术难点是什么），随后列出**核心论文**（标题+主要贡献），最后点出**亮点或差异**。

### 2.1 理论复杂度与可训练性——“为何 ReLU 能让训练变得可解”
| 论文 | 关键贡献 |
|------|----------|
| **[1] Why ReLU? A Bit‑Model Dichotomy for Deep Network Training** | 在 **位级（bit‑level）模型** 下，对 Empirical Risk Minimization（ERM）的计算复杂度进行严格分析。证明：使用 **多项式激活（degree ≥ 2）** 时，训练问题是 **#P‑Hard**，甚至连单个梯度符号的判定都难以在 BPP 中完成；而使用 **分段线性激活（如 ReLU）** 时，问题落入 **NP‑complete**，且标准反向传播在多项式时间内可实现。该工作把 **有限精度** 从实现细节升格为 **学习可行性的根本决定因素**。 |
| **[15] Incremental Learning of Sparse Attention Patterns in Transformers** | 用 **高阶马尔可夫链** 来刻画 Transformer 如何逐步学习稀疏注意模式，展示 **从竞争到合作** 的学习阶段转变，并给出微分方程模型解释为何模型会先在 “简化假设空间” 中收敛再进入完整模型空间。 |
| **[16] Online Realizable Regression and Applications for ReLU Networks** | 为 **可实现（realizable）在线回归** 提供 **熵潜能（entropy potential）** 上界，证明在 **近似伪度量** 损失下，ReLU 网络的 **在线维度** 可用 **覆盖数积分** 表示，从而得到 **无时间上限的累计损失**（horizon‑free）结果。对 **ReLU 网络** 的在线学习理论提供了新的视角。 |

**共性解读**  
- 传统理论多在 **实数 RAM** 中给出 **∃ℝ‑complete** 的硬度；本日工作把 **位宽限制** 引入理论框架，直接解释了 **梯度爆炸/消失** 与激活函数之间的联系。  
- 通过 **马尔可夫** 与 **熵潜能** 等工具，研究者得到 **训练过程的动力学描述**，帮助解释为什么在实际训练中 **ReLU 能够保持数值稳定**，而高次多项式激活导致不可解的组合爆炸。

### 2.2 大模型安全、隐私与对抗 —— “从被动到主动的攻击”，以及 **可解释的未学习**  
| 论文 | 关键贡献 |
|------|----------|
| **[2] Learning to Detect Language Model Training Data via Active Reconstruction** | 提出 **Active Data Reconstruction Attack（ADRA）**：使用 **on‑policy 强化学习** 对目标模型进行 **微调**，迫使其 **主动重构** 训练样本。通过 **重构度量 + 对比奖励**，显著提升对 **预训练/后训练/蒸馏** 数据的成员推断精度（平均 +10.7%）。 |
| **[9] The Power of Decaying Steps: Enhancing Attack Stability and Transferability for Sign‑based Optimizers** | 分析 **符号梯度攻击**（I‑FGSM、MI‑FGSM）在 **非衰减步长** 下的收敛不稳问题，提出 **Monotonically Decreasing Coordinate‑wise Step‑sizes (MDCS)**，给出 **O(1/√T)** 的收敛上界，实验表明显著提升 **跨模型转移率** 与 **攻击稳定性**。 |
| **[11] Robust Predictive Uncertainty and Double Descent in Contaminated Bayesian Random Features** | 通过 **Huber‑式污染集合** 为随机特征回归的先验与似然引入 **不确定性容忍**，推出 **Imprecise Highest Density Region (IHDR)** 用于鲁棒预测；证明在适度污染下仍保持 **双峰（double‑descent）** 结构，并给出 **显式的方差上下界**。 |
| **[12] Detecting labeling bias using influence functions** | 利用 **影响函数**（梯度+海森矩阵）估计每条训练样本对模型预测的贡献，并在 **MNIST** 与 **CheXpert** 上验证能够高效检测 **标签偏差**（90% 以上的错误标签被捕获）。 |
| **[20] Understanding Empirical Unlearning with Combinatorial Interpretability** | 在 **两层网络的组合可解释性框架** 中复现实验性 **知识消除** 方法，分析它们是 **真正删除** 目标概念还是 **仅抑制表达**，并评估 **恢复** 的难易程度，提供了对 **模型“忘记”机制** 的可解释视角。 |

**共性解读**  
- 与传统的 **被动 MIAs**（仅观测输出）相比，**ADRA** 采用 **主动微调**，把 **强化学习** 引入攻击流程，开启了 **攻击-防御的博弈新维度**。  
- 对 **符号梯度攻击** 的理论分析表明 **步长衰减** 是提升 **收敛与迁移** 的关键，同样的思路也可以迁移到 **防御端的梯度裁剪**。  
- **鲁棒贝叶斯随机特征** 与 **影响函数检测标签偏差** 为 **模型安全** 提供了 **统计包装**（置信区间、影响度量），而 **知识未学习** 的可解释研究则提醒我们 **“忘记”** 并非简单删参数，而是隐藏在 **网络内部结构** 中。

### 2.3 生成模型的反馈循环与模型坍塌 —— “神经共振”
| 论文 | 关键贡献 |
|------|----------|
| **[3] Pushing the Limits of Inverse Lithography with Generative Reinforcement Learning** | 将 **掩模合成** 视为 **条件采样**，先用 **WGAN + 重构损失** 预训练生成器，再用 **Group Relative Policy Optimization (GRPO)** 进行 **RL 微调**（ imitation loss+ILT 指导）。在 **LithoBench** 与 **ICCAD13** 上实现 **≈2×** 的吞吐量提升和 **>20%** 的 EPE 改进。 |
| **[4] A Markovian View of Iterative‑Feedback Loops in Image Generative Models** | 通过 **马尔可夫链** 建模 **AI‑生成数据再次用于训练** 的反馈过程，提出 **神经共振（neural resonance）** 概念：在满足 **遍历性** 与 **潜空间收缩** 两个条件时，迭代反馈会趋向 **低维不变结构**，导致 **模型坍塌**。提供 **8‑类坍塌模式** 的分类体系以及诊断工具。 |
| **[23] DGPO: RL‑Steered Graph Diffusion for Neural Architecture Generation** | 将 **离散图扩散模型** 与 **强化学习** 结合，用 **Topological ordering + 位置编码** 处理 **有向无环图（DAG）** 结构（NAS），在 **NAS‑Bench‑201** 上实现 **≈最优** 的搜索性能，并验证 **方向信息** 对生成质量的关键作用。 |
| **[30] Training‑Free Cross‑Architecture Merging for Graph Neural Networks** | 通过 **Universal Message Passing Mixture (UMPM)** 将不同 GNN 架构映射到统一的 **operator space**，实现 **跨架构模型合并**（如 GCN 与 GAT）而无需重新训练，保持 **专家模型的精度** 并获得 **1.2–1.9×** 的推理加速。 |

**共性解读**  
- **生成式RL**（如 **GRPO**）正被用于 **复杂非凸** 任务的 **warm‑start**（如光刻掩模），显示出 **“先生成再细化”** 的有效工作流。  
- **反馈循环**（AI‑生成数据再入训练）被正式建模为 **马尔可夫过程**，揭示了 **神经共振**——一种潜空间的 **低维吸引子**——是导致 **模型退化** 的根本原因。  
- 在 **离散结构生成**（网络架构）和 **跨架构合并**（GNN）中，引入 **结构感知的强化学习** 与 **统一算子空间** 成为突破 **非凸/对齐障碍** 的关键技术。

### 2.4 专用基础模型 & 时间序列 / 图结构任务
| 论文 | 任务 & 数据 | 创新点 |
|------|------------|--------|
| **[7] TimeRadar** | 时间序列异常检测（TSAD） | 在 **fractional time‑frequency 域** 引入 **可学习旋转**（FTFRecon）以区分异常与常规模式；加入 **Contextual Deviation Learning** 捕获局部异常。 |
| **[21] Evaluating SAP RPT‑1** | 企业业务流程预测（结构化表格） | 评估 **SAP Retrieval‑Pretrained Transformer (RPT‑1)** 在 **需求预测 / 数据完整性 / 金融风险** 三大场景的 **in‑context** 推断能力，发现 **75–100 条上下文** 时可超过 **XGBoost**。 |
| **[43] LWM‑Temporal** | 无线信道时空表示学习 | 在 **angle‑delay‑time** 域设计 **Sparse Spatio‑Temporal Attention (SSTA)** ，大幅降低注意力复杂度并通过 **physics‑informed masking** 进行自监督预训练，提升长时域信道预测。 |
| **[28] CTS‑Bench** | 时钟树综合（CTS）物理设计的 GNN 预测 | 构建 **4,860** 套设计的 **raw vs. coarsened** 图对照，系统评估 **graph coarsening** 对 **clock‑skew** 预测的 **精度‑效率** 权衡，发现 **粗化** 可削减 **17×** GPU 内存但易导致 **负 R²**。 |
| **[41] Pavement Missing Condition Data Imputation** | 道路路面状态缺失值填补 | 采用 **集体学习的图卷积网络** 同时编码 **相邻路段特征** 与 **观测依赖**，在 **Texas DOT** 数据上实现 **可靠的缺失值预测**。 |
| **[40] VCDF** | 时间序列因果发现 | 在 **VAR‑LiNGAM / PCMCI** 基础上加入 **Validated Consensus‑Driven Framework**：通过 **时间块子集** 评估因果关系稳定性，提升 **F1** 达 **0.08‑0.18**。 |

**共性解读**  
- 随着 **大模型** 向 **特定行业** 渗透，**领域‑自适应的表示学习** 成为热点：**TimeRadar** 用 **分数傅里叶** 旋转，**LWM‑Temporal** 用 **物理感知掩码**，**RPT‑1** 用 **极少上下文** 达到接近传统机器学习的表现。  
- 对 **图结构** 的 **可解释性** 与 **效率** 探索尤为活跃：**CTS‑Bench** 暴露了 **图粗化** 的 “精度陷阱”，而 **Pavement** 提出 **依赖关系建模** 以提升缺失数据恢复。  

### 2.5 强化学习驱动的大模型微调（RLVR）  
| 论文 | 方法核心 |
|------|----------|
| **[2] ADRA**（已在 2.2 中出现） | **On‑policy RL** 通过 **微调** 诱导模型重构训练样本，实现更强的 **成员推断**。 |
| **[19] How to Allocate, How to Learn?** | 在 **RLVR** 场景下提出 **DynaMO**：① 用 **Bernoulli 方差** 指导 **动态 rollout 分配**；② 用 **梯度感知 advantage modulation** 抑制 **高置信度动作的梯度衰减**。 |
| **[31] Smooth Gate Functions for Soft Advantage Policy Optimization** | 研究 **GRPO** 中的 **硬剪裁**，系统比较 **多种平滑门函数**（Sigmoid、Softplus 等），在 **Qwen2.5‑7B‑Instruct** 上提升 **数学推理** 稳定性。 |
| **[33] LLMs Can Learn to Reason Via Off‑Policy RL** | 提出 **OAPL**（Optimal Advantage‑based Policy Optimization with Lagged Inference Policy），一种 **完全离线** 的 RL 算法，能够在 **400+ 步 lag** 的条件下保持 **性能**，并在 **LiveCodeBench** 上匹配 **DeepCoder**。 |
| **[37] Controllable Exploration in Hybrid‑Policy RLVR** | 引入 **CalibRL**：① **分布感知 advantage 加权** 控制探索；② 使用 **LeakyReLU** 进行 **专家校准**，在 **多模态 LLM** 推理基准上提升 **策略熵** 与 **收敛速度**。 |
| **[32] Active perception and disentangled representations...** | 将 **CLS（Complementary Learning System）** 与 **主动感知** 结合：快速学习子系统使用 **无泛化的离散表示**，与慢速统计学习者协同，实现 **zero‑shot / few‑shot** 递进学习。 |

**共性解读**  
- **RLVR**（Reinforcement Learning with Verifiable Rewards）正成为 **大模型推理调优** 的主流范式。  
- 关键难点在于 **资源分配**（rollout 数量）和 **梯度衰减**（高置信动作信息损失），**
