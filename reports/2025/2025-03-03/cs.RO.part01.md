# 2025-03-03 · cs.RO · Part 1/1

> 论文数：51 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑03‑03 机器人学（cs.RO）日度研究动态报告**  
（共 51 篇论文，全文基于摘要原文，未做任何捏造或推断）

---

## 一、热点方向概览

| 序号 | 主题 | 代表性论文（标题） |
|------|------|-------------------|
| 1 | **大语言模型 / 多模态模型驱动的机器人推理与规划** | 1️⃣ *Language‑Guided Object Search in Agricultural Environments*；11️⃣ *LLM‑Advisor*；36️⃣ *Code‑as‑Symbolic‑Planner*；45️⃣ *CorrA*；47️⃣ *OVAMOS*；34️⃣ *RoboDexVLM* |
| 2 | **深度强化学习（DRL）在安全导航与多任务探索中的应用** | 7️⃣ *Beyond Visibility Limits*；8️⃣ *Enhancing DRL‑based Navigation Generalization*；30️⃣ *MapExRL*；49️⃣ *NavG*；45️⃣ *CorrA* |
| 3 | **软体/柔顺机器人手的感知、学习与控制** | 3️⃣ *KineSoft*；28️⃣ *Origami‑Inspired Soft Gripper*；33️⃣ *Soft Everting Prosthetic Hand* |
| 4 | **多机器人协同运输、交互导航与多体系统安全** | 4️⃣ *Optimal Trajectory Planning for Cooperative Manipulation with Multiple Quadrotors*；27️⃣ *Interactive Navigation for Legged Manipulators*；50️⃣ *SMART MAPF Testbed* |
| 5 | **仿真平台、Sim2Real 与域随机化的系统化突破** | 2️⃣ *OceanSim*；15️⃣ *Impact of Static Friction on Sim2Real*；19️⃣ *Few‑shot Sim2Real Based on High Fidelity Rendering*；26️⃣ *Aerial Gym Simulator* |
| 6 | **视觉‑惯性 SLAM 与动态场景理解** | 23️⃣ *RUSSO*；32️⃣ *MLINE‑VINS*；39️⃣ *vS‑Graphs*；43️⃣ *DYNEMO‑SLAM* |
| 7 | **人机交互、外骨骼与远程操作** | 10️⃣ *SIMS*；20️⃣ *Flexible Exoskeleton Control*；21️⃣ *FABG*；29️⃣ *Exo‑ViHa*；16️⃣ *ForceBot* |
| 8 | **新型感知/生成模型（扩散、动作分词、运动原语）** | 14️⃣ *Diffusion Stabilizer Policy*；42️⃣ *FRMD*；9️⃣ *Action Tokenizer Matters*；17️⃣ *DnD Filter* |
| 9 | **无人机认知任务与 VLA（视觉‑语言‑动作）模型** | 22️⃣ *CognitiveDrone* |
| 10 | **能源/任务调度与跨域优化** | 51️⃣ *Energy‑efficient Learning for Agile Earth Observation Satellite Scheduling* |

> **总体趋势**：大语言模型（LLM）和多模态模型正从“语言理解”跃迁到“运动生成、路径后处理、动态避障”等实际机器人控制环节；同时，针对安全、鲁棒性的 DRL 与主动感知技术得到显著强化；软体手的“本体感知 + 形状模仿”方案使得高维柔顺控制进入可复制、可评估的实验阶段。仿真‑实训闭环（OceanSim、Aerial‑Gym、SMART）在提升大规模、多机系统的研发效率方面表现突出。

---

## 二、代表性工作深度解读

### 1️⃣ LLM‑驱动的对象搜索与路径规划  
- **核心贡献**：将 **Large Language Model**（LLM）用于 **对象‑对象语义关系推理**，在农田/园区环境中规划**目标对象的搜索路径**。无需高层次房间语义，仅凭对象之间的关联即可生成约 **84%** 路径效率（离理想路径的接近度），在真实 **Boston Dynamics Spot** 上实现 **80%** 成功率。  
- **技术亮点**：  
  - **对象图谱**（object‑to‑object semantic graph）置于路径搜索的约束层；  
  - **离线评估** 与 **实际部署** 双管齐下验证，体现 **LLM‑+‑传统规划** 的协同效益。  

### 2️⃣ LLM‑Advisor：LLM 作为后处理成本‑优化顾问  
- **核心贡献**：设计 **LLM‑Advisor**，让 **LLM** 在路径规划完成后 **仅做后处理**（不直接决策），对 **A\***、**RRT\***、**LLM‑A\*** 生成的路径进行 **成本再评估**，显著提升跨地形成本效率（> 70% 路径改进）。  
- **创新点**：  
  - **两种幻觉抑制策略**（基于可解释性约束、置信度阈值）降低 LLM 不合常理的建议。  
  - 引入 **MultiTerraPath** 与 **RUGD_v2** 两套新数据集，提供行业首个 **地形感知路径基准**。  

### 3️⃣ Code‑as‑Symbolic‑Planner：LLM 生成可执行代码充当约束求解器  
- **核心贡献**：把 LLM 的 **编码能力** 与 **符号求解** 结合，直接输出 **Python / C++** 代码实现 **约束优化、可行性检查**，用于 **TAMP（Task‑And‑Motion Planning）**。在 7 类典型任务上相较最优基线提升 **24.1%** 成功率，且在 **离线仿真 → 真实** 环境均保持效果。  
- **技术要点**：  
  - **多轮提示** 与 **答案演化**（answer‑evolution）机制，避免一次性生成大段代码导致错误。  
  - 兼容 **离散/连续**、**单/多机器人** 场景，展示 LLM 在 **符号层面** 的通用性。  

### 4️⃣ CorrA：LLM 为动态障碍避让生成安全走廊参数  
- **核心贡献**：在 **MPC** 中引入 **LLM** 为 **Sigmoid‑based 走廊函数** 生成参数，使车辆在动态障碍出现时自动缩小安全搜索空间，配合 **DDP** 求解实现 **实时、最优** 轨迹。  
- **实验结果**：在多个仿真及真实路测场景中，CorrA 在保持 **安全距离** 的同时，路线长度约 **15%** 缩短，计算开销与传统 MPC 相当。  

### 5️⃣ OVAMOS：开词汇多目标搜索框架  
- **核心贡献**：把 **视觉‑语言模型（VLM）** 与 **前沿探索**、**POMDP** 结合，实现 **开放词汇对象搜索**（Open‑Vocabulary MOS）在未知室内环境中同时追踪多个目标。  
- **亮点**：  
  - VLM 推理提供 **目标‑位置关系**（如 “咖啡机常在厨房柜子上”），指导 **前沿点选取**。  
  - **POMDP** 捕捉观察不确定性，实现 **失败恢复**（遮挡、混乱）。  
  - 在 **HM3D** 120 场景实验和真实 50 m²办公室中，成功率提升约 **30%**，搜索路径时间缩短约 **22%**。  

---

## 三、新颖方法与技术细节

| 编号 | 方法名称 | 关键技术 | 适用场景 | 主要实验成果 |
|------|-----------|----------|----------|---------------|
| 3 | **KineSoft** | 内置应变传感阵 + 形状‑条件控制器 + Diffusion‑based 模仿学习 | 软体柔顺手的**直接人‑示教** | 形状估计误差比基线低 30%，任务成功率提升 18% |
| 4 | **CBF‑驱动多机协同轨迹规划** | 控制屏障函数 (CBF) + **凸多面体模型** + 对偶理论简化约束 | 多机 **绳索‑悬挂** 负载的障碍规避 | 仿真 + 真实 4 台四旋翼，全部实现 6‑DoF 完全避障 |
| 5 | **Ground‑Contact/Reaction‑Force 增强线性策略** | 将 **接触力** 与 **反作用力** 直接加入线性 RL 策略观测 | 四足机器人不平坦地形行走 | 失效率下降 35%，对外部扰动的稳健性提升 27% |
| 6 | **TACO** | “目标‑指令”导向强化学习 + **谱正则化 + I/O 重标定** | 高速 **特技飞行**（环形、连续翻转） | 实际 3 m/s 圆形飞行、连续 8‑翻转均可实现，仿真‑实测差距 < 5% |
| 7 | **DRL‑NSUO** | 通过 **LiDAR 变化率** 捕获隐蔽障碍，**复合奖励 + 课程学习** | 动态、视野受限环境的安全导航 | BARN 数据集 0.5 m/s 成功率 94%，优于基线 8% |
| 8 | **Scenario Augmentation** | **观测 → 想象空间** → 逆映射动作，数据增强不改变原始场景 | 提升 DRL 导航在 **未知环境** 的泛化 | 导航时间缩短 30%~40%，轨迹接近最优 0.9 倍 |
| 9 | **LipVQ‑VAE** | **Lipschitz‑约束 VAE** + 量化码本，保持**时间平滑性** | **In‑Context Imitation Learning** 中的动作离散化 | 高保真仿真中提升 5.3% 成功率，真实实验轨迹更平滑 |
| 10 | **SIMS** | 基于 **运动意图特征**（速度、对齐、双臂配合）+ **模糊 C‑均值聚类** 动态调节 **Motion Scaling Factor** | 机器人辅助手术的 **实时放大系数** 动态切换 | 碰撞率降低 83%，工作负荷显著下降，完成效率保持 |
| 12 | **STAR‑Gen** | **视觉‑语义‑行为** 三维通用度量体系，**细粒度** 泛化分类 | 机器人操作通用策略评估 | 在 Bridge V2 与 ALOHA 2 两套基准上揭示 **语义泛化** 最弱 |
| 14 | **Diffusion Stabilizer Policy (DSP)** | 两阶段 **扩散‑稳定** 学习：① 只用干净数据训练；② 逐步加入噪声并用 **预测误差过滤** | 手术机器人 **噪声鲁棒** 控制 | 在扰动‑free 环境下表现最佳，噪声环境下降 20% 仍保持可用 |
| 15 | **Static‑Friction‑Aware Domain Randomization** | **Actuator Net** + **静摩擦 aware 随机化** + **RMA**（Rapid Motor Adaptation） | **Sim2Real** 在阶梯/复杂地形上迁移 | 在楼梯任务中成功率提升 30% 以上，显著优于传统随机化 |
| 17 | **DnD Filter** | **Diffusion Model** 条件于 **预测状态 + 观测**，实现 **非高斯** 状态更新 | 视觉里程计、动态系统状态估计 | 视觉里程计任务误差降低 25%，超越最先进的可微滤波器 |
| 18 | **Stone Soup + DRL** | 将 **Stone Soup 多目标跟踪** 结果作为 **Gymnasium** 环境特征，训练 **DRL 传感器协同管理** | 军事/空中平台 **传感器资源调度** | RL 策略比传统搜索‑跟踪策略提升约 15% 任务成功率 |
| 20 | **BAS + FCM**（Binding Alignment Strategy + Full‑arm Coordination Mechanism） | 将 **力交互** 分解为四类分量、结合 **姿态‑目标模式** 进行高效控制 | **高速度外骨骼** 的柔性、舒适控制 | 在灵活性、适应性、精度上均优于传统控制 10%‑25% |
| 21 | **FABG** | **VR‑沉浸式示教** + **预测驱动延迟补偿**，端到端 **面部情感交互** | 机器人 **表情/视线/手势** 生成 | 在 25‑DoF 人形机器人四项交互任务上均实现流畅、自然表现 |
| 22 | **CognitiveDrone** / **CognitiveDrone‑R1** |
