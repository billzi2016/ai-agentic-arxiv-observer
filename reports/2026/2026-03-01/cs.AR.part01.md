# 2026-03-01 · cs.AR · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑01 cs.AR 研究动态报告**  
（共 8 篇论文，全部取自 arXiv 当天的 cs.AR 类目）

---

## 一、引言 —— 当日研究的宏观走向

1. **功耗‑性能‑容量三位一体的系统优化**  
   - CGRA 编译器、边缘 FPGA 加速器、GPU‑Flash 混合平台等，都在探索**“在严格功耗或容量上限下仍能保持高性能”**的设计空间。  
2. **近存计算（Near‑Memory / Near‑Storage）成为突破瓶颈的关键**  
   - 将计算单元搬到 DRAM、NAND 或 DIMM‑NDP 旁边，显著降低跨层总线带宽需求。  
3. **模型多样化驱动硬件专用化**  
   - 从传统的卷积/MLP 到 **Mixture‑of‑Experts (MoE)**、**Kolmogorov‑Arnold Networks (KAN)**、**3D Gaussian Splatting (3DGS)**，硬件架构正快速适配新兴网络结构。  
4. **自动化设计空间探索（Design Space Exploration，DSE）与学习驱动调度的成熟**  
   - 通过元学习或特征‑驱动的算法选型，提升 HLS/DSE 的样本效率，减少手工调参成本。  

总体来看，**“功耗感知 + 近存协同 + 模型感知”**已成为 2026 年架构研究的三大热点。

---

## 二、热点方向与代表性工作

| 方向 | 代表论文（标题） | 核心贡献概括 |
|------|----------------|----------------|
| **1. 功耗感知编译/硬件实现** | Capstone: Power‑Capped Pipelining for CGRA Compilers | 在 CGRA 编译流中嵌入快速功耗模型，依据用户给定的功率上限自动挑选满足约束的位流，保持最优频率。 |
| | SHIELD8‑UAV: Sequential 8‑bit Hardware Implementation … | 基于层级敏感量化、结构化通道裁剪实现 8‑bit 1D‑CNN，加速 UAV 声学检测，功耗 < 1 W，且不依赖大规模并行。 |
| | FLICKER: A Fine‑Grained Contribution‑Aware Accelerator … | 通过像素‑层次高斯点贡献检测与混合精度算子，实现 3DGS 渲染的细粒度跳过，显著降低算力与能耗。 |
| | HAVEN: High‑Bandwidth Flash Augmented Vector Engine … | 将高带宽 3D‑NAND（HBF）与 GPU 结合，使 IVF‑PQ 在全精度向量上完成重排，提升 20× 吞吐、40× 低延迟。 |
| **2. 近存/近存储加速** | Accelerating Multi‑Scale Deformable Attention Using Near‑Memory‑Processing Architecture (DANMP) | 不均匀 NMP 布局 + “Clustering‑and‑Packing (CAP)” 软件策略，实现 MSDAttn 在 NMP 上 97× 速度提升、208× 能耗下降。 |
| | TriMoE: Augmenting GPU with AMX‑Enabled CPU and DIMM‑NDP … | 将 AMX‑CPU、GPU 与 DIMM‑NDP 三级协同，依据专家热度动态调度，实现 MoE 推理最高 2.83× 加速。 |
| **3. 自动化 DSE 与算法选型** | SoberDSE: Sample‑Efficient Design Space Exploration via Learning‑Based Algorithm Selection | 用元学习预测最适合的 DSE 算法，针对小样本场景提升 35.57% 预测准确率，整体加速 4‑5.7×。 |
| **4. 多模型专用加速器** | VIKIN: A Reconfigurable Accelerator for KANs and MLPs … | 统一硬件支撑 KAN 与 MLP，提供两阶段稀疏化 + 流水线/并行模式，在 KAN 上实现 1.25‑1.28× 加速，能效比 GPU 提升 4.87×。 |

> **交叉点说明**  
> - **Capstone** 与 **SoberDSE** 都在编译层面加入“智能感知”（功率模型 vs. 算法特征），体现了 **“编译器即智能调度器”** 的趋势。  
> - **DANMP**、**TriMoE** 与 **HAVEN** 均围绕 **“把计算搬到更靠近数据的地方”** 进行系统级 co‑design，只是目标数据（视觉特征、专家参数、向量库）不同。  

---

## 三、逐篇深度解析（按论文序号）

### 1. Capstone  
- **背景**：现代 CGRA 编译器（如 Cascade）在后布局（post‑PnR）阶段通过 **激进流水线** 提升频率，却导致功耗单调上升，常超出系统硬件的 **硬功率上限**。  
- **方法**：  
  1. **编译驻留功耗模型**：在每一次迭代的后‑PnR 循环中，快速估算当前位流的平均功耗。  
  2. **用户可调控制器**：接受 “Power‑Cap” 参数，筛选出 **满足上限且频率最高** 的若干位流。  
  3. **离线预测 + 在线选择**：在编译阶段即完成功耗‑频率权衡，避免后期硬件调优。  
- **实验**：在多种稠密与稀疏基准（矩阵乘、卷积、图遍历）上，Capstone **始终满足功率上限**，且 **性能下降 ≤ 5%**（相较于无功率约束的最优频率）。  
- **意义**：首次在 CGRA 编译流中把 **功率约束** 嵌入自动化的 **位流搜索**，为功率受限的边缘加速器提供可预测的性能保障。

### 2. DANMP  
- **挑战**：MSDAttn（多尺度可变形注意力）在 GPU 上受 **随机采样导致的非结构化内存访问** 制约；传统 NMP 方案在 **PE 负载均衡** 与 **数据复用** 上不匹配。  
- **硬件创新**：  
  - **非均匀 NMP 集成**：只在热点（hot entries）所在的存储银行部署 PE，其他银行仅做批量（group）处理，显著降低 **跨银行传输**。  
- **软件创新**：  
  - **Clustering‑and‑Packing (CAP)**：先对查询向量进行聚类，使同一批次的查询在空间上更接近，从而提升 **时间局部性**，增强数据复用。  
  - **定制指令 + 主机‑NMP 协同编程模型**，实现流水线化的数据流。  
- **结果**：在 **对象检测** 推理工作负载上，整机实现 **97.43×** 比 NVIDIA A6000 GPU 快，能耗提升 **208.47×**。  

### 3. SoberDSE  
- **问题**：HLS 设计空间庞大，已有 DSE 算法（遗传、强化学习、贝叶斯优化等）在不同基准上表现极不一致，无法单一占优。  
- **方案**：  
  - **特征提取**：从 HLS 输入代码、资源约束、目标函数等抽取 **benchmark 特征**。  
  - **学习‑基算法选择器**：使用 **元学习**（meta‑learning）模型预测在当前特征下最有可能取得 **Pareto‑优** 解的 DSE 算法。  
- **实验**：在多个公开 HLS 基准上，SoberDSE 相比最强的 **启发式 DSE** 提升 **最高 5.7×**，相对 **学习型 DSE** 提升 **最高 4.2×**；在仅有 **少量样本**（< 30）时，预测准确率提升 **35.57%**。  

### 4. TriMoE  
- **场景**：大规模 **Mixture‑of‑Experts (MoE)** 模型在推理时，**热专家（hot）**、**温专家（warm）**、**冷专家（cold）** 的存取特性差异大。仅靠 GPU‑CPU 或 GPU‑NDP 单一方案难以兼顾全部。  
- **体系结构**：  
  1. **GPU**：负责热专家的高速矩阵运算（算力密集）。  
  2. **AMX‑enabled CPU**（Intel AMX）：针对 **warm** 专家提供 **矩阵加速指令**，弥补 GPU‑I/O 延迟。  
  3. **DIMM‑NDP**：将 **cold** 专家放在 **近存** 的 NDP 芯片上，利用其高吞吐的 **内存计算**。  
- **调度策略**：**瓶颈感知的专家调度**（bottleneck‑aware scheduling）先预测每类专家的计算/传输瓶颈，再动态 **重排/再平衡** 任务分配。  
- **效果**：在 **GPT‑MoE** 推理基准上，TriMoE 相比最新的 **GPU‑CPU‑offload** 或 **GPU‑NDP** 方案 **最高 2.83×** 加速。  

### 5. SHIELD8‑UAV  
- **目标**：在边缘 **UAV** 上实现 **实时、低功耗** 的声学检测与跟踪。  
- **硬件**：采用 **顺序执行**（sequential）而非传统的 **大规模并行** PE，利用 **共享多精度 datapath**。  
- **量化与剪枝**：  
  - **层敏感量化框架** 支持 **FP32、BF16、INT8、FXP8** 四种模式，保持 **8‑bit** 仍有 **< 2.5%** 精度损失。  
  - **结构化通道剪枝** 把特征维度从 **35,072→8,704**（削减 75%），大幅降低密集层循环次数。  
- **实现**：在 **Pynq‑Z2 FPGA** 上耗电 **0.94 W**、端到端延迟 **116 ms**，相较于同类 **QuantMAC / LPRE** 方案分别降低 **37.8% / 49.6%** 延迟；ASIC 估计在 **UMC 40 nm** 可达 **1.56 GHz**，功耗 **1.65 W**。  

### 6. FLICKER  
- **背景**：3DGS（3D Gaussian Splatting）渲染在 AR/VR 中已成为 **高质量、低延迟** 的代替光线追踪方案，但要处理 **数十亿** 高维高斯点，导致大量 **不贡献（non‑contributing）** 点仍被计算。  
- **硬件‑软件协同**：  
  - **自适应领像素（adaptive leader pixels）** 与 **像素‑矩形分组** 共同决定哪些像素需要完成 **高斯点贡献检测**。  
  - **层次高斯测试**：先在粗粒度上剔除明显不贡献点，再在细粒度上进行精确检测，保证 **像素级** 的跳过率。  
  - **混合精度架构**：对贡献概率高的点使用 **FP16/FP32**，对低概率的点使用 **INT8**，最大化算力利用率。  
- **性能**：相较于最强的 3DGS 加速器提升 **1.5×** 速度、**2.6×** 能效，面积缩减 **14%**；对标 **Edge GPU** 则实现 **19.8×** 加速、**26.7×** 能效提升。  

### 7. VIKIN  
- **问题**：边缘设备的 **MLP** 推理受 **内存访问瓶颈** 限制；而 **KAN**（Kolmogorov‑Arnold Network）虽在参数效率上更佳，却缺乏专用硬件支撑。  
- **统一加速器**：  
  - **可重构数据流**：同一硬件在 **流水线模式** 下运行 KAN，在 **并行模式** 下运行 MLP。  
  - **两阶段稀疏化**：① **结构化稀疏**（kernel‑level），② **细粒度稀疏**（activation‑level），在两个层次上削减算子量。  
- **实验**：在真实数据集上，用 KAN 替代 MLP 可获得 **1.28×** 加速且 **精度下降仅 19.58%**；面对 **3.29×** 计算量的高精度 KAN，VIKIN 只产生 **1.24×** 延迟增幅。与同类 **edge GPU** 相比，速度提升 **1.25×**，能效提升 **4.87×**。  

### 8. HAVEN  
- **动机**：RAG（Retrieval‑Augmented Generation）在大模型推理时需对 **十亿级向量库** 进行 **IVF‑PQ** 检索并 **全精度重排**（reranking），但 GPU 只能在 HBM/SSD 与 PCIe 之间搬运数据，导致严重 **带宽/延迟瓶颈**。  
- **架构创新**：  
  - **High‑Bandwidth Flash (HBF)**：一种 **3D‑NAND** 叠层存储，具 **TB** 级容量与 **数百 GB/s** 读取带宽，直接 **on‑package** 与 GPU HBM 相连。  
  - **Near‑Storage Search Unit**：在 HBF 上实现 **IVF‑PQ** 的**倒排表**与 **向量聚类** 计算，避免了 PCIe/DDR 迁移。  
- **建模与评估**：通过对 **3D NAND 子阵列**、**功率受限带宽** 与 **端到端 IVF‑PQ 流水线** 的详细硬件模型，预测在 **十亿规模** 数据集上 **reranking 吞吐提升至 20×**，**延迟降低至 1/40**。  
- **意义**：演示了 **存储‑侧算子**（computing‑in‑memory）在 **大模型检索** 场景的实际价值，为未来 **memory‑centric AI** 提供了可落地的路径。

---

## 四、创新
