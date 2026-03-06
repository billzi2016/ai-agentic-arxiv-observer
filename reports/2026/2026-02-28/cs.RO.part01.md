# 2026-02-28 · cs.RO · Part 1/1

> 论文数：16 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑28 cs.RO（机器人技术）研究动态报告  

**本文基于当天 arXiv 上全部 16 篇论文的标题与摘要撰写，严格遵守原文信息，未进行任何捏造。**  
报告结构如下：

1. **热点方向总览**  
2. **多模态感知与语言指令执行**（Vision‑Language‑Action、主动感知、语言缺口诊断）  
3. **高保真触觉仿真 与 Sim‑to‑Real 迁移**  
4. **自适应运动规划与导航**（社交导航、在线轨迹生成、测试驱动控制、惯性里程计）  
5. **通用 dexterous 手部操作**  
6. **任务调度与车辆路由**  
7. **空间机器人水下验证**  
8. **跨域趋势与值得关注的研究路线**  

---

## 1. 热点方向总览  

| 方向 | 代表性论文（编号） | 主要技术关键词 |
|------|-------------------|----------------|
| 多模态感知 & 语言指令执行 | 1、4、7、9、10、15 | Vision‑Language‑Action (VLA)、Multimodal Retrieval‑Augmented Generation、语言缺口诊断、Foundation Model、任务导向 Mixup |
| 触觉仿真 & Sim‑to‑Real | 2 | Hydroelastic tactile simulation、Stick‑slip、SE(3) 接触 |
| 自适应导航 & 轨迹生成 | 3、5、6、8、16 | Test‑driven 代码合成、Optimal‑Horizon MPC、PLC‑触发、Aerodynamics‑inspired Inertial Odometry、在线 jerk‑limited 轨迹 |
| 手部 dexterous 操作 | 15 | Vision‑Language Model、统一手部 tokenizer、Physics‑guided 动力学优化 |
| 任务调度 / 车辆路由 | 12 | MT‑VRP、Branch‑and‑Price、Relaxed Continuity |
| 空间机器人验证 | 11 | 中性浮力水下实验、Signal Temporal Logic、Disturbance Robustness |
| 越野感知 & 路径规划 | 13 | 多模态路由、MoRo‑Former、LLM‑驱动场景描述 + 轨迹预测 |

可以看到，**多模态感知与语言指令**、**高保真仿真**以及**自适应规划**是当日最为聚焦的三个研究热点。

---

## 2. 多模态感知与语言指令执行  

### 2.1 研究背景（面向非专业读者的科普）  
传统的机器人系统往往把视觉、语言和动作分别建模：视觉负责感知，语言负责指令解释，动作控制则由独立的运动规划器实现。这种模块化导致**指令的语义信息在传递过程中被弱化**，尤其在复杂任务（多对象、多步骤）时，机器人容易只“看”不“听”。最近的 **Vision‑Language‑Action (VLA)** 与 **Multimodal Large Language Model (MLLM)** 旨在让机器人直接从自然语言和视觉输入生成低层控制指令，但实际表现仍受限于数据多样性和几何理解能力。

### 2.2 代表性工作  

| 编号 | 论文标题 | 关键创新 | 任务场景 | 实验/性能 |
|------|-----------|----------|----------|-----------|
| **[1]** | *TMR‑VLA: Vision‑Language‑Action Model for Magnetic Motion Control of Tri‑leg Silicone‑based Soft Robot* | 将 **EndoVLA** 的内镜定位能力迁移到磁驱软体机器人；通过 **语言‑约束的运动类型** 与低层电压控制之间的端到端映射，实现了 **序列化多脚步态**（蹲下、旋转、抬腿、行走）。 | 磁驱软体机器人在体内（in‑vivo）环境下的定位与运动。 | 平均成功率 74%，能够预测电压与机器人动态的对应关系。 |
| **[4]** | *Zero‑Shot Robotic Manipulation via 3D Gaussian Splatting‑Enhanced Multimodal Retrieval‑Augmented Generation* | 引入 **3D Gaussian Splatting** 进行 **几何‑感知姿态细化**；采用 **三层次混合检索**（任务‑相关原型 → 像素相似 → Instance Matching Distance）构建多源知识库；在 **MRAG** 框架中让 MLLM 生成姿态参数。 | 家庭物体的零样本抓取/摆放（30 类对象）。 | 成功率提升 7.76% 超过最佳零样本基线，且比最强监督基线高 6.54%。 |
| **[7]** | *LangGap: Diagnosing and Closing the Language Gap in Vision‑Language‑Action Models* | 设计 **四维语义扰动**（保持桌面布局不变，仅改变指令语义）构成 **LangGap** 基准；量化现有 VLA 模型在指令理解上的缺失（π⁰·5）。提出 **语言多样化数据增强** 方案。 | 桌面 pick‑and‑place 多任务（同一布局下的不同语言指令）。 | 单任务训练下成功率从 0% → 90%；多任务训练提升至 28%；显示出模型容量的根本瓶颈。 |
| **[9]** | *I‑Perceive: A Foundation Model for Active Perception with Language Instructions* | 结合 **Vision‑Language Model (VLM)** 与 **几何基础模型**，生成满足开放式语言指令的 **相机视角**；使用 **大规模真实+模拟场景** 自动生成数据。 | 移动操控机器人在大型室内环境中主动获取信息。 | 在指令遵循与视角预测上显著超越现有 VLM，具备强零样本泛化能力。 |
| **[10]** | *TGM‑VLA: Task‑Guided Mixup for Sampling‑Efficient and Robust Robotic Manipulation* | 1) **关键帧采样优化**（内存下降 80%，训练加速 5×）；2) **颜色反转投影支路**解决暗物体辨识；3) **Task‑guided Mixup** 根据任务指令动态混合点云与动作热图。 | RLBench 与 COLOSSEUM 基准的多目标操控（含干扰物）。 | RLBench 成功率 90.5%，COLOSSEUM 68.8%。 |
| **[15]** | *UniHM: Unified Dexterous Hand Manipulation with Vision Language Model* | **Unified Hand‑Dexterous Tokenizer** 把不同手部形态映射到统一码本，实现跨手型迁移；仅使用 **人‑物交互** 数据训练；加入 **Physics‑guided 动态细化** 进行关节优化。 | 多指灵巧手在自然语言指令下的对象操控（见/未见对象）。 | 在多数据集和真实实验中均取得 SOTA 结果，展示出高物理可行性和语言驱动的通用性。 |

### 2.3 方向共性与差异  

| 共性 | 说明 |
|------|------|
| **多模态输入**：所有工作都统一使用视觉 + 语言（或增强的几何信息）作为模型的感知层。 |  
| **端到端或半端到端**：从指令到低层控制（电压、关节角、相机姿态）直接生成或经由中间检索/细化模块。 |  
| **对语言理解的系统诊断**：LangGap 明确指出当前 VLA 系统在“语言”维度的低效，推动后续工作提升语义鲁棒性。 |  

| 差异 | 说明 |
|------|------|
| **几何感知方式**：RobMRAG 采用 **3D Gaussian Splatting** 进行姿态细化；TGM‑VLA 用 **颜色反转投影** 解决暗物体；UniHM 通过 **physics‑guided** 动力学约束保证运动可行。 |  
| **任务范围**：TMR‑VLA 聚焦软体机器人的磁驱运动；I‑Perceive 关注移动机器人的主动感知；UniHM 处理的是高度自由度的 dexterous 手部操作。 |  
| **数据依赖**：LangGap 通过 **语义扰动** 生成大量语言变体；I‑Perceive 采用自动化真实/仿真混合数据；UniHM 只用 **人‑物交互** 数据，摆脱大规模遥操作数据需求。 |  

### 2.4 科普解释  

- **Vision‑Language‑Action（VLA）**：把“看到什么”“听到什么指令”直接映射成机器人该动的电压或关节角度，而不是先做目标检测再规划路径。  
- **3D Gaussian Splatting**：一种把 3D 点云转成连续体素密度的方法，能够在投影阶段更精细地对齐源物体与目标物体的形状。  
- **语言缺口（LangGap）**：想象一个机器人只能识别 “把红色杯子放到左边”里的“红色杯子”，而忽略“左边”。LangGap 通过把指令的不同语义成分一一扰动，检验模型到底能否理解完整的语言。  

---

##  3. 高保真触觉仿真 与 Sim‑to‑Real 迁移  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 关键实验 |
|------|-----------|----------|----------|----------|
| **[2]** | *HydroShear: Hydroelastic Shear Simulation for Tactile Sim‑to‑Real Reinforcement Learning* | 首次在 **非完整**（non‑holonomic）触觉仿真中完整建模 **stick‑slip 过渡、路径相关剪切、全 SE(3) 接触**；使用 **Signed Distance Functions (SDF)** 对感应膜表面的位移进行追踪。 | 1) 基于 **hydroelastic** 接触模型的扩展；2) 与底层物理引擎解耦，生成 **算力友好** 的力场；3) 支持任意 watertight 几何体。 | 在 **GelSight Mini** 实验中，仿真剪切力与真实相符；四项任务（插销、装箱、书架放置、抽屉拉动）实现 **93%** 零-shot 成功率，显著超越仅用触觉图像训练（34%）以及其他剪切仿真（58‑61%）。 |

### 3.1 研究意义  

- 触觉是 **接触丰富** 任务（如装配、插入）的关键感知渠道。过去的仿真仅提供粗糙的法向力，导致在真实机器人上几乎失效。HydroShear 的高保真剪切模型显著缩小了 **sim‑to‑real** 差距，使得 **强化学习** 在真实硬件上几乎无需再微调。  
- 方法对 **几何形状** 没有特定限制，兼容所有 **watertight** 3D 模型，具备广泛的工业搬运与微装配场景适用性。

---

## 4. 自适应运动规划与导航  

### 4.1 共性概览  
这些工作围绕 **“在动态/不确定环境下快速、安全生成可执行轨迹”** 展开，涉及 **代码合成/测试驱动、预测视野（预测时域）自适应、模型物理约束** 等思路。共同点是：**将感知信息、学习策略或先验物理模型反馈给低层运动控制器，以实现实时适应**。

### 4.2 代表性论文  

| 编号 | 题目 | 关键技术 | 任务/场景 | 实验结果 |
|------|------|----------|-----------|----------|
| **[3]** | *Test‑Driven Agentic Framework for Reliable Robot Controller* | **测试驱动的代码生成**：先生成控制代码，再依据结构化测试套件提供的诊断信息进行 **Prompt‑level** 与 **直接编辑** 双层修复。 | 2D/3D 导航（Ultrasonic 传感器机器人、Webots 仿真） | 相比一次性生成，显著提升控制器可靠性和鲁棒性，尤其在初始 Prompt 信息不足时表现突出。 |
| **[5]** | *Optimal‑Horizon Social Robot Navigation in Heterogeneous Crowds* | 把 **预测时域（horizon）** 设为 **可学习的社会条件变量**；使用 **Spatio‑Temporal Transformer** 推断行人合作属性；RL‑policy 在线调节 MPC 视野长度。 | 密集、动态的人群中社交机器人导航（部分可观测） | 成功率提升 6.8%，碰撞率下降 50%，导航时间缩短 19%，超时率仅 0.8%。 |
| **[6]** | *Planning Method for Skill‑Based Control of Robots Using a PLC as Skill Trigger* | 将 **Skill‑trigger（PLC）** 与 **运动序列优化** 结合，生成 **MoveContinuousSkill**，在 PLC 上实现连续技能执行。 | 多机器人系统的工业任务 | 实验显示执行时间显著缩短，验证了 PLC 在高效技能调度中的潜力。 |
| **[8]** | *AI‑IO: An Aerodynamics‑Inspired Real‑Time Inertial Odometry for Quadrotors* | 引入 **转子转速（rotor speed）** 作为关键物理量；基于 **Transformer** 结构建模 **气动‑IMU** 关系；结合 **不确定性 EKF** 实时融合。 | 四旋翼高速度飞行的姿态/速度估计 | 速度预测误差下降 36.9%；Transformer 进一步提升 22.4%；在多数据集及实时系统中表现出更好泛化。 |
| **[16]** | *Online Generation of Collision‑Free Trajectories in Dynamic Environments* | 将任意几何路径 **转化为 jerk‑limited quintic/quartic spline**；支持 **实时重新规划**（最高 1 kHz）并保证在动态环境中 **短时碰撞安全**。 | 任意机器人（采样或搜索规划器产生的路径） | 与同类方法相比在平滑度、计算时延上占优，实机实验验证可在有人环境中安全运行。 |

### 4.3 关键创新点对比  

| 维度 | Test‑Driven (3) | Optimal‑Horizon (5) | AI‑IO (8) | Online Spline (16) |
|------|----------------|----------------------|-----------|--------------------|
| **核心目标** | 代码可靠性 | 动态视野自适应 | 高精度惯性里程计 | 实时轨迹平滑 & 碰撞安全 |
| **学习/优化手段** | 结构化单元测试 + 双层代码修复 | Transformer + RL‑policy 选时域 | Transformer + EKF 融合 | 纯几何/优化（不依赖学习） |
| **对物理模型的利用** | 无（侧重软件验证） | 结合社会行为模型的安全约束 | 明确引入 **转子速度** 与 **气动模型** | 通过 **jerk‑limit** 约束体现机械运动学 |
| **实时性** | 通过迭代生成代码实现一次性部署 | 在线预测 horizon（毫秒级） | 端到端推理 + EKF （实时） | 可在 1 kHz 频率下重新规划 |

### 4.4 科普说明  

- **测试驱动代码生成**：就像
