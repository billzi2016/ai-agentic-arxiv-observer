# 2026-03-13 · cs.RO · Part 1/1

> 论文数：42 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑13 机器人学（cs.RO）研究动态报告**  
（共 42 篇论文，覆盖视觉‑语言‑动作（VLA）模型、规划与控制、多人协作、感知融合、能耗及安全等前沿方向）

---

## 1. 本日热点研究方向概览  

| 方向 | 关键技术 / 代表模型 | 主要研究动机 | 近期突破点（本日论文） |
|------|-------------------|--------------|------------------------|
| **结构化世界模型 & 稀疏预测** | StructVLA、AnchorVLA4D、TacVLA | 传统 VLA 采用密集视觉滚动（dense rollout）导致长时程漂移；稀疏、物理可解释的中间表征有望提供更可靠的运动指导。 | *StructVLA* 通过“结构化帧”把运动学转折点显式化；*AnchorVLA4D* 用锚点图像保持空间记忆；*TacVLA* 用接触感知门控实现稀疏触觉融合。 |
| **记忆与因果时序推理** | RoboStream、ReMem‑VLA、DecoVLN、RoboStream | 现有 VLA 将每一步视为独立的感知‑动作映射，缺乏对历史信息的持久追踪，导致遮挡与前提违背。 | *RoboStream* 用 ST‑Fusion Token 和因果时序图实现“永久几何锚点”；*ReMem‑VLA* 引入帧级/块级循环记忆查询，显著提升长时序任务成功率。 |
| **多模态感知融合（视觉‑语言‑触觉‑声学）** | TacVLA、AnchorVLA4D、Sonar‑MASt3R、Panoramic Multimodal Occupancy | 单一视觉信息在遮挡、细粒度操作或浑浊环境下失效；通过新模态或巧妙门控可缓解信息缺口。 | *TacVLA* 用触觉门控激活；*Sonar‑MASt3R* 将实时声纳与光学特征稠密配对，实现浊水中 3D 重建。 |
| **安全、对抗与鲁棒性** | Altered Thoughts, Altered Actions、FA‑MAPF、FECBF、主动防御框架 | 机器人在开放环境中会遭遇未建模冲突、网络攻击或误导性语言计划，需要系统性安全评估与防御。 | *CoT‑VLA* 攻击实验揭示实体名保持是关键薄弱环节；*FA‑MAPF* 把学习到的人流模式注入 MAPF，冲突率降低 55%；*FECBF* 通过兼容性约束提升 CBF‑QP 的可解性；*主动防御* 设计了基于异常得分的输入‑无关控制衰减。 |
| **跨域与零‑shot迁移** | FLUX、Diffusion‑RL Fine‑Tuning、GoalSwarm、Cross‑Embodiment Navigation | 训练数据分布与真实部署往往有显著差距，如何在不重新标注的情况下实现跨机器人、跨场景迁移是热点。 | *FLUX* 通过流模型一次性前向完成规划，实现 0‑shot 在轮式、四足、类人平台的迁移；*Diffusion‑RL* 用 GRPO 细调后在未见场景提升 6% SR；*GoalSwarm* 采用零‑shot SAM3 检测实现多 UAV 语义协同。 |
| **能源与动力学感知** | Motion‑Specific Battery Health、Hybrid‑Energy RL、Learning Energy‑Efficient Air‑Ground Actuation | 机载能源往往被简化为“总能量”，忽略动态电流、功率峰值对寿命的不同影响。 | *Battery Health* 通过高保真电流测量+电化学模型链接飞行动作与退化模式；*Hybrid‑Energy RL* 直接将真实功率计入奖励，显著降低混合机器人爬坡能耗。 |
| **高级装配与技能图** | Skill Graph Representations、Autonomous Integration of Robotic Assembly | 传统装配流水线需要人工手动编排技能、重建环境模型，缺乏自适应与自我改进能力。 | *Skill Graph* 把动词‑名词语义映射到可执行策略，实现自动任务集成与闭环改进。 |

> **整体趋势**：从“视觉‑语言‑动作”向**结构化、稀疏、记忆化、跨模态**的统一框架迁移；安全/对抗评估从实验室走向系统化；**零‑shot/跨机器人迁移**成为新标配；能源与电池健康被提升为规划层面的约束。

---

## 2. 代表性工作深度解读  

### 2.1 结构化世界模型与稀疏视觉规划  
| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|------|----------|----------|-----------|
| **[1]** | **Beyond Dense Futures: World Models as Structured Planners for Robotic Manipulation** | 将生成式世界模型转化为显式结构化规划器（StructVLA），用稀疏的 **结构化帧**（gripper‑transition、转折点）代替密集图像滚动。 | 两阶段训练：① 预测稀疏结构帧；② 将结构化前瞻映射至低层动作。统一离散 token 词表；结构帧来源于内在运动学线索。 | SimplerEnv‑WidowX 成功率 75.0%，LIBERO 94.8%；真实机器人完成基本 pick‑and‑place 与长时程任务，展示出强鲁棒性与迁移能力。 |
| **[10]** | **AnchorVLA4D** | 引入 **anchor image**（任务起始场景）+轻量空间编码器，实现视觉‑语言‑动作的 **空间‑时间记忆**，无需深度或点云。 | 基于 **Qwen2.5‑VL** 骨干+扩散动作头；anchor 与当前帧共同进入空间编码器，暴露几何关系。 | 在 Simpler WidowX 基准提升 13.6% 成功率；真实实验平均 80% 成功率。 |
| **[6]** | **TacVLA: Contact‑Aware Tactile Fusion for Robust Vision‑Language‑Action Manipulation** | 通过 **contact‑aware gating** 在检测到接触时激活触觉 token，实现视觉‑语言‑触觉的自适应融合。 | 触觉门控避免无关噪声；多模态 token 一起进入 Transformer，强化跨模态对齐。 | 约束锁定拆解任务成功率提升 20%，盒中抓取提升 60%，视觉遮挡场景提升 2.1×。 |

### 2.2 记忆、因果与长期推理  
| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|------|----------|----------|-----------|
| **[21]** | **RoboStream** | 第一次 **训练‑无记忆** 方案实现 **几何锚定** 与 **因果时序图**，显式记录动作导致的状态转移。 | **STF‑Token** 将视觉证据绑定 3D 几何属性；**CSTG** 保存因果链；无需额外微调即生效。 | 长时程 RLBench 成功率 90.5%（比基线 11.1% 高出近 8 倍），真实块堆叠任务 44.4%（同上）。 |
| **[23]** | **ReMem‑VLA** | 双层循环记忆查询（帧级短期，块级长期）让 VLA 能在 **Markov 之外** 维持上下文。 | 两套可学习 query 与 **过去观察预测** 辅助目标，保持记忆无额外推理开销。 | 在记忆依赖任务上显著超过 OpenVLA‑OFT 与 MemoryVLA，覆盖空间、序列、情景等多维度记忆。 |
| **[32]** | **DecoVLN** | 将 **记忆构建** 与 **错误纠正** 分离：先通过自适应优化挑选高质量历史帧，后对偏离轨迹进行纠正微调。 | 统一评分函数兼顾语义相关性、视觉多样性、时间覆盖；基于 **几何距离** 进行局部纠正。 | 在长指令 VLN 场景实现显著定位与路径改进，已在真实环境部署。 |

### 2.3 多模态感知（触觉、声学、全景）  
| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|------|----------|----------|-----------|
| **[39]** | **Sonar‑MASt3R** | 首个 **实时光声融合** 框架，能够在 **浊度 >12 NTU** 的水下环境实现稠密 3D 重建。 | 使用 **MASt3R** 提取光学稠密对应；声学几何提示消除深度/仰角歧义。 | 眼‑手配置实验验证在浊水中鲁棒性显著优于现有基线。 |
| **[31]** | **Panoramic Multimodal Semantic Occupancy Prediction for Quadruped Robots** | 构建首个 **全景 4 模态占用数据集**（PanoMMOcc），并提出 **VoxelHound** 框架以适配腿式机器人视角变化。 | **Vertical Jitter Compensation** 抵消俯仰/滚转导致的视角抖动；**MIPF** 融合视觉+深度+LiDAR 等多模态信息。 | 在真实四足平台上 mIoU 提升 4.16%，展示对复杂地形感知的提升。 |

### 2.4 安全、对抗与冲突规避  
| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|------|----------|----------|-----------|
| **[9]** | **Altered Thoughts, Altered Actions** | 首次系统化 **Chain‑of‑Thought（CoT）文本攻击**，证明 VLA 对 **实体名完整性** 极度敏感。 | 7 类文本破坏 → 3 层攻击者；量化对 40 项 LIBERO 任务的成功率下降。 | 结果显示对象名替换能导致高达 45 pp 下降，提示需要对内部 Reasoning Trace 加强校验。 |
| **[11]** | **Flow‑Aware Multi‑Agent Path Finding (FA‑MAPF)** | 将学习到的 **人流运动模式** 融入中心化 MAPF，显著降低与不可控体的冲突。 | 通过预测流场约束路径搜索；在真实人流轨迹地图上冲突率下降 55%。 | 兼顾任务效率，无牺牲整体完成时间。 |
| **[30]** | **Feasibility‑Enhanced Control Barrier Function (FECBF)** | 通过 **符号一致性约束** 解决多 UAV CBF‑QP 不可行问题，提高稠密环境下安全性。 | 分析内部兼容性，加入最坏情况估计与松弛变量；实验验证大幅降低 infeasibility。 |
| **[27]** | **From Passive Monitoring to Active Defence** | 将 **异常得分** 投射到控制层，主动衰减控制指令以防止 **隐蔽的 FDIA** 攻击。 | 新颖的 **actuation‑projected state predictor**（无测量）生成防御信号；提供概率性保证。 | 在 6‑DOF 平面操纵器仿真中显著降低攻击导致的末端偏差，且在无攻击时性能保持。 |

### 2.5 规划、控制与跨机器人迁移  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|------|----------|----------|-----------|
| **[4]** | **CarPLAN** | IL‑based 自动驾驶规划框架，加入 **Displacement‑Aware Predictive Encoding (DPE)** 与 **Context‑Adaptive Multi‑Expert Decoder (CMD)**。 | DPE 预测 AV 与周围元素的位移向量；CMD 利用 MoE 在每层 Transformer 动态选择专家。 | 在 nuPlan 与 Waymax 基准上实现 SOTA，尤其在 Test14‑Hard 场景表现鲁棒。 |
| **[17]** | **Beyond Imitation: RL Fine‑Tuning for Adaptive Diffusion Navigation** | 为 **diffusion‑based** 轨迹生成器提供 **GRPO**（Group Relative Policy Optimization）细调，省去价值网络。 | 冻结视觉编码器，仅更新高层解码器；利用多轨迹采样计算相对优势。 | 在 Isaac Sim PointGoal 未见场景 SR 52→58.7% ，SPL 0.49→0.54，且成功 0‑shot 到真实四足平台。 |
| **[24]** | **Efficient Real‑World Autonomous Racing via Attenuated Residual Policy Optimization** | 引入 **α‑RPO**：渐进衰减基准控制器，使残差策略最终独立运行，降低系统复杂度。 | 与 PPO 融合，动态调节基准权重；支持特权感知（基准控制可使用额外传感器）。 | 在 1:10 规模赛车上实现零‑shot 实车转移，超过所有基线。 |
| **[41]** | **PhyGile** | 在 **文本‑to‑动作** 生成中加入 **Physics‑Prefix**，直接输出机器人原生运动，避免二次 retarget。 | 262 维机器人姿态空间；前缀由物理约束生成；后续 GMT 控制器混合 MoE 与无标签微调。 | 实验显示可在真实 Humanoid（Unitree G1）上稳定追踪高动态全身动作，超越仅几何约束的前置方法。 |
| **[43]** | **GoalSwarm** (编号 19) | 多 UAV **零‑shot** 语义目标导航，使用 **SAM3** 零‑shot检测与 **Bayesian Value Map** 融合多视角置信度。 | 去中心化 2D 语义占据图 + UCB 前沿探索 + 成本‑
