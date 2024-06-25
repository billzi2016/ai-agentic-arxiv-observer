# 2024-06-19 · cs.RO · Part 1/1

> 论文数：20 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑06‑19 机器人学（cs.RO）当日研究动态报告  

**来源**：该日 arXiv cs.RO 分类下的全部 20 篇论文（标题 + 摘要）。  
**报告原则**：全部依据摘要原文，未经推断不增补信息；专有名词、模型、数据集、算法名称均保留英文原形；面向非专业读者，兼顾技术细节与科普解释。

---

## Ⅰ. 当日研究热点概览  

| 主题 | 涉及篇目（序号） | 主要关注点 |
|------|----------------|-----------|
| **足式/类人机器人高动态控制** | 1、5、7、14、2（间接） | 通过 Hybrid Zero Dynamics、Hybrid Linear Inverted Pendulum、紧耦合卡尔曼滤波、八神经元 CPG、RL‑based 模型匹配实现点脚或无足机器人在不平地、推力辅助斜坡等极端环境下的稳定行走。 |
| **强化学习在机器人任务中的安全、效率与 sim‑to‑real 迁移** | 3、6、8、9、15、16、20 | 解决长尾交互、燃油/生产效率、触觉感知、投掷、共享控制、可变阻抗安全、外科手术等多样化任务；重点在“安全因子”“恢复策略”“时序想象”“零样本转移”。 |
| **触觉感知与跨任务迁移学习** | 8、12 | 将力敏感皮肤（tactile layer）与视觉 LiDAR 融合；构建大规模 FoTa 数据集并用 Transformer 架构实现多传感器、多任务零样本迁移。 |
| **机器人探索、地图完整性评估与群体协作** | 10、13、18、19、2（探索性） | 预测部分地图的覆盖率、利用随机布尔网络实现“边缘混沌”随机步行、利用“group‑control”实现微型机器人群体可控性、针对火星熔岩管的 ReachBot 概念任务。 |
| **语言指令与人机协作** | 11、17、3（语言+安全） | 引入 contrast set 评估、基于大语言模型的意图追踪（LIT）以及把“时间想象”纳入安全 RL 的思路。 |
| **系统平台、硬件与赛项实现** | 4、20 | 低成本、简洁的方程式学生无人车（Elefant Racing）以及面向达芬奇手术平台的 SurgicAI 统一学习/评测框架。 |

> **总体趋势**：从传统动力学控制向 **学习‑感知融合** 迁移；**安全** 与 **可解释的风险评估** 正成为强化学习在真实机器人上的必备模块；**大规模触觉数据** 与 **跨传感器特征学习** 正快速成长；**群体行为的极简控制** 与 **任务级语言意图追踪** 正在打开微型机器人与协作机器人新场景。

---

## Ⅱ. 代表性工作详解  

### 1. 足式/类人机器人高动态控制  

| 论文 | 关键技术 | 任务场景 | 实验验证 |
|------|----------|----------|----------|
| **(1) Dynamic Walking on Highly Underactuated Point Foot Humanoids: Closing the Loop between HZD and HLIP** | 将 **Hybrid Zero Dynamics (HZD)** 用于离线生成完整的全阶步态；在线使用 **Hybrid Linear Inverted Pendulum (HLIP)** 进行步长调节；再通过 **task‑space inverse‑kinematics controller** 将参考映射到实际机器人。 | 具备 **point‑foot**（无踝）的人形机器人 **ADAM** 的动态行走，包括速度跟踪、外部推力扰动以及不平坦地面。 | 通过数值仿真与 **ADAM** 实体实验验证，标志着首次点脚人形机器人实现动态步行并表现出对推力和地形的鲁棒性。 |
| **(5) The Kinetics Observer: A Tightly Coupled Estimator for Legged Robots** | 基于 **Multiplicative Extended Kalman Filter (MEKF)** 的 **Kinetics Observer**，同步估计 **接触/扰动力** 与 **全体运动学**；采用 **粘弹性接触模型** 将接触位形与质心运动耦合，形成测量冗余提升鲁棒性。 | 长距离平地行走及 **非共面多接触**（例如爬墙、跨越障碍）的双足/类人机器人。 | 在两台不同的类人机器人上完成实地测试，证明了在仅使用 **编码器、IMU、力/力矩传感器** 的前提下，实现了可靠的 **本体里程计**。 |
| **(7) An eight‑neuron network for quadruped locomotion with hip‑knee joint control** | 采用 **对称性理论** 设计 **8‑神经元**（Stein 神经元）网络；相比传统 4‑神经元 CPG，能够直接控制 **髋‑膝** 两个关节，实现 **5 种步态** 与 **步态切换**；通过 **神经元刺激** 实现自然的步态过渡。 | 商用四足机器人（仿真模型）在多步态切换、不同地形下的行走控制。 | 在数值仿真中验证信号稳定性，随后在商业四足机器人上实现了实际的 **运动控制** 与 **步态切换**。 |
| **(14) Reinforcement Learning‑Based Model Matching to Reduce the Sim‑Real Gap in COBRA** | 通过 **梯度信息 + 迭代优化** 的 RL 框架，对蛇形机器人 **COBRA** 的摩擦系数、驱动器参数等进行在线辨识；旨在缩小 **仿真‑真实** 差距。 | 蛇形机器人在真实平台上的运动模型校准。 | 实验硬件验证表明该方法显著提升了模拟模型对真实运动的匹配度，帮助后续基于模型的控制算法更可靠。 |
| **(2) Thruster‑Assisted Incline Walking**（与足式控制间接关联） | 受 **鸟类 WAIR（Wing‑Assisted Incline Running）** 启发，使用 **电动喷管 (ducted fans)** 进行 **姿态调节 + 推力矢量**；采用 **降阶动力学模型 + 基于 collocation 的优化控制**。 | 四足机器人 **Husky Carbon** 在**陡坡**上行走。 | 通过高保真仿真展示了控制策略的可实现性，为后续硬件实验奠定基础。 |

> **技术共性**：  
> - **动力学模型 + 学习调节** 是实现高度 under‑actuated 系统的核心（HZD/HLIP、RL‑model‑matching、优化控制）。  
> - **紧耦合状态估计**（Kinetics Observer）为高动态步态提供了可靠的姿态/接触信息。  
> - **神经网络/CPG 结构的对称性** 让步态生成更丰富、更易于切换。  

> **创新亮点**：  
> - **闭环 HZD ↔ HLIP** 实现了离线全阶轨迹与在线线性调节的无缝衔接。  
> - **八神经元 Stein 网络** 首次在单一网络内实现髋‑膝耦合，显著提升步态多样性。  
> - **RL‑based 参数辨识** 为“仿真‑真实”桥接提供了全新思路，可推广至其他软体机器人。  

---

### 2. 强化学习在机器人任务中的安全、效率与 sim‑to‑real 迁移  

| 论文 | 任务 & 场景 | 核心 RL 改进点 | 实验/结果 |
|------|------------|----------------|-----------|
| **(3) Act Better by Timing: A timing‑aware RL for Autonomous Driving** | 无信号十字路口、环形交叉口等高度交互的城市交通场景。 | 引入 **“timing imagination”**：在多个时尺度上预演策略执行效果，生成 **动态安全因子**；与保守 **规划基线** 结合实现安全约束。 | 在两大交互场景中显著提升安全性，超越基准模型。 |
| **(6) Learning the Approach During the Short‑loading Cycle Using RL** | 采矿/土方作业中 **短装载循环**（司机→装料→运输→倾倒） 的自动化。 | 在 3D 仿真中训练 RL 代理，仅使用 **有限控制信号** 完成 **靠近倾倒车体** 的定位；**零迁移**（直接在真实车辆上使用）验证。 | 实车实验表明，代理可成功完成接近动作，展示了从仿真到实车的直接转移能力。 |
| **(8) Tactile Aware Dynamic Obstacle Avoidance in Crowded Environment with Deep RL** | 人群密集的室内/室外环境，移动机器人需在不碰撞的前提下灵活穿行。 | 将 **阵列力传感器** 作为 **tactile layer** 与 LiDAR 融合；训练 **touch‑aware neural network** 进行 **RL‑based 本地路径规划**。 | 在 PyBullet + ROS 环境以及真实全向机器人上，实现了“贴壁”穿行且不产生过度碰撞的行为。 |
| **(9) Reinforcement Learning to improve delta robot throws for sorting scrap metal** | 工业 **Delta 机器人** 进行废金属 **Pick‑and‑Throw (PaT)** 而非传统的 Pick‑and‑Place。 | 使用 **TD3、SAC、PPO** 学习抛掷的 **释放位置/速度**；仅在仿真中训练，采用 **domain randomisation**，实现 **零调参** 的实机迁移。 | 达到 **89%** 成功率，吞吐量提升 **51%**；在实机中同样表现出较高准确率。 |
| **(15) Imagining In‑distribution States: How Predictable Robot Behavior Can Enable User Control Over Learned Policies** | 机器人 RL 策略与 **人类远程/手动混合控制**（Partitioned Control） 的协作。 | 提出 **Imaginary Out‑of‑Distribution Actions (IODA)**：在用户介入导致的 OOD 状态下，通过“想象”安全动作并插入策略，防止失控。 | 用户实验显示 IODA 能提升任务完成率并使机器人行为更符合用户预期。 |
| **(16) SRL‑VIC: A Variable Stiffness‑Based Safe RL for Contact‑Rich Robotic Tasks** | 接触丰富的 **maze** 操作（如装配、钻孔等）。 | **安全评分器 (safety critic)** 评估行动风险；**恢复策略 (recovery policy)** 为高风险动作提供纠正；同时 **Variable Impedance Controller (VIC)** 动态调节机器人的刚度。 | 在仿真与真实机器人上均实现安全、快速完成任务，表现优于无恢复/无 VIC 的基线。 |
| **(20) SurgicAI: A Hierarchical Platform for Fine‑Grained Surgical Policy Learning and Benchmarking** | 达芬奇手术系统的 **缝合** 等高精度外科任务。 | 建立 **模块化子任务 + 任务分解** 的平台，支持 **RL、IL** 多算法；提供 **统一数据管线、基准指标、公开代码**。 | 多种算法在平台上完成不同子任务的学习与评估，展示平台在推动外科机器人学习研究方面的可复用性。 |

> **共同难点**：  
> 1. **安全性**：实时评估风险（动态安全因子、安全评分器），并在必要时启动恢复/保守策略。  
> 2. **Sim‑to‑Real Gap**：通过 **domain randomisation**、**zero‑shot transfer**、**RL‑based模型匹配** 等方式，尽量减少额外的实机微调。  
> 3. **样本效率**：利用 **规划基线**、**模型预演**、**tactile 先验** 等手段提升学习速度。  

> **创新亮点**：  
> - **Timing imagination**（3）为 RL 引入“时间维度的安全想象”，突破传统即时奖励的局限。  
> - **IODA**（15）首次在实际机器人共享控制中显式构造 **假想 OOD 行动**，提升人机协作的可预测性。  
> - **SRL‑VIC**（16）将 **可变阻抗控制** 与 **安全 RL** 直接耦合，实现了在接触密集任务中的“软硬适配”。  
> - **SurgicAI**（20）提供了 **开放、可扩展的外科机器人学习基准**，填补了高精度手术任务仿真平台的空白。  

---

### 3. 触觉感知与跨任务迁移学习  

| 论文 | 触觉系统/数据 | 方法核心 | 关键成果 |
|------|---------------|----------|----------|
| **(8) Tactile Aware Dynamic Obstacle Avoidance** | 多点 **Force sensors** 组成的 “tactile layer”。 | 与 LiDAR 融合构建 **touch‑aware 神经网络**，使用 **Deep RL** 进行局部路径规划。 | 机器人在拥挤环境中能够“轻触”障碍物而不产生碰撞，实现更灵活的运动。 |
| **(12) Transferable Tactile Transformers (T3)** | **FoTa (Foundation Tactile) dataset)**：>3M 条数据，13 种传感器、11 项任务。 | **Transformer** 主干 + **sensor‑specific encoder / task‑specific decoder** 架构；预训练后具备 **zero‑shot 跨传感器/任务迁移** 能力。 | 在电子元件插入任务等细粒度接触操作中，T
