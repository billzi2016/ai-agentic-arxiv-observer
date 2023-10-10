# 2023-10-04 · cs.RO · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑10‑04 机器人学（cs.RO）每日研究动态报告**  
*共 23 篇论文（第 1/1 部分）*  

---

## 一、热点方向全景概览  

| 方向 | 代表性主题 | 关键技术/模型 | 主要应用场景 |
|------|------------|---------------|--------------|
| **主动式人机协作** | 通过视觉‑语言信息推断用户意图，使机器人能够主动提出下一步任务 | Visuo‑Lingual Multimodal Transformer（ViLing‑MMT） | 工业协作、家庭助理 |
| **定位‑控制紧耦合** | 将定位误差与控制指令共同优化，提高城市环境下 UAV 的可靠性 | Factor Graph Optimization（FGO）+ Model Predictive Control（MPC） | 城市快递、物流配送 |
| **学习驱动的感知与决策** | 利用大模型（Foundation Models、LLMs）或强化学习提升机器人自主学习与决策效率 | RL with Foundation Priors (RLFP)、Foundation‑guided Actor‑Critic (FAC)、LanguageMPC、RNN 轨迹预测 | 机器人操作、自动驾驶 |
| **轨迹规划与运动控制** | 动态环境下的实时、动力学约束轨迹生成；全身 MPC 使高冗余系统实现实时控制 | 动态窗口（Dynamic Window Approach）、自适应时空体素（Adaptive Spatio‑Temporal Voxels）、Whole‑body MPC、Graph‑based Local Planning | 自动驾驶、四足/双臂机器人、无人车 |
| **多机器人/无人机协同** | 通过数据驱动或算法层面的协同策略，实现大规模协同运输、表面检测等 | Drone Swarm Collaborative Transportation、Particle Swarm Optimization（PSO）用于表面检查、Active Visual Localization | 城市末端配送、环境监测、协作搬运 |
| **新型执行器与控制** | 用机器学习实现热人工肌肉的无传感器闭环控制；针对可变刚度驱动的碰撞检测 | Ensemble Encoder‑style Feed‑forward NN、Modularized‑Attention‑Dilated CNN（MAD‑CNN） | 可穿戴机器人、协作臂 |
| **视觉感知与环境适应** | 适应多视角/水下光照变化的主动定位、动态颜色标记 | Data‑driven Viewpoint Selection、Adaptive Landmark Color | 多机器人协作、AUV 停靠 |
| **任务‑动作规划与几何表示** | 通过可达性引导的 LGP、可视图的团覆盖（Clique Cover）实现高维空间的快速路径搜索 | Reachability‑guided LGP、Visibility Graph + Clique Cover | 移动操作、复杂环境下的路径规划 |
| **人本化表示学习** | 通过多任务微调让视觉表征更符合人类感知，从而提升机器人操作策略的学习效果 | Task Fusion Decoder、R3M、MVP、EgoVLP | 机器人抓取、操作学习 |

> **总体趋势**：2023 年十月的机器人研究呈现出“感知‑语言深度融合 + 大模型辅助决策 + 端到端实时控制”三大趋势。传统的几何‑控制方法仍是底层支撑，但更多工作开始把 **Transformer、Foundation Model、LLM** 等大规模预训练模型引入人机交互、强化学习和决策层；与此同时，**因果融合（Factor Graph）** 与 **全身 MPC** 等高效求解器使得系统整体的鲁棒性和实时性显著提升。  

---

## 二、代表性工作详解  

### 1. 主动式人机协作  
| 编号 | 论文 | 关键贡献 | 方法亮点 | 实验验证 |
|------|------|----------|----------|----------|
| **[1]** | *Proactive Human‑Robot Interaction using Visuo‑Lingual Transformers* | 首次将 **视觉‑语言多模态 Transformer** 用于**主动预测**用户意图并在任务执行前提出中间子任务。 | - 提出 **ViLing‑MMT**：捕捉视觉、语言以及历史对象交互的 intra‑/inter‑modal 依赖。<br>- 能在 **scene description** 的同时输出 **proactive task suggestions**。 | 在仿真与真实机器人平台上进行对比实验，证明了对任务成功率与人机交互流畅性的提升。 |

> **科普说明**：传统协作机器人只能被动执行“把杯子递给我”之类的指令，而本方法让机器人像人一样先观察环境、理解语言，推断出“用户想要把杯子放在桌子上”，于是提前准备手臂姿态或搬运工具，使协作更自然。

### 2. 定位‑控制紧耦合（UAV）  
| 编号 | 论文 | 关键贡献 | 方法亮点 | 实验验证 |
|------|------|----------|----------|----------|
| **[2]** | *Tightly Joining Positioning and Control for Trustworthy Unmanned Aerial Vehicles Based on Factor Graph Optimization in Urban Transportation* | 将 **定位因素** 与 **MPC 控制因子** 同时嵌入 **Factor Graph**，实现定位误差与控制输入的相互校正。 | - 将 GNSS、惯性测量等定位信息抽象为 **graph factors**。<br>- 将 **MPC** 的预测模型同样转化为 graph factor，形成 **Joint Positioning‑Control Model (JPCM)**。<br>- 直接在图优化求解器中求解，避免传统的两阶段（定位 → 控制）结构。 | 在仿真四旋翼上测试，展示了在信号多径与城市乱流环境下的 **轨迹跟踪误差显著下降**；代码已开源。 |

> **科普说明**：在城市高楼之间，GPS 常常不准，风也会把无人机吹偏。该方法把“我在哪里”和“我要往哪里飞”这两个问题一起算，让无人机在飞行时实时纠正自身位置，大幅提升安全性。

### 3. 学习驱动的感知与决策  

#### 3.1 基于基础模型的强化学习  
| 编号 | 论文 | 关键贡献 | 方法亮点 | 实验验证 |
|------|------|----------|----------|----------|
| **[7]** | *Reinforcement Learning with Foundation Priors: Let the Embodied Agent Efficiently Learn on Its Own* | 引入 **Foundation Priors**（预训练的 policy、value、成功奖励模型）辅助 RL，显著提升样本效率并降低人工 reward 设计成本。 | - **RLFP 框架**：使用三个预训练模型为 RL 提供 **guidance** 与 **feedback**。<br>- **Foundation‑guided Actor‑Critic (FAC)**：在 actor‑critic 中融合先验信息，实现 **自动 reward shaping**。<br>- 对 **噪声 priors** 具备鲁棒性，模型可随不同 foundation 形式切换。 | 在真实机器人 5 项任务中，一小时内成功率 86%；在模拟 Meta‑world 8 项任务中，7 项 100% 成功，仅 100k帧（≈1h）训练即可超越传统 1M 帧基线。 |

#### 3.2 大语言模型作为决策器（自动驾驶）  
| 编号 | 论文 | 关键贡献 | 方法亮点 | 实验验证 |
|------|------|----------|----------|----------|
| **[18]** | *LanguageMPC: Large Language Models as Decision Makers for Autonomous Driving* | 首次将 **LLM** 用作高层决策模块，将其输出转换为 **MPC** 可执行的低层指令，实现对罕见情景的常识推理。 | - 设计 **cognitive pathways**：让 LLM 完成场景理解、风险评估、行为生成等多步骤推理。<br>- **Guided Parameter Matrix Adaptation**：将离散文本决策映射到连续控制参数，供底层 MPC 使用。 | 在单车任务以及多车协同任务上均显著超过基线，尤其在稀有交叉口、紧急避让等情形表现出更好 **安全性、通用性**。 |

#### 3.3 深度学习预测目标车辆轨迹（MPC）  
| 编号 | 论文 | 关键贡献 | 方法亮点 | 实验验证 |
|------|------|----------|----------|----------|
| **[13]** | *Incorporating Target Vehicle Trajectories Predicted by Deep Learning Into Model Predictive Controlled Vehicles* | 将 **RNN** 预测的邻车轨迹嵌入 **MPC** 的约束，实现对潜在碰撞的前瞻式规避。 | - 使用历史轨迹训练 RNN，输出 **风险感知的预测轨迹**。<br>- 在 MPC 优化中加入 **risk‑aware constraints**，使 ego 车在求解时直接考虑对方的可能运动。 | 仿真验证了 RNN 轨迹预测的准确性和 MPC 在复杂交叉口生成的 **无碰撞路径**。 |

### 4. 轨迹规划与运动控制  

| 编号 | 论文 | 关键贡献 | 方法亮点 | 实验验证 |
|------|------|----------|----------|----------|
| **[6]** | *Adaptive Spatio‑Temporal Voxels Based Trajectory Planning for Autonomous Driving in Highway Traffic Flow* | 引入 **自适应时空体素**，在保持二次规划结构的同时，实时调整可行区域以适应高速公路的动态流。 | - 体素构建能够随交通密度、障碍变化 **快速重构**。<br>- 将 **quadratic programming** 形式保留，保证求解速度。 | 在开放‑闭环仿真环境中，以更低的碰撞率和更平滑的轨迹超越现有方法。 |
| **[8]** | *Long‑Term Dynamic Window Approach for Kinodynamic Local Planning in Static and Crowd Environments* | 将 **长时域动态窗口** 与 **图优化** 结合，实现 **动‑静皆宜** 的本地规划。 | - 先生成长时域动态窗口轨迹作为 **初始解**，随后用图优化进一步平滑。<br>- 同时满足动力学约束和实时性。 | 在拥挤人群与静态障碍场景中，实验表明规划更安全、抖动更小，优于多数 SOTA 方法。 |
| **[9]** | *Active Visual Localization for Multi‑Agent Collaboration: A Data‑Driven Approach* | 通过 **数据驱动** 的视角选择策略提升跨视角的 **主动视觉定位** 成功率。 | - 对比传统信息增益、熵最小化等方法，提出基于 **深度网络** 的 **viewpoint selector**。<br>- 在仿真与真实多机器人实验中，证明选取的视角能显著降低定位误差。 | 在实际机器人‑无人机协作中定位误差降低约 **30%**，且收敛更快。 |
| **[10]** | *Curve Trajectory Model for Human Preferred Path Planning of Automated Vehicles* | 建立 **线性驾驶员模型**，根据 **道路曲率** 生成符合人类偏好的轨迹节点，提升乘客舒适感。 | - 通过 **Euler‑curve** 曲线拟合实现路径生成。<br>- 统计分析验证模型能够复现 **平均人类路径选择**。 | 在真实道路数据集上完成案例研究，显示生成路径与人类驾驶行为的 **统计匹配度** 较高。 |
| **[15]** | *Whole‑body MPC for highly redundant legged manipulators: experimental evaluation with a 37 DoF dual‑arm quadruped* | 将全身 **MPC** 应用于 37 自由度的 **双臂四足机器人**（CENTAURO），实现实时全局优化。 | - 基于 **DDP‑variant** 求解器，直接与低层 **关节阻抗控制** 接口，无需额外瞬时控制层。<br>- 能在 **挑起重物**、**动态跨步（trotting）** 等任务中实时再规划。 | 在真实硬件上完成重物搬运与跨步实验，展示 **实时性、鲁棒性** 超过以往的分层控制方案。 |
| **[14]** | *Approximating Robot Configuration Spaces with few Convex Sets using Clique Covers of Visibility Graphs* | 用 **可视图的团覆盖（Clique Cover）** 生成少量 **凸多面体**，快速近似机器人配置空间。 | - 通过采样构建 **visibility graph**，团覆盖即为相互可视的样本集合。<br>- 将每个团 **膨胀** 为高维凸集，显著减少多面体数量。 | 在多种机器人（机械臂、移动平台）上测试，覆盖率更高、计算时间更短，适配基于 **凸优化** 的路径规划器。 |

### 5. 多机器人/无人机协同  

| 编号 | 论文 | 关键贡献 | 方法亮点 | 实验验证 |
|------|------|----------|----------|----------|
| **[11]** | *Optimal Collaborative Transportation for Under‑Capacitated Vehicle Routing Problems using Aerial Drone Swarms* | 将 **协同运输** 形式化为 **under‑capacitated VRP**，考虑多机协同提举的等待时间，并提供 **deadlock‑free** 编码与交替最小化求解。 | - 引入 **等待时间约束**，兼顾 **负载共享** 与 **时间同步**。<br>- 与 **碰撞规避**、**低层控制** 集成，可在 **nano‑quadcopters** 上实现。 | 在真实纳米四旋翼群（数十架）以及大规模仿真中验证，展示仅使用必要数量的无人机即可完成任意负载运输。 |
| **[21]** | *Optimization and Evaluation of Multi Robot Surface Inspection Through Particle Swarm Optimization* | 使用 **分布式贝叶斯决策** + **PSO** 优化的参数搜索，提高微型机器人群的 **二元表面检查** 效率。 | - 将 **决策准确率** 与 **决策时间** 组合成 **适应度函数**，通过 PSO 寻找最优参数。<br>- 在 3 cm 轮式机器人上进行 1 m×1 m 黑白格检查实验。 | 优化后的参数在 100 次随机仿真中提升 **中位适应度 55%**，显著优于经验调参。 |
| **[9]**（已列） | *Active Visual Localization for Multi‑Agent Collaboration* | 同上，侧重于跨视角定位的主动视角选择。 |

### 6. 新型执行器与控制  

| 编号 | 论文 | 关键贡献 | 方法亮点 | 实验验证 |
|------|------|----------|----------|----------|
| **[4]** | *Robust Collision Detection for Robots with Variable Stiffness Actuation by Using MAD‑CNN* | 针对 **可变刚度执行器**（VSA）的机器人，提出 **MAD‑CNN** 在仅 4 分钟的高刚度碰撞数据上实现 **高灵敏度、低延迟** 的碰撞检测。 | - **双归纳偏置**（dual inductive bias）+ **注意力模块** 提升数据利用率。<br>- 对不同刚度条件均表现稳健。 | 与现有 SOTA 方法比较，在 **碰撞敏感度** 与 **鲁棒性** 上均取得显著优势。 |
| **[5]** | *Machine Learning‑Enabled Precision Position Control and Thermal Regulation in Advanced Thermal Actuators* | 基于 **机器学习** 的 **常功率开环** 控制，使 **Nylon 人工肌肉** 在无外部传感器的情况下实现 **位置闭环**。 | - 使用 **ensemble encoder‑style Feed‑forward NN** 学习 **位移‑功率映射**。<br>- 训练数据来源于 **去噪物理模型**，
