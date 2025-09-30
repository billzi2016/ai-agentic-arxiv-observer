# 2025-09-24 · cs.RO · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2025‑09‑24 机器人学（cs.RO）每日研究动态报告  
**共收录 45 篇最新论文（第 1/1 部分）**  
报告以主题聚合的方式展开，首先概括本日最热的研究方向，随后逐篇阐释各篇工作的核心贡献、技术要点、实验场景以及与同类工作的差异，最后给出值得关注的技术趋势与潜在研究机会。全文保持 **中文**，所有专有名词、模型名称、数据集、代码链接均保留原英文形式，严禁捏造信息。

---

### 一、热点方向概览（宏观趋势）

| 方向 | 关键技术 | 代表性论文 |
|------|----------|------------|
| **1. 大规模学习与生成模型（Diffusion / Transformer / LLM）** | In‑context imitation learning、Diffusion‑RL、Diffusion‑based impedance、类‑VLA 生成、LLM‑驱动数据增强 | RoboSSM、Diffusion‑Based Impedance Learning、Beyond Human Demonstrations、DynaFlow、GUIDE、AnchDrive、LLM Trainer、Generalist Robot Manipulation beyond Action Labeled Data |
| **2. 增强控制与安全验证** | Memory‑augmented potential fields、Certified local stabilization、$\psi$‑weighted CBF、Orbital + time‑synchronization、Hybrid safety verification | Memory‑Augmented Potential Field Theory、Formal Safety Verification and Refinement for Generative Motion Planners、Hybrid Safety Verification of Multi‑Agent Systems、Orbital Stabilization and Time Synchronization、Hybrid Safety Verification using $\psi$‑Weighted CBFs |
| **3. 高效感知、映射与语义理解** | 3D Queryable Scene Representation、CPU‑only TSDF、LiDAR 边缘追踪、开放词汇语义探索、视觉‑语言‑动作（VLA）结合 | 3D QSR、DB‑TSDF、Lidar‑based Tracking of Traffic Participants、Where Did I Leave My Glasses?、Boosting LiDAR‑Based Localization with Semantic Insight |
| **4. 轨迹规划、运动学与最优控制** | 安全椭圆走廊、连续 ESDF 优化、Bundle‑of‑Edges 采样、Orth‑TRP、C‑3TO | Trajectory Planning Using Safe Ellipsoidal Corridors、C‑3TO、BBoE、Trajectory Planning Using Safe Ellipsoidal Corridors (Orth‑TRP) |
| **5. 接触‑富操作与柔性抓取** | Impedance‑learned控制、拓扑切割、光学软体传感、双手触觉协作、HL‑IK 人体姿态先验 | Diffusion‑Based Impedance Learning、TopoCut、D3Grasp、MELEGROS、HL‑IK |
| **6. 多机器人协同、交互与人机协作** | 领袖‑RL、协同 MPC、Latent Activation Editing、共享控制、进度感知查询 (SPARQ) | An effective control of large systems of active particles、Learning‑Based Collaborative Control for Bi‑Manual Tactile‑Reactive Grasping、Latent Activation Editing、Robot Trajectron V2、Selective Progress‑Aware Querying for Human‑in‑the‑Loop RL |
| **7. 细分应用与跨学科** | 医疗电外科、智能机库、海洋污染源追踪、3D IC 布局规划 | Towards Autonomous Robotic Electrosurgery via Thermal Imaging、Techno‑Economic analysis for Smart Hangar inspection、Uncertainty‑Aware Active Source Tracking of Marine Pollution、Large Language Models for 3D IC Space Planning |
| **8. 方法论与综述** | 正式方法在机器人中的演进、形式化综合、概率验证 | Revisiting Formal Methods for Autonomous Robots: A Structured Survey |

---

### 二、代表性工作细分与深度解读

#### 1. 大规模学习与生成模型

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验任务/数据集 | 关键结果 |
|------|----------|----------|----------|------------------|----------|
| **[1] RoboSSM** | **Scalable In‑context Imitation Learning via State‑Space Models** | 首次将 **State‑Space Model (SSM)** **Longhorn** 替代 Transformer 用于 **In‑context Imitation Learning (ICIL)**，实现 **线性时间推理** 与 **长上下文外推** 能力。 | 长序列 Prompt 处理能力极强，线性复杂度；在 **LIBERO** 基准上超越所有 Transformer‑based ICIL。 | LIBERO（多任务机器人学习基准） | 在未见任务上保持高成功率，在长‑horizon 场景保持鲁棒性。 |
| **[4] Diffusion‑Based Impedance Learning** | 将 **Transformer‑based Diffusion Model** 与 **能量一致的阻抗控制** 融合，实现 **接触‑富操作** 的 **在线阻抗自适应**。 | 引入 **Zero‑Force Trajectories (sZFTs)** 作为目标轨迹；利用 **SLERP** 噪声调度保持四元数几何一致性；基于外部力的 **cross‑attention** 条件化。 | 实验使用 **Apple Vision Pro** 远程示教的 Parkour 与康复任务，约 1‑2 万条样本；在 **KUKA LBR iiwa** 上实现 100%  peg‑in‑hole 成功率。 |
| **[9] Beyond Human Demonstrations** | 通过 **Diffusion‑based RL** 生成高质量、低方差的长时程演示，用于 **Vision‑Language‑Action (VLA)** 训练。 | 采用 **Diffusion Policy Optimization**，利用去噪过程的隐式正则化生成平滑轨迹；在 **LIBERO** 130 任务上显著优于人演示与传统 Gaussian RL。 | 训练 VLA 仅使用合成轨迹，取得 **81.9%** 成功率，超出人演示 **+5.3%**，超出 Gaussian RL **+12.6%**。 |
| **[10] DynaFlow** | 将 **可微分仿真器** 嵌入 **Flow Matching** 框架，直接从 **仅状态示教** 推断 **可执行动作**。 | 端到端可微分，训练时不需要动作标签；在 **Go1 四足机器人** 上实现从 **关键帧 (kinematic)** 到 **动态可执行** 动作的迁移。 | Open‑loop 长时程运动、风格化动作 | 成功在真实硬件上复制多种步态，证明了“从姿态到动力学”的跨域能力。 |
| **[14] GUIDE** | **Diffusion‑based** 探索框架，加入 **全局图推理**（global graph inference）与 **区域评估**，显著提升室内探索效率。 | 通过 **region‑level evaluation** 对未观测空间进行可靠预测；使用 **少步数的 diffusion** 生成行动序列。 | 仿真与真实环境中的室内探索 | 覆盖速度提升 **18.3%**，冗余运动下降 **34.9%**。 |
| **[29] AnchDrive** | **Hybrid Trajectory Anchors**‑驱动的 **Diffusion Policy**，在 **端到端驾驶** 中解决 **高计算成本** 问题。 | Anchor 来自 **静态先验词表** 与 **实时 Transformer 解码的动态轨迹**；Diffusion 只学习 **轨迹偏移**，显著加速生成。 | NAVSIM 自动驾驶基准 | 达到最新 SOTA，展示了 **anchor‑bootstrapped diffusion** 在真实驾驶场景的可行性。 |
| **[20] LLM Trainer** | 利用 **LLM** 的世界知识将 **单条人演示** 扩增为 **大规模机器人数据集**（自动示教），实现 **全自动数据生成** 管线。 | 两阶段：① **离线关键帧标注**（提取关键帧、对象、姿态‑对象关系）；② **在线关键姿势重定向**（根据新场景进行关键帧变形）。采用 **Thompson Sampling** 优化标注策略，显著提升成功率。 | Franka Emika Panda 实验 | 在真实机器人上完成自动化数据收集，展示了 **LLM‑驱动示教扩增** 的实用性。 |
| **[16] Generalist Robot Manipulation beyond Action Labeled Data** | 通过 **无标签视频**（人类或机器人）提取 **3D 动力学特征**，实现 **开放词汇** 的通用操作学习。 | 1）使用 **密集 3D 点云** 捕获手/夹爪位姿；2）提出 **3D Dynamics Predictor** 进行自监督学习；3）在少量标记数据上微调为 **动作预测器**。 | 多任务仿真与实物实验 | 在没有动作标注的情况下仍能学习新任务，验证了 **无标签视频→动作学习** 的可行性。 |
| **[31] Parse‑Augment‑Distill (PAD)** | 将 **单段人类演示视频** 解析为 **关键点‑动作轨迹**，通过 **双臂任务‑与‑动作规划** 扩增至大规模，然后 **蒸馏** 成关键点条件策略。 | 完全不依赖模拟器，仅用 **几何关键点 + 任务规划** 进行数据增广；对 **双臂** 任务实现 **一次性学习**；在 **6 项真实双臂任务** 中显著优于基于图像的强化学习。 | 真实机器人实验（倒酒、清理垃圾、打开容器等） | 通过 **关键点‑驱动的增广 + 蒸馏** 达到 **单示教即单次成功** 的水平。 |
| **[32] mindmap** | 在 **3D Diffusion Policy** 中加入 **空间记忆（Spatial Memory）**，通过 **语义 3D 重建** 形成全局记忆图，实现 **视野外目标追踪**。 | 通过 **深度特征图的记忆层** 保存已见对象的空间布局；在需要 “先看到再操作” 的任务中显著提升成功率。 | 仿真中的 “记忆需求型” 任务 | 对比无记忆基线，完成率提升约 **30%**，证明 **空间记忆** 对长期任务的重要性。 |

**共性总结**  
- **Diffusion** 成为跨任务、跨模态生成的核心工具（[4], [9], [14], [29], [32]）。  
- **大模型 (LLM / Vision‑Language)** 被用于 **数据增广**（[20], [16]）与 **语义推理**（[11], [37]）。  
- **可微分仿真**（[10]）与 **状态‑空间模型**（[1]）提供了 **长时程、长提示** 的计算可扩展性。  
- **少样本/零样本** 场景普遍出现：从 **Few‑shot ICIL** 到 **Zero‑shot VLN**（[37]）均展示了 **模型对少量演示的强外推能力**。

#### 2. 增强控制与安全验证

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 实验/评估 | 关键发现 |
|------|----------|----------|----------|------------|----------|
| **[2] Memory‑Augmented Potential Field Theory** | 引入 **历史记忆** 进 **Stochastic Optimal Control**，构建 **Memory‑augmented Potential Fields**，提升在 **非凸** 环境中的逃逸与收敛能力。 | 将 **历史轨迹** 编码为 **潜在场**，在 **MPPI** 中实时更新，实现 **经验驱动的自适应优化**。 | 在复杂非凸障碍场景（机器人动力学）下对比传统 MPPI | 显著提升成功率，避免局部最优陷阱，计算开销仍保持高效。 |
| **[3] Formal Safety Verification and Refinement for Generative Motion Planners** | 提出 **GMP‑Reference 模仿 + 小型神经追踪控制器** 的安全验证框架，使 **
