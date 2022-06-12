# 2022-06-08 · cs.LG · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑06‑08 cs.LG 论文动态报告  
（共 48 篇，全部来自 **Machine Learning** 类别）  

> 本报告严格依据摘要内容撰写，所有专有名词（模型、数据集、方法）均保留英文原形。报告以主题划分，先概述共性，再逐篇阐释核心贡献、方法要点、实验场景与应用方向，旨在帮助非专业读者快速把握当天的研究热点与技术趋势。

---

## 1. 不确定性估计、鲁棒性与安全（共 9 篇）

| 号 | 论文 | 关键贡献 |
|---|------|----------|
| **1** | *Ensembles for Uncertainty Estimation: Benefits of Prior Functions and Bootstrapping* | 证明 **prior functions** 能显著提升集合模型在所有输入上的联合预测质量；**bootstrapping** 在信噪比随输入变化时进一步改善不确定性估计。提供理论与实验双重支撑。 |
| **8** | *Toward Certified Robustness Against Real-World Distribution Shifts* | 首创 **神经‑符号 verification 框架**：利用生成模型学习真实的分布漂移；针对 sigmoid 激活的难点，提出基于 **counter‑example‑guided abstraction refinement** 的元算法，实现对 MNIST、CIFAR‑10 上的分布漂移进行可证鲁棒性验证。 |
| **14** | *LADDER: Latent Boundary‑guided Adversarial Training* | 在 **latent space**（而非输入空间）引入基于 SVM 产生的 **decision‑boundary 法向** 扰动，生成高质量对抗样本；在 MNIST、SVHN、CelebA、CIFAR‑10 上实现 **标准准确率‑鲁棒性** 更佳的两阶段折衷。 |
| **20** | *Action Noise in Off‑Policy Deep Reinforcement Learning: Impact on Exploration and Performance* | 系统评估 **Gaussian** 与 **Ornstein‑Uhlenbeck** 两类噪声、不同噪声尺度与衰减策略对探索范围（提出新度量 **X_Urel**）以及最终回报的影响，给出环境依赖的经验性噪声选择准则。 |
| **41** | *Beyond the Edge of Stability via Two‑step Gradient Updates* | 解析 **两步梯度更新** 在 “Edge of Stability” 区域的收敛条件，给出涉及三阶导数的局部判据，并在矩阵分解实验中观察到 **period‑2** 轨道，提供对大学习率梯度下降的理论解释。 |
| **48** | *Benchmarking Bayesian Neural Networks and Evaluation Metrics for Regression Tasks* | 第一次对 **多种 BNN 近似推断** 方法在回归任务上进行系统化评测，使用 **coverage、predictivity、kernel Stein discrepancy、maximum mean discrepancy** 等指标，发现 **预测好但不可靠的置信区间** 常见，并指出仅凭 KSD 评价不足。 |
| **23** | *Efficient Resource Allocation with Fairness Constraints in Restless Multi‑Armed Bandits* | 在 **RMAB** 框架中加入 **公平约束**（确保不同“臂”得到公平资源），提出规划与学习算法，理论证明公平约束不会显著牺牲效率，实验验证其可行性。 |
| **29** | *How unfair is private learning ?* | 给出 **隐私‑公平不可兼得** 的负结果：在长尾分布数据上，**差分隐私** 与 **少数族群精度提升** 互斥；放宽整体精度可在严格隐私下实现公平。实验覆盖 CIFAR‑10、CelebA、Law‑School 等。 |
| **34** | *Balanced background and explanation data are needed in explaining deep learning models with SHAP* | 发现 **SHAP** 解释受背景/解释数据分布不平衡影响，提出构造 **类平衡** 的背景与解释集的做法，可显著降低 beeswarm 图中的异常噪声并提升重要特征排序的判别力（MIMIC‑III 住院死亡预测实验）。 |

**共性与趋势**  
1. **从输入空间向潜在空间/符号层面迁移**：LADDER、LADDER 与 *certified robustness* 通过对 latent 特征/符号模型进行约束，突破传统基于像素或 logits 的防御。  
2. **理论分析与实证验证并重**：Ensemble‑prior/bootstrapping、Two‑step GD、RMAB‑fairness、隐私‑公平等均提供 **收敛/下界/不可能性** 的定理，配合大规模实验。  
3. **评测基准化**：BNN Benchmark、SHAP 数据平衡实验、Action‑Noise 归纳准则等显示社区正向 **标准化评估** 迈进。  

---

## 2. 图神经网络、图结构学习与图上推理（共 7 篇）

| 号 | 论文 | 关键贡献 |
|---|------|----------|
| **2** | *Alternately Optimized Graph Neural Networks* | 将半监督节点分类的 **双层优化** 视为交替优化问题，提出 **交替优化框架** 大幅降低计算与内存开销，实验表明在保持或提升精度的同时实现效率提升。 |
| **3** | *Neural Bandit with Arm Group Graph* | 将 **上下文多臂赌博** 中的臂划分为 **Arm Group Graph (AGG)**，利用 **GNN** 学习组间关联；在上层使用 **UCB** 与 **over‑parameterized neural net** 估计奖励，给出 **近最优 regret** 以及 GNN 收敛分析。 |
| **9** | *Integrating Symmetry into Differentiable Planning with Steerable Convolutions* | 将 **值迭代** 看作 **Steerable 卷积**（等变算子），在 **VIN** 基础上加入旋转/反射对称性，显著提升 2D/视觉导航、2DOF 操作的训练效率与泛化。 |
| **12** | *Metric Based Few‑Shot Graph Classification* | 将 **简易距离度量学习** 与 **最先进图嵌入器** 结合，实现 **few‑shot 图分类**；通过 **任务‑条件嵌入** 与 **Latent MixUp** 数据增强进一步提升。 |
| **18** | *Motiflets – Simple and Accurate Detection of Motifs in Time Series* | 把 **时间序列 motif** 问题转化为 **k‑Motiflets**（固定出现次数 k 的最相似子序列集合），提供 **精确与近似** 两类算法并配套统计阈值选择，实验表明在多真实数据上优于四种 SOTA 方法。 |
| **40** | *A Survey of Graph‑based Deep Learning for Anomaly Detection in Distributed Systems* | 综述 **图‑基深度模型** 在分布式系统异常检测中的应用，系统分析 **异构/动态图** 的挑战及现有方法的优缺点，为后续工作提供指路图谱。 |
| **44** | *ExpressivE: A Spatio‑Functional Embedding For Knowledge Graph Completion* | 将实体对嵌入为点、关系嵌入为 **超平行四边形** 于 $\mathbb{R}^{2d}$，实现 **全表达** 同时捕获 **层次、组合、对称** 等推理模式，并在 WN18RR 上显著领先。 |

**共性与趋势**  
- **等变性/对称性深入模型层**：Steerable Convs (9) 与 ExpressivE (44) 均把 **几何/空间约束** 直接嵌入网络结构，以提升 **样本效率** 与 **解释性**。  
- **图结构用于决策/探索**：AGG‑UCB (3) 将 **图** 用于建模臂之间的关联，展示图神经网络在 **强化学习/在线决策** 场景的潜力。  
- **小样本图学习**：Few‑shot Graph (12) 与 Motiflets (18) 通过 **度量学习** 与 **统计阈值**，在数据稀缺时仍能保持竞争力，强调 **元学习/增强** 与 **任务‑条件化** 的重要性。  
- **系统级应用**：Survey (40) 以及 ExpressivE (44) 表明图学习正从 **算法创新** 向 **实际系统（分布式、知识图谱）** 迁移。

---

## 3. 联邦学习、个性化与超参数调优（共 4 篇）

| 号 | 论文 | 关键贡献 |
|---|------|----------|
| **4** | *pFL‑Bench: A Comprehensive Benchmark for Personalized Federated Learning* | 首个 **pFL** 基准：>10 份数据集、20+ 方法、统一数据切分与异构设置；提供 **通用容器化评测**（泛化、公平、系统开销、收敛），并开源代码。 |
| **27** | *FedHPO‑B: A Benchmark Suite for Federated Hyperparameter Optimization* | 鉴于 **FL** 环境下超参数搜索的独特性，构建 **FedHPO‑B** 基准套件，覆盖多任务 FL、快速函数评估及可扩展性；实验对比若干 HPO 方法。 |
| **17** | *Hub‑Pathway: Transfer Learning from A Hub of Pre‑trained Models* | 设计 **Hub‑Pathway** 框架，使用 **数据依赖的路径权重** 在输入层决定激活哪些预训练模型，在输出层进行 **路径聚合**；加入 **噪声路径生成** 与 **探索损失**，实现对计算机视觉与强化学习任务的 SOTA 迁移。 |
| **22** | *Sim2real for Reinforcement Learning Driven Next Generation Networks* | 通过 **数字孪生 (Digital Twin)** 缩小 **sim2real** 差距，分析 O‑RAN 场景中 RL 的失效模式；综述当前 **学习‑基** 的补偿技术并提出实现注意事项（数据交互、环境瓶颈、算法设计）。 |

**共性与趋势**  
- **标准化基准的兴起**：pFL‑Bench 与 FedHPO‑B 为 **个性化联邦学习** 与 **联邦超参数优化** 提供统一评测平台，解决了 **数据/实现碎片化** 的痛点。  
- **模型 Hub 与路径选择**：Hub‑Pathway 展示 **多模型协作** 的新范式——通过学习 **数据‑驱动的激活路径** 提升知识复用效率。  
- **从仿真到真实的桥梁**：Sim2real (22) 强调 **数字孪生** 在 5G/Open‑RAN 生态中的价值，为 RL 在工业/通信系统的落地提供了系统视角。

---

## 4. 公平性、隐私与伦理（共 5 篇）

| 号 | 论文 | 关键贡献 |
|---|------|----------|
| **5** | *Fair Classification via Domain Adaptation: A Dual Adversarial Learning Approach* | 首次把 **域适配** 与 **公平学习** 结合：在目标域缺失敏感属性时，从拥有属性的源域 **对抗性适配** 敏感信息，实现公平分类；实验验证在无敏感属性情况下仍能提升公平性。 |
| **23** | *Efficient Resource Allocation with Fairness Constraints in Restless Multi‑Armed Bandits* | 在 **RMAB** 中引入 **公平约束**，并提供相应的 **规划 + 学习** 方法，理论证明公平约束不显著削弱期望回报。 |
| **29** | *How unfair is private learning ?* | 证明在 **长尾分布** 下 **差分隐私** 与 **少数族群精度提升** 冲突；放宽整体精度可在严格隐私下实现公平。丰富的合成、视觉、表格实验支撑理论。 |
| **37** | *What‑is and How‑to for Fairness in Machine Learning: A Survey, Reflection, and Perspective* | 系统回顾 **公平性定义**，关联 **道德/政治哲学**（正义理论），并提供 **流程图** 把任务、数据、预测、影响层面的公平需求对齐；强调 “匹配使命‑手段” 的重要性。 |
| **34** | *Balanced background and explanation data are needed in explaining deep learning models with SHAP* | 虽然主要聚焦 **解释**，但从 **数据不平衡** 视角指出解释公平性问题，提出 **背景/解释数据平衡** 的实用策略。 |

**共性与趋势**  
1. **公平性与隐私的交叉**：两篇理论工作（29、23）表明在约束条件（隐私、资源、RMAB）下实现公平仍有 **可行的理论空间**，但往往需要 **牺牲整体效能**。  
2. **跨域迁移的公平解决方案**：5 通过 **域适配** 让缺失敏感属性的目标域受益，展示 **跨域信息** 在公平学习中的新途径。  
3. **从概念到实践的完整路线图**：37 的 **公平性全景图** 为科研与业务落地提供了 **方法论指南**，与 34 的 **解释公平** 形成呼应，突显 **透明度与公平** 同时重要的趋势。

---

## 5. 强化学习的算法创新与真实系统落地（共 8 篇）

| 号 | 论文 | 关键贡献 |
|---|------|----------|
| **6** | *Scalable Online Disease Diagnosis via Multi‑Model‑Fused Actor‑Critic Reinforcement Learning* | 引入 **VAE‑augmented actor** 与 **监督 critic** 的 **MMF‑AC** 框架，配合 **差分诊断奖励塑形** 解决大规模特征空间的稀疏奖励；在合成与真实数据上提升诊断准确率与交互效率。 |
| **20** | *Action Noise in Off‑Policy Deep Reinforcement Learning: Impact on Exploration and Performance* | 系统评估 **噪声类型、规模、衰减** 对连续控制的探索范围（新指标 X_Urel）和回报的影响，提出 **经验性噪声选取规则**。 |
| **25** | *A Study
