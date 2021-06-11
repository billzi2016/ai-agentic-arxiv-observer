# 2021-06-06 · cs.LG · Part 1/1

> 论文数：50 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑06‑06 cs.LG 论文动态报告**  
（共 50 篇，全部基于摘要原文，未作任何捏造或推断）

---  

## 一、热点研究方向概览  

| # | 热点方向 | 关键技术/模型 | 代表性工作（本日） |
|---|----------|--------------|-------------------|
| 1 | **物理约束深度学习 & 不确定性量化** | Physics‑informed GAN、Physics‑informed DL（PIDL） | PID‑GAN [1]、PIDL+FDL [22] |
| 2 | **大模型在异常检测、OOD 与自监督中的突破** | Vision Transformer、CLIP、预训练‑Transformer | “Exploring the Limits of Out‑of‑Distribution Detection” [2] |
| 3 | **图神经网络的几何与结构创新** | Graph Belief Propagation Networks、Pseudo‑Riemannian GCN、局部聚合 vs 长程聚合 | [7]、[21]、[33]、[39] |
| 4 | **强化学习的价值估计、规划与技能发现** | Double Actors Regularized Critics (DARC)、ScheduleNet、DisTop、SoftDICE、MILO、UMDQN | [10]、[11]、[45]、[24]、[30]、[37] |
| 5 | **生成模型的记忆与评估** | Memorization‑Informed FID (MiFID)、记忆计分 | [12]、[34] |
| 6 | **持续学习与元学习的系统化** | Model Zoo（集成小模型）、FedNTD、DAMSL、F‑PACOH、Meta‑Learning causal graph | [5]、[17]、[9]、[29]、[46] |
| 7 **可靠机器学习（噪声标签、去偏、可信度、隐私）** | Asymmetric Loss、Debiasing Post‑Processing、信息论可信 AI、IRM 单元测试 | [19]、[49]、[48]、[38] |
| 8 | **理论分析与算法收敛** | SVGD 在 T1 条件下的收敛、稀疏线性回归硬度、NTK 逆向设计、Lottery Ticket 高效发现 | [14]、[20]、[27]、[36] |
| 9 | **特定任务的深度学习创新** | TabularNet、CAPE 位置嵌入、Self‑Supervision 求解 Rubik’s Cube、FlexParser、Dynamic Difficulty Adjustment | [16]、[23]、[25]、[26]、[13] |
| 10| **硬件加速与系统实现** | VLSI dark‑silicon、DSP 加速器 | [50] |

下面依次展开每一热点方向的**核心贡献、方法特点、实验场景**，并在每个方向下列出全部涉及论文的要点。

---

## 二、详细方向与论文解读  

### 1. 物理约束深度学习 & 不确定性量化  

| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **PID‑GAN** [1] | 提出 **Physics‑informed GAN**（PID‑GAN），在生成器与鉴别器两侧均嵌入物理约束，能够在几乎无标签数据上进行 **不确定性量化（UQ）**。 | 1）生成器与鉴别器均使用 PDE 余项或不完美物理模型作为额外损失；2）避免了传统 GAN 中多损失项导致的梯度失衡；3）代码/数据已公开。 | 在多组基准 PDE（包括有噪声/不完整物理）上验证，显示出相对传统 PIDL 方法的稳定性提升。 |
| **PIDL+FDL** [22] | 在交通状态估计（TSE）任务中，将 **物理驱动模型** 与 **深度学习** 融合，额外学习 **Fundamental Diagram（FD）** 关系（密度→流/速度）。实现 **状态估计 + 参数辨识 + FD 学习** 三位一体。 | 1）在模型驱动方程中加入可学习的 FD 子网络；2）同时优化 TSE、模型参数、FD；3）对 NGSIM 实际交通数据进行实验。 | 在 NGSIM 数据集上相较于高级基准 TSE 方法，取得更高的估计精度和更好的数据利用率。 |

**趋势解读**：物理先验仍是提升深度模型在科学/工程领域可靠性的关键。2021 年出现的 **GAN‑式** 物理约束说明生成模型也可以承载物理一致性；而在交通领域的 **PIDL+FDL** 则展示了 **端到端学习+物理参数回归** 的可能性。未来可能出现 **多模态/多尺度** 物理约束模型，进一步降低对标注数据的依赖。

---

### 2. 大规模预训练 Transformer 在 OOD 检测与自监督中的突破  

| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **Exploring the Limits of Out‑of‑Distribution Detection** [2] | 证明 **大规模预训练 Vision Transformer（ViT‑21k）** 能将 **CIFAR‑100 vs CIFAR‑10** OOD 检测的 AUROC 从 85 %提升至 **>96 %**；在基因组学 OOD 基准同样提升 11 %。 | 1）大规模预训练提升近 OOD 检测能力；2）在 **few‑shot outlier‑exposure** 场景，仅 1‑10 张 OOD 样本即可将 AUROC 提至 98.7 %–99.46 %；3）对 **CLIP** 采用仅使用类别名称的 “zero‑image” 方式，亦超越 SOTA。 | CIFAR‑10/100、ImageNet‑21k、基因组学 OOD 数据集、以及 CLIP‑style 多模态任务。 |

**趋势解读**：Transformer 的 **通用表示学习** 正快速转化为 **异常检测** 的强大基线，尤其在 **少量异常样本**（few‑shot）下表现突出。未来研究可能聚焦 **跨模态 OOD**（图‑文本、图‑基因组）以及 **更高效的在线检测**。

---

### 3. 图神经网络的几何与结构创新  

| 论文 | 方向 | 核心贡献 |
|------|------|----------|
| **Graph Belief Propagation Networks** [7] | 将 **条件随机场（CRF）** 与 **GNN** 融合：节点潜能仅依赖特征，边潜能通过学习的 **耦合矩阵**。实现 **可解释的消息传递** 与 **端到端训练**。 |
| **Pseudo‑Riemannian GCN** [21] | 将 **伪黎曼流形（常数非零曲率）** 引入 GCN，提供 **混合拓扑**（层次 + 循环）下的嵌入能力；在 **图重构、节点分类、链接预测** 上优于纯欧氏/黎曼模型。 |
| **On Local Aggregation in Heterophilic Graphs** [33] | 通过 **Neiighborhood Information Content (NIC)** 指标重新评估 **同质性（homophily）** 的意义；实验表明 **适当调参的传统 GNN/MLP** 能匹敌或超过**长程聚合**方法。 |
| **Graph2Graph Learning with Conditional Autoregressive Models** [39] | 提出 **条件自回归** 框架用于 **图‑到‑图** 任务（子图预测、图自编码、预训练），保持结构信息的细粒度生成能力。 |
| **On Memorization in Probabilistic Deep Generative Models** [34] | 将 **记忆度量** 拓展至 **概率生成模型**（VAE），并说明其与 **模式坍塌**、**过拟合** 的区别。 |
| **On Local Aggregation ... (重复)** 已在上表。 |

**共性与差异**  
- **共性**：均关注 **图结构信息的保留与解释**，通过 **概率图模型**（CRF、MAG）或 **几何空间**（伪黎曼）实现比传统 GNN 更丰富的表达。  
- **差异**：[7] 强调 **可解释的消息传递**；[21] 引入 **非欧氏几何** 以适配混合拓扑；[33] 重新审视聚合范围的必要性，提出 **NIC** 评价指标；[39] 进一步向 **图生成** 迈进，使用 **自回归** 机制。

**趋势**：3‑4 年内，**几何深度学习** 与 **概率图模型** 正在融合，推动 **可解释、跨拓扑的 GNN**；与此同时，**评价指标**（NIC）正在取代传统的 **homophily**，为新模型提供更细致的基准。

---

### 4. 强化学习：价值估计、规划、离线模仿与技能发现  

| 论文 | 关键方法 | 贡献要点 |
|------|----------|----------|
| **Efficient Continuous Control with Double Actors and Regularized Critics (DARC)** [10] | 引入 **双演员（Double Actors）** 结构，配合 **单/双Critic** 解决 DDPG 的 **过估计** 与 TD3 的 **低估计**；通过 **正则化** 降低双Critic 的不确定性。 | 在连续控制任务上显著提升样本效率，超越 SOTA。 |
| **ScheduleNet** [11] | 将 **多智能体调度** 建模为 **半马尔科夫决策过程**，使用 **类型感知图注意力（TGA）** 提取代理‑任务图的嵌入，并输出 **分配概率**。 | 能通用解决 **mTSP** 与 **JSP** 等调度问题，展示 RL 在实时调度中的可行性。 |
| **SoftDICE** [24] | 重新表述 **离线分布匹配**，去除 ValueDICE 中的 **biased minibatch** 与 **不恰当正则化**，提出 **entropy‑regularized** 目标，实现 **全离线** 的模仿学习，仅需 **1 条专家轨迹**。 | 在 Mujoco 基准上展现更高样本效率和鲁棒性。 |
| **MILO (Model‑based IL from Offline data)** [30] | 在 **离线模仿学习** 中采用 **模型‑基** 框架，证明只要 **行为策略对专家轨迹有足够覆盖**（不必全局覆盖），即可缓解 **协变量偏移**。 | 在 MuJoCo 连续控制任务中，即使行为策略性能仅为专家的一半，仍能成功模仿。 |
| **DisTop** [45] | 通过 **无监督对比学习** 与 **增长网络** 构建 **离散拓扑**，在此拓扑上进行 **层级技能学习**（state‑independent policy），实现 **多样化与高奖励技能** 的共同发现。 | 在 MuJoCo 的稀疏奖励任务上取得 SOTA，证明 **拓扑驱动的技能探索** 的有效性。 |
| **UMDQN (Unconstrained Monotonic DQN)** [37] | 使用 **Unconstrained Monotonic Neural Network (UMNN)** 作为分布表示器，可学习 **PDF、CDF、QF** 三种连续分布；系统比较 **KL、Cramer、Wasserstein** 三种距离。 | 首个支持三种连续分布的 **分布式 RL** 方法，提供不同距离的优势与限制的实验洞察。 |

**共性**：全部聚焦 **价值函数估计/分布匹配的改进**，并在 **连续控制** 或 **多代理调度** 场景下验证。  
**差异**：  
- *结构创新*：DARC 引入 **双演员**；ScheduleNet 采用 **图注意力**；DisTop 引入 **拓扑构建 + 层级策略**；  
- *理论层面*：SoftDICE 与 MILO 用 **离线分布匹配** 与 **覆盖假设** 提供 **可证明** 的误差界；  
- *实验侧重点*：DARC、SoftDICE、MILO 主攻 MuJoCo 控制，DisTop 更侧重 **稀疏奖励** 环境的探索。

**趋势**：2021 年的 RL 研究正从单一 **actor‑critic** 向 **多actor/多critic**、**模型‑基**、以及**拓扑‑驱动** 方向迁移，强调 **样本效率** 与 **离线能力**，并在 **分布式价值表示**（UMNN）上探索更丰富的概率信息。

---

### 5. 生成模型的记忆评估与防护  

| 论文 | 记忆评估/防护方法 | 关键实验 |
|------|-------------------|----------|
| **On Training Sample Memorization** [12] | 设计大规模 **生成模型竞赛**（11000+模型），提出 **Memorization‑Informed FID (MiFID)** 评估指标；手工标注 1000 份 Top‑1000 模型的记忆类型，证明 **无意记忆** 常见。 | 代码、数据、MiFID 计算脚本已公开，供
