# 2025-11-14 · cs.RO · Part 1/1

> 论文数：25 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2025‑11‑14 cs.RO（机器人学）当日研究动态报告  

**报告结构**  
1. 热点方向概览  
2. 代表性工作（按研究主题分组）  
3. 新颖方法与技术细节  
4. 值得关注的趋势与未来展望  

> 本报告全部基于提供的论文标题与摘要，未进行任何外部推断。所有专有名词、模型名称、数据集名称均保持原文英文。  

---

### 1. 热点方向概览

| 主题 | 涉及论文 | 关键技术关键词 |
|------|----------|----------------|
| 环境感知与自动化现场采样 | [1] WetExplorer | 移动机器人、RTK 融合、深度感知、全自动 GHG 采样 |
| 多机器人协作与群体形态控制 | [2] Flow‑Matching Co‑Generation、[5] 动态重构 Swarm、[17] GPU‑加速 Coverage、[24] MATT‑Diff | 生成式接触规划、匿名多机器人运动、统计推断/流匹配、扩散策略 |
| 仿生/新型机械结构（根形锚、柔性抓取） | [3] Tip‑Extending Anchors、[10] Sashimi‑Bot | 机械根系插入、软体驱动、体积可变剖析 |
| 高维灵巧操控与数据获取 | [4] Dexterous Transfer、[8] AdaptPNP、[9] Humanoid Badminton | 手‑到‑手迁移、视觉‑语言‑动作（VLA）规划、全身强化学习 |
| 多模态感知（视觉‑语言‑触觉） | [11] VLA Benchmark、[13] SimTac、[16] TLV‑CoRe、[21] LLM＋3D Vision、[25] VISTAv2 | Foundation Model、仿真触觉、跨模态对齐 |
| 以模型为中心的导航/规划 | [6] ReL‑NWM、[19] SPACER、[20] Volumetric Ergodic Control、[24] MATT‑Diff | 代表性潜在世界模型、偏好条件成本图、体积覆盖、扩散动作生成 |
| 自动驾驶系统验证与协同 | [7] CIVAT、[12] CARLA+ROS2、[15] 认证方法、[22] LAVQA | V2V/V2I、共享自治、延迟感知 VQA |
| 水下认知与 SLAM 进阶 | [23] AUCS | 多传感融合、Soar 认知架构 |
| 政策评估与仿真加速 | [18] Video World Models、[17] GPU 统计推断 | 行动‑条件视频生成、GPU 并行 |
| 记忆‑驱动的非马尔可夫任务 | [14] LIBERO‑Mem、[14] Embodied‑SlotSSM | 对象‑中心记忆、Slot‑Centric 结构 |

总体来看，**“从单机向群体、从感知向交互、从模型到真实闭环”** 是本批次论文的主线。多机器人协同、仿生结构、跨模态大模型以及基于生成式模型的高效规划/评估是最为热烈的研究热点。

---

### 2. 代表性工作（按主题分组并逐篇概述）

#### 2.1 环境感知与自动化现场采样  
- **[1] WetExplorer: Automating Wetland Greenhouse‑Gas Surveys with an Autonomous Mobile Robot**  
  - **核心贡献**：首次将完整的温室气体（GHG）采样工作流全自动化，构建了低压履带移动平台、厘米级升降定位、双 RTK 融合定位、障碍规避规划以及基于深度学习的姿态感知四大模块。  
  - **关键实验**：室外定位误差均值 1.71 cm，视觉姿态估计平移误差 7 mm、旋转误差 3°；完整定位误差 ≤ 70 mm 的采样舱放置。实现了高频、多点、长时序的湿地 GHG 数据采集。

#### 2.2 多机器人协作与群体形态控制  
- **[2] Collaborative Multi‑Robot Non‑Prehensile Manipulation via Flow‑Matching Co‑Generation**  
  - **创新点**：提出“flow‑matching co‑generation”生成接触形式与操作轨迹；结合匿名多机器人运动规划，实现机器人层级与对象层级统一决策；在复杂仿真环境中超越传统规划基准。  
- **[5] Dynamic Reconfiguration of Robotic Swarms: Coordination and Control for Precise Shape Formation**  
  - **创新点**：基于几何公式的全局路径规划，映射到物理控制、定位与地图，实现任意形状的平滑切换；解决了测量误差与动态控制对大规模形态转换的瓶颈。  
- **[17] Scalable Coverage Trajectory Synthesis on GPUs as Statistical Inference**  
  - **创新点**：把覆盖运动规划重新表述为流匹配的统计推断问题，统一 KL 与 Sinkhorn 距离并引入 LQR；通过 GPU 并行化实现对高维轨迹梯度的瞬时计算，显著提升计算速度。  
- **[24] MATT‑Diff: Multimodal Active Target Tracking by Diffusion Policy**  
  - **创新点**：利用扩散模型学习多模态（视觉+高斯目标估计）的主动多目标跟踪策略；通过专家规划数据（探索、跟踪、再捕获）生成多模态行为；在未知目标数量与动态情况下表现优异。

#### 2.3 仿生/新型机械结构  
- **[3] Terradynamics and design of tip‑extending robotic anchors**  
  - **核心发现**：通过对根系“尖端延伸”机制的细粒度 terradynamics 分析，总结四条提升“拔出‑插入力比”的设计原则（深度延伸、发毛突起、近垂直、多个小锚），并实现 300 g、锚入 45 cm、拔出 120 N 的软体机器人原型，验证在松散火星土壤模拟剂中的 40:1 锚‑重量比。  
- **[10] Sashimi‑Bot: Autonomous Tri‑manual Advanced Manipulation and Cutting of Deformable Objects**  
  - **创新点**：三机器人协同完成生鱼片的整形‑持刀‑切割‑拾取全过程；结合深度强化学习、内手工具形变与切割以及视觉/触觉闭环，实现对天然、滑腻且弹塑性不确定的鱼肉的鲁棒切割。

#### 2.4 高维灵巧操控与数据获取  
- **[4] Dexterous Manipulation Transfer via Progressive Kinematic‑Dynamic Alignment**  
  - **核心思路**：先做“运动学匹配”把人手演示映射到多指机械手的主要控制信号；再通过残差策略学习动态细化（动作空间重标、拇指引导初始化），最后在腕部轨迹上保留语义一致性。实现 73% 的转移成功率，极大降低对大规模真实数据的需求。  
- **[8] AdaptPNP: Integrating Prehensile and Non‑Prehensile Skills for Adaptive Robotic Manipulation**  
  - **系统结构**：基于视觉‑语言模型（VLM）生成高层计划骨架；数字孪生中间层预测目标姿态；控制模块执行并在执行期间持续回馈 VLM 进行在线重规划。成功实现了抓握、推、滑、摆动等混合技能的统一框架。  
- **[9] Humanoid Whole‑Body Badminton via Multi‑Stage Reinforcement Learning**  
  - **训练流程**：三阶段课程（步法、精准挥拍、任务微调）让机器人的腿部与手臂同步产生击球动作；两种实现：基于 EKF 的弹道预测与无需显式预测的端到端策略；真实机器人实现 19.1 m/s 的出球速、4 m 的回球落点，展示了全身动态交互的可行性。

#### 2.5 多模态感知（视觉‑语言‑触觉）与基础模型评估  
- **[11] Experiences from Benchmarking Vision‑Language‑Action Models for Robotic Manipulation**  
  - **评测框架**：对 ACT、OpenVLA‑OFT、RDT‑1B、π₀ 四种 VLA 模型在 ALOHA Mobile 平台上进行四维度评估（准确性/效率、分布外适应性、语言指令遵循、计算成本）。发现 π₀ 在 OOD 场景下鲁棒性最佳，ACT 在 ID 场景下最稳定；系统性剖析了近抓、提前释放、长时序漂移等共性失效模式。  
- **[13] SimTac: A Physics‑Based Simulator for Vision‑Based Tactile Sensing with Biomorphic Structures**  
  - **技术要点**：粒子式变形模型 + 光场渲染 + 机械响应预测网络，实现对生物形态（指尖、猫爪、象鼻）触觉传感器的全流程仿真；在物体分类、滑移检测、接触安全评估等 Sim2Real 任务上取得显著提升。  
- **[16] Collaborative Representation Learning for Alignment of Tactile, Language, and Vision Modalities**  
  - **核心方法**：基于 CLIP 的 TLV‑CoRe 融合框架，引入 Sensor‑Aware Modulator 消除不同触觉传感器的特征冗余，使用去相关学习剔除无关特征；通过 Unified Bridging Adapter 增强三模态统一空间的交互；提出 RSS（Robustness‑Synergy‑Stability）评估体系。实验显示跨传感器、跨任务的表示学习提升显著。  
- **[21] Large Language Models and 3D Vision for Intelligent Robotic Perception and Autonomy**（综述）  
  - **覆盖范围**：LLM 与 3D 感知的融合生态，涵盖 3D 重建、零样本分割、文本到 3D 生成、语言驱动的操作；提出跨模态对齐、实时推理、适配架构等关键挑战，为后续系统设计提供路线图。  
- **[25] VISTAv2: World Imagination for Indoor Vision‑and‑Language Navigation**  
  - **创新点**：基于 Conditional Diffusion Transformer 预测 egocentric 未来视图并映射到在线价值图，价值图再与传统路径规划分数融合，实现对指令的风险感知与可达性评估；采用 VAE 潜空间加稀疏解码，在单张消费级 GPU 上实时运行；在 MP3D 与 RoboTHOR 上显著提升导航成功率。

#### 2.6 以模型为中心的导航/规划与覆盖  
- **[6] Efficient Image‑Goal Navigation with Representative Latent World Model (ReL‑NWM)**  
  - **方法概览**：直接在 DINOv3 预训练的高层语义潜空间中进行预测和规划，省去像素级重建；在该潜空间中融合动作信号与历史上下文，实现高效轨迹预测；在 Unitree G1 上部署，验证了计算与鲁棒性优势。  
- **[19] Terrain Costmap Generation via Scaled Preference Conditioning (SPACER)**  
  - **核心思想**：利用合成数据训练的全地形成本图模型，在测试时通过用户给定的“scaled preference”快速调节相对代价，实现兼顾跨地形泛化与即时任务适配；在五个不同环境的全局路径规划中取得最低 regret。  
- **[20] Volumetric Ergodic Control**  
  - **技术突破**：将传统点状遍历的遍历控制推广至体积化状态表示，保持遍历收敛性且只增加微小计算开销；支持任意体积感知模型（传感器视场、机械臂几何等），在搜索与机械擦除实验中提升覆盖效率 2 倍以上。  

#### 2.7 自动驾驶系统验证与协同  
- **[7] Miniature Testbed for Validating Multi‑Agent Cooperative Autonomous Driving (CIVAT)**  
  - **系统构成**：1:15 规模的城市模型、配备传感器的微型车辆、带感知/边缘计算/通信的智能路侧基础设施；通过共享 Wi‑Fi + ROS2 实现 V2V/V2I 交互；展示了路侧感知 + 路口管理的端到端协同。  
- **[12] Simulating an Autonomous System in CARLA using ROS 2**  
  - **贡献**：在 CARLA 中完整实现 Formula Student UK Driverless 2025 竞赛车辆的感知‑规划‑控制堆栈（360° LiDAR、双目相机、GNSS、IMU），并在实际硬件（Jetson AGX Orin、Helios 16P）上成功迁移；验证了 35 m 以内对赛道锥体的高可靠检测。  
- **[15] A Comparative Evaluation of Prominent Methods in Autonomous Vehicle Certification**  
  - **工作内容**：系统化梳理了瑞典 Vision Zero 背景下的自动驾驶认证方法，构建了认证流程管线并指出各方法适配的阶段、角色与应用领域，为标准制定提供参考。  
- **[22] LAVQA: A Latency‑Aware Visual Question Answering Framework for Shared Autonomy in Self‑Driving Vehicles**  
  - **核心创新**：引入 Latency‑Induced Collision Map (LICOM) 将网络延迟与空间不确定性实时映射；在 CARLA 中的闭环仿真表明，碰撞率相较于不考虑延迟的基线降低 8 倍，展示了人机共享决策的安全增益。

#### 2.8 水下认知与 SLAM 进阶  
- **[23] Autonomous Underwater Cognitive System for Adaptive Navigation: A SLAM‑Integrated Cognitive Architecture**  
  - **系统特点**：将传统多传感 SLAM（SONAR、LiDAR、IMU、DVL）与基于 Soar 的认知框架相融合，实现语义感知、动态/静态对象辨别、适应性传感器管理与长期地图一致性；通过记忆‑推理模块降低误闭环概率，提升深海自主潜航的安全与可靠性。

#### 2.9 政策评估与仿真加速  
-
