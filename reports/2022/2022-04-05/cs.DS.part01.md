# 2022-04-05 · cs.DS · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑04‑05  cs.DS（数据结构与算法）研究动态报告  

**数据来源**：本日 arXiv cs.DS 分类下共 8 篇论文（标题+摘要）。  
**撰写原则**：全部依据摘要原文，严格不捏造；专有名词、模型、数据集、算法名称均保留英文原文；面向非专业读者提供科普式解释。

---

## 一、热点方向概览

| 方向 | 涉及论文 | 主要关注点 |
|------|----------|------------|
| **图的膨胀（Expander）结构及其算法价值** | (2) Algorithms for the ferromagnetic Potts model on expanders；(3) Online matching games in bipartite expanders and applications；(8) Maintaining Expander Decompositions via Sparse Cuts | 利用 **lossless expander** 的强连通性来设计算法：近似计数、在线匹配、动态维护。 |
| **流式（Streaming）近似与大规模调度** | (4) Streaming Algorithms for Multitasking Scheduling with Shared Processing；(5) Streaming Approximation Scheme for Minimizing Total Completion Time…；(6) Streaming Facility Location in High Dimension via Geometric Hashing | 在 **单/双遍** 数据流模型下，提供 **近似值** 或 **近似调度**，重点在 **空间仅多项式于 log‑size**、**一次或两次遍历**即可完成。 |
| **隐私保护图算法** | (7) All‑Pairs Shortest Path Distances with Differential Privacy… | 在 **差分隐私** 框架下，显著降低全对最短路的 **加性误差**，兼顾 **近似 DP** 与 **纯 DP** 两种隐私模型。 |
| **复杂性与硬核算法局限** | (1) Almost‑Linear Planted Cliques Elude the Metropolis Process | 对 **Metropolis MCMC** 在 **Planted Clique** 问题上的失败进行更细致的证明，确认该过程在几乎所有规模的 clique 上都无法有效恢复。 |
| **组合优化的统一视角** | (2) 、(3) 、(8)  | 通过 **聚合模型**（polymer、matching games、sparse‑cut decomposition）展示 **图结构+算法设计** 的协同效应。 |

> **总体趋势**：  
> 1. **膨胀图** 正成为多类算法（近似计数、在线匹配、动态维护）的核心组合结构，研究者正努力放宽膨胀条件（如只需超立方体的膨胀）并兼顾高效实现。  
> 2. **流式模型** 继续渗透传统调度与设施选址等离线难题，关键技术从 **重要性抽样** 到 **几何哈希**，目标是“一遍或两遍”即可获得常数因子近似。  
> 3. **差分隐私** 与 **复杂性理论** 的交叉进一步深化——不仅在隐私误差上取得突破，也在证明某类 MCMC 静止于局部极值（即 “陷阱”）方面提供更完整的证据。  

---

## 二、代表性工作逐篇解读

### 1️⃣ Almost‑Linear Planted Cliques Elude the Metropolis Process  
- **研究背景**：在 Erdős‑Rényi 随机图 $G(n,1/2)$ 中植入大小 $k=\Theta(n^{\alpha})$（$\alpha\in(0,1/2)$）的完全子图（clique），信息论上只要 $k\ge (2+\varepsilon)\log n$ 就能恢复，但在多项式时间内仍缺少通用算法。  
- **核心贡献**  
  1. **完整证伪**：证明 **Metropolis**（Jerrum 1992 提出的 MCMC）在 **任何** 常数 $\alpha\in[0,1)$（即使 $\alpha<1/2$）都 **无法** 从空团（empty clique）出发恢复植入 clique。  
  2. **扩展到模拟退火（simulated tempering）**：同样失效，说明更复杂的温度切换策略也难以突破。  
  3. **回答 Jerrum 1992 年的公开问题**：此前只知道存在特殊起始状态会使算法失败，本文显示**最自然的启动状态**（空团）已足够让算法陷入局部极值。  
- **技术要点**：采用 **马尔可夫链混合时间** 分析，结合最近的 **Gamarnik & Zadik 2019** 与 **Angelini‑Fachin‑de Feo 2021** 的预测，明确在低温（高 $k$） regime 下链的 **瓶颈切割** 无法被跨越。  
- **意义**：提供了 **算法硬核性（hardness）** 的最强证据之一，提示需寻找 **全局搜索** 或 **结构化启发式**，而非单纯的 Metropolis 采样。

---

### 2️⃣ Algorithms for the Ferromagnetic Potts Model on Expanders  
- **研究对象**：**Ferromagnetic $q$‑color Potts 模型**的配分函数 $Z(G)$，其中 $G$ 为最大度 $d$ 的图；重点在 **低温**（即接近相变阈值）情况下的近似。  
- **核心成果**  
  1. **完全多项式时间近似方案（FPTAS）**：对 **$d$‑正则且满足扩张条件** 的图实现，在 **低温** 区域（远离 order‑disorder 阈值）取得常数因子误差。  
  2. **扩张条件大幅放宽**：仅需图的 **边界扩张** 与 **超立方体** 同等（比之前工作所需的强膨胀更弱）。  
  3. **技术创新**：对 **standard polymer model** 进行更细致的极值分析，结合 **极值图论** 与 **Karger 切割计数算法**，实现更紧的误差界。  
  4. **复杂性对比**：在 **#BIS‑hard** 区域（低温、一般有界度图）近似仍然困难，说明该 FPTAS 只在 **“稀疏且膨胀良好”** 的实例上可行。  
- **新增范围**：同时给出在 **Gibbs 唯一性** 区域（高温）下的 **有效算法**，覆盖 **最大已知的 $d,q$ 参数组合**。  
- **意义**：为 **统计物理模型** 在计算机科学中的近似计数提供了 **图结构 + 聚合模型** 的强大组合套路，尤其对 **网络可靠性**、**图着色** 等问题有潜在影响。

---

### 3️⃣ Online Matching Games in Bipartite Expanders and Applications  
- **问题设置**：左侧节点随时被 **“打开”**（最多 $K$ 个）并需 **即时且不可撤销地** 与右侧相邻节点匹配。图的 **$e$‑expansion**（每个不超过 $K$ 的左集合拥有至少 $e|S|$ 个邻居）是保证可行性的关键。  
- **主要发现**  
  1. **Lossless expander**（左度 $D$，$e$ 接近 $D$）提供 **多项式时间** 的对抗策略，使玩家在任意对手切换序列下仍能完成匹配。  
  2. **算法加速**：在略作修改后，策略运行时间降至 **$O(D\log N)$**（$N$ 为左侧节点数），接近线性。  
  3. **三大应用**  
     - **1‑查询位探存储**：针对**动态集合**的位探（bit‑probe）数据结构，实现仅一次查询即可回答 membership。  
     - **非自适应全动态字典**：首次提供 **几乎最优空间** 并 **非自适应访问** 的全动态集合实现。  
     - **常数深度非阻塞 $N$‑连接器**：构造 **poly$(\log N)$** 时间路径寻找算法，规模仅在 $O(\log N)$ 余量内逼近最优。  
- **技术亮点**：将 **游戏论** 与 **扩展图的组合结构** 结合，使用 **层次化的匹配策略** 与 **邻域遍历** 实现高效在线决策。  
- **意义**：把 **lossless expander** 从纯图论工具提升为 **在线算法** 与 **存储结构** 的核心支撑点，开启了“扩张图+在线游戏”在系统设计中的新视角。

---

### 4️⃣ Streaming Algorithms for Multitasking Scheduling with Shared Processing  
- **任务概述**：在 **并行机器** 上调度 **共享处理**（即多个作业可共用同一资源）的 **多任务调度** 问题，目标是逼近 **makespan（最大完工时间）**。  
- **贡献**  
  1. 提出 **首个流式近似方案**：**单遍**（one‑pass）即可估计最优 makespan 的近似值；**双遍**（two‑pass）还能直接输出近似调度。  
  2. 该方案在 **大数据** 环境下只需要 **一次或两次** 读取作业流，极大降低存储需求。  
- **方法简述**：通过 **重要性抽样** 与 **分块聚合**，在流式环境中保持一个 **紧凑的摘要**（summary），该摘要足够重建近似最优调度的关键决策点。  
- **适用范围**：可推广到其他 **共享资源调度** 场景，如云计算中的 **CPU/GPU 共享**。  

---

### 5️⃣ Streaming Approximation Scheme for Minimizing Total Completion Time on Parallel Machines Subject to Varying Processing Capacity  
- **问题背景**：机器的 **处理能力随时间变化**（例如能源供给波动），目标是 **最小化总完工时间（∑Cᵢ）**。  
- **主要成果**  
  1. 在 **流式模型** 下提供 **近似方案**：**单遍** 计算 **最优总完工时间的近似值**；**双遍** 输出具体调度。  
  2. 采用 **层次化分段** 与 **基于容量的抽样**，实现空间仅与 **$d\cdot\log\Delta$**（维度/离散级别）多项式相关。  
- **技术要点**：把 **变容量** 转化为 **等效的固定容量子问题**，并在流中维护 **每个子问题的最优局部统计**，最终合并得到全局近似。  

---

### 6️⃣ Streaming Facility Location in High Dimension via Geometric Hashing  
- **模型**：**欧氏均匀设施选址（UFL）**，输入为 $\mathbb{R}^d$ 中的客户点集合，目标是 **最小化设施开销 + 连接成本**。  
- **挑战**：**高维**（$d$ 大）且 **数据流**（插入/删除）模式下，传统的 **四叉树（quadtree）** 需要 $O(\log\Delta)$ 因子，使得近似比随维度线性增长。  
- **创新点**  
  1. **几何哈希（Geometric Hashing）**：将点映射到 **直径受限的桶**，保证 **小直径点集** 只落入少数桶。  
  2. 在 **任意顺序流** 中实现 **$O(d/\log d)$‑近似**（单遍），优于以往 $O(d\cdot\log^2\Delta)$ 的结果。  
  3. 对 **随机顺序流**，通过把流分成两半，进一步提升为 **常数因子（$O(1)$）** 近似，仅需两遍。  
  4. 更一般的 **$O(1/\epsilon)$** 近似（单遍）可在 **$O(n^{\epsilon})$** 空间（$n$ 为客户数）下实现。  
  5. 给出 **下界**：若要求 **$1.085$** 近似，则必须消耗 **指数于 $poly(d\log\Delta)$** 的空间。  
- **意义**：首次在 **高维几何流** 中摆脱了传统 **quadtree** 带来的 $\log\Delta$ 失真，为 **大规模机器学习、推荐系统** 中的设施选址提供了实用的空间‑时间折中方案。  

---

### 7️⃣ All‑Pairs Shortest Path Distances with Differential Privacy: Improved Algorithms for Bounded and Unbounded Weights  
- **问题**：在 **差分隐私** 约束下发布 **加权无向图** 所有点对最短路距离，要求 **加性误差尽可能小**。先前最好的算法误差为 $\tilde O(n)$（近似 DP 与纯 DP），对有界权值只能得到 $\tilde O(\sqrt{n})$（近似 DP）或 $\tilde O(n^{2/3})$（纯 DP）。  
- **突破**  
  1. **近似 DP**（$(\varepsilon,\delta)$‑DP）下：误差降低到 **$\tilde O(\sqrt{n})$**（任意权值）——与先前的 $\tilde O(n)$ 相比提升约 **平方根级**。  
  2. **纯 DP**（$\varepsilon$‑DP）下：误差降至 **$\tilde O(n^{2/3})$**（任意权值）。  
  3. 当 **权值有界**（合理上限）时，误差进一步提升至 **$n^{\sqrt{2}-1+o(1)}$**（近似 DP）与 **$n^{(\sqrt{17}-3)/2+o(1)}$**（纯 DP）。  
- **技术概览**：通过 **分层图压缩**、**噪声注入的敏感度分析** 与 **路径分解**，在保留 **全局拓扑信息** 的同时大幅降低每条路径的噪声放大效应。  
- **意义**：为 **交通网络、社交网络** 等需要公开全图距离信息的场景提供了 **更高实用性** 的隐私保护方案，也在理论上接近了 **差分隐私下最短路** 的误差下界。  

---

### 8️⃣ Maintaining Expander Decompositions via Sparse Cuts  
- **目标**：在 **边删除** 的动态图中实时维护 **expander decomposition**（将图划分为若干子图，每个子图都是 $\phi$‑expander，且跨簇边总量 $\tilde O(\phi m)$）。  
- **核心贡献**  
  1. 将 **“反复删去 $\phi$‑稀疏切割”** 的元算法 **高效实现**
