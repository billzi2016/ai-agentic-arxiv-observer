# 2025-05-29 · cs.RO · Part 1/1

> 论文数：24 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑05‑29 cs.RO 研究动态报告  

**数据来源**：当日 arXiv cs.RO 类别共 24 篇论文（标题 + 摘要）。  
**编写原则**：严格依据摘要内容，保留所有专有名词、模型/数据集名称，避免任何捏造或超前推断。  

---

## 1. 当日热点概览  

| 热点方向 | 代表性论文（篇号） | 关键技术词汇 |
|---|---|---|
| **全身协作运动与多模态感知** | 1、6、13、14、15、5 | “whole‑body visuomotor control”、 “tactile sensing”、 “centroidal trajectory”、 “contact point search”、 “redundancy parameterization (SEW angle)” |
| **大语言模型 (LLM) 与视觉‑语言‑动作 (VLA) 在嵌入式智能中的融合** | 3、7、11、23、18、20 | “Zero‑Shot Object‑Goal Navigation”、 “TrackVLA”、 “Standardized Action Procedure (SAP)”、 “Robot‑R1”、 “Autoregressive Meta‑Actions”、 “multi‑objective RL” |
| **安全‑可靠路径规划与形式化验证** | 2、8、9、21、24 | “structural abstraction”、 “Unified Path Planner (UPP)”、 “VLM‑RRT”、 “DiffCoTune”、 “latency reduction for LLM‑based NL command processing” |
| **多机器人协同探索与通信约束** | 10、6（间接） | “entropy‑field‑based exploration”、 “communication‑aware information sharing” |
| **人机交互 / 社会机器人** | 4、16 | “collaborative dance improvisation”、 “small‑talk training for adults with ASD” |
| **硬件平台与系统集成基准** | 12、22 | “tethered UAV‑UGV marsupial system”、 “ESP32‑CAM benchmark” |

> **总体趋势**：  
> 1. **全身感知–控制闭环** 继续深入，从四足、跑腿到人形机器人的多接触运动均展示了 **统一的强化学习 / 优化框架** 与 **高保真感知模型**（视觉、触觉）。  
> 2. **LLM 与 VLA 融合** 正在从“零样本导航”向 **连续、长时序的多步骤推理** 跨模态迁移，出现了 **任务分解‑验证闭环**（Agentic Robot）以及 **帧级元动作对齐**（Autoregressive Meta‑Actions）等新范式。  
> 3. **安全/可靠性** 研究从形式化抽象到 **自适应启发式搜索** 再到 **可微模拟驱动的参数调优**，形成了 **从模型检查到在线调参的完整链路**。  
> 4. **通信受限的协同探索** 正式引入 **信息熵‑场** 与 **动态图网络** 来对抗现实网络不可靠性。  
> 5. **社会化机器人** 的应用场景进一步扩展到 **艺术创作**（舞蹈）和 **自闭症成年人的社交训练**，展示了机器人在人类情感与认知层面的潜在价值。  

---

## 2. 全身协作运动与多模态感知  

### 2.1 代表性工作概览  

| 论文 | 任务/场景 | 方法亮点 |
|---|---|---|
| **[1] Learning coordinated badminton skills for legged manipulators** | 让具备移动底盘的机械臂在动态体育场景（羽毛球）中完成 **追踪+击球**。 | - **统一的强化学习 (RL) 控制策略**，覆盖全身自由度。<br>- 引入 **perception‑noise model**（真实摄像头噪声）实现仿真‑真实感知误差一致性。<br>- **shuttlecock 预测模型 + 受约束 RL** 保障运动安全性。<br>- **系统辨识** 与 **现场实验**（多环境、人与人对战）验证可部署。 |
| **[6] LocoTouch: Learning Dynamic Quadrupedal Transport with Tactile Sensing** | 四足机器人在 **长距离、无固定装配** 条件下运输圆柱体。 | - **全背高密度触觉阵列**（分布式触觉传感）。<br>- **两阶段学习管线**：① 高保真触觉仿真，② 触觉感知驱动的策略学习。<br>- **新奖励函数** 鼓励对称、频率自适应的步态。<br>- 零样本直接迁移至真实平台，稳健搬运各种尺寸/重量的圆柱体。 |
| **[13] Centroidal Trajectory Generation and Stabilization based on Preview Control for Humanoid Multi‑contact Motion** | 人形机器人进行 **多接触**（脚、手、身体其他部位）动态动作。 | - **预览控制 (preview control)** 替代传统 MPC，显著降低计算量。<br>- 结合 **质心状态反馈** 与 **wrench 分配**，兼顾鲁棒性与接触约束。 |
| **[14] Optimization‑based Posture Generation for Whole‑body Contact Motion** | 自动寻找机器人全身利用 **任意表面** 接触的姿态。 | - 将 **接触点** 用 **二维配置变量** 表示，联合 **关节角度** 同时优化。<br>- 基于 **梯度下降** 的全局优化，可生成利用躯干、手臂甚至腿部的全身支撑姿态。 |
| **[15] Humanoid Loco‑manipulation Planning based on Graph Search and Reachability Maps** | 人形机器人在 **搬运、翻转** 等任务中交叉规划 **步态+抓取**。 | - 将 **步态与抓取交替** 视作 **图搜索** 问题。<br>- **可重定位/切换的可达图 (reachability maps)** 根据机器人及所持物体的姿态动态更新，实现快速评估。 |
| **[5] Redundancy Parameterization of the ABB YuMi Robot Arm** | 为 7‑DOF 协作臂 **YuMi** 提供完整的 **冗余度 (SEW angle) 参数化**，支持离线路径规划。 | - 给出 **SEW angle** 的精确定义、雅可比矩阵与奇异性判别式。<br>- 在 **IK‑Geo** 求逆运动学求解器中实现 **2‑D 搜索**，可得到全部 IK 解。<br>- 代码开源，提升工业协作臂在非仿真环境的可用性。 |

### 2.2 关键技术趋势  

1. **统一的全身强化学习 + 感知噪声建模**  
   - 传统多模态控制往往将感知、运动分层；[1] 通过 **感知噪声模型** 把真实摄像头误差映射进仿真，实现 **主动感知行为**（如主动追踪羽毛球轨迹）。这一思路在未来的**运动‑感知闭环**中极具参考价值。  

2. **高密度触觉感知驱动的动态交互**  
   - 触觉阵列覆盖全背，使四足机器人能够 **实时感知物体受力**，从而实现 **无固定装配的搬运**。该做法突破了“仅靠视觉估计” 的局限，为 **柔性装配、救援搬运** 等任务提供了新路径。  

3. **从 MPC 到预览控制的计算效率提升**  
   - 人形机器人多接触运动的实时需求迫使研究者采用 **preview control**（[13]），通过仅考虑**短时间窗口**的代价，显著降低求解时间，同时仍能保证对 **质心轨迹** 的精确跟踪。  

4. **基于全局优化的全身接触姿态搜索**  
   - 通过把 **接触点坐标** 编码为 **2‑D 变量**（[14]），实现了 **姿态‑接触点** 的同步求解，展示了 **全身支撑** 的可编程性。  

5. **可达图的动态重定位**  
   - 在 **图搜索** 中引入 **可达图切换**（[15]），实现了 **步态‑抓取** 的快速评估，适用于 **搬运、翻转**等需要频繁切换支撑面的任务。  

---

## 3. 大语言模型与视觉‑语言‑动作在嵌入式智能中的融合  

### 3.1 核心工作与创新点  

| 论文 | 任务/场景 | 方法创新 |
|---|---|---|
| **[3] ASCENT** | **Zero‑Shot Object‑Goal Navigation** 在多层建筑（跨楼层）环境中。 | - **Multi‑Floor Abstraction**：实时构建层级化的 **stair‑aware 障碍映射** 与 **跨层拓扑**。<br>- **Coarse‑to‑Fine Reasoning**：利用 **LLM** 为 **frontier ranking** 提供上下文语义，先粗略选区再细化。<br>- 完全 **online**、**无需预建地图**，并在真实四足机器人上部署。 |
| **[7] TrackVLA** | **Embodied Visual Tracking**（跟随目标的动态视觉追踪）。 | - 采用 **Vision‑Language‑Action (VLA)** 框架，LLM 共享 backbone。<br>- **语言建模头** 负责目标识别，**anchor‑based diffusion** 负责轨迹规划。<br>- 构造 **EVT‑Bench**（1.7M 样本），实现 **zero‑shot** SOTA，推理速率 10 FPS。 |
| **[11] Agentic Robot** | 长时序机器人操作（组合式任务）。 | - 引入 **Standardized Action Procedure (SAP)**，类比 **SOP**，形成 **计划‑执行‑验证** 三阶段闭环。<br>- 三大组件：<br>  1. 大型推理模型（任务分解）<br>  2. Vision‑Language‑Action 执行器（实时控制）<br>  3. **Temporal Verifier**（自我审查、错误恢复）。<br>- 在 **LIBERO** 基准上取得 **79.6%** 成功率，领先 6‑7% 点。 |
| **[23] Robot‑R1** | 强化学习提升 **Embodied Reasoning**（机器人控制的推理层）。 | - 通过 **RL** 替代传统 **SFT**，直接优化 **关键点状态预测**。<br>- 采用 **DeepSeek‑R1** 启发的 **采样‑奖励** 框架，使模型在 **低层动作控制** 上超过 **GPT‑4o**（仅 7B 参数）。 |
| **[18] Autoregressive Meta‑Actions** | 自动驾驶中 **元动作驱动的轨迹生成**。 | - 将传统的 **固定时段 meta‑action** 拆解为 **帧级 meta‑action**，实现 **时序对齐**。<br>- 采用 **autoregressive** 结构交叉预测 **meta‑action** 与 **轨迹**，并通过 **分阶段预训练** 分离运动动力学与高层决策。 |
| **[20] AMOR** | 通过 **多目标 RL** 实现 **角色行为的自适应控制**。 | - 同时学习 **整个 Pareto 前沿**，策略在 **权重向量** 条件下切换；训练后即可在 **真实机器人** 上通过高层策略即时选取权重，实现 **行为多样性** 与 **快速任务适配**。 |

### 3.2 趋势分析  

1. **LLM 从离线知识检索向实时闭环决策转变**  
   - 早期的 **Zero‑Shot 导航**（ASCENT）使用 LLM 进行 **语义层面的前沿排序**。随后 **TrackVLA**、**Agentic Robot** 把 LLM 直接嵌入 **感知‑规划‑执行** 的循环，实现 **即时错误检测与纠正**。  

2. **任务分解+自检闭环（SAP）成为标准化思路**  
   - **SAP** 提出了 **计划 → 执行 → 验证** 的三段式流程，类似工业组织的 SOP，为未来的 **可解释、可审计** 机器人系统奠定框架。  

3. **元动作的帧级化提升时序对齐**  
   - 传统元动作跨度较大导致 **时序错位**，[18] 的 **Autoregressive Meta‑Actions** 通过 **帧级细分** 彻底解决该问题，提升了 **轨迹与决策的对应性**。  

4. **多目标 RL 让行为可调且更易迁移**  
   - **AMOR** 通过 **权重向量条件化**，一次训练即覆盖多种行为风格，避免了 **超参数调优** 的高成本；在机器人实际部署时可直接通过高层策略选取权重，实现 **快速适配**。  

5. **RL 与 LLM 的混合优化**  
   - **Robot‑R1** 把 **RL** 用于优化 **Embodied Reasoning**，显著降低 **SFT** 的灾难性遗忘问题，展示了 **RL 与大模型相辅相成** 的潜力。  

---

## 4. 安全/可靠路径规划与形式化验证  

| 论文 | 目标/场景 | 关键方法 |
|---|---|---|
| **[2] Structural Abstraction and Selective Refinement for Formal Verification** | 对机器人在 **高分辨率 voxel 环境** 的安全性进行 **模型检测**。 | - 引入 **结构抽象 (structural abstraction)**，生成 **抽象 voxel**。<br>- 结合 **CEGAR** 思路，实现 **选择性细化**；在数分钟内找到 **counterexample**，而直接模型检测需数天崩溃。 |
| **[8] Balancing Safety and Optimality in Robot Path Planning: Algorithm and Metric
