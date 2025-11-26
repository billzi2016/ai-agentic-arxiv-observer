# 2025-11-26 · cs.AR · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑26 cs.AR 研究动态报告  

**数据来源**：当日 arXiv cs.AR 类别共 8 篇论文（标题+摘要）。  
**撰写原则**：全部基于原文摘要，严禁捏造；专有名词、模型、数据集、方法均保留原英文；面向技术人员与非专业读者，提供科普式解释；结构化呈现热点方向、代表性工作、创新方法、未来趋势。  

---

## 一、热点方向概览  

| 方向 | 关键技术 | 代表性论文 (数量) | 主要应用场景 |
|------|----------|------------------|--------------|
| **边缘 AI 与 TinyML 硬件加速** | 零缓冲数据流、低位宽 LUT、RISC‑V‑CFU、低功耗 ASIC | ① RISC‑V Based TinyML Accelerator、⑥ Platinum | 端侧视觉/语音推理、实时控制、低功耗 IoT |
| **FPGA 上的任务级并行 (Task‑Level Parallelism) 编译** | OpenCilk → Cilk‑1 中间表示、显式 continuation‑passing、PE 自动生成 | ② Bombyx | 高吞吐数据流处理、边缘服务器、可重构加速器 |
| **抗干扰无线通信 ASIC** | 多天线同步、空间滤波、非线性优化 (MAED) | ③ Jammer‑Resilient Sync ASIC、④ Joint Jammer Mitigation ASIC | 5G/6G 基站、无人机、军事通信、物联网网关 |
| **神经形态加速器性能建模与优化** | 事件驱动、稀疏性感知、Floorline 性能模型、稀疏感知训练 | ⑤ Modeling and Optimizing Performance Bottlenecks | 脑‑类计算、低功耗感知、边缘 AI |
| **大语言模型（LLM）推理系统优化** | 超低位宽 LUT、Cache Arbitration + Throttling、KV‑Cache 访问调度 | ⑥ Platinum、⑦ LLaMCAT | 服务器/边缘推理、生成式 AI、对话系统 |
| **Processing‑in‑Memory (PIM) 仿真与评估** | 多层次模拟框架、基准套件、技术/架构对齐 | ⑧ Modeling and Simulation Frameworks for PIM | 新型存算一体芯片、加速数据库/图算法、AI 推理 |

> **趋势要点**  
> 1. **“零缓冲 / 零中间存储”** 正在从 TinyML 迁移到更大规模的 LLM 推理，旨在彻底削减数据搬运能耗。  
> 2. **编译层面的任务级并行向硬件映射**（Bombyx）为 FPGA 设计提供了软件工程师熟悉的并行模型，降低了硬件‑软件协同门槛。  
> 3. **抗干扰 ASIC** 已从单天线同步扩展到 **SIMO 接收端**，实现 **同步 + 信道估计 + 检测** 的一体化，体现了系统级安全需求的硬件化。  
> 4. **神经形态加速器** 的性能评估首次从 **“算子计数”** 转向 **“瓶颈状态 (memory / compute / traffic) ”**，为后续硬件/算法共同设计提供了量化依据。  
> 5. **LLM 推理** 方向出现 **硬件 (Platinum)** 与 **系统 (LLaMCAT)** 双驱动：硬件通过 LUT 重用降低位宽运算成本，系统通过缓存仲裁缓解 KV‑Cache 带宽争夺。  
> 6. **PIM 仿真** 正在形成 **层次化工具生态**，帮助研究者在无硅阶段快速筛选技术路线。

---

## 二、代表性工作细览  

### 1. 边缘 AI 与 TinyML 硬件加速  

#### 1.1 RISC‑V Based TinyML Accelerator for Depthwise Separable Convolutions  

- **核心贡献**：在 RISC‑V 处理器上实现 **“Zero‑Buffer”** 数据流，实现 **Depthwise Separable Convolution (DSC)** 全流水线一次像素完成，从而避免每层之间的特征图写回 DRAM 或大片内缓冲。  
- **技术要点**  
  - **Custom Function Unit (CFU)** 与 RISC‑V 核深度耦合；  
  - **Pixel‑wise fused dataflow**：一次读取输入像素，依次穿过 **expansion → depthwise → projection** 三阶段，直接输出目标像素。  
  - **中间数据搬移削减 87 %**，对比传统层逐层执行。  
- **实验评估**  
  - 在 **Xilinx Artix‑7 FPGA** 上比基线软件快 **59.3×**；  
  - ASIC 28 nm 版面积 **0.284 mm²**、功耗 **910 mW**（2 GHz），40 nm 版 **1.20 mm²**、功耗 **233 mW**（300 MHz）。  
- **科普解释**：普通的卷积神经网络在芯片上每完成一层，都要把中间结果写进大缓冲区再读出来，耗时耗能。本文的做法是“边走边算”，不让数据停下来，从而大幅降低能耗并加速推理，十分适合只能装几百毫瓦的物联网装置。

#### 1.2 Platinum: Path‑Adaptable LUT‑Based Accelerator for Low‑Bit Weight Matrix Multiplication  

- **核心贡献**：针对 **超低位宽（≤3bit）** 权重量化网络，提出 **LUT‑based** 乘加加速器，并通过 **离线生成的构造路径**（offline‑generated construction paths）实现 **路径自适应**，在 **通用 bit‑serial** 与 **ternary‑weight** 两种执行模式之间快速切换。  
- **技术亮点**  
  - **离线 LUT 构造**：在芯片编程前完成大量查表内容的生成，显著降低运行时构造开销。  
  - **混合精度 mpGEMM**：支持不同位宽混合，特别优化 **ternary‑weight**（-1,0,1）网络。  
  - 采用 **0.96 mm²** 版 ASIC，功耗和面积均在边缘平台可接受范围。  
- **实验结果**（在 **BitNet b1.58‑3B** 上）  
  - 运行时提升 **73.6×**（相较 SpikingEyeriss），**4.09×**（相较 Prosperity），**2.15×**（相较 16‑thread CPU T‑MAC）。  
  - 能耗分别下降 **32.4×、3.23×、20.9×**。  
- **科普解释**：把低位宽矩阵乘法的所有可能结果预先写进查表，模型推理时只需要一次查表就能得到乘积，省去传统的乘法电路。对于只需要 1‑3bit 权重的网络，这种“查表+路径切换”方案既快又省电。

**共性与差异**  
- **共性**：均围绕 **极低功耗、极小面积** 的边缘/IoT 场景，采用 **位宽压缩 + 数据流/查表** 手段最大化算力利用率。  
- **差异**：① 侧重 **卷积**（DSC）并在 **RISC‑V CFU** 上实现硬件‑软件协同；⑥ 侧重 **矩阵乘**（全连接/Transformer）并通过 **离线 LUT** 与 **路径自适应** 解决构造开销，两者在算子层面不同但都在 **“零中间存储”** 方向前进。

---

### 2. FPGA 上的任务级并行 (Task‑Level Parallelism) 编译  

#### Bombyx: OpenCilk Compilation for FPGA Hardware Acceleration  

- **核心贡献**：构建 **Bombyx 编译器**，把 **OpenCilk**（CPU 上常用的任务并行模型）转化为 **Cilk‑1‑style** 的显式 continuation‑passing 中间表示（IR），进而映射到 **FPGA 空间架构** 并自动生成 **Processing Element (PE)**。  
- **技术要点**  
  - **显式 continuation‑passing**：避免硬件中昂贵的上下文切换，天然匹配 FPGA 的流式流水线。  
  - **双目标后端**：① 兼容 OpenCilk 运行时的 **CPU‑compatible** 代码；② 生成可综合的 PE，用于 **Vitis HLS**。  
  - **Decoupled Access‑Execute 优化**：自动在 PE 中实现 **访存‑计算解耦**，提升内存‑算力重叠，提升整体吞吐。  
- **潜在应用**：任何 **任务图结构** 明显的工作负载（如图遍历、递归算法、并行搜索）均可在 FPGA 上获得高效实现；对 **边缘服务器**、**实时数据流处理** 具备直接价值。  
- **科普解释**：在 CPU 上，OpenCilk 能够在运行时随时创建新任务并调度，这在硬件上成本很高。Bombyx 把任务划分提前“写进”硬件，变成一条条流水线，让 FPGA 像专用的并行工厂一样执行这些任务，省去动态调度的开销。

---

### 3. 抗干扰无线通信 ASIC  

#### 3.1 Jammer‑Resilient 2.87 mm² 1.28 MS/s 310 mW Multi‑Antenna Synchronization ASIC  

- **核心贡献**：首次实现 **多天线时间同步** 的 **ASIC**，可在 **单天线发射端 ↔ 16 天线接收端** 的场景下，抵御 **最多两天线的智能干扰机**（smart jammer）攻击。  
- **技术实现**：硬件实现 **最新抗干扰同步算法**，在 65 nm CMOS 上占 **2.87 mm²**，功耗 **310 mW**，采样率 **1.28 MS/s**。  
- **科普解释**：在无线通信中，接收端需要精准同步发射信号的时序。干扰者会发出伪造信号扰乱同步，导致通信失败。该 ASIC 用 16 根天线一起“听”，并通过算法甄别真正的同步信号，即使有两根天线被干扰，也能恢复同步。

#### 3.2 0.32 mm² 100 Mb/s 223 mW ASIC for Joint Jammer Mitigation, Channel Estimation, and SIMO Data Detection  

- **核心贡献**：实现 **MAED**（simultaneous Mitigation, Estimation, and Detection）算法的 **SIMO (Single‑Input Multiple‑Output) 接收器 ASIC**，一次性完成 **干扰消除、信道估计、数据检测** 三大任务。  
- **技术要点**  
  - **空间滤波 + 非线性优化**：在同一次迭代中联合估计干扰、消除干扰、估计信道、解码数据。  
  - 支持 **8 天线** 接收，兼容 **智能干扰** 与 **弹幕干扰**（barrage jammer）。  
  - ASIC 在 **22 nm FD‑SOI** 上实现，面积 **0.32 mm²**，功耗 **223 mW**，吞吐 **100 Mb/s**，相较前沿方案 **提升 3×** 吞吐、**4.5×** 面积效率。  
- **科普解释**：传统无线接收器需要分别进行干扰抑制、信道测量和数据解码，每一步都要用独立硬件或循环处理，导致延迟和功耗高。MAED 把这些步骤合并成一次数学优化，硬件一次性完成，既快又省功。

**共性与差异**  
- **共性**：都针对 **“智能干扰”**（能够自适应的干扰器）而设计，使用 **多天线空间处理**，在 ASIC 级别提供端到端的安全同步/解调功能。  
- **差异**：① 论文[3]聚焦 **时同步**（仅处理采样与相位对齐）；② 论文[4]进一步扩展至 **完整接收链**（同步、信道估计、数据检测），且实现了 **更高的吞吐与更小的面积**。两者在功能覆盖层次上形成“同步 → 接收” 的递进。

---

### 4. 神经形态加速器性能建模与优化  

#### Modeling and Optimizing Performance Bottlenecks for Neuromorphic Accelerators  

- **核心贡献**：首次对 **神经形态加速器**（BrainChip AKD1000、Synsense Speck、Intel Loihi 2）进行 **系统级性能上限与瓶颈** 分析，提出 **Floorline 性能模型** 与 **稀疏感知训练 + Floorline‑感知分区** 的联合优化方法。  
- **关键发现**  
  - 传统用 **网络整体稀疏率** 与 **操作计数** 评估性能的做法 **不可靠**。  
  - **三类瓶颈状态**：  
    1. **Memory‑bound**（访存速率限制）  
    2. **Compute‑bound**（算子执行速率限制）  
    3. **Traffic‑bound**（跨核/跨芯片通信流量限制）  
  - 不同 **工作负载配置**（spike density、神经元连通度、时间步长）导致上述三种瓶颈的出现概率差异。  
- **Floorline 性能模型**  
  - 采用 **可视化“楼层线”**（floorline）坐标系，横轴表示 **资源占用比例**（如存储/计算/通信），纵轴表示 **运行时/能耗**；工作负载在图中位置直接指示所在瓶颈。  
- **优化方法**  
  - **稀疏感知训练**：在模型训练阶段显式鼓励产生满足目标瓶颈的稀疏模式。  
  - **Floorline‑感知分区**：根据模型在 floorline 图中的位置，将网络划分到最适合当前硬件瓶颈的子块。  
- **实验效果**（同等准确率）  
  - **运行时间提升 3.86×**，**能耗降低 3.38×**，相较于手工调参的基准。  
- **科普解释**：神经形态芯片像大脑一样以“脉冲”方式计算，传统评估只看整体稀疏比例，却忽略了“脉冲在芯片上走哪里、走多久”。作者把这条“行走路线”抽象成三条可能的拥堵线（内存、算力、流量），并给出如何把网络“重新安排”，让它们走最畅通的路，从而显著加速并省电。

---

### 5. 大语言模型（LLM）推理系统优化  

| 论文 | 硬件 / 系统层面 | 关键技术 |
