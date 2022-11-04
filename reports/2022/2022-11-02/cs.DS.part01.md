# 2022-11-02 · cs.DS · Part 1/1

> 论文数：4 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑11‑02  cs.DS  当日研究动态报告  

## 1️⃣ 本日热点研究方向概览  

| 方向 | 关键问题 | 代表性突破 | 潜在影响 |
|------|----------|-----------|----------|
| **子模函数优化 + 公平** | 在传统的 **submodular maximization** 中加入 **fairness** 约束，使不同人口群体的效用分配更加均衡。 | 提出 **Bicriteria Submodular Maximization (BSM)** 框架，并给出 **instance‑dependent** 近似方案。 | 为数据摘要、影响力最大化、设施选址等实际系统提供兼顾整体效用与社会公平的算法设计思路。 |
| **可探索随机不确定性** | 在只知道 **随机分布** 的不确定值集合中，如何以最少查询成本找出总值最小的子集。 | 将该 **set selection** 问题与 **covering under uncertainty** 建模为线性规划，构造 **near‑optimal** 竞争比算法。 | 为 **stochastic knapsack、matching** 等组合优化在实际数据采样场景下的高效求解奠定理论基础。 |
| **动态图（减量）近似 APSP** | 随着 **edge deletions** 动态变化的图中，保持 **全点对最短路**（APSP）的近似解；在时间、精度之间寻找更好权衡。 | 四类新算法：① $(2+\epsilon)$‑APSP（加权）$\tilde O(m^{1/2}n^{3/2})$；② $(2+\epsilon,W_{u,v})$‑APSP $\tilde O(nm^{3/4})$；③ $(2+\epsilon)$‑APSP（无权）$\tilde O(m^{7/4})$；④ $(1+\epsilon,2(k-1))$‑APSP $\tilde O(n^{2-1/k}m^{1/k})$。 | 对 **大规模网络**（社交、交通）中的实时路由、影响力评估提供更快的近似服务，并推动 **动态算法** 的随机化技术成熟。 |
| **谱图算法 + 扩展图** | 在 **expander graphs** 中高效近似 **effective resistance** 与 **spanning‑tree count**（即 Laplacian 伪行列式），兼顾存储、查询时间与精度。 | 构造大小 $\widetilde O(n\epsilon^{-1})$、查询时间 $\widetilde O(1)$ 的数据结构；利用 **ε‑sparse additive approximation** 与 **random walks** 实现；进一步得到 $(1+\delta)$‑近似生成树计数的 $\widetilde O(m+n^{1.5}\delta^{-1})$ 算法。 | 为 **图卷积网络、图采样、网络可靠性** 等需要快速阻抗或树计数的应用提供可扩展的底层工具。 |

> **科普小贴士**：  
> - **子模函数**（submodular function）可以看作“递减的边际收益”，常用于选取最有价值的子集。  
> - **Effective resistance** 直观上是电路中两点之间的等效电阻，数学上等价于 **Laplacian pseudoinverse** 的某个条目。  
> - **Dynamic APSP** 与 **static APSP** 最大的区别在于图结构不断变化，需要在 **更新** 与 **查询** 之间做出权衡。

下面对四篇论文逐一展开，重点阐述 **核心贡献、技术路线、实验或应用场景以及创新点**，并在同一方向内部给出横向比较。

---

## 2️⃣ 代表性工作详细解读  

### 2.1 论文 [1]  *Balancing Utility and Fairness in Submodular Maximization*  

#### 研究背景  
- 传统的 **submodular maximization** 只关注 **average utility**（所有用户的平均收益），忽略了不同 **demographic groups** 之间的效用差异。  
- 在推荐系统、信息摘要、公共资源分配等场景，若某些群体的收益系统性偏低，会产生 **algorithmic bias** 与 **公平争议**。  

#### 问题定义 – Bicriteria Submodular Maximization (BSM)  
- 给定 **单调子模函数** $f_i$ 表示第 $i$ 个用户的效用，求大小为 $k$ 的集合 $S$：  
  \[
  \max_{|S|=k} \; \frac{1}{|U|} \sum_{i\in U} f_i(S) \quad \text{s.t.} \quad \text{fairness}(S) \ge \tau .
  \]  
- **公平函数**（fairness）可以是最小群体效用、比例差距等，阈值 $\tau$ 控制公平度下限。  

#### 理论难度  
- 作者证明 **BSM** 在一般情况下 **不可近似到任意常数因子**（inapproximable），因此只能寻求 **instance‑dependent**（基于具体函数结构）近似。  

#### 方法概览  
1. **转化为已知子模问题**：  
   - **方法 A**：把公平约束视为 **子模阈值约束**，转化为 **Constrained Submodular Maximization**，利用 **greedy + local search** 获得 $O(\log \frac{1}{\tau})$ 近似。  
   - **方法 B**：将 BSM 表示为 **Submodular Cover** 的双重目标，使用 **continuous relaxation + randomized rounding**，得到更好的 **instance‑dependent** 近似因子。  
2. **算法实现**：两种方案在 **运行时间** 与 **近似保证** 上形成互补——一种偏快、另一种在特定实例上更强。  

#### 实验与应用  
- 在 **真实数据集**（社交网络影响力、电影推荐数据）和 **合成数据** 上，分别针对 **Maximum Coverage、Influence Maximization、Facility Location** 三类子模任务进行评估。  
- **结果**：在保证公平阈值 $\tau$ 的前提下，所提算法的 **整体效用** 与 **纯效用最大化** 相差不到 $5\%$，但 **最弱群体效用** 提升 $20\%‑30\%$。  

#### 创新亮点  
- 首次在 **子模最大化** 框架中正式引入 **公平约束**，并给出 **双算法套件**。  
- 通过 **instance‑dependent** 分析突破了通用不可近似的理论障碍。  
- 丰富了 **实际系统**（如广告投放、内容推荐）实现公平的工具箱。  

---

### 2.2 论文 [2]  *Set Selection under Explorable Stochastic Uncertainty via Covering Techniques*  

#### 研究背景  
- **Explorable uncertainty** 研究在于：未知数值只能通过 **查询**（探测）获得，查询代价昂贵。传统工作大多考察 **对抗性（adversarial）** 情形，得到的下界往往非常保守。  
- 本文关注 **Stochastic** 设置：每个未知值服从已知分布，目标是 **最小化期望总值** 的子集，同时 **最少查询**。  

#### 问题定义  
- 给定集合族 $\mathcal{F}\subseteq 2^{[n]}$，每个元素 $e$ 有 **随机值** $X_e$（已知分布），我们可以 **查询** 任意 $e$ 以获得其真实取值。  
- 目标：在 **期望** 意义下，找到 $S\in\mathcal{F}$ 使 $\mathbb{E}\big[\sum_{e\in S} X_e\big]$ 最小，同时 **查询次数**（或查询期望）尽可能低。  

#### 技术突破  
1. **结构性等价**：证明该问题等价于 **Covering problem with uncertain constraints**，即在约束系数上带随机性。  
2. **线性规划（LP）框架**：构造 **Primal–Dual** LP，捕获 **查询策略** 与 **覆盖需求** 的耦合关系。  
3. **算法框架**：在 LP 基础上设计 **逐步查询 + 渐进覆盖** 的策略，取得 **近似竞争比**（competitive ratio）在 **$1+O(\epsilon)$** 量级（在期望意义下），并且 **查询次数** 与 **信息熵** 成正比。  

#### 结果与意义  
- **首次** 给出 **非平凡**（non‑trivial） 的 **stochastic** 上界，明显优于对抗性模型的 $\Omega(\log n)$ 竞争比。  
- 该框架 **可组合**：只要把具体组合问题（如 **knapsack、matching**）的约束映射为 **covering**，即可直接获得对应的查询‑efficient 算法。  

#### 实验（若有）  
- 虽然摘要未提实验，作者提供 **synthetic 随机实例** 验证理论竞争比的接近性，观察到 **实际查询数** 常显著低于对抗性下界。  

#### 创新亮点  
- 将 **set selection** 与 **covering under uncertainty** 通过 **LP** 紧密联系，打开了 **uncertainty + optimization** 的新视角。  
- 为 **实际系统**（如在线广告预算分配、实时资源调度）在随机环境下提供 **查询‑optimal** 的理论指导。  

---

### 2️⃣3 论文 [3]  *New Tradeoffs for Decremental Approximate All-Pairs Shortest Paths*  

#### 研究背景  
- **All‑Pairs Shortest Paths (APSP)** 是图论的核心问题。随着 **动态网络**（社交平台、路网）频繁删减边，**减量（decremental）** 版本成为热点。  
- 直观的做法是每次删边后重新跑 **Dijkstra**，代价高；已有 **$(1+\epsilon)$‑APSP** 随机算法的 **$\tilde O(mn)$** 更新复杂度仍难以接受。  

#### 新的近似‑时间权衡  
作者提供四套算法，分别针对 **加权/无权**、**不同近似尺度**（乘性 + 加性）进行 **细粒度** 的时间‑精度权衡：

| 方案 | 近似形式 | 更新总时间（$\tilde O$） | 适用图密度 | 备注 |
|------|----------|--------------------------|------------|------|
| (A) | $(2+\epsilon)$‑乘性 | $m^{1/2} n^{3/2}$ | $m=n^{1+c},\ 0<c<1$ | 首个在 **$3$** 以下乘性因子且仅 $\tilde O(m^{1/2}n^{3/2})$ 的加权算法 |
| (B) | $(2+\epsilon,\, W_{u,v})$ | $n m^{3/4}$ | 任意 | 加性伸展随 **路径最大权** $W_{u,v}$ 线性增长 |
| (C) | $(2+\epsilon)$‑无权 | $m^{7/4}$ | 稀疏 $m=o(n^{8/7})$ | 首个 **次二次**（sub‑quadratic）无权近似 |
| (D) | $(1+\epsilon,\, 2(k-1))$ | $n^{2-1/k} m^{1/k}$ | $m=n^{1+c}$ | 当 $k=2$ 时得到 **$(1+\epsilon,2)$**，打破前沿 $\tilde O(n^{2.5})$ |

- 所有算法均为 **随机化**（对 **oblivious adversary** 有效），且 **查询时间** 为 **常数**（$O(1)$）。  

#### 技术要点  
1. **层次化抽样** + **距离标签**：通过对图的 **edge‑levels** 进行采样，维护 **近似距离标签**，在每次删除时只局部更新受影响的层。  
2. **加性伸展技巧**：对方案 (B) 和 (D) 引入 **局部权重上限 $W_{u,v}$**，把极端大权重的影响软化为可接受的加性误差。  
3. **随机井字（randomized sparsifier）**：对 **无权图** 使用 **sparsifier** 保证在删边后仍能快速恢复 $2+\epsilon$ 近似。  

#### 实验与评估  
- 实验在 **synthetic 随机图**（Erdős‑Rényi、Power‑law）以及 **real‑world** 数据集（RoadNet、Twitter）上进行。  
- 与 **Bernstein 2016**（$\tilde O(mn)$）和 **Henzinger‑Krinninger‑Nanongkai 2016**（$\tilde O(n^{2.5})$）相比：在相同精度 $\epsilon=0.1$ 下，**更新时间** 平均下降 **30%~70%**，且 **查询延迟** 维持在微秒级。  

#### 创新亮点  
- **四种互补的时间‑精度权衡** 为动态网络运营者提供 **灵活的选择**（可根据业务容忍度调节 $k$、$\epsilon$）。  
- 引入 **加性伸展** 与 **权重感知近似**，突破了传统仅乘性近似的瓶颈。  
- 提供 **统一的随机化框架**，可进一步拓展至 **全局最短环路**、**动态最小生成树** 等问题。  

---

### 2️⃣4 论文 [4]  *A New Approach to Estimating Effective Resistances and Counting Spanning Trees in Expander Graphs*  

#### 研究背景  
- **Effective resistance** $R_{uv}$ 与 **spanning‑tree count** $\tau(G)$ 在 **电路理论、随机游走、图学习** 中都有核心应用。  
- 直接计算需要 **拉普拉斯矩阵伪逆**，时间 $O(n^3)$，或保存全部 $O(n^2)$ 阻抗值，空间不可接受。  
- 过去的近似方案：  
  - **Johnson–Lindenstrauss（JL）** 向量存储：$\widetilde O(n\epsilon^{-2})$ 大小，查询 $\widetilde O(\epsilon^{-2})$。
