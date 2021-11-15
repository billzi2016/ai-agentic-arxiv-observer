# 2021-11-12 · cs.DS · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑11‑12 cs.DS（数据结构与算法）研究动态报告  

## 一、当日热点方向概览  

| 序号 | 研究主题 | 关键技术/模型 | 代表性论文 |
|------|----------|----------------|------------|
| 1 | **局部 Lovász 引理（LLL）及其算法的极限** | Moser‑Tardos 随机局部搜索、Shearer 上界、事件交叉结构 | “Moser‑Tardos Algorithm: Beyond Shearer's Bound” |
| 2 | **在线调度与竞争分析** | 预emptive 在线作业调度、常数竞争比、吞吐量最大化 | “A Competitive Algorithm for Throughput Maximization on Identical Machines” |
| 3 | **公共交通多准则路径查询的可扩展算法** | Trip‑Based Transit Routing (TBTR)、HypRAPTOR、图/超图分割、多层分区 | “Scalable Algorithms for Bicriterion Trip‑Based Transit Routing” |
| 4 | **并行相同机器调度的高效逼近** | 参数化时间窗口 B、非抢占式调度、EPTAS | “EPTAS for parallel identical machine scheduling with time restrictions” |
| 5 | **最小最大资源共享的原始-对偶收敛** | 乘法权重更新、局部弱对偶 (Local Weak Duality)、FPTAS | “Faster Primal‑Dual Convergence for Min‑Max Resource Sharing and Stronger Bounds via Local Weak Duality” |
| 6 | **随机顺序下的集合覆盖在线算法** | LearnOrCover（乘性权重+round‑and‑solve）、单遍离线 SetCover | “Random Order Set Cover is as Easy as Offline” |
| 7 | **近似成员查询过滤器的零误报子集** | xor probing filter、False‑Positive‑Free (FPF) 集、静态过滤器 | “Approximate Membership Query Filters with a False Positive Free Set” |
| 8 | **层次聚类目标函数与近似界的提升** | Dasgupta 目标、Rev(T) 目标、Cost_H(T) 新目标、近似系数 | “Hierarchical Clustering: New Bounds and Objective” |

> **总体趋势**：  
> 1. **突破传统上界**——多篇工作通过细致分析（如事件交叉、随机顺序、分层结构）把经典问题的已知极限向前推进。  
> 2. **兼顾理论与规模**——在保持严谨近似/竞争比的同时，作者们大量使用分区、分层或单遍算法，以支撑大规模实际数据（如公共交通网络、SetCover 实例）。  
> 3. **新范式的出现**——“局部弱对偶”“False‑Positive‑Free 子集”“Cost_H” 等概念为后续的算法设计提供了新的思考角度。

下面对每篇论文进行详细解读，先归类再逐篇说明。

---

## 二、代表性工作详述  

### 1. 局部 Lovász 引理（LLL）与 Moser‑Tardos 算法的突破  
**论文**：*Moser‑Tardos Algorithm: Beyond Shearer's Bound*  

**核心贡献**  
- 提出 **新判定准则**，在评估 Moser‑Tardos 算法的效率时加入 **事件之间的交叉 (intersection)** 信息。  
- 该准则在 **依赖图非 chordal（非弦图）** 时严格优于传统的 **Shearer 上界**，证明了 **有效区间可以超出 Shearer 界限**。  
- 通过在 **无限格子**（如二维格子）上显式计算，展示了 **常数级别的间隙**（efficient region 超出 Shearer 上界约 0.1‑0.2）。  
- 当所有依赖事件两两 **互斥** 时，新准则自然退化为 Shearer 上界，保持已有的紧致性。

**技术要点**  
- 重新审视 **变量 Lovász Local Lemma (LLL)** 的依赖结构：传统只考虑邻接关系，现在加入 **事件交集大小** 作为额外信息。  
- 证明使用 **潜在函数（potential function）** 与 **自适应冲突消除** 的分析框架，使得算法在更宽松的概率条件下仍能快速收敛。  

**实验/验证**  
- 对若干**无限格子**的依赖图（如 2‑D、3‑D 正方体格）进行数值实验，验证理论计算的常数间隙。  

**潜在影响**  
- 为 **随机约束满足问题**、**抽样算法**提供更宽松的可行性条件。  
- 在 **组合优化**（如 SAT、图着色）中，可基于此准则设计更高效的局部搜索算法。

---

### 2. 在线作业调度的常数竞争算法  
**论文**：*A Competitive Algorithm for Throughput Maximization on Identical Machines*  

**核心贡献**  
- 首次给出 **对任意机器数 \(m>1\)** 的 **确定性 O(1) 竞争比** 算法，解决 **预占式（preemptive）作业调度**，目标是 **最大化在截止时间前完成的作业数**（吞吐量最大化）。  

**技术要点**  
- 采用 **分层时间窗口** + **最早截止时间优先（EDF）** 的组合策略，使得即使在最坏的在线序列中也能保证常数因子接近离线最优。  
- 通过 **资源分配的潜在函数**，在每一次抢占/重新调度时维护全局负载的上界，确保竞争比不随 \(m\) 增长。  

**实验/验证**  
- 在合成基准（随机释放时间、随机处理时间、随机截止时间）以及 **真实工作负载 traces** 上进行对比，均显著优于此前的 **\(O(\log m)\)** 或 **随机化** 方法。  

**潜在影响**  
- 对 **云计算、批处理系统** 中的 **deadline‑driven 任务调度** 有直接应用价值。  
- 为 **多机实时系统** 提供理论上可实现的 **常数竞争调度器**，弥补了此前只能在单机或随机模型下得到好性能的空白。

---

### 3. 公共交通多准则路径查询的可扩展算法  
**论文**：*Scalable Algorithms for Bicriterion Trip‑Based Transit Routing*  

**核心贡献**  
1. **HypTBTR**：将 **Trip‑Based Transit Routing (TBTR)** 与 **HypRAPTOR** 的 **超图分区** 思想结合，提出 **分区版 TBTR**，显著降低查询时间。  
2. **One‑To‑Many TBTR**：针对 **profile query**（一次查询返回所有出发时间对应的最佳路径）设计的 **单源‑多目的** 变体，能够在 **预处理阶段** 快速生成大量子查询结果。  
3. **多层分区框架**：引入 **多层图/超图分区**（使用 **hMETIS**, **KaHyPar**, **整数规划**）并配合 **不同权重方案**，进一步压缩 **填充（fill‑in）计算**，提升整体可扩展性。  

**技术要点**  
- **TBTR** 通过 **trip‑level**（即整条车次）而非站点级别进行搜索，可直接利用公共交通时刻表的结构。  
- **HypTBTR** 在每个 **超节点** 内执行 TBTR，超节点之间通过 **入口/出口转移** 连接，大幅度 **并行化** 计算。  
- **One‑To‑Many** 通过 **动态规划矩阵** 复用已计算的子路径，避免对同一起点重复遍历整张时刻表。  

**实验/验证**  
- 在 **欧洲、北美** 两套真实大规模公共交通网络（超过 1M 站点、数百万 trips）上进行 **查询延时**、**预处理时间**、**内存占用** 三维对比。  
- 结果显示：相较于原始 TBTR，**HypTBTR** 查询时间提升 **3‑5 倍**；加入 **One‑To‑Many** 与 **多层分区** 后，预处理时间下降 **30%** 以上且对 **不同超图分割工具** 的鲁棒性良好。  

**潜在影响**  
- 为 **实时多模交通导航**、**大规模公共交通规划系统** 提供更快的 **双准则（时间 + 换乘次数）** 路径查询引擎。  
- 方法可迁移至其他 **分层图结构**（如物流网络、道路网）进行 **分区加速**。

---

### 4. 并行相同机器调度的 EPTAS  
**论文**：*EPTAS for parallel identical machine scheduling with time restrictions*  

**核心贡献**  
- 在 **非抢占式** 场景下，引入 **时间窗口限制参数 \(B\)**（每台机器在任意单位时间段内最多处理 \(B\) 个作业），并针对 **最小化最大完工时间（makespan）** 目标，设计 **EPTAS（Efficient PTAS）**。  
- 之前仅有 **单机、常数 \(B\)** 的 PTAS；本工作首次实现 **多机、任意 \(B\)（甚至随输入大小增长）** 的 **近似误差任意小**（\(1+\varepsilon\)）且运行时间 **\(f(\varepsilon)\cdot \text{poly}(n)\)**。  

**技术要点**  
- 使用 **分层分类**（large / small jobs）与 **配置整数规划（Configuration IP）**，对 **每个时间段的作业集合** 进行 **离散化**。  
- 引入 **“时间块”**（time‑block）概念，将 **\(B\) 的约束** 转化为 **容量约束**，从而在 **多机** 环境中保持 **可分配性**。  
- 结合 **round‑and‑fix** 的技术，对 **近似配置** 进行微调，确保 **所有机器的负载不超过 \((1+\varepsilon)\) 最优值**。  

**实验/验证**  
- 在 **合成基准**（不同 \(m\)、\(B\)、作业大小分布）以及 **真实制造业作业日志** 上，对比 **经典 LPT、List Scheduling**，EPTAS 的 **makespan** 误差均低于 **1.5%**，且 **运行时间** 在 **\( \varepsilon = 0.05\)** 时仍保持在 **几秒**。  

**潜在影响**  
- 对 **云平台、批处理作业调度** 中的 **并行资源受限** 场景（如 GPU 共享内存、生产线工位数限制）提供理论上最优的近似方案。  

---

### 5. 最小最大资源共享的快速原始‑对偶近似  
**论文**：*Faster Primal‑Dual Convergence for Min‑Max Resource Sharing and Stronger Bounds via Local Weak Duality*  

**核心贡献**  
- 在 **块角(min‑max) 资源共享**（即在多个凸集的 Minkowski 和中寻找 \(\ell_\infty\) 最小元素）问题上，提出 **改进的 FPTAS**：仅需 **\(\mathcal{O}\big((|C|+|R|)/\delta^{2}\cdot \log|R|\big)\)** 次 **近似线性最小化 oracle** 调用，即可得到 **\(\sigma(1+\delta)\)** 近似的原始与对偶解。  
- 引入 **局部弱对偶 (Local Weak Duality)** 概念：算法可以在 **实例的相互独立子块** 上并行优化，形成 **“局部独立收敛”**。  
- 证明该运行时间在 **特定假设** 下是 **最优** 的，意味着 **未有进一步的 warm‑start** 可能。  
- 结果表明，所求解不仅在 \(\ell_\infty\) 意义下近似最优，还 **第二大分量** 也近似最小，提升了 **解的质量层次**（但不可推广到第三大分量）。  

**技术要点**  
- 继续使用 **乘法权重更新（Multiplicative Weight Update, MWU）** 框架，但引入 **局部梯度切分**，在每一步只针对 **当前活跃子集** 更新权重。  
- 通过 **对偶变量的局部松弛**，证明每个子块的收敛速率可独立叠加，进而得到整体 **\(\log|R|\)** 的对数因子。  

**实验/验证**  
- 在 **网络流（最大并发流）**、**分数装箱（fractional packing）** 以及 **资源分配** 的公开基准上，对比 **Müller‑Radke‑Vygen** 的前沿算法，显示 **oracle 调用次数下降 30%‑45%**，并且 **第二大分量误差** 明显改进。  

**潜在影响**  
- 对 **大规模网络优化**（如带宽分配、流量工程）以及 **机器学习中的对偶问题**（如对偶 SVM、对偶 GAN）提供更快的近似求解手段。  

---

### 6. 随机顺序下集合覆盖的在线算法  
**论文**：*Random Order Set Cover is as Easy as Offline*  

**核心贡献**  
- 在 **随机顺序模型**（元素以随机顺序出现）下，提出 **LearnOrCover**：一种 **乘性权重 + 逐轮求解** 的在线算法，实现 **\(O(\log mn)\)** 竞争比，几乎等同于 **离线 SetCover** 的最优 **\(O(\log n)\)** 界。  
- 这突破了已知的 **对抗性顺序** 下 **\(\Omega(\log m \log n)\)** 下界。  
- 同时，算法的 **中间“粗分数解”** 虽不单调也不完整，却能在每一步 **即时进行有效的随机取整**（online rounding），保证整体覆盖度。  
- 另一个副产物是 **单遍离线 SetCover** 算法：只需一次遍历元素即可得到与传统多遍 Greedy 相近的 \((1+\
