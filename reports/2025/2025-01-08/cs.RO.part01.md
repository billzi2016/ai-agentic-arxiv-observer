# 2025-01-08 · cs.RO · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑01‑08 cs.RO 研究动态报告  

目录  
1️⃣ 热点方向概览  
2️⃣ 代表性工作及其核心贡献  
 2.1 多机器人感知与协同决策  
 2.2 可微分时序逻辑与约束‑奖励学习  
 2.3 大语言模型 / 零‑shot 通用机器人能力  
 2.4 传感融合、密集映射与新型里程计  
 2.5 人机交互、可解释性与安全反馈  
3️⃣ 新颖方法逐篇解读（19 篇）  
4️⃣ 值得关注的趋势与未来展望  

---  

## 1️⃣ 热点方向概览  

| 方向 | 涉及论文 (编号) | 关键技术关键词 |
|------|----------------|----------------|
| 多机器人感知、决策与共识 | 1, 7, 6 | GNN、空间–时间图、 swarm‑inspired consensus、Markov Decision Process、物理参数自适应 |
| 可微分规格、约束驱动的 RL | 2, 3, 17 | Signal Temporal Logic (STL)、mask‑based parallelism、Lagrangian constraints、Conformal Prediction |
| 大语言模型 / 零‑shot通用机器人 | 5, 15, 13, 14 | Video2Code、Policy Code、跨模态对齐、FrontierNet、Synthetic‑data‑only learning |
| 传感融合与密集映射 | 4, 14, 19, 11 | LiDAR‑Inertial Odometry、Neural Fields、Visual‑only frontier extraction、Steganographic motion encoding |
| 人机交互、用户研究与安全评估 | 12, 16, 18, 9, 8 | 机器人导盲犬、Mental Model Mismatch、Diary Robot、野生动物观测、空域冲突分配 |
| 综述与方法论梳理 | 10 | Rolling‑contact 路径规划综述 |

**总体趋势**  
- **“通用基础模型 + 任务特化”** 正在成为主流：RoboPro、FuSe、FrontierNet 等工作展示了大模型在感知、规划、控制层面的零‑shot迁移能力。  
- **安全与可解释性并重**：从约束‑奖励 (CaR) 到基于人类稀疏反馈的 Conformal Prediction，再到“心理模型不匹配”度量，安全约束的学习方式日趋多样化且更具理论保障。  
- **深度融合感知**：将几何‑kinematic 信息与神经场、甚至语言描述统一的尝试（KN‑LIO、CRSG、Steganography）表明机器人正从“单一传感”向“跨模态认知”转变。  
- **合成数据与仿真‑到‑实配套**：MobileH2R 通过大规模合成人类动作实现手递交互，证明了“无需真实示教即可学习”的可行性，这将大幅降低机器人学习的成本门槛。  

---  

## 2️⃣ 代表性工作及其核心贡献  

### 2.1 多机器人感知与协同决策  

- **[1] GNN‑based Decentralized Perception in Multirobot Systems for Predicting Worker Actions**  
  - **贡献**：首次将空间图（机器人局部环境）与时间序列信息在 **GNN** 框架下进行分布式共享，并利用 **swarm‑inspired consensus** 达成跨机器人对人类动作的统一解释。实验表明，机器人数量与时间窗口的增加均显著提升预测精度，同时共识机制提升了系统在动态工业场景中的鲁棒性。  
  - **创新点**：去中心化图构建 + 全局时间‑空间融合 + 共识决策，面向真实工业协作的安全预测。  

- **[7] OpenIN: Open‑Vocabulary Instance‑Oriented Navigation in Dynamic Domestic Environments**  
  - **贡献**：引入 **Carrier‑Relationship Scene Graph (CRSG)**，通过大语言模型 (LLM) 提供的常识推理，对“携带关系”进行实时更新，实现对同类多实例对象的定位与导航。将实例导航建模为 **Markov Decision Process**，决策时结合 **LLM** 的语言常识与视觉‑语言相似度。实验证明，在 Habitat 长序列任务上显著缩短寻找移动目标的时间，并已在真实家居机器人上部署。  
  - **创新点**：开放词汇 + 动态场景图 + LLM‑驱动的决策层，解决了家庭环境中“哪些杯子被谁拿走”这一实例级难题。  

- **[6] Bridging Adaptivity and Safety (BAS) for Agile Collision‑Free Locomotion**  
  - **贡献**：在 **ABS** 框架上加入 **物理参数估计器**、 **Reach‑Avoid (RA) 值网络** 与 **两阶段策略切换**（敏捷+恢复），实现对未知/时变动力学（如湿滑地面、负载变化）的自适应安全行走。实际机器人实验表明，在未知物理条件下碰撞率降低 2.36×，速度提升 19.8%。  
  - **创新点**：将参数自估与安全价值函数联结，使敏捷控制能够在未知动态环境中保持安全。  

### 2.2 可微分时序逻辑与约束‑奖励学习  

- **[2] STLCG++: A Masking Approach for Differentiable Signal Temporal Logic Specification**  
  - **贡献**：提出 **mask‑based并行化** 的 STL 可靠度（robustness）计算和反向传播方式，使评估时间复杂度从递归 O(T) 降至 **O(1)** 并实现 **>1000×** 的加速。进一步引入 **interval‑bound smoothing**，实现对时间窗口端点的可微分，从而可直接用于 **trajectory optimization** 与 **deep RL** 等梯度驱动任务。提供 **JAX** 与 **PyTorch** 两套库，降低集成门槛。  
  - **创新点**：彻底打破 STL 计算的时序瓶颈，为时空约束的端到端学习提供了高效工具。  

- **[3] Constraints as Rewards: Reinforcement Learning for Robots without Reward Functions**  
  - **贡献**：把任务目标表述为一组 **不等式约束**（Constraints），利用 **Lagrangian** 方法将约束转化为隐式奖励（CaR）。在六轮‑可伸缩‑轮式机器人 **站立‑起** 任务上，证明该方法在无需人工调参的情况下自动平衡多目标，并超越传统手工奖励的学习效果。  
  - **创新点**：从根本上消除 **reward engineering**，使用 **约束‑奖励** 统一多目标权衡，提升了学习的可解释性与可迁移性。  

- **[17] Learning Robot Safety from Sparse Human Feedback using Conformal Prediction**  
  - **贡献**：利用 **二元人类标签**（安全/不安全）并结合 **Conformal Prediction**，在潜在空间中构建 **安全置信区域**，该区域在给定误差容忍率下保证包含一定比例的未来错误。系统可在四旋翼飞行任务中实时发出安全警告，随后通过避开该区域实现 **模型预测控制器** 的安全提升（30 场实验，碰撞率显著下降）。  
  - **创新点**：提供 **统计保证**（误报率上界）的安全屏障，且仅需极少的人类标注，兼具样本效率与安全可解释性。  

### 2.3 大语言模型 / 零‑shot 通用机器人能力  

- **[5] Robotic Programmer (RoboPro): Video‑Instructed Policy Code Generation**  
  - **贡献**：构建 **Video2Code** 管线，将网络视频转化为 **可执行政策代码**（API 调用），进而通过 **大型语言模型**（LLM）生成机器人操作脚本。RoboPro 在 **RLBench** 零‑shot任务上成功率比 **GPT‑4o** 提高 **11.6%**，并接近监督训练基线；对不同机器人 API、技能库的适配表现出强鲁棒性。  
  - **创新点**：把 **视频 → 代码 → 行动** 的闭环实现零‑shot跨平台操控，显著降低了获取运行时代码的成本。  

- **[15] Beyond Sight: Finetuning Generalist Robot Policies with Heterogeneous Sensors via Language Grounding**  
  - **贡献**：提出 **FuSe**，通过 **多模态对比损失** 与 **语言生成损失** 将 **视觉、触觉、听觉** 融合至已有的 **通用机器人策略**（包括 diffusion‑based 与 VLA 模型），实现零‑shot的 **多感官任务**（如手套触摸、声源定位）以及 **跨模态提示**。实验证明在真实环境中成功率提升 **>20%**。  
  - **创新点**：以 **自然语言** 为跨模态桥梁，实现 **异构传感器** 的快速微调，突破了仅依赖大规模视觉‑动作对齐的瓶颈。  

- **[13] MobileH2R: Learning Generalizable Human‑to‑Mobile‑Robot Handover Exclusively from Scalable and Diverse Synthetic Data**  
  - **贡献**：全流程在仿真中产生 **多样化全身人类动作**，自动生成 **安全示教**，并用 **4D imitation learning** 将大规模示教压缩为 **闭环基座‑手臂协同策略**。在真实机器人上相较基线提升 **≥15%** 成功率，验证 **合成数据‑唯一** 学习的可行性。  
  - **创新点**：首次在 **移动机器人手递交** 场景中完全摆脱真实示教，仅凭合成数据实现高性能迁移。  

- **[14] FrontierNet: Learning Visual Cues to Explore**  
  - **贡献**：使用 **单目 RGB + 深度先验**，通过 **FrontierNet** 同时 **预测前沿位置** 与 **信息增益**，实现不依赖 3D 全局地图的 **视觉‑only 前沿探索**。在仿真与真实实验中，早期探索效率提升约 **15%**。  
  - **创新点**：从 “地图‑驱动” 向 “视觉‑驱动” 转变，降低了对高质量 SLAM 的依赖。  

### 2.4 传感融合、密集映射与新型里程计  

- **[4] KN‑LIO: Geometric Kinematics and Neural Field Coupled LiDAR‑Inertial Odometry**  
  - **贡献**：将 **几何运动学** 与 **神经场（Neural Field）** 紧密耦合，提出 **半耦合** 与 **全耦合** 两种 **Kinematic‑Neural LIO** 架构。通过 **在线 SDF 解码 + 迭代误差状态 Kalman Filter** 融合激光与惯性数据，实现 **高动态** 场景下姿态估计与 **稠密 SDF 地图** 同步输出。实验在多LiDAR 异步输入下，姿态误差与纯 LiDAR 方法持平或更优，且稠密映射精度显著提升。  
  - **创新点**：首次在 **LIO** 中引入 **神经场**，实现状态估计与密集映射的双向信息流。  

- **[11] Cyber‑Physical Steganography in Robotic Motion Control**  
  - **贡献**：将 **信息隐藏 (steganography)** 融入机器人运动控制：通过 **环境刺激** 编码消息，使机器人运动轨迹在不显著偏离期望行为的前提下携带信息。实验在多任务模拟中验证了 **完整性** 与 **隐蔽性** 的平衡。  
  - **创新点**：开创 **机器人运动** 作为信息载体的隐写渠道，提供了新型的 **物理层安全** 手段。  

- **[19] Human Grasp Generation for Rigid and Deformable Objects with Decomposed VQ‑VAE**  
  - **贡献**：改进 **Decomposed VQ‑VAE（DVQ‑VAE‑2）**，对手部进行 **部件级别** 编码并使用 **双阶段解码**（抓取类型 → 抓取位置），配合 **Mesh UFormer** 与 **法向量引导位置编码**，显著提升对 **刚体与可变形物体** 的抓取质量。相较 SOTA 在四大基准上提升 **≈14.1%**（抓取质量）以及 **2.23%/5.86%** 在 **接触距离 / 质量指标** 上的提升。  
  - **创新点**：将 **手部部件分解** 与 **网格层级特征** 结合，实现更细粒度的人体‑物体交互建模。  

### 2.5 人机交互、可解释性与安全评估  

- **[12] Understanding Expectations for a Robotic Guide Dog for Visually Impaired People**  
  - **贡献**：通过对 18 位 BVI（盲人/弱视）用户的访谈与实验（使用四足机器人），提炼出 **学习型控制器、刚性把手、渐进转向、语义化交互** 等关键设计需求，并指出 **电池、维护、天气** 为实际部署的主要痛点。为后续机器人导盲犬的 **硬件‑算法‑交互** 统一设计提供了经验数据。  

- **[16] Improving Human‑
