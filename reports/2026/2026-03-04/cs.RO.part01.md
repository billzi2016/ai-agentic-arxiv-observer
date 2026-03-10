# 2026-03-04 · cs.RO · Part 1/1

> 论文数：58 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑04 cs.RO（机器人学）每日研究动态报告**  
*共 58 篇论文（第 1/1 部分）*  

---

## 一、报告概览  

本日的论文覆盖了 **长期记忆与多模态感知、触觉驱动的精准插入、LLM/基础模型在机器人中的工具化与决策、跨模态协作与情感交互、通用运动控制与安全计划、环境感知与定位、自动驾驶安全场景生成、海陆空多域机器人、以及大规模基准与数据集** 等八大热点方向。  
下面先对每一热点方向进行宏观概括，随后按照论文编号逐条梳理核心贡献、方法亮点、实验验证与应用场景，最后给出本日值得关注的技术趋势与未来研究建议。

---

## 二、热点方向及共性要点  

| 方向 | 代表性论文（编号） | 关键技术 | 主要任务/场景 |
|------|--------------------|----------|----------------|
| **1️⃣ 长期记忆与多模态控制** | 1（MEM）、52（RoboMME） | 多尺度记忆、视频‑文本混合、显式记忆基准 | 多阶段厨房任务、长时序操作、记忆评测 |
| **2️⃣ 触觉感知与精密插入** | 2（Touch2Insert）、23（TER‑DAgger）、41（PTLD） | 高分辨率触觉图像、残差模仿学习、张力模型 | 工业连接器插入、力感知插入、 tendon‑driven手指 |
| **3️⃣ 大语言模型（LLM）驱动的机器人决策** | 3（MistyPilot）、12（C2C）、15（IROSA）、16（轻量视觉推理），33（PRAM‑R），36（VANGUARD），57（MRPoS） | Agentic 框架、Fast‑Slow 思考、工具化 LLM、LLM‑路由、对话情感对齐 | 社交机器人、协作搬运、工业任务参数化、感知路由、空间尺度估计 |
| **4️⃣ 人机协作与情感交互** | 5（UrbanHuRo）、11（IO‑WBC）、14（SkillVLA）、18（ArthroCut）、31（Hip‑Exoskeleton） | 双层协同优化、交互式全身控制、技能复用、手术场景多模态 token、神经肌肉仿真 | 城市配送与感知、重负载搬运、双臂任务、膝关节置换、步态外骨骼 |
| **5️⃣ 通用 locomotion 与安全控制** | 7（X‑Loco）、9（Koopman‑SSA），27（ACPPO‑PID），38（滚动抓取），39（感知感知‑时速规划） | 多专家蒸馏、Koopman 线性嵌入 + SSA、约束 PPO、力感知滚动、视觉感知约束轨迹 | 类人机器人多技能、机器人手臂安全控制、水下/水面游动、四旋翼高速飞行 |
| **6️⃣ 环境感知、定位与地图** | 4（TreeLoc++）、24（HE‑VPR）、32（GSeg3D），28（Neural Koopman 软导管），42（Stratosphere） | 结构化林业清单、基于高度的 VPR、格网地面分割、神经 Koopman 软机器人、耐低压硅弹性体 | 森林 6‑DoF 定位、航空高度感知、自动驾驶地面分割、软导管闭环控制、气球高空实验 |
| **7️⃣ 自动驾驶安全场景生成与评估** | 17（RVN‑Bench）、21（M‑Tree‑Search），26（SaFeR），29（HBRB‑BoW） | 视觉导航基准、交互式多目标树搜索、Token 重新采样、层次二值词袋 | 室内防碰撞导航、交通流碰撞生成、对抗性场景、SLAM 词典改进 |
| **8️⃣ 海陆空多域机器人 & 数据集** | 25（Sim2Sea）、34（AMP2026），35（RoboLight），43（RoboCasa365），44（ManipulationNet） | 并行海事仿真、跨平台数据同步、线性光照合成、365 任务基准、真实技能基准 | 船舶拥堵航行、海面/水下/空中感知、光照鲁棒抓取、居家通用任务、实机操作基准 |
| **9️⃣ 自适应与安全学习框架** | 22（Online Continual RL）、30（GarmentPile++），40（GM‑IPC），45（地下矿山自主导航），46（PTLD），50（Risk‑Aware RL） | DreamerV3 world‑model触发微调、可扩展衣物检索、混合高斯不确定集、低功耗边缘导航、特权触觉蒸馏、分布式风险感知 | 在线自适应、衣物堆取、概率安全约束、边缘实时感知、真实触觉、风险感知移动操作 |
| **10️⃣ 基础设施与工具链** | 55（Python 绑定 OMPL） | LLM 辅助代码生成、nanobind 包装 | 加速 C++ 机器人库的 Python 接口 |

> **共性**：几乎所有工作都围绕 **“感知‑推理‑执行”** 的闭环展开，**多模态信息融合（视觉、触觉、语言、几何）** 与 **可解释/安全约束** 成为实现长期、复杂任务的关键手段。  

---

## 三、逐篇论文核心信息（按编号）

### 1. MEM: Multi‑Scale Embodied Memory for Vision‑Language Action Models  
- **核心贡献**：首次在机器人控制中引入 **多尺度记忆（Multi‑Scale Embodied Memory, MEM）**，将 **短期视频记忆**（使用视频编码器压缩）与 **长期开文本记忆**（抽象语义概念）组合。  
- **方法亮点**：混合模态记忆结构能够在 **15 分钟** 的长时序任务（如厨房清洁、烤奶酪三明治）中维持上下文连续性，并在执行过程中自适应调整抓取策略。  
- **实验**：在真实机器人上完成厨房清理与烹饪任务，展示了记忆对策略切换的正向影响。

### 2. Touch2Insert: Zero‑Shot Peg Insertion by Touching Intersections of Peg and Hole  
- **核心贡献**：利用 **高分辨率触觉相机** 重建 peg‑hole 的截面几何，并通过 **零样本形状配准** 推算相对位姿。  
- **方法亮点**：仅一次接触即可完成 **次毫米级** 位姿估计；不依赖视觉、无需任务特定训练。  
- **实验**：在仿真与真实机器人上对三种不同连接件实现 **86.7%** 的插入成功率（仿真误差 < 1 mm）。

### 3. MistyPilot: An Agentic Fast‑Slow Thinking LLM Framework for Misty Social Robots  
- **核心贡献**：面向 **Misty 社交机器人** 的 **双回路（Fast‑Slow）LLM 框架**，包括 **Physically Interactive Agent (PIA)** 与 **Socially Intelligent Agent (SIA)**。  
- **方法亮点**：Fast 回路负责实时感知‑工具触发执行，Slow 回路进行工具选择、参数配置与情感对齐；引入 **工具可扩展性** 与 **情感一致性** 评估。  
- **实验**：五套新建基准数据集显示在 **路由正确率、任务完整度、情感对齐** 上显著优于基线。

### 4. TreeLoc++: Robust 6‑DoF LiDAR Localization in Forests with a Compact Digital Forest Inventory  
- **核心贡献**：直接在 **Digital Forest Inventories (DFIs)** 上执行全局定位，省去 GB 级原始点云。  
- **方法亮点**：利用 **配对距离直方图** 捕获树木局部布局、基于 **DBH（胸径）过滤** 与 **航向一致的内点** 进行候选剔除；联合约束估计 **滚转、俯仰、高度**。  
- **实验**：跨三国、27 条轨迹，定位误差 **厘米级**，且 **2 年** 时间跨度的地图仍保持高精度（仅 250 KB 映射文件）。

### 5. UrbanHuRo: A Two‑Layer Human‑Robot Collaboration Framework for the Joint Optimization of Heterogeneous Urban Services  
- **核心贡献**：在 **智慧城市** 场景下实现 **人‑机器人协同的双层框架**，联合 **众包配送** 与 **城市感知**。  
- **方法亮点**：① 基于 **MapReduce‑K‑submodular** 的分布式订单分配；② **深度子模量奖励强化学习** 用于感知路径规划。  
- **实验**：真实外卖平台数据验证 **感知覆盖提升 29.7%**, **快递员收入提升 39.2%**, 逾期订单显著下降。

### 6. Large‑Language‑Model‑Guided State Estimation for Partially Observable Task and Motion Planning (CoCo‑TAMP)  
- **核心贡献**：把 **LLM 常识**（对象出现位置概率、对象共现关系）注入 **部分可观测的任务‑运动规划**。  
- **方法亮点**：层级式状态估计 **CoCo‑TAMP**，LLM 生成的先验用于 **贝叶斯信念更新**，显著压缩规划搜索空间。  
- **实验**：仿真中规划/执行时间 **降低 62.7%**，真实机器人实验 **降低 72.6%**，相较于不使用常识的基线。

### 7. X‑Loco: Towards Generalist Humanoid Locomotion Control via Synergetic Policy Distillation  
- **核心贡献**：首次实现 **视觉驱动的全能类人机器人**（upright、跌倒恢复、全身协同）在同一策略中。  
- **方法亮点**：训练 **多个专家专家（oracle）策略**，通过 **案例自适应专长选择** 将其蒸馏到 **学生（vision‑based）策略**；不依赖参考运动，仅用 **速度指令**。  
- **实验**：在多种地形与跌倒场景下，学生策略显著优于单一专家，且 **蒸馏提升学习效率**。

### 8. Characterization and Correlation of Robotic Snake Scale Friction and Locomotion Speed  
- **核心贡献**：提供 **可拆卸伪皮肤** 的模块化设计，并系统测量 **正向、反向、侧向** 摩擦系数随 **鳞片倾角**（15‑45°）在四种地面上的变化。  
- **发现**：虽然摩擦比随倾角呈现一些直观趋势，但 **摩擦比与运动速度的线性相关性** 未得到一致验证，提示仅凭摩擦比难以预测速度。

### 9. Whole‑Body Safe Control of Robotic Systems with Koopman Neural Dynamics  
- **核心贡献**：用 **Koopman 操作符** 将高维非线性动力学线性化到 **lifted space**，并与 **Safe Set Algorithm (SSA)** 融合为单一 **QP**。  
- **方法亮点**：一次求解即可同时满足 **轨迹跟踪** 与 **安全约束**，无需额外安全过滤器。  
- **实验**：Kinova Gen3 机械臂与 Go2 四足机器人实现 **精准跟踪 + 障碍规避**。

### 10. HALyPO: Heterogeneous‑Agent Lyapunov Policy Optimization for Human‑Robot Collaboration  
- **核心贡献**：针对 **人‑机器人协作** 中的 **Rationality Gap (RG)**，提出 **Lyapunov 参数空间收敛约束**。  
- **方法亮点**：在 **参数空间** 强制 **每步 Lyapunov 下降**，并通过 **最优二次投影** 修正去中心化梯度，确保 **稳定收敛**。  
- **实验**：仿真与真实 **Humanoid‑Robot** 场景显示在协作极端情形下 **泛化性与鲁棒性** 明显提升。

### 11. Interaction‑Aware Whole‑Body Control for Compliant Object Transport (IO‑WBC)  
- **核心贡献**：提出 **仿生交互导向（Interaction‑Oriented）全身控制**，将上身交互执行与下身支撑分离。  
- **方法亮点**：使用 **轨迹优化参考生成器** + **强化学习（RL）** 的 **身体响应策略**，在 **教师‑学生** 蒸
