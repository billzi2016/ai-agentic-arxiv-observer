# 2025-10-20 · cs.DS · Part 1/1

> 论文数：15 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑10‑20 cs.DS（数据结构与算法）每日研究动态报告**  
（共 15 篇论文，全文基于摘要，未作任何捏造）

---

## Ⅰ 热点方向概览

1. **图算法与网络流的极限加速**——在最经典的最大流、最小费用流、以及最近兴起的 *generalized flow* 上，出现了 **近线性时间** 的确定性或随机化算法，并进一步给出更简洁的实现方案。  
2. **近似与硬度的细粒度划分**——对 *Asymmetric A Priori TSP*、*MAX‑k‑SAT*、*Sorting by Strip Swaps* 等经典组合优化问题，作者提供了 **更紧的近似比**、**指数时间下的极简算法**，或证明了 **NP‑hard** 的新变体。  
3. **子线性时间与属性测试**——在模式匹配、加权编辑距离、Dyck 与树编辑距离等结构化文本问题上，出现了 **匹配下界的最优子线性算法**，并给出 **适应性 gap** 的新认知。  
4. **参数化复杂度与元定理**——针对 **solution‑discovery**（从不可行初态到可行解的转化）问题，给出了 **MSO/FO 可判定性的系统化划分**，明确了哪些结构参数可以支撑 FPT，而哪些导致 W[1]‑hard。  
5. **随机性提取与确定性在线算法**——在 **随机顺序到达模型（ROM）** 中利用到达顺序抽取随机位，展示了 **“几乎不需要随机性”** 也能实现原本只能靠随机化的在线算法。  
6. **学习理论与几何概念**——针对平面几何概念（三角形、凸多边形、整体凸集）提出 **近似最优的 Agnostic 学习器**，显著提升了时间复杂度。  
7. **动态过滤与空间下界**——通过信息论证明 **指纹过滤（Fingerprint Filter）** 的空间下界是 **最优的**，切实解决了多年来的悬而未决问题。  
8. **图划分抽样新工具**——提出 **Marked Edge Walk (MEW)**，在红区划分等实际场景中能够抽样 **非树‑spanning‑tree 分布**，突破了以往 MCMC 方法只能依赖生成树的局限。

下面对每篇论文进行**逐条解读**，并在同一方向内归纳共性、差异与亮点。

---

## Ⅱ  代表性工作及核心贡献

### 1️⃣ Combinatorial Maximum Flow via Weighted Push‑Relabel on Shortcut Graphs  

- **任务**：在有向图中计算 **精确最大流**（容量为整数 $1\ldots U$）。  
- **核心技术**：利用 **加权 Push‑Relabel** 结合 **shortcut 图**（把原图压缩成更稠密的“快捷”结构），实现 $\tilde O(n^{2}\log U)$ 的时间复杂度，接近稠密图的下界。  
- **创新点**  
  - 把 **Bernstein‑Blikstad‑Saranurak‑Tu**（FOCS’24）中留下的 $n^{o(1)}$ 因子去掉，算法更简洁。  
  - 只在 **cut‑matching game** 中使用随机性，随后通过已知工具 **确定化**，得到 **确定性 $\tilde O(n^{2})$**（对顶点容量的最大流）——首个 **近线性**（相对 $n$）且确定的算法，甚至适用于 **二分匹配**。  
- **实现**：提供完整的 C++ 实现，强调“可直接落地”，对理论与工程社区都具备高价值。  

---

### 2️⃣ Finding 4‑Additive Spanners: Faster, Stronger, and Simpler  

- **任务**：构造 **4‑加性跨距稀疏子图**（$4$‑additive spanner），保证任意两点的距离误差不超过 $4$。  
- **核心技术**：全 **确定性** 的递归层次化构造，时间上提升为 $\tilde O(\min\{mn^{3/5},\,n^{11/5}\})$，在 **稠密** 场景（$m\approx n^{2}$）显著快于此前的 $\tilde O(mn^{3/5})$ 随机算法。  
- **亮点**  
  - **边数**仍保持 $\tilde O(n^{7/5})$（与最佳已知上界持平），但实现更 **简洁、易分析**。  
  - 完全去除随机性，适合对 **可验证性** 要求高的工业网络设计。  

---

### 3️⃣ Generalized Flow in Nearly‑linear Time on Moderately Dense Graphs  

- **任务**：在每条有向边 $e$ 上有 **损耗因子 $\gamma_e>0$** 的 **广义流**（generalized flow）问题，求 **最大流** 与 **最小费用流** 的高精度解。  
- **核心技术**  
  - 使用 **随机化** 的 $\tilde O((m + n^{1.5})\cdot\mathrm{polylog}(W/\delta))$ 时间复杂度，其中 $W$ 为成本/容量/损耗的大小上界，$\delta$ 为目标精度。  
  - 引入 **新型动态数据结构** 与 **谱矩阵结果**，并在 **内点法** 框架下（Brand‑Lee‑Liu‑Saranurak‑Sidford‑Song‑Wang, 2021）实现加速。  
- **对比**：相较于旧的 $\tilde O(m\sqrt n\cdot\log^{2}(W/\delta))$，在 **中等密度**（$m = \Theta(n^{1.5})$）的图上实现 **近线性** 加速。  

---

### 4️⃣ On Algorithmic Meta‑Theorems for Solution Discovery: Tractability and Barriers  

- **任务**：**Solution discovery**：给定不可行的起始配置，透过 **相邻顶点 token 移动** 的有限步数，能否得到可行解？  
- **研究框架**：把问题表达为 **MSO$_1$, MSO$_2$, FO** 的可判定性，探索 **结构参数**（treewidth、neighborhood diversity、modulator‑to‑stars/paths、twin cover、bandwidth）对 **参数化复杂度** 的影响。  
- **正向结果**  
  - **MSO$_2$‑Discovery** 在 **treewidth** 参数下属于 **XP**（多项式时间指数于 treewidth）。  
  - **MSO$_1$‑Discovery** 在 **neighborhood diversity** 参数下是 **FPT**。  
- **负向结果**（硬度）  
  - **FO‑Discovery** 对 **modulator‑to‑stars**, **modulator‑to‑paths**, **twin cover** 均为 **W[1]‑hard**。  
  - **MSO$_1$‑Discovery** 对 **bandwidth** 参数亦为 **W[1]‑hard**。  
- **意义**：补全了 **“当预算 $b$ 不计入参数时”** 的完整 **FPT 与 W[1]** 划分，为后续 **图搜索算法** 提供了理论指引。  

---

### 5️⃣ Approximating Asymmetric A Priori TSP beyond the Adaptivity Gap  

- **任务**：在 **非对称先验旅行商问题**（每个顶点独立激活概率）中，选出一条 tour，使 **期望长度**（在随机激活后进行短路）最小。  
- **主要成果**  
  - 给出 **适应性 gap** 的 **多项式下界**，证明 **一次性（non‑adaptive）** 策略不能随意逼近最优。  
  - 通过 **一系列多项式时间归约**（到 **Hop‑ATSP** → **低直径分解** → **覆盖问题** → **有向无环图路径**），在 **准指数**（quasi‑polynomial）时间内实现 **$O(\log n)$‑近似**，**低于适应性 gap**。  
- **技术亮点**：首次将 **directed low‑diameter decomposition** 与 **covering reduction** 结合，用于 **期望优化** 的不对称路径问题。  

---

### 6️⃣ Near‑Optimal Property Testers for Pattern Matching  

- **任务**：在 **子线性时间** 内区分 **模式 $P$ 完全出现** 与 **所有出现都超过 $k$ 个 Hamming 错误** 的两种情形。  
- **贡献**  
  - 提供 **自适应** 与 **非自适应** 两类属性测试器，覆盖 **所有** 参数区间。  
  - 在 **主流 regime** $n=m+\Theta(m)$，非自适应算法时间为 $\tilde O(n/\sqrt{k})$，并给出 **匹配的下界**（即该复杂度最优至 $\mathrm{polylog}$ 因子）。  
  - 对 **稀疏差距** $n=m+o(m)$，揭示 **自适应 vs. 非自适应** 的 **显著分离**，分别达到 $\tilde O(\sqrt{(n-m+1)m/k}+n/k)$ 与 $\tilde O(\min(n\sqrt{n-m+1}/k,\sqrt{nm/k}+n/k))$。  
- **价值**：首次在 **极短文本差距** 环境下给出 **时间上最优** 的子线性算法，填补了此前仅有 **$O(n/\sqrt[3]{k})$** 的唯一子线性结果。  

---

### 7️⃣ Pattern Matching under Weighted Edit Distance  

- **任务**：在 **加权编辑距离**（每种字符配对的编辑费用不同，且每次编辑成本 $\ge 1$）下，寻找所有 **总代价 $\le k$** 的匹配起始位置。  
- **三大算法**  
  1. **通用 $\tilde O(nk)$** 时间方案——概念上最简，基于 **滑动窗口 + 动态规划** 的改进。  
  2. **度量权重、整数范围 $[0,W]$**：$\tilde O\!\bigl(n + k^{3.5}W^{4} \cdot n/m\bigr)$——利用 **度量三角不等式** 进行 **分块与加速**。  
  3. **任意权重**：$\tilde O\!\bigl(n + k^{4} \cdot n/m\bigr)$——通过 **重采样 + 近似容忍** 获得更好复杂度。  
- **对比**：在 $W=1$（即 **PMED**）时，第二种方案几乎匹配 **Landau‑Vishkin** 的最优 $O(n\sqrt{k})$，说明加权模型的复杂度并未大幅上升。  

---

### 8️⃣ Dynamic Dyck and Tree Edit Distance: Decompositions and Reductions to String Edit Distance  

- **任务**：在 **动态（增删）** 场景下维护 **Dyck 编辑距离**（括号匹配度）和 **树编辑距离**（有序标记树的变换代价）。  
- **核心贡献**  
  - 构造 **动态维护的 Heavy‑Light 分解**（history‑independent），从而把 **结构化对象** 转化为 **可维护的字符串编辑距离实例**。  
  - 对 **Dyck**：在 **$n^{o(1)}$** 更新时间内实现 **$n^{o(1)}$‑近似**（几乎精确）。  
  - 对 **树编辑距离**：  
    - 静态情况下把近似比从原先的 $n^{3/4}$ 改进到 $\tilde O(\sqrt n)$，且不再受 **常数度树** 限制。  
    - 动态情况下实现 **$n^{1/2+o(1)}$ 近似** 与 **$n^{o(1)}$ 更新**。  
  - 额外提供 **$O(k\log n)$** 近似（当真实距离 $\le k$），并给出 **$O(\sqrt{n\log n})$** 的 **确定性** 近似。  
- **应用**：实时编辑校正（LaTeX、JSON、XML）、RNA 结构预测等需要 **增量维护结构相似度** 的场景。  

---

### 9️⃣ Deterministically Simulating Barely Random Algorithms in the Random‑Order Arrival Model  

- **任务**：在 **随机顺序到达模型（ROM）** 中，利用到达顺序本身 **提取随机位**，以 **确定性** 方式模拟仅需极少随机性的在线算法。  
- **方法**  
  - 设计了 **三种 1‑bit 随机抽取过程**，最优方案在最坏情况下偏差为 $2-\sqrt2\approx0.585$（即仍保留一定 randomness）。  
  - 将抽取到的位用于 **加权区间选择、比例/一般背包、作业吞吐调度、最小最大负载** 等多种 **仅需“微随机”** 的经典在线问题。  
- **理论意义**：回答了 **“是否有问题只能通过真正的随机化在 ROM 中获得优势？”**，并通过 **构造性提取** 展示了 **确定性 ROM** 与 **随机在线** 之间的细微区别。  

---

### 🔟 Fast Agnostic Learners in the Plane  

- **任务**：对 **平面几何概念类**（三角形、$k$‑gon、整体凸集）进行 **agnostic 学习**（在噪声数据中寻找最接近的概念），关注 **时间复杂度**。  
- **结果**  
  - **三角形**：$\tilde O(\epsilon^{-6})$ 时间（样本复杂度保持最优），优于 1995 年 Dobkin‑Gunopulos 的
