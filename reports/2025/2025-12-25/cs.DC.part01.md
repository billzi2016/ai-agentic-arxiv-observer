# 2025-12-25 · cs.DC · Part 1/1

> 论文数：5 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑12‑25 cs.DC（分布式、并行与集群计算）每日研究动态报告**  

---

## 一、整体概览  

当天共收录 **5 篇** 论文，全部聚焦在 **大规模算子、模型推理/训练的系统加速**，涉及的核心技术包括：

| 研究热点 | 典型代表 | 关键技术关键词 |
|----------|----------|----------------|
| **硬件特化算子优化** | “Demystifying ARM SME to Optimize General Matrix Multiplications” | ARM SME、微内核、缓存感知分块 |
| **稀疏专家模型（MoE）推理调度** | “Efficient MoE Inference with Fine‑Grained Scheduling of Disaggregated Expert Parallelism” | DEP、Fine‑grained scheduling、任务划分 |
| **异构编译器自动化** | “nncase: An End‑to‑End Compiler for Efficient LLM Deployment on Heterogeneous Storage Architectures” | e‑graph 重写、Auto Vectorize/Distribution/Schedule、Buffer‑aware Codegen |
| **边缘推荐模型的嵌入调度** | “Embedding Samples Dispatching for Recommendation Model Training in Edge Environments” | ESD、HybridDis、嵌入传输成本优化 |
| **云‑端协同视觉推理** | “Hyperion: Low‑Latency Ultra‑HD Video Analytics via Collaborative Vision Transformer Inference” | Vision Transformer、importance scorer、dynamic scheduler、weighted ensembler |

这些工作共同体现了 **“在异构算力与网络约束下，用系统层面的细粒度调度、编译与数据布局来释放模型算力潜能”** 的发展趋势。

---

## 二、热点方向深度剖析  

### 1. 硬件特化算子与库层面优化  

**代表论文**：*Demystifying ARM SME to Optimize General Matrix Multiplications*  

- **任务场景**：GEMM（通用矩阵乘法）是 HPC 与深度学习中最核心的计算核。ARM 最新的 **Scalable Matrix Extension (SME)** 为矩阵运算提供专属硬件单元，然而现有线性代数库（如 Apple Accelerate）并未完全释放其潜能，尤其在 **大矩阵** 场景下表现受限。  
- **核心贡献**  
  1. **系统化特性剖析**：对 SME 的指令集、tile 寄存器数量、向量加载行为进行细致测评，形成一套可复用的 **优化指南**。  
  2. **库实现 – MpGEMM**：基于上述指南，实现了 **缓存感知的分块（cache‑aware partitioning）**、**即时转置的高效数据打包（on‑the‑fly transposition）** 与 **利用全体 tile 寄存器的微核（micro‑kernel）**，在多精度（FP16、BF16、INT8）下均可工作。  
  3. **实测验证**：在 Apple M4 Pro 上，以真实的大语言模型工作负载（DeepSeek、LLaMA）为基准，**平均提升 1.23×** 相较于 Apple 官方的 Accelerate 库；相较于其他开源实现（如 OpenBLAS、Eigen）表现更为突出。  
- **技术亮点**  
  - **多向量加载**：一次指令可并行抓取多个向量数据，显著降低访存带宽压力。  
  - **全 tile 利用**：将所有可用的 tile 寄存器填满，最大化算子内部数据复用，降低缓存失效。  

> **科普解释**：想象把矩阵乘法比作搬运大量货物。传统 CPU 需要把货物一箱箱搬，而 SME 像是装配了多条输送带的机器人手臂，能够一次搬走更多箱子。MpGEMM 的贡献就在于**重新规划搬运路径**，让机器人手臂的每一次动作都装满货，从而跑得更快。

---

### 2. 稀疏专家模型（MoE）推理的细粒度调度  

**代表论文**：*Efficient MoE Inference with Fine‑Grained Scheduling of Disaggregated Expert Parallelism*  

- **任务场景**：MoE（Mixture‑of‑Experts）通过让不同“专家”只在需要时被激活，能够以 **亚线性** 的计算开销扩展模型规模。但在 **推理阶段**，KV 缓存与稀疏激活导致 **显存占用激增** 与 **通信瓶颈**，尤其在 **Disaggregated Expert Parallelism (DEP)** 环境下（即把注意力层与专家层分配到不同 GPU 组）。  
- **核心贡献**  
  1. **细粒度任务划分**：将计算与通信细分为更小的子任务，形成 **微流水线（fine‑grained pipelining）**，提升 GPU 之间的并行利用率。  
  2. **调度优化模型**：构建了一个支持 **可变粒度与执行顺序** 的调度公式，能够在保持模型正确性的前提下最大化任务重叠。  
  3. **高效求解器**：针对该公式的巨大搜索空间，研发了专用的 **近似求解器**，在求解速度与解质量之间取得平衡。  
  4. **实验验证**：在 4 台与 32 台 GPU 系统上，以 **DeepSeek‑V2** 与 **Qwen3‑MoE** 为基准，**吞吐量提升最高 1.61×**（单机）以及 **1.24×**（32‑GPU）相较于已有 DEP 实现。  
- **技术亮点**  
  - **任务粒度的可调节性**：通过调节任务大小，可针对不同网络带宽/延迟条件灵活适配。  
  - **跨组同步的最小化**：只在必要时进行跨 GPU 组的通信，有效抑制了网络拥塞。  

> **科普解释**：把 MoE 想成一家大型餐厅，厨师（专家）只有在点单时才出场。传统调度方式像是让所有厨师先排好队再依次出厨房，浪费了很多厨房空间。FinDEP 则把每个点单拆成小块，厨师们可以**随到随做**，而且厨房之间的传菜通道也被更高效地使用，整个餐厅的出餐速度因此提升。

---

### 3. 异构存储架构上的 LLM 自动化编译  

**代表论文**：*nncase: An End‑to‑End Compiler for Efficient LLM Deployment on Heterogeneous Storage Architectures*  

- **任务场景**：大语言模型（LLM）的部署往往要面对 **存储层次多样化**（CPU、GPU、专用加速器、甚至片上 SRAM），传统编译器在面对如此异构环境时，需要人工拆分工作流、手动调优，成本极高。  
- **核心贡献**  
  1. **e‑graph 结构的算子重写引擎**：利用 **表达式图（e‑graph）** 实现全局的算子替换与等价转换，突破了传统编译链中 **相位顺序（phase‑ordering）问题**，能够在一次遍历中探索大量算子组合与数据布局方案。  
  2. **三大自动化模块**  
     - **Auto Vectorize**：自动匹配目标硬件的向量指令集合，实现 **异构计算单元的向量化**。  
     - **Auto Distribution**：在考虑 **通信成本** 的前提下，搜索并行策略（如数据并行、模型并行、专家并行），并生成 **代价感知的通信优化**。  
     - **Auto Schedule**：通过 **缓存亲和性分析**，最大化 **片上缓存利用率**，降低内存访问延迟。  
  3. **Buffer‑aware Codegen**：在代码生成阶段引入 **缓冲区感知** 的优化，确保生成的 kernel 能够高效利用目标存储层次。  
  4. **实验结果**：在 **Qwen3 系列模型** 上，nncase 相比 **MLC LLM** 与 **Intel IPEX** 提升显著；在 CPU 上的性能已接近手工调优的 **llama.cpp**，展示了自动化编译的 **可竞争性**。  
- **技术亮点**  
  - **全局搜索 vs. 局部优化**：e‑graph 带来的全局等价搜索，使得优化能够跨算子边界进行，突破了局部手工调优的瓶颈。  
  - **成本模型驱动的分布式策略**：Auto Distribution 直接将 **通信代价模型** 融入搜索空间，省去后期手动调参。  

> **科普解释**：编译器就像是一位厨师，要把一盘复杂的料理（LLM）在不同的厨房（CPU、GPU、加速器）里快速端上桌。传统厨师需要先把配料拆开、再手动决定每一步用哪把锅。nncase 通过“一张全菜谱（e‑graph）”一次性决定所有配料的组合、炒法、上菜顺序，让不同的厨房都能高效烹饪，省去人工调配的时间。

---

### 4. 边缘环境下推荐模型的嵌入调度  

**代表论文**：*Embedding Samples Dispatching for Recommendation Model Training in Edge Environments*  

- **任务场景**：深度学习推荐模型（DLRM）依赖 **巨大的嵌入表**（上百 GB），在 **边缘设备**（手机、IoT 边缘服务器）上进行训练时，往往采用 **参数服务器** 维护全局表，边缘节点仅缓存局部子表。由于 **网络带宽不均、资源受限**，嵌入的 **传输成本** 常常成为训练周期的主导因素。  
- **核心贡献**  
  1. **ESD（Embedding Samples Dispatching）机制**：基于 **期望嵌入传输成本**（expected transmission cost）对每条输入样本的 **调度目标边缘工作器** 进行优化。  
  2. **HybridDis 决策算法**：在 **资源密集的最优算法** 与 **轻量启发式算法** 之间进行动态平衡，实现 **高质量调度** 与 **计算开销可控** 的双重目标。  
  3. **原型实现与评测**：在真实工作负载下与最新的调度机制对比，ESD **降低最高 36.76%** 的嵌入传输开销，整体 DLRM 训练 **加速 1.74 倍**。  
- **技术亮点**  
  - **成本感知的样本层级调度**：不同于在层级或表级别做粗粒度分配，ESD 直接在 **样本级**（即每条用户请求）进行决策，显著提升调度细节度。  
  - **混合式决策框架**：HybridDis 能在调度时间受限时快速给出次优解，在资源充足时返回全局最优解，兼顾 **实时性** 与 **最优性**。  

> **科普解释**：想象每个用户的推荐请求像是要把一套图书从图书馆运到小书屋。不同书屋的运输费用不同，ESD 就是先计算每本书运过去的费用，挑选最省钱的书屋去接收这套图书，从而整体降低运输开支。

---

### 5. 超高清视频分析的云‑端协同推理  

**代表论文**：*Hyperion: Low‑Latency Ultra‑HD Video Analytics via Collaborative Vision Transformer Inference*  

- **任务场景**：阵列相机能够实时捕获 **Ultra‑HD（4K‑8K）** 视频，画面细节极其丰富，但直接在 **端侧（edge）** 上跑大型 **Vision Transformer（ViT）** 模型会因算力受限而出现 **高延迟**；纯粹发送全帧到云端又会产生 **巨大的传输带宽**。  
- **核心贡献**  
  1. **协同感知重要性评分器（collaboration‑aware importance scorer）**：在 ViT 的 patch 级别上评估每个图像块的重要性，仅对 **关键 patch** 进行高质量传输或完整计算。  
  2. **动态调度器（dynamic scheduler）**：依据 **网络状况（带宽、延迟）** 动态调节 patch 的 **传输质量（分辨率、比特率）**，在准确率与时延之间实现自适应平衡。  
  3. **加权融合器（weighted ensembler）**：将 **端侧** 与 **云侧** 的推理结果按照重要性权重进行融合，提升整体分析精度。  
  4. **实验表现**：在多种网络环境下，Hyperion **帧处理速率提升最高 1.61×**，**精度提升最高 20.2%**，相较于现有的 **分层推理** 与 **压缩传输** 基线有显著优势。  
- **技术亮点**  
  - **Patch‑level 重要性剖析**：利用 ViT 本身对图像块的自注意力机制，直接定位“值得深算”的区域，避免无效计算。  
  - **自适应网络感知调度**：系统能够在网络突发下降时自动降低传输分辨率，保持低时延；网络恢复时又快速提升质量，兼顾用户体验。  

> **科普解释**：把 Ultra‑HD 视频想成一本超大相册，传统做法是把整本相册寄到总部（云）再翻阅，或者在现场（端）全部自己看，都会慢或者费劲。Hyperion 先让现场挑出 **最重要的几页**（关键 patch），只把这些页寄过去；如果网络不佳，还会把页数压缩一点点，最后再把现场和总部的阅读结果按重要性加权，既快又准。

---

## 三、共同技术趋势与新颖点  

1. **细粒度、成本感知的调度**  
   - FinDEP、HybridDis、Hyperion 中均出现 **任务/样本/patch 级别的细粒度划分**，并辅以 **代价模型**（通信、传输、显存）进行调度优化。相较于传统的粗粒度（GPU 组、节点）调度，细粒度能够更灵活地适配异构网络与硬件资源波动。

2. **编译器层面的全局搜索**  
   - nncase 的 **e‑graph 重写** 与 **自动向量化/分布式/调度** 体系展示了 **一次性全局优化** 的可行性。它把算子、数据布局、并行策略统一进一个搜索空间，避免了传统编译链的相位顺序陷阱。

3. **硬件特化算子库的系统化抽象**  
   - MpGEMM 对 ARM SME 进行 **系统化特性抽取** 并转化为 **可复用的库实现**，提供了“一站式”利用新硬件特性的范例，鼓
