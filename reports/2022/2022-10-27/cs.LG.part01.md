# 2022-10-27 · cs.LG · Part 1/1

> 论文数：44 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑10‑27 cs.LG 研究动态报告**  
（共 44 篇论文，全部基于摘要信息编写）

---

## 一、热点主题概览

| 主题 | 代表性论文（编号） | 关注焦点 |
|------|-------------------|----------|
| **图神经网络（GNN）及其理论、解释、扩展** | 1、12、14、23、25、36、37、43 | 多分辨率图卷积、可解释性、训练动力学、结构化不确定性、图数据增强、跨域联邦学习 |
| **联邦学习 / 隐私保护** | 3、20、35、43 | 联邦图表示学习、特征/Logits 共享、跨模态哈希、基于图的联邦预测 |
| **自监督与对比学习** | 3、13、21、30、31 | 自监督图表示、对抗训练数据增强、稀疏注意力、语言驱动扩散规划、单指数模型学习 |
| **Transformer 与稀疏注意力** | 4、21、30 | 多内容&时序的跨注意力融合、基于 SBM 的稀疏注意力、语言控制的 Diffusion 规划 |
| **量化、低精度、硬件友好** | 5、29、39 | 特征图投影压缩、约束式量化训练、噪声注入正则化 |
| **强化学习 & 自动驾驶仿真** | 16、19、27、30 | 在线多目标测试、基于模型参数的元RL、连续 LQG sim‑to‑real 迁移、语言引导的 Diffusion 规划 |
| **可靠/公平推断 + 隐私** | 28、41 | 同时提供鲁棒性/公平性与同态加密的推断、零-shot 可靠性检测 |
| **知识图谱 / 逻辑查询** | 26、18 | Gamma 分布嵌入实现否定/并集、编辑历史用于类型预测 |
| **统计学习理论 / 近似性** | 6、10、11、14、24、31、42 | 私密等距回归、不可变函数的近似、时空点过程相依、偏差‑方差权衡、单指数模型理论、消失理想的对比归一化 |
| **其他创新** | 2、7、8、9、13、15、17、22、32、33、34、38、40、44 | 轻量手势识别、OOD 水印、Pareto 集预测、少样本压力检测、对抗训练增强、离散 DAG 学习、噪声鲁棒正则、逆向生存解释、特征必要性解释、递归注意力加深、置信近似策略、芯片仿真数据增强、PDE 与深度学习综述 |

---

## 二、代表性工作深度解读

### 1. 图神经网络系列

| 编号 | 论文标题 | 关键贡献 |
|------|----------|----------|
| **1** | *Generalized Laplacian Regularized Framelet Graph Neural Networks* | 提出 **p‑Laplacian 未采样帧图卷积**（pL‑UFG）与其广义版（pL‑fUFG），将 **p‑Laplacian 的非线性光滑特性** 与 **多尺度帧图分解** 结合，实现在 **节点分类** 与 **信号去噪** 上的显著提升。|
| **12** | *Explaining the Explainers in Graph Neural Networks: a Comparative Study* | 系统评测 **10 种解释器** 在 **8 种 GNN 架构** 与 **6 套数据集** 上的表现，首次给出 **为何不同 GNN 可解释性差异** 的实证分析，并提供 **避免解释陷阱的建议**。|
| **14** | *Stochastic Mirror Descent in Average Ensemble Models* | 将 **随机镜像下降（SMD）** 的隐式偏置通过 **镜像势的 Hessian 逆** 引入 **平均集成模型**，推导出对应的 **非线性 PDE**，并在二分类任务上展示 **镜像势对收敛与泛化的调节**。|
| **23** | *Training Graph Neural Networks on Growing Stochastic Graphs* | 通过 **图极限（graphon）** 与 **逐步扩大图规模** 的 “学习转移” 方法，证明可在 **无限大图的极限上** 收敛到 **一阶驻点**，提供了 **大规模 GNN 训练的理论保障**。|
| **25** | *A Graph Is More Than Its Nodes: Towards Structured Uncertainty-Aware Learning on Graphs* | 引入 **edgewise 期望校准误差（ECE）** 与 **agree/disagree ECE**，证明 **结构化不确定性评估** 能补足传统 **节点级误差**，并指出 **考虑全图结构的模型在不确定性估计上更优**。|
| **36** | *GraphMAD: Graph Mixup for Data Augmentation using Data-Driven Convex Clustering* | 首次将 **graphon 投影 + Convex 聚类** 用作 **非线性 mixup**，在潜在空间生成 **数据驱动的混合函数**，显著提升 **图分类** 的泛化能力。|
| **37** | *Beyond Homophily with Graph Echo State Networks* | 将 **Echo State Network（ESN）** 迁移到图上（GESN），在 **低同质性图** 上仍保持 **竞争或更佳的准确率**，且 **训练成本远低于端到端深层 GNN**。|
| **43** | *M3FGM: a node masking and multi-granularity message passing‑based federated graph model for spatial‑temporal data prediction* | 在 **联邦图学习** 中加入 **MaskNode**（模拟离线客户端）和 **Multi‑Granularity Message Passing**（全局+局部感知），解决 **联邦推断离线** 与 **手工图拓扑不准** 两大痛点。|

**共性与趋势**  
- **多尺度/频域处理**（帧图、graphon）正成为提升 **大图表达能力** 的重要手段。  
- **可解释性与不确定性** 研究从 **节点层** 向 **边/全图结构** 扩展，提供更细粒度的可信度评估。  
- **理论分析**（SMD、graphon、PDE）与 **实际系统**（M3FGM、GESN）并行推进，预示 **大规模 GNN 训练** 将出现 **更稳健的收敛框架**。  

---

### 2. 联邦学习与隐私保护

| 编号 | 论文标题 | 关键贡献 |
|------|----------|----------|
| **3** | *Federated Graph Representation Learning using Self‑Supervision* | 在 **跨 silo** 场景下提出 **自监督 + 模型插值** 框架（基于 **BGRL**），解决 **标签稀缺、任务异构** 问题，实现 **6‑11%** 的整体提升，并公开 **Twitch** 与 **Amazon Co‑purchase** 两套真实跨 silo 数据集。|
| **20** | *Exploiting Features and Logits in Heterogeneous Federated Learning* | 通过 **Felo**（特征/Logits 平均）与 **Velo**（服务器条件 VAE）支持 **模型异构** 客户端，显著提升 **非 IID** 环境下的聚合效果。|
| **35** | *Prototype‑Based Layered Federated Cross‑Modal Hashing* | 引入 **原型（prototype）** 进行 **跨模态相似性学习**，并使用 **超网络** 为每个客户端生成 **个性化层权重**，在 **跨模态哈希** 中取得 **SOTA** 表现。|
| **43** | *M3FGM*（已在 GNN 小节出现） | 将 **联邦学习** 与 **分割学习** 结合，实现 **离线推断** 与 **结构自适应**。|

**共性与趋势**  
- **自监督** 已成为 **联邦图学习** 的主要驱动力，以降低对标签的依赖。  
- **特征/Logits 共享** 与 **生成式模型（VAE）** 为 **模型异构** 提供了新思路。  
- 新数据集（**Twitch、Amazon Co‑purchase**）的公开，将推动 **跨地理/跨业务联邦实验** 的可复现性。

---

### 3. 自监督、对抗训练与数据增强

| 编号 | 论文标题 | 关键贡献 |
|------|----------|----------|
| **13** | *Efficient and Effective Augmentation Strategy for Adversarial Training* | 提出 **DAJAT**：在 **对抗训练** 中结合 **简单+复杂 augmentations** 与 **独立 BatchNorm**，并使用 **Jensen‑Shannon 散度** 引导多样性学习，同时引入 **ACAT**（递增 ε、权重平滑）提升 **计算效率**。|
| **21** | *Transformers meet Stochastic Block Models: Attention with Data‑Adaptive Sparsity and Cost* | 为每个 **attention head** 赋予 **SBM 抽样** 的稀疏图遮罩，实现 **线性** 前向/反向成本，并证明在 **期望下** 为 **序列到序列函数的通用近似器**。|
| **30** | *Language Control Diffusion: Efficiently Scaling through Space, Time, and Tasks* | 将 **语言指令** 与 **Diffusion 规划** 结合（LCD），实现 **长时序、宽状态、跨任务** 的高效规划，显著提升 **CALVIN** 基准的成功率与推理速度（3.3‑15x）。|
| **31** | *Learning Single‑Index Models with Shallow Neural Networks* | 通过 **冻结随机偏置的浅层网络**，证明其 **优化路径良好**，并在 **样本复杂度** 与 **泛化** 上匹配 **半参数** 方法的最优界。|
| **42** | *Vanishing Component Analysis with Contrastive Normalization* | 在 **VCA** 中加入 **对比归一化**，让生成的消失理想 **在目标样本上消失、在变换样本上归一**，提升特征辨别能力并提供代数解释。|

**共性与趋势**  
- **对抗训练** 与 **自监督** 正在向 **多模态/多任务** 方向扩展，尤其是 **语言驱动的 Diffusion** 和 **SBM‑稀疏注意力**，帮助突破 **计算瓶颈**。  
- **新型归一化策略**（如 **对比归一化**）正在提升 **无监督特征** 的判别性，为后续 **自监督表示学习** 提供更稳固的数学基础。

---

### 4. 强化学习、仿真‑实境迁移与安全测试

| 编号 | 论文标题 | 关键贡献 |
|------|----------|----------|
| **16** | *Many‑Objective Reinforcement Learning for Online Testing of DNN‑Enabled Systems* | 提出 **MORLOT**：基于 **RL** 与 **多目标搜索** 同时生成 **环境变化序列** 与 **目标覆盖**，在 **CARLA+Transfuser** 系统上显著提升测试效率与覆盖率。|
| **19** | *Meta‑Reinforcement Learning Using Model Parameters* | **RAMP** 采用 **动态模型参数** 作为 **上下文**，在两阶段（学习多环境动力学 → 用参数驱动策略）中实现更快的 **元适应**。|
| **27** | *Provable Sim‑to‑real Transfer in Continuous Domain with Partial Observations* | 在 **LQG** 框架下，设计了 **历史裁剪** 与 **对抗鲁棒训练** 的新算法，给出 **无限时域、部分观测** 的 **Regret 上界**，实现 **sim‑to‑real** 的理论可证性。|
| **30**（已列） | *Language Control Diffusion* | 在 **自动驾驶** 场景的 **长时序规划** 中展示了语言驱动的高效控制，可视为 **RL+生成模型** 的跨领域延伸。|

**共性与趋势**  
- **多目标/多环境** 视角正成为 **在线测试** 与 **元学习** 的核心，强调 **环境可变性** 与 **安全需求** 的同步优化。  
- **理论可证的 sim‑to‑real** 研究（LQG）为 **工业级 RL 部署** 提供了 **严格的性能保障**。

---

### 5. 知识图谱、逻辑查询与编辑历史

| 编号 | 论文标题 | 关键贡献 |
|------|----------|----------|
| **26** | *GammaE: Gamma Embeddings for Logical Queries on Knowledge Graphs* | 使用 **Gamma 分布** 的线性特性对 **否定** 与 **并集** 进行 **闭合、边界明确** 的嵌入，显著提升在三大逻辑查询基准上的 **准确率**。|
| **18** | *Leveraging Wikidata's edit history in knowledge graph refinement tasks* | 构建 **Wikidata 前 100 类的编辑历史 JSON** 数据集，提出两种利用 **编辑时间序列** 的 **类型预测** 方法，实验显示该信息能够提升 **KG 嵌入** 的预测质量。|

**共性与趋势**  
- **概率结构（Gamma、编辑历史）** 正在弥补传统 **嵌入模型** 对 **否定/不确定性** 的不足。  
- **编辑历史** 作为 **社区共识信号** 的利用，开启了 **知识图谱质量提升** 的新方向。

---

### 6. 理论与统计学习新进展

| 编号 | 论文标题 | 关键贡献 |
|------|----------|----------|
| **6** | *Private Isotonic Regression* | 为 **部分序集合** 上的 **DP 等距回归** 给出 **纯 DP** 上界（≈ width·log|X|/n）以及匹配的下界，证明 **除结构外** 无法进一步提升。|
| **10** | *On the Approximation and Complexity of Deep Neural Networks to Invariant Functions* | 证明 **不变函数** 能被 **深度网络** **普遍逼近**；并展示 **复数、CNN、BNN** 等模型在 **多项式参数/迭代** 下可实现 **渐近逼近**。|
| **11** | *Modeling Inter‑Dependence Between Time and Mark in Multivariate Temporal Point Processes* | 引入 **时间‑标记条件依赖**（时间分布受当前标记影响），在 **强度‑free** 与 **强度‑based** 两类模型上均取得 **预测提升**。|
| **14**（已列） | *Stochastic Mirror Descent* | 通过 **镜像势的 Hessian 逆** 把 **SMD** 映射到 **Riemannian 梯度流**，并给出对应 **非线性 PDE**。|
| **24** | *Multi‑task Bias‑Variance Trade‑off Through Functional Constraints* | 在 **多任务学习** 中用 **中心函数约束** 在 **对偶空间** 求解，提出 **随机原始‑对偶** 算法，实现 **任务特定 vs. 统一** 的 **偏差‑方差平衡**。|
| **31**（已列） | *Learning Single‑Index Models with Shallow Neural Networks* | 证明 **浅层网络（冻结偏置）** 在 **单指数模型** 上的 **优化景观良好**，并给出 **接近最优** 的 **样本复杂度**。|
| **42**（已列） | *Vanishing Component Analysis* | 通过 **对比归一化** 强化 **VCA** 的判别能力，并提供 **代数解释**。|

**共性与趋势**  
- **隐私约束**（DP isotonic）与 **不变函数逼近** 的 **复杂度界** 正在形成互补的理论基石。  
- **多任务/多目标** 的 **偏差‑方差** 权衡通过 **功能约束** 获得 **可解释的优化框架**。  
- **时序点过程** 与 **消失理想** 等**概率/代数工具** 为 **时空建模** 提供了新的 **统计建模视角**。

---

## 三、创新方法与技术亮点

1. **p‑Laplacian Framelet 卷积 (1)**：将 **非线性 p‑Laplacian**
