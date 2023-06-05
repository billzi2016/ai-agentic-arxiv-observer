# 2023-05-31 · cs.LG · Part 1/1

> 论文数：107 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑05‑31 cs.LG（机器学习）每日研究动态报告  

**总览**  
当日 cs.LG 版块共收录 **107 篇** 论文，涵盖理论分析、算法创新、系统实现以及跨学科应用。通过主题归类，可发现以下 **六大热点方向**：

| 序号 | 热点方向 | 涉及篇数（约） | 代表性工作 |
|------|----------|----------------|------------|
| 1 | **理论基础与优化分析** | 15 | “Label Embedding via Low‑Coherence Matrices”、 “Mildly Overparameterized ReLU Networks Have a Favorable Loss Landscape”、 “Necessary and Sufficient Conditions for Optimal Decision Trees using Dynamic Programming” |
| 2 | **图机器学习（GNN、图表示）** | 22 | “Graph Entropy Minimization for Semi‑supervised Node Classification”、 “Local Fragments, Global Gains: Subgraph Counting using Graph Neural Networks”、 “Harnessing Explanations: LLM‑to‑LM Interpreter for Enhanced Text‑Attributed Graph Representation Learning” |
| 3 | **强化学习与决策规划** | 14 | “Accelerating Reinforcement Learning with Value‑Conditional State Entropy Exploration”、 “Offline Meta Reinforcement Learning with In‑Distribution Online Adaptation”、 “Representation‑Driven Reinforcement Learning” |
| 4 | **扩散模型及其安全/效率** | 12 | “Label‑Retrieval‑Augmented Diffusion Models for Learning from Noisy Labels”、 “Spontaneous Symmetry Breaking in Generative Diffusion Models”、 “Tree‑Ring Watermarking” |
| 5 | **公平性、偏差与可解释性** | 13 | “Doubly Constrained Fair Clustering”、 “Signal is Harder Than Bias: Debiasing with Focal Loss”、 “Human‑Aligned Calibration for AI‑Assisted Decision Making” |
| 6 | **联邦学习、隐私与鲁棒性** | 10 | “Adaptive Self‑Distillation for Minimizing Client Drift in Heterogeneous Federated Learning”、 “Adversarial Client Unavailability”、 “Surrogate Model Extension (SME): A Fast and Accurate Weight Update Attack on Federated Learning” |

以下将 **按主题** 逐篇概述核心贡献、技术亮点、实验设置与潜在影响，力求让 **非专业读者** 也能把握每篇工作的要点。

---

## 1. 理论基础与优化分析  

| 编号 | 题目 | 关键贡献与方法 | 适用场景 |
|------|------|----------------|----------|
| **[1]** | **Label Embedding via Low‑Coherence Matrices** | - 将极端多类（$C$ 极大）分类问题映射到标签向量空间；<br>- 给出 **excess risk** 上界，揭示 **coherence**（嵌入矩阵列间相似度）在 **计算效率 vs 统计效能** 之间的权衡；<br>- 在 **Massart 噪声** 条件下证明低 coherence 能消除统计惩罚；<br>- 提出一个 **可并行、可扩展** 的简单算法并在大规模数据上验证。 | 极端分类、零样本学习、资源受限的在线系统 |
| **[6]** | **Mildly Overparameterized ReLU Networks Have a Favorable Loss Landscape** | - 对 **浅层/深层** ReLU 网络在 **平方误差** 下的激活模式进行计数与体积分析；<br>- 证明大多数激活模式对应 **无坏局部极小值** 的参数子空间；<br>- 在 1‑维输入情况下，展示 **高维全局最小集合** 与 **缺陷 Jacobian** 的相位转变；<br>- 实验验证 **over‑parameterization** 阈值导致 Jacobian 从满秩到秩亏的转变。 | 理解深层网络训练的几何特性，为网络宽度/深度的设计提供理论依据 |
| **[12]** | **Replicability in Reinforcement Learning** | - 将 **可复制性**（同一随机种子、不同抽样）形式化为 **$\rho$‑可复制** 的 RL 算法；<br>- 在 **折扣 MDP**（生成模型）上给出 **$\widetilde O(N^3 /((1-\gamma)^5 \varepsilon^2 \rho^2))$** 的样本/时间复杂度；<br>- 对 **确定性算法** 给出匹配的下界；<br>- 引入 **TV 不可区分** 与 **近似可复制** 的概念，分别得到更优的 **$N^2$** 与 **$N$** 级别的复杂度（代价是指数时间或放宽误差度量）。 | 促进 RL 实验可重复，尤其在大规模模拟/真实系统中 | 
| **[14]** | **Causal Discovery with Latent Confounders Based on Higher‑Order Cumulants** | - 对 **One‑Latent‑Component (OLC)** 结构提供 **闭式解**（基于高阶累积量），摆脱传统 OICA 的迭代、局部最优问题；<br>- 给出 **OLC 条件检验** 用于识别潜在变量并推断因果序；<br>- 通过 **迭代剔除** 将方法扩展到 **Multi‑Latent‑Component** 场景，最终得到 **渐近正确** 的因果图学习算法。 | 适用于存在隐藏混杂因素的经济、基因调控等领域 |
| **[15]** | **Towards Omni‑generalizable Neural Methods for Vehicle Routing Problems** | - 建立 **meta‑learning** 框架，使模型在 **规模（节点数）** 与 **分布** 两维上均可快速适应；<br>- 提出 **近似方法** 降低元学习的训练成本；<br>- 在 **TSP** 与 **CVRP** 的合成与基准数据上显著提升跨任务迁移性能。 | 物流、配送、无人机路径规划等需要 **快速适配新规模** 的场景 |
| **[16]** | **Active causal structure learning with advice** | - 引入 **advice**（先验 DAG）概念；在 **主动干预** 场景下设计 **自适应搜索算法**，其 **干预代价** 与 **验证代价** 的比值上界为 **$O(\max\{1,\log\psi\})$**，其中 $\psi$ 为建议图与真实图的距离；<br>- 与无建议的最优上界相匹配，表明在 **良好建议** 时可显著降低实验成本。 | 实验科学、医疗因果推断等需要控制干预次数的领域 |
| **[29]** | **Constant or logarithmic regret in asynchronous multiplayer bandits** | - 将 **异步多玩家** 环境的 **UCB** 自然扩展证明 **$O(\sqrt{T\log T})$** 的最小化 **regret**；<br>- 提出 **Cautious Greedy**，在 **每臂至少被一名玩家占用** 的情形下实现 **常数**（instance‑dependent） regret；<br>- 给出匹配的 **下界**，证明该算法在数据依赖项上最优。 | 认知无线电、IoT 资源竞争等异步决策场景 |
| **[31]** | **Necessary and Sufficient Conditions for Optimal Decision Trees using Dynamic Programming** | - 系统化 **可分解目标** 与 **子树约束** 的条件；<br>- 将已有的 **DP** 方法统一到 **“可分离目标 + 约束”** 框架；<br>- 在五个真实业务数据集上显示 **比通用 MILP 求解器更高的可扩展性**。 | 解释性模型、业务规则抽取、自动化决策树学习 |
| **[34]** | **Learning Representations without Compositional Assumptions** | - 用 **图结构** 描述 **特征集合之间的依赖**，学习 **可学习的边权**；<br>- 提出 **LEGATO**（层次图自编码器），在 **latent graph** 上聚合多视图信息，自动捕获 **局部/全局** 表征；<br>- 在多视图表格数据上实现 **显著的下游任务提升**。 | 多源传感器数据、异构特征融合 |
| **[35]** | **Unbalanced Low‑rank Optimal Transport Solvers** | - 将 **低秩 OT** 与 **unbalanced OT** 两大流派合并，提出 **自定义算法** 同时支持 **Fused‑Gromov‑Wasserstein**；<br>- 在 **空间转录组** 匹配任务上显著提升 **计算速度** 与 **鲁棒性**。 | 大规模跨模态匹配、生物信息学 |
| **[41]** | **A Bayesian Approach To Analysing Training Data Attribution In Deep Learning** | - 把 **TDA** 视为 **后验随机变量**，用 **贝叶斯视角** 分解噪声来源（模型初始化、SGD 批次）；<br>- 发现 **噪声主导** 导致大多数 TDA 估计不可靠，仅在 **噪声‑独立** 的样本对上可信；<br>- 提供 **实验验证** 与 **代码**。 | 深度模型解释、模型调试 |
| **[45]** | **Spectral Harmonics: Bridging Spectral Embedding and Matrix Completion in Self‑Supervised Learning** | - 通过 **拉普拉斯算子** 将 **SSL 增强** 与 **低秩矩阵补全** 关联，给出 **收敛分析** 与 **下游性能影响因素**（谱模数等）。 | 理论解释 SSL，指导 loss 设计 |
| **[47]** | **Relaxing the Additivity Constraints in Decentralized No‑Regret High‑Dimensional Bayesian Optimization** | - 在 **分布式 BO** 中去掉对 **加性结构** 的强假设，提出 **DuMBO**，实现 **无额外收敛损失** 的 **acquisition 最大化**；<br>- 在高维合成函数上表现优于现有 **Add‑BO** 方法。 | 超参数搜索、跨平台实验设计 |
| **[55]** | **Representation Equivalent Neural Operators: a Framework for Alias‑free Operator Learning** | - 定义 **操作别名（operator aliasing）**，系统分析 **FNO、DeepONet、Fourier Neural Operator** 等在 **离散化** 时的误差来源；<br>- 给出 **非别名化** 的设计原则，为 **连续算子学习** 提供 **理论指南**。 | PDE 求解、科学计算 |
| **[70]** | **A Study of Bayesian Neural Network Surrogates for Bayesian Optimization** | - 系统评估 **BNN**（HMC、深度核学习、Laplace、Deep Ensembles、无限宽等）在 **BO** 中的表现；<br>- 发现 **HMC** 在全随机 BNN 中最可靠，**深度核学习** 与 **无限宽 BNN** 在高维、非平稳任务上尤为突出。 | 自动化实验、黑盒函数优化 |
| **[71]** | **Tree‑Ring Watermarks** | - 将 **水印** 融入 **扩散模型的初始噪声**，使用 **Fourier‑环形模式** 保证对 **卷积、裁剪、旋转等** 的不变性；<br>- 通过逆扩散恢复噪声并检测水印，几乎不影响 **FID**，实现 **隐蔽、鲁棒** 的版权追踪。 | 生成式 AI 版权保护、模型监管 |
| **[73]** | **Let's Verify Step by Step** | - 对 **过程监督（step‑level）** 与 **结果监督（outcome）** 进行大规模对比；<br>- 在 **MATH** 数据集上，过程监督提升 **解题成功率至 78%**，并证明 **主动学习** 能进一步降低标注成本。 | 训练可解释、可靠的大模型 |
| **[86]** | **Auto‑Differentiation of Relational Computations for Very Large Scale Machine Learning** | - 将 **自动微分** 与 **关系代数** 结合，展示在 **SQL‑like 引擎** 中实现的大规模梯度计算可直接竞争专用分布式 ML 框架；<br>- 实验覆盖 **亿级记录** 的逻辑回归、矩阵分解等任务。 | 大数据机器学习、数据湖计算 |
| **[87]** | **Optimal Sets and Solution Paths of ReLU Networks** | - 把非凸 **ReLU** 训练等价转化为 **凸** 参数化；证明 **全局最优解** 构成 **多面体集合**；<br>- 推导 **最小网络** 的 **剪枝算法**、**正则化路径连续性** 与 **灵敏度** 分析。 | 网络压缩、可解释性理论 |
| **[89]** | **Mechanic: A Learning Rate Tuner** | - 提出 **Mechanic**，自动调节任何优化器的 **学习率缩放因子**，基于 **在线凸优化** 理论；<br>- 在 **大规模 transformer**、**不同 batch size** 下表现接近或优于手工调参。 | 实际训练工程，降低调参成本 |

**趋势解读**  
- **可解释/可复制性** 成为核心关注：从 **RL 可复制性**、**贝叶斯 TDA**、**过程监督** 到 **实验可重复** 的 **系统级评估**（如 **Mechanic**），凸显社区对 **实验可靠性** 的需求。  
- **几何/拓扑视角**（Loss Landscape、ReLU 多面体、Operator Alias）提供 **理论驱动的模型设计**，
