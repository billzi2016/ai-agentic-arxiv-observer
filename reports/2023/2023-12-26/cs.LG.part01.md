# 2023-12-26 · cs.LG · Part 1/1

> 论文数：33 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2023‑12‑26 cs.LG 研究动态报告  

**全文结构**  
1️⃣ **本日热点方向概览**  
2️⃣ **代表性工作细读**（按研究主题分组）  
3️⃣ **新颖方法盘点**（技术点提炼）  
4️⃣ **值得关注的趋势与潜在研究路线**  
5️⃣ **全文论文一览表**（标题 + 关键贡献）  

> **注**：以下所有内容全部基于论文摘要，未对未出现的信息进行推测或补充。专有名词、模型/数据集名称均保持原文英文。

---

### 1️⃣ 本日热点方向概览  

| 方向 | 主要关注的问题 | 关键技术/概念 |
|------|----------------|---------------|
| **时序与动态系统学习** | ① 如何在有限样本或非平稳环境下提升时间序列学习效果；② 多模态、非平稳、离散/连续事件的建模；③ 资源受限的实时预测。 | Curricular‑Cyclical loss (CRUCIAL)；Empirical Dynamic Modeling (EDM)；Neural Temporal Point Processes with dynamic latent graphs；基于超网络的 HyperDeepONet；在线动态定价的 PwP；气象后处理的 AdaNAS。 |
| **强化学习（RL）与元学习** | ① 探索‑利用失衡；② 离线元强化学习在任务/行为数据缺乏的条件下的泛化；③ 将感知与决策深度网络解耦。 | PDiT（感知‑决策交叉 Transformer）、OPARL（乐观+悲观 Actor）、GENTLE（Task Auto‑Encoder + 伪转移），以及对 **SGD‑without‑replacement** 的理论剖析。 |
| **联邦学习 / 大模型协同** | ① 在通信、计算受限的边缘场景中使用大规模 Foundation Model；② 采用稀疏激活、低秩适配降低开销；③ 用 Hyperdimensional Computing 替代传统 DNN 进行轻量协同学习。 | FedMS（Mixture of Foundation Models + SAL），FedHDC / FHDnn（HDC + 自监督对比学习），以及 **AdapterDistillation**（蒸馏‑Adapter）提供的任务组合方案。 |
| **模型压缩、可解释性与高效推理** | ① 在保持精度的前提下降低模型体积、加速相似向量检索；② 通过梯度采样提升剪枝后保真度；③ 低数据量下发现 Transformer 线性特征。 | LeanVec（线性降维 + 量化），Robust pruning with StochGradAdam，Observable Propagation（ObProp），Algebraic Positional Encodings。 |
| **公平性、主动学习与数据高效利用** | ① 在缺失敏感属性时实现偏差缓解；② 在标注预算有限时兼顾样本多样性与不确定性；③ 通过教师‑学生结构把深层建模能力“只在训练阶段使用”。 | Proxy‑Sensitive label generation，BAL（Cluster Distance Difference），Teacher‑Student training for system identification，Error‑free continuation training。 |
| **大语言模型（LLM）在代码生成与多模态集成** | ① 将复杂编程任务拆解为模块化子任务；② 在质量‑成本约束下进行 LLM 集成；③ 用少量数据探测模型内部特征向量。 | MoTCoder（Module‑of‑Thought 编码调优），Bi‑objective LLM ensemble (质量‑成本 kv 0/1 背包)，ObProp（低数据特征寻找）。 |
| **理论深化** | ① Kernel 回归在真实噪声/高维情形下的泛化上界；② SGD‑without‑replacement 的隐式正则化；③ LTL 公式学习的计算复杂度。 | “Self‑regularization” in kernel eigenspectrum，SGD‑without‑replacement regularizer，NP‑completeness of LTL learning。 |

---

### 2️⃣ 代表性工作细读  

#### 2.1 时序与动态系统（5 篇）

| 编号 | 论文 | 核心贡献 | 适用场景 |
|------|------|-----------|----------|
| **[1]** | *Curricular and Cyclical Loss for Time Series Learning Strategy* | 提出 **CRUCIAL**：一个 **model‑agnostic**、**task‑agnostic** 的附加 loss，可在训练时 **动态安排易到难** 的样本顺序（curricular）并 **感知数据循环变化**（cyclical），理论证明循环样本规模可降低期望误差。实验覆盖 3 类任务、5 个真实时间序列数据集，显著提升多数深度模型的表现。 | 各类时间序列预测（金融、传感器、医疗） |
| **[5]** | *Review on Causality Detection Based on Empirical Dynamic Modeling* | 系统回顾 **EDM**（Empirical Dynamic Modeling）在 **非线性动态系统** 中的因果关系检测方法，强调通过 **状态重构** 捕获隐含因果信息；指出如果 X 导致 Y，则 Y 中蕴含 X 的信息，可直接从 Y 的时间序列中抽取。 | 环境科学、经济系统、神经科学等需要因果推断的时序数据 |
| **[23]** | *A Variational Autoencoder for Neural Temporal Point Processes with Dynamic Latent Graphs* | 将时间轴划分为子区间，每段假设 **stationary**，在每段内部学习 **latent dependency graph**（动态图结构），并通过 VAE 生成 **动态点过程模型**，在多个真实事件序列上提升间隔时间与事件类型预测精度。 | 社交事件、金融交易、健康记录等离散事件流 |
| **[16]** | *Pricing with Contextual Elasticity and Heteroscedastic Valuation* | 将 **价格弹性** 视为 **特征依赖的需求函数**，等价于 **异方差噪声的估值模型**；推出 **PwP**（Pricing with Perturbation）算法，保证 **O(√{dT log T})** regret，且在对抗性上下文序列下仍保持最优性。 | 在线零售、广告竞价、动态定价系统 |
| **[21]** | *AdaNAS: Adaptively Post-processing with Self-supervised Neural Architecture Search for Rainfall Forecasts* | 通过 **自监督 NAS** 自动搜索适用于 **降雨后处理** 的网络结构，引入 **rainfall‑aware search space** 与 **rainfall‑level 正则化**；在 TIGGE 大规模基准上把 **MAE**、**RMSE** 均提升约 **80%**。 | 气象数值预报后处理、极端降雨预警 |

> **解读（面向非专业读者）**  
> - **CRUCIAL** 就像老师先让学生做容易的练习，再逐步加难，同时在训练集出现周期性变化时自动调整难度，使模型学得更稳。  
> - **EDM** 用“把时间序列看成轨迹、重建轨道”来判断因果，而不需要传统的方程。  
> - **VAE‑TPP** 把长时间序列切成“小段”，每段内部学习“谁影响谁”的隐藏网络，从而更好预测下一个事件。  
> - **PwP** 在每一步给价格“微小扰动”，用数学上最小的后悔（regret）来保证长期收益。  
> - **AdaNAS** 自动找出最适合降雨数据的神经网络结构，无需人工调参。

---

#### 2.2 强化学习与元学习（4 篇）

| 编号 | 论文 | 核心贡献 | 亮点 |
|------|------|-----------|------|
| **[2]** | *PDiT: Interleaving Perception and Decision-making Transformers for Deep Reinforcement Learning* | **PDiT** 将两层 Transformer 串联：**感知 Transformer** 处理 **patch‑level** 环境观测，**决策 Transformer** 在 **目标回报、感知输 出、历史动作** 条件下生成决策。实验覆盖 **在线/离线 RL**、**图像、姿态、图文混合** 等多模态观察，均超越强基线并产生可解释特征。 | 结构简洁、跨模态通用、解释性强 |
| **[4]** | *Generalizable Task Representation Learning for Offline Meta‑Reinforcement Learning with Data Limitations* | **GENTLE** 通过 **Task Auto‑Encoder (TAE)**，仅使用 **状态‑转移 + 奖励重构** 的目标学习任务表征；针对 **训练任务稀缺** 与 **行为多样性不足** 引入 **伪转移** 对齐分布，使表征在 **分布外任务** 上仍保持鲁棒。 | 对 OMRL 数据缺乏的现实场景友好 |
| **[10]** | *Efficient Reinforcement Learning via Decoupling Exploration and Utilization* | 提出 **OPARL**：在同一学习框架中并行训练 **乐观 Actor**（提升探索）和 **悲观 Actor**（保守评估），两者分别负责 **广覆盖** 与 **高回报**，实现探索‑利用的显式解耦。理论与实验均表明在 **DMControl** 与 **Mujoco** 上超过最先进算法。 | 直接在策略层面实现探索‑利用平衡 |
| **[26]** | *On the Trajectories of SGD Without Replacement* | 对 **SGD‑without‑replacement**（实际大规模训练常用）提供 **局部等价于额外正则项** 的理论解释：等价于在 **高曲率方向** 按普通 SGD 前进，在 **低曲率（平坦）方向** 通过 **噪声协方差迹的正则化** 进行压制，从而更快逃离鞍点。实验证明正则项对应 **Fisher 矩阵迹加权**。 | 为工业实践中常用的 SGD 提供新视角，也解释“边界稳定性”现象 |

> **解读**  
> - **PDiT** 类似于人类先“看”再“想”，两段 Transformer 互相喂养，既能看图像也能处理文字。  
> - **GENTLE** 把每个任务看成一个“黑盒子”，只让 auto‑encoder 重建它的 **状态‑转移**，不依赖大量任务或多样化行为。  
> - **OPARL** 把“好奇心”和“谨慎”装进同一智能体，让它们轮流出场，避免只会“保守”或只会“冲动”。  
> - **SGD‑without‑replacement** 的新正则化解释帮助我们明白，随机打乱样本顺序本身就暗藏一种 “平坦化” 机制。

---

#### 2.3 联邦学习与大模型协同（3 篇）

| 编号 | 论文 | 核心贡献 | 关键技术 |
|------|------|-----------|-----------|
| **[6]** | *FedMS: Federated Learning with Mixture of Sparsely Activated Foundations Models* | 两阶段联邦方案：**全局专家**（第一阶段）+ **本地专家**（第二阶段）构成 **Mixture of Foundation Models (MoFM)**；引入 **gate adapter** 在每轮通信中选择激活的子模型；提出 **Sparsely Activated LoRA (SAL)**：冻结大模型参数，只在 **Transformer 块** 中插入 **低秩适配矩阵**并渐进激活，显著降低计算/通信成本。实验显示在默认设置下 **提升 55.25%**。 | MoFM、SAL、两阶段聚
