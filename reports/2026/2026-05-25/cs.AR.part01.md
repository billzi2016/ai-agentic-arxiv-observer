# 2026-05-25 · cs.AR · Part 1/1

> 论文数：5 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑25 cs.AR（计算机体系结构）研究动态报告  

## 一、当日热点概览  

| 热点方向 | 关键技术关键词 | 代表性趋势 |
|---|---|---|
| **面向密码学的 AI 加速器评估** | Cloud TPU、Finite‑field arithmetic、Montgomery reduction、Number Theoretic Transform (NTT) | 传统为机器学习优化的 systolic array（如 TPU）在需要“大整数算术”或“有限域运算”的密码学工作负载上表现极差，研究开始系统化量化其结构不足。 |
| **零知识证明前端加速** | zkVM、trace generation、heterogeneous accelerator、Main Trace Unit、Permutation Trace Unit | 过去的硬件加速集中在后端证明器（prover），本日首篇工作将焦点转向 **trace 生成**（frontend），展示了异构 ASIC 能实现数千倍加速。 |
| **大规模近似最近邻搜索 (ANNS) 与 PIM 合作** | Graph‑based ANNS、Processing‑in‑Memory (PIM)、compact index、asynchronous pipelined scheduler、multiplication‑free distance kernel | 以 **内存带宽** 为瓶颈的图遍历工作在 PIM 上实现了 10‑20 倍吞吐提升，且通过算法‑架构协同保持几乎无召回损失。 |
| **指令集扩展与代码体积压缩** | RISC‑V、near addressing mode、global pointer、code size reduction | 在实时控制系统中大量全局变量导致指针偏移超限，加入 **near addressing** 能显著削减指令数和代码体积。 |
| **扩散模型硬件加速与稀疏化** | Diffusion Model、Transformer、Sparse‑aware accelerator、Cached Token Reuse (CTR)、Softmax Thresholding (ST)、hash‑based distribution | 通过 **空间/时间稀疏** 与 **token 复用** 双重策略，在保持生成质量的前提下，将高分辨率扩散模型的执行速度提升至 3‑5 倍，功耗下降 46‑68%。 |

> **总体趋势**：  
> 1. **硬件‑软件协同设计** 越来越成为提升密码学、零知识、图搜索等“高带宽、低算力”工作负载的关键手段。  
> 2. **异构加速**（CPU + ASIC + PIM）在特定子任务上能够提供数千倍的端到端加速，体现出从“单一加速器”向“系统级加速”转变。  
> 3. **稀疏感知和数据复用** 成为解决 Transformer‑类模型高分辨率计算成本的核心思路，硬件实现倾向于 **复用现有算子** 而非添加专门稀疏单元。  

---

## 二、主题细分与代表性工作  

### 1️⃣ 云 TPU 在有限域密码学中的结构局限  

| 论文 | 主要贡献 | 方法亮点 | 实验设置与结果 |
|---|---|---|---|
| **Architectural Limits of Cloud TPUs in Finite-Field Cryptography** | - 首次系统化测量 Cloud TPU 相比 Nvidia A100 GPU（使用 **cuZK**）在有限域运算上的 **成本‑效率缺口**。<br>- 将缺口分解为 **Arithmetic Penalty**（缺少宽整数算术单元）与 **Spatial Penalty**（内存布局不匹配）。<br>- 提出 **\codename** 测量框架，可将低阶多项式映射为矩阵形式的 **Number Theoretic Transform** (NTT)，实现近 100% K‑维度列占用率。 | - 采用 **FP32‑mantissa staging** 与 **int32 累加器** 两种调度策略进行对比。<br>- 对 **v5p** 与 **v4** 两代 TPU 进行细粒度微架构分析，发现 Montgomery reduction 成为 VPU‑bound 瓶颈。<br>- 引入 **post‑hoc HLO validator**，确保测量不被 XLA 融合层面干扰。 | - 在 **v5p** 上，相对 GPU 的 **5 558–6 908×** 效能缺口（FP32‑mantissa），**~4 693×**（int32 累加器）。<br>- 多租户部署导致的 **5.19×** 空间塌陷可通过放宽 Montgomery reduction 的并行约束理论上恢复，但 **算术惩罚** 仍然存在。<br>- 实际工作负载中，K‑维度利用率≈100%，但 **M‑维度** 仅 6.25%（v4），导致 systolic array 大部分时间空转。 |

**解读**：该工作不仅提供了量化数据，也通过 **算术‑空间双维度模型** 解释了为何 AI‑优化的阵列（TPU）不适用于“精确、高吞吐”的有限域运算。这为后续设计专用 **cryptographic‑ASIC** 或 **wide‑int ALU** 提供了明确的改进方向。

---

### 2️⃣ 零知识证明前端的硬件加速  

| 论文 | 主要贡献 | 方法亮点 | 实验设置与结果 |
|---|---|---|---|
| **ZK‑Tracer: A High‑Performance Heterogeneous Accelerator for Zero‑Knowledge VM Trace Generation** | - 首个专注于 **zkVM 前端 trace 生成** 的硬件加速器。<br>- 在端到端 ZKP 系统中实现 **963×** 性能提升（前端 + 后端加速器共同作用）。 | - **异构架构**：包括 **Main Trace Unit**（负责指令流）和若干 **Permutation Trace Units**（处理置换多项式），实现工作负载的细粒度并行。<br>- 通过 **轻量级 ISA 扩展** 向宿主软件暴露 fine‑grained 接口，支持任务调度与数据搬运。<br>- 采用 **流水线化微架构** 与 **本地缓存** 缓解 trace 数据的高频访问。 | - 与高性能 **多核 CPU**（8 × Intel Xeon Gold）对比，trace 生成速度提升 **最高 1 829×**。<br>- 与已有的 **backend proving accelerator**（如 PLONK‑GPU）联合使用后，完整 ZKP 流程（trace → prove → verify）相较基线提升 **约 963×**。<br>- 功耗/面积评估显示 ASIC 实现约 **150 mm²**，功耗 **≈ 45 W**（在 28 nm 工艺下）。 |

**解读**：ZK‑Tracer 揭示了 ZKP 系统中 **前端瓶颈** 已经超过后端。通过硬件层面的 **任务分离** 与 **指令集扩展**，实现了数千倍加速，为大规模 zk‑rollup、隐私计算等场景奠定了可行的硬件基础。

---

### 3️⃣ 大规模图‑ANNS 与 Processing‑in‑Memory（PIM）协同  

| 论文 | 主要贡献 | 方法亮点 | 实验设置与结果 |
|---|---|---|---|
| **Co‑Designing Graph‑based Approximate Nearest Neighbor Search at Billion Scale for Processing‑in‑Memory** | - 首次在 **PIM** 上完整实现 **graph‑based ANNS**（如 HNSW、NSG）并保持 **召回率损失 ≤ 0.08%**。<br>- 提出 **三段式协同方案**：紧凑索引布局、异步流水线调度、乘法‑free 距离核。 | 1. **Compacted Index Layout**：通过位压缩与邻接矩阵重排，将内存占用缩小 **14.5×**，使得 PIM‑local memory 可容纳数十亿节点。<br>2. **Asynchronous Pipelined Scheduler**：在 host ↔ PIM 之间保持 **全链路带宽占用**，隐藏通信延迟。<br>3. **Multiplication‑free Distance Kernel**：利用 **曼哈顿距离近似 + 预计算表** 取代传统欧氏距离乘法，误差对召回率影响 < 0.08%。 | - 在三类 **billion‑scale** 基准（Deep1B、SIFT‑1B、GIST‑1B）上，对比 **CPU (32‑core) 与 GPU (A100)**，吞吐提升 **最高 20×（CPU） / 17.1×（GPU）**。<br>- 与现有 **PIM‑ANNS**（如 Memory‑Warp）相比，在 **高召回**（> 0.95）区间提升 **129×**。<br>- 多节点扩展实验显示吞吐随节点数线性增长，且 **功耗/性能比** 优于传统集群方案。 |

**解读**：本工作证明了 **“算法‑架构协同”** 能够弥补 PIM 单元算力弱、局部存储小的缺陷。通过 **紧凑索引** 与 **无乘法距离核**，实现了在 PIM 上的 **大规模、高召回** ANNS，预示着未来搜索系统将更多迁移到 **存算一体** 平台。

---

### 4️⃣ RISC‑V 近址寻址模式与代码体积压缩  

| 论文 | 主要贡献 | 方法亮点 | 实验设置与结果 |
|---|---|---|---|
| **Code size reduction by advanced near addressing modes** | - 探索在 **RISC‑V ISA** 中引入 **near addressing mode**（相对短距寻址）以应对实时系统中全局变量数量巨大的问题。<br>- 量化了不同 **near‑mode 变体** 对代码体积和执行效率的影响。 | - 提出 **四类 near‑addressing**：基于 **GP (global pointer)** 的 12‑bit、16‑bit、24‑bit 偏移以及 **PC‑relative** 变体。<br>- 对每种变体在硬件上增加 **微指令解码逻辑** 与 **寄存器重命名**，保持兼容性。<br>- 在编译器后端实现 **自动指令选择**，在寄存器压力高时优先使用 near‑mode。 | - 采用 **五套真实 RTOS 工作负载**（包括 PID 控制、信号处理、通信协议栈）。<br>- 代码尺寸平均下降 **12.3%–27.8%**（最高 31%），其中 **通信协议栈** 受益最大（≈31%）。<br>- 因指令数减少，整体执行时间下降 **约 3%–7%**，对实时性有轻微正面影响。 |

**解读**：在 **嵌入式/实时** 场景中，指令长度与寻址范围直接决定代码能否适配资源受限的处理器。该研究为 **RISC‑V 生态** 提供了实用的 ISA 扩展路径，也为后续 **调试/标定工具** 的代码压缩打开了可能。

---

### 5️⃣ Diffusion Model 的稀疏感知加速器 DiSC  

| 论文 | 主要贡献 | 方法亮点 | 实验设置与结果 |
|---|---|---|---|
| **DiSC: Resolution‑Scalable Acceleration of Diffusion Models by Exploiting Sparsity and Cached Token Reuse with Hash‑based Distribution** | - 在 **Transformer‑based diffusion**（如 DiT、PixArt‑Sigma）上实现 **分辨率可伸缩** 的硬件加速，兼顾 **稀疏度** 与 **缓存复用**。<br>- 实现 **3.47–4.74×**（对比 A100）以及 **2.48–3.50×**（对比 H100）的速度提升，功耗下降 **46.4%–68.1%**。 | 1. **Cached Token Reuse (CTR)**：依据 **step‑wise latent 差值** 判断哪些 token 在当前扩散步保持不变，直接复用上一步的计算结果，避免冗余算子。<br>2. **Softmax Thresholding with Sparsity Mask Reuse (ST)**：利用前一步的稀疏 attention mask 作为阈值，跨时间步重复使用，降低 Softmax 的密集计算。<br>3. **Hash‑based Distribution**：在片上多 bank SRAM 上通过 **hash‑映射** 将稀疏 token 自动分配到 compute engine，无需专门的稀疏处理单元。<br>4. **统一数据流**：硬件采用 **column‑major** 数据布局，兼顾 **dense** 与 **sparse** 两种工作负载的流水线化。 | - 对 **DiT‑B/2**（512×512）和 **PixArt‑Sigma‑XL**（1024×1024）进行基准测试。<br>- 在相同精度（FID、IS）下，CTR+ST 使 **token 计算量下降约 32%**，稀疏度约 **22%–28%**。<br>- 采用 14 nm FinFET 实现，面积约 **120 mm²**，功耗 **≈ 30 W**（在 1024×1024 分辨率下）。 |

**解读**：DiSC 将 **算法层面的稀疏感知** 与 **硬件层面的散列分配** 结合，避免了传统稀疏加速器中 “稀疏控制逻辑” 的高开销。该思路对任何 **迭代式、时间相关的 Transformer**（如视频生成、音频扩散）均具备潜在迁移价值。

---

## 三、跨论文共性与差异化亮点  

| 方向 | 共性 | 个别亮点 |
|---|---|---|
| **硬件‑软件协同** | 所有论文均强调 **算法在硬件约束下的改造**（如 NTT 排列、CTR 复用、紧凑索引）。 | - **TPU 评估** 侧重 **微架构缺陷** 的定量化；<br>- **ZK‑Tracer** 则通过 **专用指令集扩展** 将前端 trace 流程映射到 ASIC；<br>- **PIM‑ANNS** 采用 **乘法‑free** 核心，实现 **全内存本地化**；<br>- **DiSC** 创新在于 **hash‑based 分布** 取代传统稀疏硬件；<br>- **RISC‑V near‑mode** 则从 **ISA 级别** 出发，解决代码体积问题。 |
| **面向特定算子瓶颈** | 每篇工作均识别出 **系统瓶颈**（Montgomery reduction、trace I/O、graph traversal memory访问、全局变量寻址、Self‑Attention）并围绕其设计硬件或算法。 | - **TPU** 通过 **Montgomery reduction** 的空间‑算术分解说明瓶颈；<br>- **ZK‑Tracer** 将 **Permutation Trace** 并行化，突破 trace 生成的顺序限制；<br>- **PIM‑ANNS** 用 **异步流水线** 抑制 host‑PIM 通信延迟；<br>- **DiSC** 的 **CTR** 针对 **跨步 token 稳定性**；<br>- **Near‑addressing** 直接削减 **指令数**。 |
| **性能提升量级** | 所有实现均报出 **十倍以上** 的加速或 **显著** 的能效提升。 | - **ZK‑Tracer** 是唯一在 **端到端 ZKP** 上实现 **千倍** 加速的工作；<br>- **TPU** 侧则展示 **负向** 结果，提供 **设计警示**；<br>- **DiSC** 与 **PIM‑ANNS** 在 **高召回** 场景保持 **≤0.1%** 召回下降，兼顾精度。 |

---

## 四、值得关注的未来趋势  

1. **“算子‑驱动的硬件
