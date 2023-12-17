# 2023-12-11 · cs.RO · Part 1/1

> 论文数：25 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑12‑11 机器人学 (cs.RO) 当日研究动态报告**  
（共 25 篇论文，依据摘要原文撰写，未加入任何推测信息）

---

## 一、热点方向概览

| 方向 | 代表性主题 | 受关注的关键技术/问题 |
|------|------------|------------------------|
| **家庭/护理助理机器人 & 人机交互** | 多房间物品整理、可穿戴/云端个性化、社交机器人外观/语音、眼动/非语言线索 | 多目标检测与放置偏好、全局导航、机器人‑人情感感知、5G/边缘计算提升算力、个性化可供性设计 |
| **多机器人协作与移动操作** | 多移动操纵臂协同翻转、协同路径规划与分配、车队自动驾驶、端到端移动操作学习 | 关闭链约束导致的配置不连通、集合覆盖式轨迹选择、分布式 Platoon 与 MILP 安全追踪、端到端视觉‑动作学习 |
| **高精度模型辨识与鲁棒控制** | FRF 非参数估计、虚拟分解控制 (VDC) + RBFNN、弹性杆形状自适应、四足机器人姿态平衡 | 通过局部参数化降低实验次数、半全局一致有界性保证、模型‑自由自适应 Kalman、前向/逆向运动学完整求解 |
| **大语言模型 (LLM) 与强化学习在机器人中的融合** | GPT‑4 驱动的人形机器人动作生成、部分端到端强化学习赛车、交互式 LLM 规划 | 零‑shot 动作产生、RL+经典控制的鲁棒性、LLM‑驱动的感知‑规划‑执行闭环、模型微调 vs. 预训练对比 |
| **机器人系统安全、可解释与维护** | 基于不确定 NN 的安全跟踪控制、RPA 过程相似性发现、阈值决策动力学、自适应软执行器命名 | MILP 形式化安全约束、源码/日志相似性搜索、双任务切换的非线性意见动力学、统一材料‑功能命名提升检索 |

以上五大方向几乎覆盖了本次提交的全部论文，体现了 **从底层控制/建模 → 多机器人协同 → 高层认知/交互 → 系统安全/可维护性** 的完整研究链条。

---

## 二、代表性工作细分 & 核心贡献

### 1. 家庭/护理助理机器人与人机交互
| 编号 | 题目 | 任务场景 | 关键贡献 |
|------|------|----------|----------|
| **[1]** | **Household navigation and manipulation for everyday object rearrangement tasks** | 真实住宅环境的多房间物品搬运、用户偏好放置 | - 把 **误放物体检测 + 正确放置预测**、**细粒度抓取**、**跨房间导航** 三大子任务系统化<br>- 在真实机器人平台上完成 **多房间转移**、**基于用户偏好的放置**、**复杂抓放** 实验，展示端到端可用性 |
| **[4]** | **HoLLiE C – A Multifunctional Bimanual Mobile Robot Supporting Versatile Care Applications** | 医院/养老院的护理任务（搬运、辅具递送、意图识别） | - **全向移动平台 + 双臂** 机械结构；<br>- 软件堆栈强调 **可扩展的导航** 与 **力感知意图识别**；<br>- 通过模块化硬件/软件实现 **多场景可重用**，提升接受度 |
| **[6]** | **Development of the Lifelike Head Unit for a Humanoid Cybernetic Avatar `Yui' and Its Operation Interface** | 远程头像交互、情感传递 | - 具 **28 自由度** 的头部，可实现 **注视、表情、口形**；<br>- 通过 **HMD 眼动追踪** 与 **耳部 3D 麦克风** 实现自然视线控制与空间音频感知；<br>- 实验验证 **实时情感传递** 效果，提升人‑机存在感 |
| **[16]** | **Measuring the perception of the personalized activities with CloudIA robot** | 老年人社交助理（居家/护理院） | - 非类人外形的 **CloudIA** 机器人，结合 **多学科设计** 与 **护理专家需求**；<br>- 在两家养老院进行 **15 位老人** 的定性＋定量交互实验，评估 **参与度** 与 **人性化感知**；<br>- 发现 **人性化外观** 能显著提升接受度，提出后续个性化改进方向 |
| **[18]** | **One Size Does not Fit All: Personalised Affordance Design for Social Robots** | 社交机器人对话/交互的个性化外观、语音、语言行为 | - 实验表明 **外观、声音、语言** 对用户对机器人的 **能力/温暖感** 有显著影响；<br>- 强调 **“全方位个性化”** 必须覆盖 **感知 affordance** 设计，而非单一交互策略 |
| **[21]** | **Gaze Detection and Analysis for Initiating Joint Activity in Industrial Human‑Robot Collaboration** | 工业装配中的人‑机器人协同 | - **Wizard‑of‑Oz** 实验（37 人），揭示 **84.88%** 的 joint activity 前会出现 **对机器人凝视**；<br>- 基于此设计 **眼动注意力识别模型**，为后续 **基于自然线索的协作触发** 提供数据依据 |
| **[23]** | **Utilization of Non‑verbal Behaviour and Social Gaze in Classroom Human‑Robot Interaction Communications** | 教室教学场景的机器人助教 | - 通过 **社交凝视模型** 将 **人类非语言行为** 融入机器人认知架构，提升 **课堂互动自然度**；<br>- 规划后续实验以验证该模型在教学中的 **注意力引导** 效果 |
| **[15]** | **NetROS‑5G: Enhancing Personalization through 5G Network Slicing and Edge Computing in Human‑Robot Interactions** | 资源受限服务机器人（家庭、服务业） | - 将 **5G 网络切片**、**边缘计算** 与 **云计算** 结合，构建 **NetROS‑5G** 框架；<br>- 实验表明在 **网络延迟** 限制下仍可实现 **高频个性化交互**，为算力受限机器人提供 **成本‑效益** 的解决方案 |

> **趋势解读**：  
> - **个性化** 已成为助理机器人从硬件到交互层面的核心需求，体现在 **用户偏好放置**、**外观/语音定制**、**眼动/情感感知** 等多维度。  
> - **云/边缘 + 5G** 的组合被视为突破本体算力瓶颈的关键路径，使得 **实时高层智能**（如 LLM、情感模型）能够在轻量机器人上部署。  
> - **自然人类线索（凝视、非语言行为）** 正在被系统化为 **触发协作的感知模块**，为工业与教育场景的安全可靠合作奠定基础。

---

### 2. 多机器人协作、移动操作与路径规划
| 编号 | 题目 | 任务场景 | 关键贡献 |
|------|------|----------|----------|
| **[2]** | **A Novel Planning Framework for Complex Flipping Manipulation of Multiple Mobile Manipulators** | 多移动操纵臂协同翻转重物 | - 通过 **闭环链约束** 引起的 **配置不连通** 问题，引入 **平台运动 + 重新抓取** 的协同动作；<br>- 将 **轨迹段覆盖** 与 **抓取姿态集合** 转化为 **集合覆盖 (Set Cover)** 问题，实现 **最少重新抓取** 判定；<br>- 在仿真与实物实验中验证 **复杂翻转** 能力，提升多臂系统的 **适应性** |
| **[7]** | **DMS*: Minimizing Makespan for Multi‑Agent Combinatorial Path Finding** | 多机器人同时访问若干中间目标，要求 **最小最大到达时间**（makespan） | - 在原有 **MS\*** 框架上提出 **Deferred MS\*** (DMS*)，将 **目标序列化** 推迟到规划后期，显著加速 **MCPF‑max** 计算；<br>- 实验最多 **20 机器人、80 目标**，在 **差分驱动机器人** 上演示，证实 **makespan** 优化效果 |
| **[24]** | **Scalable Decentralized Cooperative Platoon using Multi‑Agent Deep Reinforcement Learning** | 城市道路车辆队列（Platoon） | - 基于 **Unity 3D** 高保真物理仿真，使用 **深度强化学习** 实现 **分散式前驱‑跟随共享与关怀（sharing and caring）** 通信协议；<br>- 重点提升 **可扩展性** 与 **鲁棒性**，在大规模车队中实现 **交通流提升 & 碰撞率下降** |
| **[20]** | **Harmonic Mobile Manipulation** | 现场家庭/办公室机器人需要 **导航+操作同步**（如开门） | - 提出 **端到端学习** 框架 **HarmonicMM**，直接从 **RGB** 视觉输入输出 **导航+操作** 联合策略；<br>- 在 **模拟** 与 **真实公寓** 两种未见场景中均取得 **显著性能提升**，证明 **跨域迁移** 能力 |
| **[10]** | **BAT: Behavior‑Aware Human‑Like Trajectory Prediction for Autonomous Driving** | 自动驾驶车辆对周围交通主体轨迹的预测 | - 设计四大模块 **behavior‑aware、interaction‑aware、priority‑aware、position‑aware**，融合 **交通心理学**、**人类决策** 信息，无需手工标签；<br>- 在 **NGSIM、HighD、RounD、MoCAD** 四大数据集上均超越 **SOTA**，且在 **仅 25% 训练数据** 时仍保持优势，显示 **数据效率** 与 **人类行为模拟** 的强大潜力 |

> **趋势解读**  
> - **配置连通性** 与 **目标序列化** 正在被形式化为 **集合覆盖 / 组合优化**，为多机器人系统的 **规划可解性** 打下理论基础。  
> - **端到端视觉‑动作学习** 与 **深度强化学习** 正向 **跨域适应**、**大规模协同** 迈进，尤其在 **移动操作** 与 **车队协作** 两大场景。  
> - **行为感知**（驾驶心理、凝视等）被系统化为 **预测/规划模块**，表明 **人类行为模型化** 正成为提升机器人/自动驾驶系统鲁棒性的关键。

---

### 3. 高精度模型辨识、鲁棒控制与软体执行器
| 编号 | 题目 | 任务/系统 | 关键贡献 |
|------|------|-----------|----------|
| **[3]** | **Experimental Evaluation of Methods for Estimating Frequency Response Functions of a 6‑axes Robot** | 6 轴机械臂的动力学辨识（FRF） | - 将 **局部参数化 FRF** 方法迁移到 **闭环非线性 MIMO** 机器人，显著 **减少实验次数与数据量**；<br>- 与传统 **全局 MIMO** 方法对比，误差保持在可接受范围；<br>- 为 **灰箱模型** 的后续参数化提供高质量 **FRF** 输入 |
| **[5]** | **Orchestrated Robust Controller for Precision Control of Heavy‑duty Hydraulic Manipulators** | 6‑DOF、额定 600 kg、5 m 工作范围的液压机械臂 | - 采用 **Virtual Decomposition Control (VDC)** 将整体系统分解为 **局部子系统**；<br>- 在每个子系统引入 **径向基函数神经网络 (RBFNN)**，形成 **去中心化 RBFNN** 抵消未知扰动与模型不确定性；<br>- 通过 **编排 (orchestration)** 实现全局 **半全局一致有界性 (SGUUB)**，并在实验中实现 **高精度** 控制，优于现有控制器 |
| **[8]** | **Adaptive Shape‑Servoing for Vision‑based Robotic Manipulation with Model Estimation and Performance Regulation** | 弹性杆的形状控制（易变形对象） | - **模型‑自由** 通过 **输入‑输出数据** 完成 **传感—运动模型** 估计，使用 **自适应 Kalman Filter (AKF)** 在线逼近；<br>- 基于得到的 **微分模型** 设计 **模型‑自由自适应控制 (MFAC)** 并加入 **性能调节**，形成完整 **形状控制器**；<br>- 仿真验证单机器人对弹性杆的 **形状学习** 与 **轨迹追踪** 能力 |
| **[9]** | **A Balanced Positional Control Architecture for a 12‑DoF Quadruped Robot through Simulation‑validation and Hardware Testing** | 四足机器人腿部位置控制 | - 通过 **正向/逆向运动学** 推导 **完整的 12 DoF** 关节角解，避免 **欠约束** 带来的定位误差；<br>- 使用 **Python** 实现 **串口通信**，在 **实物腿部原型** 上实现 **78.9%** 与仿真一致的定位精度；<br>- 通过 **随机/连续数据点测试** 验证 **算法稳健性**，可直接移植至完整四足平台 |
| **[14]** | **Towards a Unified Naming Scheme for Thermo‑Active Soft Actuators: A Review of Materials, Working Principles, and Applications** | 软体机器人热致驱动材料 | - 通过 **工作原理‑材料‑应用** 三维映射，提出统一命名 **“Phase‑Change Elastomers for Artificial Muscles”**，取代 “intelligent / smart /
