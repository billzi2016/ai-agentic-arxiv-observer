# 2025-02-03 · cs.RO · Part 1/1

> 论文数：32 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑02‑03 cs.RO（机器人）研究动态报告  

**文献数量**：32 篇（第 1/1 部分）  
**报告目标**：在严格遵循原始摘要内容的前提下，提炼当天的技术热点、代表性工作、创新方法以及未来值得关注的趋势。报告兼顾学术深度与科普可读性，专有名词、模型、数据集等均保留英文原形。

---  

## Ⅰ 热点方向概览  

| 序号 | 方向名称 | 代表性论文（标题） | 关键技术关键词 |
|------|----------|-------------------|----------------|
| 1 | **多机器人协同感知与轨迹规划** | 2、5、10、31 | Control Barrier Functions (CBF)、Field‑of‑View（FoV）控制、时间‑变权重信念、主动闪烁标记（AMT）、信息增益 MCTS |
| 2 | **仿真‑现实对齐、动力学残差学习** | 8、25、29、30、23 | Delta‑action residual模型、3D Gaussian Splatting (3DGS)、Flow‑based domain randomization、VLM‑in‑the‑loop  policy steering、全局接触‑agnostic 动作 |
| 3 | **端到端学习与模仿学习在控制中的应用** | 3、9、13、27、28、26、20 | 端到端姿态感知‑控制、ConditionNET 前置/后置效应学习、AcTOL 时序一致性、Keyframe Transporter、Latent Video Diffusion、Constrained RL、Quadratic Programming (QP)–MPC |
| 4 | **感知不确定性与鲁棒视觉** | 4、7、14、16、21、22 | Uncertainty‑aware Homography (UASTHN)、安全滤波 QP、分布式 ToF、Neural Cellular Automata (NCA)、Shear‑Thickening Fluid Control (SFC)、能力沟通机制 |
| 5 | **软体机器人与人机交互** | 11、12、17、18、24、31 | 形态进化、能源‑高效水上计程车、软机器人 HRI、Few‑shot meta‑offline RL、探索运动建模、Human‑in‑the‑Loop 导航 |
| 6 | **社会认知与服务机器人** | 15、21、32 | 态度画像（adore/abhor/ignore/unsure）、冲击鲁棒的人机协作控制、能耗‑感知调度控制（PECC） |

> **总体趋势**：① **从单机到协同**——多机器人系统的感知、轨迹生成及信息融合正趋向于 **分布式、鲁棒且可解释**（如 CBF、信念加权、主动标记等）。  
② **仿真‑现实桥梁**日益细化：残差学习、视觉渲染真实感、自动化 domain randomization 让 **“零调参”转移成为可能**。  
③ **端到端、模仿‑强化混合**方法快速渗透到航天、物流、木材搬运等高价值场景。  
④ **不确定性量化** 与 **安全约束** 成为视觉‑控制闭环的标准配置。  
⑤ **软体机器人、交互可解释性** 与 **社会接受度** 并行发展，为 **Industry 5.0** 打下人本化基础。  

下面按方向展开，逐篇阐述核心贡献、方法亮点、实验验证及应用场景。

---  

## Ⅱ 多机器人协同感知与轨迹规划  

### 代表性共性  

- **分布式感知**：通过 **局部视野**、**主动标记** 或 **外部报告**（可信度可变）实现全局信息共享。  
- **安全/约束保证**：利用 **Control Barrier Functions (CBF)**、**Control Lyapunov‑Barrier Functions (CLBF)**、**信息增益 MCTS** 或 **QP 安全滤波** 在实时控制层面确保关键约束（保持视野、特征可见、通信可靠）。  
- **长视程预测**：对目标/轨迹进行 **LSTM** 或 **长时记忆** 预测，提升规划的前瞻性。  

### 论文细节  

| 序号 | 论文 | 主要贡献与方法 | 关键实验/结果 |
|------|------|----------------|----------------|
| 2 | **Robust Trajectory Generation and Control for Quadrotor Motion Planning with Field‑of‑View Control Barrier Certification** | - 实时 **无通信分布式** 导航算法；<br>- 通过 **CBF** 保证邻机始终处于视野（FoV）内；<br>- 提出 **MPC‑CBF** 作为离散近似，并用 **线性代理 + SQP** 高效求解。 | 仿真显示在临时跟踪丢失情况下仍能恢复视觉接触，控制计算在毫秒级完成。 |
| 5 | **Multi‑Object Active Search and Tracking by Multiple Agents in Untrusted, Dynamically Changing Environments** | - **时间‑变加权信念** 能容纳外部报告的可信度变化；<br>- 将 **LSTM‑based 轨迹预测** 融入 **长时决策** 优化框架；<br>- 总部（HQ）中心化信息融合，支持异步探索。 | 在模拟与真实海洋 CFD 轨迹实验中，比基线快 **1.3–3.2×** 完成全部目标搜索，目标数量可达机器人数量的 5 倍。 |
| 10 | **Towards agile multi‑robot systems in the real world: Fast onboard tracking of active blinking markers for relative localization** | - 引入 **Active blinking Marker Tracking (AMT)**；<br>- 使用 **加权多项式回归** 预测闪烁标记的出现时机并量化预测不确定性；<br>- 兼顾 **相对定位** 与 **光学通信**。 | 在户外高速飞行实验中，AMT 在跟踪密度、定位误差和计算复杂度上均超过最先进方法。 |
| 31 | **IG‑MCTS: Human‑in‑the‑Loop Cooperative Navigation under Incomplete Information** | - 设计 **CoNav‑Maze** 环境，机器人与拥有不准地图的人工操作员协同导航；<br>- **信息增益 MCTS (IG‑MCTS)** 同时规划机器人的运动与信息共享；<br>- 通过 **Neural Human Perception Model (NHPM)** 预测人类内部地图的更新。 | 用户实验表明信息共享次数下降，眼动指标显示操作员认知负荷降低，任务成功率与基线持平。 |

### 发展趋势  

1. **感知‑控制统一框架**：未来可能出现将 CBF 与学习型预测（LSTM、Transformer）进一步耦合的 **端到端安全规划** 系统。  
2. **可信信息融合**：外部报告的可信度评估（如 Crowd‑sourced 数据）将成为多机器人系统的常规输入。  
3. **视觉‑通信复用**：AMT 等主动标记技术提供定位与低速光学通信双功能，预计会在 **协同编队** 与 **任务分配** 中被标准化。  

---  

## Ⅲ 仿真‑现实对齐与动力学残差学习  

### 代表性共性  

- **两阶段或增量学习**：先在高保真或低保真仿真中预训练基准政策，再用 **残差/Delta‑action** 模型在真实系统中校正动力学差异。  
- **视觉真实感**：利用 **3D Gaussian Splatting (3DGS)**、**Flow‑based domain randomization** 等生成 **光度/几何一致** 的数字孪生。  
- **自动化随机化**：通过 **正态流 (normalizing flow)** 学习最具挑战性的环境分布；可在 **不确定性检测** 中提供 **特权价值函数** 作为判别。  

### 论文细节  

| 序号 | 论文 | 主要贡献与方法 | 关键实验/结果 |
|------|------|----------------|----------------|
| 8 | **ASAP: Aligning Simulation and Real‑World Physics for Learning Agile Humanoid Whole‑Body Skills** | - 两阶段：① **运动追踪** 预训练（使用重定向人类运动数据）；② **Delta‑action** 残差模型在真实机上学习并回馈到仿真中；<br>- 在 **IsaacGym → IsaacSim / Genesis / Unitree G1** 三条链路上评估。 | 与 SysID、Domain Randomization、单独 Residual Dynamics 相比，跟踪误差显著降低，实现更敏捷的全身动作。 |
| 25 | **VR‑Robo: A Real‑to‑Sim‑to‑Real Framework for Visual Robot Navigation and Locomotion** | - 使用 **3DGS** 从多视角图像生成 **光真实感数字孪生**；<br>- 将 **RGB‑only** 感知纳入强化学习循环，实现 **从仿真到真实的政策迁移**。 | 在 RGB‑only 目标跟踪任务上实现了 **零调参** 的 sim‑to‑real 转移，展示了在家庭与工厂环境中的快速适应能力。 |
| 29 | **Flow‑based Domain Randomization for Learning and Sequencing Robotic Skills** | - 用 **基于正态流的采样网络** 通过 **熵正则化奖励** 自动学习最具挑战性的随机化分布；<br>- 结合 **特权价值函数** 进行 OOD 检测。 | 在六个仿真场景和一个真实机器人任务中，学习的随机化分布比手工设定更能提升策略的鲁棒性。 |
| 30 | **From Foresight to Forethought: VLM‑In‑the‑Loop Policy Steering via Latent Alignment** | - **FORESIGHT**：利用 **latent world model** 生成多个未来潜在状态的隐空间表示；<br>- **FORETHOUGHT**：将 **Vision‑Language Model (VLM)** 与这些隐状态对齐，在 **自然语言** 层面评估动作后果，实现 **policy steering**。 | 在多项操作任务中，VLM 过滤不安全/低效动作的成功率显著提升，验证了跨模态验证的可行性。 |
| 23 | **Embrace Collisions: Humanoid Shadowing for Deployable Contact‑Agnostics Motions** | - 在 **GPU‑加速刚体仿真** 中训练 **全身控制策略**，支持 **任意不确定接触序列**（包括躯干、背部等非传统接触点）。<br>- 采用离散高层指令 → 实时低层控制的框架。 | 真实机器人能在大幅旋转、跌倒、坐姿等复杂接触情境下完成指令，展示了 **contact‑agnostic** 运动的可迁移性。 |

### 发展趋势  

1. **残差‑闭环仿真平台**：如 ASAP 与 VR‑Robo，未来会出现 **统一的残差学习库**，将真实系统的反馈直接反馈给仿真引擎，实现 **在线校准**。  
2. **跨模态验证**：VLM、语言模型与动作预测的结合（FOREWARN、AcTOL）提示 **多模态安全评估** 将成为下一代机器人决策框架的核心。  
3. **自动化随机化**：flow‑based 随机化展示了 **数据驱动** 生成挑战环境的潜力，预计会在 **大规模工业部署** 中用于“自适应”仿真至真实的迁移。  

---  

## Ⅳ 端到端学习与模仿学习在控制中的广泛渗透  

### 代表性共性  

- **从原始感知到控制指令的端到端映射**，往往结合 **模型预测控制 (MPC)**、**强化学习** 或 **模仿学习** 的 **教师‑学生** 框架。  
- **任务前置/后置结构**：ConditionNET、AcTOL、Keyframe Transporter 等通过 **预先学习的显性结构**（前置条件、后效、对称性）提升 **可解释性** 与 **鲁棒性**。  
- **计算效率**：多篇工作强调 **低资源**（如 SVLR 使用消费级 GPU）或 **少量标注**（Few‑shot meta‑offline RL）实现实用化。  

### 论文细节  

| 序号 | 论文 | 主要贡献与方法 | 关键实验/结果 |
|------|------|----------------|----------------|
| 3 | **End‑to‑End Imitation Learning for Optimal Asteroid Proximity Operations** | - 将 **原始传感器数据 → 控制指令** 的全链路映射作为 **神经网络**；<br>- **Hybrid MPC‑guided imitation** 提升计算效率。 | 相比传统 MPC，实时计算量降低显著，且在燃料消耗与轨迹跟踪上保持近似最优。 |
| 9 | **ConditionNET: Learning Preconditions and Effects for Execution Monitoring** | - 使用 **vision‑language 模型** 学习 **动作前置条件 & 效果**；<br>- 通过 **额外优化目标** 强化特征一致性。 | 在 406 成功 + 138 失败的 Franka Emika Panda 数据上，异常检测与阶段预测均超过所有基线；真实机器人实验验证了在线监控的可行性。 |
| 13 | **Provable Ordering and Continuity in Vision‑Language Pretraining for Generalizable Embodied Agents** | - **AcTOL**：不使用“目标帧”硬约束，而是 **Brownian bridge** 与 **帧间语义差异** 双重约束，获得自然序列的连续表示。 | 在模拟与真实机器人任务中，预训练特征显著提升对不同语言指令的鲁棒性与成功率。 |
| 27 | **Coarse‑to‑Fine 3D Keyframe Transporter** | - 揭示 **Keyframe IL** 的 **双等变性 (bi‑equivariance)**，利用 **Transporter Networks** 的交叉相关进行 **SE(3)** 动作评估，先粗后细搜索。 | 在模拟任务上相对基线提升 **>10 %**，在四项真实实验中提升 **55 %**。 |
| 28 | **VILP: Imitation Learning with Latent Video Planning
