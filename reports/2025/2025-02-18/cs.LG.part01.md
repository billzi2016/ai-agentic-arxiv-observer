# 2025-02-18 · cs.LG · Part 1/1

> 论文数：105 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2025‑02‑18 cs.LG 每日研究动态报告  
**数据来源**：当日 arXiv cs.LG 版块（共 105 篇论文）  
**编写者**：arXiv 学术舆情分析师  

> 本报告在严格依据每篇摘要的前提下，对所有工作进行归类、提炼核心贡献，并给出面向非专业读者的科普式解释。所有模型、数据集、方法名均保留原英文表记，未出现的内容一概不做推断。

---

## 1️⃣ 当日热点概览

| 方向 | 代表性论文（编号） | 核心新意 |
|------|-------------------|----------|
| 安全/约束离线强化学习 | 1, 27, 20, 30 | **Diffusion‑Regularized** 约束离线 RL、图‑强化学习在航空调度、时间窗口的交易模型、**Optimal‑Transport‑guided Diffusion Policy** 让 RL 与离线模仿学习平滑融合。 |
| 图学习与不完整/不确定图结构 | 3, 26, 28, 53, 88, 95 | 完整 **Incomplete Graph Learning** 调查、**Mode Connectivity** 在 GNN 中的非线性路径、**Uncertainty‑aware GSL**、**HyperGCL** 多模态超图对比学习、无标签 **图欺诈检测**（HUGE）。 |
| 大语言模型（LLM）效率与对齐 | 6, 23, 71, 73, 74, 78, 81, 104 | **SparAMX** 利用 Intel AMX 与稀疏化加速解码、**HEADINFER** 细粒度 KV‑Cache 分离、**BaKlaVa** KV‑Cache 预算分配、**PTQ** 系列量化基准、**MoBA** 长上下文稀疏注意、**Pruning‑as‑Defense** 降低记忆泄漏。 |
| 生成模型与扩散/流匹配 | 30, 57, 58, 59, 89, 91, 92 | **OTPR** 通过最优传输 fine‑tune 扩散策略、**FlowER** 电子流匹配保证质量守恒、**RG‑VFM** 流匹配在黎曼流形上、**Value Gradient Sampler** 用 RL 学价值函数驱动采样、**最小‑最大熵** 生成框架。 |
| 监督/半监督与少样本学习 | 7, 24, 41, 50, 67, 105 | **UniMatch** 多层次匹配的药物发现、**ZeroMatch** 零‑shot伪标签 + 蒸馏、**PPGF** 概率模式‑驱动的时间序列、**ELF** 在线自适应微调、**Alternating Regret** 新 OCO 结果、**MaxSup** 解决标签平滑导致的表征坍塌。 |
| 理论‑计算‑统计趋势 | 2, 8, 16, 19, 22, 31, 53, 68, 90 | **Wiener‑Space Cubature** 替代蒙特卡罗训练 SDE、**Next‑Token Prediction** 错误放大理论、**Transformer 过度拟合** 错误界、**Alternating Regret** OCO 低维上界、**Decision Swap Regret** 泛化到非线性损失、**Private Linear Regression** 复杂度由 L₁ 伴随矩阵决定、**早停** 在过参 logistic 回归中的统计优势。 |
| 应用层（药物、材料、系统） | 11, 21, 38, 43, 44, 45, 48, 55, 61, 70, 83, 84, 94 | **MotifBench** 蛋白质“基序‑支架”基准、**GNNFF 稳定化**、**一位压缩感知**、**ExLLM** 经验增强的分子优化、**中间层 OOD** 检测、**CF‑CLOT** 因果公平检验、**GSQ‑Tuning** 整数化微调、**Cramér‑Rao 正则化**、**Fragility Index** 评估高置信错误、**合成用户** 健康教练、**Conformer 质量** 对分子表征的影响、**两票招聘** 对 LLM 操作的公平性、**EMG‑手部假肢** 上下文感知控制。 |
| 数据、基准、工具链 | 3, 12, 14, 34, 35, 36, 52, 63, 66, 86, 96, 98, 100 | 完整 **Incomplete‑graph‑learning** 调研、**LocalEscaper** 大规模 TSP 框架、**GPU 记忆检查点** 动态规划、**对称群学习** 小模型推广、**MGVGA** 与 **CircuitAR** 电路表示与生成、**QUIC‑Domain‑Pretrain** 统一流量嵌入、**Boruta+LIME** 基因特征筛选、**超出稳定性特征学习**、**RF‑AE** 有监督可解释可伸缩可视化、**VUS** 与 **AUC‑Based** 时序异常度量、**K‑Paths** 跨模型药物路径检索、**MissTSM** 无插值时间序列。 |

> **总结**：本日的论文集中体现了四大宏观趋势  
> 1. **安全约束与离线 RL** 通过生成模型、图结构或最优传输提升安全性与可解释性；  
> 2. **图学习向不完整、非对称、带不确定性的方向深化**，并伴随大量可复用基准；  
> 3. **LLM 计算成本与内存瓶颈** 成为硬件‑算法协同创新的主战场；  
> 4. **理论层面的计算‑统计‑隐私*** 与 **对齐/公平** 的新度量、算法在逐渐形成系统化框架。  

下面按主题展开细节。

---

## 2️⃣ 安全约束与离线强化学习

| 论文 | 核心贡献 | 方法关键点 | 任务/实验 |
|------|----------|-----------|-----------|
| **1. Don’t Trade‑Off Safety: Diffusion Regularization for Constrained Offline RL** (DRCORL) | 首次把 **Diffusion Model** 用于离线数据的 **行为策略建模**，随后通过 **梯度操控** 同时优化回报与约束 | 1. 训练扩散模型捕获离线行为分布；2. 通过简化策略实现快速推理；3. 采用梯度投影实现安全约束的 “软” 调整。 | 机器人学习任务（如抓取、导航），在 **成本上限** 与 **奖励** 两方面均优于现有安全离线 RL 方法，且在相同超参数下效果更稳健。 |
| **27. A Graph‑Enhanced Deep‑Reinforcement Learning Framework for the Aircraft Landing Problem** | 将 **GNN** 编码航空器时空关系，结合 **Actor‑Critic** 多目标优化，实现在 **1 秒** 内完成调度 | 1. 图结构表示航班之间的时间/空间依赖；2. 专用 Actor‑Critic 处理跑道平衡与安全约束；3. 与 MIP、FCFS 对比，显著降低计算时间与提升跑道吞吐量。 | 真实航空调度基准（标准 ALP 数据集），实现 **99.95 %** 计算时间缩减、**38 %** 跑道通量提升。 |
| **20. Finding Optimal Trading History in Reinforcement Learning for Stock Market Trading** | 把 **卷积窗口** 视作可调超参数，系统研究 **观察窗口长度** 对 **CNN‑Policy** 的影响 | 1. 两种特征排列（按公司 vs 按属性）对比；2. 从 2 周到 12 周逐步扩大时间窗；3. 通过实验验证窗口长度与特征组织的交互作用。 | 在两套包含 30 只道琼斯成分股的股票数据集上，提出的窗口‑特征组合显著超过行业基准 **Global X Guru**。 |
| **30. Score‑Based Diffusion Policy Compatible with Reinforcement Learning via Optimal Transport** (OTPR) | 将 **Diffusion Policy** 与 **RL** 通过 **Optimal Transport** 框架融合，以 **Q‑函数** 为代价函数进行 “细粒度” 微调 | 1. 视扩散采样为 OT 映射；2. 引入 **masked OT** 引导关键状态‑动作匹配；3. 兼容性重采样提升训练稳定性。 | 三个模拟任务（稀疏奖励、连续控制）显示 OTPR 在鲁棒性与最终回报上超过现有离散/连续扩散或行为克隆方法。 |
| **31. Multi‑Step Alignment as Markov Games: Optimistic Online Gradient Descent** (OMPO) | 把 **RLHF** 拓展为 **多步常数和游戏**，使用 **Optimistic Online Mirror Descent** 直接在多轮对话中求 Nash‑均衡 | 1. 将人类偏好建模为常数和对抗博弈；2. 证明 **ε‑近似 Nash** 收敛率为 **O(ε⁻¹)**；3. 在多轮对话与数学推理数据集上验证。 | 与 DPO 等基准对比，OMPO 在保持偏好匹配的同时显著提升多轮一致性。 |

**科普解释**：  
- **离线 RL**：模型只能从已有的数据学习，不能在真实环境中尝试错误。  
- **Diffusion**：一种把数据视作噪声逐步去噪的生成技术，可用来“逆向模仿”人类历史行为。  
- **约束**：比如机器人不能碰撞、航班不能冲突，这些是安全底线，需要在优化回报时强制满足。  

---

## 3️⃣ 图学习、模式缺失与不确定性

| 论文 | 新颖点 | 方法/技术 | 实验/基准 |
|------|-------|-----------|-----------|
| **3. Incomplete Graph Learning: A Comprehensive Survey** | 首次系统化 **属性‑缺失、结构‑缺失、混合缺失** 三大类不完整图的研究，提供概念、数据集、评估指标的完整清单 | 1. 完备定义与术语；2. 分类汇总 50+ 方法；3. 开源 **GitHub** 资源库跟踪最新工作。 | 综述性质，覆盖 GNN、图卷积、半监督等主流技术。 |
| **26. Unveiling Mode Connectivity in Graph Neural Networks** | 揭示 GNN 的 **非线性模式连通性** 与传统网络显著不同，指出 **图结构同质性（homophily）** 是决定连通性的关键因子 | 1. 用线性/非线性插值探索 loss landscape；2. 通过 **loss barrier** 与 **generalization bound** 建立理论联系。 | 在多种公开图数据（Cora、PubMed、OGB）上实验，发现高同质图易出现低 barrier 连通路径。 |
| **28. Uncertainty‑aware Graph Structure Learning** (UnGSL) | 将 **节点信息不确定度** 融入 **图结构学习**，实现 **方向性边权** 动态衰减 | 1. 估计每个节点的 posterior uncertainty；2. 依据不确定度调节 **有向** 边的权重；3. 插件式可叠加到任意 GSL 方法上。 | 在六个代表性 GSL 基线上，一致提高 1‑5 % Acc，计算开销几乎不变。 |
| **88. HyperGCL: Multi‑Modal Graph Contrastive Learning via Learnable Hypergraph Views** | 引入 **超图视图** 进行 **多模态对比学习**，并通过 **可学习拓扑增强** 自动抑制噪声边 | 1
