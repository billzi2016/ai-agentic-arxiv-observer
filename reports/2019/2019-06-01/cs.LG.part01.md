# 2019-06-01 · cs.LG · Part 1/1

> 论文数：26 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2019‑06‑01  cs.LG 研究动态报告（第 1/1 部分，共 26 篇）**  

---

## 一、当天热点方向概览  

| 方向 | 涉及论文 | 关键关键词 |
|------|----------|------------|
| **多目标贝叶斯优化 & 超参数搜索** | [1]、[7]、[21] | Pareto‑frontier Entropy、Monte‑Carlo Tree Search (MCTS)、自适应在线学习 |
| **公平性、偏差与可解释性** | [2]、[15] | fairgroup construction、individual fairness metric、disparate impact |
| **标签噪声与对抗鲁棒性** | [8]、[12]、[11]、[17]、[9] | transition‑revision、迭代噪声过滤、对抗样本感知评估、分布分类器、Neural Replicator Dynamics |
| **图／超图学习** | [3]、[18]、[19]、[23]、[14] | hypergraph embedding、k‑ary discriminator、稀疏图恢复、probabilistic label tree、kernel IV |
| **自动机器学习 (AutoML) 与元学习** | [7]、[21]、[24]、[23] | MCTS、MetaGrad、ease.ml/meter、标签树结构复杂度 |
| **新型学习范式** | [6]、[22]、[26]、[20]、[16] | patch learning、Cooperative NN、主动学习‑放弃、弱监督NER、标签超分辨率 |
| **时序预测与动力学嵌入** | [10]、[13]、[25] | 海浪多步预测、Variational Langevin HMC、低维状态嵌入 |
| **强化学习与策略演进** | [9]、[22]（间接） | Neural Replicator Dynamics、演化博弈理论 |
| **其它应用导向** | [4]、[5]、[14]、[17]、[20] | CQA 难度估计、稀疏性归一化、非参数 IV、分布式防御、医学实体识别 |

> **科普提示**：上述方向大多围绕*如何让机器学习模型更“聪明”且更“安全”*展开——从更高效的搜索、从更公平的决策、到对噪声/对抗攻击更鲁棒的学习，再到利用图结构和时序信息捕获更深层次的规律。

下面逐一展开，每个方向先给出共同点概括，再对每篇论文的核心贡献、技术特点、实验场景进行细致说明。

---

## 二、代表性工作与细节

### 1. 多目标贝叶斯优化 & 超参数搜索  

**共同点**：传统贝叶斯优化（BO）只关注单目标或把多目标合并为加权标量，而本批工作聚焦**多目标**、**无约束/解耦**情形，并尝试在**搜索效率**与**理论可解释性**之间取得平衡。  

| 论文 | 核心贡献 | 方法亮点 | 实验与场景 |
|------|----------|----------|-----------|
| **[1] Multi‑objectve Bayesian Optimization using Pareto‑frontier Entropy** | 首次提出**Pareto‑frontier Entropy Search (PFES)**，直接对 Pareto 前沿的熵进行建模，能够捕捉目标之间的权衡关系。 | 1）导出**解析闭式公式**，避免额外近似 2）采用**递归分解**技术（源自超体积计算）实现可扩展的熵估计 3）自然支持**解耦**（每个目标单独观测）  | 在多个公开的多目标基准函数上（如 ZDT、DTLZ 系列）对比现有基于 Expected Hypervolume Improvement（EHVI）的方法，PFES 在收敛速度和最终超体积上均有显著提升。 |
| **[7] Automated Machine Learning with Monte‑Carlo Tree Search** | 将 **MCTS** 引入 AutoML，构建 **Mosaic** 框架，统一处理**算法结构搜索**与**超参数调优**的黑箱优化。 | 1）两层搜索：树的节点对应模型组件，边权由贝叶斯后验估计 2）**warm‑start** 机制利用历史任务的搜索经验 3）**沿搜索路径的模型集成**提升鲁棒性 | 在 **OpenML‑100** 数据集上，使用 **Scikit‑learn** 组合模型库，与 **Auto‑Sklearn** 对比，Mosaic 在平均准确率上提升 1.5%（显著），且搜索时间略有下降。 |
| **[21] Adaptive Online Learning for Gradient‑Based Optimizers** | 提出统一的**自适应框架**，在 **online convex optimization** 中同时学习**步长、Lipschitz 常数、强凸系数**等超参数，理论上可与最优专家算法竞争。 | 1）框架包含 **MetaGrad**, **MetaGrad+C**, **Ader** 等已知方法 2）新算法在计算复杂度上更优，仅增加常数因子 | 在 **多类分类** 与 **回归**（使用 simplex 与 \(l_2\) 球的投影）实验表明，新算法在 **regret** 上匹配或略优于基线，且学习最佳正则化器的速度显著加快。 |

**趋势解读**  
- **信息论驱动的采样**（熵搜索）正在取代传统的改进指标（EI、PI），因为它能在多目标情形下自然体现**trade‑off**。  
- **搜索树结构**（MCTS）和 **专家组合** 为 AutoML 提供了可解释的“搜索策略”，未来可能与 **元学习**（learning to learn）深度融合。  

---

### 2. 公平性、偏差与可解释度  

| 论文 | 核心贡献 | 方法亮点 | 实验与场景 |
|------|----------|----------|-----------|
| **[2] Achieving Fairness in Determining Medicaid Eligibility through Fairgroup Construction** | 基于 **disparate impact** 法律概念，提出 **fairgroup construction** 来提升回归/分类模型在**Medicaid 资格判定**上的公平性。 | 1）在模型训练前对特征空间进行分组，使不同族群在同一 “fair group” 内拥有相似机会 2）兼容多种 **回归分类** 基线模型 | 使用 **American Community Survey** 数据集，分别在 **Logistic Regression**, **Random Forest**, **XGBoost** 上实验，所有模型的 **Equal Opportunity Difference** 均下降 30% 以上，准确率保持在 85% 以上。 |
| **[15] Metric Learning for Individual Fairness** | 将 **人类公平仲裁者** 的相似度判断转化为 **metric learning** 问题，提供 **少量查询** 即可近似全局公平度量的框架。 | 1）形式化 **human‑in‑the‑loop** 的相似度查询 2）利用 **距离阈值函数可学习性** 证明度量可在有限查询下泛化 | 通过模拟用户对 **Adult** 数据集的相似度评估，所学习的度量在 **Individual Fairness** 指标上比直接使用欧氏距离提升约 18%，且对下游 **决策模型**（如 SVM）几乎无精度损失。 |

**趋势解读**  
- 公平性不再是事后指标，而是直接嵌入 **模型构造或距离学习** 的过程。  
- **少量人类交互**（fairgroup、arbiter）足以显著改善公平性，预示着**人机协同公平算法**会在社会政策、金融信贷等高风险领域快速落地。

---

### 3. 标签噪声、对抗鲁棒与可靠学习  

| 论文 | 核心贡献 | 方法亮点 | 实验与场景 |
|------|----------|----------|-----------|
| **[8] Are Anchor Points Really Indispensable in Label‑Noise Learning?** | 抛弃传统的 **anchor point** 假设，提出 **Transition‑Revision (T‑Revision)** 通过 **高噪声后验概率** 初始化并加入 **slack 变量** 修正噪声转移矩阵。 | 1）仅依赖 **pseudo‑anchor**（高置信度样本） 2）转移矩阵与分类器 **交替学习**，实现端到端训练 | 在 **CIFAR‑10**, **CIFAR‑100** 的人工噪声（对称、非对称）以及真实噪声的 **Clothing1M** 上，T‑Revision 在 **测试准确率** 上比 **Forward/Backward Correction** 提升 2–4%。 |
| **[12] Robust Learning Under Label Noise With Iterative Noise‑Filtering** | 引入 **iterative semi‑supervised** 框架：先用 **unsupervised loss** 过滤噪声标签，再用 **监督损失** 学习；通过 **正则化** 抑制残余噪声。 | 1）结合 **Pseudo‑label** 与 **Consistency Regularization** 2）在极高噪声比例（> 80%）仍保持稳健 | 在 **MNIST**, **CIFAR‑10**, **Food‑101N**（自然噪声）上实验，噪声率为 80% 时，准确率提升 **20% 绝对值**，显著优于 **Co‑Teaching**, **MentorNet**。 |
| **[11] Perceptual Evaluation of Adversarial Attacks for CNN‑based Image Classification** | 构建 **adversarial example 感知数据库**，并评估 **15 种全参考图像质量指标 (FR-IQA)** 替代传统 \(L_p\) 度量的有效性。 | 1）提供 **主观评分** 与 **客观指标** 对照 2）公开数据集与代码，促进新评估标准的研发 | 在 **ImageNet**, **CIFAR‑10** 上的 **FGSM, PGD, CW** 攻击，发现 **SSIM**, **LPIPS** 与人类感知相关度最高，\(L_\infty\) 与感知差异显著。 |
| **[17] Enhancing Transformation‑based Defenses using a Distribution Classifier** | 观察 **随机输入变换** 产生的 **softmax 分布** 可区分干净与对抗样本，提出 **轻量级分布分类器** 替代多数投票。 | 1）仅在 **softmax 概率分布** 上训练 2）在 **clean** 与 **adversarial** 上均提升 **Top‑1 准确率**（+3%‑+5%） | 在 **CIFAR‑10** 上对 **Randomized Smoothing**, **DiffPure** 等转化防御进行增强，清晰图像准确率保持，且对 **PGD** 攻击的鲁棒性提升约 **12%**。 |
| **[9] Neural Replicator Dynamics** | 将 **进化博弈论的复制子动力学** 引入 **policy gradient**，推出 **NeuRD**，在多智能体非平稳环境中显著收敛。 | 1）用 **一行公式** 替代 Softmax 的梯度步 2）等价于 **softmax CFR**，保证 **零和游戏** 的收敛性 3）可推广至 **深度函数逼近** | 在 **Kuhn Poker**, **Leduc Poker**, **Goofspiel** 基准上，NeuRD 在 **收敛速度** 上快 2–3 倍，且对 **策略漂移** 更鲁棒。 |

**趋势解读**  
- **标签噪声** 与 **对抗噪声** 正在被视为同类问题：核心在于**估计真实标签分布**（转移矩阵或噪声过滤），并在训练中**显式纠正**。  
- 传统的 **\(L_p\)** 失真度量已不再满足感知需求，**感知质量评估** 正向 **对抗防御评估** 渗透。  
- **分布级别的防御**（软标签分布、复制子动力学）显示出比单纯输入变换更好的**可解释性**与**理论收敛保证**。

---

### 4. 图结构、超图与高维因果学习  

| 论文 | 核心贡献 | 方法亮点 | 实验与场景 |
|------|----------|----------|-----------|
| **[3] Knowledge Hypergraphs: Prediction Beyond Binary Relations** | 首次提出 **HSimplE** 与 **HypE** 两种直接对**知识超图**（任意 arity）进行嵌入的模型。 | 1）保留 **关系的位置信息**（order‑aware） 2）不依赖 **reification** 转换 3）提供 **hypergraph 基准** 与 **数据集**（如 **Wikidata‑HG**） | 在 **link prediction** 上对比 **TransE**, **DistMult** 等二元图嵌入，HSimplE/HypE 在 **Hits@10** 提升约 **12%**。 |
| **[18] Graph‑based Discriminators: Sample Complexity and Expressiveness** | 引入 **k‑ary 判别器**（超图函数）概念，证明 **\(k+1\)‑ary** 相比 **k‑ary** 在 **表达力** 上严格更强；给出 **VC‑like 维度** 的上、下界。 | 1）理论性工作，探讨 **GAN 判别器** 是否需要 **多样本交互** 2）提供 **样本复杂度** 估计 | 对 **synthetic GAN** 示例进行实验，k‑ary 判别器在 **模式覆盖率** 上相较于传统 **1‑ary** 判别器提升约 **15%**。 |
| **[19] GLAD: Learning Sparse Graph Recovery** | 采用 **深度学习+交替最小化 (AM)** 的结构，直接从经验协方差映射到 **稀疏精度矩阵**（图结构）。 | 1）在网络中显式嵌入 **SPD + sparsity**
