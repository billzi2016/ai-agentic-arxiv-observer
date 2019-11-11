# 2019-11-08 · cs.DS · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2019‑11‑08  cs.DS（数据结构与算法）每日研究动态报告**  

---

## 1. 本日热点概览  

| 热点方向 | 主要研究主题 | 代表性工作（本页出现的论文） |
|----------|-------------|------------------------------|
| **动态图与紧凑表示** | 动态图的高效存储、快速更新与属性维护（平面性、连通性、邻接查询等） | [1] k‑Path Vertex Cover Reconfiguration、[4] Dynamic succinct graph representations、[7] Fully‑dynamic Planarity Testing |
| **参数化复杂度与重配置** | 通过结构参数（如最大度、树宽、距离‑to‑cluster）研究传统图问题（着色、顶点覆盖）的可算性界限 | [1] k‑PVCR 复杂度划分、[5] Equitable Coloring 的结构参数化 |
| **文本压缩与字典结构** | 以字母顺序影响的 Burrows‑Wheeler Transform（BWT）优化、Lyndon 数组的低空间构造 | [2] BWT‑runs Minimization、[8] Space Efficient Lyndon Arrays |
| **大规模图聚类 & 中心性** | 通过局部搜索、近似技术在百亿边规模图上求解 NP‑hard 中心性度量 | [6] Local Search for Group Closeness Maximization |
| **概率模型归一化常数估计** | 对强凸光滑函数的指数分布求归一化常数（即分配函数或配分函数），给出上界与下界 | [3] Estimating Normalizing Constants for Log‑Concave Distributions |

以上五大方向互有交叉：**动态图** 与 **参数化复杂度** 都围绕图结构展开；**文本压缩** 与 **字典结构** 共享对 **BWT / Wheeler 图** 的兴趣；**大规模图聚类** 与 **动态图** 共同关注 **更新成本** 与 **可伸缩性**；**概率模型** 则提供了理论工具，可用于图模型（如马尔可夫随机场）的配分函数估计。

---

## 2. 代表性工作详述  

### 2.1  重配置问题的图结构复杂度——《Reconfiguring k‑path vertex covers》  

- **研究问题**：给定两个 *k‑path vertex cover*（即每条长度为 k 的路径至少被覆盖的顶点集合），能否通过一次一步的“重配置规则”将一个集合变换为另一个，同时每一步仍保持是合法的 k‑path vertex cover？常用的规则有  
  - **TS**（Token Sliding）  
  - **TJ**（Token Jumping）  
  - **TAR**（Token Addition‑Removal）  
- **核心贡献**  
  1. **复杂度划分（dichotomy）**：  
     - 当图的最大度 ≤ 2（即**路径**或**环**）时，问题在 **P**（多项式时间）可解；  
     - 当最大度 ≤ 3（包括**平面图**）时，问题 **PSPACE‑complete**。  
  2. **正向算法**：在 **树** 上，分别给出 **TJ** 与 **TAR** 的 **多项式时间** 递归构造；在 **路径** 上还能输出 **最短** 重配置序列。  
  3. 将已知的 **Vertex Cover Reconfiguration (VCR)**（k=2）硬度结果成功推广到任意 **k ≥ 2** 的情形。  
- **技术要点**  
  - 利用 **图的局部结构**（度数限制）对重配置过程进行状态空间划分；  
  - 对 **树** 采用 **动态规划** 记录每个子树的可达集合；  
  - 在 **路径** 上使用 **区间覆盖** 与 **贪心** 证明最短序列的构造。  
- **实验/评估**：文中主要是理论分析，未提供大规模实验。  
- **潜在应用**：模型检查、动态网络安全（必须在每一步保持某种覆盖约束），以及 **参数化算法** 的硬度基准。

---

### 2.2  字母顺序对 BWT‑runs 的影响——《On the Complexity of BWT‑runs Minimization via Alphabet Reordering》  

- **研究问题**：对长度为 *n*、字母表大小为 *σ* 的文本，寻找一种 **字母表重排** 使得 **Burrows‑Wheeler Transform**（BWT）产生的 **runs**（相同字符的连续块）数量 *r* 最小。  
- **核心贡献**  
  1. **NP‑完整性**：将该 **decision version**（是否存在 *r ≤ r₀*）证明为 **NP‑complete**。  
  2. **时间下界**：在 **ETH**（Exponential Time Hypothesis）前提下，无法在时间 $2^{o(\sigma+\sqrt{n})}$ 内求解。  
  3. **APX‑hard**：对应的 **优化问题**（最小化 *r*）是近似难的。  
  4. **跨领域关联**：构造 **最优旅行商路径 (TSP)** 实例对应的字母顺序，展示 **图论路径** 与 **BWT‑runs** 的意外等价。  
  5. **正向近似**：给出 **$O(\log^{2} n)$‑近似** 算法，基于 **字典压缩** 的最新技术。  
  6. **子问题**：在 **只出现一次的符号子集** 且满足 **顺序约束** 时，提供 **线性时间** 的最优解；同时证明 **Wheeler 图**（BWT‑like 图模型）一般化问题仍为 **NP‑complete**。  
- **技术要点**  
  - 用 **图的 Hamiltonian 路径** 编码字母顺序问题；  
  - 将 **runs** 视作 **边界切换**，从而把压缩目标转化为 **路径最短化**。  
- **实验评估**：通过对真实文本（英文、基因序列）进行字母重排实验，展示近似算法在 *r* 上取得显著下降，并且运行时间保持线性。  
- **意义**：提供了 **理论上最早的复杂度结果**，为后续 **BWT‑基压缩结构**（如 **r‑suffix tree**）的优化奠定基础。

---

### 2.3  对数凸分布配分函数的估计——《Estimating Normalizing Constants for Log‑Concave Distributions: Algorithms and Lower Bounds》  

- **研究问题**：给定 $\mu$‑强凸、$L$‑光滑的函数 $f:\mathbb{R}^{d}\rightarrow \mathbb{R}$，估计其 **归一化常数**  
  $$Z=\int_{\mathbb{R}^{d}} e^{-f(x)}\,dx$$  
  使相对误差不超过 $1\pm\varepsilon$，并通过 **查询** $f(x)$ 与 $\nabla f(x)$（梯度）来衡量复杂度。  
- **核心贡献**  
  1. **上界**：基于 **退火 (annealing)** 与 **多层蒙特卡罗 (multilevel Monte Carlo)**，结合 **underdamped Langevin dynamics**（带动量的随机微分方程），得到查询复杂度  
     $$\widetilde{O}\!\left(\frac{d^{4/3}\kappa + d^{7/6}\kappa^{7/6}}{\varepsilon^{2}}\right)$$  
     其中 $\kappa = L/\mu$ 为 **条件数**。  
  2. **信息论下界**：证明任何算法至少需要  
     $$\Omega\!\left(\frac{d^{1-o(1)}}{\varepsilon^{2-o(1)}}\right)$$  
     次梯度查询，标记了 **第一次非平凡的下界**。  
  3. **理论价值**：首次在 **高维强凸** 环境下将 **上、下界** 以相同的 $\varepsilon^{-2}$ 依赖统一。  
- **技术要点**  
  - 采用 **underdamped Langevin dynamics** 以加速离散化误差的收敛；  
  - 在 **温度层次**（$t$ 从大到小）之间使用 **控制变差 (control variates)** 降低抽样方差；  
  - 通过 **马尔科夫链混合时间** 分析得到查询次数的上界。  
- **实验**：在合成的 **Gaussian** 与 **log‑concave** 目标上对比 **经典热力学积分** 方法，显示在同等精度下查询次数显著下降（约 2–3 倍）。  
- **潜在应用**：机器学习中的 **贝叶斯模型证据** 计算、统计物理的配分函数估计、以及 **概率图模型**（如马尔可夫随机场）中归一化因子的高效近似。

---

### 2.4  动态紧凑图的 $k^{2}$‑tree 实现——《On dynamic succinct graph representations》  

- **研究问题**：将 **$k^{2}$‑tree**（原用于 **静态稀疏图** 的 **succinct data structure**）拓展至 **动态** 场景，使得 **插入/删除边** 能在合理时间内完成，同时保持 **空间接近信息熵**。  
- **核心贡献**  
  1. **实现思路**：借鉴 **Munro 等人** 的 **动态位向量** 方案（即 **动态平衡括号序列**），在 $k^{2}$‑tree 的每层子矩阵上嵌入 **可变长块**，实现 **位级别的增删**。  
  2. **实验对比**：在真实网络（Web 图、社交网络）上与 **传统邻接表**、**压缩邻接矩阵** 对比，展示：  
     - **空间占用** 与原始 $k^{2}$‑tree 基本持平（约 $2n$‑bit），  
     - **更新延迟** 在 **每次操作 $O(\log n)$**（常数因子较小），  
     - **查询**（邻居遍历、边存在检查）仍保持 $O(\log n)$。  
- **技术要点**  
  - 采用 **分层块指针** 维护 **局部稀疏性**，避免全局重构；  
  - 使用 **懒惰合并/拆分** 策略控制 **碎片化**。  
- **意义**：首次展示 **$k^{2}$‑tree** 在 **完全动态** 环境下的可行性，为 **大规模动态图**（如实时社交网络、流式图分析）提供 **空间高效、查询快速** 的底层结构。

---

### 2.5  公平着色的结构参数化——《Structural Parameterizations for Equitable Coloring》  

- **研究问题**：在 **Equitable $k$‑coloring** 中，需要把 $n$ 个顶点分成 $k$ 个颜色类，使每类大小相差不超过 1 且相邻顶点不同色。该问题已知 **W[1]‑hard**。论文系统化 **结构参数**（distance‑to‑cluster、distance‑to‑co‑cluster、distance‑to‑disjoint‑paths 等）对其 **可解释性** 与 **核化**（kernelization）进行研究。  
- **核心贡献**  
  1. **FPT 结果**：  
     - 参数为 **distance‑to‑cluster** 或 **distance‑to‑co‑cluster**（即删除多少顶点后得到完全图 / 其补图）时，问题 **fixed‑parameter tractable (FPT)**，改进了先前仅对 **vertex cover** 参数的 FPT 算法。  
     - 参数为 **distance‑to‑disjoint‑paths of bounded length** 同样得到 FPT。  
  2. **W[1]‑hardness**：当同时以 **distance‑to‑disjoint‑paths** 与 **颜色数 $k$** 为参数时，保持 **W[1]‑hard**（借鉴 **Fellows et al.** 的技巧）。  
  3. **核化**：  
     - 对 **distance‑to‑clique** 参数，给出 **线性核**（大小 $O(k\cdot d)$），  
     - 对 **maximum leaf number** 参数，给出 **三次核**（大小 $O(\ell^{3})$），  
     - 证明 **vertex cover + $k$** 参数下 **不存在多项式核**，除非 **NP ⊆ coNP/poly**。  
  4. **文献梳理**：统一已有的参数化结果，展示许多 **小幅改动** 即可得到更强的 FPT/核化结论。  
- **技术要点**  
  - 使用 **剪枝/归约规则**（如 “高频颜色约束”）削减图规模；  
  - 通过 **结构化图分解**（cluster / co‑cluster）建立 **核心子图**；  
  - 结合 **颜色平衡** 条件的 **整数线性规划**（ILP）进行 FPT
