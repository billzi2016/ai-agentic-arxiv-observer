# 2020-07-01 · cs.LG · Part 1/1

> 论文数：57 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑07‑01 cs.LG 每日研究动态报告**  
（共 57 篇论文，全部基于摘要原文撰写，未加入任何推断或捏造信息）

---

## 一、热点方向概览

| 方向 | 涉及论文（编号） | 关键趋势 |
|------|-------------------|----------|
| **不确定性与安全‑关键因果推断** | 1、13、10、20 | 将不确定性建模（贝叶斯、cGAN、熵正则）直接嵌入预测模型，以在 “no‑overlap” 或协变量偏移情形下给出可靠的决策警示。 |
| **强化学习（RL）新范式** | 2、3、6、16、27、38、40、43、55、37、19 | ‑ 结合 **模仿学习/层次结构**（3）<br>‑ **多阶段/协作**（6、16）<br>‑ **自适应离散化** 与 **模型‑基** 设计（38）<br>‑ **分布式/压缩** 与 **线性收敛**（9、19）<br>‑ **对称/等变网络**（55）<br>‑ **生成对抗的任务生成**（16）<br>‑ **对抗游戏** 用于攻击生成（39） |
| **图与几何表示学习** | 7、11、15、21、28、29、31、12、22、34 | 从 **伪黎曼流形（Ultrahyperbolic）**（7）到 **高阶 Weisfeiler‑Lehman**（15），以及 **知识图谱**（11）和 **河网结构**（29）等多样化几何结构；同时出现 **稀疏随机最短路**（22）和 **迭代切片流**（34）等创新的图‑概率工具。 |
| **对比学习与自监督** | 8、34、48、33 | **Debiased Contrastive Learning**（8）明确纠正负样本同标签的偏差，提供理论泛化界；**Sliced Iterative Normalizing Flows**（34）提出非梯度、切片式的密度变换；**Survey**（48）系统梳理自监督序列转移的最新进展。 |
| **鲁棒学习与噪声标签** | 10、20、24、41、44、39 | **Temporal Calibrated Regularization**（10）使用上一步预测与原始标签的时间校准；**Online Robust Regression via SGD on the ℓ₁ loss**（20）给出对抗噪声的 SGD 收敛率；**Continual Learning with Replay**（24）以及 **Adversarial Example Games**（39）提供了对抗与忘记问题的系统解决方案。 |
| **优化、分布式与压缩** | 9、18、26、30、45、49、57 | **LEAD**（9）实现 **线性收敛** 的去中心化压缩优化；**Single‑Shot Structured Pruning Before Training**（18）与 **Go Wide, Then Narrow**（49）展示了在训练前/后进行结构压缩的两条路径；**On‑Convergence‑Diagnostic Step Sizes**（26）提出检测 SGD 稳定阶段的统计检验。 |
| **贝叶斯、变量选择与多臂赌博** | 4、17、46、40、23 | **Thompson Variable Selection**（4）将多臂赌博的后验抽样用于大规模变量选择；**Global vs Myopic Bayesian Parameter Estimation**（17）对比长视野与一步策略的效用；**Incremental Bayesian Tensor Learning**（46）在结构健康监测中实现缺失数据插补。 |
| **因果发现与解释** | 31、42、12、14、56 | **Causal Discovery in Physical Systems from Videos**（31）实现端到端视频因果图学习；**In‑Distribution Interpretability for Challenging Modalities**（42）把生成模型用于音乐、城市仿真解释；**Belief Propagation Neural Networks**（12）把 BP 的统计性质转为可学习的神经算子。 |
| **行业/应用驱动** | 27、28、29、30、52、53、50、55 | **UAV Path Planning for Wireless Data Harvesting**（27）展示了基于 **DDQN** 的通用航线学习；**Financial Embeddings over Time**（28）首次把动态图嵌入用于宏观经济分析；**HydroNets**（29）把河网结构注入水文预测；**Hospital Admission Location Prediction**（52）使用学生‑教师 curriculum RL；**Data‑Driven Corrosion Assessment**（53）与 **MAGIC**（50）分别聚焦于基础设施与脑疾病的机器学习建模。 |

---

## 二、代表性工作详解（按主题归类）

### 1. 不确定性‑感知的因果效应推断  
**[1] Identifying Causal‑Effect Inference Failure with Uncertainty‑Aware Models**  
- 将 **不确定性估计** 融入目前主流的神经因果估计网络（如 T‑Learner、DR‑Learner 等），使模型在 **高维无重叠（no‑overlap）** 与 **协变量偏移（covariate shift）** 时能够自动发出 “不可信” 警报。  
- 实验显示，在两种极端情形下（缺乏重叠、分布漂移），加入不确定性后模型的预测误差显著低于传统确定性模型，同时不确定性量化帮助避免对决策者的误导。

**[13] Estimation with Uncertainty via Conditional Generative Adversarial Networks**  
- 通过 **cGAN** 的“逆向”使用（把噪声作为输入，真实标签作为条件），得到 **概率预测** 而非点估计。  
- 引入 **熵**（回归）和 **相对熵**（分类）度量不确定性，证明在噪声数据上相比传统 ANN 有更稳健的表现，并在 **股市预测** 与 **图像分类** 两个任务上展示了可靠的置信区间。

**[10] Temporal Calibrated Regularization for Robust Noisy Label Learning**  
- 采用 **时间校准**（结合当前 epoch 的原始标签与上一 epoch 的模型预测）来约束网络学习“简单模式”，实现了在 **标签噪声** 环境下的轻量级鲁棒性提升。实验覆盖多种网络结构与数据集，均表现出一致的噪声容忍提升。

**[20] Online Robust Regression via SGD on the ℓ₁ loss**  
- 在 **流式** 设定下，对 **ℓ₁ 损失** 进行 **Polyak‑Ruppert** 平均化的 SGD，证明收敛率仅随 **被污染比例** \(\eta\) 的二次倒数增长，且不依赖污染样本的具体数值。实验验证了在存在 **adversarial noise** 时的高效性。

### 2. 强化学习的多样化创新  

| 编号 | 方法名称 | 核心贡献 | 任务/实验场景 |
|------|----------|----------|--------------|
| **2** | **Regularly Updated Deterministic (RUD) policy gradient** | 证明 **Replay Buffer** 中新数据的利用率提升；低方差 Q‑value 适配 **Clipped Double Q‑learning**； | Mujoco 连续控制基准 |
| **3** | **Hierarchical Reinforcement‑Imitation Learning (H‑ReIL)** | 将离散 **模仿学习**（低层）与 **强化学习**（高层）层级化，实现在 **近撞车** 场景的快速切换；实验与用户研究均显示安全性与效率提升。 |
| **6** | **Cooperative Soft Actor‑Critic (CSAC)** | 每个阶段的 **agent** 同时最大化 **当前** 与 **下一** agent 的 **critic**，实现 **多阶段**（多房间迷宫）任务的协同学习，成功率提升 ≥ 20 %，收敛速度提升 ≥ 4×。 |
| **16** | **Adaptive Procedural Task Generation (APT‑Gen)** | 通过 **黑盒程序生成器** 与 **adversarial discriminator** 自动构造课程；在 **网格世界** 与 **机器人操作** 中显著优于固定‑任务基线。 |
| **27** | **DDQN‑based UAV Path Planning** | 使用 **双深度 Q‑网络**（DDQN）与 **地图‑中心卷积**，实现对 **传感器数量、位置、飞行时间** 等参数的 **零样本迁移**。 |
| **38** | **Adaptive Discretization for Model‑Based RL** | 将 **乐观一步价值迭代** 与 **自适应空间划分** 结合，提供 **最坏情况 regret** 上界；实验显示在连续控制任务上比固定划分更快收敛、占用更少内存。 |
| **55** | **Group Equivariant Deep Reinforcement Learning** | 将 **Equivariant CNN** 引入 **Deep Q‑Learning**，显著提升在高度对称环境（如旋转、平移）下的样本效率和鲁棒性。 |
| **43** | **Bandit Linear Control** | 在 **线性系统** 中仅观测 **单一步成本**（Bandit feedback），提出新算法实现 **√T** 级别的 regret，覆盖光滑与非光滑成本。 |
| **37** | **Learning Search Space Partition for Black‑box Optimization using MCTS (LA‑MCTS)** | 将 **Monte‑Carlo Tree Search** 与 **非线性划分函数** 结合，作为 **元算法** 调用 **BO/TuRBO** 等局部优化器，实现高维黑箱搜索效率提升。 |
| **19** | **Convex Regularized MCTS** | 将 **相对熵** 与 **Tsallis 熵** 作为 **备份算子** 引入 **MCTS**，提供 **指数收敛** 证明，并在 **AlphaGo/AlphaZero** 系列任务上取得显著提升。 |
| **23** | **Interaction‑limited Inverse Reinforcement Learning** | 在 **教师交互受限** 环境下提出 **Curriculum IRL (CIRL)** 与 **Self‑Paced IRL (SPIRL)**，实验表明相较随机教师或批量学习均有更快收敛。 |
| **47** | **Policy Improvement via Imitation of Multiple Oracles (MAMBA)** | 将 **多个次优专家** 的 **状态‑价值上限** 设为基准，使用 **GAE‑style** 梯度估计实现 **超越所有专家** 的学习。 |
| **55** (已列) | **Group Equivariant Deep RL** | 如上，强化学习与 **等变卷积** 的结合。 |

#### 亮点提炼
- **层次/混合学习**（3、6、16）成为处理 **
