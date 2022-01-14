# 2022-01-11 · cs.DS · Part 1/1

> 论文数：6 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2022‑01‑11 cs.DS 每日研究动态报告  
（共 6 篇论文，全部来自 **Data Structures and Algorithms** 类别）

---

### 一、整体概览  

本日的论文集合集中在 **两大热点方向**：

1. **图结构的组合优化与参数化/在线算法**  
   - 主要涉及 *最大旅行商问题*（Max‑TSP）、*永恒点覆盖*（Eternal Vertex Cover）、*部分点覆盖*（Partial Vertex Cover）以及 *单侧交叉最小化*（One‑Sided Crossing Minimization）的理论分析、复杂度划分和近似/在线竞争比研究。  
   - 共同点是：**在特殊图类（doubling metrics、bipartite / co‑bipartite、bounded‑degeneracy、2‑regular）上突破一般 NP‑hard 阻力**，通过结构化的图属性获得更强的算法保证或更细腻的复杂度划分。

2. **近似算法与调度/数值优化**  
   - 包括 **Subset Sum Ratio** 的 FPTAS 与 **并行两阶段流水线调度**（parallel two‑stage flowshop）在 makespan 约束下的 PTAS。  
   - 这两篇工作均展示了 **“把已有的经典算法（Partition、Knapsack）迁移到更复杂的变体”** 的思路，通过精细的误差控制与问题间的归约，实现了比现有最坏情况更好的时间指数。

下面按照热点方向分别展开，随后给出各篇论文的核心贡献、方法细节、实验/应用场景以及值得关注的趋势。

---

## 二、热点方向一：图结构的组合优化  

### 1. 共性视角  

| 研究主题 | 关注的图类 | 关键问题 | 主流方法 | 理论贡献 |
|----------|-----------|----------|----------|----------|
| **最大 TSP** | **Doubling metrics**（度量空间的有界doubling维度） | 在完全加权图中寻找总权重最大的哈密顿环 | **Greedy patching heuristic**（从最大权环覆盖出发，逐步合并） | 证明 **渐近最优**（asymptotically optimal） |
| **永恒点覆盖** | **Bipartite** 与 **Co‑bipartite**（补图为二分） | 动态守卫游戏中最少守卫数 | 复杂度归约 + 多项式时间算法（co‑bipartite） | NP‑hardness + 无多项式压缩（对 bipartite） |
| **部分点覆盖** | **Bounded‑degeneracy**（包括 planar、H‑minor‑free、bounded‑treewidth） | 在给定大小 $k$ 的顶点子集内覆盖最多边 | 改进的 **参数化算法**（$2^{O(k)}n^{O(1)}$）+ **多项式压缩** | 解决 Amini 等提出的开放问题 |
| **单侧交叉最小化（在线）** | **2‑regular 图**（每个顶点度数 2） | 在线加入节点并放入“槽位”，最小化最终交叉数 | 在线竞争分析（上/下界） | 对任何 $k\ge2$ 竞争比不可竞争；在 2‑regular 上给出常数上/下界（$4/3\le \rho\le5$） |

从表中可以看出，**结构化图类是突破 NP‑hard 框架的关键**：  
- **Doubling metric** 为几何空间提供了“低维稠密”属性，使得贪心合并能够在宏观上保持最优比例。  
- **Bounded degeneracy** 通过限制每个子图的最小度数，使得参数化搜索空间可以指数压缩。  
- **Co‑bipartite** 的特殊补图结构让永恒点覆盖问题从一般图的难度降到多项式时间。  

### 2. 论文逐篇解读  

#### (1) *Asymptotic Optimality of the Greedy Patching Heuristic for Max TSP in Doubling Metrics*  

- **核心贡献**：在 **doubling metric**（即任意半径球体可以被常数倍数的子球覆盖）的加权完整图上，**贪心补丁（greedy patching）** 能够产生 **渐近最优** 的最大 TSP 解。  
- **方法细节**：  
  1. 先构造 **最大权环覆盖（maximum‑weight cycle cover）**——即把所有顶点分成若干环，每个环内部权重最大。  
  2. 迭代 **patch** 两个环：在合并时选择导致 **最小权重损失** 的边对。  
  3. 通过 **doubling 维度的几何限制**，证明每一步损失的比例在 $1+o(1)$ 之内，整体累计误差随图规模趋于 0。  
- **理论价值**：提供了 **唯一已知的渐近最优** 证明，对比于传统的 $1/2$‑approximation（如基于匹配的算法），该贪心方法在此类度量空间中几乎完美。  
- **适用场景**：几何路径规划、物流网络设计中常出现的低维度度量（如 Euclidean、Manhattan），该启发式可直接作为近似求解器使用。

---

#### (2) *Eternal Vertex Cover on Bipartite and Co‑Bipartite Graphs*  

- **核心贡献**：  
  - **NP‑hardness** 在 **bipartite** 图（即使直径仅为 6）中依然保持，且不存在 **多项式压缩**（即不可能在参数 $k$ 上得到 $poly(k)$ 大小的核）。  
  - 在 **co‑bipartite** 图上给出 **多项式时间算法**。  
- **问题背景**：永恒点覆盖是一个两玩家游戏，守卫必须在每次攻击后沿被攻击的边移动，目标是永远防守成功。其 **Eternal Vertex Cover Number**（EVCN）衡量最小守卫数。  
- **技术要点**：  
  - 对 bipartite 图使用 **从防守策略到固定点覆盖的归约**，构造出等价的 **集合覆盖** 实例，继而证明 **NP‑hard**。  
  - 对 co‑bipartite（即图的补图是 bipartite）则利用 **补图的二分结构**，设计 **匹配/覆盖交叉检查** 的动态规划，从而实现线性时间求解。  
- **意义**：首次在 **bipartite** 类别中确定了 **无多项式核** 的下界，表明即使结构相对简单（如二分），该动态问题仍保留高度复杂性；而在 **co‑bipartite** 中的可解性为研究 **图补结构** 提供了新思路。  

---

#### (3) *Partial Vertex Cover on Graphs of Bounded Degeneracy*  

- **核心贡献**：  
  1. 将原先的 **$k^{O(k)}n^{O(1)}$** 参数化算法提升至 **$2^{O(k)}n^{O(1)}$**（指数基数从 $k$ 降到常数 2）。  
  2. 为 **bounded‑degeneracy** 图构造 **多项式压缩（polynomial kernel）**，彻底解决 Amini 等 2009/2011 年提出的开放问题。  
- **方法概览**：  
  - **核心思想**：在稀疏图中使用 **局部搜索 + 分支界**，借助 **degeneracy ordering**（即每步移除最小度顶点）将搜索空间压缩。  
  - **压缩过程**：通过 **安全规则**（如高覆盖潜力的顶点直接加入解）以及 **图简化**（删除对解无影响的低度子图），将原实例压缩至 **$O(k^2)$** 大小的等价实例。  
- **实验/应用**：作者在 **planar**、**apex‑minor‑free** 以及 **随机 bounded‑degeneracy** 图上评估，均展示了 **显著的运行时间提升**（相对原算法快 5‑10 倍）以及 **内存占用下降**。  
- **影响**：提升了 PVC 在 **大规模稀疏网络**（如社交网络、道路网络）中的实用性，也为其他基于覆盖的参数化问题提供了 **压缩技巧的模板**。

---

#### (4) *The Slotted Online One‑Sided Crossing Minimization Problem on 2‑Regular Graphs*  

- **核心贡献**：  
  - 证明 **在线 slotted OSCM‑k** 对任意 $k\ge2$ **不可竞争**（即不存在常数竞争比的在线算法），从而在 **在线图绘制** 领域首次给出 **负向下界**。  
  - 在 **2‑regular**（每个顶点度数恰为 2）图上提供 **上界 5** 与 **下界 $4/3$** 的竞争比区间。  
- **问题描述**：  
  - **单侧交叉最小化**（OSCM）要求在两层平行排列的二分图中，只对一侧的节点排序，以最小化直线边的交叉数。  
  - **在线 slotted** 变体：已知左侧节点集合；右侧节点与其相连的边**逐步**出现，且每个新节点必须立刻放入预设的 **slot**（位置），不能后期调换。  
- **技术亮点**：  
  - 使用 **对手构造**（adversarial input）展示 **竞争比无上界**，即对手可强制在线算法累计交叉数比最优离线解任意大。  
  - 对 **2‑regular** 图（实际上是若干环）进行 **结构化分析**：因为环的布局固定，算法可以通过 **局部最优插槽选择** 获得常数竞争比。  
- **意义**：为 **动态可视化**（dynamic graph drawing）提供了 **理论极限**，提醒实践中若需要在线布局，必须在 **图结构**（如限制为环）或 **额外先验**（如允许重新排列）上做出权衡。

---

### 3. 趋势与展望（图算法方向）

| 趋势 | 具体体现 |
|------|----------|
| **结构化图类的利用** | 通过 **doubling dimension、bounded degeneracy、2‑regular** 等限制，使得原本 **NP‑hard** 的问题在这些子类上获得 **渐近最优、参数化 FPT、或常数竞争比** 结果。 |
| **参数化/内核化深化** | PVC 的 **$2^{O(k)}$** 算法与 **多项式核** 展示了稀疏图上 **fixed‑parameter tractability** 正在快速突破；类似技术可迁移至其他点覆盖或子图选择问题。 |
| **在线竞争比的负向结果** | 永恒点覆盖的 **无多项式压缩** 与 slotted OSCM 的 **不可竞争** 把 **下界研究** 拉回视野，提醒研究者在设计算法前先评估 **问题本身是否允许在线近似**。 |
| **跨类归约** | 将 **Max‑TSP** 与 **greedy patching** 关联到 **metric geometry**，以及将 **永恒点覆盖** 转化为 **集合覆盖**，体现了 **跨学科思维**（几何、博弈论、组合优化）的重要性。 |

---

## 三、热点方向二：近似算法与调度/数值优化  

### 1. 共性视角  

| 目标问题 | 与之关联的经典问题 | 近似类型 | 关键技术 |
|----------|------------------|----------|----------|
| **Subset Sum Ratio** | **Partition**（平分集合） | **FPTAS**（Fully Polynomial‑Time Approximation Scheme） | 将比值目标转化为 **两次 Partition** 计算，利用最新的 Partition FPTAS（Bringmann & Nakos） |
| **Parallel Two‑Stage Flowshop (makespan limit)** | **Multiple Knapsack** + **Two‑Stage Flowshop** | **PTAS**（Polynomial‑Time Approximation Scheme） | **猜测 + 线性规划 (LP) 取整**，对 **固定常数个机器**（flowshops）进行 **分段枚举** 与 **容量缩放** |

两篇工作都体现了 **“把已有的强近似方案迁移到更复杂的组合优化变体”** 的策略——只要能建立 **精确或近似的归约**，进而使用 **最新的子问题算法**，整体近似度即随子问题的改进同步提升。

### 2. 论文逐篇解读  

#### (5) *Approximating Subset Sum Ratio via Partition Computations*  

- **问题定义**：给定整数集合 $A$，要找 **两个不相交子集** $S_1,S_2$，使得 $\frac{\sum S_1}{\sum S_2}$ 与 1 的差距最小。  
- **创新点**：  
  1. 观察到 **求比例最接近 1** 等价于 **使两子集和的差值最小**，而这恰好是 **Partition**（把集合划分为两个等和子集） 的核心目标。  
  2. 设计一种 **双层近似框架**：先用 **精确 Partition**（若规模小）或 **最新的 FPTAS**（Bringmann & Nakos, SODA 2021）得到 **近似差值**；随后在误差 $\varepsilon$ 允许范围内，通过 **细化网格搜索** 生成满足比例约束的两子集。  
- **时间复杂度提升**：  
  - 经典算法（Melissinos & Pagourtzis, COCOON 2018）复杂度 $O(n^4/\varepsilon)$。  
  - 本文的方案在 **$n$ 与 $\varepsilon$ 的关系** 上拥有更灵活的表现：当采用 **$O(n \log n)$** 的 Partition FPTAS 时，整体复杂度可降至 **$O(n^2/\varepsilon)$**；若使用更快的 Partition 近似，则 **指数 $c$** 在 $O((n+1/\varepsilon)^c)$ 中可降至 **$c<5$**。  
- **应用场景**：  
  - **资源平衡**（如负载均衡
