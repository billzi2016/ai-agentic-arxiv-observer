# 2026-02-17 · cs.RO · Part 1/1

> 论文数：31 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑17 cs.RO 研究动态报告  

**数据来源**：当日 arXiv 收录的 31 篇机器人（Robotics cs.RO）论文的标题与摘要。  
**撰写原则**  
- 完全基于论文摘要，无任何推断或杜撰。  
- 所有模型、数据集、算法名称均保持原英文写法。  
- 对每篇工作都阐明 **核心贡献**、**技术要点**、**应用场景** 与 **实验验证**。  
- 对出现多篇论文的同一研究方向先给出共性概述，再逐篇列出差异与亮点。  
- 结构化呈现：**热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势**，并配以简明科普解释，帮助非专业读者快速把握技术意义。  

---

## 一、热点方向概览  

| 序号 | 热点方向 | 代表性论文（摘要关键词） |
|------|----------|---------------------------|
| 1 | **医用机器人/微创检查** | OSCAR（胶囊肠镜） |
| 2 | **模仿学习与可行性评估** | FABCO（从观察学习） |
| 3 | **概率状态估计与预测** | Bayesian 预测技术比较、磁驱动 NMPC、Kalman‑PF 组合 |
| 4 | **Vision‑Language‑Action（VLA）与大模型** | ActionCodec、One Agent to Guide Them All、Selective Perception、VLM‑DEWM、DreamZero |
| 5 | **软硬件协同自适应控制** | Lyapunov‑PI 控制、CASF、Ultrasonic Lubrication、Hybrid F’/ROS2、Hybrid MPC+PINN、ODYN QP 求解器 |
| 6 | **多机器人系统与终身学习** | LSMART、LSMART、跨形态知识转移、跨平台 UAV 着陆、自动赛车轨迹优化 |
| 7 | **人机协作与社会机器人** | 人体肌肉疲劳估计、机器人助餐、伦理可解释性、意图分类 |
| 8 | **高自由度、仿真‑到‑实物的机器人运动学习** | MeshMimic、Perceptive Humanoid Parkour、Dex4D、World Action Models、Humanoid Memory (HIMM) |
| 9 | **安全/不确定性感知规划** | 类别不确定性传播、ScenicRules、DEWM、约束流 (CASF) |
| 10 | **专用任务的控制与优化** |  轨道吊装自动装配、卫星姿态控制、磁驱动手术、UAV 海面着陆 |

> **科普注释**：  
> - **医用胶囊机器人**：类似“可吞服的摄像机”，通过内部驱动自行在肠道爬行，传统手动推进的肠镜会出现绞线、疼痛等问题。  
> - **VLA**：把“看（Vision）—说（Language）—做（Action）”三者放进同一个大模型，像人类看图说话再动作的全链路系统。  
> - **非线性模型预测控制（NMPC）**：在每个控制周期里，根据系统动力学预测未来若干秒的状态，求解最佳控制指令，常用于高精度/高安全要求的机器人。

---

## 二、代表性工作细分

### 1. 医用胶囊机器人  
**[1] OSCAR**  
- **灵感来源**：寄生蜂的产卵器（ovipositor）运动。  
- **机制**：弹簧驱动的凸轮系统让 12 条环向滑块产生相位错位的伸缩运动，形成 **摩擦各向异性**（前进相对短、后退相对长），在组织表面产生净向前推力。  
- **理论模型**：基于 Kelvin‑Voigt 粘弹性模型，解释 **stick–slip** 交互并将 **相位不对称** 与 **平均推力** 关联。  
- **实验**：猪肠 ex‑vivo 测得稳态牵引力约 0.85 N，速度 3.08 mm/s，满足临床 cecal intubation 时间要求。  
- **意义**：提供可预测、线性可伸缩的推力模型，为低负载、可控的自推进胶囊肠镜奠定物理基础。

### 2. 模仿学习与可行性反馈  
**[2] FABCO (Feasibility‑Aware Behavior Cloning from Observation)**  
- **问题**：仅观测演示缺乏机器人自身动作信息，且演示轨迹往往在机器人动力学约束下 **不可行**。  
- **解决方案**：  
  1. 使用 **机器人动力学模型**（从机器人执行数据学习）对每帧演示进行 **可行性评估**。  
  2. 将评估结果作为 **多模态（视觉+触觉）反馈** 返给演示者，帮助其在现场调整动作。  
  3. 在行为克隆时 **加权** 不可行样本，提升学习得到的策略在真实机器人上的稳定性。  
- **实验**：15 位参与者完成两项任务，FABCO 相比无可行性反馈的基线 **提升 3.2 倍** 的学习效果。  

### 3. 贝叶斯预测技术对比  
**[3] Bayesian Prediction Techniques for Mobile Robot Trajectory Tracking**  
- **对比对象**：Kalman 滤波（KF）及其扩展/无迹变体、粒子滤波（PF）以及 **Gaussian Mixture Sigma‑Point Particle Filter (GM‑SPPF)**。  
- **评价指标**：预测误差幅度、计算开销、对 **非高斯噪声** 的鲁棒性。  
- **结论**：在对噪声分布未知或强非高斯的场景，**粒子滤波族**（尤其 GM‑SPPF）提供更低误差，但计算成本显著上升；而 **卡尔曼系列** 在实时约束下仍具优势。  

### 4. 磁驱动手术机器人在低帧率影像下的控制  
**[4] Fluoroscopy‑Constrained Magnetic Robot Control**  
- **核心**：结合 **非线性 MPC**（直接输出线圈电流）、基于 **Zernike 多项式** 的可微分磁场模型、以及 **Kalman 滤波** 状态估计。  
- **挑战**：X‑射线透视（fluoroscopy）提供 **3 Hz** 低帧率、噪声位姿。  
- **实验**：在 3 Hz、σ=2 mm 噪声情况下保持 **RMS 误差 1.18 mm**；在脊柱模型的硬膜外药物递送实验中安全通过关键解剖结构。  

### 5. Vision‑Language‑Action（VLA）模型的突破  

| 论文 | 关键创新 | 实验表现 |
|------|----------|----------|
| **[5] ActionCodec** | 从 **信息论** 视角提出 **时间重叠、词汇冗余最小化、跨模态互信息最大化、token 独立性** 四大设计准则，构建高效 **action tokenizer**。 | 在 LIBERO 基准上，使用 SmolVLM2‑2.2B 微调后 **成功率 95.5 %**（无机器人预训练）→ 加强结构后 **97.4 %**（SOTA）。 |
| **[7] One Agent to Guide Them All** | 将 **MLLM**（多模态大语言模型）与 **交互式度量世界表示** 解耦：低层空间状态估计 → 高层语言规划；加入 **反事实推理** 强化决策。 | 零-shot 在 R2R‑CE **SR 48.8 %**、RxR‑CE **42.2 %**；真实机器人（TurtleBot 4、定制无人机）零-shot 转移成功。 |
| **[11] Selective Perception for Robot** | **动态信息融合**：轻量自适应路由网络根据任务指令和手腕摄像头的实时观测 **预测视角相关性**，只激活高价值视角，显著削减计算。 | 在真实操作任务中 **提升推理效率**，并提升控制性能，验证了 **资源受限环境** 的实用性。 |
| **[12] VLM‑DEWM** | 引入 **Dynamic External World Model (DEWM)** 与 **Externalizable Reasoning Trace (ERT)**，把 VLM 的推理与持久化世界状态管理分离，使得 **可验证、可恢复**。 | 在多站装配、设施探索、真实机器人失效恢复实验中，状态追踪从 **56 % → 93 %**，恢复成功率 **<5 % → 95 %**。 |
| **[24] DreamZero (World Action Models)** | 将 **视频扩散模型** 作为 **World Action Model**，同步预测 **未来画面 + 动作**，实现 **Zero-shot** 控制（7 Hz）并支持 **跨形态转移**（仅 10‑20 min 视频，30 min “玩耍”数据）。 | 与 SOTA VLA 对比，在真实机器人上 **2× 以上** 的任务泛化提升。 |

> **科普解释**：传统机器人控制往往先“看”再“做”。VLA 通过统一大模型把“看”和“说”合二为一，**ActionCodec** 的贡献在于把“动作”这块也编码成高效的离散 token，类似把复杂手势压缩成几百个字母，提升模型学习速度。**DreamZero** 则把动作和世界变化直接当作 **视频帧序列** 进行预测，像是让机器人直接“看见”自己的未来画面再决定下一步。

### 6. 软硬件协同与鲁棒控制  

| 论文 | 方法亮点 | 适用对象 |
|------|----------|----------|
| **[6] Hybrid F’ + ROS2** | 将 NASA **F’**（航空级实时框架）与 **ROS2** 通过 **Protocol Buffers** 桥接，实现 **确定性+灵活感知** 双重优势。 | 室内视觉导航四旋翼，30 min 连续飞行，CPU 15 % 负载。 |
| **[8] Lyapunov‑Based PI‑Like Control** | 通过 **Lyapunov 函数** 推导 **PI‑like** 控制律，保证 **ℒ₂ 稳定**，并对 **配置依赖** 效果进行显式界定。 | 四轮独立驱动转向机器人，实验验证稳健性。 |
| **[13] Constraint‑Aware Streaming Flow (CASF)** | 在 **Streaming Flow Policies**（基于连续 velocity field 的轨迹生成）上加入 **可微约束度量**，在执行时即时 **收缩/偏转** 轨迹以满足关节限位、碰撞规避等安全约束。 | 多模态操作任务，保持流畅性且安全。 |
| **[14] Ultrasonic Lubrication** | 通过 **超声波激励** 使接触面实现 **可切换的“抓握/滑动”** 摩擦状态，设计圆柱形与平板两种模块并植入仿生 **螨虫/黄蜂** 运动体。 | 机械爬行、内腔机器人等需要 **主动摩擦调节** 的场景，效率 >90 %。 |
| **[16] Spatially‑Aware Adaptive Trajectory Optimization** | 将 **NURBS** 轨迹、**CMA‑ES** 全局搜索与 **控制器‑引导空间反馈** 结合，实时把跟踪误差当作 **局部轨迹特征** 更新约束图，实现 **对不同轮胎摩擦** 的自适应。 | 自动赛车（真实赛道）实验中，纯控制器基准 lap time 下降 **7.6 %**。 |
| **[25] Hybrid MPC + PINN for Satellite Attitude** | 将 **Physics‑Informed Neural Networks** 与传统线性模型合并，构成 **混合预测模型**，并嵌入 **MPC** 框架。物理约束提升 **预测误差下降 68 %**，闭环 **收敛更快（settling time 缩短 61‑76 %）**。 | 小卫星姿态控制，面对测量噪声与反作用轮摩擦。 |
| **[27] ODYN – All‑Shifted QP Solver** | 基于 **全平移（all‑shifted）非线性互补（NCP）函数** 与 **近端乘子法**，能够在 **不满足约束线性独立性** 的情况下高效求解稠密/稀疏二次规划；拥有极佳 **warm‑start** 能力。 | 机器人模型预测控制、深度学习可微优化层（ODYNLayer）以及接触动力学仿真（ODYNSim）。 |

### 7. 多机器人系统、终身学习与跨形态知识转移  

| 论文 | 主要贡献 | 实验/评估 |
|------|----------|----------|
| **[18] LSMART (Lifelong SMART)** | 在 **SMART**（MAPF 仿真平台）基础上加入 **终身 MAPF**（LMAPF）所需的 **centralized planning/execution 并行化、错误恢复、计划时机选择** 等设计决策。提供 **开源测试平台** 与 **设计指南**。 | 对比多种最新 MAPF 方法，给出 **最佳实践**。 |
| **[10] Efficient Knowledge Transfer for Jump‑Starting Multirotor Policies** | 使用 **physics‑aware 神经控制架构**（RL 控制器 + 监督分配网络）和 **policy similarity 度量** 从库中挑选已有策略进行 **初始化**，实现 **73.5 %** 的交互样本节省。 | 仿真 + 真实机实验，涵盖四旋翼、六旋翼多种构型。 |
| **[15] SpecFuse – UAV Landing on Oscillating Marine Platforms** | 在 **频谱‑时域融合** 框架内，先用 **波谱分解** 捕获主要波动频率，再用 **递归状态估计**（IMU）实时修正；结合 **HPO‑RRT*** 生成非凸轨迹；加入 **学习‑增强扰动补偿**。 | 2 000 次仿真 + 8 次湖面实验，预测误差 3.2 cm，落地偏差 4.46 cm，成功率 **模拟 98.7 % / 现场 87.5 %**。 |
| **[16] Spatially‑Aware Adaptive Trajectory Optimization**（已列） | 在真实赛道上实现 **自适应** 轨迹更新，提升 **17.38 %** 的模拟 lap time 改进。 |
| **[22] Perceptive Humanoid Parkour (PHP)** | 使用 **motion‑matching** 将原始人类动作库做最近邻检索，得到长时序 kinematic 轨迹；再通过 **RL‑expert → student** 蒸馏得到 **
