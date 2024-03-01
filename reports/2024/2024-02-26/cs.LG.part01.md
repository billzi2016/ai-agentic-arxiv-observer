# 2024-02-26 · cs.LG · Part 1/1

> 论文数：58 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑02‑26 **cs.LG** 研究动态报告  

**概览**  
本日收录 58 篇论文，涵盖 **图神经网络 / 图学习、联邦学习与隐私、基础模型透明与预训练、强化学习与控制、时间序列与通用建模、优化理论、数据中心化与系统安全、以及可解释/符号推理** 等多个热点方向。整体趋势可概括为：

1. **可解释与可验证的图模型**：从 **GARNN**、**Graph Diffusion Policy Optimization (GDPO)**、**Boosting Graph Pooling with Persistent Homology**、**Distributional Edge Layouts (DEL)** 等工作看出，研究者正尝试将 **图结构的全局拓扑信息、注意力机制、以及概率解释** 融入图神经网络，以提升预测准确率并提供可解释的“变量重要性”或“拓扑贡献”。  
2. **联邦学习的可靠性与个性化**：**Assembled Projection Heads (APH)**、**Federated Contextual Cascading Bandits**、**FedReview**、**Personalized Federated Instruction Tuning (PerFIT)** 等论文聚焦 **数据异构、模型校准、异步通信、以及防作弊**，并提出 **头部集成、UCB‑型算法、审稿机制、架构搜索** 等新范式。  
3. **基础模型透明、预训练数据治理与高效微调**：**Foundation Model Transparency Reports**、**Integrated Data Processing Framework for Pretraining Foundation Models**、**CARTE**、**GISTEmbed**、**Asymmetry in Low‑Rank Adapters**、**Why Transformers Need Adam**、**LLM‑to‑SLM** 等工作反复强调 **审计、数据质量、参数高效适配（LoRA、低秩适配器）以及优化器选择**，并提供 **开放源码实现、评价指标体系**。  
4. **强化学习的跨域与安全**：**C‑GAIL**、**Feedback Efficient Online Fine‑Tuning of Diffusion Models**、**Craftax**、**Program‑Based Strategy Induction**, **Minimize Control Inputs for Strong Structural Controllability**, **Monitoring Fidelity of Online RL in Clinical Trials** 等展示了 **控制理论、强化学习+图神经网络、开放式探索基准、以及临床安全监控** 的最新进展。  
5. **时间序列与通用模型**：**TOTEM** 与 **GPHT** 两篇论文分别提出 **离散化 token 化** 与 **层次化生成预训练** 两种思路，实现 **跨域、零/少样本以及任意预测步长** 的强通用性。  
6. **优化与样本复杂度新理论**：**Active Level Set Estimation**, **Conformalized Selective Regression**, **Achieving Instance‑dependent Sample Complexity for CMDP**, **Cost‑Aware Best Arm Identification**, **Partial Rankings of Optimizers**, **Hypergradients Estimation**, **DP Online Learning Lower Bounds** 等集中在 **理论保证、样本/查询复杂度、以及公平/可靠的决策规则**。  
7. **多视图聚类、子集选择与数据一致性**：**Self Supervised Correlation‑based Permutations**, **Label Learning Method Based on Tensor Projection**, **On Distributed Larger‑Than‑Memory Subset Selection**, **DAGnosis**, **UFCE** 等提供 **端到端的多视图表示学习、张量投影、分布式子集抽取、以及基于结构的异常检测与可解释反事实解释**。

下面对每篇论文进行 **核心贡献、方法要点、实验场景** 的逐条解读，并在相同或相近方向的论文后给出 **共性总结与差异点**，帮助非专业读者快速把握技术脉络。

---

## 1. 可解释/拓扑增强的图模型  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|------|----------|----------|------------|
| **[1]** | **GARNN** | 首次在血糖预测任务中引入 **图注意力递归网络**，实现 **端到端的变量重要性解释**（不依赖后置解释器）。 | 将多变量时间序列建模为 **节点‑时间** 的图，使用 **graph attention** 汇聚变量贡献；同时在递归单元中保留时间信息。 | 四个真实糖尿病数据集；相较 12 种基线提升准确率，且能够定位餐后血糖升高的因子（餐食、胰岛素）。 |
| **[8]** | **Graph Diffusion Policy Optimization (GDPO)** | 将 **图扩散模型** 与 **强化学习（RL）** 结合，用 **eager policy gradient** 直接优化 **非微分目标**（如药物活性）。 | 通过**图扩散采样**构造策略，针对目标函数设计 **自定义奖励**；在 RL 中使用 **策略梯度** 而非传统扩散采样。 | 多项图生成基准（药物设计、分子结构），在复杂目标下取得 **SOTA**。 |
| **[13]** | **Boosting Graph Pooling with Persistent Homology** | 把 **持久同调 (Persistent Homology, PH)** 融入 **图池化层**，实现 **全局拓扑不变性** 的信息注入。 | 观察到 **filtration** 与 **cut‑off pooling** 的自然对应，用 PH 的 **持久图** 指导池化的截断阈值；随后在粗化图上进行消息传递。 | 在多个公开图分类数据集上，所有基准池化方法的性能均有 **显著提升**。 |
| **[21]** | **Graph Learning with Distributional Edge Layouts (DEL)** | 提出 **全局采样的边布局**（基于 **Langevin 动力学**、Boltzmann 分布）来生成 **多样化的图拓扑**，提升 GNN 表达能力。 | 先对边的 **能量函数** 进行采样，得到一组 **随机化的布局**；这些布局在后续 GNN 中作为 **附加的邻接信息** 使用。 | 在 7+ 大型图数据集上，与原始 GNN 对比提升 **10%+**，并实现 **SOTA**。 |
| **[18]** | **Graph Learning under Distribution Shifts: Survey** | 系统综述 **图域适应、OOD 学习、持续学习** 三大类别，对 **分布转移的产生原因** 与 **对策** 给出完整 taxonomy。 | 通过 **可观测性** 与 **监督信息量** 划分 6 大场景，列举最新方法并对比实验结果。 | 调研报告，提供 **研究路线图** 与 **未来挑战**（如跨时序、跨图结构的统一框架）。 |
| **[20]** | **On the Generalization Capability of Temporal Graph Learning Algorithms** | 给出 **TGL（Temporal Graph Learning）** 在 **过参数化** 条件下的 **泛化误差** 上界，并提出 **Simplified‑Temporal‑Graph‑Network**。 | 将 **层数 / 步数** 与 **特征‑标签对齐度 (FLA)** 关联，解释记忆式 TGL 的优势；提出 **简化版** 结构，降低复杂度。 | 在真实时序图数据集上验证 **误差更小、性能更佳**。 |

**共性总结**  
- **解释性**：GARNN 通过图注意力直接提供变量重要性；Boosting Graph Pooling 用 PH 解释全局拓扑；DEL 通过全局采样提供 **多模态布局的解释空间**。  
- **拓扑强化**：GDPO、DEL、PH‑pooling 均显式使用 **图结构的全局信息**（必然的拓扑约束或能量分布），提升在 **生成/分类** 两类任务中的表现。  
- **时序因素**：GARNN 与 Temporal Graph Learning 两篇关注 **时间维度的建模**，前者在医学时间序列，后者在动态图结构。  

**差异亮点**  
- **GARNN** 侧重 **解释血糖预测** 的临床可解释性，直接面向 **医护决策**。  
- **GDPO** 则是 **强化学习** 与 **扩散模型** 的跨界创新，解决 **非微分目标** 难题。  
- **PH‑pooling** 与 **DEL** 针对 **模型表达力** 进行提升，但实现方式不同：前者利用 **拓扑不变性** 计算池化阈值，后者通过 **随机化的能量布局** 增强邻接信息。  

---

## 2. 联邦学习：可靠性、异构、个性化与安全  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|------|----------|----------|------------|
| **[4]** | **Watch Your Head: Assembling Projection Heads (APH)** | 揭示 **联邦模型在异构数据上出现的校准失真**（投影头偏置），并提出 **头部集成** 方案提升可靠性。 | 将现有投影头视作 **先验**，随机采样多组初始化参数并在本地进行 **不同学习率的微调**，最后 **平均** 预测。 | 三大联邦基准（FedAvg、FedProx 等）上显著提升 **校准度** 与 **不确定性估计**，计算开销 <30%。 |
| **[11]** | **Federated Contextual Cascading Bandits with Asynchronous Communication and Heterogeneous Users** | 在 **联邦组合式推荐** 场景下引入 **异步通信** 与 **用户异构聚类**，实现 **低通信成本** 的 UCB‑型算法。 | 将用户划分为不超过 J 个潜在聚类，每个聚类独立学习；服务器采用 **异步上报** 的方式更新全局模型。 | 在合成与真实推荐数据上，保留 **同步框架的次线性 regret**，通信量仅 **对数级**。 |
| **[50]** | **FedReview** | 为防止 **恶意客户端的模型投毒**，设计 **审稿机制**：服务器随机挑选审稿客户端对更新进行评价并投票。 | 使用 **局部评估** 与 **多数投票** 决定是否接受更新；可在每轮动态调整审稿比例。 | 多数据集实验显示在 **对抗环境** 中仍能训练出 **高性能全局模型**。 |
| **[47]** | **Personalized Federated Instruction Tuning via Neural Architecture Search (PerFIT)** | 对 **联邦指令微调** 引入 **个人化 NAS**，解决 **数据/资源异构** 与 **个体化需求**。 | 客户端先 **扩展** 全局模型参数空间（新增层），随后 **剪枝** 回到原规模，实现 **个性化架构**；参数聚合采用 **参数‑层级加权**。 | 在多个 LLM 非 IID 场景中，**困惑度下降 23%**，显著提升指令遵循度。 |
| **[5]** | **Foundation Model Transparency Reports** | 虽非联邦学习直接技术，但提供 **透明报告框架**，帮助跨地域监管在 **联邦或分布式模型** 中统一遵循。 | 基于 **100 条透明指标**，对比 **EU AI Act**、**US EO** 等六大政策，提炼 **6 条设计原则**。 | 为 **模型开发者** 建议定期发布 **透明报告**，降低合规成本。 |

**共性总结**  
- **可靠性 / 校准**：AP​H 通过 **多头集成** 消除投影头偏置；FedReview 通过 **审稿投票** 防止投毒，二者都在 **模型输出可信度** 上做改进。  
- **异构与个性化**：异步带宽的 **Cascading Bandits** 与 **PerFIT** 都显式建模 **用户/资源差异**，分别从 **推荐/指令** 两个应用层面出发。  
- **安全防护**：FedReview 与 **AP​H** 在 **防御** 方向互补——前者针对 **恶意更新**，后者针对 **数据异构导致的误校准**。  

**差异亮点**  
- **AP​H** 侧重 **模型内部结构**（投影头）对 **不确定性/校准** 的影响，是 **内部可信度** 的提升。  
- **Fed
