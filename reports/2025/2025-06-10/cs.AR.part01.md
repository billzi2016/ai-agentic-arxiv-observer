# 2025-06-10 · cs.AR · Part 1/1

> 论文数：4 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑06‑10 cs.AR 每日研究动态报告**  
（共 4 篇论文，全部来自 **Computer Architecture** 主题）

---

## 一、当日热点方向概览  

| 方向 | 关键技术关键词 | 主要关注点 |
|------|----------------|------------|
| **隐私计算硬件** | Fully Homomorphic Encryption (FHE)、bootstrappable 参数、streaming 架构、NTT/FFT 可重构引擎 | 通过硬件降低客户端同态加密的计算开销，使端侧加密能够在功耗/面积受限的芯片上实现。 |
| **大模型在 FPGA 上的高效部署** | Vision Transformer、Mixture‑of‑Experts (MoE)、双阶段量化、流式 attention、资源感知调度 | 兼顾模型精度与 FPGA 资源，突破传统 ViT 高算力壁垒，显著提升吞吐与能效。 |
| **多精度自适应 AI 加速** | SIMD、可重构 MAC、4/8/16‑bit Fixed‑point、floating‑point、posit、层级自适应精度 | 单一硬件块同时支持多种数值格式，依据不同层的误差敏感性自动切换精度，实现训练/推理同平台。 |
| **单时步 Spiking Neural Network (SNN) 加速** | 单时步推理、Temporal‑efficient training (TET) loss、output‑stationary (OS) 数据流、压缩 spikes 表示 | 通过算法‑硬件协同设计，将原本需数十‑数百时间步的 SNN 压缩至 1 步，极大降低延迟与能耗。 |

> **整体趋势**：从“突破算力”向“精细化资源管理、精度自适应、端侧算力与隐私保护共融”转变；硬件与算法的紧耦合（co‑design）成为提升能效的主流手段。

---

## 二、代表性工作逐篇解读  

### 1. **ABC‑FHE : A Resource‑Efficient Accelerator Enabling Bootstrappable Parameters for Client‑Side Fully Homomorphic Encryption**

- **核心贡献**  
  - 第一次在 **客户端** 实现可支持 **bootstrappable** 参数的 FHE 加速器，显著削减了传统上 10 000 倍的计算膨胀。  
  - 采用 **streaming 架构**，最大化性能密度并最小化片上/片外存储交互。  
  - 设计了 **可重构 Fourier 引擎**，能够在 **NTT** 与 **FFT** 两种模式之间切换，满足 CKKS（同态加密方案）在不同阶段的数值需求。  
  - 集成 **片上伪随机数生成器** 与 **统一的 on‑the‑fly twiddle factor 生成器**，彻底摆脱大容量系数表，降低 DRAM 访问。  
  - 通过 **任务调度优化**（针对 CKKS 编码、加密、解码、解密四阶段）实现低延迟。  

- **硬件实现**  
  - 采用 28 nm CMOS，**芯片面积 28.638 mm²**，功耗 **5.654 W**。  
  - 与传统 CPU 对比：编码+加密 **1112×** 加速；相较最先进的客户端加速器提升 **214×**。  
  - 解码+解密相同量级分别实现 **963×**（CPU）与 **82×**（现有加速器）提升。  

- **应用场景**  
  - 端侧隐私计算（如移动设备、IoT 网关）需要在本地完成同态运算的场景；尤其适用于 **bootstrappable** 参数，即能够在同态运算中“刷新”密文的高级安全需求。

---

### 2. **CoQMoE : Co‑Designed Quantization and Computation Orchestration for Mixture‑of‑Experts Vision Transformer on FPGA**

- **核心贡献**  
  - 提出 **双阶段量化方案**：① 采用“precision‑preserving complex quantizer”保持模型细节；② 通过 **scale re‑parameterization** 将其转化为硬件友好的简化量化器，整体 **仅 0.28 %** 的精度损失。  
  - 设计 **资源感知加速器架构**：包括 **latency‑optimized streaming attention kernels** 与 **可复用的线性算子**，在保证计算吞吐的同时显著压缩资源占用。  
  - 实现 **近 155 FPS**（在 FPGA 上运行 MoE‑ViT），吞吐提升 **5.35×**，能耗降低 **>80 %**，相较于最先进的 FPGA MoE 加速器。  

- **实现细节**  
  - 通过 **dual‑stage quantization + scale re‑parameterization**，在硬件层面实现 8‑bit甚至更低位宽的乘法，而不牺牲模型准确率。  
  - **流式 attention** 采用分块调度，避免了大规模矩阵的完整存储，实现 **内存访问最小化**。  
  - 代码已开源（https://github.com/DJ000011/CoQMoE），便于社区复现与后续扩展。  

- **应用场景**  
  - 对算力受限的边缘设备（如无人机、AR/VR 终端）部署大规模视觉模型；尤其是 **Mixture‑of‑Experts** 结构，能够在不线性增长计算成本的前提下提升模型容量。

---

### 3. **POLARON : Precision‑aware On‑device Learning and Adaptive Runtime‑configurable AI acceleration**

- **核心贡献**  
  - 构建 **PARV‑CE**：一个 **SIMD‑enabled 多精度 MAC 引擎**，统一数据通路支持 **4/8/16‑bit 定点、floating‑point、posit** 五大数值格式。  
  - 引入 **层自适应精度策略**，依据每层对整体误差的敏感度自动选择最合适的数值宽度，实现 **性能‑能耗两条线的最优平衡**。  
  - **量化感知执行 + 可重构 SIMD 流水线**，软硬件协同实现 **训练与推理同平台**，覆盖 **DNN、RNN、RL、Transformer** 等多种工作负载。  

- **实验结果**  
  - 在 **PDP（Performance‑per‑Watt）** 上提升 **最高 2×**，资源占用比最先进设计 **降低 3×**，且 **FP32 基准的准确率下降 ≤ 1.8 %**。  
  - 支持 **边缘平台上本地微调**，可在功耗受限环境下完成模型更新。  

- **应用场景**  
  - 需要 **动态精度切换**（如边缘 AI 推理、在线学习、实时控制）的场景；尤其适用于 **多任务、混合精度** 的复杂模型。

---

### 4. **STI‑SNN : A 0.14 GOPS/W/PE Single‑Timestep Inference FPGA‑based SNN Accelerator with Algorithm and Hardware Co‑Design**

- **核心贡献**  
  - **单时步推理**：通过 **Temporal‑efficient Training (TET) loss** 引入的 **Temporal pruning**，将原本需多时间步的 SNN 压缩至 **1 step**，在保持精度的前提显著降低延迟。  
  - **硬件层面**：采用 **output‑stationary (OS) 数据流**，省去膜电位（membrane potential）存储，降低内存访问次数。  
  - **压缩 & 排序的 spikes 表示**：将 spikes 进行压缩排序后缓存于 **line buffer**，提升数据复用率并进一步削减访存开销。  
  - **可配置卷积单元**：支持 **depthwise separable convolutions (DSC)** 与传统卷积，通过 **参数化计算阵列** 与 **PE 计算模式切换**，实现轻量模型的高灵活性。  
  - **并行处理**：提供 **inter‑layer 与 intra‑layer** 两层并行机制，提升吞吐，适配资源受限的 FPGA 环境。  

- **能效表现**  
  - 达到 **0.14 GOPS/W/PE**，在单时步 SNN 推理任务中展现出极佳的功耗‑性能比。  

- **应用场景**  
  - 事件驱动的低功耗视觉/感知系统（如智能传感器、神经形态芯片原型），尤其强调 **低时延、极致能效** 的边缘部署。

---

## 三、新颖方法深度剖析（共性‑差异）  

| 方向 | 共同技术趋势 | 论文间的差异与亮点 |
|------|--------------|-------------------|
| **资源/能效极致优化** | - **Streaming / 流式数据流**（ABC‑FHE、CoQMoE、STI‑SNN）<br>- **输出/输入驻留（OS/IS）数据流**（STI‑SNN）<br>- **片上随机数/系数生成**（ABC‑FHE） | • **ABC‑FHE** 专注于 **同态加密** 的 **NTT/FFT 可重构引擎**，在加解密流水线上实现 1000 倍加速。<br>• **CoQMoE** 将重点放在 **attention** 与 **Mixture‑of‑Experts** 的 **双阶段量化**，实现 >80% 能耗削减。<br>• **STI‑SNN** 通过 **单时步** 与 **spike 压缩**，在 FPGA 上实现 **GOPS/W/PE** 级别的最小化能耗。 |
| **多精度/自适应计算** | - **统一数据通路** 支持多种数值格式（PARV‑CE）<br>- **层级精度选择**（POLARON）<br>- **可切换 NTT/FFT**（ABC‑FHE） | • **POLARON** 覆盖 **fixed‑point、float、posit**，并通过 **层自适应** 动态调度；<br>• **ABC‑FHE** 仅在 **NTT** 与 **FFT** 两种模式之间切换，针对 **同态加密** 的特定算子做专门优化；<br>• **CoQMoE** 的双阶段量化是在 **训练后** 固化的量化方案，虽不在运行时切换，但通过 **scale re‑parameterization** 达到硬件友好。 |
| **算法‑硬件协同设计（Co‑design）** | - **任务调度/调度优化**（ABC‑FHE）<br>- **Temporal pruning + TET loss**（STI‑SNN）<br>- **Dual‑stage quantization + streaming attention**（CoQMoE） | • **STI‑SNN** 的 **单时步** 直接来源于新的 **TET loss**，硬件设计随之做 **OS 数据流** 与 **spike 压缩** 兼容；<br>• **CoQMoE** 在 **quantization** 与 **hardware orchestration** 之间形成闭环，使得 **accuracy 与资源** 同时受控；<br>• **ABC‑FHE** 将 **任务调度** 与 **硬件流水线** 细粒度耦合，确保 CKKS 四阶段无缝衔接。 |
| **支持训练/微调** | - **On‑device learning**（POLARON）<br>- **FPGA 支持脉冲网络**（STI‑SNN） | • **POLARON** 明确声明 **on‑device training**，在边缘实现模型更新；<br>• 其余三篇主要聚焦 **推理**（CoQMoE、STI‑SNN）或 **加密/解密**（ABC‑FHE）。 |

---

## 四、值得关注的趋势与前景  

1. **端侧同态加密加速器的崛起**  
   - ABC‑FHE 的实验表明，在 28 nm 级别的 **芯片面积 <30 mm²**、功耗 <6 W 的约束下，仍可实现 **千倍级**的加密加速。随着边缘设备对数据隐私的需求提升，预计会出现更多 **客户端‑FHE 加速器**（可能向 7 nm/5 nm 迁移以进一步降低功耗）。  

2. **Mixture‑of‑Experts 在硬件上的可行性**  
   - CoQMoE 证明 **MoE‑ViT** 并非只能在云端巨型服务器上运行，**双阶段量化 + 资源感知调度** 让其在中等规模 FPGA 上实现 **>150 FPS**。这暗示未来将有 **“专家路由+硬件加速”** 的生态，特别适用于 **多任务视觉系统**。  

3. **统一多精度 MAC 引擎的通用化**  
   - POLARON 的 **PARV‑CE** 通过 **SIMD** 与 **可重构数值路径**，在 **4/8/16‑bit、float、posit** 多格式之间无缝切换。此类 **precision‑agnostic** 设计有望成为 **边缘 AI SoC**
