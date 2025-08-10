# 2025-08-04 · cs.RO · Part 1/1

> 论文数：36 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑08‑04   cs.RO（Robotics）每日研究动态报告**  
（共 36 篇论文，覆盖机器人硬件、感知、控制、学习与系统集成等多个前沿方向）

---

## Ⅰ. 当日热点方向概览

| 序号 | 主题 | 代表性论文 (标题) | 关键技术/关键词 |
|------|------|-------------------|-----------------|
| 1 | **机器人感知新硬件与多模态融合** | ① “From Photons to Physics…”, ⑧ “Registering the 4D Millimeter Wave Radar Point Clouds…”, ⑧ “4D Radar Registration” | 超谱成像、极化感知、4D 毫米波雷达、Gaussian Splatting、Generalized Method of Moments |
| 2 | **可变形/可收缩机器人平台** | ② “Design and Control of an Actively Morphing Quadrotor…”, ③ “NaviMaster…”, ① “Autonomous Indoor Drones for Property Assessment” | 可折叠臂、主动形变、视角选择、3D Gaussian Splatting |
| 3 | **通用大模型在机器人操控中的适配** | ④ “RICL…”, ⑨ “FedVLA…”, ⑫ “CO‑RFT…”, ⑭ “HyCodePolicy…”, ⑧ “Set It Up” | Vision‑Language‑Action (VLA) 大模型、In‑Context Learning、联邦学习、Chunked Offline RL、混合语言代码生成 |
| 4 | **触觉与力感知的主动控制** | ⑪ “TacMan‑Turbo…”, ⑦ “Adaptive Self‑Supervised Learning for Force‑Based Verification”, ⑭ “Periodic robust robotic rock chop…” | 主动触觉、力数据自监督、虚拟模型控制 |
| 5 | **机器人系统的适应性与自我提升** | ⑦ “Adaptive Self‑Supervised…”, ⑧ “Adaptive Lattice‑based Motion Planning”, ⑩ “Constrained RL for Unstable Point‑Feet Bipedal Locomotion”, ⑧ “Failure‑Aware Multi‑Robot Coordination” | 在线模型自适应、约束强化学习、故障感知协同 |
| 6 | **海上/水下多机器人协同（系缆系统）** | ⑬ “Tethered Multi‑Robot Systems in Marine Environments”, ⑭ “CoralGuide…” | 系缆动力学、A*＋Bezier 优化 |
| 7 | **机器人与人机交互/可解释性** | ⑭ “Would you let a humanoid play storytelling…”, ⑧ “Manip4Care…”, ⁸ “Learning User Interaction Forces using Vision for a Soft Finger Exosuit” | 社交感知、助残抓取、视觉力估计 |
| 8 | **数据生成与仿真** | ⑲ “QuaDreamer…”, ³⁴ “Robot builds a robot’s brain…”, ³⁵ “MetAdv…” | 全景视频生成、AI 自动代码生成、对抗测试平台 |
| 9 | **安全与风险评估** | ⑲ “Context‑aware Risk Assessment for Autonomous Driving”, ⑳ “Failure‑Aware Multi‑Robot Coordination” | CRI、RSS、临时/永久故障模型 |
| 10| **机器人在特定应用场景的创新** | ① “Indoor Drones for Property Assessment”, ③2 “Vision‑based UAV Navigation in Orchards”, ³¹ “AeroSafe – indoor air purification”, ³² “Micro‑plastics surveying robot” | 房产评估、果园无人机、室内空气净化、海滩微塑料检测 |

> **总体趋势**：大模型（VLA、LLM）正从“只会模仿”向“可快速适配、可自我教学习”迈进；感知硬件向更高频谱、更轻量化、可在极端环境（雨、雾、海上）使用的方向发展；机器人平台正逐步拥有可收缩、可变形、可调刚度的形态，以适应狭小或复杂工作空间；系统层面强调“自适应‑自我迭代‑容错”，通过在线学习、联邦学习、故障感知等手段提升长期可靠性。

---

## Ⅱ. 代表性工作深度拆解

### 1. 视觉‑语言‑动作（VLA）大模型系列
| 论文 | 主要贡献 | 方法亮点 | 实验验证 |
|------|----------|----------|----------|
| **RICL** (4) | 为已预训练的 VLA（π₀‑FAST）注入 **In‑Context Learning (ICL)** 能力，使用户仅用 10‑20 条示范即可让机器人学习新任务。 | ① 通过小规模演示数据的**检索+上下文拼接**实现 ICL；② 采用两阶段微调：先在大规模演示上微调，再在少量新任务示例上进行“上下文注入”。 | 在多种新操纵任务上，20 条示例即可显著提升成功率；在有参数微调的情况下进一步提升。 |
| **FedVLA** (9) | 首次将 **联邦学习** 引入 VLA，解决用户数据隐私与跨设备模型共享的矛盾。 | ① **Instruction Oriented Scene‑Parsing**：基于语言指令对场景对象特征进行增强；② **Dual‑Gating Mixture‑of‑Experts (DGMoE)** 同时在 token 和 expert 维度实现自适应激活；③ **Expert‑Driven Aggregation** 在服务器端按激活情况加权聚合。 | 在仿真和真实机器人上，任务成功率几乎等同于集中训练，且显著降低单客户端的计算负担。 |
| **CO‑RFT** (12) | 将 **离线强化学习** 与 VLA 的 **动作块 (action chunking)** 结合，实现少量（30‑60）示例的高效微调。 | ① **Chunked RL**：在 TD‑学习中加入动作块，用于处理 VLA 本身的时间尺度差异；② 先进行完整参数的模仿学习初始化，再通过离线 RL 优化。 | 在真实环境中成功率提升 57%，循环时间缩短 22.3%；在未见位置的任务上仍保持 44.3% 成功率，展示了强迁移能力。 |
| **HyCodePolicy** (24) | 将 **多模态大语言模型** 与 **代码生成 + 运行时监控 + 自动修复** 融合，为机器人提供可闭环自我修正的“代码政策”。 | ① 任务指令→子目标→几何代码；② 使用视觉语言模型监控执行 checkpoint，定位失败原因；③ 将结构化执行痕迹与感知反馈融合后生成修复代码。 | 在多项操控基准上显著提升鲁棒性和样本效率，尤其在需要对突发错误进行即时纠正的任务中表现突出。 |

> **趋势解读**：VLA 大模型正在从“离线大规模训练”转向 **少样本在端快速适配**（ICL、Few‑Shot）、**隐私安全的分布式学习**（联邦）以及 **闭环自我调试**（HyCodePolicy）。这些技术为机器人在真实工厂、家庭或医疗环境中部署提供了更低的维护成本和更高的安全性。

### 2. 多模态感知硬件与数据融合

| 论文 | 硬件创新 | 数据处理 | 关键实验 |
|------|----------|----------|----------|
| **From Photons to Physics** (1) | 四大感知模块：**超谱成像、极化感知、Metaphotonic 计算成像、3D Gaussian Splatting**，实现对材料、表面特性的微观量化。 | ① 通过 **主动视角选择**（信息增益最大化）驱动 3D Gaussian Splatting；② 与 BIM、UAD 3.6 等行业标准直接对接。 | 在室内地产评估场景中，能够自动生成材料光谱、表面粗糙度等客观指标，显著降低人工主观误差。 |
| **4D Radar Registration** (8) | **4D 毫米波雷达**（提供位置+径向速度）替代 LiDAR 在恶劣天气下的感知。 | 基于 **广义矩估计法 (Generalized Method of Moments)**，无需显式点对应，直接估计刚体变换；提供一致性理论证明。 | 在合成与真实稀疏雷达点云上，定位误差接近 LiDAR 基准，且对噪声更鲁棒。 |
| **ScrewSplat** (6) | 仅使用 **RGB 图像**，通过 **随机初始化螺旋轴** + **Gaussian Splatting** 同时完成 3D 重建与关节识别。 | 螺旋轴迭代优化 → 自动分割刚体与可动部件；实现 **零样本文本驱动操控**（text‑guided manipulation）。 | 在多类门、抽屉、笔记本等对象上实现了 SOTA 识别准确率，且在实际机器人上完成无标定抓取。 |
| **Set It Up** (5) | **神经‑符号 (Neuro‑Symbolic)** 框架，将自然语言任务转化为 **抽象空间关系图 (grounding graph)**，再用 **扩散模型** 生成具体姿态。 | ① LLM 诱导 Python 程序生成关系图；② 预训练 **扩散模型集合** 捕获基本空间关系，在线组合得到目标姿态。 | 在餐桌摆放、书架整理、卧室家具布局三大任务上均超越现有方法，生成的布局兼具功能性、可行性与美观性。 |
| **QuaDreamer** (19) | 为 **四足机器人** 生成 **全景视频** 数据集，解决真实 360° 数据稀缺的问题。 | ① **Vertical Jitter Encoding** 捕获垂直振动特征；② **Scene‑Object Controller** 与 **Panoramic Enhancer** 双流结构提升局部细节与全局几何一致性。 | 生成的全景视频用于训练 360° 目标跟踪网络，显著提升真实机器人在多目标追踪中的表现。 |

> **趋势解读**：感知硬件正向 **轻量化、全光谱、全向** 突进；与此同时 **算法层面** 更加侧重 **无对应、端到端、可解释的几何约束**（如 GMM、ScrewSplat、Grounding Graph），并通过 **大模型/扩散模型** 为稀缺数据提供高质量合成。

### 3. 可变形/可调刚度机器人平台

| 论文 | 结构创新 | 控制策略 | 关键实验 |
|------|----------|----------|----------|
| **Actively Morphing Quadrotor** (2) | 采用 **垂直折叠臂**（折叠后尺寸仅 67%），保持螺旋桨姿态不变的 **平行四边形** 结构；折叠后可当作抓取装置使用。 | 使用 **自适应滑模控制 + 干扰观测器** 抑制变形过程及抓取过程中的扰动。 | 在真实折叠‑展开、抓取实验中展示了高精度姿态保持和稳定抓取。 |
| **Adaptive Lattice‑based Motion Planning** (15) | 针对 **参数不确定系统**（例如带有不确定动力学的无人机），在 **在线 IO 数据** 的帮助下动态收缩“模型集合”并缩小规划管道 (tube) 的半径。 | 采用 **自适应学习模块** 持续更新系统参数估计，使得运动原语逐步逼近真实最优轨迹。 | 在含不确定欧拉‑拉格朗日动力学的无人机仿真中，规划成功率随时间提升 > 30%。 |
| **HASTA – 可调刚度单足跳跃机器人** (27) | 通过 **实时调节腿部刚度**（使用可变弹簧/软体结构），在软硬不同的地面上实现最高的 **稳态跳高**。 | 基于实验与仿真得到的 **刚度‑地面耦合模型**，实现在线刚度选择控制。 | 在四种不同地面上测试，最优刚度对应的跳高提升 15%–30%。 |
| **Periodic Robust Robotic Rock Chop** (22) | 使用 **虚拟模型控制 (Virtual‑Model Control)**，通过切换虚拟弹簧‑阻尼‑质量组件，实现刀具的 **摇摆式切割**，无需预先规划轨迹。 | 切割过程自行收敛到 **周期运动**，对刀具形状、切板高度变化具鲁棒性。 | 在 Franka 机械臂上对 5 种蔬菜实现次毫米切割精度，切割频率约 1 Hz。 |

> **趋势解读**：机器人机械结构正向 **“形变 + 多功能”** 方向演进，折叠/可调刚度使单平台能够在 **狭窄、重载、变形地形** 等多样场景中保持稳健；控制层面越来越依赖 **自适应、鲁棒的模型预测**（如滑模、虚拟模型、在线参数估计），以抵消结构变形带来的动力学不确定性。

### 4. 机器人系统的自适应学习与容错

| 论文 | 学习范式 | 适应对象 | 关键结果 |
|------|----------|----------|----------|
| **Adaptive Self‑Supervised Learning for Force‑Based Verification** (7) | **在线自监督**：实时把新采集的力传感数据加入训练集，持续改进插入分类器。 | 力传感插入任务（如螺钉、线缆插入），无需预先收集数据集。 | 随着执行次数增加，分类精度趋近 100%，执行时间显著下降。 |
| **Constrained RL for Unstable Point‑Feet Bipedal Locomotion** (10) | **约束强化学习 + 终止约束**，配合 **域随机化**，实现 **Sim2Real**。 | 对 **点脚双足**（如 Bolt）缺乏足部支撑的强不稳定系统。 | 实验展示在推、滑等外部扰动下保持平衡，能实现稳定跑动。 |
| **Failure‑Aware Multi‑Robot Coordination** (20) | **故障感知分层协同**：临时随机故障 → 动态路径适配；永久故障 → 完全去中心化子群独立执行。 | 多机器人目标追踪任务中出现的 **感知/通信** 故障。 | 在多种真实故障模式下，跟踪成功率保持 > 85%，显著优于无故障感知基线。 |
| **FedVLA** (9) | **联邦学习** 为 VLA 模型提供 **数据隐私** 与 **跨平台知识传递**。 | 多用户分散的机器人操作示例。 | 与集中训练几乎等效的成功率 (≈ 90%)，且显著减少单客户端计算。 |
| **CO‑RFT** (12) | **离线 RL + 动作块** 让 VLA 在 **极少示例** 下快速提升。 | 少样本（30‑60）离线演示。 | 成功率提升 57%，循环时间缩短 22.3%。 |

> **趋势解读**：从 **离线大规模训练** 向 **在线自适应、少样本快速微调、容错协同** 迁移。机器人系统正变得 **“会学会、会自我修复、会在故障中继续工作”**。

### 5. 人机交互、可解释性与助残

| 论文 | 交互模式 | 技术要点 | 实验体现 |
|------|----------|----------|----------|
| **Would you let a humanoid play storytelling…** (18) | **共创式讲故事**（儿童与 iCub 共同构建情节），通过 **ChatGPT** 等大语言模型实现情境理解与生成。 | 将 **社交线索识别** 与 **生成式对话**
