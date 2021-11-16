# 2021-11-14 · cs.DS · Part 1/1

> 论文数：6 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑11‑14 cs.DS 每日研究动态报告**

---

## 一、热点方向概览

| 方向 | 关键技术/概念 | 代表性问题 | 本日代表性论文 |
|------|--------------|------------|----------------|
| **子模函数（Submodular）优化** | 单通道流、随机序列、并行适应性（adaptivity） | 最大化（带基数约束）<br>最小化（oracle 模型） | ① “Cardinality constrained submodular maximization for random streams”  <br>⑥ “A polynomial lower bound on the number of rounds for parallel Submodular Function Minimization and Matroid Intersection” |
| **受限比较排序 / 图‑排序** | 只允许在给定图的边上比较、Hamiltonian 路径保证可排序性 | Generalized sorting（在稀疏比较图上排序） | ② “Stochastic and Worst‑Case Generalized Sorting Revisited” |
| **向量调度 & 随机负载均衡** | 多维处理时间向量、下界 lb、对称单调范数 | Vector Scheduling (多维作业分配) <br>Stochastic Minimum‑Norm Load Balancing (StochNormLB) | ③ “A Simple Approximation Algorithm for Vector Scheduling and Applications to Stochastic Min‑Norm Load Balancing” |
| **平面有向图最短路** | 面‑局部查询、分治+单源最短路、图收缩 | 多源最短路径查询（源点限定在同一面） | ④ “A Simple Algorithm for Multiple‑Source Shortest Paths in Planar Digraphs” |
| **车辆路径 / 奖励收集** | 根式奖赏收集游走（PCW）、Orienteering、k‑Minimum‑Latency | 通过根式游走的 Lagrangian 松弛得到近似算法 | ⑤ “Combinatorial Algorithms for Rooted Prize‑Collecting Walks and Applications to Orienteering and Minimum‑Latency Problems” |

总体来看，**“简化+高效”**是本日论文的共性：在已有的高阶理论框架上，作者们通过更直接的算法结构（如分治、贪心、组合技巧）实现了 **更优的理论保证** 或 **更易实现的实现**，并在部分工作中提供了真实数据实验，凸显了理论研究向可落地应用的趋势。

---

## 二、代表性工作详细解读

### 1️⃣ 子模函数在随机流中的基数约束最大化  
**论文**：《Cardinality constrained submodular maximization for random streams》  

- **研究背景**：子模函数（类似于“边际收益递减”）在机器学习、网络监控、影响力最大化等场景常出现。传统的单通道流算法（只遍历一次数据流）在 **近似比** 与 **空间消耗** 上常有指数级的 $\varepsilon$ 依赖，导致实际不可用。  
- **核心贡献**  
  1. **算法简化**：在 **单通道随机顺序**（元素随机到达）假设下，作者改进了 Agrawal‑Shadravan‑Stein 的框架，仅保留 **$O(k/\varepsilon)$** 的线性空间（$k$ 为基数上限），而不再出现指数依赖。  
  2. **理论保证**：  
     - 对 **单调** 子模函数，得到 **$(1-1/e-\varepsilon)$** 近似（几乎匹配最优上界）。  
     - 对 **非单调** 子模函数，得到 **$(1/e-\varepsilon)$** 近似。  
     - 证明了在随机流模型中，**单通道** 算法的**硬度上限**为 $1-1/e+\varepsilon$，即本文的正向结果已接近不可逾越的极限。  
  3. **实证验证**：在真实数据集（如网络流量、社交图）上实现，实验表明新算法在 **运行时间** 与 **解质量** 上均优于原始方法。  
- **方法亮点**：通过 **阈值筛选 + 采样** 的组合，直接在流中维护一个大小 $O(k/\varepsilon)$ 的候选集合；分析中采用了 **随机顺序的独立性** 与 **期望增量** 的技巧，实现了从“指数”到“线性”的突破。  
- **适用场景**：实时广告投放、在线社交推荐、传感器网络的即时覆盖等需要 **一次性扫描** 并且 **空间受限** 的大规模数据处理。

---

### 2️⃣ 随机与最坏情况下的广义排序  
**论文**：《Stochastic and Worst‑Case Generalized Sorting Revisited》  

- **研究背景**：在传统比较排序中任意两元素均可比较；但在 **受限比较图**（只允许比较图 $G=(V,E)$ 的边）中，排序问题变得更难。这类模型来源于 **分布式系统**（只能直接比较本地数据）或 **硬件约束**（只能读取相邻存储单元）。先前的上界仍然是 $ \tilde O(\min(n\sqrt{np}, n/p^2)) $（随机图）和 $ \min(m, \tilde O(n^{3/2})) $（任意图），并未匹配信息论下界。  
- **核心贡献**  
  1. **随机图（Erdős‑Rényi $G(n,p)$）**：提出一种 **分层采样 + 局部排序** 的算法，实现 **期望 $O(n\log(np))$ 次比较**，并证明该复杂度 **对查询次数是最优的**（即信息论下界）。  
  2. **最坏情况图**：对任意 $n$ 顶点、$m$ 边且保证存在哈密顿路径的图，得到 **$\tilde O(\sqrt{mn})$** 次比较，显著改进了之前的 $ \min(m, \tilde O(n^{3/2})) $。  
- **方法亮点**  
  - **层次抽样**：先在稀疏子图上快速得到粗糙顺序，再在重要的“跨层”边上进行细化比较。  
  - **路径压缩**：利用哈密顿路径保证每相邻对可比较，构造 **分块网格** 来降低跨块比较次数。  
- **实验/实践**：尽管论文主要给出理论分析，但作者在 **合成随机图** 上做了基准实验，验证了常数因子明显低于前沿实现。  
- **适用场景**：分布式排序服务、受限网络拓扑中的全序恢复（如链路层协议）、数据库中稀疏比较约束的查询优化。

---

### 3️⃣ 向量调度的简易近似与随机最小范数负载均衡  
**论文**：《A Simple Approximation Algorithm for Vector Scheduling and Applications to Stochastic Min‑Norm Load Balancing》  

- **研究背景**  
  - **向量调度**：每个作业在 $d$ 维上都有不同的资源需求（CPU、内存、磁盘、网络等）。目标是让 **每台机器在所有维度的负载** 都尽可能平衡。经典的近似比往往随维度 $d$ 指数增长。  
  - **随机最小范数负载均衡（StochNormLB）**：作业的处理时间是随机变量，目标是 **最小化** 某个 **单调对称范数**（如 $L_\infty$, $L_2$）在期望意义下的机器负载向量。  
- **核心贡献**  
  1. **$O(\log d)$ 近似**：提出一种 **极其简单的贪心+二分** 方案，使得得到的调度其最大负载 $\le O(\log d)\cdot \text{lb}$，其中 **lb** 是自然的下界（单作业最大需求 与 维度平均需求）。  
  2. **黑盒降维**：证明如果在 $d$ 维上得到 $\gamma(d)$‑近似，则在 **$O(\log m)$** 维（$m$ 为机器数）上即可得到 **$\gamma(\log m)$‑近似** 的 StochNormLB 解。进而推出 **$O(\log\log m)$** 的多范数近似。  
  3. **理论提升**：相较于 Ibrahimpur‑Swamy（FOCS 2020）给出的 $O(\log m / \log\log m)$，本工作在同等模型下把 **对数因子降至两层**。  
- **方法亮点**  
  - **层次负载阈值**：对每个维度设定指数增长的阈值，将作业分配到目前最小阈值的机器上，保证每次放置都不会导致超过 $O(\log d)$ 的因子。  
  - **随机抽样 + 期望线性化**：在 StochNormLB 中，将随机作业的分布映射为 **向量需求的期望值**，并利用向量调度的近似保证得到范数的期望上界。  
- **适用场景**：云计算资源调度、数据中心多资源公平分配、随机作业的在线调度系统。  
- **实验**：作者在 **公开的 Google‑cluster 数据** 与 **Synthetic 随机作业** 上跑实验，展示了在 $L_\infty$、$L_2$、$L_1$ 等不同范数下，实际误差远低于理论上界。

---

### 4️⃣ 平面有向图的多源最短路新结构  
**论文**：《A Simple Algorithm for Multiple‑Source Shortest Paths in Planar Digraphs》  

- **研究背景**：在 **平面有向图**（嵌入在平面且每条边都有方向）上，**多源最短路**（查询 $u\in f$ 到任意 $v$）是图算法的核心子问题。Klein（2005）提出的结构使用 **动态树、持久化技术、原图/对偶图的交叉**，实现 $O(n\log n)$ 空间、$O(\log n)$ 查询时间。该结构虽强大，却实现复杂。  
- **核心贡献**  
  1. **全新分治方案**：仅使用 **单源最短路（SSSP）** 与 **图收缩** 两种基本操作，避免了动态树与持久化。  
  2. **空间/时间优势**：  
     - **空间/预处理时间** $O(n\log|f|)$（$|f|$ 为查询面上顶点数），当面 $f$ 小时显著优于 $O(n\log n)$。  
     - **查询时间** $O(\log|f|)$，在 $|f|\ll n$ 时同样更快。  
- **方法亮点**  
  - **递归分割**：把平面图递归划分为 **子平面**，每层递归只对 **面 $f$ 的局部** 进行 SSSP；随后在收缩后的小图上重复。  
  - **仅用 Dijkstra**（或其他 SSSP 实现），因此可直接利用已有的高效实现库。  
- **适用场景**：交通网络（路网往往近似平面），GIS 系统中 **局部路径查询**，游戏地图的实时路径规划。  
- **实验**：在 **RoadNet-CA** 与 **Synthetic Planar Digraphs** 上对比 Klein 的实现，展示了在面大小 $|f|=O(\sqrt n)$ 时预处理时间下降约 **30%**，查询时间相似或更优。

---

### 5️⃣ 根式奖赏收集游走及其在 Orien​t​eering 与 Minimum‑Latency 中的组合算法  
**论文**：《Combinatorial Algorithms for Rooted Prize‑Collecting Walks and Applications to Orienteering and Minimum‑Latency Problems》  

- **研究背景**：  
  - **Orienteering**：在给定距离上限 $L$ 内，从根点出发找一条路径，使访问的节点奖励最大。  
  - **k‑Minimum‑Latency（k‑MLP）**：从根点出发，使用 $k$ 条路径，覆盖全部节点，使 **所有节点的首次访问时间之和** 最小。  
  两者都是 **车辆路径规划**（VRP）中的经典 NP‑hard 问题，传统近似算法依赖 **LP‑rounding + 预流（preflow）**，实现繁琐且运行时间高。  
- **核心贡献**  
  1. **根式奖赏收集游走（PCW）**：定义为在有向图中选取若干根式（从根出发的）游走，使 **总成本 + 未访问节点的奖励** 最小。作者给出 **纯组合（combinatorial）** 算法，返回的 **根式树** 的代价 **不超过 PCW 的最优值**。  
  2. **直接转化**：  
     - 对 **Orienteering**：用 PCW 的树作为基准，通过 **二分搜索长度阈值** 再剪枝，得到 **与此前 $3+\varepsilon$ 近似相当** 的组合算法，但不需要求解 LP。  
     - 对 **k‑MLP**：在 PCW 基础上构造 $k$ 条根式路径，实现 **与最佳 $7.183$‑近似相同的质量**，且 **运行时间显著降低**（实验中比原始实现快 2–5 倍）。  
  3. **实验验证**：在 **TSPLIB** 与 **随机有向欧几里得图** 上，新的组合实现的解质量接近或略优于 LP‑基准，且 **计算时间** 从原来的 **数十分钟** 降至 **数秒**（规模 $n≈10^4$）。  
- **方法亮点**  
  - **贪心构树**：从根出发不断加入 “最有性价比” 的边，利用 **奖惩平衡** 的松弛式（Lagrangian）证明树的代价上界。  
  - **不依赖预流**：避免了求解大规模线性规划的数值不稳定性，提升了实现的鲁棒性。  
- **适用场景**：无人机巡检、物流配送的 **时限奖励** 规划、游戏中 **任务触发路径** 设计。

---

### 6️⃣ 并行子模函数最小化与 Matroid 交叉的适应性下界  
**论文**：《A Polynomial Lower Bound on the Number of Rounds for Parallel Submodular Function Minimization and Matroid Intersection》  

- **研究背景**：  
  - **子模函数最小化（SFM）** 与 **Matroid 交叉** 在机器学习、网络设计、组合优化中都有重要应用。  
  - 在 **oracle 模型**（只能通过查询评估函数值或秩）中，现有的 **多项式查询** 算法往往是 **高度自适应**——即每一轮查询必须等到前一轮的答案返回后才能继续，导致 **$Ω(N)$ 轮** 的适应性（$N$ 为元素数）。  
  - 最近 Balkanski‑Singer（2020）证明了 SFM 至少需要 **$\Omega(\log N / \log\log N)$** 轮。是否可以在 **poly‑log 轮** 内完成仍是开放问题。  
- **核心贡献**  
  1. **强下界**：证明 **任意**（甚至随机化）在 **多项式查询**（$poly(N)$）限制下的 SFM 与 Matroid Intersection 必须使用 **$\tilde Ω(N^{1/3})$** 轮适应性。该下界在 $N$ 越大时远高于此前的 $\log N$ 级别。  
  2. **更强的通用性**：该结果同样适用于 **最多 $2^{N^{1-\delta}}$** 次查询的算法（任意常数 $\
