# 2024-02-01 · cs.RO · Part 1/1

> 论文数：24 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑02‑01 cs.RO（Robotics）每日研究动态报告  

**报告撰写原则**  
- 仅依据摘要中的信息进行描述，严禁捏造。  
- 保留所有专有名词、模型、数据集、方法的英文原词。  
- 结构化呈现：**热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势**。  
- 每篇论文都尽量覆盖其核心贡献、技术要点、任务场景、实验验证或潜在应用。  
- 对非专业读者提供简要科普解释，使其能够把握技术要点。  

---

## Ⅰ. 当日热点方向概览  

| 方向 | 涉及论文 | 研究核心 |
|------|----------|----------|
| **人机协同与社会机器人** | 1、14、16、20、21、22、19、13、15 | 通过大语言模型、情感风格迁移、混合控制等提升机器人在教育、康复、协作装配、艺术表现等人类交互情境中的安全性、可感知性与情感表达。 |
| **多机器人/多智能体任务规划** | 3、10、24、17、18 | 面向异构团队的高层任务语法、基于示教的路径规划、主动推理（Active Inference）以及遍历性预测等，实现更灵活的协同决策。 |
| **感知‑状态估计 & 数据集** | 4、5、6、7、8、9、11、12 | 夜间视觉定位、腿足机器人状态估计、考虑执行器死区的损失函数、连续时间轨迹估计比较、Greenhouse SLAM 数据集、盲区可视化、热发光多模态触觉、基于脑电的 SLAM。 |
| **数值仿真与自适应恢复** | 2、23 | 多接触系统的快速积分器、仿生进化搜索损伤后翅膀推进器的补偿策略。 |
| **学习‑驱动的控制与风格迁移** | 14、15、16、20、10、18、24 | 将 Neural Style Transfer、Deep Q‑Learning、Generative‑Adversarial Imitation 等技术用于机器人运动风格化、艺术绘制、路径规划与主动推理。 |

> **科普小贴士**  
> - **LLM（Large Language Model）**：具备自然语言理解与生成能力的大规模神经网络，本文用于实时生成机器人对话内容。  
> - **Invariant EKF（InEKF）**：利用系统不变性（Lie 群理论）提升状态估计的数值稳定性，尤其适用于高动态腿足机器人。  
> - **Active Inference**：一种把“感知-行动”看作同一推理过程的框架，机器人通过最小化预测误差来决定行动。  

---

## II. 代表性工作详述  

### 1. 人机协同与社会机器人

| 编号 | 题目 | 核心贡献与技术亮点 | 任务场景 & 实验 |
|------|------|-------------------|----------------|
| **1** | **Human‑mediated Large Language Models for Robotic Intervention in Children with Autism Spectrum Disorders** | - 将 **GPT‑2 + BART** 双模型流水线嵌入机器人，对话文本由 LLM 生成，机器人承担 **initiator、prompter、reinforcer** 三角色，实现“视角取向教学”。<br>- 通过 **BERTScore** 量化文本生成质量，证明 GPT‑2 + BART 优于单一 GPT‑2。<br>- 使用 **NASA TLX** 与 **GodSpeed** 调查评估人机交互工作负荷与情感接受度。 | - 10 分钟模拟教学会话（研究者扮演儿童），十位领域专家参与。<br>- 结果显示机器人介入提高安全感、可亲性与可靠性，且未增加任何认知或物理负担。 |
| **14** | **Transferring human emotions to robot motions using Neural Policy Style Transfer** | - 提出 **Neural Policy Style Transfer (NPST)** 体系：使用 **TD3** 生成控制策略，**auto‑encoder** 抽取 **Content/Style**，实现情感（angry、happy、calm、sad）在机器人动作上的迁移。<br>- 支持 **离线** 与 **在线** 两种风格调节模式。 | - 在两套平台（远程操作机械臂、社交型 humanoid）上进行 147 份问卷实验，受测者能辨识出迁移后的情感风格，验证可感知性。 |
| **16** | **Neural Policy Style Transfer** | - 将 **Style Transfer** 概念延伸至 **控制策略**，通过 **Deep Q‑Network (DQN)**、**Deep Recurrent Q‑Network** 等三类 Q‑网络实现“内容‑风格”分离。<br>- 采用 **逆向强化学习（IRL）** 获取“内容示例”与“风格示例”。 | - 在 **Catch‑Ball Atari** 游戏与真实 humanoid painting 场景中对比不同网络结构的风格迁移效果。 |
| **20** | **Neural Style Transfer with Twin‑Delayed DDPG for Shared Control of Robotic Manipulators** | - 以 **TD3** 与 **auto‑encoder** 为核心，构建 **NPST3** 框架，实现机器人运动的情感风格化（angry, happy…）。<br>- 支持 **离线**（预先规划）和 **在线**（实时遥控）两种模式，并可通过人类示教在线学习风格。 | - 73 位受试者参与问卷，辨识率高，证明了情感风格的可传递性。 |
| **21** | **Adaptive Control for Triadic Human‑Robot‑FES Collaboration in Gait Rehabilitation: A Pilot Study** | - 提出 **层级自适应混合控制**：优先使用患者自发步态；当自行步态不足时，依次引入 **FES** 与 **机器人** 助力。<br>- 控制器在仿真与一名健康受试者上验证，实现 **更高的追踪精度、较低的整体助力、减少肌肉疲劳**。 | - 通过运动轨迹误差、肌电（EMG）疲劳指标评估。 |
| **22** | **Exploring the Dynamics between Cobot's Production Rhythm, Locus of Control and Emotional State in a Collaborative Assembly Scenario** | - 研究三种 **协作机器人生产节奏**（慢、快、适应用户速度）对 **Experiential Locus of Control（ELoC）** 与情绪状态的影响。<br>- 结果显示节奏本身对情绪影响不显著，但**参与者的心理特征**（内部/外部控制倾向）在交互体验中起关键作用。 | - 31 位参与者完成装配任务后完成情绪与控制倾向问卷。 |
| **19** | **Benchmarking human‑robot collaborative assembly tasks** | - 发布 **CT Benchmark**：一套用于评估 **人‑机器人协同装配** 的模型件与实验协议。<br>- 对比 **手动、全自动、协同** 三种模式的装配时间与 **NASA‑TLX** 工作负荷。 | - 实验显示协同方式装配时间比全手动慢 ≈ 70 %，但主观工作负荷（精神、体力、努力）明显下降。 |
| **13** | **Rhoban Football Club: RoboCup Humanoid Kid‑Size 2023 Champion Team Paper** | - 回顾 **Kid‑Size Humanoid** 机器人在 **RoboCup** 中的硬件架构、软件工作流与赛季经验。<br>- 虽未提供新算法，但对 **机器人赛场系统集成** 与 **实时控制** 有重要参考价值。 | - 2023 年赛季第 5 次冠军、获最佳 humanoid 奖。 |
| **15** | **Deep Robot Sketching: An application of Deep Q‑Learning Networks for human‑like sketching** | - 首次将 **Deep Q‑Learning (DQN)** 引入 **绘画机器人** 控制，生成能够模仿人类手绘草图的轨迹。<br>- 将机器人 **TEO** 与 DQN 策略对比手绘参考，评估 **相似度** 与 **奖励值**。 | - 真机执行绘制任务，结果展示 DQN 能在复杂笔画控制上取得可比的表现，为后续艺术机器人奠基。 |

**趋势解读**  
- **情感/风格迁移** 正从图像领域逐步渗透到运动控制层面，形成 **“Neural Policy Style Transfer”** 系列工作（14、16、20），显示出 **情感化机器人** 研发的强烈需求。  
- **大语言模型**（GPT‑2 + BART）首次用于实时生成 **交互式教学对话**（论文 1），预示未来机器人将在 **自然语言交互** 中更具自主性。  
- **协同装配基准**（CT Benchmark）和 **生产节奏‑心理因素**（论文 22）突显 **人因工程** 在工业协作机器人中的重要性，评估指标正从单一效率转向 **工作负荷与心理舒适度**。  

---

### 2. 多机器人 / 多智能体任务规划  

| 编号 | 题目 | 关键创新 | 实验/评估 |
|------|------|----------|------------|
| **3** | **High‑Level, Collaborative Task Planning Grammar and Execution for Heterogeneous Agents** | - 设计 **任务语法（Task Grammar）**，能够在不显式指派具体机器人或数量的情况下描述 **异构团队** 的协同任务。<br>- 自动化寻找满足任务的 **代理子集** 并合成 **correct‑by‑construction** 的控制与同步策略。 | - 通过仿真验证语法的可扩展性，对比传统任务语法，展示在规模和灵活性上的优势。 |
| **10** | **Robust Path Planning via Learning from Demonstrations for Robotic Catheters in Deformable Environments** | - 引入 **Curriculum‑Generative Adversarial Imitation Learning (C‑GAIL)**，在示教学习基础上加入 **课程学习**（curriculum）提升对 **血管变形** 环境的适应。<br>- 路径规划同时考虑 **导管‑血管壁相互作用** 与 **血管可变形性**。 | - **In‑silico** 对比实验：C‑GAIL 在静态环境成功率提升 38%、动态环境提升 17%（相较 GAIL）。<br>- **In‑vitro** 实验：定位误差 1.26 ± 0.55 mm、跟踪误差 5.18 ± 3.48 mm，分别比传统中心线跟踪提升 41%/40%。 |
| **24** | **Deep hybrid models: infer and plan in a dynamic world** | - 基于 **Active Inference**，结合 **离散‑连续** 推理层次：① 体态‑目标的离散表示，② 工具使用的层级关系，③ 与意图相连的连续轨迹预测。<br>- 通过 **层次化体式模型** 实现 **工具使用** 与 **移动目标追踪** 的联合规划。 | - 在 “手持移动工具追踪移动目标” 的典型任务上进行仿真实验，验证模型在不同动态条件下的规划与推断能力。 |
| **17** | **Real Evaluations Tractability using Continuous Goal‑Directed Actions in Smart City Applications** | - **CGDA**（Continuous Goal‑Directed Actions）用特征变化（而非几何轨迹）描述动作；本工作探索 **在真实机器人上** 直接进行 **进化算法（EA）** 评估的可行性。<br>- 比较 **PSO 系列**（naïve、FI‑PSO、AFFG‑PSO）与 **几何/速度约束** 两类加速策略。 | - 在 **蜡烛** 与 **喷漆** 两种 CGDA 任务中，实验显示 **评估次数** 明显下降，证明真实环境下可行的评估削减方案。 |
| **18** | **WayFASTER: a Self‑Supervised Traversability Prediction for Increased Navigation Awareness** | - 将 **RGB‑Depth 序列 + 位姿估计** 输入到 **自监督神经网络**，预测 **可通行性**，并利用 **递归视野**（过去视野）提升对 **遮挡区域** 的感知。<br>- 省去手工启发式阈值，直接学习 “可行‑不可行”。 | - 实验在复杂户外环境（高草、碎石等）中显示对障碍物的准确规避以及对 **被遮挡可通行地形** 的正确判断。 |

**趋势解读**  
- **任务抽象层次化**（任务语法、Active Inference）正从“硬编码”向 **可自动推理、层级化** 方向跃进，有望降低人工规划成本。  
- **示教学习 + 课程学习**（C‑GAIL）在 **软体环境**（血管、柔性材料）中展现出更强的鲁棒性，为 **微创手术机器人** 提供更可靠的路径规划方案。  
- **自监督感知**（WayFASTER）与 **真实评估**（CGDA）凸显 **在不完备模型** 的现实环境中，机器人仍能通过 **数据驱动** 手段获得可靠的决策信息。  

---

### 3. 感知‑状态估计 & 数据集  

| 编号 | 题目 | 技术要点 | 数据/实验 |
|------|------|----------|----------|
| **4** | **Night‑Rider: Nocturnal Vision‑aided Localization in Streetlight Maps Using Invariant Extended Kalman Filtering** | - 采用 **街灯** 作为夜间视觉特征，使用 **对象检测** + **不变 EKF（InEKF）** 融合 IMU、里程计、相机。<br>- 设计 **数据关联** 与 **失踪恢复** 模块。 | - 四种夜间场景实验，轨迹长度相对误差 < 0.2 %。 |
| **5** | **Legged Robot State Estimation With Invariant EKF Using Neural Measurement Network** | - 将 **神经测量网络（NMN）**（MLP/循环网络）输出的 **接触概率 & 线速度** 融入 **Invariant EKF**。<br>- 完全基于 **仿真数据**，通过 **正则化** 与 **域适应** 缩小 **sim‑to‑real** 差距。 | - 四种地形（
