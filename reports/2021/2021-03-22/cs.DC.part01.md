# 2021-03-22 · cs.DC · Part 1/1

> 论文数：7 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑03‑22 cs.DC（分布式计算）日度研究动态报告  

**数据来源**：本日 cs.DC 类别下共 7 篇论文的标题与摘要。报告严格依据摘要内容撰写，未出现的细节不作推断。所有专有名词、模型、数据集、方法名称均保留原始英文形式。

---  

## 1. 当日热点研究方向概览  

| 方向 | 涉及论文（标题） | 关键技术/概念 |
|------|------------------|--------------|
| 并发数据结构的可调度性与公平性 | 1. *Differentiated nonblocking* | “Differentiated nonblocking”(新的一致性进度条件)、公平队列算法 |
| 大规模图算法的异步并行实现 | 2. *SP Async* | “Inter‑node Bellman‑Ford + Intra‑node Dijkstra”、MPI 异步通信、边剪枝、两种终止检测 |
| 过程（Process）层面的通用并行编程库 | 3. *Groovy Parallel Patterns* | “process‑oriented parallel patterns”、DSL、形式化验证、死锁/活锁保证 |
| 区块链 BFT（拜占庭容错）共识的可扩展性 | 4. *The quest for scaling BFT Consensus through Tree‑Based Vote Aggregation* | “Tree‑based vote aggregation”、可容错的最优重配置 (f + 1) |
| 超高速网络环境下的第三方复制（TPC）性能基准 | 5. *Systematic benchmarking of HTTPS third party copy on 100Gbps links using XRootD* | XRootD‑HTTPS、GridFTP、100 Gbps 链路、Kubernetes‑pod 复现框架 |
| 物联网（IoT）生态的去中心化交换平台 | 6. *The IoT Exchange* | “IoT Exchange”、分散标识符 (DID)、可验证凭证 (VC)、MillenniumDB 边缘数据库 |
| 数据中心功耗建模与资源规划 | 7. *Power Modeling for Effective Datacenter Planning and Compute Management* | 两类统计功耗模型、仅 4 特征、< 5 % MAPE、Google 超大规模机房 |

从整体来看，**分布式系统**正围绕 **（1）提升并发/并行程序的可伸缩性与公平性**、**（2）在实际大规模环境（图计算、区块链、数据中心）中的性能与安全保障**、以及 **（3）对底层资源（网络、功耗）进行可测量、可建模的系统级评估** 这三大主题展开。

---

## 2. 各方向代表性工作详述  

### 2.1 并发数据结构：公平性与进度保证  
**论文 1：*Differentiated nonblocking: a new progress condition and a matching queue algorithm***  

- **核心贡献**  
  - 提出 **“Differentiated nonblocking”** 这一全新的 **liveness（活性）要求**，比传统的 **non‑blocking** 或 **wait‑free** 更强，在最坏情况下仍能保证每个操作能够前进。  
  - 设计并实现了一种 **共享队列算法**，满足上述进度条件，并在理论上证明其正确性。  
- **实验结果**  
  - 与业界常用的 **shared queue**（未指名，但可推断为 Michael‑Scott queue 或类似）比较：在 **吞吐量** 上仅有 **轻微下降**，但 **公平性**（文中给出一种自然的公平性度量）显著提升。  
- **意义解读（面向非专业读者）**  
  - 在多线程程序里，队列是经常共享的资源。传统实现虽然快，却可能让某些线程长期得不到服务（不公平）。此工作在保持大体性能的前提下，保证每个线程都有公平的机会获取队列元素，适合对公平性有严格要求的系统（如实时调度、金融交易平台）。

### 2.2 大规模图算法的异步并行  
**论文 2：*SP Async: Single Source Shortest Path in Asynchronous Mode on MPI***  

- **技术要点**  
  - **混合算法**：在同一机器内部采用 **Dijkstra**（基于堆的单源最短路），跨机器之间采用 **Bellman‑Ford**（可自然异步传播）——称为 **“Inter‑node Bellman cum Intra‑node Dijkstra”**。  
  - **边剪枝**：利用 **triangular edge pruning**（三角形结构的边削减）让空闲进程提前退出，降低无效通信。  
  - **终止检测**：提供两套方案  
    1. **Token‑ring + counter**（环形令牌计数）  
    2. **基于超时的启发式**：超时时间由 **inter‑edges 数量** 与 **partition 数** 计算得到。  
  - **实现框架**：基于 **MPI** 的 **asynchronous mode**（异步消息传递），适用于 **大规模社交网络、拓扑估计** 等需要处理上百亿条边的场景。  
- **实验暗示**  
  - 采用异步模式可避免全局同步的瓶颈，结合边剪枝后能让空闲进程及时退出，提高整体资源利用率。  

### 2.3 过程层面的通用并行编程库  
**论文 3：*Groovy Parallel Patterns: A Process oriented Parallelization Library***  

- **设计理念**  
  - 与传统的 **data‑parallel**（如 MapReduce）或 **task‑parallel**（线程池）不同，Groovy Parallel Patterns（**GPP**）以 **process‑oriented** 为核心，提供 **可插拔的进程网络**（process network）构建块。  
  - 实现为 **JVM** 上的 **DSL**（Domain‑Specific Language），用户只需提供 **顺序代码片段**，GPP 自动将其包装为进程节点并链接。  
- **可靠性保证**  
  - 通过 **形式化方法**（formal methods）证明网络 **无死锁、无活锁、必终止**。  
  - 集成 **错误捕获** 与 **基本日志**，降低调试成本。  
- **案例与性能**  
  - 在 **Monte Carlo、Concordance、Jacobi、N‑body、Mandelbrot** 等典型并行任务上演示。  
  - 实验显示 **加速比** 与 **效率** 随可用 **CPU 核心数** 或 **工作站集群节点数** 线性增长，说明库能够充分利用硬件并行度。  

### 2.4 区块链 BFT 共识的可扩展性  
**论文 4：*The quest for scaling BFT Consensus through Tree‑Based Vote Aggregation***  

- **问题背景**  
  - 现有 **BFT（拜占庭容错）共识**（如 PBFT、HotStuff）在 **permissioned blockchain** 中，往往需要 **单点收集所有节点投票**，导致 **吞吐量瓶颈**，且在出现故障时恢复速度慢。  
- **系统创新** – **\thesystem**（论文中未给出具体名称，先用占位符）  
  - 构造 **树形投票聚合结构**（Aggregation Tree），让投票在树的内部逐层汇总，降低每个节点的通信负载。  
  - 在 **故障运行** 时，能够在 **最优重配置次数（f + 1）** 内终止协议，保证系统快速恢复。  
  - 给出 **哪些树结构** 能实现 **最优重配置** 的精确定义，并通过理论分析证明其可行性。  
- **实验对比**  
  - 与 **HotStuff** 相比，吞吐量提升 **最高 38 倍**，且在 **大量节点**（具体数量未给出）下仍保持良好伸缩性。  
- **非专业解释**  
  - 想象在一次投票中，每个人把自己的票先交给邻居，邻居再把合并后的票交给上层，最终根节点得到全局结果。这样可以把“所有票一次性传到同一个人手里”的压力分散到整棵树上，从而让整个系统在节点数量很多时依然快速运转。

### 2.5 超高速网络下的第三方复制基准  
**论文 5：*Systematic benchmarking of HTTPS third party copy on 100Gbps links using XRootD***  

- **实验动机**  
  - **HL‑LHC**（高亮度大强子对撞机）即将迎来 **Data Challenge**，数据量将 **30 倍** 增长。跨站点的 **Third‑Party Copy (TPC)** 成为关键瓶颈。  
- **对比方案**  
  - **XRootD‑HTTPS** 与 **GridFTP** 两种流行的 TPC 协议在 **100 Gbps** 网络接口上进行系统性对比。  
- **实验平台**  
  - 采用 **Pacific Research Platform (PRP)** 上的 **Kubernetes** 集群，以 **Pod** 形式调度任务，确保 **可复现、可重复** 的测评环境。  
- **意义**  
  - 为 **网络层面**、**协议层面** 的性能评估提供了标准化流程，未来可以直接将此框架用于评估其他 TPC 协议（如 HTTP/3、QUIC 等）。  

### 2.6 物联网生态的去中心化交换平台  
**论文 6：*The IoT Exchange***  

- **痛点描述**  
  - 现代 **IoT** 环境中，设备、网络接入方式、云服务提供商之间存在 **“信息孤岛”**，导致 **安全、身份、访问控制、数据流、存储** 等方面的摩擦。  
- **系统理念** – **IoT Exchange**  
  - 类比 **Internet Exchange（IX）**，提供 **统一登记、数据交易、跨云服务** 的平台。  
  - **设备所有者** 可以在平台上 **注册设备**、**发布数据**（出售）或 **上传数据** 到任意大型云平台进行后续处理。  
- **关键技术**  
  - **去中心化标识符（Decentralized Identifiers, DID）** 用于 **身份管理**，避免对传统 CA（证书颁发机构）的依赖。  
  - **可验证凭证（Verifiable Credentials, VC）** 用于 **软件更新授权** 与 **设备访问控制**。  
  - **MillenniumDB**（边缘数据库）部署在 **edge data center**，提供多种 **schema engine**（SQL、NoSQL 等），实现 **低延迟、本地数据存储**。  
- **隐私保护**  
  - 通过 **VC** 可以实现 **隐私保留的计算**，在设备与数据消费者之间进行 **可验证、受限的数据处理**，降低泄露风险。  

### 2.7 数据中心功耗建模与资源规划  
**论文 7：*Power Modeling for Effective Datacenter Planning and Compute Management***  

- **需求背景**  
  - 随着 **Web/云服务** 的规模化，**数据中心功耗** 成为成本与能耗的关键因素，需要 **精准的功耗映射模型** 来指导设计与调度。  
- **模型概述**  
  - 提出 **两类统计功耗模型**（具体模型细节未给出），均 **简单、可解释、适用于所有硬件配置和工作负载**。  
  - 使用 **仅 4 个特征**（如 CPU 利用率、内存占用、加速器使用情况等）即可对 **2000+ Power Distribution Units (PDUs)** 进行预测。  
- **精度表现**  
  - **Mean Absolute Percent Error (MAPE) < 5 %**，且 **95 %** 的 PDUs 均满足此精度。  
  - 与现有 **state‑of‑the‑art** 方法相当，但 **特征更少、覆盖范围更广**（包括 **机房设计、实时管理** 两大用例）。  
- **实际价值**  
  - 可在 **数据中心选址、冷却系统规划、负载调度** 等决策阶段直接使用，帮助运营方在 **成本、能耗** 上实现显著优化。  

---

## 3. 共同特征与差异化亮点  

| 方向 | 共同点 | 差异化亮点 |
|------|--------|-----------|
| **并发/并行算法**（论文 1、2、3） | - 都聚焦 **提升多节点/多核系统的利用率** <br> - 强调 **正确性/可验证性**（论文 1 的进度证明、论文 3 的形式化验证） | - 论文 1 引入 **全新进度条件** 并关注 **公平性**；<br> - 论文 2 结合 **异步 MPI** 与 **混合 Dijkstra/Bellman‑Ford**，专注 **大规模图**；<br> - 论文 3 提供 **process‑oriented DSL**，强调 **模块化组装** 与 **跨平台（单机+集群）** |
| **可扩展共识/传输**（论文 4、5） | - 都针对 **大规模节点** 环境下的 **瓶颈**（投票收集、数据复制） <br> - 通过 **结构化聚合**（树形、协议层）来 **降低单点负载** | - 论文 4 在 **拜占庭容错** 场景下实现 **最优重配置** 与 **38× 吞吐提升**；<br> - 论文 5 构建 **可复现的 100 Gbps 基准平台**，对 **不同 TPC 协议** 进行系统性对比 |
| **系统级生态与资源管理**（论文 6、7） | - 都关注 **系统整体效率**（IoT 生态协同、数据中心功耗） <br> - 引入 **可验证的身份/凭证** 或 **可解释的统计模型** 以降低运维复杂度 | - 论文 6 用 **DID/VC** 打造 **去中心化的 IoT 交换市场**，并提供 **边缘数据库** 支持低延迟；<br> - 论文 7 用 **仅 4 特征** 的 **轻量统计模型** 达到 **< 5 % MAPE**，实现 **跨硬件/工作负载的统一功耗预测** |

---

## 4. 新颖方法与技术亮点  

1. **Differentiated nonblocking**（论文 1）  
   - 把 **活性进度** 细化为 **可区分的层次**，在保证最坏情况进度的同时，引入 **公平性度量**，为并发数据结构提供新的设计范式。

2. **Inter‑node Bellman + Intra‑node Dijkstra**（论文 2）  
   - 将 **两种经典单源最短路算法** 合二为一，实现 **跨节点异步传播** 与 **节点内部高效搜索** 的双重优势。

3. **Process‑oriented DSL + Formal Verification**（论文 3）  
   - 用 **Groovy** 实现的 **DSL** 让用户只编写 **顺序代码**，系统自动生成 **deadlock‑free、livelock‑free** 的进程网络，且所有网络行为均通过形式化方法验证。

4. **Tree‑based vote aggregation with optimal reconfiguration**（论文 4）  
   - 明确定义 **哪些树结构** 能在出现 **f** 个拜占庭故障时只需 **f + 1** 次重配置即可结束协议，提供了 **理论上最优的容错恢复**。

5. **Kubernetes‑based 100 Gbps TPC benchmark framework**（论文 5）  
   -
