# 2021-09-10 · cs.RO · Part 1/1

> 论文数：32 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑09‑10 机器人学（cs.RO）每日研究动态报告  

**总体概览**  
本日汇总了 cs.RO（机器人学）板块共 32 篇最新论文，涵盖了路径规划、感知‑控制闭环、仿真‑真实迁移、软体与可穿戴机器人、多人协同、无人机建模与导航、以及人机交互等多条前沿研究脉络。总体来看，**“在不确定或动态环境中实现安全、实时的规划与控制”**仍是最热的研究主题；与此同时，**基于深度学习的模型增强（KNODE、Transformer、DRL）**、**可微分物理与实时仿真**、以及**多模态（空陆）系统的整体协同**等新兴方向正快速崛起。

以下报告按 **热点方向** 分类展开，每一方向先给出共性概括，再逐篇阐释各论文的核心贡献、方法要点、实验场景与创新点，并在“值得关注的趋势”中提出后续可能的研究演进。

---

## Ⅰ. 安全与不确定性下的路径规划与实时重规划  

### 1. 共性概括  
- **目标**：在存在移动障碍、感知噪声或动力学扰动的环境中，快速生成或修正机器人轨迹，使得碰撞概率被严格约束，同时兼顾计算效率。  
- **技术手段**：采样‑基 RRT/Anytime RRT 变体，*chance‑constrained*（概率约束）或 *utility‑map*（效用图）驱动的搜索；引入 **空间利用优化 (SUO)**、**多分辨率效用图**、**Fisher 信息矩阵约束**等启发式或信息论约束，以降低冲突和提升定位准确性。  
- **实验平台**：从二维/三维仿真、室内移动机器人（Toyota HSR、定制双模平台）到多机协同系统以及 UAV。  

### 2. 代表性工作  

| 论文 | 关键创新 | 场景/实验 | 主要结果 |
|------|----------|-----------|----------|
| **[1] Probabilistic Guaranteed Path Planning…** | 将 **Gaussian 障碍** 的概率约束转化为确定性约束，引入 **Chance‑constrained RRT**。 | 城市空中交通（Urban Air Mobility）模拟；不确定障碍。 | 在 22 分钟内完成一次仿真，满足设定的碰撞概率阈值。 |
| **[3] Optimizing Space Utilization for More Effective Multi‑Robot Path Planning** | 提出 **Space Utilization Optimization (SUO)** 作为分散式启发式，保持单路径最优同时显著降低路径冲突。 | 中、大规模离散地图的单次与持续（life‑long）路径规划。 | 计算时间大幅下降（冲突数减半），解的全局最优性提升。 |
| **[26] SMARRT: Self‑Repairing Motion‑Reactive Anytime RRT** | 结合 **局部可行性检查**、**树枝剪枝** 与 **多分辨率效用图**，实现动态障碍下的实时重规划。 | 动态障碍仿真（随机移动）。 | 与四种基线相比，旅行时间、重规划时间、成功率均有显著提升。 |
| **[30] Prioritized Planning for Cooperative Range‑Only Localization in Multi‑Robot Networks** | 在 **Fisher 信息矩阵 (FIM)** 优化约束下进行路径规划，保证网络几何配置利于基于距离的协作定位。 | 多机器人网络的定位任务。 | 最坏定位误差降低 42%，支持大规模机器人导航。 |
| **[7] Where Should I Look? Optimised Gaze Control…** | 首次提出 **智能视线控制**（优化相机朝向）以提升动态环境中的感知覆盖与碰撞规避。 | 动态障碍 2D/3D 场景，使用 Toyota HSR 实体机器人。 | 探索率提升 7.4×，碰撞‑自由轨迹成功率显著提升。 |
| **[27] Winding Through: Crowd Navigation via Topological Invariance** | 引入 **拓扑不变量** 表征机器人在人群中的“通过”动作，构造基于 **passing progress** 的代价函数并嵌入 MPC。 | 人群密集环境，使用自平衡机器人实测。 | 与最新基线相比，安全间距显著提升，运动效率保持竞争力。 |

### 3. 值得关注的趋势  
- **概率约束的可计算化**（如[1]的Gaussian to deterministic）正在向更一般的分布（非高斯）扩展。  
- **信息论约束（FIM）** 与 **空间利用（SUO）** 的融合可能成为多机器人协作定位与路径规划的统一框架。  
- **视线/感知规划**（[7]）开启了“感知‑规划协同”新方向，未来有望结合自适应传感器阵列（LiDAR+摄像头）实现更高维度的感知决策。  

---

## Ⅱ. 仿真‑真实迁移与可微分物理  

### 1. 共性概括  
- **核心难题**：机器人在真实世界的动力学误差、传感噪声导致的 **reality gap**。  
- **主流思路**：利用 **可微分物理引擎**、**神经微分方程 (KNODE)**、以及 **强化学习（RL）** 在仿真中学习，再通过实时梯度更新闭环校正模型。  
- **评价指标**：单轮迭代时间、误差降低比例、在真实硬件上的收敛速度。  

### 2. 代表性工作  

| 论文 | 创新点 | 实验平台 | 关键指标 |
|------|--------|----------|----------|
| **[2] Follow the Gradient: Crossing the Reality Gap using Differentiable Physics (RealityGrad)** | 首次将 **实时机器人rollout** 与 **可微分物理** 结合，实现 **sim2real** 与 **real2sim** 双向闭环；单次迭代 < 22 min，误差降 2/3。 | 6 DOF 串联机器人臂，桌面 PC。 | 时间与计算效率显著优于传统sim2real方法。 |
| **[13] KNODE‑MPC** | 将 **KNODE（知识驱动神经ODE）** 与 **MPC** 融合，形成 **Hybrid Model**（物理模型 + NN），并在四旋翼上对比 **GP** 基准。 | 四旋翼飞行实验，仿真与实机对比。 | 轨迹跟踪误差提升 60.2%（仿真），21%（实机）。 |
| **[22] Learning to Swarm with Knowledge‑Based Neural ODEs** | 用 **KNODE** 学习 **去中心化** 群体行为，仅需观测状态序列（无动作标签），实现对单机器人控制律的抽取并可推广至更大规模的群体。 | 2D/3D 群体聚集仿真。 | 训练高效，学得控制律能在更大 swarm 中复现同类行为。 |

### 3. 值得关注的趋势  
- **可微分仿真** 正从单一机器人扩展到 **多体协同**（如群体、双模）与 **软体/变形体**（后文的软体机器人）场景。  
- **KNODE** 类混合模型将在 **高维、非线性系统**（四旋翼、群体）中取代纯数据驱动或纯物理模型，成为 **MPC、强化学习** 的新核心。  

---

## Ⅲ. 多模态与软体机器人  

### 1. 软体/可调刚度技术  

| 论文 | 贡献 | 关键实验 |
|------|------|-----------|
| **[4] Jammkle: Fibre jamming 3D printed multi‑material tendons** | 首次将 **多材料 3D 打印** 与 **纤维阻尼（fibre jamming）** 结合，打造模块化 **可调刚度踝关节**；建立 **多物理场模型** 与实验验证。 | 将多个 Jammkle 单元装配至机器人踝，测试柔顺性、阻尼、防滑。 |
| **[24] Bodies Uncovered: Learning to Manipulate Real Blankets…** | 通过 **物理仿真**（可变形布料）加 **强化学习 / 自监督优化**，实现机器人在覆盖人体的毯子上进行局部揭露。 | 虚拟人体仿真 → 真实移动机械臂在假人身上揭露毯子。 |
| **[28] Natural Multicontact Walking…** | 将 **肌肉模型** 融入 **Hybrid Zero Dynamics (HZD)**，实现双腿假肢的 **自然多接触步态**，并通过 **运动捕捉+EMG** 验证自然性。 | 双驱动跨膝假肢 AMPRO3，2名受试者实验。 |

### 2. 空陆双模系统  

| 论文 | 贡献 | 关键实验 |
|------|------|-----------|
| **[6] Autonomous and Adaptive Navigation for Terrestrial‑Aerial Bimodal Vehicles** | 提出 **层级运动规划 + 统一运动控制** 框架，实现未知环境中 **低功耗** 的空陆切换，并在实机上验证 **7× 能耗降低**。 | 定制双模机器人（轮式+旋翼）实地试验。 |
| **[8] Range, Endurance, and Optimal Speed Estimates for Multicopters** | 基于 **Blade‑Element‑Momentum（BEM）理论**、电机模型、灰盒电池模型给出 **多旋翼航程、续航、最优速度** 的解析/纸面估算方法，误差 <1.3%。 | 实机实验（测试台+运动捕捉）验证至 65 km/h。 |

### 3. 值得关注的趋势  
- **3D 打印+多材料** 正在为 **可变刚度软体** 提供前所未有的自由度，未来可能与 **可微分物理** 结合，实现 **在线刚度自适应**。  
- **空陆双模** 的 **能耗感知规划** 与 **统一控制** 为城市物流、救灾等场景提供可行路径，预计会向 **多模态协同感知**（如 LiDAR+UWB）进一步扩展。  
- **生物动力学模型（肌肉）** 与 **机器人控制** 的耦合展示了 **仿人步态** 的可实现性，预示着 **可穿戴假肢** 与 **机器人辅助** 的新范式。  

---

## Ⅳ. 感知‑融合、SLAM 与定位  

### 1. 常规与持续式轨迹估计  

| 论文 | 方法要点 | 实验 |
|------|----------|------|
| **[5] CLINS: Continuous‑Time Trajectory Estimation for LiDAR‑Inertial System** | **非刚性配准** 连续时间轨迹模型 + **两状态校正** 解决闭环全局优化的计算瓶颈；去除 LiDAR 扫描运动畸变。 | 多公开数据集 + 自采集，显著提升在激烈运动下的定位精度。 |
| **[20] Error State EKF Multi‑Sensor Fusion for UAV Localization** | **ES‑EKF** 融合 IMU、LiDAR‑Cartographer SLAM、Intel T265 VO、Pozyx UWB；面向 **GPS/磁场缺失** 环境。 | 与 OptiTrack 真值对比，验证定位误差与控制闭环的鲁棒性。 |
| **[32] R3LIVE: Robust Real‑time RGB‑colored LiDAR‑Inertial‑Visual SLAM** | 双子系统：**FAST‑LIO** (LiDAR‑IMU) + **VIO** (视觉‑IMU)，通过 **帧‑到‑地图光度误差** 融合颜色信息；提供离线纹理化工具链。 | 实机多场景演示，鲁棒性与精度均优于主流 SLAM。 |

### 2. 语义对象 SLAM  

| 论文 | 创新点 | 成果 |
|------|--------|------|
| **[18] SO‑SLAM** | 引入 **比例尺度、对称纹理、平面支撑** 三大语义约束；提出更稳健的对象初始化与姿态细化优化。 | 在公开与自建数据集上显著提升对象级地图精度。 |

### 3. 方向感与姿态估计  

| 论文 | 方法 | 结果 |
|------|------|------|
| **[15] Heading Estimation Using UWB RSS and Gaussian Processes** | 用 **UWB RSS** 方向相关特性 + **Gaussian Process** 回归构建姿态模型，结合 **Gyro** 在 **IEKF** 中实现完整航向估计。 | 仅使用 UWB + 陀螺仪即可完成室内航向估计，克服磁场扰动。 |

### 4. 值得关注的趋势  
- **连续时间轨迹** 与 **非刚性配准**（[5]）为 **高速/动态 LiDAR** 提供了更自然的去畸变方案，预计将在 **自动驾驶** 与 **无人机** 中成为标准。  
- **多传感器融合** 正从 **状态估计** 向 **感知‑建图（RGB‑colored）** 融合演进，**R3LIVE** 的模块化设计为 **跨平台** 应用奠定了基础。  
- **语义约束**（[18]）与 **姿态估计**（[15]）的结合为 **室内智能导航**、**AR/VR** 等场景的高精度定位提供了可行路径。  

---

## Ⅴ. 学习驱动的控制与决策  

### 1. 视觉‑反馈与强化学习  

| 论文 | 目标 | 方法 | 实验 |
|------|------|------|------|
| **[12] Learning Visual Feedback Control for Dynamic Cloth Folding** | 解决 **动态折叠** 的高维柔体控制。 | 在仿真中使用 **RL** 学习策略 + **视觉反馈**，并通过 **材质随机化** 获得跨材料鲁棒性。 | 真实机器人成功折叠多种布料。 |
| **[25] Binarized P‑Network** | 将 **深度强化学习** 部署至 **FPGA** 边缘平台，实现图像输入的实时控制。 | **Binary CNN** + **Conservative Value Iteration** (稳健价值更新)。 | 在视觉追踪任务的仿真与真实机器人实验中验证。 |
| **[29] TERP: Reliable Planning in Uneven Outdoor Environments using Deep RL** | 通过 **注意力‑mask** 评估不平坦地形安全性，生成 **局部最小成本** 路径。 | **Elevation map + 目标姿态** → **注意力模块** → **两阶段 DRL**（注意力生成 + 轨迹生成）。 | Husky 机器人户外 4 m 高差实验，成功率提升 35%。 |

### 2. 规划‑Transformer 与模型‑预测  

| 论文 | 关键技术 | 场景 |
|------|----------|------|
| **[16] PlaTe: Visually‑Grounded Planning with Transformers in Procedural Tasks** | **Planning Transformer** 学习潜在状态‑动作空间，抑制长时序预测误差；在 **教学视频** 中提取人类决策流程。 | 实验在真实教学视频与 UR‑5 机器人上验证。 |
| **[13] KNODE‑MPC** | **Hybrid physical‑NN 模型**（KNODE）+ **MPC**，用于四旋翼轨迹跟踪。 | 实机比对传统 GP‑MPC，误差显著降低。 |

### 3. 约束推理与逆向学习  

| 论文 | 内容 | 结果 |
|
