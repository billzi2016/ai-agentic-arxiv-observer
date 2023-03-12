# 2023-03-08 · cs.LG · Part 1/1

> 论文数：51 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑03‑08  cs.LG（机器学习）每日研究动态报告**  
*共计 51 篇论文（第 1/1 部分），以下内容全部基于论文摘要撰写，未作任何捏造或推断。*

---

## 一、热点研究方向概览

| 序号 | 方向 | 涉及论文（摘要标题） |
|------|------|----------------------|
| 1 | **多任务 / 多路径表示学习** | 1、5、11、12、15、20 |
| 2 | **联邦学习、隐私保护与个性化** | 2、3、23、28、44、45 |
| 3 | **强化学习（安全约束、探索）** | 4、8、42 |
| 4 | **对比学习、消息传递视角** | 10、34 |
| 5 | **多模态 / 鲁棒融合** | 5、27、31、35、36 |
| 6 | **公平性、多校准与等价性** | 6、32 |
| 7 | **大模型审计、解码与形式化验证** | 7、30、46、33 |
| 8 | **生成模型的扩散 / 离散化** | 26、34、36 |
| 9 | **几何不变性、G‑invariant 网络** | 24、32 |
|10 | **可解释性、对抗鲁棒性** | 41、48、51 |
|11 | **特定领域应用（医学、交通、结构、代码等）** | 2、14、16、17、18、19、21、22、25、37、40、45、49、50 |
|12 | **理论突破（PAC 学习、SME、最优收敛率）** | 3、9、12、28、40、42、44、58?（本列表不含 58） |

> **总的趋势**：2023 年 3 月的 cs.LG 论文集中，**隐私‑联邦学习**、**多任务/多路径表示**、**对比学习的图视角**、以及**生成模型的无限维/离散化**四大主题最为活跃。它们共同体现了 **“效率‑安全‑可解释”** 三位一体的研究需求。

---

## 二、代表性工作及核心贡献

### 1. 多任务 / 多路径表示学习
| 编号 | 核心贡献 | 方法特点 | 实验/应用 |
|------|----------|----------|------------|
| **1** “Provable Pathways: Learning Multiple Tasks over Multiple Paths” | 从**统计学习理论**出发，为 **Multipath MTL**（在同一超网络中为每个任务选择一条路径）给出 **Gaussian 复杂度** 的**可证明的泛化界**，并在树形计算图上证明可实现任务层次聚类。 | ① 任务‑特定子网被视作 **supernet** 中的 **路径**；② 通过 **线性表示** 的例子展示界的可计算性；③ 对比传统 MTL，给出**在浅层超网下的严格优势条件**。 | 在树形计算图上进行层次聚类实验，验证 **Multipath MTL** 在 **层级任务** 上的优势。 |
| **5** “Semantically Consistent Multi‑view Representation Learning” | 将 **语义一致性** 融入 **无监督多视图表示学习**（UMRL），通过 **对比学习** 同时对 **视图内部重建** 与 **统一特征** 施加语义对齐约束。 | 两大模块：① **within‑view reconstruction**；② **统一特征学习**，二者通过 **对比损失** 联合；③ 语义标签在 **特征空间** 对齐，实现 **视图语义共识**。 | 在多视图数据集上超过多种 SOTA 方法，证明语义信息的利用显著提升统一特征质量。 |
| **11** “Learning Hybrid Interpretable Models: Theory, Taxonomy, and Methods” | 系统化 **混合模型**（可解释子模型 + 黑盒子模型）的 **PAC 泛化理论**、**训练范式分类**（Post‑Black‑Box / Pre‑Black‑Box）以及 **HybridCORELS** 实现。 | ① 证明 **透明度甜点**（optimal transparency）存在；② 将 **CORELS**（最优可解释规则学习）扩展为 **HybridCORELS**，提供 **最优可解释子模型证书**；③ 在 **透明度-性能** 之间实现可调。 | 在公开数据集上与 **Hybrid‑Rule‑Set**、**Companion‑Rule‑List** 对比，表现与单独黑盒相当甚至更好。 |
| **12** “Loss‑Curvature Matching for Dataset Selection and Condensation” | 提出 **LCMat** 目标：在模型参数空间 **匹配原始数据与压缩数据的 loss 曲率**（而非单点 loss），从而在 **参数扰动** 区域保持更好泛化。 | ① 通过 **最坏情况曲率差** 上界得到可实现的 **上界**；② 兼顾 **数据子集选择** 与 **数据合成** 两种压缩方式。 | 在 Coreset 与 **condensation** 基准上显著超越已有方法，验证 **曲率匹配** 的有效性。 |
| **15** “Better Together: Using Multi‑task Learning to Improve Feature Selection within Structural Datasets” | 将 **Joint Feature Selection with LASSO**（一种 MTL）用于 **结构健康监测**（PBSHM），在 **区分机翼左右两侧** 的任务上实现 **可解释特征**（结构差异）而非实验噪声。 | ① 同时学习 **两架同型号飞机** 的分类任务；② MTL 自动产生 **稀疏、可解释的特征子集**。 | 与独立学习的 **完美 F1** 对比，MTL 牺牲少量指标但显著提升工程可解释性。 |
| **20** “Streaming Kernel PCA Algorithm With Small Space” | 基于 **Oja** 方法的 **流式 Kernel PCA**，在 **谱比** \(R = \lambda_1 / \lambda_2\) 足够大时，仅使用 **\(O(d)\) 空间** 完成核主成分分解。 | ① 结合 **核技巧** 捕获非线性结构；② 给出 **空间‑时间复杂度** 与 **谱比** 的理论依赖。 | 在合成与真实数据上验证 **低空间** 条件下仍保持 **高精度** PCA。 |

> **共性**：这些工作均围绕 **“在保证效率/可解释性的前提下提升多任务或多视图表示质量”**，通过 **理论上可证明的正则化（泛化界、曲率匹配）** 或 **可解释稀疏结构（LASSO、CORELS）** 来实现。

### 2. 联邦学习、隐私保护与个性化
| 编号 | 核心贡献 | 方法特点 | 实验/应用 |
|------|----------|----------|------------|
| **2** “Privacy‑preserving and Uncertainty‑aware Federated Trajectory Prediction for Connected Autonomous Vehicles” | 在 **自动驾驶轨迹预测** 中，引入 **联邦学习** 与 **不确定性感知全局目标**（NLL 与 aleatoric uncertainty）并进一步使用 **主动学习**（ALFLTP）挑选客户端。 | ① **FLTP**：全局模型在不共享原始数据的情况下训练；② **ALFLTP‑AU** 通过 **aleatoric uncertainty** 选择参与客户端，加速收敛。 | 在 **Argoverse** 数据集上超越本地模型，ALFLTP‑AU 在 NLL、minADE、MR 上表现更佳且收敛更快。 |
| **3** “Federated Learning via Variational Bayesian Inference: Personalization, Sparsity and Clustering” | 提出三套 **贝叶斯联邦学习**：pFedBayes（个性化）、sFedBayes（稀疏化）与 cFedBayes（聚类）并给出 **最小极大误差界**（minimax optimal up to log factor）。 | ① 将 **服务器全局后验** 作为 **每个客户端的先验**；② 通过 **KL 散度** 与 **重建误差** 共同优化；③ cFedBayes 为 **多先验聚类** 提供更紧的误差率。 | 在异构、有限数据环境下，多种基准实验显示三种方法均优于最新的个性化 FL 方法。 |
| **23** “Differential Privacy Meets Neural Network Pruning” | 探索 **网络剪枝** 与 **差分隐私（DP‑SGD）** 的协同效应，提出 **参数冻结** 与 **参数选择** 两种模式，使用 **公共数据** 决定冻结/选择的参数，从而不增加额外隐私开销。 | ① **冻结模式**：预剪枝后仅更新剩余参数；② **选择模式**：在每轮训练前挑选子集参数更新；③ 通过 **随机选择** 与 **基于幅值的选择** 比较。 | 在多种网络结构上实验，证明 **减小参数空间** 能显著提升 DP‑SGD 的实用性，且 **随机选择** 与 **幅值选择** 效果相近。 |
| **28** “Considerations on the Theory of Training Models with Differential Privacy” | 综述 **DP‑SGD** 与 **Gaussian DP / f‑DP**（假设基）理论，提供 **直观解释** 与 **元层次** 的隐私‑效能权衡分析。 | 主要为 **概念性综述**，无新算法，侧重 **理论框架的统一** 与 **实践指引**。 | 为后续实际 DP‑FL 工作提供理论依据。 |
| **44** “Memory‑adaptive Depth‑wise Heterogeneous Federated Learning” | 针对 **客户端内存异构**（宽度‑瘦身已不足），提出 **深度‑切分**（Depth‑wise）策略：依据每台设备的内存预算将模型切分成块，按块顺序训练，最终组合得到完整模型。 | ① **块级分配** 考虑 **记忆上限**；② **块‑wise 训练** 替代宽度‑瘦身；③ 在 **CIFAR‑10/100**、**ViT** 上验证。 | 在 CIFAR‑10/100 上分别提升 **5%‑10%** Top‑1 准确率；ViT 上也显著受益，说明 **深度适配** 对 FL 有重要价值。 |
| **45** “Model‑Agnostic Federated Learning” | 将 **AdaBoost.F**（模型不可知的 FL 算法）与 **Intel OpenFL** 框架结合，首次实现 **非 DNN**（如树模型、线性模型）在 FL 环境下的高效训练与扩展。 | ① 完全 **模型不可知**：可直接接入任何机器学习模型；② 在 **64 节点** 上展示 **5.5×** 加速；③ 支持 **x86‑64、ARM‑v8、Power、RISC‑V**。 | 与传统 DNN‑centered FL 框架对比，展示 **灵活性、兼容性、可扩展性** 的显著提升。 |

> **共性**：这些工作都在 **“减少隐私泄露、提升异构设备适配、实现个人化”** 三个维度寻求 **理论保证 + 实验验证**。尤其 **贝叶斯式个性化、主动学习的客户端挑选、深度切分** 成为本月亮点。

### 3. 强化学习（安全约束、探索）  
| 编号 | 核心贡献 | 方法特点 | 实验/应用 |
|------|----------|----------|------------|
| **4** “Soft Actor‑Critic Algorithm with Truly‑satisfied Inequality Constraint” | 在 **SAC** 中引入 **状态依赖 slack 变量** 与 **切换型 loss**，将 **Entropy 下界不等式约束** 正确转化为 **等式约束**，从而真正实现 **最大化策略熵**。 | ① **learnable slack** 处理不等式；② **dual目标**（满足等式 + 检查下界）通过切换 loss 实现；③ 在 **Mujoco / PyBullet** 与 **真实机器人变阻抗** 任务上验证。 | 在对抗攻击下表现更稳健，动作范数被正则化，真实机器人交互中无先验经验仍能保持自适应行为。 |
| **8** “Policy Mirror Descent Inherently Explores Action Space” | 证明 **无显式探索** 的 **Stochastic Policy Mirror Descent (SPMD)** 在 **\(\tilde{O}(1/\epsilon^2)\)** 采样复杂度内可收敛，且 **线性依赖** 于动作空间大小。 | ① 两种 **on‑policy 评估算子**：value‑based 与 **TOMC**（截断 Monte‑Carlo）；② 采用 **KL** 与 **Tsallis** 散度作为 Bregman 距离；③ **TOMC** 能在高概率下控制最优差距。 | 在有限状态‑动作 MDP 上理论分析完整，提供 **无需外部探索** 的策略梯度新范式。 |
| **42** “Convergence Rates for Localized Actor‑Critic in Networked Markov Potential Games” | 针对 **网络化 Markov 潜在博弈**，提出 **局部 Actor‑Critic**，仅利用 **邻域信息**，并给出 **\(\tilde{O}(\tilde\epsilon^{-4})\)** 的 **Nash regret** 样本复杂度，首次不随代理人数指数增长。 | ① **函数逼近**
