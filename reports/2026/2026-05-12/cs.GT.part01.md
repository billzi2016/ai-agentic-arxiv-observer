# 2026-05-12 · cs.GT · Part 1/1

> 论文数：10 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑12 cs.GT 每日研究动态报告  

**概览**  
本日共收录 10 篇 cs.GT（图形理论）子领域的论文，核心聚焦在 **机制设计/拍卖、资源分配公平性、AI‑人协同生产力、马尔可夫决策过程（MDP）与多主体优化、在线学习的 regret 分析、以及信息披露的计算复杂性** 等方向。  
这些工作在模型层面引入了 **异构时间偏好、容量约束、多方风险偏好、窗口平均收益** 等新颖设定；在算法层面则提出 **常数近似、真随机机制、自然策略梯度、层次网格+链式分析、子模函数最小化等** 方案；实验上大多基于 **synthetic benchmark、真实投票/偏好数据、以太坊 mempool 实测** 等进行验证。  

下面按照研究热点分类，对每篇论文的核心贡献、方法要点、任务场景、实验对象或应用方向进行详细梳理，并在每个方向给出该方向的共性总结和后续趋势预测。

---

## 一、AI‑人协同生产力与技能分化  

### 代表性工作  
**[1] Human‑AI Productivity Paradoxes: Modeling the Interplay of Skill, Effort, and AI Assistance**  

#### 1. 核心贡献  
- 提出一种 **人‑AI 交互的微观经济模型**：人类代理拥有不同的 **skill（技能）**，在 **utility‑maximizing effort（效用最大化努力）** 下生产任务成果，同时受到 **AI assistance（AI 辅助）** 的影响。  
- 通过在模型中加入 **skill endogenous development（技能内生演化）** 与 **AI unreliability（AI 不可靠性）** 两个维度，揭示 **productivity paradox（生产力悖论）**：提升 AI 辅助水平反而可能降低整体产出。  
- 进一步分析 **skill polarization（技能两极分化）** 的长期稳态，指出 **AI literacy（AI 识读能力）** 的异质性是导致分化的关键因素。  
- 给出 **简单度量（simple measures）**，用于判断何时会出现悖论和两极分化。

#### 2. 方法特点  
- 使用 **效用最大化的微观行为模型**，结合 **均衡分析** 与 **动态系统（steady‑state）** 推导。  
- 通过 **数值实验**（虽未在摘要中给出细节）验证模型的定性预测。  

#### 3. 任务场景与应用  
- 适用于 **企业内部工作流、教育课堂、以及任何生成式 AI 大规模落地的环境**，帮助管理者评估 **AI 辅助的边际收益** 与 **潜在的技能退化风险**。  

#### 4. 趋势解读  
该论文把 **经济学的逆向因果分析** 引入 AI 生产力研究，预示着 **从“AI 提升效率”转向“AI 对人类技能结构影响”的系统化建模** 将成为未来的重要方向。后续工作可能聚焦于 **更精细的实验验证、跨行业数据收集、以及针对不同 AI 可信度的政策设计**。

---

## 二、机制设计与拍卖：容量约束、风险感知及公平性  

### 2.1 容量约束的广告位拍卖  
**[3] Position Auctions with a Capacity Constraint**  

- **模型创新**：在传统 **位置竞价（position auction）** 中加入 **广告大小异质性** 与 **全局空间容量约束**，形成 **capacity‑constrained matching**。  
- **算法**：提出 **密度排序 + 容量感知局部改进** 的组合技术，获得 **常数因子近似**。  
- **机制设计**：在单参数广告主、位置相关 CTR 的假设下，经过轻微修改即可得到 **universally truthful 随机机制**，同样保持常数近似。  
- **意义**：首次实现 **容量约束下的真随机常数近似机制**，填补了现代多尺寸广告格式的理论空白。  

### 2.2 风险感知的贝叶斯说服  
**[4] Bayesian Persuasion with a Risk‑Conscious Receiver**  

- **核心问题**：接收者采用 **Conditional Value‑at‑Risk (CVaR)** 而非期望效用进行决策，导致传统的 **direct‑recommendation** 归约失效。  
- **技术突破**：发现每个 CVaR 行动值是 **posterior 的 max‑affine**，从而提出 **active‑facet revelation principle**，可转化为 **多项式规模线性规划** 求解。  
- **复杂度边界**：当风险集合以 **多面体（polyhedral）** 表示时可保留多项式可解；若以 **紧凑的 facet 家族** 表示则问题 **NP‑hard**。  
- **近似方案**：给出 **有限精度近似**，适用于仅依赖有限后验统计量的风险偏好。  

### 2.3 双边贸易中的利润最大化（对手平滑）  
**[8] Profit Maximization in Bilateral Trade against a Smooth Adversary**  

- **设置**：在 **online learning 框架** 中，卖家和买家价值由 **smooth adversary** 生成；中介（broker）要 **最大化利润**。  
- **算法**：基于 **连续性属性 + 分层网络（hierarchical net）+ 算法链式（algorithmic chaining）** 的技巧，得到 **\tilde{O}(\sqrt{T})** 的 **regret 上界**，与 i.i.d. 情形的 **minimax rate** 匹配。  
- **扩展**：同样方法适用于 **joint ads problem**，展示技术的通用性。  
- **意义**：在 **smooth adversary** 与 **adversarial** 之间划出新的中间层次，使得 **子线性 regret** 成为可能，填补了对该经济模型学习理论的空白。  

### 2.4 动态以太坊 mempool 调度与定价  
**[10] Dynamic Transaction Scheduling and Pricing in the Ethereum Mempool**  

- **模型**：把 **EIP‑1559** 的静态定价问题提升为 **MDP**，状态为 mempool 配置，动作为块价格。  
- **理论贡献**：给出 **static EIP‑1559 的 primal‑dual 解释**，将块价视为 **社会福利最大化** 的对偶变量。  
- **算法**：采用 **Natural Policy Gradient (NPG)** 直接在 MDP 上优化 **长周期折扣奖励**，同时考虑 **持有成本** 与 **超额惩罚**。  
- **实验**：在 **overshoot penalty** 增大时，系统自动收敛到目标块容量；NPG 产生的价格更新规律与 **EIP‑1559** 的规则极为相似。进一步分析了 **均匀到达** 与 **同质交易** 两种特例，得到 **阈值结构** 与 **bang‑bang 定价** 的解析解。  

#### 2.5 方向共性与趋势  
- 所有工作均围绕 **资源分配的机制设计**（广告位、交易、说服、贸易）展开，**引入更真实的约束（容量、风险、异构价值、时变到达）**，并在 **算法层面提供常数近似或次线性 regret** 的理论保障。  
- 未来趋势可能包括：**跨域机制的统一框架（如将 CVaR 说服与容量约束拍卖合并）**、**更细粒度的动态定价模型与区块链协议的自适应实现**、以及 **对手模型从平滑走向更一般的弱对手（weak adversary）** 的拓展。

---

## 三、社会福利、时间偏好与多主体 MDP  

### 3.1 异构时间偏好的社会福利最大化  
**[6] Social Welfare under Heterogeneous Time Preferences**  

- **新模型**：在 **MDP** 中引入 **多个 principal**，每个拥有 **不同的 reward function** 与 **不同的折扣因子**（异构时间偏好）。  
- **目标**：采用 **utilitarian social welfare（效用最大化的社会福利）** 作为全局最优准则。  
- **理论结果**：  
  - 在此设定下，**最优策略不再是 positional（仅依赖当前状态）**，即便所有 principal 的奖励相同。  
  - 最优策略仍可实现为 **pure finite‑memory counting strategies**，所需记忆仅为 **系统规模的多项式**，并且在 **多项式时间** 可合成。  
  - 对 **positional 策略的阈值问题** 证明 **NP‑hard**，说明 **强行要求 positional 简单性会导致不可解或社会福利损失**。  
- **意义**：首次系统化地展示 **时间偏好异构** 对策略结构的影响，为 **AI 对齐** 中的多主体决策提供理论基石。  

### 3.2 窗口平均收益的确定性与概率保证  
**[5] Sure‑almost‑sure and Sure‑limit‑sure Window Mean Payoff in Markov Decision Processes**  

- **目标**：在 **MDP** 中同时满足 **sure‑α**（所有路径的收益 ≥ α）和 **almost‑sure‑β**（以概率 1 达到 ≥ β）两种约束，进一步扩展到 **sure‑limit‑sure**（对任意 ε > 0）。  
- **对象**：**window mean‑payoff**，即要求 **滑动窗口** 中的平均收益超过阈值，分为 **fixed‑window（窗口长度 ℓ 给定）** 与 **bounded‑window（长度不固定但有上界）** 两种。  
- **复杂度**：  
  - 对 **fixed‑variant**（ℓ 以一元计数给出），两类问题均在 **P**。  
  - 对 **bounded‑variant**，两类问题落在 **NP ∩ coNP**，与单独的 sure/almost‑sure 问题复杂度一致。  
- **策略记忆**：提供了 **记忆上界**，说明在这两类目标下可构造 **有限记忆** 的获胜策略。  

#### 3.3 方向共性与趋势  
- 两篇工作都把 **MDP** 推向 **更细粒度的目标**（时间偏好异构、窗口约束），并在 **算法复杂度** 与 **策略结构** 上给出 **精确界定**。  
- 未来研究可能探索 **多目标组合**（如在异构时间偏好的环境中加入窗口收益约束）或 **在大规模 MDP 中的近似/学习算法**（结合强化学习的策略搜索）。

---

## 四、分配公平性与比例代表：从选举到聚类  

### 4.1 近似策略真诚性在预算分配中的研究  
**[2] Approximate Strategyproofness in Approval‑based Budget Division**  

- **背景**：在 **approval‑based budget division** 中，需要将可分配资源按照选民的 **approval 集** 进行分配。已知 **完全策略真诚（strategyproof）**、**效率（efficiency）** 与 **公平（fairness）** 不可能共存。  
- **核心贡献**：转向 **approximate strategyproofness**，引入 **incentive ratio**（操纵带来的最大乘法效用提升）。  
- **主要结果**：  
  - 经典分配规则多数拥有 **大 incentive ratio**，即易被操纵。  
  - **Nash product rule (𝔑𝔞𝔰𝔥)** 的 **incentive ratio = 2**，实现 **近似策略真诚**。  
  - 在满足 **𝔑𝔞𝔰𝔥** 的 **公平/效率属性** 前提下，**2** 为 **最优上界**。  
  - 该结果对 **任意凸效用函数**（concave utility）同样成立。  
- **实验**：提供 **实验验证**，说明理论结果在实际数据中的表现。  

### 4.2 可验证的比例聚类  
**[7] Check, Please: Verifiably Fair Clustering**  

- **问题**：在基于 **centroid** 的聚类（如 **k‑means**）中，传统全局目标可能导致 **大群体失衡**。需引入 **比例代表（proportionality）** 概念。  
- **理论分析**：  
  - 将 **多获胜者投票（multi‑winner voting）** 的 **PJR** 迁移到 **metric 聚类**，得到 **mPJR**。  
  - 证明 **mPJR** 的 **验证（审核）问题** 为 **coNP‑complete**（与原始 PJR 类似）。  
  - 引入 **mPJR+**（PJR 的强化版），仍满足 **可构造性（finding）** 与 **可验证性（checking）**，但验证依赖 **重复子模最小化**，在大规模数据上不可行。  
  - 提出 **指数于 k、准线性于 n** 的 **mPJR+ 验证算法**（k 为聚类数，n 为数据点数），但仍受指数因素限制。  
  - 为了实用化，设计 **DC‑mPJR+**，仅对 **未被选中心的局部联盟** 提供比例保证，可在 **O(mn log n + mnk)** 时间内完成验证，且可在 **O(mn log n + mnk)** 时间内生成解。  
- **实验**：未在摘要中细述，但理论上给出 **近似恒等式**：任何 **γ‑DC‑mPJR+** 解必然满足 **(γ+2)‑mPJR+**。  

### 4.3 方向共性与趋势  
- 两篇工作均把 **公平/比例代表** 的概念从 **投票** 或 **资源分配** 扩展到 **预算分配** 与 **聚类**，并在 **近似/可验证** 视角寻找突破口。  
- 研究趋势显示：**“可验证公平性”** 将成为机器学习与算法社会学的交叉热点，尤其在 **大规模数据** 与 **实时系统** 中，需要 **高效审计** 与 **可构造性** 并重的方案。后续可能出现 **基于可证明性（provable fairness）** 的 **可解释聚类框架**，以及 **在实际投票平台中嵌入 approximate‑strategyproof 机制**。

---

## 五、线性排名规则的比例决策  

**[9] The End Justifies the Mean: A Linear Ranking Rule for Proportional Sequential Decisions**  

- **场景**：在 **AI 对齐** 与 **参与式设计** 中，需要对 **连续批次的项目集合** 使用 **线性排名规则**（基于分数 $\langle \theta^*,x_j\rangle$）来产生排序。  
- **目标**：在满足 **individual proportionality（IP）** 的前提下，使每个投票者类型的满意度与其人口比例 $\alpha^{(i)}$ 成正比。分为 **long‑run IP**（长期平均）和 **per‑batch IP**（每批次）。  
- **主要发现**：  
  - **算术平均** $\theta^{\text{arith}} = \frac{1}{n}\sum_i \theta^{(i)}$ 具有 **强多数主义倾向**，不满足比例要求。  
  - **角均值（angular mean）**，即在 **球面上取向量的平均**，能够 **满足 long‑run IP**，实现比例公正。  
  - **固定线性规则** **不可能** 在每批次都达到 **per‑batch IP**；但随着 **batch size** 增大，**long‑run 与 per‑batch 的差距快速收敛**。  
- **实验**：在三个真实偏好数据集上对比 **算术均值、角均值、其他线性规则**，结果显示 **在高度分歧（
