# 2026-01-29 · cs.RO · Part 1/1

> 论文数：39 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑29 cs.RO（机器人）研究动态报告**  
*数据来源：当天 arXiv cs.RO 类目共 39 篇论文（标题+摘要）*  

---

## 一、热点方向概览

| 序号 | 主题 | 代表性论文（编号） | 关键技术 / 应用 |
|------|------|-------------------|----------------|
| 1 | **辅助机器人与统一控制平台** | 1、7 | WheelArm‑Sim 跨模态仿真、Humanoid 预训练 ＋ 模型‑基学习微调 |
| 2 | **多模态感知与安全评估数据集** | 2、13、23、38 | InspecSafe‑V1、4D‑CAAL、GAZELOAD、GNSS + RoNIN 融合 |
| 3 | **鲁棒控制与动力学求解** | 3、5、6、10、39、22 | 风扰动‑MPC、Deep QP Safety Filter、层次主动调参、奇异度‑自由 Lie‑group 积分、Admittance + 视觉初始化、基于虚拟质心的 UAV 编队 |
| 4 | **大规模合成数据与仿真框架** | 12、30 | Nimbus 统一合成平台、mjlab 轻量 GPU‑加速学习框架 |
| 5 | **扩散模型与模块化策略的多任务操控** | 4、26、29、11、14、21、25、27 | Skill Mixture‑of‑Experts Diffusion、Variational Regularization、PocketDP3、Slot‑Based Object‑Centric Representation、DexTac、轻量化 Cloth‑RL、模块化软表面、手术 MoE |
| 6 | **Vision‑Language‑Action（VLA）与交互推理** | 9、16、18、20、32 | DSCD‑Nav 双姿态辩论导航、IROS 双过程室内导航、AIR‑VLA 空中操控基准、CoFreeVLA 自碰撞风险估计、DynamicVLA 动态对象操控 |
| 7 | **大模型驱动的规划与决策** | 24、15、31 | LLM‑驱动场景感知的自适应规划、MatchInformer 对遮挡目标的唯一匹配、sEMG 健康‑到‑中风少样本适配 |
| 8 | **硬件创新与新型驱动** | 28、17 | 宏尺度静电折纸电机、Spiking‑RL 低延迟空气曲棍球控制 |
| 9 | **人机交互、教育与设计** | 34、36、37 | 游戏化/基于游戏的机器人教育综述、Lantern 极简机器人对象平台、植物灵感的 HRI 设计 |
|10| **感知‑定位在特定场景的突破** | 33、35、38 | 农业 LiDAR 场景定位综述、非单调 Rearrangement 规划 ReloPush‑BOSS、城市峡谷多模态行人跟踪 |

总体来看，**多模态感知→安全评估、统一数据合成平台、基于大模型的跨场景推理、以及可扩展的模块化策略**是本日最活跃的三大趋势。

---

## 二、代表性工作及核心贡献（按主题分组）

### 1. 辅助机器人与统一控制平台  
| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|----------|-----------|
| **1** | *WheelArm‑Sim: A Manipulation and Navigation Combined Multimodal Synthetic Data Generation Simulator for Unified Control in Assistive Robotics* | 首次提出 **WheelArm** 概念——轮椅 + 机械臂的统一 Cyber‑Physical System；在 **Isaac Sim** 上实现多模态仿真数据生成；收集 13 项任务、232 条轨迹、67 783 条样本的统一控制数据集。 | 基于物理引擎的仿真管线；提供动作预测基线（mustard‑picking）。 | 数据集可驱动机器学习模型实现联动控制，展示了数据可用性。 |
| **7** | *Towards Bridging the Gap between Large‑Scale Pretraining and Efficient Finetuning for Humanoid Control* | 证实 **Soft Actor‑Critic (SAC)** 在大批量并行仿真下可完成 **Humanoid** 预训练并实现零样本部署；提出 **模型‑基学习** 作为微调阶段的探索手段，显著提升样本效率并避免随机探索风险。 | 大 batch、超高 Update‑to‑Data (UTD) 比例；在新环境使用 **确定性策略** 执行采样，**World Model** 负责探索。 | 在真实机器人上实现零样本行走；在新环境中使用模型‑基微调提升适应性。 |

> **解读**：这两篇工作分别从 **数据层**（统一仿真生成）和 **算法层**（大规模强化学习）提供了实现统一控制的完整链路，为未来的 **Assistive Robotics** 走向“一站式”提供了可复制的技术路线。

### 2. 多模态感知与安全评估数据集  

| 编号 | 论文标题 | 核心贡献 | 数据规模 / 特色 | 预期应用 |
|------|----------|----------|----------------|----------|
| **2** | *InspecSafe‑V1: A Multimodal Benchmark for Safety Assessment in Industrial Inspection Scenarios* | 首个 **真实工业现场** 的多模态安全评估基准；覆盖 5 类工业场景，41 台机器人、2 239 个检查点、5 013 条实例。提供 **7 种同步传感**（红外、音频、深度点云、雷达点云、气体、温度、湿度）以及像素级语义分割、场景描述和安全等级标签。 | 多模态、真实采集、细粒度标注 | 支撑跨模态异常检测、风险评估、工业基础模型训练。 |
| **13** | *4D‑CAAL: 4D Radar‑Camera Calibration and Auto‑Labeling for Autonomous Driving* | 设计 **双用途标定靶**（棋盘格 + 角反射器），实现 **4D雷达‑相机外参** 高精度标定；基于标定结果实现 **自动标注**（相机语义 → 雷达点云），显著降低手工标注工作量。 | 实验验证标定误差低于传统方法；自动标注提升数据生成效率。 | 推动 **多模态感知** 在自动驾驶中的快速迭代。 |
| **23** | *GAZELOAD: A Multimodal Eye‑Tracking Dataset for Mental Workload in Industrial Human‑Robot Collaboration* | 采集 **26 位受试者** 在两种协作机器人（UR5、Franka）下的眼动、环境光照、任务/机器人上下文等 7 种模态；提供 250 ms 窗口的眼动特征、环境日志以及 1‑10 级主观工作负荷评分。 | 细粒度时间同步、可用于 **工作负荷估计**、**跨模态特征学习**。 | 为工业 HRC 中的 **自适应交互**、**安全监控** 提供基准。 |
| **38** | *Accurate Pedestrian Tracking in Urban Canyons: A Multi‑Modal Fusion Approach* | 将 **GNSS** 与 **RoNIN**（学习惯性定位）通过 **粒子滤波** 融合，并利用地图空间先验进行概率匹配；在旧金山城镇峡谷 6 条路线实验，显著提升人行道定位与跨街误差。 | 多模态（GNSS+IMU+地图）+ PF 结构；对盲人/低视力用户具备实用价值。 | 城市导航、盲人助行、**多模态定位** 的典型案例。 |

> **趋势**：从 **单模态** 向 **多模态、真实标注** 的转变明显，且 **标定/自动标注** 技术（4D‑CAAL）正在降低高成本感知数据的获取门槛。

### 3. 鲁棒控制、动力学求解与运动规划  

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 实验重点 |
|------|----------|----------|----------|----------|
| **3** | *Disturbance‑Aware Flight Control of Robotic Gliding Blimp via Moving Mass Actuation* | 引入 **Moving‑Horizon Estimator (MHE)** 实时估计风扰动，反馈至 **Model Predictive Controller (MPC)**；利用 **2‑DoF 移动质量** 产生惯性 + 气动力矩，实现对 **风扰** 的主动补偿。 | MHE + MPC 的闭环结构；双向质量可同时控制姿态与航向。 | 实机在顺风、侧风条件下，对比 PID，姿态/航向误差显著降低。 |
| **5** | *Deep QP Safety Filter: Model‑free Learning for Reachability‑based Safety Filter* | 第一次 **模型无关** 学习 **Hamilton‑Jacobi (HJ) 可达性** 价值函数并嵌入 **二次规划 (QP)** 安全滤波层；采用 **收缩损失** 同时训练价值与梯度网络，理论上收敛至粘性解。 | 两个神经网络（价值、导数） + QP；适用于 **混合系统**。 | 在多种 RL 任务与混合动力系统上，显著降低安全失效率并提升最终回报。 |
| **6** | *HPTune: Hierarchical Proactive Tuning for Collision‑Free Model Predictive Control* | 将 **未执行的动作** 也纳入评估，实现 **层次主动调参**：快速层基于预测闭合速度 / 预测距离进行风险评估；慢层通过闭环反向传播对参数进行全局优化。并结合 **Doppler LiDAR** 提供障碍物速度信息。 | 双层调参 + 预测速度信息；在高保真模拟中实现更快收敛。 | 与基线 MPC 调参方法相比，碰撞规避成功率提升，规划更灵活。 |
| **10** | *Singularity‑Free Lie Group Integration and Geometrically Consistent Evaluation of Multibody System Models* | 提出 **Local‑Global Transition (LGT)** 映射，使 **Lie‑group 积分** 能直接接入 **传统绝对坐标** 动力学方程；兼容 **SO(3)×R³** 与 **SE(3)** 两种群结构，实现奇异性‑自由积分而无需大幅改动现有 MBS 代码。 | LGT 映射桥接局部 Lie 群坐标与全局绝对坐标；保持几何一致性。 | 在标准多体仿真基准上验证了积分精度与兼容性。 |
| **39** | *Admittance‑Based Motion Planning with Vision‑Guided Initialization for Robotic Manipulators in Self‑Driving Laboratories* | 将 **阻抗控制** 嵌入轨迹执行，使机器人在外力作用下可被 **实时重定向**；使用平面特征检测（同质变换 + 深度融合）提供 **视觉初始化** 的目标姿态。 | 视觉‑驱动初始轨迹 + 轨迹执行期间的阻抗调节；支持人机交互式“覆盖”。 | 在纹理平面检测实验中验证了安全、适应性与可操作性。 |
| **22** | *Flocking behavior for dynamic and complex swarm structures* | 基于 **虚拟质心 (Virtual Centroid)** 的编队算法，兼顾 **动态增删** 机器人数量和 **复杂形状** 轨迹；提供理论框架并在仿真/实机中实现复杂编队。 | 虚拟质心生成全局形状指令；局部交互实现结构维持。 | 实验显示在高自由度形状下仍能保持稳定编队。 |

> **解读**：**感知‑驱动的预测模型**（MHE、MPC、LiDAR‑Doppler、视觉初始化）正成为 **鲁棒控制** 的标准配套；而 **几何一致的积分** 与 **主动调参** 则在提升 **安全性** 与 **实时性** 方面发挥关键作用。

### 4. 大规模合成数据与仿真框架  

| 编号 | 论文标题 | 核心贡献 | 框架特性 |
|------|----------|----------|----------|
| **12** | *Nimbus: A Unified Embodied Synthetic Data Generation Framework* | 统一 **导航 + 操控** 合成流水线；四层模块化结构实现 **异步计划‑渲染‑存储**；提供 **全局负载均衡、分布式容错、渲染后端优化**；吞吐量提升 2‑3×。 | 支持 InternData 套件的大规模数据生成，是构建 **基础模型** 的生产级后端。 |
| **30** | *mjlab: A Lightweight Framework for GPU‑Accelerated Robot Learning* | 基
