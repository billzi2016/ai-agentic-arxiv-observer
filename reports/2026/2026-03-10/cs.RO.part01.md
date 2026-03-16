# 2026-03-10 · cs.RO · Part 1/1

> 论文数：66 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑10 cs.RO 每日研究动态报告  

**总览**  
本期共收录 66 篇来自 **Computer Vision and Robotics (cs.RO)** 的最新预印本。围绕 **“自主移动、感知‑控制融合、数据‑中心学习、以及大语言模型在机器人中的落地”** 四大热点，形成了以下几大研究趋势：

| 趋势 | 代表方向 | 关键技术/关键词 |
|------|----------|----------------|
| 1️⃣ **多机/多足无人系统的全局规划与自适应控制** | UAV 编队、自动驾驶、四足/多足爬行、自动化赛车 | diffusion‑based 路径生成、APF 追踪、阻抗控制、风场建模、视觉‑辅助系统辨识、Topological Gap Identification |
| 2️⃣ **Vision‑Language‑Action (VLA) 体系的快速迭代与任务扩展** | 语言驱动的导航、操纵、拆解、驾驶风格 | LoRA‑Experts、Chain‑of‑Thought、进度感知、Skill‑Enhanced Agentic 框架、跨手指嵌入 |
| 3️⃣ **数据‑中心与示教‑驱动的学习范式** | 演示筛选、可移植遥操作、低成本机械平台 | Influence Functions、QoQ、TRIP‑Bag、XLeRobot、On‑board Jetson Orin、MORLAX |
| 4️⃣ **安全‑鲁棒的运动规划与不确定性建模** | 构形约束、Ergodic Coverage、SE(3) SVGD、风险‑受限 MPC、动态约束 | RM‑DeSKO、SOS 编程、MPPI、Stein Variational、DRAFTO |
| 5️⃣ **多模态感知数据集与新型传感器** | 3D 越野、环视视觉、Visuo‑Tactile、曲面光学 | STONE、MuxGel、NLiPsCalib、NanoBench、LiDAR‑AEKF |
| 6️⃣ **面向人机协同与机器人设计的仿真/交互平台** | 人体仿真、动作再现、康复、实验室自动化 | Embodied Human Simulation、TIMID、OA‑NBV、WESPR、Robot‑Assisted Chemical Dialysis |

下面按 **热点方向** 逐层展开，每个方向先给出 **共性总结**，随后列出对应论文的 **核心贡献、方法亮点、实验场景**，并在必要时指出 **相互区别**。所有专有名词、模型、数据集均保留原英文名称。

---

## 1️⃣ 多机/多足无人系统的全局规划与自适应控制  

### 共同技术脉络  
- **图像‑条件 Diffusion** 用于 **无映射全局轨迹生成**（[Imp‑Diffusion]），实现 **从 RGB 图像直接生成几何路径**。  
- **阻抗控制 + APF 追踪** 为 **软硬混合障碍规避** 提供实时反应。  
- **高滑移率主动激励**（[High‑Slip‑Ratio Control]）把 **高摩擦区的激励** 引入自动驾驶，结合 **Magic Formula** 与 **优化约束**。  
- **风场感知 + 代价感知规划**（[WESPR]）把 **几何感知 + 本地气象** 融入路径代价，提升 **湍流环境下的稳定飞行**。  
- **视觉‑辅助系统辨识**（[Vision‑augmented System Identification]）通过 **CNN‑derived 路面摩擦先验 + S4 时序模型**，加速 **Pacejka** 参数的在线辨识。  
- **多体协同赛车**（[Robust Spatiotemporal Motion Planning for Multi‑Agent Autonomous Racing]）采用 **Topological Gap Identification** 与 **加速 MPC (PTC‑solver)**，在 **F1TENTH** 实验中实现 **81 %+ 超车成功率**。  

### 代表论文详述  

| 编号 | 标题 | 关键方法 | 任务/实验 | 主要结果 |
|------|------|----------|----------|----------|
| **[1] ImpedanceDiffusion** | **Diffusion‑Based Global Path Planning for UAV Swarm Navigation with Generative Impedance Control** | - **双层架构**：图像‑条件 Diffusion 生成全局轨迹；APF‑based 反应层；VLM‑RAG 语义阻抗调节（90 % 检索准确）。<br>- **两种规划器**：Top‑view 长视野一次推理、FPV 短视野两阶段推理。 | 成功在 20 组静/动实验配置（100 次）中实现 **92 % 成功率**，在 **Crazyflie 2.1** 机群上 **零样本 sim‑to‑real** 部署。速度在硬/软障碍附近分别达到 **1.0‑1.2 m/s** 与 **0.6‑1.0 m/s**（Top‑view）以及 **1.4‑2.0 m/s** 与 **0.6‑1.6 m/s**（FPV）。 |
| **[6] High‑Slip‑Ratio Control** | **High‑Slip‑Ratio Control for Peak Tire‑Road Friction Estimation Using Automated Vehicles** | - **主动高滑移控制**：在空车运送阶段强制进入峰值摩擦区。<br>- **简化 Magic Formula** 本地拟合 + **约束最优控制**（兼顾轨迹跟踪、碰撞避免）。<br>- **Binning‑based 统计投影** 处理噪声与稀疏采样。 | 在闭环仿真及真实车辆实验中实现 **峰值 TRFC 的高精度估计**，并证明在 **安全前提下** 可在 **车队跟驰** 场景中执行。 |
| **[16] WESPR** | **Wind‑adaptive Energy‑Efficient Safe Perception & Planning for Robust Flight with Quadrotors** | - **几何感知 + 实时气象数据** → 估算局部 **风场**（≤10 s 推断）。<br>- **代价感知路径** 与 **控制策略自适应**（减小轨迹偏离 12.5‑58.7 %，提升稳定性 24.6 %）。 | 在 **Crazyflie** 采用湍流障碍赛道验证，显著降低最大轨迹偏差并提升控制鲁棒性。 |
| **[23] Vision‑augmented On‑Track System Identification** | **Vision‑augmented Online System Identification for Autonomous Racing via Attention‑Based Priors and Iterative Neural Correction** | - **MobileNetV3** 预测道路纹理 → **摩擦先验**（Warm‑start）。<br>- **S4 模型** 捕获时序残差，取代传统 MLP/RNN。<br>- **Nelder‑Mead** 迭代提取 **Pacejka** 参数。 | 与传统方法相比，摩擦估计误差降低 **76.1 %**，计算量削减 **85 FLOPs**；S4‑augmented框架将侧向力 RMSE 降低 **>60 %**。 |
| **[15] Robust Spatiotemporal Motion Planning for Multi‑Agent Autonomous Racing** | **Topological Gap Identification and Accelerated MPC** | - 通过 **稀疏高斯过程 (SGP)** 预测对手行为，构建 **动态占用走廊**。<br>- **线性时变 MPC** + 自研 **Pseudo‑Transient Continuation (PTC)** 求解器，实现 **高频（>50 Hz）** 控制。 | 在 **F1TENTH** 平台上，将 **总机动时间缩短 51.6 %**，超车成功率 **>81 %**，计算延迟降低 **20.3 %**。 |
| **[5] 3D UAV Trajectory Estimation and Classification from Internet Videos via Language Model** | **Zero‑Shot UAV Trajectory Generation from Online Videos** | - **语言驱动数据抓取** → 自动收集 UAV 视频。<br>- **跨模态标签生成**（无需人工标注）产生 3D 轨迹假设与 UAV 类型提示。<br>- **物理约束细化**（时间平滑、运动学一致性）。 | 在公开 3D UAV 基准上 **零样本迁移** 性能随网络规模线性提升，接近 SOTA，展示对 **反乌托邦（Anti‑UAV）** 场景的可行性。 |
| **[43] Lightweight 3D LiDAR‑Based UAV Tracking** | **Adaptive Extended Kalman Filtering for UAV Swarm Relative Positioning** | - **稀疏 3D LiDAR（Livox Mid‑360）** 结合 **AEKF** 动态调节噪声协方差。<br>- **恢复机制** 处理临时检测丢失。 | 在真实 **DJI F550** 演示中，针对激烈机动的追踪误差显著优于标准 Kalman 与粒子滤波，证明 **小型无人机在 GPS‑denied 环境** 可依赖单枚 LiDAR 完成可靠定位。 |
| **[46] NanoBench** | **Multi‑Task Benchmark for Nano‑Quadrotor System Identification, Control, and State Estimation** | - **全套同步数据**：Vicon 位姿、原始 IMU、EKF 估计、PID 控制内部状态、PWM、以及电池遥测（100 Hz）。<br>- **三大任务基准**：非线性系统辨识、闭环控制基准、机载状态估计。 | 首个提供 **纳米级（27 g）** 四旋翼 **驱动层面** 数据的公开数据集，为 **低惯性、低 Reynolds 数飞行** 的模型与控制研发提供标准。 |

#### 方向对比与亮点  
- **Diffusion‑based 轨迹生成**（[1]）实现 **无显式地图** 的全局路径，与传统基于点云或 SLAM 的方法形成鲜明对比。  
- **主动激励**（[6]）聚焦 **峰值摩擦** 估计，突破常规自然驾驶数据的 **滑移激励不足** 瓶颈。  
- **视觉先验**（[23]）和 **视觉‑风场感知**（[16]）展现 **感知→规划** 的闭环交互，覆盖 **路面摩擦** 与 **局部风场** 两大关键外部扰动。  
- **多机器人协同赛道**（[15]）在 **实时对手预测+占用走廊** 的层次化规划上，提供了 **竞争式运动** 的新范式。  

---

## 2️⃣ Vision‑Language‑Action (VLA) 体系的快速迭代与任务扩展  

### 共同技术脉络  
- **LoRA‑Experts**（[CORAL]）通过 **任务‑专属低秩适配** 实现 **参数零冲突、增量任务** 的终身学习。  
- **Chain‑of‑Thought（CoT） + Spatial Token**（[SPAN‑Nav]、[PM‑Nav]）把 **显式空间先验** 注入语言模型，实现 **更强的路径规划**。  
- **Progress‑Aware（See‑Plan‑Rewind, SPR）** 通过 **里程碑检测+回滚** 增强 **错误恢复** 能力。  
- **Skill‑Enhanced Agentic Framework**（[SELF‑VLA]、[StyleVLA]）在 **多风格/技能注入** 上加入 **物理一致性约束**。  
- **跨手部嵌入（XL‑VLA）** 与 **跨模态层级控制（DexHiL）** 解决 **不同机械臂/手** 的 **数据共享** 与 **人机协同**。  

### 代表性工作  

| 编号 | 标题 | 方法亮点 | 任务场景 | 实验/成果 |
|------|------|----------|----------|------------|
| **[9] PM‑Nav** | **Priori‑Map Guided Embodied Navigation in Functional Buildings** | - 将建筑 **先验地图→语义 priormap**；<br>- **层级 Chain‑of‑Thought Prompt** 引导精细路径规划；<br>- **多模型协同** 决策执行。 | 在 **功能建筑（FB）** 的语言驱动导航任务中，实验室自建 FB 数据集 | 相比 SG‑Nav / InstructNav **仿真提升 511 % / 1175 %**，真实世界提升 **650 % / 400 %**。 |
| **[12] SPAN‑Nav** | **Generalized Spatial Awareness for Versatile Vision‑Language Navigation** | - **单 token 空间先验**（occupancy 预测）<br>- **大规模 4.2M 占用标注** 跨室内外数据集<br>- **多任务共训练** 捕获通用空间线索。 | 多种 **Vision‑Language Navigation** 基准（Indoor/Outdoor） | 达到 **SOTA**，并在真实机器人实验中展示 **强鲁棒性**。 |
| **[20] See, Plan, Rewind (SPR)** | **Progress‑Aware VLA for Robust Manipulation** | - **连续进度检测** 并在失败时 **回滚** 到可恢复状态<br>- **无需额外数据/辅助模型** | LIBERO 系列操作基准（包含未见指令） | 相比 MolmoAct **提升 5 %**，在 LIBERO‑Plus OOD 场景中 **性能下降最小**。 |
| **[21] CORAL** | **Scalable Multi‑Task Robot Learning via LoRA Experts** | - **冻结 VLA 主干 + LoRA per‑task expert**，实现 **参数隔离** 与 **零推理开销**。<br>- **CORAL Manager** 动态路由语言指令至
