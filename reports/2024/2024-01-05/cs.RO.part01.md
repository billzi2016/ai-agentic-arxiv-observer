# 2024-01-05 · cs.RO · Part 1/1

> 论文数：14 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑01‑05 cs.RO（机器人学）研究动态报告  

## 一、整体热点概览  

本日收录的 14 篇论文展示了 **机器人学** 正在向以下几个核心方向快速聚集：  

| 方向 | 代表性主题 | 关键技术/方法 | 主要应用场景 |
|------|-----------|--------------|--------------|
| **情感交互与社会机器人** | 机器人叙事引发同理心、动态角色适配、共享控制、信号设计 | affective narrative、flow theory、open‑world shared control、RoSiD 工具 | 长期多人协作、遥控化身、跨文化协作 |
| **感知‑导航‑指令的语言化** | 零‑shot 目标导航、基于对象的指令增强、RGB‑D SLAM 对比 | Voronoi 图 + LLM、MLLM、SLAM（RTAB‑Map / ORB‑SLAM3 / OpenVSLAM） | 家居服务、移动操作臂、无人机搜索 |
| **状态估计与反馈运动规划** | 不变 EKF、增量策略 iPolicy、模型预测控制、深度强化学习 | Right‑Invariant EKF、iPolicy、MPC、SAC / AIRL | 双足 humanoid、无人机编队、Formula SAE 赛道 |
| **机械结构与系统设计优化** | 线缆布局的多点中继、全向多旋翼姿态安全、数字滤波实现 | 黑箱多目标优化、姿态‑位置联合优化、Tustin 双线性变换 | 软体/腱驱动机器人、5G/6G 基站无人机、控制软件库 |
| **工具与平台** | 数字滤波软件实现、RoSiD 信号设计平台 | 基于 IHMC Open Robotics 的实现、交互式可视化平台 | 研究复现、快速原型、用户共创 |

> **科普提示**：  
> - **LLM（大语言模型）** 在机器人里并非只负责对话，它可以把地图、路径等信息转化为自然语言，帮助机器人进行“常识推理”。  
> - **Invariant EKF** 与普通 EKF 的区别在于它利用 Lie 群的数学结构，使得估计误差在姿态空间上保持不变，从而更稳健。  
> - **Zero‑Shot Navigation** 指机器人在没有针对新目标进行专门训练的情况下，通过通用知识直接完成寻找任务。

---

## 二、细分方向深度解读  

### 1. 情感交互与社会机器人  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 结果/评估 | 价值与趋势 |
|------|----------|----------|----------|-----------|------------|
| **[1]** | *Robot Vulnerability and the Elicitation of User Empathy* | 首次系统性检验机器人“情感叙事”对人类同理心的影响。 | 设计三类叙事（funny、sad、neutral），在机器人功能逐步衰减时同步询问帮助意愿。 | “sad”叙事显著提升帮助意愿和同理感；有机器人使用经验者更易帮助。 | 暗示短时情感叙事可增强人机合作，推动情感计算在服务机器人中的落地。 |
| **[7]** | *Integrating Flow Theory and Adaptive Robot Roles* | 建立融合 **flow experience（心流）** 理论的机器人角色自适应概念模型。 | 以层级目标（认知 & 情感子目标）驱动角色在 leader‑>follower 之间动态切换；考虑个人与群体因素。 | 通过概念分析阐明模型的可行性、局限性及在多人人机交互中的潜在应用。 | 为长期、多成员 HRI 提供理论框架，预示未来机器人将具备心理状态感知与角色调节能力。 |
| **[13]** | *Integrating Open-World Shared Control in Immersive Avatars* | 提出一种 **open‑world shared control** 框架，将直接、共享、全自动控制无缝融合于同一沉浸式界面。 | 通过最小化视野遮挡、统一交互手势，实现三种控制模式的即时切换。 | 人类实验（N=19）显示任务完成时间与可靠性均显著提升。 | 为远程操作化身提供更高效的控制策略，利于危险/难达环境的任务执行。 |
| **[14]** | *The RoSiD Tool: Empowering Users to Design Multimodal Signals* | 开发 **Robot Signal Design (RoSiD)** 可视化工具，让普通用户自行设定机器人沟通信号（视觉、声音、触觉等）。 | 基于参与式设计实验，验证用户能快速生成符合个人偏好的信号集合。 | 实验结果表明用户能够生成与自身沟通偏好一致的信号，实现个性化 HRC。 | 促进机器人“可定制”沟通策略的落地，迎合跨文化、跨环境的合作需求。 |

**共同点**：四篇工作均围绕**提升机器人在情感、认知与行为层面的亲和力**展开，侧重点分别是情感叙事、角色自适应、控制共享与信号共创。它们共同指出 **“机器人不是冷冰冰的执行器，而是需要通过情感、角色与沟通与人类形成协同”**。

**差异与亮点**  
- **[1]** 采用实验心理学手段（Mechanical Turk）对单次交互进行量化，提供明确的行为数据。  
- **[7]** 更侧重理论模型，涵盖多层次目标与群体动力学，面向 **长期** 多人交互。  
- **[13]** 把共享控制的技术实现与用户体验结合，验证了实际操作的效率提升。  
- **[14]** 从 **用户自定义** 出发，提供可视化工具，使机器人信号设计民主化。  

**趋势预测**：未来的社会机器人将 **融合情感叙事、角色适配与可定制的多模态信号**，并在交互界面层面实现 **无缝切换的共享控制**，实现更自然、长久的人机关系。

---

### 2. 感知、导航与语言化指令  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验平台/数据集 | 关键结果 |
|------|----------|----------|----------|----------------|----------|
| **[2]** | *VoroNav: Voronoi-based Zero-shot Object Navigation with Large Language Model* | 首个将 **Voronoi 图** 与 **LLM** 结合的 **Zero‑Shot Object Navigation** 框架。 | 构造 **Reduced Voronoi Graph** 从实时语义地图提取探索路径；将路径/远景描述转化为自然语言供 LLM 推理。 | HM3D、HSSD 两大室内/室外基准。 | 成功率提升 +2.8%（HM3D）/ +2.6%（HSSD），SPL（路径长度）提升约 +3.7%/ +3.8%。 |
| **[5]** | *Object-Centric Instruction Augmentation for Robotic Manipulation* | 提出 **Object‑Centric Instruction (OCI)** 框架，将 **对象位置信息** 融入语言指令。 | 使用 **Multi‑modal Large Language Model (MLLM)** 将视觉‑语言特征复用到操作策略网络；实现指令的**高信息密度**。 | 多种模拟与真实抓取/放置任务。 | 采用 OCI 的模仿学习政策在成功率、收敛速度上均显著优于仅文本指令的基线。 |
| **[6]** | *Comparative Evaluation of RGB‑D SLAM Methods for Humanoid Robot Localization and Mapping* | 首次针对 **SURENA‑V** 双足机器人的 **RGB‑D SLAM**（RTAB‑Map、ORB‑SLAM3、OpenVSLAM）进行系统对比。 | 采用 Intel RealSense D435，设定完整圆形路径进行定位与建图。 | 实验中测量 **ATE（绝对轨迹误差）** 与地图稠密度等指标。 | ORB‑SLAM3 ATE=0.1073（最佳），RTAB‑Map 提供最丰富的地图输出（稠密、OctoMap、占用栅格）。 |
| **[9]** | *iPolicy: Incremental Policy Algorithms for Feedback Motion Planning* | 首次在机器人运动规划中 **同步** 求解路径与反馈控制器。 | 将采样‑基方法与 **集合值最优控制（set‑valued optimal control）** 融合，利用 **异步价值迭代** 在增量构建的状态空间上生成反馈政策。 | 各类动力学系统（包括非完整约束）验证最优性与实时性。 | 在连续状态空间中理论证明收敛至最优值函数，数值实验显示与传统开放环规划相媲美的效率。 |
| **[10]** | *Model predictive altitude and velocity control in ergodic potential field directed multi‑UAV search* | 将 **二维遍历搜索（ergodic search）** 与 **模型预测控制（MPC）** 结合，实现 UAV 在起伏地形上的高度与速度协同优化。 | 在潜在场框架上加入 **多目标约束**（感知范围、能耗等），实时求解最优航迹。 | 仿真与真实地形模型实验。 | 通过动态调节高度提升感知覆盖，MPC 计算在毫秒级可实时执行。 |
| **[11]** | *Deep Reinforcement Learning for Local Path Following of an Autonomous Formula SAE Vehicle* | 探索 **深度强化学习（DRL）** 与 **逆强化学习（IRL）** 在 **Formula SAE** 赛道局部路径跟踪中的可行性。 | 应用 **Soft Actor‑Critic (SAC)** 与 **Adversarial Inverse Reinforcement Learning (AIRL)**，提出三种新奖励函数专为赛车场景设计。 | 先在仿真，再在真实小车上验证。 | 两种算法均成功学习到从锥体感知到转向指令的映射，实车实验显示可实现稳定的赛道跟随。 |

**共性分析**  
- **语言化**：**[2]** 与 **[5]** 将 **LLM / MLLM** 用作“桥梁”，把视觉/路径信息转成自然语言或富含位置信息的指令，解决“机器人懂语言、语言懂机器人”的双向理解。  
- **零训练 / 少样本**：**[2]** 通过 **Zero‑Shot** 设想机器人无需针对新目标的专门训练；**[5]** 利用通用的 MLLM 让指令即插即用。  
- **反馈式规划**：**[9]** 通过 **iPolicy** 在规划阶段即生成闭环控制器，与传统的“先规划后跟踪”形成对比，提升鲁棒性。  

**差异与亮点**  
- **[2]** 的创新在 **Voronoi‑based 探索图** 与 **LLM** 的协同推理，使得机器人能够利用常识“选择路口”。  
- **[5]** 强调 **对象位姿** 在语言指令中的显式表达，填补了指令缺乏空间信息的空白。  
- **[6]** 为 **humanoid** 平台提供了实测 SLAM 基准，对实际部署提供了选型依据。  
- **[9]** 在理论层面证明 **增量政策** 在连续空间中的最优性，为后续的实时反馈规划奠定基础。  
- **[10]** 把 **MPC** 与 **ergodic search** 结合，解决了 **多UAV** 在不平坦地形上的感知‑运动耦合问题。  
- **[11]** 将 **SAC / AIRL** 这两种前沿 RL 方法首次移植到 **赛道局部跟踪**，并提出赛道专用奖励函数，展示了 RL 在高速运动控制中的潜力。  

**趋势预测**  
- **语言模型+机器人感知** 将成为主流，尤其是 **LLM** 用于 **路径/任务推理** 与 **指令生成**。  
- **闭环/反馈式规划**（iPolicy）与 **模型预测控制** 的结合将提升 **不确定环境** 中的安全性与效率。  
- **Zero‑Shot** 与 **Few‑Shot** 能力的提升，使机器人在 **家庭、仓储、野外** 等开放环境中的部署成本大幅降低。

---

### 3. 状态估计、控制与安全  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/评估 | 关键发现 |
|------|----------|----------|----------|-----------|----------|
| **[4]** | *Kinematic Base State Estimation for Humanoid using Invariant Extended Kalman Filter* | 将 **右不变 EKF (RIEKF)** 引入 **Surena V** 双足机器人的基座状态估计。 | 状态在 **Lie 群 SE₄(3)** 上表达，融合 IMU 偏置与双足足端位置；预测利用 IMU，更新利用前向运动学。 | 在 Choreonoid 动态仿真中对比 **Quaternion‑EKF (QEKF)**。 | RIEKF 在定位漂移上显著降低，收敛速度更快，表明不变 EKF 对姿态‑位置耦合更鲁棒。 |
| **[8]** | *Omnidirectional Multi‑Rotor Aerial Vehicle Pose Optimization: A Novel Approach to Physical Layer Security* | 首次利用 **姿态‑位置联合优化** 抵御无线电 **jamming** 攻击。 | 针对 **omnidirectional MRAV**（可独立控制姿态），在 **最小 SINR** 最大化的约束下求解全局最优姿态。 | 对比传统 **波束成形** 方法，针对单个基站‑用户‑干扰者模型进行仿真。 | 优化后的 MRAV 姿态显著提升合法节点的 **SINR**，在物理层安全上提供了新的非天线手段。 |
| **[9]** | *iPolicy*（已在上表出现） | 同时生成路径与反馈控制器，兼具规划与控制的**闭环**特性。 | 结合采样‑基状态空间扩展与 **集合值最优控制**，实现 **增量价值迭代**。 | 多种动力学系统（包括非完整约束）实验验证。 | 在连续空间中收敛至全局最优值函数，展示了**实时反馈规划**的可实现性。 |
| **[10]** | *Model predictive altitude and velocity control*（已在上表出现） | 引入 **MPC** 进行高度‑速度联动控制，以适配地形变化。 | 在 **ergodic potential field** 框架下加入多约束优化，实现近实时求解。 | 仿真与真实地形测试。 | 控制能够实时调整，提升感知覆盖与搜索效率。 |
| **[11]** | *Deep Reinforcement Learning for Local Path Following*（已在上表出现） | 用 **DRL/IRL** 直接从锥体感知映射到转向指令，实现高速车辆的路径跟随。
