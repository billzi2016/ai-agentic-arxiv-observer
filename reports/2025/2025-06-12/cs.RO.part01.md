# 2025-06-12 · cs.RO · Part 1/1

> 论文数：26 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑06‑12 机器人学 (cs.RO) 当日研究动态报告**  
（共 26 篇论文，覆盖视觉控制、学习安全、感知‑操控融合、自动驾驶与地图、交互信任、特定环境机器人等多个前沿方向）

---

## Ⅰ. 当日热点方向概览  

| 热点方向 | 涉及论文（序号） | 研究重点 |
|----------|-----------------|----------|
| **视觉闭环控制 / 位姿估计** | 1、10、11、14 | 经典的 **Perspective‑3‑Point (P3P)**、Lie‑group 动力学、视觉‑语言导航、部分姿态测量的滤波 |
| **安全学习与不确定性建模** | 2、3、15、24、26 | **Gaussian‑process Bandit**、多尺度 **Bayesian Optimization**、数据驱动粒状介质模型、鲁棒电池寿命规划、**Uncertainty‑aware TD‑MPC** |
| **感知‑操控融合（多模态/视觉‑触觉/语言）** | 5、12、13、17、18、19、21 | 多模态视觉 (RGB‑Depth‑Seg) → 抓取成功率预测、**视觉‑触觉融合**、LLM‑驱动规划、微振动重定位、全新 **Eye‑Robot** 眼–手协同框架 |
| **自动驾驶/地图构建 & 端到端决策** | 4、6、11、20、21 | 利用 **OSM** 元数据、ISO‑21448 安全验证、**Vision‑Language Fly (VLFly)**、大模型+轨迹预训练 (**Poutine**)、基于 LLM 的视觉‑语言规划 (**Gondola**) |
| **人机交互/信任建模** | 8、16、22 | 群体对话适配、**Input‑Output HMM** 信任动态、演示偏差（sidetracks）系统性分析 |
| **特定环境机器人** | 7、14、25 | 农业冠层交互（RICE）、海面船只姿态估计（部分 Roll/Pitch）、水下车辆对海洋动物干扰测量 |
| **仿真/数据生成平台** | 9、18、23 | **EmbodiedGen** 生成可物理仿真的 URDF 资产、LLM‑驱动任务生成 (**GenManip**)、传感器模型灰箱识别 |
| **机器人动力学/逆动力学高效算法** | 10 | **O(n)** 高阶动力学与逆动力学的空间扭结表示 |
| **能耗/电池寿命优化** | 24 | 通过 **McCormick Envelope** 线性化的双线性规划实现鲁棒任务规划与电池寿命最大化 |

> **总体趋势**：*从单一传感器/控制向多模态感知、学习‑安全以及大模型驱动的通用智能快速转变*；同时，对 **可解释安全验证**、**低成本高保真仿真** 与 **能源高效** 的关注显著提升。

---

## Ⅱ. 代表性工作细分（按方向）

### 1. 视觉闭环控制与姿态估计  

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **[1] A Novel Feedforward Youla Parameterization Method for Avoiding Local Minima in Stereo Image Based Visual Servoing Control** | 证明 Stereo‑IBVS 本质上等价于 **P3P**，指出 6 DoF vs 9 视觉特征导致的局部极小问题 | 将 **Youla 参数化** 与前馈控制相结合，实现对 **局部极小** 的主动规避；提供系统性稳态分析 | 仿真验证：在多种姿态误差下均能快速收敛至目标位姿 |
| **[10] An O(n)-Algorithm for the Higher-Order Kinematics and Inverse Dynamics of Serial Manipulators using Spatial Representation of Twists** | 提出在 **Spatial**（而非 Body/Hybrid）扭结表示下的 **O(n)** 递归算法，兼顾 **四阶** 正向/逆运动学与二阶逆动力学 | Lie 群形式化，使参数化仅依赖机器人可直接获取的向量量；在 7‑DoF **Franka Emika Panda** 上实测验证 | 对实时控制与模型预测控制（MPC）需求的高频计算提供理论支撑 |
| **[11] Grounded Vision-Language Navigation for UAVs with Open‑Vocabulary Goal Understanding** | 首次在 UAV 上实现 **Vision‑Language Navigation** 的 **开词表目标识别**，摆脱传统离散动作空间 | 三大模块：LLM‑驱动指令重写 → VLM‑检索目标图像 → 连续 **velocity** 轨迹规划；仅依赖单目相机 | 多场景模拟 + 真实室内/室外飞行实验，显著优于所有基线 |

### 2. 学习安全、鲁棒控制与不确定性  

| 论文 | 核心贡献 | 方法亮点 | 实验/验证 |
|------|----------|----------|-----------|
| **[2] Learning Safe Control via On‑the‑Fly Bandit Exploration** | 首次在 **无需备份控制器** 的前提下，实现安全学习——在模型不确定性极高时仍能保持安全 | 将 **Control Barrier Function (CBF)** 与 **GP‑Bandit** 探索相耦合，CBF 引导探索数据收集，保证闭环安全证书可行 | 理论安全性证明 + 仿真展示零均值先验模型下的安全收敛 |
| **[3] Multi‑Timescale Dynamics Model Bayesian Optimization for Plasma Stabilization in Tokamaks** | 将 **高频数据驱动模型** 与 **低频 Gaussian Process** 融合，构成 **多尺度 BO**，用于 DIII‑D 破裂磁层抑制 | 动态更新 GP 在实验间隙；实现 **50% 成功率**（相较历史 22% 提升 117%） | 离线历史数据对比 + 现场实验验证 |
| **[15] Data‑Driven Prediction of Dynamic Interactions Between Robot Appendage and Granular Material** | 结合 **ST‑HOSVD** 降维、**Gaussian Process** 代理模型、**Reduced‑Order Particle Filter**，实现在线预测 | 只用离线仿真 + 稀疏实验数据即可得到 **与高保真仿真相当** 的预测；可超越纯仿真在长时域预测中的表现 | 对比高保真 DEM 仿真，显示 **数十倍** 计算加速 |
| **[24] Robust Optimal Task Planning to Maximize Battery Life** | 提出 **McCormick Envelope** 线性化双线性约束，形成可实时求解的鲁棒任务规划 | 同时考虑 **参数不确定性** 与 **电池退化模型**，为 AMR 提供最小 SOC 约束的最优调度 | 仿真展示在多任务负载下显著延长电池循环寿命 |
| **[26] DoublyAware: Dual Planning and Policy Awareness for Temporal Difference Learning in Humanoid Locomotion** | 在 **TD‑MPC** 基础上显式分离 **Planning Uncertainty** 与 **Policy Uncertainty**，并分别使用 **Conformal Prediction** 与 **Group‑Relative Policy Constraint (GRPC)** 进行约束 | 量化不确定性后，可在高维接触空间中实现更高效、稳定的采样 | 在 **HumanoidBench** 上的 Unitree H1‑2（26‑DoF）仿真，展示样本效率提升与收敛加速 |

### 3. 多模态感知‑操控融合  

| 论文 | 任务 | 关键技术 | 主要发现 |
|------|------|----------|----------|
| **[5] Demonstrating Multi‑Suction Item Picking at Scale via Multi‑Modal Learning of Pick Success** | 大规模工业 **多吸盘抓取** | 融合 **RGB、Depth、语义分割** 三模态；使用 **多模态预训练 + 微调**；通过 **ablation** 探索模态重要性 | 多模态显著提升成功率；在仅保留部分模态的推理阶段仍保持鲁棒 |
| **[12] In‑Hand Object Pose Estimation via Visual‑Tactile Fusion** | 手中物体 6‑DoF 位姿估计 | **加权 ICP** 对 **RGB‑D 点云** 与 **视觉触觉传感器点云** 进行融合；自适应权重控制 | 在高遮挡场景下误差下降至 **7.5 mm / 16.7°**，比单纯视觉提升 20% |
| **[13] RationalVLA: A Rational Vision‑Language‑Action Model with Dual System** | 语言指令驱动的 **机械臂** 操作（包括不可执行指令） | **双系统**：高层 Vision‑Language 模块 + 低层动作策略；引入 **可学习潜在空间嵌入** 进行指令可行性推理 | 在 **RAMA** 基准上成功率提升 **14.5%**，并能拒绝不合理指令 |
| **[17] Vib2Move: In‑Hand Object Reconfiguration via Fingertip Micro‑Vibrations** | 同手掌内平面物体 **微调定位** | 通过 **微振动** 改变指尖摩擦系数；建立 **对称双接触滑动模型**；规划 **振动 + 手指轨迹** 联合动作 | 实验误差 < **6 mm**，展示振动可在无需额外传感器的情况下实现高精度重构 |
| **[18] GENMANIP: LLM‑driven Simulation for Generalizable Instruction‑Following Manipulation** | 在 **桌面仿真** 环境中评估 **指令通用性** | LLM 自动生成 **任务导向场景图**，创建 **10k** 资产、**200** 人工校正场景的 **GenManip‑Bench**；对比 **模块化** 与 **端到端** 两类策略 | 模块化系统在多样化指令上更具泛化性；提供统一基准平台 |
| **[19] Eye, Robot: Learning to Look to Act with a BC‑RL Perception‑Action Loop** | 结合 **机械眼球** 与手臂的 **协同控制** | 先收集 **Tele‑op + 360°摄像** 数据 → **模拟** 任意视角；采用 **行为克隆 (BC)** 训练手臂，**RL** 训练眼球，以手臂成功率为奖励 | 在 5 种弧形工作空间任务中实现稳定的 **注视+跟踪**，显著提升大范围操作能力 |
| **[21] Gondola: Grounded Vision Language Planning for Generalizable Robotic Manipulation** | 多视角 **语言指令 → 目标分割 + 动作规划** | LLM 生成 **跨视角计划**，输出 **文本 + 目标分割掩码**；使用 **RLBench** 合成三类数据（机器人规划、指代表达、长时任务） | 在 **GemBench** 四级通用化基准上超越现有 LLM‑基方法，尤其在 **新颖放置** 与 **长时任务** 上表现突出 |

### 4. 自动驾驶、地图构建与端到端决策  

| 论文 | 贡献 | 创新点 | 评价 |
|------|------|--------|------|
| **[4] Using Language and Road Manuals to Inform Map Reconstruction for Autonomous Driving** | 把 **OSM** 元数据 + 设计手册宽度信息嵌入 **SMERF** 进行车道拓扑预测 | 轻量化 **Map‑Prior** 融合；在两个复杂交叉口数据集上提升 **车道与交通要素检测** | 展示了语言/结构化文档在地图感知中的实用性 |
| **[6] Towards more efficient quantitative safety validation of residual risk for assisted and automated driving** | 系统评估 **FOT**（现场运行测试） **Reduction Approaches**（RAs） 的可量化性、有效性与局限 | 构建 **ISO‑21448** 形式化模型；在 **AEB** 场景上给出基线 **Quantitative Safety Validation of Residual Risk (QSVRR)** | 发现当前所有 RA 均存在“缺口”，FOT 仍不可或缺，为安全验证标准化提供指路 |
| **[11] Grounded Vision‑Language Navigation for UAVs with Open‑Vocabulary Goal Understanding** | 如上已在视觉闭环章节说明；此处强调 **开放词汇** 与 **无需定位传感器** 的 UAV VLN 解决方案 | 使用 **LLM‑指令重写** + **VLM‑目标检索** 的两阶段框架 | 实验覆盖仿真与真实飞行，表明跨域的语言指令可直接驱动 UAV |
| **[20] Poutine: Vision‑Language‑Trajectory Pre‑Training and Reinforcement Learning Post‑Training Enable Robust End‑to‑End Autonomous Driving** | 将 **3B‑parameter VLM** 直接用于 **VLT（视觉‑语言‑轨迹）** 预训练，随后 **GRPO** 微调 | 通过 **自监督 next‑token 预测** 跨模态学习，省去手工 tokenizers；只用少量偏好标注完成 RL 微调 | 在 Waymo 长尾场景基准上 **RFS=7.99**，夺得 2025 年 Waymo 挑战冠军，证明了大模型即插即用的潜力 |
| **[21] Gondola**（同上） | 将 **LLM** 与 **多视角视觉** 融合，用 **分割掩码** 实现 **目标定位 + 计划**，为通用化操控提供框架 | 通过多视角与历史计划上下文实现 **视觉‑语言‑动作** 的闭环 | 在 **GemBench** 四级通用化评测中显著领先 |

### 5. 人机交互、信任与演示质量  

| 论文 | 研究对象 | 方法 | 关键结论 |
|------|----------|------|----------|
| **[8] Are We Generalizing from the Exception? An In‑the‑Wild Study on Group‑Sensitive Conversation Design in Human‑Agent Interactions** | 两种社会交互代理（Furhat 机器人、MetaHuman 虚拟形象）在博物馆的多人对话 | 采用 **混合检索 + 生成** CAI 后端；对比 **组感知** 与 **普通** 对话设计 | 组感知对满意度无显著提升，但揭示了多方交互中仅语言复数化不足以提升体验，需要 **多模态** 适配 |
| **[16] Modeling Trust Dynamics in Robot‑Assisted Delivery: Impact of Trust Repair Strategies** | 机器人配送任务中的 **人类信任** 动态 | 基于 **Input‑Output Hidden
