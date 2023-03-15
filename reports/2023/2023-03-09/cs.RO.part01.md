# 2023-03-09 · cs.RO · Part 1/1

> 论文数：27 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2023‑03‑09   cs.RO（机器人）当日研究动态报告  

### Ⅰ、热点方向概览  

| 主体方向 | 涉及篇数 | 关键技术关键词 |
|----------|----------|----------------|
| **机器人运动与控制** | 1、6、9、17、21、25、27 | kinodynamics‑based pose optimization、Hybrid Zero Dynamics、Curriculum RL、Deep Functional Predictive Control、Compliance‑enabled contact formations |
| **感知、定位与地图构建** | 5、8、12、13、18、24 | 事件相机、Error‑State Kalman Filter、Virtual Inverse Perspective Mapping、Hybrid 2D/2.5D map、LiDAR 目标检测、Multi‑modal maritime dataset |
| **自主导航 & 多机器人协作** | 2、10、14、16、26 | 参数自动选择、Road‑side多传感器融合、precedence‑constrained TSP、Intent‑based DRL、SocialGym 2.0 |
| **人机交互与可解释性** | 3、7、11、23、20 | VQA + Genetic Algorithm、Behavior Trees、动态机器人角色、AR 可视化、可变自主层级 |
| **特殊平台与新型硬件** | 4、15、22、24 | 双旋翼‑轮式混合平台、Affordance + RL、CherryBot (筷子抓取)、海事数据集 |
| **数据集与基准** | 14、24 | 旅行商问题启发式、Pohang Canal Dataset |

> **科普小结**：本日的论文大体可以划分为三类——（1）**如何让机器人在复杂物理世界里更稳、更精准地移动**（运动控制、动力学、平衡、跌倒恢复等），（2）**如何让机器人“看见、理解、定位”**（新型视觉传感器、SLAM、地图融合、目标检测），以及（3）**如何让机器人“思考、协作、与人交互”**（强化学习自适应、行为树/AR 可视化、多人协同）。这些方向相互交叉，构成当前机器人研究的主流趋势。

---

### Ⅱ、代表性工作详述（按方向组织）

#### 1. 运动控制与动力学建模  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|----------|-----------|
| **[1] Kinodynamics-based Pose Optimization for Humanoid Loco‑manipulation** | 提出 **kinodynamics‑based pose 优化 + loco‑manipulation Model Predictive Control (MPC)** 的闭环框架，实现 humanoid 推重物（最高 20 kg，约为机器人自重的 118 %）。 pose 优化在 250 ms 内求解的 **非线性规划 (NLP)**，并可在 120 N 的横向冲击后自行恢复。 | 将 **物体‑机器人动力学模型**、机器人自身 **运动学约束** 与 **物体参数** 统一进 pose 规划；MPC 用推力与地面反作用力的协同控制保证推行与行走同步。 |
| **[6] Hybrid Zero Dynamics Control for Bipedal Walking with a Non‑Instantaneous Double Support Phase** | 将 **Hybrid Zero Dynamics (HZD)** 扩展到 **非瞬时双支撑相 (DSP)**，提出 **三种控制器**（欠驱动、完全驱动、过驱动）并通过离线数值优化获得能耗最小的步态。实验显示 **欠驱动 DSP** 最省能，**过驱动/全驱动** 则显著提升步态稳定性。 | 解决传统 HZD 只能假设 DSP 为瞬时的局限；利用 **连续 SSP 与 DSP**，通过 **事件模型** 处理相切换；提出 **能量效率 vs 稳定性** 的设计权衡。 |
| **[9] GOATS: Goal Sampling Adaptation for Scooping with Curriculum Reinforcement Learning** | 将 **机器人水体舀取** 建模为 **goal‑conditioned RL**，并提出 **Goal Sampling Adaptation for Scooping (GOATS)**：在 **position goal** 与 **water amount goal** 上做 **goal‑factorized reward** 与 **分层 curriculum**（插值目标分布），实现对 1000 种不同初始水态的鲁棒舀取。实测在仿真中误差 5.46 %（碗）/8.71 %（桶），并成功迁移到真实机器人。 | 创新 **双模态目标空间**（位置 + 体积）与 **自适应目标采样** 以缓解目标空间稀疏；利用 **curriculum learning** 逐步提升难度。 |
| **[17] Deep Functional Predictive Control for Strawberry Cluster Manipulation using Tactile Prediction** | 基于 **tactile prediction模型**（前向神经网络）预测草莓茎在指尖的未来运动，将其嵌入 **Deep Functional Predictive Control (d‑FPC)**，在 3 D 推动轨迹上实现对茎端的精准控制。实验证明在真实机器人上可稳定推动草莓，展示了 **感知‑控制闭环** 的新思路。 | 将 **触觉预测** 视作 **功能模型**，在 **预测视域**（horizon）内直接优化控制指令；突破了传统只靠视觉或力控的限制。 |
| **[21] Learning Arm‑Assisted Fall Damage Reduction and Recovery for Legged Mobile Manipulators** | 利用 **Asymmetric Actor‑Critic** 结构训练 **time‑invariant policy**（时间不变）并配合 **time‑varying reward**，让机械臂在跌倒瞬间帮助减冲击并协助恢复姿态。仿真恢复率 98.9 %，显著降低基座冲击脉冲、关节内部力峰值，已在 **ALMA** 硬件上进行大规模实测。 | 将 **臂‑腿协同** 的跌倒恢复抽象为 **强化学习** 问题；采用 **不对称 critic** 提升学习效率；实现 **端到端** 的跌倒‑恢复闭环。 |
| **[25] Towards Generalized Robot Assembly through Compliance‑Enabled Contact Formations** | 通过 **Compliance‑Enabled Contact Formations** 把接触约束抽象为 **degrees‑of‑freedom 限制**，在不显式估计单点接触位置的情况下，依据 **力/力矩** 监测动态调节 **约束获取、保持或释放**。在 **<0.25 mm** 公差的插入任务（圆柱、非圆柱、插头）上取得成功。 | 用 **柔顺性** 替代高精度接触建模，降低对 **接触位置/摩擦系数** 的依赖；提供 **通用插入** 的硬件‑软件 框架。 |
| **[27] KGNv2: Separating Scale and Pose Prediction for Keypoint‑based 6‑DoF Grasp Synthesis on RGB‑D input** | 新的 **keypoint‑based grasp 生成网络** 同时预测 **关键点位置** 与 **相机尺度**，并重新设计 **keypoint 输出空间** 以降低 **PnP** 对关键点噪声的敏感度。对合成对象训练后，能够在真实机器人上实现 **6‑DoF 抓取**，较基线提升显著。 | 通过 **尺度‑姿态解耦** 降低关键点误差对最终抓姿的影响；证明 **sim‑to‑real** 能力。 |

**共同点与趋势**  
- **动态模型与学习结合**：从传统动力学（[1]、[6]）到深度预测与强化学习（[9]、[17]、[21]），研究者普遍尝试让模型化信息与数据驱动的适应性共存。  
- **柔顺性/力感知的崛起**：[17] 与 [25] 把触觉/柔顺性直接嵌入控制回路，表明“感知‑控制闭环”正在从视觉向触觉扩展。  
- **多目标/多模态任务**：舀水（[9]）和抓取不稳定目标（[22]）等工作展示了 **同时满足位置与力度/体积目标** 的需求，驱动了 **goal‑factorized** 及 **多任务 RL** 的方法创新。  

---

#### 2. 感知、定位与地图构建  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|----------|-----------|
| **[5] Stereo Event‑based Visual‑Inertial Odometry** | 首个 **Stereo Event‑camera + IMU** 的 **Error‑State Kalman Filter (ESKF)** 前端，使用 **半稠密 3D 边缘对齐** 与 **IMU 中值积分** 融合，实现 **real‑time**（CPU）运行，精度优于现有 **event‑based VO** 基准。 | 充分利用 **事件相机的低延迟、无模糊、HDR** 特性；提出 **边缘对齐的半稠密映射** 作为视觉约束。 |
| **[8] Virtual Inverse Perspective Mapping for Simultaneous Pose and Motion Estimation** | 针对装载在地面机器人上的 **单目摄像头**，提出 **虚拟逆透视映射 (IPM)** 用于消除透视误差，结合 **特征+图像配准** 与 **几何 bundle adjustment** 同时估计 **姿态 (pitch/roll)** 与 **位移**，误差分别约 1° 与 0.3 mm。 | 将 **IPM** 融入 **图像配准**，实现 **累计误差 0** 的直接地面坐标估计；适用于 **相机高度固定、地面平坦** 的场景。 |
| **[12] SLAMesh: Real‑time LiDAR Simultaneous Localization and Meshing** | 首个 **仅 CPU** 的 **LiDAR SLAM** 系统，能够 **边定位边实时生成网格地图**（Gaussian Process 重建），运行约 **40 Hz**，定位与网格精度均优于 **TSDF** 与 **Poisson** 基准。 | **直接网格化策略** + **高斯过程** 实现 **快速建图–配准–更新** 的闭环；打破 “后处理‑网格” 的二步流程。 |
| **[18] Onboard LiDAR‑based Flying Object Detection** | 在搭载 **3D LiDAR** 的自主 UAV 上实现 **飞行目标（微型 UAV）检测与定位**，采用 **3‑D 占用体素映射 + 聚类‑跟踪**，在 20 m 范围内实现 **近 100 % 召回率、0.2 m 定位误差、20 ms 延迟**。 | 通过 **体素占用图** 抑制噪声、增强鲁棒性；**多目标聚类跟踪** 消除误报，满足 **高速拦截** 需求。 |
| **[24] Pohang Canal Dataset** | 提供 **多模态海事数据集**（立体摄像头、红外、全向摄像头、3×LiDAR、雷达、GPS、姿态参考），覆盖 **7.5 km** 的狭窄运河、港口与近海环境，包含多种天气与光照条件，供 **海上自主导航** 研究使用。 | 系统化的 **传感器同步、标注与开放下载**，填补海事机器人感知数据的空白。 |
| **[14] A Convex Hull Cheapest Insertion Heuristic for Precedence Constrained Traveling Salesperson Problems** | 将经典 **convex hull cheapest insertion** 启发式扩展到 **precedence‑constrained TSP / Sequential Ordering Problem**，在 TSPLIB 加先后约束的基准上相较 **Nearest Neighbor** 在 **97 %** 实例中获更好解，尤其适用于 **取货‑送货** 场景。 | 在启发式层面加入 **先后约束检查**，保持 O(N²) 复杂度，兼顾 **计算速度** 与 **解质量**。 |

**共同点与趋势**  
- **事件相机 + IMU** 正在从 **单目** 向 **双目** 扩展，提供 **更稳健的6‑DoF 位姿估计**（[5]）。  
- **实时网格化**（[12]）与 **逆透视消除累计误差**（[8]）显示出 **地图密度** 与 **定位精度** 的双向提升正在同步进行。  
- **LiDAR‑only** 的**飞行体检测**（[18]）证明 **3‑D 点云** 已足以完成高速、低延迟的动态目标感知，对 **多机协同拦截** 具备直接的工业化价值。  
- **多模态海事数据集**（[24]）的发布，将推动 **水面/水下机器人** 的感知算法研发，形成与陆地/空中数据集相呼应的生态。  

---

#### 3. 多机器人协同与自主路径规划  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|----------|-----------|
| **[2] Learned Parameter Selection for Robotic Information Gathering** | 用 **强化学习 (RL) 代理** 在每轮 **信息路径规划** 中自动选择 **规划器参数**，实现比端到端 RL 提升 **9.53 %** 的累计奖励；在真实场景下验证可直接用于 **环境监测** 机器人。 | 将 **元参数调节** 与 **信息规划** 融合，解决普通用户难以手动调参的问题。 |
| **[16] Intent‑based Deep Reinforcement Learning for Multi‑agent Informative Path Planning** | 采用 **attention‑based 神经网络** 让每个 agent 共享 **意图分布**（未来位置预测），并利用注意力挑选可靠预测，实现 **去中心化** 的 MAIPP；在通信受限情况下仍保持高信息增益。 | **意图共享 + attention** 机制在不确定预测下提升协作效率；对比多种基线显示显著优势。 |
| **[10] RMMDet: Road‑Side Multitype and Multigroup Sensor Detection System for Autonomous Driving** | 在 **ROS** 虚拟环境中实现 **摄像头‑雷达‑LiDAR** 的 **result‑level 融合**
