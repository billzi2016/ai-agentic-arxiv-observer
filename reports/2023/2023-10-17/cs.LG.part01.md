# 2023-10-17 · cs.LG · Part 1/1

> 论文数：69 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑10‑17 cs.LG 研究动态报告  
（共 69 篇论文，约 13 KB 内容）  

---

## Ⅰ. 报告概览  

本报告基于 2023‑10‑17 当天 cs.LG（机器学习）全部 69 篇预印本的标题与摘要，梳理出 **七大热点方向**，分别呈现 **核心共性**、**代表性工作** 与 **每篇论文的关键贡献、方法特征、任务场景及实验对象**。报告面向非专业读者，力求在保持学术严谨性的前提下，用通俗语言解释每项技术的意义。  

> **注**：所有模型、数据集、算法名称均保持原英文（不翻译），以便检索与复现。  

---

## Ⅱ. 热点方向一：**归纳偏置、可解释性与训练效率**  

| # | 关键技术/概念 | 主要贡献 | 任务/实验 |
|---|--------------|----------|-----------|
| 1 | **Subtask Induction**（通过功能子网注入子任务） | 在已训练网络中自动发现实现特定子任务的子网络，并将其作为“诱导器”，显著降低了模块化算术任务与图像分类任务的训练样本需求，且在卷积和 transformer 中可诱发 **human‑like shape bias**。 | 模块化算术、CIFAR‑100 图像分类 |
| 8 | **Parameter Linear Prediction (PLP)** | 观察到深层网络参数在训练过程中的“线性”演化规律，提出基于线性预测的参数预估，使 VGG16、ResNet18、GoogLeNet 在相同训练轮数下提升约 1% 的分类精度。 | CIFAR‑100 上的视觉分类 |
| 31 | **Topological Expressivity of ReLU Networks** | 用 Betti 数量度网络对数据拓扑的简化能力，证明深层 ReLU 网络在拓扑简化上指数强于浅层网络，为“深度为何好”提供几何解释。 | 二分类拓扑实验 |
| 44 | **RDBD（Regrettable Delta‑Bar‑Delta）** | 在 mini‑batch 环境下改进 delta‑bar‑delta 学习率调度，使其对噪声更鲁棒，可与任意优化器无缝结合，显著提升收敛速度。 | 多种网络的训练实验 |
| 66 | **随机参数共享（RPS）与 STABLE‑RPS** | 系统比较 RPS、剪枝、瘦模型的压缩‑精度权衡，证明在高压缩率下 RPS（尤其改进的 STABLE‑RPS）优于剪枝，且理论上对线性模型的记忆容量更佳。 | ImageNet‑16‑120、ImageNet‑1K、CIFAR 系列 |
| 19 | **随机低秩 + 低精度矩阵分解** | 先随机 sketch 再量化，实现“一比特”压缩率，成功压缩 LLaMa‑7B 等大模型层权重，同时在图像压缩、最近邻检索等任务上保持或提升性能。 | 图像压缩、文本/图像 embedding 检索、LLM 权重压缩 |

**共性洞察**  
- **归纳偏置** 通过结构化子网或显式的数学约束（拓扑、低秩）实现；  
- **训练效率** 多借助 **参数预测**、**学习率自适应** 或 **压缩技术**，在不增加计算的情况下提升精度或降低资源消耗。  

---

## Ⅲ. 热点方向二：**显式/隐式模块化与专家网络**  

| # | 方法 | 亮点 |
|---|------|------|
| 2 | **EMoE (Emergent Mixture‑of‑Experts)** | 直接从预训练 Transformer 中挖掘 **Emergent Modularity**，在不增加参数的情况下将大型语言模型（Llama‑2‑7B/30B）转化为 MoE，显著提升内外域 Fine‑tuning 泛化。 |
| 14 | **LPFormer** | 使用注意力模块自适应学习每条边的 **pairwise encoding**，克服传统图链接预测中“一刀切”的归纳偏置，实现 SOTA 表现。 |
| 18 | **SignGT**（Signed Attention‑based Graph Transformer） | 将自注意力视作两步聚合，引入 **Signed Self‑Attention (SignSA)** 产生正负注意力，兼顾低频（平滑）与高频（异质）信息，提升图层次任务（节点/图分类）性能。 |
| 25 | **CSG (Curriculum for Signed Graphs)** | 为 **Signed Graph Neural Networks** 设计难度递增的学习计划，根据 **不平衡环** 结构度量边难度，显著提升 SGNN 在 6 个真实数据集上的准确率（最高 +23.7%）。 |
| 21 | **ADNCE (Adjusted InfoNCE)** | 从 **DRO** 视角解释对比学习对负样本偏差的鲁棒性，提出 **Adjusted InfoNCE** 缓解过度保守与对异常样本的敏感，实验覆盖图像、句子、图结构。 |
| 10 | **Context‑Aware Meta‑Learning (CAML)** | 将视觉元学习转化为 **in‑context** 序列建模（类似 LLM），使用冻结的特征提取器，无需元训练或微调，在 8/11 任务上匹配 **P>M>F** 状态‑最‑佳方法。 |

**共性洞察**  
- **显式模块化**（MoE、LPFormer）通过 **专家路由** 或 **可学习的 pairwise 编码** 实现任务专化；  
- **隐式模块化**（EMoE）通过 **内部 emergent structures** 直接利用已有模型的潜在专家划分；  
- **Signed/Curated Attention** 让模型同时捕获 **低/高频** 信息，提升在 **异质图**、**正负关系** 中的表达能力。  

---

## Ⅳ. 热点方向三：**大规模图学习（采样、压缩、记忆增强）**  

| # | 方法/框架 | 关键创新 | 实验/数据 |
|---|-----------|----------|-----------|
| 3 | **Heterogeneous Memory Augmented Neural Networks (HMA)** | 引入 **learnable memory token** 与注意力，兼容 MLP、CNN、GNN、Transformer，显著提升 ID 与 OOD 图像/图任务的表现，计算开销低。 | 多种图像与图结构基准 |
| 7 | **Local Graph Limits for Sampling‑Based GNNs** | 用 **局部极限理论** 证明在小子图上训练的参数与全图训练的误差 ≤ ε，并给出样本量、图规模的理论上界。 | 大型引用网络的节点分类（12× 缩小样本） |
| 12 | **Node‑Adaptive Propagation** | 在线推理框架，根据每个节点的拓扑信息自适应传播深度，配合 **Inception Distillation** 抑制精度损失；在 Ogbn‑products 上实现 **75×** 推理加速。 | Ogbn‑products、其他公开图数据 |
| 20 | **GC‑SNTK (Graph Condensation via Structure‑based Neural Tangent Kernel)** | 将图数据浓缩问题转化为 **Kernel Ridge Regression**，构造 **Structure‑based NTK** 捕捉拓扑特征，显著降低图凝聚的计算成本。 | 多图任务的实验验证 |
| 24 | **MSGT‑SL (Multi‑omics Sampling‑based Graph Transformer for Synthetic Lethality)** | 用 **浅层多视图 GNN** 捕获局部结构，再通过自注意力融合跨组学信息；并行 **随机游走采样** 保证结构感知，提升基因合成致死预测。 | 实际 SL 数据集 |
| 33 | **Non‑parametric Conditional Independence Test for Mixed Variables** | 对 **k‑NN** 条件互信息估计器在混合连续‑离散情形下的距离度量进行改进，提升 CIT 的鲁棒性。 | 合成与真实混合数据 |
| 36 | **t‑SGNE**（t‑Distributed Stochastic Graph Neighbor Embedding） | 将 **t‑SNE** 的相似度计算换成 **邻居结构**，时间复杂度从 O(N²) 降至 O(N)，支持 **300K** 节点、**1M** 边的可视化，质量提升约 10%。 | 大规模图可视化基准 |
| 37 | **MUD‑EXP3 / AMUD‑EXP3**（Adversarial Bandits with Multi‑User Delayed Feedback） | 处理 **多用户、未知延迟** 的对手式 Bandit，给出基于重要性加权的 EXP3 变体，提供 **O(√{TM²logN})** 的上界。 | 合成与真实延迟反馈任务 |
| 38 | **Federated Learning with Nonvacuous Generalisation Bounds** | 通过 **PAC‑Bayesian** 框架构造全局随机预测器，保持隐私且提供 **非空的泛化界**，在同质/异质节点上实现与集中式相当的精度。 | 多节点实验 |
| 42 | **KGNN + Latent Graph Augmentation (LGA)** | 将 **图核** 与自监督结合，提供更平滑的图相似度定义并通过 **LGA** 进行结构保持的数据增强，性能可媲美或超越 SOTA 图表示学习。 | 图分类基准 |
| 46 | **Robust RL via Ergodicity Transformations** | 对 **非遍历奖励增量**（heavy‑tail）进行学习的 **转变函数**，使单轨迹收益的期望与整体期望一致，从而得到更稳健的策略。 | 重尾回报示例、标准 RL 基准 |
| 50 | **Group‑blind Optimal Transport for Group Parity** | 通过 **无监督的 OT 投影** 将特征分布对齐，实现 **group‑blind** 的公平性校正，无需单样本的受保护属性。 | 合成与真实公平数据 |
| 55 | **ASP (Automatic Selection of Proxy dataset)** | 在 AutoML 训练中 **动态抽取信息丰富的子数据集**，在 CIFAR‑10/100、ImageNet‑16‑120、ImageNet‑1K 上实现 **2‑20×** 的加速且不损失模型质量。 | 多模型/超参数搜索实验 |
| 57 | **VBMLE (Value‑Biased Maximum Likelihood Estimation) for Linear MDPs** | 将 **VBMLE** 与线性 MDP 结合，提供 **\~O(d√T)** regret 并只需一次优化，显著降低计算成本。 | 线性 MDP 模拟实验 |
| 58 | **Group Preference Optimization (GPO)** | 用 **Few‑shot meta‑learned transformer 模块** 学习不同群体的偏好，显著降低对每个群体的标注需求，提升 LLM 对美国、全球及个人偏好适配。 | 三个真实偏好适配实验 |
| 60 | **Optimal Regret in Adversarial Linear MDPs (Bandit Feedback)** | 两种算法分别实现 **\~O(√K)**（信息论最优）和 **\~O(K^{3/4})**（计算高效） regret，突破先前的 **K⁽⁴/⁵⁾**、**K⁽⁶/⁷⁾** 结果。 | 对手式线性 MDP 基准 |

**共性洞察**  
- **采样‑压缩** 通过 **子图采样、记忆 token、图核/NTK** 的结构感知实现大图的 **训练/推理加速**；  
- **异构记忆、节点自适应传播** 让模型在 **ID 与 OOD** 场景下保持鲁棒；  
- **强化学习与多智能体** 趋向 **真实系统协作**（如交通、包装）与 **对手式/延迟反馈** 的理论拓展。

---

## Ⅵ. 热点方向四：**强化学习与协同多智能体系统**  

| # | 研究 | 任务与实验 |
|---|------|------------|
| 6 | **Heterogeneous GNN‑based MARL for Coordinated Platooning & Traffic Signal Control** | 将 **车辆编队** 与 **信号灯** 视为不同的 RL 代理，使用图神经网络进行信息交互，交替优化策略，在 SUMO 仿真中显著降低行程时间与燃料消耗。 |
| 34 | **TEEN (Trajectories‑aware Ensemble Exploration)** | 在 **连续控制** 中通过鼓励 **多样化轨迹** 的子策略集合提升样本效率，整体性能比基线提升 41%。 |
| 46 | **Robust RL via Ergodicity Transformations** | 通过学习 **时间序列转化函数** 使单轨迹期望等价于全体期望，针对重尾回报实现更稳健的策略。 |
| 57 | **VBMLE for Discounted Linear MDPs** | 价值偏置的最大似然估计提供 **\~O(d√T)** regret 与单次优化成本，适用于大规模状态‑动作空间。 |
| 59 | **Informed PSRL (iPSRL) & Informed RLSVI** | 结合 **离线专家数据** 与 **行为策略 competence 参数**，在无限时域 MDP 中实现 **\~O(√T)** regret。 |
| 60 | **Adversarial Linear MDPs** | 提供最优 **√K** regret（信息论极限）与 **K^{3/4}**（计算友好）两种算法，突破前沿。 |
| 51 | **Butterfly Effects of SGD Noise in Behavior Cloning** | 揭示 SGD 噪声在 **长时奖励** 中的放大效应（GVA），通过 **EMA** 消除该效应，提升行为克隆与自回归语言生成的稳定性。 |

**共性洞察**  
- 多智能体系统 **异构**（交通信号 vs 车辆）+ **图结构** 成为提升协同效率的关键；  
- **样本多样性**（TEEN）与 **噪声抑制**
