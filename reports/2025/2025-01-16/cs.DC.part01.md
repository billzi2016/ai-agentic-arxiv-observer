# 2025-01-16 · cs.DC · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑01‑16 计算机科学（分布式与并行系统）研究动态报告  

**类别**：cs.DC（分布式、并行与集群计算）  
**收录论文**：9 篇（标题 + 摘要已提供）  

---

## 一、热点方向概览  

| 热点方向 | 涉及论文 | 关键技术/概念 |
|----------|----------|--------------|
| **LLM（大语言模型）在云‑边协同环境中的训练与推理** | ① Split Fine‑Tuning for Large Language Models in Wireless Networks ② PICE: A Semantic‑Driven Progressive Inference System for LLM Serving in Cloud‑Edge Networks ③ Cloud abstractions for AI workloads (HarmonAIze) | 模型切分（split）、边缘‑云协同推理、渐进式推理、语义‑层任务调度、抽象层协同优化 |
| **面向新硬件单元的高效 GPU 计算** | ② Acc‑SpMM ⑤ Boosting Performance of Iterative Applications on GPUs: Kernel Batching with CUDA Graphs ⑨ The Streaming Batch Model for Efficient and Fault‑Tolerant Heterogeneous Execution | Tensor Core 加速、稀疏矩阵乘、CUDA Graph、批次合并、流‑批混合执行模型 |
| **生成式模型（Diffusion）服务化** | ③ PATCHEDSERVE  | Patch‑level 处理、混合分辨率调度、SLO（Service Level Objective）感知缓存与调度 |
| **可持续计算与资源计费** | ⑥ Core Hours and Carbon Credits | 能耗/碳排放计费模型、用户激励机制 |
| **无服务器（Serverless）计算的系统化梳理** | ⑧ Serverless Computing: Architecture, Concepts, and Applications | 无服务器抽象、优势/局限、跨技术集成 |
| **云资源抽象与 AI 工作负载协同** | ⑦ Cloud abstractions for AI workloads | 新的云‑AI 抽象层、租户‑提供者协同优化 |

> **总体趋势**：  
> 1. **边缘‑云协同**正在从训练（模型切分）延伸至推理（渐进式、语义驱动），目标是 **降低延迟、节省带宽并缩减算力成本**。  
> 2. **硬件感知的系统优化**（如 Tensor Core、CUDA Graph、异构流‑批模型）正成为提升 GPU 密集型工作负载的关键手段。  
> 3. **可持续计算**的商业模型（能耗/碳基计费）开始进入 HPC 领域的实验阶段。  
> 4. **服务质量（SLO）**与 **资源弹性** 仍是多租户云环境下 AI 生成模型高效服务的核心挑战。

---

## 二、代表性工作详解  

### 1. LLM 在无线/边缘/云环境中的高效训练与推理  

#### 1.1 Split Fine‑Tuning for Large Language Models in Wireless Networks  

- **核心问题**：在移动设备上直接对大语言模型（LLM）进行微调，需要大量显存并产生巨大的上行/下行通信量。  
- **技术方案**：  
  - **模型切分（Split）**：将完整 LLM 按 Transformer block 划分为 **服务器端子模型** 与 **设备端子模型**，后者仅保留能够在手机显存限制内运行的前几层。  
  - **并行微调**：所有移动设备共享同一服务器端模型，使用 **并行 fine‑tuning** 来降低总体微调时延。  
  - **压缩传输**：在设备‑服务器之间的梯度/激活交换采用 **稀疏化 + 随机量化 + 无损编码** 的三级压缩流程。  
  - **两时尺度资源管理**：将 **大时尺度**（压缩率、Transformer block 分配）交给 **增广拉格朗日法** 解决的混合整数子问题；**小时尺度**（频谱资源分配）用 **序列二次规划** 处理。  
- **实验结果**：在真实无线网络仿真中，**微调时延最高降低 80.2%**，**通信开销降低 93.6%**，且满足显存与模型精度约束。  
- **意义解读**：首次将 **模型切分** 与 **通信压缩** 共同纳入无线网络的**时延最小化**框架，为 LLM 在终端设备上实现本地化微调提供可行路径。

#### 1.2 PICE: A Semantic‑Driven Progressive Inference System for LLM Serving in Cloud‑Edge Networks  

- **核心问题**：直接在云端执行完整 LLM 推理浪费带宽并导致高延迟；在边缘仅用小模型（SLM）会削弱答案质量。  
- **技术方案**：  
  - **渐进式推理范式**：云端 LLM 先输出 **答案草稿（sketch）**，随后边缘 SLM 并行 **细化（extend）** 完成细节。  
  - **语义层调度**：构建 **语义映射**，判断草稿的 **简洁度‑完整度** 权衡，决定哪些问题需要更深入的细化。  
  - **动态任务调度 + 集成学习**：在运行时根据网络 RTT、边缘算力和 SLM 性能动态分配扩展任务，并使用 **ensemble** 方式融合云‑边两侧输出，提高答案质量。  
  - **并行边缘推理**：边缘 SLM 同时处理多个细化任务，以提升吞吐。  
- **实验结果**：在真实边缘测试平台，**吞吐提升 1.5–2 倍**，**端到端延迟最高降低 43%**，并且在多数查询上 **生成质量优于最先进的单一云端系统**。  
- **意义解读**：通过 **语义驱动的任务拆分**，实现了 **“先粗后细”** 的推理路径，展示了边缘算力在 **实时交互型 AI** 场景中的实用价值。

#### 1.3 Cloud abstractions for AI workloads（HarmonAIze）  

- **核心问题**：多租户云平台上 AI 工作负载的**信息不对称**：租户不知道底层硬件特性，提供者也缺少工作负载细节，导致调度、分区、容错等子系统难以实现最优化。  
- **提出方案**：**HarmonAIze**——一种 **新型抽象层**，在租户与云平台之间提供 **可协同的语义接口**，包括：  
  - **资源需求描述（算力、显存、带宽）** 的结构化元数据。  
  - **模型与数据特征标签**（如稀疏度、分辨率）用于 **跨层优化**。  
  - **协同调度协议**，使提供者能够基于租户声明进行 **细粒度分区、弹性调度和故障恢复**。  
- **前景**：为后续的 **边缘‑云协同**（如 Split Fine‑Tuning、PICE）提供统一的 **接口标准**，有望在下一代云平台中实现 **AI‑aware** 的资源管理。

> **共性与差异**  
> - **共性**：三篇工作均关注 **模型与算力的协同匹配**，都在 **网络/资源约束** 条件下提出 **分层/切分** 方案。  
> - **差异**：①侧重 **训练阶段的模型切分与压缩**，实现方式以 **硬件资源（显存、频谱）** 为主；②侧重 **推理阶段的语义级任务拆分**，关注 **答案质量与实时性**；③提供 **抽象层**，更偏向 **系统互操作** 与 **平台治理**，不直接实现特定算法。

---

### 2. 面向新硬件单元的 GPU 加速库与执行模型  

#### 2.1 Acc‑SpMM: Accelerating General‑purpose Sparse Matrix‑Matrix Multiplication with GPU Tensor Cores  

- **背景**：稀疏矩阵‑矩阵乘（SpMM）是科学计算和深度学习中常见的瓶颈算子。NVIDIA Tensor Core（TC）专为密集矩阵设计，直接利用其需 **数据布局与稀疏度匹配**。  
- **关键优化**：  
  1. **基于数据亲和的重排**：对稀疏矩阵行/列进行排序，将高稀疏度块聚集在一起，提高 TC 的 **块级利用率**。  
  2. **内存高效压缩格式**：在保持随机访问的前提下，引入 **Hybrid CSR‑Block** 结构，降低访存开销。  
  3. **高吞吐流水线**：将 **加载‑乘‑累加** 三阶段深度融合到 TC 的 **Warp‑level** 并行中。  
  4. **自适应稀疏感知负载均衡**：根据矩阵稀疏度动态划分工作组，防止少数稠密块导致的负载倾斜。  
- **性能**：在 RTX 4090、A800、H100 三代 NVIDIA GPU 上，平均分别实现 **2.52×、1.91×、1.58×** 的加速，最高单例达 **5.11×**（RTX 4090）和 **4.68×**（A800） 的提升。  
- **意义**：表明 **Tensor Core** 通过软件层面的 **稀疏感知优化** 能显著提升通用 SpMM 性能，为大规模稀疏深度学习（如图神经网络）提供新加速路径。

#### 2.2 Boosting Performance of Iterative Applications on GPUs: Kernel Batching with CUDA Graphs  

- **背景**：迭代求解器（如线性方程组、热传导仿真）往往在 GPU 上 **频繁发起细粒度 kernel**，导致 **kernel launch 开销** 成为瓶颈。  
- **核心思路**：  
  - **批次划分（Iteration Batching）**：把若干连续迭代的 kernel 合并为一个 **批次**。  
  - **CUDA Graph 展开**：将每个批次的 kernel 及其依赖关系捕获为 **静态图**，一次性提交给 GPU，省去多次启动开销。  
  - **批次大小自动调优**：基于 **平台特性**（GPU 驱动、图创建成本）和 **工作负载特征**，构建 **性能模型**，找到 **最优批次规模**（实验表明与工作负载无关）。  
- **实验**：在 **Rodinia** 基准套件的 **Hotspot / Hotspot3D** 以及 **FDTD Maxwell** 求解器上，使用最优批次规模可实现 **>1.4×** 的整体加速；在自定义 **Skeleton** 程序中验证了批次大小与图创建开销的权衡规律。  
- **意义**：提供了一套 **通用、可自动化的 CUDA Graph 批次化方法**，对任何迭代型 GPU 程序均可直接迁移，推动 **GPU 计算从“频繁调用”向“图一次执行”** 的范式转变。

#### 2.3 The Streaming Batch Model for Efficient and Fault‑Tolerant Heterogeneous Execution（Ray Data）  

- **背景**：机器学习训练与推理的 **数据流水线** 常常在 CPU（数据预处理）与 GPU（模型计算）之间出现 **瓶颈**；传统的 **批处理**（Batch）或 **流处理**（Stream）模型假设 **资源同质**，难以充分利用异构集群。  
- **创新模型**：  
  - **Hybrid “Streaming‑Batch”**：以 **partition** 为基本执行单元，实现 **弹性伸缩**；在运行时 **动态生成** 并在 **异构算子之间流动**，形成 **内存高效的流水线**。  
  - **Ray Data 实现**：基于 Ray 的分布式执行框架，将 **CPU‑GPU 任务** 编排为 **异构算子图**，并通过 **分区迁移** 实现 **容错恢复**（故障时仅重新调度失效分区）。  
- **性能**：与传统批处理系统（如 Spark）和纯流系统（如 Flink）相比，**吞吐提升 2.5‑12×**；在多模态模型（如 **Stable Diffusion**）的 **数据加载** 场景下，**训练吞吐提升 31%**。  
- **意义**：首次在 **统一的编程模型** 中兼顾 **批处理的高吞吐** 与 **流处理的弹性容错**，为未来 **异构大模型训练管线** 提供底层支撑。

> **共性与差异**  
> - **共性**：三篇工作均聚焦 **GPU 资源的更高利用率**，通过 **硬件特性（Tensor Core、CUDA Graph）** 或 **调度层抽象（Streaming‑Batch）** 降低 **CPU‑GPU 协同的空闲与开销**。  
> - **差异**：Acc‑SpMM 针对 **单一稀疏算子** 进行 **低层硬件适配**；CUDA Graph 批次化关注 **迭代 kernel** 的 **调用开销**；Ray Data 从 **系统调度视角** 把 **批/流混合** 与 **异构容错** 结合，侧重点在 **端到端流水线**。

---

### 3. 生成式扩散模型（Diffusion）服务化  

#### PATCHEDSERVE: A Patch Management Framework for SLO‑Optimized Hybrid Resolution Diffusion Serving  

- **挑战**：Diffusion 文本‑到‑图模型（T2I）在 **多分辨率** 请求下难以批量调度；整图级服务导致 **缓存失效** 与 **算力浪费**。  
- **核心方案**：  
  - **Patch‑level 处理工作流**：将生成过程拆分为 **若干图块（patch）**，每个 patch 独立进行扩散迭代，支持 **跨分辨率的统一调度**。  
  - **Patch‑level 缓存复用策略**：利用 diffusion 迭代过程的 **中间特征冗余**，在不同请求间对相同位置的 patch 进行 **缓存共享**，显著降低重复计算。  
  - **SLO‑aware 调度 + 在线延迟预测**：轻量模型预测单个 patch 的执行时延，以 **满足预设延迟（SLO）** 为目标动态分配 GPU 资源。  
- **实验**：相较于最先进的 Diffusion 服务框架（如 **DiffServe**），在 **混合分辨率工作负载** 下 **SLO 满足率提升 30.1%**，且 **图像质量（FID/PSNR）保持不变**。  
- **意义**：通过 **细粒度 patch 管理** 打破了“整图即服务”的瓶颈，为 **云端大规模图像生成** 提供了 **高并发、低延迟** 的实用方案。

---

### 4. 可持续计算与资源计费机制  

#### Core Hours and Carbon Credits: Incentivizing Sustainability in HPC  

- **背景**：在高性能计算（HPC）中心，**能源消耗与碳排放** 仍未得到足够的用户关注——调查显示 **<30%** 的用户了解自己的能耗。  
- **创新计费模型**：  
  - **Energy‑Based Accounting**：依据实际消耗的 **千瓦时（kWh）** 对作业计费，鼓励使用 **低功耗硬件、能效算法**。  
  - **Carbon‑Based Accounting**
