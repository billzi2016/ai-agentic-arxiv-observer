# 2025-11-13 · cs.PL · Part 1/1

> 论文数：5 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑11‑13  cs.PL 研究动态报告**  
（共 5 篇论文，全部来自程序语言与编译器方向）

---

## 1. 引言

本日收录的稿件集中在 **“语言层面的抽象如何映射到新硬件/新安全模型”** 这一宏观主题。五篇工作分别在：

* **编译器对新型分布式/片上（chiplet）硬件的可移植性**  
* **在保留 ML 传统优势的前提下扩展类型系统**  
* **把线性资源管理引入惰性函数式语言的核心**  
* **用数学集合模型统一深度学习张量布局的描述**  
* **为零知识证明（zkSNARK）提供结构化、无重复的 DSL**  

提供了 **语言层面的形式化、抽象统一、以及可验证的实现**，彰显了 2025 年程序语言研究正向**可组合性、可验证性、跨平台可移植**三大趋势聚合。

---

## 2. 热点方向概览

| 热点方向 | 代表性工作 | 核心关注点 |
|----------|-----------|------------|
| **面向新硬件的高层编译模型** | Cyclotron | 递归方程 → 分布式/系统阵列 → 统一 IR 与调度语言 |
| **扩展 ML 类型系统而保持 Principality** | Omnidirectional type inference for ML | 任意顺序约束求解、增量实例化、消除“fragile”特性的影响 |
| **线性类型在惰性语言中的语义** | Lazy Linearity for a Core Functional Language | 通过 Linear Core 让优化器保留线性资源使用的正确性 |
| **深度学习布局的形式化统一** | Modeling Layout Abstractions Using Integer Set Relations | 用 ISL 整数集合关系统一 CuTe 与 Triton 布局，支撑可组合分析 |
| **零知识证明的结构化 DSL** | zkStruDul: Programming zkSNARKs with Structural Duality | 将谓词定义与输入转换合并为单一抽象，防止实现错误 |

> **科普点**：  
> - **Principality**：指同一个表达式在 ML 系统里有唯一的“最一般”类型，保证类型推导不产生歧义。  
> - **Systolic array**：一种由大量相同处理单元按网格排列、数据在单元间“流动”完成计算的硬件结构，常用于矩阵乘法。  
> - **zkSNARK**：一种无需交互、可快速验证的大型证明技术，广泛用于区块链隐私保护。  

---

## 3. 代表性工作详细分析

### 3.1 Cyclotron: 编译递归方程到分布式与系统阵列

**问题**  
- 传统的分布式矩阵运算需要手工编写 MPI／CUDA 程序，难以迁移到新兴的 chiplet 或可重构系统阵列。  
- 缺乏统一的抽象，使得 **外部内存访问** 成为性能瓶颈。

**核心贡献**  
1. **Recurrence‑based DSL**：以递归方程（recurrence equations）描述流式数据流算法。递归方程的变量是 **逻辑张量**（logical tensors）。  
2. **三层 IR**  
   - **Recurrence over logical tensors** → **Recurrence over logical iteration spaces** → **发送/接收/计算指令**。  
   - 在内部迭代空间中，所有数据访问被保证是 **局部**（本地快存或相邻处理单元），从而把外部内存交互压到迭代边界。  
3. **可调度语言**：用户可声明 **stream / broadcast** 方式，编译器自动生成 **流水线** 执行的调度。  
4. **跨平台后端**：编译目标覆盖  
   - **可重构系统阵列模拟器**（支持自定义连线成本、延迟）  
   - **Chiplet‑style 分布式硬件**  
   - **分布式内存 CPU 集群**（MPI‑like）  
5. **性能验证**：使用 Cyclotron 重现并优化了多种经典矩阵乘法算法（Cannon、SUMMA、PUMMA、weight‑stationary）以及 **Triangular solve** 与 **Cholesky**，在分布式 CPU 上的实现能够与 **ScaLAPACK** 相媲美。

**实验对象 / 应用**  
- 硬件设计空间探索：通过修改链接成本、延迟参数快速评估不同硬件拓扑。  
- 高性能数值线性代数库的前端：可直接从递归描述生成针对特定硬件的代码。

**意义**  
- 将 **算法级递归** 与 **硬件级调度** 通过两层 IR 串联，实现 **一次描述、多平台移植**，为未来 chiplet 与系统阵列的生态提供了统一的编译入口。

---

### 3.2 Omnidirectional type inference for ML: principality any way

**问题**  
- ML（Damas‑Hindley‑Milner）系统的 **Principality** 在加入 **GADTs、higher‑rank polymorphism、static overloading** 等特性后容易被破坏，导致编译器必须在固定顺序下进行类型传播，常常拒绝本应合法的程序。

**核心贡献**  
1. **全向（omnidirectional）约束求解框架**  
   - 约束可 **任意顺序** 求解，遇到缺少信息的约束时 **挂起**（suspended match constraints），待后续信息出现再恢复。这一机制在 **simple typed** 系统上已经自然，但在 ML 中因 **let‑generalization** 更为复杂。  
2. **增量实例化（incremental instantiation）**  
   - 让 **partially solved type schemes**（包含挂起约束）能够 **部分实例化**，并在约束进一步求解后 **增量更新**。  
   - 解决了传统 ML 推导中“先推导 e1 再推广 e2” 的僵硬顺序。  
3. **两个实证案例**（在 OCaml 语义上）  
   - **静态重载**（record label、datatype constructor）  
   - **半显式的一等多态**（first‑class polymorphism）  
   在两者上均得到 **比现有 OCaml 类型检查器更强的可表达性**，且保持 **唯一最通用类型**（principality）。

**实验对象 / 应用**  
- 对比现有 OCaml 编译器在同一套基准上 **接受率** 与 **推导时间**，展示全向推导在保守原有性能的前提下提升了 **程序接受度**。  

**意义**  
- 为 **ML 系统的可扩展性** 提供了 **理论上完整的解决方案**，让语言设计者可以更大胆地引入新特性而不必担心破坏类型推导的可预测性。

---

### 3.3 Lazy Linearity for a Core Functional Language

**问题**  
- 线性类型系统通常假设 **资源在出现的语法位置即被使用**（eager semantics）。  
- 在 Haskell 的 **惰性（non‑strict）求值** 环境下，编译器的优化（如 **float‑in/out、lambda‑lifting、共享消除**）会改变资源的语法出现次数，却保持 **语义上仍然使用一次**，导致传统线性检查失效。

**核心贡献**  
1. **Linear Core**：一个 **适用于惰性语言的线性类型子系统**，在 **语义层面** 而非 **语法层面** 定义线性资源的使用。  
2. **形式化证明**：  
   - **Soundness**：在 Linear Core 中若程序通过检查，则在实际惰性运行时资源必定恰好使用一次。  
   - **Transformation Preservation**：几乎所有 GHC 的 **优化传递**（如 **case‑of‑case、beta‑reduction、常量折叠**）在 Linear Core 下保持线性约束，而在原始 Core 中会被破坏。  
3. **实现**：作为 **GHC 插件**（compiler plugin）实现，并在 **linear‑base** 等 **线性资源密集** 库上进行验证，证明了实用性。

**实验对象 / 应用**  
- 对比 Linear Core 与原始 Core 在 **常用线性库**（如流式文件句柄、唯一数组）上的 **编译成功率** 与 **运行时资源泄漏/双重释放** 检测。  

**意义**  
- 为 **惰性函数式语言** 引入 **可靠的线性资源管理** 打下基础，使得 **安全的内存/文件/并发资源** 能在 Haskell 生态中得到更广泛的应用。

---

### 3.4 Modeling Layout Abstractions Using Integer Set Relations

**问题**  
- 深度学习编译器（如 **CuTe**、**Triton**）各自使用 **布局抽象** 将多维张量映射到线性存储。  
- 这些布局系统的数学模型相互独立，导致 **跨框架的形式化验证** 与 **统一优化** 成为难题。

**核心贡献**  
1. **统一建模平台**：利用 **Integer Set Library (ISL)** 的 **整数集合关系**（integer set relations）来表示两大布局体系。  
   - **CuTe 布局** → 用 **stride‑based** 表达式映射坐标 → 线性索引，外加 **swizzle**（位级置换）操作。  
   - **Triton 线性布局** → 用 **二进制向量空间**（F₂ 上的线性变换）描述索引计算。  
2. **完整布局操作库**：基于 ISL 实现 **composition、inversion、complement** 等基本运算，保证 **数学正确性**（如逆变换总是唯一、组合满足半群律）。  
3. **实验验证**：在 **多维度、复杂 stride 与 swizzle** 组合以及 **高维二进制线性变换** 场景下均能够**正确建模、自动化推导**，并与原有实现保持 **数值等价**。

**实验对象 / 应用**  
- 对比 **手工实现的 layout 变换** 与 **ISL‑based 自动化变换** 在 **运行时开销** 与 **错误率**（如错位访问）上的差异。  
- 为 **跨框架布局优化**（如在 CuTe 上生成 Triton‑compatible代码）提供理论基础。

**意义**  
- 为 **深度学习编译器领域** 引入 **形式化数学语言**，打开 **跨系统布局推导、验证与自动优化** 的可能性，降低硬件加速器的实现风险。

---

### 3.5 zkStruDul: Programming zkSNARKs with Structural Duality

**问题**  
- 在使用 zkSNARK 进行 **零知识证明** 时，开发者需要分别编写 **谓词（predicate）** 与 **输入转换（input preprocessing）** 两段代码。  
- 两段代码必须 **保持结构完全一致**；若出现细微不匹配，会导致 **安全漏洞**（证明不再对应原始语义）或 **生成错误**。

**核心贡献**  
1. **结构双重性抽象语言（Structural Duality Language）**：将 **谓词定义** 与 **输入转换** 合并为 **单一抽象**，编译器在后端 **投射** 出两套代码：  
   - **证明电路（circuit）**：用于 zkSNARK 生成  
   - **前置处理函数**：用于将私人输入映射到电路所需的内部表示  
2. **递归证明支持**：语言层面提供 **递归 proof** 的构造原语，能够在同一框架下实现 **嵌套 zkSNARK**。  
3. **语义与投影等价性**：给出 **源层语义** 与 **投射后语义** 的形式化证明，确保 **程序行为** 与 **安全模型** 完全一致。  
4. **原型实现**：基于已有 zkSNARK 库（如 **libsnark / bellman**) 实现编译后端，展示了 **电路大小** 与 **生成时间** 与手工实现相当，但省去了重复代码的风险。

**实验对象 / 应用**  
- 在 **区块链隐私交易**、**身份认证** 两类真实案例中编写 **结构双重性程序**，对比手工实现的 **代码行数**、**错误率** 与 **证明生成时间**。  
- 证明递归电路能够在 **两层递归** 上成功验证。

**意义**  
- 为 **零知识证明系统的工程化** 提供了一套 **语言层面的安全保证**，降低了开发者的出错概率，推动 zkSNARK 在实际业务（尤其是金融/区块链）
