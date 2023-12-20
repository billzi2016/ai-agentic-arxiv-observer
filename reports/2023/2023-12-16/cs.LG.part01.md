# 2023-12-16 · cs.LG · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑12‑16 cs.LG 每日研究动态报告**  
（共 45 篇论文，约 7 千字，力求覆盖每篇工作核心贡献，兼顾非专业读者的可读性）

---

## Ⅰ. 当日热点研究方向概览

| 序号 | 方向 | 代表性论文（标题） |
|------|------|-------------------|
| 1 | **神经算子（Neural Operator）在 PDE、控制与生成中的跨界应用** | Operator‑learning‑inspired Modeling of Neural ODEs；Neural Operators for Boundary Stabilization of Stop‑and‑go Traffic；CoCoGen（物理约束的 score‑based 生成） |
| 2 | **强化学习（RL）安全、鲁棒、可解释及公平** | Active Reinforcement Learning for Robust Building Control；Imitate the Good and Avoid the Bad（增量安全 RL）；Certified Minimax Unlearning（对抗性撤销）等 |
| 3 | **图神经网络 & 图对比学习的结构化创新** | Inductive Link Prediction in Knowledge Graphs using Path‑based Neural Networks；Rethinking Dimensional Rationale in Graph Contrastive Learning；Degree‑based Stratification of Nodes in GNNs |
| 4 | **联邦学习（FL）在噪声标签、隐私与可靠性上的新方案** | Federated Learning with Instance‑Dependent Noisy Label；PPIDSG（GAN‑驱动的图像分布共享）；Towards Reliable Participation in UAV‑Enabled Federated Edge Learning |
| 5 | **对比学习在时序/空间场景的落地** | Event‑Based Contrastive Learning for Medical Time Series；STELLAR（室内定位多头注意力对比学习） |
| 6 | **生成模型（Diffusion / Score‑based）在混合型数据与物理约束下的突破** | Continuous Diffusion for Mixed‑Type Tabular Data；Lecture Notes in Probabilistic Diffusion Models（综述） |
| 7 | **序列推荐、注意力偏差与频域建模** | An Attentive Inductive Bias for Sequential Recommendation beyond the Self‑Attention |
| 8 | **公平性、偏差校正与理论恢复** | How Far Can Fairness Constraints Help Recover From Biased Data？ |
| 9 | **神经架构搜索（NAS）与权重纠缠的融合** | Weight‑Entanglement Meets Gradient‑Based Neural Architecture Search |
| 10| **不确定性、OOD 检测与贝叶斯方法的高效实现** | Identity Curvature Laplace Approximation for Improved OOD Detection |
| 11| **其他值得关注的主题**：多臂强盗（RMAB‑F 与 Fair‑UCRL）、分层图学习（scBiGNN）、离线 RL‑安全约束（TrojFSP、TrojFair）、分数模型在物理逆问题（CoCoGen）等。

> **总体趋势**：  
> 1. **神经算子**正从纯粹的 PDE 求解跨向 **控制策略设计**、**生成模型**以及 **时间序列** 的端到端学习。  
> 2. **强化学习**正从“高效学习”转向 **安全/公平/鲁棒**，并结合 **主动环境设计** 与 **不确定性评估**。  
> 3. **图学习**继续深化 **结构化 inductive 能力**：路径‑based、维度因果、度分层、跨模态缺失处理（RedCore）等。  
> 4. **联邦学习**面向 **噪声标签**、**隐私泄露** 与 **异构硬件**（UAV、边缘）提出新型 **加密/去噪/可信客体选择** 方案。  
> 5. **对比学习**不再局限于图像，而是向 **医学时间序列** 与 **室内定位** 等 **异构时空数据** 跨域迁移。  

下面分块详细阐述每个方向的技术亮点、实验场景及其对学术与工业的意义。

---

## Ⅱ. 神经算子（Neural Operator）创新与跨域落地

### 1. 《Operator‑learning‑inspired Modeling of Neural Ordinary Differential Equations》
- **核心贡献**：将 **神经算子**（原用于学习 PDE 的微分算子）移植到 **Neural ODE**（NODE） 的时间导数建模中。提出 **branched Fourier neural operator (BFNO)**：在 Fourier 空间对时间导数进行分支学习，避免传统 NODE 中仅使用全连接层 + 激活函数的局部表达。
- **实验**：在图像分类、时间序列分类、图像生成等 **四类通用下游任务** 上，与经典 NODE（FC‑based）以及最新的 **Neural ODE‑variant** 对比，BFNO 在 **收敛速度** 与 **最终精度** 上均有显著提升（相对提升 3‑8%）。
- **意义**：首次把 **高维算子学习** 与 **连续时间深度模型** 结合，为 **微分方程驱动的连续网络** 打开新设计空间。

### 2. 《Neural Operators for Boundary Stabilization of Stop‑and‑go Traffic》
- **核心贡献**：针对 **Aw‑Rascle‑Zhang (ARZ) 交通流 PDE**，提出两类 **神经算子控制器**：① 将神经算子学习得到的 **增益核 (gain kernel)** 嵌入传统 **Backstepping** 框架；② 直接让神经算子 **学习边界控制律**。
- **理论**：通过 **Lyapunov** 分析证明在算子逼近误差满足一定阈值时系统 **practical‑stable**。  
- **实验**：在 **MATLAB** 交通仿真中，与经典 **Backstepping**、**PI** 控制比较，神经算子方案虽然误差略大于 Backstepping，但 **计算时间** 减少 2‑3 倍，且对 **模型参数变化** 更鲁棒。
- **意义**：展示 **神经算子在实时控制** 中的“**加速+简化**”潜力，尤其在 **交通/流体** 这类需要快速求解边界控制的 PDE 场景。

### 3. 《CoCoGen: Physically‑Consistent and Conditioned Score‑based Generative Models》
- **核心贡献**：在 **Score‑based / Diffusion** 生成模型中加入 **离散化 PDE 残差** 作为物理约束，使生成的场（如热传导、流体） **满足原始方程的残差**（残差可与传统 PDE 求解相媲美）。
- **方法**：通过 **条件化**（将 PDE 参数、宏观量或稀疏测量作为条件）与 **冻结的无条件模型** 组合；采用 **可逆 ODE** 求解器实现高效采样。
- **实验**：在 **二维 Poisson**、**Navier‑Stokes** 逆问题上，CoCoGen 生成的场与数值解的 **L2误差** 与直接数值求解相同数量级；且在 **少样本（< 5%）** 条件下仍能保持较好重建质量。
- **意义**：把 **生成模型** 与 **物理约束** 结合，打开 **科学机器学习** 中 **高效前/逆问题求解** 的新思路。

> **跨域观察**：这三篇工作共同表明，**神经算子**不再是单纯的 **PDE 求解器**，而是 **可微分、可端到端训练的控制/生成模块**，为 **控制、仿真、生成** 三大场景提供统一数学工具。

---

## Ⅲ. 强化学习（RL）安全、鲁棒、可解释的新范式

### 1. 《Active Reinforcement Learning for Robust Building Control》
- **问题背景**：建筑能耗优化需要在 **常规天气** 与 **极端天气** 之间取得平衡。传统 RL 常出现 **过拟合**，在极端天气下性能跌至不可接受水平。
- **方法**：提出 **ActivePLR**（Active Progressive Landscape Resampling），是一种 **Unsupervised Environment Design (UED)** 算法，核心是 **不确定性感知的生成网络**：在训练过程中不断生成“**能力极限**”的环境样本，同时对 **基准（常规天气）** 环境给予更高权重，使得学习过程中既有 **挑战** 又有 **真实需求**。
- **实验**：在 **EnergyPlus** 建筑仿真环境中，ActivePLR 相比 **PLR‑UED**、**PPO‑UED** 在 **总能耗**、**舒适度指标（PMV）** 上分别降低 12% 与 8%，且在极端天气（如热浪、暴雨）下的 **能耗波动** 明显收窄。
- **意义**：首次在 **UED** 中引入 **任务导向的偏好**（优先基准环境），实现 **鲁棒性** 与 **性能** 双提升。

### 2. 《Imitate the Good and Avoid the Bad: An Incremental Approach to Safe Reinforcement Learning》
- **核心理念**：避免在约束（cost）函数上进行 **近似或松弛**，而是 **直接模仿** 已标记为 **“good”**（符合成本约束）或 **“bad”**（违反约束）的轨迹。
- **实现**：使用 **oracle**（基于可调阈值的奖励 + 成本约束）对历史轨迹进行二分类，再用 **行为克隆**（imitate good）+ **对抗学习**（avoid bad）进行增量训练。与 **CPO**、**TRPO‑C** 等基线相比，在 **机器人安全搬运**、**航迹规划** 两个实验中，成本超标率下降 **30‑45%**，而总奖励保持 **相同或略升**。
- **意义**：验证 **轨迹层面的直接约束** 可克服 **成本估计偏差**，为 **安全 RL** 提供了“**不改模型结构，只改数据**”的轻量化路径。

### 3. 《Certified Minimax Unlearning with Generalization Rates and Deletion Capacity》
- **研究点**：在 **对抗性撤销（machine unlearning）** 中，针对 **minimax（对抗）模型**（如 GAN、对抗训练网络）提供 **(ε,δ)** 认证保证。
- **技术**：提出 **全 Hessian** 完全 **Newton** 更新 + **Gaussian** 噪声注入（差分隐私思路），并对 **最小化的敏感度**（unlearning step 与重新训练解的距离）进行精细分析，得到 **删除容量 O(n/d^{1/4})**，优于基准 **O(n/d^{1/2})**。
- **实验**：在 **MNIST**、**CIFAR‑10** 的 **Wasserstein GAN** 与 **对抗鲁棒分类器** 上，删除 5% 样本后 **整体性能下降 ≤ 0.5%**，且满足 **(ε,δ)** 证书。
- **意义**：首次将 **对抗学习** 与 **可验证的撤销** 结合，为 **GDPR 合规** 中的 **对抗模型** 提供了理论支撑。

### 4. 其他相关工作
- **Fractional Deep Reinforcement Learning for Age‑Minimal Mobile Edge Computing**：利用 **分数阶目标函数** 对 **Age‑of‑Information** 进行最小化，提出 **fractional RL**，在多设备仿真中 **平均 AoI** 下降 **57.6%**。
- **Active Reinforcement Learning for Robust Building Control**（已述）与 **Imitate the Good…** 共同体现了 **从环境侧** 与 **从轨迹侧** 两种 **安全/鲁棒** 设计思路的并行发展。

---

## Ⅳ. 图学习的结构化创新与可解释性提升

### 1. 《Inductive Link Prediction in Knowledge Graphs using Path‑based Neural Networks》
- **任务**：**归纳**（inductive）链接预测，需在 **未见实体** 上直接预测关系。
- **模型**：**SiaILP**——基于 **Siamese** 网络对 **路径嵌入** 与 **关系嵌入** 进行对齐；只依赖 **路径信息** 而不需要实体嵌入，从而自然实现 **零样本** 推断。
- **实验**：在 **WN18RR‑Ind**, **FB15k‑237‑Ind**, **Nell995‑Ind** 上分别刷新 **MRR** 与 **Hits@10**，提升幅度 **5‑12%**，并公开 **GitHub** 代码。
- **意义**：证明 **路径‑based** 结构比 **实体‑embedding** 更具 **归纳性**，为 **知识图谱** 的 **在线增量** 场景提供可行方案。

### 2. 《Rethinking Dimensional Rationale in Graph Contrastive Learning from Causal Perspective》
- **动机**：传统图对比学习侧重 **结构（subgraph）** 视角，却忽视 **特征维度** 的因果作用，导致 **噪声维度** 干扰下游任务。
- **方法**：提出 **DRGCL**，通过 **可学习的维度 rationale 网络**（meta‑learned）挑选 **有效特征子空间**，并配合 **冗余降低（decorrelation）约束** 消除维度间的共线性。
- **实验**：在 **OGB‑MolPCBA**, **ogbn‑arxiv** 等基准上，DRGCL 在 **准确率/ROC‑AUC** 上领先现有 **GCL** 方法 **3‑9%**，且在 **迁移学习** 场景（跨数据集）表现更稳健。
- **意义**：从 **因果视角** 给出 **为什么** 维度选择可以提升对比学习性能，为 **可解释图表示** 奠定理论基础。

### 3. 《Degree‑based Stratification of Nodes in Graph Neural Networks》
- **核心思想**：将图中 **低度节点** 与 **高度节点** 视为 **两类不同的统计群体**，分别学习 **独立的权重矩阵**（即 **分层 GNN**）。
- **实验**：在 **Cora**, **PubMed**, **OGBN‑Products** 等数据上，对比 **普通 GCN**、**JK‑Net**，分层模型平均提升 **2‑5%** 精度。随机划分节点（对照实验）则不产生提升，验证 **度分层的结构性合理性**。
- **意义**：提供一种 **极低成本**（仅修改权重矩阵）但 **有效** 的 **GNN** 结构改进思路，对 **大规模稀疏图**（社交网络、道路网络）具有潜在实用价值。

### 4. 《RedCore: Relative Advantage Aware Cross‑modal Representation Learning for Missing Modalities with Imbalanced Missing Rates》
- **任务**：多模态学习中 **缺失模态** 与 **缺失率不均衡** 的双重挑战。
- **技术**：先使用 **Variational Information Bottleneck (VIB)** 捕获可用模态的共信息；再引入 **Relative Advantage**（
