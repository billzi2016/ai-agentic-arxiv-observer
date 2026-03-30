# 2026-03-30 · cs.AR · Part 1/1

> 论文数：6 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑30  cs.AR（计算体系结构）研究动态报告**  

---  

## Ⅰ 热点概览  

| 热点方向 | 关键技术/概念 | 代表论文（编号） |
|----------|--------------|-----------------|
| **专用硬件加速·新型器件** | Spin‑tronic 随机数生成、可调概率 TRNG、硬件 Bayesian 推断网络、Switch‑centric In‑network 加速、In‑network Quantization (INQ)、Neuromorphic FPGA（SNN + ISP） | 1、3、4 |
| **自动化硬件/系统设计** | Netlist 级别的全局优化、层次化设计空间探索、Polyhedral 循环控制压缩、开源 RTL‑to‑GDS 流程（OpenLane） | 2、5、6 |
| **AI 推理系统的网络层加速与神经形态感知** | 大语言模型（LLM）All‑Reduce 加速、低位宽 8‑bit 归约、Spiking Neural Network（SNN）在视觉检测中的实时处理 | 3、4 |

> **科普提醒**  
> *Monte Carlo*（蒙特卡罗）是一类依赖大量随机抽样的数值方法，常用于粒子输运、核反应等高精度仿真。  
> *Spiking Neural Network*（脉冲神经网络）模仿生物神经元的离散放电特性，天然适合处理事件驱动的传感器（如 DVS）。  
> *All‑Reduce* 是分布式机器学习中用于把每个节点的梯度或激活值求和（或其他聚合）的通信原语，通信开销往往是系统瓶颈。  

---  

## Ⅱ 方向一：专用硬件加速·新型器件  

### 1️⃣ 共性核心思路  
- **围绕特定计算模式（随机抽样、集合归约、事件驱动）定制硬件**，以避免通用 von Neumann 处理器面对**随机分支**和**不规则内存访问**时产生的低效。  
- **在器件层面提供高质量熵源或直接存取加速**，从而把“算法的随机性”交给硬件本身完成，显著提升吞吐、降低能耗。  

### 2️⃣ 代表性工作  

| 编号 | 论文标题 | 核心贡献 | 关键实现 | 实验/评估指标 |
|------|----------|----------|----------|----------------|
| **1** | **MCPT‑Solver: An Monte Carlo Algorithm Solver Using MTJ Devices for Particle Transport Problems** | • 首个利用 **磁隧道结 (MTJ) 自旋器件** 实现的 **True Random Number Generator (TRNG)**，输出概率可通过硬件 **Bayesian Inference Network** 调整。<br>• 针对 Monte Carlo 粒子输运问题，提供专用随机数流，显著降低分支预测失误和内存访问抖动。 | • 采用 **stochastic switching**（自旋随机翻转）产生高熵位元。<br>• 通过优化的控制逻辑与写入机制实现 **185 Mb/s** 生成速率，面积 **27.8 µm²/bit**，能耗 **8.6 pJ/bit**。<br>• 网络层的 **Bayesian inference** 通过可编程权重实现概率调节，从 0%‑100% 均匀覆盖。 | • 在标准粒子输运基准上 **均方误差 (MSE)** 为 **7.6 × 10⁻⁶**，保持数值精度。<br>• 与通用处理器比较，整体加速 **> 30×**（文中称“dramatic acceleration”。） |
| **3** | **A Switch‑Centric In‑Network Architecture for Accelerating LLM Inference in Shared‑Memory Network**（SCIN） | • 首个 **Switch‑Centric**（以交换机为中心）的网络架构，打破传统 **accelerator‑centric**（加速器中心）的 All‑Reduce 触发机制。<br>• 引入 **In‑Switch Accelerator (ISA)**，可直接访问相连加速器的内存，实现 **就地归约** 与 **低延迟广播**。<br>• 设计 **In‑Network Quantization (INQ)**，将 All‑Reduce 精度从 16‑bit 降至 **8‑bit**，几乎不损失模型精度。 | • ISA 通过 **co‑designed communication fabric** 实现零协议开销的内存访问。<br>• 采用 **multi‑FPGA prototype**（8 GPU 系统模拟），验证硬件可行性。 | • 小消息 **All‑Reduce latency** 提升 **8.7×**，大消息提升 **3.8×**。<br>• 在 LLaMA‑2 系列模型上实现 **1.74×** TTFT（Time‑to‑First‑Token）加速、**1.34×** TPOT（Tokens‑per‑Second）提升。 |
| **4** | **AceleradorSNN: A Neuromorphic Cognitive System Integrating Spiking Neural Networks and Dynamic‑Image Signal Processing on FPGA** | • 将 **Spiking Neural Networks (SNN)** 与 **Dynamic Vision Sensor (DVS)** 的异步事件流结合，构建 **Neuromorphic Processing Unit (NPU)**。<br>• 同时提供 **可重构的 Cognititve ISP** 用于传统 RGB 相机，实现 **统一的两路感知**（事件/帧）处理。 | • 在 FPGA 上实现两大 IP 核：① **SNN 背骨**（使用 **surrogate‑gradient** 训练），② **流式 ISP**（动态加载图像处理流水线）。<br>• 全部逻辑功耗、时延均在 **实时（≥30 fps）** 约束内。 | • 在公开的 **DVS‑gesture** 与 **COCO‑RGB** 基准上，检测精度接近同等 CNN‑based 系统（误差 ≤ 2%），却实现 **≥4×** 能耗下降。<br>• 资源占用约 **15%** 的 Kintex‑7 FPGA，留有足够余量供后续算法迭代。 |

### 3️⃣ 关键差异与亮点  

| 维度 | **MCPT‑Solver** | **SCIN** | **AceleradorSNN** |
|------|----------------|----------|-------------------|
| **硬件基底** | Spin‑tronic MTJ（磁性隧道结）| CMOS Switch + ISA（可编程）| FPGA（可重构） |
| **目标计算** | Monte Carlo 随机抽样（粒子输运）| All‑Reduce（LLM 分布式归约）| 事件驱动视觉检测（实时） |
| **可编程性** | 通过 Bayesian 网络调概率，硬件层面固定的 TRNG | ISA 具备指令集，可实现多种算子（如 INQ）| 通过 HDL 表达 SNN 与 ISP，灵活更换网络结构 |
| **能耗/吞吐** | 8.6 pJ/bit，185 Mb/s | 8‑bit All‑Reduce 几乎翻倍带宽，显著降低通信能耗 | FPGA 上实现 4–5× CNN 能耗优势 |
| **创新点** | **自旋随机开关 + 硬件概率推断** 是首例 | **Switch‑Centric** + **In‑Network Quantization** 打通了低精度通信瓶颈 | **SNN+ISP 融合** 兼容异步 DVS 与帧图像，首次在单一 FPGA 上实现完整感知流水线 |

---  

## Ⅲ 方向二：自动化硬件/系统设计  

### 1️⃣ 共性核心思路  
- **从硬件描述层面（Netlist / Polyhedral）自动化探索**，在 **面积‑延迟‑能耗**（PPA）多目标空间中快速收敛到近最优解。  
- **层次化、模块化的优化流程**（从体系结构到门级实现）降低人工调参成本，提高设计复用性。  
- **开源工具链与可复现的物理实现**（如 OpenLane）推动社区共建、降低进入门槛。  

### 2️⃣ 代表性工作  

| 编号 | 论文标题 | 核心贡献 | 关键实现 | 实验/评估指标 |
|------|----------|----------|----------|----------------|
| **2** | **AXON: An Automated Netlist Optimization Framework for High‑Speed Adders** | • 端到端 **Netlist‑level** 优化框架，针对加法器（adder）实现 **全局 PPA** 改进。<br>• 引入 **Hybrid Ultra‑High‑Speed Adder**，把 **Parallel‑Prefix** 与 **Ling** 结构融合，缩短关键路径。 | • **层次化搜索**：先在前缀拓扑空间进行快速遍历，再通过 **标准单元感知映射** 完成细粒度布局。<br>• 与商业综合工具对比，提供 **近 10%** 延迟提升，**12.6%** ADP（area‑delay product）改善，**32.1%** EDP（energy‑delay product）提升。 | • 在 **TSMC 28 nm** 标准单元库上，对 **Kogge‑Stone、Brent‑Kung、Han‑Carlson** 等常见加法器进行改造，均实现上述 PPA 增益。 |
| **5** | **Loop Control Management in Tightly Coupled Processor Arrays (TCPAs)** | • 从 **Polyhedral** 迭代空间构建控制条件，**压缩控制信号**（从几百到 < 15 倍）。<br>• 设计 **轻量级 Global Controller (GC)**，使用 **Bounded Evaluation Units** 评估多面体并集，实现 **零额外控制开销**。 | • 将循环体抽象为 **多维 polyhedron**，利用集合运算合并相邻迭代的控制逻辑。<br>• 只需 **单个 PE 大小** 的硬件资源即可完成所有条件判定。 | • 在 **PolyBench** 基准中，控制信号数量从 **≈300** 降至 **≈7–20**（15‑45×）。<br>• 总资源占用 < **10%** 的处理阵列面积。 |
| **6** | **Physical Design of UET‑RVMCU: A Streamlined Open‑Source RISC‑V Microcontroller** | • 将 **UETRV‑PCore**（面向应用的 RISC‑V 核心）裁剪为 **微控制器级**（pipeline 简化、去除 MMU、集成 GPIO），生成完整 **GDSII** 布局。<br>• 完全基于 **OpenLane** 开源 RTL‑to‑GDS 流程，验证 **开源芯片设计** 的可行性。 | • 减少流水线阶段（从 5‑stage 改为 3‑stage），删去 **MMU**，加入 **GPIO**、**时钟/复位** 控制等外设。<br>• 使用 **OpenLane 2023.07** 完成 **逻辑综合、时序闭合、布局布线**。 | • 芯片面积约 **12 kµm²**（约 30% 传统 RISC‑V MCU），功耗 **< 0.5 mW/MHz**（典型），可在 **0.18 µm‑65 nm** 替代工艺上直接 Tape‑out。 |

### 3️⃣ 关键差异与亮点  

| 维度 | **AXON** | **Loop Control (TCPA)** | **UET‑RVMCU** |
|------|----------|------------------------|--------------|
| **优化层级** | Netlist → 标准单元映射（结构层） | Loop 控制信号生成（微架构层） | 完全 RTL → GDSII（芯片实现层） |
| **目标对象** | 高速加法器（ASIC） | 大规模并行处理阵列（TCPA） | 开源 RISC‑V 微控制器（SoC） |
| **核心技术** | **Hybrid Prefix‑Ling** 拓扑、层次化搜索 | **Polyhedral 合并 + Bounded Eval** | **OpenLane** 全流程自动化、精简流水线 |
| **成果体现** | PPA 改善最高 **32.1%**（EDP） | 控制信号压缩 **15‑45×**，硬件占用 < 10% | 完整 GDSII，面积/功耗大幅削减，示范开源
