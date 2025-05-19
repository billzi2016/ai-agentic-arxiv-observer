# 2025-05-19 · cs.AR · Part 1/1

> 论文数：6 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑05‑19 cs.AR（硬件体系结构）研究动态报告  

## 一、综合热点概览  

| 热点方向 | 主要研究诉求 | 代表性技术/关键词 | 近期趋势 |
|----------|--------------|-------------------|----------|
| **AI 加速器的稀疏化与能效** | 挖掘激活/权重稀疏性、降低算力与功耗 | spiking transformer、Fine‑grained sparsity、binary engine、DSP efficiency | 通过专用稀疏解码器和二进制引擎实现 **端到端的高吞吐**，并在 FPGA/ASIC 上实现更佳的能耗比。 |
| **内存带宽与层次结构** | 缓解数据并行工作负载的内存瓶颈 | 多层 on‑chip memory（local / intermediate / global）、ultra‑wide register、data‑shuffler | **层次化共享存储**和 **超宽总线** 成为提升向量处理器、GPU、Systolic Array 等平台带宽利用率的关键手段。 |
| **Processing‑In‑Memory（PIM）** | 为 PIM 体系提供通用的动态内存分配机制 | PIM‑malloc、per‑core hardware cache、metadata placement | **轻量级硬件缓存+快速分配算法** 能显著缩短分配延迟，推动 PIM 从实验原型向通用编程模型过渡。 |
| **低比特浮点（MX FP）** | 在保持精度的前提下降低 FP 位宽、提升矩阵运算能效 | MXDOTP、RISC‑V ISA extension、Snitch core、Stream Semantic Registers (SSRs) | **微缩尺度（Microscaling）格式** 与 **专用 ISA 扩展** 正在对抗 FP8、FP16 传统方案，形成硬件‑软件协同的低功耗 AI 趋势。 |
| **指令级仿真 + 自动调优（Autotuning）** | 用高保真但快速的模拟器替代真实硬件进行大规模调优 | instruction‑accurate simulator、performance predictor、ML workload | **模拟器并行化 + 机器学习预测** 为资源受限的实验环境提供了“软硬件共创”的新路径。 |
| **CPU LLM 服务** | 在通用 CPU 上高效运行大语言模型（LLM） | prefilling/decoding phase interference、TopoTree、dynamic‑shape tensor program | **相位感知调度 + 子 NUMA 结构感知** 正在把 CPU 重新定义为边缘/嵌入式 LLM 推理的可行平台。 |

> **核心趋势**：硬件层面的 **稀疏感知、分层内存、低比特算术** 与 **软件层面的自动调优、模拟驱动的性能预测** 正在交叉融合，形成“一体化 AI 加速生态”。在此背景下，**可编程性（PIM‑malloc）** 与 **可扩展性（MXDOTP、FireFly‑T）** 成为推动下一代 AI 硬件的关键抓手。

---

## 二、代表性工作详细解读  

### 1. **FireFly‑T: 高吞吐稀疏化用于脉冲 Transformer 加速的双引擎覆盖体系结构**  
**核心贡献**  
- **双引擎设计**：在同一芯片上 **稀疏引擎**（处理激活稀疏）与 **二进制引擎**（实现脉冲注意力）并行工作。  
- **高吞吐稀疏解码器**：能够一次性提取 **多个非零脉冲**，实现细粒度稀疏度的并行解码。  
- **可扩展负载均衡**：通过 **weight dispatch + out‑of‑order execution** 消除 bank conflict，实现 **多维并行** 的高效调度。  
- **SRAM Byte‑write 利用**：在二进制引擎中，用 SRAM 的字节写能力高效完成 3D 数据流的注意力计算，硬件资源开销极小。  
- **AND‑PopCount LUT6 实现**：在 Xilinx FPGA 上用 LUT6 实现核心的 **AND‑PopCount**，显著提升时序闭合并降低 LUT 使用率。  
- **Overlay Orchestrator**：运行时动态重排输入数据流，适配多种网络拓扑，兼顾资源利用率与吞吐。  

**实验结果**  
- **能效提升**：相较于前代 FireFly v2 提升 **1.39×**；相较于 SpikeTA（Transformer‑enabled）提升 **2.40×**。  
- **DSP 效率提升**：分别达 **4.21×**（对 FireFly v2）和 **7.10×**（对 SpikeTA）。  

**意义解读（面向非专业读者）**  
脉冲 Transformer 把神经元的“放电”（spike）和 Transformer 的注意力机制结合在一起，理论上非常省能。但要在硬件上跑起来，需要既能快速识别哪些神经元真的在放电（稀疏），又能在硬件层面完成注意力的二进制运算。FireFly‑T 通过把这两块功能分离成专用引擎，并在 FPGA 上做了细致的资源优化，最终实现了 **更高的能效和算力密度**。这为以后在边缘设备上部署高效的“脑‑类”模型提供了硬件参考。

---

### 2. **Addressing memory bandwidth scalability in vector processors for streaming applications**  
**核心贡献**  
- **三级 on‑chip memory 体系**：在向量处理器内部引入 **local、intermediate、global** 三层存储，分别对应寄存器文件、共享缓存与统一全局缓冲。  
- **超宽寄存器 + data‑shuffler**：设计了 **ultra‑wide register**（宽度远超传统 128‑bit）和 **data‑shuffler**，在不同层级之间快速搬运数据，提升对不同数据并行模式的适配能力。  
- **概念层面的创新阐释**：论文侧重于体系结构的 **概念模型** 与 **数据流** 规划，而非门级实现细节。  
- **CNN 映射实验**：以卷积神经网络为代表性工作负载，对比 GPU、Systolic‑Array 加速器以及传统向量处理器，展示了 **带宽利用率的提升**（具体数值在论文中给出）。  

**意义解读**  
当模型和数据集规模不断扩大时，单纯靠 **更快的算子** 已经无法解决算力瓶颈，真正的卡点是“把数据从存储搬到算子” 的速度。该工作提出的三级存储与宽寄存器结构，使得 **数据在芯片内部的局部性** 能够得到更好的利用，进而减轻对外部 DRAM 带宽的依赖，为 **未来的 AI 向量处理器** 提供了一条可行的带宽扩展路径。

---

### 3. **PIM‑malloc: A Fast and Scalable Dynamic Memory Allocator for Processing‑In‑Memory (PIM) Architectures**  
**核心贡献**  
- **设计空间探索**：系统化评估了 **metadata 存放位置、分配策略、碎片管理** 等在 PIM 环境下的实现方式，找出最适合的组合。  
- **PIM‑malloc 实现**：在真实的 PIM 硬件上实现，单线程分配延迟相较于传统 PIM 分配器提升 **66×**。  
- **轻量级每核硬件缓存**：为每个 PIM 核心配备小型 **hardware cache**，专门缓存分配元数据，进一步提升 **31%** 的性能。  
- **可编程性验证**：通过若干 **代表性 PIM 工作负载**（如图像卷积、图遍历）展示了该分配器在提升 **程序可写性** 与 **执行效率** 方面的作用。  

**意义解读**  
大多数 PIM 方案在算子加速方面取得进展，但仍缺少 **通用编程模型**，尤其是动态内存分配（如 C++ `new`）的支持。PIM‑malloc 通过在 PIM 核内部署极小的硬件缓存，实现了 **高速、可伸缩的内存分配**，从而让开发者能够像在 CPU 上一样使用动态数据结构，极大降低了 PIM 的软件门槛。

---

### 4. **MXDOTP: A RISC‑V ISA Extension for Enabling Microscaling (MX) Floating‑Point Dot Products**  
**核心贡献**  
- **首个 MX FP8 点积 ISA 扩展**：在 RISC‑V 开源核心 **Snitch** 中加入 **MXDOTP** 指令，直接支持 **8‑bit MXFP8** 格式的块级共享指数缩放点积。  
- **硬件实现细节**：采用 **64‑bit 打包输入**（一次处理 8 条 8‑bit 操作数）并通过 **Stream Semantic Registers (SSRs)** 实现 **每周期 4 条操作数** 的高吞吐供给，利用率最高 **80%**。  
- **实现与评估**：在 12 nm FinFET 上实现，8 核集群在 0.8 V、1 GHz 条件下实现 **356 GFLOPS/W** 的能效。相较于软件基线（FP8 → FP32 强制提升后再做块缩放）实现 **25×** 速度提升、**12.5×** 能效提升，仅增加 **5.1%** 芯片面积。  

**意义解读**  
普通的低位宽浮点（FP8、FP16）在极端压缩时会导致精度急剧下降。**Microscaling** 通过在每块数据中共享一个指数，实现了 **“低位宽+高精度”** 的折中。MXDOTP 通过在硬件层面直接支持该格式的点积，消除了软件层面的类型转换开销，为 **边缘 AI、低功耗加速器** 提供了实用的算子加速路径。

---

### 5. **Introducing Instruction‑Accurate Simulators for Performance Estimation of Autotuning Workloads**  
**核心贡献**  
- **仿真‑到‑调优接口**：构建了一个 **instruction‑accurate simulator**（指令级精确）与 **autotuning** 框架的统一接口，使得调优过程可以在 **任意可获得的硬件**（如普通 PC）上并行运行大量仿真实例。  
- **性能预测模型**：利用仿真收集的 **统计特征**（指令计数、缓存命中率、流水线停顿等），训练多个机器学习 **predictor**，预测不同实现的真实硬件运行时间。  
- **实验结果**：在 x86、ARM、RISC‑V 三类目标平台上，**最优实现**（实际硬件跑出来的最短时间）始终位于 **预测排行的前 3 %**；在嵌入式平台上，仅 **3 次仿真**（并行在 3 台机器上）就能超过直接在目标硬件上跑 10 次的调优效果。  

**意义解读**  
自动调优往往需要在真实硬件上进行大量实验，受限于硬件资源、功耗和时间成本。该工作表明 **“高保真模拟 + 机器学习预测”** 可以在不牺牲调优质量的情况下大幅提升调优效率，为 **资源受限的研究实验室** 与 **产业化前的芯片验证** 提供了可行的工作流。

---

### 6. **Sandwich: Joint Configuration Search and Hot‑Switching for Efficient CPU LLM Serving**  
**核心贡献**  
1. **相位感知计划切换（phase‑wise plan switching）**：在 LLM 推理的 **prefill**（一次性生成多个 token）与 **decode**（逐 token 生成）两个阶段之间动态切换资源分配计划，防止两阶段资源争抢。  
2. **TopoTree 硬件抽象**：构建 **树形拓扑模型** 表示子 NUMA 结构（如 LLC slice、核组），自动完成 **partial core allocation**，实现对硬件子结构的精细调度。  
3. **快速‑先微调（fast‑start‑then‑finetune）动态形状张量程序生成**：在首次运行时通过 **轻量化编译** 生成动态形状算子，再在后续请求中进行 **快速微调**，显著降低编译开销。  
- **整体加速**：在 5 种 x86 / ARM CPU 平台上，**端到端吞吐提升 2.01×**，**最大延迟降低 3.40×**，且生成的 kernel 与静态编译器产生的性能相当，却只需 **千分之一** 的调优成本。  

**意义解读**  
大语言模型（LLM）在云端经常使用 GPU/TPU 加速，但在 **CPU‑only** 环境（边缘、成本敏感的场景）仍然是瓶颈。Sandwich 通过 **软硬件协同**（调度、硬件抽象、动态编译）彻底解决了 **prefill 与 decode 资源冲突** 与 **子 NUMA 结构利用不均** 两大难点，使得 CPU 成为 **可竞争的 LLM 推理平台**，为边缘 AI 应用打开了新局面。

---

## 三、创新方法与技术亮点对比  

| 方法/技术 | 论文 | 关键创新点 | 与同类工作区别 |
|-----------|------|------------|----------------|
| **稀疏解码 + 二进制引擎** | FireFly‑T | 同时支持 **激活稀疏** 与 **脉冲注意力**，并行的 **稀疏解码器** + **SRAM byte‑write** 控制 | 传统 SNN/Transformer 加速器仅聚焦一种稀疏或注意力，缺乏跨模态硬件协同；FireFly‑T 的 **双引擎 + 负载均衡** 是首例完整覆盖。 |
| **三级 on‑chip memory + 超宽寄存器** | Addressing memory bandwidth | 将 **local/intermediate/global** 三层设计与 **ultra‑wide register/data‑shuffler** 结合，提升 **数据重用率** | 大多数向量处理器仍停留在 **两层（寄存器+缓存）**，带宽提升有限；该方案提供 **更细粒度的层次划分**。 |
| **PIM‑malloc + per‑core cache** | PIM‑malloc | **元数据本地化** + **轻量级硬件缓存**，实现 **66×** 分配加速 | 现有 PIM 分配器往往采用 **统一全局元数据**，导致并发冲突；本工作通过 **硬件缓存** 缓解冲突。 |
| **MXDOTP RISC‑V ISA 扩展 + SSRs** | MXDOTP | **块级 MXFP8 点积指令**，利用 **Stream Semantic Registers** 达到 **80%** 资源利用率 | 传统 RISC‑V FP 扩展只支持标量/向量 FP8，需软件层面块缩放；MXDOTP 将块缩放硬连线到指令级，极大提升吞吐。 |
| **Instruction‑accurate simulator + ML predictor** | Instruction‑accurate simulators | 将 **指令级仿真** 与 **性能预测模型** 联合，用 **并行仿真** 替代真实硬件执行 | 过去的调优框架多依赖 **单硬件循环**，效率低；本方案通过 **仿真‑预测闭环** 彻底改变调优流程。 |
| **TopoTree + Phase‑wise hot‑switching + fast‑start‑then‑finetune** | Sandwich | **子‑NUMA 感知** 的 **树形抽象** + **相位热切换** + **动态形状编译** 三位一体 | 先前 CPU LLM 服务系统要么忽视 **硬
