# 2025-04-24 · cs.DS · Part 1/1

> 论文数：16 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑04‑24 cs.DS 当日研究动态报告**  
（共 16 篇论文，涵盖图算法、参数化复杂度、流式/外部内存处理、在线与容错模型、数据结构以及低秩矩阵分解等方向）

---

## Ⅰ 热点方向概览  

| 方向 | 代表性论文 | 关键技术/模型 | 研究意义 |
|------|------------|--------------|----------|
| **图‑优化与参数化复杂度** | 1️⃣ Knapsack on Graphs with Relaxed Neighborhood Constraints、7️⃣ Pushing the frontiers of subexponential FPT time for Feedback Vertex Set、11️⃣ Geodetic Set on Graphs of Constant Pathwidth and Feedback Vertex Set Number | ① 新型邻域约束的背包装问题（\(\mathtt{OR}\)、\(\mathtt{AND}\) 变体）<br>② 统一的“子指数 FPT 条件”框架<br>③ NP‑hardness 在常数路径宽度+反馈点数图上的保持 | ① 揭示即使放宽邻域约束，背包类问题仍保持强 NP‑hard，并给出基于 **树宽**、**解大小** 的准 FPT 算法；<br>② 提供了跨平面图、映射图、单位圆盘图等多类交叉图的统一可行性条件，显著拓宽了 FVS 可在 **\(2^{k^{\varepsilon}}\)** 时间内求解的图类范围；<br>③ 证明在极度受限的结构参数（常数路径宽度+反馈点数）下，Geodetic Set 仍然 NP‑hard，否定了可能的 XP 例外。 |
| **细粒度最优性与在线竞争** | 2️⃣ Simpler Universally Optimal Dijkstra、3️⃣ Edge‑weighted Online Stochastic Matching Under Jaillet‑Lu LP、8️⃣ Online Metric TSP | ① **时间戳最优堆**（pop 成本随插入数对数）<br>② 针对 **Jaillet‑Lu LP** 的上/下界逼近（0.662–0.663）<br>③ 在一般度量空间实现 **\(O(\sqrt{n})\)** 竞争比的在线 TSP | ① 提供了极其简洁的堆抽象，使 Dijkstra 在任何固定拓扑上成为 **universally optimal**；<br>② 通过构造硬实例和几乎最优的通用算法，给出当前 edge‑weighted 在线匹配竞争比的 **±0.001** 区间；<br>③ 消除了先前在 Euclidean 空间中维度相关的上界，证明在任意度量空间中 **\(O(\sqrt n)\)** 已是最优（对均匀度量的 \(\Theta(\log n)\) 不可兼得）。 |
| **大规模图的流式/外部内存处理** | 4️⃣ The Case for External Graph Sketching、5️⃣ Linear‑Time Multilevel Graph Partitioning via Edge Sparsification、10️⃣ Fitting Tree Metrics and Ultrametrics in Data Streams | ① **外部半流模型**（\(O(V\!\operatorname{polylog}V)\) 内存但 I/O 受限）<br>② **边稀疏化**+多层收缩保证 **线性时间**<br>③ **单遍/双遍**流式算法，对 **\(\ell_0,\ell_1,\ell_\infty\)** 目标给出 **\(O(1)\)**~**2** 近似 | ① 把任何顶点‑基 sketch 转化为 I/O 高效版本，并给出从连通性到最小割等十余类问题的外部半流实现；<br>② 在保持多层细化的同时，以 **\(O(m)\)** 时间完成分区，实验显示在质量损失 ≤1% 的前提下平均提速 1.5×（部分实例提升 4×）；<br>③ 首次在 **半流**模型下系统化树/超树拟合，提供对 \(\ell_0\) 完全多项式时间近似、对 \(\ell_\infty\) 的 **2‑近似下界匹配**，并在两遍模型中实现精确求解。 |
| **多样化解与网络流** | 6️⃣ A general framework for finding diverse solutions via network flow | 利用 **poset‑理想** 与 **最小费用流 / 最大 \(s\)-\(t\) 流** 的等价转化 | 将“寻找 \(k\) 个相互异构解（Hamming 距离或并集大小）”归约为经典流问题，因而可直接套用最新 **\(O(m^{1/2})\)** 或 **\(O(n^{2/3})\)** 流算法，显著改善了 **unweighted min‑cut** 与 **stable matching** 多样化版本的时间复杂度。 |
| **容错/鲁棒结构** | 12️⃣ Color Fault‑Tolerant Distance Preservers、15️⃣ An Optimal 3‑Fault‑Tolerant Connectivity Oracle | ① **颜色故障模型**（每种颜色至多出现 \(k\) 次）<br>② 基于 **DFS 参数** 的 **\(O(n)\) 空间、\(O(1)\) 查询** 连通性 Oracle | ① 在多源设置下给出近似最优稀疏度 \(\tilde O\!\bigl(n^{2-\frac1{k+1}}|S|^{\frac1{k+1}}\bigr)\) 并通过 **BMM** 难度证明其时间最优性；<br>② 对至多三点失效的连通性查询实现 **线性预处理 + 常数查询**，并可在 \(O(\log n)\) 时间回答顶点割数、连通分量数等扩展查询。 |
| **数据结构与哈希** | 14️⃣ PHast — Perfect Hashing made fast | **bucket‑placement + 小范围哈希 + 并行种子搜索**，空间 < 2 bits/key，构造加速 10 倍 | 将完美哈希的 “查询极快” 与 “构造极快” 兼得，适用于基因组、日志等大规模静态集合。 |
| **树结构搜索 & 时间标签图** | 13️⃣ Searching in trees with \(k\)-up‑modular cost functions、9️⃣ Realization of Temporally Connected Graphs Based on Degree Sequences | ① 概念 **\(k\)-up‑modular** 成本函数 → **\(O(\log\log n)\)** 近似（时间 \(k^{O(\log k)}\)）<br>② 对 **度序列** 的可实现性给出 **线性/准线性** 判别与构造 | ① 在成本函数受限而非树结构受限的情形下突破传统 NP‑hard 框架；<br>② 把“是否存在使图时间连通的标签”从原始图层面放宽到仅看 **度序列**，并提供 **O(n)**（简单图）/ **O(n+m)**（多重图） 的完整构造算法。 |
| **低秩矩阵/张量分解** | 16️⃣ Improving the Threshold for Finding Rank‑1 Matrices in a Subspace | 在子空间维数 **\(R\le (1‑o(1))mn/2\)** 时保证多项式时间找出所有 **\(s\)** 种 **rank‑1** 矩阵，且在 **\(R\ge (1+o(1))mn/\sqrt2\)** 时算法必失效 | 通过细致的代数分析提升了之前 **\(mn/4\)** 的阈值，一并暗示 **order‑4 张量分解** 可容纳约 **两倍** 的分量数。 |

---

## Ⅱ 代表性工作详述  

### 1. 图背包与邻域约束的全新视角  
**论文 1**（Knapsack on Graphs with Relaxed Neighborhood Constraints）  
- **问题设定**：在已知图 \(\mathcal G\) 上的背包问题中，以往要求每选中一个节点其邻居必须满足 **全部**（\(\mathtt{AND}\)）或 **至少一个**（\(\mathtt{OR}\)）的邻域约束。该文放宽至 **任意子集** 都可选，只是只有满足邻域条件的节点才计入利润。  
- **复杂性结果**：即使在 **无向图** 上，两种放宽形式 \(\mathtt{OR}\) 与 \(\mathtt{AND}\) 仍然 **强 NP‑complete**。  
- **参数化分析**：  
  - 按 **背包容量 \(s\)** 参数化，\(\mathtt{OR}\) 与原始 \(\mathtt{AND}\) 正好是 \(\mathsf W[2]\)‑hard；  
  - \(\mathtt{AND}\) 与原始 \(\mathtt{AND}\) 则是 \(\mathsf W[1]\)‑hard，甚至在 **\(s+d\)**（容量+利润需求）以及 **解大小 \(b\)** 上保持 \(\mathsf W[1]\)‑hard。  
- **算法贡献**：  
  - 采用 **随机颜色编码**，得到基于 **解大小 \(b\)**（或需求 \(d\)）的 **伪 FPT**（pseudo‑FPT）算法。  
  - 对 **树宽 \(\operatorname{tw}\)** 给出 **伪 FPT**（时间指数仅依赖 \(\operatorname{tw}\)），统一处理四个变体。  
  - 当所有顶点的权重与利润均为 1 时，提供 **加性 1 近似**（即最优解与算法解之差不超过 1）。  

> **科普解释**：即使把原本严格的邻居要求放宽，只要想让选中的节点真正“赚钱”，仍然会碰到和原始背包同样难的组合爆炸。研究者通过高级的“颜色编码”技巧，把问题转化为在小图中找特定结构，从而在某些参数（如树宽）固定时实现接近线性的求解。  

### 2. Dijkstra 的通用最优性再发现  
**论文 2**（Simpler Universally Optimal Dijkstra）  
- **核心概念**：“**时间戳最优堆**”（timestamp‑optimal heap）：弹出一个元素的代价与 **该元素入堆之后** 插入的其它元素数量的对数成比例。  
- **技术突破**：相较于 Haeupler et al.（FOCS ’24）需要构造高度定制的数据结构，此堆仅需满足上述简单性质，**实现与证明** 均大幅简化。  
- **理论贡献**：在任意固定图拓扑上，使用此堆的 Dijkstra 达到 **普适最优**（universal optimality），即在所有可能的权值赋值上都没有更快的算法。  

> **科普解释**：想象在 Dijkstra 中，每当我们把一个城市放进待处理队列后，其他城市的“等待时间”只和它们进入的顺序有关。只要堆的弹出代价随这段时间的增长呈对数，就可以保证无论道路权值怎么分配，算法都已经跑得最快。  

### 3. 在线随机匹配的极限竞争比  
**论文 3**（Edge‑weighted Online Stochastic Matching Under Jaillet‑Lu LP）  
- **背景**：在线随机匹配（先到的请求即时匹配）在 **边权重** 情形下的最佳竞争比长期停留在 \(1-\frac1e\)。近期两篇工作突破至 0.650。  
- **新成果**：给出 **上界 0.663** 与 **下界 0.662**，几乎锁定了该 LP 框架下的极限值。  
- **方法亮点**：  
  1. **硬实例**：构造极端输入，使任何算法的竞争比 ≤ 0.663。  
  2. **近最优通用算法**：在该实例上实现 ≥ 0.662 的竞争比，然后通过 **全局信息利用** 与 **时变匹配策略** 将该算法推广至所有实例，无需手动拼接多种策略。  
- **理论意义**：证明在 **Jaillet‑Lu LP** 限制下，再提升 0.001 以上的竞争比必须依赖更强的放松（如多选策略或更高级的 LP）。  
- **附加贡献**：扩展了 **Poisson 到原始到达模型** 的渐近等价，去掉了之前对算法近似单调性的需求。  

> **科普解释**：在“在线接单”场景里，我们只能在看到新订单时立即决定匹配对象。作者找到几乎最好的可能表现（≈ 66%），并指出若想再进一步提升，需要完全重新思考匹配的数学模型。  

### 4. 外部半流模型与大规模图 Sketch  
**论文 4**（The Case for External Graph Sketching）  
- **模型创新**：**外部半流模型**：内存仅能存 **\(O(V\!\operatorname{polylog}V)\)**，但大部分是 **块 I/O**（类似外部存储）而非直接随机访问。目标是 **空间小 + I/O 低**。  
- **通用转换**：把任何 **顶点‑基 sketch**（如邻接采样、线性映射）自动转化为 **外部半流友好** 的实现，且证明该转换在 **\(O(\log V)\)** 因子内是最优的（通过 I/O 下界）。  
- **算法套件**：在此模型下给出 **连通性、二分图性、(1+ε) MST 权重、k‑edge 连通、最小割、ε‑cut 稀疏器、最密子图密度** 等十余任务的具体外部半流算法，空间 **\(O(V \operatorname{polylog}(V,ε^{-1},k))\)**。  
- **性能对比**：多数任务在 **I/O 次数** 与 **实际运行时间** 上均优于传统 **纯 sketch** 或 **纯外存** 方法。  

> **科普解释**：普通的图流算法需要把整个图塞进内存，难以处理数十亿规模的网络。作者把“只保存核心信息（sketch）”的思路与“把数据放在硬盘上按块读取”的技术结合起来，既不占太多内存，也不频繁做慢速磁盘访问，实现了大规模图算法的实用化。  

### 5. 线性时间的多层图划分  
**论文 5**（Linear‑Time Multilevel Graph Partitioning via Edge Sparsification）  
- **挑战**：传统 **多层划分**（coarsen‑refine）虽质量高，却因每层收缩的图规模不确定导致 **超线性**；而 **单层/流式** 方法虽快，却往往牺牲划分质量。  
- **核心思路**：在每一次 **收缩** 之前对当前图进行 **边稀疏化**（保
