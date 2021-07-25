# 2021-07-22 · cs.DS · Part 1/1

> 论文数：6 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑07‑22 cs.DS 每日研究动态报告**  

---

## 一、当天热点研究方向概览  

| 方向 | 代表论文 | 关键技术/概念 |
|------|----------|--------------|
| **鲁棒统计学习与因果结构发现** | “Learning Sparse Fixed‑Structure Gaussian Bayesian Networks” | 节点式最小二乘、批量平均（BatchAvgLeastSquares）、Cauchy 中位数估计（CauchyEst / CauchyEstTree），总变分误差下的样本复杂度上界。 |
| **组合优化——新范数的路径问题** | “The Traveling Firefighter Problem” | $L_p$‑TSP（以 Minkowski $p$‑范数衡量访问时间），特别是 $p=2$（TFP），通过多段 TSP (segmented‑TSP) 的近似保持归约；全范数 TSP 的不可近似界改进。 |
| **在线决策‑随机竞争比** | “The Stationary Prophet Inequality Problem” | 连续‑无限时域的 Prophet Inequality，Poisson 到达模型，定价策略实现 $1/2$ 离线最优（最优下界）以及超过 $1-1/e$ 的在线竞争比。 |
| **大规模张量分解的随机数值线性代数** | “Fast Low‑Rank Tensor Decomposition by Ridge Leverage Score Sampling” | Tucker 分解、交替最小二乘 (ALS) 中的核心张量更新，使用 ridge leverage scores（亦可用经典 leverage scores）实现子线性时间近似。 |
| **图同构复杂度的参数化算法** | “Testing isomorphism of chordal graphs of bounded leafage is fixed‑parameter tractable” | 叶枝数（leafage）作为参数，使弦图同构问题进入 FPT；并给出高阶超图（order‑$k$）自动群的 FPT 求解框架。 |
| **在线广告分配的预算无关算法** | “Towards a Practical, Budget‑Oblivious Algorithm for the Adwords Problem under Small Bids” | 将 Ranking（在线二分匹配的最优算法）扩展到 Small‑Bid 场景，实现预算无关（budget‑oblivious）的近似最优算法；核心假设为 No‑Surpassing Property。 |

**总体趋势**  
1. **从理论最优走向鲁棒、可扩展**：在贝叶斯网络、张量分解等传统统计学习任务上，作者们不仅追求样本复杂度的最优性，还专门设计了对噪声/模型误设稳健的算法（如 CauchyEst、BatchAvgLeastSquares、近似 ridge leverage sampling）。  
2. **复合目标的组合优化**：通过引入 $L_p$‑范数或全范数的访问时间度量，使经典的 TSP、TRP 问题与实际任务（如消防员响应、实时服务）更贴合，并在此基础上给出更细致的近似或不可近似界。  
3. **在线/随机竞争比的极限突破**：在 Prophet Inequality 与 Adwords 两大在线决策模型中，研究者均成功地突破了长期被视为 “天花板” 的 $1-1/e$ 竞争比，表明在特定随机模型（Poisson、Small‑Bid）下可以取得更好保证。  
4. **参数化复杂度的细化**：对图同构这一经典难题，引入结构化参数（leafage）实现了 FPT 算法，暗示以图的几何/树形特征为切入点是化解 GI 难度的可行路线。  
5. **随机投影与抽样技术的跨域渗透**：从矩阵到张量，再到图同构的高阶超图，leverage‑score‑based 抽样正快速成为降低计算瓶颈的共通工具。

---

## 二、代表性工作深度解读  

### 1. 鲁棒学习 Fixed‑Structure Gaussian Bayesian Networks  
- **研究对象**：线性高斯结构方程模型（Gaussian Bayesian Network），目标是学习 **已经固定的** 有向无环图（DAG）结构的参数，使得生成的模型在 **总变分距离（total variation distance）** 上与真实分布的误差受限。  
- **主要算法与理论**  
  - **LeastSquares**：对每个节点执行普通的最小二乘回归。作者证明其样本复杂度与已知下界几乎匹配，即 **near‑optimal**。  
  - **BatchAvgLeastSquares**：将训练数据分成若干批次，对每批执行 LeastSquares，再取 **平均**。此设计允许在 **批大小** 与 **批次数** 之间灵活调节，从而在不同噪声水平下取得更好表现。理论上也保持 near‑optimal 样本复杂度。  
  - **CauchyEst** 与 **CauchyEstTree**：在每个节点上对多个批次的线性系统解取 **中位数**（Cauchy 中位数），对 **多叉树（polytrees）** 特化为 CauchyEstTree。该方法对 **异常值（contamination）** 与 **DAG 结构误设** 更为稳健，仍然保持近乎最优的样本需求。  
- **实验结论**：在理想（无噪声）条件下，普通 LeastSquares 最快；但在 **数据被污染** 或 **结构不匹配** 时，CauchyEst 系列显著优于 LeastSquares，而 BatchAvgLeastSquares 在批次控制恰当时也能得到提升。  
- **意义**：提供了一套在 **理想/非理想** 环境下均可切换的学习工具，推动了因果结构学习向 **鲁棒性** 的方向发展。

### 2. 组合优化新范式：$L_p$‑Traveling Salesman 与 Traveling Firefighter  
- **新模型定义**：给定起点、若干目的地以及距离矩阵，旅行者以单位速度移动。对每个目的地记录 **访问时间**，形成向量 $\mathbf{t}$. 目标是最小化 **Minkowski $p$‑范数** $\|\mathbf{t}\|_p$，即  
  \[
  \|\mathbf{t}\|_p = \big( \sum_i t_i^p \big)^{1/p}.
  \]  
  - $p=\infty$ → 传统的 **路径 TSP**（最小化最长等待时间）。  
  - $p=1$ → **Traveling Repairman Problem (TRP)**（最小化总等待时间）。  
  - $p=2$ → **Traveling Firefighter Problem (TFP)**，延迟成本随时间 **二次增长**，对应消防员出勤场景。  
- **理论贡献**  
  - 首次给出 **近似保持多项式时间归约**：$L_p$‑TSP $\rightarrow$ 已有的 **segmented‑TSP**（Sitters ’14），从而可以把已有的近似算法直接搬用到 $L_p$‑TSP。  
  - 对 **全范数 TSP**（即在同一路线上同时对任意 $p$ 优化）给出 **改进的可近似/不可近似界**，尤其在度量空间（metric spaces）中提升了此前的理论极限。  
- **实际意义**：在许多现场响应、物流配送等实际应用里，延迟的损失往往不是线性的，而是二次甚至更高次的。TFP 为这类 **“成本随时间加速增长”** 的情形提供了理论依据与近似算法框架。

### 3. Stationary Prophet Inequality：无限时域的竞争比提升  
- **模型设定**：  
  - **商品**（copies of a good）和 **买家** 按独立的 **泊松点过程** 随机到达。  
  - 商品在到达后若未被出售，则在下一次到达前 **死亡**（perish）。  
  - 买家只接受 **一次性报价**（take‑it‑or‑leave‑it）。  
  - 目标：**最大化长期平均收入**（时间平均利润）。  
- **主要结果**  
  1. **定价策略**（price‑based policies）能实现 **$1/2$** 的离线最优（offline optimal）近似，这一比值是**信息论上不可超越的下界**（即最优）。  
  2. 同一策略还能取得 **优于 $(1-1/e)$** 的在线竞争比，明确击破了在线算法经典的 **$1-1/e$** 极限。  
- **技术要点**：利用泊松过程的记忆无关性，将无限时域转化为**平稳的马尔科夫链**分析；设计的价格阈值基于商品到达率与买家到达率的比例。  
- **影响**：在 **持续性市场**、**云计算资源分配** 等需要长期收益最大化的场景，提供了 *“在没有完整未来信息的情况下，也能做到理论上最佳的一半”* 的保证。

### 4. Fast Low‑Rank Tensor Decomposition via Ridge Leverage Score Sampling  
- **背景**：Tucker 分解是一种将高维张量（多维数组）表示为 **核心张量 × 因子矩阵** 的低秩近似，广泛用于信号处理、推荐系统、计算化学等。传统的 **交替最小二乘（ALS）** 在每轮迭代需解 **核张量的 ridge 回归**，其设计矩阵为 **Kronecker 乘积**，导致 **$O(N)$**（$N$ 为张量元素数）的计算瓶颈。  
- **核心技术**  
  - 引入 **ridge leverage scores**（即对正则化后线性回归的影响度量），对设计矩阵进行 **重要性抽样**，构造一个 **sketched**（压缩）回归问题。  
  - 证明只要抽样后得到的 **$(1+\varepsilon)$‑近似** 解，整体 ALS 收敛质量不受影响。  
  - 更进一步，**经典 leverage scores** 已足以近似 ridge leverage scores，从而可以 **利用 Kronecker 结构** 直接在 $O(\text{rank}^k \, \text{poly}(1/\varepsilon))$ 时间内完成抽样与求解，明显 sublinear 于原始张量大小。  
  - 对 **缺失条目**（missing entries）情形，给出 **行删减后的上界**，保证抽样仍然有效。  
- **实验**：在合成数据和真实数据（如网络流量、图像序列）上，对比传统 ALS，呈现 **数十倍至百倍的速度提升**，且恢复误差仅在 $1\%$ 以内。  
- **意义**：为大规模张量分析提供了 **随机化数值线性代数** 的实用工具，尤其适合 **稀疏/缺失** 场景，使得 **Tucker 分解可以在“几乎看不见全部数据”** 的情况下快速完成。

### 5. 弦图同构的叶枝数参数化算法  
- **问题回顾**：**图同构**（Graph Isomorphism, GI）是判定两图是否通过顶点重命名即可等价的经典问题。已知在 **弦图**（Chordal Graph）上 GI 与一般图的难度等价。  
- **新概念 – Leafage**：每个弦图都可以作为某棵 **表示树（representing tree）** 中若干子树的交集图。**leafage** 定义为此树的**最小叶子数**。直观上，leafage 越小，图的树形结构越“紧凑”。  
- **主要贡献**  
  - 证明 **以 leafage 为参数** 的弦图同构问题属于 **固定参数可判定（FPT）**，即存在 $f(\ell) \cdot n^{O(1)}$ 的算法，其中 $\ell$ 为 leafage，$n$ 为顶点数。  
  - 在证明过程中，引入 **高阶超图（order‑$k$ hypergraph）同构** 的子问题，并展示 **当 $k$、每个颜色类大小 $b$ 为常数** 时，求其 **自动群（automorphism group）** 同样是 FPT。  
- **技术要点**：通过 **树分解** 与 **颜色类编码** 将弦图映射到受限的超图结构，再利用 **组论中的 Weisfeiler‑Lehman 加色**（WL 加色）等工具在参数空间内进行高效搜索。  
- **影响与前景**：此结果为 **从结构参数**（而非图大小）入手突破 GI 难度提供了范例，未来可能推广到其他 **图类的结构参数**（如树宽度、路径宽度）上。

### 6. 预算无关的 Small‑Bid Adwords 算法探索  
- **背景**：Adwords（关键词广告）问题是 **在线双向匹配（Online Bipartite Matching, OBM）** 的扩展。经典 **MSVV** 需要事先知道每个广告主的 **预算**，而 **Ranking**（Karp‑Vazirani‑Vazirani, 1990）在 **无预算** 情形下达到 $1-1/e$ 近似。  
- **研究目标**：在 **Small** 场景（每个出价 $\ll$ 相应广告主预算）下，构造 **预算无关（budget‑oblivious）** 的近似最优算法，使得系统可以在 **自动出价平台** 中直接使用，无需实时查询预算信息。  
- **主要成果**  
  - 对 **Single‑Valued**（广告主只出一种出价）情况，成功设计出 **optimal, budget‑oblivious** 算法，理论上与已知最优匹配率持平。  
  - 试图把同样思路推广到 **Small**（多种小出价）时，遇到 **No‑Surpassing Property**（不存在某种“超越”现象的假设）在理论上无法保证。作者把该假设形式化为 **必要且充分** 的条件，并在此基础上完成算法的描述。  
  - **实验**：在随机生成的实例上，**No‑Surpassing Property** 失效的比例 < 2%，且 **Single‑Valued** 与 **Small** 两种算法的实际收益与 MSVV 基本持平。  
- **实际意义**：若进一步验证 **No‑Surpassing Property** 在真实广告流量中同样罕见，则
