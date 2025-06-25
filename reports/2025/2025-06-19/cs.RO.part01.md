# 2025-06-19 · cs.RO · Part 1/1

> 论文数：30 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑19 机器人学（cs.RO）研究动态报告  

**数据来源**：本日 arXiv cs.RO 类下 30 篇论文的标题与摘要（完整列表见下文）。  

**撰写原则**  
- 仅依据摘要内容进行归纳，绝不捏造信息。  
- 专有名词、模型、数据集、算法名称全部保留英文原形。  
- 结构化、层次分明、信息密度高，兼顾科研人员与非专业读者的理解需求。  

---

## Ⅰ. 当日研究热点概览  

| 热点方向 | 涉及论文（编号） | 主要研究动机 |
|----------|----------------|-------------|
| **高维操作与精细操控** | 1、2、9、10、12、18、23、24、28、29 | 机器人在动态、长时序或多臂场景下的高精度抓取、手指协同、力‑运动混合控制以及对模糊指令的鲁棒执行。 |
| **跨模态感知 & 传感器融合** | 1、2、3、5、8、30 | 将视觉、触觉、激光、声学等多源信息融合，以提升定位、异常检测、环境感知的鲁棒性。 |
| **仿真平台与基准** | 4、13、20、21、26 | 为嵌入式 AI、自动驾驶、空间卫星群等提供更真实的物理、通信或交互环境。 |
| **强化学习 / 层次决策在移动平台** | 14、16、22、25 | 通过层次结构、约束采样或主动探索，提高样本效率、鲁棒安全性，尤其在复杂交通、越野、协同决策中。 |
| **特定场景机器人（农业、医疗、空间、辅助视觉）** | 5、7、11、15、17、19、27 | 关注农业机械、内窥胶囊、低轨卫星、视障辅助、腿部驱动器、数字孪生等垂直应用的硬件设计或交互方式。 |
| **新型控制框架与算法** | 6、13、16、17、20、21、25、30 | 引入 Lagrangian Neural Networks、M‑Predictive Spliner、DBSCAN‑约束采样、Edge‑Assisted Evaluation 等新方法，提升规划效率、实时性或可扩展性。 |

总体来看，**“多模态感知 + 任务级别的自适应控制”**是当日最为集中的研究趋势，尤其体现在**高精度、长时序的操作任务**（如多指灵巧操作、双臂协同）以及**对环境不确定性的鲁棒估计**（噪声、遮挡、光照等）上。与此同时，**仿真平台的逼真度提升**以及 **大语言模型 / VLM 与机器人控制的深度耦合** 也在快速发展，为跨域、跨形态的通用机器人奠定基础。

---

## Ⅱ. 代表性工作及其创新要点  

### 1. 高精度、多模态操控框架  

| 编号 | 论文标题 | 关键创新 | 任务/场景 | 实验/效果 |
|------|-----------|----------|-----------|-----------|
| **1** | **KARL: Kalman‑Filter Assisted Reinforcement Learner for Dynamic Object Tracking and Grasping** | - 将 **Kalman filter** 融入 RL 控制回路，实现 6 DOF 不确定姿态的连续估计。<br>- 六阶段 RL curriculum 将运动范围扩大两倍。<br>- 引入 **重试机制** 使政策执行失败后可自动恢复。 | 眼手（EoH）系统的动态目标追踪与抓取，包含目标短时离开视野或快速变化的情形。 | 仿真+真实机器人实验显示抓取成功率显著提升，执行速度加快（相较于前沿系统）。 |
| **2** | **ViTacFormer: Learning Cross‑Modal Representation for Visuo‑Tactile Dexterous Manipulation** | - **Cross‑attention encoder** 融合高分辨率视觉与触觉；<br>- **自回归触觉预测头** 预测未来接触信号。<br>- “easy‑to‑challenging” 课程逐步细化跨模态潜空间。 | 多指手的长程（最高 11 步）精细操作，尤其在视觉遮挡或不确定环境中。 | 在真实基准上成功率提升约 **50 %**，首次实现 2.5 分钟连续 11 步操作。 |
| **9** | **FlowRAM: Grounding Flow Matching Policy with Region‑Aware Mamba Framework for Robotic Manipulation** | - **Dynamic Radius Schedule** 实现感知范围从全局到局部的自适应切换。<br>- 采用 **state‑space model** 保持线性计算复杂度。<br>- **Conditional flow matching** 用确定性向量场回归动作姿态，取代迭代去噪。 | 高精度工业抓取与装配任务（RLBench 基准）。 | 平均成功率提升 **12 %**，推理仅需 <4 步，显著提升速度。 |
| **10** | **ControlVLA: Few‑shot Object‑centric Adaptation for Pre‑trained Vision‑Language‑Action Models** | - **ControlNet‑style** 投影层在保持预训练知识的前提下实现对象中心条件注入。<br>- 零初始化投影层避免破坏原有策略。 | 6 类少样本真实操作（倒水、折叠衣物等），每类仅 10‑20 示教。 | 成功率 **76.7 %**，显著优于需要 100+ 示教的传统方法。 |
| **12** | **CapsDT: Diffusion‑Transformer for Capsule Robot Manipulation** | - **Diffusion‑Transformer** 将视觉+文本映射到机器人控制信号。<br>- 基于磁控机械臂的胶囊机器人系统，构建四层任务数据集。 | 胶囊内镜机器人在胃部的定位与操作。 | 在模拟与真实胃腔实验中取得 **26.25 %** 成功率，突破以往 VLA 在内镜机器人的瓶颈。 |
| **18** | **Human2LocoMan: Learning Versatile Quadrupedal Manipulation with Human Pretraining** | - 跨形体模仿学习框架，统一人类与四足机器人观测/动作空间。<br>- **模块化架构** 支持多模态对齐的共同训练与预训练。 | 6 项家庭任务（单臂、双臂），包括 OOD 场景。 | 成功率整体提升 **41.9 %**，在 OOD 条件下提升 **79.7 %**；人类数据预训练贡献 **38.6 %**（OOD **82.7 %**）提升。 |
| **23** | **An Optimization‑Augmented Control Framework for Single and Coordinated Multi‑Arm Robotic Manipulation** | - **三模态控制**：纯优化、纯力控、混合模式；自动在子任务之间切换。<br>- 将 **力控制** 与 **全局运动规划** 串联，实现长时序、接触丰富的操作。 | 单臂、双臂、多人臂长时序任务（自由空间到接触阶段）。 | 在多种实验任务中展示了在保持精度的同时实现稳健的力‑轨迹协同。 |
| **24** | **Reimagination with Test‑time Observation Interventions: Distractor‑Robust World Model Predictions for Visual Model Predictive Control** | - 在推理阶段检测并 **遮挡/去除** 视觉干扰物，生成“干净”观测供 world model 预测。<br>- 预测后再 **后置恢复** 干扰，实现视觉一致性。 | 视觉模型预测控制中的动作验证（尤其在开放世界出现新奇干扰时）。 | 任务成功率在出现新干扰时提升 **至 3 倍**，显著优于未干预的基线。 |
| **28** | **CodeDiffuser: Attention‑Enhanced Diffusion Policy via VLM‑Generated Code for Instruction Ambiguity** | - **VLM 生成代码** 作为可解释的中间表示；代码驱动 3D 注意力图，消除自然语言歧义。<br>- 基于 **Diffusion Policy** 的动作生成。 | 需要消歧的自然语言指令（例 “挂杯子到杯树”）的多目标操作。 | 在语言歧义、接触丰富以及多物体交互任务上表现显著优于传统端到端模仿学习。 |
| **29** | **Reflective VLM Planning for Dual‑Arm Desktop Cleaning: Bridging Open‑Vocabulary Perception and Precise Manipulation** | - **Reflective VLM** 进行规划、批评、修正的循环；<br>- **Grounded‑SAM2** 进行开放词汇检测；<br>- 记忆增强的 VLM 生成并评估操作序列。 | 桌面清理（碎屑、文具等多样对象）双臂协作。 | 成功率 **87.2 %**，比静态 VLM 提升 **28.8 %**，比单臂基线提升 **36.2 %**。 |

> **共性**：这些工作均围绕 **“跨模态信息融合 + 可解释/可调的控制层”** 展开，分别在感知‑决策‑执行链路的不同节点（感知融合、表示学习、策略解耦、动作生成）提出创新。  

> **差异亮点**：  
> - KARL 通过卡尔曼滤波实现 **姿态连续估计**，专注于动态跟踪与抓取。  
> - ViTacFormer 将 **触觉预测** 引入跨模态学习，强调长时序精细操作。  
> - FlowRAM 用 **流匹配 + 区域感知** 替代传统扩散去噪，显著提升计算效率。  
> - ControlVLA 采用 **ControlNet‑style 投影** 实现少样本快速微调。  
> - Human2LocoMan 强调 **跨形体（人‑四足）模仿**，并展示 OOD 迁移优势。  
> - CodeDiffuser 与 Reflective VLM 则把 **大语言模型 / VLM 生成代码/计划** 作为中间层，实现自然语言到动作的可解释映射。  

---

### 2. 多源感知与低成本硬件平台  

| 编号 | 论文标题 | 创新点 | 适用场景 | 实验/贡献 |
|------|-----------|--------|----------|-----------|
| **3** | **A Low‑Cost Portable Lidar‑based Mobile Mapping System on an Android Smartphone** | - 组合 **Lidar + Android + RTK‑GNSS**，总体硬件成本 < 2000 USD、重量 ~1 kg。<br>- 使用 **NDK** 实现 Lidar‑惯性里程计，统一录制激光、相机、IMU、GNSS。 | 元宇宙、数字孪生、机器人现场测绘等对成本/便携性高度敏感的应用。 | 开源硬件/软件，提供详细校准与同步方案，验证了在多场景下的定位精度。 |
| **5** | **Noise Fusion‑based Distillation Learning for Anomaly Detection in Complex Industrial Environments** | - **HetNet**（异构教师网络）+ **局部‑全局特征融合** + **局部多元高斯噪声生成**，专门处理扰动模式。 | 工业生产线的缺陷检测（视角、姿态、光照多变）。 | 在 MSC‑AD 上指标提升约 **10 %**，在真实工厂环境实现实时、鲁棒检测。 |
| **8** | **Single‑Microphone‑Based Sound Source Localization for Mobile Robots in Reverberant Environments** | - 仅 **单麦克风**，轻量网络（43 k 参数）实时估计距离，随后 **EKF** 完成定位。 | 声源定位（室内、复杂回声环境），降低硬件需求。 | 首次在移动机器人上实现在线单麦克风声源定位，代码已开源。 |
| **30** | **Reproducible Evaluation of Camera Auto‑Exposure Methods in the Field** | - 利用 **BorealHDR** 多曝光数据集的 **图像仿真器**，实现任意曝光时间的离线生成（RMSE < 1.78 %）。 | 摄像头 AE 方法的公平、可复现评测；适用于机器人感知系统的曝光调节。 | 对 8 种 AE 方法进行离线基准，发现传统方法仍是最佳。提供完整硬件平台、采集经验。 |

**趋势**：在 **成本‑可用性‑可复制性** 三维度上，2025 年出现多篇针对**低成本硬件 + 开源软件** 的工作（3、8、30），表明社区正努力降低机器人部署门槛并推动实验可复现性。

---

### 3. 仿真平台、基准与大模型在机器人中的融合  

| 编号 | 论文标题 | 关键贡献 | 目标平台/基准 | 重要发现 |
|------|-----------|----------|---------------|----------|
| **4** | **DualTHOR: A Dual‑Arm Humanoid Simulation Platform for Contingency‑Aware Planning** | - 基于 **AI2‑THOR** 的物理双臂人形仿真，加入 **低层执行失效
