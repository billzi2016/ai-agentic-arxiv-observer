# 2018-10-24 · cs.SY · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2018‑10‑24  cs.SY（系统与控制）  当日研究动态报告**  

---

## Ⅰ. 当日热点方向概览  

| 方向 | 关键技术/方法 | 涉及典型论文 |
|------|--------------|--------------|
| **① 电力系统的主动稳定与博弈理论** | 将 **Dynamic Game** 与 **Local Nash Equilibrium** 引入电压稳定分析；提出 **Voltage Collapse Stabilizer (VCS)** 通过可合作负荷实现协同调节。 | “Voltage Collapse Stabilization: A Game Theory Viewpoint” |
| **② 网络化控制系统的安全与软件自愈** | **Software Rejuvenation**（周期性代码刷新）＋ **安全控制器**、**Lyapunov 不变集**、**Hypervisor** 可信执行环境。 | “Software Rejuvenation for Secure Tracking Control”“Design of Software Rejuvenation for CPS Security Using Invariant Sets” |
| **③ 面向大规模网络的鲁棒性与结构化分析** | **Stability Radius (SR)**、**稀疏 LTI 系统**、**Assume‑Guarantee 合约**、**pSTL**（参数化时序逻辑）用于 **Set Invariance** 推理。 | “On the Real Stability Radius of Sparse Systems”“Compositional Set Invariance in Network Systems with Assume‑Guarantee Contracts” |
| **④ 城市移动出行与动态路径规划** | **Between‑Ride Routing**，等价于 **Stochastic Shortest Path**（无折扣的无限动态规划），通过**迭代求解**获得无环最优策略。 | “Between‑Ride Routing for Private Transportation Services” |
| **⑤ 建筑能耗与个人舒适的协同控制** | **Model Predictive Control (MPC)** 在 HVAC 中对 **occupancy prediction error** 的鲁棒性；结合 **Personal Environmental Control (PEC)** 系统提升容错能力。 | “Using Personal Environmental Comfort Systems to Mitigate the Impact of Occupancy Prediction Errors on HVAC Performance” |
| **⑥ 群体协同行为与对称性理论** | 从 **对称性（symmetry）** 与 **稳定性（stability）** 的物理/数学视角提出 **flocking** 的基本模型与开放问题。 | “Symmetry and Stability of Homogenuous Flocks. A Position Paper” |

> **总体趋势**：系统与控制研究正在向 **“安全+鲁棒+协同”** 的统一框架靠拢，既关注 **传统物理系统**（电力、电网、HVAC），也深入 **网络化/信息化** 场景（CPS、共享出行、群体机器人），并通过 **博弈论、优化、形式化合约** 等跨学科工具实现系统级的性能提升与风险防范。

---

## Ⅱ. 代表性工作深度解读  

### 1. 电压崩溃的博弈视角（[1]）  

- **研究背景**：在直流配电网中，当总负荷需求逼近网络的最大可输送功率时，电压会出现快速下降——**Voltage Collapse**，传统做法是保守地限制负荷，导致资源利用率低下。  
- **核心贡献**  
  1. **动态游戏模型**：每个负荷被视为玩家，用 **conductance**（导纳）随电压变化来实现 **constant power consumption**。玩家的即时效用为功率消耗的负值，目标是 **myopically maximize utility**。  
  2. **Local Nash Equilibrium (LNE) 与稳定性等价**：证明在该游戏中，任何 **稳定的潮流解** 正好对应一个 **局部纳什均衡**；若不存在 LNE，则系统不可避免进入电压崩溃。  
  3. **Voltage Collapse Stabilizer (VCS)**：引入 **cooperative (flexible) loads**，在系统出现潜在崩溃时，VCS 通过公平分配 **curtailed demand**（削减需求），实现全网电压的恢复。  
  4. **数值验证**：在典型 DC 网络上进行仿真，展示即使存在部分非合作负荷，VCS 也能够保证整体电压不坍塌。  
- **意义**：首次把 **博弈论** 纳入电压稳定分析，为 **需求侧协同**（Demand‑Side Cooperation）提供理论依据，开启了“**从预防到主动稳定**”的研究路线。

### 2. 软件自愈在 CPS 安全中的新范式（[2]、[3]）  

#### 2.1 “Software Rejuvenation for Secure Tracking Control” ([2])  

- **关键思想**：利用 **Software Rejuvenation**（周期性换入干净的代码镜像）对 **Cyber‑Physical Systems (CPS)** 进行 **运行时安全防护**。  
- **系统架构**  
  - **Hypervisor**（受保护的、经验证的）负责 **刷新过程调度** 与 **安全控制器** 的触发，整个过程在 **通信关闭** 状态下完成，防止攻击者利用通信通道注入恶意代码。  
  - **安全控制器**在刷新后保证系统状态进入参考轨迹的 **ε‑neighbourhood**，随后恢复 **Trajectory Tracking Controller** 并重新打开通信。  
- **实验实现**：采用 **PX4 + jMAVSim** 仿真平台，对 **6 DOF 四旋翼** 进行轨迹跟踪实验，验证在刷新期间关闭通信能够保持安全且不会显著削弱跟踪精度。  
- **贡献**：首次在 **轨迹跟踪** 场景下系统化地结合 **软件自愈**、**安全控制** 与 **可信执行环境**，为高动态、实时控制系统提供了可行的安全框架。  

#### 2.2 “Design of Software Rejuvenation for CPS Security Using Invariant Sets” ([3])  

- **理论深化**：从 **控制理论** 视角出发，利用 **Lyapunov 不变集** 对 **安全控制器** 的收敛时间进行 **显式界定**。  
- **核心结果**  
  - 给出 **Invariant Set** 的构造方法，推出 **Mission‑Control Mode**（任务执行）可运行的最大时长 **Tₘₐₓ**，以及 **Safety Controller** 将系统带入安全集所需的上界 **Tₛₐfₑ**。  
  - 通过上述时间界限，可在 **软件刷新周期** 与 **任务时序** 之间形成 **硬实时安全保障**。  
- **仿真验证**：同样使用 **四旋翼非线性动力学** 进行数值实验，展示在不同攻击强度下系统仍能够在安全集内恢复并继续执行任务。  
- **贡献**：提供了 **可度量、可验证** 的安全时序分析，为 **软件自愈** 从概念验证迈向 **工业级部署** 打下理论基础。

### 3. 稀疏系统的鲁棒稳定性（[5]）  

- **研究对象**：**稀疏 LTI 系统**（即系统矩阵仅在预先指定的若干位置非零），在实际网络（电网、通信网）中常见。  
- **鲁棒性度量**：**Real Stability Radius (SR)**，即在 **Frobenius 范数** 下，最小的 **real**（非复数）结构化扰动能够使系统失稳的大小。  
- **方法创新**  
  1. 将 **SR** 的计算表述为 **等式约束的最小化问题**。  
  2. 通过 **Lagrangian** 构造 **一阶/二阶最优性条件**，证得最优扰动方向与 **最优扰动系统的左、右特征向量** 之间的内在关联。  
  3. 利用 **Sylvester 方程参数化**，设计 **Penalty‑Based Gradient / Newton Descent** 算法，能够收敛到局部最小点。  
- **实验与洞见**：在若干稀疏网络模型上演示，算法能够捕获 **结构化弱连边** 对整体鲁棒性的关键影响，为 **网络拓扑设计** 提供了 **结构化敏感性分析** 的新工具。  

### 4. 共享出行的 “空驶” 路径优化（[4]）  

- **问题背景**：在 **Ride‑hailing**（如 Uber、Lyft）平台中，司机完成一次乘客后往往会有 **between‑ride** 期间的“空驶”。该阶段的路径选择直接影响司机收益与平台整体效率。  
- **模型化**：将道路网络抽象为 **有向图**，**Between‑Ride Routing Problem** 被证明等价于 **Stochastic Shortest Path (SSP)**，即一个 **无折扣的无限动态规划**。  
- **理论贡献**  
  - 在 **合理假设**（乘客请求率为稳态 Poisson、费用函数单调等）下，证明 **最优策略** 必然 **无环**（避免无意义的循环巡航）。  
  - 提出 **迭代求解框架**：从任意可行策略出发，通过 **策略改进** 与 **值函数更新** 交替进行，直至收敛到无环最优策略。  
- **实验验证**：基于 **Boston** 与 **New York City** 的道路数据，模拟不同 **乘客请求分布**、**交通拥堵** 与 **surge pricing** 情形，结果显示平均司机利润提升 **约 7%–12%**。  
- **创新点**：首次将 **空驶路径** 视作 **动态规划** ，并提供 **可扩展的迭代算法**，支持实时系统嵌入（如司机端 APP 的实时建议模块）。  

### 5. HVAC 系统的预测误差容错（[6]）  

- **核心难点**：**Model Predictive Control (MPC)** 对 **occupancy forecast** 极度敏感；预测误差会导致 **能耗激增** 或 **舒适度下降**。  
- **实验平台**：自研 **建筑热仿真模型**（包括建筑围护结构、HVAC 设备模型等），对 **5%、10%、20%** 的占用预测误差进行系统化实验。  
- **关键发现**  
  - 当误差 ≥ **20%** 时，MPC 的能耗和舒适度均劣于最简单的 **static schedule**（固定时段开关）。  
  - 引入 **Personal Environmental Control (PEC)**（如桌面风扇、局部暖气）后，即使在 **20%** 误差下，整体能耗仅略高于理想预测情形，且舒适度保持在可接受范围。  
- **贡献价值**：量化了 **PEC** 对 **MPC 失效的补偿效应**，为 **建筑能源管理** 中的 **层次化控制架构**（全局 MPC + 个人微调）提供了实证依据。  

### 6. 组合式不变集与 Assume‑Guarantee 合约（[7]）  

- **研究目标**：在 **大规模网络系统**（如微电网）中，以 **模块化** 的方式对每个子系统进行 **安全/稳态分析**，并通过 **合约** 将局部结论组合成全局不变集。  
- **技术路线**  
  1. 使用 **Parameterized Signal Temporal Logic (pSTL)** 描述子系统的 **行为假设** 与 **保证**，形成 **Assume‑Guarantee 合约**。  
  2. 若已知 **单调 pSTL 模板**，通过 **价值迭代** 细化合约使其更紧。  
  3. 若无先验合约，提出 **Epigraph 方法**：对每个子系统的 **可达集合** 构建上界/下界的 **线性（或凸）映射**，在 **稀疏网络** 中实现 **线性复杂度** 的合约求解。  
  4. 结合 **控制障碍函数 (Control Barrier Functions)**，在仿真微电网中实现 **所有子系统状态** 同时被约束在各自 **robust invariant sets**。  
- **创新点**：首次把 **形式化合约** 与 **控制不变集** 融合，提供 **可扩展、分布式** 的安全验证手段，适用于 **智能电网**、**协作机器人** 等网络化系统。  

### 7. 群体协同行为的对称性与稳定性（[8]）  

- **论文定位**：**Position Paper**，侧重提出 **基本科学问题** 而非具体算法。  
- **主要论点**  
  - **对称性（symmetry）** 在 **flocks**（鸟群、无人机编队、车队）中是导致 **coherent motion** 的根本结构。  
  - 领头者（通常位于边界）的行为决定全体的 **基本运动方向**，其 **信息传递** 只依赖极少的局部感知。  
  - 对 **技术实现**（如单车道自动驾驶）而言，需要明确 **“efficient algorithm”**：在最小信息下实现 **安全跟随、无碰撞、队形保持**。  
- **研究启示**：呼吁在 **多智能体系统** 中系统化地研究 **对称性破缺、相位锁定、稳态拓扑** 等理论，以指导 **算法设计** 与 **硬件实现**。  

---

## III. 新颖方法与技术亮点  

| 方法/技术 | 新颖之处 | 适用场景 |
|-----------|----------|----------|
| **Dynamic Game + LNE**（[1]） | 将电压稳定性转化为 **局部纳什均衡** 的存在性问题，提供 **合作/非合作负荷** 的行为解释。 | DC/AC 电网负荷管理、需求侧响应 |
| **Software Rejuvenation + Hypervisor**（[2]） | 在 **轨迹跟踪** 中加入 **通信关闭窗口** 与 **安全控制器**，实现 **实时安全保障**。 | 高速无人机、自动驾驶、工业机器人 |
| **Invariant‑Set‑Based Refresh Timing**（[3]） | 通过 **Lyapunov 不变集** 明确 **刷新周期** 与 **安全收敛时间** 的理论界限。 | CPS 中对 **时序安全** 有严格要求的任务 |
| **Penalty‑Based Gradient/Newton for SR**（[5]） | 将 **稀疏扰动结构** 与 **特征向量关系** 融合，设计 **可收敛** 的数值优化框架。 | 稀疏网络的鲁棒性分析、结构化控制设计 |
| **Stochastic Shortest Path (SSP) for Between‑Ride**（[4]） | 将司机的 **空驶决策** 形式化为 **
