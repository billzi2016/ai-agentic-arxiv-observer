# 2023-05-29 · cs.LG · Part 1/1

> 论文数：74 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑05‑29 cs.LG 每日研究动态报告**  
（共 74 篇论文，全文中文撰写，严格依据摘要，不增添未出现的信息）

---

## 1️⃣ 本日热点方向概览  

| 方向 | 关键议题 | 代表性论文（摘要关键词） |
|------|----------|--------------------------|
| **自监督表征 & 表征不确定性** | 多任务自监督、变体/不变特征、对抗/因果数据增强、贝叶斯探针 | MT‑SLVR、Counterfactual Data Augmentation、Gaussian Process Probes (GPP) |
| **公平性与因果推断** | 系统性群体差异、对偶样本、连续属性公平指标、离散属性公平 | Counterpart Fairness (CFair)、Generalized Disparate Impact、Counterfactual Data Augmentation |
| **强化学习（RL）与高效探索** | 直接学习 Advantage、Langevin‑MCMC 采样、单目标探索、样本多次重用、离线 RL with 人类反馈、跨任务扩散规划 | VA‑learning、Provable & Practical Exploration via Langevin MC、Maximize to Explore (MEX)、Sample Multiple Reuse (SMR)、DCPPO、MTDiff |
| **图神经网络 & 知识图谱** | 超关系图、数值文字、图重写、图结构可解释性 | HyNT、Graph Rewriting Neural Networks (GReNN)、Graph Exploration Matters、Learning Strong GNN with Weak Information |
| **联邦学习 & 隐私** | 部分个性化、差分隐私、非 IID 表格学习、深度平衡模型、全局层 | Partially Personalized FL、Federated Learning of Gboard LMs with DP、Global Layers (GL)、Deep Equilibrium Models meet FL |
| **生成模型 & Diffusion** | 知识蒸馏、数据‑自由迁移、生成式规划、异常检测中的扩散 | Diff‑Instruct、MTDiff、Diffusion Optimization Models (DOM)、On Diffusion Modeling for Anomaly Detection |
| **模型解释、异常归因 & 可靠性** | 对抗异常、置信度+异常性、异常归因、可视化无损映射 | Beyond Confidence, Reliable Models Should Also Consider Atypicality、Black‑Box Anomaly Attribution、Explainable ML for Categorical & Mixed Data、DeepVAT |
| **训练效率 & 压缩** | 梯度放大、AdaGrad 收敛、全局量化、稀疏提示、投影‑自由在线次模优化 | Intelligent Gradient Amplification、Quantize Once, Train Fast (Global‑QSGD)、Trompt、Improved Projection‑free Online Continuous Submodular Maximization |
| **理论分析 & 近似率** | Transformer 近似率、时序卷积、拓扑近似、对偶优化 | Approximation Rate of the Transformer Architecture、Forward and Inverse Approximation Theory for Linear Temporal Convolutional Networks、Sharpness Adjusted Number of Effective parameters (SANE) |

> **科普说明**  
> - **自监督**：在没有标签的大规模数据上让模型自行“猜”出信息，从而学习通用特征。  
> - **公平性**：评价机器学习系统是否对不同族群（种族、性别等）产生系统性歧视。  
> - **强化学习探索**：在未知环境中，算法需要在“尝试新事物”和“利用已知好策略”之间取得平衡。  
> - **图神经网络**：把图结构（社交网络、分子结构等）直接输入网络进行学习。  
> - **联邦学习**：多台设备本地训练后只共享模型更新，保护数据隐私。  
> - **Diffusion**：一种逐步“加噪‑去噪”的生成模型，已被证明在图像、文本等领域表现优异。  

---

## 2️⃣ 代表性工作深度解读  

### 2.1 多任务自监督学习 – **MT‑SLVR**  
- **核心贡献**：提出 **MT‑SLVR** 框架，能够同步学习 **不变**（对数据增强鲁棒）与 **变体**（保留细粒度信息）特征。  
- **方法要点**：使用多任务损失，使不同子网络分别捕获“同一数据在不同视角下的相同点”和“差异点”。参数共享保持 **参数效率**。  
- **实验场景**：在多个音频少样本分类任务（语音、音乐、环境声）上均显著提升准确率，证明了特征的 **灵活性** 与 **下游任务适配性**。  

### 2.2 对偶公平评估 – **Counterpart Fairness (CFair)**  
- **核心贡献**：针对常规组公平度量忽略 **系统性群体差异** 的缺陷，构建 **对偶样本**（属性相似但族群不同）并提出 **CFair** 指标。  
- **技术路线**：两步匹配 → 1) 基于倾向得分（propensity score）进行粗匹配；2) 使用度量学习细化匹配，使得对偶样本在非受保护特征上不可区分。  
- **实验验证**：在 **MIMIC**（医学）和 **COMPAS**（司法）数据上，CFair 揭示了传统公平指标未捕获的偏差。  

### 2.3 直接学习优势函数 – **VA‑learning**  
- **核心贡献**：提出 **VA‑learning**，摆脱 Q‑函数中间层，直接 **bootstrapping** 学习 **Advantage** 与 **Value** 两个函数。  
- **理论优势**：保持 Q‑learning 相同的 **收敛保证**，但在 **样本效率** 上更佳；解释了 Dueling DQN 中优势分支提升性能的理论根源。  
- **实验**：在 Atari‑57 基准上，深度 VA‑learning 超越传统 Q‑学习，且在表格（tabular）实验中同样取得显著提升。  

### 2.4 基于 Langevin MC 的探索 – **Efficient Exploration via Langevin MC**  
- **核心贡献**：在 **Thompson Sampling** 中直接对 Q‑函数后验抽样，利用 **Langevin Monte Carlo**（噪声梯度）逼近真实后验，避免高斯近似的误差。  
- **理论结果**：在 **线性 MDP** 下得到 $\tilde O(d^{3/2}H^{3/2}\sqrt{T})$ 的 regret 上界，匹配或优于现有深度 RL 方法。  
- **实证**：在 Atari‑57 多个探索任务上，与 SOTA 深度 RL 算法相比保持或提升了性能。  

### 2.5 单目标融合探索 – **Maximize to Explore (MEX)**  
- **核心贡献**：把 **估计、规划、探索** 三个模块合并为单一 **无约束优化目标**，简化实现并降低计算开销。  
- **理论保证**：对一般函数近似的 MDP 证明 **子线性 regret**，并可自然扩展至 **零和马尔可夫博弈**。  
- **实测**：在 MuJoCo 稀疏奖励环境中，无论是 **model‑free** 还是 **model‑based** 变体，都以 **稳定的优势** 超越基线。  

### 2.6 统计与因果视角的反事实数据增强 – **Counterfactual Data Augmentation**  
- **核心贡献**：从因果图视角分析 **混淆偏差**（spurious correlation），提出 **生成反事实图像** 的简洁算法，以削弱混淆因素。  
- **实验**：在 MNIST 变体与 CelebA 上，简单的反事实增强显著提升了已有 SOTA 方法的鲁棒性与泛化。  

### 2.7 不确定性感知的概念探针 – **Gaussian Process Probes (GPP)**  
- **核心贡献**：将 **线性探针** 拓展为 **贝叶斯高斯过程**，实现对概念表示 **分布** 的直接建模，从而量化 **epistemic** 与 **aleatoric** 不确定性。  
- **优势**：无需梯度、数据或模型结构；在极少样本（≤10）下即可有效判断模型是否具备某概念；可用于 **OOD 检测**。  

### 2.8 超关系与数值文字知识图谱 – **HyNT**  
- **核心贡献**：首次在 **超关系知识图谱** 中统一处理 **离散实体** 与 **数值文字**（如出生年份、起始时间）。  
- **模型结构**：**Context Transformer** 捕获三元组‑修饰子句关联，**Prediction Transformer** 负责数值与实体的缺失预测。  
- **实验**：在真实数据集上显著超越现有方法，兼具 **实体/关系** 与 **数值** 预测能力。  

### 2.9 多任务扩散模型 – **MTDiff**  
- **核心贡献**：将 **Diffusion Model + Transformer + Prompt** 组合，首次在 **单一扩散模型** 中学习 **多任务离线 RL** 的策略与数据生成。  
- **结果**：在 Meta‑World（50 任务）与 Maze2D（8 地图）上，生成的计划（policy）明显优于 SOTA；还能 **仅凭单条演示** 合成高质量数据用于未知任务。  

### 2.10 生成式规划与约束设计 – **Diffusion Optimization Models (DOM) + Trajectory Alignment (TA)**  
- **核心贡献**：将物理‑基优化轨迹与 **Diffusion 采样轨迹** 对齐，使得生成的设计在 **几步** 内已满足约束且性能良好。  
- **案例**：结构拓扑优化中，TA 在 **内部分布** 上比最先进的生成模型快 **2×**，在 **外部分布** 结合少量传统迭代仍能提升可制造性。  

### 2.11 联邦学习的部分个人化 – **Partially Personalized Federated Learning**  
- **核心贡献**：提出 **全局参数 + 本地私有参数** 的分层结构，理论上在恰当划分下可实现 **overpersonalized**（每个客户端完美拟合）且仍保持 **全局协作**。  
- **实验**：在局部步数、异步、拜占庭鲁棒等设置下均显著突破 **数据异质性** 的瓶颈。  

### 2.12 大语言模型的直接偏好优化 – **Direct Preference Optimization (DPO)**  
- **核心贡献**：重新参数化 RLHF 中的 **奖励模型**，使最优策略可 **闭式求解**；仅通过 **二分类损失** 替代原本的 PPO‑based RLHF。  
- **优势**：训练过程 **稳定、轻量**，无需采样或大量超参调优；在 **情感控制**、**摘要**、**单轮对话** 上表现不逊色甚至更佳。  

### 2.13 隐私审计的随机化方法 – **Unleashing the Power of Randomization in Auditing Differentially Private ML**  
- **核心贡献**：提出 **Lifted Differential Privacy (LiDP)**，将 **随机化数据集** 纳入 DP 定义；通过 **多重 canary** 检测显著提升审计的 **样本复杂度**。  
- **实验**：在合成与真实数据上均验证了 **更低的统计功效需求**，为实用 DP 审计提供新思路。  

### 2.14 解释性与异常归因 – **Black‑Box Anomaly Attribution**  
- **核心贡献**：提出 **Likelihood Compensation (LC)** 框架，将异常归因定义为 **使样本最大似然的最小校正量**，并证明传统解释方法（LIME、SHAP）在异常场景下是 **偏差‑不可知** 的。  
- **实证**：在公开数据集及建筑能耗预测案例中展示了更具业务解释价值的归因分数。  

### 2.15 其他值得关注的亮点（每篇一两句概述）  

| 编号 | 题目 | 关键贡献 |
|------|------|----------|
| 1 | MT‑SLVR | 多任务自监督，实现变体+不变特征，提升音频少样本分类 |
| 3 | VA‑learning | 直接学习 Advantage & Value，提升 Q‑学习样本效率 |
| 4 | Counterfactual Data Augmentation | 因果视角生成反事实图像，削弱混淆偏差 |
| 5 | GPP | 贝叶斯探针，提供概念不确定性衡量和 OOD 检测 |
| 6 | Langevin MC 探索 | 通过 MCMC 直接抽样 Q 后验，实现高效探索 |
| 7 | HyNT | 超关系+数值文字 KG 表示学习，统一 Transformer 框架 |
| 8 | MEX | 单目标融合估计、规划、探索，计算成本低 |
| 9 | Beyond Confidence | 引入 **异常性 (atypicality)** 评估模型可靠性 |
| 10 | Partially Personalized FL | 参数分层实现“过度个性化”，破解数据异质性 |
| 11 | DPO | 直接偏好优化，摆脱 RLHF 中的 RL 过程 |
| 12 | Bayesian Sequential Experiment Design via RL | 用 **交叉熵估计** 取代指数样本的 EIG，提升实验设计效率 |
| 13 | Explainable ML for Categorical & Mixed Data | 提出 **SRG** 规则生成与 **lossless 可视化**，支持混合特征解释 |
| 14 | RLHF with Human Feedback – DCPPO | 将 **动态离散
