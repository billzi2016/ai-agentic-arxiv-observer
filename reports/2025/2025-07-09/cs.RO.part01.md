# 2025-07-09 · cs.RO · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑07‑09 机器人学（cs.RO）研究动态报告**  
*共 23 篇论文（第 1/1 部分）*  

---

## 1. 关键热点概览

| 热点方向 | 代表性技术/模型 | 主要任务/场景 | 实验验证 |
|----------|----------------|---------------|----------|
| **Sim2Real 与鲁棒插入/装配** | Failure‑forecasting 模块 + RL 插入策略 | 高精度节律插入（nut‑into‑bolt） | 仿真 + 真实机器人长序列实验，单次成功率显著提升 |
| **腿式/类人机器人纵向运动** | 主动腰关节 + Contact‑Guided Curriculum Learning (CGCL) | 墙体/烟囱爬升、全身协同行走 | KLEIYN 在 0.8–1 m 壁宽上 150 mm/s，速度比传统快 50× |
| **无人机视觉‑语言导航 + 动态控制** | LLM‑驱动的 VLN + Nonlinear Model Predictive Control (NMPC) | 城市 3D 环境路径规划、障碍规避 | AirSim 高保真仿真，显著提升成功率与效率 |
| **太空探测自主性** | REASIMO AI‑assisted “personality‑driven”框架 | 冰月（Europa/Enceladus）着陆器异常检测与恢复 | JPL 着陆‑操纵平台实验，展示全自主采样能力 |
| **采样‑驱动的运动规划** | Episodic RRT (ERRT) + DRL 探索 Episode | 高维/拥挤环境路径搜索 | 2‑D/3‑D/6‑D 实验，成功率从 19% → 98%，速度最高 107× |
| **学习型 MPC 与多样化解** | Q‑guided Stein Variational MPC (Q‑SVMPC) | 机器人导航、操作、果实采摘 | 样本效率提升，鲁棒性优于传统 MPC / RL |
| **多任务多智能体** | Skill Graph + 层次 MARL | 同时解决不相关任务的协作 | 超越最新层次 MAPPO，公开代码 |
| **人机交互安全感知** | 参数化安全模型（引入 ρ） | 救援情境下的主观安全感 | 受试者实验揭示情绪、信任、角色对感知安全的影响 |
| **视觉‑语言导航 & 开放词汇** | LOVON (LLM‑层次规划 + 开放词汇检测) | 长程、动态目标搜索 | 多种四足平台实测，插拔式即插即用 |
| **软体穿戴与自适应衣物** | SWAG（软体展开‑生长） | 辅助穿衣机器人 | 多种服装形态实验，成功率高 |
| **软体爬行机器人定位与转向** | 外部 tip‑steering + 3‑DOF 软体生长 | 管道/洞穴导航与定位 | 3‑D 管网实验，最大转向角 51.7° |
| **高层次安全‑感知的多模态学习** | 4D Diffusion Policy (DP4) | 视觉模仿学习的 3‑D/4‑D 空间‑时间感知 | 17 项仿真任务 + 3 项真实任务，成功率提升 6.4‑16.4% |
| **人机协作的摩擦估计** | 在线基于触觉的静/动摩擦、接触半径估计 | 平面内手持抓取滑动 | 仿真 + 实机验证，加入 slip‑stick 启发式提升鲁棒性 |
| **全栈自动驾驶共仿** | CarMaker + ROS + Apollo 场景自动生成 | 自动驾驶系统虚拟测试 | 真实数据生成的场景快速验证 |
| **SLAM 优化器对比** | g2o vs Ceres 在 Cartographer 中的 scan‑matching | 实时定位与建图 | Ceres 收敛更快、精度更高，g2o 在局部障碍检测有优势 |
| **群体行为理论** | 观察者‑依赖的出现/群体概念框架 | 机器人群体的“群体性”与“出现性”定义 | 提出定量指标，为 swarm 设计提供理论基底 |
| **信息路径规划** | Bounomodes（“牛在吃草”） + DRL 学习的局部探索 | 集群异常（植物病害、污染）探测 | 超越传统 boustrophedon 方法，实验验证 |
| **腕部触觉反馈在远程手术** | 软气动腕部触觉装置 | 远程手术触力感知 | 受试者在 dVRK 上实验显示误差下降、动作时间延长（速‑准权衡） |
| **足式机器人导航** | Legged Open‑Vocabulary Object Navigator (LOVON) | 长程目标寻找与路径规划 | 在 Unitree Go2、B2、H1‑2 上实时演示 |
| **可扩展软体机器人** | 可伸展软体“vine robot”外部 tip‑steering | 管道/地下通道检查 | 实时 3‑D 定位、转向角 51.7°、可在 2.5 cm 管中行进 |
| **层级强化学习的工具操作** | GCRL（Goal‑conditioned RL）+ 特征编码器 | 多指手使用可动工具（镊子）抓取 | 真实实验成功率 70.8% |
| **层次统一控制** | Unified Loco‑Manipulation Controller (ULC) | 人形机器人全身协同移动+操控 | Unitree G1 实验，轨迹跟踪、工作空间均优于分层基线 |
| **多层特征映射的语义导航** | MLFM（Multi‑Layered Feature Map） | 零‑shot语言驱动的多目标导航 | 在 LangNav 数据集上超过最先进的零‑shot基准 |

> **总体趋势**：  
> 1. **从“单一模块”向** **统一、层次化的端到端控制** 迁移（如 ULC、Failure‑forecasting、Q‑SVMPC）。  
> 2. **大语言模型（LLM）与视觉‑语言多模态** 正在渗透 UAV、四足、开放词汇导航等任务。  
> 3. **软体机器人与可生长结构** 在狭窄、复杂环境（管道、穿戴）中的可操作性显著提升。  
> 4. **强化学习驱动的采样/规划**（ERRT、Bounomodes）突破了传统随机采样的维度诅咒。  
> 5. **人机交互安全、触觉反馈以及人因因素** 的量化建模逐渐成为系统设计的必备环节。  

---

## 2. 详细论文梳理

### 2.1 Sim2Real 与鲁棒插入任务  
**[1] Failure Forecasting Boosts Robustness of Sim2Real Rhythmic Insertion Policies**  
- **核心贡献**：在仿真训练的插入策略中加入**故障预测网络**，实时检测潜在失误并触发**提升并重新尝试**的恢复动作。  
- **技术亮点**：  
  - 将扳手姿态从机器人坐标系映射到**螺母坐标系**，显著提升仿真到真实的迁移性能。  
  - 使用 **6‑D pose tracking** 实时校准，实现高精度对齐、插入与旋转。  
- **实验**：在仿真与真实平台（螺母‑螺栓）上进行长序列实验，单次成功率高于传统 RL 插入策略，并在重复任务中保持稳定性能。  

### 2.2 主动腰关节的四足机器人  
**[2] KLEIYN : A Quadruped Robot with an Active Waist for Both Locomotion and Wall Climbing**  
- **贡献**：首次在四足机器人中集成 **主动腰关节**，实现 **垂直爬壁**（chimney climbing）。  
- **学习策略**：提出 **Contact‑Guided Curriculum Learning (CGCL)**，逐步提升垂直接触难度，使机器人在 **800–1000 mm 壁宽** 上以 **150 mm/s** 速度爬升，速度比传统机器人快 **50 倍**。  
- **实验**：实际硬件演示，验证腰关节对窄壁追踪能力的显著提升。  

### 2.3 视言语言导航 + NMPC 的无人机系统  
**[3] SkyVLN: Vision-and-Language Navigation and NMPC Control for UAVs in Urban Environments**  
- **框架**：融合 **大语言模型（LLM）** 对自然语言指令的理解、**视觉感知** 与 **Nonlinear Model Predictive Control (NMPC)** 的动态障碍规避。  
- **创新模块**：  
  - **Fine‑grained Spatial Verbalizer**：将语言细化为空间词汇。  
  - **History Path Memory**：记忆历史路径以支持回溯和消歧。  
- **仿真平台**：基于 **AirSim** 的高保真城市环境。  
- **结果**：在未见环境中 **导航成功率与效率显著提升**（相对基线提升 30%+）。  

### 2.4 AI 驱动的冰月探测自主系统  
**[4] AI Space Cortex: An Experimental System for Future Era Space Exploration**  
- **系统**：REASIMO（Robust, Explainable Autonomy for Scientific Icy Moon Operations），实现 **异常检测、自动恢复** 与 **预训练行为** 的 AI 驱动控制。  
- **关键技术**：人格化的 AI 框架、混合感知与决策、基于 **JPL** 的着陆‑操纵测试台。  
- **实验**：在实验室模拟的欧罗巴/恩克拉多斯表面条件下完成 **全自主采样**，展示在 **长通信延迟** 环境下的可行性。  

### 2.5 以深度强化学习驱动的采样‑型 RRT  
**[5] Growing Trees with an Agent: Accelerating RRTs with Learned, Multi-Step Episodic Exploration**  
- **方法**：**Episodic RRT (ERRT)** 用 **Deep RL** 生成 **多步探索 episode** 替代随机点。  
- **优势**：  
  - **聚焦探索** 对抗维度诅咒；  
  - **显著降低碰撞检测次数 (>99.6%)**；  
  - **产生本质连通的路径段**。  
- **实验**：在 2‑D/3‑D/6‑D 环境，尤其是 6‑D 机械臂场景，成功率从 **19% → 98%**，规划速度提升至 **107×**，路径长度缩短约 **50%**。  
- **变体 ERRT\***：在 3‑D 环境中 **近最优解** 收敛速度提升 **29×**。  

### 2.6 Q‑Guided Stein Variational MPC  
**[6] Q‑Guided Stein Variational Model Predictive Control via RL‑informed Policy Prior**  
- **核心思路**：把学习型 MPC 视为 **轨迹级后验推断**，利用 **Stein Variational Gradient Descent (SVGD)** 在 **soft Q‑value** 引导下维护 **多样化解**，避免单一解的模式崩溃。  
- **实验**：在导航、机械臂操作以及 **真实水果采摘** 场景中，**样本效率提升**、**鲁棒性增强**，优于纯 MPC、纯模型自由 RL 与 CEM/MPPI 等基准。  

### 2.7 多任务多智能体的技能图  
**[7] Multi‑Task Multi‑Agent Reinforcement Learning via Skill Graphs**  
- **结构**：**Skill Graph** 负责高层任务拆解，低层使用标准 MARL（如 MAPPO）。  
- **创新**：  
  - 处理 **不相关任务**，扩大 MT‑MARL 的适用范围；  
  - **Skill Graph** 与底层解耦，提升 **知识迁移**。  
- **实验**：在多任务 MARL 基准上超越最新 **层次 MAPPO**，代码公开。  

### 2.8 人体安全感知的参数化模型  
**[8] Integrating Perceptions: A Human‑Centered Physical Safety Model for Human‑Robot Interaction**  
- **模型**：在传统 **距离/速度安全阈值** 基础上加入 **个人化参数 ρ**，捕捉 **主观安全感** 差异。  
- **人因实验**：模拟救援情境，收集 **情绪、信任、角色** 信息。  
- **发现**：可预测行为、一致性以及正面情绪显著提升 **感知安全**；受试者分为少数 **用户类型**，为 **自适应安全模型** 提供依据。  

### 2.9 4D 扩散政策（视觉模仿）  
**[9] Spatial‑Temporal Aware Visuomotor Diffusion Policy Learning**  
- **方法**：**4D Diffusion Policy (DP4)** 将 **3‑D 场景重建** + **未来 3‑D 场景预测** 融入 **diffusion‑based** 模仿学习，实现 **空间‑时间感知**。  
- **实验**：在 **Adroit、DexArt、RLBench** 三大仿真基准（共 17 项任务）以及 3 项真实机器人任务上，平均成功率提升 **6.45%–16.4%**。  

### 2.10 开放词汇的四足导航  
**[10] LOVON: Legged Open‑Vocabulary Object Navigator**  
- **框架**：LLM 提供 **层次任务规划**，开源 **视觉检测模型**（如 CLIP、Grounding‑DINO）实现 **开放词汇目标** 检测。  
- **鲁棒性技术**：**Laplacian Variance Filtering** 用于视觉抖动抑制；**功能执行逻辑** 保障实时搜索、导航与目标抓取。  
- **实测**：在 **Unitree Go2、B2、H1‑2** 上完成长序列动态目标寻找，系统即插即用。  

### 2.11 对抗环境下的分布式协同定位  
**[11] Distributed Fault‑Tolerant Multi‑Robot Cooperative Localization in Adversarial Environments**  
- **算法**：**自适应事件触发通信** + **鲁棒分布式 EKF**，可在 **传感器受扰** 与 **通信干扰** 情况下保持定位误差低。  
- **理论**：给出 **收敛与稳定性** 证明，证明对 **有界对抗区域** 的容错性。  
- **实验**：在 **Robotarium** 平台对比传统方法，显示 **定位精度提升** 与 **通信负载下降**。  

### 2.12 基于流函数的四旋翼避障  
**[12] Stream Function‑Based Navigation for Complex Quadcopter Obstacle Avoidance**  
- **核心**：将障碍抽象为 **2‑D 刚体表面**，利用 **Vortex Panel Method (VPM)** 生成流函数；结合 **MPC‑HOCBF**（高阶控制障碍函数）实现快速避障。  
- **感知**：**自适应 Kalman Filter (AKF)** 预测障碍运动，结果用于 **MPC‑HOCBF** 中的约束。  
- **平台**：PX4 + Clover drone（Gazebo）以及真实 **COEX Clover**，实现 **实时** 复杂环境避障。  

### 2.13 层次化工具操作（多指手）  
**[13] Hierarchical Reinforcement Learning for Articulated Tool Manipulation with Multifingered Hand**  
- **结构**：**低
