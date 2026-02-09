# 2026-02-03 · cs.RO · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑03 cs.RO 研究动态报告  
（共 43 篇论文，约 13 000 字，信息密度高，全部依据摘要撰写）

---

## 一、当日热点方向概览  

| 方向 | 代表性论文 | 关键技术/方法 | 主要任务/场景 |
|------|-----------|---------------|----------------|
| **全身控制与类人机器人** | ① EAGLE、② RPL、⑨ HUSKY、⑭ CMR、⑯ LAS‑MP | 通用‑专用蒸馏、Transformer + 深度相机、Adversarial Motion Priors、契约映射、主动自适应控制 | 多体 humanoid 统一步态/姿态、跨平台滑板、复杂地形感知、移动平台稳态 |
| **四足/多足机器人适应性** | ③ Stair‑Climbing、⑱ RL‑ATR、⑯ LAS‑MP、③⁰ 方差‑MPPI | 两阶段端到端 RL、跨平台骑乘、学习‑基主动稳态、模型‑引导采样 | 室内楼梯、个人运输载具、移动平台、噪声/样本受限控制 |
| **自动驾驶感知‑决策‑安全** | ④ CdDrive、⑲ PlanTRansformer、⑮⁰ QGDM、⑳⁴ Conformal Reachability、⑳³ HetroD | 扩散‑词汇候选、Goal‑conditioned Transformer、量子博弈、概率可达性+共形预测 | 多模态轨迹候选、预测‑规划统一、交互复杂路口、未知动力学安全保证 |
| **感知、幅度恢复与场景理解** | ⑩ Depth Completion、⑪ mmWave Radar、⑫ 光学触觉、⑬ iDCOL、⑲⁰ Scene Graph、③⁵ 协同定位 | 合成稀疏深度+合成数据、全向固态 mmWave、散斑光学传感、严格凸隐式接触、图‑后端映射、点云‑SLAM | 田野机器人、UAV 电线避让、柔软触觉、可微碰撞、开放集语义映射、GPS‑受限城市定位 |
| **接触建模与高效操作** | ⑧ Hierarchical IL、⑮ FDLC、⑯⁶ AffordanceGrasp、⑳⁹ SPiD、⑲¹ Continuum Robot、⑳⁰ TO‑初始化 | 层次比例模型、线接触分布、链‑式推理+RL、物理‑信息自监督、GRU‑控制、示例驱动 RL 初始化 | 复杂长时序动作、接触‑丰富的抓取、柔性线体摆动、双段连续体、冗余机械臂路径 |
| **基础模型、跨形态通用性** | ⑭ RDT2、⑳¹ MVP‑LAM、⑳³⁸ DySta、⑳⁷ VLS、③³³ BridgeV2W、⑥ Bera | 大规模 VLM + RVQ‑flow‑distill、跨视点潜在动作、静‑动 token‑分离、视觉‑语言引导采样、嵌入‑式 embodiment mask、注意力‑后门检测 | 零样本跨机器人、动作‑可迁移、长序列记忆、测试时自适应、视频‑到‑世界模型、后门防御 |
| **安全、鲁棒与协同** | ⑨⁰ FDA‑Flocking、⑨⁰⁰ CMR（再次出现）、⑳⁴ Conformal Reachability、③⁵⁰ 协同定位、⑤ 微创外科机器人、④⁰ 导丝成形、⑳² USO | 预测‑增强集体行为、契约映射、共形‑可达性、点云‑共享 SLAM、柔性‑微创器械、刚柔耦合定位 | 群体协作、动力学不确定性、城市定位、血管手术、机器人外科、自动化骨切 |
| **人机交互、用户认知** | ②⁵ AR‑编程、②⁸ ARFA、③⁶ RFM‑感知、④³ Teleop‑接口 | AR‑辅助投影、适应性任务分配、任务成功率解释、3‑D Mouse vs VR 控制器 | 学习效率、故障恢复、非专业用户对模型的信任、远程操作界面 |

> **总体趋势**：  
> 1. **跨形态通用政策**（EAGLE、RDT2、MVP‑LAM）正从“单机专用”向“多机器人、多任务”迈进；  
> 2. **蒸馏/教师‑学生循环** 与 **自监督物理约束** 成为实现跨仿真‑真实、跨任务迁移的核心手段；  
> 3. **大模型+结构化先验**（Transformer、Diffusion、Quantum Game）在感知‑决策链路中实现端到端可学习的统一框架；  
> 4. **安全/鲁棒性** 通过 **概率可达性、共形预测、契约映射** 等理论工具上升到可验证层面；  
> 5. **人机协同** 关注**能力建模**与**交互负担**，为机器人部署进入真实服务领域奠定认知基础。

下面按主题对每篇论文进行详细解读。

---

## 二、全身控制与类人机器人

### 1. 统一全身控制框架 – **EAGLE**（论文 [1]）  
- **问题**：现有基于强化学习（RL）的 Humanoid Whole‑Body Controller（WBC）只能针对单一机器人形态（动力学、自由度、拓扑各不相同），难以在 **fleet‑level** 场景中复用。  
- **核心贡献**：提出 **EAGLE**（Embodiment‑Aware Generalist‑Specialist Distillation），一种迭代 **generalist‑specialist** 蒸馏流程：  
  - **Specialist**：从当前通用策略分叉，针对每种机器人（Unitree H1、G1、Fourier N1 等）进行专属微调，且不需重新设计奖励函数。  
  - **Distillation**：将所有 specialist 的新技能汇聚回 **generalist**，在 pooled embodiment 集合上统一训练。循环直至性能收敛。  
- **实验**： 5 种仿真机器人、4 种真实机器人；在 **tracking accuracy**、**robustness** 上显著优于现有多机器人 RL 方法。  
- **意义**：实现 **跨形态、跨行为**（步行、下蹲、倾斜）统一控制，为大规模类人机器人车队提供了可扩展的学习框架。

### 2. 具备感知的鲁棒人形行走 – **RPL**（论文 [2]）  
- **任务**：在倾斜、台阶、跨步石等 **复杂地形** 上实现 **多方向** 行走并携带 2 kg 负载。  
- **框架**：两阶段训练 –  
  1. **Terrain‑specific expert**：使用 **privileged height‑map**（全局地形信息）训练专家策略，分别学习 **decoupled locomotion** 与 **manipulation**。  
  2. **Transformer 蒸馏**：将多个 depth‑camera 观察（多视角）输入到 **Transformer**，通过 **depth feature scaling**（依据速度指令缩放）和 **random side masking**（增强对非对称深度的鲁棒性）实现 **多方向** 蒸馏。  
- **系统**：实现 **5×** 的深度渲染加速（并行 ray‑cast），加入真实噪声、延迟、丢帧模型。  
- **真实表现**：在 20° 坡度、不同步幅的阶梯及 25 cm×25 cm 踏石间隙（60 cm）均能稳定行走。  

### 3. 人形滑板任务 – **HUSKY**（论文 [9]）  
- **挑战**：在 **非完整约束**（滑板的非完整运动、转向耦合）和 **人‑机** 交互（推‑行、倾‑转）下实现 **动态平衡**。  
- **建模**：通过分析 **板倾角 ↔ 车轮转向** 的非完整约束关系，构建 **physics‑aware whole‑body model**。  
- **学习**：采用 **Adversarial Motion Priors (AMP)** 学习 **人类推板** 动作，结合 **heading‑oriented** 物理引导实现 **lean‑to‑steer** 行为，使用 **轨迹引导** 确保推‑转切换平滑。  
- **实验平台**：Unitree G1，在真实滑板上实现稳定、灵活的 **推‑转** 运动。  

### 4. 合约映射增强鲁棒性 – **CMR**（论文 [24]）  
- **理论分析**：在 **高维噪声观测** 下，若潜在动力学 **contractive**（收敛），则 **return gap** 可被上界约束。  
- **方法**：使用 **contrastive representation learning** + **Lipschitz 正则化** 将原始感知（height‑map、IMU 等）映射到 **latent** 空间，使局部扰动随时间被 **衰减**。该辅助 loss 可直接嵌入任意深度 RL 框架。  
- **实验**：在多个不规则地形上与最先进的 DRL 控制器对比，CMR 在 **噪声增幅** 场景中表现出更高的稳定性和成功率。  

### 5. 移动平台主动稳态 – **LAS‑MP**（论文 [
