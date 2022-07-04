# 2022-06-29 · cs.LG · Part 1/1

> 论文数：49 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑06‑29 cs.LG 每日研究动态报告  

**数据来源**：本日报告收录了 49 篇在 **cs.LG**（机器学习）栏目于 2022‑06‑29 发布的论文（标题+摘要），全部基于原文摘要进行归纳，未加入任何推测信息。  

---

## 一、热点方向总览  

| 方向 | 关注点 | 代表性技术/关键词 |
|------|--------|-------------------|
| **大规模图学习与图神经网络** | 如何突破 **全注意力的二次复杂度**，实现 **稀疏/隐式** 的长程依赖捕获 | Deformable Graph Transformer、Graph Implicit Nonlinear Diffusion、Multi‑scale Graph Neural Operators、Navier‑Stokes 图‑网格基准 |
| **强化学习与实验设计** | 在 **马尔可夫链** 或 **社会网络** 上的 **在线实验/自适应探索**；风险感知的 **动态谱风险度量** | Markov‑Design、Conditional Elicitability Risk Measures、Adaptive Influence Maximization |
| **异常检测及算法回溯** | 区分 **环境驱动的变化** 与 **系统内部异常**；提供 **可解释的逆向对策** | Intrinsic Anomaly Detection、CARAT (Context‑preserving Algorithmic Recourse for Anomalies) |
| **可解释性、模型审计与公平性** | 从 **树集成、标签依赖、失败方向** 提取解释；研究 **公平约束在过参数化 regime** 的局限 | TE2Rules、Adversarial Ensemble with Label Dependencies、Distilling Model Failures、Group‑Invariant Learning, MinDiff, Fair ML in Healthcare |
| **数据隐私、删除与红化** | **后编辑** 预训练生成模型以“删去/红化”特定样本；评估 **解释泄露** 与 **患者数据忘记** 的可行性 | Data Redaction from Pre‑trained GANs、Approximate Data Deletion in Generative Models、Targeted Forgetting for Patient Data、Private Graph Extraction via Feature Explanations |
| **生成模型与高效采样** | 兼顾 **采样质量、速度与资源**；引入 **直线路径插值**、**稀疏注意力**、**离散 Langevin** | SPI‑GAN、DGT (Deformable Graph Transformer) 中的稀疏注意力、Discrete Langevin Monte Carlo、 GAN Pruning for U‑Net Generators |
| **规模化与数据效率** | **数据剪枝**、**增强**、**多元混合**、**自回归平滑** 以突破传统 **幂律 scaling**；在 **EEG、金融、天气** 等领域验证 | Beyond Neural Scaling Laws, Data Pruning；MultiMix、RegMixup、Auto‑Regressive Moving Mean、EEG Data Augmentation、ENS‑10 Weather Dataset |
| **优化理论与硬度** | **稀疏/鲁棒回归** 的 **NP‑hard** 边界；**多项式/凸** 逼近的 **新颖下界** 与 **近似算法** | Hardness and Algorithms for Robust and Sparse Optimization、Bayesian Interpolative Decomposition with ARD、Polyhedral Surrogate Embedding、Variational Unification of Kernels & NNs |
| **跨领域应用** | 将机器学习嵌入 **生态监测、药理、金融、能源、医学影像、交通** 等实际任务 | Markov‑Design in ecology/pharmacology、Stock Trend Forecasting with MIL, NOx Emission Prediction, Epileptic Seizure Risk Analysis, Brain Disorders CAD, PDE Approximation, Influence Maximization, Destination Prediction |

> **总体趋势**：2022‑06‑29 的稿件呈现出 **算法层面的深度突破**（如稀疏注意力、隐式扩散、可证明的最优探索）与 **系统层面的应用渗透**（医疗公平、删数据、气象后处理）并行的局面；特别是 **可解释性+隐私保护** 双线索在多个子领域交叉出现，预示着 “**可信 AI**” 将成为未来的主流研究方向。

---

## 二、主题深度分析与论文梳理  

### 1. 大规模图学习与图神经网络  

#### 共性趋势  
- **稀疏/可变注意力** 取代全连接点积注意力，以 **线性复杂度** 处理上百万节点图。  
- **隐式/无限跳** 的特征聚合（如 GIND）通过 **优化目标的等价形式** 把图卷积扩展到 **理论上的无限跳**，缓解 **over‑smoothing**。  
- **物理驱动的多尺度表示**（PDE、Navier‑Stokes）借助 **Message Passing GNN** 在离散网格上学习 **积分算子**，实现 **高效的数值近似**。  

#### 论文列表  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|------|----------|----------|-----------|
| **2** | **Deformable Graph Transformer** | 提出 **稀疏注意力** 通过 **动态采样相关节点**，实现 **线性复杂度**；引入 **Learnable Katz Positional Encodings**。 | 多种节点序列生成策略（结构/语义） + 稀疏注意力；在 7 个基准上 **2.5‑449×** 计算加速，保持 SOTA。 | 大规模图节点分类/链路预测 |
| **9** | **Optimization‑Induced Graph Implicit Nonlinear Diffusion (GIND)** | 将图卷积视为 **凸优化的最小化**，自然得到 **无限跳的隐式扩散**；通过修改优化目标得到 **结构化变体**（加入先验、skip connection）。 | 理论上证明等价的优化视角；实验验证在 **同构/异构** 图上均有显著提升。 | 节点分类、图分类（长程依赖） |
| **28** | **Multi‑scale Physical Representations for Approximating PDE Solutions with Graph Neural Operators** | 系统比较 **三种多分辨率积分核**，并通过 **Message Passing GNN** 实现对 **稳态/非稳态 PDE** 的近似。 | 将 **物理多尺度** 与 **图神经算子** 结合；提供大量 **MPGNN 实验** 与度量基准。 | PDE 求解（流体、热传导等） |
| **31** | **An extensible Benchmarking Graph‑Mesh dataset for studying Steady‑State Incompressible Navier‑Stokes Equations** | 首次提供 **2‑D 图‑网格** 数据集用于 **高雷诺数** 空气动力学；设定 **应力力矩** 评估指标并给出基线。 | 填补 **图‑网格基准缺口**；促进 **物理驱动 GDL** 的标准化评估。 | 空气动力学流场预测 |
| **24** | **From Kernel Methods to Neural Networks: A Unifying Variational Formulation** | 给出 **统一的正则化泛函**，在 **Hilbert** 与 **TV** 两种范数下分别恢复 **核方法** 与 **两层 ReLU 网络**，解释 **偏置、跳连** 的作用。 | 变分视角统一 **核方法 ↔ 神经网络**，提供 **全局最小化存在性** 证明。 | 理论分析（监督学习） |

> **小结**：本轮工作在 **稀疏注意力**、**优化等价** 与 **物理多尺度** 三个维度同步推进，使得 **大规模图模型** 能在保持表达力的同时显著降低计算成本，并为 **科学计算**（PDE、流体）提供了更贴合物理规律的学习框架。

---

### 2. 强化学习、实验设计与风险感知  

#### 共性趋势  
- 将 **实验设计** 与 **马尔可夫决策过程** 结合，实现 **序列化、适应性实验选择**（Markov‑Design）。  
- 引入 **动态谱风险度量** 使 RL 能在 **金融、投资** 等高风险场景下保持 **时间一致性**。  
- 针对 **社交网络** 的 **自适应影响最大化**，使用 **模型‑基** RL 与 **乐观探索** 完成 **$\tilde O(\sqrt{T})$** 逼近。  

#### 论文列表  

| 编号 | 题目 | 核心贡献 | 方法特点 | 实验/应用 |
|------|------|----------|----------|-----------|
| **1** | **Active Exploration via Experiment Design in Markov Chains** | 提出 **Markov‑Design**：在 **状态为实验** 的马尔可夫链中，**自适应选择策略** 使测量分配 **收敛到最优**。 | **序列算法**，理论证明收敛；在 **生态监测、药理学** 场景演示。 | 环境监测、药物实验设计 |
| **26** | **Conditionally Elicitable Dynamic Risk Measures for Deep Reinforcement Learning** | 首次把 **时间一致的动态谱风险度量** 引入深度 RL，构建 **严格一致的评分函数** 作为惩罚项。 | 使用 **深度网络逼近** 风险度量，提供 **收敛证明**；提出 **风险感知 actor‑critic**。 | 统计套利、组合投资（模拟 & 真实数据） |
| **39** | **Provably Efficient Reinforcement Learning for Online Adaptive Influence Maximization** | 把 **在线影响最大化** 形式化为 **线性扩散过程的折扣 MDP**，给出 **模型‑基 RL** 并证明 **$\tilde O(\sqrt{T})$** regret。 | **适应性种子选择** + **乐观模型估计**；对比传统非自适应方法表现更佳。 | 社交网络信息传播实验（合成网络） |
| **29** | **Hidden Parameter Recurrent State Space Models For Changing Dynamics Scenarios** | 引入 **HiP‑RSSM**：使用低维 **隐藏参数** 捕获 **任务间动态差异**，避免传统 RSSM 假设固定动力学。 | **高斯图模型** + **闭式推断**（非变分），在真实机器人平台和仿真中优于基准。 | 机器人控制、变动力系统识别 |

> **小结**：这一系列工作把 **实验设计、风险度量、动态环境适应** 融入强化学习框架，提供 **理论可证明** 的算法保证，并在 **生态、金融、社交网络** 等实际任务中验证了 **样本效率** 与 **风险控制** 的优势。

---

### 3. 异常检测与算法回溯（Algorithmic Recourse）  

| 编号 | 题目 | 核心贡献 | 方法要点 | 场景 |
|------|------|----------|----------|------|
| **3** | **Intrinsic Anomaly Detection for Multi‑Variate Time Series** | 明确定义 **内在异常**（系统
