# 2025-06-03 · cs.RO · Part 1/1

> 论文数：32 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑03 cs.RO 研究动态报告  

**本文基于当天公开的 32 篇论文的标题与摘要，完整梳理各工作核心贡献、技术要点、实验场景及对机器人领域的潜在影响。为便于阅读，报告分为四大板块：**  
1) **热点方向概览** – 通过对题材的聚类，呈现当前机器人研究的主要技术脉络。  
2) **代表性工作与创新方法** – 逐篇概述每篇论文的关键创新点、所用模型/算法以及实验验证。  
3) **跨领域趋势与技术交叉** – 结合不同方向的共性，提炼出正在形成的研究趋势。  
4) **值得关注的未来方向** – 基于本轮成果，预测可能的热点演进路径。  

全文严格依据提供的摘要撰写，未出现的内容均未臆造。

---

## 1. 热点方向概览

| 方向 | 主要涉及的论文 | 关键技术/概念 |
|------|----------------|----------------|
| **多模态/新型传感与感知** | 1（SAVOR），3（Olfactory Inertial Odometry），16（PTET），25（PRBM），32（Tactile MNIST） | 视觉‑触觉/嗅觉协同、软电阻抗层析(EIT)＋Transformer、压缩空气驱动的方向可调活检、主动触觉感知基准 |
| **大语言模型（LLM）在机器人学习与规划中的渗透** | 5（AURA），19（Tru‑POMDP），27（ViLaIn‑TAMP），29（VLA 攻击） | LLM 生成强化学习 curriculum、LLM‑驱动的 belief 生成、语言‑视觉‑规划闭环、LLM 安全性评估 |
| **实时多机器人协同调度** | 2（Dubins‑based mission planning），8（Hybrid social navigation），11（HORUS MR 界面），14（DRL‑guided ALNS for PRP），17（高速度四足导航），18（AGV 追逐‑逃逸），26（EDEN），28（多UAV‑tethered net） | Dubins 路径耦合任务‑路径、层次式全局‑局部 DRL、混合现实可视化指挥、深度强化学习自适应破坏‑修复、层次式足端规划、异步多阶段对抗学习、格细胞空间编码、基于 MBD 的多体仿真 |
| **机器人操作（抓取/工具使用）与几何/概率控制** | 4（Grasp2Grasp），10（RodriNet），15（Geometric Visual Servo），30（Robustness‑aware Tool Selection），31（Trimmed Helicoid Soft‑Rigid），25（PRBM） | Schrödinger Bridge 传输、Rodrigues 前向运动学算子、Wasserstein 距离视觉伺服、能量稳健指标、软刚混合结构、气动方向控制 |
| **自动驾驶感知、融合与安全评估** | 6（HiLO），13（Road‑hazard stochastic model），22（功能评估 SN），23（Localization performance via Subjective Logic） | Transformer 高层对象融合、道路危险概率模型、主观网络 (Subjective Networks) 统一功能评估、基于主观逻辑的多源定位在线评估 |
| **机器人在特殊任务/交互场景中的应用** | 7（导航标识理解），12（Sight Guide），9（艺术装置），20（Articulated dump‑truck state estimation） | VLM + 语言解析的标识理解、可穿戴视觉辅助系统、AI‑艺术交互生态、QZSS CLAS + RTK 多天线状态估计 |

> **总体观察**  
- **感知多样化**：从传统视觉、深度传感转向嗅觉、软电阻抗触觉、气动感知等“非视觉”通道，以实现更鲁棒的人机交互与任务执行。  
- **LLM 融合深化**：LLM 已不再局限于自然语言交互，而被用于 curriculum 生成、belief 构造、任务规划乃至安全评估，呈现“一体化 AI‑机器人”趋势。  
- **实时协同与可解释可视化**：多 UAV/多机器人系统在路径耦合、任务重分配、混合现实指挥等层面实现毫秒级响应；同时通过可视化接口（HORUS）或基于主观网络的功能解析提升人机协同透明度。  
- **几何/概率控制方法的兴起**：Optimal Transport、Schrödinger Bridge、Rodrigues 前向运动学等数学工具正被系统化用于抓取迁移、视觉伺服、工具鲁棒性等细分任务。  
- **安全与可靠性评估体系化**：主观逻辑、功能网络以及基于概率的道路危害模型表明，机器人系统安全评估正从“单点检测”向“系统级、可解释的整体评估”演进。

---

## 2. 代表性工作与创新方法（逐篇解读）

### 2.1 机器人感知与交互  

| 编号 | 工作名称 | 任务场景 | 核心创新 | 关键模型/算法 | 实验验证 |
|------|----------|----------|----------|----------------|----------|
| **1** | **SAVOR** – Skill Affordance Learning from Visuo‑Haptic Perception for Robot‑Assisted Bite Acquisition | 机器人喂食的单口/多口餐食抓取与送入口 | 将 **工具 affordance**（餐具功能）与 **食物 affordance**（软硬、湿度、黏度）统一为 **skill affordance**，实现动态选择抓取技能（穿刺、舀取等） | - 离线校准获得工具 affordance <br> - 视觉‑语言模型提供食物属性的常识推理<br> - **SAVOR‑Net** 实时多模态（视觉+触觉）感知并在线细化食物 affordance <br> - 端到端实时 skill affordance 预测 | 在 20 种单品与 10 套真实餐食上，成功率提升 13%（相对 SOTA 类别方法） |
| **3** | **Olfactory Inertial Odometry (OIO)** | 使用气味定位的机器人导航（如农业喷药、食品质量监测） | 把 **惯性运动学** 与 **高速采样的嗅觉传感** 结合，提出 **OIO** 框架，将 **SLAM/VIO** 的概念外推到 **气味** 领域 | - 基于惯性测量单元（IMU）进行位姿预估<br> - 快速采样嗅觉传感器提供气味浓度梯度<br> - 三种气味定位算法在 5‑DoF 机械臂上实现“嗅觉里程计” | 在真实气味追踪实验中成功完成定位任务，提供后续研究的基准框架 |
| **16** | **PTET** – Pre‑trained Transformer for EIT‑based Tactile Reconstruction | 大面积柔性触觉（机器人手掌、软体机器人） | **自监督预训练** 在海量模拟 EIT 数据上完成，随后 **少量真实数据微调**，显著缩减标注需求 | - Transformer 结构对电阻网络的时空特征建模 <br> - 只需 2,500 条模拟样本（vs. 450k）<br> - 通过微调跨越模拟‑真实差距 | 在重建精度上提升 43.57%，且样本需求下降 99.44%；适用于抓取、适应性操作等场景 |
| **25** | **PRBM** – Pneumatic Rotatable Biopsy Mechanism | 内腔器官活检（胃肠、气管） | 通过 **层级气流控制** 实现活检针在 **360°** 均匀分布的 **六向** 采样，无需扭转导管，解决摩擦滞后 | - 气动弯曲驱动实现笛卡尔路径部署<br> - 两级气流：低流量调节方向，高流量触发针弹出<br> - 正压 0.3 MPa 即可达六向采样 | 在仿真与实体模型的多次重复实验中，保持 6 方向均匀、刺入力可控，展示在复杂腔道中的潜在临床价值 |
| **32** | **Tactile MNIST** – Benchmark for Active Tactile Perception | 主动触觉感知（定位、分类、体积估计） | 首个 **Gymnasium‑compatible** 触觉主动感知基准，提供 13,500 个合成 3D MNIST 模型和 153,600 条真实触觉样本，并用 **CycleGAN** 实现逼真仿真 | - 标准化任务接口（定位、分类、体积）<br> - 支持不同触觉传感器（视觉‑触觉、EIT 等）<br> - 开源数据与评测协议 | 在多个基准上，展示不同主动感知策略的性能差异，为社区提供统一评估平台 |

### 2.2 大语言模型驱动的学习与规划  

| 编号 | 工作名称 | 任务场景 | 核心创新 | 关键模型/算法 | 实验验证 |
|------|----------|----------|----------|----------------|----------|
| **5** | **AURA** – Autonomous Upskilling with Retrieval‑Augmented Agents | 强化学习 curriculum 自动生成（机器人 locomotion、manipulation） | 完全 **LLM‑驱动** 的 curriculum 编写管线：用户 Prompt → **YAML workflow**（reward、随机化、配置） → **schema validation**（防止 GPU 浪费） → **检索增强**（向量数据库）实现循环改进 | - 多个专用 LLM 负责不同阶段设计 <br> - 检索库存储历史训练结果，用作“经验回放”<br> - 端到端从自然语言到训练完成的策略 | 在 Humanoid locomotion 与 Manipulation 基准上，成功率、收敛速度均显著优于仅 LLM‑生成的基线，且零样本即能部署到真实 humanoid |
| **19** | **Tru‑POMDP** – Task Planning Under Uncertainty via Tree of Hypotheses and Open‑Ended POMDPs | 家居服务机器人（模糊指令、隐藏物体、开放词表） | 将 **LLM 生成的高质量粒子 belief**（Tree of Hypotheses, TOH）与 **形式化 POMDP** 结合，实现 **开放式不确定性** 的系统化规划 | - LLM 按层次查询构建假设树，生成可能的世界状态与人类意图 <br> - Open‑ended POMDP 通过贝叶斯更新在假设空间内进行计划 <br> - 兼容任意任务图、目标词库 | 在多厨房环境的对象重排任务中，成功率显著高于 LLM‑Only 及 LLM‑Tree‑Search 基线，且规划时间更短，展示对歧义/遮挡的鲁棒性 |
| **27** | **ViLaIn‑TAMP** – Grounded Vision‑Language Interpreter for Integrated Task and Motion Planning | 厨房烹饪操作（多模态指令 → 机械臂动作） | **三段式** 结构：VLM 解释 → Symbolic/Geometric TAMP 求解 → **纠错规划 (CP)** 将失败信息回馈给解释器，形成闭环 | - 视觉‑语言解释器 (ViLaIn) 将图像+文字映射为 PDDL‑style 任务描述 <br> - 模块化 TAMP 负责轨迹搜索与碰撞检测 <br> - CP 通过结构化约束修正解释器输出 | 在真实厨房场景中，整体成功率比“VLM‑as‑Planner”提升 18%，加入 CP 后再提升 32% |
| **29** | **Adversarial Attacks on Robotic Vision‑Language Action Models** | VLA 控制机器人（大模型端到端）安全性 | 将 **LLM 越狱攻击** 迁移到 VLA 系统，**一次性文本攻击**即可在整个 rollout 中保持对动作空间的完全控制 | - 通过特制的恶意 Prompt 让 VLA 在推理阶段产生错误的动作分布 <br> - 评估攻击持久性、对不同模型的通用性 | 实验显示，在多个主流 VLA（如 CLIP‑based、GPT‑4‑control）上均可实现全动作空间可达，提出机器人安全新隐患 |

### 2.3 多机器人协同与实时调度  

| 编号 | 工作名称 | 任务场景 | 核心创新 | 关键模型/算法 | 实验验证 |
|------|----------|----------|----------|----------------|----------|
| **2** | **Dynamic real‑time multi‑UAV cooperative mission planning** | 多 UAV 任务分配与路径规划（灾难响应、物流） | **Dubins 路径** 同时桥接 **task assignment 与 path planning**，实现耦合统一；大量加速技巧（任务聚类、距离代价函数、低迭代分配）实现 **毫秒级** 规划 | - 分布式编队结构 <br> - 任务簇预处理 + 直接距离代价 <br> - 基于 Dubins 曲线的几何约束 | 在大规模仿真中，路径长度仅牺牲 9.57% 而规划时间提升 4‑5 数量级（≈0.0003 s） |
| **8** | **Hybrid Approach to Indoor Social Navigation** | 大楼级室内导航，需避让自由移动
