# 2020-11-08 · cs.LG · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2020‑11‑08 cs.LG 每日研究动态报告  
（共 19 篇论文，覆盖连续时间动力学、强化学习稀疏结构、在线学习理论、图结构与非欧几里得嵌入、效率‑可解释‑公平等多个热点）

---

### 一、热点方向概览  

| 序号 | 研究主题 | 关键技术/模型 | 代表论文（编号） |
|------|----------|----------------|-------------------|
| 1 | **连续时间系统建模 & 事件驱动 ODE** | LG‑ODE、Neural Event ODE、Graph Neural Network 编码器、Neural ODE | 1、4 |
| 2 | **强化学习的稀疏/高维样本效率** | 在线稀疏 RL、Lasso‑Fitted Q、分布式鲁棒离线评估 | 10、11、18 |
| 3 | **多臂老虎机与在线学习的理论极限** | 多玩家协作 MAB、Thompson Sampling 渐近收敛 | 3、6 |
| 4 | **长序列 Transformer 的系统评测** | Long‑Range Arena (LRA) 基准、Reformer/Performer 等高效自注意力模型 | 9 |
| 5 | **联邦学习通信与泛化** | Adaptive Federated Dropout (AFD) | 14 |
| 6 | **图/非欧几里得嵌入及谱滤波** | Riemannian manifold product、图谱滤波（有理多项式） | 8、15、16 |
| 7 | **可解释性、偏差审计与安全** | LLM‑based 解释、FairLens、Bait‑and‑Switch 数据投毒 | 12、13、17 |
| 8 | **统计推断与软件实现** | Approximate Bayesian Computation、ROMC、ELFI 框架 | 7 |
| 9 | **其他创新** | Performative Prediction with stateful population、Ensemble Knowledge Distillation for CTR | 2、19 |

> **总体趋势**：2020 年底，机器学习社区继续深化 **“连续时间 + 图结构”** 的建模能力（LG‑ODE、Neural Event ODE、Dy‑ERNIE），并在 **稀疏高维强化学习**、**多智能体在线学习**、**高效长序列 Transformer** 三大方向上提供了更具理论深度与实证验证的方案。同时，可解释性、算法公平性与安全性（FairLens、Bait‑and‑Switch）也得到显著关注，表明机器学习在进入实际业务场景时对可靠性和治理的需求正在上升。

---

### 二、代表性工作与核心贡献  

#### 1. 连续时间系统动力学（编号 1、4）  

| 论文 | 主要贡献 | 方法亮点 | 适用任务/实验 |
|------|----------|----------|----------------|
| **Learning Continuous System Dynamics from Irregularly‑Sampled Partial Observations**（1） | 首次在 **已知图结构** 条件下，从 **不规则采样、部分观测** 中学习多体系统的连续动力学。 | - 提出 **LG‑ODE**： latent ODE + graph neural network 编码器；<br>- 编码器在无监督条件下从稀疏观测恢复初始隐状态；<br>- Neural ODE 用于推断任意复杂的连续时间隐状态演化。 | 在 **motion capture、弹簧系统、带电粒子** 三类数据集上验证，显著提升轨迹重建与预测精度。 |
| **Learning Neural Event Functions for Ordinary Differential Equations**（4） | 为 **Neural ODE** 引入 **隐式终止条件** —— 通过 **神经事件函数 (Neural Event Functions)** 实现对离散瞬态（如碰撞、开关） 的建模。 | - 事件函数可 **链式组合**，并支持自动微分；<br>- 训练方式基于模拟（simulation‑based）实现，兼容 **点过程** 的学习；<br>- 能够在不预先知道事件发生时间或次数的情况下捕获 **混合（离散+连续）系统**。 | 在 **切换动力学系统** 与 **多体碰撞模拟** 中表现出对突发离散变化的准确捕获。 |

> **科普解释**：传统的 ODE 只能在固定时间点求解，遇到“碰撞”或“开关”这些瞬时事件时必须人为切分时间段。Neural Event ODE 让网络自行学习何时触发事件，从而把连续的微分方程和离散的跳变无缝结合。

#### 2. 强化学习稀疏/高维样本效率（编号 10、11、18）  

| 论文 | 关键问题 | 方法创新 | 理论/实验收获 |
|------|----------|----------|----------------|
| **Online Sparse Reinforcement Learning**（10） | 在 **固定 horizon、稀疏线性 MDP** 中，动作维度远大于可用样本（高维 regime）。 | - 给出 **线性 regret 的下界**，证明即使存在良好探索策略也难以避免线性增长；<br>- 若能够 **oracle** 获取良好探索策略，使用 **Lasso‑fitted Q‑iteration** 可实现近乎无维度依赖的 regret $\tilde O(s^{2/3}N^{2/3})$（$s$ 为稀疏度，$N$ 为幕数）。 | 理论解释了 **大动作空间** 的主要困难在于 **寻找探索政策**，而非模型估计本身。 |
| **Sparse Feature Selection Makes Batch Reinforcement Learning More Sample Efficient**（11） | 高维特征集下的 **离线（batch）RL**，如何利用稀疏性提升样本效率。 | - 对 **离线策略评估**，提出 **Lasso‑fitted Q‑evaluation**，给出不随 ambient dimension 多项式增长的误差上界；<br>- 提出 **后模型选择 (post‑model‑selection) 估计量**：先用 **group Lasso** 选特征，再做 Q‑evaluation，得到更紧的 **instance‑dependent** 误差界；<br>- 对 **策略优化** 采用 **Lasso‑fitted Q‑iteration**，误差与 **相关特征数 / 最小特征协方差** 成比例。 | 与 **minimax 下界** 较为匹配，实验显示在真实数据集上稀疏特征筛选显著降低所需采样量。 |
| **Reliable Off‑policy Evaluation for Reinforcement Learning**（18） | **离线评估** 必须给出可靠的 **不确定性界**，尤其在高风险领域（医疗、教育）。 | - 采用 **分布鲁棒优化 (Distributionally Robust Optimization)** 构建 **乐观/悲观** 累计奖励估计；<br>- 通过 **适配分布不确定集大小**，得到 **非渐进（non‑asymptotic）** 与 **渐进（asymptotic）** 两类置信界；<br>- 框架可推广至 **批量 RL** 并在实验中表现出更稳健的评估。 | 为实际部署提供 **可量化风险**，尤其适用于只能使用历史日志的安全关键系统。 |

> **科普解释**：在强化学习中，环境可能有成千上万的可能状态或动作。稀疏模型假设只有少数特征/动作真正决定最优策略。上述三篇工作分别从 **在线学习的极限**、**离线学习的特征压缩**、以及 **评估结果的可信度** 三个层面，提供了理论保障和实用算法。

#### 3. 多臂老虎机与在线学习理论（编号 3、6）  

| 论文 | 研究焦点 | 主要结果 | 创新点 |
|------|----------|----------|--------|
| **Cooperative and Stochastic Multi‑Player Multi‑Armed Bandit: Optimal Regret With Neither Communication Nor Collisions**（3） | 多玩家、无通信、共享随机源的 **协作 MAB**。 | 对任意玩家数 $K$ 与臂数 $A$，构造 **$\tilde O(\sqrt T)$** 近似最优 regret 并 **几乎必然无碰撞**（collision‑free）。 | 通过 **组合学** 方法克服原先的二维几何直觉限制，实现高维情形的通用策略。 |
| **Asymptotic Convergence of Thompson Sampling**（6） | Thompson Sampling 的 **渐近行为**（长期收敛性）。 | 在 **子线性 Bayesian regret** 前提下，证明 **动作序列** 是 **强一致估计**（strongly consistent estimator）于最优动作。 | 利用 **martingale** 结构，补足现有有限时间 regret 研究的理论空白。 |

> **科普解释**：MAB 如同“每轮挑一个老虎机”来赚快钱。这里的工作证明即使玩家之间不说话、也不想抢同一个机器（碰撞），仍能通过共享的随机数达成几乎最佳的收益；而 Thompson Sampling 则被证明在无限时间后会“几乎必然”找对最佳老虎机。

#### 4. 长序列 Transformer 的统一基准（编号 9）  

| 论文 | 目标 | 关键贡献 | 实验覆盖 |
|------|------|----------|----------|
| **Long Range Arena: A Benchmark for Efficient Transformers**（9） | 为 **“长上下文”** 场景提供统一、可重复的评测平台。 | - 设计 **LRA** 基准，包含 1K‑16K 长度的 10 项任务（文本、自然/合成图像、数学表达式等），覆盖 **相似性、结构、视觉‑空间推理**；<br>- 系统评估 **10 种主流高效 Transformer**（Reformer、Linformer、Linear Transformer、Sinkhorn Transformer、Performer、Synthesizer、Sparse Transformer、Longformer 等），为模型质量与效率提供可比对的基准。 | 实验显示不同模型在不同任务上表现差异显著，强调 **单一指标不足以评价** 长序列模型。 |

> **科普解释**：普通 Transformer 的自注意力需要 $O(L^2)$ 的计算，序列越长越慢。LRA 给出了统一跑分卡，让研究者能快速看到哪种改进方法在真实长文本或图像上真的有效。  

#### 5. 联邦学习通信与泛化（编号 14）  

| 论文 | 关键点 | 方法细节 | 效果 |
|------|--------|----------|------|
| **Adaptive Federated Dropout: Improving Communication Efficiency and Generalization for Federated Learning**（14） | 在 **联邦学习** 场景下，通信是瓶颈。 | - **Adaptive Federated Dropout (AFD)**：服务器下发全部模型参数，客户端自行 **挑选子模型（子集层/子网络）** 进行本地训练；<br>- 与现有 **压缩** 方法叠加使用；<br>- 通过动态调节 dropout 比例，实现 **训练成本‑通信成本两端均衡**。 | 实验显示 **收敛时间最高降低 57×**，且 **模型泛化提升至 1.7%**，超越现有通信‑高效方案。 |

> **科普解释**：想象多个手机一起训练一个 AI，像是大家一起拼图。AFD 让每部手机只拿走一小块拼图去完善，既省了传图的流量，又因为每块拼图都在不同手机上训练，整体拼图质量还能更好。  

#### 6. 图结构、非欧几里得嵌入与谱滤波（编号 8、15、16）  

| 论文 | 目标 | 创新技术 | 实验表现 |
|------|------|-----------|----------|
| **DyERNIE: Dynamic Evolution of Riemannian Manifold Embeddings for Temporal Knowledge Graph Completion**（8） | 为 **时序知识图** 学习能够捕捉 **层次、循环等非欧结构** 的嵌入。 | - 将实体嵌入放在 **多个 Riemannian 流形的乘积空间**（由数据的 sectional curvature 决定）；<br>- 在每个时间戳通过 **切空间的速度向量** 使嵌入随时间演化；<br>- 通过比较不同流形的几何贡献，解释哪些结构对任务最关键。 | 在三大真实时序 KG 数据集上 **显著提升** 预测准确率，验证 **非欧几里得演化** 的有效性。 |
| **Fourier‑based and Rational Graph Filters for Spectral Processing**（15） | 设计 **图谱** 上的 **有理多项式滤波器**，提升谱处理的精度与数值稳定性。 | - 提出 **谱‑自由 (spectrum‑free) 计算**：仅需求解少数稀疏、对称、良好条件的线性系统；<br>- 对比 **多项式 vs. 有理多项式**，证明有理滤波在逼近任意图滤波器时更快收敛且更稳健。 | 适用于 **信号重建、平滑、形状对应** 等多种图/3D 数据任务，实验显示 **计算成本低、存储开销小**。 |
| **MLAS: Metric Learning on Attributed Sequences**（16） | 度量学习从 **仅属性** 或 **仅序列结构** 扩展到 **属性+序列**（如点击流）。 | - 基于 **深度学习框架** 同时学习属性空间的 Mahalanobis 度量以及序列结构的相似度；<br>- 通过端到端训练，自动平衡两类信息的贡献。 | 在真实点击流数据上相较于仅属性或仅序列的基线 **显著提升检索/分类性能**。 |

> **科普解释**：普通的图卷积操作把图当成平面的“欧几里得”空间来处理，面对层次结构（树）或环形结构时会失真。DyERNIE 把“曲面”加入，像在球面或双曲面上嵌入节点，使得模型天然理解层次或环形关系；而有理滤波则像在电路中加上“电容”和“电感”，能更精准地调节信号。  

#### 7. 可解释性、偏差审计与安全（编号 12、13、17）  

| 论文 | 关注点 | 方法概览 | 实验/案例 |
|------|--------|----------|-----------|
| **Unwrapping The Black Box of Deep ReLU Networks: Interpretability, Diagnostics, and Simplification**（12） | 通过 **局部线性模型 (LLM)** 把 ReLU 网络拆解为若干 **线性区段**，实现解释、诊断与模型压缩。 | - 利用 **激活模式** 将网络划分为局部线性子模型；<br>- 提出 **Local Linear Profile Plot**、可视化工具；<
