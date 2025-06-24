# 2025-06-18 · cs.RO · Part 1/1

> 论文数：35 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2025‑06‑18 cs.RO（机器人学）研究动态报告  
**文献数量：35 篇**（第 1 页/共 1 页）  

> 本报告全部基于论文标题与摘要，绝不自行推断或捏造信息。所有模型、数据集、方法名称均保留原英文写法。为了帮助非专业读者，我们在每个技术点后都加入了简要的科普说明，并尽量把每篇论文的核心贡献、方法要点、实验场景、实验对象或潜在应用完整呈现。

---

## 一、热点方向概览  

| 序号 | 方向 | 代表性论文（标题） | 关键技术关键词 |
|------|------|-------------------|----------------|
| 1 | **多机器人任务分配与协作** | *Assigning Multi‑Robot Tasks to Multitasking Robots*、*Efficient Navigation Among Movable Obstacles using a Mobile Manipulator via Hierarchical Policy Learning* | 任务分配 → weighted MAX‑SAT、启发式贪婪；NAMO（可移动障碍导航） → 层次强化学习、属性估计 |
| 2 | **社交机器人语音表达** | *EmojiVoice: Towards long‑term controllable expressivity in robot speech*、*I Know You're Listening: Adaptive Voice for HRI* | Emoji‑prompt、Matcha‑TTS、可变音调/时长、L2 清晰模式 |
| 3 | **触觉感知与视觉‑触觉融合** | *3D Vision‑tactile Reconstruction…*、*TACT: Humanoid Whole‑body Contact Manipulation…*、*Particle‑Grid Neural Dynamics…*、*Improving Robotic Manipulation: Techniques for Object Pose Estimation…* | 多光谱（红外+可见）VTS、光度立体神经网络、全身触觉模仿学习、粒子‑网格混合动力学 |
| 4 | **大模型＋视觉‑语言在机器人中的应用** | *DyNaVLM: Zero‑Shot Vision‑Language Navigation…*、*GRIM: Task‑Oriented Grasping with Conditioning on Generative Examples*、*ContextMatters! Relaxing Goals with LLMs for Feasible 3D Scene Planning*、*Steering Your Diffusion Policy with Latent Space Reinforcement Learning* | VLM 零-shot 导航、动态图记忆图、生成式示例检索、LLM‑PDDL 目标松弛、Diffusion Policy‑RL |
| 5 | **水下/水面/空中多模态机器人与 SLAM** | *VIMS: A Visual‑Inertial‑Magnetic‑Sonar SLAM System…*、*MCOO‑SLAM: A Multi‑Camera Omnidirectional Object SLAM System*、*SurfAAV: Design and Implementation of a Novel Multimodal Surfing Aquatic‑Aerial Vehicle*、*Real‑Time Initialization of Unknown Anchors for UWB‑aided Navigation*、*PRISM‑Loc: a Lightweight Long‑range LiDAR Localization…* | 多传感融合（视觉‑惯性‑磁‑声纳、UWB‑VIO、LiDAR‑拓扑）、全向摄像头、差分推力矢量水翼 |
| 6 | **强化学习 / 模仿学习 在运动控制中的进展** | *Booster Gym…*、*Robust Instant Policy…*、*Robust control for multi‑legged elongate robots…*、*SafeMimic: Towards Safe and Autonomous Human‑to‑Robot Imitation…*、*Human Locomotion Implicit Modeling Based Real‑Time Gait Phase Estimation* | HRL、学生 t‑回归鲁棒化、机械/计算智能类比、单示例安全模仿、Transformer‑+CNN‑混合步态估计 |
| 7 | **机器人动力学建模与自适应 MPC** | *Context‑Aware Deep Lagrangian Networks for Model Predictive Control* | DeLaN + 上下文感知、残差动力学、递归系统辨识 |
| 8 | **机器人安全（网络安全）** | *Offensive Robot Cybersecurity*、*CooperRisk: A Driving Risk Quantification Pipeline with Multi‑Agent Cooperative Perception and Prediction* | 主动攻击‑防御框架、游戏理论‑机器学习、V2X 危险地图、Transformer‑based 预测 |
| 9 | **感知不确定性与跨模态定位** | *SHeRLoc: Synchronized Heterogeneous Radar Place Recognition…*、*Semantic and Feature Guided Uncertainty Quantification of Visual Localization…* | 异构雷达‑OT（Optimal Transport）特征聚合、Gaussian‑Mixture 误差模型 |
| 10 | **任务规划与执行的几何/学习新范式** | *Aerial Grasping via Maximizing Delta‑Arm Workspace Utilization*、*Learning from Planned Data to Improve Robotic Pick‑and‑Place Planning Efficiency*、*GRIM*（同方向 4） | 工作空间概率映射、Energy‑Based Model、热图式目标松弛 |
| 11 | **软体/可变形对象建模** | *Particle‑Grid Neural Dynamics…* | 粒子‑网格混合、Gaussian Splattering 渲染 |
| 12 | **人机交互与社会接受度** | *Conversations with Andrea: Visitors’ Opinions on Android Robots in a Museum* | 实际交互日志、语言/性别形象对接受度的影响 |
| 13 | **平台/工具综述** | *A Small‑Scale Robot for Autonomous Driving…*、*Challenges and Research Directions from the Operational Use of a Machine Learning Damage Assessment System via Small Uncrewed Aerial Systems…*、*Advancing Autonomous Racing: A Comprehensive Survey of the RoboRacer (F1TENTH) Platform* | 小尺寸自动驾驶平台、灾害评估 sUAS‑ML、F1TENTH 生态系统 |

---

## 二、代表性工作详细解读  

### 1. 多机器人协同与任务分配  
**[1] Assigning Multi‑Robot Tasks to Multitasking Robots**  
- **核心贡献**：首次在任务分配框架中显式考虑机器人**多任务**能力以及因并行执行导致的**物理约束**（如空间冲突、资源竞争）。  
- **方法**：将任务分配问题映射为 **weighted MAX‑SAT**，利用现有 SAT 求解器获得全局最优解；随后提出 **greedy heuristic** 用于大规模实例的快速求解。  
- **实验**：在合成域和“场地清理”仿真场景中对比单任务基线，展示了多任务机器人在完成度、任务效率上的显著提升；并在真实实验台上验证了可行性。  

**[15] Efficient Navigation Among Movable Obstacles using a Mobile Manipulator via Hierarchical Policy Learning**  
- **核心贡献**：在 **NAMO**（可移动障碍导航）场景中引入 **层次强化学习**：高层策略负责“推动指令”与路径规划约束，低层策略负责细粒度全身运动执行。  
- **创新点**：实时的**障碍属性估计**（质地、可推动性）与**结构化推送**相结合，使移动机器人在未知障碍环境下仍能保持全局路径不偏离。  
- **实验**：仿真中成功率、路径长度、到达时间均优于传统基于搜索的 NAMO 方法，且通过消融实验证明了每个子模块的必要性。  

**共性与差异**  
- 两篇都关注**任务层面的全局效率**，但 **[1]** 侧重于 **任务分配的离线/近线规划**（整数规划与 SAT 求解），而 **[15]** 更关注 **在线导航控制**（层次RL）并加入了**物理属性感知**。两者的结合有望在多机器人系统中实现“分配+执行”闭环。

### 2. 社交机器人语音表达  
**[2] EmojiVoice**  
- **核心贡献**：首个**离线可部署**的表情控制 (**emoji‑prompt**) 文本‑到‑语音（TTS）工具箱，使用轻量化 **Matcha‑TTS** 生成 **实时、相位可变** 的情感语音。  
- **实验**：三种场景（脚本对话、故事机器人、交互式语音代理）显示在**长时段故事叙述**中表情多样性提升了感知度；但在“助理”情境下，用户更偏好**稳定的快乐音色**。  

**[5] I Know You're Listening: Adaptive Voice for HRI**  
- **核心贡献**：在 **Matcha‑TTS** 基础上加入 **emoji‑prompt** 与 **环境自适应**（噪声、能量）双重调节；并针对二语学习（L2）设计 **“tense vowel lengthening”** 模式，实现对 **英语紧张/松弛元音** 的清晰度提升。  
- **实验**：通过案例研究发现 **提升音调与语速** 能在嘈杂环境中提升机器人声音的“合适感”；L2 清晰模式显著降低了英语最小对立体的转录错误。  

**共性与差异**  
- 两篇均基于 **Matcha‑TTS**，体现了 **低算力、实时生成** 的需求。**[2]** 更强调 **长期情感可变**（emoji → 情感阶段），而 **[5]** 进一步加入 **环境感知自适应** 与 **语言教学专用的发音调节**，为教育机器人提供了语言清晰度的专属解决方案。

### 3. 触觉感知与视觉‑触觉融合  
**[3] 3D Vision‑tactile Reconstruction…**  
- **创新硬件**：在传统平面视觉‑触觉传感器上增加 **棱镜 + 近红外 (NIR) 相机**，形成 **GelSplitter3D**。  
- **算法**：提出 **光度立体神经网络** + **CAD‑生成的法线真值**，并通过 **深度先验约束的法线积分** 修正累计误差。  
- **结果**：法线估计精度提升 **40 %**，在抓取实验中显示出更好的接触感知。  

**[8] TACT**  
- **系统**：在 **RHP7 Kaleido**（全尺寸人形）上装配 **上身触觉阵列**，使用 **深度模仿学习**（基于人类遥操作）训练 **TACT**（Tactile‑modality extended ACT）策略。  
- **多模态**：输入包括 **关节位置、视觉、触觉**。实验表明 **加入触觉** 能显著提升 **宽大、细致接触** 的鲁棒性。  

**[22] Particle‑Grid Neural Dynamics**  
- **表示**：将对象拆分为 **粒子**（全局形状） + **空间网格**（局部连续性），并使用 **Gaussian Splattering** 渲染 RGB‑D。  
- **能力**：从 **稀疏视角 RGB‑D** 学习 **绳子、布料、填充玩偶、纸袋** 等可变形物体的动力学，支持 **类别级别的零样本** 推断。  

**[29] Improving Robotic Manipulation…**（触觉在姿态估计与不确定性处理）  
- **思路**：利用 **触觉时间特征** 推断对象姿态；随后在 **强化学习** 中用 **触觉碰撞** 进行 **抓取尝试次数的削减**，并在 **拆解受限通道** 场景中通过 **人类示例** 加速规划。  

**共性与趋势**  
- **共性**：全部聚焦于 **突破单一视觉或平面触觉的局限**，通过 **多光谱、全身触觉、或混合物理/学习模型** 来提升感知的空间分辨率与鲁棒性。  
- **趋势**：硬件向 **非平面、曲面化**（如 [3]）演进；感知模型向 **多模态、端到端学习**（如 [8]、[22]）迁移；并出现 **基于触觉的姿态估计 + RL** 的闭环控制（[29]），预示触觉将在 **细粒度操作** 与 **安全交互** 中扮演核心角色。

### 4. 大模型与视觉‑语言在机器人中的融合  
**[4] DyNaVLM**  
- **系统**：基于 **Vision‑Language Model (VLM)** 实现 **零‑shot导航**，放宽了传统 **离散视角** 限制，允许 **动态视点** 通过语言推理自由选择。  
- **核心模块**：① **动态图动作空间**（任意角度/距离目标）；② **自我修正图记忆**：存储对象位置信息、跨机器人共享、检索增强。  
- **实验**：在 **GOAT** 与 **ObjectNav** 基准上无需任何任务特定 fine‑tune，表现优于有监督 baselines；真实机器人测试验证了跨域鲁棒性。  

**[20] GRIM**  
- **思路**：借助 **Video Generation Models (VGMs)** 生成 **任务导向抓取示例**，再通过 **检索‑对齐‑迁移** 流程产生 **可直接执行的抓取**。  
- **特点**：**训练‑free**，能够利用 **网络图片、示范或生成模型** 构建 **对象‑任务记忆库**；对几何稳定抓取进行二次过滤，保证物理可行。  

**[25] ContextMatters**  
- **创新**：结合 **LLM** 与 **经典 PDDL**；LLM 用于 **语义符号对齐**，在目标不可达时 **递进松弛**（goal relaxation）生成功能等价的子目标，实现 **上下文感知的计划成功率提升**。  
- **结果**：在 3D 场景图上成功率提升 **52 %**，并在 **TIAGo** 上实现真实部署。  

**[24] Steering
