# 2026-05-21 · cs.AR · Part 1/1

> 论文数：4 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑21 计算机视觉与图形（cs.AR）研究动态报告  

**数据来源**：本报告基于 arXiv 当日发布的 4 篇论文标题与摘要，严格遵循原文信息，未进行任何捏造或超前推断。所有专有名词、模型、数据集、方法均保留原英文写法。

---

## 一、热点方向全景

| 方向 | 关键技术关键词 | 主要驱动因素 | 代表性论文 |
|------|----------------|--------------|------------|
| **GPU 细粒度能耗管理** | component‑aware power control、CompPow、software‑hardware co‑design | 大模型训练与推理的算力需求持续攀升，GPU 已成为数据中心功耗的“头号老大”。仅靠机房层面的电源调度已难以进一步压缩能耗，需要在 GPU 内部的子模块（SM、memory controller、cache 等）上实现更细致的管理。 | 【1】CompPow |
| **新兴存储技术（室温 + 低温）** | SRAM、DRAM、eDRAM、NAND、RRAM、MRAM、FeFET、UTBB‑SOI、JJFET、cryogenic memory | 随着工艺进入 2‑nm 甚至 1‑nm 阶段，传统 SRAM/DRAM 的功耗、延迟和密度已逼近物理极限；机器学习、图计算、量子计算等新型工作负载对 **更高带宽、更低延迟、更高能效** 的存储提出更高要求。 | 【2】Emerging memory technologies |
| **近存计算（Near‑Data Processing, NDP）加速向量检索** | Approximate Nearest Neighbor Search (ANNS)、RAG、PCA‑guided early exiting、dynamic‑float、DIMM‑based NDP | 大语言模型（LLM）与检索增强生成（RAG）需要在海量向量库中快速找出相似向量，计算成本主要来自 *内存访问* 而非算力。将部分计算搬到 DRAM/DIMM 上进行 “在存” 处理，可显著降低 I/O 带宽瓶颈。 | 【3】NasZip |
| **可扩展并行体系结构仿真** | thread‑management plug‑in、event‑driven fast‑forward、zero‑copy shared memory、two‑phase deterministic scaling、ACALSim | 高性能 GPU 与 AI 加速器拥有 **上千个紧耦合部件**，传统单线程或仅多节点 MPI 的仿真框架（SST、GPGPU‑Sim）在单机内部扩展性不足，导致设计空间探索（Design Space Exploration, DSE）成为瓶颈。需要一种能够在单节点上高效并行、同时保持时间模型精度的仿真平台。 | 【4】ACALSim |

> **趋势概括**：2026 年的 AR 领域正向 **“细粒度硬件感知 + 软件协同”** 与 **“跨层次系统设计 + 新材料/新工艺”** 双轨并进。GPU 能耗、存储介质、向量检索和仿真框架四大块分别从 **硬件内部、材料创新、计算模型迁移、软件可扩展性** 四个维度提供了新突破。

---

## 二、代表性工作详解  

### 1️⃣ CompPow: Component‑level GPU Power Management  
**核心贡献**  
- 提出 **CompPow** 概念：在 GPU 内部按功能块（如 Streaming Multiprocessor、Memory Controller、L2 Cache 等）实现独立的功耗监控与调度。  
- 通过对 **多种机器学习算子**（卷积、矩阵乘、注意力）及其 **不同执行模式**（批次大小、算子融合）进行实验，证实在保持或提升计算性能的前提下，可实现 **约 10% 的能效提升**，并在部分工作负载上提升 **约 5% 的吞吐**。  
- 给出 **硬件‑软件协同设计** 的具体建议：在驱动层面暴露组件功耗 API；在编译器层面加入功耗感知的调度策略；在硬件微架构上提供可调节的电压/频率域（DVFS）细粒度控制。  

**方法亮点**  
- **功耗剖析粒度**：传统做法只在 GPU 整体功耗上做调节，CompPow 将视角细化到单个功能块，实现“局部降压、全局不降速”。  
- **实验覆盖面广**：包括 **CNN、Transformer、图神经网络** 等主流模型，且在 **TensorFlow、PyTorch** 两大框架上进行验证，确保结论的普适性。  
- **软硬件闭环**：不仅提供了软件层面的 **调度算法**，还向硬件厂商提出了 **微架构改进**（如在 SM 内部加入电源门控） 的路线图。  

**适用场景**  
- 大模型训练中心、云端 GPU 服务器、边缘 AI 加速器（功耗受限且需要高吞吐）。  

---

### 2️⃣ Emerging memory technologies at room/cryogenic temperature  
**核心贡献**  
- 系统性 **章节综述**：覆盖 **SRAM、DRAM、eDRAM、NAND/NOR Flash、RRAM、MRAM、FeFET** 等在 **常温**（~300 K）下的最新进展；并深入探讨 **UTBB‑SOI pseudo‑static storage** 与 **Josephson Junction FET (JJFET)** 在 **超低温**（<10 K）平台（如超导量子计算）中的实现原理。  
- 对 **读/写机制、保持特性、面积‑性能‑能耗 trade‑off** 进行横向比对，帮助读者快速定位每种技术的优势与短板。  
- 通过 **案例分析**（如用于量子比特 read‑out的 JJFET、用于深度学习加速的 MRAM） 展示这些新存储在 **AI、图分析、科学计算** 场景中的潜在价值。  

**方法亮点**  
- **双温度轴**（常温 vs. 低温）视角罕见，明确了 **哪些技术能在同一工艺节点同时服务经典与量子计算**。  
- 对 **新型 FeFET** 与 **MRAM** 的 **写入能耗** 与 **写入延迟** 进行量化（如 FeFET 写能 < 10 fJ、MRAM 写延迟 ~ 10 ns），为系统层面的功耗预算提供依据。  
- 评估 **可扩展性**：UTBB‑SOI 通过 7 nm 以上制程实现 1 Gbps/cm² 带宽；JJFET 则在 4 K 环境下实现 **亚纳秒** 的随机访问延迟。  

**适用场景**  
- **AI 加速器** 需要的高带宽低功耗缓存；  
- **量子计算** 与 **超导计算** 系统的 cryogenic 控制芯片；  
- **边缘 IoT** 设备对高密度非易失性存储的需求。  

---

### 3️⃣ NasZip: Software and Hardware Co‑Design to Accelerate Approximate Nearest Neighbor Search with DIMM‑Based Near‑Data Processing  
**核心贡献**  
- **硬件‑软件协同框架**：将 **近存计算 (NDP)** 与 **特征级早退出 (feature‑level early exiting)** 结合，针对 **向量检索** 中的 **距离计算** 进行深度优化。  
- 引入 **statistics‑based PCA** 来估算向量在 **主成分** 上的投影，提前判断是否可以 **在未遍历全部维度的情况下** 退出计算，同时通过 **估计&校正参数** 保证 **完整维度距离的精度**（误差 < 0.1%）。  
- **Bit‑level NDP‑aware dynamic‑float**：在 DRAM DIMM 内部采用自适应浮点位宽（例：8‑bit+exponent），显著降低向量存储带宽需求。  
- **硬件加速**：设计了 **data‑aware neighbor list mapping** 与 **专用缓存**，减少跨通道通信与邻居检索的等待时间。  

**实验成果**  
- **最高 8.4×** 加速相较于传统 **CPU 基线**，在 **保持相同检索准确率**（Recall@10 与原实现持平）条件下。  
- 相比最先进的 **GPU 实现**，实现 **1.4×** 的速度提升。  
- 相对已有 NDP 加速器 **ANSMET**，提升 **1.69×**，验证了 **PCA‑guided early exiting + dynamic‑float** 的协同增益。  

**适用场景**  
- **检索增强生成 (RAG)**：大语言模型在生成时需要实时检索知识库，可用 NasZip 直接在服务器 DRAM 上完成 ANN 检索，降低外部网络 I/O。  
- **向量搜索服务**：如 **Milvus、FAISS** 等向量数据库的底层加速层，可直接集成 NasZip 的硬件指令集。  

---

### 4️⃣ ACALSim: A Scalable Parallel Simulation Framework for High‑Performance System Design Space Exploration  
**核心贡献**  
- **全新并行仿真框架**：提供 **可插拔的线程管理 (pluggable thread‑management) API**，让用户根据工作负载特征自行实现调度策略（如 **工作窃取、基于指令流的分区**）。  
- **事件驱动 + fast‑forward**：通过提前跳过空闲周期，显著削减 **模拟时间**。  
- **共享内存零拷贝模型**：线程间通过 **统一的共享内存结构** 直接读写仿真状态，避免 MPI‑style 数据复制的开销。  
- **两阶段确定性并行模型**：先在 **子线程** 完成局部时间推进，再统一 **全局同步**，兼顾 **扩展性** 与 **可复现性**。  

**验证与性能**  
- 以 **HPCSim**（针对 NVIDIA A100‑class GPU 的模拟器）为例：在与 **SST** 使用相同共享计时核（shared timing cores）进行对比时，**14×** 的速度提升，且 **内存占用降低 41%**。  
- **硬件验证**：仿真结果与真实 A100 实测的 **周期计数** 相关系数在 **0.72–1.22** 之间，说明即使框架本身不负责时间模型，仍能保持高精度。  
- **大模型模拟**：能够在单节点上完成 **LLaMA‑7B** 单块 Transformer 层的完整仿真（17.7 min）以及 **LLaMA‑13B**（30.4 min），而 **SST** 在 256+ 线程块工作负载时甚至无法在合理时间内完成仿真。  

**适用场景**  
- **GPU/AI 加速器架构探索**：新型算子、片上互连、缓存层次结构的快速原型评估。  
- **系统层面 DSE**：与机器学习优化器结合，实现 **自动化微架构搜索**。  

---

## 三、新颖方法深度剖析  

| 方法 | 创新点 | 为什么重要 |
|------|--------|------------|
| **CompPow – 组件级功耗感知** | 将 GPU 划分为 **SM、Cache、Memory Controller** 等细粒度单元，分别监控并动态调节电压/频率；配合 **软件调度层**（驱动 + 编译器）进行功耗‑性能权衡。 | 传统 GPU 只能整体降频或停用整个芯片，导致 **性能大幅下降**。细粒度控制在不牺牲关键路径算力的前提下，实现 **更细致的能耗削减**。 |
| **NasZip – PCA‑guided Early Exiting + Dynamic‑Float** | 使用 **统计 PCA** 为每个查询向量挑选最具信息量的主成分，结合 **估计/校正** 参数在未遍历全部维度时提前停止距离累计；在 DIMM 侧采用 **可变位宽浮点** （dynamic‑float） 按需求压缩存储。 | **ANNS** 的时间瓶颈在于 **内存带宽**，而不是算力。通过 *提前退出* 与 *位宽自适应*，大幅降低 **数据搬运量**，实现 **近存计算** 的最大化收益。 |
| **ACALSim – Pluggable Thread‑Management + Two‑Phase Deterministic Scaling** | 让 **仿真框架** 本身不强制调度策略，用户可以自定义 **工作窃取、指令流分块、负载均衡** 等；两阶段模型先局部推进再全局同步，保持 **确定性**（可复现）且 **高扩展性**。 | 现有仿真平台（SST）在 **单节点内部** 扩展受限，导致 **设计空间探索** 成为瓶颈。此方法直接对 **仿真框架的并行度** 进行根本性提升。 |
| **冷冻存储技术 (UTBB‑SOI, JJFET) – 超低温材料** | 在 **极低温度**（4 K–10 K）下使用 **Ultra‑Thin‑Body‑Bulk‑Silicon** 与 **Josephson Junction** 实现 **几乎零功耗、亚纳秒访问** 的存储单元。 | 量子计算平台对 **极低噪声、极低功耗** 的控制电路有刚性需求，传统 CMOS 在低温下的漏电与功耗问题难以解决。新技术为 **超导/量子系统** 提供了 **本地高速缓存**，可显著降低 **冷热数据搬迁** 成本。 |

---

## 四、值得关注的趋势与未来展望  

1. **细粒度硬件感知的软件协同**  
   - CompPow 与 NasZip 均展示了 “软硬件共设计” 的成熟路径：**硬件提供可编程的能耗/存储接口**，**软件层负责感知并做动态决策**。这种模式将成为未来 GPU、AI 加速器以及新型 NDP 硬件的标配。  

2. **从室温到超低温的统一存储生态**  
   - 随着量子计算平台的规模化，**cryogenic memory** （UTBB‑SOI、JJFET）将不再是科研实验室的专属，而会进入 **商业化超导服务器**。因此，兼容常温与低温的 **混合存储层次结构** 可能在 2027‑2028 年出现（比如在同一芯片上集成 MRAM 与 JJFET）。  

3. **向量检索的“在存”加速**  
   - NasZip 用 **DIMM‑based NDP** 实现了 **距离计算的前置处理**，此类技术在未来会进一步向 **HBM、HBM‑PIM** 与 **3D‑stacked NDP** 扩展。随着向量库规模突破 **百亿级**，传统 CPU/GPU 架构几乎不可能满足实时 RAG 的低延迟需求。  

4. **并行仿真框架的模块化与可组合**  
   - ACALSim 通过 **plug‑in 线程管理** 把仿真框架从“单一调度器”解耦，未来可能出现 **生态系统**：不同科研团队提供针对 **图算、数据流、神经网络** 的专用调度插件，形成 **仿真即服务（Simulation‑as‑a‑Service）** 的新形态。  

5. **能效与性能的同向提升**  
   - CompPow 报告的 **10% 能效提升 + 5% 性能提升**，NasZip 的 **8.4×** 加速（等效能耗下降）以及 ACALSim 的 **14×** 仿真加速，均说明 **通过系统层面的协同** 可以在同一代硬件上实现 **能效和性能同步增长**，这与过去“提升性能必然牺牲能耗”的传统观念形成鲜明对比
