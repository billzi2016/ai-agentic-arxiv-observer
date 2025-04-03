# 2025-03-31 · cs.ET · Part 1/1

> 论文数：6 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑03‑31 计算机科学 · 新兴技术（cs.ET）每日研究动态报告  

## 一、当日研究热点概览  

| 热点方向 | 代表性论文 (篇号) | 关键技术词 | 主要应用场景 |
|--------|-------------------|-----------|--------------|
| **1️⃣ 神经形态视觉硬件‑存储协同** | ① | vertical NAND, FeFET, multi‑level‑cell (MLC), in‑situ spatio‑temporal sequence detection | 实时图像/视频的模式识别、低功耗边缘视觉系统 |
| **2️⃣ 量子/类量子组合优化‑动态问题** | ②、③、④、⑥ | Ising machine, simulated bifurcation, Quantum Annealing (D‑Wave), QAOA, QUDO/T‑QUDO/HOBO, hybrid quantum‑classical | 无线网络调度、金融交易、车辆/无人机路径规划、背包/旅行商等 NP‑Hard 任务 |
| **3️⃣ 量子无线传感网络的信号处理** | ⑤ | Time‑Reversal Symmetry (TRS), Quantum Wireless Sensor Networks (QWSNs), QKD, quantum entanglement | 远程监测、低功耗安全通信、恶劣信道环境下的吞吐量提升 |

> **整体趋势**：  
> - **硬件‑算法协同**：把存储技术或量子硬件直接嵌入算法流程（如 vertical NAND 检测器、嵌入式 Ising 机），实现“边缘算力”或“近实时”处理。  
> - **混合量子‑经典**：大多数工作不再追求纯量子求解，而是将量子求解器（QAOA、CQM、QUBO）与成熟的经典启发式/后处理结合，以突破 NISQ（Noisy Intermediate‑Scale Quantum）节点数的瓶颈。  
> - **机器学习辅助**：利用大量仿真数据训练模型，为量子或 Ising 机的参数调优提供自动化、低延迟的方案。  
> - **从 QUBO 向更高维表示迁移**：QUDO、Tensor‑QUDO、HOBO 等表述把离散变量从二进制扩展到 d‑进制或高阶多项式，提升对复杂约束的表达能力，为后续量子优化提供更丰富的建模框架。  

下面对每个方向的具体工作进行逐篇展开，兼顾技术细节与科普阐释，帮助非专业读者快速把握核心贡献。

---

## 二、方向 1️⃣：神经形态视觉硬件 – 存储‑计算一体化  

### 代表性工作  
**[1] An In‑Situ Spatial‑Temporal Sequence Detector for Neuromorphic Vision Sensor Empowered by High Density Vertical NAND Storage**  

### 核心贡献（逐点说明）  
1. **“在存储中直接检测”概念**：传统神经形态视觉芯片把原始像素数据送入 CPU/GPU 再做时序模式匹配，导致能耗和延迟居高不下。本文提出把 **vertical NAND**（典型的 3D NAND Flash 结构）本身当作 **时序模式检测器**，即每个 NAND 串行对应一个像素的时间序列。  
2. **双 MLC 单晶体管单元**：在每个 NAND 单元格内嵌入 **FeFET (ferroelectric field‑effect transistor)**，实现 **两位多层存储 (MLC)**，从而在同一硬件里同时保存 “参考模式” 与 “待测序列”。  
3. **映射方式**：把像素随时间产生的二进制序列写入 **连续的 Word Line (WL)**，而 **Bit‑Line (BL) 直接感测**（即 NAND 常规的读出操作）即可判断当前序列是否匹配预设的参考模式。该感测只需一次电压脉冲，省去复杂的比较或卷积运算。  
4. **实验验证**：在 **单元级** 与 **阵列级** 两个层面进行原型实验，得到 **能耗提升 > 10⁶ 倍**、**延迟降低 > 10³ 倍**（相对于典型 CPU 实时处理）的量化结果。  

### 任务场景 & 应用  
- **低功耗边缘视觉**：如无人机、AR 眼镜、工业机器人等需要 **毫秒级** 响应且对能耗极度敏感的场合。  
- **实时模式识别**：如运动捕捉、手势识别、异常事件检测等，可直接在传感器层完成，而无需把原始帧全部上报。  

### 科普解释  
想象每个像素都是一条小的“记忆线”，它把过去几帧的亮度变化像密码一样写进 NAND 的每一层。当一段新视频流进入时，系统只需检查这条记忆线是否与预先存好的“密码”相同，若相同则触发事件。整个过程几乎不需要“思考”，因为 NAND 本身就能完成“匹配”。  

---

## 三、方向 2️⃣：量子／类量子组合优化——动态、大规模、高维问题  

此方向包含 **四篇**（[2]、[3]、[4]、[6]）论文，围绕 **Ising/量子退火/量子近似优化** 以及 **新颖的数学表述**（QUDO、HOBO）展开。首先归纳共性，再逐篇对比亮点。

### 1. 方向共性概述  

| 共性要素 | 说明 |
|----------|------|
| **目标**：在 **NP‑Hard**（旅行商、车辆路径、背包、调度等）问题上寻找 **近似最优解**，并在 **秒级或亚秒级** 计算时间内完成。 |
| **硬件**：利用 **量子退火机（D‑Wave）**、**模拟分岔（Simulated Bifurcation）Ising 机** 或 **量子近似优化算法（QAOA）**，并在 **NISQ** 阶段受限于 **< 200‑300 量子位**。 |
| **混合策略**：经典启发式（局部搜索、交换、后处理）与量子求解器交叉使用，以弥补量子硬件对约束（如时间窗）处理的薄弱。 |
| **参数调优**：因为不同实例的 **Ising 参数**（耦合强度、外场）对求解速度/质量极其敏感，**机器学习** 成为自动调参的关键手段。 |
| **评估方法**：对标 **工业基准（Augerat、TSPLIB）**，报告 **最优性缺口 (optimality gap)**、**可行率 (feasibility)** 与 **运行时**。 |

### 2. 逐篇深度解读  

#### 【2】Machine Learning‑assisted High‑speed Combinatorial Optimization with Ising Machines for Dynamically Changing Problems  

- **创新点**  
  1. **“嵌入式 Ising 机”**：把 **simulated bifurcation**（一种基于非线性动力学的 Ising 求解器）直接嵌入到系统硬件中，省去把完整模型上传到云端的时间。  
  2. **模型压缩**：通过专门的电路与算法（如稀疏化、矩阵分块）把原始 **Ising 模型** 大幅度压缩，降低数据传输带宽。  
  3. **机器学习调参**：构建了一个 **回归/分类模型**，在大量离线仿真数据上学习不同问题规模、密度对应的最优 **耦合系数、外场强度**，实现 **运行时无需人工调参**。  
- **实验场景**：**TDMA（时分多址）调度**——在无线多跳网络中，需要为每个时隙分配唯一的信道；该任务的规模随网络拓扑快速变化。  
- **结果**：系统能够在 **数毫秒** 级别完成调度，且 **比传统启发式（如冲突图着色）更快**，表现出对动态变化的自适应能力。  

> **科普说明**：把一张复杂的“棋盘”（Ising 模型）压缩成更小的图片，然后用“快速相位跳动”的机器（模拟分岔）来找出棋盘上最好的落子位置；机器学习像是训练好的“调味师”，直接告诉机器每次该加多少盐（参数），免去手工试味。  

#### 【3】Advanced Quantum Annealing Approach to Vehicle Routing Problems with Time Windows  

- **研究对象**：两类 **带时间窗的车辆路径问题**（Traveling Salesman Problem with Time Windows，Capacitated Vehicle Routing Problem with Time Windows）。  
- **技术路线**  
  1. **使用 D‑Wave Quantum Annealer** 与 **Constrained Quadratic Model (CQM)** 求解器，把时间窗等约束转化为 **二次目标函数**。  
  2. **发现**：随着实例规模增长，**CQM 求解器** 能够压低路线成本，但 **时间窗可行性**（即车辆是否能在规定时间到达）显著下降。  
  3. **改进**：在量子求解后，引入 **基于交换的局部启发式**（swap operations）来修正不可行解，使其满足时间窗。  
- **实验结果**：在公开基准上，**平均最优性缺口 3.86 %**，表明结合量子求解与后置修复的混合方法在质量上已接近传统商业求解器。  

> **科普解释**：把路线规划想象成在一张地图上找最短路线的拼图。量子退火先快速给出一张“粗糙”拼图（成本低），但可能把时间限制弄错。随后用一把“拼图修复刀”（交换启发式）把错位的拼块重新摆放，使整个拼图既短又合规。  

#### 【4】QUADRO: A Hybrid Quantum Optimization Framework for Drone Delivery  

- **问题定义**：  
  - **Energy‑Constrained Capacitated UAV Routing Problem (EC‑CVRP)**：考虑无人机的有效载荷与电池能量的双重限制。  
  - **UAV Scheduling Problem**：在多无人机队列中最小化 **makespan（整体完成时间）**。  
- **模型化**：把上述两个子问题统一为 **Quadratic Unconstrained Binary Optimization (QUBO)**。  
- **求解框架**  
  1. **Quantum Approximate Optimization Algorithm (QAOA)**：在 **< 100 量子比特** 的 NISQ 设备上运行，以产生高质量的近似解。  
  2. **经典启发式 & 后处理**：包括局部搜索、贪心插入等，用于提升解的可行性（如电池剩余）并进一步降低运输时间。  
- **实验**：在 **Augerat 基准（16‑51 节点）** 上进行对比，结果显示 **QUADRO** 在解的质量与可扩展性上均优于纯经典方法和已有的混合方案。  

> **科普说明**：无人机送货时，需要在“能装多少货”和“还能飞多远”之间权衡。QUADRO 把这个权衡写成一张“大表格”（QUBO），先让量子电脑用“波动”快速抖出一组候选方案，再让传统算法把细节（如电池剩余）补齐，最终得到既省时又省电的航线。  

#### 【6】Introduction to QUDO, Tensor QUDO and HOBO formulations: Qudits, Equivalences, Knapsack Problem, Traveling Salesman Problem and Combinatorial Games  

- **核心贡献**  
  1. **提出三类更宽泛的离散优化表述**：  
     - **QUDO (Quadratic Unconstrained D‑ary Optimization)**：变量取 **D** 进制（D‑ary）而非二进制，提高对多值决策的直接建模能力。  
     - **Tensor‑QUDO (T‑QUDO)**：引入 **张量**（高阶矩阵）结构，能够一次性表示 **高阶交互**（> 二次）而无需展开成大量二次项。  
     - **HOBO (Higher‑Order Unconstrained Binary Optimization)**：在二进制变量上保留 **高阶多项式**（三次、四次）形式，避免指数级的变量扩展。  
  2. **编码示例**：分别给出 **背包问题、旅行商问题、以及 5 种组合游戏**（Hashiwokakero、N‑Queens、Kakuro、Inshi no Heya、Peg Solitaire）的 **QUDO/T‑QUDO/HOBO** 表达式。  
  3. **等价性分析**：阐明这些新表述与传统 **QUBO**、**Ising** 之间的可转换关系，并指出 **转换成本（变量数目、约束松弛）** 在不同问题上的差异。  
- **意义**：为 **量子或量子‑类硬件**（尤其是支持 **higher‑dimensional qudits** 或 **多体相互作用** 的平台）提供 **直接的数学输入格式**，减少因二进制化导致的规模膨胀。  

> **科普解释**：传统的“拼图游戏”只能用 **黑白两色**（0/1）来描述，而 QUDO 让我们可以直接使用 **多种颜色**（0、1、2…D‑1），更贴近真实的“选择多少件货物”或“选哪条路线”。T‑QUDO 像是把多个拼图块粘成一个立体块，一次性处理它们之间的协作关系；HOBO 则允许每块拼图之间出现 **三块以上** 的相互影响，从而更精准地表达复杂约束。  

---

## 四、方向 3️⃣：量子无线传感网络的时逆对称信号处理  

### 代表性工作  
**[5] Time‑Reversal Symmetry in Quantum Wireless Sensor Networks**  

### 关键技术与贡献  
1. **时逆对称 (TRS) 概念引入**：在 **量子无线传感网络 (QWSN)** 中，将传统的 **时域逆滤波** 与 **量子相干性** 结合，实现 **信号在空间‑时间上“回溯”**，自然抵消路径上的噪声、衰落和多径干扰。  
2. **理论模型**：给出 **TRS 在量子通道**（包括 **Rayleigh** 与 **Rician** 衰落模型）下的 **数学表达式**，推导其对 **吞吐量 (throughput)**、**时延 (latency)**、**能耗 (energy consumption)** 的提升量化关系。  
3. **安全性视角**：讨论 TRS 对 **Quantum Key Distribution (QKD)**、**量子纠缠分发** 的潜在益处——通过回传波形强化接收端的信号完整性，间接提升密钥生成速率与抗截获能力。  
4. **实验/仿真**：虽未提供实机实验，但使用 **实际无线信道模型**（包括干扰、噪声）进行仿真，展示在典型的 WSN 环境中 **吞吐量提升** 与
