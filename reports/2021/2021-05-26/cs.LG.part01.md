# 2021-05-26 · cs.LG · Part 1/1

> 论文数：34 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑05‑26 cs.LG 当日研究动态报告  
（共 34 篇论文，全部基于摘要信息撰写，未进行任何捏造）

---

## 一、热点方向概览  

| 方向 | 涉及论文（编号） | 主要关注点 |
|------|------------------|-----------|
| **1. 表征学习与评估** | 1、3、12、13、17、18、33 | 如何在离线数据、图结构、代码抽象语法树 (AST) 或长序列上学到 **低维、可解释、几何良好** 的特征；对应的理论收敛与系统实现。 |
| **2. 稳健性、对抗与可靠性** | 4、7、8、15、20、23、27、29 | 从 **基准设计**、**黑盒攻击**、**新型防御**（原型分离、快速多范数训练、空间平滑）到 **对优化问题的因果攻击** 与 **鲁棒性理论**（等周率）。 |
| **3. 持续学习、联邦与分布式系统** | 6、14、21、22、25、31、32 | **在线/增量学习**、**隐私保护的联邦学习**、**低精度硬件**、**可动态粒度剪枝**、**基于图结构的聚类联邦**、**全栈加速器搜索**、**异步跨平台学习系统**。 |
| **4. 图 / 分子 / 程序分析** | 2、7、12、16、24、26 | **分子动力学的线性时序算子**、**图嵌入的黑盒对抗**、**代码结构预训练（TreeBERT）**、**链接预测基准的 OOV 问题**、**半监督聚类的双向约束**、**自监督 Bug 检测与修复（BugLab）**。 |
| **5. 不确定性估计与预测** | 9、11、28、19 | **流感预报的贝叶斯神经网络**、**Saliency 模型的校准（DeepGaze IIE）**、**预测维护的时间序列异常评估框架**、**预测‑再插值的稳健分类**。 |
| **6. 应用层面情感、手写、医学等** | 5、10、14、34 | **Twitter 多标签情感识别**、**IMU 手写识别**、**联邦 ECG 分类并解释**、**受量子物理启发的稀疏张量分类器**。 |

> **整体趋势**：从单一模型的性能提升，转向 **表示的可解释性、跨域稳健性、系统层面的资源效率**（硬件、计算与通信），以及 **大规模分布式/联邦学习** 的实际落地。对 **对抗安全** 与 **评估基准可靠性** 的关注继续深化。

---

## 二、代表性工作详细解读  

### 1. 表征学习与几何评估  

| 编号 | 题目 | 核心贡献 & 方法 | 任务 / 数据 | 关键实验 |
|------|------|----------------|------------|----------|
| **1** | **Provable Representation Learning for Imitation with Contrastive Fourier Features** | - 提出 **对目标策略的上界紧逼的表示学习目标**，在目标策略不一定低维的情况下仍能保证性能差距上界。<br>- 目标函数可实现为 **对比学习**，转移动力学由 **隐式能量模型** 或 **随机 Fourier 特征的线性模型** 近似。 | 离线经验数据 → 学习低维状态表示 → 迁移到 **模仿学习**（Imitation Learning） | 在 **表格环境** 与 **Atari 高维游戏** 上均表现出更快的样本效率。 |
| **3** | **The Graph Cut Kernel for Ranked Data** | - 设计 **基于图割函数的核**，利用子模优化实现 **对部分排序** 的高效相似度计算。<br>- 兼顾 **效率** 与 **核方法理论保证**。 | 排序数据（如推荐系统） | 实验显示在大规模部分排序任务上相较于传统核方法计算成本显著降低。 |
| **12** | **TreeBERT: A Tree-Based Pre-Trained Model for Programming Language** | - 将 **抽象语法树 (AST)** 表示为 **一组组成路径**，加入 **节点位置信息**。<br>- 两大预训练目标：**Tree Masked LM (TMLM)**（基于树结构的遮盖） 与 **Node Order Prediction (NOP)**（学习节点顺序约束）。 | 多语言代码数据集 | 在 **代码摘要** 与 **文档生成** 两项任务上超过所有已有代码预训练模型；对 **未见语言** 亦有良好迁移。 |
| **13** | **GeomCA: Geometric Evaluation of Data Representations** | - 提出 **GeomCA**，从 **几何/拓扑属性**（如局部维度、曲率、连通性）评估表征质量，独立于下游任务。 | 各类对比学习、生成模型、监督模型的特征向量 | 对比多种表示学习模型，展示几何度量与下游性能的关联性。 |
| **17** | **Finite‑Sample Analysis of Off‑Policy Natural Actor‑Critic with Linear Function Approximation** | - 开发 **Off‑policy Natural Actor‑Critic**（NAC）新变体，使用 **n‑step TD** 解决 “deadly triad”。<br>- 给出 **样本复杂度 $\mathcal{O}(\epsilon^{-3})$** 与 **自然梯度 $\mathcal{O}(1/T)$** 收敛率的有限样本界。 | 连续控制任务（标准 RL 环境） | 理论证明配合实验，表明在仅需 **行为策略充分探索** 的前提下即可实现更快收敛。 |
| **18** | **Successive Convex Approximation Based Off‑Policy Optimization for Constrained Reinforcement Learning** | - 将 **约束 MDP** 的原始非凸问题转化为 **序列凸代理**（SCA）<br>- 通过 **拉格朗日对偶** 在高维参数化策略上高效求解。<br>- 采用 **经验回放** 复用旧经验，降低在线学习成本。 | 多种约束 RL 环境（安全约束、资源约束） | 在实际工程系统仿真中证明可 **几乎必然收敛到 KKT 点**，且对 **时变状态分布** 具鲁棒性。 |
| **33** | **Sequence Parallelism: Long Sequence Training from System Perspective** | - **序列并行**：将超长输入切块分配至多 GPU，使用 **环形通信 + Self‑Attention**（Ring Self‑Attention, RSA）实现跨块注意力。<br>- 与 **数据/流水线/张量并行** 兼容，实现 **4D 并行**。 | Transformer（稀疏注意力） | 在 64×P100 GPU 上实现 **批大小提升 13.7×、序列长度提升 3.0×**；稀疏注意力情况下可处理 **>114k tokens** 的序列。 |

**共性**：均围绕 **如何在资源受限（离线数据、硬件、计算）** 的条件下，学习 **结构化、几何良好** 的表示或策略，并提供 **理论收敛/上界** 或 **系统实现** 的证据。  

**差异**：  
- 1 侧重 **模仿学习的表示加速**，利用 **随机 Fourier 特征** 近似动态；  
- 3 关注 **排序数据的核函数**，完全基于 **子模优化**；  
- 12 与 13 则聚焦 **代码/通用表示的内部结构**（树/几何）评估；  
- 17/18 为 **强化学习** 方向，分别在 **自然梯度** 与 **约束优化** 上提供新算法与有限样本分析；  
- 33 解决 **系统层面的序列长度瓶颈**，实现 **跨设备注意力**。

---

### 2. 稳健性、对抗与可靠性  

| 编号 | 题目 | 关键创新 | 防御 / 攻击目标 | 实验 / 数据 |
|------|------|----------|----------------|-------------|
| **4** | **Using the Overlapping Score to Improve Corruption Benchmarks** | 定义 **Corruption Overlapping Score**，量化不同图像/视觉腐蚀之间的相关性。 | 评估/改进 **鲁棒性基准** 的代表性 | 在 ImageNet‑C 等常用腐蚀基准上展示分数可发现冗余并指导基准设计。 |
| **7** | **Adversarial Attack Framework on Graph Embedding Models with Limited Knowledge** | - 将图嵌入视为 **图滤波器**（graph filter），利用 **图信号处理** 关联理论。<br>- 设计 **GF‑Attack**：只需 **黑盒访问**（无标签、无预测），直接攻击滤波器。 | **图嵌入模型**（GCN、GraphSAGE、DeepWalk 等） | 对 4 种主流图嵌入模型、多个基准数据集验证攻击成功率高且不需层数信息。 |
| **8** | **Deep Repulsive Prototypes for Adversarial Robustness** | - 在 **输出空间** 中构造 **类原型**，强制 **类间距离大**（repulsive）。<br>- 训练过程不使用对抗样本，提升 **自然精度** 与 **大扰动鲁棒性**。 | 防御 **$l_p$ 对抗攻击**（CIFAR‑10/100） | 在 **不做对抗训练** 的情况下，CIFAR‑10 取得 **>50%** 的鲁棒性，CIFAR‑100 **>20%**，均优于对抗训练模型。 |
| **15** | **Adversarial Robustness against Multiple and Single $l_p$‑Threat Models via Quick Fine‑Tuning of Robust Classifiers** | - **E‑AT**：利用 **$l_p$‑球几何**，一轮快速微调即可把单一 $l_p$‑鲁棒模型转换为 **多范数鲁棒**。<br>- 对 ImageNet 只需 **1 epoch**，CIFAR‑10 **3 epochs**。 | 多 $l_p$ 归一化对抗防御 | 在 ImageNet、CIFAR‑10/100、ViT 上达成 **首个多范数鲁棒 ImageNet** 模型，显著提升 SOTA。 |
| **20** | **Blurs Behave Like Ensembles: Spatial Smoothing to Improve Accuracy, Uncertainty, and Robustness** | - 在卷积层后加入 **模糊（blur）层**，实现 **特征图空间平滑**，等价于 **局部集成**。<br>- 解释 **Global Average Pooling、Pre‑activation、ReLU6** 为特殊平滑。 | 提升 **BNN** 与普通网络的 **准确率、置信度校准、对抗鲁棒性** | 在多种 BNN 架构上，仅需少量 ensemble 即达 **显著** 的性能提升。 |
| **23** | **Structural Causal Models Reveal Confounder Bias in Linear Program Modelling** | 将 **Pearl 的因果模型** 引入 **线性规划 (LP)**，定义 **对 LP 的对抗样本**。（通过 SCM 注入混淆因素） | 对 **LP 求解** 的 **对抗攻击**（线性分配、最短路、能源系统） | 给出理论证明与三个实际 LP 的实例，展示因果混淆导致的鲁棒性漏洞。 |
| **27** | **A Universal Law of Robustness via Isoperimetry** | - 证明 **平滑插值** 需要 **$d$ 倍参数量**（$d$ 为数据维度），从 **等周率** 出发给出 **过参数化的必要性**。<br>- 为 **深度网络鲁棒性** 提供 **普适性理论**。 | 理论解释 **为何深度网络需要大量参数** 以保持平滑泛化 | 对两层网络、Gaussian 输入给出具体计算，验证与先前经验一致。 |
| **29** | **Fooling Partial Dependence via Data Poisoning** | - 首次使用 **遗传算法** 与 **梯度法** 制造 **数据投毒**，使 **Partial Dependence Plots (PDP)** 被误导。<br>- 攻击是 **模型不可知** 与 **解释不可知** 的双向通用。 | **模型解释（PDP）** 的 **对抗篡改** | 在金融、医疗类数据集上展示 PDP 曲线可被系统性拉偏，警示解释可靠性风险。 |

**共性**：  
- 对 **鲁棒性基准** 与 **解释可靠性** 的 **度量/改进**（4、29）正逐渐成为独立研究课题。  
- **防御** 方向从 **对抗训练**（8）转向 **
