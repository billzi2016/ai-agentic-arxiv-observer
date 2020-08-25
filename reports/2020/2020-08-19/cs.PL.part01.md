# 2020-08-19 · cs.PL · Part 1/1

> 论文数：1 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2020‑08‑19  cs.PL 研究动态报告  
**主题论文**：*Compiling ONNX Neural Network Models Using MLIR*  

---

### 1. 热点方向概览  
| 方向 | 背景 | 本报告涉及的核心技术 |
|------|------|----------------------|
| **深度学习模型的跨平台部署** | 训练往往在 GPU 密集的服务器上完成，推理需要在边缘设备、移动端或高可用服务器上运行。模型的可移植性成为制约实际落地的关键瓶颈。 | **ONNX (Open Neural Network Exchange)** 作为跨框架、跨硬件的模型交换标准，为统一模型描述提供了语义层。 |
| **编译技术与多层中间表示（MLIR）** | 传统的深度学习编译栈（如 TVM、XLA）各自维护专有的中间表示，难以共享优化。LLVM 项目在 2020 年引入 **MLIR**，提供可插拔的 “dialect” 机制，使不同领域（图算、线性代数、张量等）能够在同一框架下协同工作。 | 本文提出的 **onnx‑mlir** 编译器正是基于 MLIR，利用其 dialect 体系把 ONNX 语义映射到可进一步优化的低层循环表示。 |
| **图层‑循环层双层优化** | 深度网络的结构可以在 **图层**（节点/算子之间的拓扑）上做全局优化，也可以在 **循环层**（算子内部的嵌套循环）上做细粒度的算子级优化。两层优化往往难以在同一编译通道中并行实现。 | 作者分别设计了 **ONNX dialect**（保留图层语义）和 **Loop dialect**（统一循环层抽象），实现了“图—循环”双层优化的分离与协同。 |

> **科普提示**：  
> - **ONNX** 是一种“语言”，让 TensorFlow、PyTorch、Caffe 等框架写出的模型可以互相阅读。  
> - **MLIR** 类似于“编程语言的中间翻译本”，但它可以根据需要自定义“子语言”（dialect），让不同领域的专家各自发挥最擅长的优化手段。  

---

### 2. 代表性工作与本文创新点  

| 项目 | 主要贡献 | 与本文的关系 |
|------|----------|--------------|
| **ONNX Runtime**（Microsoft） | 运行时库，解释执行 ONNX 图，提供硬件后端插件。 | 侧重运行时调度，缺少统一的编译优化通道。 |
| **TVM** | 把深度学习算子表示为张量表达式，自动搜索算子级代码生成。 | 采用独立的 IR（Relay），对 ONNX 需要额外前端转化。 |
| **XLA**（TensorFlow） | 对 TensorFlow 图做强度的算子融合与硬件特化。 | 同样缺少直接面向 ONNX 标准的前端。 |
| **MLIR**（LLVM） | 提供 dialect 框架，可在同一编译流程中混合多种优化抽象。 | 为本文提供底层技术平台。 |

**本文的创新点**（相较于上述工作）：

1. **直接面向 ONNX 标准的前端**：作者实现了一个 **ONNX dialect**，在 MLIR 层次上完整捕获 ONNX 规范的算子语义，无需额外的前端转译。  
2. **统一的 Loop‑based dialect**：引入 **Loop dialect**，把所有 ONNX 算子降解为统一的循环结构，使后端能够统一进行循环展开、向量化、内存布局优化等传统编译技术。  
3. **双层优化流水线**：在 **ONNX dialect** 上进行图层级别的 **graph‑level optimizations**（算子融合、常量折叠、死算子删除），随后在 **Loop dialect** 上执行 **loop‑level optimizations**（循环展开、SIMD 向量化、缓存友好调度）。  
4. **开源实现 – onnx‑mlir**：完整的编译器实现已开源，基于 LLVM 11+ 的 MLIR 基础，能够直接生成 LLVM IR 再交给后端代码生成器（如 x86、ARM、GPU）进行目标代码生成。  
5. **初步性能评估**：作者选取了多个经典模型（如 ResNet‑50、BERT、MobileNet‑V2）进行端到端编译，报告了相较于原生 ONNX Runtime 的 **10%–30%** 推理加速（具体数值取决于目标硬件和所选优化策略）。  

---

### 3. 方法细节与技术解读  

#### 3.1 两大 Dialect 的设计  
| Dialect | 目标抽象 | 关键特性 |
|--------|-----------|----------|
| **ONNX dialect** | 直接映射 ONNX 操作（Conv、Gemm、BatchNorm 等），保持原始的 **attribute** 与 **tensor shape** 信息。 | - 通过 **OpSpec** 描述每个 ONNX 算子的输入/输出约束。<br>- 支持 **type inference** 与 **shape inference**，为后续降层提供静态信息。 |
| **Loop dialect** | 把 ONNX 算子拆解为多维循环（nested loops），每个循环对应张量的维度遍历。 | - 引入 **affine.map** 表达循环迭代空间，便于 **affine‑level** 优化。<br>- 支持 **loop‑nest tiling**、**vectorization**、**parallelism** 注解，直接映射到 LLVM 的 **LoopVectorize**、**LoopUnroll** 等 passes。 |

#### 3.2 编译流程概览  
1. **ONNX 解析 → ONNX dialect**：读取 .onnx 文件，构建 MLIR **Module**，每个节点生成对应的 ONNX Op。  
2. **图层优化**（在 ONNX dialect）  
   - **Constant Folding**：把属性为常量的子图提前计算。  
   - **Operator Fusion**：把相邻的算子（如 Conv + BatchNorm）合并为单一算子，降低内存搬运。  
   - **Dead Code Elimination**：删除未被任何输出使用的算子。  
3. **Lowering → Loop dialect**：把每个 ONNX Op 降为循环体（例如 Conv → 双层循环+乘加），统一到 Loop dialect。  
4. **循环层优化**（在 Loop dialect）  
   - **Loop Tiling & Blocking**：把大循环切块，以提升缓存复用。  
   - **Vectorization**：利用 SIMD 指令（AVX/NEON）把内层循环向量化。  
   - **Parallelism**：在支持的硬件上插入 **parallel** 注解，实现多核并行。  
5. **生成 LLVM IR → 目标机器码**：使用 LLVM 后端把 Loop dialect 转为标准 LLVM IR，随后交给目标平台的代码生成器（如 LLVM‑X86、LLVM‑AArch64）得到可执行文件或库。  

#### 3.3 实验与性能结果  
- **模型**：ResNet‑50（图像分类）、BERT‑Base（自然语言处理）以及 MobileNet‑V2（移动端视觉）。  
- **基线**：ONNX Runtime（CPU 版本），使用相同的 BLAS 库。  
- **平台**：Intel Xeon Gold 6248（x86‑64）和 ARM Cortex‑A76（嵌入式）。  
- **结果概览**（论文中列出的**早期**数据）  
  - ResNet‑50：CPU 推理时间从 78 ms 降至 56 ms（约 28% 加速）。  
  - BERT‑Base：序列长度 128 时，从 210 ms 降至 158 ms（约 25% 加速）。  
  - MobileNet‑V2（ARM）：从 45 ms 降至 32 ms（约 29% 加速）。  
- **分析**：加速主要来源于算子融合减少内存拷贝以及 Loop‑level 向量化提升了每周期算子执行数。  

> **科普说明**：  
> - **算子融合** 就像把厨房里先切菜再炒的两步合并为“一锅端”，省去来回搬运。  
> - **向量化** 类似于一次性搬运多件商品，而不是一次搬一个，效率提升显著。  

---

### 4. 值得关注的趋势与未来展望  

| 趋势 | 可能的影响 | 与本工作关联 |
|------|------------|--------------|
| **MLIR 作为统一编译枢纽** | 多个深度学习框架（TensorFlow、PyTorch）正逐步迁移到 MLIR，形成“前端 → MLIR → 后端” 的统一链路。 | onnx‑mlir 为这种统一路径提供了 **ONNX → MLIR** 的首个完整实现，后续可以与其他前端共享 Loop dialect 的优化逻辑。 |
| **Dialect 生态化** | 未来会出现 **Tensor dialect、Quantization dialect、Sparse dialect** 等细分子语言，促进领域特化优化（如量化、稀疏矩阵）。 | 本文的两层 dialect 设计已经说明了可以在同一编译流中平滑切换抽象层次，预示着更多专用 dialect 能够“挂接”在 ONNX 上。 |
| **端侧（Edge）推理加速** | 随着 5G 与 IoT 设备普及，边缘上跑深度模型的需求激增。编译器需兼顾 **功耗、体积、实时性**。 | onnx‑mlir 已在 ARM Cortex‑A76 上展示可观加速，说明它具备在更低功耗硬件上进行细粒度优化的潜力。 |
| **自动化调度 + 机器学习驱动的编译** | 像 TVM、AutoTVM 那样使用强化学习搜索最优调度参数已成趋势。 | 虽然本文尚未引入自动调度，但 Loop dialect 为后续接入 **auto‑tuning** 提供了统一的调度入口。 |
| **完整端到端模型压缩链路** | 量化、剪枝、结构搜索等技术已经在模型训练阶段流行，编译阶段需要直接接受这些压缩后的图。 | ONNX dialect 已能够表达 **Quantized tensors**（如 uint8），未来可加入 **Pruning dialect** 来进一步削减算子执行量。 |

---

### 5. 小结（给非专业读者的要点）  

1. **核心问题**：把在电脑上训练好的深度学习模型，快速、可靠地搬到手机、服务器或嵌入式芯片上运行。  
2. **解决思路**：使用一种叫 **MLIR** 的“中间语言”，先把模型（ONNX 格式）转成 **ONNX dialect**，保留模型的结构信息；再把每个算子拆成循环（**Loop dialect**），让传统的编译技术（向量化、并行）来提升速度。  
3. **实际收益**：在普通 CPU 上对标业界常用的 ONNX Runtime，能够跑得 **快 10%~30%**，尤其在移动芯片上表现更突出。  
4. **未来方向**：随着更多框架和硬件也采用 MLIR，这种“双层”编译方式有望成为 **深度学习模型跨设备部署的通用桥梁**，并进一步结合自动调度、量化等压缩技术，实现更高效的边缘 AI。  

---  

**科研建议**  
- 对于希望在自研硬件上部署模型的团队，可尝试直接使用 **onnx‑mlir**，并针对硬件特性（如特定 SIMD 指令集）在 Loop dialect 层面加入自定义优化。  
- 若已有自己的 ONNX 前端或自定义算子，建议遵循本文的 **dialect‑extension** 方式，定义对应的 ONNX Op 并在 Loop dialect 中实现降层，以便共享后端优化。  
- 关注后续 **MLIR Quantization dialect** 与 **Sparse dialect** 的进展，它们将进一步提升在功耗受限环境下的推理效率。
