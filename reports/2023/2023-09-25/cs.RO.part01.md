# 2023-09-25 · cs.RO · Part 1/1

> 论文数：33 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑09‑25 cs.RO（机器人学）日度研究动态报告**  
（共 33 篇论文，依据摘要原文撰写，未添加未出现的信息）

---

## Ⅰ. 当日热点方向概览  

| 方向 | 主要研究议题 | 代表性工作（本日） |
|------|--------------|-------------------|
| **高效运动规划 & 运动学约束** | 面向高自由度或复杂动力学系统的快速、可安全的路径搜索 | RRT*‑based 安全约束规划（连续体机器人）【1】；向量化采样规划实现 µs 级计算【30】；基于感知‑能耗的 UAV 轨迹规划【19】；基于 CILQR 的高阶动力学轨迹规划【33】 |
| **感知与状态估计的单传感器/多传感器融合** | LiDAR‑only 位姿估计、IMU‑融合平滑、6D 位姿估计、稀疏视觉‑LiDAR 搜索等 | Traj‑LO（LiDAR 连续时间轨迹）【2】；Invariant Smoothing（含 IMU 偏置）【5】；6D Pose Estimation 在车流物流中的工业评估【17】；Fast LiDAR‑Informed Visual Search【10】 |
| **智能控制 & 安全‑风险感知** | 基于 RL、分布式 RL、模仿学习的全身运动；风险感知的步态控制 | HumanMimic（Wasserstein 对抗模仿）【12】；Distributional PPO 风险感知步态（ANYmal）【16】；Hierarchical RL 与规划算子融合【15】 |
| **形态自适应与多形态机器人设计** | 模块化/可变形机器人的形态‑控制协同设计、进化搜索 | 对比控制器‑学习架构的形态无关方案【6】；Co‑Design Morphing Winged Drones【8】；Breadth‑First Search vs Random Query 的形态进化分析【25】；每日助理模块化机器人黑盒优化【13】 |
| **操作与放置（抓取/摆放）** | “放”任务、变形对象操作、非刚性接触感知 | SPOTS（语义 + 物理模拟的放置推理）【7】；DefGoalNet（从演示学习变形目标）【27】；Hydra Hand（模式切换的双模抓取）【18】；Tactile Contact Patch 估计用于稳放【32】 |
| **多模态指令与通用服务机器人** | 基于语言/视觉/语音的任务指令学习；自恢复的提示机制 | MUTEX（统一多模态任务规格学习）【22】；LLM 辅助的终身学习与人类协助规划（HALP）【23】；Self‑Recovery Prompting（RoboCup GPSR）【26】 |
| **仿真/训练平台与数据生成** | 真实‑仿真融合、合成数据、教育仿真 | HEROES（基于 Unreal 的应急机器人培训平台）【29】；MoDem‑V2（基于真实世界的视觉 MBRL）【14】 |

> **总体趋势**：  
> 1. **从模型驱动向学习驱动转变**——传统基于几何/动力学的规划仍是核心，但大量工作将 **深度学习、强化学习、分布式学习** 融入轨迹生成、姿态估计或行为模仿，以提升速度、鲁棒性或跨域适应性。  
> 2. **安全与风险显式建模**——风险感知（DPPO）、安全约束（RRT*‑based Safety）以及不确定性建模（heteroscedastic LiDAR）逐渐成为评估指标。  
> 3. **多模态交互与大模型的引入**——MUTEX、Self‑Recovery Prompting、LLM‑based lifelong learning 表明 **大语言模型/多模态变换器** 正成为机器人系统“理解指令”的新入口。  
> 4. **实时化、微秒级规划**——向量化采样（µs 级）与高效硬件无关的实现展示了 **运动规划在控制频率层面的可行性**。  
> 5. **形态可变与协同设计**——从模块化进化到形态‑控制共设计，显示了 **硬件可重构性** 与 **软件协同优化** 的融合趋势。

---

## Ⅱ. 代表性工作详细拆解  

### 1. 高效运动规划与安全约束  

| 编号 | 核心贡献 | 方法特点 | 任务场景 | 实验验证 |
|------|----------|----------|----------|----------|
| **[1] Efficient RRT*-based Safety‑Constrained Motion Planning for Continuum Robots** | 首次将 **RRT\*** 与 **机器人姿态安全约束** 融合，用于 **连续体机器人**（柔性、无限自由度）在 **动态障碍** 环境下的规划。 | - 在 RRT\* 采样节点上嵌入基于机器人姿态的安全约束；<br>- 参数化可迁移到不同连续体结构。 | 医疗微创手术、危险环境探测等需要高柔性的连续体系统。 | 在仿真中验证对多动障碍的快速轨迹生成；在两段式电缆驱动原型上进行实机测试，验证可行性。 |
| **[30] Motions in Microseconds via Vectorized Sampling‑Based Planning** | 通过 **细粒度并行化** 将采样规划的计算时间从 **毫秒‑秒级** 降到 **微秒‑千赫兹**，不依赖高端硬件。 | - 将前向运动学、碰撞检测等关键子步骤向量化；<br>- 适用于 7‑14 自由度机器人，兼容任何采样规划框架。 | 高速机器人控制、实时避障、在控制回路频率（>1 kHz）中直接嵌入规划。 | 在多种真实机器人模型上实验，展示 500× 以上加速；在单板计算机上亦实现毫秒级规划。 |
| **[19] Perception‑and‑Energy‑aware Motion Planning for UAV using Learning‑based Model under Heteroscedastic Uncertainty** | 首次将 **感知质量**（LiDAR）和 **能耗** 通过 **学习的异方差模型** 同时纳入 UAV 轨迹优化目标。 | - 预先在高保真模拟器中学习水平速度 → 能耗、LiDAR 不确定性映射；<br>- 在线求解加权综合成本。 | GNSS‑失效、能源受限的无人机任务（如灾后搜索）。 | 在光照逼真环境的仿真验证，可在保持感知精度的同时显著降低电池消耗。 |
| **[33] Integrating Higher‑Order Dynamics and Roadway‑Compliance into Constrained ILQR‑based Trajectory Planning for Autonomous Vehicles** | 在 CILQR 基础上加入 **曲率导数、纵向加减速 jerk** 等高阶动力学，并通过 **松弛对数 barrier** 处理可行性约束，确保 **车道合规**。 | - 将高阶导数写入成本/约束；<br>- 使用松弛 barrier 改善对初始轨迹的依赖。 | 城市道路自动驾驶，需兼顾舒适性、动态约束与车道规则。 | 仿真与实车实验表明在实时运行下能生成更平滑且符合法规的轨迹。 |

### 2. 单传感器/多传感器融合的状态估计  

| 编号 | 核心贡献 | 方法特点 | 任务场景 | 实验验证 |
|------|----------|----------|----------|----------|
| **[2] Traj‑LO** | 只使用 **LiDAR**，通过 **连续时间轨迹参数化** 恢复空间‑时间一致的运动，摆脱 IMU 依赖。 | - 将 LiDAR 点视为高频流；<br>- 采用简洁的连续时间模型（如 B‑样条）加几何约束与平滑正则。 | 无法使用 IMU 或 IMU 超出测量范围的高动态场景。 | 在公开数据集上对比传统 IMU‑LiDAR 融合方法，显示在极端运动下仍保持稳健；代码已开源。 |
| **[5] Invariant Smoothing for Localization: Including the IMU Biases** | 在 **Invariant Smoothing（IS）** 框架中引入 **Two‑Frames Group (TFG)**，显式建模 IMU 偏置，提升非线性优化的鲁棒性。 | - 采用 Lie 群方式保持误差状态的可变性；<br>- TFG 将偏置视为额外的状态块，仍满足 IS 条件。 | 车载或移动机器人在长时间运行中出现 IMU 偏置漂移的场景。 | 在 KITTI 数据集上对比传统平滑方法，在挑战性场景中表现更稳健。 |
| **[10] Fast LiDAR Informed Visual Search in Unseen Indoor Environments** | 将 **LiDAR + RGB 视觉** 的前置搜索与 **基于扫描的分类器** 结合，为未知室内环境的目标搜索提供 **场景先验**。 | - 前瞻性标记 “可能目标点” 形成搜索价值函数；<br>- 采用专家收集的地图‑无关训练数据。 | 机器人在无事先地图的室内环境中寻找特定物体（单/多目标）。 | 在 Spot 机器人实测，两种新环境中搜索时间显著低于基准；代码开源。 |
| **[17] Industrial Application of 6D Pose Estimation for Robotic Manipulation in Automotive Internal Logistics** | 搭建完整 **6D姿态估计流水线**（从合成数据生成到深度学习估计），评估在 **汽车内部物流** 场景的实用性。 | - 使用经济可扩展的 **真实‑合成** 数据生成；<br>- 对比 RGB 与 RGB‑D 方法的不确定性表现。 | 大规模零件搬运，需要快速部署新零件的姿态检测。 | 实验表明姿态精度已达工业需求，但 **不确定性估计** 仍是瓶颈；提供详细误差来源分析。 |

### 3. 智能控制、模仿学习与风险感知  

| 编号 | 核心贡献 | 方法特点 | 任务场景 | 实验验证 |
|------|----------|----------|----------|----------|
| **[12] HumanMimic** | 引入 **Wasserstein‑1 对抗模仿学习**，从人类动作数据中学习 **全身自然 locomotion** 与 **无缝切换**。 | - 通过 **primitive‑skeleton retargeting** 消除人机形态差异；<br>- 将 Wasserstein 判别器与 RL 结合，加入 **软边界约束** 防止模式坍塌。 | humanoid JAXON 机器人在站立、推倒恢复、深蹲行走、直腿行走、动态跑步等多种步态任务。 | 在仿真中实现多种行走模式；即使演示集中无过渡动作，机器人仍能自发产生平滑切换。 |
| **[16] Learning Risk‑Aware Quadrupedal Locomotion using Distributional Reinforcement Learning** | 采用 **Distributional PPO (DPPO)**，直接学习 **价值分布** 并通过风险度量调节行为，支持从 **风险规避** 到 **风险寻求** 的连续切换。 | - 不再只优化期望回报，而是估计整个回报分布；<br>- 单一风险参数即可调节机器人在冲撞、跌倒等情境下的保守程度。 | ANYmal 四足机器人在危险或未知地形的巡航任务。 | 在仿真与真实 ANYmal 实机上展示不同风险偏好下的步态表现，且无需重新设计奖励函数。 |
| **[15] Hierarchical Reinforcement Learning Based on Planning Operators** | 将 **符号规划算子（前置条件、后效）** 融入 **层次化 RL（SAC‑X）**，实现长时序任务（如堆叠）中的高效学习。 | - 高层算子既可做规划也可直接作为可复用子策略；<br>- 低层政策负责细粒度执行。 | 需要多步骤操作的堆叠、搬运任务。 | 成功堆叠完整立方体序列，整体成功率 97.2%，单子任务（抓取、提升、堆叠）均 > 85%；训练时间下降 68%。 |

### 4. 形态自适应、模块化与共设计  

| 编号 | 核心贡献 | 方法特点 | 任务场景 | 实验验证 |
|------|----------|----------|----------|----------|
| **[6] A comparison of controller architectures and learning mechanisms for arbitrary robot morphologies** | 对 **三种控制‑学习组合**（CPG‑EA、RL‑NN、NN‑EA）在 **未知形态的模块化机器人** 上进行系统对比。 | - CPG 受动物运动启发；<br>- RL‑NN 使用强化学习训练神经网络控制器；<br>- NN‑EA 采用演化算法进化神经网络。 | 形态随任务/环境变化的模块化机器人平台。 | 实验结果显示 **NN‑EA**（神经网络＋进化）在鲁棒性和效率上均优于传统 CPG 与纯 RL 方案。 |
| **[8] Co‑Design Optimisation of Morphing Topology and Control of Winged Drones** | 提出 **形态‑控制共设计** 框架：在 **多目标约束优化** 中同步搜索 **机翼拓扑、驱动关节、变形策略、控制参数**。 | - 通过多体动力学模型与轨迹优化耦合；<br>- 同时考虑能耗、任务完成时间等指标。 | 需要高机动性且能在空中变形的无人机（如救援、监视）。 | 在多任务飞行场景下，变形机翼无人机的能耗与任务时间均优于固定翼方案。 |
| **[13] Daily Assistive Modular Robot Design Based on Multi‑Objective Black‑Box Optimization** | 引入 **TPE（Tree‑structured Parzen Estimator）** 对 **模块化执行器** 的连杆布局、锁定/释放机制进行黑盒优化，实现 **“每日助理”** 机器人自动生成。 | - 目标：满足多目标坐标点、最小化扭矩；<br>- 机器人可在现场通过人类演示快速重新配置。 | 家庭护理、日常服务（搬动显示器、递送餐食等）。 | 实验展示机器人能够在不同任务间快速变形，完成搬运、递送等多样功能。 |
| **[25] Exploring Robot Morphology Spaces through Breadth‑First Search and Random Query** | 研究 **基因型‑表型映射查询机制**（BFS vs Random）对 **模块化机器人形态进化** 的影响。 | - 使用 CPPN 生成形体、张量网络控制器；<br>- 在 **Lamarckian** 与 **Darwinian** 进化框架下比较。 | 形态进化实验平台，关注多样性与收敛速度。 | BFS 在整体性能、收敛速度、形态多样性方面均优于 Random Query，尤其在 Lamarckian 系统中收敛更快。 |

### 5. 操作、放置与接触感知  

| 编号 | 核心贡献 | 方法特点 | 任务场景 | 实验验证 |
|------|----------|----------|----------|----------
