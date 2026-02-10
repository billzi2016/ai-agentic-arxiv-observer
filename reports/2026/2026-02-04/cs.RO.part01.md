# 2026-02-04 · cs.RO · Part 1/1

> 论文数：34 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2026‑02‑04 机器人学（cs.RO）当日研究动向报告  
**文献数量：34 篇**（涵盖多机器人协同、语言模型驱动的感知‑控制、运动表达、定位‑建图、穿戴式机器人、自动驾驶等多个前沿子领域）

---

### 1. 当日热点方向概览  

| 热点方向 | 涉及论文（编号） | 关键技术关键词 |
|----------|----------------|----------------|
| **多机器人/多智能体协同规划 & 场景图** | 1、3、18、26、25、5 | Knowledge‑Graph、3D Scene Graph、LLM‑based replanning、Radar‑Inertial Odometry、生成式路由 |
| **语言‑视觉‑动作（VLA）与大模型驱动的感知‑决策** | 4、6、9、13、14、15、30、31、33 | 多模态 LLM、Self‑uncertainty、Minimum Error Entropy、Vision‑Language‑Action、Diffusion‑based Trajectory、表征probe、神经符号奖励 |
| **运动生成、动作离散化与表达** | 2、8、10、11、23、24、27、19 | 设计工具箱、Ordered Action Tokenization、Geometry‑aware grasping、MAE‑Select、非马尔可夫主动感知、软体鱼鳍、视线辅助外骨骼 |
| **定位‑建图、SLAM 与持续学习** | 12、16、21、25、30、22、32 | 3D‑Gaussian‑Splatting‑SLAM、量化阈值传输、Temporal Consensus、Radar‑Inertial Odometry、结构化视觉表征、补全动力学、可微逆图形 |
| **大尺度工业/交通导航** | 5、13、15、33、34 | 生成式多路由、AppleVLM、SDD‑Planner、符号化奖励、优化‑解析 IK 融合 |
| **穿戴式/助力机器人** | 24、27、19 | 肩部软外骨骼、视线驱动腰部外骨骼、柔软水下翼 |
| **宏观分析与趋势研究** | 28、12、31 | DDD 任务定义、SLAM 调研、真实环境下错误社交信号 |

> **总体趋势**：  
> - **LLM/大语言模型** 正在从“自然语言理解”向**感知‑规划‑控制一体化**渗透；  
> - **知识图谱、场景图** 成为多机器人协同的结构化记忆，实现**实时重规划**；  
> - **自适应不确定性驱动**（如 SCALE、Self‑uncertainty、Diffusion）成为提升鲁棒性的主流思路；  
> - **动作离散化与压缩**（Ordered Action Tokenization）让离散化策略在高维连续动作空间中可行；  
> - **可解释、少样本/零样本** 方法（Geometry‑aware grasping、Differentiable Inverse Graphics）在“从视觉到抓取”链路上获得突破。  

下面按方向展开，逐篇阐释核心贡献、方法特征、实验验证以及面向的任务场景。

---

## 2. 代表性工作与细节解读  

### 2.1 多机器人协同规划与场景图（方向 1）  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|------|----------|----------|-----------|
| **1** | **KGLAMP**: Knowledge Graph‑guided LLM for Adaptive Multi‑robot Planning | 首次将**知识图谱**作为持续更新的记忆体，指导 LLM 生成 **PDDL** 问题并实现**动态重规划** | - 图谱编码对象关系、空间可达性、机器人能力<br>- 当观察产生冲突时自动触发 replanning<br>- 兼容传统符号规划与 LLM 生成 | 在 **MAT‑THOR** 基准上提升 25.3% 以上（相较于纯 LLM 与纯 PDDL 方法） |
| **3** | **MA3DSG**: Multi‑Agent 3D Scene Graph Generation | 为 **大规模室内环境** 引入 **多智能体协同** 生成 3D 场景图的框架 | - 零学习的 **图对齐算法** 能在不训练参数的情况下合并局部查询图<br>- 提出 **MA3DSG‑Bench‑a**，支持多智能体、不同规模、不同环境的通用评测 | 通过对齐算法，使原本只能单智能体运行的系统实现协同，成为后续多机器人感知的基准 |
| **18** | **EPoG**: Exploration‑based sequential manipulation on Scene Graphs with LLM‐based Replanning | 将 **探索** 与 **长程操作** 融合，使用 **LLM** 为局部规划器提供 **situated** 重规划能力 | - 维护 **belief graph**（已知+未知）并在每一步根据 LLM 生成的 **graph edit** 产生动作序列<br>- 通过“图编辑代价+时间依赖”自动决定何时探索、何时执行 | 在 46 个家庭场景、5 项日常搬运任务上成功率 91.3%，行程缩短 36.1%；真实移动操作平台完成完整任务 |
| **26** | **Relational Scene Graphs for Object Grounding** | 研究 **空间关系**（显式/隐式）在 **3D 场景图** 中对 **LLM** 理解自然语言指令的帮助 | - 两条管线：LLM‑based 目标对象定位 + VLM‑生成 **开放词汇** 空间边<br>- 对比封闭词汇、开放词汇两种关系的效果 | 实验显示加入空间关系显著提升对象定位准确率，开放词汇虽可生成但收益有限 |
| **25** | **Radar‑Inertial Odometry (RIO)** | 在 **资源受限的 UAV** 上实现 **雷达 + IMU** 融合的实时里程计 | - 基于 **多状态紧耦合 EKF** 与 **Factor Graph**，融合 FMCW 雷达点云速度/距离<br>- 使用深度学习网络从稀疏雷达点云中提取 **3D 对齐特征** | 在极端光照、烟雾等环境下表现优于视觉‑IMU 融合，可在嵌入式平台实时运行 |

> **技术走向**：  
> - **结构化记忆（图谱/场景图）** + **LLM** 成为多机器人复杂任务的核心架构。  
> - **无参对齐** 与 **图编辑** 为多机器人共享感知提供了轻量化解决方案，降低了对大规模标注数据的依赖。  

---

### 2.2 语言‑视觉‑动作（VLA）与大模型驱动的感知‑决策（方向 2）  

| 编号 | 题目 | 核心创新 | 方法细节 | 任务/数据 |
|------|------|----------|----------|-----------|
| **4** | **A Modern System Recipe for Situated Embodied Human‑Robot Conversation** | 提出 **实时多模态 LLM + 工具调用** 的最小系统，实现机器人在 **对话+主动感知** 的闭环 | - 通过 **注意力工具**（look‑at、scan）在每轮对话中决定感知动作<br>- 对 6 种“家居对话”场景进行 **工具决策正确率** 与 **主观交互质量** 评估 | 实验表明实时多模态 LLM 能在 1s 级延迟下完成感知‑说话切换，工具使用显著提升交互自然度 |
| **6** | **SCALE**: Self‑uncertainty Conditioned Adaptive Looking and Execution | 首创 **单次推理** 完成 **感知‑动作共同调节**，基于模型自评的不确定度进行主动探索 | - 在 VLA 框架中，使用 **“self‑uncertainty”** 触发视觉特征再抽取或动作空间扩展<br>- 不需要额外训练、验证器，仅一次前向传播 | 在模拟与真实机器人基准上超越现有 **Test‑time Scaling** 方法，保持 **单次前向** 的实时性 |
| **9** | **Reshaping Action Error Distributions for Reliable VLA** | 将 **最小误差熵（MEE）** 引入 VLA 的 **连续动作回归**，改变传统 MSE 的点对点约束 | - 提出 **轨迹级 MEE** 目标及两种加权变体，结合 MSE 形成混合损失<br>- 在 **LIBERO**、**SimplerEnv** 以及真实抓取任务上评估 | 在标准、少样本、噪声三类设置下均显著提升成功率；对数据不平衡仍保持稳健 |
| **13** | **AppleVLM**: End‑to‑End Autonomous Driving with Advanced Perception & Planning‑Enhanced VLM | 将 **视觉‑语言模型** 与 **规划** 融合，实现 **端到端自动驾驶** 的鲁棒提升 | - **Deformable Transformer** 融合多视角时空特征<br>- **Planning modality**（Bird’s‑Eye‑View）消除语言指令偏差<br>- **层次化 Chain‑of‑Thought** 解码生成驾驶路径点 | 在 CARLA 基准两套任务上取 **state‑of‑the‑art** 成绩，并在真实 AGV 上完成复杂户外自动驾驶 |
| **14** | **GeneralVLA**: Knowledge‑Guided Trajectory Planning for Zero‑Shot Manipulation | 通过 **层次化 VLA**（ASM → 3DAgent → 3D‑aware 控制）实现 **无需真实机器人数据** 的零样本任务解决 | - 高层 **Affordance Segmentation Module** 学习关键点 affordance<br>- 中层 **3DAgent** 进行任务理解、技能与轨迹规划<br>- 低层 3D‑aware 控制执行细粒度动作 | 在 14 项零样本任务上显著优于 **VoxPoser**、**Scaling‑up**，生成的演示可直接用于行为克隆训练 |
| **15** | **SDD Planner**: Safe & Stylized Trajectory Planning via Diffusion Model | 首次将 **diffusion 生成** 与 **安全‑风格约束** 融合，实时产生符合用户偏好的驾驶轨迹 | - **Multi‑Source Style‑Aware Encoder** 使用 **距离敏感注意力** 融合动态车体与环境信息<br>- **Style‑Guided Dynamic Trajectory Generator** 在扩散去噪过程中调节安全与风格权重 | 在 **StyleDrive** 基准提升 SM‑PDMS 3.9%；在 **NuPlan Test14‑hard** 上总体得分 80.32，实车闭环测试验证安全与风格兼容 |
| **30** | **Capturing Visual Environment Structure Correlates with Control Performance** | 系统性 **表征探针** 实验，证明 **视觉编码器的结构捕获能力** 与下游机器人策略表现强相关 | - 在模拟环境中从 **预训练视觉编码器** 解码几何、物体结构、物理属性<br>- 通过 **相关系数** 与多任务策略成功率作对比 | 该度量显著优于传统“image reconstruction”或“分类准确率”，为快速筛选通用视觉表征提供新工具 |
| **31** | **Signal or ‘Noise’: Human Reactions to Robot Errors in the Wild** | 第一次在 **真实公共场景**（咖啡机器人）捕捉 **人类对机器人错误的社交信号** | - 现场实验 N=49，记录错误时的言语、姿态、表情等多模态信号<br>- 发现群体交互中错误引发更丰富但噪声更大的社交反馈 | 为未来 **错误管理** 与 **社交感知** 模块提供实证依据 |
| **33** | **Reinforcement Learning Enhancement Using Vector Semantic Representation and Symbolic Reasoning for Human‑Centered Autonomous Emergency Braking** | 将 **语义‑空间‑形状向量** 与 **软化一阶逻辑奖励** 融合进 DRL，实现更安全的紧急刹车 | - 从分割图提取 **语义/空间谓词**，经 **软逻辑（SFOL）** 转化为奖励权重<br>- 在 CARLA 中对不同车流、遮挡程度进行评测 | 与传统视觉‑奖励对比，在安全率、碰撞率等指标上提升显著，展示 **神经‑符号混合** 的价值 |

> **整体解读**  
> - **多模态 LLM** 已从“语言答复”迈向 **感知‑决策‑动作** 的闭环体（4、6）。  
> - **不确定性驱动** （SCALE）与 **信息熵约束**（MEE）成为提升 VLA 稳定性的关键技术。  
> - **层次化 VLA**（GeneralVLA）和 **视觉‑语言‑规划融合**（AppleVLM）展示了 **零样本/少样本** 迁移的可行路径。  
> - **Diffusion 生成**（SDD Planner）在安全约束与风格偏好之间提供了 **连续可调** 的生成机制。  

---

### 2.3 运动生成、动作离散化与表达（方向 3）  

| 编号 | 题目 | 贡献要点 | 方法创新 | 评测场景 |
|------|------|----------|----------|----------|
| **2** | **Shaping Expressiveness in Robotics** | 通过 **设计工具箱** 将 **舞蹈分析** 引入机器人手臂运动，使动作具备 **情感表达** | - 交互式 **手柄** 与 **动画软件** 实时调节运动参数<br>- 通过工作坊收集设计师的创意与反馈 | 质性分析表明工具箱能把“人类意图”转化为更直观的机器人表情 |
| **8** | **OAT: Ordered Action Tokenization** | 提出 **有序动作令牌化**，兼顾 **高压缩**、**全可解码** 与 **左‑至‑右顺序**
