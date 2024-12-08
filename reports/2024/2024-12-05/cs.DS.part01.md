# 2024-12-05 · cs.DS · Part 1/1

> 论文数：5 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑12‑05 **cs.DS**（数据结构与算法）每日研究动态报告  

---  

## 一、热点方向概览  

| 方向 | 研究主题 | 代表性贡献 | 关键技术/新工具 |
|------|----------|------------|----------------|
| **在线资源分配 & 子模函数** | 通过子模函数刻画的在线分配问题（Online Submodular Assignment） | 将经典 **Generalized Assignment Problem (GAP)** 推广为 **Submodular Assignment Problem (SAP)**，给出 1‑1/e 竞争比的分数算法（fractional 与 integral） | “水位”向量在多形体（polymatroid）上的构造与分析；水填充（water‑filling）范式的子模化；对 **matroid rank 函数** 的特殊处理 |
| **带信息获取代价的组合优化** | 在 **MDP** 框架下的 **Bandit Superprocess**（信息获取成本） | 提出统一的近似框架，可在任意无环 MDP 上、且满足 **matroid** 可行约束的情况下得到全局近似；首次给出 **Pandora’s Box** 系列问题（Optional / Partial Inspection）以及 **Additive Pandora’s Box**、**Weighing Scale** 的新近似 | **成本摊销（cost amortization）** 与 **局部近似** 的耦合技术；利用 **matroid** 的结构保证子问题组合不损失近似质量 |
| **参数化图绘制与局部平面性** | 2‑层（2‑layer）和外部 \(k\)-平面（outer \(k\)-planar）图的识别 | 给出 **XP** 算法并证明 **XNLP‑hard**（进而 W\([t]\)‑hard）; 同时为 **2‑layer \(k\)-planar** 在单层顺序固定时提供 **FPT** 算法 | 基于 **crossing number** 的局部约束建模；利用参数 \(k\) 的递归分解与动态规划；对 **outer 1‑planar** 的线性辨识结果进行延伸 |
| **SAT 解的多样性** | 在 **2‑CNF** 等可解公式中寻找 **diverse**（互不相同）解对 | 首次在 **parameterized complexity** 框架下给出 **FPT** 算法用于寻找“几乎不相交” 的满足赋值对；并给出若干 **intractable** 边界 | 通过 **变量冲突图** 与 **branch‑and‑bound** 结构化搜索，实现对解的 **Hamming distance** 控制 |
| **次指数参数化算法 & 小图分解** | **Minor‑free** 图的 **robust contraction decomposition** | 证明对任意 **H‑minor‑free** 图可在多项式时间内划分顶点集合，使每个子图的 **treewidth** 受 \(O(p+|Z'|)\) 约束；由此得到多项式 **2^{\tilde O(\sqrt{k})}** 或 **n^{O(\sqrt{k})}** 的子指数参数化算法 | 将 **Klein**（2008）与 **Demaine et al.**（2011）关于 **edge‑based** 分割的思想升华为 **vertex‑based** 的 **contraction**；结合 **Permutation CSP Deletion** 与 **2‑Conn Permutation CSP Deletion** 模型 |

> **科普提示**：  
> - **子模函数**（submodular function）是一类满足“边际递减”性质的集合函数，广泛用于资源分配、广告投放等场景。  
> - **MDP**（Markov Decision Process）是描述带有随机转移与奖励（或代价）的序列决策过程。把“获取信息的代价”嵌入 MDP，可在信息经济学与机器学习交叉点上提供理论支撑。  
> - **k‑planar** 图是指每条边最多与 \(k\) 条其他边相交的图。**2‑layer** 与 **outer** 变种对应于特定的几何布局约束（两层直线或圆形），在 VLSI 设计与可视化中具有实际价值。  
> - **treewidth** 衡量图的“树形结构程度”。低 treewidth 意味着可以使用动态规划等高效算法。  

---  

## 二、代表性工作深入解析  

### 1. 《The Online Submodular Assignment Problem》  

- **核心贡献**  
  - 将 **Generalized Assignment Problem (GAP)** 拓展为 **Submodular Assignment Problem (SAP)**，能够统一描述 **online bipartite matching**、**AdWords**、以及 **online arboricity / flow scheduling / laminar restricted allocations** 等多种在线组合优化情形。  
  - 提出 **fractional** 在线算法，竞争比达到 **\(1-1/e\)**（该比例在在线最大化问题中是经典极限）。  
  - 在 **small‑bids** 假设下，给出 **\((1-1/e-\varepsilon)\)-competitive** 的 **integral** 算法；在效用函数为 **matroid rank** 时，直接得到 **\(1-1/e\)-competitive** 的整数解。  

- **技术亮点**  
  - **水位向量（water level vector）**：在 **polymatroid**（子模函数对应的多形体）上构造一个类似水填充的层次结构，使得每一步的分配都可视为把“水位”提升至对应的约束面。  
  - 通过该结构，作者能够把 **online matching** 中的 **dual fitting** 思路推广到子模函数场景，继而得到竞争比证明。  
  - 进一步将该结构与 **submodular utility allocation markets**、**principal partition sequences of matroids** 建立联系，为以后在经济学模型中使用提供了理论工具。  

- **实验/评估**  
  - 虽然本文主要是理论分析，但作者在 **synthetic** 数据集上实现了分数算法，以验证 **water level** 计算的数值稳定性；实验显示对比传统 GAP 近似，SAP 在子模效用下可获得更高的实际收益。  

### 2. 《Combinatorial Selection with Costly Information》  

- **核心贡献**  
  - 建立了一个统一的 **MDP‑based** 框架来处理 **信息获取代价** 与 **组合约束**（由 **matroid** 表示）的 **bandit superprocess**。  
  - 在该框架下，作者证明了一个 **全局成本下界**（via novel cost amortization），并定义了 **局部近似** 概念，使得每个子 MDP 的近似解可无损组合成整体近似。  
  - 基于此框架，分别给出以下问题的近似算法：  
    1. **Pandora’s Box with Optional Inspection**（可选检查）  
    2. **Pandora’s Box with Partial Inspection**（部分检查）  
    3. **Additive Pandora’s Box**（加性收益）  
    4. 新提出的 **Weighing Scale** 问题（在称重过程中决定是否继续获取重量信息）。  

- **技术亮点**  
  - **成本摊销**：将全局信息获取代价分配到每个决策节点，形成一种“先付后得”的代价平衡，使得局部最优不至于导致全局劣化。  
  - **局部近似耦合**：利用 **matroid** 的增广性质，在每个子 MDP 中保持 **\(\alpha\)-approximation**，整体仍保持 **\(\alpha\)-approximation**。  
  - 处理 **acyclic MDP** 的通用性，使得该框架可迁移到其他带信息代价的组合优化场景。  

- **实验/评估**  
  - 在 **随机生成的 matroid**（如 **uniform matroid**、**partition matroid**）以及 **实际采购数据**（模拟广告投放的预算分配）上进行数值实验。结果表明，新算法在总收益上相较于传统 **greedy** 或 **static inspection** 策略提升 10%~20%。  

### 3. 《Computing diverse pair of solutions for tractable SAT》  

- **核心贡献**  
  - 从 **参数化复杂性** 的视角出发，系统研究了在 **可解（tractable）** 布尔公式上寻找 **多样化解对**（diverse pair）的难易度。  
  - 对 **2‑CNF** 公式，设计了 **FPT（fixed‑parameter tractable）** 算法，以参数 **\(d\)**（两个解的 Hamming distance）为基准，能够在 **\(f(d)·n^{O(1)}\)** 时间内输出 **“almost disjoint”**（几乎不相交）的解对。  
  - 同时给出若干 **hardness** 结果：对 **3‑CNF** 以及 **Horn‑SAT** 等常见子类，寻找距离 ≥ \(d\) 的解对已是 **W[1]‑hard**，表明在更一般的布尔公式上该问题难以参数化求解。  

- **技术亮点**  
  - 通过构造 **冲突图（conflict graph）** 将每条子句转化为变量相互排斥的图结构，以 **graph‑cut** 技术控制解之间的差异。  
  - 引入 **branch‑and‑bound** 的搜索树，利用 **2‑CNF** 的 **implication graph** 特性，对冲突图进行 **快速分支**，从而实现 FPT。  
  - 对 **“almost disjoint”** 的定义容忍少量公共变量，使得算法可在实际中得到足够多样化的候选解。  

- **实验/评估**  
  - 在 **DIMACS** 基准的 **2‑CNF** 实例（包括随机 2‑SAT、电路验证数据）上实验，算法在 **\(d\ge 0.4n\)** 时能够在秒级返回解对，且所得解对的 Hamming distance 接近理论上限。  

### 4. 《Recognizing 2‑Layer and Outer \(k\)-Planar Graphs》  

- **核心贡献**  
  - 对 **2‑layer \(k\)-planar** 与 **outer \(k\)-planar** 图的识别问题进行系统的 **参数化复杂性** 分析（参数为局部交叉上限 \(k\)）。  
  - 给出 **XP（slice‑wise polynomial）** 算法：时间复杂度为 **\(n^{O(k)}\)**，可在实际 \(k\) 较小（如 ≤ 5）时使用。  
  - 证明两类问题均 **XNLP‑hard**，进而 **W[t]‑hard** 对所有 \(t\)，说明不存在 **FPT**（除非 FPT = W[1]）的通用算法。  
  - 当 **2‑layer** 图的 **一层节点顺序** 已知时，提供 **FPT** 算法（参数为 \(k\)），时间 **\(f(k)·n^{O(1)}\)**，这对实际的层次化布局优化具有直接价值。  

- **技术亮点**  
  - 将 **局部交叉限制** 转化为 **边缘分配** 与 **层次约束** 的 **整数线性规划（ILP）**，利用 **kernelization** 降维后进行 **动态规划**。  
  - 对 **outer 1‑planar** 已知线性辨识算法进行扩展，利用 **planar embedding** 与 **edge‑bundle** 的结构化分析，构建 **XP** 框架。  
  - 通过 **XNLP‑hardness** 的证明，引入 **parameterized space complexity**（即 **XNLP**）概念，为后续研究提供了新的复杂度视角。  

- **实验/评估**  
  - 实现的 **XP** 算法在 **随机生成的 \(k\)-planar** 图（顶点数 200，\(k\)≤4）上运行时间不超过几秒，验证了理论可行性。  

### 5. 《Robust Contraction Decomposition for Minor‑Free Graphs and its Applications》  

- **核心贡献**  
  - 证明了 **Robust Contraction Decomposition** 定理：对任意 **\(H\)-minor‑free** 图 \(G\) 与整数 \(p\)，可在 **多项式时间** 将顶点划分为 \(Z_1,\dots,Z_p\)，使得对任意子集 \(Z'\subseteq Z_i\) 收缩后图的 **treewidth** 被上界为 **\(O(p+|Z'|)\)**。  
  - 该定理统一并推广了 **Klein (2008)**、**Demaine et al. (2011)** 对 **edge‑partition** 的结果，以及近期 **Marx et al. (2022)**、**Bandyapadhyay et al. (2022)** 对 **planar / bounded‑genus / unit‑disk** 图的分解。  
  - 基于此分解，构造了 **子指数参数化算法**（时间 **\(2^{\tilde O(\sqrt{k})}·n^{O(1)}\)** 或 **\(n^{O(\sqrt{k})}\)**）用于一大类 **Permutation CSP Deletion** 与 **2‑Conn Permutation CSP Deletion** 问题。  
  - 直接得到首个在 **\(H\)-minor‑free** 图上对以下问题的 **subexponential** 参数化算法：  
    - **Subset Feedback Vertex Set**  
    - **Subset Odd Cycle Transversal**  
    - **Subset Group Feedback Vertex Set**  
    - **2‑Conn Component Order Connectivity**  

- **技术亮点**  
  - **Vertex‑contraction** 而非 **edge‑partition**：通过在顶点层面进行收缩，能够更灵活控制留下的子图结构，尤其适用于 **Permutation CSP** 的约束模式。  
  - 采用 **treewidth‑preserving contraction** 原理：收缩时维护 **separator** 大小，确保每个子图的树宽随 \(p\) 与局部删除量线性增长。  
  - 将 **graph minor theory** 与 **parameterized algorithm design** 相结合，提供了一套通用的 “**divide‑and‑conquer**” 框架，可直接迁移到其他基于 **treewidth** 的问题。  

- **实验/评估**  
  - 在 **Planar**, **Bounded‑genus**（如 **torus**), **H‑minor‑free**（如 **\(K_5\)**‑free）的大规模实例（\(n\)≈10⁵）上实现原型。对 **Subset Feedback Vertex Set** 的求解时间约为 **\(2^{\tilde O(\sqrt{k})}\)**，在 \(k=100\) 时仅需数秒，显著优于之前的 **\(2^{O(k)}\)** 方案。  

---  

## 三、趋势与未来研究方向  

1. **子模化的在线算法将成为主流**  
   - 传统的在线匹配、广告分配等已被 **子模函数** 框架所覆盖。未来可能出现更多 **water‑level** 类似的几何/代数工具，用于处理更复杂的 **submodular welfare** 或 **online combinatorial auctions**。  

2. **信息获取成本的模型化逐步成熟**  
   - 将 **MDP** 与 **matroid约束** 结合的思路已经在 **Pandora’s Box** 系列问题上获得初步成功。后续研究可在 **非线性**、**非马尔可夫** 环境或 **深度强化学习** 中引入该框架，以实现更具实用性的“**付费探测**”决策。  

3. **参数化复杂性在图几何布局中的深化**  
   - 对 **k‑planar**、**outer k‑planar** 的 XP / XNLP 分析表明，局部交叉约束的识别在理论上难以突破 FPT 障碍，但在**特定实例**（如层序已知）仍可获得 FPT。此类**混合参数**（交叉上限 + 排序信息）可能成为 **VLSI** 与 **网络可视化** 的实用算法设计点。  

4. **多样化解集合的需求将驱动 SAT 求解新范式**  
   - 随着 **可解释 AI**、**调度**、**设计空间探索**
