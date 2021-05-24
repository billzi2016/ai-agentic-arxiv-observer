# 2021-05-19 · cs.LG · Part 1/1

> 论文数：33 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑05‑19 cs.LG 每日研究动态报告**  
（共 33 篇论文，基于标题与摘要全文撰写，力求完整、准确、面向非专业读者）

---

## 1. 引言

本日 cs.LG（机器学习）板块出现了多种前沿研究：  
- **强化学习 / 多臂赌博** 在推荐系统、医疗治疗和探索策略层面得到新模型与新理论的突破；  
- **自监督 / 对比学习** 继续向异构图、视觉特征与联邦学习扩展，出现了多视图、原型驱动及加权设计的创新；  
- **不确定性与物理约束** 通过贝叶斯、误差‑在‑变量（Errors‑in‑Variables）以及能量守恒等手段，使模型在噪声、稀缺数据或物理规律约束下更可靠；  
- **高效与分布式训练** 通过局部‑全局混合的 Gossip‑PGA、局部自适应步长的 Boosting‑VI、单层 Vision‑Transformer 早退等手段，显著降低通信或计算成本；  
- **生成模型和结构化生成**（E‑NF、GA‑NAS、GAN‑NAS）在 3D 分子、图结构与神经网络搜索等领域实现了更高的生成质量与搜索效率；  
- **跨领域应用**（COVID‑19 氧疗、航班延误、物流需求、糖尿病/肺癌风险预测等）显示机器学习正向真实医疗、交通与物流系统渗透。

下面按 **研究主题** 对全部 33 篇工作进行归类、核心贡献、方法要点以及实验/应用场景的逐条阐述，随后给出 **新颖方法亮点** 与 **发展趋势**。

---

## 2. 热点方向概览  

| 方向 | 代表性论文（编号） | 关键关键词 |
|------|-------------------|------------|
| **强化学习 / 多臂赌博** | 1, 4, 9, 20 | Incentivized bandits、RL‑Oxygen、DESSCA、Diffusion approx. |
| **自监督 & 对比学习（图/视觉）** | 8, 14, 28, 27 | FedProto、HeCo、Heterogeneous Contrastive、Feature Contrastive |
| **不确定性 & 物理约束** | 13, 17, 33 | Errors‑in‑Variables、Conservation law embedding、Input‑dependent label noise |
| **高效 / 分布式训练** | 12, 21, 15, 31 | Gossip‑PGA、Boosting‑VI、Single‑layer ViT‑early‑exit、Lewis‑weight subsampling |
| **生成模型 & 结构化生成** | 11, 24, 25?（GAN‑NAS） | E‑NF、Generative Adversarial NAS、GAN‑NAS for maps |
| **可解释 / 风险预测 / 业务化** | 4, 5, 7, 16, 30, 32, 25 | RL‑Oxygen, compositional math, TrajCNN, periodic freight demand, Transformer‑based Medicare encoder, lung‑cancer web UI, diabetes risk |
| **模型可训练性 / 训练动力学** | 2, 10, 22, 3 | Variability of MLP, classifier agreement, image‑to‑map translation, KD loss analysis |
| **统计/优化新框架** | 6, 18, 23, 26, 29 | Latent Gaussian Boosting, Free‑energy node embedding, DumbleDR, Graph sanitation, DistTune traffic prediction |

> **注**：表中仅列出主题下的代表论文，后续章节会对每篇论文逐一说明。

---

## 3. 代表性工作细分  

### 3.1 强化学习 & 多臂赌博  

| 编号 | 题目 | 核心贡献 | 方法要点 | 实验/应用 |
|------|------|----------|----------|------------|
| **1** | *Incentivized Bandit Learning with Self‑Reinforcing User Preferences* | 首次将 **激励支付** 与 **用户自强化偏好** 融入 MAB 框架；提出两种 **$O(\log T)$**  regret 与支付的策略。 | ① 随机抽臂模型 + 多色 Polya urn 非线性反馈 ② “At‑Least‑$n$ Explore‑Then‑Commit” 与 “UCB‑List”。 | 通过数值仿真验证对不同支付/奖励设置的鲁棒性。 |
| **4** | *Reinforcement Learning Assisted Oxygen Therapy for COVID‑19 Patients Under Intensive Care* | 用 **深度 RL** 学习个体化 **氧流量控制策略**，显著降低 ICU 病亡率并节约氧资源。 | 将氧流量与患者健康状态建模为 **马尔可夫决策过程**；使用历史 1 372 例电子健康记录进行离线学习。 | 与标准治疗比较，死亡率下降 2.57%（7.94%→5.37%），推荐氧流量比实际低 1.28 L/min。 |
| **9** | *Improved Exploring Starts by Kernel Density Estimation‑Based State‑Space Coverage Acceleration in Reinforcement Learning* | 提出 **DESSCA**：基于核密度估计的状态空间覆盖加速，使探索更均衡，适用于连续状态空间。 | 在 **Exploring Starts** 框架中为罕见状态分配更高采样权重，可自定义目标分布。 | 在 MountainCar、CartPole、 电机控制等环境下，用 DQN/DDPG 实验表明学习更稳定、最终性能提升。 |
| **20** | *Diffusion Approximations for Thompson Sampling in the Small Gap Regime* | 在 **小间隔（small‑gap）** 环境下，证明多种 **采样‑基 bandit**（包括 Thompson Sampling、Bootstrap）收敛到同一 **随机微分方程**；展示 **模型误设** 对 regret 的连续影响。 | 采用 **连续映射定理** 推导弱收敛；提供 **算法不变性原理**。 | 理论证据覆盖广泛的指数族、Bootstrap bandits，说明在细微奖励差异时模型鲁棒性更重要。 |

**共同点**：全部聚焦于 **探索‑利用平衡** 与 **真实系统约束**（用户激励、医疗安全、物理状态空间），通过 **理论上界** 与 **真实或仿真数据** 双重验证，体现强化学习在实际业务中的可行性。

---

### 3.2 自监督 & 对比学习（图/视觉）  

| 编号 | 题目 | 核心贡献 | 方法要点 | 实验/应用 |
|------|------|----------|----------|------------|
| **8** | *Prototype Guided Federated Learning of Visual Feature Representations* | 首个在 **联邦学习** 中利用 **原型（prototype）边际** 引导特征学习的框架 **FedProto**。 | ① 计算各客户端特征原型的 **margin**；② 用 **注意力机制** 对全局聚合加权；③ 额外提出三种分析特征分布的工具。 | 在 ImageNet 分类、语义分割（DeepLabV3）等任务上取得 **SOTA** 收敛速度和精度，同时降低预测不确定性。 |
| **14** | *Self‑supervised Heterogeneous Graph Neural Network with Co‑contrastive Learning* | 为 **异构图**（多类型节点/关系）提出 **跨视图对比学习**（HeCo），同时引入 **view mask** 与 **hard‑negative** 生成。 | 两视图：**网络模式（schema）** 与 **元路径**；跨视图正负样本抽取后共同监督；两种硬负样本扩展提升鲁棒性。 | 在多个真实 HIN（如学术网络、电子商务）上超越现有自监督基线。 |
| **27** | *Balancing Robustness and Sensitivity using Feature Contrastive Learning* | 引入 **Feature Contrastive Learning (FCL)**，在 **鲁棒训练** 与 **对稀有/弱特征敏感性** 之间寻找平衡。 | 通过 **上下文特征效用** 与 **上下文特征敏感度** 两个概念，构造对比损失，使模型更关注高效用特征。 | 在视觉（CIFAR‑10/100、ImageNet）与 NLP（SST‑2、SNLI）任务上验证，兼得鲁棒性和对噪声的灵敏度提升。 |
| **28** | *Heterogeneous Contrastive Learning* | 将 **加权无监督** 与 **加权监督** 对比损失统一，用以处理 **多模态、多标签** 异构数据中的 **错误负样本**。 | 通过 **相似度自适应权重** 抑制误判负样本；提供理论证明并在真实数据集上验证。 | 在多模态推荐、医学影像等场景显著提升表示学习质量。 |
| **15** | *Single‑Layer Vision Transformers for More Accurate Early Exits with Less Overhead* | 将 **Vision‑Transformer** 结构化为 **单层**，配合 **细粒度早退（early‑exit）** 机制，提升轻量化推断的精度与效率。 | ① 仅使用一层自注意力块；② 设计 **多模态（视觉+音频）** 融合早退分支；③ 提出 **跨模态早退整合** 方法。 | 在图像、音频分类以及音视频人群计数任务上实现 **更高** 的早退精度，且计算开销更低。 |

**共同点**：均利用 **对比学习的正负样本构造** 来挖掘隐藏结构，只是关注点不同：联邦学习的 **模型聚合**、异构图的 **多视图**、鲁棒性‑敏感性的 **特征效用**、以及 **早退推理** 的 **计算预算**。这些工作共同推动了 **自监督在稀缺标签场景** 的实用化。

---

### 3.3 不确定性、误差建模与物理约束  

| 编号 | 题目 | 核心贡献 | 方法要点 | 实验/应用 |
|------|------|----------|----------|------------|
| **13** | *Aleatoric uncertainty for Errors‑in‑Variables models in deep regression* | 将 **Errors‑in‑Variables (EIV)** 引入 **贝叶斯深度回归**，区分 **输入噪声（aleatoric）** 与 **模型不确定性（epistemic）**。 | 在网络的 **输入层** 上加入 **输入噪声随机变量**，并进行后验推断；对比标准贝叶斯回归。 | 在合成与真实回归任务上显示 **更宽** 的置信区间覆盖率，且预测精度保持不变。 |
| **17** | *Physical Constraint Embedded Neural Networks for inference and noise regulation* | 将 **奇偶对称性** 与 **能量守恒** 嵌入网络结构，实现 **噪声鲁棒** 与 **物理解释**。 | ① 偶奇分解网络 → 自动学习对称分量；② 在符号回归任务中加入 **能量守恒** 限制。 | 在噪声数据上表现出比普通网络更低误差，并成功恢复符合物理定律的符号表达式。 |
| **33** | *Correlated Input‑Dependent Label Noise in Large‑Scale Image Classification* | 通过在 **最终隐藏层** 放置 **多元正态潜变量**，建模 **输入‑依赖的标签噪声**（异方差噪声），捕捉类间噪声关联。 | 学习 **协方差矩阵** 作为 **aleatoric 不确定性**；该层可直接替换普通全连接层。 | 在 ImageNet、ImageNet‑21k、JFT、WebVision 等 1M‑300M 规模数据上提升 1‑3% 绝对准确率，创下 **WebVision 1.0** 最高记录。 |

**共同点**：三篇工作都把 **噪声/约束建模** 直接放入网络内部（输入层、隐藏层或结构层），从而在 **不增加显著计算负担** 的前提下提升 **鲁棒性、可解释性** 与 **可信度**。这反映了机器学习从 “黑盒” 向 “可解释/可信” 转型的趋势。

---

### 3.4 高效 / 分布式训练  

| 编号 | 题目 | 核心贡献 | 方法要点 | 实验/应用 |
|------|------|----------|----------|------------|
| **12** | *Accelerating Gossip SGD with Periodic Global Averaging* | 在 **Gossip SGD** 中加入 **周期性全局平均（PGA）**，显著降低稀疏网络的收敛慢问题。 | 将 **全局同步** 与 **局部邻居平均** 交替进行；理论上将瞬态阶段复杂度从 $\Omega(\beta^4 n^3/(1-\beta)^4)$ 改为 $\Omega(\beta^4 n^3 H^4)$，$H$ 为全局平均周期。 | 在 ResNet‑50（ImageNet）与 BERT（语言建模）大规模实验中验证加速效果。 |
| **21** | *Boosting Variational Inference With Locally Adaptive Step‑Sizes* | 通过 **局部曲率感知的回溯步骤** 改进 **Boosting VI**，显著降低时间/内存需求。 | ① 解析全局 KL 曲率导致的瓶颈；② 采用 **局部曲率估计** 与 **近似回溯**；③ 给出新的收敛率。 | 在合成与真实数据集上展示在相同计算预算下比传统 Boosting VI 更快收敛。 |
| **15
