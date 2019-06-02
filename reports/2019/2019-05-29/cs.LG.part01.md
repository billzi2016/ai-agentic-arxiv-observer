# 2019-05-29 · cs.LG · Part 1/1

> 论文数：88 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2019‑05‑29 cs.LG 每日研究动态报告**  
（共 88 篇论文）  

---

## Ⅰ. 热点方向概览  

| 主题 | 主流研究思路 | 代表性工作（本文中出现） |
|------|--------------|--------------------------|
| **① 算法理论与优化新范式** | 对非凸、非线性问题的收敛、近似和下界进行几何或二阶分析；引入新型预处理、二阶惯性或稀疏结构来提升大规模训练效率。 | “Optimal approximation for unconstrained **non‑submodular minimization**”、 “**Inertial Newton Algorithm** (INNA)”、 “**Geometric Insights into the Convergence of Nonlinear TD Learning**”、 “**A Topology Layer for Machine Learning**”、 “**Limitations of the Empirical Fisher Approximation for Natural Gradient Descent**”。 |
| **② 深度学习 ↔ 逻辑/符号推理的融合** | 将可微分的逻辑求解器、博弈模型或约束层嵌入端到端网络，以实现结构化推理或策略学习。 | “**SATNet**”、 “**Strategic Prediction with Latent Aggregative Games**”、 “**Learning NP‑Hard Multi‑Agent Assignment Planning using GNN**”、 “**Policy Mixture Model for Temporal Point Processes Clustering**”。 |
| **③ 图神经网络与图结构学习** | 通过 **optimal transport、深度邻域编码、结构预训练、Nyström** 等手段压缩/扩展图结构；研究 GNN 表达能力与图同构的关系。 | “**Solving graph compression via optimal transport**”、 “**Graph DNA**”、 “**Strategies for Pre‑training Graph Neural Networks**”、 “**On the equivalence between graph isomorphism testing and function approximation with GNNs**”、 “**Nystr\"om landmark sampling and regularized Christoffel functions**”。 |
| **④ 不确定性、贝叶斯推断与隐式后验** | 通过 **Monte‑Carlo、变分 EM、预测不确定性逼近、扩散过程** 等方式提升贝叶斯模型的可扩展性和推断速度。 | “**Accelerating Monte Carlo Bayesian Inference via Approximating Predictive Uncertainty over Simplex**”、 “**Efficient EM‑Variational Inference for Hawkes Process**”、 “**Monte Carlo Quantization (MCQ)**”、 “**GRU‑ODE‑Bayes**”。 |
| **⑤ 鲁棒性、隐私与安全** | 研究对抗攻击的新模型（功能式、复制式、代码作者伪装），以及 **差分隐私** 在多臂赌博、混合机制、学习过程中的放大效应。 | “**CopyCAT**”、 “**Functional Adversarial Attacks**”、 “**Misleading Authorship Attribution of Source Code using Adversarial Learning**”、 “**Privacy Amplification by Mixing and Diffusion Mechanisms**”、 “**Differential Privacy for Multi‑armed Bandits**”。 |
| **⑥ 低精度与资源友好训练** | 引入 **BFLOAT16、8‑bit浮点、结构化稀疏 RNN、Monte‑Carlo 量化** 等手段，兼顾精度与能耗。 | “**A Study of BFLOAT16 for Deep Learning Training**”、 “**Mixed Precision Training With 8‑bit Floating Point**”、 “**Rethinking Full Connectivity in Recurrent Neural Networks**”、 “**Instant Quantization of Neural Networks using Monte Carlo Methods**”。 |
| **⑦ 表示学习的可解释性与几何分析** | 从 **信息论、维度、可分离度、表达力** 角度评估网络内部表征，探索 **disentanglement、深度多项式网络** 等新结构。 | “**Where is the Information in a Deep Neural Network?**”、 “**Intrinsic dimension of data representations in deep neural networks**”、 “**On the Expressive Power of Deep Polynomial Neural Networks**”、 “**Are Disentangled Representations Helpful for Abstract Visual Reasoning?**”。 |
| **⑧ 持续学习、增量学习与迁移** | 通过 **增量语义初始化、元学习目标、在线模型选择** 等实现对新概念的快速适配，或在极少标注下保持性能。 | “**Leveraging Semantics for Incremental Learning in Multi‑Relational Embeddings**”、 “**Meta‑Learning Representations for Continual Learning**”、 “**Incremental EM‑Variational Inference for Hawkes Process**”、 “**Personalizing human activity recognition models using incremental learning**”。 |
| **⑨ 时序/因果建模** | 结合 **RNN‑ODE、强化学习、逆强化学习、因果树** 等，对稀疏或不规则时间序列进行预测、聚类或因果解释。 | “**GRU‑ODE‑Bayes**”、 “**Learning Temporal Causal Sequence Relationships from Real‑Time Time‑Series**”、 “**Reinforcement Learning with Policy Mixture Model for Temporal Point Processes Clustering**”。 |
| **⑩ 应用层突破** | 交通事故时长预测、智能车辆安全、跨模态检索、推荐系统、遥感分类等，均体现了上述技术的落地化。 | “**Arterial incident duration prediction using a bi‑level framework of extreme gradient‑tree boosting**”、 “**Securing Connected & Autonomous Vehicles: Challenges Posed by Adversarial Machine Learning**”、 “**Fusion of Heterogeneous Earth Observation Data for the Classification of Local Climate Zones**”、 “**Reinforcement Learning for Slate‑based Recommender Systems**”。  

---

## Ⅱ. 代表性工作深度解读  

### 1️⃣ 非子模函数最小化（Paper [1]）  
- **问题**：传统子模最小化依赖子模性⇔凸性强关联；在结构化稀疏学习、批量贝叶斯优化等实际场景中，目标往往“近似子模”。  
- **核心贡献**：提出 **近似子模度量**（函数与最优子模的距离），并在此基础上构造 **近似保证** 的多项式时间算法。结果适用于 **噪声函数评估**，并给出 **匹配下界**，证明所获近似是 **最优** 的。  
- **影响**：为一大类“软子模”问题提供了理论支撑，开启了非子模优化的系统研究。

### 2️⃣ SATNet：可微分 MAX‑SAT 求解器（Paper [2]）  
- **技术**：将 **MAXSAT 的半正定规划（SDP）** 用 **快速坐标下降** 近似求解，并通过 **闭式求导** 实现反向传播。  
- **实验**：仅用 **单比特监督** 学会奇偶函数；从示例中学习 9×9 Sudoku 的解法；图像到 Sudoku 的端到端映射（“visual Sudoku”）。  
- **意义**：首次展示 **逻辑约束层** 能在深度网络中无缝训练，为**神经符号系统**奠定实现基础。

### 3️⃣ 图压缩的最优传输视角（Paper [3]）  
- **方法**：把图的 **节点重要性、属性、边** 视作 **质量分布**，利用 **optimal transport** 计算压缩映射；通过 **布尔松弛** 将离散约束放宽，并在满足 **exactness 条件** 时仍保持最优。  
- **创新**：提供 **O(d log d)** 的投影子过程，用于 **转化 simplex 约束**。实验表明在 **图分类** 上优于所有主流压缩方法。  

### 4️⃣ 逻辑博弈用于结构化预测（Paper [4]）  
- **模型**：**Latent Aggregative Games** 将输入上下文映射到 **私有玩家类型**（效用、交互权重、初始策略），玩家在多轮中对 **邻居策略的加权聚合** 作出响应。输出为 **近似 Nash 均衡的混合策略分布**。  
- **理论**：提出 **两类聚合范式**，证明 **收敛性**；给出 **可辨识性条件** 与 **可迁移参数化**（玩家集合可变化）。  
- **实证**：在真实投票数据上恢复了有意义的 **战略交互**。  

### 5️⃣ 多分辨率层次粒度分类器（Paper [5]）  
- **核心**：基于 **General Fuzzy Min‑Max Neural Network** 构造 **层次粒度表示 (MRHGRC)**，在高粒度层学习粗粒度概念后，在更细粒度层 **重用** 已学知识，显著降低模型复杂度且保持高精度。  

### 6️⃣ RNN‑Seq2Seq 的可解释嵌入（Paper [6]）  
- **思路**：把 **解码器隐藏状态** 投射到 **低维嵌入空间**，在该空间观察 **聚类结构**；聚类对应 **时空动态相似性**，可用于 **动作识别、异常预测** 等。  
- **贡献**：提供一种 **无监督评估** 模型训练质量的手段，并在 **3D 人体姿态序列** 上实现高质量的 **动作划分**。  

### 7️⃣ 增量语义初始化（Paper [7]）  
- **背景**：服务机器人需要 **增量学习** 新概念，而传统多关系嵌入只能在 **批处理** 中更新。  
- **方案**：**ISI** 根据已学嵌入的 **语义相似度** 初始化新概念的向量，显著提升 **即时查询** 性能（+41.4%）并加速收敛（‑78.2%）。  

### 8️⃣ 非线性 TD 学习的几何视角（Paper [8]）  
- **分析**：将 **TD(0) 的期望学习动力学** 看作 **非线性 ODE**，并把 **函数逼近空间的几何** 与 **马尔科夫链结构** 关联。  
- **结果**：确定一类包括 **ReLU 网络** 的逼近器，使其在 **任意环境** 下表现不劣于线性 TD；在 **可逆环境** 中证明全局收敛；给出 **发散实例族** 说明交互失配的风险。  

### 9️⃣ Monte‑Carlo 贝叶斯预测加速（Paper [9]）  
- **框架**：在已有 **后验采样** 基础上，用 **参数化模型** ** amortized** 逼近 **预测分布**；理论证明 **不额外损失** 近似质量。  
- **优势**：在 **分类任务** 上显著降低 **MC 集成** 的计算成本，保持原有 **不确定性估计** 的准确度。  

### 🔟 拓扑层（Paper [10]）  
- **实现**：可微分 **persistent homology** 通过 **level‑set** 与 **edge‑based filtration** 计算；提供三大应用：  
  1. **重构/权重正则化**  
  2. **生成模型的拓扑先验损失**  
  3. **针对拓扑特征的对抗攻击**。  
- **代码** 已开源，帮助 **梯度基方法** 融入 **拓扑信息**。  

---

## Ⅲ. 方向聚类与共性分析  

### A. **符号推理 / 结构化学习** （[2],[4],[13],[38])  
- **共性**：将 **离散约束**（SAT、博弈、随机图、策略混合）转化为 **连续可微分** 表达，以实现 **端到端训练**。  
- **差异**：  
  - SATNet 通过 **SDP** 与 **坐标下降** 实现 **MAXSAT** 的近似求解。  
  - 战略聚合博弈侧重 **多玩家交互** 与 **混合策略均衡**。  
  - GNN‑基 NP‑Hard 规划（[13]）使用 **Mean‑field 推断** 与 **可转移 Q 函数**，并提供 **1‑1/e 近似保证**。  
  - 点过程聚类（[38]）把 **序列生成** 看作 **策略混合**，并用 **逆向强化学习** 学习 **奖励函数**。  

### B. **图神经网络与图结构学习** （[3],[16],[21],[24],[39],[51],[62])  
- **共同目标**：在 **大规模或稀疏图** 上提升 **表达能力** 与 **计算效率**。  
- **关键技术**：  
  - **Optimal Transport**（[3]）用于 **图压缩**。  
  - **Bloom filter + Deep Neighborhood Aware 编码**（Graph DNA, [16]）实现 **对数时间** 的深层邻域捕获。  
  - **DDP‑GCN** 在空间建模中加入 **Distance‑Direction‑Positional** 三维关系。
