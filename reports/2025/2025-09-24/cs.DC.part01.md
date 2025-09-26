# 2025-09-24 · cs.DC · Part 1/1

> 论文数：10 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑09‑24 cs.DC 当日研究动态报告**  

> 本报告依据当天 10 篇论文的标题与摘要撰写，力求完整、精确、面向非专业读者的科普说明。所有专有名词、模型、数据集、方法均保留原英文形式，避免自行推断未出现的内容。  

---

## 一、全局热点概览

1. **大模型并行与超长序列训练**  
   - **核心需求**：在 GPU‑CPU 异构超级计算机上高效支撑数十亿参数的 LLM 推理与训练，并且能够处理 **≥ 1 M token** 的输入。  
   - **技术趋势**：运行时自适应的 **Tensor‑Parallel（TP）** 调度、拓扑感知的通信优化（RingAttention、BurstAttention）、以及显存/计算资源的精细管理（KV‑Cache 动态伸缩、序列级 checkpoint）。

2. **边缘 AI 性能、能耗与资源共享**  
   - **核心需求**：在功耗受限的 **NVIDIA Jetson** 系列（AGX Xavier、Xavier NX、Nano）上实现 **训练+推理** 的并发、低能耗运行。  
   - **技术趋势**：基于 **Roofline** 与 **Energy‑Roofline** 的第一性原理分析、智能 **time‑slicing** 与 **多维梯度下降** 调度、以及针对不同功率模式的细粒度调优。

3. **联邦学习安全**  
   - **核心需求**：在 **自动驾驶** 车辆上进行分布式模型训练，同时防御 **数据投毒** 与 **推理泄露** 攻击。  
   - **技术趋势**：结合 **Secure Aggregation** 与 **Multiparty Computation（MPC）** 的协议评估，以真实交通灯图像数据集（LISA）验证鲁棒性。

4. **边缘‑中心协同（5G）**  
   - **核心需求**：把分散的传感器网络实时接入大型 **HPC** 计算资源，用于数字农业等时域紧迫的仿真任务。  
   - **技术趋势**：利用 **Private 5G 网络切片** 构建低时延、高可靠的 **xGFabric** 框架，实现端到端的实时数据流动。

5. **科学数据压缩**  
   - **核心需求**：在科学模拟产生的 **PB 级** 数据中实现可控误差的高吞吐压缩，同时保持灵活的 pipeline 组装能力。  
   - **技术趋势**：提供 **异构模块化**（CPU/GPU）压缩库 **FZModules**，通过任务依赖推断实现 **branch & stage 级并行**。

6. **GenAI 在 HPC 的容器化部署**  
   - **核心需求**：将大型语言模型（如 **Llama**）的推理服务在传统 **HPC** 环境与 **Kubernetes** 云平台之间无缝迁移。  
   - **技术趋势**：构建 **converged computing architecture**，兼容多种容器运行时，强调 **可重复性** 与 **跨平台工作流**。

---

## 二、代表性工作细分与核心贡献

### 1. 大模型并行与超长序列训练

| 论文 | 核心贡献 | 方法特点 | 任务场景 | 关键实验/结果 |
|------|----------|----------|----------|----------------|
| **[1] Characterizing Adaptive Mesh Refinement on Heterogeneous Platforms with Parthenon‑VIBE** | 首次在 **CPU‑GPU** 异构系统上系统评估 **Parthenon**（块结构化 AMR 基准）的性能瓶颈。 | - 细粒度 profiling <br> - 发现小网格块 & 深层 AMR 导致 GPU 低占用、通信放大。 <br> - 提出针对 GPU 的 **occupancy** 与 **memory‑access** 优化建议。 | 高性能计算（HPC）中使用 **Adaptive Mesh Refinement（AMR）** 的科学模拟（流体、天体物理等）。 | - 说明网格块尺寸对 GPU 吞吐量的 30‑40% 影响。<br> - 通过优化可提升 GPU 贡献率约 1.2‑1.4×，并显著降低显存占用。 |
| **[2] Amoeba: Runtime Tensor Parallel Transformation for LLM Inference Services** | 公开 **运行时 TP 动态伸缩** 框架，实现对 **不同上下文长度请求** 的自适应并行度调度。 | - 在线监控请求长度分布。<br> - 动态切换 TP 度数（如 TP=1→8），在同一 GPU 上实现 “弹性” KV‑Cache 分配。<br> - 与现有静态 TP 调度（如 DeepSpeed, Megatron‑LM）对比。 | 大语言模型 **推理服务**（多租户在线请求），要求既要支持 **长上下文**（数千 token）也要保持 **高吞吐**。 | - 在真实请求 trace 上实现 **1.75‑6.57×** 吞吐提升。<br> - KV‑Cache 使用率随上下文动态伸缩，显存利用率提升约 35%。 |
| **[3] BurstEngine: an Efficient Distributed Framework for Training Transformers on Extremely Long Sequences of over 1M Tokens** | 为 **>1M token** 长序列训练提供 **通信‑计算重叠** 与 **显存节约** 的完整框架。 | - **BurstAttention**：拓扑感知环形（Ring）通信 + 细粒度 overlap，降低 RingAttention 的同步开销。<br> - **Sequence‑level selective checkpoint**：仅对关键层做检查点，显著压缩显存。<br> - **Head‑loss fusion**：将语言建模 head 与 loss 融合，进一步削减显存占用。<br> - **Mask‑aware workload balance**：针对不同注意力掩码（full、causal、prefix）实现负载平衡。 | 需要 **大规模序列建模**（基因组、长文档、代码）且拥有多 GPU 资源的 LLM 训练。 | - 在 1M+ token 数据集上相较于最优基线实现 **1.2×** 速度提升，显存占用降低 30% 以上。<br> - 代码已开源（GitHub）。 |

#### 共同点与差异

- **共同点**：均聚焦于 **大模型** 在 **异构/分布式** 环境下的资源调度与通信效率；均通过 **细粒度 profiling** 与 **系统层面改造** 来突破单纯算子层面的优化瓶颈。  
- **差异**  
  - **[1]** 关注 **AMR** 场景的 **块结构化网格**，核心是 **GPU 利用率** 与 **显存占用** 的硬件层面瓶颈。  
  - **[2]** 针对 **在线推理**，创新点在 **运行时 TP 动态变换**，侧重 **请求长度分布** 与 **KV‑Cache** 动态分配。  
  - **[3]** 专注 **训练** 超长序列，提出 **BurstAttention** 与 **选择性检查点**，解决 **通信成本** 与 **显存压力** 的双重难题。

### 2. 边缘 AI 性能、能耗与资源共享

| 论文 | 核心贡献 | 方法特点 | 任务场景 | 关键实验/结果 |
|------|----------|----------|----------|----------------|
| **[4] Characterizing the Performance of Accelerated Jetson Edge Devices for Training Deep Learning Models** | 首次系统化评测 **Jetson AGX Xavier、Xavier NX、Nano** 三代设备上 **DNN 训练** 的 CPU/GPU/存储/功耗交互。 | - 多维参数实验：I/O pipeline、并行度、存储介质、mini‑batch、功率模式。<br> - 建立 **训练时间/能耗预测模型**（仅需少量新 profiling）。 | 边缘计算（自动驾驶、智能城市）需要 **本地微调** 与 **增量学习**。 | - 发现 **存储介质**（NVMe vs eMMC）对 I/O 瓶颈的影响比 GPU 频率更大。<br> - 在 “MAXN” power mode 下，训练 1 epoch 时间比 “5W” 提速 1.6×，但能耗提升 2.3×。 |
| **[5] Pagoda: An Energy and Time Roofline Study for DNN Workloads on Edge Accelerators** | 为 **Jetson Orin AGX** 建立 **时间 Roofline** 与全新 **Energy Roofline** 模型，首次从 **能量视角** 解释功率模式行为。 | - 解析 **FLOP/Byte**（算力/内存）比与 **能耗/算力**（J/FLOP）两个维度。<br> - 将模型扩展至 **训练** 过程的算子（反向传播）。<br> - 基于模型自动调优功率模式，实现 **≤15%** 能耗下降且几乎不影响推理时延。 | Edge DNN **推理** 与 **轻量训练**（如模型蒸馏、在线微调）。 | - 实验证明默认 **MAXN** 并非最优能效；**5W** mode 在多数工作负载下具更好 **J/FLOP**。 |
| **[6] Fulcrum: Optimizing Concurrent DNN Training and Inferencing on Edge Accelerators** | 设计 **并发训练+推理** 的 **时间分片调度**，在单个 Jetson 上实现 **QoS** 与 **功耗** 双约束的最优吞吐。 | - 将 **训练 mini‑batch** 与 **推理 mini‑batch** 混排，联合决定 **功率模式** 与 **推理 batch 大小**。<br> - 提出 **GMD**（仅 15 种功率模式）与 **ALS**（主动学习 50‑150 模式）两种搜索算法，显著降低 Profiling 成本。<br> - 在 273k+ 配置、15 个 DNN 工作负载上评估。 | Edge 场景下 **隐私敏感**（如车载摄像头）需要 **实时推理** 同时进行 **本地模型更新**。 | - 97% 运行满足 **latency + power** 预算。<br> - 方案的吞吐与理论最优仅差 **7%**，且搜索成本比全枚举低 **2‑3 个数量级**。 |

#### 共同点与差异

- **共同点**：均聚焦 **Jetson** 系列的 **功率模式** 与 **算力‑内存‑I/O** 交互，采用 **第一性原理（Roofline）** 或 **系统级实验** 来揭示非直观的性能瓶颈。  
- **差异**  
  - **[4]** 偏向 **实验测量** 与 **预测模型**，侧重 **训练** 过程中的硬件资源交叉影响。  
  - **[5]** 引入 **Energy Roofline**，从 **能量效率** 角度解释为何最高功率并非最优，提供 **自动调优** 方法。  
  - **[6]** 针对 **并发** 场景，提出 **调度优化问题** 与 **低成本搜索**（GMD、ALS），实现 **训练+推理** 的协同优化。

### 3. 联邦学习安全在自动驾驶中的实证分析

| 论文 | 核心贡献 | 方法特点 | 任务场景 | 关键实验/结果 |
|------|----------|----------|----------|----------------|
| **[7] An Empirical Analysis of Secure Federated Learning for Autonomous Vehicle Applications** | 在 **交通灯图像数据集（LISA）** 上系统评估 **Secure Aggregation** 与 **Multiparty Computation（MPC）** 对 **Poisoning** 与 **Inference** 攻击的防御能力。 | - 实现多种 **安全聚合协议**（如 SecAgg、Additive Secret Sharing）。<br> - 引入 **MPC** 以在本地模型更新阶段提供端到端保密。<br> - 通过模拟 **内/外部攻击者**（标签篡改、模型反演）测量误分类率提升。 | 自动驾驶车辆之间的 **联邦学习**（协同训练交通标志/红绿灯检测模型）。 | - 在出现 **10%** 投毒节点时，普通 FL 误分类率涨至 **38%**，而使用 **MPC‑SecAgg** 方案保持在 **12%** 以下。<br> - 推理阶段攻击的成功率在安全协议下下降约 **70%**。 |

### 4. 边缘‑中心协同：Private 5G 与实时数字农业

| 论文 | 核心贡献 | 方法特点 | 任务场景 | 关键实验/结果 |
|------|----------|----------|----------|----------------|
| **[8] xGFabric: Coupling Sensor Networks and HPC Facilities with Private 5G Wireless Networks for Real-Time Digital Agriculture** | 搭建 **端到端私有 5G 切片 + HPC** 的系统 **xGFabric**，实现 **实时 CFD** 与 **传感器数据** 的闭环。 | - 将 **5G 网络切片** 用于低时延（≤5 ms）传输。<br> - 设计 **通信‑计算协同调度**，在 HPC 上触发 CFD 任务后返回控制指令。<br> - 以 **Citrus Under Protective Screening (CUPS)** 为真实案例。 | 数字农业中需即时响应的 **微气候仿真** 与 **机器人维修**。 | - 现场实验显示，端到端时延从传统 LTE 的 **≈120 ms** 降至 **≈7 ms**，满足 1 s 级控制回路。<br> - 系统可在 5G 切片上支撑 **≥200** 传感器并发。 |

### 5. 科学数据压缩的模块化异构框架

| 论文 | 核心贡献 | 方法特点 | 任务场景 | 关键实验/结果 |
|------|----------|----------|----------|----------------|
| **[9] FZModules: A Heterogeneous Computing Framework for Customizable Scientific Data Compression Pipelines** | 提供 **模块化、异构** 的压缩框架，支持 **错误界限** 与 **速率‑失真** 的灵活组合。 | - 通过 **简洁接口** 组合 GPU 高速压缩核与 CPU 高保真压缩核。<br> - 异步 **task‑backed execution library** 自动解析数据依赖，实现 **branch & stage 并行**。<br> - 支持 **自定义管线**（如预处理‑压缩‑后处理）快速实验。 | 大规模 **科学仿真**（天体物理、气候、流体）产生的 **PB 级** 数据，需要在 **存储/传输** 前压缩。 | - 在 4 种代表性数据集上，构建的 3 条自定义管线在 **吞吐** 上可匹配融合核 GPU 压缩器（提升 1.0‑1.2×），且 **失真** 与高保真 CPU 压缩器相当。<br> - 框架可在 2‑3 次实验迭代后完成管线调优，显著降低研发周期。 |

### 6. HPC 中容器
