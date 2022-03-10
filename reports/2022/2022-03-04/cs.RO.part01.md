# 2022-03-04 · cs.RO · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑03‑04 cs.RO（机器人）研究动态报告  

**数据来源**：当天 cs.RO（Robotics）类别下的 19 篇论文标题与原始摘要。  
**撰写原则**  

- 依据摘要原文，绝不增添、猜测或曲解信息。  
- 所有模型、数据集、算法名称均保留英文原文（不翻译）。  
- 内容覆盖每篇论文的核心贡献、技术要点、任务场景、实验平台或应用方向。  
- 同一研究方向的论文先归纳共性，再逐篇点出差异与亮点。  
- 结构化、层次清晰；兼顾科研读者与非专业读者的理解需求。  

---  

## 一、热点方向概览  

| 方向 | 主要技术趋势 | 代表性论文 |
|------|--------------|------------|
| **1. 表情/情感驱动的机器人动作生成** | 将情感映射到连续的 **Valence‑Arousal‑Dominance (VAD)** 潜在空间，用单一模型覆盖全部情感；结合自然语言解析实现情感交互。 | [1] Teaching Robots to Span the Space of Functional Expressive Motion |
| **2. 泛化能力强的对象操作与非接触操作** | 采用 **Generative Adversarial Self‑Imitation Learning (GASIL)**、**Adversarial RL**、**深度强化学习** 等框架，使机器人在多样化几何、运动模式下仍能学习稳定策略。 | [2] Learning Category‑Level Generalizable Object Manipulation…, [4] GraspARL, [10] Learning Goal‑Oriented Non‑Prehensile Pushing, [15] Self‑Supervised Learning for Joint Pushing and Grasping |
| **3. 安全‑可靠的学习控制** | 将 **Control Barrier Functions (CBF)**、**Differentiable CBF**、**Bayesian Optimization + Hybrid Zero Dynamics** 直接嵌入端到端学习，提供形式化安全保障。 | [12] Differentiable Control Barrier Functions…, [16] Bayesian Optimization Meets Hybrid Zero Dynamics |
| **4. 动态/空间‑时间规划与可视化约束** | **Space‑Time RRT\***、**Maximum‑Likelihood Visibility MPC**、**DEC‑LOS‑RRT** 等算法在考虑动态障碍、速度约束、视觉遮挡或 LOS（视线）通信限制的情境下实现 **渐进最优** 与 **实时可执行**。 | [6] ST‑RRT*, [7] Whole‑Body MPC and Dynamic Occlusion Avoidance, [18] DEC‑LOS‑RRT |
| **5. 多机器人协同与系统集成** | 采用 **Mixed‑Integer Linear Programming (MILP)** 与 **Multi‑Agent Path Finding (MAPF)** 的层次规划，解决装配顺序、碰撞与时序优化；以及 **Agent‑Based Multi‑Fidelity Modeling** 来评估人‑机协作生产率。 | [14] Cooperative Task and Motion Planning…, [11] How human‑robot collaboration impacts construction productivity |
| **6. 机器人形态可变与特化执行器** | 通过 **可变阻抗**、**可变刚度**、**可转化轮‑腿结构**、**柔性吸附杯** 等硬件创新，使机器人在复杂环境、医疗或空中平台中获得更高的适应性。 | [3] OmniWheg, [5] Ultrasound‑Guided Assistive Robots…, [8] Hitchhiker |
| **7. 感知模型与语义交互** | 将触觉传感建模与视觉‑语言系统抽象为 **可见性模型** 或 **云端对话服务**，为机器人提供更丰富的感知与语言交互能力。 | [19] Visibility‑Inspired Models of Touch Sensors, [17] Sustainable Cloud Services for Verbal Interaction |

> **总体趋势**：2022 年 3 月的机器人研究正向“**统一学习‑控制‑规划‑感知闭环**”迈进：一个模型/框架往往同时兼顾 **泛化**, **安全**, **实时性** 与 **多模态交互**，并在 **硬件层面的形态可变** 与 **系统层面的多机器人协同** 上展开深度探索。

---  

## 二、代表性工作详解  

下面挑选几篇方法创新显著、实验验证完善的论文，进行较为细致的解读（非技术细节层面的解释，帮助非专业读者把握核心贡献）。

### 1. Teaching Robots to Span the Space of Functional Expressive Motion  
- **核心贡献**：首次把情感的 **VAD（Valence‑Arousal‑Dominance）** 三维空间作为统一的代价函数 **latent space**，用单一模型预测任意情感对应的轨迹成本。  
- **技术要点**：通过交互式用户标注（用户给出的轨迹‑情感标签）学习 **Trajectory→VAD 映射**；在执行阶段，机器人只需给出目标 VAD（可由自然语言映射），即得到对应的运动轨迹。  
- **实验场景**：仿真环境 + 两种硬件平台：简易吸尘机器人、双足机器人 **Cassie**。用户研究表明机器人能够在不同情感（如自信、愉快）下调整动作，且比传统“每个情感一个独立成本函数”更高效。  

### 2. Learning Category‑Level Generalizable Object Manipulation Policy via Generative Adversarial Self‑Imitation Learning from Demonstrations  
- **核心贡献**：提出 **GASIL**（Generative Adversarial Self‑Imitation Learning）框架，解决在仅有 **终端奖励**（成功/失败）情况下的模仿学习难题，使得策略能够 **跨类别**（形状、关节）泛化。  
- **技术要点**：  
  - **Progressive Growing Discriminator**：从简单到复杂逐步提升判别器能力，缓解对抗训练不稳定。  
  - **Instance‑Balancing Expert Buffer**：对不同 Demo 实例进行采样平衡，防止少数样本主导学习。  
- **实验平台**：ManiSkill 基准套件的多个任务（如抽屉打开、门把手操作），相较于基线显著提升成功率。  

### 3. GraspARL: Dynamic Grasping via Adversarial Reinforcement Learning  
- **核心贡献**：将**动态抓取**建模为“**move‑and‑grasp**”的 **min‑max** 对抗游戏：机器人学习抓取，移动器（对手）学习逃离，从而在训练期间自动产生 **多样化的物体运动轨迹**。  
- **技术要点**：两代理（抓取器、移动器）分别采用强化学习算法（如 PPO），通过对手的最坏情况进行训练，保证抓取策略对未知运动模式具有鲁棒性。  
- **实验验证**：在仿真及真实机械臂抓取移动物体（传送带、自由运动的玩具）上，抓取成功率明显高于使用固定轨迹库的传统方法。  

### 4. ST‑RRT*: Asymptotically‑Optimal Bidirectional Motion Planning through Space‑Time  
- **核心贡献**：首次在 **RRT\*** 框架中引入 **时空（space‑time）** 的概念，直接在 **四维（位置+时间）** 空间搜索，考虑 **动态障碍、速度约束、未知到达时间**。实现 **渐进最优**（toward shortest arrival time）且 **双向** 的规划。  
- **实验**：2D/8D 障碍盘实验、8 DoF 移动机器人、7 DoF 机械臂。相较于 **RRT‑Connect** 与 **RRT\***，在首次解的时间及最终路径质量上均有显著优势。代码已发布至 **OMPL**。  

### 5. Differentiable Control Barrier Functions for Vision‑based End‑to‑End Autonomous Driving  
- **核心贡献**：把 **控制 barrier functions（CBF）** 以可微分形式嵌入 **端到端** 视觉驱动的自动驾驶网络，实现 **安全性可证** 的学习系统。  
- **技术要点**：网络输出的控制指令需满足 **dCBF** 约束（如保持在车道中心、避免碰撞），通过 **梯度下降** 同时优化驾驶性能与安全约束。  
- **实验**：在 **sim‑to‑real** 场景下的真实小车实验（AR 虚拟障碍、真实停放车辆），实现安全的车道保持与障碍规避。  

### 6. Bayesian Optimization Meets Hybrid Zero Dynamics: Safe Parameter Learning for Bipedal Locomotion Control  
- **核心贡献**：结合 **Bayesian Optimization (BO)** 与 **Hybrid Zero Dynamics (HZD)**，在仿真中快速搜索大批 **步态参数**，再在真实双足机器人 **Cassie** 上进行少量安全约束的在线微调，实现 **仿真‑到‑实机** 的高效迁移。  
- **实验结果**：比手工调参的步态更平滑、稳态跟踪误差更低，且只需极少的真实实验样本即可收敛。  

### 7. DEC‑LOS‑RRT: Decentralized Path Planning for Multi‑robot Systems with Line‑of‑sight Constrained Communication  
- **核心贡献**：针对仅在 **视线（LOS）** 条件下才能通信的多机器人系统，构建一种 **去中心化 RRT** 方法，保证每一次迭代的安全（即不因通信缺失导致碰撞）。  
- **技术要点**：在树的扩展过程中显式检测 **视线遮挡**，若产生潜在冲突则强制保持可见性或暂停行动，以避免不可预知的安全违例。  
- **实验**：仿真搜索‑救援任务中，与理想“全视线”方案相比，仅在通信受限情况下性能略有下降，但安全性始终得到保障。  

### 8. OmniWheg: An Omnidirectional Wheel‑Leg Transformable Robot  
- **核心贡献**：设计一种 **可分离全向轮 + 4‑杆连杆** 的 **wheel‑leg 变形机构**，实现机器人在 **全向轮模式** 与 **多足模式** 之间平滑切换。  
- **硬件创新**：全向轮的可拆卸结构可在变形前完成左右轮对齐，显著提升跨越障碍前的准备效率；在腿式模式下可克服台阶、楼梯等常见室内障碍。  
- **实验**：对不同高度台阶、平面搬运以及全向转向等多场景进行评估，验证了平台的 **高稳定性** 与 **灵活性**。  

---  

## 三、细分技术主题与论文列表  

下面按研究主题对全部 19 篇论文进行归类并逐篇给出简要总结，帮助读者快速定位感兴趣的工作。  

### 1. 表情/情感驱动的机器人运动  
- **[1] Teaching Robots to Span the Space of Functional Expressive Motion**  
  - 通过学习轨迹→VAD 映射，实现单模型覆盖全部情感；支持自然语言到情感的映射；在 vacuum robot 与 Cassie 上验证。

### 2. 泛化对象操作（包括抓取、推、非接触）  
- **[2] Learning Category‑Level Generalizable Object Manipulation Policy…**  
  - GASIL、progressive discriminator、expert‑buffer 平衡；在 ManiSkill 上显著提升。  
- **[4] GraspARL: Dynamic Grasping via Adversarial Reinforcement Learning**  
  - 抓取‑移动器对抗游戏，自动生成多样化轨迹；仿真 + 真实抓取实验。  
- **[10] Learning Goal‑Oriented Non‑Prehensile Pushing in Cluttered Scenes**  
  - 深度 RL 结合深度摄像头的潜在空间表示，实现在拥挤环境中安全推送至目标。  
- **[15] Self‑Supervised Learning for Joint Pushing and Grasping Policies…**  
  - 双网络（推+抓）自监督 RL，在 1000 次仿真测试中达到 98% 成功率，优于最新基线。  

### 3. 可变形/特化硬件平台  
- **[3] OmniWheg** – 全向轮‑腿可变结构，机械设计 + 动态特性分析。  
- **[5] Ultrasound‑Guided Assistive Robots for Scoliosis Assessment**  
  - 基于 **QP（二次规划）** 的多目标控制框架；加入 **可变阻抗** ，从专家演示中学习阻抗增益；在 xArm 上完成对人体及模型的脊柱超声扫描。  
- **[8] Hitchhiker** – 多吸杯轮式软抓手 + 时域最优轨迹规划，实现四旋翼在 **最大 90°倾斜、1.07 m/s** 移动表面上可靠着陆。  

### 4. 动态/时空规划与可视化约束  
- **[6] ST‑RRT*** – 空间‑时间 RRT*，双向搜索，渐进最优至最短到达时间。  
- **[7] Whole‑Body MPC and Dynamic Occlusion Avoidance**  
  - 将 **可见性约束** 重新表述为 **最大似然可见概率**，通过 **对数屏障** 融入 whole‑body MPC；构建 2D/3D 阴影场，实时更新，适用于四足移动操作臂。  
- **[9] Where to Look Next: Learning Viewpoint Recommendations…**  
  - 通过深度强化学习训练的 **信息感知策略** 为局部轨迹优化器提供 **参考视点**；在未见环境中取得与 **Monte Carlo Tree Search** 相近的信息增益，却快 1000 倍。  
- **[18] DEC‑LOS‑RRT** – LOS‑受限多机器人去中心化规划，安全性在每一次 RRT 迭代中得到显式保证。  
- **[19] Visibility‑Inspired Models of Touch Sensors for Navigation**  
  - 用 **可见性模型** 类比相机的针孔模型，数学上描述触觉（接触检测、压缩、承载、弹性）的信息含量，为触觉‑视觉融合提供理论基石。  

### 5. 多机器人协同与任务/运动联合规划  
- **[11] How human‑robot collaboration impacts construction productivity**  
  - **Agent‑Based Multi‑Fidelity** 建模：高保真单机器人模型 +
