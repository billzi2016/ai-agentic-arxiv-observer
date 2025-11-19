# 2025-11-19 · cs.AR · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑19 cs.AR 研究动态报告  

## 一、当日热点方向概览  

1. **内存感知的协程与去耦内存访问**  
   - 关注点：在 **disaggregated memory**（分离式内存）系统中，如何通过软硬件协同降低数十至数百纳秒的访问延迟。  
   - 代表工作：**CoroAMU**（论文 [1]）通过编译器‑硬件联合设计，实现了针对协程的 **memory‑guided branch prediction** 与 **decoupled memory operations**，显著提升了延迟隐藏效率。

2. **计算‑内存（Compute‑in‑Memory, CIM）与芯片let 可扩展性**  
   - 关注点：将 **analog / digital CIM** 与 **chiplet** 互联技术结合，以支撑对 **Vision Transformers (ViT)** 等大模型的高效加速。  
   - 代表工作：**Hemlet**（论文 [3]）提出 **heterogeneous CIM chiplet** 架构，配合 **group‑level parallelism (GLP)** 进行映射和数据流优化；**Occamy 系列**（论文 [6]）展示了完整的开源 **RISC‑V chiplet** 路线图，提供从 12 nm 到 7 nm 的可扩展实现。

3. **稀疏/不规则矩阵运算的硬件加速**  
   - 关注点：深度神经网络稀疏化后出现的 **irregular memory accesses** 与 **低利用率的矩阵指令**。  
   - 代表工作：**DARE**（论文 [2]）通过 **densifying ISA** 与 **filtered runahead execution**，在 **Matrix Processing Unit (MPU)** 上实现对稀疏算子的高效聚合；**Ten‑Four**（论文 [7]）则在 **GPGPU Tensor Core** 级别提供 **mixed‑precision fused dot‑product**，兼顾低精度乘法与高精度累加，提升能效与资源利用。

4. **处理‑内存（Processing‑in‑Memory, PIM）编译与调度**  
   - 关注点：在 PIM 环境里， **数据重排** 与 **计算调度** 必须同步优化，否则会抵消带宽优势。  
   - 代表工作：**DCC**（论文 [4]）是首个 **data‑centric** 编译器，统一对 **data partitioning** 与 **compute loop partitioning** 进行协同调优，并通过 **多层 PIM 抽象** 支持多种 PIM 后端。

5. **异构加速器的指令级协同**  
   - 关注点：在 **FPGA** 上集成多个高性能 **Processing Units (PUs)** 时，需要灵活的指令调度以实现 **pipeline & batch 并行**。  
   - 代表工作：论文 [5] 通过 **instruction‑based coordination** 与 **peer‑to‑peer instruction synchronization**，实现了对 DNN 推理任务的细粒度同步与动态调度。

6. **可持续性与内存寿命延长**  
   - 关注点：随着 **Phase‑Change Memory (PCM)** 等新型存储的寿命缩短，**wear‑leveling** 成为系统可靠性关键。  
   - 代表工作：论文 [8] 引入 **dual‑ring wear‑leveling**，受 **golden‑ratio** 启发，提供一种 **硬件无侵入、零运行时开销** 的均衡磨损方案。

> **综合趋势**：当日的八篇工作共同体现了 **硬件‑软件协同** 与 **模块化（chiplet、ISA 扩展）** 的双重驱动；**稀疏/不规则计算**、**混合精度**、**内存层次感知调度** 成为提升能效的核心技术；同时 **开源生态**（RISC‑V chiplet、Tensor Core 单元）与 **可持续设计**（wear‑leveling）正逐步渗透到体系结构研究的每一个层面。

---

## 二、代表性工作深度解读  

### 1. CoroAMU：面向内存延迟的协程加速器  
- **核心贡献**  
  - **编译器层面**：引入 **上下文最小化** 与 **请求合并** 的代码生成流程，使得协程在切换时仅保存必要的寄存器状态，降低上下文切换开销。  
  - **硬件层面**：在 **XiangShan RISC‑V** 处理器的 **Asynchronous Memory Unit (AMU)** 基础上，增加 **decoupled memory operations**，并实现 **memory‑guided branch prediction**（利用即将到达的内存请求信息预测分支），实现对长达 800 ns 的远程访问的高效隐藏。  
- **实验平台**：LLVM 编译链 + 开源 XiangShan（FPGA 仿真）  
- **性能结果**：  
  - 编译器提升：**1.51×** 超越 Intel 服务器上现有协程实现。  
  - 硬件‑协程联合提升：在 **200 ns** 延迟下平均 **3.39×**，**800 ns** 延迟下 **4.87×** 相比基准处理器。  
- **适用场景**：分离式 DRAM、近存计算、云端大规模数据处理等对内存访问延迟极为敏感的工作负载。

### 2. DARE：容忍稀疏不规则的矩阵处理单元  
- **核心贡献**  
  - **Densifying ISA**：在原有 Matrix ISA 基础上，加入 **稀疏聚合指令**，一次指令即可覆盖多条逻辑上相邻但在内存中离散的稀疏元素，实现 **PE（Processing Element）利用率提升**。  
  - **Filtered Runahead Execution**：轻量级的 **prefetch 机制** 能在执行前筛选掉冗余请求，避免传统 runahead 产生的 **prefetch pollution**。  
- **实验评估**：对比基线 MPU 与 **NVR（Neural Vector Router）**，在不同稀疏度网络上实现 **1.04‑4.44×** 性能提升，能效最高 **22.8×**，硬件面积仅为 NVR 的 **1/3.91**。  
- **适用场景**：CPU‑侧稀疏 DNN 推理、边缘 AI 加速器、需要高吞吐率的模型压缩实验。

### 3. Hemlet：Vision Transformer 的异构 CIM Chiplet 系统  
- **体系结构**  
  - **三类 Chiplet**：  
    1. **Analog CIM (ACIM)** – 负责矩阵乘法的原位运算。  
    2. **Digital CIM (DCIM)** – 负责激活函数、归一化等数字化后处理。  
    3. **Intermediate Data Process (IDP)** – 负责跨芯片数据搬运与调度。  
  - **Group‑Level Parallelism (GLP)**：在 **Transformer 的 Multi‑Head Attention** 与 **Feed‑Forward** 层之间，以 **组** 为粒度划分工作负载，降低跨芯片通信次数。  
  - **系统级 Dataflow 优化**：结合 **memory bandwidth** 与 **计算密度**，自动决定 ACIM/DCIM 与 IDP 的资源配比。  
- **性能表现**：在不同芯片配置下实现 **2.41‑5.74×** 加速，峰值 **9.56 TOPS**，能效 **4.98 TOPS/W**，充分说明 **heterogeneous chiplet + GLP** 的协同优势。  
- **意义**：为 **ViT** 这类对 **序列长度** 与 **矩阵规模** 均有极高需求的模型提供 **可扩展、功耗友好** 的硬件实现路径。

### 4. DCC：面向 PIM 的数据中心化编译框架  
- **技术要点**  
  - **统一调优流程**：编译器在 **data partitioning** 与 **compute loop partitioning** 之间迭代搜索，使用 **fast performance model** 评估每种调度的时间与能耗。  
  - **多层 PIM 抽象**：在前端提供 **ML kernel**（如 GEMM、卷积）抽象；在后端自动映射至 **HBM‑PIM**、**AttAcc‑PIM** 等不同硬件实现。  
  - **代码生成**：针对每种 PIM 生成专属的 **data rearrangement** 代码，避免传统编译器在产生 **bank‑conflict** 时的性能瓶颈。  
- **实验结果**  
  - **单核 ML Kernel**：HBM‑PIM 上最高 **7.68×**（平均 **2.21×**），AttAcc‑PIM 上最高 **13.17×**（平均 **3.92×**）相较 GPU。  
  - **端到端 LLM 推理**：在 **AttAcc‑PIM** 上对 **GPT‑3** 与 **LLaMA‑2** 实现 **4.52×**（最高 **7.71×**）加速。  
- **影响**：首次将 **数据布局** 与 **计算调度** 打通，使得 **PIM** 能在 **LLM** 这类极端内存带宽需求的场景中发挥实际价值。

### 5. 指令协同的异构 PU 加速框架（FPGA）  
- **系统设计**  
  - 引入 **Instruction Controller Units (ICU)** 与 **Peer‑to‑Peer Instruction Synchronization Units (P2P‑ISU)**，在 **load / compute / store** 三类指令上实现 **硬件级同步**。  
  - **编译框架**：自动把 DNN 拆分为 **拓扑连续子图**，映射至不同 PU，支持 **pipeline parallelism** 与 **batch‑level parallelism** 并在运行时动态切换。  
- **实验表现**：在 **ResNet‑50** 推理上，实现 **计算利用率 98%**，**吞吐提升 2.7×**（相较于最先进的 FPGA DNN 加速方案），并且无需重新配置 FPGA 即可改变并行策略。  
- **适用范围**：对 **现场可编程** 环境（如边缘推理、数据中心加速卡）中需要 **快速部署** 与 **多工作负载切换** 的场景尤为有利。

### 6. 开源 Chiplet 路线图：Occamy、Ramora、Ogopogo  
- **Occamy**：首个在 **12 nm FinFET** 上实现的 **双‑chiplet RISC‑V manycore**，已完成硅片验证，展示了 **芯片let‑间高速互联**（CXL‑like）与 **可组合的核子结构**。  
- **Ramora**：基于 **mesh‑NoC** 的 **双‑chiplet** 系统，进一步提升 **跨芯片带宽** 与 **容错路由**。  
- **Ogopogo**：概念阶段的 **四‑chiplet** 设计，采用 **7 nm** 工艺，目标是 **每平方毫米最高计算密度**，力争在 HPC 与 AI 推理上匹配或超越商用专利芯片。  
- **开放生态**：不仅提供 RTL、ISA，还计划开放 **模拟器、EDA 流程、PDK**，以及 **off‑die PHY**，为学术与工业的协同研发提供完整堆栈。  

### 7. Ten‑Four：开源混合精度 Tensor Core 点积单元  
- **创新点**  
  - **融合架构**：在同一硬件单元内同时实现 **FP16/BF16/FP8/BF8/INT8/INT4** 乘法路径与 **FP32/INT32** 累加路径，避免传统“离散算子+累加器”模式的 **数据搬运开销**。  
  - **Microscaling (MX)** 与 **Sparse Lane Clock‑Gating**：根据输入稀疏度动态关闭不活跃的乘法通道，实现 **功耗随稀疏度线性下降**。  
- **实现平台**：基于 **RISC‑V Vortex GPGPU** 的 **Tensor Core Unit (TCU)** 扩展，在 **AMD Xilinx Alveo U55C** FPGA 上运行。  
- **性能数字**：操作延迟 **4 cycles**，时钟 **262.325 MHz**，峰值 **134.308 GFLOPS**/TCU，约 **3.1×** 超过基于 **Berkeley HardFloat** 的实现，且面积仅 **<60%**。  
- **意义**：为 **开源 GPU** 社区提供可直接替代 **NVIDIA Tensor Core** 的高效实现，降低混合精度训练/推理的硬件门槛。

### 8. 基于花瓣黄金比例的内存磨损均衡（Wear‑Leveling）  
- **问题背景**：相变存储（PCM、ReRAM）等 **非易失性存储** 寿命受 **写入次数** 限制，传统 wear‑leveling 需要硬件改动或仅针对循环结构有效。  
- **方法概述**  
  - **双环模型**：将物理内存抽象为 **内环** 与 **外环**，通过 **黄金比例 φ≈1.618** 的映射规则，确保每一次写入在两环间产生的地址偏移均匀分布。  
  - **与 GC/内存管理融合**：在 **垃圾回收** 与 **对象分配** 阶段自动决定写入环位置，无需额外硬件路径。  
- **属性**：**确定性**（可预测的写入序列）、**自动适配内存大小**、**零硬件改动**、**不增加运行时开销**。  
- **潜在影响**：为 **数据中心 SSD/PCM** 甚至 **嵌入式 NVRAM** 提供一种低成本、低功耗的寿命延长手段，支持可持续计算的生态目标。

---

## 三、值得关注的趋势与未来工作方向  

| 趋势 | 关键技术 | 可能的后续研究 |
|------|----------|----------------|
| **硬件‑软件协同的内存延迟隐藏** | 协程‑驱动的 **decoupled memory unit**、**memory‑guided branch prediction** | 将此类协程模型推广至 **GPU/TPU** 或 **多节点分布式系统**，探索跨节点协程调
