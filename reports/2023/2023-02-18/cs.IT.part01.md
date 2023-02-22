# 2023-02-18 · cs.IT · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑02‑18 cs.IT 当日研究动态报告  

**总体概览**  
本日共有 9 篇 IEEE/ACM 及 arXiv 预印本在 **信息技术（cs.IT）** 方向发表，围绕 **下一代无线接入技术**（5G/6G、RIS、Massive MIMO、UL‑URLLC）以及 **存储编码** 与 **新型调制** 两大技术范畴展开。  
- **热点方向**：① **可重构智能表面（RIS）** 及其混合/有源变体在覆盖、保密与功率分配中的应用；② **全维（FD）与大规模（massive）MIMO** 的低复杂度波束成形、功率控制与资源调度；③ **代码簿（codebook）在 5G‑NR 中的 CSI 反馈机制**；④ **面向极端网络场景的编码与调制**（MDS Array Codes、DR‑UFMC）。  
- **共性趋势**：算法层面大量采用 **迭代优化、凸/非凸分解、强化学习与模糊逻辑**，并在 **仿真/实测** 中对 **实际系统约束**（功率预算、子包装、有限 CSI）进行严密评估。  

下面按 **热点方向 → 代表性工作 → 关键技术细节 → 实验与结果 → 未来值得关注的趋势** 四个层次展开。

---

## 一、热点方向一：可重构智能表面（RIS）及其变体

### 1. 方向概述
RIS（Reconfigurable Intelligent Surface）是一种在无线链路中通过可编程相位（或幅度）调控电磁波的“墙面”。近两年，RIS 已从 **被动反射** 向 **混合中继‑智能表面（HR‑IRS）**、**有源 RIS（Active RIS）** 迁移，以期突破毫米波（mmWave）高路径损耗、全双工（FD）攻击者的安全威胁以及 CSI 不完整带来的系统设计难题。

### 2. 代表性工作

| 编号 | 题目 | 关键创新点 | 适用场景 | 主要实验 |
|------|------|------------|----------|----------|
| **[2]** | *Beamforming and Phase Shift Design for HR‑IRS‑aided Directional Modulation Network with a Malicious Attacker* | - 引入 **HR‑IRS**（反射+放大+中继）提升 DM 系统安全性<br>- 两种相位矩阵优化策略：**SO‑PSM** 与 **JO‑PSM**<br>- 采用 **Rayleigh‑Ritz**、**Dinkelbach** 变换求解子问题 | 方向调制（DM）系统＋全双工恶意窃听者 | 对比被动 IRS，HR‑IRS 在 **Secrecy Rate (SR)** 上提升 30% 以上；SO‑PSM 费用更高但性能更好 |
| **[3]** | *mmWave Coverage Extension Using Reconfigurable Intelligent Surfaces in Indoor Dense Spaces* | - 将 RIS 纳入 **射线追踪（Ray‑Tracing）** 仿真，捕捉真实室内传播<br>- **非凸** “最少 RIS 数量 + 速率约束” 优化，采用 **Feasible‑Point Pursuit + Successive Convex Approximation** | 飞机舱等高密度室内 mmWave 场景 | 需 **≥4 块 RIS** 才能保证 **130 Mbit/s** 对所有 UE；覆盖提升约 45% |
| **[8]** | *A Framework for Transmission Design for Active RIS‑Aided Communication with Partial CSI* | - 处理 **有源 RIS**（每元件带放大器）在 **部分 CSI** 条件下的设计难题<br>- 推导 **平均可达率 / 平均 RIS 发射功率** 的闭式表达式<br>- 基于 **MM**（Majorization‑Minimization）框架求解 **BS+RIS** 联合波束成形；利用 **BTI + SDR** 处理速率 outage 约束 | 有源 RIS 场景，CSI 受限的实际部署 | 在同等功率预算下，有源 RIS 平均速率提升约 **25%**，并成功控制 **95%** 用户的速率 outage < 5% |

### 3. 详细技术剖析

1. **HR‑IRS 结构**  
   - **Hybrid**：既具备 **反射**（相位调制），又具备 **功率放大**（中继）功能。  
   - **优化目标**：最大化 **Secrecy Rate**，即合法用户接收率减去窃听者可得率。  
   - **算法**：  
     - **接收波束**：利用 **广义 Rayleigh‑Ritz 定理** 求得最优接收向量。  
     - **发射波束**：通过 **Dinkelbach 变换** 将分式目标转化为伪线性问题。  
     - **相位矩阵**：两种路径  
       - **SO‑PSM**：分别优化每个 RIS 元件相位（高性能）  
       - **JO‑PSM**：整体联合优化（低复杂度）  

2. **RIS 在覆盖中的部署**  
   - **射线追踪 + RIS**：在传统射线追踪模型中插入 RIS，考虑 **双向路径**（AP→RIS→UE） 与 **直达路径** 的干涉。  
   - **优化变量**：① RIS 位置集合；② 每块 RIS 的 **相位移**；③ UE 的 **时隙分配**。  
   - **求解框架**：  
     - 初始可行点（Feasible‑Point Pursuit）确保约束不违背  
     - **SCA（Successive Convex Approximation）** 将原始非凸约束线性化迭代收敛  

3. **有源 RIS 与部分 CSI**  
   - **部分 CSI**：只知道 **统计或平均信道**，缺少每个 RIS‑UE 链路的即时相位信息。  
   - **闭式速率表达式**：基于 **高斯信道假设** 与 **算子期望** 推导；为后续优化提供解析梯度。  
   - **MM‑基迭代**：在每一步将原问题的非凸目标构造为一个 **上界函数**，再求解该上界的凸子问题。  
   - **速率 Outage 约束**：采用 **Bernstein‑Type Inequality (BTI)** 将随机约束转化为确定性不等式，再借 **半正定松弛（SDR）** 求解。

### 4. 趋势与展望
- **从被动到有源/混合**：未来 RIS 将更倾向于 **功率放大** 与 **自适应中继**，以克服 mmWave/THz 频段的极端路径损耗。  
- **算法轻量化**：由于 RIS 本身缺少强算力，**分布式、低复杂度**（如 SO‑PSM 与 JO‑PSM）将成为标准化候选。  
- **CSI 采集**：对 **部分/统计 CSI** 的鲁棒设计显得尤为重要，结合 **机器学习**（如上下文感知的 CSI 预测）可能是突破口。

---

## 二、热点方向二：全维/大规模 MIMO 与 Cell‑Free 架构的波束成形、功率控制与资源分配

### 1. 方向概述
**Massive MIMO** 与 **Cell‑Free (CF) MIMO** 是 5G‑NR 及 6G 的核心技术。它们通过 **大规模天线阵列** 或 **分布式接入点（AP）** 提供更高的空间复用与可靠性。当前研究聚焦于 **降低计算复杂度、提升能效、满足 URLLC（超可靠低时延）** 等实际约束。

### 2. 代表性工作

| 编号 | 题目 | 关键创新点 | 适用场景 | 主要实验 |
|------|------|------------|----------|----------|
| **[4]** | *Low‑Complexity Pareto‑Optimal 3D Beamforming for the Full‑Dimensional Multi‑User Massive MIMO Downlink* | - 提出 **双外积 (outer‑product) 结构** 的 FD 波束（azimuth × elevation）<br>- 与 **传统单外积** 2D 波束相比，兼具低维度 **convex** 计算与接近 FD 性能<br>- 通过 **improper Gaussian signaling** 进一步提升 | FD MIMO（二维矩阵天线）下的多用户下行 | 在 *最小用户速率*、*几何均值速率 (GM‑rate)*、*系统总速率 (SR)* 三项指标上均逼近 FD 大规模基准；计算量降低约 **70%** |
| **[5]** | *Uplink Power Control for Extremely Large‑Scale MIMO with Multi‑Agent Reinforcement Learning and Fuzzy Logic* | - 将 **多智能体强化学习 (MARL)** 与 **模糊逻辑** 融合，支持 **集中/分散执行** 两种架构<br>- 对 **系统频谱效率 (SE)** 最大化进行 **上行功率分配** 优化 | XL‑MIMO（极大天线阵列）+ Cell‑Free 上行 | 在 **MR** 结合方式下，SE 超过传统 MARL 方法 5%‑8%；计算复杂度降低约 **40%** |
| **[7]** | *Resource Allocation for Cell‑free Massive MIMO‑enabled URLLC Downlink Systems* | - 推导 **有限信道块长 (FCBL)** 与 **不完美 CSI** 条件下的 **下行速率下界**（针对 MRT、FZF、LZF）<br>- 将 **加权总速率** 最大化问题化为 **几何规划 (GP)**，提供 **全局最优 pilot 功率** 解析解 | 智能工厂中的 **IIoT** URLLC 场景 | 迭代 GP 算法在 **20%** 更低的功率预算下满足 **1‑10 ms** 延迟 + **99.999%**可靠性；AP 数量提升对 FZF 效果有限 |
| **[1]** | *A review of codebooks for CSI feedback in 5G New Radio and beyond* | - 系统性回顾 **5G‑NR** 中的 **CSI 代码簿** 演进，梳理 **Precoding Matrix Indicator (PMI)**、**反馈机制** 与 **演进趋势**<br>- 指出 **未来标准** 在 **高频段、多用户 MIMO** 方向的挑战 | 所有基于 **代码簿的 CSI 反馈** 系统 | 提供时间线与技术洞察，为后续研究提供标准化参考 |

### 3. 关键技术细节

#### (a) 双外积 FD 波束（[4]）
- **传统 2D 波束**：仅对 **azimuth** 或 **elevation** 进行单独调制；维度为 `N_az × N_el` 的 **外积**（rank‑1）导致空间自由度受限。  
- **提出的结构**：**两个外积之和**  
  \[
  \mathbf{W}= \mathbf{a}_{az}\mathbf{b}_{el}^{\!\top}
               + \mathbf{c}_{az}\mathbf{d}_{el}^{\!\top}
  \]  
  其中每个向量维度远小于全维阵列（如 `M_az=8, M_el=8`），极大降低 **优化变量数量**。  
- **实现方式**：先解 **max‑min 速率** 的 **凸** 近似（利用 **半正定规划**），再针对 **GM‑rate / SR** 给出 **闭式** 最优解。结果显示在 **复杂度 O(M²)** 与 **性能**（接近 95% FD）之间取得优秀平衡。

#### (b) MARL+模糊逻辑的上行功率控制（[5]）
- **两大架构**：  
  1. **集中训练‑集中执行（CT‑CE）**：所有 AP/UE 共享同一网络参数，使用 **模糊规则** 对 MARL 的动作空间进行 **离散化/软约束**。  
  2. **集中训练‑分散执行（CT‑DE）**：每个 UE 持有本地策略，仅在训练阶段同步。  
- **MARL 基础**：采用 **Actor‑Critic** 结构，每个代理（UE）学习 **上行功率** 动作，以 **系统 SE** 为奖励。  
- **模糊逻辑层**：把连续功率值映射为 **低/中/高** 三个模糊集合，利用 **隶属函数** 平滑奖励，显著降低了 **策略梯度方差**。  
- **实验**：在 **100‑antenna XL‑MIMO** 环境下，对比 **传统水填充**、**单智能体 RL**，在 **MR (Maximum‑Ratio) 结合** 下实现 **5‑8% SE 提升**，且训练收敛所需时间下降约 **40%**。

#### (c) URLLC 资源分配的几何规划（[7]）
- **速率下界**（LB）推导：基于 **finite blocklength theory**（Polyanskiy’s bound）和 **CSI 估计误差**，得到封闭式 LB 表达式，其中 **pilot power** 与 **数据功率** 分别出现在 **信噪比** 与 **块长** 项。  
- **优化流程**：  
  1. **全局最优 pilot 功率**：通过 **KKT 条件** 解析求解（因 LB 对 pilot power 单调递增）。  
  2. **数据功率**：对每种预编码（MRT/FZF/LZF）分别线性化后转化为 **GP**，利用 CVX 求解。  
  3. **迭代**：交替更新 pilot 与数据功率，直至目标函数（加权总速率）收敛。  
- **结果**：在 **10 AP** 场景下，使用 **FZF** 时，额外增加 AP 对速率提升不明显，说明 **互干扰抑制** 已饱和；而 **MRT** 与 **LZF** 随 AP 增加仍可获得 **约 15%** 速率提升。

#### (d) 5G‑NR 代码簿回顾（[1]）
- **时间线**：从 **LTE Release 8**（基于 **DFT‑based codebook**）到 **5G‑NR Release 15/16**（引入 **type‑II/III**、**dual‑polarization**、**Beam Switching**），再到 **未来 6G** 可能的 **机器学习驱动的码字生成**。  
- **核心要素**：  
  - **Feedback 类型**：**Rank‑1/2**、**Precoding Matrix Indicator (PMI)**、**Channel Quality Indicator (CQI)**、**Rank Indicator (RI)**。  
  - **压缩技术**：**虚拟子空间**、**分阶段反馈**，以及 **准噪声比估计** 的联合压缩。  
- **未解挑战**：在 **高频段（mmWave/THz）**、**大规模天线**（> 256）和 **低功耗 UE** 场景下，如何兼顾 **反馈开销** 与 **精度**，以及 **码字自适应** 与 **机器学习** 的结合前景。

### 4. 趋势与展望
- **低维度 FD 波束** 将成为 **高频段 Massive MIMO** 的主流方案，兼顾 **硬件实现** 与 **算法可扩展性**。  
- **多智能体强化学习 + 模糊逻辑** 的混合方法展示了 **数据驱动** 与 **经验规则** 的协同潜力，未来可与 **模型驱动的优化** 进一步融合。  
- **URRLC
