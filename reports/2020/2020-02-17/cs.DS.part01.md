# 2020-02-17 · cs.DS · Part 1/1

> 论文数：12 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑02‑17  cs.DS 研究动态报告**  

---

## 一、引言  

2 月 17 日，数据结构与算法（**cs.DS**）方向共收录 12 篇技术报告。整体来看，**理论算法的可实现性、容错/多阶段优化以及空间/时间极致效率**是本次稿件的核心关键词。研究范围横跨 **公平聚类、字符串模式匹配、图距离预处理、图同构、最小割以及谱图构造**，并且几乎全部提供了 **新颖的算法框架或完善的实验验证**，显示出该社区正从“纯理论”向“理论+实践”快速转型。

下面分四个层次（热点方向 → 代表性工作 → 新颖方法 → 趋势洞察）系统梳理每篇论文的主要贡献、技术要点以及潜在应用。

---

## 二、热点方向概览  

| 方向 | 包含论文 | 关键问题 |
|------|----------|----------|
| **公平聚类** | [1] Individual Fairness for *k*-Clustering | 如何在 *k*-median/k-means 中为每个点提供“公平”距离保证。 |
| **字符串与模式匹配** | [2] Covers under SCER、[3] Parameterized DAWGs、[4] *k*‑(sub‑)cadences | 拓展传统的 **cover**、**suffix automaton** 与 **等距子序列** 概念，实现更一般的等价关系或参数化匹配。 |
| **容错/距离查询** | [5] Approximate Distance Oracles with Multiple Vertex Failures | 在任意 *d* 个失效顶点后，仍能在 **poly‑log 时间** 内给出距离近似。 |
| **多阶段匹配与近似** | [6] Approximating Multistage Matching Problems | 在一系列图的演化中保持匹配的相似性，提供 NP‑hard 性证明与近似方案。 |
| **图结构与同构** | [7] Arc‑Disjoint Cycles in Bipartite Tournaments、[8] Finding All Global Minimum Cuts In Practice、[9] Hypergraph Isomorphism for Groups with Restricted Composition Factors、[10] ILP for Longest Induced Path、[11] Spectrum‑Preserving Short‑Cycle Removal、[12] Sorting & Ranking of Self‑Delimiting Numbers | 包括 **极大环/割**、**超图同构**、**整数规划强化**、**谱图构造** 以及 **空间‑高效排序** 等多个子方向。 |

> **总体趋势**：  
> 1. **从理论到实践**——如[8]通过内核化 (kernelization) 与并行实现处理上千亿条边的大图；[1]在公平聚类上提供实证评估。  
> 2. **容错/参数化**——[5]处理任意数量的顶点失效，[3]针对参数化匹配提出双向搜索结构。  
> 3. **空间效率**——[12]在 word‑RAM 上仅用 O(N) 位完成自限数排序并用于外平面图同构；[10]ILP 通过更强的松弛降低求解成本。  

---

## 三、代表性工作详细拆解  

### 3.1 公平聚类（Paper 1）  
- **任务**：在 *k*-median/k-means 中实现 **individual fairness**——对每个点 *x*，保证其最近中心距离不超过 *r(x)*（即包含至少 *n/k* 点的最小球半径）。  
- **方法**：基于 **局部搜索**（local search）设计的算法。  
- **理论贡献**：  
  - **双准则近似**：① 费用（cost）在常数因子内逼近最优公平聚类；② 公平性约束同样在常数因子内满足。  
- **实验**：在真实数据集上对比传统 *k*-median/k-means，验证了费用与公平性的两端均得到显著提升。  
- **意义**：首次给出可在 **多目标**（费用 + 公平）上统一近似保证的聚类算法，为机器学习中的公平性提供了可操作的工具。

### 3.2 字符串与模式匹配  

| 论文 | 研究对象 | 主要贡献 |
|------|----------|----------|
| **Paper 2** 《Computing Covers under Substring Consistent Equivalence Relations》 | **Cover**（覆盖）概念在 **SCER**（子串一致等价关系）下的推广 | 证明原有最长/最短 **cover array** 线性算法在任意 SCER 上依旧有效，只需使用相应的 **generalized border array**。|
| **Paper 3** 《Parameterized DAWGs: efficient constructions and bidirectional pattern searches》 | **参数化匹配**（p‑match）中的 **p‑suffix automaton** 与 **PDAWG** | 1. 证明 **PDAWG** 只需 O(n) 结点/边（相较于 p‑suffix automaton 的 Θ(n²)）， 2. 给出 O(n·|Π|·log(|Π|+|Σ|)) 的在线构造算法；3. 通过 **双向** 结构实现 **O(m·log(|Π|+|Σ|)+occ)** 的匹配查询。 |
| **Paper 4** 《Detecting k-(Sub-)Cadences and Equidistant Subsequence Occurrences》 | **等距子序列**（consecutive symbols间距离相等）及 **cadence**（节奏）检测 | 1. 使用 **位并行(bit‑parallel)** 与 **线性约束卷积** 技术，实现 **o(n²)** 甚至 **O(n log n)** 的时间复杂度；2. 针对长度为 3 的模式提供 **O(n log² n)**（普通）和 **O(n log n)**（Abelian）两种更快算法。|

> **科普解释**：在 DNA、日志或音乐等序列中，**等距子序列**相当于“每隔固定步长出现的字符组合”。这些新算法通过利用位运算和快速卷积，使得在海量文本中探测此类规律的成本大幅下降。

### 3.3 容错距离预处理（Paper 5）  
- **任务**：构建 **Vertex‑Sensitive Distance Oracle (VSDO)**：在任意 *d* 个失效顶点被删去后，仍能在 **poly‑log 时间** 内返回 **(1+ε)**（或 **poly(log n, d)**）的距离近似。  
- **两套方案**：  
  1. **高精度**（stretch 1+ε）：空间 `n^{2+1/c}·(log n/ε)^{O(d)}·log W`，查询时间 `poly(log n, d^{c}, log log W, ε^{-1})`。  
  2. **通用**（stretch poly(log n, d)）：空间 `n^{2+1/c}·poly(log(nW), d)`，查询时间同样为多项式。  
- **创新点**：首次在 **任意常数 d** 的顶点失效情形下实现 **poly‑log 查询**；相较于此前仅处理 **边失效** 的工作，空间与时间均有显著提升。  

### 3.4 多阶段匹配（Paper 6）  
- **任务**：给定同一顶点集上随时间变化的图序列，寻找每个图的 **完美匹配**，并使得相邻两轮匹配尽可能相似（最大化交集或最小化并集）。  
- **难点**：即使在 **极其受限** 的情形（如二部图或稀疏图）也是 **NP‑hard**。  
- **贡献**：提出 **若干近似算法**，并给出 **近似保留转换**（transfer）技巧，使得在不同的目标函数（最大交集 vs. 最小并集）之间可以切换而不损失近似比。  

### 3.5 图结构与同构系列  

| 论文 | 关键问题 | 方法亮点 |
|------|----------|----------|
| **Paper 7** 《A Note on Arc‑Disjoint Cycles in Bipartite Tournaments》 | 在 **二分锦标赛** 中寻找 **k 条弧互不相交的环** 或小型 **反馈弧集** | 证明要么存在 k 条弧互不相交的环，要么可在 ≤ 7(k‑1) 条弧内破坏所有环，提供了一个 **紧凑的结构界**。 |
| **Paper 8** 《Finding All Global Minimum Cuts In Practice》 | **全局最小割** 的枚举（可能数百万） | 1. 通过 **大量内核化规则** 把原图压缩到极小等价实例；2. 使用 **Nagamochi‑Nakao‑Ibaraki** 的优化实现；3. 在共享内存机器上可在几分钟内处理 **十亿条边** 的图；4. 进一步给出 **线性时间** 算法寻找 **最平衡的最小割**（已知所有割的表示）。 |
| **Paper 9** 《Hypergraph Isomorphism for Groups with Restricted Composition Factors》 | **超图 同构** 受限于 **Permutation Group Γ** 的 **组成因子**（每个因子均嵌入 S_d） | 设计算法时间 ` (n+m)^{O((log d)^c)}`，显著优于之前的 `n^{O(d)}·m^{O(1)}`；对 **K_{3,h}**‑minor‑free 图、**Euler genus g** 图给出特化的 `n^{O((log h)^c)}` 与 `n^{O((log g)^c)}` 复杂度。 |
| **Paper 10** 《An Experimental Study of ILP Formulations for the Longest Induced Path Problem》 | **最长诱导路径**（在选取的顶点子集上形成路径，且不包含额外边） | 提出 **新 ILP 变量/约束**，理论上产生 **更强的线性松弛**；实验表明在多数基准上 **求解时间显著下降**，对网络分析等实际场景更具可行性。 |
| **Paper 11** 《Spectrum preserving short cycle removal on regular graphs》 | 在 **正则图** 上删除 **短环** 同时保持 **谱界**（特征值） | - 给出 **组合条件**（短环数目与距离）下的 **删除方法**，保留 **ε‑near‑Ramanujan** 性质；- 构造 **显式随机分布** 与 **确定性多项式时间算法**，分别实现 **Ω(log_{d‑1} n)** 与 **Ω(√log n)** 的 **高 girth** 同时保持近似拉曼图谱。 |
| **Paper 12** 《Sorting and Ranking of Self‑Delimiting Numbers with Applications to Outerplanar Graph Isomorphism》 | 对 **Elias gamma 编码** 的自限数字进行 **排序/密集排序/竞争排序**，并用于 **树/森林/外平面图同构** | - 在 **word‑RAM**（字长 ≥ log N）上实现 **O(k + N/log N)** 时间、**O(N)** 位空间的排序；- 排名结构支持 **常数时间** 查询；- 用此结构构造 **O(n)** 时间、**O(n)** 位的 **树/外平面图同构** 算法，显著改进了此前需要 `Θ(n log n)` 位的方案。 |

---

## 四、新颖方法与技术亮点  

1. **双准则局部搜索**（Paper 1）——在公平聚类中同时控制 **成本** 与 **公平半径**，首次实现常数因子双近似。  
2. **SCER‑扩展的覆盖数组**（Paper 2）——把 **子串一致等价关系** 引入传统的 **border/cover** 框架，使得一次通用算法即可处理多种等价映射。  
3. **PDAWG 的线性空间优势**（Paper 3）——通过 **参数化有向无环词图**，把原本可能的 Θ(n²) 结构压缩到 O(n)，并实现 **双向匹配**（正向/逆向）在 `O(m log … + occ)` 的时间。  
4. **位并行 + 线性约束卷积**（Paper 4）——利用 **FFT‑like 卷积** 结合 **位运算**，把等距子序列的 **O(n²)** 暴力下降到 **O(n log n)**，在实际中可处理数十亿字符的文本。  
5. **多容错距离预处理（VSDO）**（Paper 5）——两套方案分别实现 **近乎最优 (1+ε)** 与 **多项式伸展**，均在 **poly‑log 查询**
