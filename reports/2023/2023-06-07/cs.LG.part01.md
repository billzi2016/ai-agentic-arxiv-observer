# 2023-06-07 · cs.LG · Part 1/1

> 论文数：81 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑06‑07  cs.LG 研究动态报告（第 1/1 部分，共 81 篇）**  
（全部基于论文标题与摘要，未进行任何外延推断；专有名词、模型、数据集、方法名称均按照原文保留英文原词）

---

## 一、当日热点研究方向概览

| 方向 | 论文数量 | 关键技术/模型 | 典型代表 |
|------|--------|--------------|----------|
| **模型鲁棒性 & 隐私** | 12 | Out‑of‑Distribution (OoD) 检测、Membership‑Inference、Adversarial 检测、Sharpness‑Aware Minimization (SAM)、分布式鲁棒性、局部隐私均值估计、模型水印 | ① L2 Normalization for OoD (1) ② Multi‑class adaptive MIA (7) ③ Adversarial Sample Detection via Neural Transport (24) ④ Normalization Layers are All That SAM Needs (21) ⑤ Fast Optimal Locally Private Mean Estimation via Random Projections (38) ⑥ On the Reliability of Watermarks for LLMs (60) |
| **公平性 / Bias 缓解** | 6 | 消除图神经网络偏差、Multi‑Sensitive‑Attribute Reweighting、动态人口迁移、Triplet‑Loss 折叠、Fair Column Subset Selection、Bias‑aware采样 | ① BeMap (6) ② M³Fair (9) ③ FairMigration (18) ④ A Fair Classifier Embracing Triplet Collapse (31) ⑤ Fair Column Subset Selection (42) |
| **高效/分布式训练** | 10 | Mixture‑of‑Experts 路由、Federated Diffusion、分布式准牛顿 (DQN)、交替最小化、随机路径图训练 (GERN)、Quasi‑Newton、局部私有学习、快速 BO（SAWEI）、可训练的图框架、分布式对抗学习 | ① Patch‑level routing in MoE (2) ② Phoenix (4) ③ Quasi‑Newton Updating for Large‑Scale Distributed Learning (8) ④ Efficient Alternating Minimization (15) ⑤ GERN (80) ⑥ Self‑Adjusting Weighted Expected Improvement (25) |
| **图神经网络 & 图学习理论** | 9 | 偏差放大、双层超图、异构图、图帧、稀疏图可转移性、解释性 (XInsight)、反事实推理 (INDUCE) | ① BeMap (6) ② DualHGNN (19) ③ Permutation Equivariant Graph Framelets (26) ④ Limits, approximation and size transferability for GNNs on sparse graphs via graphops (43) ⑤ XInsight (74) ⑥ INDUCE (81) |
| **生成模型 / Diffusion** | 8 | 扩散模型在结构化数据、联邦生成、潜在扩散、评价指标缺陷、Reward‑Soup、Multi‑modal Latent Diffusion | ① Phoenix (4) ② A Comprehensive Survey on Generative Diffusion Models for Structured Data (12) ③ Multi‑modal Latent Diffusion (39) ④ On the Design Fundamentals of Diffusion Models: A Survey (50) ⑤ Rewarded soups (41) ⑥ Exposing flaws of generative model evaluation metrics (64) |
| **主动学习 / 标注效率** | 3 | NTK‑Clustering‑Pseudo‑Labels、EV‑GP 训练‑免费、伪标签聚类 | ① NTKCPL (5) ② Training‑Free Neural Active Learning with Initialization‑Robustness Guarantees (40) |
| **强化学习 / 离线 RL** | 4 | 对称动态模型、SARSA 随机终止、Self‑Competition、Bisimulation 观测迁移 | ① Look Beneath the Surface: Exploiting Fundamental Symmetry for Sample‑Efficient Offline RL (20) ② Convergence of SARSA with linear function approximation (51) ③ Policy‑Based Self‑Competition for Planning Problems (32) ④ Generalization Across Observation Shifts in Reinforcement Learning (56) |
| **科学计算 / 运营模型** | 6 | En‑DeepONet (神经算子)、Chaotic Dynamics 重构、符号密度估计、控制优化、Symbolic Regression、矩阵完成利用观测偏差 | ③ Enrichment approach for neural operators (3) ③ Generalized Teacher Forcing for Chaotic Dynamics (33) 10 MESSY Estimation (10) 65 Scalable Neural Symbolic Regression using Control Variables (65) 70 Exploiting Observation Bias to Improve Matrix Completion (70) |
| **工具 / 基础设施** | 4 | 城市计算工具箱、Git‑Theta、学生编程提示基准、气候 BO 基准 | 13 UCTB (13) 48 Git‑Theta (48) 52 StudentEval (52) 30 Bayesian Optimisation Against Climate Change (30) |
| **其他** | 13 | 目标‑条件 GFlowNets、LT‑SSL、低秩近似、模型交互、特征选择、模型水印、解释性聚类、行为模型评估等 | 57 Goal‑conditioned GFlowNets (57) 58 Flexible Distribution Alignment (58) 15 Weighted Low Rank Approximation (15) 75 Interaction of Models, Data, and Features (75) 79 Sparse Linear Centroid‑Encoder (79) 73 Interpretable Deep Clustering for Tabular Data (73) 72 How to Evaluate Behavioral Models (72) 45 Adaptive Gradient‑Based Outlier Removal (45) 46 Hardness of Deceptive Certificate Selection (46) 67 Parkinson Sub‑Types (67) 66 Automatic Retrieval of US Views (66) |

> **总体趋势**  
> 1. **极简鲁棒性方法**（如 L2 归一化、仅对归一化层做 SAM）受到关注，说明社区在追求“无需额外数据/损失函数”的轻量化方案。  
> 2. **公平性深入到图神经网络的消息传递层**（BeMap）以及多属性权重再平衡（M³Fair），表明偏差放大机制被系统性建模。  
> 3. **分布式/联邦学习继续向生成模型渗透**（Phoenix、Fast Locally Private Mean Estimation），重点在通信压缩、非 IID 数据处理。  
> 4. **Diffusion 仍是生成模型的核心**，但评价指标与真实人类感知之间的差距被揭露（Exposing flaws of generative model evaluation metrics），推动新特征提取器（DINOv2‑ViT）和跨模态潜在扩散的研究。  
> 5. **主动学习从“基于 loss”向“基于模型不确定性/初始化稳健性”迁移**（EV‑GP），反映在数据标注成本极高的实际场景中的需求。  
> 6. **图学习理论的“图ops”框架出现**，为稀疏图的可转移性提供了严谨的上界，预示理论工作将进一步指导大规模图模型的设计。  
> 7. **跨学科的科学机器学习（神经算子、符号回归、混沌系统重构）取得显著精度提升**，暗示深度学习正向更高精度、可解释的物理建模迈进。

---

## 二、代表性工作细分与核心贡献

### 1️⃣ 模型鲁棒性 & 隐私

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/理论支撑 |
|------|----------|----------|----------|--------------|
| **[1]** | *Exploring Simple, High Quality Out‑of‑Distribution Detection with L2 Normalization* | 仅通过在特征空间做 L2 归一化即可实现竞争性的 OoD 检测。 | 代码实现只需两行；无需额外 loss、数据增强或 outlier exposure。训练 60‑100 epochs 即可逼近 SOTA 2% AUROC。 | 提供理论说明（归一化后特征分布倾向于球面），在 5 种网络结构、3 套 ID 数据上验证。 |
| **[7]** | *Membership inference attack with relative decision boundary distance* | 提出多目标 HopSkipJump 攻击，遍历所有类的决策边界并使用相对距离作为成员分数。 | 改进标签‑only 场景，解决随机初始图像导致的边界距离不稳定问题。 | 在 CIFAR‑10/100 上显著提升 true‑positive rate，尤其在低 false‑positive 区域。 |
| **[21]** | *Normalization Layers Are All That Sharpness‑Aware Minimization Needs* | 只对归一化层的参数进行 SAM 对抗扰动，即可超越对所有参数扰动的 SAM。 | 参数占比约 0.1%；在 ResNet‑BN 与 ViT‑LN 上均有效。 | 与多种 SAM 变体对比实验，证实仅归一化层的稀疏扰动是关键因素。 |
| **[24]** | *Adversarial Sample Detection Through Neural Network Transport Dynamics* | 将神经网络视为离散动力系统，利用层间向量场差异检测对抗样本，并在训练时正则化向量场提升检测性能。 | 提供基于动力学的检测指标，兼容多种攻击。 | 与多种现有检测器在已见/未见攻击上进行对比，展示更高检出率。 |
| **[38]** | *Fast Optimal Locally Private Mean Estimation via Random Projections* | 通过随机低维投影 + 正则化单位向量（PrivUnitG）实现局部私密均值估计，通信/计算均为最优（1+o(1) 误差因子）。 | 投影矩阵跨设备相关化实现服务器端快速聚合。 | 理论误差上界分析；在私有均值估计与联邦学习实验中验证高效性。 |
| **[60]** | *On the Reliability of Watermarks for Large Language Models* | 系统评估 LLM 水印在人类改写、机器改写、混合文档中的鲁棒性。 | 发现即使强改写，仍可在约 800 token 后检出（FPR=1e‑5）。提出针对短片段的检测方案。 | 大规模实验覆盖多种攻击，提供实用检测阈值。 |
| **[16]** | *Optimal Transport Model Distributional Robustness* | 将分布鲁棒性搬到模型空间：在 Wasserstein 球上搜索最坏模型分布，可统一 SAM、Sharpness‑Aware、贝叶斯 NN 等。 | 理论框架可灵活嵌入单模型、集成、贝叶斯网络；证明 SAM 为 Dirac‑case 的特例。 | 在多种网络结构上实验，显著提升对抗与分布漂移鲁棒性。 |
| **[23]** | *Stochastic Collapse: How Gradient Noise Attracts SGD Dynamics Towards Simpler Subnetworks* | 发现 SGD 噪声导致网络自动收缩到稀疏 / 低秩子网络（不变集），提供噪声‑曲率竞争的数学条件。 | 解释为何大 LR 长时间训练有助于泛化；在线性教师‑学生模型中验证。 | 通过理论证明与实证观察，展示噪声对简化网络结构的“吸引”效应。 |
| **[45]** | *Learning with Noisy Labels by Adaptive Gradient‑Based Outlier Removal* | 训练期间动态比较批梯度与单样本梯度，决定样本是否参与当前更新（自适应去除噪声样本）。 | 避免一次性硬删除导致信息丢失；对噪声样本的影响随训练阶段自适应。 | 在多个公开噪声标签数据集上对比固定去除方法，表现更稳健。 |
| **[46]** | *Hardness of Deceptive Certificate Selection* | 证明在交互式分类框架中，利用 Asymmetric Feature Correlation（AFC）构造误导证书是 NP‑hard，且难以近似。 | 为交互式可解释模型提供安全性理论下界。 | 通过归约与 Dense‑vs‑Random 猜想给出硬度证明。 |
| **[58]** | *Flexible Distribution Alignment (FlexDA) – ADELLO* | 在长尾半监督学习中自适应估计未标记数据分布并进行 logit‑adjusted 对齐，同时加入蒸馏一致性。 | 完全端到端、一次性对齐、兼顾校准。 | 在 CIFAR‑100‑LT、STL‑10‑LT、ImageNet‑127 上显著超越 SOTA。 |

### 2️⃣ 公平性与偏差缓解

| 编号 | 论文标题 | 核心贡献 | 方法亮点 |
|------|----------|----------|----------|
| **[6]** | *BeMap: Balanced Message Passing for Fair Graph Neural Network* | 通过 1‑hop 邻居的种族/属性平衡抽样，防止消息传递放大偏差；提供理论与实验证明。 |
| **[9]** | *M³Fair: Mitigating Bias in Healthcare Data through Multi‑Level and Multi‑Sensitive‑Attribute Reweighting Method* | 将 Reweighting 扩展至多属性、多层级，解决交叉属性（intersectional）偏差；在真实医学数据集上实现显著公平提升。 |
| **[18]** | *Migrate Demographic Group For Fair GNNs* | 引入动态人口组迁移 (FairMigration)：先用自监督学习调整群体划分，再在固定的新群体上做对抗公平学习。 |
| **[31]** | *A Fair Classifier Embracing Triplet Collapse* |
