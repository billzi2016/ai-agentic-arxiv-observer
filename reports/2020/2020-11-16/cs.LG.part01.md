# 2020-11-16 · cs.LG · Part 1/1

> 论文数：44 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑11‑16 cs.LG（机器学习）每日研究动态报告**  
*共收录 44 篇论文（第 1/1 部分）*  

---

## 一、热点方向概览

| 热点方向 | 论文数量（占比） | 关键关键词 |
|----------|-------------------|--------------|
| **强化学习 (RL) 与控制** | 7 | Dyna‑style RL、延迟观测、约束 RL、模型‑free RL、价值函数核嵌入、主动噪声消除、自动课程学习 |
| **图/超图表示学习与结构推断** | 5 | 大规模图数据库 MalNet、超图张量特征、图卷积等价、核化 Granger 因果、图嵌入匹配 |
| **多臂/组合式 Bandit（在线决策）** | 4 | 非线性 top‑K、风险约束（CVaR）Bandit、状态演化+腐败上下文、RB‑MLE |
| **生成模型与缺失数据填补** | 4 | Mode‑Penalty GAN、PC‑GAIN、对抗性缺失数据填补、MI‑loss 正则化 |
| **持续学习 / 迁移学习** | 3 | A‑GEM‑Soft、Batch‑Norm 在跨机构迁移、Meta‑ACL |
| **理论分析（多类/多标签）** | 2 | 多类高维渐近分析、Hamming‑Loss 与 Subset‑Accuracy 关系 |
| **优化算法 & 分布式训练** | 3 | MAS (Mix‑Adam‑SGD) 、CA‑SGD、Kernel‑based Value‑Function Approximation |
| **应用驱动的机器学习** | 9 | 电路自动设计、逆向分类的个体化心血管风险、土壤湿度 LoRa 感知、医学影像隐私、目标跟踪、联邦学习客户端选择、稀疏网络、可解释性综述、聚类算法自动选择等 |
| **其他新颖方法** | 6 | 软约束的记忆弹性学习、超图划分的张量特征、快速权重记忆、聚类‑特定 GP、Kernel Mean Matching、主动噪声消除等 |

> **总体趋势**：  
> 1. **模型‑基 RL 与约束安全**：从 Dyna‑style 的模型‑基学习到直接在约束空间内进行 Q‑learning，体现了把传统控制安全需求嵌入深度 RL 的势头。  
> 2. **图/超图大规模数据平台**：MalNet 以“千万级‑千万节点”规模树立新标杆，推动了对大图、不平衡分类与解释性的系统研究。  
> 3. **生成模型的稳定化**：Mode‑Penalty GAN 与 MI‑loss 正则化两条路线分别从生成器的模式覆盖和训练过程的数值稳定两端提升 GAN 的可用性。  
> 4. **在线决策的风险感知**：CVaR‑TS、RB‑MLE、以及新型“状态‑上下文混合 Bandit”显示出在金融、医疗等高风险场景里，**风险约束**正逐步取代单纯的期望奖励最大化。  
> 5. **跨领域融合**：从低功耗 LoRa 进行土壤湿度感知，到基于图卷积的分子能量预测，再到隐私‑保护的传感器数据匿名化，机器学习正向更“端到端”的系统集成迈进。

---

## 二、代表性工作细分

### 1. 强化学习与约束控制
| 编号 | 题目 | 核心贡献 | 方法要点 | 实验/应用 |
|------|------|----------|----------|-----------|
| **[1]** | *Analog Circuit Design with Dyna‑Style Reinforcement Learning* | 首次把 **模型‑基 Dyna** 思路引入 **模拟电路** 参数搜索。提出 **DynaOpt**：① 用神经网络学习性能‑奖励模型（ surrogate），② 用随机策略生成满足约束的候选电路，③ 在 Dyna 框架内交替更新。 | - **奖励模型** 大幅降低仿真次数（500 vs 20k） <br> - **约束满足** 通过随机策略实现多样解空间探索 | 在两级运算放大器基准上实现显著性能提升，展示了 RL 在高成本仿真环境的可行性。 |
| **[6]** | *Blind Decision Making: Reinforcement Learning with Delayed Observations* | 研究 **状态延迟**（观测滞后）对 RL 决策的影响，提出不扩张状态空间的 **延迟感知算法**。 | - 将“上一次已知状态后的动作序列”隐式嵌入策略，而不是显式拼接到状态向量。<br>- 保持原始状态空间维度，收敛更快。 | 在经典 RL 基准（CartPole、MountainCar 等）上验证了收敛速度和最终收益的提升。 |
| **[17]** | *Constrained Model‑Free Reinforcement Learning for Process Optimization* | 为满足 **安全约束** 引入 **“oracle‑assisted” 约束 Q‑learning**，通过 **Broyden 方法** 自调约束松弛（back‑off）。 | - 在学习过程中实时更新 **joint chance constraints** 上界，保证高概率满足。<br>- 与 **MPC** 对比，展示在多约束工业过程（如化工）中的优势。 |
| **[24]** | *Enforcing robust control guarantees within neural network policies* | 将 **鲁棒控制的可证安全性** 嵌入 **神经网络策略**，通过 **凸优化投影层** 强制每一步满足预设的鲁棒不变集合。 | - 在网络前向传播后加入 **投影层**，将原始动作投射到安全子集。<br>- 同时保持学习的非线性表达能力。 | 在多个典型控制任务（倒立摆、飞行器）上实现 **平均性能提升** 与 **最坏情形稳定性** 的双重改善。 |
| **[16]** | *Value Function Approximations via Kernel Embeddings for No‑Regret Reinforcement Learning* | 用 **核嵌入** 表示 **状态‑动作转移分布**，提出 **CME‑RL**（Kernel‑based Model‑based RL）。 | - 直接在 **再生核希尔伯特空间 (RKHS)** 学习转移分布嵌入，避免显式估计转移概率。<br>- Regret 上界 **\(\tilde O(H\gamma_N\sqrt N)\)**，其中 \(\gamma_N\) 为信息维度。 | 理论证明兼具 **通用核适用性**，实验在合成连续控制环境中确认了有效性。 |
| **[22]** | *Risk‑Constrained Thompson Sampling for CVaR Bandits* | 将 **Conditional Value at Risk (CVaR)** 融入 **Thompson Sampling**，实现 **风险感知的 Bandit**。 | - 采用 **CVaR‑TS** 采样策略，基于后验分布的 CVaR 估计进行动作选择。<br>- 给出 **Regret** 与 **L/UCB** 基准的上、下界比较。 | 在金融模拟与合成数据上展示 **显著降低极端亏损** 的优势。 |
| **[8]** | *Reward Biased Maximum Likelihood Estimation for Reinforcement Learning* | 把 **RBMLE**（原用于自适应控制）推广到 **MDP** 的 **有限时间 regret** 分析，证明 **\(\mathcal O(\log T)\)** regret。 | - 通过 **奖励偏差**（向更高奖励的参数倾斜）实现 **optimism‑in‑the‑face‑of‑uncertainty**。<br>- 与 **UCRL2、Thompson Sampling** 对比，表现更优。 | 在经典 RL 环境（GridWorld、MountainCar）上实验验证。 |

> **趋势解读**：在实际系统（电路、工业过程、航空控制）中，**安全约束**与 **数据成本** 成为推动 RL 方法创新的核心动力。模型‑基、核嵌入、风险约束等手段正逐步替代纯模型‑自由的探索方式。

---

### 2. 大规模图/超图学习与结构推断
| 编号 | 题目 | 核心贡献 | 方法要点 | 评估/数据 |
|------|------|----------|----------|-----------|
| **[2]** | *A Large‑Scale Database for Graph Representation Learning* | 构建 **MalNet**：首个同时具备 **大图数量、单图规模与类别多样** 的公开图数据集。 | - 1.2M 代码调用图，平均 15k 节点 / 35k 边，层次 47 类 / 696 家族。<br>- 提供 **数据来源、统计分析** 与 **基准 GNN** 评估。 | 与 REDDIT‑12K 对比（105×图数量、39×节点规模、63×类别），用于 **不平衡分类、可解释性、类硬度** 研究。 |
| **[3]** | *Hypergraph Partitioning using Tensor Eigenvalue Decomposition* | 首次将 **k‑均匀超图** 的划分问题直接映射到 **张量特征分解**，避免传统 **超图→图** 的信息损失。 | - 通过 **张量拉普拉斯** 定义 **超图最小比割 / 归一化割**。<br>- 证明 **张量收缩** 是图约简的特例。<br>- 推导 **正特征值上界** 与 **导电率** 的关系，用于切割近似。 | 在合成超图与 2‑uniform 超图（即普通图）上展示 **切割质量提升**。 |
| **[18]** | *On the equivalence of molecular graph convolution and molecular wave function with poor basis set* | 揭示 **分子 GCN** 与 **LCAO**（线性组合原子轨道） 的等价性，指出 GCN 使用 **劣质基函数**。提出 **Quantum Deep Field (QDF)**：单层线性 GCN + 两个前馈网络实现 **DFT 能量泛函** 与 **Hohenberg–Kohn 映射**。 | - 采用 **单层线性 GCN** 代替深层非线性。<br>- 两个 MLP 分别学习 **能量函数** 与 **密度泛函映射**。<br>- 实现 **外推**（小分子训练 → 大分子测试）表现优异。 | 在公开分子能量基准上实现 **高外推准确度**，代码已开源。 |
| **[29]** | *Large‑scale kernelized Granger causality to infer topology of directed graphs with applications to brain networks* | 通过 **核化 Granger 因果** 在 **特征空间** 解线性自回归，随后逆映射得到 **有向图拓扑**，特别适用于 **大规模、短时序** 数据。 | - 使用 **核函数** 降维并保留非线性依赖。<br>- 通过 **预映像** 重建原始空间的因果关系。 | 在合成数据（线性/非线性）以及 **fMRI** 数据上获得 **96.3%** 诊断准确率，显著优于传统方法。 |
| **[10]** | *Adaptive Matching of Kernel Means* | 对 **Kernel Mean Matching (KMM)** 进行 **自适应样本选择**，在保持匹配质量的同时提升计算效率。 | - 通过 **重要性估计** 选取高价值实例，形成 **增量式 KMM**。<br>- 支持 **追加数据** 的高效匹配。 | 在多个真实数据集上实现 **显著速度提升**，精度不逊于传统 KMM。 |

> **趋势解读**：**大规模图数据**（MalNet）为评估 GNN 的 **类不平衡**、**解释性** 提供了新实验平台；**张量/核方法** 的出现则在理论上恢复了超图/有向网络的高阶交互信息，预示图学习将从“图→向量”回归到更丰富的 **张量/核表征**。

---

### 3. 多臂/组合式 Bandit 与风险感知
| 编号 | 题目 | 关键创新 | 方法核心 | 实验表现 |
|------|------|----------|----------|----------|
| **[4]** | *DART: aDaptive Accept RejecT for non‑linear top‑K subset identification* | 给出 **非线性 top‑K 组合 Bandit** 的 **下界**，并提出 **DART**：在不显式访问单臂奖励、无需线性假设的情况下实现 **\(\tilde O(K\sqrt{KNT})\)** regret。 | - 采用 **置信上界/下界** 逐步接受‑拒绝机制。<br>- 存储线性 **\(O(N)\)**，计算效率高。 | 在 **交叉销售** 与 **均值最大化** 场景中超越现有线性/非线性算法。 |
| **[20]** | *A New Bandit Setting Balancing Information from State Evolution and Corrupted Context* | 融合 **隐藏状态 Markov 演化** 与 **可能受污染的上下文** 两类信息的 **混合 Bandit** 框架。 | - 引入 **referee** 动态切换 **上下文 Bandit** 与 **纯 MAB** 策略。<br>- 学习 **状态‑转移‑奖励** 模型利用时间相关性。 | 在模拟药物依从性干预和真实数据集上展示 **更低 regret**，适用于 **mHealth** 等需求变动的场景。 |
| **[22]** | *Risk‑Constrained Thompson Sampling for CVaR Bandits* | 将 **CVaR**（条件风险价值）与 **Thompson Sampling** 结合，实现 **风险约束的探索**。 | - 通过后验抽样估计 CVaR，上界约束动作选择。 | 相较 L/UCB‑基准，**实验与理论** 双重证明 **更好** 的风险控制。 |
| **[8]** | *Reward Biased Maximum Likelihood Estimation for Reinforcement Learning* | 通过 **RBMLE** 在 **MDP** 环境中实现 **\(\mathcal O(\log T)\)** regret，兼具 **乐观** 与 **最大似然** 两大优点。 | - 引入 **奖励偏置** 修正MLE，使参数估计倾向高奖励解。 | 与 **UCRL2、Thompson Sampling** 对比，在多种基准任务中表现更佳。 |

> **趋势解读**：传统 **线性组合** 的组合 Bandit 正被 **非线性 reward、风险约束、状态演化** 等更真实的业务需求所取代；同时 **乐观解**（RBMLE、CVaR‑TS）在 **regret** 与 **安全性** 两端的优势日益突出。

---

### 4. 生成对抗网络（GAN）与缺失数据填补
| 编号 | 题目 | 创新点 | 技术细节 | 评估 |
|------|------|------|----------|------|
| **[5]** | *Mode Penalty Generative Adversarial Network with adapted Auto‑encoder* | 引入 **模式惩罚** 与 **预训练 Auto‑Encoder**，在 **编码空间** 强制生成器覆盖全部 **真实模式**。 | - 在 **潜在空间** 对未覆盖模式加 **惩罚项**。<br>- 使用 **自编码器** 明显表示真实/生成样本的编码。 | 实验表明 **收敛更快**、**生成质量更稳定**（相较经典 GAN）。 |
| **[9]** | *PC‑GAIN: Pseudo‑label Conditional Generative Adversarial Imputation Networks for Incomplete Data* | 在 **GAIN** 基础上加入 **伪标签分类器**，利用 **潜在类别信息** 提升缺失值
