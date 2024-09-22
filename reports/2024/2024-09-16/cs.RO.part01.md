# 2024-09-16 · cs.RO · Part 1/1

> 论文数：68 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑09‑16 机器人学（cs.RO）研究动态报告  
**共 68 篇论文**（第 1/1 部分）

> 本报告严格依据各篇摘要撰写，所有专有名词、模型、数据集、方法名称均保留原英文形式，力求信息完整、可读性强，兼顾专业性与科普性。  

---

## Ⅰ. 本日热点方向概览  

| 热点方向 | 涉及篇数 | 主要技术/概念 | 代表性论文 |
|---|---|---|---|
| **感知与定位（SLAM / VIO / 磁导航）** | 7 | 磁力计融合、宽视角、子图加入、磁异常、雷达、主动深度完成、Gaussian Splatting | [1] Enhancing Visual Inertial SLAM with Magnetic Measurements、[26] P2U‑SLAM、[29] LiLoc、[48] Global Uncertainty‑Aware Planning for Magnetic Anomaly‑Based Navigation、[55] Radar Teach and Repeat、[33] SteeredMarigold、[35] BEINGS |
| **碰撞检测、物理交互与安全控制** | 9 | 硬件加速光线追踪、主动 RCC、控制障碍函数（CBF）、安全梯度、交互力模型、MPC‑Quaternion、层次避障 | [2] Hardware‑Accelerated Ray Tracing for Collision Detection、[18] Active Remote Center of Compliance、[24] Multi‑Agent Obstacle Avoidance using Velocity Obstacles and Control Barrier Functions、[5] Quaternion‑Based MPC for Legged Robots、[37] Safety‑critical Locomotion of Biped Robots、[44] Hybrid Artificial Potential Field with Wall‑Follower、[57] Uncertainty‑aware Social Navigation、[40] Safe and Real‑Time Consistent Planning for Autonomous Vehicles、[56] Safe Interval Motion Planning for Quadrotors |
| **运动规划与模型预测控制（MPC / 足步、全身、轨迹）** | 9 | SLIP‑足步、迭代加权 L1、HQP、全局‑局部规划、轨迹流、对象‑部件 Scene Flow、基于可行子图的多机器人规划 | [4] Real‑time Coupled Centroidal Motion and Footstep Planning、[9] Non‑Linear Model Predictive Task‑Space Controller for Continuum Robots、[54] Whole‑Body Control via Model‑Predictive Path Integral、[57] (MPC‑based safety) 、[45] Stretchable Arduino、[53] LLM‑as‑BT‑Planner、[60] Encoding Reusable Multi‑Robot Planning Strategies as Abstract Hypergraphs、[15] GA‑TEB (Goal‑Lines)、[31] Underwater robot guidance, navigation, and control |
| **学习‑驱动的控制与决策** | 10 | 深度强化学习（DRL）在水下、软体、模拟‑真实、行为树、动作规划、语言模型、模仿学习 | [17] Learning Agile Swimming (no CPG)、[41] Catch It! Learning to Catch in Flight、[59] MotIF（Motion Instruction Fine‑tuning）、[53] LLM‑as‑BT‑Planner、[28] FFStreams++ (trajectory‑stream prediction)、[52] CtRNet‑X (partial‑view pose estimation)、[39] Self‑Aware (SAW) for fall prediction、[68] Aligning Robot Navigation Behaviors with Human Intentions、[42] SEAL (adversary scenario generation)、[46] Digital Twins Meet the Koopman Operator |
| **多机器人协作与通信** | 7 | 带宽受限信息共享、稀疏观测、分层图、智能背包、分布式感知、合作规划 | [12] Constrained Bandwidth Observation Sharing (iKnap)、[21] Nav‑SCOPE、[22] 3D‑TAFS、[44] Hybrid APF+Wall‑Follower、[65] Fairness‑Oriented Control (AAC+F‑CBF)、[32] NEUSIS (neuro‑symbolic UAV search)、[58] Online Diffusion‑based 3D Occupancy Prediction |
| **硬件/系统平台创新** | 5 | ROS2‑WebAssembly、磁力计校准、差动驱动、伸缩 Arduino、雷达感知 | [6] ROS2WASM、[10] Add‑on Differential Drive for MRI‑compatible Prostate Robot、[45] Stretchable Arduinos、[55] Radar Teach and Repeat、[61] Finite‑Element Modeling of Surface Traveling Wave FRMUS |
| **安全、隐私与伦理** | 2 | 隐私风险、L‑LM安全、价值对齐 | [11] Securing the Future: Privacy Risks in Robotic Systems、[68] Aligning Robot Navigation Behaviors with Human Intentions |
| **应用场景特化（水下、洞穴、搜索、医疗、工业）** | 9 | 水下洞穴 SLAM、鱼网养殖、城市搜索、手术机器人、柔性螺钉、工业 6.0、软体机器人、毛细管机器人、艺术交流 | [1] Magnetic‑enhanced VIO (underwater caves)、[14] Vine Robot for USAR、[31] Underwater robot guidance in fish net pens、[36] Voice control for surgical assistants、[66] Flexible Pedicle Screw、[23] Industry 6.0、[45] Stretchable Arduino、[62] HeARTfelt robot、[17] (robotic fish) |

> **总体趋势**：  
> 1. **传感融合**（磁力计、雷达、磁异常）在 GPS‑denied / 水下等恶劣环境的定位精度提升显著。  
> 2. **硬件加速**（GPU 光线追踪、FPGA）与 **新型软硬件**（伸缩 Arduino、差动驱动）使得高复杂度碰撞检测与即时控制成为可能。  
> 3. **基于模型的预测控制** 继续向 **无奇异** 表示（四元数）和 **层次 QP** 方向演进，以满足高速、动态交互的需求。  
> 4. **大语言模型 / 多模态模型** 正在向机器人任务规划、视觉‑语言导航、行为树生成等方向渗透，同时伴随对 **安全‑可靠** 的系统化评估。  
> 5. **多机器人协作** 趋向 **通信受限**、**信息价值驱动** 的优化（iKnap、Nav‑SCOPE），并通过 **可解释** 的图/超图结构提升规划可复用性。  
> 6. **Sim2Real** 问题仍是核心挑战，**Gaussian Splatting、Diffusion、Koopman、数字孪生** 等新渲染/建模技术显著缩小了域差距。  

---

## Ⅱ. 详细论文梳理（按主题分组）

### 1. 感知与定位  

| 编号 | 题目 | 关键贡献 | 方法亮点 | 实验对象/场景 |
|------|------|----------|----------|----------------|
| **1** | *Enhancing Visual Inertial SLAM with Magnetic Measurements* | 将磁力计紧耦合进 VIO，提供 **相对磁方位约束**，显著降低姿态误差，恢复真实 yaw（相对磁北）。 | 采用滑动窗口最小化 **重投影误差 + 惯性误差 + 磁方位误差**；磁场软/硬铁校准采用 **椭球拟合**；用 IMU 传播结果把磁测量转至关键帧。 | 重点在 **水下洞穴**（光照缺失、通道狭窄）实验，展示在慢变磁场环境下的稳健性。 |
| **26** | *P2U‑SLAM* | 针对 **宽视角** 相机，引入 **点不确定性** 与 **姿态不确定性**，在每轮优化后更新，避免长期定位漂移。 | 基于 **条件概率模型** 把历史点/姿态变化量化为不确定度，分别嵌入 **tracking** 与 **local mapping** 模块；实现 **点‑姿态耦合优化**。 | 在两大公开 **宽 FoV** 数据集上 27 条序列测试，整体精度超同类 SOTA。 |
| **29** | *LiLoc* | **终生定位** 框架，采用 **自适应子图拼接** 与 **自我中心因子图**（EFG）融合 IMU、LiDAR、里程计。 | ① 子图加入策略自动生成先验子图；② **粗‑细初始化**（垂直识别 + ICP）提供快速位姿；③ **传播模型** 为扫描匹配因子提供噪声加权。 | 在公开与自建数据集上对比多种 SOTA 定位方法，显示更高鲁棒性和精度。 |
| **48** | *Global Uncertainty‑Aware Planning for Magnetic Anomaly‑Based Navigation* | 将 **磁场信息熵图** 用作主动定位的 **高信息区**，并用 **势场规划** 引导机器人去这些区域。 | 多目标全局路径规划，目标函数兼顾 **定位不确定性** 与 **运动代价**；在硬件原型实验中验证显著提升定位稳定性。 | 磁异常导航（海底/地下）实验证明对 **梯度磁场** 的适应性。 |
| **55** | *Radar Teach and Repeat* | **FMCW 雷达** 替代 LiDAR 完成 **长期离线/在线教‑重复** 导航，克服尘埃、烟雾等视觉遮挡。 | 完整 **teach‑repeat 堆栈**（雷达里程计 + 里程图 + 跟踪控制），并在 11.8 km 真实道路上仅使用雷达/陀螺仪实现 **5 % 以内** 的横向误差。 | 多条 **越野** 路线，路径复杂度递增，均表现优于 LiDAR 对标。 |
| **33** | *SteeredMarigold* | **Zero‑shot** 深度完成，针对 **大面积缺失** 的深度图使用 **条件高斯扩散**，仅需稀疏深度点作条件。 | 通过 **稀疏深度点** 引导 **去噪扩散概率模型**，实现 **训练‑free**，且对极度缺失仍保持 **度量准确**。 | 在 NYUv2 大幅缺失实验中取得 SOTA，展示对深度缺失的鲁棒性。 |
| **35** | *BEINGS* | 结合 **3D Gaussian Splatting** 与 **贝叶斯 MPC** 解决 **图像目标导航**（Image‑Nav）；不依赖大规模训练数据。 | 将 **Splatting 场景先验** 生成未来观察的分布，用 **贝叶斯更新** 在每一步优化控制。 | 仿真与真实机器人实验，验证在复杂室内场景的实时导航性能。 |
| **31** | *Underwater robot guidance, navigation and control in fish net pens* | 综合 **传感、导航、规划、控制** 多技术，针对 **养殖网箱** 环境的特殊需求展开综述与技术路线。 | 探讨 **声纳、光学、惯性** 的融合；提出 **运动规划** 与 **状态控制** 的关键技术点。 | 为 **水产养殖** 机器人提供系统化技术指南。 |

**共性分析**：  
- **磁/雷达/宽视角** 成为在 **GPS‑denied、光照不足** 场景的关键感知增强手段。  
- **不确定性建模**（点/姿态/磁场熵）被广泛用于 **优化层面的约束**，显著提升长期定位鲁棒性。  
- **训练‑free / 零样本** 方法（SteeredMarigold、BEINGS、SplatSim）展示了 **渲染技术** 在 Sim2Real 中的突破。  

---

### 2. 碰撞检测、物理交互与安全控制  

| 编号 | 题目 | 关键贡献 | 方法亮点 | 实验对象/场景 |
|------|------|----------|----------|----------------|
| **2** | *Hardware‑Accelerated Ray Tracing for Discrete and Continuous Collision Detection on GPUs* | 首次将 **硬件加速光线追踪** 用于 **体素网格‑到‑网格** 碰撞检测，支持离散姿态与连续轨迹。 | 两套方法：<br>① **Ray‑Traced Discrete‑Pose**（精确网格‑网格）<br>② **Ray‑Traced Continuous**（球体‑网格，B‑样条路径）<br>显著提升 **批量查询** 速度（最高 9×）。 | 机器人链路 24k 三角形 vs 障碍 190k 三角形；与最先进 GPU 方法对比。 |
| **5** | *Robots with Attitude: Singularity‑Free Quaternion‑Based MPC for Agile Legged Robots* | 将 **四元数** 直接嵌入 **MPC**，避免欧拉角奇异，保持大幅姿态旋转的数值稳定。 | 对 **iLQR** 进行几何修正，仅需基础微积分、线性代数；在 **四足** 与 **类人形** 机器人上实现实时。 | 多平台实验展示 **计算效率** 与 **轨迹质量** 优于传统欧拉‑基 MPC。 |
| **18** | *Highly dynamic physical interaction for robotics: design and control of an active remote center of compliance* | 设计 **Active Remote Center of Compliance (ARCC)**，将 **被动弹簧** 与 **主动驱动** 组合，实现 **31 倍** 动态带宽提升。 | 使用 **代理模型** 与 **机器人内部控制器** 进行对比验证；在 **插销、顶部帽轨、轮廓跟随** 基准上均大幅超越。 | 典型工业装配任务。 |
| **24** | *Multi‑Agent Obstacle Avoidance using Velocity Obstacles and Control Barrier Functions* | 将 **Velocity Obstacles (VO)** 的引导性与 **Control Barrier Functions (CBF)** 的安全性相结合，克服 VO 的保守性并提供形式化安全保证。 | 在 **二阶积分** 与 **汽车模型** 上做基准，显示出 **路径平滑度**、**避障成功率** 的优势。 | 仿真对比实验。 |
| **37** | *Safety‑critical Locomotion of Biped Robots in Infeasible Paths* | 针对 **不可行路径**（不可避免障碍）提出 **安全层级**，生成 **安全参考轨迹** 并使用 **Hybrid Linear Inverted Pendulum + 干扰观测器** 完成控制。 | 通过 **交互力** 反馈构建安全层次，避免额外路径规划。 | 在障碍密集环境的步行实验。 |
| **44** | *Escaping Local Minima: Hybrid Artificial Potential Field with Wall‑Follower* | 在 **本地感知** 下，加入 **壁随 (Wall‑Follower)** 行为使 **APF** 能跳出局部极小点，支持 **非凸、动态障碍**（包括其他机器人）。 | 两种切换策略：**规则‑基** 与 **编码器网络**（专家示例学习）。 | 真实机器人在复杂障碍环境中显著提升成功率。 |
| **57** | *Disentangling Uncertainty for Safe Social Navigation using Deep Reinforcement Learning* | 在 **
