# 2025-04-21 · cs.DC · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑04‑21 cs.DC 研究动态报告**  
（共 8 篇论文，全部摘录自 arXiv，以下内容严格依据摘要撰写，未出现的细节不做推测）

---

## Ⅰ. 热点方向概览  

| 大类 | 代表性议题 | 关键技术关键词 |
|------|-----------|----------------|
| 大语言模型（LLM）推理与调度 | 高吞吐、低延迟的分布式推理、SLO‑感知调度 | **Pipeline Parallelism、Token Throttling、Simulated Annealing** |
| 异构算子加速 & 向量检索 | CPU‑NPU 协同、并发查询、向量嵌入 | **CPU‑NPU Heterogeneous Architecture、Queue Manager、Linear Regression** |
| 智能资源调度（OS/云） | 多资源（缓存、内存带宽、CPU 核）统一调度、迁移学习 | **ML‑Based Scheduler、Multi‑Model Collaborative Learning、Transfer Learning** |
| 边缘计算与卸载策略 | 加速器驱动的本地推理 VS 边缘卸载、闭式模型 | **Analytic Queuing, Closed‑Form Latency Model, Adaptive Offloading** |
| 分布式一致性协议 | Raft 集群动态分片、成员变更、去中心化 | **Split/Merge Reconfiguration、Self‑Contained Protocol** |
| AI 基础设施与人才培养 | 中型 GPU 集群的建设、跨学科教学与科研 | **iTiger GPU Cluster、Seed Grants、Workshops** |
| 区块链跨链透明性 | 以太坊‑Polygon 桥的交易追踪、可视化分析 | **EVM‑Compatible Chains、Heuristic Matching, Bridge Performance** |

> **整体趋势**：  
> 1. **“全栈”视角**——从硬件调度、系统调度到服务层 SLO，研究者正尝试用统一的调度框架提升 LLM 推理的成本‑性能比。  
> 2. **异构协同**——CPU 与专用加速器（NPU、GPU、AI‑Accelerator）协同成为降低延迟、提升并发的主流思路。  
> 3. **机器学习加系统**——使用 ML 预测、学习调度策略（OSML+、SLO‑Aware）显示出比传统规则更快收敛、更好适应动态工作负载。  
> 4. **可解释性与安全**——在 Raft 重构、区块链跨链追踪等方向，研究者强调“形式化安全证明”和“高匹配率的追踪算法”，体现出对系统可靠性的高度关注。  
> 5. **资源民主化**——iTiger 这类中等规模 GPU 集群的建设与培训计划说明，AI 计算资源正从大厂向高校、区域性研究机构流动，促进跨学科人才培养。

---

## II. 代表性工作详评  

### 1. 大语言模型（LLM）推理与调度  

#### 1.1 **gLLM: Global Balanced Pipeline Parallelism System for Distributed LLM Serving with Token Throttling**  

- **核心贡献**：提出 *Token Throttling* 机制，实现全局信息驱动的细粒度调度，显著削减 pipeline bubbles（流水线空洞），提升分布式 LLM 推理吞吐。  
- **技术要点**  
  - **Decode‑Token 均衡**：在每个 batch 中保持几乎相同的解码 token 数量，防止后段算力空闲。  
  - **Prefill‑Token 动态批次**：依据待处理 token 总量和 KV‑cache（键值缓存）内存占用率，自动调节预填充（prefill）批次大小。  
  - **异步执行 + 消息传递架构**：针对 pipeline parallelism 的特性优化网络调度，降低同步开销。  
- **实验结果**：在若干主流 LLM（未在摘要中指明）上，与最先进的 pipeline 或 tensor 并行系统相比，最大吞吐提升 **11 %–398 %**，且延迟保持更低。  
- **适用场景**：大模型服务提供商、云端多租户 LLM 推理平台。  

#### 1.2 **SLO‑Aware Scheduling for Large Language Model Inferences**  

- **核心贡献**：首次在多任务 LLM 推理场景中引入 **Service Level Objective（SLO）感知调度**，并设计基于 **Simulated Annealing** 的调度器，以请求的 SLO、输入长度与输出长度为调度依据。  
- **技术要点**  
  - 对每个请求计算一个优先级分数，综合 **SLO 紧迫度** 与 **预计计算量**（由输入/输出长度估算）。  
  - 使用 **模拟退火** 在全局搜索空间中寻找近似最优的请求执行顺序，兼顾高优先级请求的及时完成和整体资源利用。  
- **实验表现**：在 **Python‑Code‑23k‑ShareGPT** 与 **ShareGPT_Vicuna_unfiltered** 两套基准数据上，SLO 达成率提升 **最高 5×**，平均延迟降低 **31.6 %**，相较于 **vLLM** 与新框架 **LMDeploy**。  
- **适用场景**：代码补全、聊天机器人等对响应时间有明确业务约束的在线推理服务。  

#### 1.3 **共性与差异**  

| 维度 | gLLM | SLO‑Aware |
|------|------|-----------|
| 调度目标 | **计算平衡**（消除 pipeline bubbles） | **业务平衡**（满足多种 SLO） |
| 调度粒度 | **Token Level**（预填/解码 token） | **请求 Level**（基于 SLO 与长度） |
| 采用算法 | 规则化的全局 throttling 机制 | 随机化的 **Simulated Annealing** 全局搜索 |
| 实验对比 | 与其他 pipeline／tensor 系统的吞吐对比 | 与 vLLM、LMDeploy 的 SLO 达成率、延迟对比 |
| 互补性 | 适用于底层分布式执行平台，提供 **硬件层面的平衡** | 适用于 **服务层** 调度，提供 **业务层面的平衡** |

> **趋势解读**：LLM 推理的瓶颈已从单纯算力转向 **“算力‑业务协同”**。未来可能出现统一的调度框架，既考虑 token‑level 负载平衡，又融入 SLO‑aware 排队，实现端到端最优。

---

### 2. 异构计算加速与向量嵌入  

#### **WindVE: Collaborative CPU‑NPU Vector Embedding**  

- **背景**：在 Retrieval‑Augmented Generation（检索增强生成）中，**向量嵌入**与检索占整体延迟约 **20 %**，是成本‑性能的关键环节。  
- **核心创新**  
  1. **并发查询容量提升**：通过理论分析得出 **“并发处理能力决定部署成本”**，并将目标聚焦在提升系统的 **并发查询上限**。  
  2. **Queue Manager**：使用 **线性回归模型** 预测最优队列深度（queue depth），在系统高峰期精准控制待处理请求数量，防止 CPU 过载。  
  3. **CPU‑NPU 异构架构**：在 CPU 处理常规负载的同时，将 **峰值并发请求** 自动迁移至 **NPU**（Neural Processing Unit），利用二者性能差异实现流量削峰。  
- **实验对比**：相较于最先进的向量嵌入框架 **FlagEmbedding**，WindVE 在 **并发查询数** 上提升 **22.3 %**，而且不牺牲单查询延迟。  
- **适用场景**：LLM‑augmented 检索服务、向量搜索引擎、企业级知识库查询。  

> **趋势解读**：**CPU 与专用加速器协同**正成为降低嵌入层成本的主流方案。随着 NPU、GPU、TPU 等专用硬件的性价比提升，类似 WindVE 的 **“异构流量调度”** 将进一步渗透到 LLM 推理全链路。

---

### 3. 系统层面的智能资源调度  

#### **Is Intelligence the Right Direction in New OS Scheduling for Multiple Resources in Cloud Environments?**  

- **系统名称**：**OSML+**（Operating‑System‑Machine‑Learning Plus）  
- **调度对象**：CPU 核、缓存（Cache）以及 **主存带宽**，三层资源在 **同一时刻** 进行统一调度。  
- **技术路径**  
  - **多模型协同学习**：采用多套机器学习模型分别负责不同资源的需求预测与分配，随后在调度决策阶段进行协同。  
  - **快速收敛**：相较于已有 ML‑based 调度方案，OSML+ 在 **收敛速度** 上更快，降低了模型训练时间。  
  - **在线学习 + 迁移学习**：支持 **运行时自适应学习**，能够随工作负载变化动态更新模型；通过 **transfer learning** 将已学知识迁移至不同硬件平台（包括最新的大规模服务器）。  
- **实验结论**：在多租户云服务器上，OSML+ 能够 **支撑更高负载**，并在满足 QoS（服务质量）目标的同时保持 **更低的调度开销**。  
- **适用范围**：云平台运营商、数据中心资源编排系统、需要在 **缓存‑内存‑CPU** 三级资源间做细粒度平衡的高性能计算任务。  

> **趋势解读**：ML 与系统调度的深度融合正从 **单一资源**（如 CPU 调度）扩展到 **多资源综合调度**，并通过 **迁移学习** 实现跨硬件平台的快速部署。

---

### 4. 边缘计算与计算卸载决策  

#### **To Offload or Not To Offload: Model‑driven Comparison of Edge‑native and On‑device Processing In the Era of Accelerators**  

- **研究动机**：专用加速器的普及使得 **本地设备** 可以执行高性能推理，但 **边缘服务器** 同样配备加速器，二者的性能边界变得模糊。  
- **方法论**  
  - **解析队列模型**：基于 **M/M/1**、**G/G/1** 等排队理论，推导 **闭式表达式**（closed‑form equations）用于估算本地与边缘两种路径的 **端到端延迟**。  
  - **模型验证**：在多组网络带宽、加速器型号、工作负载 (CPU‑bound / GPU‑bound) 组合下进行实测，模型误差 **平均 2.2 %**。  
  - **自适应卸载资源管理器**：利用上述公式实时判断“在当前网络、负载、加速器配置下，哪种执行方式更快”，并动态切换。  
- **关键发现**  
  - 当网络 latency 较低且边缘加速器算力显著高于本地时，**边缘卸载** 优势明显；  
  - 在网络抖动大、带宽受限或本地加速器算力足够的情况下，**本地执行** 更具优势。  
- **适用场景**：移动端 AI 推理、智能摄像头、AR/VR 设备以及任何需要 **即时** 响应的边缘 AI 服务。  

> **趋势解读**：模型驱动的 **“性能交叉点”** 预测已能够提供精确的卸载决策，预示着未来的边缘平台将实现 **实时、自动化的本地‑云协同**。

---

### 5. 分布式一致性协议创新  

#### **ReCraft: Self‑Contained Split, Merge, and Membership Change of Raft Protocol**  

- **背景**：Raft 作为工业界广泛采用的共识协议，在 **集群重配置**（成员增删、分片）时往往停机或依赖中心协调器，导致单点故障风险。  
- **核心贡献**  
  - **完全自包含的重配置协议**：在不引入外部协调器的情况下，实现 **单集群与多集群层面的** **split / merge** 与 **membership change**。  
  - **最小阻塞**：仅在必要的状态转换阶段进行短暂的阻塞，显著降低服务中断时间。  
  - **安全性与活性证明**：在论文中给出形式化的 **安全性（Safety）** 与 **活性（Liveness）** 证明，确保协议在任意网络分区或节点失效情况下仍保持一致性。  
  - **实现验证**：在 **etcd** 中实现原型，展示相较传统 Raft 的 **更高效率**（摘要未给出具体数值）。  
- **适用范围**：分布式 KV 存储、配置中心、容器编排系统等对高可用性与快速弹性伸缩有严格要求的后台服务。  

> **趋势解读**：随着微服务与云原生系统对 **“无缝弹性”** 的需求提升，**去中心化、低阻塞的共识重配置** 将成为提升系统韧性的关键技术。

---

### 6. AI 基础设施与多学科人才培养  

#### **Cultivating Multidisciplinary AI Workforce Development on iTiger GPU Cluster: Practices and Challenges**  

- **项目概述**：在美国中南部的 **University of Memphis** 建立了首个面向地区高校的 **中等规模 GPU 集群**——**iTiger**。  
- **主要举措**  
  - **基础设施管理**：提供面向科研与教学的统一 GPU 资源池，涵盖 **precision agriculture、smart transportation、health informatics** 等多个领域的计算需求。  
  - **推广策略**：通过 **seed grant** 项目、**workshop** 培训、课程嵌入、以及面向全校的 **outreach** 活动，激励师生使用集群资源。  
  - **使用障碍**：调研发现 **学生与跨学科研究者** 在 GPU 环境的使用上存在 **技术门槛、资源分配不均、软件堆栈兼容性** 等挑战。  
- **经验价值**：为其他中等规模高校提供了 **“从硬件部署到教育生态闭环”** 的参考路径，有助于推动 AI 计算资源的 **地区化、去中心化**。  

> **趋势解读**：AI 计算资源正从 “少数巨头” 向 “区域共享” 转移，配套的教学、培训与种子基金将成为 **培养多学科 AI 人才** 的重要杠杆。

---

### 7. 区块链跨链透明性与安全  

#### **Tracing Cross‑chain Transactions between EVM‑based Blockchains: An Analysis of Ethereum‑Polygon Bridges**  

- **问题背景**：Ethereum 的扩容瓶颈导致 **Polygon** 侧链被广泛用于资产转移，但跨链交易的 **可追溯性** 与 **透明度** 仍不足。  
- **技术方案**  
  - **利用地址一致性**：EVM 兼容链的用户地址在不同链上保持相同
