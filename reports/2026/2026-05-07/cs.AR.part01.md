# 2026-05-07 · cs.AR · Part 1/1

> 论文数：12 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑07 cs.AR（硬件体系结构） 每日研究动态报告**  
（共 12 篇论文，覆盖 **在交换机内计算 / 多专家（MoE）加速**、**大模型近存储推理**、**FPGA／ASIC mixed‑precision 加速器**、**光子概率计算**、以及 **EDA + LLM 自动化** 等热点）

---

## 1. 热点概览

| 大类 | 关键技术/概念 | 代表性论文 | 主要驱动因素 |
|------|---------------|------------|-------------|
| **在交换机内计算（In‑Switch Computing）** | 动态/计算感知的集合通信、目的地无关通信、Token‑centric 融合 | DySHARP、CAIS、MoE‑Hub | 大规模 **Mixture‑of‑Experts (MoE)** 与 **Tensor‑Parallelism (TP)** 在多 GPU 系统中产生海量、非规则的数据搬运；传统 NVLink SHARP（NVLS）只能处理规则、静态集合，导致通信成为瓶颈。 |
| **近存储/内存计算（HBM‑PIM、KV‑中心）** | 异构 HBM 堆栈、逻辑层控制、热/冷 KV 分层 | TokenStack | LLM 解码阶段 KV‑Cache 读取占据显存带宽，只有热点 KV 真正需要计算；把注意力算子搬到 HBM 逻辑层可以显著减少跨层传输。 |
| **FPGA/ASIC mixed‑precision 加速** | 统一 MAC、CORDIC、Posit、Power‑of‑Two (PoT) 量化、可重配置算子 | XtraMAC、CARMEN、EULER‑ADAS、PoTAcc、LLM‑Driven SECDA‑DSE | LLM 与 Transformer 推理对 **多数据位宽**、**能耗** 与 **资源利用率** 的苛刻要求推动了“一体化、可动态切换”硬件设计。 |
| **光子概率计算** | 虚拟连接、光子随机数、图着色并行化 | 虚拟连接概率计算机 | 传统硬件受限拓扑导致的 “embedding/稀疏化” 损失；光子高速随机数与虚拟互连能够直接映射稠密、可重构的组合优化问题。 |
| **EDA + LLM 自动化** | 多层次基准、DRC 推理、PPA 收敛、跨工具链评估 | PostEDA‑Bench、EDA‑Schema‑V2 | 随着 **大型语言模型（LLM）** 在芯片设计流程中的 “agent” 应用，缺乏统一、可量化的基准导致进展评估困难。 |

> **全局趋势**：  
> 1. **通信‑计算协同** 正在从“通信加速”向“计算感知、目的地无关”演进；  
> 2. **内存层次的异构化**（HBM + PIM）成为突破 KV‑Cache 带宽瓶颈的关键；  
> 3. **多位宽统一算子**（MAC、CORDIC、Posit）在 FPGA/ASIC 上实现了 **资源+能耗双重提升**；  
> 4. **LLM 与 EDA 的深度融合** 正在形成新一代“设计‑智能”生态，需要标准化 benchmark 才能推动真正的工业化落地。  

下面按主题展开，分别介绍每篇论文的 **核心贡献、技术特点、实验对象/场景、关键实验结果**，并在同类工作中指出 **共性与差异**。

---

## 2. 在交换机内计算（In‑Switch Computing）系列

### 2.1 共性与技术挑战
- **目标**：降低 MoE expert‑parallelism（EP）和 Tensor‑Parallelism（TP）在多 GPU 系统中的 **跨卡通信** 开销。  
- **难点**：传统 NVLink SHARP（NVLS）只能处理 **静态、规则的 collectives**（如 all‑reduce、broadcast），而 MoE/TP 的 **token‑to‑expert 映射** 极度不规则、动态，导致需要在 GPU 端做 **地址解析**（address resolution）和 **额外的调度**，极大削弱了通信‑计算重叠（overlap）的潜力。  
- **共通思路**：在 **交换机内部** 引入 **可编程指令集 (ISA)**、**微架构扩展** 与 **调度器**，让 **数据与地址分离**，实现 **动态、计算感知的通信**，并通过 **kernel fusion** 把调度与计算紧密耦合。

### 2.2 论文细分

| 论文 | 创新点 | 关键技术细节 | 实验平台 & 结果 |
|------|--------|--------------|------------------|
| **DySHARP**<br>*Accelerating MoE with Dynamic In‑Switch Computing on Multi‑GPUs* | 1️⃣ **动态多存储体寻址**（Dynamic Multimem Addressing）实现 **NVLS** 的 **动态扩展**；2️⃣ **Token‑centric Kernel Fusion** 把 **dispatch → compute → combine** 完全融合，解决了 **单向流量不对称** 的瓶颈。 | - 通过 **ISA‑Architecture‑Runtime** 共设计，实现 **非对称流量** 的 **实际加速**（仅降低流量不一定提升速度）。<br>- 融合后，调度时间与计算时间高度重叠。 | 对比最新的 **NVLS‑based** MoE 实现，**最高 1.79×** 加速；在多 GPU（8×A100）上实现 **显著的端到端吞吐提升**。 |
| **CAIS**<br>*Towards Compute‑Aware In‑Switch Computing for LLMs Tensor‑Parallelism on Multi‑GPU Systems* | 首次提出 **计算感知（Compute‑Aware）** 的交换机模型，解决 **通信模式 ↔ 计算内存语义** 不匹配的问题。 | 1. **Compute‑aware ISA & micro‑architecture**：在交换机内部提供 **内存语义的缓存**，使得 **Tensor‑Parallel** 的 **矩阵乘法** 能直接在交换机中读取/写入。<br>2. **Merging‑aware Thread‑Block 协调**：在发送端合并请求，提高 **request merging** 效率。<br>3. **图级数据流优化器**：跨 kernel 的 **tight overlap**。 | 在 **LLM 训练**（如 70B 参数模型）上，较 **NVLS‑only** 提升 **1.38×**，较 **T3（不使用 NVLS）** 提升 **1.61×**；实验使用 **8×NVIDIA H100**。 |
| **MoE‑Hub**<br>*Taming Software Complexity for Seamless MoE Overlap with Hardware‑Accelerated Communication on Multi‑GPU Systems* | 引入 **目的地无关（destination‑agnostic）** 通信范式，彻底 **解耦数据传输与地址管理**。 | - **GPU Hub** 负责 **地址分配 & 数据流编排**，生产者仅需发送 **逻辑目的地**（不必等待地址解析）。<br>- 硬件加速 **整个通信控制平面**，实现 **透明的计算‑通信 overlap**。 | 在 **MoE** 训练基准上（使用 **GPT‑style** 6B‑model，8 GPU），**单层加速 1.40‑3.08×**，**端到端加速 1.21‑1.98×**。相较于 **DySHARP** 与 **CAIS**，MoE‑Hub 更强调 **软件可编程性** 与 **硬件抽象层** 的简化。 |

#### 2.3 小结
- **DySHARP** 侧重 **流量削减** 与 **kernel 融合**，在 **MoE** 场景下实现最大 **1.79×** 加速。  
- **CAIS** 将 **计算需求** 融入交换机 ISA，针对 **Tensor‑Parallelism** 的 **矩阵乘** 形成更紧密的计算‑通信耦合，获得 **1.38‑1.61×** 加速。  
- **MoE‑Hub** 把 **地址管理** 完全硬件化，最大化 **软件透明度**，在 **层级、端到端** 速度上均有显著提升。  
- **共同趋势**：从“仅加速数据搬运”向“**计算感知、目的地无关、融合调度**”迈进，为未来 **更大规模的专家模型** 与 **多模态 LLM** 提供可扩展的通信基础设施。

---

## 3. 近存储/内存计算（HBM‑PIM）——面向 LLM 推理的 KV‑Cache 优化

| 论文 | 关键创新 | 架构/运行时细节 | 实验数据 & 效果 |
|------|----------|----------------|-----------------|
| **TokenStack**<br>*A Heterogeneous HBM‑PIM Architecture and Runtime for Efficient LLM Inference* | 1️⃣ **垂直异构 HBM‑PIM 堆栈**：层次划分为 **密集存储层**（大容量）与 **PIM 计算层**（热点 KV）。<br>2️⃣ **Logic‑die 控制器**：在 HBM4 的 **logic die** 上实现 **跨层 DMA、地址翻译、attention gather/broadcast、inline 量化**。<br>3️⃣ **运行时策略**：拓扑感知 KV 放置、工作负载感知 eviction、受限复制，保证热点 KV 常驻 PIM。 | - **KV‑centric**：仅对 **热点 KV 块** 用 PIM 计算，其他冷块保留在传统 GPU 可见层。<br>- **Inline quantization** 在迁移时完成，降低带宽。 | 在 **4 种生产级 LLM（如 Llama‑2‑7B/13B）** 的多 QPS（queries‑per‑second）实验中，**几何均值 token 吞吐提升 1.62×**，**SLO‑compliant 服务容量提升 1.70×**；**能耗下降 30‑47%**。对比之前的 **AttAcc**（专用 PIM）显示出 **显著的容量与带宽平衡优势**。 |

#### 3.1 小结
- **TokenStack** 通过 **逻辑层统筹** 与 **热/冷 KV 分层**，在 **保持显存容量** 的同时把 **注意力计算搬到近存**，实现 **吞吐、延迟、能耗** 三重改进。  
- 此方案对 **大模型推理**（尤其 **解码阶段的 KV‑Cache）** 具有直接的工业落地价值，预计将在云服务提供商的 GPU‑加速推理节点中获得快速采纳。

---

## 4. FPGA/ASIC Mixed‑Precision 加速器（面向 LLM 与低功耗推理）

### 4.1 统一、可动态切换的 MAC 设计

| 论文 | 核心贡献 | 设计要点 | 实验评估 |
|------|----------|----------|----------|
| **XtraMAC**<br>*An Efficient MAC Architecture for Mixed‑Precision LLM Inference on FPGA* | 首个 **datatype‑adaptive** MAC，统一 **整数、浮点、混合精度**；实现 **单周期、II=1** 的固定延迟。 | - 通过把所有 MAC 形式 **映射到共享整数 mantissa 乘积**，随后轻量级 **符号/指数** 处理完成。<br>- **动态 operand packing** 让 DSP 资源在不同位宽间共享。 | 在 **AMD Xilinx U55c** 上实现，**计算密度提升 1.4‑2.0×**，**LUT/FF/DSP 消耗下降 27‑51%**，**能效提升最高 1.9×**，**运行时混合‑precision LLM** 任务加速 **1.2×**。源码已开源。 |
| **CARMEN**<br>*CORDIC‑Accelerated Resource‑Efficient Multi‑Precision Inference Engine* | 利用 **CORDIC** 迭代深度作为 **精度调节杠杆**，实现 **近似 ↔ 精确** 动态切换；加入 **多激活函数** 支持。 | - **迭代次数** 决定最终输出精度，硬件无需重新编译即可在 **8‑bit、16‑bit** 之间切换。<br>- **时间复用** 的多激活块支持 **ReLU、Sigmoid、Tanh** 等。 | **28 nm ASIC** 实现：单个 MAC 周期 **33%** 缩短、功耗 **21%** 降低；**256‑PE** 配置下 **4.83 TOPS/mm²**、**11.67 TOPS/W**；在 **Pynq‑Z2 FPGA** 上跑 **TinyYOLOv3**，延迟 **154.6 ms**、功耗 **0.43 W**。 |
| **EULER‑ADAS**<br>*Energy‑Efficient & SIMD‑Unified Logarithmic‑Posit Engine* | **Posit**（变长指数编码）在 ADAS 场景下的 **能效‑可靠** 实现；采用 **bounded‑regime Posit** 与 **对数乘法** + **位截断**。 | - **SIMD‑shared quire** 支持 **Posit‑(8,0)、(16,1)、(32,2)** 单指令多数据；<br>- **阶段自适应对数乘法** 减少乘法延迟。 | **FPGA** 实现：LUT 下降 **41.4%**，时延 **76.1%**，功耗 **71.9%**；在 **28 nm CMOS** 中占 **0.013‑0.016 mm²**、功耗 **19.8‑22.1 mW**、频率 **1.84 GHz**。在 **TinyYOLOv3** 上 **78 ms**、**0.29 W**、**22.6 mJ/frame**，精度仅 **≈1.5%** 低于 FP32。 |
| **PoTAcc**<br>*A Pipeline for End‑to‑End Acceleration of Power‑of‑Two Quantized DNNs* | 完整 **端到端** 流水线：从 **TensorFlow‑Lite** 量化、模型转化、到 **Shift‑PE** 加速器（FPGA）部署；系统化评估 **PoT** 量化的 **硬件、能耗、精度** 影响。 | - 支持 **三种 PoT 量化策略**（不同位宽、对齐方式）。<br>- **Shift‑PE** 设计在 **CPU‑FPGA** 混合平台上实现，用 **位移代替乘法**。 | 在 **PYNQ‑Z2**、**Kria** 两块 FPGA 上，对 **CNN、Transformer** 模型实验，**CPU‑only** 基准提升 **最高 3.6×**，能耗降低 **≈78%**；提供 **开源流水线**（GitHub）。 |

### 4.2 LLM 加速器的自动化设计探索

| 论文 | 目标 | 方法 | 成果 |
|------|------|------|------|
| **LLM‑Driven Design Space Exploration of FPGA‑based Accelerators** | 自动化 **FPGA 加速器** 的 **硬件/软件共同设计**（包括架构、数据流、存储层次），降低人工搜索成本。 | - **SECDA‑DSE** 框架把 **LLM** 作为 **reasoning‑guided** 生成器，使用 **检索增强生成（RAG）** 与 **链式思考（CoT）** 提示，引导 **设计空间探索**。<br>- 通过 **反馈循环** 实现 **强化微
