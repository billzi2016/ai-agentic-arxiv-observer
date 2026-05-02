# 2026-04-29 · cs.DS · Part 1/1

> 论文数：11 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2026‑04‑29 cs.DS 每日研究动态报告  
**共 11 篇论文（全部为理论计算机科学）**  

### 一、热点方向概览

| 方向 | 主要研究对象 | 关键技术 | 本日代表性工作 |
|------|--------------|----------|----------------|
| **字符串/序列结构化分解** | 单串的运行（run）压缩表示 | 线性‑时可逆的 **双向跑‑剥**（bilateral run‑peeling） | Flashback（论文 [1]） |
| **学习‑增强在线算法** | FIFO 缓冲区管理、在线调度 | 预测误差度量、**输出‑基**误差、缓冲清除机制 | Asymptotically Robust Learning‑Augmented Algorithms（[2]） |
| **图的距离查询与近似结构** | 距离 oracle、spanner、emulator、直径近似、度量嵌入 | **Stretch**、路径报告、局部最重边、HST、Thorup‑Zwick 技术 | Path‑Reporting Vertex‑Label Distance Oracles（[3]）<br>Weighted Emulators with Local Heaviest Edges Stretch（[6]）<br>New Diameter Approximations via Distance Oracle Techniques（[10]）<br>Online Monotone Metric Embeddings（[8]） |
| **几何交叉图中的子指数算法** | 类似大小的肥对象交叉图 | **弱平方根现象**、α‑modulator 参数、分离子结构 | Small Independent Sets versus Small Separator（[4]） |
| **组合优化的近似/不可约性** | 独立集重配置、最大平衡双团、独立集重配置近似极限 | 多项式近似、FPT‑近似、硬度下界 | On (In)approximability of MaxMin Independent Set Reconfiguration（[5]）<br>Improved Approximation Algorithm for Maximum Balanced Biclique（[9]） |
| **隐私保护的线性规划求解** | 正线性规划（packing / covering） | **差分隐私**、稠密乘法权重、正则化对偶 | Solving Positive Linear Programs with Differential Privacy（[7]） |
| **时变图的稀疏连通设计** | 时间图（temporal graph）连通性需求 | 反馈顶点集、强连通性判定 | Designing Sparse Temporal Graphs Satisfying Connectivity Requirements（[11]） |

> **总体趋势**：  
> 1. **结构化近似**（距离 oracle、spanner、emulator）继续向“路径可报告”“局部误差控制”等方向深化，且出现 **跨领域的技术融合**（如把 Thorup‑Zwick 的距离 oracle 用于直径近似的去随机化）。  
> 2. **学习‑增强与鲁棒性**并行发展：在传统最坏案在线算法上引入预测，并通过新颖的误差度量实现 **渐进一致性 + 最坏案稳健**。  
> 3. **子指数算法在几何图上的新范式**：从“平方根现象”向 **弱平方根现象** 迁移，提出 **α‑modulator**，为更多几何交叉图提供统一的框架。  
> 4. **隐私约束下的优化**仍聚焦正 LP，利用 **稠密乘法权重** 与正则化对偶视角实现更紧的约束违反控制。  
> 5. **时变图的稀疏化** 则把图论的经典反馈顶点集合概念引入时间维度，得到几乎最佳的边数下界。

下面依据每一方向，对每篇论文做 **完整的技术解读**，并对 **共同点与差异** 进行对比。

---

## 二、方向‑细分与代表性工作

### 1. 字符串结构化分解 —— **Flashback**

**核心贡献**  
- 提出 **Flashback**：一种**可逆的双向跑‑剥**（bilateral run‑peeling）分解。对长度为 $n$ 的字符串，以 sentinel 包裹后，迭代去除**最长前缀**和**最长后缀**的**相同字符块**（run），每一次记录为一个**双向 token**。  
- **时间空间复杂度**：分解与重构均为 **O(n)**。  

**关键理论**  
- **Run‑Pairing 定理**：Flashback 等价于把第 $i$ 条前缀 run 与第 $i$ 条后缀 run 配对（$i=1,2,\dots$），得到精确的 token 数 $1+\lfloor r/2\rfloor$，其中 $r$ 为最大 run 数。  
- **结构性蕴含**（作为推论）  
  1. **不可约核**（irreducible peeling kernel）至多只使用两种符号。  
  2. **回文判定**：仅当其 run‑length 编码对称且 run 数为奇数时为回文。  
  3. **有限状态映射**：分解结果的语言可用有限状态机完整描述。  
  4. **局部修改**：改动任意一条 run 长度，只会影响恰好 **一个** content token。  

**任务场景**  
- 适用于需要 **线性时间的字符串压缩、回文检测**，或在 **流式文本分析** 中对字符块进行快速分段。  

**创新点**  
- 与传统的 **run‑length encoding**（RLE）不同，Flashback 通过 **双端配对** 实现 **最小 token**（理论下界）并保留可逆性。  
- **输出‑基误差**概念（后文在学习‑增强算法中出现）在此首次用于 **字符串结构度量**，为后续近似或验证提供新基准。

---

### 2. 学习‑增强在线算法 —— **Asymptotically Robust Learning‑Augmented Algorithms for Preemptive FIFO Buffer Management**

**问题定义**  
- **FIFO 缓冲区管理**：有限容量 $B$ 的缓存只能以 **先进先出** 顺序发送数据包。在线算法在不知道未来到达序列的情况下，可 **抢先**（preempt）丢弃已缓存的包，以防止后续更有价值的包被阻塞。  

**算法概览**  
- **学习‑增强模型**：假设拥有 **预测**（预测每个到达时刻对应的最优调度），但预测可能有误。论文引入 **output‑based prediction error metric** $\eta$，该指标只在 **实际被发送的包** 上衡量误差，避免因容量限制导致的“无意义”错误计入。  

**技术要点**  
1. **1‑consistency**：当预测完美（$\eta=0$）时，竞争比（competitive ratio）为 **1**（即最优）。  
2. **$\eta$‑smoothness**：竞争比随误差线性平滑增长：$CR \le 1 + O(\eta)$.  
3. **$\sqrt{3}$‑robustness**：即使预测极度错误，竞争比收敛至 **$\sqrt{3}\approx1.732$**，这正是 2009 年 Englert & Westermann 为纯在线算法给出的 **最优下界**。  
4. **缓冲清除策略**：在检测到误差超阈值时，算法立即 **清空缓存** 并转入传统 $\beta$‑competitive 备选算法，从而保证 **渐进鲁棒性**。  

**通用框架**  
- 替换备选模块为任意 **$\beta$‑competitive** 在线算法，即可得到 **$\beta$‑robust** 的学习‑增强方案。  

**理论价值**  
- 首次在 **FIFO 预抢** 场景提供 **同时满足一致性、平滑性、最差案鲁棒性** 的三重保证。  
- **输出‑基误差** 为其他受容量限制的在线调度（如缓存、调度、网络拥塞）提供了可借鉴的误差衡量方法。  

**实验**  
- 该工作为全理论贡献，未报告实验。  

---

### 3. 图的路径报告距离 oracle 与相关结构  

#### 3.1 路径报告的 **Vertex‑Label Distance Oracle**（论文 [3]）

**背景**  
- **距离 oracle**：针对任意两点 $(u,v)$ 快速返回近似最短距离；**Path‑reporting** 进一步返回对应路径。  
- **Vertex‑label**：每个顶点带有标签 $\lambda\in L$，查询形式为 $(v,\lambda)$，目标是到 **最近同标签** 顶点的距离。  

**新成果**  
| 方案 | Stretch | 查询时间 | 空间 (近似) | 是否 Path‑Reporting |
|------|----------|----------|--------------|----------------------|
| (A) 轻度增量版 | $(4k-5)(1+\epsilon)$ | $O(k)$ | $O\!\big(n^{1+o(1)}\ell^{1/k}\big)$ | ✅ |
| (B) 最佳 Stretch 版 | $2k-1$ | $O\!\big(\ell^{1/k}\log n\big)$ | $O(k n \ell^{1/k})$ | ✅ |

- **方案 (A)** 只在 **stretch** 上略高于已有结果，却 **实现路径报告**；空间几乎线性（$n^{1+o(1)}$）并对标签数 $\ell$ 只出现 **$1/k$ 次根**。  
- **方案 (B)** 将 **stretch** 拉回 **$2k-1$**（与原始 TZ01 oracle 同等），代价是查询时间出现 **$\ell^{1/k}$** 因子。  

**技术要点**  
- 通过 **层次标签抽样** 与 **簇中心** 的组合，实现 **标签‑层级分层**，并在每层维护 **路径指针**（用于报告完整路径）。  
- 对 **空间上** 采用 **稀疏覆盖**（sparsification）技巧，使得每个顶点只保存 $O(1)$ 条跨层路径信息。  

**意义**  
- 为 **标签依赖的路由、社交网络的兴趣匹配** 以及 **属性查询数据库** 提供了 **可视化**（路径）而非仅距离的答案。  

#### 3.2 加权 **Emulator** 与局部最重边 **Stretch**（论文 [6]）

**概念回顾**  
- **Emulator**：对原图进行稀疏化（保留不完整的边），但保证两点之间的最短路径长度在 **乘性 + 加性** 两方面均受限。  
- **Local Heaviest Edges Stretch**：用路径上 **第 $i$ 重最重边** $W_i$ 来刻画加性误差，兼顾 **权重分布** 而非单一最大边。  

**核心构造**  
- 对任意整数 $k$，构造 **$\big(2\lfloor k/2\rfloor-1,\; 2\lceil k/2\rceil\cdot W_1 + \dots\big)$‑emulator**，边数 $\tilde O\!\big(n^{1+1/k}\big)$.  
- 当 $k$ 为偶数时得到 **$(k-1,\; kW_1+(k-4)W_2)$‑emulator**；奇数时为 **$(k-2,\;(k+1)W_1+(k-3)W_2)$‑emulator**。  

**创新点**  
- 以 **$W_1$ 与 $W_2$**（路径上最重和次重边）为基准的 **局部加性误差**，显著优于传统的 **全局 $+c$** 加性误差，尤其在 **权重跨度大** 的图中表现更佳。  
- 对 **距离 $\delta \le O(3^{k^2})$** 的点对，提供比 Thorup‑Zwick **$+\tilde O(\delta^{1-1/k})$** 更紧的上界。  

**潜在应用**  
- **网络路由的轻量化近似**（只保留关键链路），以及 **距离查询的预处理**（在大权重网络中保留重要瓶颈边）。  

#### 3.3 直径近似的 **去随机化**（论文 [10]）

**问题背景**  
- **图直径**（最长最短路径）的近似是 **细粒度复杂性** 中的核心硬问题。现有最佳 **随机化** 算法基于 Cairo‑Grossi‑Rizzi（CGR）框架，无法得到确定性保证。  

**主要突破**  
1. **从 Thorup‑Zwick $(2k-1)$‑approx distance oracle** 出发，证明 CGR 的 **核心子程序** 正好等价于在该 oracle 上做一次查询。  
2. 通过 **Thorup‑Zwick 的确定性构造**（使用 **层次采样+局部搜索**），实现 **CGR 的去随机化**，得到 **第一条确定性直径近似 trade‑off**（时间/空间/近似比的三元组）。  
3. 进一步 **去随机化** 了 Thorup‑Zwick 以及后续的 **跳表/层次簇** 技术，推广到 **各种最短路近似**（如 $+2$‑spanner、$(1+\epsilon)$‑approx 距离 oracle）中。  

**技术亮点**  
- **结构化重用**：将 **distance oracle** 的层级采样结构直接映射为 **直径近似** 所需的 “代表点集合”。  
- **误差累积控制**：通过 **精细的层间误差分析**，确保在去随机化后仍保持 **最优的渐进竞争比**。  

**意义**  
- 打破了**随机化是直径近似不可避免的误区**，为 **安全/可靠系统**（需确定性时间保证）提供了实用工具。  

#### 3.4 在线 **单调** 度量嵌入（论文 [8]）

**模型创新**  
- **传统在线嵌入**：点一旦映射后距离只能保持或增大。此模型导致 $\Omega(\min(n,\log n\log\Delta))$ 的下界。  
- **单调嵌入**：允许嵌入后 **距离单调递减**（不增大），即随时间可以“拉近”。此放宽仍保持 **单调性**，兼容几乎所有基于距离的在线算法（如在线 Steiner 树）。  

**主要结果**  
- 对 **HST（层次分离树）** 目标空间，可实现 **$O(\log^2 n)$** 的失真（distortion），显著优于传统 $\Omega(\log n\log\Delta)$。  
- **动态单调嵌入**（点可加入/删除）在 **概率** 版本下实现 **$O(l\log l)$** 失真，其中 $l$ 为当前在场点数；下界 $\Omega(l)$ 表明该结果几乎最优。  

**技术概览**  
- 设计算法 **逐层维护 HST 层级**，在新点加入时只在其所在的子树内部进行 **距离收缩**，保证已嵌入的点对距离不增大。  
- 对 **离线** 部分使用 **随机分层** 技巧，使得期
