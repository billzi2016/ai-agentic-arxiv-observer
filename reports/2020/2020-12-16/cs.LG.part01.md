# 2020-12-16 · cs.LG · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑12‑16 cs.LG 研究动态报告  

**总览**  
12 月 16 日共收录 43 篇 cs.LG（机器学习）论文，涉及 **联邦/边缘学习、图神经网络（GNN）架构、时间序列与张量分解、可解释性与公平性、大模型训练与压缩、强化学习与模型预测、多模态跨领域应用** 等多个热点方向。以下按主题对核心贡献进行系统梳理，兼顾 non‑expert（非专业）读者的理解需求。

---

## 1️⃣ 边缘与联邦学习的高效优化  

| 论文 | 关键问题 | 主要贡献 | 实验亮点 |
|------|----------|----------|----------|
| **[1] Inexact‑ADMM Based Federated Meta‑Learning for Fast and Continual Edge Learning** | 边缘设备算力、数据稀缺、需要在新任务上快速适应且保持已有知识 | ① 将边缘学习表述为带正则项的非凸优化，正则项捕获“旧任务知识”。<br>② 提出 **ADMM‑FedMeta**：利用 ADMM 将全局问题分解到各边缘节点并行求解；采用 **inexact‑ADMM** 通过线性近似 + Hessian 估计，使每轮计算成本降为 **O(n)**。<br>③ 详细收敛、快速适应、遗忘效应理论分析。 | 在多任务连续学习基准上，ADMM‑FedMeta 在收敛速度和最终精度上显著超越现有联邦元学习方法。 |
| **[12] More Industry‑friendly: Federated Learning with High Efficient Design** | 真实工业场景中 **Non‑IID** 数据导致个性化差距大、通信开销高 | ① **双头（double‑head）** 结构：一个共享全局头用于通用特征，一个本地头专注个性化；<br>② **渐进模型共享**：仅在必要时同步模型参数，显著节约通信。 | 在多种数据分布（IID、Non‑IID）下，精度更稳定且通信次数下降，实验证明对工业部署更友好。 |
| **[27] FedADC: Accelerated Federated Learning with Drift Control** | FL 中 **加速**（如动量、Nesterov）难以直接移植；**数据漂移**（各节点分布差异）导致收敛偏差 | 提出 **FedADC**：在不增加计算/通信负担的前提下，将 **加速技巧** 与 **漂移控制** 融合进标准 FedAvg 框架，实现统一优化。 | 在图像分类和语言模型任务上，收敛轮数缩减 30% 且对非同构数据分布的鲁棒性提升。 |
| **[31] Data optimization for large batch distributed training of deep neural networks** | 大批量训练常出现 **generalization gap**，且梯度噪声导致局部最小 | 从 **几何视角** 出发：通过机器学习模型筛选 “不重要” 样本，平滑损失景观，减少局部最小数量；提出 **数据优化 pipeline**。 | 在 ResNet‑50 / BERT 大批量实验中，使用优化后数据可把 Top‑1 错误率提升约 0.5% 并保持 2× 以上的训练吞吐。 |

**共性与趋势**  
- **资源受限**（算力、带宽）仍是推动算法创新的核心动力。  
- **正则化/知识蒸馏**（如元学习正则项、双头结构）被频繁用于缓解 **Non‑IID** 带来的个性化不足。  
- **算法层面的加速**（ADMM 分解、加速 + 漂移控制）正向 **通信‑计算复合优化** 方向收敛。  
- **数据层面的改造**（筛选低价值样本）为大批量训练提供新思路，表明 **“数据即算法”** 的理念在实践中愈发重要。

---

## 2️⃣ 图神经网络（GNN）架构创新与可解释性  

| 论文 | 研究焦点 | 创新点 | 评价 |
|------|----------|--------|------|
| **[2] Edge Entropy as an Indicator of the Effectiveness of GNNs over CNNs for Node Classification** | 何时 **GNN** 相比 **CNN** 能显著提升节点分类 | 定义 **edge entropy**（基于边权分布的熵），实验验证 **低 entropy → 更大 GNN 增益**，提供任务层面的预估指标。 | 为模型选型提供可量化指南，降低盲目使用 GNN 的风险。 |
| **[4] A Deep Graph Neural Networks Architecture Design: From Global Pyramid‑like Shrinkage Skeleton to Local Topology Link Rewiring** | GNN **表达能力** 与 **拓扑鲁棒性** | 三管线训练框架：① **全局收缩骨架**（pyramid‑like）帮助跨层信息流；② **权重演化**；③ **链接重连**（针对错误加权边）。实验显示 **收敛更快、对错误链接更稳健**。 | 将 **网络拓扑优化** 融入训练流程，是对 GNN 可解释性与鲁棒性的系统性探索。 |
| **[6] Hierarchical Graph Capsule Network** | 捕捉 **层次结构**（graph hierarchy）以提升图分类 | 引入 **graph capsule** 概念：从 **节点特征** 中 disentangle 多因素；通过 **part‑whole** 关系建模低层‑高层胶囊，显式学习层次表示。 | 在多种图分类基准上取得显著提升，首次将 **capsule** 思路推广至非欧氏图结构。 |
| **[7] Interpretable Clustering on Dynamic Graphs with Recurrent Graph Neural Networks** | 动态网络中的 **社区演化** 与 **可解释聚类** | ① 设计 **动态 stochastic block model** + **衰减式聚类**（时间权重衰减），理论上给出最优衰减率推导。② 基于此提出 **RNN‑GCN** 两种新架构，用于 **半监督图聚类**。 | 在合成动态图和真实社交网络上实现几乎完美的社区恢复，兼具 **解释性**（衰减率可解释历史信息权重）。 |
| **[9] Graph Neural Networks: Taxonomy, Advances and Trends** | 综述 | 提出 **全新 taxonomy**，覆盖约 400 篇文献，归类为 **卷积、注意力、谱、生成、混合** 等主流分支，并给出 **四大未来研究方向**（可解释性、可扩展性、跨模态、理论解释）。 | 为后续研究提供 **全景图**，尤其是对新手入门与选题定位极具价值。 |
| **[30] Relational Boosted Bandits** | 将 **强化学习中的 contextual bandits** 扩展到 **关系数据**（如社交网络） | 基于 **relational boosted trees** 的 **RB2**，在 **关系特征** 空间中学习可解释的决策模型。 | 在 **链路预测、关系分类、推荐** 三类任务上均实现 **可解释性** 与 **竞争性性能**，展示 GNN 思路在强化学习之外的迁移潜力。 |

**共性与趋势**  
- **可解释性**（edge entropy、衰减率、拓扑重连、capsule）逐渐成为 GNN 研究的核心评估维度。  
- **层次、全局‑局部协同**（pyramid、capsule、动态模型）正被用于突破传统 **“浅层邻接聚合”** 的表达瓶颈。  
- **跨任务迁移**（从图聚类到 bandits）显示 GNN 思想的 **通用图结构建模能力** 正向更广任务空间渗透。  

---

## 3️⃣ 时间序列与张量分解：高速、时序感知与稀疏性处理  

| 论文 | 目标 | 创新点 | 实验 |
|------|------|--------|------|
| **[10] MINIROCKET** | 将 **ROCKET** 进一步加速、确定性化 | 将随机卷积核改写为 **固定‑结构**，实现 **75×** 加速（大数据集上），并通过 **高斯核平滑** 达到 “几乎确定” 的特征映射。 | 在 UCR 109 数据集上，10 分钟内完成 **state‑of‑the‑art** 精度的全流程训练/测试。 |
| **[16] Time‑Aware Tensor Decomposition for Missing Entry Prediction (TATD)** | 对 **随时间演变、缺失数据** 的高阶张量进行高精度补全 | 引入 **高斯平滑正则** 捕捉时间依赖；对 **时间切片稀疏度** 做自适应加权；采用 **交替优化** 方案。 | 在交通、气象等真实时序张量上，误差降低 10%‑15% 并优于传统 CP/Tucker 分解。 |
| **[36] Series Saliency: Temporal Interpretation for Multivariate Time Series Forecasting** | 为 **多变量时间序列预测** 提供 **时序层面的解释** | 将滑动窗口转为 “**series images**”，并基于 **最小破坏区（smallest destroying region）** 原则生成 **时序 saliency map**；可直接用于 **数据增强**。 | 在电力、金融等数据集上，预测 MAE/SMAPE 与基线相当甚至更好，同时输出直观的时间段重要性图。 |

**趋势**  
- **极致速度**（MINIROCKET）与 **可解释**（Series Saliency）同等受到关注，说明工业部署与模型可靠性并重。  
- **时间依赖的正则化**（TATD）成为处理 **稀疏时序张量** 的新标准手段。  

---

## 4️⃣ 可解释性、公平性与安全：机器学习的责任化发展  

| 论文 | 主题 | 关键贡献 |
|------|------|----------|
| **[3] AIST: An Interpretable Attention‑based Deep Learning Model for Crime Prediction** | **犯罪预测** 的 **准确 + 解释** 双需求 | 采用 **注意力机制** 捕获空间‑时间关联；引入外部特征（交通、POI）；提供 **注意力热图** 解释热点区域。 |
| **[5] Exacerbating Algorithmic Bias through Fairness Attacks** | **公平性攻击**（fairness poisoning） | 两类 **数据投毒**：① **anchoring attack**（在目标点附近放置毒点）② **influence attack**（最大化敏感属性‑决策协方差）。实验显示可显著恶化公平指标（如 Demographic Parity）。 |
| **[15] Using noise resilience for ranking generalization of deep neural networks** | **噪声鲁棒性** 与 **模型泛化预测** | 提出基于 **噪声恢复能力** 的泛化度量，在 PGDL 竞赛获第 5 名，证明该度量与实际测试误差高度相关。 |
| **[25] Investigating ADR mechanisms with knowledge graph mining and explainable AI** | **不良药物反应（ADR）** 机制解释 | 从公开 **知识图谱** 中抽取 **基因、通路、靶标** 等特征，使用 **决策树 / 规则** 生成可读解释；专家验证解释率 73%（DILI）/38%（SCAR）。 |
| **[33] Latent‑CF: A Simple Baseline for Reverse Counterfactual Explanations** | **反向反事实解释**（逆向生成可行解释） | 在 **自编码器 latent 空间** 中进行梯度搜索，兼顾 **速度** 与 **稀疏性**，并提供 **评价指标**（距离、可实现性）。 |
| **[34] TrojanZoo** | **后门攻击/防御** 的统一评测平台 | 集成 8 类攻击、14 类防御，提供 **攻击/防御效能、可躲避性、可转移性** 多维度指标；发现 **单像素触发**、**端到端联合优化** 等关键提升路径。 |
| **[35] Generate and Verify** | **感知系统的全局形式化验证**（针对回归） | 对 **生成模型** 出来的无限图像进行 **全局错误界** 验证；若不满足，则返回 **语义化反例**（可直接用于系统调试）。 |
| **[18] On The Verification of Neural ODEs with Stochastic Guarantees** | **Neural ODE** 的可验证性 | 引入 **Stochastic Lagrangian Reachability (SLR)**，利用局
