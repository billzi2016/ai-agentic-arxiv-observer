# 2021-04-26 · cs.LG · Part 1/1

> 论文数：36 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑04‑26 cs.LG 研究动态报告**  
（共 36 篇论文，按研究主题归类并逐篇概述核心贡献，兼顾非专业读者的科普解释）

---

## 一、聚类、图模型与贝叶斯先验

| 序号 | 论文 | 核心贡献 | 方法要点 | 实验/数据 |
|------|------|----------|----------|------------|
| 1 | **Auto‑weighted Low‑Rank Representation for Clustering** (ALRR) | 提出 **Auto‑weighted Low‑Rank Representation (ALRR)**，在构造相似图（Similarity Graph, SG）时自动加权特征，使得对无关特征“降权”，对关键特征“升权”，并加入块对角正则化，使图自然分成 $k$ 个块，提升聚类判别性。 | 1. 低秩表示捕捉多子空间结构；2. 自加权惩罚学习特征权重；3. 块对角正则化保证 $k$ 条块对角结构。 | 在合成数据与多个真实数据集上对比了 10+ 先进聚类方法，提升幅度 1.8%~10.8%。 |
| 11 | **Powered Dirichlet Process for Controlling the Importance of “Rich‑Get‑Richer” Prior Assumptions in Bayesian Clustering** | 通过 **Powered Chinese Restaurant Process**（改进的 Dirichlet‑Multinomial）直接调节 “富者更富”(rich‑get‑richer) 先验强度，实现对聚类数目期望的可控。 | 推导了新的先验分布、闭式期望以及收敛性质；与传统 Dirichlet Process 相比，可在模型层面显式设定偏好。 | 理论分析外，提供数值实验展示对簇数控制的灵活性。 |

**共性与趋势**  
- 两篇工作都聚焦 **相似图/先验的可调性**，突破传统方法对特征或先验的“一刀切”。  
- 通过 **显式的正则项或先验幂次**，实现对结构（块对角、簇数）精细调控，体现了 **可解释性与可控性** 在无监督学习中的上升需求。

---

## 二、时间序列预测与大规模流数据

| 序号 | 论文 | 核心贡献 | 方法要点 | 实验/数据 |
|------|------|----------|----------|------------|
| 2 | **Stochastic Recurrent Neural Network for Multistep Time Series Forecasting** | 将 **随机状态转移** 引入 RNN，形成 **Stochastic RNN**，通过在隐藏状态转移中加入潜在随机变量捕获时间序列的内在不确定性，采用 **Stochastic Gradient Variational Bayes** 进行端到端训练。 | 与普通（确定性）RNN 结构保持一致，仅在转移函数中加入随机噪声层；可嵌入任何深度序列模型。 | 在金融、医疗等多领域数据集上多步预测实验，始终优于对应的确定性 RNN。 |
| 14 | **Short‑term forecast of EV charging stations occupancy probability using big data streaming analysis** | 搭建 **流式 Logistic Regression** 框架，实时融合 **历史批量数据** 与 **实时流数据**，对电动车充电站的占用概率进行分钟级短期预测。 | 采用在线学习 (Streaming) 的逻辑回归，持续更新模型参数以适应实时变化。 | 实验表明流式模型比仅用历史数据训练的离线模型精度更高，强调了 **持续更新** 对动态系统的重要性。 |

**共性与趋势**  
- **不确定性建模**（随机 RNN）与 **实时学习**（流式 Logistic Regression）都在应对 **时间序列的动态与噪声**。  
- 两篇论文均展示了 **“模型即服务”** 场景：金融/医疗预测、充电站运营，都需要 **快速适配** 与 **多步前瞻** 能力。

---

## 三、物理信息神经网络（PINNs）训练加速

| 序号 | 论文 | 核心贡献 | 方法要点 | 实验/数据 |
|------|------|----------|----------|------------|
| 3 | **Efficient training of physics‑informed neural networks via importance sampling** | 在 PINNs 训练时使用 **重要性采样** 替代传统的均匀随机采样：每次迭代根据 **当前损失函数**（或其分段常数近似）为 collocation points 分配采样概率，提高梯度估计的方差控制，从而加速收敛。 | 1. 采样分布 ∝ 当前点的损失；2. 通过分段常数近似实现低成本采样；3. 无需新增超参数。 | 通过弹性体、扩散、平面应力等 PDE 示例验证了收敛速度提升和数值精度保持。 |

**科普解释**：传统 PINNs 相当于在整个空间里随意挑点来逼近物理方程，而作者让网络“更关注”当前误差大的区域，类似于老师在学生错误多的章节多进行练习，从而更快学会。

---

## 四、贝叶斯优化新型获取函数

| 序号 | 论文 | 核心贡献 | 方法要点 | 实验/数据 |
|------|------|----------|----------|------------|
| 4 | **One‑parameter family of acquisition functions for efficient global optimization** | 提出 **单参数家族** 的获取函数，统一 **Expected Improvement (EI)** 与 **Probability of Improvement (PI)**，并兼容 **Student‑t 过程**；在数值上仍保持 **低计算开销、易并行**。 | 参数 $\lambda$ 调节从纯 PI 到纯 EI 的行为；实现方式与 GP 预测步骤相同。 | 在标准 BO 基准任务上超越 EI 与 GP‑UCB；对 Student‑t 过程的扩展也表现良好。 |

**趋势**：在 **黑箱优化** 中，**计算效率** 与 **灵活性** 同时被强调，单参数家族让使用者只调一项超参数即可在不同场景间平滑切换。

---

## 五、隐私保护与联邦学习（Federated Learning）系列

| 序号 | 论文 | 核心贡献 | 方法要点 | 实验/数据 |
|------|------|----------|----------|------------|
| 5 | **Syft 0.5: A Platform for Universally Deployable Structured Transparency** | 在 **Syft 0.5** 中实现 **同态加密激活信号** 与 **分割神经网络**（SplitNN）协同的 **隐私保护推理**，提升模型拆分层级以降低计算与通信负担，同时牺牲一定的模型机密性。 | 同态加密 + SplitNN；评估结构透明性原则。 |
| 6 | **Communication‑Efficient Federated Learning with Dual‑Side Low‑Rank Compression** (FedDLR) | 在服务器端与客户端 **双侧** 采用 **低秩近似** 压缩模型参数，既减轻通信开销，又直接得到压缩后的模型用于推理。 | 低秩分解 + 收敛分析；对关键参数（秩、压缩率）进行敏感性实验。 |
| 13 | **Communication‑Efficient and Personalized Federated Lottery Ticket Learning** (CELL) | 将 **Lottery Ticket Hypothesis** 融入联邦学习，采用 **广播** 替代单播，加入 **用户分组** 与 **交叉训练** 以缓解 **stragglers**（慢节点）并提升个性化精度。 | 在 CIFAR‑10 上实现 3.6% 精度提升、通信量降低 4.3 倍。 |
| 33 | **A Graph Federated Architecture with Privacy Preserving Learning** | 设计 **多服务器图结构** 的联邦学习框架，结合 **密码学** 与 **差分隐私** 噪声，实现 **去中心化** 与 **容错**（服务器失效）能力；在凸损失与 Lipschitz 假设下给出 **性能等价** 分析。 | 理论证明 + 实验验证噪声对收敛的影响。 |
| 31 | **Continual Distributed Learning for Crisis Management** | 将 **分布式学习** 与 **联邦平均** (FedAvg) 结合，用 **正则化** 抑制灾害期间模型的 **灾难性遗忘**，实现低资源、持续学习的文本分类系统。 | 目标是对社交媒体噪声、无序数据进行实时分类。 |

**共性**：所有工作都围绕 **通信效率、模型隐私、可扩展性** 三大痛点展开，分别从 **模型压缩**（低秩、Lottery Ticket）、**加密/结构透明**（同态加密、图结构）、**系统容错**（多服务器、广播） 方向提出创新方案。可见 **联邦学习** 正在向 **更轻量化、分层化、可持续** 的方向快速发展。

---

## 六、对抗攻击、鲁棒性与安全评估

| 序号 | 论文 | 核心贡献 | 方法要点 | 实验/数据 |
|------|------|----------|----------|------------|
| 7 | **Launching Adversarial Attacks against Network Intrusion Detection Systems for IoT** | 对 **IoT 入侵检测系统**（基于传统 ML 与深度学习）进行 **标签投毒** 与 **Fast Gradient Sign Method (FGSM)** 两类对抗攻击，评估模型在 Bot‑IoT 数据集上的鲁棒性。 | 展示攻击成功率高，能够显著降低检测准确率。 |
| 19 | **Good Artists Copy, Great Artists Steal: Model Extraction Attacks Against Image Translation Models** | 首次针对 **GAN 图像翻译**（Selfie‑to‑Anime、Monet‑to‑Photo、Super‑Resolution）发起 **模型提取攻击**，仅需查询 API 即可训练功能相近的 **Surrogate Model**；并通过用户研究证实视觉质量等价。 | 证明常用防御（水印、对抗样本、投毒）在图像翻译任务上失效。 |
| 21 | **Impact of Spatial Frequency Based Constraints on Adversarial Robustness** | 通过 **低频/高频约束** 在训练时强制模型利用特定空间频率信息，研究其对 **对抗鲁棒性** 的影响。实验表明同一约束在不同数据集上可产生 **最高 0.41 的鲁棒性差异**。 | 探讨了对高频敏感度、扰动迁移性等因素。 |
| 25 | **Instance‑wise Causal Feature Selection for Model Interpretation** | 设计 **因果特征选择** 方法，以 **Relative Entropy Distance** 衡量子集对输出的因果影响（等价于条件互信息），得到更稀疏且覆盖显著目标的特征子集。 | 在多个视觉数据集上评估后验准确率与平均因果效应。 |

**趋势**：对 **安全性** 与 **解释性** 的交叉关注日益加深。除了传统 **对抗样本**，**模型提取** 与 **频率约束** 也被当作评估模型可靠性的关键维度。

---

## 七、可解释性、特征归因与弱监督学习

| 序号 | 论文 | 核心贡献 | 方法要点 | 实验/数据 |
|------|------|----------|----------|------------|
| 8 | **Towards Rigorous Interpretations: a Formalisation of Feature Attribution** | 基于 **Relaxed Functional Dependence** 提出特征归因的形式化定义，给出 **实例级** 与 **任务依赖** 的理论属性；在合成数据上计算“真实”归因，评估现有方法的合规性。 | 发现部分最先进方法在满足必要属性时仍会产生错误归因。 |
| 9 | **Weakly Supervised Multi‑task Learning for Concept‑based Explainability** | 在 **概念层解释** 场景下，引入 **多任务学习**：同时学习 **概念预测** 与 **决策任务**；使用 **专家规则** 生成噪声概念标签，结合 **噪声+金标准** 两种多任务策略。 | 在真实 **欺诈检测** 数据上，概念解释提升 9.26%，决策任务提升 417.8%。 |
| 18 | **Improving Botnet Detection with Recurrent Neural Network and Transfer Learning** | 使用 **Recurrent Variational Autoencoder (RVAE)** 捕获 Botnet 的时序特征；提出 **跨数据集迁移学习** 框架，使得在目标领域上 TPR 达 91.8%（显著高于 68.3% 的单独训练）。 |
| 24 | **Efficient Evolutionary Models with Digraphons** | 通过 **digraphon**（有向图的连续极限）建模进化网络，利用 **Dirichlet Chinese Restaurant Process** 与 **Gibbs 采样** 进行贝叶斯推断，并实现 **动态分段树 + sqrt 分解** 的高效模拟。 |
| 30 | **LCS‑DIVE: An Automated Rule‑based Machine Learning Visualization Pipeline for Characterizing Complex Associations in Classification** | 将 **Learning Classifier Systems (LCS)** 与 **ExSTraCS** 结合，自动生成 IF‑THEN 规则并通过 **特征追踪分数** 完成特征重要性、交互与子群可视化；在模拟遗传数据及真实胰腺癌数据上展示辨别复杂关联的能力。 |
| 35 | **Model‑centric Data Manifold: the Data Through the Eyes of the Model** | 发现 **ReLU 网络** 在训练后形成 **低维 Riemannian 流形**（data leaf），维度受类别数限制；通过实验在 MNIST 上验证叶子间路径连通性与噪声叶的区别。 |
| 36 | **AWCD: An Efficient Point Cloud Processing Approach via Wasserstein Curvature** | 引入 **Wasserstein Curvature** 进行点云去噪，利用 Wasserstein 距离的曲率信息捕获局部结构，适用于高密度噪声数据。 | 与传统去噪算法对比显示更好保形性与噪声抑制。 |

**共性**：在 **解释性** 方向，**形式化理论**（第 8 篇）与 **实际可用工具**（第 9、30、35 篇）并行发展；**弱监督、迁移学习** 与 **概念层解释** 的结合，解决了 **标注稀缺** 与 **人机协同** 的痛点。  

---

## 八、标签噪声与损失函数的理论分析

| 序号 | 论文 | 核心贡献 | 方法要点 | 实验/数据 |
|------|------|----------|----------|------------|
| 10 | **An Exploration into why Output Regularization Mitigates Label Noise** | 证明 **输出
