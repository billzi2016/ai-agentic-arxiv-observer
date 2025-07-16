# 2025-07-14 · cs.DC · Part 1/1

> 论文数：14 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑07‑14 cs.DC 每日研究动态报告**  
（依据当日 14 篇论文标题与摘要撰写，严格保留原文专有名词、模型与数据集名称，避免任何未出现的推断）

---

## 一、热点方向概览

| 方向 | 代表论文 | 研究焦点 |
|------|----------|----------|
| **1. 边缘计算‑AI‑生成内容（AIGC）调度** | ① Intelligent Task Management via Dynamic Multi‑region Division in LEO Satellite Networks ② EAT: QoS‑Aware Edge‑Collaborative AIGC Task Scheduling via Attention‑Guided Diffusion Reinforcement Learning ③ A Model Aware AIGC Task Offloading Algorithm in IIoT Edge Computing | *任务分片、跨节点调度、延迟/能耗最小化、模型切换开销感知* |
| **2. 大语言模型（LLM）服务与资源调度** | ④ ElasticMM: Efficient Multimodal LLMs Serving with Elastic Multimodal Parallelism ⑤ Past‑Future Scheduler for LLM Serving under SLA Guarantees ⑥ Temporal‑Aware GPU Resource Allocation for Distributed LLM Inference via Reinforcement Learning | *弹性并行、内存峰值预测、时序感知的资源分配、SLA‑导向的批处理* |
| **3. 异构 GPU 集群训练** | ⑦ Zorse: Optimizing LLM Training Efficiency on Heterogeneous GPU Clusters | *混合流水线/数据并行、异构显存与网络适配、自动化调度规划* |
| **4. 分布式系统底层设施** | ⑧ Dynamic GUS (Dynamic Grale Using ScaNN) ⑨ FalconFS: Distributed File System for Large‑Scale Deep Learning Pipeline ⑩ Consensus, Inconsistency, Emergence: what's paraconsistency got to do with it? | *动态图构建、无客户端缓存的文件系统、共识理论与矛盾容忍* |
| **5. 区块链高吞吐执行** | ⑪ FAFO: Over 1 million TPS on a single node running EVM while still Merkleizing every block | *事务调度、冲突检测、全链 Merkle 化* |
| **6. GPU 架构微基准与能效** | ⑫ Dissecting the NVIDIA Blackwell Architecture with Microbenchmarks | *新一代 Tensor Core、内存层次、功耗分析* |
| **7. 联邦学习与异构数据** | ⑬ Efficient Federated Learning with Heterogeneous Data and Adaptive Dropout | *动态聚合、神经元级 dropout、非 IID 数据* |
| **8. 环境可持续的云编排** | ⑭ Environmentally‑Conscious Cloud Orchestration Considering Geo‑Distributed Data Centers | *多数据中心生态足迹、可持续指标联合优化* |

> **总体趋势**：  
> 1. **边缘‑AIGC 与 LLM 服务** 正在从单点部署向跨区域、异构资源协同演进，强调 **任务切分 + 强化学习/注意力机制** 的自适应调度。  
> 2. **资源感知的调度器**（如 Past‑Future、TORTA）开始结合 **时序预测、内存峰值估计**，以提升 SLA 合规性和 GPU 利用率。  
> 3. **异构集群训练系统**（Zorse）首次将 **不对称流水线阶段 + 异构 GPU 组合** 纳入自动规划器，标志着大模型训练进入 “弹性硬件” 时代。  
> 4. **底层系统**（Dynamic Grale、FalconFS）逐步抛弃传统的客户端缓存，转向 **服务器端统一元数据管理**，以适配高并发、低延迟的 AI 工作负载。  
> 5. **可持续计算** 进入正式讨论层面，提出 **环保指标联合优化模型**，预示未来云资源调度将兼顾 **能耗/碳足迹**。

---

## 二、代表性工作详细解读

### 1. 边缘计算‑AIGC 调度系列

#### 1.1 Intelligent Task Management via Dynamic Multi‑region Division in LEO Satellite Networks  
- **核心问题**：LEO 卫星网络资源受限且工作负载分布不均，导致 **跨卫星链路（ISL）拥塞**，任务处理效率低。  
- **方法亮点**：  
  - **动态多区域划分框架**：基于 **遗传算法（GA）** 动态调整每个卫星所属的区域大小，以匹配实时工作负载。  
  - **自适应路由 + 任务切分**：使用 **Multi‑Agent Deep Deterministic Policy Gradient（MA‑DDPG）** 实现任务分片、跨区域 offloading。  
  - **优化目标**：最小化任务延迟、降低每任务能耗、提升任务完成率。  
- **实验验证**：在仿真环境中相较于传统静态划分方法，显著缩短任务延迟、降低能耗，并提升完成率。

#### 1.2 EAT: QoS‑Aware Edge‑Collaborative AIGC Task Scheduling via Attention‑Guided Diffusion Reinforcement Learning  
- **核心问题**：生成式 AI（如 Stable Diffusion）在边缘服务器上推理时，**模型冷启动** 与 **服务器异构** 导致延迟与资源浪费。  
- **创新点**：  
  - 将 AIGC 任务 **切片为 Patch**，并将调度抽象为 **gang scheduling**（即多任务同步启动）问题。  
  - **注意力层**提取各边缘服务器的负载、排队信息；**扩散（Diffusion）策略网络** 负责决策调度，从而实现 **模型复用** 与 **负载均衡**。  
  - **QoS 感知**：在延迟与生成质量之间权衡，兼顾服务器的模型分布差异。  
- **实验结果**：在大规模仿真与真实系统中，推理延迟最高下降 **56%**，显著优于基线。代码已开源（GitHub）。

#### 1.3 A Model Aware AIGC Task Offloading Algorithm in IIoT Edge Computing  
- **核心问题**：IIoT 场景下 AIGC 任务的 **模型切换延迟** 与 **能源消耗** 成为瓶颈。  
- **方法概述**：  
  - 将 IIoT 设备视为 **多智能体**，采用 **MADDPG‑MATO**（Multi‑Agent DDPG‑Model Aware Task Offloading）协同决定 **任务 offloading** 与 **模型选择**。  
  - 目标函数同时最小化 **端到端延迟** 与 **能耗**。  
- **实验表现**：相较于基线算法，平均 **延迟降低 6.98%**、**能耗降低 7.12%**，且任务完成率提升 **3.72%**，在 3‑6 种模型组合的高负载 IIoT 环境中表现稳健。

> **共性与差异**  
> - **共性**：三篇均采用 **强化学习（DDPG 系列）** 进行 **任务切分+调度**，并显式考虑 **模型/资源异构性**。  
> - **差异**：① 侧重宏观网络（卫星）拓扑与区域划分；② 聚焦 **attention‑guided diffusion** 的调度策略，针对 **Patch 级并行**；③ 引入 **模型切换成本** 细粒度考量，面向 **IIoT 多设备协同**。

---

### 2. 大语言模型（LLM）服务与资源调度

#### 2.1 ElasticMM: Efficient Multimodal LLMs Serving with Elastic Multimodal Parallelism  
- **痛点**：多模态 LLM（MLLM）在推理阶段需同时处理 **文本、图像、音频**，导致 **TTFT（首个 token 延迟）** 与 **资源碎片化**。  
- **创新框架（EMP）**：  
  1. **模态感知负载均衡**：把请求拆分为 **独立模态组**，动态分配服务器资源。  
  2. **弹性分区调度**：解耦推理阶段，实现 **并行度可调** 与 **弹性伸缩**。  
  3. **统一前缀缓存 + 非阻塞编码**：提升跨模态共享的计算效率。  
- **性能提升**：TTFT 最快下降 **4.2×**，吞吐量提升 **3.2‑4.5×**，并满足 SLO。

#### 2.2 Past‑Future Scheduler for LLM Serving under SLA Guarantees  
- **核心难点**：LLM 推理请求的 **输入‑输出长度差异大**，导致内存需求难估计，传统调度要么 **过度保守**（资源浪费），要么 **过度激进**（请求被驱逐）。  
- **调度策略**：  
  - **Past‑Future 估计模型**：基于历史输出长度分布，预测 **未来每个时间点的峰值内存占用**。  
  - 动态在 **批次** 与 **单请求** 之间平衡排队与驱逐风险。  
- **系统实现**：在新开源的 **LightLLM** 框架中集成，实现 **在重负载下** **2‑3×** 的 **goodput** 增益。

#### 2.3 Temporal‑Aware GPU Resource Allocation for Distributed LLM Inference via Reinforcement Learning (TORTA)  
- **问题定位**：现有分布式推理调度只看 **当前系统状态**，缺乏 **时间序列** 预测，导致 **GPU 利用率低、迁移开销大**。  
- **两层架构**：  
  - **宏观层**：利用 **强化学习 + 最优传输（optimal transport）** 进行 **跨区任务分配**（region‑level）。  
  - **微观层**：在每个区域内部进行 **细粒度任务‑服务器映射**，降低 **迁移延迟与切换成本**。  
- **实验结果**：在多拓扑网络上，**平均响应时间降低 15%**、负载平衡提升 **4‑5%**、运维成本下降 **10‑20%**。

> **共性与差异**  
> - **共性**：三篇均围绕 **LLM 推理资源弹性**，通过 **强化学习** 或 **预测模型** 实现 **动态调度**。  
> - **差异**：ElasticMM 注重 **多模态并行弹性** 与 **请求类别区分**；Past‑Future 聚焦 **内存峰值预测** 与 **SLA 满意度**；TORTA 强调 **时空双层调度** 与 **跨区域负载均衡**。

---

### 3. 异构 GPU 集群训练系统

#### Zorse: Optimizing LLM Training Efficiency on Heterogeneous GPU Clusters  
- **背景**：LLM 训练需要大量 GPU，实际生产中常由 **不同代 GPU（显存、互联）混合组成** 的集群。  
- **技术突破**：  
  1. **统一的流水线+数据并行** 框架，可 **不对称** 划分流水线阶段，使得 **显存较小的 GPU** 也能参与。  
  2. **异构 GPU 同组**：在同一数据并行组内混入不同显存、计算能力的卡，自动调节 **梯度同步策略**。  
  3. **自动规划器**：根据作业规模、GPU 能力自动生成 **最优并行配置**（pipeline stage 数、data parallel degree）。  
- **实验结论**：在 heterogeneous 场景下，Zorse 对比现有系统（如 DeepSpeed、Megatron‑L) **显著提升训练吞吐**（具体提升幅度在论文中给出），验证了其 **通信‑内存‑计算三层协同优化** 的有效性。

---

### 4. 分布式系统底层设施

#### 4.1 Dynamic GUS (Dynamic Grale Using ScaNN)  
- **问题**：传统图构建工具 **Grale** 只能离线使用，无法满足 **实时、低延迟** 的动态图需求。  
- **方案**：结合 **ScaNN**（Google 的 ANN 检索库），实现 **每请求十几毫秒** 的动态图更新与维护。  
- **应用实例**：在 Android 安全与隐私检测中，捕获恶意应用的速度提升 **4 倍**，实现 **实时防护**。  
- **部署规模**：已在 Google 超过 10 项业务中落地。

#### 4.2 FalconFS: Distributed File System for Large‑Scale Deep Learning Pipeline  
- **创新点**：抛弃 **客户端缓存**（传统 DFS 如 CephFS、Lustre 常用），采用 **服务器端混合元数据索引 + 惰性命名空间复制**，实现 **无状态客户端**。  
- **性能**：小文件读写吞吐提升 **5.72×**，深度学习模型训练吞吐提升 **12.81×**。  
- **实际落地**：在华为自动驾驶系统（10k NPUs）已运行一年，已开源供社区使用。

#### 4.3 Consensus, Inconsistency, Emergence: what's paraconsistency got to do with it?  
- **理论贡献**：利用 **FLP 不可能性** 与 **oracle 计算模型** 证明即使在更广义的计算模型下，**一致性仍不可强制实现**。  
- **复杂系统视角**：将分布式系统的相变（phase transition）与 **冲突‑一致性** 关联，提出 **矛盾（inconsistency）可能是共识过程的涌现特性**。  
- **延伸**：探讨 **paraconsistent logic**（容忍矛盾的逻辑）在共识算法中的潜在应用，指出 **triviality（全真）** 可能是其更根本的涌现现象。

> **共性**：这三篇均关注 **高并发、低延迟的底层服务**，但分别从 **动态图构建、无状态文件系统、理论共识** 三个层面提供解决方案，体现了从 **系统实现 → 理论洞察** 的完整生态链。

---

### 5. 区块链高吞吐执行

#### FAFO: Over 1 million TPS on a single node running EVM while still Merkleizing every block  
- **挑战**：传统以太坊执行层受 **数据冲突** 限制并行度，导致吞吐量低。  
- **核心技术**：  
  - **FAFO**（Fast Ahead‑of‑Formation Optimization）在 **区块生成前** 对交易进行 **冲突检测** 与 **重排序**，实现最大并行度。  
  - 使用 **CPU‑友好的 Bloom filter** 快速判断冲突，保持 **缓存友好**。  
  - 仍采用 **QMDB** 对每个区块进行 **Merkle 化**，保证轻客户端可验证、支持 ZK‑based 应用。  
- **实验成绩**：单节点 **1.1 M TPS**（原生 ETH 转账）和 **0.5 M TPS**（ERC20），“成本降低 91%”，并且随 CPU 核数线性扩展。代码已开源。
