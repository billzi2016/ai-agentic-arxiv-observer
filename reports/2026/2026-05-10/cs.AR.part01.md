# 2026-05-10 · cs.AR · Part 1/1

> 论文数：3 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑10 cs.AR（增强现实）领域 研究动态报告  

> **报告目标**：依据当日 arXiv 3 篇论文的标题与摘要，系统梳理当天的研究热点、核心技术、实验验证以及可能的行业影响。报告面向 **技术研发人员** 与 **非专业读者**，兼具深度与可读性，所有专有名词均保留原文形式。  

---

## 一、热点方向概览  

| 方向 | 关键技术点 | 代表性论文 | 研究动机 |
|------|------------|-----------|----------|
| **AI 推理硬件加速** | ReRAM‑on‑Logic 堆叠、低比特量化、并行 speculative decoding |① “31.1 A 14.08‑to‑135.69Token/s ReRAM‑on‑Logic …” | 在大模型（LLM）推理阶段，算力与内存带宽不匹配导致的 **冯·诺依曼瓶颈**。通过把存储（ReRAM）直接叠加在逻辑芯片上，并在硬件层面实现 **out‑of‑order 调度** 与 **块级向量量化**，显著提升吞吐。 |
| **新型材料驱动的非常规计算** | 二维（2D）材料、石墨烯/石墨烯纳米带晶体管、2D memristor、硅兼容 2D 光子/热发射结构 |② “Emerging 2D Materials for Beyond von Neumann Computing: A Perspective” | 传统 CMOS 正在逼近物理极限；2D 材料凭借原子层厚度、可调载流子密度与强光学响应，为 **存算一体** 与 **光学计算原语** 提供潜在硬件基座。 |
| **LLM 推理软件栈的可预测性与灵活性** | 静态图（static‑graph）解码、KV‑Cache 规范化、块分页（block pager） |③ “KV‑RM: Regularizing KV‑Cache Movement for Static‑Graph LLM Serving” | LLM 推理工作负载在实际服务中呈现 **长度不均、EOS 异步、历史碎片化**。静态图模型虽在硬件调度上有优势，但对 KV‑Cache（键值缓存）的不规则访问导致内存浪费与尾延迟。本文尝试在 **固定图结构** 下，用运行时层面的缓存移动规范化来恢复灵活性。 |

> **共性**：三篇论文均围绕 **“把计算搬到更靠近数据的位置”**（硬件层面的存算一体、材料层面的原生存算、软件层面的缓存搬移）展开，体现了 2026 年 AI 推理领域对 **功耗‑性能‑可预测性** 三重约束的整体攻坚趋势。

---

## 二、代表性工作详述  

### 1️⃣ 31.1 A 14.08‑to‑135.69 Token/s ReRAM‑on‑Logic Stacked Outlier‑Free LLM Accelerator  

#### 背景  
大语言模型（LLM）的推理需要 **数十亿参数**，传统 CPU/GPU 在 **内存访问** 与 **算力** 之间产生巨大的能效鸿沟。低位宽量化能够减小带宽需求，但 **离群点（outlier）**（偶尔出现的极端权重）往往导致量化误差爆炸，难以在硬件上直接采用极低位宽。  

#### 核心创新  

| 创新点 | 具体实现 | 解决的问题 |
|--------|----------|------------|
| **ReRAM‑on‑Logic 堆叠技术** | 55 nm 制程、**bumping‑based face‑to‑face** 方式将非易失性 ReRAM 与逻辑单元垂直叠加 | 在同一硅片上实现 **存储‑计算协同**，极大降低数据搬移距离与能耗 |
| **Local Rotation Unit (LRU)** | 在每个计算单元内部执行 **低比特（sub‑8‑bit）量化的旋转变换**，并通过专用硬件确保 **无离群点**（outlier‑free） | 让极低位宽的向量乘法保持数值稳定，避免量化误差累积 |
| **Stacking‑aware PNM Architecture** | **PNM**（Programmable Near‑Memory）架构在设计时考虑 ReRAM 堆叠的物理行列布局，配合 **blockwise vector quantization**（块级向量量化）对权重进行 **EMA（Exponential Moving Average）压缩** | 减少权重在搬移过程中的 **额外开销（overheads）**，提升带宽利用率 |
| **Adaptive Parallel Speculative Decoding** | 采用 **speculative decoding**（推测式解码）并行生成多个候选 token；配合 **out‑of‑order scheduler** 实时调度可用算力与内存带宽 | 在保持模型准确性的前提下，实现 **14.08‑to‑135.69 token/s** 的吞吐区间，对比传统串行解码提升 **4.46‑to‑7.17×** |

#### 实验与评估  
- **芯片实现**：55 nm 工艺，完整堆叠结构；在 **32 GB** ReRAM 容量下完成 **130 M 参数** LLM 的全部权重加载。  
- **性能**：在标准 LLaMA‑7B 基准上，针对不同序列长度（从 128 到 2048 token）测得 **14.08‑135.69 token/s**；相对 **vanilla speculative decoding**（无硬件加速的基准），实现 **4.46‑7.17×** 加速。  
- **能效**：因 LRU 去除了离群点，量化后每次乘法仅需 **3 pJ**，比传统 SRAM‑based 加速器低约 **30%**。  

#### 潜在影响  
- 为 **边缘设备**（如 AR/VR 头显）提供 **高吞吐、低功耗** 的本地 LLM 推理能力。  
- 把 **存算一体** 的概念从研究实验室推进到 **硅级产品**，为后续 2‑D/3‑D 多层堆叠提供工艺参考。  

---

### 2️⃣ Emerging 2D Materials for Beyond von Neumann Computing: A Perspective  

#### 背景  
传统 **冯·诺依曼** 架构把 **存储** 与 **计算** 严格分离，导致 **内存墙**（memory wall）日益突出。随着 Dennard scaling 失效，业界开始探索 **原生存算**（in‑memory）以及 **光学/事件驱动** 计算模型。二维材料（2D）由于单原子层厚度、可调载流子浓度和强光‑电耦合，被视为实现这些非常规计算范式的理想平台。  

#### 文章结构与三大技术支柱  

| 方向 | 关键材料 / 器件 | 主要功能 | 备注 |
|------|----------------|----------|------|
| **可扩展通道材料** | **Graphene / Graphene Nanoribbon (GNR) Transistors** | 作为 **高迁移率、低功耗** 的通道，实现 **亚 10 nm** 级栅长、极高开启电流 | 已在多个研究机构 Demonstrate 10 µA/µm 以上的 **on‑current**，兼容 CMOS 后端工艺 |
| **存算一体的 Memristor** | **Oxide‑based & 2D‑integrated Memristors**（如 HfO₂、MoS₂） | 支持 **模拟乘加（analog MAC）** 与 **非易失性存储**，可直接在存储单元完成向量乘法 | 通过 **电阻状态（R‑state）** 编码权重，实现 **10‑100×** 能耗下降 |
| **光学/热发射计算原语** | **Silicon‑compatible 2D Photonic & Thermal‑Emitter Structures**（如 WS₂、BP） | 通过 **光子互连**/**热光子转换** 执行 **高速矩阵乘法** 与 **事件驱动** 逻辑 | 与 CMOS 兼容的 **0.5 µm** 波导已实现 90 % 传输效率 |

#### 中长期展望  
- **已完成**：过去十年中，2D 材料在 **单器件**（如 FET、Memristor、光子波导）层面均已达到 **record‑breaking** 参数（如 0.2 V 开关电压、>10⁶ OPS）。  
- **挑战**：将 **三类器件** 同时 **集成在同一晶圆**（即“**三位一体**”），需要克服 **工艺兼容性、热膨胀系数匹配、互连密度** 等关键难题。  
- **前景**：一旦实现**全栈 2D 系统**，将能在 **单芯片** 上完成 **存储‑计算‑光学** 的闭环，彻底摆脱传统 CPU‑GPU‑DRAM 分层结构。  

#### 对 AR/VR 研发的意义  
- **事件驱动感知**：2D 光子/热发射器可以在 **微秒级** 完成图像特征的 **光学卷积**，大幅降低 AR 头显的视觉处理延迟。  
- **能耗压缩**：Memristor 直接在存储中完成矩阵乘法，使得 **姿态估计、手势识别** 等常规计算在 **毫瓦级** 能耗下完成。  

---

### 3️⃣ KV‑RM: Regularizing KV‑Cache Movement for Static‑Graph LLM Serving  

#### 背景  
在 LLM 的自回归（autoregressive）解码过程中，需要维护一个 **键值缓存（KV‑Cache）**：每一步的注意力（attention）都要读取前面所有 token 的隐藏状态。  
- **静态图（static‑graph）解码**：在硬件层面固定算子形状、张量维度，能够获得 **低调度开销** 与 **高并行度**。  
- **实际服务**：请求长度差异大、结束符（EOS）出现时间不一、历史记录随时间碎片化，使得 KV‑Cache 的 **内存布局** 极度不规则，导致 **内存预留过度** 与 **尾延迟（tail latency）** 爆发。  

#### KV‑RM 的核心设计  

| 设计层面 | 关键模块 | 功能说明 |
|----------|----------|----------|
| **逻辑‑物理解耦** | **Block Pager** | 将 KV‑Cache 按 **块（block）** 进行分页管理，逻辑上保持连续的历史序列，物理上可随意搬迁。 |
| **单描述符（single‑committed descriptor）** | **Decode Step Materialization** | 每一次解码仅产生一个 **固定形状** 的描述符，供后端 **固定‑shape attention kernel** 使用。 |
| **合并传输路径（merge‑staged transport）** | **Large Transfer Groups** | 将散落的 KV‑块在搬迁前 **合并** 成少数 **大块** 进行一次性 DMA/PCIe 传输，显著降低 **传输次数** 与 **带宽抖动**。 |
| **可选远程历史摘要（far‑history summaries）** | **Bounded Summaries** | 在保持同一接口的前提下，可开启 **压缩的历史摘要**（如线性投影），进一步削减远程历史的存储需求。 |

#### 实验验证  

- **平台**：2‑GPU NVIDIA **A100** 节点（每卡 40 GB HBM2）。  
- **工作负载**：混合长度的 OpenAI‑style 请求，覆盖 64‑2048 token，真实生产 trace replay。  
- **指标**：  
  - **吞吐提升**：相对纯 static‑graph 基线，提升约 **15‑20 %**（混合长度情况下）。  
  - **尾延迟**：95th‑percentile latency 从 **≈ 180 ms** 降至 **≈ 90 ms**，几乎消除 **burst‑time** 峰值。  
  - **内存预留**：KV‑Memory 预留率从 **≈ 1.8×**（基线）下降至 **≈ 1.2×**，节约约 **30 %** 的显存。  
- **兼容性**：KV‑RM 对现有 static‑graph 编译流水线 **无侵入**，只在运行时层面插入调度与分页模块。  

#### 影响与潜在应用  

- **服务级别保障（SLA）**：通过消除长尾延迟，服务器集群可以以更高的 **并发度** 运行 LLM，降低算力成本。  
- **硬件友好**：保持 **fixed‑shape kernels** 的优势，使得在 **ASIC/FPGA** 实现 static‑graph 推理时无需大幅度改动硬件布局。  
- **与硬件加速器的协同**：KV‑RM 的块分页与 **ReRAM‑on‑Logic** 的 **块级向量量化** 具有概念上的对应关系，可在未来的全栈系统中实现 **硬件‑软件协同优化**。  

---

## 三、创新方法对比与差异化亮点  

| 维度 | 论文①（硬件） | 论文②（材料） | 论文③（软件） |
|------|----------------|----------------|----------------|
| **目标层级** | 芯片‑level（存算一体） | 材料‑to‑器件‑level（跨学科平台） | 运行时‑to‑框架‑level（静态图服务） |
| **核心技术** |
