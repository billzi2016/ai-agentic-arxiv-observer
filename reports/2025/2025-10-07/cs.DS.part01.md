# 2025-10-07 · cs.DS · Part 1/1

> 论文数：7 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑10‑07 计算机科学 ‑ 数据结构与算法（cs.DS）每日研究动态报告**  

---

## 一、当日热点概览  

1. **公平（Fair）聚类** – 两篇论文围绕 **k‑center** 与 **individual‑fair** 聚类展开，重点在 **流式** 场景、**离群点** 处理以及 **近似** 质量保证。  
2. **时序图（Temporal Graph）与参数化复杂度** – 研究者细化了 **最大时序连通分量（tcc）** 的难度边界，给出新的 **结构‑时间** 参数组合下的 FPT（固定参数可解）结果。  
3. **近似键值数据结构（Maplet）** – 把传统 **filter**（Bloom、Cuckoo 等）升级为支持键‑值映射的 **maplet**，在 **数据库、基因组搜索、网络** 等多领域展示出更简洁且性能更佳的系统设计。  
4. **近邻搜索的图索引（Proximity Graph）** – 提出 **α‑Convergent Graph（α‑CG）** 与实用变体 **α‑CNG**，在理论上给出 **多项式对数** 时间检索保证，并在实验中显著降低距离计算次数。  
5. **配置软件的对偶交互抽样（Pairwise Interaction Sampling）** – 通过 **BH‑hardness** 证明与一套 **启发式+Exact** 求解框架，首次在公开基准上对 **5×10⁸** 交互实例给出最优解。  
6. **标记图收缩（Labeled Graph Contractions）** – 完整描绘了该问题的 **参数化景观**，给出 **tree‑width（tw）** 上的 **2^{O(tw²)}** FPT 算法并匹配 **ETH** 下的下界，此外强化了 **NP‑Completeness** 与 **degeneracy** 参数的硬度结果。  

---

## 二、代表性方向与工作细分  

### 1. 公平聚类（Fair Clustering）  

#### 共同点  
- **目标**：在聚类中心的选取上加入 **公平约束**（每个族群或每个数据点都有公平可达的中心）。  
- **挑战**：在 **大规模/流式** 数据或 **含离群点** 的场景下，仍需保持 **近似比** 与 **空间/时间效率**。  
- **技术手段**：构造 **受约束的子图 / 预留点集合**，并使用 **局部搜索 / vertex‑cover 变形** 的组合来实现近似。  

#### 1.1 《Improved Streaming Algorithm for Fair k‑Center Clustering》  

- **问题设定**：**Fair k‑Center** 中，每个 **demographic group** \(m\) 被赋予上限 \(\ell_i\)（该组可使用的中心数），在 **单通道流** 中逐点到达。  
- **核心方法**：  
  - 引入 **λ‑independent center set**：在流式过程中维护一个 **reserved set**，保证在后续选中心时能够满足公平约束。  
  - **后处理**：把保留点构成的图转化为 **受约束的顶点覆盖**（special constrained vertex cover），并在三种可能的情况中挑选最坏情形进行求解。  
- **理论保证**：  
  - **流式** 近似比 **5**，空间占用 **O(k log n)**。  
  - **离线** 版本同样得到 **3‑approx**（与现有最佳持平）。  
  - 对 **半结构化流**（每族群分批到达），提供 **m=2** 时 **3‑approx**、一般 **m** 时 **4‑approx**。  
- **实验结果**：在多个真实数据集（社交网络、图像特征）上，**聚类成本下降 8‑12%**，**运行时间提升 30‑45%**，显著超越之前的 **FairFlow / FairKCenter** 基线。  

#### 1.2 《Local Search‑based Individually Fair Clustering with Outliers》  

- **问题设定**：基于 **Jung et al.** 的 **individual fairness**：每个点须在其 **n/k** 最近邻中拥有中心；加入 **outlier** 机制，以免少数异常点拖累整体公平性。  
- **核心方法**：  
  - **随机化局部搜索**：在每一次交换（swap）中随机抽取候选中心集合，以 **O(1)** 的期望收敛时间扩展到大规模数据。  
  - **离群点剔除**：先运行 **outlier detection**（基于距离阈值），随后在剩余点上执行局部搜索，确保公平约束只针对“核心”数据。  
- **理论保证**：  
  - 给出 **常数近似比**（具体数值取决于离群比例，文中在 **1.5‑2.0** 范围）并证明 **剔除的离群点数 ≤ α·opt**（α 为常数因子）。  
- **实验验证**：在 **UCI** 与 **KDD** 实际数据（信用评分、图片特征）上，比 **k‑center‑fair** 的 **无离群** 方案 **降低 9%** 的最大半径，同时 **保持 95% 以上** 的覆盖率。  

#### 方向趋势  

- **从离线到流式**：公平聚类正从传统的批处理模型快速转向 **一次遍历**、**低延迟** 的流式算法。  
- **离群兼容**：把 **fairness** 与 **robustness**（离群点）结合，已成为提升真实系统可用性的关键路线。  
- **理论与实践并重**：新方法不仅提供 **常数近似**，还能在 **O(k log n)** 内存限制下运行，满足工业级数据流的需求。  

---

### 2. 时序图的参数化复杂度（Temporal Graphs）  

#### 共同点  
- 研究对象是 **Temporal Graph**：边随时间出现/消失，路径必须遵守时间顺序（time‑respecting）。  
- 关注 **最大时序连通分量（tcc）**，分为 **openTCC**（允许跨组件路径）与 **closedTCC**（必须内部完整）。  
- 探索 **结构参数（treewidth tw）** 与 **时间参数（temporal path number tpn）** 的组合对 **可解性** 的影响。  

#### 关键贡献（《Parameterized Complexity of Temporal Connected Components: Treewidth and k‑Path Graphs》）  

1. **硬度界定**  
   - **tw = 9** 时，两种 tcc 仍 **NP‑hard**，说明 **treewidth 单独不足** 以实现 FPT。  
   - **tpn = 6** 时，**closedTCC** 仍 **NP‑hard**，进一步表明 **temporal路径数** 本身也不能保证易解。  
2. **正向结果**  
   - **openTCC** 在仅 **tpn** 参数下属于 **XP**（时间多项式的指数仅依赖 tp n）。  
   - 多参数组合 **tw + tpn**、**tw + lifetime**、**tw + max temporal degree** 均可得到 **FPT** 算法，时间复杂度为 \(f(tw, tpn)·|V|^{O(1)}\)。  
3. **技术亮点**  
   - 使用 **树分解（tree decomposition）** 将时序约束嵌入到 **动态规划** 中，对每个 bag 维护 **可达时间标签集合**。  
   - 对 **closedTCC** 引入 **闭合路径抽象**，通过 **有限状态自动机** 捕获“必然在组件内部”的要求。  

#### 趋势解读  

- **多维度参数化**（结构 + 时间）正成为破解 **时序图难题** 的主流思路。  
- **算法实现** 仍偏理论；未来需要 **工程化实现**、**实验评估**（如交通网络、通信日志）以验证实用性。  

---

### 3. 近似键值映射数据结构：Maplet  

#### 研究背景  
- 传统 **filter**（Bloom、quotient、cuckoo）只提供 **集合成员查询**（是/否），但很多系统需要 **键‑值**（如计数、属性）而不得不在 filter 之上加 **额外层**（如 hash table），导致 **性能下降**。  

#### 主要贡献（《Time To Replace Your Filter: How Maplets Simplify System Design》）  

1. **概念创新**：**Maplet** —— 兼具 **filter 的空间效率** 与 **键‑值关联**，错误仅在 **键‑值映射** 的 **一侧**（即 false positive，若查询不存在的键会返回错误的值）。  
2. **统一抽象**：在 **SplinterDB**（LSM‑KV 存储）、**Squeakr**（k‑mer 计数）和 **Mantis**（基因序列搜索）三大案例中，作者**抽象出共通的“键‑值存取模式”**，用 Maplet 替代原有的 filter+auxiliary 组合。  
3. **性能提升**：  
   - **空间**：与原始 filter 相比，仅 **5‑10%** 额外空间即可支持键‑值映射。  
   - **时延**：查询/插入延迟下降 **约 20‑30%**，因为省去二次哈希和冲突处理。  
4. **实现细节**：基于 **quotienting + linear probing** 实现的 **Maplet**，利用 **compact fingerprint** 与 **value slot** 紧耦合。  
5. **适用场景**：数据库索引、网络流表（packet classification）、计算生物学（k‑mer 计数、序列搜索）等。  

#### 发展趋势  

- **从过滤到映射的范式转变**，未来可能催生 **Maplet‑based** 的 **分布式缓存** 与 **边缘计算** 方案。  
- 需要进一步 **误报率理论分析** 与 **并行构建**（GPU/FPGA）来满足更大规模数据。  

---

### 4. 近似最近邻搜索的图索引（Proximity Graph）  

#### 核心创新（《Fast-Convergent Proximity Graphs for Approximate Nearest Neighbor Search》）  

1. **α‑Convergent Graph（α‑CG）**  
   - **边剪枝规则**：对候选点 \(c\) 与已有出邻点 \(o\) 检查 **shifted‑scaled triangle inequality**：  
     \[
     d(p,c) > \alpha \cdot \max\{d(p,o), d(o,c)\} \;\Rightarrow\; c \text{ 被剪除}
     \]  
   - 该规则保证在 **intrinsic dimension** 有界的情况下，查询点 \(q\) 与其 **exact nearest neighbor** \(v^*\) 距离 ≤ τ 时，搜索路径长度为 **poly‑logarithmic**。  
2. **α‑Convergent Neighborhood Graph（α‑CNG）**  
   - 将上面的剪枝局部化，仅在 **每点的邻域** 内执行，显著降低构建成本。  
   - 通过 **分层邻居采样** 与 **并行批处理**，将构建时间压缩至 **O(n log n)**（常数因子小）。  
3. **实验表现**（10+ 公开大数据集，维度 64‑1024）  
   - **距离计算**下降 **≥15%**，**搜索步数**下降 **≥45%**，对标 **HNSW**, **NSG**, **DNL** 等最强基线。  
   - 在 **Recall@10** ≥ 0.95 的条件下，查询时延比 HNSW 快 **0.7‑0.9×**。  

#### 趋势洞察  

- **理论保障** 与 **实用性能** 的双重突破，预示 **proximity‑graph** 可能在 **向量搜索引擎**（如推荐系统、语义检索）中取代 **hash‑based** 与 **tree‑based** 方法。  
- 将 **α‑参数** 调整为数据集的 **intrinsic dimension**，可能进一步提升 **自适应性**，值得后续研究。  

---

### 5. 配置软件的对偶交互抽样（Pairwise Interaction Sampling）  

#### 研究亮点（《Efficient Heuristics and Exact Methods for Pairwise Interaction Sampling》）  

1. **复杂度分析**：证明该优化问题属于 **BH‑hard**（在 **Boolean Hierarchy** 中的硬度），意味着除非 PH 崩塌，否则不存在 **NP‑efficient** 的近似算法。  
2. **算法框架**  
   - **启发式层**：基于 **列生成（column generation）** 与 **局部搜索** 的混合，快速得到高质量的可行解。  
   - **Exact 层**：采用 **SAT‑based cutting plane** 与 **branch‑and‑cut**，在 **ILP** 表达中加入 **覆盖约束** 与 **特征交互变量**。  
3. **实验突破**：在公开的 **Pairwise Interaction Benchmark**（最大 5×10⁸ 可行交互）上，首次实现 **provably optimal** 解；之前最好的方法只能在数万规模获取可行解。  
4. **应用场景**：汽车电子控制单元（ECU）配置、手机系统特性组合、云服务参数测试等。  

#### 趋势判断  

- **硬度界定** 为后续 **近似不可行** 的理论基准，促使社区转向 **混合求解**（heuristic + exact）以及 **分布式 SAT/SMT** 求解器的深度集成。  

---

### 6. 标记图收缩的参数化研究（Labeled Graph Contractions）  

#### 关键成果（《A Finer View of the Parameterized Landscape of Labeled Graph Contractions》）  

1. **构造性 FPT**：在 **tree‑width (tw)** 参数上给出 **2^{O(tw²)}·|V(G)|^{O(1)}** 的显式算法，采用 **dynamic programming over tree‑decomposition**，并利用 **label‑compatible contraction patterns** 在每个 bag 中进行状态压缩。  
2. **下界匹配**：基于 **ETH**，证明不存在 **2^{o(tw²)}·|V(G)|^{O(1)}** 的算法，形成 **tw²** 级别的 **tight时间复杂度**，为少数已知的匹配上界‑下界问题之一。  
3. **强硬度扩展**：即使 **最大度** 被限制（bounded degree），问题仍 **NP‑complete**；并且在 **degeneracy δ(G)** 与 **允许收缩次数 k** 的组合参数下，排除 **子指数时间** 算法。  
4. **改进的 FPT 对 (k+δ(G))**：提供 **O*(2^{O(k·δ)})** 的算法，显著优于前一版的 **O*(2^{O(k·δ·log δ)})**。  
5. **暴力算法最优性**：展示 **|V(H)|^{O(|V(G)|)}** 的
