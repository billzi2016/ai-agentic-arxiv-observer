# 2026-04-29 · cs.DC · Part 1/1

> 论文数：15 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2026‑04‑29 cs.DC（分布式计算）研究动态报告  

**分析范围**：本日共计 15 篇论文，覆盖 **大语言模型（LLM）推理与训练加速、动态资源管理（malleability）在 HPC 中的落地、可扩展机器学习系统、量子‑经典协同、区块链性能调优、匿名动态网络自组织** 以及 **移动智能体** 等多个热点方向。下面按照**技术主题**进行梳理，先给出整体趋势概览，再在每个主题中先归纳共性，再逐篇展开核心贡献、实现细节与实验验证，最后指出值得关注的演进趋势。

---

## 1. 热点方向概览

| 主题 | 涉及论文 | 关键技术关键词 |
|------|----------|----------------|
| **客户端/边缘 LLM 推理高效化** | 1、4、13 | pipelined sharding、NVMe‑direct KV‑cache、RoundPipe、CPU‑GPU 混合调度、VRAM 限制 |
| **LLM 训练自适应系统与自动化优化** | 2、7、8 | federated split learning、agentic kernel synthesis（FACT）、COPUS（自适应 Batch + 3D 并行） |
| **Mixture‑of‑Experts（MoE）多租户服务** | 11 | FaaS‑化专家调度、scale‑to‑zero、资源弹性 |
| **动态资源管理（malleability）在 HPC 中的落地与测试** | 5、6、10 | MPI malleability、DMRlib、测试 taxonomy + CI |
| **可扩展机器学习基础设施** | 3 | FloatSOM（多 GPU、磁盘流式、任意拓扑 SOM） |
| **量子‑经典工作流缓存** | 9 | 语义等价电路缓存、ZX‑calculus + WL‑hash、Redis/LMDB 分布式实现 |
| **企业区块链性能优化** | 14 | Hyperledger Fabric 分阶段 pipelining、strategic waiting、配置调优 |
| **匿名动态网络的自组织算法** | 12 | 颜色分布自适应、线性时间决定性/随机算法 |
| **移动智能体的规模化路径** | 15 | 能力密度提升、协作式多智能体、模型压缩 |  

> **整体趋势**  
> 1. **从中心化到边缘**：① LLM 推理正从云端转向客户端/边缘设备（Paper 1、4、13），核心是 **VRAM‑aware 切片、CPU‑GPU 协同、存储直通**；② 同时，模型服务越来越依赖 **无服务器（FaaS）** 形式（Paper 11），以实现多租户弹性。  
> 2. **系统与算法协同自适应**：训练层面首次出现 **全局‑局部 + 硬件‑统计双向优化**（COPUS），以及 **联邦 Split‑Learning** 与 **LoRA‑rank 削减** 的结合（SplitFT），体现了 **“系统感知的算法”** 正在成熟。  
> 3. **自动化代码生成与 agentic 工作流**：FACT 用 LLM + agent‑driven 流程把 **高层 PyTorch 模块自动转译为 CUTLASS** 高性能 kernel，标志着 **机器学习编译器与大模型协同设计** 的新范式。  
> 4. **可验证的动态资源管理**：针对 HPC 中的 **进程可伸缩（malleability）**，从 **方法实现（DMRlib） → 性能评估（Marlon‑5 实验） → 正式化测试 CI（Paper 10）**，形成了完整的工程化闭环。  
> 5. **跨域系统瓶颈的识别与缓存**：量子‑经典工作流的 **语义电路缓存**（Paper 9）展示了在 **高并发 HPC 场景** 中通过“内容寻址”消除冗余计算的潜力。  

---

## 2. 客户端/边缘 LLM 推理加速（共性与差异）

### 2.1 共同挑战
- **显存（VRAM）瓶颈**：大模型即使是稀疏 MoE，也往往超过移动/边缘 GPU 的显存上限。  
- **KV‑Cache 大小**：Transformer 推理的 KV‑Cache 随序列长度线性增长，常常导致 **内存溢出**。  
- **CPU‑GPU 协同调度开销**：跨设备拷贝、同步、调度不当会产生显著的 **TTFT（Time‑to‑First‑Token）** 和 **TPS（Tokens‑per‑Second）** 退化。  

### 2.2 代表性工作

| 论文 | 主要创新点 | 实现细节 | 实验结果（对比基线） |
|------|------------|----------|----------------------|
| **1. Efficient, VRAM‑Constrained xLM Inference on Clients** | • **pipelined sharding**（子层级模型切片）+CPU‑offload<br>• **Benchmark‑profile‑guided** 调度器<br>• **VLMOpt** （CPU‑offload Vision Tensor、flash‑attention、VRAM 重叠规避） | - 将 LLM/VLM 按层切成子块，关键张量优先放入显存；<br>- CPU 负责不频繁访问的子层计算；<br>- 复制‑计算流水线隐藏 PCIe/NVLink 延迟；<br>- 代码已开源（GitHub） | - TTFT 提升 **6.7×**，TPS 提升 **30×**（交互式 LLM）<br>- CR1（NVIDIA VLM）显存需求下降 **10×**<br>- Batch 模式吞吐提升 **8.2×** |
| **4. DUAL‑BLADE: Dual‑Path NVMe‑Direct KV‑Cache Offloading for Edge LLM Inference** | • **双路径 KV‑Cache 框架**：页面缓存路径 vs **NVMe‑direct 直接映射** 路径<br>• **自适应切换** 根据实时显存余量<br>• **GPU‑DMA 与 SSD I/O 流水线** 重叠 | - KV 张量映射到连续的 LBA，绕过文件系统 page‑cache，降低系统调用开销；<br>- 采用自适应调度器在两条路径间切换；<br>- 通过 PCIe DMA 直接把数据送入 GPU | - Prefill 延迟降低 **33.1 %**，Decode 延迟降低 **42.4 %**<br>- SSD 利用率提升 **2.2×**（在不同显存预算下均显著） |
| **13. Efficient Training on Multiple Consumer GPUs with RoundPipe** | • **突破 weight‑binding 限制**：把 GPU 当作 **无状态工作池**，采用 **Round‑robin** 调度<br>• **优先级传输调度** + **细粒度事件同步**<br>• 自动层划分算法 | - 计算阶段不再绑定固定 GPU；每个算子完成后立即交给下一个空闲 GPU；<br>- 通过优先级队列管理大张量拷贝，避免管线阻塞；<br>- 事件驱动同步代替传统 barrier，降低同步开销 | - 对 1.7B‑32B 模型在 8×RTX 4090 上提速 **1.48‑2.16×**（相较于最新 PP 实现）<br>- 成功在单服务器上 **LoRA‑fine‑tune Qwen3‑235B**（31K 序列） |
| **整体对比** | - **1** 强调 **子层切片 + CPU‑offload**，针对 **混合稠密/稀疏（MoE）** LLM 与 VLM；<br>- **4** 专注 **KV‑Cache 大小**，引入 **NVMe‑direct**，把显存压力转移到 SSD；<br>- **13** 解决 **pipeline weight‑binding**，通过 **无状态 worker pool** 提高消费级 GPU 群的吞吐。 | - **1** 与 **4** 都采用 **CPU‑GPU 协同** 与 **显存感知调度**，但 **1** 侧重 **模型切片**，**4** 侧重 **缓存存储路径**。<br>- **13** 进一步抽象 **GPU 为资源池**，并在 **高吞吐** 场景下实现 **几乎零气泡**。 | - 所有方案均实现 **TTFT / TPS** 或 **吞吐** 的两位数提升，说明 **显存感知的细粒度调度** 已成为边缘 LLM 推理的关键技术路径。 |

### 2.3 科普解释
- **显存**可以想象成电脑桌面的工作台面积；大模型像一套大型工具箱，放不下时就需要把一部分工具搬到 **CPU**（旁边的抽屉）或 **SSD**（仓库）临时存放。  
- **KV‑Cache** 就是模型在推理时记住“上下文”的笔记本，它会随对话变长而变厚。**DUAL‑BLADE** 把笔记本的部分页直接写到固态硬盘的连续地址上，省去来回搬动的时间。  
- **RoundPipe** 的“无状态 worker pool”相当于把多台厨房的厨师（GPU）视作可随时调用的 **临时工**，把菜谱（模型层）交给最近空闲的厨师做，避免某位厨师一直忙碌导致整条流水线卡住。

---

## 3. LLM 训练的自适应系统与自动化代码生成

### 3.1 共性需求
- **训练过程的调度维度激增**：全局 **batch size**、**微批 size**、**3D 并行（数据/模型/流水线）**、以及 **模型微调参数（LoRA、adapter）** 都会相互影响。  
- **数据隐私与异构算力**：在联邦场景下，各客户端硬件与本地数据分布差异极大。  
- **手动调参成本高**：传统做法需要域专家逐一遍历组合，难以适配实时变化的硬件负载。  

### 3.2 代表性工作

| 论文 | 创新点 | 方法细节 | 实验与效果 |
|------|--------|----------|------------|
| **2. SplitFT: An Adaptive Federated Split Learning System For LLMs Fine‑Tuning** | • **自适应 cut‑layer**：不同客户端可动态决定模型切分层；<br>• **LoRA‑rank 削减** 在 cut‑layer 上减小通信量；<br>• **长度‑based Dirichlet** 数据划分策略 | - 每个客户端在本地评估计算资源、模型性能，选取最优 cut‑layer；<br>- 在 cut‑layer 前后分别执行 **forward** 与 **backward**，仅在该层传递 LoRA 参数；<br>- 通过 Dirichlet 分布把训练语料按长度分配给客户端，实现 **数据异构** 模拟 | - 在 **GPT‑NeoX‑2.7B** 与 **Llama‑2‑7B** 等基准上，Fine‑tuning 时间比最先进的联邦方法快 **≈20‑30 %**，同时保持 **BLEU / ROUGE** 等指标不下降。 |
| **7. FACT: Compositional Kernel Synthesis with a Three‑Stage Agentic Workflow** | • **Agent‑driven图模式发现**：从 Traced PyTorch Graph 中抽取可复用子图；<br>• **CUTLASS C++** 自动生成、验证、Auto‑tune；<br>• **动态模式注册表** 支持跨模型复用 | - 第一步 **Pattern Discovery**：LLM‑agent（LLM + 检索）匹配图中子结构到已知优化规则；<br>- 第二步 **Pattern Realization**：为每条规则生成对应 CUTLASS kernel，使用 **cuBLAS‑like** 接口评估正确性；<br>- 第三步 **Pattern Composition**：把多个 kernel 按依赖关系拼接成完整模块并交给 **Inductor/TensorRT** 做最后调度 | - 在 **MiniGPT** Transformer Block 上相较于 PyTorch Eager 提速 **2.03×**（A100）<br>- 在 **Llama 3 8B** 上比 PyTorch Inductor 提升 **1.41×**，在 H100 上最高 **1.80×** |
| **8. COPUS: Co‑adaptive Parallelism and Batch Size Selection in Large Language Model Training** | • **Goodput**（吞吐 × 统计效率）作为统一度量；<br>• **在线噪声尺度估计** 结合 **3D 并行**；<br>• **并行策略 + batch size 动态切换** | - 在训练初期，通过 **梯度噪声尺度** 估计模型对 batch size 的灵敏度，实时调整 **global batch**；<br>- 对每种 **3D 并行** 配置（DP/TP/PP）评估 **throughput** 并挑选 **Goodput‑max** 的组合；<br>- 支持 **无缝 re‑configuration**（权重迁移、梯度同步） | - 在 3‑4 节点的 **8×H100 / 8×MI210** 集群上，针对 **3B‑32B** LLM 预训练，实现 **时间‑收敛提升 3.9‑8.0 %**（峰值 11.1 %），系统重配代价低于 2 % 总训练时间。 |

### 3.3 关键差异与相互补充

| 项目 | 目标场景 | 最主要的“自适应”点 |
|------|----------|-------------------|
| **SplitFT** | **联邦微调**（资源/数据异构） | **cut‑layer 动
