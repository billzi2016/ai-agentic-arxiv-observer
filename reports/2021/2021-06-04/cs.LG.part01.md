# 2021-06-04 · cs.LG · Part 1/1

> 论文数：78 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑06‑04 cs.LG（第 1/1 部分，共 78 篇）研究动态报告**  
（全文中文撰写，所有专有名词、模型/数据集名称均保留原英文）

---

## 一、总体概览  

本日 78 篇论文覆盖了 **强化学习、图神经网络、联邦学习、模型压缩与高效训练、公平与可解释 AI、神经结构搜索、因果发现、时序预测** 等多个前沿子方向。  
可以从以下四个层面概括当日的研究热点：

| 方向 | 代表性子主题 | 关键趋势 |
|------|------------|----------|
| **强化学习 (RL)** | 多任务/零样本泛化、探索‑稳健性、基于图的资源分配、RL 与控制理论的融合 | **1）用自监督或信息论手段提升跨任务/零样本泛化（CTRL、DARTS‑RL、$\mathcal{L}_1$‑自适应控制）**；<br>**2）将 RL 与图神经网络、随机网络蒸馏等新颖策略结合，直接解决工业调度/药物设计等高维实际问题**。 |
| **图神经网络 & 图匹配** | 注意力几何、图自监督、图匹配的随机迭代、跨模态 CAD 生成 | **1）从 **自注意力** → **几何注意力** → **跨图自监督** 逐层提升对非欧几里得结构的建模能力（sGAT、Geometric Attention、Graph Barlow Twins）**；<br>**2）提出 **随机迭代匹配**（SIGMA）与 **图结构生成**（SketchGen）等，使图匹配与 CAD 设计可直接端到端学习**。 |
| **公平、可解释与因果** | 无监督特征选择的公平性、分布式对抗性、逆向解释、因果结构学习 | **1）在 **特征选择** 与 **多任务学习** 中加入公平正则（Fairness‑Aware FS、MTA‑F）**；<br>**2）强调 **逆向解释与对抗鲁棒性的相互作用**（Counterfactual Manipulation、HSIC‑Bottleneck）**；<br>**3）针对 **未观测变量** 的因果发现提出理论上可辨识的框架（Causal Additive Models、Causal Graph Discovery）**。 |
| **高效训练、压缩与分布式** | 矩阵乘积算子压缩、可微分量化、梯度累加、分层优化、服务器‑无联邦学习 | **1）用 **量子/物理启发的矩阵分解**（MPO）或 **低位量化**（DDQ）实现 **参数大幅削减**（>90%）**；<br>**2）提出 **层级梯度累加 + 模块化流水线并行**，把 **千卡级模型训练时间缩短 50%**（Layered Gradient Accumulation & Modular Pipeline Parallelism）**；<br>**3）在 **联邦学习** 中引入 **本地自适应、贡献度评估、去中心化多任务**（FedCCEA、Local Adaptivity、SpreadGNN）**。 |

下面按主题详细梳理每篇论文的核心贡献、方法特点、实验对象及潜在应用。

---

## 二、强化学习（RL）与决策优化

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **[1] Spatial Graph Attention and Curiosity‑driven Policy for Antiviral Drug Discovery** | 首创 **Distilled Graph Attention Policy Network (DGAPN)**，在化学图空间中通过 **空间 Graph Attention (sGAT)** 与 **好奇心奖励** 生成可与 SARS‑CoV‑2 蛋白结合的分子。 | ① 同时对 **节点、边属性** 与 **三维空间结构** 进行自注意力。② 用 **随机网络蒸馏** 产生创新奖励，实现高效探索。③ 稳定的 **policy‑gradient** 训练。 | 与多种 SOTA 生成模型比较，显著提升分子合成路径简化度与结合亲和力。 |
| **[2] Cross‑Trajectory Representation Learning for Zero‑Shot Generalization in RL** | 提出 **CTRL**，在 RL 训练期间对两条轨迹施加自监督相似度约束，使编码器学习 **行为相似性**，避免奖励导致的过拟合。 | 仅用 **SSL 目标**（无奖励）实现“伪‑双模拟”效应；与 **PPO** 结合后在 **Procgen** 基准上显著提升零样本泛化。 | 通过消融实验证实每个组件的贡献。 |
| **[12] Differentiable Architecture Search for Reinforcement Learning** | 首次系统性评估 **DARTS** 在 RL 中的可行性，发现通过梯度搜索得到的离散结构在 **离线、连续动作空间** 上可提升 250% 以上性能，仅需 3 倍计算。 | 通过 **超网络阶段** 对算子加权、随后离散化；大量消融证实 **超网络权重上升** 与 **离散单元效率提升** 的因果关系。 | 在 **PPO、SAC** 等多种 RL 算法和 Atari、MuJoCo 环境上验证。 |
| **[15] Robustifying Reinforcement Learning Policies with $\mathcal{L}_1$ Adaptive Control** | 将 **$\mathcal{L}_1$ 自适应控制** 与已训练的非鲁棒策略叠加，实现 **快速估计并补偿** 环境动态变化，显著提升在扰动环境中的成功率。 | 只在执行阶段增加 **低维控制律**，不改动原有 RL 训练流程；理论上保证 **快速收敛** 与 **稳健性**。 | 在仿真与真实机器人任务中验证。 |
| **[29] Resource Allocation in Disaggregated Data Centre Systems with Reinforcement Learning** | 首次把 **图神经网络驱动的 RL** 用于 **资源‑分解数据中心** 的网络‑CPU‑内存联合调度，提升 **接受率、CPU、内存利用率** 分别最高 22%~43%。 | 端到端学习 **图结构**（拓扑）与 **任务特征**；实验显示 **规模扩展**（100× 节点）仍保持性能。 | 对比手工启发式与现有 RL 基线，展示显著网络资源节约（5.3×）。 |
| **[37] Transferable and Distributed User Association Policies for 5G and Beyond Networks** | 将 **多智能体 RL** 与 **神经注意力** 结合，提出 **零样本可迁移** 的用户‑基站关联策略，能够在 **用户规模翻倍** 时仍优于中心化基准。 | 通过 **注意力‑聚合** 生成 **分布式策略网络**，实现 **零训练** 跨场景迁移。 | 在 5G 场景仿真中验证吞吐率提升。 |
| **[58] Learning Policies with Zero or Bounded Constraint Violation for Constrained MDPs** | 在 **约束 MDP** 框架下，若已知严格安全策略则可实现 **零约束违背**；若只知道存在安全策略，则通过 **乐观‑悲观** 原则实现 **有界违背**。 | 采用 **乐观悲观双层优化**（primal‑dual）并结合 **乐观估计** 与 **悲观更新**。 | 理论 $\tilde O(\sqrt K)$ 奖励 regret 与约束违背解析。 |
| **[26] Online reinforcement learning with sparse rewards through an active inference capsule** | 引入 **主动推理 (Active Inference)** 框架，最小化 **未来自由能**，在 **稀疏奖励** 环境（如 MountainCar）中实现 **样本效率 10‑100×** 的提升。 | 通过 **自由能目标** 驱动不确定状态探索；提供 **从奖励函数到先验模型的自动映射** 方法。 | 与主流离线 RL 对比，证明更强的噪声鲁棒性。 |
| **[57] Layered gradient accumulation and modular pipeline parallelism: fast and efficient training of large language models** | 虽主关注 LLM 训练，但提出的 **层级梯度累加** 与 **模块化流水线并行** 对 **RL 大模型**（如 Transformer‑based policy）同样适用，显著减少训练时长。 | 将 **梯度分层累加** 与 **模块化流水线** 组合，实现 **训练时间减半**，并降低网络带宽需求。 | 在 GPT‑style 大模型实验中展示效果。 |

**趋势解读**  
- **自监督+信息论**：CTRL 与信息‑理论正则化在提升跨任务泛化方面表现突出，说明 RL 正在借鉴 **表征学习** 的成熟技术。  
- **安全/稳健控制**：$\mathcal{L}_1$ 自适应控制与约束 MDP 方法提出了 **“先学后调”** 的两阶段思路，兼顾 **样本效率** 与 **可验证安全性**。  
- **图结构 + RL**：在资源分配、5G 用户关联等实际系统中，**图神经网络** 成为嵌入环境拓扑的首选方式。  

---

## 三、图神经网络（GNN）与图匹配

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **[1] Spatial Graph Attention (sGAT)** | 在 **药物分子** 生成中引入 **空间自注意力**，统一节点/边属性与三维坐标。 | 把 **几何信息** 直接并入图注意力；配合 **fragment‑based** 动作空间。 | 生成 SARS‑CoV‑2 结合分子，超越现有生成模型。 |
| **[6] Stochastic Iterative Graph Matching (SIGMA)** | 为 **图匹配** 设计 **分布式匹配** 与 **迭代细化** 机制，加入 **虚节点** 处理不匹配情况。 | 通过 **随机梯度** 学习匹配分布，持续 **多步迭代** 提升匹配质量。 | 在合成图、化学分子、计算机视觉数据上均显著优于 SOTA。 |
| **[32] Graph Barlow Twins** | 将 **Barlow Twins**（无负样本的自监督）推广到 **图结构**，使用 **交叉相关损失** 替代对比学习。 | 只需 **正向对齐**，训练约 **30×** 更快；表现媲美最强监督基线。 | 多种图分类/回归基准上验证。 |
| **[40] Detect the Interactions that Matter in Matter: Geometric Attention for Many‑Body Systems** | 为 **原子/分子力场** 提出 **几何注意力**，在欧氏空间直接捕获 **全局相互作用**，保持 旋转、平移、置换不变性。 | 设计 **几何关系编码** 与 **多头注意力**，实现 **原子贡献即时预测**。 | 在分子势能预测任务上取得 SOTA。 |
| **[62] SketchGen: Generating Constrained CAD Sketches** | 使用 **Transformer** 生成 **异构 CAD 草图**（点、线、圆弧 + 约束），创新 **序列语言** 编码不同原语与参数。 | 通过 **约束预测** 与 **约束求解** 确保生成草图可直接进入 CAD 系统。 | 在公开 CAD 数据集上显著超越此前方法。 |
| **[70] SpreadGNN: Serverless Multi‑task Federated Learning for Graph Neural Networks** | 首次在 **无中心服务器** 环境下实现 **多任务 GNN** 联邦学习，采用 **去中心化周期平均 SGD (DPA‑SGD)**。 | 支持 **部分标签、非 IID** 与 **多任务** 场景；提供收敛理论。 | 在分子属性预测（多任务）上优于传统中心化联邦方案。 |
| **[78] Mesh‑based graph convolutional neural networks for modeling materials with microstructure** | 将 **网格‑级 GCN** 直接作用于 **微结构离散网格**，保留 **旋转不变性**，不需要额外特征化。 | 同时支持 **结构化** 与 **非结构化** 网格；实现 **深层卷积** 而无需插值。 | 与像素‑CNN、特征‑GCN 比较，显著提升材料微结构预测准确度。 |

**趋势解读**  
- **几何/空间注意力**：sGAT、Geometric Attention、Graph Barlow Twins 等工作表明 **几何信息** 已成为 GNN 向 **结构化物理系统**（化学、材料、物理）迁移的关键。  
- **自监督图表征**：Barring‑Twins 与 **SIGMA** 中的 **分布式匹配** 体现了 **无负样本、跨图自监督** 正在成为提升大规模图学习的主流路线。  
- **联邦图学习**：SpreadGNN 与无中心服务器的设计满足了 **隐私合规** 与 **边缘计算** 的现实需求。  

---

## 四、模型压缩、量化与高效训练  

| 论文 | 核心贡献 | 方法亮点 | 实验/平台 |
|------|----------|----------|-----------|
| **[5] Enabling Lightweight Fine‑tuning for Pre‑trained Language Model Compression based on Matrix Product Operators** | 将 **量子 MPO** 分解用于 **PLM** 压缩，只微调 **auxiliary tensors**，实现 **≈91% 参数削减**。 | 通过 **中心张量** 与 **辅助张量** 区分信息量；专门的 **MPO‑优化** 适配堆叠网络。 | 在 BERT、GPT‑类模型上验证，显著降低微调成本。 |
| **[19] Differentiable Dynamic Quantization with Mixed Precision and Adaptive Resolution** | 完全可微分学习 **量化位宽、动态范围、步长**，实现 **MobileNetV2 4‑bit 零损失量化**。 | 支持 **分层（layer‑wise）混合精度** 与 **硬件友好** 实现（低位矩阵乘）。 | 在 ImageNet 等多模型基准上均优于传统量化。 |
| **[24] Adiabatic Quantum Feature Selection for Sparse Linear Regression** | 将 **$\ell_0$ 稀疏回归** 转化为 **QUBO**，在 **D‑Wave** 量子退火机上求解，得到 **最优稀疏解**。 | 通过 **量子退火** 处理非凸稀疏约束；实验覆盖 **合成 & 真实数据**。 | 与经典近似算法相比，在稀疏度范围内实现全局最优。 |
| **[57] Layered gradient accumulation and modular pipeline parallelism** | 提出 **层级
