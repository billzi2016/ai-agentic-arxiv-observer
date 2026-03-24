# 2026-03-18 · cs.RO · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑18 **cs.RO（机器人学）**每日研究动态报告  

> **报告编写原则**  
> - 全程中文，专有名词、模型、数据集、方法名保持原始英文（不翻译）。  
> - 内容严格依据摘要，杜绝捏造、推断。  
> - 结构化呈现：热点方向 → 代表性工作 → 细分论文贡献 → 新颖方法亮点 → 值得关注的趋势。  
> - 兼顾学术深度与科普可读性，使非专业读者也能把握核心技术要点。  

---

## 1️⃣ 本日热点方向概览  

| 编号 | 热点方向 | 关键技术关键词 |
|------|----------|----------------|
| 1‑3  | **星际表面导航与 SLAM** | DEM‑anchoring、stereo visual‑SLAM、NeRF‑map、路径规划 |
| 4‑5  | **多任务机器人策略可控性 & 可穿戴示教** | steerability、DexEXO 可穿戴外骨骼、跨操作者演示 |
| 6,9‑10,13‑15,18,20,33 | **视觉‑语言导航（VLN）新范式** | omnidirectional 3D 感知、FloorPlan‑guided、P³Nav、上下文偏好、KineVLA、HeiSD、AgentVLN、AERR‑Nav、GoalVLM |
| 11‑12,22,34,36,37,38 | **多机器人协同、通信与系统调度** | 网络编码、交互式数字孪生、ROS‑2 多 DAG 调度、分布式装配、Scene‑Graph‑CoT、计算离/载荷评估 |
| 7‑8,16‑17,19‑21,25‑31,35‑43,45 | **高精度动力学建模、学习控制与安全可靠** | Koopman‑Mixture、SafeLand、VectorWorld、REAL、双 LSTM 软臂、VolumeDP、GeCO、ProbeFlow、形状感知 OFDR、相位解释、RAPiD、Spec‑aware STL、EVA、Uncertainty‑aware VLA、可拉伸传感器 |
| 44   | **人因 / 可解释性数据集** | HRI‑SA 多模态数据集 |

这些方向在过去一年中均呈现快速增长，尤其是 **“视觉‑语言导航 + 全局空间先验”** 与 **“学习‑驱动的动力学/安全模型”** 两条主线交叉出现，形成了本月的技术热点。

---

## 2️⃣ 代表性方向的细分论文贡献  

### 2.1 星际表面导航与 SLAM  
| 论文 | 核心贡献 | 方法特点 | 任务/实验 |
|------|-----------|----------|-----------|
| **[1] Visual SLAM with DEM Anchoring for Lunar Surface Navigation** | 将 **数字高程模型（DEM）** 作为全局约束，显著抑制长距离视觉‑惯性里程计漂移。 | 前端使用 **学习型特征检测&匹配**（鲁棒于极端光照、低纹理），后端在 **pose‑graph** 中加入 **高度 + 法向量** 因子，实现 **绝对表面约束**。 | 在 **Unreal Engine** 合成月球巡航数据以及 **Mt. Etna** 类比数据上验证，轨迹误差较基线 SLAM 大幅下降。 |
| **[2] Full Stack Navigation, Mapping, and Planning for the Lunar Autonomy Challenge** | 参赛第一名的 **全栈模块化系统**，在 **GNSS‑denied、光照困难** 环境下实现 **厘米级定位** 与 **高质量地图**。 | - 轻量学习感知（语义分割 + 特征跟踪）<br>- **Factor‑graph SLAM** + 环路闭合<br>- **层级规划**：全局覆盖型路径 + **弧采样** 本地运动控制 | 在官方高保真月球模拟器中多随机种子、岩石分布下保持稳定表现。 |
| **[3] Neural Radiance Maps for Extraterrestrial Navigation and Path Planning** | 首次将 **NeRF** 用作实时导航地图，并在此基础上进行 **全局‑局部路径规划**。 | 通过 **kernel ridge regression** 将局部代价映射到 **NeRF 提取的地形特征**，实现在线 **避障重新规划**。 | 在高保真模拟环境中对比多种基准，展示 **成本更低、成功率更高** 的路径规划。 |

**共性**：三篇均针对 **无 GNSS、光照/纹理极端** 的星际或类星际环境，强调 **学习型感知 + 全局约束**（DEM、NeRF）来抑制累计漂移，实验从 **仿真到现场类比** 均得到验证。  

**差异**：  
- [1] 侧重 **几何约束（DEM）**，适合已有高程图的星体。  
- [2] 更偏向 **系统完整性**（感知‑定位‑规划‑控制），并提出 **层级环路闭合** 与 **弧采样** 的实用技巧。  
- [3] 引入 **神经辐射场** 作为**稠密 3D 表征**，并提出 **核回归** 融合局部代价，实现 **在线全局规划**。

### 2.2 多任务机器人策略可控性 & 可穿戴示教  
| 论文 | 核心贡献 | 方法特点 | 任务/实验 |
|------|-----------|----------|-----------|
| **[4] ReSteer: Quantifying and Refining the Steerability of Multitask Robot Policies** | 首次系统化量化 **多任务策略的 steerability**，并提出 **自我改进** 流水线提升可控性。 | - **Steerability estimator** 可在不完整 rollout 下定位低 steerability 状态。<br>- **Steerable data generator** 合成运动段<br>- **Self‑refinement** 使用生成数据微调策略 | 在 **LIBERO** 仿真平台上 18k rollout 评估提升 **11%**；真实机器人实验显示对交互指令的即时响应能力提升。 |
| **[5] DexEXO: A Wearability‑First Dexterous Exoskeleton for Operator‑Agnostic Demonstration and Learning** | 设计 **可穿戴度优先** 的 **DexEXO** 手外骨骼，实现 **跨操作者** 高质量演示采集。 | - **thumb 机械容错**、**滑块式指关节** 支持 140‑217 mm 手长范围<br>- 被动手外形与目标机器人一致，省去视觉后处理<br>- 使用 **diffusion policy** 直接从原始 RGB 训练 | 用户研究证实舒适度提升；在 **视觉对齐的演示** 上训练的策略在真实机器人上保持竞争性能，展示 **硬件层面的示教可扩展性**。 |

**共性**：两篇均关注 **数据/策略的可控性**，提出 **从硬件或数据层面降低采集/使用壁垒**。  

**差异**：  
- [4] 聚焦 **算法层面**（可测量、可改进的 steerability）。  
- [5] 从 **硬件设计** 出发，直接通过 **可穿戴度** 解决跨人演示难题。

### 2.3 视觉‑语言导航（VLN）新范式  
> 此方向是本日期最多篇论文的热点，涵盖 **全景感知、层级场景图、全局空间先验、任务分解、跨机器人平台、零样本目标导航** 等多条技术路线。  

| 论文 | 场景/任务 | 创新点 | 关键技术 |
|------|-----------|--------|-----------|
| **[6] OmniVLN** | 空中 & 地面机器人 **零样本** 导航 | 融合 **旋转 LiDAR + 全景相机**，构建 **5‑层 Dynamic Scene Graph (DSG)**；采用 **层次化 token‑efficient LLM 推理**，大幅降低提示 token。 | **Persistent‑homology** 房间划分、**Hybrid geometric/VLM** 关系验证、**3D octant** 表示 + **空间注意力** |
| **[9] FloorPlan‑VLN** | 仅使用 **简洁指令 + 楼层平面图** 导航 | 建立 **FloorPlan‑VLN** 数据集（10k 轨迹、72 场景）并提出 **FP‑Nav**：双视角对齐视频 + 辅助推理任务，实现 **60%+** 成功率提升。 | **FloorPlan** 结构先验、**dual‑view spatio‑temporal alignment** |
| **[10] P³Nav** | **感知‑预测‑规划** 一体化 VLN | 将 **对象层** 与 **地图层** 共同抽取感知特征；预测 **未来 waypoint** 与 **语义地图**，提升对长程目标的预判能力。 | **对象‑地图双视角**、**waypoint‑conditioned 语义图预测** |
| **[13] Interpreting Context‑Aware Human Preferences for Multi‑Objective Robot Navigation** | 将 **自然语言偏好** 转化为 **多目标 RL** 参数化 | VLM 提取环境上下文；LLM 将用户语言转为 **规则记忆** → **偏好向量** → 控制 MORL 策略。 | **VLM + LLM 双桥**、**规则记忆库**、**MORL** |
| **[14] KineVLA** | **运动学丰富指令** 的 VLA 任务 | **双层动作分解**：目标层 + 运动学层；使用 **bi‑level token** 强化语言‑动作对齐。 | **Kinematics‑aware VLA 数据集**、**双层动作表示** |
| **[15] HeiSD** | **混合式推测解码 (Hybrid Speculative Decoding)** 加速 VLA | 结合 **drafter‑based** 与 **retrieval‑based** SD，提出 **verify‑skip** 与 **序列松弛接收**，并利用 **运动学融合度量** 自动划分混合边界。 | **Hybrid SD**、**运动学‑驱动边界判定** |
| **[18] AgentVLN** | **Agentic VLN**：基于 **POSMDP** 的分层决策框架 | **VLM‑as‑Brain**：VLM 负责高层语义推理，低层通过 **skill library** 实现可插拔；引入 **QD‑PCoT** 主动查询深度信息。 | **跨空间映射**、**自我纠正 + 主动探索**、**大规模指令调优数据集** |
| **[20] AERR‑Nav** | **Zero‑Shot Object Navigation (ZSON)** 在多层建筑中 | **Adaptive Exploration‑Recovery‑Reminiscing** 三阶段状态机；**Fast/Slow‑Thinking** 模式平衡探索与推理。 | **自适应状态切换**、**快速/慢速思考** |
| **[33] GoalVLM** | **多机器人 open‑vocabulary 目标导航** | VLM 直接进入决策环路；使用 **SAM3** 零样本检测、**SpaceOM** 空间推理、**BEV 语义映射 + Goal Projector**；前沿 **结构化 Prompt 链** 注入常识。 | **多机器人协作**、**Zero‑shot open‑vocab**、**层级前瞻推理** |
| **[6]** → **[15]** 整体体现了 **全局空间先验（DEM/DSG/FloorPlan）+ 大语言模型（LLM/VLM）+ 层级推理** 的组合趋势。  

### 2.4 多机器人通信、协同测试与系统调度  
| 论文 | 关注点 | 方法/系统 | 关键实验 |
|------|--------|-----------|----------|
| **[11] Bringing Network Coding into Multi‑Robot Systems** | **无线通信可靠性** 对机器人协同的影响 | 自适应 **因果网络编码** 替代传统重传，动态调节编码冗余率 | 合作定位 + 安全超车案例，展示 **延迟降低、估计一致性提升** |
| **[12] From Optimizable to Interactable: Mixed Digital Twin‑Empowered Testing** | 引入 **人‑机交互** 的 **L5 Interactable** 数字孪生层级 | **IMPACT** 框架让人类直接操控 VICS 实体，生成高质量 **corner case** | 在 **I‑VIT** Testbed 上实现 **实/虚交互** 测试 |
| **[22] Multi‑Source Human‑in‑the‑Loop Digital Twin Testbed** | 混合现实 + 数字孪生 的 **CAV** 测试平台 | **MSH‑MCCT** 将真实/虚拟 CAV 与 HDV 融合，支持多源控制输入 | 车队实验展示 **物理‑虚拟协同** 能力 |
| **[34] ReDAG‑RT** | **ROS 2** 多 DAG 实时调度 | **Rate‑Priority** 全局就绪队列，保持 **每 DAG 并发上限**，无需修改 ROS 2 API | 在 Humble 环境中对比单/多线程执行器，截止误差降低至 **≈30%** |
| **[36] Manufacturing Micro‑Patterned Surfaces with Multi‑Robot Systems** | 多机器人 **分布式覆盖** 与 **埃尔格控制** | 使用 **Ergodic control** 分配覆盖分布，压缩轨迹历史通信 | 实验证明摩擦系数下降、可扩展制造 |
| **[37] SG
