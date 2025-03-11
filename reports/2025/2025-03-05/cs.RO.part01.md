# 2025-03-05 · cs.RO · Part 1/1

> 论文数：40 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑03‑05 机器人学（cs.RO）每日研究动态报告**  
*共检索 40 篇最新论文（第 1/1 部分），涵盖机器人运动规划、感知、模仿学习、SLAM、多人协作及安全可靠性等主题。以下报告依据摘要原文完整呈现每篇工作的核心贡献，并在同一研究方向内进行归纳比较，帮助读者快速把握本日的学术热点与技术趋势。*

---

## Ⅰ. 热点方向概览

| 热点方向 | 代表性论文（篇号） | 主要技术关键词 |
|----------|-------------------|----------------|
| **1. 足端/全身运动规划与控制** | 1、12、21、26、23、24 | Reactive synthesis、MICP、B‑splines、PWA、Predictive reachability、Hamiltonian cycle |
| **2. 自动驾驶感知‑规划‑决策闭环** | 2、6、14、38、30、22、35、33 | BEV、LLM、Momentum‑aware planning、Safety‑constrained RL、Formal guarantees |
| **3. SLAM 与地图建模** | 8、10、13、17、18、39、12、36 | RA‑SLAM、Surround‑view、Sat‑CM、Continuous‑time trajectory, Equivariant filter |
| **4. 大规模模仿学习与演示收集** | 4、15、21、31、24、30、28 | Low‑cost exoskeleton、Auto‑labeling、Self‑curation、Sampling‑based multi‑goal |
| **5. 多机器人协同与平台** | 3、23、24、26 | 轻量气球、空中搬运、永久悬挂、分布式路径规划 |
| **6. 安全、可靠性与形式化验证** | 7、9、22、35、38、30、40 | Causal RL、Dead‑zone escaping、Constrained learning、Reachability analysis、Human‑in‑the‑loop simulation |
| **7. 触觉、视觉‑语言‑动作（VLA）与生成模型** | 11、19、25、27、32、34、36、28 | Fabric‑based tactile、Tiny LiDAR、Diffusion handover、Text‑aware visual extraction、Sparse feature distillation |
| **8. 综述与工具箱** | 14、20、16 | 轨迹预测综述、生成式AI在操控综述、OR‑Tools 与 RL 对比 |

---

## Ⅱ. 细分方向深度分析

### 1. 足端/全身运动规划与控制  

| 论文 | 核心贡献 | 方法亮点 | 任务场景/实验 |
|------|----------|----------|---------------|
| **[1] Physically‑Feasible Reactive Synthesis for Terrain‑Adaptive Locomotion** | 将 **reactive synthesis** 与 **Mixed‑Integer Convex Programming (MICP)** 结合，实现四足机器人在未知、动态变化地形上的安全步态生成。 | • 高层符号管理器利用局部环境信息削减合成状态空间；<br>• 符号修复 (symbolic repair) 只在必要时生成新符号转移，降低 MICP 调用次数；<br>• 在线时重新求解 MICP 并进行运行时符号修复，以弥合离线合成与真实环境的差距。 | 仿真演示在散石、钢筋等安全关键环境中自动发现缺失的步态技能并快速响应。 |
| **[12] STORM: Spatial‑Temporal Iterative Optimization for Reliable Multicopter Trajectory Generation** | 提出 **空间‑时间迭代优化** 框架，将 **B‑splines** 用于轨迹参数化并通过 **QP‑LP 子问题** 实现约束线性化，配合引导梯度实现高效安全轨迹。 | • 通过控制点约束实现严格安全性；<br>• 空间‑时间解耦 + 迭代指导提升计算速度；<br>• 代码开源，便于社区复现。 | 在仿真与真实多旋翼实验中展示了高速、碰撞安全的轨迹生成。 |
| **[21] Continuous Control of Diverse Skills in Quadruped Robots Without Complete Expert Datasets** | **PASIST** 通过 **生成式对抗自我模仿 (GASIL)** 与 **Progressive Adversarial Self‑Imitation** 自动探索并筛选高质量轨迹，摆脱对完整专家演示的依赖。 | • 基于目标姿态的自我探索；<br>• 技能选择模块通过权重平衡防止模式坍塌；<br>• 实现平滑自然的技能切换。 | 在仿真平台和真实 **Solo 8** 四足机器人上验证，显著降低演示成本。 |
| **[26] Olympus: A Jumping Quadruped for Planetary Exploration** | 设计 **Mars‑gravity** 下的跳跃四足机器人 **Olympus**，并使用 **RL** 学习 **in‑flight attitude control**。 | • 通过高保真仿真优化腿部结构与整体配置，实现高跳跃高度与前向距离；<br>• RL 策略精确控制飞行姿态，实现姿态重定向。 | Sim2real 实验展示在低重力环境下的姿态控制成功。 |
| **[23] Cyclic Nullspace Coordination** | 研究 **≥3** 台空中载体（固定翼或四旋翼）在 **永动式** 牵引 **静止悬挂负载** 的协同轨迹生成。 | • 在 **3n‑6** 维内部力 null‑space 中选取 **Hamiltonian cycle** 边作为内部力基；<br>• 在每条基上构造 **椭圆轨迹**，保证非零切向速度；<br>• 支持固定翼约束（速度/倾角/航迹）并提供失效容错分析。 | 仿真与实验平台验证多载体在负载保持静止的同时实现持续飞行。 |
| **[24] Sampling‑Based Multi‑Modal Multi‑Robot Multi‑Goal Path Planning** | 将 **多模态、多机器人、多目标** 问题统一为 **单一中心化** 路径规划，基于 **采样‑基** 方法实现 **概率完备** 与 **渐近最优**。 | • 在复合状态空间上改造 RRT/PRM；<br>• 支持手递交、协作搬运等复杂任务；<br>• 与优先级子最优规划器对比，显著提升成功率。 | 在多机器人协作手递交、同步任务等场景进行大量实验验证。 |

**共性总结**  
- **安全性与物理可行性**：多数工作通过约束优化（MICP、B‑splines、PWA）确保脚步/轨迹符合动力学与环境限制。  
- **离线‑在线协同**：采用离线符号合成、策略学习或轨迹预计算，再在执行时进行实时细化（如符号修复、MICP 重算、RL 在线调节）。  
- **多机器人协同**：从低成本气球平台（[3]）到空中载体协同悬挂（[23]），凸显了 **协同动力学** 与 **分布式轨迹规划** 的新兴需求。  

---

### 2. 自动驾驶感知‑规划‑决策闭环  

| 论文 | 核心贡献 | 方法亮点 | 评估/实验 |
|------|----------|----------|-----------|
| **[2] BEVDriver** | 将 **BEV (Bird‑Eye‑View)** 表征作为 **LLM** 的感知输入，实现端到端闭环驾驶。 | • BEV 编码器融合多视角图像与 3D LiDAR；<br>• Q‑Former 对齐 BEV 与自然语言指令；<br>• LLM 直接输出未来轨迹。 | 在 **CARLA** **LangAuto** 基准上提升 **Driving Score** 最高 18.9%。 |
| **[6] MomAD (Momentum‑Aware Driving)** | 引入 **轨迹动量** 与 **感知动量**，在端到端驱动中提升预测稳定性。 | • **Topological Trajectory Matching (TTM)** 使用 Hausdorff 距离选取历史匹配轨迹；<br>• **Momentum Planning Interactor (MPI)** 跨帧交叉注意；<br>• **Robust instance denoising** 与 **TPC** 稳定性度量。 | 在 **nuScenes** 长时段（≥3 s）预测上显著优于 SOTA，碰撞率下降 26%。 |
| **[14] 轨迹预测综述** | 系统梳理近十年 **trajectory prediction** 方法，构建 **taxonomy**（输入/输出、特征、预测范式），指出仍未解决的 **长时预测不确定性** 与 **多模态交互**。 | • 对比基于物理模型、深度学习、图神经网络的优势；<br>• 归纳 **主动研究方向**（交互式预测、端到端安全约束等）。 | 为后续方法（如 [6]、[38]）提供理论基准。 |
| **[38] SafeFusion & CollisionGen** | 提出 **SafeFusion** 框架，利用 **collision data** 与 **安全指标** 进行训练；并通过 **CollisionGen**（自然语言 + 生成模型 + 规则过滤）合成大量高质量碰撞场景。 | • 打破传统仅靠模仿学习的局限；<br>• 自动生成稀缺的碰撞/近碰撞样本；<br>• 融入安全度量提升碰撞场景表现 56%。 | 在公开驾驶基准上验证，常规场景性能保持。 |
| **[22] SafeVLA** | 在 **Vision‑Language‑Action (VLA)** 框架中引入 **约束强化学习**（CMDP）实现安全对齐。 | • 系统化建模安全约束；<br>• 主动采集多样化**不安全行为**进行约束学习；<br>• 在长时移动操作任务上安全违规成本降低 83.58%，成功率提升 3.85%。 |
| **[35] Safe LLM‑Controlled Robots with Formal Guarantees** | 将 **数据驱动可达集 (reachability) 分析** 与 **LLM** 控制结合，提供 **形式化安全保证**。 | • 通过历史数据构建 **可达集合**，不依赖精确模型；<br>• 在 **min‑max CMDP** 框架下对 LLM 进行安全约束优化。 | 在导航与任务规划实验中展示了对未知风险的严格界限。 |
| **[33] Pretrained LLMs as Real‑Time Controllers for Serial Production** | 使用 **GPT‑4** 直接生成 **移动机器人调度** 指令，实现对生产线的实时调度。 | • 与传统调度（FCFS、SPT、LPT）以及 **MARL** 方法相比，吞吐量相当；<br>• 不需要大规模再训练，具备良好可解释性。 | 在仿真生产线实验中验证，表现优于传统基准。 |
| **[30] Adaptive Negative Damping Control for Hip Exoskeleton**（虽聚焦于外骨骼，但涉及 **安全‑能量注入**） | 通过 **自适应负阻尼** 注入机械能，使用户保持主动性并降低代谢成本。 | • 利用 **贝叶斯优化** 自动调参，适配多地形；<br>• 负功率 <2% 总功率，代谢成本下降 7.2%。 | 5 名健康受试者实验验证。 |

**共性与趋势**  
- **LLM 与视觉/几何融合**（[2]、[32]、[33]、[35]）正快速成为 **通用决策器** 的研究热点，尤其是通过 **latent BEV**、**text‑aware visual extraction** 将空间信息嵌入语言模型。  
- **安全约束的显式建模**（[22]、[35]、[38]）在闭环驾驶中愈发重要，研究者倾向于 **CMDP、可达集、实例去噪** 等方式实现 **安全‑性能平衡**。  
- **动量/历史信息利用**（[6]）和 **多模态预测**（[14]）帮助缓解 **单帧感知** 带来的不稳定性。  

---

### 3. SLAM 与地图建模  

| 论文 | 核心贡献 | 方法亮点 | 数据集/实验 |
|------|----------|----------|-------------|
| **[8] DCORA** | 首个 **分布式、可证全局最优** 的 **Range‑Aided SLAM**（RA‑SLAM）算法。 | • 采用 **Riemannian Staircase** 将分布式 Pose Graph 优化推广至 RA‑SLAM；<br>• 在多代理真实数据上实现与中心化最优解相当的 **ATE**。 |
| **[10] OpenGV 2.0** | 针对车辆 **环视摄像头**（单目、视野有限）提供 **在线标定、前端初始化、后端连续时间优化** 三大模块，均利用 **车辆非完整运动先验（Ackermann）**。 | • 解决 **姿态不可观测** 的问题；<br>• 在大规模公开数据集上完成完整 SLAM。 |
| **[13] SCORE** | 使用 **语义 3D 线图** 实现极致 **地图压缩**（仅 0.01‑0.1% 存储），并在极高外点比例下仍保持定位精度。 | • 提出 **Sat‑CM**（Saturated Consensus Maximization）赋予 **渐进式权重**；<br>• 加速求解针对 **PnL**（Perspective‑n‑Lines）的问题。 |
| **[17] Direct Sparse Odometry with Continuous 3D Gaussian Maps** | 将 **连续 3D 高斯分布** 替代离散点云，实现无需插
