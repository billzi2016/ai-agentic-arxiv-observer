# 2025-11-23 · cs.DS · Part 1/1

> 论文数：5 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑11‑23 cs.DS 研究动态报告**  
（共 5 篇论文，全部来自 Data Structures 与算法理论子域）

---

## 1. 本日热点方向概览  

| 方向 | 主要任务 | 代表性突破 | 关键技术关键词 |
|------|----------|-----------|----------------|
| **负权最短路与图结构压缩** | 在含负权边的有向图中求单源最短路径（SSSP） | 将时间复杂度从经典的 \(O(mn)\) 推进至 \(\tilde O(mn^{0.6956})\)（针对稠密图） | “hop‑reducer → negative edge sparsifier”、层次稀疏化、稀疏引导（sparse bootstrapping） |
| **网络设计的逼近算法** | ① 最大染色森林（Properly Colored Forest）<br>② Steiner Forest | ① 取得 2/3 逼近（多图上）<br>② 将传统的 2‑approx 提升至 1.994 | “Maximum‑size Degree Bounded Matroid Independent Set”、子模函数最大化、autarkic triples、moat‑growing primal‑dual |
| **调度/分配的组合优化** | 带权主席分配（Weighted Chairman Assignment）与单源不可分割流（unsplittable flow） | 给出 3‑approx 的最大流时间（flow‑time）最小化算法 | “fractional→integral rounding”、上下界约束、单源不可分割流猜想的特例 |
| **在线能源需求管理** | 数据中心实时采购、交付与电池调度 | 首个 **最优竞争比**（optimal competitive ratio）的在线算法 PAAD， 并搭配可微分学习框架 | “online smoothed demand management (OSDM)”、竞争分析、端到端可学习的在线算法 |

整体来看，**“突破传统 2‑approx 界限”** 与 **“将经典离线技术迁移到在线/学习场景”** 是两大主线；在图算法方面，**稀疏化思路的再度突破** 为负权最短路提供了前所未有的加速。

---

## 2. 代表性工作细读  

### 2.1 负权最短路的随机快算法  
**论文**：*From Hop Reduction to Sparsification for Negative Length Shortest Paths*  

**核心贡献**  
1. **技术创新**：把先前用于“hop‑reduction”（即压缩路径跳数）的构造重新解释为 **negative edge sparsifiers**，即在保持原负权路径可达性的前提下，显著削减负边数量。  
2. **层次稀疏化 + 递归框架**：对 Fineman (2024) 中的层次 hop‑reducer 递归稀疏化，得到基础算法的运行时间 \(\tilde O(m n^{\sqrt{3}-1}) \approx O(m n^{0.7321})\)。  
3. **稀疏引导（Sparse Bootstrapping）**：用稀疏 shortcut graph 替代 HJQ (2026) 中的密集 shortcut graph，进一步压缩常数因子。  
4. **综合结果**（在不同密度区间）  
   - 当 \(m \ge n^{1.03456}\) 时：\(O(m n^{0.7193})\)  
   - 当 \(m < n^{1.03456}\) 时：\(O((mn)^{0.8620})\)  
   - 通过并入 LLRZ (2025) 的 “betweenness reduction” 子程序，单纯递归稀疏化可达 \(\tilde O(m n^{1/\sqrt{2}}) < O(m n^{0.7071})\)。  
   - 改进后的递归版本在稠密图 (\(m \ge n^{1.0274}\)) 的上界进一步下降到 \(O(m n^{0.69562})\)。  

**为何重要**  
- 含负权边的图常见于金融网络、时空路径规划等场景，传统 Bellman‑Ford 的 \(O(mn)\) 费用在大规模网络中不可接受。  
- 此工作展示了**“从路径跳数到负边稀疏化”**的概念转移，为后续对其他负权结构（如负环检测）提供了思路。  

---

### 2.2 最大 Properly Colored Forest 的近似改进  
**论文**：*Approximating maximum properly colored forests via degree bounded independent sets*  

**核心贡献**  
1. **新抽象层**：提出 **Maximum‑size Degree Bounded Matroid Independent Set**（M‑DBMIS）问题：在任意 matroid 上给定超图（最大度 \(\Delta\)）与每条超边的上限 \(g(e)\)，寻找最大独立集且每条超边的选点数不超过上限。  
2. **近似框架**：基于 \(\Delta\) 的纯度（仅依赖于超图的最大度）构造通用近似算法，得到 **\(2/3\) 逼近**（在多图上），在之前 **\(5/9\) 逼近**（Bai et al., 2026）之上提升约 11%。  
3. **应用回落**：把 M‑DBMIS 的解直接映射回原始 **Maximum‑size Properly Colored Forest**（PCF）问题，保留 2/3 逼近保证。  

**为何重要**  
- PCF 在网络可靠性、无线频谱分配等需要“相邻边颜色不同”约束的场景中出现。  
- 将问题提升到 matroid + 超图的统一框架，使得后续可以使用成熟的 matroid 近似工具（如基于凸规划的随机化 rounding）进一步提升逼近比。  

---

### 2.3 Steiner Forest 逼近的再突破  
**论文**：*Steiner Forest: A Simplified Better-Than-2 Approximation*  

**核心贡献**  
1. **简化前沿工作**：在 Ahmadi 等人（FOCS 2025）首次实现 **\(2-\varepsilon\)**（\(\varepsilon\approx10^{-11}\)）的基础上，作者通过更清晰的抽象将逼近比提升至 **\(1.994\)**。  
2. **技术组合**  
   - **Moat‑growing primal‑dual**：延长经典的原始‑对偶增长过程，使得“防护壕”（moat）在更细的阈值上停止，从而产生更紧的松弛。  
   - **Autarkic 对/三元组**：定义 **autarkic pairs** 与 **autarkic triples**，这些结构在最优解中可以自行“闭合”，从而在后期收缩（contract）时不牺牲成本。  
   - **子模函数最大化**：借鉴 Steiner Tree 中的 **relative greedy** 思路，对待收缩的组件使用子模函数最大化，以获得更有利的合并顺序。  

**为何重要**  
- Steiner Forest 是设施选址、物流网络等领域的核心模型；自 1991 年的 2‑approx 以来，逼近比基本停滞。  
- 这篇论文的 **“抽象化 + 子模技术”** 为进一步突破 2‑approx 提供了清晰路径，预计以后会有更多基于 autarkic 结构的改进。  

---

### 2.4 加权主席分配与流时间调度  
**论文**：*Weighted Chairman Assignment and Flow-Time Scheduling*  

**核心贡献**  
1. **理论通用化**：从 Tijdeman (1973) 的 **unweighted chairman assignment** 推广到任意正权重向量 \(d\in\mathbb{R}_{>0}^n\)。作者证明：对任意分数分配 \(x\in[0,1]^{m\times n}\) ，总能构造整数分配 \(y\in\{0,1\}^{m\times n}\) 使得  
   \[
   \Big|\sum_{j\le t} d_j (x_{ij}-y_{ij})\Big| < \max_j d_j,\quad \forall i\in[m],\,t\in[n].
   \]  
   这相当于每行（每位“主席”）的加权累计误差被严格控制在单个最大权重之内。  
2. **单源不可分割流的特例**：该不等式直接验证了 **single‑source unsplittable flow conjecture**（带弧上下限）在该特殊情形下成立。  
3. **调度应用**：在 **release‑time / closing‑time** 环境下，求 **最大 flow‑time** 的最小化。给出 **3‑approx** 多机调度算法，利用前述加权分配的离散化技巧，实现对每台机器的“闭合窗口”约束的精确控制。  

**为何重要**  
- 主席分配模型抽象了 **资源分配中的累计偏差控制**（如预算分配、负载均衡），而本文的加权版本直接适用于 **带不同重要性权重的任务调度**。  
- 证明对单源不可分割流的特例，为更一般的流网络设计提供了新的离散化思路。  

---

### 2.5 在线平滑需求管理（OSDM）  
**论文**：*Online Smoothed Demand Management*  

**核心贡献**  
1. **新模型 OSDM**：在每个时间步 \(t\)，决策者 simultaneously 选择  
   - **采购量** \(p_t\)（从电网买电）  
   - **交付量** \(d_t\)（供给计算任务）  
   电池的状态随 \(\Delta_t = p_t - d_t\) 变化。需求分为 **base demand**（必须即时满足） 与 **flexible demand**（可在期限 \(\Delta_t\) 前任意时刻满足）。目标是最小化  
   \[
   \text{cost} = \sum_t \underbrace{c^{\text{buy}}_t(p_t)}_{\text{购电}} + \underbrace{c^{\text{use}}_t(d_t)}_{\text{交付}} + \underbrace{\lambda_{\text{smooth}} \|p_t-p_{t-1}\|^2 + \lambda_{\text{smooth}}' \|d_t-d_{t-1}\|^2}_{\text{平滑惩罚}} .
   \]  
2. **算法 PAAD**（Partitioned Accounting & Aggregated Decisions）  
   - **分区记账**：把时间轴划分为若干区间，分别维护累计采购/交付的 “账本”。  
   - **聚合决策**：在每个区间内部，以 **聚合需求**（所有 flexible 需求的最早截止）为依据一次性决定采购量，随后在区间内部使用简单的 **贪心调度** 完成交付。  
   - **竞争比证明**：在最坏情况（对抗性输入）下，PAAD 达到 **1‑competitive**，即与离线最优解同等成本，因而是 **optimal competitive ratio**。  
3. **学习增强框架**  
   - 设计 **可微分的竞争比上界** 作为损失函数，结合历史实例进行 **端到端学习**（gradient‑based）。  
   - 该框架在 **非平稳**（需求模式变化）环境下仍保持理论竞争比，同时在实验中显著提升实际成本。  
4. **实证**：在一个 **带电池的网格集成数据中心** 场景中，PAAD 与学习增强版本分别比基准（如随需应变的“先到先服务”）降低约 **12%–18%** 的总成本。  

**为何重要**  
- 数据中心已成为可再生能源消纳的关键负荷，**平滑采购/交付** 能显著降低电网波动、延长电池寿命。  
- OSDM 将 **在线算法竞争分析** 与 **机器学习可微分化** 结合，提供了 **“理论保障 + 实际自适应”** 的新范式，预示着未来在线运维系统会更依赖此类混合方法。  

---

## 3. 新颖方法总览  

| 方法 | 所属论文 | 关键思路 | 适用问题类型 |
|------|----------|----------|---------------|
| **Negative edge sparsifiers** | 1 | 把 hop‑reducer 的 “压跳” 机制转化为负边稀疏化，保持负权路径可达性 | 含负权的单源最短路 |
| **Degree‑bounded matroid independent set** | 2 | 将彩色森林转化为 matroid + 超图的约束独立集，基于 \(\Delta\) 的通用近似 | 最大 properly colored forest、其他受度约束的子图选择 |
| **Autarkic pairs / triples + submodular maximization** | 3 | 识别在最优解中可以“自给自足”的需求对/三元组，利用子模函数寻找收缩组件 | Steiner Forest、更广义的网络设计 |
| **Weighted rounding with global error bound** | 4 | 通过巧设误差阈值（最大单权重）将分数分配安全离散化 | 主席分配、带权资源分配、流时间调度 |
| **PAAD (partitioned accounting & aggregated decisions)** | 5 | 区间记账 + 需求聚合，实现最优竞争比；进一步加入可微分竞争上界进行端到端学习 | 在线能源采购/交付、带平滑约束的在线调度 |

---

## 4. 未来值得关注的趋势  

1. **继续冲击 2‑approx 边界**  
   - 在 Steiner Forest、Steiner Tree、Facility Location 等经典网络设计问题上，近两年出现 **“autarkic 结构 + 子模最大化”** 的组合手段。预计会有更多问题（如 **Prize‑Collecting Steiner**、**k‑MST**）采用类似框架，逼近比可能进一步下降至 **1.9** 以下。  

2. **稀疏化思路的跨领域迁移**  
   - “负边稀疏化”展示了 **结构压缩 + 随机化** 在负权图中的威力。该技术可能迁移到 **负循环检测**、**惠普成本网络流**、**金融风险传播模型** 等需要压缩负向依赖的场景。  

3.
