# 2023-09-08 · cs.RO · Part 1/1

> 论文数：18 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑09‑08 cs.RO（Robotics） 研究动态报告**  
（共 18 篇论文；以下全部依据摘要撰写，未添加任何未出现的信息）

---  

## 1. 当日热点方向概览  

| 方向 | 代表性论文 | 关键技术/概念 | 主要应用场景 |
|------|-----------|---------------|--------------|
| **大语言模型（LLM）驱动的机器人规划、交互与学习** | SayNav [1]、Incremental Learning of Humanoid Robot Behavior from Natural Interaction and Large Language Models [9] | 基于 LLM 的高层计划生成、代码级交互、增量 Prompt 学习 | 大规模未知环境的导航、自然语言指令下的行为改进 |
| **面向安全与鲁棒性的动态规划 / 控制** | Multi‑contact Stochastic Predictive Control for Legged Robots with Contact Locations Uncertainty [14]、Certifying Maps for Safe Registration‑based Localization Under Adverse Conditions [6]、Data‑Driven Batch Localization and SLAM Using Koopman Linearization [11] | 随机非线性 MPC、ICP 误差闭式上界、Koopman 线性化 | 四足机器人高动态跨越、恶劣天气/传感器故障下的定位、模型不完备时的 SLAM |
| **协同机器人与分布式优化** | A Tutorial on Distributed Optimization for Cooperative Robotics [7]、ECoDe: A Sample‑Efficient Method for Co‑Design of Robotic Agents [2] | 约束耦合/聚合优化、分层多保真探索、通用策略 warm‑start | 多机器人任务分配、机器人硬件‑控制协同设计 |
| **基于感知的机器人感知与检测** | Realistic pedestrian behaviour in the CARLA simulator using VR and mocap [12]、Robotic Defect Inspection with Visual and Tactile Perception for Large‑scale Components [15]、Comparative Study of Visual SLAM‑Based Mobile Robot Localization Using Fiducial Markers [13] | 虚拟‑现实交互、视觉+触觉多模态检测、基于标记的视觉 SLAM | 自动驾驶行人行为建模、航空/重型机械缺陷检测、室内机器人定位 |
| **人机协作与助老/助残护理** | Predictive and Robust Robot Assistance for Sequential Manipulation [5]、Seeing‑Eye Quadruped Navigation with Force Responsive Locomotion Control [10]、The use of deception in dementia‑care robots [8] | 多目标层次优化、外力估计+RL 驱动行走、“白色谎言”伦理探讨 | 桌面任务辅助、盲人导盲机器人、认知障碍护理 |
| **感知‑驱动的自我估计** | Proprioceptive External Torque Learning for Floating Base Robot and its Applications to Humanoid Locomotion [3]、Modeling, control, and stiffness regulation of layer jamming‑based continuum robots [4] | 仅使用关节编码/IMU 估计外部扭矩、Port‑Hamiltonian 动力学 + 被动刚度调节 | 人形机器人步态安全、软体连续体的可调刚度 |

> **总体趋势**：  
> 1. **LLM 正迅速渗透机器人高层决策**——从导航规划到代码级行为改进，展示了“大模型 + 机器人”交叉的强大潜力。  
> 2. **安全/鲁棒性成为核心需求**——通过概率约束、误差认证、数据驱动模型等手段，显式量化在不确定环境下的失败风险。  
> 3. **软硬件协同设计和分布式算法**得到更多关注，尤其是通过多保真探索或约束耦合优化来降低样本成本。  
> 4. **多模态感知融合及仿真真实感提升**（VR‑mocap、视觉+触觉）正在缩小“仿真‑现实差距”。  
> 5. **人机交互伦理与辅助技术**从纯技术走向社会价值审视，如在护理机器人中探讨“白色谎言”。

---  

## 2. 代表性工作深度解读  

### 2.1 SayNav：用 LLM 为未知环境导航生成动态计划 【[1】】  
- **核心贡献**：首次把大型语言模型（LLM）作为“语义规划器”，在未知大规模室内环境中实时生成 **高层次、情境适配** 的导航指令。  
- **技术细节**：  
  - **3D 场景图（3D scene graph）** 随探索逐步构建，作为 LLM 的结构化上下文输入。  
  - LLM（具体模型未在摘要中说明）输出的 **高层计划** 被拆解为一系列 “point‑goal” 子任务，由 **预训练的低层导航器** 完成。  
  - 计划是 **增量式** 的：每走一步即更新场景图，重新触发 LLM 生成后续步骤，实现“边走边想”。  
- **实验与成果**：在 **Multi‑Object Navigation (MultiON)** 任务上，以 **+8%** 超过基于真值的强假设基准（oracle），并创下 **state‑of‑the‑art** 成绩。  
- **意义**：证明了 **常识推理 + 动态规划** 在机器人导航中的可行性，为未来 “语言‑驱动‑机器人” 奠定框架。

### 2.2 增量式 LLM 学习机器人行为 【[9】】  
- **核心贡献**：构建了 **LLM‑驱动的交互闭环**，使机器人能够在 **自然语言对话** 中通过代码生成（Python）实现感知–动作调用，并在收到人类纠正后 **增量 Prompt 学习** 进行自我修正。  
- **系统结构**：  
  1. 主 LLM 负责 **高层行为编排**（生成 Python 语句）。  
  2. **第二 LLM** 负责 **代码级改进**，依据人类反馈对出现的错误进行“代码修复”。  
  3. 生成的代码片段被保存至机器人记忆库，供后续相似指令复用。  
- **实验**：在 ARMAR‑6 人形机器人上，分别在 **仿真** 与 **真实环境** 中验证了 **学习的可迁移性** 与 **错误恢复能力**。  
- **意义**：提供了一套 **自然语言 → 可执行代码 → 交互学习** 的完整流水线，为机器人长期自适应奠定基础。

### 2.3 ECoDe：面向样本效率的机器人共设计框架 【[2】】  
- **问题**：机器人共设计涉及 **双层优化**（外环设计空间、内环控制学习），在高维设计空间里每一次控制学习都需要大量强化学习（RL）样本。  
- **创新**：  
  - **多保真探索**：在不同设计点之间共享 **通用策略学习器**（Universal Policy Learner），实现 **warm‑start**，显著降低控制学习所需样本。  
  - 实验覆盖 **多种机器人几何**（轮式、足式等），展示出 **设计简化** 与 **非直觉的结构改动**（例如去除冗余关节）。  
- **价值**：突破了共设计的 **样本瓶颈**，为 **硬件‑算法协同** 提供了可扩展的工具。

### 2.4 多接触随机预测控制（SNMPC）【[14】】  
- **挑战**：在与地面/台阶等接触点存在 **位置不确定性** 时，传统 NMPC 可能导致 **接触失误**，进而出现跌倒等安全事故。  
- **方法**：  
  - 将 **接触位置约束** 以 **机会约束（chance‑constraint）** 形式嵌入 **随机非线性模型预测控制（SNMPC）**。  
  - 对 **全身动力学** 进行 **随机动力学建模**，考虑加性不确定性。  
- **实验**：在四足机器人跨越小踏石的 **敏捷跑动** 场景中，使用 **Monte‑Carlo** 仿真验证——**SNMPC** 100% 成功，NMPC 仅 51.7% 成功。  
- **意义**：首次在 **全身轨迹优化** 中展示 **不确定性约束** 的安全提升，为高风险任务（如灾难现场、太空行走）提供可信控制。

### 2.5 面向安全定位的 ICP 可信认证 【[6】】  
- **背景**：ICP 在 **恶劣天气、遮挡、长期地图漂移** 等情况下会受到 **大幅度、确定性错误**，传统高斯噪声假设失效。  
- **贡献**：推导 **闭式误差上界**，用于 **评估** 在最坏测量错误下的位姿误差；基于此上界构建 **环境脆弱区域** 指标，帮助系统在实时定位时 **规避** 高风险区域。  
- **价值**：为 **自动驾驶** 与 **移动机器人** 提供了 **可量化的安全保障**，是向 **形式化验证** 迈进的关键一步。

### 2.6 数据驱动批量 SLAM（Koopman）【[11】】  
- **思路**：使用 **lifting functions** 将非线性控制系统映射到高维空间，使 **过程模型** 与 **测量模型** 均变为 **双线性**。  
- **实现**：  
  - 通过 **最小二乘** 直接从 **地面真值数据** 学习 Koopman 系数矩阵（无需先验动力学模型）。  
  - 推理阶段用 **Sequential Quadratic Programming (SQP)** 求解轨迹与地标，同时保持解在 **lifting manifold** 上。  
- **实验**：在激光测距机器人与 RFID 小车两套数据集上，与传统非线性批量估计相比，在 **模型不完备** 时表现更好。  
- **意义**：提供了一条 **完全模型无关** 的 SLAM 方案，对 **传感器噪声模型难以获得** 的实际场景尤为重要。

### 2.7 其他值得关注的工作概览  

| 编号 | 题目 | 方法亮点 | 任务/应用 |
|------|------|----------|-----------|
| **[3]** | Proprioceptive External Torque Learning… | 仅用 **编码器 + IMU** + **GRU** 学习外部扭矩 & 接触力，误差显著低于基于模型的 Momentum Observer（MOB）。支持 **ZMP 反馈控制**，实现 **无需力/扭矩传感器** 的人形步态。 |
| **[4]** | Layer‑jamming Continuum Robots … | 首次提供 **Port‑Hamiltonian** 动力学模型，针对 **形状锁定** 与 **刚度调节** 两大现象给出统一能量框架；基于此实现 **被动‑主动耦合** 的 **稳定性可证明** 控制。 |
| **[5]** | Predictive & Robust Robot Assistance … | 将 **用户操作序列** 表述为 **层次多目标优化**，引入 **同时考虑多条未来路径** 与 **全局 constancy 约束** 的预测模型；在桌面任务中通过机器人自动 **姿态预测 + 预排对象** 辅助弱势用户。 |
| **[7]** | Distributed Optimization Tutorial … | 系统梳理 **约束耦合** 与 **聚合** 两类分布式优化框架，给出 **实际工具箱（e.g., ROS‑2, PyTorch‑Distributed）** 的实现示例，促进 **无中心控制** 的真实机器人网络落地。 |
| **[8]** | Deception in dementia‑care robots … | 从 **伦理学** 角度审视护理机器人使用 **“白色谎言”**（misdirection） 的必要性，为 **人机信任机制** 建模提供了社会学视角。 |
| **[10]** | Seeing‑Eye Quadruped Navigation … | 同时训练 **鲁棒行走 RL 控制** 与 **外力估计网络**，实现 **外部牵引（tug）** 控制机器人向未知全局目标前进，实现 **导盲四足机器人** 的完整闭环。 |
| **[12]** | Realistic pedestrian behaviour in CARLA … | 通过 **VR + motion capture** 将真实行人动作实时注入 **CARLA** 仿真，提升 **仿真‑现实一致性**，为自动驾驶的行人交互测试提供新平台。 |
| **[13]** | Visual SLAM‑based Localization with Fiducial Markers … | 对 **SLAM、SLAM+Prior、Localization+Prior** 三种模式进行 **误差与运行时** 对比；发现 **加入先验地图** 能提升鲁棒性，但 **纯定位** 在地图扰动下易退化。 |
| **[15]** | Robotic Defect Inspection with Visual & Tactile Perception … | 两阶段 **视觉→局部触觉** 检测流水线；在 **大尺寸曲面（飞机部件）** 上实现 **Stage I 85%**、**Stage II 100%** 检出率；公开真实工业缺陷数据集。 |
| **[16]** | Learning Task Skills and Goals Simultaneously … | 提出 **统一学习框架**，同时推断 **功能模块** 与 **长期任务目标**，为 **人机共谋长时序任务** 打下理论基础。 |
| **[17]** | Few‑Shot Learning of Force‑Based Motions … | 将 **触觉表征** 与 **运动解码** 解耦；先用大量 **无标签触觉数据** 预训练 **haptic encoder**，随后在 **few‑shot LfD** 场景（擦拭）中显著提升对 **物体刚度/摩擦** 的感知与运动生成。 |
| **[18]** | Human evaluation of robotic grippers for berry picking … | 设计 **硬/软两种抓手**，配合 **手柄式操作评估平台** 与 **人工灌木模型** 进行用户实验；结果显示仍落后于人手，提示 **柔性抓取** 在软果采摘中的挑战。 |

---  

## 3. 新颖方法清单（技术关键词）  

| 方法 | 关键创新点 | 适用问题 |
|------|------------|----------|
| **LLM‑Grounded 3D Scene Graph**（SayNav） | 将 **探索得到的 3D 场景图** 作为 LLM 输入，实现 **增量式高层计划**。 | 大规模未知环境的多目标导航。 |
| **增量 Prompt 学习 + 双 LLM 框架**（[9]） | 通过 **二级 LLM** 对代码错误进行 **自动修正**，并将改进
