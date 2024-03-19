# 2024-03-15 · cs.LG · Part 1/1

> 论文数：47 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑03‑15  cs.LG（机器学习）日度研究动态报告**  
（共 47 篇论文，按主题归类，兼顾技术细节与科普解读）

---

## 一、热点方向概览

| 方向 | 代表性论文（篇号） | 主要研究问题 | 近期趋势 |
|------|-------------------|--------------|----------|
| 强化学习（RL）与策略优化 | 1、2、12、31、42、25、46、45 | 多样化行为、联邦安全、离线偏好、对抗鲁棒、参数高效RLHF、 Regret 最小化、无视界（horizon‑free）RL、非平稳线性Bandit | ① 将 **Quality‑Diversity** 与 Actor‑Critic 结合以获得“一套多技能”；② **联邦RL** 采用对抗鲁棒的策略梯度并给出全局收敛保证；③ **离线偏好** 与**虚拟偏好** 融合，提升 reward 学习的泛化；④ **参数高效 RLHF**（LoRA）显著削减算力需求；⑤ **Regret** 研究从对抗优化、方差信息、以及不依赖时间视野的上界展开。 |
| 图神经网络（GNN）与图数据学习 | 3、5、22、23、33、9、17、18 | 在线评估、视觉干扰、同质性方差、异质图、变化图结构、复杂查询、多子图推理、开放式特征选择 | ① 引入 **LeBeD** 通过学习行为差异估计 GNN 在分布漂移下的误差；② **AD3** 用 **隐式动作** 区分视觉干扰；③ 关注 **同质性方差** 与 **生成式边**（HedGe）来提升异常检测；④ **INPL** 通过自适应邻域传播学习不变表示；⑤ **Meta‑operator** 让复杂查询在少量样本下快速适配。 |
| 不确定性、可解释性与鲁棒性 | 13、15、32、43、39、14、30、34、41 | 过度自信、Ensemble 量化、Zero‑shot 多模态鲁棒、后门检测、算子不确定性、重要性加权、双下降、医学预测公平 | ① 将 **不确定性** 视为 **XAI** 手段，提供局部解释并在分布漂移下保持可信；② **高效 Ensemble**（Snapshot、Batch、MIMO）在工业图像分类中实现与 Deep Ensemble 同等不确定度表现；③ **CLIP** 零样本模型在自然分布上仍好，却在合成/对抗扰动下表现明显退化；④ **SPC‑MSPC** 通过层级优化在无干净数据前提下定位后门样本；⑤ **DiverseNO** 用多头多样化实现算子不确定性校准并提升 OOD 性能。 |
| 持续学习与模型迁移 | 10、18、20、24、36、46 | 动态任务、特征选择、随时 NAS、XAI‑驱动模型改进、分布式路径、无视界 RL | ① 将 **正则化** 融入 **Deep State‑Space** 模型，实现多任务不忘记；② **Granular‑Ball** 知识迁移用于 **开放式特征选择**；③ **ATLAS** 在表格数据上提供 **anytime NAS**，随算力变化即时返回最佳结构；④ **DiPaCo** 通过模块化路径与局部 SGD 降低通信，兼容失效节点；⑤ **Horizon‑free** 让线性 MDP 在不随时间增长的 regret 中收敛。 |
| 多源数据融合与行业应用 | 4、19、26、47、38、44、45、41、31、40、33 | 船舶到港、预测性维护、岩石质量、破产预测、无家可归者援助、肥料管理区、非平稳Bandit、信用公平、垃圾邮件、代码安全、异质图 | ① **多数据融合 + TCN** 在新加坡 AIS 与气象数据上实现 4.5‑分钟的到港时间误差；② 多种 **机器学习**（SVM、RF、CNN‑LSTM）在预测机器故障上进行全面对比；③ 500k 钻孔数据 + **K‑NN + Ensemble** 实现岩石质量分类 86%+ 的平衡准确率；④ **Granular 语义** 插值用于高维缺失值填补，结合随机森林 + SMOTE 完成破产预测；⑤ **Thompson‑SVI+Stein** 在资源受限的社会公益优化（同住者转介、食物拯救）中显著提升收益。 |
| 模型压缩、结构搜索与效率提升 | 29、30、31、36、45、46、48、49 | 预测块校验、双下降、连续对抗训练、分布式路径、方差感知 regret、无视界 MDP、合成表格数据评估、算子不确定性 | ① **Block Verification** 将草稿块整体验证，获 5‑8% 实际加速而不失可靠性；② **Double Descent** 综述阐释为何过参数化模型在插值后仍能下降；③ **ACAT** 将实时检测到的对抗样本持续注入训练，三轮迭代后 Spam 检测从 69% 提升至 88%；④ **DiPaCo** 通过模块化路径实现 1B 参数 Transformer 超过同等训练步数的效果；⑤ **SMC‑Wake** 用序列 Monte‑Carlo 估计 inclusive KL，提升变分推断质量。 |

> **科普小结**：  
> - **Quality‑Diversity**：在同一训练过程中，同时追求“高分”和“多样”，类似让机器人学会跑、跳、爬多种动作。  
> - **Federated RL**：把多个机器人（或边缘设备）的经验集中在服务器上，却不泄露原始数据；即使有“坏”机器人也能稳健学习。  
> - **LeBeD**：在没有标签的真实网络中，像医生通过“检查行为变化”来估计模型是否还能诊断病情。  
> - **Implicit Action Generator**：把背景的“隐形动作”学出来，让智能体只关注真正需要控制的对象。  
> - **Curvature Regularization**：在压缩数据集的同时，引入曲率项，使模型在面对对抗扰动时依然稳固。  

---

## 二、主题深度拆解与论文贡献

### 1. 强化学习与策略学习

| 论文 | 核心贡献 | 方法亮点 | 实验/应用场景 |
|------|----------|----------|----------------|
| **[1] Quality‑Diversity Actor‑Critic (QDAC)** | 首个将 **价值函数** 与 **继承特征（successor features）** 双 critic 融合的 off‑policy Actor‑Critic，使得学习过程同时最大化回报与行为多样性。 | 使用约束优化将两类 critic 目标统一；在 6 项连续控制步态任务上显著超越传统 QD 方法；在 5 种扰动环境中展示出更强的适应性。 | 连续控制（机器人步态、仿真 locomotion）。 |
| **[2] Global Convergence Guarantees for Federated Policy Gradient Methods with Adversaries** | 在 **联邦强化学习** 场景下，提出对抗鲁棒的策略梯度算法并给出 **全局收敛** 证明（任意参数化）。 | 采样复杂度为 $\tilde{O}\big(\frac{1}{N\epsilon^2}(1+f^2/N)\big)$，其中 $N$ 为总代理数，$f<N/2$ 为对手数。 | 理论贡献；适用于多智能体协同学习（如分布式机器人系统）。 |
| **[12] Online Policy Learning from Offline Preferences** | 通过 **离线偏好 + 虚拟偏好**（agent 与离线数据行为对比）解决偏好学习的 **泛化** 难题。 | 虚拟偏好让 reward 函数随着 agent 行为不断校正；在连续控制任务中显著提升学习效率。 | 连续控制任务的偏好强化学习。 |
| **[31] Introducing Adaptive Continuous Adversarial Training (ACAT)** | 将 **实时检测到的对抗样本** 持续注入训练，实现 **在线对抗训练**，显著提升 Spam 检测模型在攻击下的鲁棒性与准确率。 | 只需三轮再训练，准确率从 69% 提升至 >88%；降低检测延迟。 | 网络安全（Spam 过滤）。 |
| **[42] Parameter Efficient Reinforcement Learning from Human Feedback** | 使用 **LoRA** 在 **Reward Modeling** 与 **RL** 两阶段实现 **参数高效 RLHF**，训练时间与显存分别降低 90%/50%（reward）和 30%/27%（RL）。 | 系统性评估 6 大任务（摘要、对话安全、UI 自动化、视觉问答等），提供 LoRA rank、模型规模的消融分析。 | 大语言模型、视觉语言模型的对齐。 |
| **[25] Regret Minimization via Saddle Point Optimization** | 将 **Regret 最小化** 表述为 **saddle‑point** 问题并提出 **E2D**（Estimation‑to‑Decisions）算法，在线优化探索‑利用权衡。 | 重参数化 DEC，针对有限模型类与线性反馈给出可实现的 **anytime** 方案；关联信息比、decoupling coefficient。 | 结构化 bandit 与 RL 理论。 |
| **[46] Horizon‑Free Regret for Linear Markov Decision Processes** | 首个在 **线性 MDP** 中实现 **horizon‑free** regret（不随时间步长增长），通过直接估计价值函数而非转移模型。 | 多重加权最小二乘估计 + 价值函数总变差结构引理；适用于特征维度大、转移空间不可数的情形。 | 理论 RL，尤其大规模线性 MDP。 |
| **[45] Variance‑Dependent Regret Bounds for Non‑stationary Linear Bandits** | 在 **非平稳** 线性 bandit 中加入 **奖励方差** 信息，提出 **Restarted WeightedOFUL⁺** 与 **Restarted SAVE⁺** 两套算法，获得更紧的 regret 上界。 | 当总方差 $V_K \ll K$ 时显著优于仅依据总变动预算 $B_K$ 的方法；提供已知/未知方差两种情形。 | 在线广告、推荐系统等非平稳环境。 |

**趋势**：  
- **多目标/多技能**（QDAC）正成为 RL 的新方向，强调单一最优解已难满足实际需求。  
- **安全联邦 RL** 与 **对抗训练**（论文 2、31）逐步提供理论保障与实际可部署的方案。  
- **参数高效** 与 **离线+在线混合**（42、12）降低大模型对齐成本，推动 RLHF 在资源受限环境中的落地。  

---

### 2. 图神经网络（GNN）与图数据学习

| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **[3] Online GNN Evaluation Under Test‑time Graph Distribution Shifts** | 提出 **LeBeD**（Learning behavior Discrepancy）评分，结合 **节点预测** 与 **结构重建** 两方面的学习行为差异，以 **无标签** 估计 GNN 在线泛化误差。 | 参数自由的最优性准则驱动的 GNN 再训练策略；在多种真实图数据的分布漂移实验中与实际测试误差高度相关。 | GNN 部署监控（社交网络、推荐等）。 |
| **[5] AD3: Implicit Action is the Key for World Models to Distinguish the Diverse Visual Distractors** | 引入 **Implicit Action Generator (IAG)** 学习视觉干扰的隐式动作，并基于此训练 **分离的世界模型**，实现对 **同质**（与主体相似）干扰的识别。 | 隐式动作捕捉背景行为，使策略只在任务相关状态空间内优化。 | 视觉控制任务（异构/同质干扰场景）。 |
| **[22] Generation is better than Modification: Combating High Class Homophily Variance in Graph Anomaly Detection** | 首次提出 **Class Homophily Variance** 指标；提出 **HedGe** 通过 **生成** 低同质性边而非剪枝/加边来降低异常检测误报。 | 自注意力生成同质邻接矩阵，损失函数惩罚不必要的异质边；在多基准及 **Heterophily Attack** 场景下表现最佳。 | 图异常检测、节点分类。 |
| **[33] Discovering Invariant Neighborhood Patterns for Heterophilic Graphs** | 设计 **INPL**：包括 **Adaptive Neighborhood Propagation (ANP)** 与 **Invariant Non‑Homophilous Graph Learning (INHGL)**，学习在 **非同质** 图上不随分布漂移的节点表示。 | 通过自适应邻域信息缓解分布漂移；在大规模非同质图上取得 SOTA。 | 社交网络、分子图等非同质数据。 |
| **[9] Meta Operator for Complex Query Answering on Knowledge Graphs** | 将 **元学习** 用于学习 **Meta
