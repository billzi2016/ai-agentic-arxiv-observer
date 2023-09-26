# 2023-09-20 · cs.RO · Part 1/1

> 论文数：33 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑09‑20 机器人学 (cs.RO) 当日研究动态报告**  
*共 33 篇论文，涵盖感知、规划、控制、软体机器人、学习‑示教、人与机器人交互、群体行为、可变形物体操作等多个前沿方向。以下报告在严格依据摘要内容的前提下，对每篇工作进行核心贡献、技术要点、实验场景的归纳，并在同一方向上进行横向比较与趋势提炼，力求让非专业读者也能把握“机器人技术正在往哪里走”。*

---

## 1. 热点方向概览

| 方向 | 涉及论文（序号） | 主要技术趋势 |
|------|-------------------|--------------|
| **感知与传感器可靠性** | 1、3、6、9、13、14、17、18 | 多模态/语义占据映射、连续‑时间因子图、视觉‑惯性紧耦合、跨视角约束、LLM 辅助感知，强调对噪声、失效以及跨模态差异的鲁棒检测。 |
| **运动规划与安全控制** | 5、7、8、12、23、24、29、30 | 从经典采样 RRT 向风险‑多子树、从 MPPI 向 Stein‑guided 多模态分布、从 RL 转向层级安全约束、基于学习的控制不变集、扩散‑驱动规划、长视距安全过滤、时间最优路径参数化、航天视觉在线训练。 |
| **软体与微型机器人** | 4、31、32 | 采用流体‑驱动电液作动、可微分的薄壳物理、残差映射缩小仿真‑现实差距，突出高速度、可恢复以及对柔软材料的精准控制。 |
| **学习‑示教与模仿迁移** | 2、15、18、20、28、33 | 通过仿真‑辅导学习、视觉基础模型层次化、LLM 规划、专家讨论式导航、云端层级模仿、基于点云的任务导向抓取，实现“一次学习、跨任务复用”。 |
| **人机协作与交互接口** | 10、19、27、28、41 | 任务导向环境划分+旅行商问题、手势+语音多模态、语音驱动喂食机器人、云端演示平台、基于视觉语言的讨论式导航。 |
| **群体行为与开放式进化** | 16、21 | 用捕食‑猎物情境诱导开放式进化、从底层参数调控宏观行为，实现“从环境到行为”的逆向设计。 |
| **可变形物体操作** | 31、32、33 | 可微分布料动力学＋安全约束、残差映射实时校准模拟、螺旋轨迹表征用于刚体任务导向抓取。 |
| **能源系统与车网互联** | 11 | V2G 辅助服务盈利性分析，提供机器人在能源系统中的潜在应用场景。 |

> **总体趋势**：感知正从单一模态转向**跨模态语义占据**和**连续时间融合**；规划正从**采样+局部安全**向**全局多模态、学习‑驱动、可解释的安全过滤**演进；软体机器人正进入**流体驱动‑高功率‑微型化**阶段；学习‑示教正通过 **LLM、云端协同、大模型层次化** 实现“一次学习、跨场景”。  

---

## 2. 代表性工作详述（按方向分组）

### 2.1 感知与传感器可靠性  

| 编号 | 题目 | 核心贡献 | 方法要点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **1** | **STARNet: Sensor Trustworthiness and Anomaly Recognition via Approximated Likelihood Regret** | 首个专门检测 LiDAR 与摄像头“不可置信”数据流的轻量网络，能在硬件仅支持定点运算的 Edge 端运行。 | 引入 **approximated likelihood regret**（梯度‑自由）作为异常评分；支持单模与多模输入；针对内部故障（交叉干扰、串扰）进行专门建模。 | 在多种恶劣天气与传感器失效场景下，过滤异常后预测精度提升约 **10 %**，代码已开源。 |
| **3** | **OCC-VO: Dense Mapping via 3D Occupancy‑Based Visual Odometry** | 将 **2D 多视角图像 → 3D 语义占据** 直接用于里程计，摆脱了传统的特征匹配‑姿态‑地图三步分离。 | 使用 **TPV‑Former** 生成 3D 语义体素；后端融合 **Semantic Label Filter、Dynamic Object Filter、Voxel PFilter**，实现全局一致的语义地图。 | 在 **Occ3D‑nuScenes** 上，成功率提升 **20.6 %**，轨迹误差提升 **29.6 %**，代码已公开。 |
| **6** | **CaveSeg: Deep Semantic Segmentation and Scene Parsing for Autonomous Underwater Cave Exploration** | 首个面向水下洞穴的 **像素级标注数据集** 与轻量 Transformer 分割模型，兼顾 **实时性** 与 **高精度**。 | 采用 **轻量 Transformer** 结构；提供 **caveline、arrow、ground、overhead、潜水员** 等多类标签；分析了跨地区（美国/墨西哥/西班牙）场景的泛化。 | 在真实水下洞穴实验中实现 **近实时**（fps 未给出）并达到 **SOTA** 分割指标。 |
| **9** | **From Unstable Contacts to Stable Control: A Deep Learning Paradigm for HD‑sEMG in Neurorobotics** | 解决 **高密度表面肌电**（HD‑sEMG）因电极掉线导致的信号失效，通过 **3D Dilated Efficient CapsNet** 训练**通道 dropout** 的鲁棒表征。 | 将**通道 dropout** 视作数据增强；网络结构融合 **Capsule** 与 **Dilated Conv**，提升对失效电极的容错。 | 在掉线可靠性实验中，传统模型性能骤降，本文模型保持高水平（具体数值未列）。 |
| **13** | **GNSS/Multi‑Sensor Fusion Using Continuous‑Time Factor Graph Optimization for Robust Localization** | 首个 **连续‑时间因子图** 融合 GNSS、IMU、里程计等异步传感器，实现城市峡谷中 **0.48 m** 的 2‑D 定位误差（17 km 路线）。 | 将轨迹视作 **Gaussian Process**，任意时间戳查询状态，实现松耦合/紧耦合 GNSS 融合；提供因子图与平滑器的系统对比。 | 在 **Aachen、Düsseldorf、Cologne** 三城市数据集上完整验证。 |
| **14** | **Online Calibration of a Single‑Track Ground Vehicle Dynamics Model by Tight Fusion with Visual‑Inertial Odometry** | 将 **单轨动力学模型** 以可微分形式嵌入 VIO，实时标定轮胎‑地面参数，提升对未来控制输入的前瞻预测。 | 采用 **singularity‑free、可微分** 单轨模型做 VIO 因子；在线优化模型参数与位姿。 | 在室内/室外多种地形、轮胎组合实验中，预测误差与跟踪误差均显著改善。 |
| **17** | **2D‑3D Pose Tracking with Multi‑View Constraints** | 通过 **相邻帧 2D‑2D 匹配** 为 **2D‑3D 对应** 添加 **多视约束**，实现相机在 LiDAR‑地图中的稳健跟踪。 | 前端 **Hybrid Flow** 网络产生光流；后端 **全局姿态优化** 融入跨帧几何一致性损失。 | 在 **KITTI、Argoverse** 上相较于帧‑独立方法和纯视觉跟踪显著提升定位精度。 |
| **18** | **Prompt, Plan, Perform: LLM‑based Humanoid Control via Quantized Imitation Learning** | 将 **大型语言模型 (LLM)** 作为高层规划器，配合 **量化模仿学习** 与 **codebook‑based 向量量化** 实现单策略零‑shot人形机器人任务。 | LLM 解析自然语言提示 → 选取已有技能 → 通过 **adversarial imitation** 学习统一策略；量化提升推理效率。 | 在多项复杂动作实验中展示了**零样本**任务执行能力，首次实现 LLM 与单策略机器人控制的闭环。 |

> **共性**：上述工作均在**“更少标注、更强鲁棒、跨模态融合”**的需求驱动下，采用 **深度‑Transformer、连续时间图、可微分模型、LLM** 等新兴工具，提升了在噪声、失效以及异构数据环境中的感知可靠性。

---

### 2.2 运动规划、控制与安全  

| 编号 | 题目 | 核心贡献 | 方法要点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **5** | **Multi‑Risk‑RRT: An Efficient Motion Planning Algorithm for Robotic Autonomous Luggage Trolley Collection at Airports** | 引入 **多子树** 结构的 **风险‑多方向采样 RRT**，在拥挤机场环境中实现更快、更稳的路径搜索。 | 每棵子树独立探索；根树聚合子树启发信息；兼顾 **静态/动态** 障碍风险。 | 仿真与真实机场实验显示，较传统单/双向 RRT 在规划时间与成功率上显著优。 |
| **7** | **Stein Variational Guided Model Predictive Path Integral Control (SVG‑MPPI)** | 在 **MPPI** 框架中加入 **Stein Variational Gradient Descent (SVGD)**，实现对 **多模态最优动作分布** 的快速聚焦。 | 首先利用改进 SVGD 估计目标模态；随后在 MPPI 中以闭式“模态‑寻向”方案求解，保持原有快速收敛。 | 在高速机动车辆仿真及真实实验中，路径跟踪与障碍规避均优于原 MPPI 与其他采样型 SOC。 |
| **8** | **Safety Guaranteed Robust Multi‑Agent Reinforcement Learning with Hierarchical Control for Connected and Automated Vehicles** | 将 **Robust Multi‑Agent PPO** 与 **模型预测控制 + 控制障碍函数 (CBF)** 结合，实现 CAV 在 **不确定观测** 环境下的 **硬安全约束**。 | 高层采用 **RMAPPO** 进行协作策略学习；低层采用 **MPC + robust CBF** 进行硬约束执行；引入 **worst‑case Q** 网络提升鲁棒性。 | 在 CARLA 多路网格仿真中，安全性和效率均领先基线。 |
| **12** | **Receding‑Constraint Model Predictive Control using a Learned Approximate Control‑Invariant Set** | 通过 **向后移动安全集合约束** 与 **弱化不变性假设**，在非线性系统上实现 **递归可行** 与 **安全** 的 MPC。 | 学习近似 **control‑invariant set**；约束在预测视域内向后滑动；在风险过大时触发 **安全任务中止**。 | 在机器人手臂仿真中，约束违例率低于现有最先进方法，仍保持相近轨迹跟踪性能。 |
| **23** | **EDMP: Ensemble‑of‑costs‑guided Diffusion for Motion Planning** | 将 **扩散模型** 与 **多成本引导** 融合，兼具经典规划的通用性与深度学习的高成功率。 | 预训练在多样的 kinematic‑valid 轨迹上；推理时计算 **collision cost、smoothness cost 等** 的集合，引导扩散采样。 | 在多场景基准上，与 SOTA 深度规划方法相当，同时保持对新场景的零样本适配能力。 |
| **24** | **Multi‑Step Model Predictive Safety Filters: Reducing Chattering by Increasing the Prediction Horizon** | 通过 **多步输入修正**（而非单步调节）降低安全过滤器的抖动（chattering），并在 **鲁棒 MPC** 框架下证明递归可行性。 | 在安全集约束上使用 **长 Horizon**；在 **Crazyflie 2.0** 四旋翼实验中，抖动降低 **>4×**。 | 与传统 MPSF 相比，保持同等安全保证的前提下，大幅提升运动平滑度。 |
| **29** | **TOPPQuad: Dynamically‑Feasible Time Optimal Path Parametrization for Quadrotors** | **显式考虑四旋翼刚体动力学、推力与转速限制** 的时间最优路径参数化方法，突破了以往的凸松弛或过度保守。 | 在给定无碰撞几何路径上，求解 **非凸时间最优** 参数化，约束包括 **姿态、线/角速度、加速度** 以及 **电机转速**。 | 与若干现有时序规划器对比，生成轨迹更快且更贴合硬件限制；支持 **双向电机** 的特性。 |
| **30** | **Online Supervised Training of Spaceborne Vision during Proximity Operations using Adaptive Kalman Filtering** | 在 **航天器靠近交会** 期间，利用 **自适应无迹卡尔曼滤波** 生成伪标签，对视觉姿态网络进行 **在线监督训练**，显著缓解仿真‑现实域差。 | 视觉 NN 提供测量，卡尔曼滤波追踪目标相对轨道及姿态；滤波结果回喂 NN 进行
