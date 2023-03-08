# 2023-03-02 · cs.RO · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑03‑02 机器人学（cs.RO）每日研究动态报告**  
（共计 48 篇论文，报告遵循“先概括共性 → 再逐篇细述 → 归纳趋势” 的结构，所有专有名词、模型、数据集均保留原文英文）

---

## Ⅰ、热点方向概览

| 方向 | 涉及论文（篇号） | 主体技术 | 关注目标 |
|------|------------------|----------|----------|
| **视觉与几何感知** | 1、13、10、21、20、25、24、30 | 单目/多目形状感知、基于标记的 SLAM、激光深度自监督校正、视觉‑惯性融合、神经渲染不确定性、统一映射、隐式 SDF、阻抗控制 | 高精度、实时、对标定/硬件依赖低、可端到端训练 |
| **机器人操作与抓取** | 1、4、5、9、22、14、26、38、27、31、35、40 | 单目形状推断、滑移检测、通用灵巧抓取、质量分布估计、语言驱动可变形操作、空中RTI、基于潜在动力学的布料平整、运动计划预测、协同规划与控制、学习示教、噪声示教、快速模仿学习 | 通用性、零‑shot/跨类、实时容错、对未知物体/材料的适应 |
| **移动机器人导航 / 路径规划** | 3、6、7、8、11、15、16、18、19、28、32、33、34、36、37、44、45、46、47、48 | 中枢模式发生器（CPG）跑步、弹性绳路径重塑、可微轨迹生成、垂直挑战地形轮式平台、UAV 多机信息式路径、风险感知行星车规划、气球维持定位、分布式协同定位、分布式相对姿态估计、精确空中标记、Legged 竞赛导航、拥挤人群预测、推箱子多机器人、子目标层次导航、接触式拥挤导航、STEP 随机可达性、冲突‑基 MPC、非高斯不确定性控制、管线‑基非高斯风险规划、困难地形行为库 | 高速、鲁棒、跨平台、风险/不确定性感知、可扩展的多机器人协作 |
| **学习、模仿与自我改进** | 2、12、23、27、30、41、43、44、49、50、51 等（实际对应 2、27、35、39、40、41 等） | 预训练视觉‑语言模型（VLM）开放世界操作、范畴论形式化、交互式教育机器人、协同规划‑控制学习、决策导向学习、子模块自适应阻抗、子模最大化路由、物理先验 MPC、风险感知规划、机器人自我改进、快速模仿学习 | 跨域知识迁移、少样本/零样本、可解释/可编辑策略、端到端自监督、与传统模型的融合 |
| **模型与仿真/形式化方法** | 12、29、41、42、46、47、48 | 范畴论、符号代数系统（CAS）碰撞模拟、可微子模优化、凸近似的可达集、非高斯控制、管线‑基风险约束、行为库训练 | 为复杂动力学提供高层次、可验证的数学框架，提升安全性与可分析性 |

> **总体趋势**：2023 年 3 月的 cs.RO 论文呈现“三化”发展——**感知端到端化**（单目、VLM、神经渲染等），**操作跨域化**（从刚体抓取到可变形、语言指令、零‑shot），以及**控制/规划风险感知化**（非高斯不确定性、风险评价、可微规划）。同时，**多机器人协同**和**自我改进**的算法实现逐步从实验室走向真实硬件验证。

---

## Ⅱ、视觉与几何感知——从单目到多模自监督

| 论文号 | 关键贡献 | 方法要点 | 实验与结果 |
|--------|----------|----------|------------|
| **1** *MoSS: Monocular Shape Sensing for Continuum Robots* | 首个 **eye‑to‑hand 单目** 形状感知方案，摆脱立体视觉与昂贵传感硬件 | **MoSSNet**：Encoder‑Decoder 网络，三个平行解码头分别捕获 **空间、长度、轮廓** 信息，随后曲线拟合得到 3D 形状 | 在 2‑段张力驱动软体机器人上实现 **0.91 mm（0.36 %）** 均误差，实时 **70 fps**，无需标记、手工分割或相机标定 |
| **13** *Marker‑based Visual SLAM leveraging Hierarchical Representations* | 将 **fiducial markers** 用作 **层次语义约束**，提升 VSLAM 的几何与语义完整性 | 单目相机 + 识别标记 → 构建 **墙、走廊、房间** 的层次拓扑；在位姿估计中加入 **拓扑约束** | 真实机器人实验显示定位误差明显低于传统标记 SLAM，且生成的地图可与 **LiDAR SLAM** 相媲美 |
| **10** *Self‑Supervised Depth Correction of Lidar Measurements from Map Consistency Loss* | 引入 **点云映射一致性损失**，在**无标注真实深度**情况下自监督校正消费级激光雷达误差 | 利用同一场景的多视角点云，构造 **map‑consistency** 损失，训练深度校正网络；提供室内走廊数据集（带精确定位） | 校正后点云偏差显著降低，定位漂移同步减小；代码与数据集公开 |
| **21** *Robust, High‑Precision GNSS Carrier‑Phase Positioning with Visual‑Inertial Fusion* | 将 **GNSS carrier‑phase**（亚厘米级） 与 **VIO** 融合，解决城市峡谷等遮挡环境 | EKF 框架内 **整数模糊解** 与 VIO 对齐；额外提出 **GNSS‑antenna‑to‑IMU** 外参标定方法 | 实验表明在严重遮挡情况下定位误差低于 **RTKLIB**，整数解成功率与 RMSE 均有显著提升 |
| **20** *NeU‑NBV: Next Best View Planning Using Uncertainty Estimation in Image‑Based Neural Rendering* | 用 **神经渲染不确定性** 指导 **下一视角** 采集，实现 **无地图、信息最大化** 的 NBV 规划 | 基于 **NeRF**（隐式神经渲染）估计像素‑级不确定性；选择最大不确定视角进行拍摄并迭代更新 | 在合成与真实场景中均比随机或基于信息增益的基线取得更高的场景重建精度 |
| **25** *Canonical mapping as a general‑purpose object descriptor for robotic manipulation* | 提出 **canonical mapping**，一次训练得到可直接用于 **6‑DoF 位姿、类别、形变** 等多任务的统一表示 | 自动化数据生成 + 预训练 **Canonical Mapping Network**；通过一次前向即可得到多种下游表示 | 两臂机器人实验验证在抓取、放置、分类等任务上表现稳健，显著降低对手工标注的依赖 |
| **24** *Continuous Implicit SDF Based Any‑shape Robot Trajectory Optimization* | 将机器人整体视为 **隐式 Signed Distance Field (SDF)**，实现 **任意形状** 的连续碰撞检测与轨迹优化 | 采用 **零层集** 表示机器人表面；再用另一个隐式函数 **lazy‑SDF** 计算 swept‑volume 距离；利用空间‑时间 连续性提升效率 | 在仿真与真实平台（非凸机器人）上展示出比传统离散网格更快的收敛与更精细的碰撞评估 |
| **30** *Nonlinear Subsystem‑based Adaptive Impedance Control of Physical Human‑Robot‑Environment Interaction* | 针对 **7‑DoF 上肢外骨骼**，设计 **子系统自适应阻抗控制**，实现宽 **Z‑width**（可渲染阻抗范围） | 将整机拆分子系统，各自独立调节阻抗；采用 **虚拟稳定性** 证明整体系统在接触时的鲁棒性 | 实验显示在多种虚拟质量环境下保持稳定，Z‑width 明显扩大，适用于复杂远程/虚拟交互 |
| **43** *Data‑efficient, Explainable and Safe Box Manipulation* | 将 **物理先验** 融入 **MPC**，实现 **可解释、数据高效、安全** 的箱体搬运 | 先验包括质量、摩擦、几何；利用这些先验约束优化问题，使得解的物理意义清晰且搜索空间小 | 在真实机器人平台上对比纯学习方案，学习数据量下降约 70%，且安全约束几乎不被突破 |

### 小结
- **单目感知**（MoSS、Marker‑SLAM）正快速取代昂贵的多目/硬件系统，核心在于 **encoder‑decoder** 或 **层次约束** 的深度学习建模。  
- **自监督校正**（LiDAR map‑consistency、NeRF 不确定性）解决了 **缺少标注** 的痛点，展示了利用多视角自然重复的 “数据自循环”。  
- **统一的几何表示**（隐式 SDF、canonical mapping）为 **跨任务感知** 打下基础，尤其适配于 **柔性抓取** 与 **复杂碰撞** 的后续规划。

---

## Ⅲ、机器人操作与抓取——从刚体到柔软、从标记到语言

| 论文号 | 任务场景 | 关键技术 | 主要实验 |
|--------|----------|----------|----------|
| **4** *Learning to Detect Slip through Tactile Estimation of the Contact Force Field and its Entropy* | 实时 **滑移检测**（抓取防滑） | 使用 **GelSight Mini** 光学触觉，提取 **熵特征**；分类模型（多种数据驱动算法） | 10 类常见物体、不同负载、纹理 → 最佳模型 **95.61 %** 正确率，随后在动态抓取实验中成功避免滑移 |
| **5** *UniDexGrasp: Universal Robotic Dexterous Grasping via Learning Diverse Proposal Generation and Goal‑Conditioned Policy* | **多指灵巧抓取**（点云 → 抓姿） | 两阶段：① **概率抓姿生成**（旋转/平移/关节分解），② **目标条件化抓取执行**（状态归一化、课程学习、教师‑学生蒸馏） | 在千余对象上 **成功率 >60 %**，显著优于所有基准，且几乎没有泛化差距 |
| **9** *Active Mass Distribution Estimation from Tactile Feedback* | 通过 **触觉** 估计 **刚体质量分布**（用于装配、搬运） | **顺序估计** + **动作选择规则**（基于离散动力学解析）; 采用可重构块体实验验证 | 在 10% 误差左右（≈10%）内估计质量分布，基准误差 18‑68% |
| **22** *Learning Language‑Conditioned Deformable Object Manipulation with Graph Dynamics* | **可变形物体** 操作（如布料、软体） | **Transformer** 跨模态网络 + **可见连通图**（处理非线性动力学） | 在仿真与真实机器人上对未见指令/任务的成功率 **87.2 %**，推理时间比最先进方法快 **75.6 %** |
| **26** *PlaNet‑ClothPick: Effective Fabric Flattening Based on Latent Dynamic Planning* | 布料 **平整**（pick‑and‑place） | 改进 **PlaNet** 潜在动态模型，限制 **拾取空间** 于布料遮罩，专门轨迹工程 | 在仿真中超越视觉规划和策略学习；参数量与推理时间均低于现有基准 |
| **38** *Predicting Motion Plans for Articulating Everyday Objects* | **关节式对象**（门、抽屉、马桶盖）操作 | **ArtObjSim** 仿真环境 + **SeqIK+θ₀** 动作计划表示 → 直接 **预测** 运动轨迹 | 与搜索‑基和纯学习方法相比，计划速度更快、精度更高 |
| **14** *Autonomous Reflectance Transformation Imaging by a Team of UAVs* | 在 **历史建筑** 中进行 **RTI**（多光源摄影） | 两架 **多旋翼 UAV** 同步控制、已知光源方向、相机位姿 | 成功在难以进入的空间完成 RTI，展示 UAV 在精细视觉捕获上的潜力 |
| **2** *Open‑World Object Manipulation using Pre‑trained Vision‑Language Models* | **开放世界抓取**（机器人从语言指令理解全新对象） | **MOO** 框架：利用 **预训练 VLM** 提取语言/图像中的目标信息，条件化机器人策略 | 在真实移动机械臂上实现 **zero‑shot** 抓取新物体；同样可扩展至指点、导航等多模输入 |
| **31** *iART: Learning from Demonstration for Assisted Robotic Therapy Using LSTM* | **康复辅助**（3D 轨迹跟随） | 基于 **LSTM** 的 **示教学习**，一次 2 分钟演示 → 轨迹无关的通用模型 | 平均预测精度 **91.41 %**，实时提供稳定辅助 |
| **35** *Programmatic Imitation Learning from Unlabeled and Noisy Demonstrations* | **噪声示教** 下的 **程序化模仿学习** | **PLUNDER**：EM 框架 + **概率程序综合**，同时推断缺失动作标签与程序化策略 | 在五个噪声任务上实现 **95 %** 匹配率，较最佳基线提升 **19 %**，任务成功率提升 **17 %** |
| **40** *Teach a Robot to FISH: Versatile Imitation from One Minute of Demonstrations* | **快速模仿学习**（小于 1 分钟示教） | **FISH**：弱基线 + 自适应奖励学习 → **残差策略** 更新 | 在 9 项任务上平均成功率 **93 %**，训练时间仅 **≤20 min**，兼容多机器人形态与视角 |
| **39** *Self‑Improving Robots: End‑to‑End Autonomous Visuomotor RL* | **自我改进**（从少量专家示教到自主迭代） | **MEDAL++**：从示教学习奖励函数 → **做‑与‑撤** 双方向自我练习；端到端视觉输入 | 在模拟 EARL 基准上比最先进视觉
