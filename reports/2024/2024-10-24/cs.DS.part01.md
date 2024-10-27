# 2024-10-24 · cs.DS · Part 1/1

> 论文数：13 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑10‑24 cs.DS 研究动态报告**  
（共 13 篇新稿，涵盖在线算法、组合优化、图结构标签、概率分布检验、约束满足问题及大规模图划分等多个热点）

---

## 一、热点方向概览

| 方向 | 代表性论文（题目） | 关键技术 | 主要贡献 |
|------|-------------------|----------|----------|
| **在线供应链/网络设计** | 1. *Putting Off the Catching Up…*  2. *Stronger adversaries grow cheaper forests…* | 在线贪心 + 对偶拟合、半适应对手模型 | 首个同时考虑持有成本与延迟成本的 **在线 Joint Replenishment Problem (JRP)**；改进 **在线 node‑weighted Steiner forest** 竞争比至 $O(\log k\log n)$ |
| **组合优化近似 & 计数复杂性** | 3. *Counting Locally Optimal Tours…* 4. *Recognizing Sumsets is NP‑Complete* 6. *Deterministic (2/3‑ε)‑Approximation of Matroid Intersection* 7. *Packing Short Cycles* 10. *Matching Composition and Efficient Weight Reduction* 13. *Overcoming Non‑Submodularity: Towards Constant Approximation for Network Immunization* | #P‑完整性证明、NP‑完整性归约、改进的贪心/分解/子线性查询、结构性“deviation from submodularity” | 首个将 **2‑opt Tour** 计数归为 #P‑完全；证明 **Sumset 识别** NP‑完全；在 **Matroid Intersection** 上得到 $O(n/ε+r\log r)$ 近线性独立性查询的 $(2/3‑ε)$ 近似；对 **短循环包装** 给出固定 $k$ 的多项式算法并在平面图上获得 FPT 结果；提出 **matching composition lemma** 为动态加权匹配降权提供统一框架；展示 **网络免疫** 在稀疏扩散模型下的常数因子近似。 |
| **图查询/标签 & 切分** | 5. *Deterministic Edge Connectivity and Max Flow using Subquadratic Cut Queries* 8. *Connectivity Labeling Schemes for Edge and Vertex Faults via Expander Hierarchies* 12. *Tera‑Scale Multilevel Graph Partitioning* | 子二次 cut‑query、指数级 Expander 层次结构、压缩图表示 & 并行标签传播 | 首个 **子二次** cut‑query 计算全局最小割及 $s$‑$t$ 最大流；多项式改进的 **故障容错标签**（边/点）实现 $\tilde O(\sqrt f)$ 位或 $O(f^2\log^2 n)$ 位的标签；在 **万亿规模**图上实现多层次划分，峰值内存降低至原来的 $1/16$，单机 8 分钟完成。 |
| **分布式概率模型检验** | 9. *Testing Support Size More Efficiently Than Learning Histograms* | Chebyshev 多项式逼近、精细抽样复杂度分析 | 证明 **支持大小测试** 的样本上界为 $O\!\big(\frac{n}{\epsilon\log n}\log\frac1\epsilon\big)$，显著好于学习完整直方图的 $\Theta(\frac{n}{\epsilon^2\log n})$。 |
| **约束满足问题（CSP）** | 11. *Min‑CSPs on Complete Instances* | 稠密实例结构、准多项式算法、复杂度划分 | 首个在 **完全实例**（每 $k$‑元组都有约束）上得到 **Min‑2‑SAT** 常数近似；为所有布尔 $k$‑CSP 提供准指数（quasi‑poly）时间算法，并给出字母表/元数划分的硬件/易解边界。 |

> **整体趋势**：  
> 1. **在线竞争比** 正在从 $O(\log^2)$ 向 $O(\log)$ 逼近极限，且对手模型从全适应扩展到 **半适应**，揭示了更细致的对抗力分析手段。  
> 2. **近线性/子二次查询** 成为大规模图算法的新标准，尤其在 **cut‑query** 与 **标签方案** 中体现。  
> 3. **结构性近似**（如 “deviation from submodularity”）正被用于克服传统近似的理论瓶颈，使得在**非次模**目标上也能获得常数因子保证。  
> 4. **极限规模实验**（万亿边）与 **内存压缩技术** 已从学术概念转向可运行的系统，实现了从“理论可行”到“工业部署”的跨越。

---

## 二、代表性工作详细解读

### 1. 在线供应链与网络设计
#### 1.1 *Putting Off the Catching Up: Online Joint Replenishment Problem with Holding and Backlog Costs*
- **问题背景**：传统 JRP 只考虑固定的订单费用；本稿加入 **持有成本（holding）** 与 **延迟成本（backlog）**，更贴近实际零售商的库存与交付决策。
- **模型要点**：每条需求都有 **到达时间** 与 **软截止期限**；提前交付产生持有费用，逾期交付产生延迟费用；一次服务的固定费用不随订单量变化，只随包含的物品种类计费。
- **算法创新**：设计了基于 **贪心** 的线上算法，并用 **对偶拟合** 证明其 **30‑competitive**（即成本不超过最优离线解的 30 倍）。关键子算法是对单品情况的 **3‑competitive** 方案。
- **意义**：首次在 **持有+延迟** 双重费用模型下提供多品项的在线近似，填补了此前仅针对 **make‑to‑order**（Buchbinder et al., 2013）或 **make‑to‑stock**（Bienkowski et al., 2014）特例的空白。

#### 1.2 *Stronger adversaries grow cheaper forests: online node‑weighted Steiner problems*
- **问题背景**：在 **节点加权 Steiner 森林** 中，需要连接若干需求对，费用取决于选中节点的权重；该问题在网络设计、路由等场景广泛出现。
- **技术突破**：
  - 引入 **半适应对手（semi‑adaptive adversaries）**：对手在在线阶段只能部分看到算法的随机选择，从而更真实地模拟实际不确定性。
  - 在此模型下，提出 **随机化在线算法**，竞争比提升至 **$O(\log k \log n)$**，几乎匹配已知下界并比之前的 **$O(\log^2 k \log n)$**（Hajiaghayi et al., 2017）提升一个对数因子。
  - 同时得到 **prize‑collecting**（奖惩）版本的同阶改进。
  - 作为副产品，给出首个 **确定性 $O(\log |C|\log |F|)$** 竞争比的 **非度量设施选址（non‑metric facility location）** 算法。
- **影响**：阐明了对手模型对竞争比的极限，提供了更强的理论工具，可直接迁移到其他在线网络构造问题。

### 2. 组合优化近似与计数复杂性
#### 2.1 *Counting Locally Optimal Tours in the TSP*
- **核心**：证明在完整图上计数 **2‑opt**（局部最优）旅行商路线的难度是 **#P‑完全**，即无法在多项式时间内精准计数（除非 #P = FP）。
- **额外结果**：对随机 TSP 实例给出 **期望上界** $O(1.2098^n\sqrt{n!})$，并依据数值实验猜测真实上界更接近 $O(\sqrt{n!})$（即总路线数的平方根）。
- **科普解释**：2‑opt 是常用局部搜索改进方法；该工作表明即使只想知道“有多少局部最优解”，也在计算上极其困难。

#### 2.2 *Recognizing Sumsets is NP‑Complete*
- **问题定义**：给定整数集合 $S$，判定是否存在集合 $A$ 使得 $A+A=S$（即 $S$ 为两集合之和）。
- **结果**：在整数域和任意有限域上证明该决定问题是 **NP‑完全**，并在 ETH（指数时间假设）下给出 **$2^{\Omega(n^{1/4})}$** 的时间下界。
- **意义**：否定了在 **多项式或线性时间** 内识别 **Sumset** 的可能性，回答了 Granville（2007）提出的开放问题。

#### 2.3 *Deterministic (2/3‑ε)‑Approximation of Matroid Intersection Using Nearly‑Linear Independence‑Oracle Queries*
- **模型**：两个同域 **matroid** $\mathcal M_1,\mathcal M_2$，目标是找最大公共独立集（大小 $r$）。
- **贡献**：
  - **查询复杂度**：只需 $O(\frac{n}{\varepsilon}+r\log r)$ 次 **independence‑oracle** 调用，即几乎线性。
  - **近似保证**：获得 $(2/3-\varepsilon)$ 比例的解， 对任意 $\varepsilon>0$ 有效。
  - **实现技巧**：在已知的 **$(1-\varepsilon)$-approx**  $\tilde O(n\sqrt r/\varepsilon)$ 算法上 **提前终止**，并在 **半流式（semi‑streaming）** 模型中实现 $O(1/\varepsilon)$ 次遍历。
- **影响**：在只允许少量独立性查询的场景（如大规模网络子结构优化）中提供了实用的高效近似。

#### 2.4 *Packing Short Cycles*
- **两类问题**：
  1. **Min‑Sum Cycle Packing**：在加权无向图中找 $k$ 条 **顶点不相交**（或 **边不相交**）循环，使总权重最小。
  2. **Shortest Cycle Packing**：特殊情形，要求每条循环本身是 **最短路径环**。
- **结果**：
  - 对固定 $k$，**Min‑Sum** 可在多项式时间解决；对参数化 $k$，证明 **W[1]‑hard**（除非 FPT= W[1]）。
  - 对 **Shortest Cycle Packing**，在 **加权平面图** 上证明 **FPT**（参数 $k$），并给出 **多项式核**（edge‑disjoint 版）在平面图上的大小。
- **意义**：厘清了循环包装问题在不同图类与参数化设定下的可计算性边界，为网络路由、DNA 循环检测等实际任务提供理论依据。

#### 2.5 *Matching Composition and Efficient Weight Reduction in Dynamic Matching*
- **核心难点**：在 **动态**（插删）图中维护 **$(1-\varepsilon)$-近似最大加权匹配（MWM）**，且权值范围可能非常大（多项式于 $n$）。
- **技术创新**：
  - **Matching Composition Lemma**：将 MWM 分解为若干子匹配的组合，使得在 **权重范围** 从 $\operatorname{poly}(n)$ 缩减到 $\operatorname{poly}(1/\varepsilon)$，代价仅是 **加性 $\operatorname{poly}(1/\varepsilon)$** 的更新时间。
  - 与 **Bernstein‑Dudeja‑Langley**（STOC 2021）在 *最大基数匹配* 的动态近似配合，可把 **加权** 问题转为 **无权** 情形，得到 **乘性 $\operatorname{poly}(1/\varepsilon)$** 更新代价的完整解答。
  - 该框架同样适用于 **流式、共享内存、MPC** 等并行模型，并可用于 **有向图的加权分数匹配** 的动态四舍五入。
- **意义**：统一了加权动态匹配的 **降重** 与 **近似保持** 两大难题，是该方向的里程碑。

#### 2.6 *Overcoming Non‑Submodularity: Towards Constant Approximation for Network Immunization*
- **问题**：在传播模型（如 SIR）中选取 $k$ 个节点进行 **免疫**，目标是 **最大化阻止的感染数**。此目标函数 **既非次模也非超模**，导致传统贪心近似失效。
- **突破**：
  - 将免疫目标写成 **期望**（对所有确定性扩散实例求和），虽然部分项不具次模性，但 **整体偏离次模性有界**。
  - 利用该“**bounded deviation from submodularity**”，证明 **经典贪心** 在 **稀疏传播网络**（边数 $O(n)$）上仍可得到 **常数因子** 近似（与传统 Influence Maximization 类似的 $1-1/e$）。
  - 该近似适用于多种免疫设置（如单轮/多轮、不同传播模型）。
- **价值**：首次在 **非次模** 目标上提供 **常数因子** 保证，为公共卫生、信息安全中的防疫策略提供了可行的算法框架。

### 3. 图查询、标签与大规模划分
#### 3.1 *Deterministic Edge Connectivity and Max Flow using Subquadratic Cut Queries*
- **模型**：**cut query**：对任意顶点子集 $S$，系统返回跨 $S$ 与 $\bar S$ 的边数（即割的大小）。
- **成果**：
  - 只用 $\widetilde O(n^{5/3})$ 次查询即可求 **全局最小割**。
  - 同时实现 $s$‑$t$ **最大流**（流值 $\widetilde O(n)$）的相同查询复杂度。
  - 给出 **expander decomposition** 与 **isolating cut** 的高效 cut‑query 实现，可独立用于其他子线性查询算法。
- **意义**：在 **查询受限** 环境（如分布式网络监控、隐私保护的图查询）中实现了前所未有的 **子二次** 复杂度。

#### 3.2 *Connectivity Labeling Schemes for Edge and Vertex Faults via Expander Hierarchies*
- **任务**：为每个顶点/边分配 **短标签**，仅凭标签判断在最多 $f$ 条 **边/点故障** 后 $s$ 与 $t$ 是否仍连通。
- **主要结果**：
  - **确定性边故障标签**：$\tilde O(\sqrt f)$ 位（显著优于此前的 $O(f\log n)$ 只在指数时间可构造的结果）。
  - **确定性点故障标签**：$O(f^4\log^{7.5} n)$ 位（改进自 $O(f^7\log^{13} n)$）。
  - **随机化方案**：边故障 $O(\min\{f+\log n, \log^2 n\log f\})$ 位；点故障 $O(f^2\log^6 n)$ 位，逼近已知下界 $\Omega(f)$。
- **技术核心**：构造 **改良的 Expander 层次结构**；采用 **Reed–Solomon** 分布式编码压缩标签信息。
- **应用**：容错路由、分布式存储、网络诊断等系统，可在低通信成本下实现快速连通性查询。

#### 3.3 *Tera‑Scale Multilevel Graph Partitioning*
- **背景**：平衡划分（Balanced Partitioning）是大规模并行计算、社区检测等的基石；传统多层划分算法受 **内存瓶颈** 限制。
- **创新**：
  - **并行标签传播聚类** 与 **图收缩** 只使用 $O(n)$ 辅助
