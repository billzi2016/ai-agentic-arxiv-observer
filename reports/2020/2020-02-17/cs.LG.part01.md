# 2020-02-17 · cs.LG · Part 1/1

> 论文数：46 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑02‑17 cs.LG 每日研究动态报告  
**共计 46 篇论文**（按 arXiv 顺序编号），涵盖 **高效/鲁棒学习、持续学习、公平与隐私、图结构建模、元学习与少样本、强化学习与多智能体、概率推断与可验证性、可解释性与评估、生成模型与应用** 等热点方向。以下报告先对每个大方向进行概览，随后对每篇论文的核心贡献、技术要点、实验场景与主要结论作详细归纳，并在最后给出本日研究的整体趋势与未来关注点。

---

## 1. 热点方向概览

| 方向 | 关键议题 | 代表性论文（编号） |
|------|----------|-------------------|
| **高效与鲁棒 Ensemble / 轻量网络** | 低计算/内存的 Ensemble、进化激活函数、定制对抗训练 | 1、13、40 |
| **持续/终身学习** | 记忆保持、参数复用、忘记/后门攻击的安全性 | 1、12、33、36 |
| **公平、隐私与安全** | 因果公平、隐私保护、成员推断攻击依赖分析 | 5、15、18 |
| **图神经网络与知识图谱** | GCN 与标签传播统一、关系消息传递、子图采样训练 | 7、8、38、43 |
| **元学习、少样本与模型质量评估** | 预训练模型质量预测、特征表示解读、可微分 Bandit、Few‑Shot 正则化 | 2、6、11、24 |
| **强化学习 / 多智能体** | 多司机调度、动作持久化、零和同步马尔可夫博弈、深度探索 | 3、17、30、45、39 |
| **不确定性、可验证性与贝叶斯推断** | 量化验证、随机过程先验、优化收敛、Kalman‑式值估计 | 19、20、10、37 |
| **可解释性、评估与可视化** | t‑SNE 交互分析、激活图结构、关键神经元 MIP、评估指标歧义 | 21、23、44、22 |
| **生成模型与流式模型** | 增广正规化流、混合自编码器、机制式激活函数演化 | 31、9、40 |
| **业务与工业应用** | CTR 加速、航空延误预测、CTR 轻量化、模型等价验证 | 25、46、14、19 |

> **总体观察**：2020‑02‑17 的论文集中展示了 **“在保持或提升模型性能的同时，大幅降低计算/存储成本”** 这一主题的强劲活力；此外 **持续学习安全性**（如后门攻击、忘记机制）以及 **图结构学习的大规模训练技巧**（子图采样、关系消息传递）也成为显著热点。

---

## 2. 代表性工作与核心贡献（按方向细分）

### 2.1 高效与鲁棒 Ensemble / 轻量网络  

| 编号 | 题目 | 核心贡献 | 方法要点 | 实验场景 | 关键结果 |
|------|------|----------|----------|----------|----------|
| **1** | **BatchEnsemble: An Alternative Approach to Efficient Ensemble and Lifelong Learning** | 引入 **BatchEnsemble**：将每个网络的权重矩阵表示为 **共享权重** 与 **成员专属 rank‑1 矩阵** 的Hadamard乘积，实现 *显著降低* 训练/推理成本。 | 1）并行于设备内部与跨设备；2）可直接用于 **Split‑CIFAR‑100** 与 **Split‑ImageNet** 的终身学习；3）在 CIFAR‑10/100、WMT14 EN‑DE/EN‑FR 以及 OOD 任务上保持与普通 Ensemble 相当的 **准确率 & 不确定性**。 | 训练/测试成本**3×** 降低（size=4），在 Split‑CIFAR‑100 上表现与 Progressive Neural Networks 相当。 |
| **13** | **CAT: Customized Adversarial Training for Improved Robustness** | 提出 **自适应扰动水平 + 样本对应标签** 的 **Customized Adversarial Training (CAT)**，克服传统对抗训练在 **干净/对抗样本** 上的泛化不足。 | 对每个训练样本动态决定噪声幅度与软标签；实验验证 **干净准确率** 与 **鲁棒准确率** 均优于 PGD‑AT、TRADES 等基线。 | 在 CIFAR‑10/100、SVHN 等数据集上实现约 **2‑4%** 的整体提升。 |
| **40** | **Evolutionary Optimization of Deep Learning Activation Functions** | 用 **进化算法** 在树形搜索空间中发现 **新激活函数**，在 **CIFAR‑10/100** 上超过 ReLU。 | 变异、交叉＋穷举搜索；对 **Wide‑ResNet** 进行迁移实验，展示 **跨任务** 的可迁移性。 | 替换 ReLU 后 Top‑1 准确率提升 **0.5‑1.2%**，且在不同网络结构上保持优势。 |

### 2.2 持续 / 终身学习  

| 编号 | 题目 | 核心贡献 | 方法要点 | 实验场景 | 关键结果 |
|------|------|----------|----------|----------|----------|
| **1**（同上）| **BatchEnsemble** | 同时解决 **高效 Ensemble** 与 **终身学习**，在 **Split‑ImageNet**（100 任务）上可扩展。 |
| **12** | **Residual Continual Learning** | **ResCL** 通过 **层级线性组合**（源网络 + 微调网络）实现 **参数不增大**，并加入 **特殊的 weight‑decay 正则化** 控制源/目标性能平衡。 | 兼容 **BatchNorm**；在 **分割任务、增量任务** 上实现 SOTA。 |
| **33** | **Targeted Forgetting and False Memory Formation in Continual Learners through Adversarial Backdoor Attacks** | 揭示 **Elastic Weight Consolidation (EWC)** 对 **后门攻击** 的脆弱性；通过 **极少量（1%）的恶意样本** 即可导致 **指定任务的忘记或伪记忆**。 | 对 **Permuted MNIST** 与 **Split MNIST** 进行实验，展示攻击成功率随后门比例上升。 |
| **36** | **Subset Sampling For Progressive Neural Network Learning** | 在 **Progressive NN** 中引入 **子集抽样**（基于多种准则）和 **在线超参数选择**，显著降低训练成本。 | 在 **对象、场景、面部识别** 三大任务上实现 **≈30%** 训练时间加速，性能与全数据基线持平。 |

### 2.3 公平、隐私与安全  

| 编号 | 题目 | 核心贡献 | 方法要点 | 实验场景 | 关键结果 |
|------|------|----------|----------|----------|----------|
| **5** | **Learning Individually Fair Classifier with Path‑Specific Causal‑Effect Constraint** | 定义 **个体不公平概率 (PIU)**，在 **上界约束** 下直接最小化，实现 **个体层面的公平**，无需对数据做强假设。 | 将 **PIU 上界** 通过经验估计加入优化目标；对比传统 **群体公平** 方法。 | 在多个公开数据集上，公平性显著提升（PIU 接近 0），仅牺牲 **约 1‑2%** 的整体准确率。 |
| **15** | **Reinforcement learning for the privacy preservation and manipulation of eye tracking data** | 使用 **对抗 RL**（分类器 vs. 数据操纵器）实现 **眼动数据隐私**；评估了 **时空信息** 对分类的重要性。 | 两代理交替训练：分类器学习真实标签，操纵器学习隐藏敏感信息；在 **公开眼动数据集** 上验证泛化。 | 在不重新训练的情况下，可在新数据上保持 **85%** 隐私保护成功率。 |
| **18** | **Data and Model Dependencies of Membership Inference Attack** | 系统性实验揭示 **数据集规模、类别/特征平衡、熵、模型公平性** 等多因素共同决定 **成员推断攻击 (MIA)** 成功率。 | 通过 **正则化**（基于上述属性）降低 MIA；在 CIFAR‑10/100、Purchase100等上验证。 | 最佳防御可将 MIA 准确率 **降低至 25%**，且 **模型精度几乎不受影响**。 |

### 2.4 图神经网络、知识图谱与子图训练  

| 编号 | 题目 | 核心贡献 | 方法要点 | 实验场景 | 关键结果 |
|------|------|----------|----------|----------|----------|
| **7** | **Unifying Graph Convolutional Neural Networks and Label Propagation** | 建立 **GCN 与 LPA** 的理论等价性（特征/标签平滑、影响），提出 **统一端到端模型**，使 **边权可学习**，LPA 充当 **正则化**。 | 通过 **可学习边权** 实现 **标签感知注意力**；在 Cora、Citeseer、Pubmed 上显著超越 SOTA GCN。 |
| **8** | **Relational Message Passing for Knowledge Graph Completion** | **PathCon**：仅使用 **关系类型**（不依赖实体 ID）进行 **消息传递**，捕获 **关系上下文** 与 **路径结构**。 | 两层消息：① Relational context；② Relational paths；结合后用于 **链接预测**。 | 在 FB15k‑237、WN18RR 以及新数据集上 **比现有方法提升 5‑10%**，并在 **归纳设置** 下保持效果。 |
| **38** | **Ripple Walk Training: A Subgraph‑based training framework for Large and Deep Graph Neural Network** | 提出 **Ripple Walk Sampler**，在 **大规模/深层 GNN** 中抽取 **高质量子图** 作为 mini‑batch；解决 **邻居爆炸、节点依赖、过平滑** 三大痛点。 | 通过 **随机游走 + 质量评估** 采样；在 **GCN** 与 **GAT** 上实验。 | 在 **Reddit、OGBN‑Products** 等大图上训练速度提升 **2‑3×**，且精度保持或略升。 |
| **43** | **Investigating Extensions to Random Walk Based Graph Embedding** | 在随机游走嵌入中 **剔除低频节点**，以 “拉近” 远距离节点的方式提升 **全局结构捕获**。 | 将 **截断比例** 作为超参数；在 **节点分类、链接预测、最短路径近似** 上评测。 | 对比 DeepWalk/Node2vec，**指标提升有限**（< 2%），指出该扩展对大多数任务影响不大。 |

### 2.5 元学习、少样本与模型质量评估  

| 编号 | 题目 | 核心贡献 | 方法要点 | 实验场景 | 关键结果 |
|------|------|----------|----------|----------|----------|
| **2** | **Predicting trends in the quality of state‑of‑the‑art neural networks without access to training or testing data** | 对 **公开预训练模型** 进行 **元分析**，比较 **范数度量** 与 **Heavy‑Tailed Self‑Regularization (HT‑SR) 幂律度量** 的预测能力。 | 1）收集数百个模型；2）计算 **L2、Spectral、HT‑SR** 等指标；3）检验与报告 **测试准确率** 的相关性。 | **HT‑SR 幂律指标** 在区分 **好/差模型**、以及 **同架构模型之间** 的表现上显著优于普通范数度量。 |
| **6** | **Unraveling Meta‑Learning: Understanding Feature Representations for Few‑Shot Tasks** | 通过实验验证 **元学习特征提取器** 在 **特征空间分布**、**类间间隔** 等方面的优势，并提出 **提升标准训练的正则化**（可在 **数十倍** 的速度下超越元学习。 | 设计 **四项假设**（如更平滑的特征、低维嵌入等）并进行验证；提出 **特征正则化** ϕ。 | 在 **miniImageNet、tieredImageNet** 上，正则化后标准训练的 **5‑shot 精度** 与 MAML 相当，且训练时间 **≈10×** 更快。 |
| **11**
