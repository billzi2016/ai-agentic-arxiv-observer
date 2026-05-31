# 2026-05-25 · cs.RO · Part 1/1

> 论文数：30 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑25 cs.RO（机器人学）当日研究动态报告  

**报告概览**  
本日共收录 30 篇最新 arXiv 论文，涉及 **安全与鲁棒控制、从离线到在线的自适应学习、基础模型驱动的感知与决策、多机器人协同与探索、工业落地与数据质量** 五大热点方向。以下按照主题进行系统梳理，先给出每个方向的共性概述，再分别阐述每篇论文的核心贡献、方法要点、实验任务与实际应用价值，并在最后汇总值得关注的创新趋势。

---

## 1️⃣ 热点方向一：安全与鲁棒控制  

### 1.1 方向概述  
在真实机器人系统中，**安全约束（关节限位、碰撞避免、动力学可行性）** 与 **对未知扰动的鲁棒性** 是实现长时运行的必要前提。本日的 7 篇工作围绕 **形式化可达性分析、控制屏障函数、被动能量存储、风险感知规划以及高效的动力学模型** 进行创新，形成了以下共同点：  

| 共同点 | 具体体现 |
|--------|----------|
| **形式化可达性 + 可微分实现** | 通过 Taylor‑model 与 CROWN‑style 线性界传播实现 GPU 并行、可自动微分的可达集（Paper [1]）。 |
| **安全屏蔽层（Safety Filter）** | 将安全约束嵌入控制指令的最小修改框架（Paper [11]）。 |
| **能量/被动性保证** | 使用能量罐（energy tank）正则化保证机器人在受外力扰动时不产生非物理能量（Paper [15]）。 |
| **风险敏感预测** | 在指令层面对障碍的未来运动进行抽样并对风险尾部进行惩罚（Paper [28]）。 |
| **高维/真实硬件验证** | 通过 72 维系统、真实四旋翼、仿生水下机器人等平台验证实用性（Paper [1]、[5]、[19]）。 |

### 1.2 代表性工作详述  

| 编号 | 题目 | 核心贡献 | 方法要点 | 任务/实验平台 | 关键实验结果 |
|------|------|----------|----------|----------------|--------------|
| **[1]** | Parallel Differentiable Reachability for Learning and Planning with Certified Neural Dynamics and Controllers | 首个 **并行可微分可达性** 框架，兼容连续/离散时间、解析模型与 NN 动力学/控制器；提供 **可达性友好训练** 与 **基于可达性采样的 MPC** 两大应用。 | 结合 **Taylor‑model flowpipe** 与 **CROWN‑style 线性界传播**，保持仿射依赖，支持 JAX GPU 批处理与自动微分。 | 非抓取操控、四旋翼飞行（最高 72 维）以及硬件实验。 | 在线 MPC 能在 10‑30 ms 内生成指令，且可达集上界在有界噪声下始终保持安全。 |
| **[5]** | Path Following Control System of Line‑of‑Sight Guidance for Robotic Dolphin with Multi‑Link Mechanism in Underwater Simulator | 为 **多连杆仿生水下机器人** 设计 **视线（LoS）路径跟随** 控制器，并在水下仿真环境中完成参数调优与控制法比较。 | 基于仿真器的 **参数搜索 + 视线引导**，可在不同水动力模型下快速评估。 | 多连杆仿生潜水机器人（BAUV） | 在仿真中实现 0.2 m 位置误差，验证了仿真‑‑实机迁移的可行性。 |
| **[11]** | Safety‑Critical Whole‑Body Control for Humanoid Robots via Input‑to‑State Safe Control Barrier Functions | 引入 **ISSf‑CBF**（输入‑到‑状态安全控制障碍函数）形成 **层级安全控制**：① 任务层 KinWBC 产生参考指令；② ISSf‑CBF 进行最小修改保证 kinematic 安全；③ DynWBC 执行动态追踪。 | 将 **CBF 参数保守调节** 以实现对 **未知扰动**（模型误差、外部冲击）的鲁棒安全保证。 | 真实 humanoid（如 HRP‑4）在 **行走、遥操作、单腿站立** 场景下实验。 | 在外部推力扰动下安全裕度提升 30 %，所有安全约束均实时（≤1 ms）满足。 |
| **[15]** | Compliant Non‑Prehensile Pushing Manipulation | 将 **阻抗控制** 与 **非抓取推摆模型** 融合，并加入 **能量罐被动性滤波** 防止因外部交互导致的能量失控。 | 基于 **模型预测控制（MPC）** 优化机器人位置/速度设定点；能量罐在实际控制回路中实时调节功率流。 | 两套实验平台（桌面推摆机器人、移动臂机器人） | 在有人类交互的实验中保持 **被动**（无正功率输出），并在物体参数变化（质量、摩擦）下仍保持 ≤5 % 的轨迹误差。 |
| **[19]** | HoLoArm: Deformable Arms for Collision‑Tolerant Quadrotor Flight | 机械结构创新：**类龙翼可变形臂**，实现 **被动变形 + RL 控制** 的碰撞容错飞行。 | 采用 **强化学习**（离线 PPO + 在线微调）在仿真中学习恢复姿态；机械结构通过 3D 打印实现软硬混合。 | 真实四旋翼（最大 540 g 负载）在 **7.6 m/s** 碰撞实验 | 碰撞后 0.3‑0.6 s 恢复，保持飞行稳定；在极端冲击下仍能完成 hover。 |
| **[28]** | RCSP: Risk‑Sensitive Conjectural Scenario Planning for Safe Dynamic Robot Navigation | 提出 **RCSP**：在本地规划层加入 **短时障碍未来情景抽样** 与 **风险尾部惩罚**，用于预测 “近碰” 的风险。 | 维护轻量化的 **运动猜想 belief**，对每条候选指令进行 Monte‑Carlo 交互抽样后评估风险。 | MuJoCo 动态瓶颈任务、ROS2/Gazebo 动态导航基准、DynaBARN/Jackal 实车评估 | 在瓶颈任务中零碰撞完成目标，比单纯预测模型提升 15 % 的安全指标；在实际 Nav2 堆栈中显著降低近失误率。 |
| **[16]** | HumanFlow – Diffusion‑Driven MAV Navigation Among Humans via Tightly‑Coupled Motion Tracking, Forecasting, and Control | 虽主要聚焦人类运动建模，但通过**latent diffusion** 产生的 **鲁棒人类轨迹预测** 为 **MAV 社交导航** 提供安全控制依据。 | **Diffusion‑latent** 人体运动模型嵌入 **MPC** 流匹配控制回路。 | 仿真 MAV（多无人机）在人类轨迹上实验 | 在 90 % 的高遮挡场景下预测误差降低 20 %，导航冲突率下降至 <2 %。 |

### 1.3 小结与趋势  
- **可微分可达性** 正在脱离传统离线“过保守”工具，成为 **学习‐规划闭环** 的核心原语。  
- **层级安全过滤**（CBF/ISSf‑CBF）与 **被动能量调节** 正在实现 **对未知扰动的硬件层面保障**。  
- **风险敏感预测** 与 **人类运动感知** 正逐步结合，提升动态环境中的安全判定。  

---

## 2️⃣ 热点方向二：从离线到在线的自适应学习  

### 2.1 方向概述  
机器人在真实世界面对 **分布漂移（distribution shift）** 与 **稀缺在线数据** 时，传统离线学习往往失效。七篇工作围绕 **离线‑在线迁移、强化学习微调、推理时采样、噪声抑制** 等手段，展示了 **“先学后适应”** 的新范式。共性特征：

| 共同点 | 体现 |
|--------|------|
| **离线大规模预训练 → 在线微调** | EXPO‑FT（RL 微调 VLA），TapSampling（推理时采样），Soft RTC（动作块平滑），RepSAM（PEFT） |
| **分布漂移检测与自监督适应** | Paper [6]（离线‑在线模仿学习） |
| **低计算代价的在线学习** | Soft RTC、TapSampling 均在 **实时**（≤10 ms）完成推理增强。 |
| **使用判别器/能量函数提升鲁棒性** | Paper [6] 中的 **discriminator‑辅助** 训练；RepSAM 中的 **CKA‑guided rank 分配**。 |
| **真实硬件验证** | EXPO‑FT（真实机器人）、TapSampling（真实抓取）、Soft RTC（Kinetix 任务） |

### 2.2 代表性工作详述  

| 编号 | 题目 | 核心贡献 | 方法要点 | 任务/实验平台 | 关键实验结果 |
|------|------|----------|----------|---------------|--------------|
| **[6]** | How to Mitigate the Distribution Shift Problem in Robotics Control: A Robust and Adaptive Approach Based on Offline to Online Imitation Learning | 首个 **离线‑在线多阶段模仿学习框架**，在离线阶段使用 **补充演示 + 判别器** 扩展状态‑动作覆盖；在线阶段检测漂移并进行 **自监督在线模仿**。 | 离线阶段：判别器筛选 “可用” 补充示例；在线阶段：基于 **KL‑监测** 判断分布漂移并即时进行 **梯度更新**。 | MuJoCo 仿真中的四足、机械臂任务 | 与基线相比，在 30% 分布漂移情形下成功率提升 18%，学习时间缩短 40%。 |
| **[8]** | EXPO‑FT: Sample‑Efficient Reinforcement Learning Finetuning for Vision‑Language‑Action Models | 提出 **EXPO‑FT**：在已有 **Vision‑Language‑Action (VLA)** 预训练策略上进行 **高效 RL 微调**，实现极低的样本需求（≈20 min 在线数据）即达 **100% 成功率**。 | 使用 **离线预训练的 VLA** 作为初始化；在每个新任务上以 **安全策略约束** 的 RL 进行短时在线学习；采用 **经验回放 + 价值函数平滑** 降噪。 | 多任务操作（灯串布线、台球击球、花瓶插花） | 30/30 成功，平均在线采集 19.1 min，显著优于从零学习或纯 VLA 微调（成功率 ≤ 70%）。 |
| **[9]** | RepSAM: Bridging Foundation Models to Robotic Vision via Representation‑Guided Adaptation | 将 **Segment Anything Model (SAM)** 等基础视觉模型迁移到机器人视觉任务，提出 **CKA‑导向的层级参数分配** 与 **多模态融合模块**。 | 通过 **Centered Kernel Alignment (CKA)** 量化层间表征差距，按 **浅层‑深层差异** 分配 **稀疏 LoRA** 参数；多模态融合融合 RGB+深度+语言。 | 六大基准（包括透明物体、混乱场景） + 实际机械臂抓取 | 仅 4 h 训练（单 A100）即达 97.9% 全参数性能，参数量从 632 M 降至 4 M，机械臂成功率提升 12% 绝对值。 |
| **[10]** | Action‑Prior Denoising for Smooth Real‑Time Chunking | 解决 **实时块化控制** 中的动作不连续问题，引入 **软 RTC**：在训练时以 **部分去噪的噪声块** 替代全噪声，提高对已有块的平滑约束。 | 采用 **动作先验噪声注入 + 令牌级混合**；可调软窗口（short / medium）控制平滑强度。 | Kinetix 基准的 12 个大型动作序列 | 中等窗口下 **jerk** 降低 9.1%，求解率保持 0.809（接近硬 RTC 的 0.815），实时推理开销几乎不变。 |
| **[12]** | TapSampling: Inference‑Time Sampling with a Task‑Progress‑Understanding Verifier for Robotic Manipulation | 在 **推理阶段** 通过 **动作‑VAE** 生成多样化候选动作并利用 **任务进度预测验证器** 选取最有前景的动作，实现 **无需再次微调的性能提升**。 | 动作‑VAE 将初始动作映射至低维潜空间；从该潜空间采样多候选；训练一个 **基于序列进度的二分类 verifier** 进行筛选。 | 多种仿真及真实抓取任务（堆叠、插拔） | 在 3 种基线政策上平均提升 12% 成功率，且推理时间仅
