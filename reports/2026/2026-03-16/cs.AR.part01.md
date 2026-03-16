# 2026-03-16 · cs.AR · Part 1/1

> 论文数：6 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2026‑03‑16 cs.AR 研究动态报告  
**主题**：在增强现实（AR）与大语言模型（LLM）加速交叉领域，硬件架构、存储协同、通信压缩以及轻量化视觉前端的创新正迅速聚集。本文基于当日 6 篇公开论文，系统梳理热点方向、代表性工作、技术亮点，并提出值得关注的趋势。

---

### 一、热点方向概览  

| 方向 | 关键挑战 | 本日代表性突破 |
|------|----------|----------------|
| **LLM 推理的动态计算与异构加速** | 参数规模（上百 GB）导致功耗、带宽、存储三方面瓶颈；传统硬件假设所有 token、所有层均需等量计算，浪费严重。 | *SkipOPU*（FPGA 动态调度）、*bitSMM*（位串 MAC、可变位宽）、*DUET*（预填/解码分离芯片let）三篇分别从路由、精度、体系结构层面提供了“按需算”方案。 |
| **芯片let 间通信压缩** | LLM 在多芯片let 上分布时，跨芯片的激活/KV 迁移占据大部分链路带宽。 | *LEXI* 通过指数流的 Huffman 编码实现 30‑45 % 延迟削减；*SkipOPU* 的 KV 历史缓冲也在同一目标上做了缓存重用。 |
| **存储系统‑错误管理共设计** | NAND/新型存储在高密度、低功耗下错误率上升，需要固件和硬件协同优化。 | *Co‑Design of Memory‑Storage Systems* 引入可解释机器学习模型，量化不同工作负载对错误管理（EM）策略的影响，为 SSD 代际演进提供数据驱动的决策依据。 |
| **AR 端侧轻量视觉** | AR/VR 眼镜的功耗与算力极度受限，必须在 <10 ms、<100 mW 内完成实时检测。 | *GLANCE* 采用记忆查表的 “weight‑less” 视线估计 + 注意力驱动 ROI 检测，实现 48 % mAP、近 50 % 能耗下降。 |

---

### 二、代表性工作详评  

#### 1. **SkipOPU – 动态分配的 FPGA Overlay Processor**  
- **核心贡献**  
  1. **轻量路由机制**：把非线性模块的 **reduction**（如 Softmax）与 **element‑wise** 计算解耦，采用增量式 reduction，使 reduction 与相邻的线性算子（router、矩阵乘）融合，实现隐藏延迟的流水线。  
  2. **float‑fixed 混合 PE 阵列**：观察到激活对数值精度更敏感、权重可容忍更低位宽，设计了同时支持 floating‑point 与 fixed‑point 的处理单元，提升资源利用率。  
  3. **DSP Over‑Packing**：在 AMD U280 FPGA 的 DSP 块上实现“多任务打包”，在不增加额外 DSP 的前提下提升算力密度。  
  4. **KV 历史缓存**：基于跨层 KV 不变性（pruned token 在不同层的 KV 内容相同），在片上预留专用缓存，避免解码阶段对 HBM 的不规则访问，降低带宽压力。  
- **实验结果**  
  - 对比主流 GPU 与现有 FPGA 加速器，**带宽利用率提升 1.23‑3.83×**。  
  - 在不同序列长度下，KV 存储需求最高可削减 **25.4 %**。  
- **意义解读（面向非专业读者）**  
  动态计算相当于“只对重要的句子词进行深度思考”，而 SkipOPU 的硬件直接把这种“挑重点”能力搬到 FPGA 上，使得在功耗受限的设备上也能跑大模型。

#### 2. **bitSMM – Bit‑Serial Matrix‑Multiplication Accelerator**  
- **核心贡献**  
  1. **位串 MAC 核**：采用 **bit‑serial** 乘加单元，支持 1‑16 bit 动态位宽，能够在同一硬件上针对不同层的精度需求灵活调节。  
  2. 两种 MAC 结构对比：  
     - **Booth‑Inspired**：利用 Booth 编码减少 1‑bit 乘法的部分加法。  
     - **Binary‑Multiplication‑with‑Correction**：普通二进制乘法后加修正逻辑，以降低硬件复杂度。  
  3. **FPGA‑ASIC 双平台验证**：在 AMD ZCU104 FPGA 上实现 **19.2 GOPS / 2.973 GOPS·W⁻¹**；在 asap7 ASIC 流程中实现 **73.22 GOPS、552 GOPS·mm⁻²、40.8 GOPS·W⁻¹**。  
- **应用场景**  
  主要面向 **航天 onboard 推理**，因为太空任务对功耗、可靠性要求极高，位串设计天然具备 **功耗平滑、错误检测容易** 的优势。  

#### 3. **DUET – Disaggregated Hybrid Mamba‑Transformer Accelerator**  
- **核心贡献**  
  1. **预填（Prefill）‑解码（Decode）分离**：采用两套专用 “package”：  
     - **Prefill Package**：大规模 **systolic array chiplet** + **off‑package memory**，针对一次性大矩阵乘（attention、Mamba 中的长序列 SSM）做高吞吐处理。  
     - **Decode Package**：**vector‑unit array** + **in‑package high‑bandwidth memory**，优化每个 token 所需的 **token‑by‑token SSM** 与 **vector‑matrix** 乘法。  
  2. **运行时可配置**：支持混合 **Mamba + attention** 层的模型，无需重新硬件化。  
- **实验表现**（在 Nemotron‑H‑56B、Zamba2‑7B、Llama3‑8B 上）  
  - **首次 token 时间（TTFT）提升 4×**。  
  - **吞吐量提升 1.4×**，**token‑to‑token 间隔下降 1.5×**，相对 B200 GPU。  
- **技术解读**  
  将 LLM 推理的两大计算模式（矩阵密集 vs 向量稀疏）拆分到不同硬件块，类似把大脑的“全局思考”和“局部决策”交给不同的神经网络子系统，提高整体效率。

#### 4. **Co‑Design of Memory‑Storage Systems for Workload Awareness with Interpretable Models**  
- **核心贡献**  
  1. **系统级 ML‑for‑systems 框架**：使用 **可解释的统计模型**（如可视化的特征重要度图），对 **NAND 组件属性 + Error Management（EM）算法** 进行共同优化。  
  2. **全套工作负载覆盖**：综合 **synthetic stress / JEDEC**、**YCSB 等真实数据库负载**，在 **Flash Translation Layer**（FTL）抽象上建立端到端仿真。  
  3. **跨代 SSD 评估**：对数千台不同代数、不同存储介质（SLC、MLC、QLC、Emerging‑Memory）进行数据驱动的设计空间探索。  
  4. **表征学习（Representation Learning）**：将 EM‑workload 关系映射到低维向量，帮助发现潜在的错误模式与容量/性能 trade‑off。  
- **价值**  
  为数据中心 SSD 的 **可靠性‑性能‑密度三线平衡**提供量化依据，推动固件与硬件同步迭代，避免单向“硬件‑先行”导致的后期大幅固件补丁。

#### 5. **LEXI – Lossless Exponent Coding for Efficient Inter‑Chiplet Communication**  
- **核心贡献**  
  1. **指数流压缩**：对 **bfloat16 (BF16)** 中的 **exponent** 部分进行 **Huffman 编码**，基于实测 **< 3 bit Shannon 熵** 进行最优码表构建，实现 **无损** 压缩。  
  2. **网络‑on‑Chip (NoC) 编解码器**：在入口/出口采用 **多通道 LUT 解码器**，仅产生 **0.09 %** 的面积与能耗（基于 GF 22 nm 技术）。  
  3. **端到端加速**：在同质 **chiplet** 架构上，针对 **Jamba、Zamba、Qwen** 等最新 LLM，**通信延迟降低 33‑45 %**，**整体推理延迟下降 30‑35 %**。  
- **技术解读**  
  LLM 的激活大多集中在指数位，而指数本身变化不大，压缩后就像把“稀疏的颜色调色板”变成更短的编码，显著削减芯片间的数据搬运成本。

#### 6. **GLANCE – Gaze‑Led Attention Network for Compressed Edge‑inference**  
- **核心贡献**  
  1. **重量无神经网络（Weight‑less NN）视线估计**：使用 **可微分查表（memory look‑up）** 替代传统卷积/全连层，仅需 **393 MAC** 与 **2.2 KiB** 存储即可实现 **8.32°** 的角度误差。  
  2. **注意力驱动 ROI 检测**：基于视线标注的 **Region‑of‑Interest** 区域，仅在该区域执行目标检测网络，大幅削减计算。  
  3. **嵌入式部署**：在 **Arduino Nano 33 BLE**（功率约 0.13 W）上实现 **48.1 % mAP**（对全图）和 **51.8 % mAP**（仅 ROI），且 **响应时间 <10 ms**。  
  4. **通信提升**：相较传统统一检测，**通信时间提升 ×177**（因仅传输 ROI 信息）。  
- **意义**  
  将**人类视线聚焦机制**搬到硬件上，用极小的查表实现“先找眼睛”，再“只看眼睛所指区域”。对可穿戴 AR/VR 硬件的功耗与延迟限制提供了可行路径。

---

### 三、技术创新点（新颖方法）  

| 领域 | 创新点 | 说明 |
|------|--------|------|
| **动态计算调度** | **轻量路由 + Incremental Reduction**（SkipOPU） | 把 Reduce 操作拆成可并行的微步，兼容线性算子，实现 **latency hiding**。 |
| **混合数值精度** | **float‑fixed Hybrid PE**（SkipOPU） | 激活保留 FP，权重使用低位定点，降低资源占用不牺牲精度。 |
| **DSP Over‑Packing** | **同一 DSP 多任务打包**（SkipOPU） | 通过时间复用实现算力密度提升。 |
| **位串可变位宽 MAC** | **Booth‑Inspired / Binary‑with‑Correction**（bitSMM） | 在同一硬件上自动切换 1‑16 bit 计算，适配不同层的精度需求。 |
| **预填/解码分离架构** | **两套专用 Chiplet Package**（DUET） | 通过硬件“角色分工”覆盖大矩阵乘和 token‑wise SSM 两种瓶颈。 |
| **可解释共设计模型** | **统计解释性 ML + Representation Learning**（Co‑Design） | 为 SSD 错误管理提供 **因果可视化**，帮助工程师快速定位设计瓶颈。 |
| **指数无损压缩** | **Huffman‑based Exponent Coding**（LEXI） | 仅压缩 exponent，保持 mantissa 完整，实现 **零误差**。 |
| **Weight‑less Gaze Estimation** | **查表式可微分网络**（GLANCE） | 用 **memory‑lookup** 替代乘加，实现 **超低 MAC** 与 **极小存储**。 |
| **注意力驱动 ROI 检测** | **Gaze‑Led Selection + Vector‑Unit**（GLANCE） | 只在视觉焦点区域执行检测，显著削减算力与能耗。 |

---

### 四、值得关注的趋势与前景  

1. **“按需算”成为硬件主流**  
   - SkipOPU、DUET、bitSMM 共同展示：从 **静态、全算** 向 **动态、精度可调** 迁移是提升 LLM 推理能效的关键路径。未来的芯片将内置 **调度控制层**，实时评估 token／layer 的重要性并决定是否执行。

2. **芯片let + 高效互联的协同演进**  
   - LEXI 与 SkipOPU 的 KV 缓存策略表明，**跨 chiplet 的数据流** 是瓶颈所在。压缩（指数/稀疏）、缓存（KV 历史）与 **结构化路由** 将共同演化为统一的 **Chiplet‑Scale Communication Stack**。

3. **系统级机器学习助力硬件‑软件 co‑Design**  
   - Co‑Design 论文中的 **可解释模型** 为存储、错误管理与固件的协同优化提供了方法论。类似思路有望扩展到 **LLM‑Accelerator‑Firmware**、**AR‑Pipeline‑Power‑Management** 等更广范围。

4. **极端轻量前端的记忆中心化设计**  
   - GLANCE 展示了 **“Memory‑Centric + Attention‑Centric”** 的新范式：把大量算力从乘加迁移到 **查表/注意力筛选**。在资源受限的 AR/VR 头显、可穿戴设备中，这种思路有望成为标准设计语言。

5. **功耗/能效的多维度度量**  
   - 论文均给出 **GOPS/W、GOPS/mm²、延迟、KV 存储比** 等多维度指标，表明评估不再单纯看算力，而是 **算力/带宽/存储/能耗** 四维平衡。行业标准测试套件（如 **MLPerf‑AR**）预计在未来一年内正式加入这些维度。

6. **跨领域融合的加速需求**  
   - AR 场景需要 **实时视觉 + 大语言模型推理**（例如对话式 AR 导览）。SkipOPU 与 GLANCE 的技术栈在 **FPGA + MCU** 上的共同出现，暗示未来 **“视觉‑语言同芯片”** 的硬件平台正在形成。

---

### 五、结论  

- 当日的 6 篇论文从 **硬件微架构**（SkipOPU、bitS
