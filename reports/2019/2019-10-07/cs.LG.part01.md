# 2019-10-07 · cs.LG · Part 1/1

> 论文数：38 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2019‑10‑07 cs.LG 研究动态报告**  
（共 38 篇论文，按主题归类并逐篇概述核心贡献、方法特点、实验对象与应用场景）

---

## 一、热点方向总览

| 方向 | 代表性论文（编号） | 关注点 |
|------|-------------------|--------|
| 医疗健康数据与隐私 | 1、3、20、26、32、2、22 | EHR 表征、联邦学习+差分隐私、开放集诊断、自动报告生成、保险欺诈检测、异常检测系统 |
| 不确定性估计与可靠性 | 4、16、36、34 | Evidential 回归、负样本 VAEs、可扩展的分子属性不确定性、结合 No‑regret 与 Q‑learning |
| 图/超图学习与可解释性 | 6、11、30、10、33、31、27 | 超图深度框架、少标记图自训练、图少样本迁移、类特定子网、表示解释与评估、混合数据因果图、低秩 Gaussian Copula 时序预测 |
| 强化学习（RL）新范式 | 7、19、22、23、29、24 | 去中心化 MAB 通信、渐进式上下文 RL、Action‑Grammar RL、Multi‑step Greedy RL、表示是否足以提升样本效率、Human‑in‑the‑Loop 医疗影像 |
| 深度模型理论与新方法 | 5、14、15、9、25、13 | Softmax 信息论解释、ReLU 积分表示、算法概率驱动学习、随机傅里叶核学习、残差网络泛化理论、持续学习综述 |
| 系统/资源效率 | 2、8、12、35、37、38 | Python 异常检测平台、张量重算优化、点云非各向同性卷积、自适应能耗 NAS、欧氏距离矩阵生成、ISO‑26262/21448 组织框架 |
| 其他交叉创新 | 17、18、21、28 | 语义保持 GAN、合作通信理论、可学习安全度量、控制即输入推断 |

> **总体趋势**：在机器学习方法向 **高安全性、隐私保护、可解释性** 的方向倾斜；**图/超图结构** 与 **少标记学习** 成为提升模型在真实稀缺数据场景下表现的关键技术；**强化学习** 越来越强调 **样本效率、任务迁移与层次结构**；资源受限环境（边缘、医疗）推动 **内存/能耗优化系统** 与 **端到端平台** 的研发。

---

## 二、医疗健康数据与隐私保护

| 编号 | 论文标题 | 关键贡献 | 方法要点 | 实验/数据 |
|------|----------|----------|----------|------------|
| **1** | *Representation Learning of EHR Data via Graph‑Based Medical Entity Embedding* | 提出 **ME2Vec** 框架，统一学习 **医疗服务、医生、患者** 三类实体的低维向量。 | 基于 **多种图嵌入技术**（如 DeepWalk、node2vec 等）针对不同实体特性定制；采用实体‑实体关联图构建。 | 使用真实医院电子健康记录（EHR），在 **疾病诊断预测** 任务上显著超越基线模型。 |
| **3** | *Differential Privacy‑enabled Federated Learning for Sensitive Health Data* | 首次在 **联邦学习** 中加入 **双层隐私**（不传输原始数据 + 差分隐私）用于大规模健康数据。 | 每个机构本地训练模型后仅上传梯度；在聚合前对梯度添加 **DP 噪声**。 | 1 百万患者的真实 EHR，覆蓋两种临床应用；证明了 **模型效用 ≈ 传统集中式**，且隐私泄漏风险大幅降低。 |
| **20** | *Open Set Medical Diagnosis* | 将医学诊断框架转化为 **开放集合学习**，显式建模未见疾病。 | 比较 **Softmax、OpenMax、GMM、Extreme Value Machine** 等方法；在多站点分布式数据情境下探索 **集成策略**（投票、加权）。 | 多家医院的诊断数据，实验显示 **显式开放集建模** 能提升 3–7% 的总体准确率，尤其在少数未见病种上。 |
| **26** | *Automated Enriched Medical Concept Generation for Chest X‑ray Images* | 通过 **视觉‑文本协同学习** 自动生成结构化医学报告（包含概念、部位、严重度）。 | 首先从历史报告中学习 **Medical Concept Embedding**；再将预测概念用作监督，训练 **图像‑文本生成模型**。 | 使用 **OpenI** 胸片数据集（前后视图+原始报告+MeSH 标注），在报告生成的 BLEU、ROUGE 指标上显著优于纯文本模型。 |
| **32** | *Sequence embeddings help to identify fraudulent cases in healthcare insurance* | 将 **深度文本嵌入** 应用于健康保险理赔欺诈检测，提高了检测准确率。 | 构建 **BERT/Transformer‑style** 序列嵌入，结合结构化特征进行 **二分类**；采用 **对比学习** 进一步增强嵌入判别性。 | 来自大型跨国健康保险公司的理赔文本（数十万条），在 AUC 上比传统机器学习模型提升约 **5%**。 |
| **2** | *PyODDS: An End‑to‑End Outlier Detection System* | 发布 **Python** 异常检测平台，支持 **数据库内执行**（In‑DB）及多种 **统计 / 深度** 检测算法。 | 采用 **SQL‑Embedded** 调用，免数据搬迁；集成 **Isolation Forest、LOF、Deep Auto‑Encoder、GAN‑based** 等。 | 开源（MIT），已在金融、医疗异常监控案例中部署，展示了 **易用性 + 可扩展性**。 |
| **21** | *A Learnable Safety Measure* | 提出 **可学习安全度量**，通过 **高斯过程** 主动采样学习系统的 **安全集合**（不进入故障状态）。 | 将安全函数视为 **潜在函数**，在强化学习探索阶段使用 **GP‑based 探索奖励**，并可直接求解安全状态‑动作对。 | 在倒立摆、机械臂等控制任务中显著降低故障率（约 40%），且无需先验安全模型。 |

**解读**：  
- **隐私与分布式学习**（3）与 **异常/欺诈检测**（2、32）显示出业界对 **数据安全、合规** 的迫切需求。  
- **自动化医学报告**（26）与 **实体嵌入**（1）共同推动了 **结构化医学信息抽取**，为后续的 **预测模型、决策支持** 奠定基础。  
- **开放集诊断**（20）突破了传统闭集假设，实用性在多中心协作中尤为重要。

---

## 三、不确定性估计与模型可靠性

| 编号 | 论文标题 | 主要创新 | 关键技术 | 评估结果 |
|------|----------|----------|----------|----------|
| **4** | *Deep Evidential Regression* | 在 **非贝叶斯** 神经网络中直接学习 **Evidential 分布**，同时捕捉 **Aleatoric** 与 **Epistemic** 不确定性。 | 在高斯似然上加入 **Evidential 先验（NIG）**，通过 **证据正则化** 约束训练。 | 在回归基准（UCI、姿态估计）以及对抗/OOD 测试上，误差校准误差（ECE）下降 30% 以上。 |
| **16** | *Negative Sampling in Variational Autoencoders* | 引入 **负样本** 训练策略，缓解 VAE 对 OOD 样本 **过度自信** 的问题。 | 采用 **对抗负样本**（生成器输出或外部噪声）加入 KL 损失；实现 **无监督** 训练。 | 在 MNIST、Fashion‑MNIST 上，OOD 检测（AUROC）提升约 **10%**，同时保持重构质量。 |
| **36** | *Evaluating Scalable Uncertainty Estimation Methods for DNN‑Based Molecular Property Prediction* | 系统评估 **MC‑Dropout、Deep Ensembles、Bootstrapping** 在 **GCNN** 上的不确定性估计表现。 | 提出 **四维评价指标**：校准度、预测方差、OOD 检测、误差削减率。 | 在 **QM9** 数据集上，Ensemble 与 Bootstrapping 在 **Aleatoric/ Epistemic** 分离上均优于 Dropout；Ensemble 在 OOD 预测上提升 12%。 |
| **34** | *Combining No‑regret and Q‑learning* | 设计 **LONR**（Local No‑Regret）算法，用 **Q‑learning** 的更新规则实现 **无终止状态** 的学习。 | 通过 **局部 Regret** 梯度替代传统 Bellman 误差；在 **MDP** 与 **Markov Game** 环境中证明收敛。 | 在 **NoSDE** 游戏及部分对抗博弈中实现 **最后一次迭代收敛**，超越传统 CFR、Q‑learning 基准。 |

**解读**：  
- **Evidential 体系**（4）提供了 **无需采样** 的不确定性量化方案，适用于对实时性有要求的安全关键系统。  
- **负样本 VAEs**（16）展示了 **对抗训练** 可以用于提升 **生成模型** 对异常的辨识能力。  
- 大规模 **分子属性预测**（36）的评测为 **药物发现** 场景提供了 **可信度评估** 的实证依据。  
- **No‑regret + Q‑learning**（34）揭示了 **游戏/强化学习** 中 **收敛性** 与 **稳健性** 的新可能。

---

## 四、图/超图学习、可解释性与少标记学习

| 编号 | 论文标题 | 核心贡献 | 方法细节 | 任务/数据 |
|------|----------|----------|----------|-----------|
| **6** | *Deep Hyperedges: a Framework for Transductive and Inductive Learning on Hypergraphs* | 首个 **统一的超图深度框架**（DHE），同时学习 **超边 & 顶点** 表示。 | 采用 **随机游走** 生成超边序列；设计 **Permutation‑Invariant** 超边聚合模块。 | 在 **Cora, Citeseer, Pubmed** 等节点分类基准上，跨越 **Transductive/Inductive** 设置均取得 **SOTA**。 |
| **11** | *Effective Stabilized Self‑Training on Few‑Labeled Graph Data* | 解决 **极少标记**（1／类别）图节点分类的 **不稳定训练** 问题。 | 引入 **自训练 + 稳定化正则**（基于置信度阈值与均值方差约束），并对 **GCN、DAGNN** 进行改造（SSTGCN、SSTDA）。 | 在 **Cora、Citeseer、Pubmed、Cora‑Full、Computer** 数据集上，1 标记/类时准确率提升 **15‑20%**。 |
| **30** | *Graph Few‑shot Learning via Knowledge Transfer* | **Few‑shot** 图节点分类新范式，通过 **跨图知识迁移**。 | 构建 **可转移度量空间**：节点嵌入 + **图‑特定原型函数**；在辅助图上预训练后迁移至目标图。 | 四个真实图数据集（如 **PPI、Cora, etc.**）实验显示 **5‑10%** 的准确率提升。 |
| **10** | *Interpretable Disentanglement of Neural Networks by Extracting Class‑Specific Subnetwork* | 将 **类特定功能子网** 抽取出来，实现 **可解释性 disentanglement**。 | 通过 **结构剪枝 + 类别约束** 生成压缩子网；子网保留 **相似语义结构**。 | 在 **CIFAR‑10/100、ImageNet** 上，子网尺寸缩减 30‑50% 而 **准确率下降 <2%**；显著提升 **梯度解释显著性** 与 **对抗检测率**。 |
| **33** | *On the Interpretability and Evaluation of Graph Representation Learning* | 提出 **图嵌入可解释性评估框架**，系统衡量 **结构恢复能力**。 | 通过 **节点对齐、图重建** 等指标，评估 **DeepWalk、Node2vec、GNN** 等方法在不同图属性（稠密/稀疏、同构/非同构）下的表现。 | 在合成与真实网络实验中，发现 **超参数（walk length、window）** 与 **结构保真度** 存在非线性关系。 |
| **31** | *Kernel‑based Approach to Handle Mixed Data for Inferring Causal Graphs* | 将 **核函数 + Kernel Alignment** 用于 **混合类型（连续、离散）** 数据的因果图学习。 | 对每个变量计算 **Kernel Matrix**（依据变量类型挑选核），再通过 **Kernel Alignment** 生成 **伪相关矩阵** 替代传统 Pearson；用于 **PC / FCI** 条件独立性检验。 | 在包含分类、二元、序数及连续属性的合成数据及 **真实金融/医疗混合数据** 上，成功恢复因果结构。 |
| **27** | *High‑Dimensional Multivariate Forecasting with Low‑Rank Gaussian Copula Processes* | 将 **RNN** 与 **低秩 Gaussian Copula** 结合，实现 **千维时序协方差** 的高效学习。 | 用 **低秩分解** 降低协方差参数量；Copula 处理 **非高斯边缘**；RNN 捕获时序动态。 | 在 **电力负荷、金融风险、气象** 等千维序列上，MAE/RMSE 超越 **VAR、
