# 2025-10-29 · cs.RO · Part 1/1

> 论文数：33 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑10‑29 cs.RO 研究动态报告  
**主题：机器人技术（Robotics）中的多模态感知、预测处理、轻量化部署与安全/合规控制**  

> 本报告严格依据 33 篇论文的摘要撰写，所有专有名词、模型、数据集、算法名称均保留原文（英文）不作翻译。  
> 为帮助非专业读者理解，章节中加入了科普式解释，力求在信息密度和可读性之间取得平衡。

---

## Ⅰ. 当日热点方向概览

| 序号 | 方向 | 论文数量 | 关键技术关键词 |
|------|------|----------|----------------|
| 1 | **预测处理与层次化多模态感知** | 2（[1]、[4]） | Predictive Processing、Free‑Energy Principle、Vision‑Language‑Action（VLA）轻量化 |
| 2 | **机器人校准与误差补偿** | 4（[2]、[14]、[29]、[30]） | Photogrammetry、Calibration Plate、Curvature‑aware tactile calibration、Axis‑Angle控制 |
| 3 | **群体协作、编队与形状生成** | 4（[3]、[17]、[22]、[24]） | Mean‑Shift Exploration、Formation Planner、Multi‑Objective MAPF、Vine‑Robot Collapse Model |
| 4 | **视觉‑语言‑动作（VLA）模型的轻量化与实际部署** | 3（[4]、[23]、[26]） | NanoVLA、FiLM Conditioning、STITCH 2.0 增强针姿估计 |
| 5 | **任务驱动的空间推理（UAV/AGV/地面机器人）** | 4（[6]、[15]、[20]、[31]） | Zero‑shot VLM、Legal‑Logic Integration、VIZ‑COAST、DARTS |
| 6 | **高效学习与仿真‑现实迁移** | 4（[5]、[9]、[16]、[25]） | OrderMind、One‑shot Whole‑Body Motion、Stress‑Guided RL、GeT‑USE |
| 7 | **专注软体/微型机器人与力学建模** | 3（[18]、[33]、[32]） | Moving‑Mass Underwater Vehicle、FSI Force Characterization、Compton‑Camera MAVs |
| 8 | **可穿戴/助行系统与人机协作** | 3（[12]、[13]、[21]） | Implicit‑Explicit Amphibious Centipede、Transparent Exoskeleton、Bimanual Skill Planner |
| 9 | **数据集与感知资源** | 2（[7]、[8]） | RoadSens‑4M、多模态手机+摄像头数据、Hybrid Vision Servoing |
|10| **法律/安全约束的理论与实现** | 2（[15]、[28]） | 法律‑逻辑规范、Poisson/Laplace 安全滤波 |
|11| **其它新颖单点突破** | 2（[19]、[27]） | Octopus‑Whipping 运动、Debate2Create LLM‑Co‑Design |

> **总体趋势**：  
> 1. **从“感知-决策-控制”向统一的 **预测处理 / 多模态融合** 框架迁移，强调层次化潜在状态（latent dynamics）和跨模态信息的自组织。  
> 2. **轻量化**成关键需求：NanoVLA、Zero‑shot VLM、边缘部署（Drone‑based DARTS、MAV Compton）展示了在算力受限平台上保持高精度的技术路线。  
> 3. **安全/合规**正被形式化为 **数学约束（Poisson/Laplace）** 或 **法律‑逻辑规范**，用于提升自动驾驶、工业协作的可解释性与责任追溯。  
> 4. **仿真‑现实迁移**通过 **压力／应力奖励、单样本适配、工具使用的 embodiment 扩展** 等手段实现，展示了“少数据高效学习”在柔性、碎片化任务中的可行性。  

---

## Ⅱ. 代表性工作与细分方向

### 1. 层次化预测处理与轻量化 VLA  
#### 共性  
- 均受 **Free‑Energy Principle** 或 **Predictive Processing** 启发，旨在让机器人在 **高维感官输入**（视觉+本体感受）下直接进行推断，而非预先手工特征工程。  
- 采用 **层次化** 或 **后期融合**（late‑stage fusion）来降低计算负担，同时保留跨模态信息。  

#### 具体工作  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **[1] Scalable predictive processing framework for multitask caregiving robots** | 首次在 **30,000 维** 视觉‑本体感受输入上直接进行 **层次化多模态递归神经网络** 推断；实现 **刚体搬运** 与 **柔软毛巾擦拭** 双任务学习，无需手工特征。 | - 通过 **Free‑Energy 原理** 构建层次潜在动力学； <br> - 自组织的潜在状态实现任务切换、预测不确定性、遮挡推断。 | 仅在仿真平台评估：展示（i）层次潜在动力学调节任务切换；（ii）视觉退化情形下的鲁棒性；（iii）多任务间的 **非对称干扰**（搬运对擦拭影响小，擦拭受搬运轻度下降）。 |
| **[4] NanoVLA: Routing Decoupled Vision‑Language Understanding for Nano‑sized Generalist Robotic Policies** | 设计 **Nano‑scale VLA** 系列，实现 **在 Jetson Orin Nano 级别硬件上 52× 推理加速**、参数量下降 **98%**，而保持或提升任务准确率。 | - **Vision‑Language Decoupling**：将传统早期融合搬到 **后期**，支持缓存、降低推理时延；<br> - **Long‑Short Action Chunking**：多步计划的平滑衔接；<br> - **Dynamic Routing**：根据任务复杂度在轻量/重型 backbone 之间切换。 | 在多个公开基准以及真实机器人实验中验证，**消融实验**表明解耦保持跨任务迁移能力，路由模块提升 **成本‑性能** 权衡。 |
| **[23] Robotic Assistant: Completing Collaborative Tasks with Dexterous Vision‑Language‑Action Models** | 在 **Open‑VLA** 基础上加入 **FiLM 条件化**、**意图预测头** 与 **动作后处理（PCA‑压缩）**，实现 **实时（0.3 s）** 的拾取‑传递长程协作。 | - **FiLM** 为视觉特征注入任务指令；<br> - **Intent Head** 预测协作人手势；<br> - **PCA‑based 关节压缩** 只需 4 个主成分即可解释 96% 关节变化。 | 在多视角、远程操作的 Franka‑Mimic‑hand 数据集上验证，主要瓶颈是 **训练者的过拟合**（模型对特定示范者敏感）。 |
| **[26] STITCH 2.0: Extending Augmented Suturing with EKF Needle Estimation and Thread Management** | 将 **EKF** 用于针头姿态估计、加入 **线束解缠** 与 **3D 对齐**，实现 **74.4%** 的伤口闭合率（比 1.0 版提升 66%），并在 38% 的时间内完成更多缝合。 | - 端到端的 **增强型缝合管线** 包含 7 项改进；<br> - 通过 **姿态卡尔曼滤波** 与 **自动线束管理** 实现高精度。 | 15 次实验，允许 2 次人工干预后实现 **100%** 闭合；展示了 **医用机器人** 在细粒度控制上的进展。 |

#### 小结  
这些工作共同表明 **预测处理 + 轻量化 VLA** 已成为实现 **高维感知、跨任务适配、边缘部署** 的核心路线。尤其是 **后期解耦** 与 **动态路由**，为在算力受限的移动平台（如无人机、嵌入式机器人）上运行大模型提供了可行路径。

---

### 2. 机器人校准、误差建模与姿态控制  
#### 共性  
- 目标是 **降低外部硬件依赖**（如激光追踪器）或 **提升在非平面/非刚性环境下的精度**。  
- 多数方法采用 **几何误差模型 + 最小二乘/约束优化**，并加入 **可视化/深度学习** 辅助。

#### 具体工作  

| 论文 | 核心贡献 | 方法亮点 | 评估 |
|------|----------|----------|------|
| **[2] Non‑Invasive Calibration Of A Stewart Platform By Photogrammetry** | 基于 **Denavit‑Hartenberg** 正向运动学，与 **高分辨率相机+商用软件** 的 **光测量**（Photogrammetry）实现 **非侵入** 校准。 | - 三种 **Least‑Square** 补偿策略；<br> - 使用 **Tiger 66.1** 平台进行实验，验证姿态误差显著下降。 |
| **[14] Geometric Robot Calibration Using a Calibration Plate** | 引入 **已知间距的校准板**，利用 **相对测量** 直接求解 **误差参数**，通过 **最小二乘 + 约束优化** 完成。 | - 与 **激光追踪** 校准结果相近，且 **更轻巧、低成本**，便于搬运。 |
| **[29] Curvature‑Aware Calibration of Tactile Sensors for Accurate Force Estimation on Non‑Planar Surfaces** | 解决 **柔性触觉传感器** 在 **曲面** 上的标定难题。 | - 使用 **MLP** 预测曲率（R²=0.91）；<br> - 将曲率信息引入 **力估计模型**，在 2‑8 N 范围内保持误差不随曲率变化。 |
| **[30] A New Type of Axis‑Angle Attitude Control Law for Rotational Systems** | 提出 **基于轴‑角** 的姿态控制律，保证 **唯一闭环平衡姿态** 并在 **大误差** 区域保持比例控制效能。 | - 通过 **严格的 Lyapunov** 函数证明 **统一渐近稳定**；<br> - 在 **小型四旋翼** 上完成 **翻滚恢复** 实验，表现优于传统四元数控制。 |

#### 小结  
从 **平台校准**（Stewart、gantry robot）到 **传感器校准**（触觉）再到 **姿态控制**（轴‑角），趋势是 **利用几何模型 + 机器学习** 进行 **自校准**，并把 **成本、便携性** 与 **高精度** 统合。

---

### 3. 群体协作、编队与形状生成  

| 论文 | 方向 | 核心贡献 | 方法亮点 |
|------|------|----------|----------|
| **[3] Mean‑Shift Theory and Its Applications in Swarm Robotics** | **Assignment‑free Swarm Collaboration**（形状形成） | 提出 **Mean‑Shift Exploration**，相较传统 **assignment‑based** 方法在大规模 swarm 上提升 **数十倍** 效率。 | - 理论基于 **Mean‑Shift**，实现 **形状、覆盖、机动** 三大任务的高效协作。 |
| **[17] Solving the Right Problem with Multi‑Robot Formations** | **Cost‑Driven Formation Planning** | 将 **代价函数** 映射为 **相对位置**，通过 **两步优化（代理代价 → 位置）** 与 **Lyapunov 型非合作控制** 实现。 | - 在军用 “保护” 与 “避障” 成本场景中，单一代价下降 **>75%**，多代价下降 **20‑40%**。 |
| **[22] Collision avoidance and path finding in a robotic mobile fulfillment system using multi‑objective meta‑heuristics** | **AGV 路径规划 + 能耗** | 结合 **NSGA** 与 **ALNS** 解决 **碰撞回避** 与 **任务分配** 双目标。 | - 实验显示在 **冲突** 与 **能耗** 两方面均优于现有方法。 |
| **[24] Modeling Collapse of Steered Vine Robots Under Their Own Weight** | **软体生长机器人** 折叠建模 | 通过 **真实形状+尾部张力** 输入，预测 **自重导致的折叠长度**。 | - 在 **直线/系列袋式马达** 机器人上验证，成功预测折叠点并用于 **跨隙** 任务决策。 |

#### 统一观察  
- **从离散任务分配**（assignment）转向 **连续、密度驱动的协作**（Mean‑Shift、Cost‑Driven 代理函数）。  
- **多目标**（碰撞、能耗、代价）与 **物理约束**（自重折叠）被显式建模，推动 **真实场景（物流、探险）** 的可行部署。

---

### 4. 视觉‑语言‑动作（VLA）在细粒度操作与医疗机器人的落地  
（已在 1‑4 中交叉出现，此处聚焦细粒度任务）

| 论文 | 目标 | 关键技术 |
|------|------|----------|
| **[23] Robotic Assistant** | 人机协作中的 **手部姿态预测 + 精细抓取** | FiLM 条件化、意图头、PCA‑压缩动作 |
| **[26] STITCH 2.0** | 医疗 **机器人缝合** 的 **针姿态估计 + 线束管理** | EKF 针姿态、自动 3D 对齐 |
| **[4] NanoVLA** | 在 **边缘设备** 运行 **通用 VLA** | Vision‑Language Decoupling、Dynamic Routing |

#### 小结  
VLA 正从 **宏观导航**（SoraNav）向 **微观操作**（手指、缝针）渗透，**解耦** 与 **动作压缩** 是实现实时性的关键。

---

### 5. 任务驱动空间推理与法律/安全约束  

| 论文 | 方向 | 核心贡献 |
|------|------|----------|
| **[6] SoraNav** | **Zero‑shot VLM** 驱动 **UAV 任务导航** | 引入 **Multi‑modal Visual Annotation (MVA)** 融入几何先验；**Adaptive Decision Making (ADM)** 在 VLM 推断失效时切换几何探索，实现 SR 提升 25.7%（2.5D）/39.3%（3D）。 |
| **[15] Integrating Legal and Logical Specifications in Perception, Prediction, and Planning for Automated Driving** | **自动驾驶的法规合规** | 完整综述 **神经‑符号、逻辑‑驱动、规范‑感知** 技术；提出 **taxonomy**，重点关注 **感知不确定性 + 法律规范** 的融合。 |
|
