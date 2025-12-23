# 2025-12-23 · cs.AR · Part 1/1

> 论文数：5 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑12‑23 cs.AR 当日研究动态报告**  
（共 5 篇论文，涵盖硬件‑AI、稀疏注意力加速、超大规模渲染、嵌入式仪器以及 LLM‑硬件设计基准）  

---

## Ⅰ. 当日热点方向概览  

| 方向 | 关键技术趋势 | 代表性论文 |
|------|----------------|------------|
| **事件相机与原位计算（In‑Sensor Computing）** | 采用 3 D Stack 结构把感光、存储、运算三者紧耦合，实现时间信息的模拟归一；利用 DRAM 泄漏特性与自定义 MOMCAP、LL switch 大幅降低功耗与面积。 | ① 3D Stack In‑Sensor‑Computing (3DS‑ISC) |
| **大模型稀疏注意力硬件加速** | 跨阶段（cross‑stage）稀疏预测 + 统一 tiling，使用仅加法的 log‑domain 零前缀预测与分布式排序，实现对超长序列的低能耗加速。 | ② Designing Spatial Architectures for Sparse Attention (STAR) |
| **城市级 3D Gaussian Splatting 与 VR 渲染** | 通过在云端完成 LoD（Level‑of‑Detail）搜索后只传输中间结果，结合时间感知 LoD 与立体光栅化（stereo rasterization），把带宽需求从“视频流”级别压缩至极低。 | ③ Nebula |
| **低成本嵌入式测量仪** | 基于通用 MCU (NUC‑140) 加自制 daughter board，复刻传统示波器 90% 功能，证明嵌入式平台足以承担高端调试任务。 | ④ Composing Mini Oscilloscope on Embedded Systems |
| **LLM 生成硬件描述语言（RTL）评测基准** | 采用真实 Tiny Tapeout 设计，去除重复与数据泄露，构建 **Living Benchmark**（随项目持续更新），为 LLM 在硬件设计中的能力提供可靠、可重复的测评。 | ⑤ NotSoTiny |

> **总体趋势**：从“算力‑在‑云”向“算力‑在‑硬件/感知前端”转移；硬件‑软件协同设计（跨层次、跨阶段）成为突破瓶颈的关键；同时，围绕 LLM 的硬件设计工具链正通过严格基准逐步走向工业化。

---

## Ⅱ. 代表性工作详述  

### 1) 3D Stack In‑Sensor‑Computing (3DS‑ISC)  
- **核心贡献**  
  - 提出 **3D Stack** 结构，将 **传感层 → DRAM 记忆层 → 模拟计算层** 同时堆叠，实现“感知‑存储‑计算一体化”。  
  - 引入 **指数衰减归一（exponential decay）** 方式实时生成 **time‑surface**，在保持时间序列信息的前提下显著压缩硬件资源。  
  - 利用 **DRAM 泄漏特性** 直接完成时间戳归一，无需额外数字计数器；自研 **MOMCAP**（Interdigitated Metal‑Oxide‑Metal 电容）存储电荷，配合 **LL Switch** 延长存储时长。  
- **实验场景**  
  - **去噪**：在真实 CV 任务中使用 **Spatial‑Temporal Correlation Filter (STCF)** 对噪声进行抑制。  
  - **分类**：把构建的 time‑surface 作为 GoogleNet 输入，在 **N‑MNIST (99%)、N‑Caltech101 (85%)、CIFAR10‑DVS (78%)、DVS128 Gesture (97%)** 上取得与高精度数字实现相当的准确率。  
  - **重建**：在 **DAVIS240C** 数据集上完成图像重建，平均 **SSIM = 0.62**，领先三种对比方法。  
- **硬件效益**（相对于 2D 方案）  
  - 面积缩小 **1.9×**、功耗下降 **69×**、延迟降低 **2.2×**。  
  - 与基于 **16‑bit SRAM** 的时间戳存储方案相比，功耗进一步降低 **三量级**（≈1000×）。  
- **意义解读（科普）**：传统相机先把每帧完整捕获再送往处理器，“感知‑计算”分离导致大量冗余数据和延迟。3DS‑ISC 把最原始的时间信息直接在感光芯片内部转化为可直接用于神经网络的特征图，极大降低了数据搬运成本，使得实时、低功耗的事件相机在移动机器人或可穿戴装置上更具实用性。

---

### 2) Designing Spatial Architectures for Sparse Attention: STAR Accelerator via Cross‑Stage Tiling  
- **核心贡献**  
  - **跨阶段稀疏预测**：基于 **leading‑zero** 计数的 **log‑domain 加法**（无乘法）实现极低开销的稀疏掩码预测。  
  - **分布式排序 + Sorted Updating FlashAttention**：在每一层内部先对非零位置排序，再在更新阶段仅对已排序的子集做 FlashAttention，避免了传统 FlashAttention 中的随机访问。  
  - **Coordinated Tiling**：通过统一的 tiling 策略让 **计算阶段** 与 **存储阶段** 共享同一块工作集，实现细粒度的跨阶段协同，显著提升内存利用率。  
  - **硬件实现**：专属 **STAR 加速器**（空间式多核阵列），在多核调度、数据流优化上进一步放大算法收益。  
- **性能成果**  
  - 对比 **NVIDIA A100**：**9.2×** 推理加速、**71.2×** 能耗降低。  
  - 相比现有最先进稀疏加速器：**16.1×** 能耗、**27.1×** 面积优势。  
  - 在 **Spatial‑STAR**（多核扩展）上实现 **20.1×** 吞吐提升，尤其在 **超长序列（> 10⁴ tokens）** 的推理任务中表现突出。  
- **意义解读**：大模型的自注意力机制本质上是 O(N²) 的计算瓶颈。STAR 把“稀疏性”从单层局部优化提升到 **全流程（预测‑排序‑计算‑更新）** 的全局协同，使得在资源受限的边缘设备上也能跑上百倍长的文本或代码序列。

---

### 3) Nebula: Enable City‑Scale 3D Gaussian Splatting in Virtual Reality via Collaborative Rendering and Accelerated Stereo Rasterization  
- **核心贡献**  
  - **云端 LoD 搜索 + 中间结果流**：在云端先完成 **Level‑of‑Detail**（LoD）筛选，输出仅包含选中高斯体的 **参数块**，而不传输完整的 3DGS 网格或视频帧。  
  - **Temporal‑aware LoD**：利用前后帧的运动相似性，跨帧共享 LoD 结果，减少不必要的内存访问和重复计算。  
  - **Stereo Rasterization（共享计算）**：在客户端实现 **双眼共用大部分光栅化步骤**（仅在视差相关的片元阶段分叉），在不牺牲位精度的前提下将立体渲染成本降至约 **1/2**。  
- **系统效益**  
  - **带宽压缩**：比传统 **lossy video streaming** 降低 **1925%**（约 20 倍） 的数据传输量。  
  - **Motion‑to‑Photon 延迟**：整体提升 **2.7×**，对 VR 交互体验极为关键。  
- **实验验证**：在真实城市级 3DGS 场景（数十亿 Gaussian）上实现流畅的 VR 交互，且视觉质量在位级误差范围内保持一致。  
- **意义解读**：3D Gaussian Splatting 以极高的渲染质量取代传统多边形网格，但其数据量庞大不适合直接流向终端设备。Nebula 通过“先算后传、只传必要信息”的协作模型，实现 **云‑端渲染 + 边缘轻量化** 的新范式，为未来“云游戏+VR”提供可行路径。

---

### 4) Composing Mini Oscilloscope on Embedded Systems  
- **核心贡献**  
  - 在 **Nuvoton NUC‑140** 开发板上构建 **Mini Oscilloscope**，通过自制 **daughter board** 集成 **两路 BNC 接口、9键键盘、校准信号源**。  
  - 软件层面实现 **自动触发、边沿触发、单次采样**，并提供 **垂直/水平缩放**、**探头校准**等 90% 父机功能。  
- **实验结果**  
  - 实测波形在 1 MS/s 采样率下清晰可见，误差在 ±2% 范围，满足常规电子实验室的调试需求。  
- **意义解读**：传统示波器价格高且体积大。该工作表明 **低成本 MCU + 简单外设** 已足以支撑大多数教学与原型调试任务，促进嵌入式硬件实验的普及化。

---

### 5) NotSoTiny: A Large, Living Benchmark for RTL Code Generation  
- **核心贡献**  
  - **规模化**：基于 **Tiny Tapeout** 社区的数百个真实硬件设计，构建 **数千条 RTL 生成任务**（结构复杂、上下文相关）。  
  - **去重与验证**：自动过滤重复设计，使用 **形式化等价检查 + 回归仿真** 确保生成代码的功能正确性。  
  - **持续更新（Living）**：同步 Tiny Tapeout 的发布周期，定期注入新设计，防止数据泄露、保持基准的时效性。  
- **评测发现**  
  - 相比过去的 **TinyBench / RTL‑Synthesis‑Challenge**，NotSoTiny 的任务难度提升 **约 1.8×**（错误率更高、验证覆盖更广）。  
  - 主流 LLM（如 **GPT‑4o、Claude‑3**）在此基准上仍难突破 **70%** 以上的功能正确率，体现当前生成式硬件设计的局限。  
- **意义解读**：随着 LLM 开始渗透硬件设计领域，缺乏真实、规模化且防污染的评测平台会导致“跑分”失真。NotSoTiny 为 **LLM‑硬件协同设计** 提供了可信的进步标尺，也为后续模型改进指明了方向（如提升结构感知、上下文保持能力）。

---

## III. 新颖方法与技术细节  

| 论文 | 关键创新点 | 关键技术细节（略述） |
|------|-----------|-------------------|
| **3DS‑ISC** | ① **指数衰减归一** ② **DRAM 泄漏做时间戳** ③ **MOMCAP + LL Switch** | - 时间表面形成时，像素信号通过 **RC** 衰减电路实现指数衰减；利用 DRAM 位线的 **自然泄漏** 直接映射为时间戳的归一值，省去数字计数器。<br>- **MOMCAP** 为高密度金属氧化物电容，可在 3 D 堆叠中占用极小硅片面积；**LL Switch** 通过低泄漏晶体管延长电荷保持时间，确保长时间窗口内的精确归一。 |
| **STAR** | ① **Leading‑Zero‑Based Sparsity Prediction**（仅加法） ② **Sorted Updating FlashAttention** ③ **Cross‑Stage Tiling** | - 将张量的稀疏掩码映射到 **log2** 表示，利用 **leading‑zero计数（LZC）** 直接得到稀疏度估计，避免乘法和复杂除法。<br>- 对每个 attention block 先对非零 token 进行 **分块排序**，随后在 FlashAttention 的更新阶段只遍历已排序子集，实现 **O(k log k)**（k 为非零数）访问模式。<br>- 所有层共享统一的 **tile 大小/布局**，在硬件上实现 **store‑forward** 网络，使得前一层的稀疏预测直接驱动后续层的计算调度。 |
| **Nebula** | ① **云端 LoD 搜索后传递中间结果** ② **Temporal‑aware LoD** ③ **共享立体光栅化** | - 云端对整个 3DGS 场景执行 **k‑nearest Gaussian selection + LoD 级别判定**，只将 **Gaussian 参数**（位置、协方差、颜色）送至客户端。<br>- 通过 **帧间运动向量**（Optical Flow）对 LoD 结果进行时间平滑，减少同一 Gaussian 在相邻帧的重复发送。<br>- 客户端的 **stereo rasterizer** 将左、右眼的视图投影在同一光栅化管线中处理；仅在像素层面根据 **视差差异** 进行轻量级遮蔽，保持 **bit‑accurate** 颜色输出。 |
| **Mini Oscilloscope** | ① **全功能 90% 复现** ② **基于 NUC‑140 的硬件协同板** | - daughter board 使用 **低功耗 AD‑采样器 (12‑bit, 2 MS/s)**，配合 **硬件触发比较器** 实现自动/边沿触发。<br>- 通过 **SPI** 将采样数据实时推送至 NUC‑140 的 LCD 控制器，软件层负责 **FFT、测量标记** 等功能。 |
| **NotSoTiny** | ① **Living Benchmark**（随 Tiny Tapeout 更新） ② **自动化去重 & 验证流水线** | - 从 Tiny Tapeout 公开仓库抓取 Verilog/RTL，使用 **AST 对比** 去除相似设计；利用 **Yosys + SymbiYosys** 完成功能等价检查。<br>- 每次新增设计后自动生成 **Prompt‑Template**（包含设计说明、约束、I/O 列表），供 LLM
