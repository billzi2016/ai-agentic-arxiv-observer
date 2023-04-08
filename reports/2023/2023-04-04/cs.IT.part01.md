# 2023-04-04 · cs.IT · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑04‑04 cs.IT 每日研究动态报告  

**报告宗旨**：基于 arXiv 当日 9 篇论文的标题与摘要，系统梳理本日信息技术（IT）领域的研究热点、代表性工作、创新方法以及未来值得关注的趋势。报告严格遵循原文信息，避免任何未在摘要中出现的推断或补充，专有名词、模型、数据集及算法名称均保留英文原文。

---

## 一、热点方向概览  

| 序号 | 方向 | 涉及论文 | 核心关键词 |
|------|------|----------|------------|
| 1 | **短块长编码与误差控制** | [1]、[5]、[4] | PAC Codes、循环码、OTFS、ZP‑OTFS、低 PAPR、波形重构（Wavelet） |
| 2 | **联合感知与通信（JSC / JCS / ISAC）** | [2]、[3]、[8] | UAV‑JSC、CD‑OFDM、协同感知、信息‑感知协同、信息论多接入、D2D |
| 3 | **智能/可重构表面（IRS / RIS）在安全与系统层面的协同设计** | [6]、[7] | 深度学习、物理层安全、相位矩阵、单元格‑层级设计、功耗‑复杂度权衡 |
| 4 | **信息时效性（Age‑of‑Information）在多跳网络中的分析** | [9] | 版本 Age、renewal 过程、半鞅表示、方差‑线性关系 |
| 5 | **能量‑信息协同传输（SIET）** | [4] | 能量收集函数、离散采样、波let 重建、软阈值估计 |

整体来看，**“通信与感知/能量的深度融合”** 与 **“新型物理层结构（IRS/RIS）”** 仍是本日最活跃的两大研究聚焦；与此同时，**短块长编码** 与 **信息时效性** 也通过理论深化与系统优化呈现出新的突破。

---

## 二、代表性工作详解  

### 1. 编码与误差控制  

#### 1.1 PAC Codes 与循环码的等价新视角  
- **论文**：Polarization‑Adjusted Convolutional (PAC) Codes as a Concatenation of Inner Cyclic and Outer Polar‑ and Reed‑Muller‑like Codes  
- **核心贡献**：证明了 PAC Codes 可视为 **内部循环码 + 外部极化/Reed‑Muller 类码** 的级联结构。利用循环码的代数特性，作者给出 **最小距离** 上的严格比较，表明 PAC Codes 在短块长 regime 下的 **最小距离** 优于传统极化码和 Reed‑Muller 类码。  
- **技术要点**：  
  1. 将 PAC 编码过程分解为循环码的 **卷积** + 极化/RM 样式的 **外部映射**。  
  2. 通过循环码的代数结构（如生成多项式、循环平移不变性）推导出 **距离提升**。  
- **实验/验证**：未在摘要中给出仿真细节，主要以理论推导为主。  

#### 1.2 ZP‑OTFS 的低 PAPR 通道估计  
- **论文**：Low‑PAPR Joint Channel Estimation and Data Detection in ZP‑OTFS System  
- **核心贡献**：针对 **OTFS**（时频双域调制）在高功率峰值（PAPR）与导频开销方面的瓶颈，提出 **Zero‑Pad OTFS（ZP‑OTFS）** 以及 **两步通道估计**：  
  1. 在 **delay 轴的零行** 中插入导频，显著降低导频数量。  
  2. 采用该导频的 **零填充结构** 抑制 PAPR。  
- **实验**：仿真表明在高 SNR 条件下 NMSE 与 BER 均优于传统 **嵌入式导频** 方法，验证了 **低 PAPR + 高精度估计** 的协同效益。  

#### 1.3 基于 Wavelet 重建的 SIET 设计  
- **论文**：Information and Energy Transmission with Wavelet‑Reconstructed Harvesting Functions  
- **核心贡献**：在 **Simultaneous Information and Energy Transmission (SIET)** 场景下，能量收集电路的非线性导致 **收集函数不可直接获得**。作者采用 **Wavelet** 对实验采样点进行函数重建，分别讨论 **无噪声** 与 **有噪声** 两种采样情形：  
  - **无噪声**：随着采样点数量增大，使用 **Wavelet‑reconstructed** 函数设计的 SIET 系统的能量/信息损失趋于 **零**（渐近消失）。  
  - **有噪声**：通过 **软阈值** 对 Wavelet 系数去噪，仍保持 **与无噪声情形同阶的渐近损失**，且能量损失在对数因子上接近 **最优**。  
- **意义**：为实际 SIET 系统提供了一套 **基于有限采样**、可实现的 **函数估计‑设计流程**，兼顾 **能量效率** 与 **信息速率**。

### 2. 联合感知与通信（JSC / JCS / ISAC）  

#### 2.1 合作式 UAV 联合感知‑通信网络  
- **论文**：Sensing Performance of Cooperative Joint Sensing‑Communication UAV Network  
- **系统概念**：  
  - **FCUAV**（融合中心 UAV）负责汇总感知数据并执行 **向下探测**。  
  - 多个 **SU**（从属 UAV）同时进行 **向下探测**，并将感知结果无线回传给 FCUAV。  
  - 每架 UAV 配备 **JSC 天线阵列**：由 **SenA（感知子阵）** 和 **ComA（通信子阵）** 组成，同一时间共享总射频功率，产生 **SenB（感知波束）** 与 **ComB（通信波束）**，两束因空间正交性而互不干扰。  
- **性能度量**：提出 **UB‑ACSA（Upper Bound of Average Cooperative Sensing Area）**，与 **相互感知干扰**、**通信容量** 关联。  
- **关键结论**：  
  1. 通过理论推导得到 **UB‑ACSA** 的闭式上界；  
  2. 数值仿真验证该上界的紧致性；  
  3. 在固定总功率约束下，可通过 **最优 UAV 数量** 与 **SenB 功率分配** 获得最大感知覆盖。  

#### 2.2 CD‑OFDM 代码分割的 6G MTC JCS 系统  
- **论文**：Code‑Division OFDM Joint Communication and Sensing System for 6G Machine‑type Communication  
- **创新点**：  
  1. 引入 **Code‑Division Multiplexing (CDM)** 于 **OFDM** 之上，形成 **CD‑OFDM**，实现 **通信‑雷达信号的码分离**。  
  2. 采用 **Successive‑Interference‑Cancellation (SIC)** 接收机，先消除主通信信号的干扰，再恢复雷达回波，实现 **双向、连续的 JCS**。  
  3. 提出 **统一的 JCS 信道模型**，兼容通信与感知的时空特性。  
- **实验结果**：仿真表明在 **低 SINR** 环境下，CD‑OFDM 相比传统 OFDM‑JCS 系统在 **误码率（BER）** 与 **雷达测距误差** 上均有显著提升，且 **错误传播（error propagation）** 受到有效抑制。  

#### 2.3 信息论视角的协同 ISAC（两发射机）  
- **论文**：An Information‑Theoretic Approach to Collaborative Integrated Sensing and Communication for Two‑Transmitter Systems  
- **模型框架**：  
  - **多接入信道（MAC）** 与 **点对点 D2D** 两类网络。  
  - 终端在 **发送数据** 的同时，还可 **压缩并发送** 自己对环境状态的观测（**state‑information**）。  
  - 接收方可利用该状态信息提升 **感知质量**（如降低均方误差），而发送方则在 **速率‑失真（rate‑distortion）** 之间取得更优的权衡。  
- **两大方案**：  
  1. **分离式**：先压缩状态信息，再进行通道编码。  
  2. **混合式（Hybrid Coding）**：将状态压缩与信道编码交织，形成 **统一编码结构**。  
- **理论贡献**：通过具体例子证明，协同感知方案在 **可达的 rate‑distortion 区域** 上严格优于现有的 **非协同** 方案。  

### 3. 智能/可重构表面（IRS / RIS）  

#### 3.1 深度学习驱动的 IRS 安全波束设计  
- **论文**：Deep Learning Based Joint Beamforming Design in IRS‑Assisted Secure Communications  
- **系统设定**：  
  - **MIMOME**（多输入多输出多天线 eavesdropper）场景，  
  - **无 eavesdropper 的即时 CSI**，仅假设 **Rayleigh** 分布的窃听信道。  
- **方法**：利用 **深度学习（DL）** 端到端模型直接输出 **发射端预编码向量** 与 **IRS 相位矩阵**，目标是 **最小化保密失效率（Secrecy Outage Probability）**。  
- **对比**：在仿真中与传统的 **交替优化（AO）** 方法相比，DL 方法在 **计算复杂度** 上实现 **数倍加速**，而 **保密性能**（即 SOP）几乎无可辨别的劣化。  

#### 3.2 RIS 单元‑层与表面‑层设计的量化基准  
- **论文**：Reconfigurable Intelligent Surfaces: Interplay of Unit‑Cell‑ and Surface‑Level Design and Performance under Quantifiable Benchmarks  
- **研究空白**：此前 RIS 研究多聚焦 **单元格**（电磁响应）或 **系统层面**（波束形成），却少有将 **两者** 与 **控制电路功耗/复杂度** 同时评估的工作。  
- **贡献**：  
  1. 构建 **Benchmarking Framework**，对不同 **二极管式单元格**（尺寸、调谐机制）在固定 **表面尺寸** 下的 **远场波束形成** 能力进行量化比较。  
  2. 引入 **控制电路复杂度** 与 **功率需求** 作为约束，分析 **辐射图案** 与 **硬件代价** 的 **trade‑off**。  
  3. 为 **联合优化** 提供了 **可操作的指标体系**，帮助设计者在满足特定 **Far‑field Beamforming** 要求的同时，控制 **实现成本**。  
- **意义**：该工作为 RIS 从 **实验室概念** 向 **大规模商用** 过渡提供了 **系统化的评估工具**，对后续的 **硬件‑软件协同设计** 具有重要指导价值。

### 4. 信息时效性（Age‑of‑Information）  

#### 4.1 多跳网络的版本 Age 分析  
- **论文**：Timely Tracking of a Remote Dynamic Source Via Multi‑Hop Renewal Updates  
- **模型要点**：  
  - **Version AoI**：每个更新携带递增的版本号；接收端关注的是版本的“新鲜度”。  
  - **更新间隔**：不局限于指数分布，考虑 **非算术（non‑arithmetic）** 的连续分布，要求 **有限的一阶、二阶矩**。  
- **理论成果**：  
  1. 给出 **任意拓扑** 网络中 **瞬时 Version AoI** 的递推式。  
  2. 通过 **renewal process** 的 **半鞅（semi‑martingale）** 表达，推导出 **终端预期 Version AoI** 的闭式解。  
  3. 发现 **期望 AoI** 随 **每条链路的方差** 成线性增长，即 **更大方差 → 更高 AoI**。  
  4. 提出 **恒定间隔请求（constant‑interval request）** 为降低 AoI 的最优策略。  
- **实际意义**：对 **缓存‑辅助多播**、**实时监控** 等需要 **最新状态** 的分布式系统提供了 **设计指引**，尤其在 **非泊松** 到达场景下仍能保持可分析性。

---

## 三、创新方法与技术亮点  

| 方法 | 所属论文 | 创新点 | 适用场景 |
|------|----------|--------|----------|
| **循环码 + 极化/ Reed‑Muller 级联** | [1] | 将 PAC Codes 与经典代数编码框架等价化，理论上解释其 **最小距离优势**。 | 短块长信道（5G/IoT 控制信道） |
| **Zero‑Pad Pilot 插入** | [5] | 利用 ZP‑OTFS 的 **零行** 结构降低导频占用并抑制 PAPR。 | 高速移动/高频段 OTFS 系统 |
| **Wavelet‑Reconstructed Harvesting** | [4] | 通过 **Wavelet** 与 **软阈值** 重建非线性能量收集函数，实现 **渐近最优** 的 SIET 设计。 | 能量收集驱动的物联网节点 |
| **CD‑OFDM + SIC** | [3] | 将 **码分多路复用** 引入 OFDM，实现 **通信‑雷达** 双向共存，配合 **SIC** 抑制互相干扰。 | 6G 机器类型通信（MTC） |
| **协同状态信息压缩（分离 vs 混合）** | [8] | 信息论层面对 **感知‑通信协同** 的 **rate‑distortion** 优化，提出两种实现路径。 | 多接入 MAC、D2D ISAC 场景 |
| **DL 端到端波束联合设计** | [6] | 用 **神经网络** 同时输出 **发射波束** 与 **IRS 相位矩阵**，无需即时 eavesdropper CSI。 | 物理层安全、低延迟网络 |
| **RIS 单元‑层/表面‑层 Benchmark** | [7] | 建立 **统一基准框架**，量化 **电磁响应** 与 **控制电路耗能** 的互相影响。 | 大规模 RIS 部署、室内/室外波束成形 |
| **Renewal‑Process Semi‑Martingale 分析** | [9] | 采用 **半鞅** 方法得到 **多跳 AoI** 的闭式表达，揭示 **方差‑AoI** 正比关系。 | 多跳缓存网络、实时数据追踪 |

---

## 四、值得关注的趋势与未来研究方向  

1. **跨层协同设计的系统化框架**  
   - 从 **编码层**（PAC Codes、OTFS）到 **物理层**（UAV JSC、CD‑OFDM）再到 **网络层**（多跳 AoI），本日论文共同展示了一种“**从底层硬件到上层服务**”
