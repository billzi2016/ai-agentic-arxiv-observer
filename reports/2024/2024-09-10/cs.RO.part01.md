# 2024-09-10 · cs.RO · Part 1/1

> 论文数：25 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑09‑10 cs.RO（Robotics）研究动态报告  
**共收录 25 篇论文（第 1/1 部分）**  

> 本报告严格依据论文摘要撰写，所有技术细节均取自原文，未作推断或补充。为帮助非专业读者理解，报告在保留专有名词（模型、数据集、算法等）英文原词的同时，对核心思路和贡献给出通俗解释。  

---

## Ⅰ. 当日热点研究方向概览  

| 序号 | 方向 | 涉及论文（编号） | 方向简介 |
|------|------|------------------|----------|
| 1 | **学习驱动的鲁棒控制与运动生成** | 1、4、5、8、9、10、18、19、25 | 通过强化学习、模仿学习或基于模型的深度学习，实现对复杂、非线性或高自由度机器人（包括腿足、Manipulator、Humanoid）的快速、精准、可迁移运动控制。 |
| 2 | **安全人机协作感知技术** | 2、3、6、13、16、23、24 | 包括自我效能恢复、语音增强、可自适应电子皮肤、手势识别、社会调解以及主动触觉感知，目标是提升机器人在人与人交互、协作生产或医疗场景中的安全性、舒适性与可解释性。 |
| 3 | **大模型与仿真在自动驾驶/机器人测试中的应用** | 11、17 | 利用多模态 Large Language Model（LLM）或混合神经‑符号仿真平台，自动生成高保真、可控的测试场景，以加速自动车辆或无人机系统的验证。 |
| 4 | **高效规划与多机器人协同** | 7、14、15、21 | 设计算法降低在高维、动态或受限环境下的规划开销，包括基于图的任务协助、懒惰终身采样、范围约束的任务分配以及 GPU 并行化的动力学采样。 |
| 5 | **感知定位与姿态估计** | 12、24 | 针对 UAV 单锚定位与主动触觉对象识别，提出自适应状态估计与贝叶斯融合框架，提高在复杂或噪声环境中的鲁棒性。 |
| 6 | **机器人系统实现与平台报告** | 20 | 介绍面向工业场景的移动操作平台（Omni‑Mecanum + 5‑DOF 操作臂），展示系统级软硬件集成实践。 |

> **趋势提示**：  
1. **统一的学习框架**（如 URMA、Zero‑Dynamics Policies）正向跨形态、跨任务的“机器人基础模型”迈进。  
2. **安全感知的自适应化**（电子皮肤、主动触觉、动态阈值）趋向在实时控制回路中直接闭环。  
3. **大模型 + 仿真**的结合为生成丰富的、可解释的极端场景提供了新思路，预示未来测试流程的“自动化‑智能化”。  
4. **GPU 并行化与懒惰搜索**显著提升了采样规划的实时性，适配现实生产与服务机器人对低延迟的需求。  

---

## Ⅱ. 方向 1：学习驱动的鲁棒控制与运动生成  

### 1. 共性特征  
- **端到端或半端到端**：多数工作直接从感知/状态输入映射到控制指令（如 URMA、Zero‑Dynamics Policies），或在控制回路外部学习轨迹（AI‑MOLE、DemoStart）。  
- **模型未知或高维**：针对 **未知非线性、多输入多输出（MIMO）** 或 **混合动力学**（跳跃机器人、腿足）提出 **迭代学习**、**深度强化学习** 或 **深度 HJ 可达性** 等方法，以避免传统模型辨识的高成本。  
- **少量示教 / 零样本迁移**：DemoStart、URMA、RHyME 等利用 **稀疏奖励**、**示教自动生成** 或 **跨形态最优传输**，实现 **few‑shot** 或 **zero‑shot** 迁移。  
- **实验验证**：均在 **仿真+真实硬件**（SCARA、3D hopping platform ARCHER、两指/三指手、低刚度 Humanoid）上完成验证，展示 **快速收敛**（15 次迭代）或 **跨平台迁移**（未见过的形态）能力。  

### 2. 代表性工作及亮点  

| 编号 | 论文标题 | 核心方法 | 关键创新点 | 实验/应用 |
|------|----------|----------|------------|-----------|
| **1** | **Robust Agility via Learned Zero Dynamics Policies** | 将 **optimal‑control invariant mapping**（零动力学）与 **actuated‑coordinate tracking** 结合 | 1）只学习不可直接驱动的自由度映射，大幅降维 2）保留最优控制的稳定性与约束满足 3）在线计算量显著降低 | 在 3D 跳跃平台 **ARCHER** 上完成 3000 次跳跃实验，展示在崎岖地形上的扰动抑制与稳健敏捷性 |
| **4** | **Autonomous Iterative Motion Learning (AI‑MOLE) of a SCARA Robot for Automated Myocardial Injection** | 迭代更新输入轨迹的 **plug‑and‑play** 学习控制（适用于未知 MIMO 系统） | 1）无需模型或手动调参 2）15 次迭代即可实现 **亚毫米** 级参考跟踪 3）可推广至精准心肌注射 | 在简化 SCARA 仿真中完成三种精准运动；为真实心肌注射提供可行的控制底层 |
| **5** | **One Policy to Run Them All: an End‑to‑end Learning Approach to Multi‑Embodiment Locomotion** | **URMA**：形态无关的 encoder/decoder + Multi‑Task RL | 1）**形态无关** 编码使单一策略可控制四足、双足、六足等多种机器人 2）可 **zero‑shot** 迁移到未知形态 3）奠定机器人 locomotion **foundation model** 的雏形 | 同时在仿真和真实机器人上训练/验证，展示跨平台迁移成功 |
| **8** | **Mathematical Modeling Of Four Finger Robotic Grippers** | **基于拉格朗日能量法** 的 **动力学、运动学、受力** 建模 | 1）完整 11‑DOF、**tendon‑driven** 结构解析 2）提供 **力‑位移** 曲线、最大抓取 250 N 以及线‑非线性分界 3）为后续 **控制/仿真** 奠定理论基础 | 通过实验验证 1 kg 负荷抓取，给出线材最小直径等设计指标 |
| **9** | **GeMuCo: Generalized Multisensory Correlational Model for Body Schema Learning** | 机器人自学习 **传感‑执行关联（body schema）**，支持 **在线更新**、**状态估计**、**异常检测**、**仿真** | 1）从经验中学习 **感‑动** 关联网络结构（包括输入/输出维度） 2）模型可随 **工具、环境、身体变化** 动态适应 3）统一了控制、估计、异常检测等任务 | 在 **轴驱动机器人**、**肌肉驱动机器人**、**低刚度 humanoid** 三种平台上展示工具使用、关节‑肌肉映射学习与全身工具操作 |
| **10** | **Human‑mimetic binaural ear design and sound source direction estimation for task realization of musculoskeletal humanoids** | 人类仿生 **双耳** + 声源方向估计 + 环境声检测 系统 | 1）**仿生结构** 与 **中枢处理模型** 双层设计 2）在噪声环境中实现 **视野外** 声源定位 3）直接在 **Musashi** 低刚度 humanoid 上验证任务执行 | 对应 “隐蔽” 目标的声音感知，支持在复杂环境中完成基于声源信息的任务 |
| **18** | **DemoStart: Demonstration‑led auto‑curriculum applied to sim‑to‑real with multi‑fingered robots** | 基于 **稀疏奖励 + 少量示教** 的 **自适应 curriculum** 强化学习 | 1）在仿真中利用 **domain randomization** 完成 **零示教** 的真实迁移 2）仅需 **100 倍** 少于传统示教的样本量 3）直接从 **原始像素 + 机器人本体感知** 学习 | 在三指手臂上完成复杂抓取的 sim‑to‑real 零样本迁移，显著优于基准 |
| **19** | **One‑Shot Imitation under Mismatched Execution** | **RHyME**：利用 **序列层次最优传输** 将 **人类示教视频** 与 **机器人轨迹** 配对，合成跨形态示教 | 1）无需成对数据，使用 **序列 OT** 进行匹配 2）自动生成 **语义等价的人类示教** 供 policy 训练 3）在真实手/机器人的跨形态任务中提升 **>50%** 成功率 | 在模拟与真实机器人（手）上均验证，代码与数据公开 |
| **25** | **Gait Switching and Enhanced Stabilization of Walking Robots with Deep Learning‑based Reachability** | **深度学习‑HJ 可达性** 估计 **Region of Attraction (RoA)**，结合 **预测控制** 与 **步态切换** | 1）突破传统 HJ 可达性 **可扩展性差** 的限制 2）通过学习获得 **RoA 库** 为多步态切换提供安全边界 3）确保控制器 **可解释、可验证** | 在两连杆步行机器人仿真中实现比传统模型方法更好的稳定性，提供可解释的安全保证 |

### 3. 价值与趋势  
- **“形态无关”** 的学习架构（URMA、GeMuCo）正成为跨平台迁移的关键；  
- **迭代轨迹学习**（AI‑MOLE）展示了在 **未知 MIMO** 系统中无需模型即可快速收敛的潜力；  
- **少示教/零示教** 方法（DemoStart、RHyME）降低了真实系统的工程成本，尤其适用于 **高维手指/柔性** 机器人；  
- **深度 HJ 可达性** 为 **学习‑安全** 提供理论支撑，可能成为未来 **验证‑学习** 框架的核心工具。

---

## Ⅲ. 方向 2：安全人机协作感知技术  

### 1. 共性特征  
- **人类感知模型**（自我效能、声音、手势）与 **机器人感知/控制** 的耦合；  
- **实时/半实时处理**（增益阈值、增益自适应）以满足 **ISO/TS 15066** 等安全标准；  
- **多模态融合**（视觉‑触觉‑声学）提升 **鲁棒性** 与 **交互自然度**；  
- 大多数工作通过 **实验室/真实场景** 验证在人机协作中的 **生产率提升** 与 **压力降低**。  

### 2. 代表性工作  

| 编号 | 论文标题 | 研究对象 | 核心贡献 | 实验/成果 |
|------|----------|----------|----------|-----------|
| **2** | **Restoration of Reduced Self‑Efficacy Caused by Chronic Pain through Manipulated Sensory Discrepancy** | 慢性疼痛患者的 **自我效能** 恢复 | 利用 **机器人操作 + VR 增强感官刺激**，通过改变身体图式（body schema）来提升患者对自身运动能力的信念 | 提出感官差异操控方法，概念验证在实验环境中显示出对 **self‑efficacy** 的潜在提升 |
| **3** | **Spectral oversubtraction? An approach for speech enhancement after robot ego speech filtering in semi‑real‑time** | 机器人自语时的 **RESF**（Ego Speech Filtering） | 采用 **Two‑Mask Conformer‑based Metric GAN (CMGAN)**，在 **Fundamental Frequency Range (FFR)** 过度减法的基础上进行补偿并进行增量流式处理 | 在两套数据集（含未见噪声）上显著提升语音识别率，验证了 **两掩码 + 增量** 方案的实用性 |
| **6** | **Adaptive Electronic Skin Sensitivity for Safe Human‑Robot Interaction** | 覆盖 **UR10e** 机器人的 **AIRSKIN** 电子皮肤 | 比较四种阈值设定策略：①全局固定、②部件固定、③基于连杆速度动态、④基于有效质量动态；实验显示 **动态阈值（基于质量）** 可在保持安全的前提下提升 **生产率**（阈值更新频率 25 Hz） | 在模拟和真实抓取场景中实现 **碰撞避免** 与 **停止** 两种策略的对比，量化了生产率提升 |
| **13** | **Advancements in Gesture Recognition Techniques and Machine Learning for Enhanced Human‑Robot Interaction: A Comprehensive Review** | 手势识别在 HRI 中的最新进展 | 系统回顾 **深度学习、强化学习、迁移学习** 在 **视觉‑深度** 手势感知中的应用，阐明 **安全可靠** 的手势交互体系结构 | 综述层面提供技术路线图，为后续实用系统设计提供参考 |
| **16** | **Social Mediation through Robots – A Scoping Review …** | 机器人在 **小组交互** 中的 **社会调解** 作用 | 对 1633 篇文献进行系统审查，提炼 **89** 种调解概念，构建 **11** 种机器人调解方法，提出 **Mediation I‑P‑O** 框架 | 为机器人在团队协作、会议、教育等 **社会层面** 的调解提供理论与方法基础 |
| **23** | **PRO‑MIND: Proximity and Reactivity Optimisation of robot Motion to tune safety limits, human stress, and productivity in INDustrial settings** | 通过 **人‑机协同** 优化工业协作机器人的安全区与运动轨迹 | 1）实时估计 **人类注意力 & 心理负荷**（心率变异、急促动作） 2）根据估计动态调节 **安全距离** 与 **B‑样条** 轨迹平滑度 3）多目标优化兼顾 **安全、舒适、效率** | 在两种真实工业案例中降低了操作员的工作负荷与压力，实现了安全与生产率的同步提升 |
| **24** | **A Bayesian Framework for Active Tactile Object Recognition, Pose Estimation and Shape Transfer Learning** | 主动触觉感知与 **形状迁移学习** | 将 **自定义粒子滤波 (PF)** 与 **Gaussian Process Implicit Surface (GPIS)** 融合，实现 **对象类别+姿态** 联合估计、**新对象形状重建** 与 **知识迁移**；基于 **全局形状估计** 决策主动探索终止 |
