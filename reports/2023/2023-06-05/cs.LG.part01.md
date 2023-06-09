# 2023-06-05 · cs.LG · Part 1/1

> 论文数：88 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑06‑05 cs.LG 每日研究动态报告**  
（共 88 篇论文，全文基于摘要，未进行任何推断或杜撰）

---

## Ⅰ 热点主题概览

| 主题 | 论文数量（≈） | 代表性工作 | 研究动机 |
|------|----------------|------------|----------|
| **图结构机器学习** | 12 | Graph Fourier MMD、R‑Mixup、结构‑Free Graph Condensation、GNN 表达能力扩展等 | 随着生物网络、单细胞数据、交通网络等离散结构数据的激增，如何在图上度量分布、做数据压缩、提升算法可解释性成为关键。 |
| **联邦学习 & 隐私** | 11 | 数据市场的自适应采样、FedAvg Jammer 分类、FL Kernel （FLAKE）、深层模型的“分歧累积”、卫星上空的 Over‑the‑Air FL、压缩+重要抽样的加速 FL 等 | 传统中心化训练成本高、隐私受限。论文围绕 **预算/收入分配、通信压缩、模型收敛、深层网络稳定性** 三大难点展开。 |
| **优化理论 & 训练加速** | 10 | Clean‑Priority Learning、Aiming towards the minimizers、Diffusion‑Enhanced AT、Parallel Score Matching、Early‑Weight Averaging、Decentralized SGD ≈ SAM、MultiAdam (PINNs) 等 | 关注 **梯度动力学、收敛速率、噪声/正则化的作用**，并提出 **新型目标函数、分布式等价** 的理论解释。 |
| **鲁棒性、可解释性 & 可靠性** | 9 | Diffusion‑Enhanced AT、Neuron Activation Coverage (NAC)、SVM 鲁棒性验证、Similarity Flooding 视角、Permutation Decision Trees、Counterfactual Multiverse 等 | 为 **对抗攻击、分布外检测、模型透明度** 提供度量或方法，兼顾理论保证与实证验证。 |
| **强化学习新范式** | 7 | COREP （因果起源表示）、BEE （混合利用历史最佳动作）、Explore‑to‑Generalize、Survival Instinct Offline RL、Coin‑Flip Pseudocount、Non‑Stationarity Causal‑Origin、Meta‑SAGE（规模元学习） | 解决 **非平稳环境、样本稀缺、探索‑利用冲突** 的根本原因，提出 **因果图、历史经验融合、探索驱动** 的新思路。 |
| **生成模型 & 扩散** | 6 | Parallel Score Matching、AFFJORD、离散图扩散核、MRI 采样模式优化、Diffusion Probabilistic Models 训练加速、Reservoir Computing 油价预测 | 关注 **多时间点并行学习、离散扩散过程、生成质量提升**。 |
| **多任务 / 元学习 / 主动学习** | 6 | Active Multi‑Task Learning via Lasso、Meta‑SAGE、Structured Neural Depth Search、Non‑parametric Iterative Machine Teaching、Deep Active Learning with Structured Depth、Switching‑AR Low‑Rank Tensor (SALT) | 目标是 **在小样本、跨任务或少标注情境下提升学习效率**，提供 **理论样本复杂度** 与 **实证算法**。 |
| **公平性、偏差 & 领域适应** | 5 | Fair Patient Model、Domain Generalization via Model Zoo、结构重加权 GDA、相似性洪泛解释、信息流控制（IFC）Transformer | 侧重 **数据层面的公平/偏差校正** 与 **跨分布迁移**。 |
| **工具 / 库** | 3 | LibAUC、time_interpret、Large‑Scale Distributed Learning via Private On‑Device LSH | 为 **X‑risk 优化、时间序列解释、边缘设备 LSH** 提供开源实现。 |
| **其他** | 9 | 大模型综述、Neural‑ODE 流、核方法 FL、非参数时间序列、河流水位估计、航天 Jamming 分类、等 | 涉及 **理论新模型、跨学科应用** 等独立方向。 |

下面对每一主题进行 **细致拆解**，并逐篇列出核心贡献、方法要点、实验场景及非专业读者的通俗解释。

---

## Ⅱ 图结构机器学习（Graph ML）

| 序号 | 论文标题 | 关键贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|----------|-----------|
| **1** | **Graph Fourier MMD for Signals on Graphs** | 提出 **Graph Fourier MMD (GFMMD)**，在图上定义 **分布间距离**，并给出解析解与嵌入实现。 | 通过 **光滑 witness function** 最大化期望差；满足 **尺度不变性** 与 **对非连通图** 的适用性。 | 在 **图基准数据** 与 **单细胞 RNA‑seq** 上展示基因嵌入聚类；提出 **gene localization score** 用于基因筛选。 |
| **3** | **R‑Mixup: Riemannian Mixup for Biological Networks** | 为 **对称正定 (SPD) 邻接矩阵** 设计 **Riemannian Mixup**，解决普通 Mixup 的“膨胀”和标签错误问题。 | 采用 **对数‑欧几里得距离** 在 **Riemannian 流形** 上进行线性插值；推导 **SPD 必要条件** 并实验验证。 | 在 **5** 个真实生物网络（回归 & 分类）上显著提升性能。 |
| **6** | **Barriers for the performance of GNN in discrete random structures** (评论) | 从 **重叠间隙属性 (OGP) 相位转变** 的视角证明 **随机图上 GNN** 的根本性能上限。 | 证明 **OGP** 阻碍所有本地算法（包括 GNN），而 **已知贪心或消息传递** 在 OGP 前已是最佳。 | 解释近期 GNN 与组合优化对比实验中的差距，理论支撑 **GNN 不能突破 OGP**。 |
| **21** | **Structure‑free Graph Condensation** | 提出 **SFGC**，将大图压缩为 **仅节点特征** 的 “图‑free” 数据（结构全为单位矩阵）。 | 通过 **训练轨迹元匹配** 对齐大图与凝练数据的长期 GNN 行为；引入 **图神经特征得分** 评估凝练质量。 | 在不同 **压缩比** 下，在多种图学习任务（节点分类、图分类）实现 **显著加速** 与 **几乎无性能损失**。 |
| **51** | **Complex Preferences for Different Convergent Priors in Discrete Graph Diffusion** | 研究 **离散扩散核** 收敛到 **不同 Bernoulli 先验** 对 **图生成质量** 的影响。 | 构造 **可调离散扩散核族**，系统实验揭示 **先验分布** 对生成图的敏感性，且 **简单统计量** 不能解释最佳先验。 | 在合成与真实图生成任务上对比多种先验，提供 **先验选择新视角**。 |
| **69** | **Structural Re‑weighting Improves Graph Domain Adaptation** | 发现 **条件结构偏移 (CSS)** 是现有 GDA 方法的盲点，提出 **StruRW** 进行结构加权。 | 将 **节点特征偏移** 与 **结构偏移** 分离；利用 **动态权重** 强化对结构变化的鲁棒性。 | 在 **HEP**、四个基准图以及 **真实结构大幅变化** 的数据上提升 **10%‑30%** ROC‑AUC。 |
| **75** | **Explaining and Adapting Graph Conditional Shift** | 从 **条件移位** 角度解释 GNN 对分布偏移的脆弱性，提出 **估计并最小化条件移位** 的自监督域适配方案。 | 量化 **特征‑标签条件移位**，利用 **图神经特征得分** 进行无监督对齐。 | 在 **节点/图分类** 多个基准上提升 **10%** 以上 ROC‑AUC，尤其在 **结构强偏移** 场景。 |
| **77** | **Extending the Design Space of GNN by Rethinking Folklore Weisfeiler‑Lehman** | 将 **(k,t)‑FWL** 和 **k‑FWL⁺** 作为 **可调空间复杂度** 的新框架，提出 **N²‑GNN** 达到 **3‑WL** 以上表达能力且仅需 **O(n²)** 空间。 | 通过 **邻居集合抽象**、**t‑层次迭代** 扩展可表达性；实现 **N²‑FWL** 在 **ZINC‑Subset** 达到 **0.059** MAE，刷新记录。 | 在 **化学分子** 与 **BREC** 结构任务上均显著超越现有高表达 GNN。 |
| **9** | **Spatial Implicit Neural Representations for Global‑Scale Species Mapping** | 将 **隐式神经表示 (SINR)** 用于 **同时学习 47k 种生物的分布**，实现 **大规模稀疏观测** 的空间预测。 | 通过 **连续坐标编码 + MLP** 共享所有物种的隐式函数；提供四套新基准评估 **空间表征学习**。 | 在 **众包观测** 带噪声的情况下，预测结果接近 **专家绘制的分布图**。 |
| **12** | **Jammer classification with Federated Learning** | 将 **FedAvg** 应用于 **GNSS 干扰信号** 的分类，实现 **隐私‑安全** 的联合训练。 | 使用 **频谱图像** 作为输入；在 **六种干扰类型** 上与中心化训练的精度相匹配。 | 证明 **联邦式** 能在 **数据不出站** 的前提下保持 **高分类性能**。 |
| **71** | **Information Flow Control in Machine Learning through Modular Model Architecture** | 设计 **IFC‑Transformer**，在 **模块化专家
