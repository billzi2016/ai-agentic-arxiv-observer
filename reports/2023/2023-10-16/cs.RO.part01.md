# 2023-10-16 · cs.RO · Part 1/1

> 论文数：24 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑10‑16 cs.RO 每日研究动态报告  

## 一、概览  

当天共收录 **24 篇** 机器人学（cs.RO）论文，内容横跨 **大语言模型（LLM）在机器人中的驱动、感知融合与视觉‑惯性 SLAM、跨形态学习与域随机化、形式化规划与安全控制、定位与地图构建、特殊平台设计、以及端到端自动驾驶与通用操作** 等热点方向。  

从总体来看，**“大模型+机器人”** 的组合正快速渗透到技能习得、导航、任务规划和交互三个层面；**多模态感知融合**（LiDAR+UWB、视觉‑惯性、视觉‑语言）在提升鲁棒性和降低部署成本方面表现突出；**跨机器人形态的统一策略**（如 ManyQuadrupeds、BayRnTune）和 **仿真‑真实迁移**（Sim‑to‑Real）技术正逐步抹平系统差异，为大规模、低成本的机器人部署提供可行路径。  

以下按照**研究主题**进行分组，先概括该方向的共性进展，再逐篇阐述每篇论文的核心贡献、技术要点、实验验证以及潜在应用。

---

## 二、主题一：大语言模型（LLM）赋能机器人技能、规划与交互  

### 1. 共同趋势  
- **LLM 作为语义先验**，为机器人提供人类常识或任务分解的“语义猜测”。  
- **不直接生成控制指令**，而是 **作为启发式或高层规划器**，与传统感知‑规划‑控制循环结合，降低对实际环境的依赖。  
- **实验均在真实室内/实验室环境**，验证了在**未知或零样本任务**中的有效性。  

### 2. 代表性工作  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 任务/实验场景 |
|------|----------|----------|----------|----------------|
| **[1]** | **Bootstrap Your Own Skills (BOSS)** | 首个利用 LLM 引导 **skill bootstrapping** 的框架，实现从原始原语到长时序复杂任务的自监督习得。 | - LLM 给出有意义的技能链路<br>- 代理在 **无奖励** 环境中自行练习<br>- 与传统无监督 skill acquisition 对比，零样本任务成功率显著提升 | 真实家庭环境中的厨房、客厅等多房间任务 |
| **[4]** | **Navigation with Large Language Models: Semantic Guesswork as a Heuristic for Planning** | 提出 **Language Frontier Guide (LFG)**，把 LLM 的“语义猜测”转化为探索启发式，提升未知环境下的路径发现速度。 | - 将 LLM 输出映射为 **搜索前沿概率**<br>- 可结合 **拓扑图** 或 **metric map** 两种规划框架 | 实际室内楼层、仿真基准；对比未加语义的探索方法 |
| **[19]** | **Interactive Task Planning with Language Models** | 通过 **函数调用 + 视觉 grounding** 的轻量框架，实现交互式长时序任务规划，能够在执行中实时接收新指令并重新规划。 | - 采用 **预训练视觉模型** 将场景映射到语言<br>- 高层指令通过 LLM 生成，低层技能通过函数调用执行 | 现场制作 **牛奶茶** 示例，展示跨任务的快速适配性 |
| **[20]** | **Vision and Language Navigation in the Real World via Online Visual Language Mapping** | 将 LLM 的指令解析、**在线视觉‑语言地图** 与 **DD‑PPO 本地控制** 融合，实现真实机器人在未知实验室环境中的 VLN（Vision‑Language Navigation）。 | - LLM‑based **Instruction Parser** → 宏动作序列<br>- **Language Indexing‑based Localizer** 将每个宏动作关联到地图上的 waypoint | LoCoBot WX250 在未见实验室环境中完成指令追踪，无额外微调 |
| **[18]** | **Zero-Shot Robotic Manipulation with Pretrained Image‑Editing Diffusion Models (SuSIE)** | 首次使用 **图像编辑扩散模型**（InstructPix2Pix）生成 **中间子目标图像**，引导低层目标条件政策，实现零样本操作。 | - 将 **Internet‑scale visual knowledge** 融入子目标预测<br>- 低层政策仅需 **goal‑conditioned** 学习 | CALVIN 基准及真实机器人操作，显著超越已有语言条件政策 |
| **[5]** | **RoboLLM: Robotic Vision Tasks Grounded on Multimodal Large Language Models** | 将 **Multimodal Large Language Model (MLLM) – BEiT‑3** 作为统一感知骨干，覆盖 **检测、分割、识别** 等多任务，在 **ARMBench** 仓库场景中实现“一站式”视觉管线。 | - 通过少量微调即可适配全部视觉任务<br>- 显著降低 **模型选择 / 调参成本** | 真实仓库机器人抓取、分拣实验，性能超基线 |

### 3. 小结  
- **LLM 从“语言模型”转向“认知助理”**：提供任务拆解、语义约束、子目标生成等功能，而非直接控制。  
- **系统集成**（如 LFG、RoboLLM、SuSIE）已经在 **真实硬件** 中验证，可期待在 **服务机器人、物流机器人** 中快速落地。  

---

## 三、主题二：多模态感知融合与视觉‑惯性 SLAM  

### 1. 共同趋势  
- **融合不同传感器的优势**（LiDAR 高精度距离、UWB 具备 NLOS 能力、视觉提供语义），提升 **定位鲁棒性** 与 **物体识别**。  
- **标记（fiducial）技术**与 **可动摄像头** 结合，显著扩展视野，实现 **低成本、精度可达厘米级** 的室内定位。  

### 2. 代表性工作  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|----------|-----------|
| **[2]** | **3D‑BBS: Global Localization for 3D Point Cloud Scan Matching Using Branch‑and‑Bound Algorithm** | 将 2D BBS 扩展至 **3D LiDAR 全局定位**，在 **GPU‑加速的 BnB** 框架下实现 **~878 ms** 的实时定位。 | - 稀疏哈希表存储 **层次化体素**<br>- **旋转‑平移空间分支** 提升搜索效率<br>- **Batch BnB** 完全利用 GPU 并行 | 仿真 + 真实室内点云，对比多种全局配准方法，精度与速度均领先 |
| **[6]** | **Moving Object Localization based on the Fusion of Ultra‑WideBand and LiDAR with a Mobile Robot** | 通过 **LiDAR+UWB** 融合实现 **移动目标的高精度定位**，克服 LiDAR 视线遮挡的弱点。 | - **三模块**：LiDAR 目标检测 → 方向估计 → **Pose Graph Optimization** 融合 LiDAR、UWB、里程计 | 多场景实验（室内走廊、仓库），定位误差显著低于单 LiDAR 方法 |
| **[7]** | **Autonomous Mapping and Navigation using Fiducial Markers and Pan‑Tilt Camera for Assisting Indoor Mobility of Blind and Visually Impaired People** | 使用 **全向云台摄像头 + Fiducial 标记** 构建 **视觉助航（VA）系统**，在 GPS‑不可用室内实现 **±8 cm** 定位误差。 | - 360° 视野降低标记需求<br>- 与 **Hector‑SLAM、ORB‑SLAM3、UcoSLAM** 对比显著提升 | 真实医院/校园环境实验，对比三项误差指标 |
| **[23]** | **The Invisible Map: Visual‑Inertial SLAM with Fiducial Markers for Smartphone‑based Indoor Navigation** | 将 **Graph SLAM** 与 **手机 IMU / 摄像头** 融合，利用 **fiducial 标记** 生成 **建筑级 3D 地图**，提供 **超参数自动调节** 方法。 | - 通过 **标记-位姿约束** 优化图结构<br>- 新的 **超参数自适应调节** 机制 | 手机实测，映射误差保持在厘米级 |
| **[13]** | **A perching and tilting aerial robot for precise and versatile power tool work on vertical walls** | 将 **四旋翼 + 主动吸附** 与 **倾斜线性工作台** 结合，实现 **垂直墙面钻孔、锚固**，单次最大 **150 N** 推力。 | - 通过 **飞行姿态** 完成对墙面对齐与进给<br>- 视觉引导的 **6 mm** 钻孔精度 | 30 次混凝土钻孔实验，展示对定位误差的容错能力 |
| **[22]** | **Manta Ray Inspired Flapping‑Wing Blimp** | 首次提出 **鳐鱼式扑翼** 软体气球平台，证明 **扑翼驱动** 相比螺旋桨在 **航程/能效** 上的优势。 | - 研究 **翼形 & 拍动参数** 对推力的影响<br>- 实验验证 **更大航程** | 室内外飞行实验，对比传统螺旋桨气球 |
| **[24]** | **Greedy Perspectives: Multi‑Drone View Planning for Collaborative Perception in Cluttered Environments** | 在多机 **视角规划** 中加入 **遮挡感知** 与 **碰撞约束**，实现 **次优视角奖励** 增长 **14%**（相较于编队规划）。 | - **子模最大化** + **序贯贪心** + **碰撞/遮挡约束**<br>- 多场景、多演员行为评估 | 5 种复杂环境实验，展示在保持安全的同时提升感知质量 |

### 3. 小结  
- **标记‑辅助视觉 SLAM** 已经可以在 **智能手机** 与 **辅助盲人** 两类消费/福利场景中部署，成本低、精度高。  
- **跨模态融合（LiDAR+UWB、视觉‑惯性）** 解决了 **视线遮挡** 与 **鲁棒性** 双难题，适用于 **移动对象追踪** 与 **室内机器人协作**。  
- **新型机体（垂壁机、鳐鱼扑翼气球）** 通过 **结构‑动力学创新** 扩大了机器人作业的空间范围，尤其在 **高处作业** 与 **长续航** 方面呈现潜力。

---

## 四、主题三：跨形态统一学习、域随机化与自适应仿真‑真实迁移  

### 1. 共同趋势  
- **一次训练，多机器人共享**：通过 **中心模式发生器（CPG）**、**策略细粒度调节**、**贝叶斯域随机化** 等手段，实现 **形态、质量、自由度变化** 的统一控制。  
- **在线残差学习** 与 **策略微调** 进一步缩小 **sim‑to‑real Gap**，提高真实系统的安全性与效率。  

### 2. 代表性工作  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|----------|-----------|
| **[10]** | **ManyQuadrupeds: Learning a Single Locomotion Policy for Diverse Quadruped Robots** | 只用 **一个策略** 支持 **3 种形态、12‑/16 DoF、质量 2‑200 kg** 的四足机器人，采用 **中枢模式发生器 (CPG) + Pattern Formation (PF) 层** 实现跨平台迁移。 | - CPG 负责 **节律生成**<br>- PF 层仅调 **步幅/步高** 参数<br>- Sim‑to‑Real 在 **Go1 / A1** 上验证，负载 15 kg 仍保持稳定 | 大规模仿真训练；真实机器人实验展示鲁棒性 |
| **[12]** | **Efficient Sim‑to‑real Transfer of Contact‑Rich Manipulation Skills with Online Admittance Residual Learning** | 提出 **离线‑在线混合框架**：离线阶段使用 **模型无关 RL + domain randomization**，在线阶段学习 **顺应控制残差**（基于力传感器），实现 **装配、枢轴、拧螺** 等高接触任务的快速迁移。 | - **残差学习** 只微调 **顺应参数**，大幅提升真实表现<br>- 强化学习在仿真中获取 **运动 + 控制** 参考 | 与现有 Sim‑to‑Real 方法对比，真实机器人在装配任务中成功率提升显著 |
| **[16]** | **BayRnTune: Adaptive Bayesian Domain Randomization via Strategic Fine‑tuning** | 在 **Bayesian Domain Randomization** 基础上，引入 **策略性微调**（挑选历史策略作为先验），显著缩短每轮训练时间。 | - 对比 **四种微调策略**，展示 **更快收敛** 与 **更高累计奖励**<br>- 实验覆盖 **从基准任务到复杂腿式机器人** | 5 个仿真环境实验，学习效率提升 30%+ |
| **[11]** | **Adaptive Robot Assistance: Expertise and Influence in Multi‑User Task Planning** | 在 **多用户任务规划** 场景中，将 **人类专家水平** 与 **机器人影响力** 视作 **不可观测状态**，以 **POMDP** 表示；提出 **Attention‑Switching** 策略，将大问题拆解为 **多个小型 POMDP**，提升可扩展性。 | - 通过 **注意力切换** 生成 **交互优先级**<br>- 在 **kit fulfillment** 仿真中提升团队整体完成率 | 与基线均等资源下对比，团队效率提升约 15% |
| **[14]** | **Temporally Robust Multi‑Agent STL Motion Planning in Continuous Time** | 采用 **连续 Bézier 曲线** 参数化，直接在 **连续时间** 优化 **STL（Signal Temporal Logic）** 规范的 **时间鲁棒性**，显著加速相对于离散 MILP 方法的求解。 | - 曲线的 **曲率+时间** 分离参数化<br>- **鲁棒性最大化** → 允许更大时间偏移仍满足约束 | 多机器人编队实验，计算时间下降 3‑5 倍，鲁棒性提升 20% |
| **[21]** | **Collision Cone Control Barrier Functions: Experimental Validation on UGVs for Kinematic Obstacle Avoidance** | 将 **碰撞锥** 概念引入 **控制屏障函数（CBF）**，为 **单轮/双轮非完整车辆** 提供 **前瞻安全约束**，克服传统 CBF 在转向受限模型中的保守性。 | - 通过 **相对速度投影** 构造约束<br>- 同时适用于 **Unicycle** 与 **Bicycle** 动力学 | 仿真 + **Copernicus**（单轮） & **FOCAS‑Car**（自行车） 实车验证，碰撞避免成功率 100% |
| **[15]** | **Revisiting multi‑GNSS Navigation for UAVs — An Equivariant Filtering Approach** | 将 **等变滤波（EqF）** 应用于 **GNSS+IM
