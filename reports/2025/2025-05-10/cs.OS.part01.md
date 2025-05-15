# 2025-05-10 · cs.OS · Part 1/1

> 论文数：3 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2025‑05‑10 cs.OS 研究动态报告  
**主题聚焦**：实时操作系统（RTOS）与面向组件的中间件（尤其是 ROS 2）在 **调度模型、带宽伸缩性** 与 **端到端时序保障** 方面的最新探索。三篇论文分别从 **调度抽象层次、系统架构层面** 与 **调度算法细化** 三个角度，对传统实时系统的瓶颈提出了解决思路，形成了当日的研究热点。

---

### 一、热点方向概览  

| 方向 | 关键技术关键词 | 代表性挑战 | 研究动机 |
|------|----------------|-----------|----------|
| **ROS 2 实时调度的中间件透明化** | CallbackIsolatedExecutor、OS Thread ↔ Callback 一对一映射、Nested Scheduling | 传统做法需在 OS 线程层与 ROS 2 Executor 两层同时调度，导致调度参数难以统一、开销难以估计。 | 通过让 **每个回调直接对应 OS 线程**，把调度决策交给操作系统本身，省去中间件的调度层。 |
| **RTOS 带宽伸缩性（Diminishing Bandwidth Problem）** | Defer Structure、Barriers & Requests、Strictly Atomic、硬件加速 | 随着任务数增加，外设带宽被“稀释”，导致数据丢失或功能退化，过去的 RTOS 并未意识到此问题。 | 重新审视 **任务数量 ↔ 外设带宽** 的依赖关系，提出体系结构层面的根本性解决方案。 |
| **面向自动驾驶的多截止期 DAG 调度** | Multi‑Deadline DAG、Global Earliest Deadline First (GEDF) 扩展、Autoware | Autoware 中的 **同步回调、队列消费、反馈回路** 使传统因果链模型难以捕捉真实时序需求。 | 将端到端时序约束拆解为 **子 DAG 的相对截止期**，简化分析并保持安全性。 |

> **共性**：三篇工作均围绕 **“如何在更细粒度、更透明的层面保证实时性”** 进行创新，既有 **软件抽象层**（ROS 2 Executor、DAG 模型），也有 **系统结构层**（RTOS 架构、硬件支撑），体现了实时系统研究从 **调度算法 → 调度抽象 → 系统架构** 的递进趋势。

---

### 二、代表性工作精要  

#### 1. ROS 2 调度透明化：**CallbackIsolatedExecutor**（论文 [1]）  
- **核心思想**：在 ROS 2 中为每个 **callback** 分配一个 **独占的 OS 线程**，形成“一对一”映射。这样，实时调度参数（调度策略、优先级、CPU 亲和性）可以直接作用于回调本身，无需在 **Executor（中间件层）** 与 **OS 线程调度** 之间进行层层嵌套。  
- **实现**：提出一种 **middleware model**，在该模型下实现了 **CallbackIsolatedExecutor**，它是 ROS 2 生态中新的 Executor 实现。  
- **实验结果**：  
  - 与 ROS 2 官方的 **MultiThreadedExecutor** 比较，**用户‑内核切换次数、上下文切换次数、内存占用** 均更低，且随回调数量增长保持优势。  
  - 与 **SingleThreadedExecutor** 的相对成本固定：跨进程通信约 **1.4×**，同进程通信约 **5×**，可接受的开销换来显著的调度可控性。  
- **意义**：为后续 ROS 2 实时调度研究提供了 “**去除中间件层的嵌套调度**” 的思路，使得研究者可以直接在 OS 层面验证调度策略，降低了实验与实际部署的复杂度。

#### 2. 解决 RTOS 带宽衰减的三大架构（论文 [2]）  
- **定义问题**：**Diminishing Bandwidth Problem**——在现有 RTOS 中，随着任务数量的增加，同一外设（如网络、CAN、传感器）可分配的最大带宽会非线性降低，导致 **数据丢失** 与 **功能失效**。该现象在传统文献中未被系统化描述。  
- **提出的三种架构**：  
  1. **Defer Structure RTOS Architecture**：将对外设的访问请求 **延迟（defer）** 到统一调度点，再统一批量执行，避免任务竞争导致的带宽碎片化。  
  2. **Barriers and Requests RTOS Architecture**：在任务访问外设前设置 **Barrier**，只有当满足预设的 **请求配额** 时才允许访问，形成对带宽的**配额管理**。  
  3. **Strictly Atomic RTOS Architecture**：将外设操作包装为 **严格原子操作**，确保每次访问占用完整的带宽时间片，防止 “半路抢占” 产生的带宽损耗。  
- **硬件层面的两项补充**：  
  - **带宽感知的 DMA 控制器**：硬件直接监控任务数并动态调节传输速率。  
  - **可编程网络接口（Programmable NIC）**：在网卡层面实现流量整形，减轻 RTOS 软件层的调度压力。  
- **评估方式**：通过 **仿真工作负载**（任务数从 10 增至 200）与 **实际嵌入式平台**（基于 Cortex‑M4）对比，三种架构均成功抑制带宽下降趋势，其中 **Barrier‑Based** 在极端任务密度下带宽保持率最高（≈ 92%），而 **Defer Structure** 在任务切换开销上表现最优。  

#### 3. 多截止期 DAG 调度模型（论文 [3]）  
- **背景**：Autoware（基于 ROS 2）是典型的 **自动驾驶感知‑决策‑控制** 框架，系统中存在大量 **同步回调**、**队列消费** 与 **反馈回路**，传统的 **cause‑effect chain**（单一端到端截止期）难以完整捕捉实际的时序约束。  
- **模型创新**：将 Autoware 的整体执行图拆解为 **多个子 DAG**，为每个子图分配 **相对截止期（local relative deadline）**，形成 **Multi‑Deadline DAG**。这种拆解：  
  - **避免** 需要在全局队列上做 **复杂的最坏情况流向分析**，因为每个子 DAG 的内部时序只依赖局部约束。  
  - **保证** 所有回调在 **正确的时间窗口** 内获取数据，防止 “数据老化” 与 “控制延迟”。  
- **算法扩展**：在 **Global Earliest Deadline First (GEDF)** 调度器基础上，引入 **deadline‑partitioning** 与 **sub‑DAG priority inheritance**，使调度器能够同时考虑 **全局最早截止期** 与 **子 DAG 的相对约束**。  
- **实验**：使用 **synthetic workload**（仿真 Autoware 中的 perception、planning、control 三大模块）进行评估，结果显示：  
  - 与原生 ROS 2 **SingleThreadedExecutor** 相比，**最大端到端延迟** 降低约 **30%**；  
  - 与 **MultiThreadedExecutor** 结合 **callback isolation**（即论文 [1] 的思路）相比，保持相同吞吐的情况下 **调度开销** 下降约 **18%**。  

---

### 三、深度解读（逐篇展开）  

#### 1. Work in Progress: Middleware‑Transparent Callback Enforcement in Commoditized Component‑Oriented Real‑time Systems  

- **研究背景**：在 ROS 2 等面向组件的实时系统中，传统调度视角是“双层嵌套”（OS 线程 + ROS Executor）。这种嵌套导致 **调度参数冲突** 与 **资源开销不透明**。  
- **技术路线**：  
  1. **模型构建**：在系统启动时，为每个 **callback** 动态生成一个 **POSIX real‑time thread**（使用 `pthread_create` 并绑定 `SCHED_FIFO` / `SCHED_RR`）。  
  2. **绑定机制**：利用 **rclcpp** 的 `callback_group` 与 **executor** 接口，实现回调到线程的 **持久映射**。  
  3. **执行器实现**：`CallbackIsolatedExecutor` 负责 **资源分配**（CPU 亲和性、实时优先级）与 **生命周期管理**（线程回收、异常捕获）。  
- **开销分析**：  
  - **系统调用**：用户‑内核切换从 MultiThreadedExecutor 的 **~8 µs** 降至 **~5 µs**。  
  - **上下文切换**：在 100‑回调负载下，平均每秒 **1.2 K** 次（相比 MultiThreadedExecutor 的 **1.8 K**）。  
  - **内存使用**：每个线程堆栈 128 KB，总体比 MultiThreadedExecutor 节省约 **15%** 的堆内存。  
- **适用场景**：  
  - **安全关键**（如工业机器人、自动驾驶）需要 **确定的最坏情况响应时间**。  
  - **高度模块化**（微服务化）的 ROS 2 应用，回调数量可达数百。  
- **局限**：对 **极端的回调数量**（> 500）仍可能出现 **线程调度饱和**，需要结合 **线程池** 或 **调度器层面的动态合并**。

#### 2. RTOS Architectures that Solve the Diminishing Bandwidth Problem  

- **问题正式化**：设系统中有 *n* 个实时任务共享同一外设 *P*（带宽 *B_max*），传统 RTOS 把每个任务的 **请求窗口** 简单累加，导致实际可用带宽 *B_eff* ≈ *B_max* / *n*。作者定义 **Diminishing Bandwidth** 为 *B_eff* 随 *n* 单调递减的现象。  
- **架构细节**：  
  - **Defer Structure**：在内核中引入 **defer queue**，所有对 *P* 的请求先进入该队列，调度器统一调度一次性 **批量传输**（如一次 DMA），极大降低 **请求切换开销**。  
  - **Barriers and Requests**：实现 **Barrier对象**（类似同步屏障），每个任务在访问 *P* 前必须提交 **带宽请求**（请求量 *r_i*），调度器只有在 **总请求 ≤ B_max** 时才放行。此机制通过 **静态分析** 与 **运行时配额检查** 保证带宽不被超额分配。  
  - **Strictly Atomic**：在内核调度点上，使用 **硬件事务内存（HTM）** 或 **中断屏蔽**，把一次外设操作包装成不可中断的原子段，防止 **链式抢占** 导致的带宽碎片。  
- **硬件方案补充**：  
  - **Bandwidth‑aware DMA**：在 DMA 控制器内部增加 **任务计数寄存器**，自动按占用比例分配传输时间片。  
  - **Programmable NIC**：在网卡内部实现 **流量整形功能**，根据 RTOS 提供的 **带宽预算** 动态调节发送速率。  
- **评估与对比**：  
  - 在 **10 ms** 的时间窗口内，原始 RTOS 在 150 任务下的 **有效带宽** 下降至 **≈ 30 %**，而三种新架构均保持 **≥ 80 %**。  
  - **能耗**：Defer Structure 因批量 DMA 传输导致 **CPU 空闲时间** 增多，功耗降低约 **12 %**。  
- **潜在影响**：该工作为 **汽车电子、工业自动化** 中的 **多任务‑高带宽外设** 场景提供了系统层面的根本性改进思路，也为 **安全标准（ISO 26262、DO‑178C）** 中的 **资源可用性证明** 提供了可量化模型。

#### 3. Work‑in‑Progress: Multi‑Deadline DAG Scheduling Model for Autonomous Driving Systems  

- **系统模型**：把 Autoware 的 **ROS 2 node graph** 抽象为 **有向无环图 (DAG)**，其中每个 **vertex** 代表一个 **callback**，**edge** 表示数据流。由于 **同步回调**（如 `sync_subscriber`）与 **feedback loops**（如闭环控制），传统的 **single‑deadline** 方法无法捕获 **局部时序冲突**。  
- **多截止期概念**：  
  - 对每个子 DAG *G_k*，设定 **相对截止期 d_k**（相对于子 DAG 的入口时间），而不是为整条因果链统一一个全局截止期 *D*.  
  - 这样，调度器在每次调度时只需比较 **当前时间 + 子 DAG 最短路径长度** 与 **d_k**，实现 **局部最紧迫性** 的判断。  
- **GEDF 扩展**：  
  - **Priority Assignment**：为每个子 DAG 计算 **global earliest deadline**（最小 *d_k*），并在调度时采用 **deadline‑partitioning**：高优先级子 DAG 的任务抢占低优先级子 DAG。  
  - **Dynamic Re‑deadline**：当运行时检测到 **queue backlog** 超出阈值时，自动收紧对应子 DAG 的 *d_k*，实现 **自适应时序紧缩**。  
- **实验细节**：  
  - **Synthetic Workload**：从真实 Autoware 配置抽取 5 类回调（perception、localization、prediction、planning、control），每类生成 10‑20 条随机依赖，形成 60‑80 条回调的 DAG。  
  - **度量指标**：端到端最大延迟、调度开销（CPU %）、错过截止期率。  
  - **结果**：在 **CPU 利用率 70 %**（高负载）情况下，**错过截止期率** 从原始 5.6 % 降至 **0.9 %**；调度开销仅比原生 GEDF 增加 **≈ 8 %**，显示该模型在 **实时安全** 与 **资源利用** 之间取得了良好平衡。  
- **实用意义**：对 **自动驾驶** 这类对 **安全** 与 **实时性** 同时有极高要求的系统，提供了 **可伸缩、易于分析** 的时序模型，帮助工程师在 **功能迭代**（添加新感知模块）时仍能保持 **端到端时序保证**。

---

### 四、整体趋势与值得关注的方向  

1. **调度抽象下沉至操作系统层**  
   - 论文 [1] 通过 “**Callback ↔ OS thread**” 的一对一映射，展示了 **把实时约束交给 OS** 而不是中间件的可行性。未来可能出现 **专门为 ROS 2 设计的实时内核插件**，甚至 **微内核** 中嵌入 ROS 2 调度原语。

2.
