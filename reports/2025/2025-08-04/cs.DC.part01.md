# 2025-08-04 · cs.DC · Part 1/1

> 论文数：11 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑08‑04 cs.DC 研究动态报告  
（共 11 篇论文，全部基于摘要原文撰写，未进行任何捏造或推断）

---

## 一、热点方向概览

| 方向 | 主要挑战 | 近期突破 | 代表性工作（本日报） |
|------|----------|----------|---------------------|
| **大模型服务与调度** | ① **时延目标**（TTFT、TPOT）相互冲突 ② **资源分配**在多 GPU 实例间不均衡 ③ **带宽与功耗**限制 | - 通过 **聚合/拆分混合**、**延迟迁移**实现 **goodput** 最大化  <br>- **跨芯片低时延通信层**（XCCL）与 **模块化推理拆解** 支持大规模 MoE LLM  | [1] TaiChi、[7] xDeepServe、[11] FlashCommunication V2 |
| **去中心化/异构联邦学习** | ① **无中心服务器**的拓扑构建 ② **异构算力、非 IID 数据**导致模型陈旧 ③ **通信开销** | - **动态陈旧度控制 + 拓扑自适应**（DySTop）实现 50%+ 训练时延削减 <br>- **层次化剪枝 + 任务感知聚合**（FedAPTA）提升 4%+ 精度 | [2] DySTop、[4] FedAPTA |
| **硬件与系统的异构资源管理** | ① 多样化算力、存储、网络资源 ② 资源评估模型往往固定、难扩展 | - **自评估启发式估算**框架，可动态加权任意资源类型并支持扩展 | [3] Self‑assessment approach |
| **存算融合与 HTAP** | ① **行/列存储冲突**导致事务与分析互相制约 ② **CPU‑PIM 协同**需统一带宽与并发控制 | - **统一存储格式 + 多版本并发控制**（PUSHtap）实现 3.4‑4.4× OLAP/OLTP 吞吐提升 | [5] PUSHtap |
| **大规模片上互连** | ① 规模化核阵列需要 **高带宽、低时延、面积高效** ② 传统 mesh 与 crossbar 各有缺陷 | - **Hybrid Mesh‑Crossbar（TeraNoC）** 采用 32‑bit 多通道、路由再映射，实现 1000+ 核共享 L1 的 **0.85 IPC**，功耗 < 23% ，面积节省 38% | [6] TeraNoC |
| **区块链共识的 epidemic 方案** | ① **扩展性**：节点数极大时传统 PBFT/RAFT 失效 ② **消息开销**高 | - **完全去中心化 epidemic 共识（BECP）** 在大规模网络上实现 **1.2× 吞吐、4.8× 延迟** 改善，并显著降低消息数 | [8] BECP、[9] Fully Decentralised Consensus |
| **AI 代理工作流可追溯性** | ① 代理间的 **“幻觉”传播** ② 缺少统一的 **元数据追踪**  | - **PROV‑AGENT** 将 W3C PROV 与 Model Context Protocol 结合，提供跨边缘‑云‑HPC 的实时 provenance 捕获 | [10] PROV‑AGENT |
| **低位通信优化** | ① **LLM 分布式训练/部署**的 **带宽瓶颈** <br>② **极低位量化**导致数值失真 | - **Bit‑splitting + Spike‑reserving** 使任意位宽（最小 2 bit）传输成为可能，AllReduce 最高 3.2× 加速 | [11] FlashCommunication V2 |

> **科普提示**：  
> - **TTFT（Time‑to‑First‑Token）**：用户发送请求到模型生成第一个 token 的时间，反映响应速度。  
> - **TPOT（Time‑per‑Output‑Token）**：模型持续生成后续 token 的平均耗时，影响整体吞吐。  
> - **goodput**：在满足时延约束的前提下，系统实际完成的有效工作量（与传统 throughput 不同，后者不考虑时延违约）。

---

## 二、代表性工作详解

### 1. 大语言模型（LLM）服务调度
| 论文 | 核心贡献 | 方法亮点 | 场景与实验 |
|------|----------|----------|------------|
| **[1] Prefill‑Decode Aggregation or Disaggregation? Unifying Both for Goodput‑Optimized LLM Serving** | 提出 **TaiChi**，在 **聚合（aggregation）** 与 **拆分（disaggregation）** 两种 PD（prefill‑decode）模式之间弹性切换，实现 **balanced TTFT/TPOT** 下的最高 goodput。 | - 统一的 **Disaggregation‑Aggregation** 架构，配备 **prefill‑heavy** 与 **decode‑heavy** 两类 GPU 实例。<br>- 三个可调 “滑块” 控制实例比例、块大小，实现 **latency shifting**：把满足 SLO 的请求资源实时转移至可能违约的请求。<br>- 两大调度器：**Flowing Decode Scheduler**（控制 TPOT） 与 **Length‑aware Prefill Scheduler**（控制 TTFT）。 | 在多种 SLO 组合的基准上，TaiChi 相比现有系统提高 **goodput 最多 77%**。 |
| **[7] Huawei Cloud Model‑as‑a‑Service on the CloudMatrix384 SuperPod** | 在生产环境展示 **xDeepServe**，支撑 **MoE LLM** 与 **Transformerless** 的 **disaggregated Prefill‑Decode** 与 **MoE‑Attention** 部署。 | - **Transformerless**：将 Transformer 推理拆解为 **attention / feed‑forward / MoE** 模块，实现细粒度分布。<br>- **XCCL**：Memory‑semantic 通信层，提供微秒级点对点、可扩展 all‑to‑all。<br>- 基于 **FlowServe** 的去中心化 DP 组与 **straggler‑mitigation** 技术。 | 峰值解码配置下，每块 Ascend 910C 芯片实现 **2400 tokens/s**，对应 **≈50 ms TPOT**。 |
| **[11] FlashCommunication V2** | 为跨 GPU 传输提供 **任意比特宽度** 的通信方案，解决低位量化时的数值失真问题。 | - **Bit Splitting**：把不规则比特宽度拆解为基本单元，使硬件兼容。<br>- **Spike Reserving**：保留极值（min/max）为浮点，压缩数值范围，使 **2‑bit** 量化仍保持可接受精度。<br>- 软件‑硬件协同设计，兼容 **NVLink** 与 **PCIe**。 | 在 AllReduce 中最高 **3.2×** 提速，All2All 中 **2×** 提速，显著降低大模型分布式训练的通信瓶颈。 |

#### 共性与趋势
- **弹性调度**：从固定聚合/拆分向 **可调混合**（TaiChi）或 **模块化拆解**（Transformerless）迁移，以适配多样化时延目标和硬件能力。
- **细粒度资源再分配**：通过 **latency shifting**、**XCCL** 等技术实现 **微秒级调度**，显著提升 SLO 达成率。
- **低位通信** 与 **异构硬件协同**（NVLink/PCIe）正成为提升 LLM 分布式训练/服务的关键手段。

---

### 2. 去中心化/异构联邦学习
| 论文 | 核心贡献 | 方法亮点 | 场景与实验 |
|------|----------|----------|------------|
| **[2] DySTop** | 提出 **DySTop**：在 **异步去中心化联邦学习（ADFL）** 中同时控制 **模型陈旧度（staleness）** 与 **拓扑结构**，显著降低训练时间与通信消耗。 | - **Worker Activation Algorithm (WAA)**：动态决定哪些节点激活，以控制最大陈旧度。<br>- **Phase‑aware Topology Construction Algorithm (PTCA)**：在每轮根据数据非 IID 特性选择邻居，减少不必要的传输。<br>- **严格收敛分析**：给出 **最大陈旧度、激活频率、数据分布** 对收敛界的定量关系。 | 大规模仿真 + 真实测试平台验证：**完成时间 ↓ 51.8%**，**通信资源 ↓ 57.1%**，且 **模型精度持平**。 |
| **[4] FedAPTA: Federated Multi‑task Learning for Heterogeneous Devices with Adaptive Layer‑wise Pruning and Task‑aware Aggregation** | 针对 **设备算力异构 + 多任务** 场景，推出 **FedAPTA**，实现 **结构性异构模型** 的共享与聚合。 | - **Layer‑wise pruning**：根据每设备的算力 & 数据特性自适应剪枝，减小本地模型体积。<br>- **Heterogeneous model recovery**：在全局聚合时使用 **infilling** 补全缺失层，使不同任务模型能够共同聚合。<br>- **Task‑aware aggregation**：依据任务相似度对本地模型进行聚类后再加权合并。 | 在真实 FL 平台对比 9 种 SOTA 方法，FedAPTA 在 **goodput 与精度** 上提升 **最高 4.23%**。代码已开源。 |

#### 共性与趋势
- **异构算力适配**（层次剪枝、任务聚类）与 **通信/陈旧度控制**（激活调度、拓扑自适应）并行优化，已成为去中心化 FL 的主流思路。
- **理论收敛分析** 与 **实际系统实现** 同时出现，表明该领域正从概念验证走向可部署阶段。

---

### 3. 资源管理的自评估框架
| 论文 | 核心贡献 | 方法亮点 | 场景与实验 |
|------|----------|----------|------------|
| **[3] Self‑assessment approach for resource management protocols in heterogeneous computational systems** | 提出 **启发式自评估** 算法，可针对 **任意资源类型**（CPU、GPU、内存、网络、存储等）进行 **动态加权** 与 **容量估算**，兼容分布式/集中式调度协议。 | - **动态权重**：根据当前业务需求实时调节每类资源重要性。<br>- **可扩展资源列表**：算法结构允许后续加入新资源（如加速器、FPGA）而无需重新设计。<br>- **节点容量计算**：为每个 admission request 生成 **节点适配度分数**。 | 在多平台实验中，评估精度保持 **线性**，且 **可伸缩** 至上千节点，展示了对资源估算的 **快速、可解释** 特性。 |

#### 亮点
- 传统资源调度往往锁定少数资源维度，**自评估框架** 打通了 **“任意资源+动态需求”** 的闭环，为后续的 **自动化调度器**、**云‑边协同** 提供了基础。

---

### 4. 存算融合与 HTAP（Hybrid Transaction/Analytical Processing）
| 论文 | 核心贡献 | 方法亮点 | 场景与实验 |
|------|----------|----------|------------|
| **[5] PUSHtap: PIM‑based In‑Memory HTAP with Unified Data Storage Format** | 通过 **CPU + PIM** 双通道访问，提出 **统一存储格式** 解决 HTAP 中行/列存储冲突，实现 **单实例** 高效事务与分析并行。 | - **数据对齐/布局** 兼顾 CPU 与 PIM 带宽，提升两者并发利用率。<br>- **MVCC**（多版本并发控制）在单实例中实现事务隔离。<br>- 扩展 **商业 PIM** 架构，使其能够执行 OLAP 操作并支持 CPU ↔ PIM 并发。 | 与传统多实例 PIM 方案相比，OLAP/OLTP 吞吐提升 **3.4‑4.4×**。 |

#### 趋势解读
- **“数据格式统一” + “处理器‑内存协同”** 正在突破 HTAP 过去只能在 **行/列单一** 优化的限制，为 **实时分析** 与 **高并发事务** 提供统一平台。

---

### 5. 大规模片上互连（NoC）创新
| 论文 | 核心贡献 | 方法亮点 | 场景与实验 |
|------|----------|----------|------------|
| **[6] TeraNoC: A Multi‑Channel 32‑bit Fine‑Grained, Hybrid Mesh‑Crossbar NoC for Efficient Scale‑up of 1000+ Core Shared‑L1‑Memory Clusters** | 设计 **Hybrid Mesh‑Crossbar** NoC（TeraNoC），在 **低面积** 的同时提供 **亚微秒** 端到端时延，支撑 **1024‑核** 共享 L1 的大规模集群。 | - **32‑bit 多通道 mesh** 与 **局部 crossbar** 结合：mesh 提供可扩展性，crossbar 缩短核心‑L1 路径。<br>- **Router Remapper**：动态均衡通道负载，防止热点。<br>- 开源实现，可直接集成到芯片设计流。 | 在 12 nm 制程实现的 1024‑核集群中，计算密集 GenAI kernel 的 **IPC 达 0.85**，整体功耗在 crossbar 主导场景下仅 **7.6%**，与纯 crossbar 方案相比 **面积 ↓ 37.8%、效率 ↑ 98.7%**。 |

#### 趋势解读
- **Hybrid topology** 正成为突破 **“可扩展 + 低时延”** 双重瓶颈的关键，尤其在 **共享 L1** 设计（如大模型推理加速器）中具备显著优势。

---

### 6. 区块链共识——Epidemic 协议系列
| 论文 | 核心贡献 | 方法亮点 | 场景与实验 |
|------|----------|----------|------------|
| **[8] Blockchain Epidemic Consensus for Large‑Scale Networks** | 提出 **BECP**（Blockchain Epidemic Consensus Protocol），无固定 validator/leader，利用 **流行病式传播** 达成 **概率收敛** 与 **高效消息分发**。 | - **完全去中心化**：节点角色随时间动态变化。<br>- **消息传播效率**：相比 Avalanche、Snowman，显著降低网络负载。 | 实验对比 PAXOS、RAFT、PBFT、Avalanche、Snowman，BECP 在 **吞吐、共识时延、消息量** 上均实现优势。 |
| **[9] Fully Decentralised Consensus for Extreme‑scale Blockchain** | 对 BECP 进行更大规模验证，重点展示 **极端规模（上万节点）** 下的性能。 | - 同样 **epidemic** 思想，强化 **容错** 与 **网络延迟容忍**。<br>- **实验结果**：吞吐提升 **1.196×**，共识时延提升 **4.775×**
