# 2022-02-08 · cs.LG · Part 1/1

> 论文数：68 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑02‑08 cs.LG 每日研究动态报告  

**数据来源**：本日 arXiv cs.LG 类别共 68 篇论文（标题+摘要）。  
**撰写原则**：全部基于摘要内容，绝不添加未出现的信息；保留所有专有名词、模型、数据集名称（英文原文）；面向非专业读者解释核心思想，同时为研究者提供技术细节与趋势洞察。

---

## Ⅰ 整体热点概览  

| 热点方向 | 涉及论文 (序号) | 关键技术/任务 | 主要创新点 |
|----------|----------------|----------------|-----------|
| **主动搜索 & 多类稀有目标发现** | 1 | 主动搜索‑预算约束的稀有类发现 | 引入多目标类效用函数（递减回报）、非短视近似策略、理论硬度证明 |
| **强化学习（RL）可解释性、鲁棒性与安全** | 2、4、14、27、42、56、66 | 元状态解释、后门检测、质量多样性(QD)、RL库、短期记忆 POMDP、独立策略梯度、规划时的 affordance 选择 | 元状态基于策略动态、奖励衰减检测后门、梯度近似用于 DQD、通用 RL 框架 skrl、短记忆可学习 POMDP、对大规模 MP‑Game 的独立 PG、梯度驱动的 affordance 采样 |
| **不确定性估计 & 设计循环** | 3、5、25、33、40、46、49、68 | 梯度范数正则化、反馈协变量漂移的置信集、稀疏网络的 SG‑MCMC、验证驱动的集成选择、Invariant‑Integration、监督 Sinkhorn 距离、累计 Radon 特征、分布鲁棒学习 | 通过惩罚 loss 梯度范数实现平坦最小、在数据‑模型循环中构建有限样本置信集、稀疏结构提升 SG‑MCMC 效率、使用验证器挑选低共错集成、利用群不变性降低样本需求、学习度量以提升变化点检测、浅层 Radon + 分布距离满足时间序列异常检测、利用 Wasserstein‑鲁棒目标提升网络/电力系统控制 |
| **图神经网络（GNN）与多视图/多层网络** | 6、7、8、9、59、60、61、62、63、64、59、61、62 | 多层网络采样、域图对齐、跨城市交通预测、酶功能预测、同质/异质图卷积、犯罪热点、拓扑偏差公平、双向消息传递、谱传播、时‑频融合 | 在线层采样 (Bandit Sampling) 仅聚合相关层、基于域图的 Graph‑Discriminator、对抗域适应的 DASTNet、采用 protein language model + multi‑agent deep learning、适用于异质图的 ASGC、利用主题模型 + kNN‑RDE 定位犯罪热点、FMP 用公平正则化抑制拓扑偏差、双边 MP 防止过平滑、SPGN 用谱关系进行少样本分类、BTSF 融合时频特征进行自监督学习 |
| **联邦学习、隐私与差分隐私** | 15、23、35、48、55、57、58、68 | 通用 FL 框架、私有化生存分析、设备非均匀采样、MPC‑公平审计、Mini‑Block Fisher、Ontology‑引导特征划分、生成式多任务学习、分布鲁棒控制 | APPFL 提供模块化、通信高效的 ADMM‑类算法、DP‑Fed‑post 在小数据/少中心场景下缓解噪声、基于交互量非均匀抽样提升 NLU FL、PrivFair 用安全多方计算实现隐私公平审计、MBF 在 GPU 上高效实现块‑Fisher 预条件、OAP‑EL 将本体知识融入特征袋装、GMTL 在推断阶段削弱目标‑诱导混淆、鲁棒半监督学习在电网/通信系统中对抗分布偏移 |
| **公平性、偏差与因果** | 22、26、31、43、61 | 多干预累计效应、OT‑Fairness 正则化、专家模型增强、因果偏好学习、拓扑偏差缓解 | 60 种干预组合实验揭示累计干预的非线性效应、OTF 通过最小 OT 成本度量不公平、专家增强通过“expert augmentation”提升泛化、CausPref 学习不变用户偏好并做负采样、FMP 通过图光滑+公平目标抑制拓扑偏差 |
| **机器学习优化、加速与新算法** | 13、19、21、39、50、55、57、58、68 | 核矩阵线性近似、双层优化避开鞍点、Fourier 表示的离散黑盒优化、k‑means 初始化平滑、一次性学习优化器、Mini‑Block Fisher、Ontology‑引导特征划分、生成式多任务、分布鲁棒控制 | 超球调和展开实现线性时间低秩核近似、扰动 AID 与 iNEON 在双层优化中实现 $\tilde O(\epsilon^{-2})$ 收敛、组‑理论 Fourier 与稀疏贝叶斯回归提升离散搜索、PNN‑smoothing 通过子集‑最近邻合并提升 k‑means 初始化、LOOP 用集合函数一次性输出最优解、MBF 把块‑Fisher 与 GPU 并行相结合、OAP‑EL 将本体知识转化为特征子空间、GMTL 在推断层消除目标‑诱导混淆、分布鲁棒学习在网络/电力系统中的对抗性提升 |
| **时间序列、异常检测、预测** | 11、34、38、46、49、64、63 | 对比预测编码、知识增强、局部神经变换、监督 Sinkhorn、累计 Radon、时‑频双线性融合、谱传播图网络 | TRL‑CPC 用对比预测编码学习 MVTS 表示、KENN 融合显式领域知识提升少样本预测、LNT 学习局部变换生成自监督异常分数、学习 Sinkhorn 度量实现监督变化点检测、Radon 累计特征配合分布距离实现轻量异常检测、BTSF 通过迭代双线性时频融合提升自监督表征、SPGN 用谱传播在少样本 TSC 中实现显著提升 |
| **推荐系统、信息检索与序列建模** | 12、43、44、41、45、60、65 | Transformer 序列推荐、因果推荐、数据一致弱监督、跨课程学生表现迁移、球面卷积、犯罪热点、向量符号表示 | NxtPost 用 Transformer + 外部 token embedding 处理无限帖子库实现 49% 离线提升、CausPref 用 DAG 学习因果偏好并做 OOD 推荐、Data‑Consistent Weak Supervision 用约束优化在低覆盖弱标签下生成一致标签、Transferable Student Performance 用跨课程迁移学习、S2CNN 对球面图像提供等变卷积、利用主题模型 + kNN‑RDE 捕获犯罪空间热点、MBAT+正交矩阵实现高效 JSON 向量化 |
| **安全、验证与对抗鲁棒** | 33、36、42、56、68 | DNN 验证驱动集成、Transformer 稳健性验证、短记忆 POMDP、独立策略梯度、分布鲁棒控制 | 通过 DNN 验证挑选低共错集成、将 Sparsemax‑Transformer 的鲁棒性化为 MIQCP 并通过启发式加速、证明短记忆即可在 POMDP 中实现可学习的近最优、独立 PG 在大规模 MPG 中取得与状态空间无关的收敛、在网络/电力系统中通过 Wasserstein‑鲁棒学习提升对分布漂移的抵抗力 |

> **总体趋势**  
> 1. **安全/可信** 与 **可解释** 正在从“事后检测”转向“事前建模”，如元状态解释、后门检测、验证驱动的集成以及因果公平等。  
> 2. **跨域/跨任务迁移** 通过图结构、域图、对抗多域适应、知识融合（KENN、Expert Augmentation）等方式，显著降低对大规模标注数据的依赖。  
> 3. **理论与算法并进**：大量工作在提出新模型的同时给出硬度/收敛证明（如主动搜索的非短视近似、双层优化的避鞍点、OT‑Fairness 的可微正则化），显示机器学习正向严谨数学化迈进。  
> 4. **高效可伸缩**：从 Bandit‑Sampling、PNN‑smoothing、Mini‑Block Fisher 到一次性学习优化器 (LOOP) 以及线性时间核近似，针对“大模型·大数据”环境的计算瓶颈提供了多层次的解决方案。  
> 5. **隐私与公平并重**：在联邦学习、差分隐私、生存分析、以及公平审计（PrivFair）中，隐私保护技术与公平正则化被有机结合，形成了新的研究范式。  

---

## Ⅱ 热点方向详解与代表性工作  

### 1. 主动搜索与多类稀有目标发现  
- **[1] Nonmyopic Multiclass Active Search with Diminishing Returns for Diverse Discovery**  
  - **任务**：在预算限制下寻找稀有且价值高的多个目标类，且要求发现的目标具有多样性。  
  - **方法**：提出一族 **递减回报（diminishing returns）** 效用函数，能够自然鼓励类间多样性；在 **贝叶斯框架** 下证明对任意正、单调递增、凹形效用函数的最优策略近似是 **NP‑hard** 的；随后构造 **非短视近似** 算法，在药物发现等场景实验中显著超越已有基线。  
  - **创新点**：首次在主动搜索中系统化处理 **多目标类** 与 **多样性**，并提供理论硬度与高效算法。  

### 2. 强化学习的可解释性、鲁棒性与安全  

| 论文 | 关键贡献 | 任务/实验 | 方法亮点 |
|------|----------|-----------|----------|
| **[2] Local Explanations for Reinforcement Learning** | 基于 **meta‑states**（由策略动态局部性定义）解释 RL 策略 | 四个经典 RL 环境（Four Rooms、Door‑Key、Mini‑Pacman、Pong）+用户研究 | 通过 **子模性** 证明重要状态选择的贪心最优，meta‑states 不依赖动作相似性或状态拓扑假设 |
| **[4] PolicyCleanse: Backdoor Detection and Mitigation in Reinforcement Learning** | 在多智能体竞争 RL 中检测并缓解 **后门触发** | 多种竞争环境 | 利用后门激活后 **累计奖励下降** 的特征；提出 **机器去学习**（unlearning）减轻后门影响，胜率提升 ≥ 3% |
| **[14] Approximating Gradients for Differentiable Quality Diversity in Reinforcement Learning** | 将 **DQD**（可微质量多样性）扩展到 RL 环境（不可导） | 四个仿真步行任务 | 采用 **RL 常用的梯度近似**（如 REINFORCE、TD‐error），在部分任务中实现与最先进 QD+RL 同等性能 |
| **[27] skrl: Modular and Flexible Library for Reinforcement Learning** | 开源 RL 框架，支持 **Gym、Isaac Gym、Omniverse**，允许 **多代理同步训练** | 代码库与文档 | 强调 **可读性、可扩展性**，配合 GPU/加速器实现高效并行 |
| **[42] Provable Reinforcement Learning with a Short‑Term Memory** | 对 **短记忆 POMDP**（latent 状态由最近 $m$ 步历史解码）给出 **样本复杂度上界** | 既有 tabular 也有 **rich‑observation** 设置 | “瞬时记忆”使样本复杂度随 $m$ 指数增长，而非随时间跨度；提出 **矩匹配** 方法实现无视观测数目的学习 |
| **[56] Independent Policy Gradient for Large‑Scale Markov Potential Games** | 为 **大规模 Markov Potential Games** 设计 **独立策略梯度** 算法 | 多玩家大状态空间实验 | 在无噪声梯度时 $O(1/ε^2)$ 收敛；在采样梯度时 $O(1/ε^5)$；统一处理 **零和与合作** 游戏，玩家不必知道游戏类型 |
| **[66] GrASP: Gradient‑Based Affordance Selection for Planning** | 学习 **affordance**（从连续动作空间中挑选少数关键动作）用于模型‑基树搜索 | 复杂连续动作任务 | **梯度穿透** 规划过程，联合学习 **原始动作 affordance** 与 **选项 affordance**，在与模型‑等价价值函数共同训练时超越纯模型‑自由 RL |

> **趋势解读**：解释性不再局限于 “状态‑动作可视化”，而是 **构造可解释的抽象状态（meta‑states）** 或 **利用策略行为的统计特征**（奖励衰减、梯度信息）来发现关键决策点。同时，安全性通过 **后门检测+去学习**、**验证驱动集成**（见 33）等手段从事后防御转向 **主动检测 & 结构化缓解**。

### 3. 不确定性估计、反馈协变量漂移与鲁棒优化  

| 论文 | 任务 | 方法 | 关键实验 |
|------|------|------|----------|
| **[3] Penalizing Gradient Norm for Efficiently Improving Generalization in Deep Learning** | 通过约束 **loss 梯度范数** 引导模型寻找 **平坦最小** | 1‑阶近似实现梯度正则，兼容常规 SGD；与 **Sharpness‑Aware Minimization (SAM)** 对比 | 在多模型、多数据集上提升泛化，SAM 被视为该方法的特殊情形但非最佳 |
| **[5] Conformal Prediction Under Feedback Covariate Shift for Biomolecular Design** | 在 **迭代设计循环** 中为 **蛋白质适配度预测** 构造置信集 | 基于 **有限样本保证** 的 **条件覆盖** 方法，适用于 **训练‑测试分布依赖** 场景 | 在真实蛋白数据集上展示可调 trade‑off（高预测值 vs 低不确定性） |
| **[25] Impact of Parameter Sparsity on Stochastic Gradient MCMC Methods for Bayesian Deep Learning** | 探究 **稀疏网络结构** 对 **SG‑MCMC** 的影响 | 多种 **子网络抽取**（随机
