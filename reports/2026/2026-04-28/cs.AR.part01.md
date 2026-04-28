# 2026-04-28 · cs.AR · Part 1/1

> 论文数：12 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑04‑28 cs.AR 研究动态报告  

## 一、概览  
本日提交的 12 篇论文几乎全部围绕 **大规模模型（LLM）推理、存算融合（Compute‑in‑Memory / In‑Storage Computing）以及硬件‑软件协同优化**，并且在 **量化、异构架构、任务级调度、以及新兴的量子错误解码** 等方向展开。整体趋势可归纳为：

1. **存算融合加速**：利用 NAND/Flash、3D‑NAND、内存交叉阵列或专用 CIM 单元，把矩阵乘法等算子搬到存储/存算层，显著降低数据搬运带宽；  
2. **极端低位宽量化（ternary / multi‑state）**：通过 1.58‑bit、N‑ary、4‑state MTJ 等技术，削减存储占用并配合 LUT 或跨阵列映射，获得面积/能耗的大幅下降；  
3. **任务级异构调度**：在单 NPU‑PIM、FPGA、或多‑chiplet 系统中实现 **异步、并行的 Draft‑Verification**、**Attention‑aware 调度** 等，以提升流水线利用率；  
4. **使用机器学习辅助 CAD**：将 LLM/LLM‑derived Reward Model（RL‑placement）以及 RAG‑增强的启发式综合（RKHS）引入硬件设计流程，降低专家经验门槛；  
5. **面向边缘/太空的极端功耗约束**：ULP FPGA、低功耗 SRAM/FPGA、以及 3D‑NAND‑Centric 方案针对移动设备和宇航员健康传感器实现了毫瓦级功耗；  
6. **量子错误解码的可扩展化**：Lottery BP 与 PolyQec 通过随机化和分层解码，大幅提升了大规模量子比特的实时纠错能力。

下面按 **研究主题** 进行详细归类，并对每篇工作给出核心贡献、技术要点、实验场景与关键数值。

---

## 二、热点方向与代表性工作  

### 1. 存算融合 (Compute‑in‑Memory / In‑Storage Computing)  

| 方向 | 代表论文 | 核心创新 | 关键实验/结果 |
|------|--------|----------|----------------|
| **LLM‑专用 CIM** | **[3] FusionCIM** | - 混合 CIM 流水线：内积‑CIM (IP‑CIM) 负责 Q‑K‑T 计算，外积‑CIM (OP‑CIM) 负责 PV 聚合。<br>- **QO‑stationary** 数据流：一次性加载 KV，避免重复读取。<br>- **Pattern‑aware online‑softmax**：依据注意力分数分布削减指数缩放开销。 | 在 LLaMA‑3 上实现 **3.86× 能耗降低**、**1.98× 加速**，系统能效 29.4 TOPS/W。 |
| **异构移动 NPU‑PIM 规格化推理** | **[4] AHASD** | - **任务级异步**：在 PIM 上并行草稿（DLM）生成，在单 NPU 上同步验证（TLM），实现 DLM‑TLM 解耦。<br>- **Entropy‑History‑Aware Drafting Control** 与 **Time‑Aware Pre‑Verification Control**：基于草稿置信度和时间窗口动态抑制低价值草稿。<br>- 在 LPDDR5‑PIM 中集成 **Attention Algorithm Units** 与 **Gated Task Scheduling Units**，实现亚微秒任务切换。 | 相较 GPU‑only 基线提升 **4.2× 吞吐**、**5.6× 能效**；相较 GPU+PIM SOTA 提升 **1.5× 吞吐**、**1.24× 能效**；硬件开销 < 3% DRAM 面积。 |
| **CIM 上的卷积映射** | **[6] TetrisG‑SDK** | - **自适应窗口 (Adaptive Windows)**：跨多宏并行映射，提升输入通道利用率，代价仅为少量空间开销。<br>- **Grouped Convolution** 融入映射，保持模型精度的同时降低循环次数。<br>- 集成已验证的 CIM 硬件仿真器，实现系统/应用层的 **延迟、面积、能耗** 估算。 | 对 CNN8、GoogLeNet‑Inception、DenseNet40 分别实现 **1.2–1.3×** 单宏加速；系统层面 **2.4×~1.3×** 延迟降低、**1.7×~1.2×** 能耗下降；EDAP 改善最高 **70%**（CNN8）。 |
| **多位态交叉阵列** | **[11] Multibit neural inference in a N‑ary crossbar architecture** | - 提出 **N‑ary (4‑state) MTJ** 交叉阵列仿真框架，支持 **4×4** 阵列的模拟运行。<br>- 通过 **PCA** 降维提升精度；系统性分析 **量化误差、随机噪声、系统误差** 对 MVM 误差的贡献。<br>- 给出最优 **states‑per‑cell** 估计，使量化误差与电阻分辨率平衡。 | 在 MNIST 上实现 **94.48%** 准确率（对比软件基线 97.56%），证明 4‑state MTJ 已足够支撑中等规模网络。 |

> **科普解读**：传统 GPU 里算子需把矩阵数据搬进 DRAM，再搬回算子单元，带宽成为瓶颈。CIM/ISC 把 “乘法” 直接搬到存储阵列里完成（如电阻或磁隧道结），只需要查表或电流相加。上述工作分别在 **LLM 的注意力算子**、**卷积层**、以及 **中小规模网络** 上验证了该思路，从 **功耗 10‑100×**、**延迟 2‑5×** 的提升中，看到了“存算融合”正成为加速大模型的主力军。

### 2. NAND/Flash 为中心的加速体系  

| 论文 | 创新点 | 实验规模/提升 |
|------|--------|---------------|
| **[5] RecFlash** | - 基于 **NAND Flash In‑Storage Computing** 的推荐系统加速器。<br>- **频率导向的数据映射**：根据推荐任务的随机访问特性，将热点数据映射到同一页，提升内部带宽利用率。 | 在真实推荐工作负载上实现 **81%** 延迟降低、**91.9%** 能耗削减（相对已有 NAND‑ISC 方案）。 |
| **[7] NVLLM** | - **3D‑NAND‑Centric** 架构：通过 wafer‑to‑wafer 堆叠把多平面 3D NAND 与计算流水线、ECC 与缓冲区紧耦合。<br>- 将 **FFN** 完全搬到 Flash，Attention 仍在轻量 CMOS + DRAM 上执行。<br>- **页级权重访问 + OOO PE**，直接在原始 NAND 读出上做点积。<br>- KV‑cache 感知调度：上下文扩展时保持吞吐。 | 在 OPT / LLaMA（最高 30B 参数）上实现 **16.7×–37.9×** 对比 A800‑GPU out‑of‑core 推理的加速，**4.7×** 超过 SSD‑like 加速器，CMOS 区域仅占 **2.7%**。 |
| **[9] AMMA** | - **多芯片‑Memory‑Centric**：用 HBM‑PNM（Processor‑in‑Memory）立方体取代 GPU 计算 die，带宽提升约 **2×**。<br>- **两级混合并行** 与 **重排集合流**：降低 intra‑die‑to‑die 通信，提升注意力解码阶段的并行度。<br>- 设计空间探索提供每块 compute 功耗与 D2D 链路带宽的配比指南。 | 相比 NVIDIA H100，实现 **15.5×** 更低的 attention 延迟、**6.9×** 能耗下降。 |

> **科普解读**：在 Edge 场景，显存容量和带宽远不足以一次性容纳数十亿参数的 LLM。**NVLLM** 将大部分权重直接存放在 3D NAND 里，并在读出时完成乘法，几乎省掉了 DRAM‑to‑GPU 的移动；**AMMA** 同理，把注意力这一“纯内存”算子迁移到专用 memory‑chiplet，彻底让 GPU 的算力闲置。两者展示了 “把重量级模型嵌入存储” 这一思路已经从概念走向可量化的硬件实现。

### 3. 低功耗、资源极限平台  

| 论文 | 场景 | 关键技术 | 成果 |
|------|------|-----------|------|
| **[8] At the Edge of the Heart** | 机载/航天可穿戴心电特征提取 | - **ULP FPGA** (Lattice iCE40UP5K) <br>- **Quantization‑aware training** + **Systolic‑array** 加速器 | 98% 验证精度；功耗 **8.55 mW**；单次推理 **95.5 ms**；仅使用 **2,861 LUTs + 7 DSP**。 |
| **[1] Hardware Generation for 1.58‑bit LLM** | 采用 ternary 权重量化的 LLM 推理 | - 完整 **LUT‑based** 设计空间建模与开源硬件生成器。<br>- 基于 **TSMC 16 nm** 的面积/能耗解析模型。 | 通过最大化核心规模实现 **2.2×** 面积缩减；对比现有实现，可再提升 **1.2×** 面积。 |

> **科普解读**：**iCE40UP5K** 是面向超低功耗的小型 FPGA，能够在仅几毫瓦的功耗下完成心电信号的卷积特征提取，这对长期在太空舱内运行的健康监测来说是“电池寿命的革命”。另一方面， **1.58‑bit ternary** 量化把权重压到 **3‑值**（‑1、0、+1），使得乘法可以完全用 **查表 (LUT) 加法** 替代，硬件上只需极少的布线资源，显著压缩面积。

### 4. 机器学习辅助硬件设计  

| 论文 | 方法 | 目标 | 实验 |
|------|------|------|------|
| **[2] How Can Reinforcement Learning Achieve Expert-level Placement?** | 从 **专家布局** 逆向推导奖励模型（Reward Model），利用 **演示或偏好学习** 训练 RL 代理 | 让 RL‑placement 达到人类专家水平，克服仅优化 wirelength 的局限 | 只需 **单个设计示例** 即可学习，实验显示对未见电路的良好泛化。 |
| **[10] RAG‑Enhanced Kernel‑Based Heuristic Synthesis (RKHS)** | 将 **RAG（Retrieval‑Augmented Generation）** 与 **LLM** 结合，生成 **启发式内核模板**，并通过 **自我反馈循环** 迭代优化 | 自动化生成高质量的 HLS 调度/路由/布线启发式，降低专家经验门槛 | 在 **高层综合 (HLS) 的时序调度** 场景，平均调度长度缩短 **11%**，运行时仅 **1.3×** 开销。 |

> **科普解读**：传统芯片布局/综合往往依赖经验丰富的工程师手工调参，过程耗时且难以复用。**[2]** 利用已知的专家布局倒推“一种隐含的奖励函数”，让强化学习直接学会“像专家一样放置”。**[10]** 则把大型语言模型的检索与生成能力嵌入到启发式搜索中，形成“可迭代自我改进”的合成流程。

### 5. 量子错误解码的可扩展化  

| 论文 | 创新 | 目标 | 效果 |
|------|------|------|------|
| **[12] Lottery BP** | 在 Belief‑Propagation 中加入 **随机抽取（Lottery）**，并在多轮测量前使用 **Syndrome Vote** 预处理 | 提升对 **拓扑码（surface、toric、bicycle）** 的解码准确率与实时性 | 对顶层码的解码准确率提升 **2–8 个数量级**；通过 **PolyQec** 异构架构仅在局部使用 Lottery BP，整体解码延迟降低 **3–5 个数量级**（相对 BP+OSD）。 |
| **PolyQec 架构** | 局部使用 Lottery BP，全局使用 **Ordered Statistics Decoding (OSD)**；可配置不同码型与 X/Z 检查 | 兼顾 **精度** 与 **硬件可扩展性**，在 GPU 上实现 10‑100× 加速 | 与纯 GPU‑CPU 解码器相比 **1‑2 量级** 提速，且模块化的 **Syndrilla** 仿真框架可在 GPU 上 **10‑100×** 加速。 |

> **科普解读**：量子计算的容错依赖 **量子错误纠错码**，而实时纠错需要极快的解码器。传统的 **匹配**、**BP** 或 **神经网络** 解码器各有缺点。**Lottery BP** 通过在每次传播时随机挑选子图，使得错误信息更容易收敛，从而大幅提升准确率；**Syndrome Vote** 将多轮测量压缩为一次，进一步削减延迟。**PolyQec** 在硬件层面把这两种解码器分层，实现了 **可扩展、低延迟** 的量子错误修正。

---

## 三、跨论文共性与差异化亮点  

| 方向 | 共性（技术或思路） | 区别化亮点 |
|------|------------------|------------|
| **LLM 推理的存算融合** | - 均把 **矩阵乘法** 或 **注意力** 迁移至存储/存算单元；<br>- 通过 **数据复用（reuse）** 与 **算子融合** 降低带宽。 | - **FusionCIM** 引入 **IP‑CIM + OP‑CIM** 双流水线，针对 Q‑K‑T 与 PV 结构分别优化。<br>- **AHASD** 在移动 NPU‑PIM 上实现 **任务级异步**，并加入 **Entropy‑History 控制**，针对草稿长度波动进行自适应抑制。<br>- **TetrisG‑SDK** 在跨宏并行上加入 **自适应窗口** 与 **Grouped Convolution**，实现宏间负载平衡。 |
| **NAND/Flash 为中心的加速** | - 均利用 **大容量非易失存储** 直接执行算子，抑制 DRAM‑to‑GPU 迁移。 | - **RecFlash** 通过 **频率导向映射** 针对推荐系统的稀疏随机访问进行块级重排。<br>- **NVLLM** 采用 **wa
