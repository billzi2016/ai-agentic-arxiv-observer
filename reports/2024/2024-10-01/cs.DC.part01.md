# 2024-10-01 · cs.DC · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2024‑10‑01 cs.DC（分布式、并行与集群计算）研究动态报告  

### 一、整体热点概览  

| 研究方向 | 主要关注点 | 代表性成果 |
|----------|------------|------------|
| **大模型（LLM）在资源受限环境下的高效推理** | – KV‑Cache 资源冲突导致的 **TTFT**（Time‑to‑First‑Token）瓶颈<br>– 微型/边缘设备上的 **Tensor Parallelism** 与内存调度<br>– 低延迟、低内存占用、服务水平目标（SLO）保障 | **LayerKV**、**TPI‑LLM** |
| **新型硬件/指令集的并行算法** | – RISC‑V 向量化指令的缺失与利用<br>– 细粒度寄存器/缓存协同优化 | **Fine‑Grained Vectorized Merge Sorting on RISC‑V** |
| **多处理器/多 GPU 系统的并行运行时与调度** | – 共享内存 NUMA 亲和性<br>– 事件仿真批处理<br>– AMD **Infinity Fabric** 的数据传输特性 | **PARSIR**、**Understanding Data Movement in AMD Multi‑GPU Systems** |
| **边缘计算与实时控制** | – 边缘节点计算资源异构性<br>– 通过网络协同加速 **MPC**（Model Predictive Control） | **E‑MPC** |
| **数字孪生与实时监控** | – 把 **Unity 3D** 作为可视化、交互平台<br>– 大规模日志、用户行为的实时汇聚与回放 | **Supercomputer 3D Digital Twin** |
| **面向新型加速器的基础数值库** | – 空间/数据流架构的编程难度<br>– 提供可复用的 **BLAS** 接口 | **AIEBLAS** |

> **核心趋势**：**资源受限环境下的高效并行**（边缘、低功耗 CPU、RISC‑V）正在与 **大模型推理**、**异构加速器** 的软硬件协同设计交汇；同时，**可视化数字孪生** 与 **开放式数值库** 为系统可观测性和跨平台复用提供了新思路。

---

### 二、代表性工作深度解析  

#### 1. 大模型服务（LLM）在低资源环境的加速——LayerKV & TPI‑LLM  

**共性**  
- 两篇论文均聚焦 **“在现有硬件上跑更大的模型”**，核心挑战是 **GPU/边缘设备的 KV‑Cache（键值缓存）容量不足** 或 **内存/带宽受限**，导致 **TTFT** 大幅上升。  
- 都采用 **“细粒度资源调度 + 交叉重叠计算/通信”** 的思路，且 **无需额外硬件**，保持模型输出质量不变。  

**（1）LayerKV**  
- **核心贡献**：提出 **Layer‑wise KV block allocation** 与 **offloading**，在每一层独立分配 KV‑Cache 块，避免所有层抢占同一块缓存导致的排队延迟。  
- **系统层面**：配合 **SLO‑aware scheduler**，能够根据服务水平目标（如最大 TTFT）动态迁移 KV‑Cache，兼容现有 **tensor‑parallel / pipeline‑parallel** 框架。  
- **实验结果**：在 7B–70B 模型上，TTFT 最佳提升 **最高 69×**，SLO 违约率下降 **28.7%**，验证了在 **单 GPU、4‑GPU、8‑GPU** 多种配置下的普适性。  
- **科普解释**：想象 KV‑Cache 是模型在推理时的“工作台”。传统做法把所有层的工具都堆到同一个工作台，导致排队等候。LayerKV 把每层的工具分配到不同的工作台，并在需要时快速搬运，从而让“第一次输出”更快。  

**（2）TPI‑LLM**  
- **核心贡献**：提出 **Tensor Parallel Inference (TPI‑LLM)**，在 **低资源边缘设备**（如手机、嵌入式板）上实现 **70B 参数 LLM** 推理。  
- **关键技术**：  
  1. **Sliding window memory scheduler**：在推理过程中按需载入/卸载层权重，磁盘 I/O 与计算/通信重叠，显著降低峰值内存。  
  2. **Star‑based Allreduce**：针对边缘网络的 **链路延迟**（而非带宽）设计的聚合算法，减小通信等待。  
  3. **数据本地化**：用户原始数据始终保留在本地设备，提升隐私保护。  
- **实验结果**：与 **Accelerate、Transformers、Galaxy** 相比，**首 token 延迟** 与 **整体 token 延迟** 均下降 **>80%**（对前两者）和 **>90%**（对后两者），峰值内存仅 **3.1 GB**（相当于 90% 的压缩）。  
- **科普解释**：把模型的“书本”分成若干章节，只在需要时把章节搬进记事本（RAM），不需要的章节及时归档到硬盘；同时在多台边缘设备之间采用星形通信，把信息一次性送达所有伙伴，省去逐个传递的时间。  

**差异亮点**  
| 项目 | 主要针对平台 | 关键创新点 | 适用模型规模 |
|------|---------------|-----------|--------------|
| LayerKV | 数据中心 GPU（单/多卡） | **层级 KV‑Cache 管理** + SLO‑aware 调度 | 7B‑70B |
| TPI‑LLM | 边缘设备（CPU+少量 GPU） | **滑窗权重调度** + **星形 Allreduce** | 70B（可降至 3 GB） |

#### 2. 面向新指令集的向量化排序——Fine‑Grained Vectorized Merge Sorting on RISC‑V  

- **研究背景**：RISC‑V 作为开源指令集，已支持 **向量寄存器组**（vector register group），但缺少 **inline vectorized transpose** 指令，导致传统的向量化 **merge sort** 效率受限。  
- **提出方案 (RVMS)**：  
  1. **寄存器层面**：将 **寄存器数据本身** 作为 “伪 shuffle”，通过 **proxy** 操作实现转置，规避昂贵的 **data shuffle** 指令。  
  2. **比较层面**：把 **vector‑wise comparison** 替换为 **scalar cousin**（轻量级标量比较），实现 **real‑value swap**，降低比较开销。  
  3. **缓存层面**：实现 **half‑merge**（利用原地合并的辅助空间，将工作空间缩减一半），并 **copy** 一个子序列到该空间以避免数据交换。  
  4. **网络层面**：设计 **asymmetric merging network**，针对两条输入流长度不等的情况，提高合并效率。  
- **实验意义**：全链路从 **寄存器 → 缓存 → 主存** 的优化，使得在 RISC‑V 上的 **merge sort** 在 **寄存器利用率** 与 **缓存命中率** 双方面均得到提升。  

#### 3. 高效离散事件仿真运行时——PARSIR  

- **目标**：在 **共享内存 NUMA 多处理器机器** 上提升 **离散事件仿真（DES）** 的执行效率。  
- **技术手段**：  
  1. **因果一致的批处理**：在每个仿真对象（simulation object）内部一次性处理一批事件，提高缓存局部性。  
  2. **高概率的 **disjoint access parallelism**：多数线程访问的对象互不冲突，降低同步开销。  
  3. **NUMA 亲和调度 + work‑stealing**：优先使用本地 NUMA 节点的内存，必要时通过 **work stealing** 动态平衡负载。  
  4. **RMW 指令**：利用硬件 **Read‑Modify‑Write** 原子指令加速仿真引擎内部状态的更新。  
- **透明性**：上述所有优化对 **用户模型代码** 完全透明，用户仍以普通 C 语言编写仿真模型。  
- **实验**：在 **40‑CPU NUMA 机器** 上运行 **PHOLD** 基准，展示了显著的 **CPU 周期节省** 与 **可扩展性**（具体数值未列出）。  

#### 4. 超算实时监控的数字孪生——Supercomputer 3D Digital Twin  

- **系统概述**：MIT Lincoln Laboratory 使用 **Unity 3D** 引擎搭建 **数字孪生**，实时可视化超级计算机的工作状态。  
- **新功能**：  
  1. **系统级事件回放**：可对全局事件序列进行 **高效重放**，支持 **用户隔离** 与 **机器粒度** 的细致分析。  
  2. **多资源支持**：从传统 CPU/内存扩展到 **accelerator**（如 GPU、FPGA）资源的监控。  
- **价值**：为 **HPC 系统运维工程师** 提供直观 UI，快速定位 **用户作业错误**，并可随系统规模增长而保持 **交互响应**。  
- **科普注解**：把整台超级计算机映射成一个 3D 游戏世界，运算节点像游戏角色一样运动，运维人员可以像玩游戏一样“走进”系统内部查看实时情况。  

#### 5. 边缘协同的模型预测控制（MPC）——E‑MPC  

- **问题背景**：MPC 需要在每个控制周期内求解一个 **短时规划问题**，但在 **实时机器人/自动驾驶** 场景中 **计算预算** 极其有限。  
- **框架特点**：  
  1. **计算容量异构**：利用边缘节点的不同算力，分配不同规模的子问题。  
  2. **局部感知**：边缘节点拥有 **本地传感器** 数据，可在不上传到云端的情况下完成部分优化。  
  3. **历史观测**：边缘节点保存 **局部观测历史**，提升预测精度。  
- **理论与仿真**：提供 **定量分析** 与 **大规模仿真**，验证在 **地图多样性、信道动态、节点密度** 等因素下，E‑MPC 能比传统 MPC **更大幅度降低成本**（具体百分比未给出）。  

#### 6. AMD 多 GPU 系统数据搬运研究——Understanding Data Movement in AMD Multi‑GPU Systems with Infinity Fabric  

- **核心目标**：揭示 **AMD Infinity Fabric**（CPU‑GPU、GPU‑GPU 互联）在 **多 GPU** 环境下的 **数据传输性能**。  
- **方法**：  
  1. **点对点 (P2P) vs 集体通信 (collective)**：在 **MI250X** 四卡单节点上分别测试。  
  2. **内存分配策略**：比较 **直接 GPU‑GPU 访问** 与 **通过主机 CPU** 的不同效果。  
- **关键发现**：  
  - **直接 P2P + RCCL**（AMD 对等通信库）在 **延迟** 与 **带宽** 上均优于 **MPI** 实现。  
  - 通过实验方法可为 **应用调优** 和 **系统验证** 提供基准。  

#### 7. AMD AI Engine 上的 BLAS 库——AIEBLAS  

- **背景**：AI Engine（空间/数据流架构）提供极高的 **并行算力**，但编程模型复杂，使得 **非专家** 难以直接使用。  
- **项目目标**：实现 **开放源码**、可 **扩展** 的 **BLAS**（Basic Linear Algebra Subprograms）库 **AIEBLAS**，让数值例程能够 **直接在数据流图中复用**，而无需深度了解底层硬件。  
- **特性**：  
  - **模块化设计**：每个 BLAS 子例程均可单独定制或组合。  
  - **硬件抽象**：利用 AI Engine 的 **流水线** 与 **并行数据通道**，在保持高性能的同时对用户隐藏实现细节。  
- **意义**：为 **科学计算**、**机器学习** 等领域提供进入 **空间计算** 的桥梁，降低学习门槛。  

---

### 三、创新方法与技术亮点  

| 方法/技术 | 所属论文 | 创新点概述 | 对应解决的关键痛点 |
|----------|----------|------------|-------------------|
| **Layer‑wise KV block allocation & offloading** | LayerKV | 将 KV‑Cache 按层划分、支持动态迁移 | 缓解 GPU KV‑Cache 争用导致的 TTFT 爆发 |
| **SLO‑aware scheduler** | LayerKV | 根据服务水平目标动态调度 KV‑Cache 资源 | 降低用户感知的响应延迟、降低违约率 |
| **Sliding window memory scheduler** | TPI‑LLM | 按需加载层权重，磁盘 I/O 与计算重叠 | 将 70B 模型的峰值内存压至 3.1 GB |
| **Star‑based Allreduce** | TPI‑LLM | 针对链路延迟优化的聚合方案 | 减少边缘网络通信等待，提升 Tensor Parallel 效率 |
| **寄存器 proxy shuffle + scalar cousin** | RVMS | 用寄存器自身完成 transpose，换用轻量标量比较 | 绕过缺失的向量转置指令，提升 RISC‑V 向量化排序性能 |
| **Half‑merge + asymmetric merging network** | RVMS | 减半工作空间并针对不等长输入优化合并网络 | 降低缓存占用、提升合并阶段吞吐 |
| **因果一致批处理 + NUMA‑aware work stealing** | PARSIR | 批量处理同一对象事件、利用 RMW 原子指令、NUMA 亲和调度 | 高效利用多核/多 NUMA 系统，降低同步开销 |
| **Unity‑based 超算数字孪生** | Supercomputer 3D Digital Twin | 3D 实时可视化、全系统事件回放、用户/机器级隔离 | 为运维提供直观、交互式的监控平台 |
| **Edge‑assisted MPC（E‑MPC）** | E‑MPC | 利用边缘节点异构计算、局部感知、历史观测 | 在受限预算下提升 MPC 规划质量、降低成本 |
| **Direct P2P + RCCL vs MPI** | Infinity Fabric Study | 系统化评估 AMD GPU‑GPU 直接访问与通信库 | 为多 GPU 应用提供最佳数据搬运方案 |
| **AIEBLAS（BLAS on AI Engine）** | AIEBLAS | 把 BLAS 例程抽象为可组合的数据流模块 | 降低空间架构编程门槛，促进跨领域使用 |

---

### 四、
