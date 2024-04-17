# 2024-04-11 · cs.RO · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑04‑11 cs.RO 每日研究动态报告  

**摘要**：本日共收录 23 篇机器人（Robotics）最新论文，围绕 **“数据高效学习”**、**“安全/高效轨迹规划”**、**“接触与柔顺高级操控”**、**“人机协作与认知”**、**“多机器人协同与风险感知”**、**“感知‑定位‑SLAM”**、**“自动驾驶长尾场景”**、**“跨域艺术／软体机器人”** 等八大热点展开。以下对每个方向进行系统归纳，重点阐释各篇论文的技术贡献、方法特点、任务场景以及实验验证，帮助非专业读者快速把握前沿脉络。

---

## 1. 热点方向概览  

| 方向 | 关键技术关键词 | 代表性论文（序号） |
|------|----------------|-------------------|
| 数据高效示教 & 通用机器人学习 | AdaDemo、在线示教扩展、模仿学习、多任务策略 | 1 |
| 安全/高效轨迹规划 & 避障 | FaSTrack、DeepReach、动态 DV‑graph、jerk‑约束、凸/非凸优化、可视性代价图 | 2、3、10、16、20、21 |
| 接触/柔顺高级操控 | extrinsic manipulation、contact retargeting、dual‑quaternion、Cable‑driven、QuasiSim、软体婴儿机器人 | 4、8、9、22、23 |
| 人机协作与认知 | 人机交互手势/力反馈、老年护理社交机器人、LLM/VLM 低层感知、Diffusion 视角迁移、PDDL 生成 | 5、6、11、12、13、14、15 |
| 多机器人协同 & 风险感知 | 危险区建模、感知/通信攻击、观测位置代价图 | 19、16 |
| 感知‑定位‑SLAM | 2D‑LiDAR‑IMU‑Wheel 融合、线约束、全局回环、点云障碍检测 | 10、13 |
| 自动驾驶长尾场景 & 基础模型规划 | interPlan 基准、LLM‑行为规划、混合规则‑LLM 规划 | 7 |
| 跨域艺术/软体机器人设计 | 现场艺术表演、软‑硬混合机器人、可更换故障点 | 17、23 |

> **共同趋势**：① **基础模型（LLM/VLM）从高层语义向低层感知渗透**（论文 12、15、7）；② **通过可微分模拟或深度近似实现“数据‑模型‑控制”闭环**（AdaDemo、DeepReach、QuasiSim、Differentiable Rendering）；③ **安全性与实时性通过凸/半凸优化或可解释的代价构造实现**（FaSTrack、Interactive‑FAR、jerk‑约束 TOTP、on‑orbit 碰撞回避）；④ **多任务、多模态、跨域实验（老年护理、艺术表演、软体婴儿）逐步从实验室转向真实场景**。

---

## 2. 代表性工作详述  

### 2.1 数据高效示教与通用机器人学习  
**[1] AdaDemo: Data‑Efficient Demonstration Expansion for Generalist Robotic Agent**  
- **核心贡献**：提出 **AdaDemo（Adaptive Online Demonstration Expansion）** 框架，在多任务策略学习过程中 **主动、连续地扩充示教数据**，只在现有策略表现弱点的状态采集新示教，从而显著提升数据利用率。  
- **方法特点**：基于策略评估的弱点检测，使用在线采集的机器人执行与人类示教相结合的 **主动学习** 机制；示教数据在 **RLBench** 与 **Adroit** 两大基准的 22 项任务上持续迭代。  
- **实验结果**：在相同示教预算下，AdaDemo 达到比传统离线收集更高的成功率和收敛速度，验证了 **“少量高质量示教”** 能够支撑通用机器人的多任务学习。  

> **意义**：为大规模通用机器人学习提供了 **数据效率的系统性解决方案**，对后续使用大语言/视觉模型生成示教的研究具有天然兼容性。

### 2.2 安全/高效轨迹规划与避障  

| 论文 | 方法概览 | 安全/实时特性 | 实验验证 |
|------|----------|----------------|----------|
| **[2] Parameterized Fast and Safe Tracking (FaSTrack) using DeepReach** | 将 **DeepReach**（可微分的 HJ 可达性近似）用于 **参数化控制边界** 的价值函数学习；在规划层保留 HJ 的安全保底，同时通过参数化实现 **在线调节速度‑误差权衡**。 | HJ 可达性提供 **严格的碰撞安全保证**；深度近似大幅降低离线 DP 计算时间；可在未知环境中实时更新。 | 两个移动机器人例子 + 基准对比，展示 **求解速度提升、保持安全**。 |
| **[3] Interactive‑FAR** | 构建 **动态 Directed Visibility Graph（DV‑graph）** 用于全局路径搜索；引入 **交互式障碍搬移** 与 **感知反馈实时重规划**（毫秒级）。 | 通过主动移动障碍物、更新障碍可搬性（affordance）实现 **“避障+改造环境”** 双重安全。 | 实验显示平均 **旅行时间降低 33%**、路径效率提升 **49%**，相较传统方法快几个数量级。 |
| **[20] On the Performance of Jerk‑Constrained Time‑Optimal Trajectory Planning for Industrial Manipulators** | 将 **三阶（jerk）约束** 纳入 **时间最优轨迹规划（TOTP）**；利用 **凸化不等式** 形成保守约束并通过 **n 维顺序线性规划（SLP）** 迭代求解。 | 解决了 **非凸三阶约束的可解性**，保证加速度、 jerk 连续，提升 **能效、机械寿命**。 | 在真实工业机械臂上对比 **有/无 jerk 限制**，显示峰值功率下降、跟踪误差更小。 |
| **[21] A Novel Optimization‑Based Collision Avoidance For Autonomous On‑Orbit Assembly** | 将 **椭圆/多面体对象** 表示为 **凸紧集的实值凸函数**，利用 **凸优化的最优性条件** 转化为 **可微分约束**，直接嵌入轨迹最优控制问题。 | 约束非保守、计算上 **凸**，解决传统非凸、不可微的空间碰撞避免难题。 | 两个轨道装配场景实验展示 **紧凑环境下的最优非保守轨迹**。 |
| **[16] Estimating Visibility from Alternate Perspectives for Motion Planning with Occlusions** | 为每个可能的观测位置生成 **可视性代价图**，代价值为 **访问该位置可获取的环境信息量**；通过 **全局代价聚合** 替代对每个遮挡单独计分的冲突式方法。 | 统一视角代价避免局部冲突，提高 **在遮挡密集环境中的安全性** 与 **信息收获**。 | 在城市街道和室内模拟中验证可显著降低因遮挡导致的碰撞风险。 |
| **[10] 2DLIW‑SLAM** | 将 **2D LiDAR、IMU、轮速计** 紧耦合前端，利用 **点‑线提取 + 线‑线约束** 解决室内结构退化；全局 **基于特征点匹配的回环检测** 提升全局一致性。 | 在低预算 2D‑LiDAR 场景中提供 **实时、鲁棒的定位**，尤其在 **几何相似、退化环境** 下仍保持低误差。 | 与 **Cartographer** 对比，误差更低、对退化更稳健。 |
| **[13] Point cloud obstacle detection with the map filtration** | 轻量级点云管线 **基于地图过滤**，针对计算资源受限的嵌入式平台；在 Brno 实验室数据集与真实机器人上均实现 **毫秒级检测**。 | 兼顾 **实时性** 与 **检测精度**，可替代重型 3D 检测器。 | 与几种 3D 检测器对比，耗时显著降低且保持相似召回率。 |

> **总体评价**：本批论文在 **安全性**（HJ 可达性、凸约束、可视性代价）与 **实时性**（DV‑graph、SLP、凸优化、轻量化点云）之间展开多维度平衡；**参数化**（FaSTrack、Interactive‑FAR）与 **可微分近似**（DeepReach）为 **在线自适应** 提供了算法基础。

### 2.3 接触与柔顺高级操控  

| 论文 | 任务/场景 | 创新点 | 实验 |
|------|-----------|--------|------|
| **[4] One‑Shot Transfer of Long‑Horizon Extrinsic Manipulation Through Contact Retargeting** | 使用环境接触（extrinsic manipulation）完成 **长时序（最多 4 个 primitive）** 操作；通过 **接触约束重定向** 将单一演示迁移至 **10 种物体、6 种环境**。 | 建立 **短时程目标‑条件 primitive 库 + 接触状态约束**；利用逆运动学生成中间目标；实现 **80.5%** 硬件成功率。 | 7+1 DoF 机械臂实验验证；对不同演示的鲁棒性分析。 |
| **[8] Differentiable Rendering as a Way to Program Cable‑Driven Soft Robots** | 软体 **cable‑driven** 机器人在 **点达、抓取、避障** 三任务上的控制参数学习。 | 利用 **可微分渲染** 在数字双体（digital twin）中直接对渲染图像求梯度，省去显式标记点与追踪。 | 仿真实验展示任务完成度，验证方法对复杂柔顺动力学的适用性。 |
| **[9] Dual Quaternion Control of UAVs with Cable‑suspended Load** | UAV 携带 **cable‑suspended** 负载的 **提升** 与 **轨迹跟踪**。 | 首次使用 **双四元数（dual quaternion）** 表示 UAV‑负载耦合动力学，实现 **紧凑、统一** 的控制律；仿真验证**精度、鲁棒性**。 | 通过多场景仿真展示误差收敛与负载姿态保持。 |
| **[22] QuasiSim: Parameterized Quasi‑Physical Simulators for Dexterous Manipulations Transfer** | 将 **人类手部动作** 转移到 **dexterous 机器人手**，面对 **高约束、离散动力学**。 | 设计 **参数化准物理模拟器 + 物理课程（curriculum）**，从 **易优化‑低保真** 渐进到 **高保真**；在每级模拟中进行优化。 | 在高保真模拟中成功追踪复杂手势，成功率比最佳基线提升 **>11%**。 |
| **[23] Towards a Robust Soft Baby Robot With Rich Interaction Ability for Advanced Machine Learning Algorithms** | 为 **强化学习/RL** 提供 **高鲁棒、传感丰富** 的软体‑硬混合机器人肢体。 | 采用 **软‑硬混合结构 + 全摄像头感知**，实现 **模块化可替换故障点**；在两种最新 RL 算法上完成 **目标寻踪**，即使在模拟传感失效下仍保持学习。 | 真实原型实验表明 **少量人工干预** 能完成 **数千次** 试验循环。 |

> **共同技术走向**：**可微分/参数化仿真**（Differentiable Rendering、QuasiSim）以及 **几何代数（dual quaternion）** 成为 **高维柔顺/接触控制** 的核心工具；**接触约束的重定向** 为 **长时序任务的“一次示教”** 提供了新的迁移思路。

### 2.4 人机协作、社交与认知  

| 论文 | 场景 | 关键技术 | 结果 |
|------|------|----------|------|
| **[5] Model Predictive Trajectory Planning for Human‑Robot Handovers** | 7‑DoF 机械臂与人类的 **手部交接**。 | 基于 **路径‑进度** 的 MPC，使用 **Gaussian Process 回归** 预测交接位置，动态调节 **路径偏差界**。 | 实验展示系统在不同人类运动模式下均能平稳、快速完成交接。 |
| **[6] Socially Pertinent Robots in Gerontological Healthcare** | 巴黎老年护理日间中心的 **全尺寸类人机器人**。 | 完整 **软硬件架构（H2020 SPRING）**，真实用户两轮实验，评估 **接受度（AES）** 与 **可用性（SUS）**。 | 超过 **60 位** 使用者中，接受度与可用性均显著高于传统社交机器人，特别是对 **环境杂乱度** 的鲁棒性。 |
| **[11] Safe haptic teleoperations of admittance controlled robots with virtualization of the force feedback** | 远程 **黑板书写**（模拟精细手写）。 |
