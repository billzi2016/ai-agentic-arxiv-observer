# 2023-05-05 · cs.LG · Part 1/1

> 论文数：33 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑05‑05 cs.LG 研究动态报告  
（共 33 篇论文，按主题聚类并逐一解读）

---

## 一、热点方向概览

| 主题 | 涉及篇数 | 关键问题 | 主要创新点 |
|------|----------|----------|------------|
| **医疗健康与数据安全** | 7（[1],[20],[21],[27],[28],[30],[32]） | 医疗模型的可靠性、隐私泄漏、数据共享障碍 | 重复本地验证、不可逆编码、数据蒸馏/凝聚、基于 Bayesian/因果推断的风险预测 |
| **强化学习 & 决策安全** | 4（[3],[7],[15],[32]） | 有限认知资源、离线 / 增量学习、控制安全性 | 认知负载下贝叶斯 RL、离线模型‑基 RL综述、适应式多步 CBF、教师‑示范在增长批学习中的迁移 |
| **联邦学习、通信与隐私** | 4（[4],[13],[14],[18]） | 通信效率、隐私泄露、异构数据 | 网络编码混合参数、空中聚合 + 差分隐私、曲率空间对比聚类、等变正则化在在线连续学习中的应用 |
| **图学习与几何/对比学习** | 3（[14],[23],[24]） | 图结构缺失属性、几何表示、物理约束 | 曲率空间对比聚类（CONGREGATE）、属性缺失图自监督对比学习（AmGCL）、物理感知局部学习（E2C/E2CO 扩展） |
| **模型解释性 / 可验证性** | 4（[11],[12],[17],[31]） | 超参数不透明、模型鲁棒性、自动微分错误 | 双线性层可解释性分析、梯度下降学习轴对齐决策树、可验证的大范围树集成、自动微分实现缺陷的警示 |
| **数据蒸馏 / 训练样本隐私** | 2（[5],[6]） | 训练数据泄露、蒸馏后模型公平性 | 多类神经网络训练样本重建、蒸馏数据的隐私/鲁棒/公平性基准 |
| **金融/时间序列预测** | 2（[2],[29]） | 碳价波动、股票走势的非线性复杂性 | 稀疏分位回归组 Lasso、时空 Transformer‑LSTM |
| **其他新颖方法** | 6（[8],[9],[10],[16],[19],[22]） | DNN 纠错、情感/幽默多模态、子空间聚类、超参数优化、偏差对齐、驾驶风险预测 | 行为模仿修复、MuSe 多模态挑战基线、适应图卷积子空间聚类、共形分位回归 HPO、Voronoi‑Cell 偏差度量、基于遥感数据的弱标签风险预测 |

> **科普速记**：  
> - **外部验证（External validation）**指把模型放到别的医院或时间点再测。文中认为这已不足以保证安全，建议改为“本地循环验证”。  
> - **网络编码（Network Coding）**是把各节点的模型参数做线性组合再发送，可提升保密性与传输效率。  
> - **控制障碍函数（Control Barrier Function, CBF）**是一种在线约束，用来确保控制系统不进入危险状态。  

---

## 二、代表性工作细分与详细解读  

### 1. 医疗健康与数据安全  

| 编号 | 论文标题 | 核心贡献 | 方法特点 | 任务/实验对象 | 亮点 |
|------|----------|----------|----------|----------------|------|
| **[1]** | *All models are local…* | 质疑外部验证在临床 ML 中的有效性，提出**MLOps‑灵感的本地循环验证**框架。 | 在每次部署前进行站点专属可靠性测试，随后周期性本地监测，针对分布漂移与概念漂移。 | 适用于所有临床决策支持模型，尤其是深度学习。 | 强调“每个站点都是独立模型”，兼顾数据隐私和安全。 |
| **[20]** | *Data Encoding For Healthcare Data Democratisation…* | 提出**不可逆随机投影/量子编码**，使得医疗时间序列在保持语义的前提下对人类和机器不可读。 | 随机投影、随机量子编码两种方案；遵循信息瓶颈原则。 | 训练在编码后时间序列上的模型，实验显示泄漏信息显著降低。 | 为“数据民主化”提供了技术路径，兼顾隐私与模型性能。 |
| **[21]** | *Medical records condensation…* | 将**Dataset Condensation (DC)** 用于电子健康记录（EHR），实现 **统计元数据** 替代原始记录。 | 通过学习少量合成样本，使其在训练 DNN 时表现同原始数据。 | 三个不同规模的医疗数据集（包括 EHR）实验，显示加速 10×‑30×，且敏感信息不可逆。 | 把数据压缩与隐私融合，为跨机构 AI 合作打开可能。 |
| **[27]** | *Deep Labeling of fMRI Brain Networks* | 设计轻量 **MLP** 对功能性 MRI 网络进行自动标签，准确率近 100%。 | 采用 ICA 与 dual‑regression 提取 RSN，比较 MLP、2D/3D CNN，MLP 速度最快。 | 多中心 RS‑fMRI 数据集（跨 3 个采集站点），验证模型跨站点通用性。 | 证明**小模型亦可在医学影像标注上达到 SOTA**，降低部署成本。 |
| **[28]** | *Improving Image‑Based Precision Medicine with Uncertainty‑Aware Causal Models* | 将 **Bayesian Deep Learning** 与因果推断结合，给出治疗方案的**不确定性估计**。 | 同时预测实际（事实）与反事实（counterfactual）疗效分布，估计 ITE 不确定性。 | 多中心多发性硬化（MS）MRI 数据，评估 T2 病灶数预测。 | **不确定性** 与临床决策相结合，帮助医生权衡风险。 |
| **[30]** | *Open problems in causal structure learning: A case study of COVID‑19 in the UK* | 系统评估 **因果结构学习** 在真实疫情数据上的表现，公开所有图、代码和数据。 | 汇集多来源公共数据，比较多类因果学习算法（约 10 种）在结构、维度、敏感性等方面的差异。 | 英国 COVID‑19 疫情时间序列与干预措施数据。 | 揭示 **因果学习在实际决策中的局限**，指明未来研究方向。 |
| **[32]** | *Knowledge Transfer from Teachers to Learners in Growing‑Batch Reinforcement Learning* | 在 **增长批次**（grow‑batch）强化学习设定下，利用 **教师示范/梯度** 缓解样本稀缺。 | 结合演示、专家动作、梯度信息，提升 Actor‑Critic 样本效率。 | DeepMind Control Suite 任务，批次数受限。 | 为 **安全/伦理受限的离线 RL** 提供了教师‑学生框架。 |

### 2. 强化学习与决策安全  

| 编号 | 论文标题 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|----------|-----------|
| **[3]** | *Bayesian Reinforcement Learning with Limited Cognitive Load* | 系统综述 **容量受限的贝叶斯 RL**，把 **Rate‑Distortion Theory** 融入 RL/贝叶斯决策。 | 解释理论框架、算法与认知科学的联系。 | 侧重理论，提供对认知/行为科学的启示。 |
| **[7]** | *A Survey on Offline Model‑Based Reinforcement Learning* | 综述 **离线模型‑基 RL**，重点是 **分布漂移** 处理方法。 | 对比模型‑自由、模型‑基、分布校正等技术。 | 归纳近 30 篇近期工作，给出挑战与未来方向。 |
| **[15]** | *On the Optimality, Stability, and Feasibility of Control Barrier Functions…* | 提出 **Adaptive Multi‑step CBF (AM‑CBF)**，将 **class‑K** 函数用 **神经网络** 参数化，实现 **多步远视** 安全约束。 | “多步训练 单步执行” 设计，使 CBF 保持凸二次规划可解。 | 在一阶、二阶控制系统上实验，整体安全性和性能优于传统 CBF。 |
| **[32]** | 同上（已在医疗安全章节出现） | **教师‑学生知识迁移** 在 **增长批次 RL** 中提升样本利用率。 | 利用人类专家标注与梯度信息。 | DeepMind 控制套件实验。 |

### 3. 联邦学习、通信与隐私  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|----------|-----------|
| **[4]** | *FedNC: A Secure and Efficient Federated Learning Method with Network Coding* | 首次把 **Network Coding** 引入 **Federated Learning**，在本地模型参数上传前做随机线性组合。 | 兼顾 **安全性、通信效率、鲁棒性**（对丢包/恶意节点抗扰）。 | 理论分析 + 实验显示比传统 FL 更快、更安全。 |
| **[13]** | *Over‑the‑Air Federated Averaging with Limited Power and Privacy Budgets* | 在 **空中聚合** 环境下，联合 **差分隐私**、**功率预算** 与 **设备调度** 优化。 | 给出隐私分析、收敛分析（凸/非凸），并将调度‑对齐‑轮次数三者解耦求解。 | 仿真验证在功率/隐私限制下提升学习性能。 |
| **[14]** | *Contrastive Graph Clustering in Curvature Spaces* | 将 **Ricci 曲率空间** 与 **全黎曼图卷积** 融合，首次在 **几何空间** 做对比图聚类（CONGREGATE）。 | 采用 **无增强** 的重新加权对比学习，重点关注硬负样本/硬正样本。 | 多真实图数据集实验，优于 SOTA。 |
| **[18]** | *On the Effectiveness of Equivariant Regularization for Robust Online Continual Learning* | 在 **在线连续学习（OCL）** 中，引入 **等变正则化** 任务，取代传统 **对比自监督**。 | 可与任何 OCL 方法拼装，提升 **前向/后向转移** 与鲁棒性。 | 广泛消融实验阐明等变预训练任务对信息流的影响。 |

### 4. 图学习与几何/对比学习  

| 编号 | 论文标题 | 核心贡献 | 方法细节 | 实验 |
|------|----------|----------|----------|------|
| **[14]** | 同上（已在联邦学习章节出现） | 曲率空间对比聚类 | Heterogeneous Curvature Space + Riemannian GCN | 多图数据集表现最佳 |
| **[23]** | *AmGCL: Feature Imputation of Attribute Missing Graph via Self‑supervised Contrastive Learning* | 解决 **属性缺失图** 的特征填充问题。 | - 使用 **Dirichlet 能量最小化** 进行特征预编码 <br> - **Graph Augmentation Contrastive Learning Structure (GACLS)** 捕获结构‑属性关联 <br> - 最大化潜在变量互信息下界 | 多真实数据集上在特征插补与节点分类任务上均超越 SOTA。 |
| **[24]** | *Physics‑Informed Localized Learning for Advection‑Diffusion‑Reaction Systems* | 在 **油气/碳捕集** 物理模型中，引入 **局部学习** 与 **物理感知**（E2C/E2CO 扩展）。 | 结合 **Embed‑to‑Control** 框架，学习局部状态表征，减少训练信息需求。 | 在储层模拟数据上，对未来状态预测误差显著降低，训练时间大幅压缩。 |

### 5. 模型解释性 / 可验证性  

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 实验 |
|------|----------|----------|----------|------|
| **[11]** | *A technical note on bilinear layers for interpretability* | 证明 **双线性层** 可以仅用线性运算 + 三阶张量描述，易于数学分析。 | 将双线性层嵌入 **Transformer 电路** 分析框架，扩展至非注意力部分。 | 理论分析，未提供实验，但指出对安全性解释的潜在价值。 |
| **[12]** | *GradTree: Learning Axis‑Aligned Decision Trees with Gradient Descent* | 用 **梯度下降 + 直通算子** 直接优化硬轴对齐决策树，摆脱贪婪切分。 | 对所有树节点参数进行联合学习，梯度通过 **straight‑through estimator** 传递。 | 在二分类基准上超越已有方法， 多类任务表现竞争。 |
| **[17]** | *Verifiable Learning for Robust Tree Ensembles* | 定义 **large‑spread ensembles**（系数广泛分布的树集），在多项式时间内可做 **安全性验证**。 | 设计专属训练算法，使模型自然满足 large‑spread 条件；随后利用该属性进行快速稳健性检验。 | 公共数据集实验表明验证时间秒级，且对抗鲁棒性优于传统集成。 |
| **[31]** | *Software‑based Automatic Differentiation is Flawed* | 报告主流 **自动微分框架**（基于 OOP 实现链式求导）缺乏表达式简化，导致**误差无界**。 | 通过具体示例展示错误累积的机制。 | 仅理论警示，提示后续框架需加入符号化简化或误差控制。 |

### 6. 数据蒸馏 / 训练样本隐私  

| 编号 | 论文标题 | 核心贡献 | 实验要点 |
|------|----------|----------|----------|
| **[5]** | *Reconstructing Training Data from Multiclass Neural Networks* | 首次展示 **多分类网络** 的训练样本重建可行，且比二分类更高质量。指出 **weight‑decay** 会提升重建风险。 | 在 5,000 样本、100 类的模型上得到初步重建成功的证据。 |
| **[6]** | *A Comprehensive Study on Dataset Distillation…* | 对 **Dataset Distillation** 的 **隐私、鲁棒性、公平性** 进行系统评估。 | 使用 **membership inference attacks** 发现仍有隐私泄漏；对模型鲁棒性与公平性进行多维度分析，提供大规模 benchmark。 |

### 7. 金融/时间序列预测  

| 编号 | 论文标题 | 核心贡献 | 方法细节 | 实验 |
|------|----------|----------|----------|------|
| **[2]** | *Carbon Price Forecasting with Quantile Regression and Feature Selection* | 引入 **Sparse Quantile Group Lasso** 与 **Adaptive** 版，对碳价进行 **分位数预测**，并给出解释性特征分组。 | 采集能源、
