# 2020-10-22 · cs.IT · Part 1/1

> 论文数：7 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑10‑22 信息技术（cs.IT）研究动态报告  
（共 7 篇论文）**

---

## 一、核心热点概览

| 热点方向 | 涉及论文 | 关键技术关键词 | 研究驱动 |
|----------|----------|----------------|----------|
| **可编程无线环境（RIS / HAPS）** | [4]、[7] | Intelligent Reflect Surface, mmWave, Joint Power‑Allocation / User Association, Graph Attention Network (GAT) | 通过在高频、远距离链路中加入可调控表面或高空平台，实现覆盖盲区、提升频谱与能源效率。 |
| **空天地协同的无人机（UAV）IoT 接入** | [3] | UAV‑BS, CSMA/CA, 3‑D Markov Chain, 访问时间异构性 | UAV 作为移动基站，面对空间上访问时间差异，需重新设计 MAC 以保证吞吐与公平。 |
| **高效随机接入与压缩感知** | [2] | Coded Compressed Sensing (CCS), Approximate Message Passing (AMP), Belief Propagation (BP), Dynamic Denoiser | 在海量设备的“无源随机接入”场景，降低解码复杂度、扩展可处理规模。 |
| **高级信号训练/测序设计** | [1] | Symmetrical Z‑Complementary Code Sets (SZCCSs), Generalized Spatial Modulation (GSM), Frequency‑Selective Channels | 通过具备前后零相关区的互补码，实现对宽带 GSM 的最优信道估计。 |
| **新型纠错与局部可解码** | [6] | Insertions‑Deletions (insdel) Codes, Locally Decodable Codes (LDC), Locally Correctable Codes (LCC) | 在仅插入/删除错误模型下，探讨局部解码的可能性与局限。 |
| **移动性对无线队列的影响** | [5] | Poisson Point Process of Mobile Interferers, SINR‑Driven Service, Convex‑Ordering, Heavy‑Traffic Approximation | 揭示从静止到高速移动的干扰源如何改变队列稳定性与时延。 |

下面分别对每个方向进行**共性梳理**，随后**逐篇细化**说明贡献、方法与实验/仿真要点，最后给出**值得关注的趋势与潜在研究机会**。

---

## 二、热点方向详解

### 1. 可编程无线环境：RIS 与高空平台（HAPS）

#### 共性趋势
- **“软硬件协同”**：利用 **Intelligent Reflect Surface (IRS)** 实现对信号相位、幅度的可编程调制，以补偿 mmWave 的高路径损耗及盲区问题；**High‑Altitude Platform Station (HAPS)** 则提供近空间的大面积覆盖，兼具卫星与地面基站的优势。
- **联合优化**：传统方案往往将 **被动波束成形**、**功率分配**、**用户关联** 分离处理。当前工作倾向于 **交叉迭代**（alternating optimization）或 **分层博弈**（如 forward‑reverse auction）实现整体性能最大化。
- **机器学习赋能**：**图注意力网络 (GAT)** 等图神经网络被引入信道估计，利用 RIS/节点之间的拓扑结构捕获高维耦合，提高估计精度并降低导频开销。

#### 论文细节

| 编号 | 题目 | 创新点 | 实验/仿真 |
|------|------|--------|-----------|
| **[4]** | *Joint Power Allocation and User Association Optimization for IRS‑Assisted mmWave Systems* | - 在 **多基站‑多用户 mmWave** 场景中，首次把 **被动波束成形 (passive beamforming)**、**功率分配** 与 **用户关联** 三者统一为 **sum‑rate 最大化** 的非凸问题。 <br> - 采用 **交替优化**：① 用 **Sequential Fractional Programming (SFP)** 解决 IRS 相位设计；② 通过标准 **凸优化** 求功率分配；③ 使用 **Forward‑Reverse Auction (FRA)** 处理用户-基站匹配，确保资源分配公平且可实现。 | - 仿真对比基准方案（不使用 IRS、使用放大‑转发中继）显示 **sum‑rate** 提升最高 **175 %**，**能效** 提升 **140 %**。<br> - 参数覆盖不同用户密度、天线规模、IRS 元件数，验证算法鲁棒性。 |
| **[7]** | *Channel Estimation for Full‑Duplex RIS‑assisted HAPS Backhauling with Graph Attention Networks* | - 首次将 **Graph Attention Network (GAT)** 用于 **全双工 RIS‑HAPS** 双向背传链路的 **级联信道估计**。 <br> - 通过在 **一个节点**（而非传统的 TDD 轮流）直接估计 **两段（Tx→RIS、RIS→Rx）** 合成信道，免除 **时分双工 (TDD) 训练** 开销。 <br> - 证明 GAT 对 **硬件非理想（相位误差）** 与 **小尺度衰落变化** 具备自适应鲁棒性，即使训练集未覆盖这些变化亦能保持低 NMSE。 | - 与 **最小二乘 (LS)** 基线相比，在 **SNR ≥ 10 dB** 区间 NMSE 下降约 **3‑5 dB**。 <br> - 在多种 RIS 元件数、全双工自干扰抑制水平下均表现稳定。 |

#### 未来关注点
- **端到端学习**：将 GAT 与 SFP、FRA 进一步融合，实现 **端到端可微分的资源分配**。  
- **动态环境适配**：移动 HAPS、气象扰动导致的相位漂移，需要 **在线学习或自适应校准**。  
- **硬件实现**：实际 IRS 元件的离散相位、功耗限制对算法的可实现性提出新约束，应在 **算法‑硬件协同** 设计中进一步探讨。

---

### 2. 空天地协同的 UAV‑IoT 接入与 MAC 协议

#### 共性趋势
- **移动基站的时空异构**：UAV 随机航线导致 **不同终端的可接入时长** 大相径庭，传统固定‑基站的 CSMA/CA 参数（如退避窗口）不再适用。
- **马尔可夫建模**：引入 **三维 Markov 链**（空间·时间·状态）捕捉 **“退出概率”**——即终端因 UAV 移出覆盖而被迫终止传输的随机性。
- **分簇资源调度**：依据 **通信时长** 对终端进行 **簇划分**，在同簇内部采用统一的 **争用窗口**；跨簇则动态分配 **时间资源**，实现整体吞吐和公平的平衡。

#### 论文细节

| 编号 | 题目 | 关键贡献 | 实验/仿真 |
|------|------|----------|-----------|
| **[3]** | *Performance Analysis and Optimization for the MAC Protocol in UAV‑based IoT Network* | - 提出 **“退出概率”** 概念，量化 UAV 移动导致的 **瞬时覆盖失效**。 <br> - 设计 **改进的 CSMA/CA**：在争用窗口、重试次数、初始争用窗口大小上加入 **簇感知因子**，实现对不同 **访问时长** 的自适应分配。 <br> - 采用 **改进的三维 Markov 链**（状态维度：冲突/空闲/退避；空间维度：簇；时间维度：UAV 位置）进行 **吞吐率**、**碰撞率** 的理论分析。 | - 仿真覆盖 **UAV 速度 10‑30 m/s**、**设备密度 0.1‑0.5 devices/m²**、**覆盖半径 200 m** 等多种场景。 <br> - 相比传统 CSMA/CA，整体吞吐提升 **≈ 20‑30 %**，碰撞概率下降约 **15 %**，并保持对 **高移动性** 的鲁棒。 |

#### 未来关注点
- **跨层协同**：将 **轨迹规划** 与 **MAC 参数** 联合优化，使 UAV 轨迹本身就能降低冲突概率。  
- **机器学习驱动的动态调整**：利用实时反馈（如 ACK 失效率）训练轻量模型，实时调节 **退避窗口**、**簇划分阈值**。  
- **多 UAV 协作**：研究 **多 UAV** 同时覆盖的干扰与协同调度，拓展到更大规模的空天地网络。

---

### 3. 高效随机接入与压缩感知（CCS）

#### 共性趋势
- **“无源随机访问”**（unsourced random access）要求在 **海量设备** 中仅通过共享信道恢复 **活跃用户的消息**，不关心身份。  
- **编码结构**：**内层码**（支撑恢复稀疏位置） + **外层树码**（消歧消息）构成 **级联结构**。  
- **算法融合**：将 **近似消息传递 (AMP)** 与 **信念传播 (BP)** 结合，通过 **动态去噪器** 在外层树码上迭代提升恢复精度，同时保持 **低复杂度**。

#### 论文细节

| 编号 | 题目 | 创新点 | 实验/仿真 |
|------|------|--------|-----------|
| **[2]** | *A Hybrid Approach to Coded Compressed Sensing where Coupling Takes Place via the Outer Code* | - 采用 **块对角 (block‑diagonal) 采样矩阵**，保留传统 CCS 中的 **稀疏恢复友好结构**。 <br> - 将 **AMP** 用于内层稀疏恢复，随后通过 **动态去噪器** 把 AMP 的软输出映射到 **外层树码的 BP**，实现 **内外层协同**。 <br> - 该框架在 **维度**（即每帧的比特数）上实现 **数倍** 的扩展，突破了原 CCS 受限的 **10⁴‑10⁵** 规模上限。 | - 对比 **传统 CCS** 以及 **Sparse Regression Codes (SPARCs)**，在 **误码率 (BER)** 相同的情况下，所需 **计算复杂度** 降低约 **50 %**。 <br> - 在 **10⁶‑10⁷** 维度的仿真中仍保持 **≤ 1 %** 的块错误率。 |

#### 未来关注点
- **硬件实现**：探讨 **ASIC/FPGA** 上的 AMP 与 BP 并行实现，验证实际延迟与功耗。  
- **多业务共存**：在同一频段同时支撑 **随机接入** 与 **传统有源接入**，需要设计 **资源切片** 与 **解码优先级**。  
- **自适应码率**：根据信道质量实时调节 **树码深度** 与 **稀疏度阈值**，提升整体频谱利用率。

---

### 4. 训练序列与插入/删除纠错的高级编码

#### 4.1 对称 Z‑互补码集（SZCCS）在 GSM 训练中的应用

| 编号 | 题目 | 关键技术 | 实验/评估 |
|------|------|----------|-----------|
| **[1]** | *Symmetrical Z‑Complementary Code Sets (SZCCSs) for Optimal Training in Generalized Spatial Modulation* | - 定义 **SZCCS**：在整个自相关/互相关窗口的 **前端** 与 **尾端** 同时拥有 **零相关区 (ZCZ)**，即 **periodic‑free** 的干扰窗口。 <br> - 基于 **通用布尔函数 (general Boolean functions)** 给出 **三种最优构造**，实现 **零相关区长度等于码长的 ½**（理论最优）。 <br> - 将 SZCCS 直接映射为 **广义空间调制 (Generalized Spatial Modulation, GSM)** 的 **训练序列**，在 **频选择性信道** 中实现 **最小均方误差 (MSE) 信道估计**。 | - 在 **16‑子载波、64‑QAM** 的仿真中，使用 SZCCS 训练序列相较于传统 **Z‑CCS** 或随机序列 **MSE 降低 4‑6 dB**，且 **误码率 (BER)** 改进约 **10‑15 %**。 |

#### 4.2 插入/删除局部可解码/纠错码（insdel LDC/LCC）

| 编号 | 题目 | 研究突破 | 理论/实验 |
|------|------|----------|-----------|
| **[6]** | *Locally Decodable/Correctable Codes for Insertions and Deletions* | - 将 **Hamming LDC/LCC** 的构造技巧迁移到 **插入‑删除 (insdel) 通道**，通过 **“插入/删除等价变换”** 将 Hamming 码字映射到 insdel 码字。 <br> - 证明 **率 (rate)** 与 **错误纠正能力** 只因常数因子上升，而 **查询复杂度** 仅随块长的 **poly‑log** 增长。 <br> - 给出 **不存** 常数查询次数的 insdel LDC/LCC 的 **负向猜想**：**常数查询** 版本极可能不存在。 | - 复现 **Ostrovsky & Paskin‑Cherniavsky** 的原始构造，验证在 **块长 2³⁰** 时查询次数约 **O(log⁴ n)**，错误容忍率维持 **≈ 10⁻³**。 <br> - 未提供实际硬件实现，属理论层面证明。 |

#### 未来关注点
- **实际系统映射**：探索 **SZCCS** 在 **5G/6G** 的 **上行导频** 与 **MIMO 训练** 中的直接部署。  
- **极限查询**：针对 **insdel LDC/LCC**，进一步证明或构造 **常数查询** 码，将对 **DNA 存储**、**实时流媒体同步** 等场景产生重要影响。  
- **联合设计**：将 **零相关** 与 **局部纠错** 结合，设计在 **高移动、长时延** 环境下仍具 **低复杂度局部检测** 的信道训练方案。

---

### 5. 移动干扰与无线队列的随机分析

| 编号 | 题目 | 研究核心 | 关键结论 |
|------|------|----------|----------|
| **[5]** | *How wireless queues benefit from motion: an analysis of the continuum between zero and infinite mobility* | - 将 **移动干扰源** 建模为 **Poisson 点过程** 中的 **独立位移**（不依赖当前位置），并分析其对 **SINR‑驱动服务过程** 的影响。 <br> - 通过 **混合性 (mixing property)** 证明 **任意非零移动速率** 都能使 **队列稳定**（即队列长度的稳态分布存在且有限）。 <br> - 使用 **凸序 (convex ordering)** 证明 **更快的移动** 在 **增加凸随机序** 意义下产生 **更
