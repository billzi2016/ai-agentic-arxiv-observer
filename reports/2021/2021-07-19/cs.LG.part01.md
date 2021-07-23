# 2021-07-19 · cs.LG · Part 1/1

> 论文数：49 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑07‑19  cs.LG（机器学习）每日研究动态报告**  
（共 49 篇论文，全文基于摘要原文撰写，未加入任何推测或未出现的信息）

---

## 一、热点方向概览

| 方向 | 涉及论文（编号） | 主要研究问题 |
|------|-------------------|--------------|
| **图神经网络 / 属性图表示** | 1、17、18、43 | ① 解决图自编码器在聚类时的噪声传播与特征漂移；② 通过自监督任务实现图神经网络的自适应迁移学习；③ 引入 Transformer‑style 消息传递以兼顾节点与边的高阶交互；④ 在动态图/在线环境下实现宽‑深 GNN 的分布式在线学习。 |
| **强化学习（安全、探索、迁移）** | 5、7、23、26、30、39、41、45?（攻击检测） | ① 结构化世界信念（Object‑centric belief）在 POMDP 中的推理；② 多任务 RL 的模型迁移理论分析；③ 多模态奖励塑形（JFI+VAE）提升长期探索；④ 将探索与利用策略解耦（DeRL）提升鲁棒性；⑤ 约束惩罚的离线安全 RL（CPQ）；⑥ 基于 Neural Tangent Kernel 的约束策略梯度；⑦ 符号优化中的探索改进。 |
| **生成模型与分布式训练** | 9、10、11、31、38 | ① 新的分布式 GAN 训练框架（本地判别器 + 全局生成器）；② 改进的 SGD 与 NAG 学习率上界；③ 稀疏注意力的 Query Selector 用于长序列预测；④ 结构化 SGMCMC 通过“dropout‑style”加速；⑤ 通过修改损失与相位空间分析 SGD 的极限动力学。 |
| **AutoML、超参数调优与搜索空间分解** | 15、20、33、34、35、36、37、40、43 | ① 基于 “tunable” 概念的超参数可调性实验；② VolcanoML 提出的搜索空间分解框架；③ 两阶段 JTT 方案在无分组信息下提升最坏组鲁棒性；④ 机器人感知的可迁移视觉控制；⑤ 基于聚类结构的深度卷积网络加速；⑥ 在线 STL 进行 100 倍加速的时间序列分解；⑦ 边缘‑云协同的 CNN 切分优化（LMOS）；⑧ 融入波动方程物理约束的矩阵分解；⑨ WD‑GNN 通过线性宽部在线学习实现分布式更新。 |
| **可解释性、因果推断与不确定性归因** | 12、13、14、29、30?（安全约束), 45 | ① DiCE4EL 将里程碑感知的反事实解释引入业务流程预测；② CETransformer 用 Transformer + 对抗网络学习平衡表征以估计因果效应；③ 基于路径积分、反事实与生成模型的分类不确定性归因；④ 线上平台自选实验的因果推断表现不佳的实证研究；⑤ Feature‑Filter 通过抑制“隐蔽特征”检测对抗样本。 |
| **数据质量、隐私与去中心化学习** | 4、16、21、46、48 | ① 调制层（Modulating Layer）通过可靠性信号提升对缺失/低质量数据的鲁棒性；② 子抽样‑shuffle 模型的 RDP 隐私分析；③ RingFed 将模型参数在客户端环形传递以降低通信开销；④ 利用系统上下文信息（信息图）对弱标签进行对比学习；⑤ 多保真度 VAE 用于鲁棒拓扑优化的神经网络代理。 |
| **行业/应用导向** | 2、3、8、44、47、49 | ① ApproxiFramer 将建筑平面草图自动转化为金属结构布局；② VAE‑驱动的性能导向几何生成实现快速建筑形体探索；③ 队列论车辆调度框架提升动态网约车平台收入；⑤ 符号回归 + 因子变量在摩擦系统性能建模中的优势；⑥ 基于机器学习的 COVID‑19 药物疗效真实世界证据分析；⑦ 大规模综述覆盖 16 个医学子领域的 ML/DL 应用。 |

> **总体趋势**：2021 年 7 月的 cs.LG 章节聚焦在 **“把机器学习嵌入真实系统的约束与不确定性”**，包括图结构、物理/几何约束、隐私约束、数据质量约束；并在 **“可解释性/因果/安全”** 方向上出现大量针对工业、医学、城市运营的落地工作。  

---

## 二、核心代表性工作详解

### 1. 图神经网络与属性图聚类  
**(1) Rethinking Graph Auto‑Encoder Models for Attributed Graph Clustering**  
- 揭示了 **Feature Randomness**（聚类噪声导致的特征随机性）与 **Feature Drift**（重构邻接矩阵产生的聚类无关相似性）之间的权衡。  
- 提出 **采样算子 Ξ** 抑制噪声聚类分配；**纠正算子 Υ** 将重构图逐步转化为聚类导向的图。  
- 实验表明，在多种 GAE 基线上均显著提升聚类效果与鲁棒性，且改动可直接嫁接到现有模型。  

**(2) Adaptive Transfer Learning on Graph Neural Networks**  
- 通过 **自监督任务 → 目标任务** 的 **辅助任务权重自适应**（meta‑learning）实现 GNN 的迁移学习。  
- 引入 **一致性度量** 来学习每个辅助任务的权重，解决预训练任务与下游任务的目标差距。  
- 在多个下游图任务（节点分类、图分类）上超过最新的多任务/预训练基线。  

**(3) Learning Attributed Graph Representations with Communicative Message Passing Transformer**  
- 将 **Transformer** 结构与 **图的连通性归纳偏置** 结合，提出 **CoMPT**：在节点‑边之间进行双向信息扩散，利用 **消息扩散机制** 防止信息爆炸。  
- 在 7 大化学属性数据集和 2 大 NMR 数据集上提升约 4% 的预测精度，并通过可视化证明了更丰富的结构表征。  

**(4) Wide and Deep Graph Neural Network with Distributed Online Learning**  
- **WD‑GNN** 包括 **线性宽部（图滤波器）** 与 **非线性深部（传统 GNN）**。在线阶段仅对宽部进行分布式在线学习，使得整体训练保持凸性，可在动态网络（链接失效/拓扑变化）中快速适配。  
- 在电影推荐、源定位、机器人群体控制三类任务中验证了对图结构变化的鲁棒性与收敛速度。  

### 2. 强化学习：安全、探索、迁移  
**(5) Structured World Belief for Reinforcement Learning in POMDP**  
- 引入 **object‑centric belief state**（由 SMC 粒子生成）来解决部分可观测环境中的不确定性。  
- 设计 **object‑centric dynamics 模型** 强化对象永存性，使得即便对象长时间不可见仍能被跟踪。  
- 实验显示在过滤、生成及 RL 控制任务上显著提升准确性与鲁棒性。  

**(6) Provably Efficient Multi‑Task Reinforcement Learning with Model Transfer**  
- 在 **异构多玩家 MDP** 场景下，提出基于 **模型迁移** 的学习算法，并给出 **gap‑dependent / gap‑independent** 的上、下界，揭示多任务信息共享的本质复杂度。  

**(7) Multimodal Reward Shaping for Efficient Exploration in Reinforcement Learning**  
- 用 **Jain’s Fairness Index (JFI)** 替代传统的熵正则化，提供更易计算且稳健的全局探索度量。  
- 结合 **VAE** 捕获状态新颖性，形成 **多模态内在奖励**（MMRS），在多种基准环境中超越现有奖励塑形方法。  

**(8) Decoupled Reinforcement Learning to Stabilise Intrinsically‑Motivated Exploration**  
- 将 **探索策略** 与 **利用策略** 解耦，分别训练两套策略网络。通过 **divergence‑constraint 正则化** 缓解探索奖励非平稳带来的不稳定。  
- 在稀疏奖励环境中对多种内在奖励（信息增益、预测误差）表现出更好的鲁棒性与样本效率。  

**(9) Constraints Penalized Q‑Learning for Safe Offline Reinforcement Learning**  
- 针对 **离线安全 RL**，提出 **CPQ**：在 Q‑学习目标中加入 **约束惩罚**，并允许混合行为策略数据。理论与实验均表明在多个基准控制任务上实现更高安全性与回报。  

**(10) Constrained Policy Gradient Method for Safe and Fast Reinforcement Learning: a Neural Tangent Kernel Based Approach**  
- 通过 **神经切线核 (NTK)** 在策略梯度中显式计算 **“lazy learning”** 的参数变化，进而在任意状态下评估并约束策略。  
- 在 CartPole、Lunar Lander 两个环境中展示了约束信息可显著提升学习速度与透明度。  

### 3. 生成模型与分布式学习  
**(11) A New Distributed Method for Training Generative Adversarial Networks**  
- 每台设备本地训练 **判别器**，中心服务器聚合 **判别器平均** 并同步 **生成器**。提供两种 **并行度** 的更新调度。  
- 在 MNIST、CIFAR‑10、CelebA 三个数据集上收敛更快，超越已有分布式 GAN 框架。  

**(12) Improved Learning Rates for Stochastic Optimization**  
- 给出 **SGD** 与 **NAG** 在更宽松假设下的 **学习率上界**，在某些情形下提升收敛速率或保持原有速率并放宽条件。  
- 实验验证了理论改进在实际深度网络训练中的有效性。  

**(13) Long‑term series forecasting with Query Selector – efficient model of sparse attention**  
- 提出 **Query Selector**：一种确定性稀疏注意力构造方法，显著降低 Transformer 的 O(N²) 计算复杂度。  
- 在 ETT、Helpdesk、BPI’12 三大时间序列基准上取得 SOTA 性能。  

**(14) Structured Stochastic Gradient MCMC**  
- 通过 **Langevin‑type** 动力学将部分潜变量在历史迭代中进行 **平均**（“dropout‑style”），有选择地 **破坏** 统计依赖，从而加速混合。  
- 在 ResNet‑20 上针对 CIFAR‑10、SVHN、FMNIST 展示了收敛速度和最终精度均优于传统 SG‑MCMC 与 VI。  

**(15) The Limiting Dynamics of SGD: Modified Loss, Phase Space Oscillations, and Anomalous Diffusion**  
- 将 SGD 在有限学习率、批大小下建模为 **欠阻尼 Langevin 方程**，进一步用 **Fokker‑Planck** 分析得出 **修改后的损失** 与 **概率流** 才是决定长时行为的关键。  
- 在线性回归和 ResNet‑18 上实验验证，解释了训练后期参数的 **异常扩散** 与 **相空间振荡** 现象。  

### 4. AutoML 与超参数调优  
**(16) Experimental Investigation and Evaluation of Model‑based Hyperparameter Optimization**  
- 对 6 种常用模型（Random Forest、XGBoost 等）共计 30 个超参数进行系统实验，提供 **调参重要性**、**两阶段** 与 **全局** 调参实验结果。  
- 引入 **共识排序** 方法综合多模型调参结果，配套使用 **mlr** 与 **SPOT** 包实现完整工作流。  

**(17) VolcanoML: Speeding up End‑to‑End AutoML via Scalable Search Space Decomposition**  
- 将大规模 AutoML 搜索空间 **分块** 为若干子空间（特征工程、模型选择、超参数），并采用 **Volcano‑style 执行模型** 类似数据库查询优化。  
- 实验证明其在搜索效率与表达能力上显著优于 auto‑sklearn 等现有系统。  

**(18) Just Train Twice: Improving Group Robustness without Training Group Information**  
- 两阶段训练：先普通 ERM，后对第一阶段误分类样本 **上采样**（JTT），在不依赖大量分组标签的情况下提升 **最差组**（worst‑group）准确率，缩小与 group‑DRO 的差距至 75%。  

**(19) Know Thyself: Transferable Visual Control Policies Through Robot‑Awareness**  
- 将 **机器人感知模块**（可解析解析动力学）与 **可迁移世界动力学** 进行模块化耦合，实现 **零样本转移** 视觉操控。  
- 在真实与仿真桌面操作任务中显著提升跨机器人迁移性能。  

**(20) A New Clustering‑Based Technique for the Acceleration of Deep Convolutional Networks**  
- 通过在 **模型压缩** 中使用 **结构化聚类中心**（比传统 k‑means 多出更多中心）实现 **加速**（理论上可达 2‑3 倍），并给出影响加速的关键超参数。  

**(21) OnlineSTL: Scaling Time Series Decomposition by 100×**  
- 提出 **在线 STL**（Seasonal‑Trend‑Loess）算法，在不牺牲分解质量的前提下实现 **百倍** 吞吐提升，已在高频监控系统中上线。  

**(22) Latency‑Memory Optimized Splitting of Convolution Neural Networks for Resource Constrained Edge Devices**  
- 将 CNN 拆分为 **边缘** 与 **云端** 两段，建立 **多目标（最小延迟‑最大资源利用）** 优化模型 **LMOS**，在真实边缘设备上取得显著的延迟降低与资源利用率提升。  

### 5. 可解释性、因果推断与不确定性归因  
**(23) DiCE4EL: Interpreting
