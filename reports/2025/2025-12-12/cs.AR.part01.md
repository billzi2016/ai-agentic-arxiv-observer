# 2025-12-12 · cs.AR · Part 1/1

> 论文数：3 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑12‑12  cs.AR 当日研究动态报告  

**主题聚焦**：  
- **边缘设备上的大语言模型（LLM）和多模态大语言模型（MLLM）推理**  
- **极限图算（All‑Pairs Shortest Paths, APSP）加速**  
- **“近存计算”与 **“可重构/异构芯片”** 体系结构的协同设计**  

这三篇论文分别从 **动态部分可重构 FPGA 加速**、**处理器‑内存（Processing‑in‑Memory, PIM）系统**、以及 **芯片‑级异构记忆（DRAM+RRAM）** 三个技术路线出发，对同一根本瓶颈——**数据搬移与带宽限制**进行突破。下面按**热点方向 → 代表性工作 → 细分技术 → 趋势与关注点** 的逻辑展开，力求让非专业读者也能把握每项创新的核心价值。

---

## 1. 热点方向概览  

| 方向 | 关键挑战 | 典型技术路线（本日三篇论文） |
|------|----------|------------------------------|
| **边缘LLM/MLLM推理** | 拼接数万 token 时，**prefill**（前置计算）耗费大量矩阵乘，**decode**（逐词生成）受 KV‑cache 带宽限制，导致延迟呈指数上升。 | PD‑Swap（FPGA 动态可重构）<br>CHIME（芯片‑级异构近存） |
| **大规模图算法（APSP）** | 传统算法需要 O(N³) 次数据搬移，内存带宽成为首要瓶颈。 | RAPID‑Graph（2.5D PIM + 递归分块） |
| **近存计算 + 异构记忆** | 计算和权重/中间状态分布在不同存储介质上，跨介质传输消耗能量与时间。 | PD‑Swap（仅重构注意力单元）<br>CHIME（M3D‑DRAM + RRAM 芯粒）<br>RAPID‑Graph（PCM 计算层 + logic die） |

> **科普提示**：  
> - **prefill**：一次性把整个 prompt（可能上万 token）映射成模型内部的向量表示，需要大量矩阵乘法。  
> - **decode**：模型在已有上下文基础上逐词生成，下一个词的计算主要是查找和更新 **KV‑cache**（键值缓存），它的读写带宽决定了整体速度。  
> - **KV‑cache** 越大，尤其在多模态（图像→大量视觉 token）场景下，存储需求呈指数增长，成为“带宽瓶颈”。  

---

## 2. 代表性工作综述（共性与差异）

### 2.1 共同点  

1. **对“计算‑存储分离”进行硬件层面的显式划分**：  
   - PD‑Swap 将 **prefill** 与 **decode** 的注意力模块分别实现为两套专用硬件，然后通过 **Dynamic Partial Reconfiguration (DPR)** 在运行时切换。  
   - CHIME 把 **注意力计算** 放在低延迟的 **3D‑DRAM**（带宽优势）上，把 **权重** 存放在高密度 **RRAM**（非易失性）芯粒里。  
   - RAPID‑Graph 在 **PIM** 堆栈内部完成 Floyd‑Warshall 与 Min‑Plus 两种核心算子，实现“**全程在存**”的计算模式。  

2. **利用“系统层面模型（roofline / design space exploration）”指导硬件资源配比**，确保在面积、功耗、路由约束下最大化吞吐。  
3. **面向真实规模数据集进行实测**（如 OGBN‑Products 2.45 M‑node、FastVLM/MobileVLM 多模态模型），并与 **GPU（NVIDIA H100、Jetson Orin NX）** 等业界基准对比，给出 **×‑倍** 的性能/能效提升。  

### 2.2 关键差异  

| 论文 | 加速目标 | 主要硬件平台 | 关键创新点 | 实验基准 |
|------|----------|--------------|-----------|----------|
| **PD‑Swap** | 端到端 LLM **prefill+decode** 推理，特别是**长上下文**（>10k token） | **Edge FPGA**（低功耗） | - **DP‑reconfiguration** 把注意力单元拆成 **compute‑heavy prefill engine** 与 **bandwidth‑optimized decode engine**；<br>- 只对注意力模块进行动态重配，保持矩阵乘法与权重缓冲为 **static**；<br>- 通过 roofline‑模型联合优化 **reconfigurable region 大小、并行度、重配置延迟隐藏**。 | 与前沿 Edge‑FPGA 方案对比，**27 tokens/s** 解码吞吐，提升 **1.3×‑2.1×**（长上下文提升更明显）。 |
| **RAPID‑Graph** | **全精度 APSP**（不近似）在 **大规模图** 上的加速 | **2.5D PIM 堆栈**（两块 PCM 计算 dies + 逻辑 die + 高带宽 Scratchpad） | - **递归感知划分器** 将图划分为 **vertex tiles**，使 Floyd‑Warshall 与 Min‑Plus 可以 **完全原位** 在 PIM 数组内执行，削减数据依赖；<br>- 采用 **phase‑change memory (PCM)** 计算阵列，实现 **in‑place** 乘加；<br>- 采用 **外部非易失性存储** 保存最终 APSP 结果，形成完整的 **存‑算‑存闭环**。 | 在 OGBN‑Products 2.45 M‑node图上，比同类 **GPU 集群** 快 **5.8×**，能效提升 **1,186×**；相较于已有 PIM 加速器，速度 **8.3×**、能效 **104×**。 |
| **CHIME** | **Edge 多模态 LLM**（视觉+语言）推理，兼顾 **低延迟** 与 **极致能效** | **Chiplet‑based 异构 Near‑Memory**（M3D‑DRAM + RRAM） | - 将 **注意力算子** 部署在 **Monolithic 3D DRAM**，利用其 **低时延高带宽**；<br>- 将 **模型权重** 放在 **RRAM** 芯粒，实现 **非易失性、超高密度** 存储；<br>- **融合 kernel** 与 **映射框架** 在芯粒间“**近存执行**”，显著降低跨芯粒流量；<br>- 与纯 **M3D‑DRAM** 设计比较，能效提升 **7%**、性能提升 **2.4×**。 | 在 **FastVLM（0.6B/1.7B）** 与 **MobileVLM（1.7B/3B）** 上，较 **Jetson Orin NX** 达 **54×** 加速、**246×** 能效提升；相较于 PIM 加速器 **FACIL**，吞吐提升 **69.2×**。 |

---

## 3. 细分技术解读  

### 3.1 PD‑Swap：在 Edge FPGA 上实现 Prefill‑Decode 解耦  

1. **背景**  
   - 1.58‑bit **BitNet‑style** Transformer（使用 **ternary weights**）已经可以在边缘 FPGA 上实现 **Aggressive Quantization**，但 **prefill** 随序列增长会导致 **quadratic** 计算成本，decode 随 KV‑cache 增大出现 **带宽瓶颈**。  
2. **核心技术**  
   - **Dynamic Partial Reconfiguration (DPR)**：在运行时仅重新配置 **attention subsystem**，而 **矩阵乘法引擎** 与 **权重缓冲** 保持不变。  
   - **两套注意力实现**  
     - **Prefill Engine**：**Token‑parallel**，强调 **算力密集**（dense mm），利用 FPGA 大量 **DSP** 与 **URAM** 并行执行。  
     - **Decode Engine**：**KV‑cache‑centric**，优化 **内存带宽**，采用 **流水线式读写** 与 **压缩缓存结构**，降低对外部 DDR/LPDDR 带宽的依赖。  
   - **Roofline‑ inspired 评估模型**：将 **算力上限** 与 **带宽上限** 同时建模，帮助选取 **reconfigurable region 大小**（≈ 30% 总逻辑），并在 **重配置延迟** 与 **计算延迟** 之间做时间隐藏。  
3. **实验与结果**  
   - 在 **Edge‑FPGA**（Xilinx/U250 类）上，以 **27 tokens/s** 的解码吞吐为峰值（相对传统单流设计提升 **1.3‑2.1×**）。  
   - 随 **上下文长度** 从 1k → 20k token 增长，提升比例更大，验证了 **decode‑centric** 带宽瓶颈被成功缓解。  
4. **意义**  
   - 首次在 **同一 FPGA** 上通过 **硬件层面的功能切换** 完全摆脱了 “一个硬件必须兼顾两种截然不同的工作负载” 的设计妥协，为 **可重构边缘 AI** 奠定了可复制的范式。  

---

### 3.2 RAPID‑Graph：递归感知划分 + 2.5D PIM 实现 Exact APSP  

1. **背景**  
   - APSP 在社交网络、交通路网、分子图等场景是基础设施，但 **O(N³)** 的数据搬移让 GPU/CPU 难以突破带宽极限。  
2. **核心技术**  
   - **递归感知划分器（recursion‑aware partitioner）**：把原始图切分为 **vertex tiles**，每块内部可以独立进行 **Floyd‑Warshall** 或 **Min‑Plus** 计算，避免跨块数据依赖。  
   - **2.5D PIM 堆栈**：  
     - 两块 **Phase‑Change Memory (PCM)** 计算 dies 负责 **in‑place 加法/最小化**（Min‑Plus），利用 PCM 的 **原位乘加** 能力；  
     - **Logic die** 提供调度、控制与局部缓存；  
     - **高带宽 Scratchpad** 负责临时结果与块间通信。  
   - **外部非易失性存储**：大规模 APSP 结果（N²）直接写入持久化 NVM，避免二次搬移。  
3. **实验与结果**  
   - 在 **OGBN‑Products（2.45M 节点）** 上，**5.8×** 加速相对 **GPU 集群**（8× V100），能耗下降 **1,186×**。  
   - 与现有 **PIM** 加速器比较，**速度 8.3×**、**能效 104×** 的提升，表明递归划分 + 完全 in‑place 计算的组合是突破瓶颈的关键。  
4. **意义**  
   - 证明 **近存计算** 不仅可用于矩阵乘法（如 LLM），更能在 **动态规划**（APSP）这类需大量数据依赖的图算法中实现 **全精度** 加速，开启了 **PIM + 递归算法协同** 的新研究方向。  

---

### 3.3 CHIME：芯片‑级异构 Near‑Memory 加速 Edge 多模态 LLM  

1. **背景**  
   - 多模态 LLM（MLLM）在边缘设备上运行时，需要把 **高分辨率图像** 编码为 **上千 token**，导致 KV‑cache 大幅膨胀，跨芯片通信成为延迟与能耗的根源。  
2. **硬件架构**  
   - **M3D‑DRAM**（Monolithic 3D DRAM）：提供 **低时延、高带宽** 通道，专用于 **注意力矩阵的查询/写入**。  
   - **RRAM 芯粒**：采用 **非易失性电阻式随机存取存储（Resistive RAM）**，以 **≈ 10‑bit** 量化存放模型权重，实现 **超高密度** 与 **零泄漏功耗**。  
   - 两者通过 **chiplet‑level interposer** 进行 **高带宽、低延迟** 互联，实现 **Near‑Memory**（“靠近记忆”）计算。  
3. **映射框架**  
   - **Fused Kernel Scheduler**：将 LLM 主干的 **self‑attention** 与 **visual token embedding** 融合为 **单个计算阶段**，在 DRAM 上直接读取视觉 token，避免在 CPU/GPU 与显存之间反复搬运。  
   - **跨芯粒流量最小化**：所有 **KV‑cache** 更新均在 DRAM 内完成，权重读取只在 RRAM 中一次性加载到本地高速缓存，随后复用。  
4. **实验与结果**  
   - 在 **FastVLM（0.6B/1.7B）** 与 **MobileVLM（1.7B/3B）** 上，与 **NVIDIA Jetson Orin NX**（业界主流 Edge GPU）相比，**吞吐提升 54×**，**能效提升 246×**（116.5‑266.5 token/J 对比 0.7‑1.1 token/J）。  
   - 与最先进的 PIM 加速器 **FACIL** 相比，**吞吐提升 69.2×**；与仅使用 **M3D‑DRAM** 的基线比较，**能效提升 7%、性能提升 2.4×**。  
5. **意义**  
   - 将 **高带宽 DRAM** 与 **高密度 RRAM** 的优势在 **同一 chiplet‑层级** 融合，为 **边缘多模态推理** 提供了“一站式”解决方案，展示了 **存算融合** 与 **异构记忆** 在真实 AI 工作负载中的落地潜力。  

---

## 4. 新颖方法剖析  

| 方法 | 关键创新 | 适用场景 | 与传统方案的核心区别 |
|------|----------|----------|---------------------|
| **Dynamic Partial Reconfiguration (DPR) + Phase‑Specialized Attention** | 把注意力模块划分为 **prefill‑heavy** 与 **decode‑heavy** 两套硬件，动态切换，隐藏重配延迟 | 长序列 LLM 推理（Edge FPGA） | 传统 FPGA 加速器只能固定单一数据流
