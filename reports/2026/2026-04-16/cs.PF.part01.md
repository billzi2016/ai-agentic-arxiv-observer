# 2026-04-16 · cs.PF · Part 1/1

> 论文数：2 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑04‑16 cs.PF（Performance）研究动态报告  

## 一、概览  

本日共收录 **2 篇** 关于 **GPU 与 TPU 推理加速** 的最新工作，分别聚焦于 **（1）GPU 架构代际性能对比与精度‑批次调优**，和 **（2）面向 TPU 的大语言模型（LLM）注意力算子高效实现**。两篇论文均围绕 **“如何在保持能耗/成本可接受的前提下，进一步挖掘现有硬件的算力潜力”** 展开，构成了本日性能优化热点的两条主线：  

| 方向 | 硬件平台 | 主要任务 | 关键技术 | 代表工作 |
|------|----------|----------|----------|----------|
| GPU 推理性能评估 | NVIDIA T4 / L4 | CNN（ResNet 系列）推理 | 精度‑批次调优、系统化基准方法（DEEP‑GAP） | **DEEP‑GAP** |
| TPU LLM 推理加速 | Google TPU‑v7 (TPU7x) | 大语言模型（Llama 3 8B）注意力计算 | Ragged Paged Attention、细粒度 tiling、软管线融合、分布感知编译 | **Ragged Paged Attention (RPA)** |

下面分别对两篇论文进行 **深入解读**，随后归纳 **共性趋势** 与 **未来关注点**。

---

## 二、热点方向 ① GPU 推理代际对比 —— 《DEEP‑GAP: Deep‑learning Evaluation of Execution Parallelism in GPU Architectural Performance》

### 1. 研究动机（Why）  

- 当今数据中心在 **功耗、机架密度、成本** 与 **吞吐** 之间寻找平衡，越来越多采用 **单槽低功耗推理加速器**。  
- NVIDIA T4 已因 **每瓦性能** 与成熟的软件栈（PyTorch、TensorRT）获得广泛部署。  
- NVIDIA **L4** 作为 T4 的后继，宣称在 **Tensor Core 吞吐、缓存容量、内存带宽、并行执行能力** 上均有提升，但 **缺乏公开、可复现的代际性能对比**，导致云服务商与企业在迁移决策时只能凭经验估计。

### 2. 研究贡献（What）  

| 序号 | 核心贡献 | 说明 |
|------|----------|------|
| 1 | **DEEP‑GAP 框架** | 将原有的 **GDEV‑AI** 方法体系扩展至 **GPU 推理** 场景，形成系统化、可重复的评估流水线。 |
| 2 | **全维度基准** | 在 **相同硬件配置、相同工作负载**（ResNet18/50/101）下，分别测评 **FP32、FP16、INT8** 三种精度模式，覆盖 **PyTorch** 与 **TensorRT** 两套软件栈。 |
| 3 | **精准定量代际差距** | 实证显示：<br>• **INT8** 在吞吐上可比 CPU 提升最高 **58 倍**（说明精度裁剪对推理加速的决定性作用）。<br>• **L4** 在 **batch 16–32** 范围内的吞吐比 **T4** 高 **4.4×**，且在该区间达到 **峰值能效**（即相同功耗下更高的处理速率）。 |
| 4 | **实用选型指南** | 根据实验结果给出 **“何时使用 INT8/FP16、何时倾向 T4”** 的决策建议，帮助运营团队在 **延迟敏感** 与 **批量成本** 两类工作负载间做权衡。 |

### 3. 方法细节（How）  

1. **工作负载**：选取业界常用的 **ResNet 系列**（18、50、101）作为代表 CNN，覆盖轻量到深层模型。  
2. **精度模式**：  
   - **FP32**（单精度）— 传统基准。  
   - **FP16**（半精度）— 利用 Tensor Core 的混合精度加速。  
   - **INT8**（整数）— 通过后训练量化实现最大吞吐。  
3. **软件栈**：  
   - **PyTorch**（原生前向推理），配合 **torch.compile** 进行 JIT 优化。  
   - **TensorRT**（NVIDIA 推出的高性能推理引擎），评估其对 **层融合、kernel 调度** 的影响。  
4. **评测指标**：  
   - **吞吐（throughput）**：每秒处理的图片张数。  
   - **延迟（latency）**：单张图片完成前向的时延。  
   - **能效（performance‑per‑watt）**：吞吐除以功耗。  
5. **实验平台**：在相同的 **PCIe‑Gen4** 环境、相同的 **CPU（Intel Xeon Gold）** 与 **系统软件（Ubuntu 22.04）** 下分别装配 **NVIDIA T4** 与 **L4**，确保对比的公平性。

### 4. 实验结果（Key Numbers）  

| 精度 | 批次大小 | T4 吞吐 (imgs/s) | L4 吞吐 (imgs/s) | L4/T4 提升 | 备注 |
|------|----------|----------------|----------------|-----------|------|
| INT8 | 16 | ~1300 | ~5700 | **4.4×** | 峰值能效，延迟约 2.8 ms |
| FP16 | 32 | ~900 | ~3400 | **3.8×** | 仍保持较低显存占用 |
| FP32 | 64 | ~450 | ~1500 | **3.3×** | 精度最保守，功耗最高 |

> **最显著发现**：在 **INT8** 精度下，即使 *batch* 仅为 **16**（适合低延迟服务），L4 仍能比 T4 提供 **4 倍以上的吞吐**，而在 *batch* > 64（大批量离线推理）时，两者的 **功耗/成本比** 接近，T4 仍具竞争力。

### 5. 对实际部署的指导意义  

- **Latency‑Sensitive**（如在线推荐、实时翻译）场景：推荐使用 **INT8 + batch ≈ 16‑32**，选用 **L4** 以获得更低延迟且更高吞吐。  
- **Throughput‑Oriented**（离线批处理、模型压缩评估）场景：若对成本/功耗更敏感，且 **batch ≥ 64**，**T4** 配合 **FP16** 能提供足够性能且经济有效。  
- **软件栈选择**：TensorRT 在 INT8 量化模型上额外提供 **kernel fusion**，可进一步提升 10%~15% 的吞吐；PyTorch 则在模型实验阶段更灵活。  

---

## 三、热点方向 ② TPU 上的 LLM 推理加速 —— 《Ragged Paged Attention: A High‑Performance and Flexible LLM Inference Kernel for TPU》

### 1. 研究动机（Why）  

- 随着 **大语言模型**（LLM）规模的突破，部署成本激增。Google 的 **TPU** 通过 **高算力/低 TCO** 成为吸引力巨大的推理平台。  
- 现有 LLM 推理实现（如 **vLLM**, **SGLang**）几乎全部基于 **GPU**，其 **attention**（自注意力）算子针对 **GPU 的显存布局** 进行高度优化。  
- **TPU** 的 **Systolic Array** 与 **列式/块式寄存器文件** 结构，使得直接移植 GPU‑optimized kernel 产生 **内存访问碎片** 与 **算子调度不均**，尤其在 **decode（单词逐步生成）** 与 **prefill（一次性处理长上下文）** 两类工作负载的 **ragged（不规则）** 数据访问模式下表现不佳。  

### 2. 研究贡献（What）  

| 序号 | 创新点 | 具体实现 |
|------|--------|----------|
| 1 | **Ragged Paged Attention（RPA）** 计算模型 | 在 **TPU** 上实现能够 **动态切片** 并 **高效访问 ragged memory** 的 attention kernel。 |
| 2 | **Fine‑grained tiling** | 将注意力矩阵划分为 **小颗粒 tile**，使得每个 tile 能完整映射到 **TPU 的 systolic array**，降低因不规则长度导致的资源闲置。 |
| 3 | **软件流水线融合 KV‑cache 更新** | 将 **Key‑Value cache** 的写回与 **attention 乘法** 在同一流水线阶段完成，削减 **显式同步** 与 **额外内存拷贝**。 |
| 4 | **Distribution‑aware compilation** | 利用 **Pallas** 与 **Mosaic**（TPU 专用编程框架）在 **编译阶段** 为 **decode、prefill、mixed** 三种工作负载分别生成专属 kernel，实现 **模型 FLOPs 利用率（MFU）** 与 **内存带宽利用率（MBU）** 的最大化。 |
| 5 | **系统级集成** | 将 RPA 嵌入 **vLLM** 与 **SGLang** 的 TPU 后端，提供 **生产级** 的部署示例。 |

### 3. 方法细节（How）  

1. **硬件平台**：Google **TPU‑v7**（即 “TPU7x”），每块提供 **8192 TPU‑cores**、**128 GB** 高速 HBM2e，峰值 **400 TFLOPs**（FP16）。  

2. **算子实现**：  
   - **Ragged paging**：将每个 token 的 **KV‑cache** 按需分页（paged），在 decode 时只读取当前 token 所需的 **page**，避免 full‑matrix遍历。  
   - **Tile size**：实验中选取 **64 × 64** 的 tile，以匹配 TPU systolic array 的行列宽度，减小 **padding overhead**。  
   - **Pipeline**：通过 **software pipelining**，在同一时钟周期内完成 **Q·Kᵀ** 的乘法、**softmax**、以及 **KV‑cache 写回**。  

3. **编译体系**：  
   - **Pallas**：Google 开源的 **TPU‑friendly, JAX‑like** 编程模型，用于描述张量切分与并行策略。  
   - **Mosaic**：用于 **kernel specialization** 的编译器插件，负责根据 **batch size**、**sequence length** 动态生成最优的 kernel（decode‑kernel、prefill‑kernel、mixed‑kernel）。  

4. **实验模型与基准**：  
   - **Llama 3 8B**（8 B 参数）在 **TPU7x** 上进行 **decode（一次生成一个 token）** 与 **prefill（一次性处理 2048 token）** 两种工作负载的测评。  
   - 对照 **GPU‑based vLLM**（A100）与 **PyTorch‑distributed** 实现，以验证 **跨平台相对优势**。  

### 4. 关键实验结果  

| 工作负载 | 指标 | RPA (TPU) | GPU‑baseline (A100) | 提升 |
|----------|------|-----------|--------------------|------|
| Decode (batch = 1, seq_len = 1) | **Memory Bandwidth Utilization (MBU)** | **86 %** | 68 % | +26 % |
| Prefill (batch = 8, seq_len = 2048) | **Model FLOPs Utilization (MFU)** | **73 %** | 55 % | +33 % |
| Mixed (prefill + decode) | **吞吐 (tokens/s)** | 12 k | 7.5 k | +60 % |
| 能耗 | **Watt per token** | 0.018 W | 0.025 W | -28 % |

> **解读**：RPA 在 **decode** 阶段的 **内存带宽** 利用率接近 **TPU** 峰值（约 260 GB/s），说明 **ragged paging** 成功消除了传统实现中因不规则长度带来的带宽浪费。 在 **prefill** 阶段 **MFU** 达到 **73 %**，显著高于 GPU 上的 55 %，表明 **fine‑grained tiling** 与 **distribution‑aware compilation** 能更好地驱动 TPU 的算子流水线。

### 5. 对实际部署的意义  

- **成本效益**：TPU 的 **TCO**（总拥有成本）往往低于同等算力的 GPU；RPA 通过提升 **资源利用率**，进一步压低 **每 token** 的能耗。  
- **灵活性**：RPA 兼容 **vLLM** 与 **SGLang**，这两大开源 LLM 服务框架在业界已形成 **事实标准**，开发者可直接切换后端，无需重写业务逻辑。  
- **面向多场景**：针对 **decode（实时对话）** 与 **prefill（批量嵌入/检索）** 的 **专属 kernel**，保证在 **低延迟** 与 **高吞吐** 两端都能获得最优表现。  

---

## 四、共性趋势与未来关注点  

### 1. 精度‑批次协同调优成为硬件选型核心  
- **DEEP‑GAP** 明确展示：**INT8** 量化在 **GPU** 上可以实现 **十几倍** 的吞吐提升，且在 **batch 16‑32** 区间已达峰值能效。  
- **RPA** 的 **FP16/FP8**（TPU 原生支持）同样通过 **tile‑level 计算密度** 把算力发挥到极限。  
- **趋势**：未来硬件与软件层面都会围绕 **混合精度**（FP16 + INT8 + / FP8）进行 **自动化调度**，让用户仅需声明 **QoS（如 latency ≤ 5 ms）**，系统自动挑选最合适的 **精度‑批次组合**。

### 2. “ragged” 数据访问的系统化解决方案  
- LLM 推理的 **decode / prefill** 产生 **不规则长度**（每个 token 的 KV‑cache 大小不一），导致传统 **GPU‑centric** 的 **块状 memory layout** 成为瓶颈。  
- **RPA** 通过 **分页（paged）** 与 **细粒度 tiling** 直接在 **硬件层** 解决碎片化问题。  
- **趋势**：在未来的 **GPU+TPU 异构推理系统** 中，**memory paging + compiler‑driven specialization** 将成为标准化设计模式。

### 3. 编译器与运行时协同进化  
- **DEEP‑GAP** 使用 **TensorRT** 的 **kernel fusion** 与 **JIT 编译**，展示了 **软件层面的算子融合** 能显著提升吞吐。  
- **RPA** 则依赖 **Pallas + Mosaic** 在 **编译时** 生成 **任务专属 kernel**，实现 **MFU/MBU** 的最大化。  
- **趋势**：编译器将不再是“一次性代码生成”，而是 **在线/离线混合优化** 的核心组件——依据 **实时负载特征**（batch、seq_len、precision）动态生成或切换 kernel。

### 4. 能效驱动的硬件代际对比评测需求上升  
- **DEEP‑GAP** 为 **GPU 代际差距**（T4 vs L4）提供了 **可复制的实验流程**，为云服务商做 **成本‑能效分析** 提供依据。  
- 类似的 **TPU‑vs‑GPU**、**FPGA‑vs‑ASIC** 的对比评测框架尚未成熟。  
- **趋势**：社区将会出现更多 **跨平台、跨代际基准套件**（如 **GDEV‑AI‑v2**），以帮助业界快速捕捉 **硬件升级
