# 2025-11-17 · cs.AR · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑17 cs.AR（增强现实）领域每日研究动态报告  

**报告撰写原则**  
- 全部基于论文摘要，未出现的信息不做假设。  
- 专有名词、模型、数据集、硬件平台均保留英文原文。  
- 用通俗语言解释技术要点，帮助非专业读者把握核心贡献。  
- 结构化呈现：热点方向 → 代表性工作概览 → 各论文核心贡献与技术细节 → 趋势与展望。  

---

## 一、热点方向概览  

| 方向 | 关键技术关键词 | 代表性需求 |
|------|----------------|-----------|
| **LLM（大语言模型）边缘部署与高效推理** | 3D NAND Flash PIM、ternary quantization、SIMD in‑place ALU、cache‑local deformable attention、RRAM analog IMC | 解决显存容量、内存带宽和功耗瓶颈，使数十亿参数模型能够在移动端、嵌入式 CPU 或专用加速器上实时运行。 |
| **实时 3D 渲染（AR/VR）** | 3D Gaussian Splatting、reuse‑and‑update sorting、硬件加速器 | 在资源受限的移动/边缘设备上实现高分辨率、低延迟的沉浸式视觉效果。 |
| **AI‑辅助硬件设计** | LLM 自动生成 Verilog、Backtrack Tree of Thought、RTL → specification | 降低 IC 设计流程中手工编写/验证 RTL 与规格说明的成本，提高设计质量与迭代速度。 |
| **文化遗产与气候变化的跨模态预测** | 多模态气候传感、AI 天气化模型、IPCC 情景 | 将高频微气候监测与材料老化分析结合，预判古建筑、文物在不同气候情景下的劣化趋势。 |

可以看到，**“硬件‑算法协同设计”** 是当天最明确的技术潮流：从存储器本身（PIM、RRAM）到处理器内部结构（SIMD ALU 重构）、再到算子层面的调度（DOOQ、cache‑friendly）以及软件层面的自监督/自验证，均在围绕“**把算力搬进数据所在位置**”展开。

---

## 二、代表性工作概览  

| 编号 | 论文标题 | 研究目标概述（一句话） |
|------|----------|------------------------|
| **[1]** | *Dissecting and Re‑architecting 3D NAND Flash PIM Arrays for Efficient Single‑Batch Token Generation in LLMs* | 将单批次的 LLM 生成任务迁移到高密度 3D NAND Flash PIM，实现显存容量突破并保持低延迟。 |
| **[5]** | *T‑SAR: A Full‑Stack Co‑design for CPU‑Only Ternary LLM Inference via In‑Place SIMD ALU Reorganization* | 在通用 CPU SIMD 寄存器内部现场生成 LUT，消除内存查表瓶颈，实现高效三值（ternary）LLM 推理。 |
| **[6]** | *QUILL: An Algorithm‑Architecture Co‑Design for Cache‑Local Deformable Attention* | 通过距离‑基‑Out‑of‑Order Query (DOOQ) 与硬件预取循环，把稀疏的 Deformable Transformer 变成缓存友好的单通道执行。 |
| **[7]** | *NL‑DPE: An Analog In‑memory Non‑Linear Dot Product Engine for Efficient CNN and LLM Inference* | 用 RRAM + ACAM 直接在模拟域实现非线性点积和数据相关乘法，完全摆脱 ADC，极大提升能效。 |
| **[2]** | *Neo: Real‑Time On‑Device 3D Gaussian Splatting with Reuse‑and‑Update Sorting Acceleration* | 针对 3DGS 渲染的排序阶段提出重用‑更新排序，加速硬件实现，实现移动端 10× 以上吞吐提升。 |
| **[3]** | *Think with Self‑Decoupling and Self‑Verification: Automated RTL Design with Backtrack‑ToT* | 设计“思考树 (Backtrack‑Tree‑of‑Thought)”框架，使 LLM 在自动生成 Verilog 时能够自我拆解子任务并进行形式化验证。 |
| **[8]** | *Assessing Large Language Models in Generating RTL Design Specifications* | 探索提示工程对 LLM 输出 RTL 规格书的影响，提出评估指标并基准化多种开源/商用 LLM。 |
| **[4]** | *Coliseum project: Correlating climate change data with the behavior of heritage materials* | 建立多站点微气候‑材料老化的跨模态数据采集与 AI 预测模型，为文物保护提供情景预判。 |

> **共性**：① **硬件‑算法协同**（[1],[5],[6],[7]）通过重新组织存储/计算结构来匹配 LLM 的大规模矩阵运算；② **加速瓶颈定位**（[2] 聚焦排序， [6] 聚焦内存访问， [7] 聚焦 ADC）并针对性提出硬件/算法创新；③ **AI 与设计自动化融合**（[3],[8]）展示 LLM 从“生成代码”向“生成规格、验证”进化的路径。

---

## 三、论文逐篇深度解析  

### 1. 3D NAND Flash PIM 迁移 LLM 生成（论文 [1]）

- **背景**：LLM 推理需要 **数十 GB 甚至上百 GB** 的显存，传统 GPU/DRAM 受容量与成本限制。  
- **核心创新**  
  1. **硬件层面**：在 3D NAND Flash 中构建 **H‑tree 网络**，在同一 die（约 4.98 mm²）内部实现高密度存取与低延迟信号路由。  
  2. **体系结构重构**：重新设计 PIM 阵列大小，使单批次 token 生成的 **运算/存储比例** 最优。  
  3. **软件层面**：提出 **operation tiling + mapping** 策略，将 LLM 层的矩阵乘法、激活等算子映射到 PIM 单元上。  
- **实验**：在单批次生成任务上，单卡 3D NAND PIM 与 4× RTX‑4090（使用 vLLM）相比 **加速 2.4×**，仅有 **4.9%** 延迟惩罚；与 4× A100 性能相当。  
- **意义**：提供一种 **“存储即计算”** 的路径，彻底突破 DRAM 容量天花板，为大模型的 **边缘化部署** 打下硬件基础。

---

### 2. Neo：面向移动端的 3D Gaussian Splatting 加速（论文 [2]）

- **背景**：3D Gaussian Splatting（3DGS）是最新的点云‑到‑图像渲染技术，能够在 AR/VR 中提供高质量体渲染，但 **排序阶段** 需要对上百万高斯体进行深度排序，带来巨大的内存带宽压力。  
- **关键技术**  
  1. **Reuse‑and‑Update Sorting**：利用帧间高斯体的深度顺序 **时间冗余**，只对改变的部分重新排序，其余保持不变。  
  2. **专用硬件加速器**：在 ASIC 中实现 **增量排序单元** 与 **深度缓冲区**，直接在片上完成排序更新。  
- **性能**：在同等渲染质量下，相比最先进的边缘 GPU（如 Jetson）提升 **10×**，相对已有 ASIC 方案提升 **5.6×**；DRAM 访问量分别下降 **94.5%**（GPU）和 **81.3%**（ASIC）。  
- **实际价值**：让 **移动设备、AR 眼镜** 能够在 **>30 fps** 的帧率下呈现真实感十足的 3D 场景，大幅提升沉浸式交互体验的可行性。

---

### 3. VeriBToT：自解耦·自验证的 RTL 自动生成（论文 [3]）

- **问题**：现有 LLM 生成 Verilog 时常出现 **“一次性全局生成”**，缺少对复杂设计的结构化拆解，也缺少自动化的正确性验证。  
- **创新点**  
  1. **Self‑Decoupling**：在生成过程前，先让 LLM **自上而下**（Top‑down）拆解电路功能，形成子任务树。  
  2. **Self‑Verification**：每一步生成后，使用 **Design‑for‑Verification (DFV)** 思路在模型内部进行形式化检查，确保子模块满足约束。  
  3. **Backtrack Tree of Thought (Backtrack‑ToT)**：将所有生成‑验证路径记录为树形结构，若某节点不满足，可 **回溯** 并重新探索分支。  
  4. **Token 成本优化**：通过模块化、层次化的思考方式，显著降低 LLM 交互的 token 消耗。  
- **对比**：相较传统 Chain‑of‑Thought (CoT) 方法，VeriBToT 在 **代码正确率** 与 **token 经济性** 上都有显著提升（摘要未提供具体数值，但暗示改进显著）。  
- **影响**：为 **全自动化 IC 设计流水线**（从需求到 RTL 再到验证）提供了可行的 AI‑驱动框架，降低人力成本，提升设计迭代速度。

---

### 4. COLISEUM 项目：气候‑材料跨模态预测（论文 [4]）

- **目标**：将 **气候变化** 对 **历史建筑材料** 的劣化过程量化，构建可用于 **IPCC 多情景预测** 的 AI 模型。  
- **数据采集**  
  - **三站点**：斯特拉斯堡的 **Notre‑Dame** 大教堂、比布拉克遗址、维尔弗朗什‑苏米尔的 **Saint‑Pierre** 礼拜堂。  
  - **微气候传感**：温湿度、光照、风速等连续记录。  
  - **材料退化监测**：化学分析、地形测绘、科学成像（如高分辨率光谱、X‑ray CT）形成 **“退化矩阵”**，用 **天气化指数** 量化。  
- **方法论**：利用 **机器学习 / 深度学习**（具体模型未在摘要中列出）将多尺度时间序列映射到退化指数，实现 **跨时间尺度的关联**。  
- **意义**：为文物保护部门提供 **情景化、可预测** 的维护决策工具，帮助在 **气候极端化** 趋势下制定预防性修复计划。

---

### 5. T‑SAR：CPU‑Only 三值 LLM 推理（论文 [5]）

- **背景**：三值（{-1,0,+1}) 量化能把模型大小压缩至 **1/3**，但在 CPU 上实现仍受限于 **内存‑基 Lookup Table（LUT）** 的随机访问开销。  
- **技术突破**  
  1. **SIMD寄存器内部 LUT 动态生成**：将原本需要外部 DRAM 的查表过程搬到 **SIMD 寄存器文件**（in‑place），利用向量指令在寄存器内完成 **位并行查表**。  
  2. **最小硬件改动**：只在现有 SIMD 单元上加一点 **控制逻辑**，硬件改动 < 2%（面积/功耗），几乎不影响通用 CPU 功能。  
- **性能**：相较基准 CPU（未量化）在 **GEMM**（矩阵乘）延迟提升 **5.6‑24.5×**，在 **GEMV**（矩阵向量）吞吐提升 **1.1‑86.2×**；功耗与面积仅分别提升 **3.2% / 1.4%**。与 **NVIDIA Jetson AGX Orin** 比，能效提升 **2.5‑4.9×**。  
- **价值**：实现 **“边缘 CPU 即可运行大模型”** 的愿景，为移动终端、无人机、工业控制等 **无 GPU** 环境提供可行的 LLM 推理方案。

---

### 6. QUILL：缓存‑友好的 Deformable Attention 加速器（论文 [6]）

- **问题**：Deformable Transformer 中的 **MSDeformAttn** 采用稀疏采样，导致 **不规则内存访问** 与 **低算力利用率**，很难在 GPU/CPU 上高效执行。  
- **核心设计**  
  1. **Distance‑based Out‑of‑Order Query (DOOQ)**：先根据空间距离对查询点排序，使得随后访问的特征块在 **缓存行** 中相邻，提升预取命中率。  
  2. **Schedule‑aware Prefetch Loop**：在查询排序后，提前将相邻区域 **预取** 到专用缓冲区，实现 **计算‑内存重叠**。  
  3. **融合 MSDeformAttn 引擎**：在一次硬件流水线中完成 **插值、Softmax、聚合、投影 (W’’_m)**，避免中间结果写回 DRAM。  
  4. **混合精度 + 小张量上片上**：对稀疏张量使用 **低位宽**，对密集层仍交给集成的 **GEMM** 单元。  
- **效果**：吞吐提升 **最高 7.29×**，能耗降低 **47.3×**（相对 RTX 4090）；相较前代 Deformable‑Transformer 加速器，吞吐提升 **3.26‑9.82×**，能效提升 **2.01‑6.07×**；在 **AP**（Average Precision）下降不超过 **0.9**。  
- **意义**：展示了 **“把稀疏算子映射为局部化工作流”** 的通用思路，可推广至其他稀疏注意力或图神经网络。

---

### 7. NL‑DPE：模拟非线性点积引擎（论文 [7]）

- **现状**：传统 RRAM‑IMC 只能做 **线性矩阵乘**，对 LLM 中的 **激活函数、层归一化、数据依赖乘法**（如 gated‑linear‑unit）无能
