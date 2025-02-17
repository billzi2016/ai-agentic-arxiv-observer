# 2025-02-11 · cs.RO · Part 1/1

> 论文数：20 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑02‑11 机器人学（cs.RO）科研动态报告**  
*共计 20 篇论文（第 1/1 部分）*  

---

## 一、总体概览

本日的 arXiv 投稿呈现出四大热点趋势：

| 热点方向 | 代表性技术关键词 | 关键应用场景 |
|----------|-------------------|--------------|
| **1. 安全‑鲁棒运动规划与感知** | Control Barrier Function (CBF)、Online Convex Optimization、Dual‑Threshold Conformal Prediction、强化学习攻击 | 自动驾驶、车式机器人、无人机、工业协作机器人 |
| **2. 人机共生交互与感知增强** | AR/VR 人机交互、空间感知的 Vision‑Language Model、低成本触觉手套、压力感知、集合式动作监督 | 导盲机器人、远程超声、手术/遥操作、鱼形机器人编队 |
| **3. 新型传感器与状态估计** | 非接触光耦合六轴力/扭矩传感器、Gravity‑enhanced Radar‑LiDAR‑Inertial Odometry、Deep Velocity Learning、Euler Elastica | 足端触地力测量、地下/水下导航、柔性线体操控 |
| **4. 学习驱动的操作与多机器人协作** | Sim2Real、Kinematic Trajectory Optimization、Multimodal Transformer、Behavior Tree 自动生成、分布式覆盖 | 仿真‑真实教学平台、抓取‑操作、群体监测、任务调度、对抗攻击研究 |

在这些方向中，**安全/鲁棒性**与**人机共生**是最为集中且互相渗透的两个主题；同时，**开源硬件/数据集**的出现为低成本实验与教育提供了重要支撑。

以下章节按照上述热点依次展开，先概括该方向的共性理念，再对每篇论文进行**核心贡献、技术手段、实验验证及潜在应用**的完整描述。报告面向非专业读者，尽量使用通俗语言解释专业概念。

---

## 二、方向一：安全‑鲁棒运动规划与感知

### 2.1 方向共性与技术脉络
1. **安全定义从“碰撞避免”拓展到“路径不变性”或“预测可信度”。**  
   - 传统控制只保证不碰撞，本文 1 将 **“一旦进入期望路径则永不脱离”** 形式化为 *path‑invariance*，通过 **Control Barrier Function (CBF)** 实现严格数学保证。  
2. **在线自适应的模型聚合**：论文 2 把每个预测模型视作专家，用 **online convex (or non‑convex) optimization** 动态调节权重，使得在新环境下仍能保持最佳预测。  
3. **分布式统计保证的预测不确定性**：论文 5 引入 **dual‑threshold conformal prediction**，在提供有效覆盖概率的同时，通过 **ROC‑optimized abstention** 阈值在高风险时主动不输出，兼顾安全与效率。  
4. **安全对抗的逆向研究**：论文 18 用 **强化学习** 生成最隐蔽的执行器攻击，进而评估现有防御控制器的极限，形成安全评估闭环。

### 2.2 单篇论文详情

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/验证 | 适用场景 |
|------|------|----------|----------|-----------|----------|
| **[1]** | *A Safe Hybrid Control Framework for Car‑like Robot with Guaranteed Global Path‑Invariance using a Control Barrier Function* | 提出 **两阶段混合控制框架**：① 设计局部 “tight” CBF‑驱动控制器实现 **路径收敛+不变性**；② 将该局部控制器与任何现有全局跟踪控制器 **无缝耦合**，实现从任意起点到路径的 **全局收敛**。 | - 利用 CBF 避免局部控制器奇点<br>- 采用 **Hybrid System** 结构（离散切换+连续控制）<br>- 对传感器噪声具鲁棒性 | - 多种仿真场景（障碍物分布、噪声水平）均显示 **路径不离散** 与 **快速收敛** <br>- 与单纯全局跟踪器对比，路径保持率提升 30%+ | 自动驾驶、车式机器人、物流车 |
| **[2]** | *Online Aggregation of Trajectory Predictors* | 首次把 **trajectory predictor** 当作 **专家集合**，实时利用真实行为的反馈进行 **概率混合**，实现 **模型无关、环境自适应** 的在线聚合。 | - 基于 **online convex (or non‑convex) optimization** 构造动态损失函数<br>- 采用 **概率向量** 直接加权多模型输出 | - 在 NUSCENES 城市数据上训练的若干模型，聚合后在 **跨域 LYFT** 数据上表现同或更佳<br>- 计算开销仅为单模型的 10% 左右 | 自动驾驶行为预测、城市交通仿真 |
| **[5]** | *Beyond Confidence: Adaptive Abstention in Dual‑Threshold Conformal Prediction for Autonomous System Perception* | 设计 **双阈值 conformal prediction**：① 统计覆盖阈值保证 **1‑α** 的有效预测集合；② 通过 **ROC 分析** 设定 **abstention 阈值**，在高风险情形主动“闭嘴”。 | - **分布自由** 的覆盖保证（无需假设误差分布）<br>- 同时支持 **相机** 与 **LiDAR** 两类感知模态 | - CIFAR‑100、ImageNet、ModelNet40 多模态实验<br>- 在强光、雨雾、激光干扰等极端条件下 **AUC 0.993‑0.995**，覆盖率 >90%<br>- 可调 abstention 率 13%–63% 随环境恶化而递增 | 自动驾驶、无人机、工业检测的安全感知 |
| **[18]** | *Optimal Actuator Attacks on Autonomous Vehicles Using Reinforcement Learning* | 将 **强化学习** 用作攻击生成器，寻找 **最隐蔽的执行器干扰**；并对现有 **RL‑based 防御控制器** 的局限性进行系统评估。 | - 采用 **Policy Gradient**/DDPG 生成连续干扰<br>- 对比 **安全控制器**（如 CBF、鲁棒 MPC）在同一攻击下的失效率 | - 高保真车辆动力学仿真（多种道路、交通密度）<br>- 攻击成功率 >80%，防御控制器在部分情况下失效 | 自动驾驶安全评估、对抗学习的防御设计 |

---

## 三、方向二：人机共生交互与感知增强

### 3.1 方向共性与技术脉络
- **空间感知的多模态语言理解**（论文 3）与 **实时触觉/视觉闭环**（论文 15、20）让机器人能够以人类自然的方式“解释”或“感受”环境。  
- **增强现实 (AR)** 为 **真实人类** 与 **虚拟机器人** 的交互提供沉浸式平台（论文 7），实现 **人‑机‑环** 的闭环学习。  
- **生物启发的感知**（压力感知鱼 6）展示了 **极简传感** 与 **端到端学习** 在水体协同中的潜力。  
- **集合式动作监督**（论文 12）将人类纠错从单点动作转为 **动作集合**，提升学习对噪声的鲁棒性。

### 3.2 单篇论文详情

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/验证 | 适用场景 |
|------|------|----------|----------|-----------|----------|
| **[3]** | *Space‑Aware Instruction Tuning: Dataset and Benchmark for Guide Dog Robots Assisting the Visually Impaired* | 发布 **SAIT 数据集** 与 **SA‑Bench 基准**，专门评估 **Vision‑Language Model (VLM)** 对 **三维空间关系** 的理解能力，提升导盲机器人指令的准确性。 | - 自动化 **3D 虚拟路径‑环境描述** 合成 pipeline<br>- **空间感知指令微调**（space‑aware instruction tuning）<br>- 统一的 **评估协议**（路径描述、障碍距离、步态指令） | - 在公开 VLM（BLIP‑2、MiniGPT‑4）上微调后，错误率下降 27%<br>- 开源代码、数据集、基准均已发布 | 导盲机器人、室内外助行设备 |
| **[6]** | *Leader‑follower formation enabled by pressure sensing in free‑swimming undulatory robotic fish* | 通过 **双侧压力传感** 与 **LSTM 控制** 实现 **自由游动的领航‑跟随编队**，仅凭 **1 小时训练数据** 完成 200 mm（约 1 体长）以内的跟随。 | - 利用 **自身 + 领袖** 产生的压差作为状态<br>- **行为克隆 + DAgger** 训练 LSTM 端到端映射<br>- 只使用 **两枚压力传感** 与 **IMU**，硬件极简 | - 实验室水池中多组速度、相位误差测试<br>- 成功率 >90%，偏差 < 15 mm | 水下探测、鱼形机器人群体任务、仿生导航 |
| **[7]** | *SymBridge: A Human‑in‑the‑Loop Cyber‑Physical Interactive System for Adaptive Human‑Robot Symbiosis* | 首个 **AR‑驱动的“人‑机‑环”平台**，让真实人类在物理环境中与 **虚拟机器人** 交互；系统持续收集 **多分辨率运动特征 + 环境可供性**，实现 **实时响应** 与 **在线学习**。 | - **混合现实渲染** 把虚拟机器人投影到真实场景<br>- **连续人类行为观测** → 动态机器人动作生成模块<br>- **闭环人机反馈**：人类反馈 → 在线模型更新 | - 10+ 交互任务（装配、搬运、协作）<br>- 用户调研显示 **交互自然度** 提升 35%<br>- 在线学习后任务成功率提升 22% | 工业协作、服务机器人、教育训练 |
| **[12]** | *From Action Labels to Sets: Rethinking Action Supervision for Imitation Learning from Corrective Feedback* | 将 **单点动作标签** 替换为 **集合式动作目标**，提出 **CLIC**（Contrastive policy Learning from Interactive Corrections），兼容 **绝对与相对纠正**，显著提升对噪声纠正的鲁棒性。 | - 人类纠错被映射为 **动作集合**（半径或约束集合）<br>- 使用 **对比学习** 最大化集合内概率质量<br>- 支持 **多模态（视觉+力觉）** 纠正 | - 仿真搬运、真实 6‑DOF 机械臂抓取实验<br>- 在 30% 噪声纠正下依然保持 >85% 成功率，优于传统 BC （<70%） | 机器人抓取、操作教学、远程示教 |
| **[15]** | *DOGlove: Dexterous Manipulation with a Low‑Cost Open‑Source Haptic Force Feedback Glove* | 低成本（< 600 USD） **全功能触觉手套**，具 **21 DoF** 运动捕捉、**5 DoF** 多向力反馈、**5 DoF** 指尖触觉；实现 **无视觉反馈** 情境下仍可完成复杂操作。 | - **定制关节结构** + **电缆驱动** 实现高带宽力回馈<br>- **线性共振作动器** 产生指尖震动<br>- **动作 + 力回馈映射** 用于远程手部模仿 | - 与 7 DoF 机械手合作完成拧螺丝、装配等任务，成功率 92%<br>- 在 **全盲** 条件下，任务完成时间仅比有视觉时慢 1.3× | 远程手术、维修机器人、VR 手部交互 |
| **[20]** | *Visual‑Haptic Model Mediated Teleoperation for Remote Ultrasound* | 将 **预先获取的超声体扫** 构建 **视觉‑触觉本地模型**，在 **高时延（≤ 1000 ms）** 环境下实现 **无感知衰减** 的遥控超声
