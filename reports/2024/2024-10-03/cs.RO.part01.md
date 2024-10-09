# 2024-10-03 · cs.RO · Part 1/1

> 论文数：25 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑10‑03 cs.RO 每日研究动态报告**  
（共 25 篇论文，全文基于摘要原文撰写，所有专有名词、模型、数据集均保持英文原形）

---

## 一、热点方向概览

| 序号 | 方向 | 代表性论文 | 关键技术关键词 |
|------|------|-----------|----------------|
| 1 | **安全约束下的学习驱动运动控制** | 1、5、16、19 | Composite Control Barrier Function、Koopman‑AE、Non‑linear MPC、Learned Registration‑Relevant Features |
| 2 | **语言/大模型辅助的高层规划与任务推理** | 4、17、24 | Vision‑Language Model (VLM)、Large Language Model (LLM)、PDDL、Online Semantic Planning |
| 3 | **多模态/脑机交互的人机协作** | 2、3 | EEG‑to‑Humanoid、Personalized Risk Maps、脑电解码 |
| 4 | **通用/跨形态的灵巧抓取与双手操作** | 6、10、11、12、23 | Quality‑Diversity、Mixture‑of‑Experts、Human‑Hand Eigengrasps、Single‑Shot 6DoF Pose |
| 5 | **协作式多机器人系统** | 7、13、21 | Surface‑Underwater Collaboration、SwarmCVT、CPHD‑based Sensor Control |
| 6 | **软体机器人自部署与适应** | 20 | Contracting‑Cord Particle Jamming (CCPJ) |
| 7 | **强化学习 + 生成模型的层次任务规划** | 8、14、18、22、25 | Diffusion‑Generated Options、Extremum‑Seeking Wiggling、Mixed Distribution Cross‑Entropy、Retrieval‑Based Local Adaptation、Event‑Camera DRL |

> **整体趋势**：  
> 1. **安全约束的形式化与学习融合**（CBF、Koopman、NMPC）正逐步渗透到无人车、移动机器人与 SLAM 系统。  
> 2. **大模型（VLM/LLM）在任务层面的语义引导**已从“生成静态计划”向“实时、在线、跨模态”升级。  
> 3. **跨形态通用抓取**通过统一动作空间（eigengrasp）或高效数据合成（QD）实现了“一套网络，控制多种机械手”。  
> 4. **多机器人协同**从水下搜证的三级协作到大规模 swarm‑CVT, 逐步加入信息论驱动的感知/控制闭环。  
> 5. **人机交互的非语言通道**（EEG、风险地图）开始在安全关键场景（驾驶、太空/水下）展示可行性。  

以下章节对每个方向的代表性工作进行详细解读，并对各篇论文的核心贡献、方法特性、实验验证和潜在应用进行逐一说明。

---

## 二、方向一：安全约束下的学习驱动运动控制

### 1.1 论文概览

| 论文 # | 标题 | 核心贡献 |
|-------|------|----------|
| **[1]** | **Safe Navigation in Unmapped Environments for Robotic Systems with Input Constraints** | 首次将 **Composite Control Barrier Function (CBF)** 与 **软最大/软最小** 融合，实现 **实时感知 → 局部 CBF → 时变全局 CBF** 的闭环安全控制；在保持 **速度/输入约束** 的同时完成未绘制环境的避障导航。 |
| **[5]** | **Semantic Communication and Control Co-Design for Multi-Objective Distinct Dynamics** | 引入 **Dynamic Semantic Koopman (DSK)** 与 **Logical Semantic Koopman (LSK)** 两层 Koopman‑AE 框架，实现 **语义层面的状态线性化 + 逻辑约束**，显著降低通信样本（‑91.65%）并提升预测/控制性能。 |
| **[16]** | **Custom Non-Linear Model Predictive Control for Obstacle Avoidance in Indoor and Outdoor Environments** | 为 **DJI Matrice 100** 研发 **非线性 MPC**，采用 **B‑spline** 轨迹平滑与 **CasADi** 实时求解，验证了在 **紧凑计算预算** 下的 **室内/室外障碍规避** 能力。 |
| **[19]** | **LiDAR Inertial Odometry And Mapping Using Learned Registration‑Relevant Features** | 将 **学习式特征提取网络** 替代传统手工特征，选取 **对点云配准最重要的 20%** 点即可保持或提升定位精度，显著降低 **内存占用 57.5%** 与 **计算负担**，实现 20 Hz 实时 SLAM。 |

### 1.2 方法细节与创新点

| 论文 | 方法特色 | 关键技术/实现 |
|------|----------|----------------|
| **[1]** | ① **局部 CBF 在线构建**（基于 LiDAR 实时感知的障碍检测）；② **软最大** 聚合最近 N 条局部 CBF 生成 **时变单一 CBF**；③ **软最小** 将 **输入约束** 与 **时变 CBF** 再融合得到 **放宽的 CBF**；④ 在 **约束优化** 中作为唯一安全约束求解最优控制。 | 通过 **control dynamics** 将 **输入约束** 转化为 **控制‑状态约束**，保证 **非完整约束**（速度上限）不被忽略；在 **非完整（nonholonomic）** 轮式机器人上完成 2D 未绘制环境导航实验。 |
| **[5]** | ① **Koopman 运算子** 在 **自编码器** 中实现 **非线性到线性** 的潜在空间映射；② **逻辑语义层**（Signal Temporal Logic，STL）嵌入 **LSK**，捕获不同子系统的 **控制规则**；③ **联合训练** 同时优化 **通信压缩** 与 **控制预测**。 | 通过 **逻辑约束** 在潜在空间保留 **时序安全需求**（如 “始终保持安全距离”），实现 **多目标系统**（不同动力学 & 控制）间的 **语义协同**。 |
| **[16]** | ① **B‑spline** 用于生成 **平滑参考轨迹**，降低控制误差；② **Penalty‑based cost** 同时考虑 **轨迹追踪误差** 与 **安全约束**（障碍距离、控制输入）；③ **CasADi** 高效求解非线性优化，满足 **实时**（≤ 30 ms）要求。 | 在 **室内狭窄走廊** 与 **室外开放空间** 两类典型场景中，通过 **仿真 + 真实飞行** 演示对 **风扰**、**传感噪声** 的鲁棒性。 |
| **[19]** | ① **学习式特征提取器** 直接从原始点云中预测 **对配准最有价值的点**；② 与 **DLIOM** 结合，使用 **约 20%** 点即可完成同等或更好的 **SLAM**；③ **端到端训练** 包括 **特征网络 + 配准模块**，实现 **特征–配准协同优化**。 | 在 **KITTI、M2DP、NCLT** 等公开基准上实现 **2.4%** 定位误差下降，同时 **内存占用** 大幅削减，证明 **学习特征** 在大规模长期任务中的实用性。 |

### 1.3 实验验证与应用前景

| 论文 | 实验平台 | 关键结果 |
|------|----------|----------|
| **[1]** | 仿真 **非完整轮式机器人**（配 LiDAR） | 成功在 **未绘制障碍** 环境中完成安全导航；满足 **速度上限** 与 **输入饱和** 约束。 |
| **[5]** | 多系统 **仿真**（不同动力学、不同控制规则） | **通信样本降低 91.65%**，预测误差与控制性能均显著提升。 |
| **[16]** | **DJI Matrice 100** 实机飞行（室内/室外） | 在 **强扰动** 与 **复杂障碍** 环境下实现 **平滑、无碰撞** 的轨迹追踪。 |
| **[19]** | 公共 **LiDAR SLAM** 数据集 | **定位误差下降 2.4%**，**内存占用下降 57.5%**，保持 **20 Hz** 实时运行。 |

> **潜在落地**：上述技术可直接迁移到 **自动驾驶、无人机配送、移动机器人巡检** 等对安全约束与实时性要求极高的场景；尤其 **[5]** 的语义通信框架为 **多机器人协同** 与 **云边协同** 提供了新思路。

---

## 三、方向二：大模型（VLM/LLM）驱动的高层语义规划

| 论文 # | 标题 | 关键创新 |
|--------|------|----------|
| **[4]** | **Guiding Long‑Horizon Task and Motion Planning with Vision Language Models** | 将 **VLM** 生成的 **语义子目标** 与 **Task‑and‑Motion Planner (TAMP)** 结合；子目标不可实现时再 **重新查询 VLM**，形成 **层次化、闭环规划**。 |
| **[17]** | **Real‑World Cooking Robot System from Recipes Based on Food State Recognition Using Foundation Models and PDDL** | 将 **LLM** 与 **PDDL** 结合进行 **烹饪任务规划**；物体状态识别采用 **VLM**（少量数据）实现 **食材状态推断**；真实 **PR2** 执行新食谱。 |
| **[24]** | **SPINE: Online Semantic Planning for Missions with Incomplete Natural Language Specifications in Unstructured Environments** | 使用 **LLM** 自动推理 **隐含子任务**，在 **实时地图构建** 环境中以 **递归视野** 方式执行，且对 **安全性** 进行在线验证。 |

### 3.1 方法概览

| 论文 | 方案结构 | 特色 |
|------|----------|------|
| **[4]** | **VLM‑TAMP**：① 用 VLM（如 **BLIP‑2**）依据 **目标+场景图像** 生成 **高层子目标**；② 将子目标送入 **几何/运动规划器**（如 **OMPL**）进行可行性检验；③ 若失败，**循环询问 VLM** 重新规划。 | 通过 **“语义‑几何”双向校验**，避免 VLM 直接生成 **不可实现的动作**（如 “打开抽屉”。）在 **厨房 30–50 步任务** 中成功率从 **0% → 50–100%**。 |
| **[17]** | **LLM + PDDL + VLM**：① LLM 将 **自然语言食谱** 转化为 **PDDL 规划问题**；② VLM 进行 **食材状态识别**（少量标注数据 + domain randomization）；③ PR2 依据 **PDDL 产生的序列** 执行。 | 关键在 **低数据量** 情形下的 **VLM** 迁移学习，证明 **大模型 + 经典规划** 的 **“少数据+高鲁棒”** 组合可以在 **真实厨房** 中完成 **未见食谱**。 |
| **[24]** | **SPINE**：① LLM 对 **不完整自然语言任务** 进行 **子任务抽取** 与 **语义填充**；② 在线构建 **局部栅格/拓扑地图**；③ 采用 **递归视野（receding horizon）** 规划，实时检查 **安全约束**（碰撞、可达性）。 | 与传统 **LLM‑Planner**（需完整地图）不同，**SPINE** 能在 **未事先建图** 的 **20,000 m²** 大范围户外环境中 **两倍** 以上提升 **时间/距离** 效率，且 **用户交互次数显著下降**。 |

### 3.2 实验与评估

| 论文 | 场景 & 评估指标 | 结果亮点 |
|------|------------------|----------|
| **[4]** | **厨房烹饪**（30–50 步、21 物体） | **成功率 50–100%**（对比基线 0%），**任务完成率 72–100%**（基线 15–45%）。 |
| **[17]** | **PR2 双臂机器人** 在实验厨房执行 **10 条新食谱** | 成功完成全部烹饪动作，证明 **少量 VLM 训练** 与 **LLM 规划** 的可迁移性。 |
| **[24]** | **户外大面积（>20,000 m²）** 任务与 **基线 LLM‑Planner** 对比 | **时间/距离效率 2×**，**用户指令次数下降 40%**，无需完整先验地图。 |

> **趋势解读**：VLM/LLM 正从 **离线语义生成** 向 **在线、闭环、约束感知** 迁移。语言模型不再是“黑盒”，而是与 **几何推理、运动规划** 深度耦合的 **语义层**。

---

## 四、方向三：多模态/脑机交互的人机协作

| 论文 # | 标题 | 核心贡献 |
|--------|------|----------|
| **[2]** | **E2H: A Two‑Stage Non‑Invasive Neural Signal Driven Humanoid Robotic Whole‑Body Control Framework** | 首次使用 **高频 EEG** 通过 **两阶段**：① **语义运动关键词解码**（EEG→关键词）② **LLM+运动模仿控制**（关键词→细化轨迹），实现 **脑波驱动全身人形机器人**。 |
| **[
