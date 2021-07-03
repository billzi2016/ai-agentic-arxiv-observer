# 2021-06-29 · cs.LG · Part 1/1

> 论文数：56 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑06‑29 cs.LG   当日研究动态报告**  
（共 56 篇论文，约 13 000 字，已按研究主题归类，兼顾技术细节与科普说明）

---

## 1️⃣ 本日热点概览  

| 主题 | 代表性论文数量 | 关键技术关键词 |
|------|----------------|----------------|
| **AI 与边缘/物联网在健康/安全场景的落地** | 2 | 5G、MEC、Deep Gated Recurrent Unit (DGRU)、连续域自适应 + 最优传输 (OT) |
| **机器学习可解释性、可信性与法规合规** | 4 | 机器“忘记”(Machine Unlearning)、反事实解释、可解释 K‑Means、价值审视 (Values in ML) |
| **图结构学习与图生成** | 10 | Graph Gaussian Process、Evolving‑GGP、时序知识图谱、超复数嵌入、GraphVAE+核、GraphAnoGAN、Diff2Dist、GNN Ensembles、Dual GNN、子图 Principal Subgraph |
| **跨域/迁移学习与模型库利用** | 4 | 无监督域适配、SCARF（随机特征腐蚀）、Zoo‑Tuning、跨域误差最小化 |
| **噪声标签、鲁棒学习与样本筛选** | 5 | INN、Adaptive Sample Selection、Self‑Contrastive、Robust Bandit (ROFU)、自监督对抗学习 (SCARF) |
| **强化学习的新理论与算法** | 6 | 层次 RL for LS‑MDP、Curious Explorer、收敛 DQN (C‑DQN)、Policy‑aware 对抗数据增强、层次 RL、RL 的探索策略、TD‑RL 与 PAC 收敛 |
| **元学习、选择性学习与指数权重** | 4 | MAML‑Contrastive、Train‑Validation 划分视角、Selective Learning（Hybrid Exponential Weights） |
| **生成模型的进阶** | 4 | Diffusion Prior + VAE、CLPF（连续潜在过程流）、GeoT（几何感知 Transformer）、分子生成（Principal Subgraph） |
| **联邦学习与分层协作** | 3 | pFedGP、UAV‑assisted HN‑PFL、个性化 GP |
| **公平性、价值观与伦理审视** | 3 | Subgroup Fairness in GNN、Non‑Comparative Fairness、Values Encoded in ML |
| **其它理论/工具** | 7 | 在线凸优化（随机顺序模型）、最优率、解释性 K‑Means、自动化教师大小、Batch Normalization + Weight Decay 的周期行为、指数权重选择学习、深度多代理 RL 调研、贝叶斯置信传播网络 (BCPNN) |

> **科普提示**：本报告的每一篇论文，都围绕 **“如何让机器学习模型更聪明、更可靠、更公平、更易解释”** 这几大核心诉求展开。下面的章节按主题把每篇工作“拆解”，帮助非专业读者快速把握研究亮点与实际意义。

---

## 2️⃣ 代表性工作与核心贡献（按主题划分）

### 2.1 AI 与边缘/物联网在健康/安全场景的落地  
| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|------------|
| **FallDeF5** (5G + DGRU) | 首创将 **深度门控循环单元 (DGRU)** 与 **移动边缘计算 (MEC)** 融合，用于 **老年跌倒检测**。在 5G 环境下实现低延迟、低带宽的 IoMT 数据处理。 | DGRU 通过门控机制有效抑制梯度消失，同时参数量大幅削减，适合时间序列 IoMT 数据。 | 在两个公开跌倒数据集上实现**最高准确率**，显著领先现有 DL 方法。 |
| **Deep Inertial Navigation** (连续域适配 + OT) | 针对 **机器人惯性导航** 的传感器位姿变化，提出 **连续域自适应** 与 **最优传输 (Optimal Transport)** 的联合学习框架，显著提升跨位姿的鲁棒性。 | 通过 OT 将不同传感器位置的特征对齐，并在训练中加入 **连续域适配层**；对比基线的对抗适配，效果更佳。 | 发布全新机器人惯性导航数据集，实验显示在 **不同传感器布置** 下的定位误差显著降低。 |

> **为何重要？** 5G+MEC 与连续域适配均是 **边缘 AI** 的关键技术——把算力搬到离数据源更近的地方，降低时延，提升实时安全服务的可靠性。

---

### 2.2 机器学习可解释性、可信性与法规合规  
| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|------------|
| **Certifiable Machine Unlearning for Linear Models** | 系统评测三种 **近似机器忘记 (unlearning)** 方法在 **效率‑有效性‑可证明性** 三维权衡，并提出 **在线误差监控** 策略决定何时需要全量再训练。 | 对 6 大真实数据集进行统一实验流水线，量化删数据比例、分布对模型的影响。 | 实证展示 **误差阈值触发** 能有效控制近似忘记累计误差。 |
| **Counterfactual Explanations for Arbitrary Regression Models** | 将 **反事实解释 (CFE)** 推广到 **任意回归模型**，采用 **贝叶斯优化** 与 **可微分潜能函数**，实现全局收敛并支持稀疏、可执行的反事实。 | 证明 CFE 存在性是 NP‑complete，搜索过程是 CLS‑complete，提出 **期望改进 + 指数多项式 (EP) 采集函数**。 | 在多个真实回归基准上，展示 **更高的样本效率** 与 **更精确的解释**。 |
| **Near‑Optimal Explainable k‑Means for All Dimensions** | 为 **可解释聚类**（基于轴平行超平面）提供 **几乎最优的近似误差上界**，并证明在任意维度下该上界是最优的（仅差多项式对数因子）。 | 基于 **决策树划分** 的可解释约束，构造 **k^{1‑2/d}·polylog(k)** 近似因子；对于 2‑D 数据给出 **O(log k log log k)** 的改进。 | 在合成与真实数据上实验验证误差提升 **1‑2 个数量级**。 |
| **The Values Encoded in Machine Learning Research** | 首次系统化 **价值审视**：通过人工标注 100 篇高引用 ML 论文的 **项目动机、正向价值、负向后果、机构来源**。发现 **性能、泛化、效率、创新** 是最常被提升的价值，而 **社会需求、负面影响** 常被忽视。 | 采用 **文本标注 + 价值词典**，并通过 **线性回归** 分析价值与引用/机构的关联。 | 揭示 **技术价值倾向于集中在提升模型性能**，并指出 **学术与商业利益的紧密耦合**。 |

> **科普解释**：机器学习模型“忘记”某些数据（隐私法规）需要 **可验证** 的方法；反事实解释帮助普通人了解 **“如果…会怎样”** 的因果关系；可解释聚类让非技术决策者看到 **“为何分为这些组”**；而价值审视提醒我们 **研究动机与社会责任** 的平衡。

---

### 2.3 图结构学习与图生成（是本日篇幅最多的主题）  

| 方向 | 代表性论文 | 关键方法 | 实验与效果 |
|------|-----------|----------|------------|
| **动态图‑GP** | **Evolving‑Graph Gaussian Processes** | 在 **Graph Gaussian Process** 中加入 **时间演化核**，学习顶点状态随时间的转移函数。 | 在时序回归基准（如交通流、气候）上优于静态 GGP。 |
| **子图驱动的分子生成** | **Molecule Generation by Principal Subgraph Mining and Assembling** | 定义 **Principal Subgraph**，利用 **merge‑and‑update** 自动发现频繁子结构；两步 **序列子图预测 + 全局组装**。 | 基于 **GraphVAE**，在分布学习与属性约束优化上超越 SOTA。 |
| **时序知识图谱** | **Leveraging Static Models for Link Prediction in Temporal Knowledge Graphs** | **SpliMe** 通过对原始三元组进行 **切片 (splitting)**，让 **静态嵌入模型** 能直接处理时间信息。 | 在多组时序 KGE 基准上 **匹配/超越** 最新时序模型；还指出评估流程的潜在漏洞。 |
| **超复数嵌入** | **Convolutional Hypercomplex Embeddings for Link Prediction** | 提出 **QMult / OMult**（四元数/八元数版 DistMult/ComplEx）以及 **ConvQ / ConvO**（卷积+超复数残差结构）。 | 在 **WN18RR、FB15K‑237、YAGO3‑10** 等 7 份数据集上取得 **最新最优**，尤其在大图上优势明显。 |
| **图生成的全局‑局部协同** | **Generating the Graph Gestalt: Kernel‑Regularized Graph Representation Learning** | 在 **VAE** 中加入 **图核 MMD** 项，约束 **全局结构**；同时保留 **局部链接重构**。 | 与主流 **GraphVAE / GAN** 对比，生成的图在 **度分布、聚类系数** 上提升 **1‑2 个数量级**。 |
| **异常快照检测** | **GraphAnoGAN** | 采用 **生成‑判别对抗框架**：生成器学习异常快照分布，判别器判断真伪。 | 在 4 个真实网络上 **Precision 提升 28.29%、Recall 提升 22.01%**。 |
| **谱学边权学习** | **Diff2Dist** | 将 **Graph Diffusion Distance** 参数化为可微分的 **边权函数**，通过 **对比损失** 学习区分野生型与突变体植物图像。 | 训练后 k‑NN 分类精度显著提升；还能对 **细胞分裂模拟器** 参数进行反向匹配。 |
| **GNN 规模化** | **On Graph Neural Network Ensembles for Large‑Scale Molecular Property Prediction** | 在 **OGB‑LSC** PCQM4M‑LSC 数据集上构建 **GIN + Bayesian NN + DiffPool** 三模型集成，利用 **不确定性** 选取难预测分子。 | 超越基线 **7.6%**，并提供主动学习的 **不确定性指标**（Pearson 0.5181）。 |
| **GNN 公平性与子群泛化** | **Subgroup Generalization and Fairness of Graph Neural Networks** | 通过 **PAC‑Bayes** 分析在 **非 i.i.d.** 节点任务上 GNN 的 **子群误差**，揭示 **训练子群与测试子群距离** 对公平性的决定性影响。 | 多模型实验验证理论预测，呼吁 **训练节点选择** 对公平学习至关重要。 |
| **双 GNN** | **Dual GNNs: Graph Neural Network Learning with Limited Supervision** | **双路结构**：主 GNN 使用原图，辅 GNN 通过 **光谱聚类** 重建新图；两者端到端联合优化。 | 在 **标签稀缺、图结构噪声** 场景下显著提升节点分类准确率。 |

> **科普点拨**  
> - **图结构** 是社交网络、分子、交通、知识图谱等多领域的共同骨架。  
> - **动态图‑GP** 让模型能够随时间学习 **“节点怎么演化”**，适用于气象、金融等时序预测。  
> - **超复数嵌入**（四元数、八元数）相当于在 **向量空间里加入额外旋转自由度**，帮助模型捕捉更复杂的关系。  
> - **图生成的全局‑局部协同** 类似于 “先设计整体形状，再绘制细节”，让生成的网络更符合真实世界统计特征。  

---

### 2.4 跨域/迁移学习与模型库利用  

| 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **Cross‑domain error minimization for unsupervised domain adaptation** | 通过 **统一优化框架** 同时最小化 **源错误、特征分布差、标签函数差**（即跨域错误），并使用 **结构化目标域伪标签 + curriculum 学习** 解决错误累积。 | 兼顾 **特征对齐** 与 **标签对齐**，突破仅靠特征不变性的局限。 | 多个跨域视觉基准（如 Office‑31）上 **显著超越** 现有 SOTA。 |
| **SCARF** (Self‑Supervised Contrastive Learning using Random Feature Corruption) | 在 **表格数据** 上首次使用 **随机特征腐蚀** 生成对比视图，实现 **自监督预训练**。 | 对 69 个 OpenML‑CC18 数据集均提升 **全监督** 与 **半监督** 分类精度，且对 **标签噪声** 鲁棒。 | 与 **自编码器**、其他对比学习方法对比，优势明显。 |
| **Zoo‑Tuning** | 提出 **自适应模型聚合**：在
