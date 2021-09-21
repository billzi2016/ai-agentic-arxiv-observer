# 2021-09-15 · cs.RO · Part 1/1

> 论文数：34 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑09‑15 机器人学（cs.RO）研究动态报告**  
*共 34 篇论文，涵盖控制、感知、学习、场景理解与特定应用等多个前沿方向。下面按照技术热点进行归类、共性概括，并对每篇工作给出核心贡献、方法要点、实验验证及可能的影响，力求让非专业读者也能感知其中的技术价值。*  

---

## 一、热点方向概览

| 序号 | 方向名称 | 涉及论文（篇次） | 关键技术关键词 |
|------|----------|------------------|----------------|
| 1 | **高速/激进轨迹控制** | 1、9、27 | 几何控制、Logarithmic map、NMPC、轨迹规划、专家飞行数据 |
| 2 | **多接触 / 全身控制（Whole‑Body Control, WBC）** | 4、14、18、22、25 | ADMM、C3、Hybrid iLQR、MFT、Recursive Hierarchical Projection、最大坐标、变分积分 |
| 3 | **时延鲁棒与安全控制** | 8、19 | 延迟建模、鲁棒 tube‑MPC、Adaptive Kalman、Expectable Motion Unit (EMU) |
| 4 | **在线 LiDAR 映射与全局 SLAM** | 3、6、16、29、30、31、33 | GPU‑accelerated GICP、Adaptive Voxel Mapping、语义 SLAM、结构 SLAM、点云预测、图神经网络 |
| 5 | **多机器人协同感知与跟踪** | 5、10、32、34 | 多 UAV 跟踪、Elastic Tracker、PSD+IMU 6‑DoF 跟踪、跨模态前瞻预测 |
| 6 | **学习‑控制融合、终身/元学习** | 12、13、21、15、24 | Meta‑RL+MPC、STL 约束可达集、Life‑Long Multi‑Task Learning、行为树学习、植物模型/剪枝点检测 |
| 7 | **人机交互安全与心理因素** | 19、20、28 | EMU、视觉‑触觉融合、管道机器人自救机制 |
| 8 | **交通/多智能体行为分析** | 2、27、30 | 拓扑 braid、专家与新手飞行差异、点云序列预测综述 |
| 9 | **专用农业/田间机器人** | 16、24 | 农田语义 SLAM、葡萄园冬剪点检测 |
| 10 | **接触动力学仿真** | 25、26 | 线性时间接触/摩擦动力学、稀疏点云障碍检测 |

> **整体趋势**：机器人系统正向“一体化感知‑决策‑执行”闭环演进：① 通过高效几何/代数控制实现极限机动；② 利用 GPU/并行计算与稀疏/自适应数据结构实现实时大规模地图构建；③ 融合学习（元学习、终身学习）与传统模型预测控制（MPC）提升鲁棒性与适应性；④ 将安全、心理、延迟等真实系统约束系统化建模，形成可验证的安全控制框架；⑤ 在农业、管道等特定场景出现垂直细分的感知‑规划‑控制解决方案。

---

## 二、方向细分及代表性工作

### 1. 高速/激进轨迹控制
#### 共同点
- 目标均是 **在高速度或高加速度下保持轨迹追踪精度**，并在实验或仿真中展示对 “激进” 动作的实际可行性。  
- 大多采用 **非线性模型预测控制（NMPC）或几何控制**，并在 **硬件平台**（四旋翼、赛车）上验证。

| 论文 | 核心贡献 | 方法亮点 | 实验/验证 |
|------|----------|----------|------------|
| **1** “Globally‑Attractive Logarithmic Geometric Control of a Quadrotor…” | 提出 **基于 SO(3) 对数映射的几何控制器**，实现全局吸引且无需混合切换。 | 将旋转误差映射到李代数，保证全局收敛；兼容机载角速率环的 **适配层**。 | 仿真验证激进轨迹跟踪；在真实四轴平台上完成硬件实验，验证跟踪性能。 |
| **9** “Local NMPC on Global Optimised Path for Autonomous Racing” | 将**全局最优赛道线**（通过动态模型和边界约束求解）作为参考，结合 **局部 NMPC** 处理多目标（进度、避障、drafting）。 | 赛道线先全局优化，后局部 NMPC 负责实时细节控制；引入对手车辆的相对目标。 | 在赛道仿真环境中实现五秒预测，展示对手交互与加速效果。 |
| **27** “Expertise Affects Drone Racing Performance” | 首次系统性量化 **专业 vs. 初学者** 在第一人称视角竞速中的运动学差异。 | 使用 **大规模位置追踪系统** 捕获轨迹；分析最优赛道线、速度、转弯角度等指标。 | 5 位专业、5 位新手的真实赛道实验；公开数据集供后续算法研究。 |
| **31** “Maneuver‑based Trajectory Prediction for Self‑driving Cars Using Spatio‑temporal Convolutional Networks” | 虽然是预测而非控制，但**多模态运动意图预测**为高速控制提供关键前置信息。 | 采用 **卷积神经网络** 捕获空间‑时间关联，输出多种机动意图的轨迹。 | 在两套高速公路数据集上实现 5 s 预测，性能接近最先进方法。 |

**区别与亮点**  
- 1 侧重 **几何控制的全局收敛性**，适用于 **小型多旋翼**；  
- 9 采用 **两层优化**（全局赛道线 + 局部 NMPC），针对 **赛车级别** 高速稳定；  
- 27 为 **人机对比实验**，提供宝贵的人类专家数据，为自动化算法提供设计启示；  
- 31 为 **预测层面** 的技术突破，间接提升高速控制的前瞻性。

---

### 2. 多接触 / 全身控制（Whole‑Body Control, WBC）
#### 共同点
- 处理 **接触切换、约束满足以及高维冗余** 的复杂任务；均采用 **分布式/并行求解** 或 **层次化优化** 以满足实时需求（≥1 kHz）。

| 论文 | 核心贡献 | 方法要点 | 验证平台 |
|------|----------|----------|----------|
| **4** “Real‑Time Multi‑Contact Model Predictive Control via ADMM” | 提出 **Consensus Complementarity Control (C3)**，将接触调度问题转化为 **ADMM** 并行求解。 | 通过 **共识变量** 将每个接触子问题分解，可在多核上并行；适用于摩擦接触。 | 两个数值摩擦案例 + 实体 **多接触下摆系统** 实验。 |
| **14** “Inequality Constrained Trajectory Optimization with A Hybrid Multiple‑shooting iLQR” | 将 **iLQR** 与 **multiple‑shooting** 结合，实现 **不等式约束** 与 **不可行初始轨迹** 的处理。 | 两阶段框架：① 多段射击初始化，② 约束投影 + 线搜索/正则化全局化策略。 | 在多种机器人轨迹优化基准上优于传统 collocation 与 shooting 方法。 |
| **18** “Whole‑Body Control with Motion/Force Transmissibility for Parallel‑Legged Robot” | 引入 **运动/力传递性 (MFT)** 作为性能指标，构建 **软约束多面体** 在关节空间的表示。 | 离线预计算 MFT 最佳空间 → 在线 **HQP** 中加入多面体软约束，实现 **1 kHz** 控制率。 | 仿真 + 实际 **并联双腿机器人** 实验，展示高加速度、鲁棒性。 |
| **22** “Recursive Hierarchical Projection for Whole‑Body Control with Task Priority Transition” | 将任务优先级切换问题建模为 **层次二次规划 (HQP)**，提出 **递归层次投影 (RHP)** 矩阵，**不增计算量**。 | RHP 在每层递归更新投影，确保优先级平滑切换且保持任务精度。 | 通过多任务 **碰撞规避** 场景的仿真对比验证。 |
| **25** “Linear‑Time Contact and Friction Dynamics in Maximal Coordinates using Variational Integrators” | 在 **最大坐标** 表示下，用 **变分积分器** 与 **内点法** 实现 **线性时间** 的接触/摩擦求解。 | 通过 **稀疏约束矩阵** 与 **内点迭代**，复杂度随接触点数线性增长；保证约束不漂移。 | 两个机器人系统的仿真验证，展示计算效率与数值稳健性。 |

**区别与亮点**  
- 4 通过 **ADMM** 实现 **接触调度的并行**，适合 **实时多接触决策**；  
- 14 将 **iLQR** 与 **multiple‑shooting** 融合，突破传统 iLQR 只能处理无约束的问题；  
- 18 将 **机器人结构特性（MFT）** 融入 WBC，解决并联机器人特有的 **传递率约束**；  
- 22 关注 **任务优先级平滑切换**，解决在多任务协同控制中常见的抖动与计算开销；  
- 25 从 **动力学层面**（最大坐标）出发，实现了 **理论上最优的线性时间** 接触仿真，为后续控制/学习提供高保真模拟。

---

### 3. 时延鲁棒与安全控制
| 论文 | 核心贡献 | 方法要点 | 场景/实验 |
|------|----------|----------|-----------|
| **8** “Delay‑aware Robust Control for Safe Autonomous Driving” | 将 **执行器动态、计算延迟、指令处理时间** 全面建模，提出 **鲁棒 tube‑MPC** 与 **自适应卡尔曼滤波** 统一框架。 | 1) 统一延迟模型；2) 对抗不确定性使用 **tube MPC**；3) **自适应 KF** 不依赖已知噪声/模型。 | 在高速模拟场景中对比传统 MPC，展示更低保守度与安全保证。 |
| **19** “Expectable Motion Unit: Avoiding Hazards From Human Involuntary Motions in HRI” | 针对 **人类惊吓导致的非自愿运动 (IM)**，构建 **机器人速度‑距离‑IM概率** 映射，实现实时速度限制。 | 通过 **实验拟合的 IM 发生率模型**，在控制层加入 **实时安全约束**；与传统物理安全框架组合。 | 实验验证在 6/6 场景成功避免了 IM，提升了人机协作安全感。 |

**共同趋势**：把 **系统层面的延迟与人类心理因素** 明确量化并嵌入控制约束，使得控制器既 **安全** 又 **不失响应速度**。

---

### 4. 在线 LiDAR 映射与全局 SLAM
| 论文 | 关键技术 | 主要贡献 | 实验数据 |
|------|----------|----------|----------|
| **3** “Globally Consistent 3D LiDAR Mapping with GPU‑accelerated GICP Matching Cost Factors” | **GPU 并行 GICP 匹配成本因子** + **全局因子图** | 直接最小化匹配成本而非姿态误差；利用 **体素重叠度量** 实时管理因子；加入 **外部回环检测** 防止局部收敛。 | KITTI 长轨实验，显著提升全局精度。 |
| **6** “Efficient and Probabilistic Adaptive Voxel Mapping for Accurate Online LiDAR Odometry” | **自适应体素映射**（Hash + Octree）+ **概率平面/边特征** + **IEKF** | 将每个体素只保存 **单一特征**，构造 **MAP‑Posterior** 进行姿态 MAP 求解；支持多种 LiDAR 扫描模式。 | KITTI 线上对比其他 odometry，误差领先；实地非结构化环境实验验证适配性。 |
| **16** “ROW‑SLAM: Under‑Canopy Cornfield Semantic SLAM” | **多相机系统**（侧视 + 前后）+ **语义特征（玉米秆、作物平面）** | 在行间狭窄视野下实现 **语义定位**；解决传统 SLAM 在作物遮挡下的漂移。 | 田间季节性实验，展示稳定定位与作物检测。 |
| **29** “S3‑SLAM: Structured Scene SLAM” | 基于 **ORB‑SLAM2**，加入 **语义聚类** 与 **几何先验约束的 Bundle Adjustment** | 对点云进行 **对象/结构聚类**，在 BA 中加入 **几何先验** 提升相机位姿与重建精度。 | 多公开数据集对比，定位误差下降。 |
| **30** “Sequential Point Cloud Prediction in Interactive Scenarios: A Survey” | 综合评述 **点云序列预测**（Scene Flow, Point Cloud Location Prediction） | 梳理 **时空特征提取** 与 **交互场景** 预测方法，为未来点云‑驱动的规划提供指引。 | 综述，无实验。 |
| **31** 同上（轨迹预测） | 使用 **卷积网络** 预测车辆轨迹，间接提供 **点云/运动预测** 信息。 | - | - |
| **33** “Learning Robot Structure and Motion Embeddings using Graph Neural Networks” | **GNN** 对机器人拓扑与运动进行 **低维嵌入** 学习 | 为 **数据驱动的控制/规划** 提供紧凑表征；多任务学习防止过拟合。 | 在简化机器人上可视化 t‑SNE，展示结构与运动共享空间。 |
| **34** “A Framework for Multisensory Foresight for Embodied Agents” | **多模态（视觉、触觉、音频、力）** 预测框架，**无监督** 学习 | 跨感官预测提升 **视觉帧预测** 精度；展示在 humanoid 机器人上 9 种行为的实验。 | 多模态数据集实验，量化提升。 |

**共性与创新点**  
- **GPU 加速** 与 **稀疏体素结构** 成为实现 **实时、全局一致** 的关键（3、6）。  
- **语义信息**（16、29）被用于提升 **定位鲁棒性**，特别是在遮挡严重的农业或室内场景。  
- **自适应/概率模型**（6）使得 SLAM 能够在 **不同 LiDAR 扫描模式** 之间无缝切换。  
- **学习型嵌入**（33）和 **多模态前瞻**（34）为 **感知‑决策‑控制** 的闭环提供了更丰富的状态表达
