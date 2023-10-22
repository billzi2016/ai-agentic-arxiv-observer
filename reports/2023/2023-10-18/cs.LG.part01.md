# 2023-10-18 · cs.LG · Part 1/1

> 论文数：64 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑10‑18 cs.LG 研究动态报告**  
（共 64 篇论文，全文基于标题与摘要，未作任何推断或捏造）

---

## 一、整体热点概览

| 方向 | 代表性论文数量 | 关键技术关键词 |
|------|----------------|----------------|
| 图机器学习 & 异构图 | 9（2,10,13,14,17,50,57,2†,13†）| HGNN、元路径、注意力、Quasi‑Wasserstein、分区、公平、编程抽象 |
| 强化学习 / 策略优化 | 9（4,5,18,25,53,59,6,27,31）| Natural Policy Gradient、LTL<sub>f</sub>、目标形式化、Nesterov 加速、量子加速、序列建模、注意力偏置 |
| 联邦学习 & 隐私保护 | 5（10,20,57,40,12）| HIN、差分隐私、元路径、树模型、成员推断、梯度裁剪 |
| 生成模型评估 / 安全 | 4（9,40,12,63）| FID/KID 分布、成员推断、记忆泄露、材料生成 |
| 高效训练、优化与新型损失 | 10（1,7,22,31,44,46,56,21,24,45）| γ‑随机效应、AUC‑mixup、分数阶激活、Monarch Mixer、SHARCS、Jorge、信任度校准、切换成本、死亡预测 |
| 科学计算与材料/结构设计 | 8（42,63,64,62,41,28,32,58）| DL‑ROM、Diffusion、AutoEncoder 潜在维, 多尺度 MLP‑Mixer, 主动水平集估计, 交通预测 |
| 公平性、可解释性、校准 | 7（11,34,48,30,37,41,34†）| 多选题校准、概念子空间、NAS+公平、群不变学习、共形预测、代谢能耗 |
| 其它新颖趋势（量子、持续学习、元学习等）| 9（6,27,35,52,60,61,49,53,57†）| 量子 regret、序列模型化连续学习、贝叶斯流网络、统一增量学习、通道自聚类、数据流历史、量子 k‑means、PAC LTL、联邦公平 |

> **注**：† 表示同一方向中出现的额外子主题（如异构图中的同质/异质、图损失的多种实现）。

下面按照主题逐一展开，先概述共性，再对每篇论文的核心贡献、方法特点以及实验/应用场景进行细致解读。

---

## 二、图机器学习与异构图（9 篇）

### 2.1 共性与研究趋势
- **异构图的异质性与同质性并存**：现实网络常出现 **heterophily**（邻居属性差异大） 与 **heterophily**（属性相似） 混合的情况。传统 GNN（基于同质图同构假设）在此类图上表现退化。
- **元路径 (metapath) 与注意力机制** 成为捕捉跨类型关系的主要手段；**多任务/多目标** 目标（如推荐、分区、公平）促使研究者在模型内部加入 **masked prediction**、**对齐层** 等自监督任务。
- **可解释性与公平性** 开始在 GNN 领域被系统化（如 [57] 的组公平、[34] 的概念子空间剔除），说明社区正从“准确率”向“可靠性/公平性”转变。

### 2.2 论文细节

| 编号 | 题目 | 核心贡献 | 方法特点 | 实验/应用 |
|------|------|----------|----------|-----------|
| **[2]** | *Hetero$^2$Net* | 首次在 **heterogeneous graphs** 中系统化衡量 **heterophily**，提出两个度量 (基于 metapath)；针对不同程度的图提出 **masked metapath prediction** 与 **masked label prediction** 双任务框架。 | 兼容同质/异质图；在 5 大真实异构图上实现 **半监督节点分类** 超越强基线。 |
| **[10]** | *FedHGNN* | 在 **联邦推荐** 场景下，首次把 HIN 划分为 **private** 与 **shared** 两部分，提出 **差分隐私** 定义与 **语义保持的用户交互发布** 机制。 | 采用 **HGNN** 进行节点/语义聚合；在 4 个数据集上 HR@10 / NDCG@10 提升 **34%/42%**。 |
| **[13]** | *Quasi‑Wasserstein Loss* | 通过在图上定义 **Optimal Transport**，提出 **Quasi‑Wasserstein (QW) loss**，直接在 **标签空间** 考虑图结构的非 i.i.d. 性。 | 将标签传输约束转化为 Bregman 正则化；提供两套高效求解器；在 **节点分类 / 回归** 多模型上提升性能。 |
| **[14]** | *NeuroCUT* | 用 **强化学习** + **图神经网络** 训练可 **任意分区目标** 的分区模型；实现 **分区数量** 与 **目标函数** 的解耦，支持 **未见分区数** 的归纳。 | 强化学习奖励源自 **分割目标**，采用 **位置特征**；对 NP‑hard 分区目标实现近似最优。 |
| **[17]** | *Graph Foundation Models* | 系统化 **Graph Foundation Models (GFMs)** 的概念框架，分别从 **GNN 主导**、**LLM 主导**、**混合** 三类进行划分，并梳理 **预训练‑微调** 流程。 | 提出 **三大技术栈**（大规模图预训练、跨模态对齐、任务适配器）以及未来 **可解释/公平** 挑战。 |
| **[50]** | *Architectural Implications of GNN Aggregation Programming Abstractions* | 对 **GNN 聚合抽象**（按维度组织 / 传播方式）进行 **系统评测**，在同一库中实现 5 种抽象并比较 **吞吐、内存、可扩展性**。 | 为硬件加速（GPU/ASIC）提供 **抽象选型指南**，发现 **数据维度组织** 对性能影响最大。 |
| **[57]** | *F²GNN* | 在 **联邦 GNN** 场景下引入 **组公平** 机制，提出 **公平感知本地更新** 与 **公平加权全局聚合** 两大模块。 | 理论证明 **局部偏差 ↔ 全局公平度** 的联系；实验在 3 大基准上 **公平指标** 与 **准确率** 双提升。 |
| **[2]**（补充）| *Heterophily‑aware HGNN* | 同上，强调 **masked metapath prediction** 与 **masked label prediction** 的协同训练效果。 |
| **[13]**（补充）| *QW‑Loss* | 同上，特别指出 **标签传输权重** 可被 **GNN** 动态学习，从而实现 **跨图的自适应标签匹配**。 |

> **趋势解读**：从 **结构化元路径** 到 **最优传输标签对齐**，研究者正不断探索把 **图结构信息** 融入 **损失函数** 与 **自监督任务**，并在 **联邦/公平** 环境下做系统化的隐私与偏差控制。

---

## 三、强化学习与策略优化（9 篇）

### 3.1 共性与新趋势
- **非马尔可夫 (Non‑Markov) 目标的形式化**：LTL<sub>f</sub>、奖励机器、线性时间逻辑等被用于 **任务规范化**，并通过 **自动机/强化学习** 实现高效求解（[5], [53]）。
- **加速/样本效率**：`Accelerated Natural Policy Gradient (ANPG)`、`Accelerated Policy Gradient (APG)`、`Quantum Regret` 等方法在 **样本复杂度** 与 **迭代复杂度** 上显著提升。
- **自监督/对比学习** 与 **注意力偏置校准** 被引入 **RL** 的网络结构优化（[31]、[27]）。
- **RL 与元学习的结合**（meta‑continual learning）尝试把 **序列建模** 视作 **持续学习** 的新视角。

### 3.2 论文细节

| 编号 | 题目 | 核心贡献 | 方法要点 | 实验/场景 |
|------|------|----------|----------|----------|
| **[4]** | *Improved Sample Complexity of Natural Policy Gradient* | 提出 **Accelerated Natural Policy Gradient (ANPG)**，在 **无限折扣 MDP** 中实现 **O(ε⁻²)** 样本复杂度，迭代复杂度 **O(ε⁻¹)**，超越前沿 **log(1/ε)** 因子。 | 采用 **加速随机梯度** 估计自然梯度，无需 **重要性采样 (IS) 权重方差上界** 假设。 |
| **[5]** | *Using Experience Classification for Training Non‑Markovian Tasks* | 将 **LTL<sub>f</sub>** 线性化为 **MDP**，并设计 **基于自动机结构的经验回放**（prioritized replay）。 | 在自动驾驶、金融交易等 **非马尔可夫** 基准上显著提升收敛速度与策略质量。 |
| **[6]** | *Quantum Speedups in Regret Analysis of Infinite Horizon Average‑Reward MDPs* | 首次在 **平均奖励 MDP** 中引入 **量子均值估计**，通过 **optimism‑driven tabular RL** 达到 **\~O(1)** regret（经典 \~O(√T)）。 | 理论证明基于 **量子均值估计的指数加速**，为量子强化学习提供 **明确的 regret 改进**。 |
| **[18]** | *On The Expressivity of Objective‑Specification Formalisms in RL* | 对 **17 种目标形式化**（LTL、Reward Machines、Regularised RL 等）进行 **表达能力比较**，构建 **Hasse 图**；证明 **无单一形式兼具最高表达力与易优化性**。 | 为 RL 研究者提供 **形式化选型指南**，并指出 **Reward Machines、LTL** 在特定任务上具备独特优势。 |
| **[25]** | *Accelerated Policy Gradient* | 将 **Nesterov 加速** 融入 **Policy Gradient**，提出 **APG**，在 **Softmax 参数化** 下证明 **\~O(1/t²)**（常数步长）与 **指数收敛**（指数增长步长）两种速率。 | 在 **Atari 2600** 基准实验验证加速效果；首次给出 **NAG** 在 RL 中的收敛率分析。 |
| **[53]** | *A PAC Learning Algorithm for LTL and Omega‑regular Objectives in MDPs* | 给出 **PAC 学习** 框架，针对 **ω‑regular**（LTL 超集）目标，提出 **ε‑recurrence time** 概念并实现 **多项式样本** 复杂度的算法。 | 实验验证理论样本界与实际收敛相符，适用于 **形式化验证** 与 **安全关键 RL**。 |
| **[59]** | *Learning to Optimise Climate Sensor Placement using a Transformer* | 将 **传感器布局优化** 视为 **RL 改进启发式**，使用 **actor‑critic Transformer** 学习 **局部改进** 策略。 | 与多种经典启发式（遗传算法、模拟退火）比较，在 **传感器质量指标** 上显著提升。 |
| **[27]** | *Recasting Continual Learning as Sequence Modeling* | 将 **持续学习** 重新表述为 **序列建模** 问题；在 **Meta‑Continual Learning (MCL)** 框架下，用 **Transformer** 以及 **高效变体** 进行 **元学习**。 | 在 **7 个基准**（分类/回
