# 2020-05-07 · cs.LG · Part 1/1

> 论文数：31 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑05‑07 cs.LG 研究动态报告**  
（共 31 篇论文，按主题归类并逐篇概述核心贡献、方法亮点、实验场景与可能的应用）

---

## 1. 本日热点方向概览  

| 序号 | 主题 | 涉及论文（标题） |
|------|------|-------------------|
| 1 | **主动学习 / 多核函数学习** | 1 Active Learning with Multiple Kernels |
| 2 | **公平聚类** | 2 Fair Algorithms for Hierarchical Agglomerative Clustering |
| 3 | **类别不平衡 / 多标签采样** | 3 Multi‑Label Sampling based on Local Label Imbalance |
| 4 | **量子机器学习** | 4 Training and Classification using a Restricted Boltzmann Machine on the D‑Wave 2000Q |
| 5 | **增量学习与噪声鲁棒性** | 5 An Empirical Study of Incremental Learning in Neural Network with Noisy Training Set |
| 6 | **强化学习（高层‑低层）** | 6 CARL: Controllable Agent with Reinforcement Learning for Quadruped Locomotion；9 Curious Hierarchical Actor‑Critic Reinforcement Learning；12 Non‑asymptotic Convergence Analysis of Two Time‑scale (Natural) Actor‑Critic Algorithms；26 Reinforcement Learning with Feedback Graphs |
| 7 | **图神经网络 (GNN) 规模化与统一框架** | 7 Reducing Communication in Graph Neural Network Training；20 Machine Learning on Graphs: A Model and Comprehensive Taxonomy |
| 8 | **模型压缩 + 硬件协同设计** | 8 SmartExchange: Trading Higher‑cost Memory Storage/Access for Lower‑cost Computation |
| 9 | **可解释/可解释性‑by‑design** | 17 Visualisation and knowledge discovery from interpretable models；18 XEM: An Explainable‑by‑Design Ensemble Method for Multivariate Time Series Classification；21 COBRA: Contrastive Bi‑Modal Representation Algorithm |
|10 | **持续学习（Continual Learning）** | 11 Generative Feature Replay with Orthogonal Weight Modification for Continual Learning |
|11 | **物理‑感知神经网络** | 16 Physics‑informed neural network for ultrasound nondestructive quantification of surface breaking cracks |
|12 | **可微架构搜索（NAS）稳健化** | 13 Noisy Differentiable Architecture Search |
|13 | **不平衡/极端数据集的迁移/量化** | 14 Predictive Modeling of ICU Healthcare‑Associated Infections…；15 Domain Adaptation in Highly Imbalanced and Overlapping Datasets；24 Minority Class Oversampling for Tabular Data with Deep Generative Models |
|14 | **生成模型在联邦学习中的应用** | 27 Federated Generative Adversarial Learning；30 A Federated Learning Framework for Healthcare IoT devices |
|15 | **新颖表示学习（Plan2Vec・DLGPD）** | 19 Plan2Vec: Unsupervised Representation Learning by Latent Plans；23 Planning from Images with Deep Latent Gaussian Process Dynamics |
|16 | **边缘/移动端 AI 基准** | 31 Comparison and Benchmarking of AI Models and Frameworks on Mobile Devices |
|17 | **理论分析（Actor‑Critic）** | 12 Non‑asymptotic Convergence Analysis of Two Time‑scale (Natural) Actor‑Critic Algorithms |
|18 | **约束 MDP 求解** | 22 A Gradient‑Aware Search Algorithm for Constrained Markov Decision Processes |

> **整体趋势**：本日的论文群体现了 **“从算法创新 → 系统实现 → 可解释/公平 → 硬件协同 → 理论保障”** 的完整链路。尤其是 **主动学习、类别公平、模型压缩、量子/物理感知、联邦学习** 等方向呈现快速交叉渗透，预示着机器学习正向更高效、更安全、更能在受限资源环境下运行的方向演进。

---

## 2. 代表性工作深度分析  

### 2.1 主动学习 + 多核函数（Active Multiple Kernel Learning）

| 论文 | 关键贡献 | 方法细节 | 实验/应用 |
|------|----------|----------|-----------|
| **Active Learning with Multiple Kernels** | 首次提出 **stream‑based Active Multiple Kernel Learning (AMKL)**，在 **在线多核学习 (OMKL)** 基础上加入主动标签请求机制；证明 **sublinear regret** 达到最优下界；进一步提出 **AMKL‑AKS**（自适应核选），可在标签稀缺时**动态剔除无关核**。 | 1️⃣ 采用 **随机特征近似** 规模化核函数；2️⃣ 设计 **选择准则**（基于当前模型不确定性）让学习者向 oracle 请求标签；3️⃣ **AKS** 通过核权重衰减与阈值裁剪实现在线核字典压缩。 | 在 10+ 公共数据集上，与最强 OMKL 方法对比，仅使用约 **30%‑50%** 的标记数据即可取得相当或更好准确率，展示了 **标注成本显著下降** 的潜力。|

> **科普解读**：传统的核方法需要把所有可能的“特征变换”放进模型，计算量大且对标签需求高。作者让模型先挑挑看——只在“不确定”的样本上向专家询问标签，并在学习过程中自动把“无用的特征变换”丢掉，既省标注又省算力。

### 2.2 公平层次聚类（Fair HAC）

| 论文 | 关键贡献 | 方法细节 | 实验/应用 |
|------|----------|----------|-----------|
| **Fair Algorithms for Hierarchical Agglomerative Clustering** | 为 **层次聚类 (HAC)** 注入 **公平性约束**，克服此前仅聚焦中心式聚类（k‑means/k‑median）的局限；算法 **独立于距离链接方式**，可处理 **多保护群体**，且 **时间复杂度** 与传统 HAC 相当。 | 1️⃣ 定义 **公平度量**（如每个簇中各保护组比例误差）；2️⃣ 在每一次合并时 **约束优化**，确保新簇满足公平阈值；3️⃣ 采用 **剪枝 + 重新分配** 的技巧保持效率。 | 在 UCI 多个真实数据集（包括信用、医疗等）上，公平 HAC 相比原始 HAC 明显降低了 **群体差异指标**（如差异率），且聚类质量（Silhouette、Purity）几乎不受影响。|

> **科普解读**：想象把患者分成不同的治疗组，普通 HAC 可能把少数族裔全部集中在同一组，导致不公平。本文的算法在每一步都检查“是否有人被孤立”，确保所有族群在每个簇里的比例大体相同。

### 2.3 多标签学习的局部不平衡采样（MLSOL & MLUL）

| 论文 | 关键贡献 | 方法细节 | 实验/应用 |
|------|----------|----------|-----------|
| **Multi‑Label Sampling based on Local Label Imbalance** | 提出 **局部标签不平衡度量**，并基于此设计两种采样策略：<br>① **MLSOL（Local Over‑Sampling）**——针对少数标签在局部邻域产生 *信息丰富* 合成样本；② **MLUL（Local Under‑Sampling）**——删除对局部分布有害的多数类样本。 | - 局部不平衡度 = **标签在 k‑邻域内出现频率的方差**。<br>- **MLSOL** 使用 SMOTE‑like 插值但聚焦于 *所有* 关联标签；<br>- **MLUL** 通过阈值筛选“噪声”多数样本。 | 在 13 个多标签基准（包括 BibTex、Corel5k）上，配合 **Ensemble of Classifiers**，两种采样显著提升 **Macro‑F1、Precision@k**，尤其在 **标签共现稀疏** 场景。|

> **科普**：多标签数据像“一张图里标了多个标签”。若某标签在邻近样本中极少出现，模型会“看不懂”。作者用数学公式量化这种“局部稀缺”，随后有针对性地“制造”或“删除”样本，让模型更好学到每个标签的特征。

### 2.4 量子计算驱动的 RBM 训练（RBM on D‑Wave）

| 论文 | 关键贡献 | 方法细节 | 实验/应用 |
|------|----------|----------|-----------|
| **Training and Classification using a Restricted Boltzmann Machine on the D‑Wave 2000Q** | 首次利用 **量子退火 (Quantum Annealing)** 直接估计 **RBM 的模型期望梯度**，替代传统 **对比散度 (CD)** 中的 **MCMC** 步骤；在 **64‑bit bars‑and‑stripes** 数据集上实现 **相当的分类精度**。 | - 将 RBM 能量函数映射到 **Ising Hamiltonian**；- 在 D‑Wave 上进行一次量子退火得到样本集合；- 用这些样本计算 **∂log p/∂θ**。 | 与 CD 训练的 RBM 在 **重建误差、对数似然** 上相当；但 **采样时间** 大幅缩短（量子退火数毫秒 vs MCMC 数秒），显示 **硬件加速潜力**。|

> **科普**：训练 RBM 需要在高维空间里“随机走”很多步，费时费力。量子退火相当于在一瞬间“让所有可能的走法一起出现”，让梯度计算更快。

### 2.5 增量学习对噪声的敏感性

| 论文 | 关键贡献 | 方法细节 | 实验/应用 |
|------|----------|----------|-----------|
| **An Empirical Study of Incremental Learning in Neural Network with Noisy Training Set** | 系统实验 **噪声位置 vs 噪声比例** 对 **感知层 (Perceptron)、前馈网络、径向基函数网络** 的影响；发现 **误标签所在的输入空间位置**（即“难点”区域）比整体噪声比例更决定最终准确率。 | - 采用 **逐步增量** 的学习模式：新数据到来时直接在已有模型上继续训练；- 在不同位置插入 **随机错误标签**，记录误差增长趋势。 | 对所有三类网络，误差随 **误标签靠近决策边界** 加速下降；更复杂网络（如 RBF）对错误位置的敏感度下降斜率更小，表明 **网络结构层级提升一定鲁棒性**。|

> **科普**：如果把一张图的某块“涂错”颜色，模型往往会把这块当作新概念，而不是认识到它是噪声。研究显示，错误出现在“关键决策区域”时，模型性能受损更严重。

### 2.6 强化学习前沿  

| 论文 | 方向 | 创新点 | 关键实验 |
|------|------|--------|----------|
| **CARL** | **四足机器人 locomotion** | 1️⃣ 先用 **Imitation Learning** 学会单条动作片段；2️⃣ 用 **GAN** 将高层指令（速度、朝向）映射到 **动作分布**；3️⃣ 再用 **深度 RL** 微调以恢复外部扰动。 | 在 **动态障碍** 场景下，CARL 能在 **≤0.2 s** 内恢复平衡，且控制指令响应平滑，展示了 **高层可控 + 低层物理逼真** 的综合优势。 |
| **Curious Hierarchical Actor‑Critic** | **层次 RL + 好奇心** | 在 **层次 Actor‑Critic** 框架中加入 **前向模型** 形成 **层次好奇心奖励**，推动子策略主动探索未见状态。 | 在 MuJoCo 连续控制任务（如 **HalfCheetah、Ant**）中，学习速度提升 **1.5‑2×**，成功率显著提升。 |
| **Non‑asymptotic Convergence Analysis…** | **理论收敛率** | 首次给出 **两时尺度 (Two‑time‑scale) Actor‑Critic** 与 **自然 Actor‑Critic** 的 **非渐近样本复杂度**：AC 为 **O(ε⁻²·⁵ log³(1/ε))**，NAC 为 **O(ε⁻⁴ log²(1/ε))**。 | 证明了 **采样偏差** 与 **策略类近似误差** 的显式上界，为实际调参提供了理论依据。 |
| **Reinforcement Learning with Feedback Graphs** | **利用额外转移观测** | 引入 **Feedback Graph** 表示状态‑动作对之间的观测共享关系；提出 **基于支配集的模型‑基** 算法，样本复杂度只与 **最大无环子图大小** 成正比。 | 在 **链式 MDP** 与 **grid‑world** 中，实验样本需求降低 **30%‑60%**，验证了 **结构化信息** 的利用价值。 |

> **科普**：传统 RL 像每走一步都要等老师给奖励，效率低。上述工作要么让机器人先学走几步再自己摸索（CARL），要么在每一步给“好奇心”奖励让它主动去探索未知（Curious HAC），要么通过数学证明告诉我们“只要这么多步就能收敛”，要么把游戏规则提前告诉模型（Feedback Graph），全部旨在 **加速学习、提升鲁棒性**。

### 2.7 图神经网络的规模化与统一框架  

| 论文 | 关键贡献 | 方法细节 | 实验/应用 |
|------|----------|----------|-----------|
| **Reducing Communication in Graph Neural Network Training** | 通过 **1D / 1.5D / 2D / 3D** 稀疏‑稠密矩阵乘法算法，**在全 GNN 训练流水线** 中降低通信量，首次在 **上千 GPU** 上训练 **十亿边** 的蛋白质网络。 | - 基于 **torch.distributed** 实现 **通信‑优化的分块乘法**；- 针对 **前向、反向、梯度聚合** 各阶段提供专属通信模式。 | 在 **OGB‑Protein**、**Reddit** 等数据集上，通信量较传统 **Vertex‑Cut** 方法降低 **40%‑70%**，且 **收敛速度** 基本保持。 |
| **Machine Learning on Graphs: A Model and Comprehensive Taxonomy** | 提出 **GRAPHEDM**（Graph Encoder‑Decoder Model）统一 **Network Embedding、Graph Regularization、Graph Neural Networks** 三大流派；提供 **30+** 方法的统一视图与分类。 | - 将 **Encoder
