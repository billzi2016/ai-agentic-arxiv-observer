# 2026-05-07 · cs.DS · Part 1/1

> 论文数：13 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑07 **cs.DS（数据结构）** 当日研究动态报告  

**报告撰写原则**  
- 完全依据摘要内容，杜绝任何未出现的推断或补充。  
- 所有模型、算法、数据集、问题名称均保留原英文写法。  
- 采用层次化结构：**热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势**，并在每一节中对每篇论文的核心贡献、技术要点、适用场景以及实验或理论价值作细致阐释。  
- 兼顾学术专家与非专业读者的阅读需求，提供适度科普解释，使概念易于理解。  

---

## 一、热点方向概览  

| 方向 | 关注点 | 涉及论文（编号） |
|------|--------|-------------------|
| **1. 数据压缩 / Coreset 研究** | 在大规模机器学习模型中，以极小空间近似保留关键算子（如 Attention）的行为。 | 1 |
| **2. 随机与在线算法的鲁棒性** | 通过预测、学习增强或在线决策框架提升传统在线/近似算法的性能上界与下界。 | 2、5、13 |
| **3. 参数化复杂度 & 结构化分解** | 引入更细粒度的图结构参数（如 bilateral treewidth）以实现 QBF 等 PSPACE‑complete 问题的 FPT 求解；探讨算法阈值、相位转移。 | 2、6、8、13 |
| **4. 动态与增删图数据结构** | 只删边/顶点的场景下，实现更快的查询与更新（如 tree‑sum、subtree‑sum）。 | 9 |
| **5. 组合优化 + LP / 近似算法** | 通过新颖的整数/线性规划模型、列生成、加速投影梯度等技术，提升网络设计、覆盖、聚类等 NP‑hard 问题的近似比或求解速度。 | 4、7、10、11、12 |
| **6. 离散最优传输与采样算法的收敛分析** | 将连续 Wasserstein 框架离散化，提供 simulated annealing 在离散状态空间的显式收敛界。 | 3 |
| **7. 组合概率模型估计** | 使用列生成结合 DP 子例程，高效估计高维离散选择模型（单/多次购买）。 | 12 |
| **8. 低维对称性在算法分析中的利用** | 通过对称模型的投影降低维度，得到更紧的理论界（如在 Ising / Potts 模型中的 annealed Glauber dynamics）。 | 3 |

---

## 二、代表性工作详解  

### 1. Nearly Optimal Attention Coresets【1】  
- **核心问题**：在 Transformer 等注意力模型中，`Attn(q,K,V)` 需要对全部键‑值对做矩阵乘法，成本随维度 \(d\) 与序列长度呈线性增长。  
- **主要贡献**：证明在 **unit‑norm** 键和值的前提下，存在大小仅为  
  \[
  O\!\bigl(\sqrt{d}\,e^{\,\rho+o(\rho)}/\varepsilon\bigr)
  \]  
  的子集 \((K',V')\)（即 **coreset**），能够保证对所有 \(\|q\|\le\rho\) 的查询  
  \[
  \bigl\|\operatorname{Attn}(q,K,V)-\operatorname{Attn}(q,K',V')\bigr\|\le\varepsilon .
  \]  
- **理论意义**：该上界几乎匹配下界 \(\Omega(\sqrt{d}\,e^{\rho}/\varepsilon)\)，在已知结果中已是 **近似最优**。  
- **潜在应用**：在需要 **低内存、低延迟** 的边缘推理或大模型压缩场景，可通过预先计算并存储 coreset 来近似完整注意力。

### 2. Algorithmic Phase Transition for Large Independent Sets in Dense Hypergraphs【2】  
- **研究对象**：在 **稠密** 随机 \(r\)-uniform 超图（包括标准 Erdős‑Rényi 图）中寻找最大独立集。  
- **两大模型**  
  1. **普通稠密超图**：目标是最大化独立集规模。  
  2. **\(\gamma\)-balanced \(r\)-partite 超图**：每个分部 \(V_i\) 中的顶点比例必须遵守向量 \(\gamma\)。  
- **算法成果**：设计 **在线**（不需要全局信息）算法，分别取得  
  - 近似因子 \(r^{1/(r-1)}\)（普通模型）  
  - 近似因子 \((\max_i \gamma_i)^{-1/(r-1)}\)（平衡模型）  
- **下界匹配**：证明不存在更好的在线算法，上述因子是 **算法可达的极限**。  
- **意义**：首次在 **稠密** 超图中从在线视角刻画了 **sharp algorithmic threshold**，填补了 LDP 框架在稠密模型失效的空白。

### 3. Discrete Optimal Transport: Rapid Convergence of Simulated Annealing Algorithms【3】  
- **技术框架**：基于 **Maas（2011）** 提出的离散 Wasserstein 度量，作者构造 **离散 Wasserstein‑2** 与 **离散 action** 概念。  
- **理论贡献**：对 **模拟退火**（simulated annealing）给出 **非渐近** 收敛上界：  
  \[
  \mathrm{KL}\bigl(\text{output}\,\|\,\pi\bigr) \le \text{（离散action）}
  \]  
  其中 \(\pi\) 为目标分布。  
- **两个具体模型**  
  - **Mean‑field Ising**：单点 Glauber 动作在任意逆温 \(\beta\) 下，以 \(\varepsilon\) 精度收敛的步数为 \(O\!\bigl(n^5\beta^2/\varepsilon\bigr)\)。  
  - **Mean‑field \(q\)-state Potts**：\((q-1)\)-块 Glauber 动作在 \(\beta\ge q/2\)（无序相已失稳）下，以**多项式**步数收敛。  
- **关键技术**：利用模型 **对称性** 将高维马尔可夫链投影到低维子空间，从而得到离散 action 的多项式上界。  
- **影响**：为离散系统的 **快速采样**（统计物理、组合计数）提供了理论保障，也为后续离散 Wasserstein 理论的推广奠定基础。

### 4. Label Correcting Algorithms for the Multiobjective Temporal Shortest Path Problem【4】  
- **问题定义**：在 **离散时间** 的有向时序图 \(G=(V,R)\) 中，考虑 **\(p\) 个目标**（例如时间、费用、风险），要求为每个终点 \(v\) 输出 **所有非支配路径** 及相应路径本身。  
- **挑战**：之前的 **label‑setting** 方法依赖 **单调性 (monotonicity)** 与 **等序性 (isotonicity)**。若这些性质不满足，零时长循环可能被无限次遍历，导致算法失效。  
- **新方案**：引入 **最长路径长度上限 \(K\)** 的约束，提出 **label‑correcting**（而非设置）框架，并给出若干 **充分条件**，在这些条件下即使不设 \(K\) 也能完整捕获所有非支配解。  
- **意义**：扩展了 **多目标时序路径** 求解的适用范围，为实际网络（如交通、通信）中 **非单调成本** 的情形提供了可实现的算法思路。

### 5. The Pareto Frontier of Randomized Learning‑Augmented Online Bidding【5】  
- **背景**：在线竞价（online bidding）是资源分配、层次聚类等场景的核心模型。**学习增强** (learning‑augmented) 指在算法中加入预测器（oracle）的信息。  
- **核心概念**：**bidding function**——一种抽象化工具，用来统一 **随机化策略** 与 **预测利用** 的设计与分析。  
- **理论结果**：给出 **一致性 \(C\)**（当预测正确时的竞争比）随 **鲁棒性 \(R\)**（对最坏情况的保护）的 **上/下界**，并在 \(R\ge 2.885\) 时二者完全吻合，闭合了前人留下的差距。  
- **实验验证**：将该随机化竞标策略用于 **增量中位数 (incremental median)** 任务，展示了在实际 **聚类** 场景下的有效性。  

### 6. Bilateral Treewidth for QBF: Where Strategies and Resolution Meet【6】  
- **问题**：量化布尔公式（QBF）在 **常规树宽 (treewidth)** 为常数时仍是 **PSPACE‑complete**。原因在于树宽未捕获 **量词顺序** 与 **存在/全称变量区分**。  
- **创新参数**：**bilateral treewidth** —— 同时考虑 **策略树**（existential玩家的策略）与 **Q‑resolution**（分辨子句）的分解结构，比以往的 **prefix‑sensitive treewidth** 更强。  
- **主结果**：在给定 **bilateral treewidth** 的分解的前提下，QBF 评估 **固定参数可 tractable (FPT)**。  
- **意义**：为 **高层次逻辑求解** 提供了统一的结构化视角，弥合了 **strategy‑based** 与 **resolution‑based** 两大传统分支。

### 7. Designing Capacitated Subnetworks for Shortest Path Routing【7】  
- **任务**：在网络流量低谷时 **关闭部分链路**（节能）而仍需保证 **最短路** 能够满足所有需求。  
- **难点**：最短路 **随网络拓扑动态变化**，故传统的 “先路由后关闭” 或 “关闭后保持原路由” 方法均不适用于 **容量约束** 场景。  
- **方法**：构建 **完整的整数线性规划 (ILP)**，在模型中用 **列生成** 动态维护 **随网络变化的最短路径**；再加入 **强化约束** 提升求解速度。  
- **实验**：对 **小规模实际实例** 求得 **全局最优**，并与三种简化方案（固定路由、容量忽略、TOCA）进行对比：  
  - 最简单的 “先路由后关闭” 已非常接近全局最优。  
  - **TOCA（Traffic‑Oblivious Capacitated Algorithm）** 在多需求情形下表现最佳且实现容易。  

### 8. On the Parameterized Approximability of (Mergeable) Sum of Radii Clustering【8】  
- **问题定义**：在给定度量空间上放置 **\(k\) 个球** 覆盖全部点，使 **球半径之和** 最小（\(k\)-MSR）。  
- **硬度结果**：  
  - **\(W[2]\)-hard**（以 \(k\) 为参数），表明不太可能在 **FPT** 时间内得到精确解。  
  - 排除 **EPAS**（\((1+\epsilon)\) 近似 FPT）除非 \(W[2]=FPT\)。  
  - 在 **ETH** 假设下，进一步排除 **\(f(k,\epsilon)n^{o(k)}\)** 时间的 EPAS。  
- **算法进展**（在 **mergeable constraints** 框架下）：  
  - 提供 **\((8/3+\epsilon)\)-近似 FPT**，改善了此前的 \((4+\epsilon)\)。  
  - 若拥有合适的 **assignment subroutine**，可实现 **\((2+\epsilon)\)-近似**，与无约束情形的最佳已知界持平。  
- **扩展**：该结果直接带来对 **公平、 多样性、 私有聚类** 等特定约束的 **\((2+\epsilon)\) FPT 近似**。  

### 9. Fast Decremental Tree Sums in Forests【9】  
- **模型**：维护 **加权森林**，支持 **仅删除** 边、顶点权重修改以及两类查询：  
  1. **tree‑sum**：返回某连通分量所有顶点权重之和。  
  2. **subtree‑sum**：根树已定，查询某节点子树的权重和。  
- **tree‑sum 结果**：  
  - 预处理 \(O(n)\)。  
  - 单次操作时间降低至 **\(O(\log^{*} n)\)**（极慢增长函数），基于 **micro‑macro 树分解**。  
  - 若所有权重固定为 1（即 **无权**），可实现 **常数时间 \(O(1)\)**。  
  - 进一步给出 **普适最优 (universally optimal)** 算法：在 **group model** 下，总运行时间等于 **\(\mathrm{OPT}(F,m)\)**——即最优算法在最坏实例必须执行的加减权次数。  
- **subtree‑sum**：提供了若干 **紧致上下界**（详见全文），覆盖不同的查询/更新组合。  
- **意义**：突破了传统 **top‑tree**／**link‑cut tree** 的 \(O(\log n)\) 框架，为 **仅删除** 场景（如 **故障恢复、网络收敛**）提供更高效的基础数据结构。

### 10. Polylogarithmic Approximation for Covering and Connecting Multi‑Interface Networks【10】  
- **模型**：每个无线设备可激活若干 **接口 (interface)**；两设备若共享至少一个激活接口即可通信。  
- **两个核心任务**  
  1. **Coverage**：所有预定义的潜在连接必须被激活（等价于 **Set‑Cover**）。  
  2. **Connectivity**：指定终端集合必须在激活子网络中连通。  
- **算法**：  
  - 将两问题统一为 **ILP**，随后进行 **LP 松弛 + 随机化取整**。  
  - **Coverage** 获得 **\(O(\log m)\)** 近似（\(m\) 为边数），该比率是 **紧的**（因为问题等价于 Set‑Cover）。  
  - 若仅关注 **接口数 \(k\)**，可进一步得到 **\(k\)** 近似。  
  - **Connectivity** 通过加入 **cut 约束** 进一步确保连通性，得到 **\(O(\log^{2} m)\)** 近似——是首个非平凡近似结果。  
- **实践意义**：在 **物联网、动态频谱共享** 等多接口网络的部署与能耗管理中，可直接使用该算法获得理论上可证明的成本上界。

### 11. Accelerated Relax‑and‑Round for Concave Coverage Problems【11】  
- **目标**：最大化 **凹形奖励函数**（如 \(\varphi(x)=\log(1+x)\)）下的覆盖问题，属于 **Maximum Coverage** 的广义形式。  
- **技术创新**  
  1. **LP 步骤替换**：使用 **投影加速梯度（Accelerated
