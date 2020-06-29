# 2020-06-24 · cs.LG · Part 1/1

> 论文数：64 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑06‑24 机器学习（cs.LG）每日研究动态报告  
**共收录 64 篇论文（第 1/1 部分）**  

> 本报告严格依据各篇摘要撰写，未对未出现的信息作任何推断。所有模型、数据集、方法名称均保持英文原文，以便检索。为帮助非专业读者理解，每个技术点均配以简要的科普说明。  

---

## Ⅰ. 热点方向概览  

| 方向 | 论文篇数 | 关键词（共性） |
|------|----------|----------------|
| **强化学习 & 决策过程** | 9 | Factored MDP、模型‑基 RL、离线/在线竞争影响最大化、非平稳 MDP、离线 RL 基准、复杂游戏环境、域适应、抽象模型、控制‑感知表征 |
| **鲁棒学习 & 安全** | 8 | Byzantine SGD、噪声标签鲁棒损失、对抗攻击防御、比特错误容错、采样偏差校正、分布式稳健学习、模型压缩的结构化稀疏、对抗检测 |
| **图学习 & 图神经网络** | 6 | 主动学习、采样方差降低、子图发现、时序多变量 SSA、道路网络度量学习、图结构的超参数搜索 |
| **理论分析 & 优化方法** | 9 | 推理层理论、层次学习表征、连续子模函数、二阶随机优化、SGD 状态依赖噪声、局部随机逼近、NTK 实证、稀疏网络拓扑、收敛界限 |
| **隐私、公平 & 监管** | 5 | 本地差分隐私、重叠子群公平、分布鲁棒学习、正则化、抽样偏差的贝叶斯校正 |
| **AutoML、元学习 & 超参数** | 5 | 多指纹元学习、超参数集合、超参数 ensembles、自动化置信区间、快速 BERT 预训练 |
| **离散/结构化表示学习** | 3 | Lattice 表示、控制感知嵌入、离散表示的代数结构 |
| **损失函数、校准 & 解释** | 7 | 噪声标签下的归一化损失、类相似度平滑、主动‑被动损失、因果解释、神经元可组合解释、对抗奖励函数比较、生成式因果解释 |
| **其 他创新** | 12 | 似然‑自由 GP、概率‑自由子空间分解、最小成本人机标注、子群数据投毒、信号‑空间度量、连续子模优化、贝叶斯采样偏差、强化学习离线基准、等价政策不变比较（EPIC）等 |

> **总体趋势**：  
> 1. **模型‑基 RL 与复杂决策** 日益成熟，出现了对 **Factored MDP** 的极限 regret 分析、**控制感知嵌入（CARL）** 的端到端学习、以及 **离线 RL 基准套件（RL Unplugged）**。  
> 2. **鲁棒性** 与 **安全** 成为跨域关注点：从 Byzantine SGD（ByGARS/ByGARS++）到比特错误容错（RandBET），再到针对医学影像的半监督对抗训练（SSAT+UAD），显示出对 **极端噪声/攻击** 的系统化防御思路。  
> 3. **图学习** 继续突破：在 **主动学习**、**采样方差**、**多变量 SSA** 等方向出现了 **可迁移**、**低方差**、**时空因子模型** 的新算法。  
> 4. **理论层面**，对 **深度模型中推理层**、**层次表征的样本复杂度**、**连续子模函数**、**二阶随机优化** 等的 **严格上界/下界** 逐步完善。  
> 5. **隐私/公平** 的机器学习方法开始采用 **分布式鲁棒优化**、**局部差分隐私** 与 **重叠子群公平** 的统一框架。  

---

## Ⅱ. 详细工作划分与核心贡献  

### 1. 强化学习 & 决策过程  

| 编号 | 题目 | 核心贡献 | 方法特色 | 实验/应用场景 |
|------|------|----------|----------|--------------|
| **[2]** | *Towards Minimax Optimal Reinforcement Learning in Factored Markov Decision Processes* | 提出两种 **模型‑基** 算法，在已知因子化结构的 **episodic FMDP** 上实现 **最小极大 regret**（第一种算法达最优，第二种在计算上更高效）。 | 关键创新是 **bonus 项** 设计，用于指导探索；给出结构依赖的 **下界**，揭示因子化结构的难度来源。 | 理论实验验证 regret 依赖于因子化图的复杂度。 |
| **[3]** | *Control‑Aware Representations for Model‑based Reinforcement Learning* (CARL) | 将 **学习可控嵌入** 与 **模型‑基软演员‑评论家（SAC）** 结合，提出 **offline / online / value‑guided** 三种实现。 | 采用 **PCC（Prediction‑Consistency‑Curvature）原则** 推导损失；在离线实现中用 **RL 算法** 取代 iLQR；value‑guided 通过 **TD‑error 加权**。 | 在多项 benchmark（MuJoCo 等）上显著超越传统 LCE 基线。 |
| **[4]** | *Online Competitive Influence Maximization* | 将 **竞争式信息扩散**（两竞争产品）建模为 **组合多臂老虎机（CMAB）**；证明 **Triggering Probability Modulated (TPM)** 条件仍然成立。 | 提出 **OCIM‑TS**（Thompson Sampling） 与 **OCIM‑OFU**（Optimism in the Face of Uncertainty），以及 **OCIM‑ETC**（explore‑then‑commit）以降低反馈需求。 | 在真实社交网络数据上验证 **子线性 regret**。 |
| **[35]** | *The NetHack Learning Environment* | 推出 **NLE**：一个基于经典 Roguelike 游戏 NetHack 的 **大规模、可程序化、随机化** 环境，兼具 **高复杂度** 与 **低仿真成本**。 | 提供 **任务套件**、基准 **随机网络蒸馏（RND）** 探索与 **分布式 Deep RL** 基线。 | 为 **长期探索、规划、技能学习、语言‑条件 RL** 提供实验平台。 |
| **[45]** | *RL Unplugged: A Suite of Benchmarks for Offline Reinforcement Learning* | 构建 **离线 RL 基准套件**，覆盖 **Atari、DM Control Suite** 等多域；提出 **统一评估协议**，并公开数据、代码。 | 支持 **监督学习** 与 **离线 RL** 方法的系统比较；强调 **可复制性** 与 **低计算预算**。 | 为推动离线 RL 向真实应用迁移提供基准。 |
| **[49]** | *Off‑Dynamics Reinforcement Learning: Training for Transfer with Domain Classifiers* | 将 **域适应** 整合进 RL：通过学习 **source/target 动力学分类器** 来 **修改奖励**，惩罚在 source 中出现但 target 不可能的转移。 | 不需要显式的 **动力学模型**，适用于 **连续/离散** 状态‑动作空间。 | 在多种 **持续控制任务** 中展示可迁移性。 |
| **[64]** | *Reinforcement Learning for Non‑Stationary Markov Decision Processes: The Blessing of (More) Optimism* | 针对 **漂移非平稳 MDP**（奖励与转移随时间变化）提出 **SWUCRL2‑CW**（滑窗上置信上界 + 置信宽化）并给出 **动态 regret**；再提出 **BORL**（Bandit‑over‑RL）实现 **参数自由**。 | 通过 **confidence widening** 注入额外乐观性，克服传统乐观探索在非平稳 setting 中的局限。 | 理论误差上界匹配已知变动预算；实验验证对比基线的优势。 |
| **[19]** | *When Will Generative Adversarial Imitation Learning Algorithms Attain Global Convergence* | 对 **GAIL** 在 **一般 MDP & 非线性奖励**（奖励对参数强凹）下的 **全局收敛** 进行系统理论分析。 | 分析多种 **policy‑gradient**（PPG、FWPG、TRPO、NPG）与 **奖励梯度** 的 **交替** 过程，给出 **子线性收敛率**。 | 为 GAIL 提供首次对 **非线性、非线性奖励** 的全局收敛保证。 |
| **[47]** | *Generative causal explanations of black‑box classifiers* | 建立 **因果后置解释** 框架：通过 **生成模型 + 因果影响信息论度量** 学习低维潜在表示，使潜在因子改变会导致分类器输出统计变化。 | 支持 **全局 & 局部解释**，不依赖标注属性或已知因果结构；兼容任何 **可返回类概率并具备梯度的分类器**。 | 在 **图像识别** 上展示解释的可解释性与实用性。 |
| **[41]** | *Advances in Asynchronous Parallel and Distributed Optimization*（综述） | 系统回顾 **异步并行/分布式优化** 的最新理论进展，涵盖 **中心化** 与 **去中心化** 方法，解析 **信息延迟** 对 **收敛率** 的影响。 | 重点阐述 **随机延迟模型**、**噪声分析** 与 **非凸随机优化** 中的异步实现。 | 为大规模机器学习系统设计提供理论指导。 |

**共性与差异**  
- **共性**：所有工作都围绕 **样本/经验效率**（探索、迁移、离线）展开，强调 **理论保证 + 实证验证**。  
- **差异**：  
  - **[2]、[64]** 关注 **探索‑置信上界** 的 regret/动态 regret 分析；  
  - **[3]、[35]、[45]** 强调 **模型‑基** 与 **环境复杂度**（CARL、NetHack、离线 RL）;  
  - **[4]** 与 **[49]** 关注 **跨域/竞争** 的信息扩散与奖励调节；  
  - **[19]** 进行 **对抗模仿学习** 的全局收敛理论；  
  - **[47]** 把 **因果解释** 引入 RL/模仿学习的可解释性层面。  

**值得关注的趋势**  
- **从单任务 RL 向多任务/迁移/竞争** 场景扩展（OCIM、Off‑Dynamics、非平稳 MDP）。  
- **理论与实践结合** 更紧密：多数论文在提出新算法的同时，给出 **匹配的上/下界**（如 Factored MDP、二阶随机优化、连续子模）。  
- **离线 RL 与大规模基准**（RL Unplugged）有望成为新标准，提升实验可复制性。  

---

### 2. 鲁棒学习、对抗防御与可靠训练  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验对象 |
|------|------|----------|----------|----------|
| **[5]** | *ByGARS: Byzantine SGD with Arbitrary Number of Attackers* | 两种 **ByGARS / ByGARS++** 通过 **服务器端辅助数据集** 计算 **声誉分数** 来加权梯度，实现对 **任意数量 Byzantine 攻击者** 的鲁棒性。 | ByGARS++ 与普通分布式 SGD 计算复杂度相同，仅多一次内积；使用 **两时间尺度随机逼近** 证明 **强凸** 收敛。 | MNIST、CIFAR‑10（非凸任务）对抗 **几乎所有** 现有 Byzantine 攻击。 |
| **[22]** | *Normalized Loss Functions for Deep Learning with Noisy Labels* | 证明 **任意 loss** 通过 **简单归一化** 可获得对噪声标签的 **鲁棒性**；提出 **Active‑Passive Loss (APL)**，通过 **互补的两种鲁棒 loss** 相互提升。 | 通过 **加权组合** 解决 **欠拟合** 问题；在 **60%/80% 噪声** 环境下显著超越 SOTA。 | 标准图像基准（CIFAR‑10/100 等）。 |
| **[23]** | *Defending against adversarial attacks on medical imaging AI system* | 为 **医学影像 AI** 提出 **半监督对抗训练 (SSAT)** + **无监督对抗检测 (UAD)**，并给出 **新型对抗风险度量**。 | 兼顾 **标签稀缺**、**前景‑背景相似**、**全图噪声** 三大医学特征；在 **OCT** 数据集上系统验证优于现有防御。 |
| **[51]** | *Bit Error Robustness for Energy‑Efficient DNN Accelerators* | 综合 **稳健定点量化、权重截断、随机比特错误训练 (RandBET)**，提升 **低压硬件** 对 **随机位错误** 的容错性。 | 通过 **权重截断** 本身即可显著提升鲁棒性；在 **CIFAR‑10** 上 8‑bit网络仅牺牲 ≤1% 准确度即可实现 **20%‑30%** 能耗降低。 |
| **[41]** (综述) | 同上 | 提供 **异步并行** 框架的收敛分析，间接支持 **大规模分布式鲁棒训练**（如 ByGARS）在异构环境中的实现。 |
| **[12]** | *Second‑Order Information in Non‑Convex Stochastic Optimization* | 给出 **ε‑近似一阶/二阶 stationary point** 的 **O(ε⁻³)** 采样复杂度（梯度+Hessian‑vector），并证明此率 **最优且不可用更高阶方法改善**。 | 用 **两时间尺度** 随机逼近理论，构建 **下界**；拓展到 **(ε,γ)‑二阶** 点的复杂度。 | 纯理论贡献，适用于所有 **非凸 stochastic** 优化（
