# 2025-06-23 · cs.RO · Part 1/1

> 论文数：29 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑23 cs.RO（机器人）研究动态报告  

**数据来源**：当天 arXiv（cs.RO）板块共 29 篇论文的标题与摘要。  
**撰写原则**：严格依据摘要内容，不进行任何捏造或猜测；保留所有模型、数据集、算法的英文原名；尽量覆盖每篇工作的核心贡献、技术亮点、实验场景及应用前景。  

---

## Ⅰ. 当日热点方向概览  

| 方向 | 主要议题 | 代表性论文（编号） |
|------|----------|-------------------|
| 多模态感知与传感融合 | 将视觉、雷达、事件相机、LiDAR、IMU、触觉等多源信息进行协同，用于高动态场景的定位、追踪或控制 | 1、2、3、4、9、14、15、16、24、29 |
| 柔性抓取与可变形物体操控 | 软抓手、软链、可变形目标形状的学习与生成，实现细致或大变形的操作 | 1、6、10、19、24、23 |
| 自主学习、动机驱动与生成模型 | 交互式强化学习、内在动机层次结构、生成式世界模型、影响函数驱动数据筛选 | 7、11、20、23、26、28 |
| 多机器人协作与高层任务调度 | 空中/地面协同、建筑施工、SLAM、运动规划的全局优化与安全调度 | 8、17、22、25 |
| 新颖的运动规划与控制技术 | 基于图神经网络的姿态规划、强化学习神经控制、随机重启的采样规划、对偶系统控制 | 3、4、8、15、16、20、25 |
| 人机交互、情感感知与可解释性 | 触觉交互、镜像眼睛的解释显示、教学机器人、情境触觉情感表达 | 2、7、12、24、29 |
| 特殊环境下的机器人系统 | 水下半无线遥控机器人、带阻尼的非完整车辆模型（Twistcar） | 5、27 |

> **总体趋势**：多源感知的融合正在向“无需 IMU、无需全局地图”演进；生成式和扩散模型被引入到机器人世界模型和目标形状预测中；教学机器人、情感触觉等 HRI 研究逐步从“感知‑控制”向“情感‑解释”跨界。  

---

## Ⅱ. 代表性工作深度解读（按主题）  

### 1. 多模态感知与传感融合  

| 编号 | 题目 | 关键技术与创新 | 实验验证与成绩 |
|------|------|----------------|----------------|
| **1** | **Haptic‑Informed ACT with a Soft Gripper and Recovery‑Informed Training for Pseudo Oocyte Manipulation** | 将 **Action Chunking with Transformers (ACT)** 与 **触觉反馈** 融合；3D‑打印 **TPU 软抓手**；通过 **恢复感知的训练** 实现抓取失败的实时检测与自适应纠正。 | 与传统仅视觉的 ACT 相比，任务成功率提升（摘要未给出具体数值），在动态环境下表现更稳健。 |
| **2** | **Robot Tactile Gesture Recognition Based on Full‑body Modular E‑skin** | **全身可拼接电子皮肤**（数千点压力＋姿态）；采用 **等变图神经网络** 对触觉手势进行高效分类（poke、grab、stroke、double‑pat 等）。 | 在真实机器人上实现了端到端从触觉手势到预定义动作的映射，验证了“纯触觉指令”交互的可行性。 |
| **3** | **Learning Approach to Efficient Vision‑based Active Tracking of a Flying Target by an Unmanned Aerial Vehicle** | ① 将 **深度检测网络 + Kernelized Correlation Filter (KCF)** 组合实现轻量化目标检测；② 用 **强化学习** 训练 **神经控制器** 产生速度指令，取代传统 PID。 | 在 AirSim 中的复杂目标机动追踪实验显示，追踪时长和平均距离均优于基线 PID。 |
| **4** | **Improvement on LiDAR‑Camera Calibration Using Square Targets** | 完全自动的 **多阶段 LiDAR 棋盘格检测**（仅几何信息、无材质依赖）；**粗外参快速搜索** 对大误差鲁棒；**直接优化** 抗噪声。 | 在真实道路采集数据上验证，校准误差显著低于现有方法，适用于工厂流水线与售后服务。 |
| **9** | **Radar and Event Camera Fusion for Agile Robot Ego‑Motion Estimation** | **IMU‑free、特征关联‑free** 框架：利用 **事件相机原始事件** 与 **毫米波雷达的多普勒** 直接推算平移旋转速度；后端采用 **连续时间状态空间模型 + 固定‑时滞平滑** 融合。 | 在自建数据集（纹理稀薄、结构缺失）中实现实时、稳健的速度估计；代码、视频均已开源。 |
| **14** | **Learning Point Correspondences In Radar 3D Point Clouds For Radar‑Inertial Odometry** | 基于 **Transformer** 的点云匹配网络，利用 **自监督 LSA（线性分配）** 生成匹配标签；仅使用轻量 **FMCW 低功耗雷达**（SoC）。 | 在 UAV 实际飞行及公开 Coloradar 数据集上，使 Radar‑Inertial Odometry 位置误差分别提升 14% 与 19%。 |
| **15** | **PG‑LIO: Photometric‑Geometric fusion for Robust LiDAR‑Inertial Odometry** | 将 **LiDAR 强度（光度）信息** 与几何特征在 **因子图** 中同步优化；在 **滑动窗口** 中实时求解。 | 在几何退化（自相似隧道）场景 1 km 轨迹漂移仅 1 m，速度 7.5 m/s；在结构良好场景保持与最先进 LIO 等价。 |
| **16** | **NOVA: Navigation via Object‑Centric Visual Autonomy for High‑Speed Target Tracking in Unstructured GPS‑Denied Environments** | 纯 **目标参考帧** 的感知‑估计‑控制闭环：轻量 **目标检测 + 立体深度补全** → **直方图过滤** → **视觉‑惯性状态估计** → **NMPC** + **高阶控制屏障函数**。 | 在城市、森林、建筑内部等 GPS‑Denied 场景下，目标跟随速度 > 50 km/h，保持安全避障，无地图依赖。 |
| **24** | **FORTE: Tactile Force and Slip Sensing on Compliant Fingers for Delicate Manipulation** | 3D‑打印 **鳍形软指**，内部气道提供 **低时延力/滑动感知**；基于压力分布的 **0‑8 N** 力估计误差 **0.2 N**，**100 ms** 内检测滑动。 | 对易碎、滑腻（覆盆子、薯片）等 92% 成功抓取，滑动检测准确率 93%。 |
| **29** | **Situated Haptic Interaction: Exploring the Role of Context in Affective Perception of Robotic Touch** | 通过 **可穿戴振动袖** 传递机器人情感触觉；实验显示视觉情境对触觉情感解读的调制（负面触觉放大负情绪，正面触觉弱化等）。 | 32 人参与，结果表明**情境主导**触觉情感感知，提供 HRI 情感触觉设计参考。 |

**综合观察**：  
- **融合层次从低层感知（原始事件、雷达多普勒）→几何‑光度→高层姿态估计**，趋势是 **直接从原始传感信号推导运动状态**，避免繁冗的特征匹配。  
- **触觉感知正从单点力测向全身模块化皮肤、软指快速滑动检测**，为 “全身感知‑交互” 奠定硬件基础。  

---

### 2. 柔性抓取、可变形目标与生成式形状预测  

| 编号 | 题目 | 关键技术 | 实验与效果 |
|------|------|----------|------------|
| **1**（同上） | 软抓手 + 触觉强化 | TPU 软抓手 + ACT 触觉感知 | 提高伪卵子操作成功率、鲁棒性 |
| **6** | **Robotic Manipulation of a Rotating Chain with Bottom End Fixed** | 通过 **三维立方体同胚** 的配置空间映射，实现 **旋转链** 从静止到第一、二模式的平稳切换。 | 物理实验验证从静止到两个旋转模态的切换成功，适用于 **钻柱** 与 **纱线** 控制。 |
| **10** | **GraspMAS: Zero‑Shot Language‑driven Grasp Detection with Multi‑Agent System** | **三代理系统**（Planner、Coder、Observer）结合 **语言‑到‑动作的零样本推理**；通过代码生成直接在机器人上执行。 | 在两大数据集上显著超越基线，真实机器人与仿真均验证零样本抓取的可行性。 |
| **19** | **DefFusionNet: Learning Multimodal Goal Shapes for Deformable Object Manipulation via a Diffusion‑based Probabilistic Model** | **扩散概率模型** 学习 **目标形状分布**（而非单一目标），解决 **多模态目标** 的形状 Servoing 难题。 | 在制造与外科模拟任务中均展示出多样化、可行的目标形状生成；首次实现生成式可变形目标。 |
| **23** | **MinD: Learning A Dual‑System World Model for Real‑Time Planning and Implicit Risk Analysis** | 双扩散系统：**LoDiff**（低频视觉生成）+ **HiDiff**（高频动作生成），并通过 **DiffMatcher** 同步；单步潜在特征用于控制。 | 在 RL‑Bench 与实际 Franka 任务上分别达到 63% / 60% 成功率，实时率 11.3 FPS；可提前识别 74% 潜在失败，提供安全预警。 |
| **24**（同上） |   |   |   |

**综合观察**：  
- **生成式模型（扩散、Transformer）正从“预测状态”转向“生成目标”**，尤其在可变形物体的多模态目标空间中展现优势。  
- **语言‑到‑动作的零样本抓取** 表明自然语言接口正快速渗透机器人抓取领域。  

---

### 3. 自主学习、动机驱动与生成式世界模型  

| 编号 | 题目 | 创新点 | 实验/评估 |
|------|------|--------|----------|
| **7** | **Robots and Children that Learn Together: Improving Knowledge Retention by Teaching Peer‑Like Interactive Robots** | 引入 **Interactive Reinforcement Learning** 作为机器人教学模型；在真实小学课堂中让儿童教机器人法语词汇与语法。 | 58 名学生实验表明教学机器人组在记忆增益上显著优于自学组，尤其语法任务提升明显。 |
| **11** | **A Motivational Architecture for Open‑Ended Learning Challenges in Robots** | **H‑GRAIL**：层次内在动机 + 目标生成 + 技能学习 + 非平稳环境适应的整体框架。 | 在真实机器人实验中展示了自动生成新目标、学习相应技能并适应环境变化的能力。 |
| **20** | **Learning Physical Systems: Symplectification via Gauge Fixing in Dirac Structures** | **Presymplectification Networks (PSN)** 利用 **Dirac 结构** 将受约束、耗散系统提升到 **非退化辛空间**，随后用轻量 **SympNet** 进行能量守恒预测。 | 在 ANYmal 四足机器人接触动力学上实现了长时段、约束满足的高保真预测。 |
| **23**（同上） |   |   |   |
| **26** | **Multimodal Anomaly Detection with a Mixture‑of‑Experts** | **Mixture‑of‑Experts** 融合 **视觉‑语言模型**（环境）+ **高斯混合回归**（力/运动）并采用 **confidence‑based fusion** 动态挑选最可靠的检测器。 | 在家庭与工业任务上削减 60% 检测延迟，整体异常检测精度提升。 |
| **28** | **CUPID: Curating Data your Robot Loves with Influence Functions** | 基于 **影响函数** 评估每条演示对策略回报的贡献，实现 **数据过滤与增量挑选**。 | 用 < 33% 的筛选后数据即可在 RoboMimic 基准上达到最先进的 diffusion policy 表现；硬件实验进一步证实了鲁棒性。 |

**综合观察**：  
- **内在动机层次结构** 与 **生成式世界模型** 正在被整合，目标生成、策略学习、风险预测三
