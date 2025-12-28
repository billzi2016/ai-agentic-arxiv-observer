# 2025-12-22 · cs.RO · Part 1/1

> 论文数：26 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑12‑22 机器人学（cs.RO）当日研究动态报告**  
（所有专有名词、模型、数据集、方法均保留原英文）

---

## 一、热点方向概览  

| 方向 | 主要研究议题 | 代表性论文 |
|------|--------------|-----------|
| **学习驱动的全身运动控制** | 通过强化学习/曲线学习让四足、类人机器人实现高动态、全身协同动作 | ① A Framework for Deploying Learning‑based Quadruped Loco‑Manipulation，⑤ EGM，⑬ OMP，⑳ Learning Generalizable Hand‑Object Tracking |
| **语言驱动的移动操作（Vision‑Language‑Policy）** | 将自然语言指令映射到机器人感知、规划、执行的全链路，兼顾检索、记忆、实时更新 | ② Affordance RAG，④ IndoorUAV，⑨ Vision‑Language‑Policy，⑩ HinFlow，⑯ MaP‑AVR，⑰ REALM，⑭ TwinAligner，⑮ Real2Edit2Real，⑧ Flexible Field‑Based Policy |
| **自动驾驶与公共交通的持续学习** | 处理真实运营中的“失效”（disengagement）、提升数据利用率、闭环改进 | ③ DTCCL，⑦ WorldRFT，⑪ Efficient Data Pruning，⑱ CommonRoad 2024 Competition，⑲ LIMOncello（里程计） |
| **空中机器人（UAV）视觉‑语言导航与协同** | 在受限室内/室外空间中结合语言指令、深度感知与边缘‑云计算实现安全巡检、编队 | ④ IndoorUAV，⑥ CoDrone，⑳ Time‑efficient Prioritised Scheduling（编队） |
| **Real2Sim2Real 与可编辑仿真数据生成** | 通过视觉/动力学对齐或3D编辑降低真实采集成本，实现零‑或少‑样本迁移 | ⑭ TwinAligner，⑮ Real2Edit2Real，⑧ Flexible Field‑Based Policy，⑬ OMP |
| **底层仿真、状态估计与中间件** | 评估刚体仿真器、里程计、因子图推断、ROS 2 实时特性 | ⑫ Comparison and Evaluation of Different Simulation Environments，⑲ LIMOncello，⑳ Gaussian Variational Inference，⑳⑥ ROS 2 Real‑Time Survey |
| **跨域应用与系统平台** | AI‑驱动的卫星姿态控制、连续体机器人协作 | ⑳ LeLaR，⑳⑤ Collaborative Continuum Robots Survey |

> **科普提示**：以上方向均围绕“**让机器人更聪明、更通用、更易部署**”。从底层感知（相机、激光、UWB）到高层指令（自然语言），再到学习机制（RL、对比学习、生成模型）形成了完整的技术闭环。

---

## 二、代表性工作细分

### 2.1 学习驱动的全身运动控制  

| 论文 | 核心贡献 | 方法特点 | 任务/实验对象 | 关键实验结果 |
|------|----------|----------|----------------|--------------|
| **[1] A Framework for Deploying Learning‑based Quadruped Loco‑Manipulation** | 首个完整开源流水线，将在 **Isaac Gym** 训练的 RL 控制器迁移到 **MuJoCo** 再到 **Unitree B1 + Z1** 实体四足，支持 **sim‑to‑sim** 与 **sim‑to‑real** 双向对齐。 | - ROS‑层硬件抽象；<br>- 同一策略在两种物理引擎间可直接复用；<br>- 对比实验揭示 **Isaac Gym** 与 **MuJoCo** 接触模型差异对策略的影响。 | 四足搬运（抓取、放置）以及基线 **floating‑base** 控制。 | 在真实机器人上完成 85 % 的成功抓取，且整体运动幅度比仅基座控制提升约 30 %。 |
| **[5] EGM: Efficiently Learning General Motion Tracking Policy for High Dynamic Humanoid Whole‑Body Control** | 在仅 4.08 h 高质量动捕数据上学习能跟踪 **49.25 h** 超高动态动作的通用追踪策略。 | - **Bin‑based Cross‑motion Curriculum Adaptive Sampling** 根据每个运动块的跟踪误差动态调度采样；<br>- **Composite Decoupled Mixture‑of‑Experts (CDMoE)**：上、下身专家独立、共享特征解耦；<br>- 三阶段 Curriculum 训练提升鲁棒性。 | 类人机器人 **全身** 动作（跑、跳、翻滚）。 | 在动态任务上 **成功率提升 18 %**，对抗外部扰动的鲁棒性提升 2.5 倍。 |
| **[13] OMP: One‑step Meanflow Policy with Directional Alignment** | 将图像生成领域的 **MeanFlow** 思路迁移到机器人操作，实现 **单步** 推理，显著降低延迟。 | - **Directional Alignment** 用于纠正低速阶段的光谱偏置；<br>- **Differential Derivation Equation (DDE)** 近似 **Jacobian‑Vector Product**，实现前向/反向分离，内存占用下降 40 %。 | **Adroit** 手部操作、**Meta‑World** 多任务基准。 | 在高精度任务（如螺丝拧紧）成功率提升 **12 %**，单步推理时间仅 **8 ms**（相较于传统 diffusion 120 ms）。 |
| **[21] Learning Generalizable Hand‑Object Tracking from Synthetic Demonstrations** | 完全基于 **synthetic** 数据（无真人示教）学习 **Hand‑Object Planner (HOP)** 与 **Hand‑Object Tracker (HOT)**，实现跨手型、跨物体的跟踪。 | - 通过 **RL + Imitation** 两阶段训练实现 **synthetic‑to‑real** 迁移；<br>- 生成多样化手‑物体轨迹（包括快速翻转、重新摆放）。 | 5‑指灵活手掌、10 + 种物体形状。 | 与 50 条真实示教相比，仅 **1‑5 条** 合成轨迹即可达到相同 **成功率（≈85 %）**，数据效率提升 **10‑50×**。 |

**共性**：均围绕**数据效率**和**跨域迁移**展开；通过**Curriculum、专家混合、逆向标注**等手段在少量高质量数据上实现高动态、全身控制。  

**差异亮点**：  
- [1] 强调 **硬件抽象层** 与 **跨引擎一致性**，为实际部署奠基。  
- [5] 引入 **CDMoE** 结构，对上下身特征进行细粒度分离。  
- [13] 解决 **推理速度** 的根本瓶颈，实现 **单步** 生成。  
- [21] 完全摆脱真实示教，展示 **synthetic‑to‑real** 的极致数据省力路径。

---

### 2.2 语言驱动的移动操作（Vision‑Language‑Policy）  

| 论文 | 核心贡献 | 方法/系统 | 任务/实验场景 | 实验关键数据 |
|------|----------|-----------|----------------|--------------|
| **[2] Affordance RAG** | 第一次将 **affordance‑aware** 记忆与 **RAG** 结合，实现 **open‑vocabulary** 移动操作零样本检索。 | - 预先探索图像构建 **Affordance‑Aware Embodied Memory**；<br>- 两级检索：区块+视觉语义 → 再用 **affordance score** 重排。 | 室内机器人 **搬运**（根据自由语言指令把物体放入指定 receptacle）。 | 检索 **mAP 提升 12 %**，实机器人任务成功率 **85 %**（相较基线 68 %）。 |
| **[4] IndoorUAV** | 首个针对 **室内 UAV** 的 **Vision‑Language Navigation** 基准，提供 **IndoorUAV‑VLN**（长程）+ **IndoorUAV‑VLA**（短程）两套数据集。 | - 1,000+ 3D 场景 + 16,000 条轨迹；<br>- 自动化 **语言标注**（多粒度指令）<br>- **IndoorUAV‑Agent**：任务分解 + 多模态推理网络。 | UAV 在室内机舱、仓库、实验室等受限空间完成路径追踪、目标定位。 | 基线模型成功率 **31 %**（未知），新模型提升至 **58 %**，为后续研究提供统一平台。 |
| **[9] Vision‑Language‑Policy (VLP) Model** | 提出 **VLP**：将 **大规模视觉‑语言模型**（如 CLIP）微调为 **行为策略**，实现 **指令动态更新**（在执行过程中指令可变化）。 | - 端到端 **vision‑language‑policy** 架构；<br>- **实时场景推理** + **策略重规划**；<br>- 跨机器人（UR5、Spot）实验。 | 多任务（搬盒、开门、堆叠）及指令中途修改。 | 在指令变化场景中 **成功率 73 %**，比传统固定计划提升 **21 %**。 |
| **[10] HinFlow** | 将 **高层流（2D point flow）** 规划转化为 **goal‑conditioned imitation**，并通过 **hindsight** 重新标注在线收集的轨迹，实现低样本学习。 | - 在线采集 roll‑out → **后向标注** 目标流；<br>- **Goal‑conditioned** 生成网络。 | 多种机械臂搬运任务（堆叠、装配），包括 **跨形体**（仿真 → 真实）实验。 | 相比基线提升 **>2×**，在真实机器人上实现 **94 %** 成功率。 |
| **[16] MaP‑AVR** | 用 **Meta‑Action**（move/rotate + 末端执行器状态 + 环境关系）抽象任务，将 **LLM/VLM** 与 **Retrieval‑Augmented Generation (RAG)** 结合，提升计划的 **可执行性**。 | - **Meta‑action** 三要素形式化；<br>- RAG 通过 **人类标注库** 实现 **in‑context learning**。 | OmniGibson 环境中的日常厨房、客厅任务。 | 与最新 **GPT‑4o** 基线相比，任务完成率提升 **9 %**，规划时间下降 **15 %**。 |
| **[17] REALM** | 搭建 **高保真** 仿真环境与 **真实‑对应** 基准，提供 **15** 种扰动因素、**7** 种操作技能、**3,500+** 物体，用于 **VLA** 模型的通用性评估。 | - 视觉‑语言‑动作 (VLA) 基准；<br>- 通过 **渲染‑控制对齐** 保证 **sim‑real correlation**。 | 机器人在厨房、实验室完成抓取、旋转、组装等任务；测评 **π₀、π₀‑FAST、GR00T N1.5** 三类模型。 | 所评模型在 **全部扰动下平均成功率仅 42 %**，
