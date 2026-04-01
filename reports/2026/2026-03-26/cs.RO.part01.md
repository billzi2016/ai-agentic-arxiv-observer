# 2026-03-26 · cs.RO · Part 1/1

> 论文数：39 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑26 cs.RO 每日研究动态报告**  
（共 39 篇论文，全部依据摘要原文撰写，未作任何捏造或推断）

---

## 1. 本日热点概览  

| 方向 | 涉及篇数 | 关键技术关键词 | 代表性论文 |
|------|----------|----------------|------------|
| **多机器人/多无人机协同与任务分配** | 5 (1, 9, 13, 18, 24) | 任务分配 + 路径规划、混合整数/粒子群、MAPF、LTL、数据因子化 | IMD‑TAPP、CTS‑PLL、SafeGuard ASF、UMBRELLA、F‑ACIL |
| **大规模交通信号与自驾车的强化学习** | 4 (2, 6, 21, 28) | Mixture‑of‑Experts RL、熵驱动采样、时间解耦扩散、速度条件化 | CROSS、R1Sim、Temporally Decoupled Diffusion Planning (TDDM)、Bench2Drive‑Speed |
| **Vision‑Language‑Action (VLA) 模型的安全、迁移与效率** | 9 (4, 7, 8, 19, 27, 32, 33, 34, 36) | 黑盒攻击、物理约束引导、热感知、离散扩散、能力向量、个性化、稀疏化、主动SLAM、神经自动机 | SABER、AirVLA、ThermoAct、MMaDA‑VLA、Fast‑dVLA、Drive My Way、ETA‑VLA、Massive Parallel Deep RL for Active SLAM、ENAP |
| **多模态感知与场景建模** | 5 (5, 25, 30, 35, 37) | 无线生物电子、雷达+NeRF、移动增材制造、跑步控制、零样本导航评估 | Wireless bioelectronic control、Accurate Surface and Reflectance Modelling from 3D Radar Data、Intelligent Navigation and Obstacle‑Aware Fabrication、Chasing Autonomy、Can Vision Foundation Models Navigate? |
| **基于贝叶斯/概率推理的机器人导航与规划** | 4 (14, 15, 16, 22) | 深度平滑、贝叶斯后验、意图‑驱动、光流生成 | BLENDS、Integrating Deep RL and Bayesian Inference for ObjectNav、IntentReact、LILAC |
| **系统化仿真/数据生成平台** | 4 (11, 23, 31, 40) | 最小能量控制、肌肉驱动模拟、可变形对象合成、因子化数据驱动 | Minimum‑Energy Control for Redundant Mobile Manipulators、MuscleMimic、SoftMimicGen、F‑ACIL（已列在因子化） |
| **机器人长期一致性与交互安全** | 3 (10, 18, 20) | 持续覆盖、内部状态一致性、AR 可视化阻抗 | Dissimilarity‑Based Persistent Coverage、System Design for Maintaining Internal State Consistency in Long‑Horizon Robotic Tabletop Games、Visualizing Impedance Control in Augmented Reality for Teleoperation |
| **强化学习＋世界模型的长期滚动** | 2 (29, 38) | RL‑后训练、策略‑引导的世界模型、MPPI 规划 | Persistent Robot World Models、Policy‑Guided World Model Planning for Language‑Conditioned Visual Navigation |
| **其他新兴议题** | 4 (12, 17, 23, 39) | 连接感知表示、时序约束、心理模型、AR 博物馆展览 | Connectivity‑Aware Representations for Constrained Motion Planning、UMBRELLA、Mentalistic Interface for Probing Folk‑Psychological Attribution、RHINO‑AR |

> **总体趋势**：  
> 1. **协同决策** 正在从单一的任务分配向 **任务序列‑路径‑约束统一求解**（如 IMD‑TAPP、CTS‑PLL）升级，并逐步引入 **不确定性推理**（UMBRELLA）和 **因子化数据**（F‑ACIL）以提升可扩展性。  
> 2. **VLA 系列模型** 继续扩展到 **跨模态（热、雷达）**、**跨平台（航空、移动制造）**，并在 **安全/鲁棒性**（SABER、ThermoAct）与 **计算效率**（Fast‑dVLA、ETA‑VLA）上展开大量工作。  
> 3. **贝叶斯/概率方法** 与 **深度学习** 的深度融合（BLENDS、IntentReact）成为提升 **感知‑规划一致性** 的重要手段。  
> 4. **仿真/数据生成** 正从 **刚体** 向 **软体、肌肉驱动**、**无线生物电子** 等更真实的物理层级迁移，以支撑更高保真度的学习。  
> 5. **实时评估与可解释性**（零样本导航评估、AR 可视化）以及 **个性化**（Drive My Way）正逐步进入系统设计的必选项。

---

## 2. 代表性工作深度解读  

### 2.1 多机器人协同任务分配与路径规划  
| 论文 | 核心贡献 | 方法亮点 | 实验/验证 |
|------|----------|----------|-----------|
| **IMD‑TAPP**（1） | 首次在 **障碍密集 3D 环境** 中把 **任务分配‑序列生成‑最小‑snap 轨迹** 三者端到端耦合。 | 1）将工作空间离散为 3D 导航图，利用图搜索得到机器人‑目标、目标‑目标代价。<br>2）将代价嵌入 **Injected Particle Swarm Optimization (IPSO)**，配合 **Multiple Linear Assignment** 同时搜索分配和序列。<br>3）基于 **迭代障碍验证** 的轨迹生成与再规划机制。 | MATLAB 大规模仿真；两机多目标案例实现 136 s 最小任务完成时间，始终满足安全距离。 |
| **CTS‑PLL**（9） | 为 **CTS‑MAPF**（任务序列+多机器人路径规划）提供 **随时可改进** 的层次框架。 | 1）**锁定代理检测/释放** 机制，实现局部完整规划后快速重规划。<br>2）基于 **Large Neighborhood Search** 的 anytime 细化，使解在密集环境下持续提升。 | 在稀疏/稠密基准上相较于现有方法成功率更高、解质量更好，且运行时仍具竞争力；真实机器人实验验证可行。 |
| **SafeGuard ASF**（13） | 将 **安全巡检** 任务完整化为 **感知‑推理‑动作** 的全链路系统。 | 1）多模态 RGB‑D 感知 + **ReAct** 代理推理框架。<br>2）在 Unitree G1 上训练 **PPO** 驾驶策略（舞蹈、速度控制），仅 80 k 次迭代收敛。<br>3）**ToolOrchestra** 行动框架实现结构化决策。 | 实验显示火/烟检测 mAP 94.2%，实时 127 ms；在仿真与真实工厂环境中完成自主巡检、入侵检测与障碍规避。 |
| **UMBRELLA**（18） | 首个在 **动态 LTL 任务** 中加入 **不确定性（Conformal Prediction）** 的多机器人协同框架。 | 1）基于 **Monte‑Carlo Tree Search** 的部分计划搜索。<br>2）利用 **CP‑度量** 引导搜索，加速不确定性感知的 roll‑out。<br>3）目标最小化 **CVaR**（条件风险价值）的平均 makespan。<br>4）在线重规划与部分同步机制。 | 大规模仿真＋硬件实验显示平均 makespan 方差下降 71%，整体时长降低 23%。 |
| **F‑ACIL**（24） | 从 **数据层面** 解决机器人通用模型的 **因子化与组合** 问题。 | 1）将数据分解为 **object / action / environment** 三大因子空间。<br>2）基于因子进行 **迭代收集** 与 **因子感知的迭代学习**，显著提升组合泛化。 | 实验在真实机器人平台上表现出 45%+ 的性能提升，且演示 5‑10× 更少的示例即可达到同等效果。 |

### 2.2 大规模交通 & 自动驾驶强化学习  
| 论文 | 核心贡献 | 方法亮点 | 实验/验证 |
|------|----------|----------|-----------|
| **CROSS**（2） | 引入 **Mixture‑of‑Experts (MoE)** 与 **Predictive Contrastive Clustering (PCC)**，实现 **大规模、通用的自适应交通信号控制**。 | 1）PCC 预测短期状态转移、做对比聚类提升模式表示。<br>2）Scenario‑Adaptive MoE 让共享策略结合多个专家，实现场景专化。 | 在 SUMO 中的合成/真实数据集上相较于最先进基线显著提升通用性与性能。 |
| **R1Sim**（6） | 将 **熵驱动采样** 融入 **token 化交通仿真**，实现 **RL‑style 探索**。 | 1）基于动作 token 熵的自适应采样，重点关注高不确定性但潜在价值大的动作。<br>2）使用 **Group Relative Policy Optimization (GRPO)** 与安全感知奖励。 | 在 Waymo Sim Agent 基准上达到与最先进方法相当的性能，展示了更平衡的探索‑利用。 |
| **Temporally Decoupled Diffusion Planning (TDDM)**（21） | 将 **轨迹噪声划分** 为 **近端高噪声、远端低噪声**，实现 **时间解耦的扩散规划**，提升长程安全与短程动态响应。 | 1）**Noise‑as‑Mask** 思想把近端信息“遮蔽”，强制模型用远端上下文恢复；<br>2）**TD‑AdaLN** 注入段落时间信息；<br>3）**不对称时序分类‑自由引导** 用弱噪声的远端先验引导近端生成。 | 在 nuPlan 基准 Test14‑hard 子集上取得或超越 SOTA，特别在复杂交叉口表现突出。 |
| **Bench2Drive‑Speed**（28） | 构建 **速度‑条件化** 自动驾驶基准，提供 **Speed‑Adherence** 与 **Overtake** 两项新指标。 | 1）使用 **目标速度 + 超车/跟随指令** 作为额外输入。<br>2）两种数据生成方式：① 采集严格遵守速度的专家示例（成本高），② 将普通驾驶数据的未来速度视为目标进行再标注。 | 实验表明经重新标注的普通数据即可实现与专家数据相当的速度跟随效果；超车指令仍难以在交互场景下完美实现。 |

### 2.3 Vision‑Language‑Action（VLA）模型的安全、迁移与高效推理  
| 论文 | 核心贡献 | 方法亮点 | 实验/验证 |
|------|----------|----------|-----------|
| **SABER**（4） | 首个 **黑盒、代理式** 的 **指令扰动攻击** 框架，量化 VLA 对文本微扰的脆弱性。 | 1）基于 **GRPO‑trained ReAct** 攻击者，使用字符、Token、Prompt 三层工具在编辑预算内生成最小扰动。<br>2）针对任务失败、执行冗长、约束违背三类行为生成攻击。 | 在 LIBERO 基准六大 VLA 模型上使任务成功率下降 20.6%，动作序列长度增加 55%，约束违背提升 33%；相比 GPT‑based 基线编辑次数、字符数均显著减少。 |
| **AirVLA**（7） | 探索 **固定基座 VLA** 向 **航空平台** 的迁移，提出 **Payload‑Aware Guidance** 以及 **Gaussian Splatting** 合成导航数据。 | 1）在采样过程注入 **payload 约束**（物理约束）；<br>2）使用 **Gaussian Splatting** 合成大规模导航数据以弥补真实样本不足。 | 460 次真实实验显示：合成数据使导航成功率从 81% 提升至 100%；Payload‑Aware Guidance 将空中抓取成功率从 23% 提升至 50%；长程组合任务整体成功率 62%。 |
| **ThermoAct**（8） | 将 **热成像** 融入 VLA，形成 **Thermal‑Aware** 的感知‑规划闭环。 | 1）使用 **Vision‑Language Model** 作高层规划，分解指令为子任务。<br>2）在子任务执行阶段加入 **热信息**（温度图）以感知物理属性、预防安全风险。 | 实际任务实验表明在包含热信息的系统对比仅视觉系统在任务成功率与安全性上有显著提升。 |
| **MMaDA‑VLA**（19） | 首个 **离散扩散** VLA，统一 **多模态理解** 与 **动作生成** 于单一框架，摆脱传统层级/自回归结构。 | 1）将语言、图像、连续控制统一映射到 **离散 token** 空间。<br>2）单背骨网络进行 **masked token denoising**，同步生成 **未来视觉观测** 与 **动作块**。<br>3）迭代去噪实现全局、顺序‑无关的细化，提升长程一致性。 | 在 LIBERO 上 98.0% 平均成功率，在 CALVIN
