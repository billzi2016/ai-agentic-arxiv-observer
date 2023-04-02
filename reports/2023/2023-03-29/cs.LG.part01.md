# 2023-03-29 · cs.LG · Part 1/1

> 论文数：49 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑03‑29  cs.LG  当日研究动态报告**  
（共 49 篇论文，按照研究主题划分，提供每篇的核心贡献、方法特征、实验对象或应用场景，兼顾科普阐释）

---

## 1. 引言概述
3 月底的 **cs.LG**（机器学习）板块呈现出四大热点：

1. **隐私保护与对抗安全**——围绕差分隐私（DP）查询复杂度、个性化隐私预算、对抗攻击在时序预测与图结构上的脆弱性展开。  
2. **公平性、联邦学习与数据价值**——从客户端贡献估计到公平数据估值，再到统一的公平学习框架，强调在多方协同训练中兼顾性能与公平。  
3. **图神经网络与图结构学习**——包括何时进行 GNN 预训练、图融合注意力、异构图时空建模、图攻击预算分配等，对图数据的可迁移性、可解释性和效率进行系统化探讨。  
4. **可解释性、稳健解释、及训练技巧**——提出分布鲁棒解释、局部解释、权重极性、Lipschitz 损失等新方法，力图在模型透明度、鲁棒性与训练效率之间取得平衡。

此外，还出现了 **医学/生物信息**（EEG‑BCI、扩散 MRI、蛋白序列设计）、**强化学习安全**（物理约束的 DRL）、以及 **具体行业应用**（体育表现预测、风电功率、期货高频预测、过程挖掘、气象后处理）等多元化方向。

下面按照上述主题逐篇展开。

---

## 2. 隐私保护与对抗安全

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 实验/数据 | 关键结论 |
|------|----------|----------|----------|-----------|----------|
| **[1]** | *On the Query Complexity of Training Data Reconstruction in Private Learning* | 首次给出 **$(\varepsilon,\delta)$‑DP** 学习器在 **白盒攻击** 下重构训练数据所需查询次数的 **下界**，并对 **Rènyi DP**、**Metric DP** 给出对应下界。 | 通过极小化-极大化（min‑max）分析，得到对 **ε**, **δ**, **α** 的显式函数；在无界高维空间使用 **Metric DP** 框架。 | 任意紧凑度量空间的训练集，理论证明兼数值仿真。 | 下界在所有 ε≥0、δ∈[0,1] 下 **最小化极值**，说明现有私有学习者在查询次数上已接近极限。 |
| **[20]** | *Targeted Adversarial Attacks on Wind Power Forecasts* | 揭示基于 **LSTM** 与 **CNN** 的风电功率预测模型在 **目标/半目标/不定向** 对抗攻击下的脆弱性，并提出 **TARS**（Total Adversarial Robustness Score）评价指标。 | 对 LSTM（单风电场）和 CNN（德国全境）分别施加 FGSM、PGD 等攻击；对抗训练用于提升鲁棒性。 | 公开风电功率时序数据（德国 2019‑2020），共 2 种模型、3 种攻击。 | LSTM 天然较鲁棒（TARS >0.78），CNN 若不进行对抗训练几乎失效（TARS <0.10），对抗训练可将 TARS 提升至 ≥0.46。 |
| **[21]** | *Protecting Federated Learning from Extreme Model Poisoning Attacks via Multidimensional Time Series Anomaly Detection* | 提出 **FLANDERS**：将每轮客户端模型更新视作 **矩阵自回归时间序列**，利用异常检测筛除大规模模型投毒。 | 服务器维护 **矩阵自回归（MAR）** 预测模型；通过残差异常阈值过滤恶意更新。 | 多种非 i.i.d. 联邦设置，攻击包括 **Model Poisoning**, **Label Flipping**，共 5 套数据集。 | 在高比例恶意客户端（>50%）下，FLANDERS 与常规聚合器联合使用可将全局准确率提升 12%‑30%。 |
| **[42]** | *Have it your way: Individualized Privacy Assignment for DP‑SGD* | 将差分隐私预算从 **统一** 变为 **用户个性化**，提出 **IDP‑SGD**（Individualized DP‑SGD），在采样与噪声注入上实现差分隐私的 **细粒度控制**。 | 修改 DP‑SGD 的采样概率，使高隐私需求样本被更少采样；噪声标准差随样本隐私预算自适应调节。 | 多个公开数据集（MNIST、CIFAR‑10、Purchase100），比较统一 DP‑SGD 与 IDP‑SGD。 | 在保持相同整体隐私预算 (ε) 的情况下，IDP‑SGD 能提升模型精度 1.5%‑4%。 |
| **[48]** | *Towards Reasonable Budget Allocation in Untargeted Graph Structure Attacks via Gradient Debias* | 通过理论与实验证明 **负交叉熵** 目标在图结构无目标攻击中会把攻击预算浪费在低置信度的错误节点上，提出 **Gradient‑Unbiased** 目标函数实现 **预算均衡**。 | 目标函数不依赖节点置信度，梯度幅度对所有节点统一；实验在灰盒 **Poisoning** 场景下进行。 | Cora、Citeseer、Pubmed 等节点分类基准；对比原始交叉熵与新目标。 | 在相同攻击预算下，新目标可将攻击成功率提升 8%‑15%，且不需调参。 |

**趋势解读**  
- **理论下界**（[1]）与 **实用防御**（[21]、[42]）同步展开，显示社区正从“**攻击可行性**”转向“**防御可定制**”。  
- 对 **时序/图结构** 的对抗研究（[20]、[48]）凸显 **跨模态安全** 的迫切需求。  
- **隐私预算个性化**（[42]）可能成为未来 **差分隐私** 工具链的标准配置。

---

## 3. 公平性、联邦学习与数据价值

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 实验/数据 | 关键结论 |
|------|----------|----------|----------|-----------|----------|
| **[11]** | *Fair Federated Medical Image Segmentation via Client Contribution Estimation* | 同时优化 **协作公平**（贡献奖励）和 **性能公平**（各客户端性能均衡），提出 **FedCE**：基于梯度方向差异和预测误差估计贡献并作加权聚合。 | 贡献估计 → **梯度空间**（方向差）+ **数据空间**（Aux‑model 误差）；聚合权重即贡献比例。 | 两个真实医学分割数据集（BraTS、Prostate MR），比较 FedAvg、q‑FedAvg、FedCE。 | FedCE 在全局 Dice 提升 3%‑5%，且客户端间性能差异 ↓30%，公平性指标显著改善。 |
| **[19]** | *Fairlearn: Assessing and Improving Fairness of AI Systems* | 开源 **fairlearn** 库，提供 **公平度量**（e.g., demographic parity、equalized odds）及 **减偏算法**（post‑processing、reweighting）。 | 采用 **API 统一**；集成 **AIF360** 思想，强调 **社会技术共生**。 | 多个公开数据集（Adult, COMPAS, Credit），演示评估与调优流程。 | 通过 **GridSearch** 调整公平约束，可在保持 1%‑2% 性能损失的前提下显著提升公平指标。 |
| **[35]** | *Fairness‑Aware Data Valuation for Supervised Learning* | 提出 **FADO**：在 **数据价值评估** 中引入 **公平性**，使用 **熵‑基** 评价同时促进性能与公平。 | 计算每条训练样例对 **模型误差** 与 **公平损失** 的贡献，形成综合价值分数；可用于 **主动学习**、**不公平数据剔除**。 | 多个二分类数据集（Adult, German Credit, COMPAS）。 | 在保持 0.5%‑1% 准确率损失的情况下，公平指标提升近 40 p.p.（p.p. = percentage points）。 |
| **[41]** | *Federated Learning for Heterogeneous Bandits with Unobserved Contexts* | 研究 **联邦多臂上下文 bandit**（上下文不可观测），提出 **Elimination‑Based** 联邦算法并给出 **线性奖励** 的 regret 上界。 | 通过 **特征向量变换** 将隐藏上下文映射为可观测分布；中心服务器进行 **参数同步**。 | 合成数据、Movielens 评分数据。 | 与本地独立学习相比，累计 regret 减少约 25%；可推广至非 i.i.d. 客户端。 |

**趋势解读**  
- **公平与贡献双向优化** 正在成为 **联邦学习** 的新标准（[11]），尤其在 **医学图像** 这类高风险领域。  
- **数据价值** 的公平视角（[35]）表明 **数据中心主义** 正向 **公平中心主义** 转变。  
- **工具化**（fairlearn）与 **理论化**（[41]）同步推进，帮助科研者快速落地公平/协作评估。

---

## 4. 图神经网络与图结构学习

### 4.1 何时进行 GNN 预训练 —— 理论框架

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 实验/数据 | 关键结论 |
|------|----------|----------|----------|-----------|----------|
| **[7]** | *When to Pre‑Train Graph Neural Networks? From Data Generation Perspective!* | 提出 **W2PGNN** 框架，通过 **graphon 基** 拟合预训练数据分布，量化下游任务可由 **graphon 生成空间** 产生的概率，从而判断是否值得预训练。 | 1) 将预训练图映射到 **graphon 基**；2) 生成空间的 **凸组合** 表示潜在下游分布；3) 计算 **生成概率** 作为可行性指标。 | 多类图数据集（OGB‑MolPCBA、Proteins, Cora），对比预训练 vs. 从头训练。 | 当生成概率 > 0.6 时，预训练提升 4%‑9%；若概率低，则预训练可能产生负迁移。 |
| **[15]** | *Futures Quantitative Investment with Heterogeneous Continual Graph Neural Network* | 在 **期货高频交易** 场景引入 **异构连续学习 GNN**（STGNN）融合 **时间序列** 与 **跨合约关联**，并使用 **互信息** 计算参数重要性防止 **灾难性遗忘**。 | 三任务（MA 回归、gap 回归、变点检测）→多任务共享 STGNN；参数重要性基于 **MI(原始观察, 特征)**。 | 49 种中国产品期货；与 LSTM、Transformer、传统因子模型比较。 | 综合预测误差下降 12%‑15%，并有效抑制持续学习过程中的 **CF**。 |
| **[27]** | *GRAF: Graph Attention‑aware Fusion Networks* | 解决 **多网络异构融合** 问题：在节点层引入 **node‑level attention**，在网络层引入 **association‑level attention**，随后 **加权融合** 并可选 **边删减**。 | 1) 多网络输入 → **注意力加权邻居聚合**；2) **网络融合**（加权边）→ **GCN** 进行下游任务。 | 四个跨域数据集（BioGRID、DBLP
