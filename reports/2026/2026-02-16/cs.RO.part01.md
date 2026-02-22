# 2026-02-16 · cs.RO · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑16 cs.RO（机器人学）当日研究动态报告  
**信息来源**：当天 arXiv cs.RO 类别共 23 篇论文的标题与摘要（第 1/1 部分）。  

> **报告原则**  
> - 仅依据摘要内容撰写，严禁添加未出现的信息。  
> - 专有名词、模型、数据集、算法等均保留英文原形。  
> - 结构化呈现：热点方向 → 代表性工作 → 方法亮点 → 趋势与展望。  
> - 兼顾科研人员与非专业读者的理解需求，提供足够的科普解释。  

---

## 1. 热点方向（当日最受关注的研究主题）

| 序号 | 方向 | 关键技术/概念 | 涉及论文（题号） |
|------|------|--------------|------------------|
| **A** | **强化学习驱动的全身/多体协同操作** | 端到端 RL、残差控制、任务分层、零-shot Sim‑to‑Real | 1、4、5、8、10、15、22 |
| **B** | **可调刚度与软体机械结构** | anisotropic stiffness、leaf‑spring、可锁定关节、轻量化设计 | 2、15 |
| **C** | **大语言模型（LLM）/多模态模型在机器人推理与规划中的融合** | LLM+VLM 框架、视觉‑语言‑动作（VLA）统一训练、语义‑物理耦合、历史帧聚焦 | 3、7、13、16、17、18 |
| **D** | **交互式不确定性推理与主动探测在自动驾驶** | 多层信念模型、主动探测、CVaR 风险约束 | 6 |
| **E** | **多机器人协同路径规划的可扩展求解** | QUBO 表达、BFS 预处理、时间窗分解、ROS2 基准 | 12、21 |
| **F** | **高保真仿真与快速感知模拟平台** | MuJoCo / Isaac Sim 物理建模、Neurosim 实时传感器仿真、Cortex 高吞吐通信 | 8、19 |
| **G** | **人机协作与增强体感** | 超额机器人肢（SL）平衡辅助、双层语言‑动作校正、基于视觉的任务重规划 | 7、20、23 |
| **H** | **特定机械系统的运动学与控制分析** | cuspidal 6R 逆解、双 Ackermann 驱动、软体内镜机器人感知 | 9、11、10 |
| **I** | **空域移动（AAM）飞行管理的不确定性传播** | Kalman Filter、sigmoid‑blend 噪声协方差 | 14 |
| **J** | **机器人抓取与操作的多样性、进化优化** | 演化搜索、Diffusion 生成、手柄抓取大规模生成 | 22 |
| **K** | **低带宽远程操作的视觉语义通信** | 语义分割压缩、玻璃‑到‑玻璃延迟 ≤ 200 ms | 23 |

> **总体趋势**：  
> 1. **端到端强化学习** 正在从单一任务（如步态、抓取）扩展到**全身协同**、**多阶段**（导航 + 操作）任务，并且越来越多地实现 **零‑shot**（直接在真实机器人上部署）性能。  
> 2. **软体/可调刚度机械** 通过极简结构实现大自由度变形和方向性刚度调节，为 **接触丰富** 的学习任务提供了可靠的硬件平台。  
> 3. **大语言模型（LLM）** 与 **视觉语言模型（VLM）** 正被包装成 **多代理** 框架，承担从自然语言/图像输入到运动学、仿真、控制指令的全链路自动化。  
> 4. **主动探测 + 风险约束** 的 belief‑space 规划在交互式驾驶中展示了 **“推理‑行动耦合”** 的新范式。  
> 5. **可扩展的离散优化（QUBO）** 与 **ROS2 基准** 为 **大规模多机器人协同** 提供了硬件友好的求解思路。  
> 6. **高保真仿真** 与 **实时感知模拟**（Neurosim）正加速从 **“模拟学习 → 实际部署”** 的闭环。  

---

## 2. 代表性工作与核心贡献（按方向展开）

### 2.1 强化学习驱动的全身/多体协同操作  

| 题号 | 题目 | 关键贡献 | 方法亮点 | 实验/应用 |
|------|------|----------|----------|-----------|
| **1** | **AdaptManip: Learning Adaptive Whole-Body Object Lifting and Delivery with Online Recurrent State Estimation** | 首个 **全身 loco‑manipulation** 框架在无任何示范数据的情况下，仅靠 RL 训练完成 **导航 + 提升 + 递送**。 | ① **递归对象状态估计器** 在视野受限、遮挡时实时追踪；② **整体基策略** + **残差操作** 实现稳健步行；③ **LiDAR 位姿估计** 抗漂移；全部在仿真中端到端训练，零‑shot 部署于真实 humanoid。 | 在真实 humanoid 上实现全自动导航、提举、递送，成功率明显优于模仿学习基线。 |
| **4** | **Learning Transferability: A Two-Stage Reinforcement Learning Approach for Enhancing Quadruped Robots' Performance in U-Shaped Stair Climbing** | 两阶段端到端 RL：先在 **Isaac Lab** 的金字塔阶梯学习，再迁移至 **U‑形** 室内楼梯，实现跨形状迁移。 | 通过 **策略迁移** 验证了在 **U‑形、L‑形、螺旋** 等多种楼梯上保持高成功率；引入 **stall penalty** 防止卡顿。 | 机器人狗 Unitree Go2 在多种楼梯上成功爬升，展示了 **transferability** 的实证。 |
| **5** | **TWISTED‑RL: Hierarchical Skilled Agents for Knot‑Tying without Human Demonstrations** | 在无示范的情形下实现 **复杂打结**（Figure‑8、Overhand）——传统是需大量演示数据。 | 采用 **层次化** 多代理，**抽象拓扑动作** 作为 RL 条件，取代单步逆模型；多步骤 RL 提高对**拓扑状态转移**的细腻控制。 | 成功结出比前作更高复杂度的结，成功率提升、规划时间下降，树立新 SOTA。 |
| **8** | **Simulation-based Learning of Electrical Cabinet Assembly Using Robot Skills** | 将 **DRL（SAC、TD3）** 与 **参数化 robot skill**（pitasc 框架）相结合，完成 **DIN‑rail 端子装配** 的力控自动化。 | ① 两种 **snap‑fit 连接模型**（解析+MuJoCo）实现真实力学；② **域随机化** 提升 sim‑to‑real 鲁棒性；③ **skill 模块化** 使策略可复用。 | 在 UR10e 上 100% 成功率，能够抵抗显著的姿态偏差，并可无额外调参迁移至新终端。 |
| **10** | **ManeuverNet: A Soft Actor‑Critic Framework for Precise Maneuvering of Double‑Ackermann‑Steering Robots with Optimized Reward Functions** | 针对 **double‑Ackermann** 非完整约束的农业机器人，设计四种专有奖励以驱动 SAC + CrossQ。 | 无需专家示例或手工引导；奖励函数专门对 **非完整约束** 进行软化，显著提升学习效率。 | 与 TEB 规划器、其他 DRL 基线相比，轨迹效率提升 90%，成功率提升 40%以上。 |
| **15** | **Morphing of and writing with a scissor linkage mechanism** | 通过 **单自由度剪刀机构** 的几何分析，将 **形变** 与 **写字** 任务转化为 **可微分仿真 + 优化** 问题。 | 推导有效曲率公式、使用可微分仿真框架求解几何参数，实现形状变形与笔迹控制。 | 实验验证在 tabletop 上完成形状变形与文字书写，展示该机制在 **路径规划‑执行** 中的潜力。 |
| **22** | **DexEvolve: Evolutionary Optimization for Robust and Diverse Dexterous Grasp Synthesis** | 将 **演化搜索** 与 **高保真 Isaac Sim** 结合，实现 **大规模、多样且物理可行** 的抓取库；随后用 **扩散模型** 蒸馏。 | ① 初始为解析抓取种子，演化阶段在真实物理引擎中优化；② 通过 **多目标（多样性+稳定性）** 演化，显著提升抓取数目；③ 生成的 **diffusion model** 可直接部署。 | 在 Handles 数据集和 DexGraspNet 子集上，平均每物体 120+ 稳定抓取，较传统分析方法提升 1.7‑6×。 |

#### 共同特征与创新点  
- **端到端 RL + 任务分层**：AdaptManip、ManeuverNet、TWISTED‑RL 等均把高层任务（导航/打结）拆解为子任务或残差控制，提升鲁棒性。  
- **零‑shot Sim‑to‑Real**：AdaptManip、DexEvolve 等实现了直接从仿真到真实机器人的迁移，验证了 **物理引擎 + 域随机化** 的有效性。  
- **多样性与可迁移性**：采用 **演化、迁移学习** 或 **任务重用**（如 pitasc skill）来提高策略对新环境/新对象的适应能力。  

---

### 2.2 可调刚度与软体机械结构  

| 题号 | 题目 | 关键贡献 | 方法亮点 | 实验/应用 |
|------|------|----------|----------|-----------|
| **2** | **A Soft Wrist with Anisotropic and Selectable Stiffness for Robust Robot Learning in Contact‑rich Manipulation** | 提出 **CLAW**（Compliant Leaf‑spring Anisotropic soft Wrist），实现 **3 种可切换刚度模式** 与 6‑DOF 大变形。 | 采用 **两根正交叶弹簧 + 锁定转动接头** 的极简结构；重量仅 330 g，成本 $550。 | 在 peg‑insertion 基准任务中，CLAW 成功率 76%，显著超越 Fin Ray（43%）和刚性抓手（36%）。 |
| **15** | **Morphing of and writing with a scissor linkage mechanism** | 虽然不是软体，但展示 **单自由度剪刀连杆** 通过几何参数即可实现 **大范围形变** 与精细写字。 | 利用 **可微分仿真 + 优化** 求解几何参数，实现形状与笔迹的同步控制。 | 桌面实验验证了形变与书写的可编程性，为 **轻量化机械子系统** 提供思路。 |

#### 共同特征  
- **结构极简 + 功能强大**：两篇工作均通过**几何设计**（叶弹簧、剪刀连杆）实现 **大自由度、方向性刚度可调**，对 **接触丰富学习** 提供了可靠的硬件基础。  
- **成本与重量友好**：CLAW 的 330 g 与 $550 成本，使其适合 **大规模实验平台**；剪刀机构则只需基本机械加工。  

---

### 2.3 大语言模型 / 多模态模型在机器人推理与规划中的融合  

| 题号 | 题目 | 关键贡献 | 方法亮点 | 实验/应用 |
|------|------|----------|----------|-----------|
| **3** | **RoboSolver: A Multi‑Agent Large Language Model Framework for Solving Robotic Arm Problems** | 基于 **LLM + VLM** 的多代理框架，实现 **前向/逆运动学、速度加速度、3D 仿真、控制** 的全链路自动化。 | ① 支持文本&视觉输入；② 与 **GPT‑4o、DeepSeek‑V3.2、Claude‑Sonnet‑4.5** 等模型耦合；③ 通过 **工具调用** 完成计算与仿真。 | 在三套 10 题基准中，框架的准确率最高达 0.97（GPT‑4o），显著优于裸模型（0.30）。 |
| **7** | **Replanning Human‑Robot Collaborative Tasks with Vision‑Language Models via Semantic and Physical Dual‑Correction** | 在 **HRC** 中加入 **双层校正**：内部校验逻辑一致性与可执行性，外部基于执行后反馈纠正物理失误。 | 将 VLM 产生的高层指令与 **内部纠错模型**（逻辑）和 **外部纠错模型**（物理）结合，实现 **交互式重规划**。 | 仿真消融实验显示成功率提升；真实上肢机器人在装配任务中成功完成多轮人机交互。 |
| **13** | **Affordance Transfer Across Object Instances via Semantically Anchored Functional Map** | **SemFM** 利用 **语义锚点 + 功能映射** 将单次视觉演示的交互区域迁移至形状差异大的对象。 | ① 通过粗网格 & 语义对应选取 **mutually exclusive anchors**；② 基于 **functional map** 生成密集对应；③ 计算代价低、解释性强。 | 在合成与真实机器人操作任务中实现准确的 **affordance transfer**，对视觉‑到‑动作流水线友好。 |
| **16** | **PhyScensis: Physics‑Augmented LLM Agents for Complex Physical Scene Arrangement** | LLM 代理在 **物理引擎** 中迭代产生 **空间+物理谓词**，并通过 **概率编程** 与启发式调节保证 **稳定性 + 密集布局**。 | 三层结构
