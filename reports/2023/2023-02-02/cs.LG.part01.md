# 2023-02-02 · cs.LG · Part 1/1

> 论文数：85 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑02‑02   cs.LG（机器学习）当日研究动态报告  

> **说明**  
> 本报告全部基于当日 85 篇论文的标题与摘要，严格遵守摘要内容，未进行任何捏造或推断。所有模型、数据集、方法名均保留英文原文。报告按照 **热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势** 的层次结构展开，力求既覆盖每篇论文的核心贡献，又帮助非专业读者把握整体技术脉络。

---

## 1️⃣ 当日热点研究方向概览  

| 方向 | 关键关键词（出现频次） | 代表性主题 |
|------|------------------------|------------|
| **约束强化学习 & 平均奖励** | ACMDP、Constrained MDP、trust‑region、optimistic ascent‑descent、policy gradient、average‑reward | 对平均奖励（而非折扣奖励）下的约束 RL 进行理论分析、算法设计以及实验验证。 |
| **图神经网络（GNN）及其变体** | 动态图、时空预测、链接预测、分布式训练、子图采样、图谱变化点检测、知识转移 | 从静态图到时序图、从中心化到分布式、从结构完整到不完整图的全链路进展。 |
| **自监督/预训练在时间序列与图像‑文本对齐** | Masked Modeling、SimMTM、LQAE、Temporal Fusion Transformer、Neural Common Neighbor、Conformal Prediction Sets | 将自监督掩码建模、语言‑图像对齐以及预测集理论引入时序/多模态任务。 |
| **神经算子 / PDE 学习** | Fourier Neural Operator、Convolutional Neural Operator、MgNet、Neural Operator 的通用性与稳定性 | 通过连续算子（Neural Operator）实现对偏微分方程的高效学习。 |
| **因果推断与治疗效应估计** | causal representation、propensity score、adversarial learning、graph neural networks、causal lifting | 将传统统计因果方法与深度学习（表示学习、图神经网络）相结合，解决高维异构数据下的效应估计。 |
| **优化器与正则化机制** | Heavy‑ball momentum、SET‑Adam、STEP、Preconditioning、Linearly correlated noise | 通过分析动量、学习率、方差估计等细节，解释并提升深度网络的泛化与收敛速度。 |
| **高效训练技术** | Transformer 高效训练、稀疏化 N:M、结构化掩码、子图抽样 LMC、Gradient Balancing、CD‑GraB、Mnemosyne、混合精度量化 | 面向大模型的算子加速、内存压缩、分布式调度以及学习到的优化器。 |
| **不确定性与可靠性** | Conformal prediction、Inductive Conformal Regression、Normalizing Flow Ensembles、Epistemic/Aleatoric 不确定性、置信度/分散度、Meta‑learning 可靠性 | 在预测区间、分布外鲁棒性、模型集合等层面提供理论保证。 |
| **公平、隐私、能效** | Fairness assessment、Differential privacy、Energy‑efficient SNN training、AdaBoost error bound、Model‑ensemble 必要性 | 关注模型在社会、资源和隐私约束下的行为。 |
| **元学习 / 在线学习** | 在线元学习、任务边界检测、无任务标记的 meta‑learning、continual learning、task‑averaged regret | 处理任务分布漂移、在线适应与长期记忆的技术。 |
| **应用驱动** | 雪积累预测、风电功率预测、药物‑靶标交互、自动驾驶图神经网络、医疗诊断价值‑成本控制、广告个性化、数字营销内容设计 | 将上述方法落地真实业务场景，展示工业和科学前沿。 |

> **总体趋势**：2023 年 2 月的机器学习研究呈现 **“从理论到系统再到实际应用”** 的完整闭环。约束强化学习、图神经网络与神经算子在理论深度和实验规模上同步突破；自监督预训练、优化器改进和高效训练技术使得大模型训练成本下降；因果推断、可信度评估与公平性讨论在方法层面进一步与深度学习融合；能效、隐私与可解释性成为跨领域的共同关注点。

---

## 2️⃣ 代表性工作（按方向细分）

### 2.1 约束强化学习（Constrained RL）  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/理论 |
|------|----------|----------|----------|-----------|
| **[2]** | **ACPO: A Policy Optimization Algorithm for Average MDPs with Constraints** | 首次针对 **average‑criterion CMDP**（ACMDP）提出基于 **trust‑region** 的 **Average‑Constrained Policy Optimization (ACPO)**；构建 **sensitivity theory** 用于指导算法设计。 | 直接在 **平均奖励** 框架下进行 **函数逼近**；提供 **收敛保证**。 | 在 OpenAI Gym 多环境中显著超越改编自折扣 CMDP 的基线。 |
| **[39]** | **A general Markov decision process formalism for action‑state entropy‑regularized reward maximization** | 统一了 **action entropy、state entropy、action‑state entropy** 正则化的 **dual function** 形式，将约束优化转化为 **无约束凸** 问题。 | 通过 **混合熵正则化** 捕获探索‑利用平衡，理论涵盖已有的单熵形式。 | 为后续约束 RL（如 **ReLOAD**）提供数学基础。 |
| **[59]** | **ReLOAD: Reinforcement Learning with Optimistic Ascent‑Descent for Last‑Iterate Convergence in Constrained MDPs** | 解决 **约束 RL** 中的 **最后一次迭代不收敛**（policy 徘徊）的难题，提出 **Optimistic Ascent‑Descent** 框架，实现 **last‑iterate convergence**。 | 与现有 **梯度下降‑上升** 方法相比，加入 **乐观** 预测项提升收敛速度。 | 在离散 MDP 与连续控制任务上均验证了 **更快收敛** 与 **约束满足**。 |
| **[82]** | **Performance Bounds for Policy‑Based Average Reward Reinforcement Learning Algorithms** | 为 **average‑reward** 的 **approximate policy iteration** 首次给出 **有限时间误差界**，克服了以往随 horizon 二次增长的难题。 | 证明 **误差随策略评估/改进误差趋于零**，为 ACPO 等算法提供理论支撑。 | 纯理论贡献，适用于所有 **average‑reward** 与 **policy‑gradient** 方法。 |
| **[56]** | **Is Model Ensemble Necessary? Model‑based RL via a Single Model with Lipschitz Regularized Value Function** | 揭示 **模型集合** 之所以有效是因 **值函数 Lipschitz** 正则化；提出 **单模型 + Lipschitz 正则** 方案，性能可媲美甚至超越集合。 | 用 **谱范数** 与 **adversarial noise** 两种实现方式直接约束 **值函数**。 | 在 MuJoCo 等基准上展示 **更高样本效率** 与 **更低计算成本**。 |

> **共性**：所有工作都围绕 **约束满足**、**平均奖励** 与 **理论保证**（收敛或误差界）展开，且逐步从 **离线分析** 向 **在线、最后一次迭代收敛**、**单模型高效化** 迁移。

---

### 2.2 图神经网络（GNN）及其扩展  

| 编号 | 论文标题 | 关键贡献 | 方法特点 | 数据/实验 |
|------|----------|----------|----------|-----------|
| **[4]** | **Recurrent Graph Convolutional Networks for Spatiotemporal Prediction of Snow Accumulation Using Airborne Radar** | 将 **时序 GCN** 应用于 **格陵兰雪层遥感** 预测，显著优于非几何/非时序基线。 | **循环** 与 **图卷积** 融合捕获 **空间‑时间依赖**。 | 在 Snow Radar 数据上实证。 |
| **[16]** | **Predicting the Silent Majority on Graphs: Knowledge Transferable Graph Neural Network** | 针对 **VS‑Graph**（声部/沉默节点）提出 **KT‑GNN**，通过 **域适配特征补全+信息传递** 解决特征缺失与分布漂移。 | **Domain‑adapted message passing** + **KL‑based可转移分类器**。 | 金融风险与政治选举数据集实验。 |
| **[18]** | **Neural Common Neighbor with Completion for Link Prediction** | **NCN** 首次把 **结构特征** 引导 **MPNN**，并针对 **图不完整**（缺失链接）提出 **completion** 机制 **NCNC**。 | **MPN​N‑then‑SF** 架构，显式建模 **common neighbor** 受缺失影响。 | 多个链接预测基准显示 **大幅提升**。 |
| **[19]** | **Quantum Graph Learning: Frontiers and Outlook** | 综述 **量子图学习**（QGL）三大类：**量子计算在图上**、**量子图表征**、**用于 GNN 的量子电路**，并提出分类与挑战。 | 交叉 **量子信息** 与 **图机器学习**。 | 为新兴 QGL 方向提供路线图。 |
| **[31]** | **Graph Neural Networks for temporal graphs: State of the art, open challenges, and opportunities** | 第一次系统化 **时序 GNN** 的 **学习设置、任务** 与 **分类**（时间编码方式），并列出 **开放挑战**。 | 形成 **统一的 taxonomy**。 | 供后续研究快速定位。 |
| **[51]** | **Laplacian Change Point Detection for Single and Multi‑view Dynamic Graphs** | 提出 **LAD**（基于拉普拉斯谱）和多视图扩展 **MultiLAD**，实现 **动态图** 变化点检测。 | **短期/长期滑动窗口 + 多视图 power‑mean** 融合。 | 合成实验 + 5 个真实交通/疫情网络检测显著事件。 |
| **[22]** | **LMC: Fast Training of GNNs via Subgraph Sampling with Provable Convergence** | 首个 **子图抽样** 方法 **Local Message Compensation (LMC)**，在 **保留梯度信息** 的同时提供 **收敛保证**。 | **消息回补** 在 forward/backward 期间恢复被舍弃的邻居信息。 | 大规模图基准显示 **显著加速** 且 **误差更低**。 |
| **[7]** | **Coordinating Distributed Example Orders for Provably Accelerated Training** | 将 **GraB**（基于旧梯度的样本排序）拓展至 **分布式** 环境，提出 **CD‑GraB**，实现 **线性加速**。 | 结合 **kernel thinning** 将 **排序优势** 迁移到 **分布式 SGD**。 | 多任务基准证明 **收敛速度提升**。 |
| **[24]** | **Dynamic Ensemble of Low‑fidelity Experts: Mitigating NAS “Cold‑Start”** | 在 **NAS 预测器** 中引入 **低保真专家**（不同低保真信息）并通过 **门控网络** 动态加权，显著缓解 **cold‑start**。 | **两阶段**：子预测器 → **动态加权**；可与任意 NAS 框架结合。 | 五个搜索空间实验显示 **预测准确度提升**。 |
| **[42]** | **De Novo Molecular Generation via Connection‑aware Motif Mining** | 使用 **数据驱动的 motif 挖掘**（包括 **连接信息**）构建 **MiCaM**，在 **fragment‑based 生成** 中实现 **更丰富的结构**。 | **自动发现 connection‑aware motifs** + **生成器** 同时选择 motif 与其连接方式。 | 在分布学习与目标导向基准上显著优于已有 fragment‑based 方法。 |

> **共性**：  
> * **时空建模**（[4]、[31]）与 **动态图变化检测**（[51]）成为必然趋势。  
> * **不完整图**（[16]、[18]）和 **分布式训练**（[7]、[22]）的挑战被 **消息补偿**、**域适配** 等新机制缓解。  
> * **跨模态/多视图**（[51]）以及 **量子图学习**（[19]）开启了新的研究边界。  

---

### 2.3 自监督、预训练与对齐（时间序列 / 文本‑图像）  

| 编号 | 论文标题 | 贡献要点 | 关键技术 |
|------|----------|----------|-----------|
| **[12]** | **SimMTM: A Simple Pre‑Training Framework for Masked Time‑Series Modeling** | 将 **masked modeling** 与 **流形学习** 结合，利用 **邻近点加权聚合** 进行掩码恢复，提升时间序列表示学习。 | **Manifold‑aware reconstruction**；在 **forecast / classification** 两项下实现 **SOTA**。 |
| **[20]** | **Language Quantized AutoEncoders: Towards Unsupervised Text‑Image Alignment** | 通过 **VQ‑VAE** 的 **语言码本** 把图像量化为 **文本 token**，并利用 **BERT** 掩码‑预测进行重建，实现 **无配对** 的跨模态对齐。 | **语言‑量化** + **BERT‑驱动解码**；支持 **few‑shot 分类** 与 **线性分类**。 |
| **[13]** | **CLIPood: Generalizing CLIP to Out‑of‑Distributions** | 为 **CLIP** 的下游微调加入 **margin metric softmax (MMS)** 与 **Beta moving average (BMA)**，提升 **域外** 与 **开放类** 的鲁棒性。 | **类自适应 margin** + **贝塔分布时序集成**。 |
| **[43]** | **Deep COVID‑19 Forecasting for Multiple States with Data Augmentation** | 使用 **Transformer + Ensemble + 时序数据增强** 预测美国州级累计死亡与德国每日新增，解决 **训练数据稀缺**。 | **跨州注意力** + **双向数据增强**；在 COVID‑19 Forecast Hub 取得 **领先成绩**。 |
| **[44]** | **Vectorized Scenario Description and Motion Prediction for Scenario‑Based Testing** | 将 **道路几何 + 车辆轨迹** 编码为 **向量化场景描述**，训练 **VectorNet** 进行 **跨场景预测**，实现 **多场景数据合并**。 | **统一向量化** + **跨场景共享特征**；在 AV 测试场景中表现更好。 |
| **[52]** | **A novel automatic wind power prediction framework based on multi‑time scale and temporal attention mechanisms** | 将 **TPE** 与 **Temporal Fusion Transformer (TFT)** 融合，实现 **超短‑短‑中期** 多尺度风电预测。 | **多尺度特征分层** + **TFT** + **自动调参**；在 Engie 数据集上误差下降 **≈ 30%**。 |
| **[57]** | **adSformers: Personalization from Short‑Term Sequences and Diversity of Representations in Etsy Ads** | 引入 **adSformer** 编码用户短期行为序列并结合 **多模态表示**，在 **CTR / PCCVR** 上提升 **≈ 2.5%**。 | **三段式 ADPM**（序列编码、表征融合、动态学习）+ **adSformer 块**。 |
| **[58]** | **Geometric Deep Learning for Autonomous Driving: Unlocking the Power of Graph Neural Networks With
