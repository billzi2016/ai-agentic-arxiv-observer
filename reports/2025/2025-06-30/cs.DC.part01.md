# 2025-06-30 · cs.DC · Part 1/1

> 论文数：5 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑30 cs.DC（分布式计算）科研动态报告  

## 一、当日热点方向概览  

| 方向 | 关键技术诉求 | 代表性论文（本日） |
|------|--------------|-------------------|
| **私有化大模型部署 & 多节点专家并行** | 在成本、能耗、数据隐私受限的环境下，以小规模算力集群支撑 LLM 推理；解决专家模型（Mixture‑of‑Experts，MoE）在多节点间的通信与调度瓶颈。 | ① *Towards Building Private LLMs* |
| **跨超算/跨数据中心的大模型训练** | 超大模型训练已突破单机/单中心规模，需同步考虑带宽、时延、内存限制，实现流水线与数据并行的协同优化。 | ② *Large‑scale Neural Network Quantum States*（针对量子化学）<br>⑤ *CrossPipe* |
| **边缘端推理的自适应量化 & 动态负载平衡** | 将推理迁移至资源受限的 edge 设备；在保证精度的前提下，动态决定模型量化位宽和计算分配，降低功耗与时延。 | ③ *QPART* |
| **异构 SoC（CPU+iGPU+NPU）上的 LLM 代理工作流调度** | 个人化 LLM 代理既要快速响应（reactive）又要持续后台监控（proactive），需要在同一芯片上对不同算子在不同加速单元间进行细粒度调度与抢占。 | ④ *Agent.xpu* |
| **高性能量子化学模拟的神经网络量子态（NQS）** | 将深度学习的可表达性用于从头算电子结构，同时突破传统 NQS 训练的算力瓶颈。 | ② *Large‑scale Neural Network Quantum States* |

> **共性洞察**：上述工作均围绕 **“在算力、带宽、能耗三者制约下，最大化模型计算效用”**展开。无论是 LLM 推理、训练，还是量子化学模拟，核心均是 **并行策略+系统层面优化**，并且 **网络时延** 正在从过去的“次要因素”跃升为 **决定性能的关键瓶颈**。

---

## 二、代表性工作深度解析  

### 1. 私有化 LLM 与多节点 MoE 并行  
**论文**：*Towards Building Private LLMs: Exploring Multi‑Node Expert Parallelism on Apple Silicon for Mixture‑of‑Experts Large Language Model*  

#### 核心贡献  
1. **硬件平台创新**：构建了基于 Apple M2 Ultra 的 Mac Studio 集群，用于承载 DBRX（Meta‑Databricks 合作的 MoE‑LLM）。相较于传统的 NVIDIA H100 超算，成本与能耗均显著降低。  
2. **专家并行实证**：在 2‑4 台节点上并行调度 MoE 中的 “expert” 子网络，实验表明 **专家计算时间 ≈ 输出通信时间**，因此 **网络时延** 成为系统瓶颈的主导因素。  
3. **内存管理优化**：揭示 Apple 软件栈的内存分配逻辑会产生显著的管理开销；通过自研的 **memory‑management elimination scheme**，成功削减此类开销。  
4. **性能模型**：提出可预测不同节点数、expert 数量与网络配置下的推理时延与成本的 **性能预测模型**，为后续私有 LLM 系统的规模化设计提供理论依据。  

#### 方法亮点  
- **Expert Parallelism**：将 MoE 中的专家子网络按 **expert‑wise** 划分到不同机器节点，实现 **并行推理**；通过同步点仅在 **输出拼接** 阶段进行通信，最大化计算占比。  
- **延迟主导调度**：对比带宽与时延对总体时延的影响，得出 **时延 > 带宽** 的结论，从而在调度算法中优先考虑 **网络拓扑优化**（如缩短跨节点 RTT）。  
- **成本效益评估**：在相同工作负载下，Mac Studio 集群的 **成本效益 1.15×** 优于使用 H100 的最新 AI 超算（基于 TCO 与能耗的综合计算）。  

#### 实验与应用场景  
- **实验平台**：4×Mac Studio（每台配 M2 Ultra），对比 NVIDIA H100 超算（DGX‑H100）。  
- **工作负载**：完整的 DBRX MoE 推理，评估 **吞吐率、延迟、成本** 三大指标。  
- **适用场景**：面向 **个人或小团队的私有 AI 服务**（如 Apple Intelligence），尤其在数据隐私、离线部署需求突出的行业（金融、医疗）具备直接落地潜力。  

---

### 2. 大规模神经网络量子态（NQS）在 Fugaku 上的量子化学模拟  
**论文**：*Large‑scale Neural Network Quantum States for ab initio Quantum Chemistry Simulations on Fugaku*  

#### 核心贡献  
1. **可扩展采样并行**：提出 **多层工作负载划分 + 混合采样**（Hybrid Sampling）策略，使采样过程在 1,536 节点上实现 **95.8%** 的并行效率。  
2. **多层次局部能量并行**：在 Transformer‑based **ansatz**（波函数近似）中引入 **local‑energy parallelism**，显著降低每步能量计算的时间复杂度。  
3. **缓存‑中心优化**：针对 Transformer 结构的存取特性，重新组织数据布局与缓存使用，保持 **稳定的内存足迹**，避免随规模线性增长的内存压力。  
4. **整体性能提升**：在真实的分子体系（如 C₂H₆、N₂ 等）实验中，整体训练速度提升 **最高 8.41×**，并在大规模节点上保持高效 scalability。  

#### 方法亮点  
- **Scalable Sampling Parallelism**：将 Monte‑Carlo 采样的 **Markov chain** 按层划分，每层在不同节点独立运行，并通过 **Hybrid Sampling**（同步 + 异步混合）降低全局同步开销。  
- **Transformer‑based Ansatz**：使用自注意力网络表达电子波函数，利用 **缓存‑centric** 设计把关键张量缓存于节点本地 L2/L3，避免频繁跨节点访存。  
- **Multi‑level Local Energy Parallelism**：在每个采样点的局部能量计算中，引入 **task‑level** 与 **data‑level** 双层并行，最大化每个核心的利用率。  

#### 实验与应用场景  
- **平台**：日本 RIKEN 超算 **Fugaku**（48 KB 螺旋体），共计 **1,536** 计算节点。  
- **任务**：从头 **ab initio** 电子结构计算，对比传统 **Coupled Cluster** 与 **Quantum Monte Carlo** 方法的精度与计算成本。  
- **意义**：突破了 NQS 只能在几百原子以下系统上训练的瓶颈，为 **大分子药物筛选、材料设计** 提供了可行的深度学习加速路径。  

---

### 3. 边缘智能的自适应量化与工作负载均衡  
**论文**：*QPART: Adaptive Model Quantization and Dynamic Workload Balancing for Accuracy‑aware Edge Inference*  

#### 核心贡献  
1. **首个量化‑分片联合优化框架**：在推理服务层面，将 **层级量化位宽** 与 **推理分片点** 同时决策，形成 **accuracy‑aware**（精度感知）的端到端调度。  
2. **理论化精度退化度量**：构建 **Accuracy Degradation Metric**，能够在量化位宽改变时，量化预测对模型输出精度的上限影响，为优化器提供可解释的约束。  
3. **显著的资源节约**：实验表明 **计算负载下降 > 80%**，且 **精度下降 < 1%**；整体推理时延与功耗同比分别下降约 **60%** 与 **55%**（在仿真环境下）。  

#### 方法亮点  
- **Joint Quantization‑Partition Optimization**：以 **层‑wise** 量化位宽（8‑bit、4‑bit、2‑bit 可选）为离散变量，结合 **partition point**（模型在服务器/设备之间的切分层）进行 **整数规划** 求解。目标函数兼顾 **总时延**、**通信成本** 与 **精度约束**。  
- **动态响应机制**：服务器在收到每个推理请求时，根据设备的 **CPU compute、网络带宽、功耗预算** 即时生成最优的 **Quantized Model + Partition Scheme**，并以 **增量传输** 方式下发。  
- **系统实现**：在模拟的 Edge 环境（CPU = ARM Cortex‑A76，网络带宽 10‑30 Mbps）上部署，配合 **PyTorch Mobile** 与自研的 **Quantization SDK** 完成端到端实验。  

#### 实验与应用场景  
- **基准任务**：图像分类（ResNet‑50）、目标检测（YOLO‑v5）、语音识别（Conformer）三类常见边缘任务。  
- **对比基线**：固定 8‑bit 量化 + 全部在设备本地执行；以及 **服务器全推**（全部在云端执行）两种极端方案。  
- **适用领域**：智能摄像头、AR/VR 头盔、车载感知等 **计算/功耗受限且网络波动显著** 的场景。  

---

### 4. 异构 SoC 上的个人 LLM 代理调度  
**论文**：*Agent.xpu: Efficient Scheduling of Agentic LLM Workloads on Heterogeneous SoC*  

#### 核心贡献  
1. **首个面向个人化 LLM 代理的 SoC 调度引擎**：实现 **reactive（前置交互）** 与 **proactive（后台监控）** 两类 LLM 工作流的 **并发、优先级、弹性** 调度。  
2. **异构执行图（HEG）**：在 **CPU、iGPU、NPU** 三类加速单元之间建立 **Operator‑Accelerator Affinity** 与 **Elastic Operator Binding**，让同一算子能够在不同单元间迁移。  
3. **阶段弹性与细粒度抢占**：将 **prefill** 与 **token‑by‑token decode** 两阶段解耦，利用 **slack‑aware piggybacking** 实现对响应延迟极为敏感的 reactive 流的 **低于 91%** 的延迟缩减，同时保持 proactive 吞吐 1.2‑4.9×提升。  
4. **能源与图形干扰控制**：通过 **受控 iGPU 使用**，降低整体功耗并减小对图形渲染的影响，提升移动设备的用户体验。  

#### 方法亮点  
- **HEG（Heterogeneous Execution Graph）**：在图结构层面标记每个算子（如 self‑attention、FFN）与其 **最适合的加速器**，并在运行时根据 **负载、功耗、内存** 动态绑定。  
- **Flow‑aware NPU‑iGPU Coordination**：在 **prefill** 阶段优先使用 NPU（高吞吐、低功耗），而 **decode** 阶段则将 iGPU 作为 **带宽宽松的备用**，实现 **带宽争用** 与 **内存访问冲突** 的最小化。  
- **Slack‑aware Piggybacking**：对 reactive 流的时间窗口（slack）进行实时监测，当 slack 充足时将 proactive 任务的算子“搭车”执行，实现 **细粒度抢占** 与 **无害化调度**。  

#### 实验与应用场景  
- **硬件平台**：基于 **Apple M2 Ultra**、**Qualcomm Snapdragon 8 Gen 2** 等商业级异构 SoC。  
- **工作负载**：模拟个人助理（日程管理、邮件摘要）+ 持续后台情境感知（环境监控、健康提醒） 的混合 LLM 流。  
- **性能提升**：与 **iGPU‑only** 商业引擎相比，reactive 延迟降低 **≥ 91%**，而在相同硬件限制下，proactive 吞吐提升 **1.2‑4.9×**。  
- **潜在落地**：智能手机、智能音箱、可穿戴设备等 **端侧个人助理** 场景。  

---

### 5. 跨数据中心的管线调度框架  
**论文**：*CrossPipe: Towards Optimal Pipeline Schedules for Cross‑Datacenter Training*  

#### 核心贡献  
1. **统一的跨数据中心训练模型**：在 **pipeline parallelism (PP)** 与 **data parallelism (DP)** 中显式建模 **网络时延** 与 **带宽限制**，提供统一的调度优化视角。  
2. **两种调度求解器**：  
   - **Solver‑based Optimal**：基于整数线性规划 (ILP) 寻求全局最优解。  
   - **Greedy Near‑optimal**：在大规模场景下提供 **快速、可扩展** 的近似解。  
3. **可插拔执行引擎**：将调度决策与底层通信实现解耦，支持 **多种网络协议**（RMII、InfiniBand、RDMA）以及 **异构带宽** 环境。  
4. **显著的训练加速**：在相同显存约束下，训练时间缩短 **最高 33.6%**；在放宽显存约束的情况下，仍能接近 **理想无延迟调度** 的效率。  

#### 方法亮点  
- **Latency‑Aware Pipeline Modeling**：在每个 pipeline stage 引入 **communication latency term**，并在 **DP overlap** 区域加入 **带宽占用模型**，实现 **时延‑带宽协同优化**。  
- **Hybrid PP/DP Overlap**：允许在同一层的 **forward** 与 **backward** 阶段之间插入 **DP communication**，以隐藏网络传输的空闲时间。  
- **Schedule Generation Engine**：通过 **graph‑based representation** 将模型切分为 Stage‑Nodes，调度器在此基础上输出 **stage‑placement** 与 **通信安排**（如哪些层在数据中心 A、B、C）。  

#### 实验与应用场景  
- **实验设置**：5 个跨国数据中心（美西、欧盟、亚太），带宽 10‑100 Gbps、单向 RTT 30‑120 ms。  
- **模型**：GPT‑3‑style 175B 参数、BERT‑large 340M 参数等。  
- **对比**：传统 **Ring‑AllReduce** + **Static
