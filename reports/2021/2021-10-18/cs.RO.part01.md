# 2021-10-18 · cs.RO · Part 1/1

> 论文数：18 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑10‑18 cs.RO（机器人学）研究动态报告  
**来源：arXiv 第 1/1 部分，共 18 篇论文**  

---

## 一、热点方向概览

| 方向 | 涉及论文 | 研究热点 |
|------|----------|----------|
| **柔性/可变形对象的感知与操控** | 1、5、14、16 | 关键点检测、低成本触觉、软材料驱动、主动敲击采样 |
| **面向对象的 SLAM 与地图构建** | 2、7、13 | 四元体（quadric）特征、视觉‑SLAM融合、可见性图动态更新 |
| **高层次任务规划（含时序约束）** | 3、4、6、8、9、11、12、13 | 形式化时序逻辑、强化学习、局部‑全局融合、软刚体约束 |
| **部分可观测/不确定环境中的决策** | 3、4、6、11、12、17 | 软约束、概率推断、贝叶斯信念更新、通信不确定性 |
| **人机交互、信任与社交感知** | 10、17、18 | 双向信任模型、语义数据关联、社交线索融合 |
| **定位、导航与测距的深度学习提升** | 15 | GNSS 多路径误差的神经网络校正 |

> **总体趋势**：传统几何/控制方法与深度学习、概率推理的深度融合；从“单一机器人‑单任务”向“多模态感知‑多机器人协作‑复杂时空约束”迁移；仿真‑真实世界迁移（synthetic‑to‑real）与端到端学习愈发成熟。

---

## 二、代表性工作详细解读  

### 1. 柔性/可变形对象的感知与操控  

| 编号 | 论文标题 | 核心贡献与方法 | 任务场景与实验 |
|------|----------|----------------|----------------|
| **1** | *Keypoint‑Based Bimanual Shaping of Deformable Linear Objects …* | - 提出 **keypoint detection network**，将可变形线形物体（DLO）建模为**运动学多体系统**；<br>- 使用 **goal‑conditioned policy** 在关键点空间学习重排；<br>- **层次化动作框架**：高层任务规划 + 低层运动控制，两种原语实现 **粗‑细** 操作；<br>- 不依赖形变属性的在线重规划，提升对环境约束的鲁棒性。 | 双臂机器人对绳线/电缆等 DLO 进行指定形状的塑形；在真实场景的实验表明关键点表征精度高且对不确定约束鲁棒。 |
| **5** | *A Tactile‑enabled Grasping Method for Robotic Fruit Harvesting* | - 将 **低成本触觉传感硬件** 与 **深度学习** 融合；<br>- 采用 **4‑finger 多自由度软抓手**，实现独立指尖控制；<br>- 通过触觉信号区分 **障碍干扰** 与 **目标水果**，实现对外来物的自适应避让。 | 在果园采摘实验中，机器人能够在存在枝叶、叶片等干扰的情况下可靠抓取水果，展示了对抓取场景的强适应性。 |
| **14** | *Trajectory Optimization for Thermally‑Actuated Soft Planar Robot Limbs* | - 首次针对 **热致形状记忆合金（SMA）** 驱动的软臂提出 **轨迹优化** 框架；<br>- 将软臂简化为 **离散刚体链**，关节扭矩随线温度线性；<br>- 提出 **实验校准** 方法以匹配模型与实际；<br>- 使用 **直接配点（direct collocation）** 对非线性动力学求解最优状态‑输入轨迹。 | 在单段软臂硬件上完成手工轨迹和两次“teach‑and‑repeat”实验，展现了开环轨迹生成的可行性，为后续闭环控制奠定基础。 |
| **16** | *Active Tapping via Gaussian Process for Efficient Unknown Object Surface Reconstruction* | - 将 **高斯过程（GP）** 用于 **主动敲击** 位置选择；<br>- 在已知搜索范围内，利用 GP 预测表面不确定性并最大化信息增益；<br>- 通过 **末端敲击工具** 的机器人臂实现实际敲击采样。 | 实验表明在相同采样预算下，所提方法比最新基准降低约 **59 %** 的冗余敲击次数，显著提升未知对象表面建模效率。 |

#### 小结  
- **感知层面**：从视觉关键点到低成本触觉，再到热致软体动力学建模，表现出“**多模态‑模型融合**”的趋势。  
- **控制层面**：层次化策略、软约束、GP 主动采样均在尽量降低实时计算负担的同时提升鲁棒性。  
- **实验迁移**：多数工作在 **synthetic→real** 迁移（如 1 中的合成图像训练）或直接在真实平台验证，体现对“**实用化**”的关注。

---

### 2. 面向对象的 SLAM 与地图构建  

| 编号 | 论文标题 | 核心贡献与方法 | 实验与结果 |
|------|----------|----------------|------------|
| **2** | *Accurate and Robust Object‑oriented SLAM with 3D Quadric Landmark Construction in Outdoor Environment* | - 用 **dual quadric** 表示 3D 物体，克服传统四元体对噪声的敏感性；<br>- **Decoupling** 参数初始化提升噪声鲁棒性；<br>- 融合 **deep learning detection**、**object‑oriented data association** 与 **多线索位姿优化**；<br>- 实现 **实时**（≈30 FPS）运行。 | 在户外数据集（含雨、光照变化）上，对比 SOTA 方法，定位误差降低约 **30 %**，且在噪声注入实验中保持稳健。 |
| **7** | *Enhancing exploration algorithms for navigation with visual SLAM* | - 为现有 **exploration** 算法加入 **vSLAM**（基于深度估计的视觉里程计）增强；<br>- 在 **photo‑realistic** 仿真器中，分别使用 **ground‑truth depth** 与 **神经网络重建 depth** 进行对比评估；<br>- 采用 **覆盖率（coverage）** 与 **路径长度** 等标准指标。 | 结果显示，使用 vSLAM 生成的深度图可提升探索覆盖率 **≈12 %**，且对深度估计误差有一定容忍。 |
| **13** | *FAR Planner: Fast, Attemptable Route Planner using Dynamic Visibility Update* | - 基于 **可视性图（visibility graph）** 的 **两层数据结构** 动态维护；<br>- 通过 **多边形化障碍表示** 自动提取 **edge points**，在未知环境中即时扩展/删除可视边；<br>- 与 A\*、D\* Lite、RRT*、BIT*、SPARS 等基准比较，**旅行时间** 缩短 **12‑47 %**（搜索类）和 **24‑35 %**（采样类）。 | 在仿真和真实机器人平台上验证，表现出对未知障碍的快速“尝试”能力，适用于实时导航。 |

#### 小结  
- **对象层级的地图**（四元体）正向 **噪声鲁棒** 与 **实时** 两个方向演进。  
- **可视性图** 与 **深度学习重建** 的组合为 **未知环境快速探索** 提供了新的思路。  
- 这些技术均在 **户外/大尺度** 场景（自动驾驶、室外机器人）中得到验证，暗示 **SLAM 正在从特征‑点向对象‑层次迁移**。

---

### 3. 高层次任务规划与时序约束  

| 编号 | 论文标题 | 关键方法 | 目标任务 |
|------|----------|----------|----------|
| **3** | *Online Motion Planning with Soft Metric Interval Temporal Logic in Unknown Dynamic Environment* | - **MITL**（度量区间时序逻辑）用于 **硬约束**（安全）＋**软约束**（任务放宽）；<br>- 构造 **Relaxed Timed Product Automaton**；<br>- **Receding Horizon Controller** 实时生成策略，按优先级实现 1)安全 2)软时序任务 3)奖励收集。 | 在动态未知环境中，若任务不可行，系统会自动放宽时间/任务限制并仍保证安全。 |
| **4** | *Reinforcement Learning‑Based Coverage Path Planning with Implicit Cellular Decomposition* | - 将 **覆盖路径规划** 转化为 **最优停机时间（optimal stopping）** 问题；<br>- 使用 **RL**（如 DQN/Policy Gradient）学习 **何时停机、何时继续探索**；<br>- 提供 **技术细节**（状态表示、奖励设计）以提升 RL 效率。 | 在未知室内网格和 Gazebo 环境中实验，RL 方法相比最新基准 **覆盖时间/能耗** 均有显著提升。 |
| **6** | *Probabilistic Inference in Planning for Partially Observable Long Horizon Problems* | - 在 **部分可观测** 长时任务中，给定 **belief** 与 **symbolic plan skeleton**，用 **Hybrid CSP (H‑CSP)** 表示连续动作参数推断；<br>- 通过 **Belief Propagation** 解 H‑CSP；<br>- 结合执行‑信念更新实现在线 **re‑planning**。 | 在厨房仿真中完成多步骤烹饪任务，较最新方法 **成功率提升约 15 %**，计算开销可接受。 |
| **8** | *A unified framework for walking and running of bipedal robots* | - 通过 **Centroidal 虚约束（virtual constraints in centroidal space）** 打破 **CoM 高度固定** 的 LIPM 假设；<br>- 采用 **QP** 计算步幅与步时的 **实时自适应**；<br>- 统一 **行走/跑步** 动作生成与 **扰动恢复**。 | 在仿真机器人 **Bolt** 上演示多种跑步/行走步态，并在外部扰动下保持稳定。 |
| **9** | *Electric Vehicle Automatic Charging System Based on Vision‑force Fusion* | - 端到端 **视觉‑力融合** 感知‑规划‑控制管线；<br>- 在 **仿真→真实** 环境迁移中验证；<br>- 自动对齐充电枪，完成 **EV** 自动充电。 | 实验显示在不同光照、姿态误差下均能完成充电，系统实时性满足实际需求。 |

#### 小结  
- **形式化时序逻辑** 与 **软约束** 的结合（3）为 **不可行任务** 提供弹性解决方案。  
- **强化学习** 通过 **最优停机** 视角实现 **覆盖路径** 的近最优化（4）。  
- **概率推断**（6）把 **离线符号规划** 与 **在线连续参数求解** 融合，适用于 **部分可观测、长时序** 场景。  
- **统一步态框架**（8）显示出 **运动学‑动力学耦合** 的轻量化实现路径，可在扰动下快速调节步态。  
- **多模态感知**（9）展示了 **视觉与力感知** 的协同，在工业/服务机器人中具备直接落地潜力。

---

### 4. UAV 安全、动态围栏与通信不确定性  

| 编号 | 论文标题 | 关键技术 | 主要贡献 |
|------|----------|----------|----------|
| **11** | *How Far Two UAVs Should Be subject to Communication Uncertainties* | - 基于 **通信不确定性模型** 与 **控制性能假设** 的 **安全半径分离原理**；<br>- 区分 **设计阶段**（无不确定）与 **飞行阶段**（含不确定）的安全区；<br>- 扩展到 **多障碍** 场景。 | 仿真+实验证明，所提安全半径在存在时延、丢包的条件下仍能保证碰撞避免。 |
| **12** | *A New Approach to Complex Dynamic Geofencing for Unmanned Aerial Vehicles* | - 使用 **α‑shape** + **Voronoi** 生成 **复杂几何围栏**；<br>- 与 **OpenStreetMap** 数据库结合实现 **城市级动态围栏**；<br>- 在 **AirSim** 与低成本 UAV 上验证。 | 在城市建筑密集区，围栏生成误差比传统矩形/球形围栏降低约 **40 %**，且计算时间在几百毫秒以内。 |
| **13** | *FAR Planner*（已在第 2 节出现） | - 动态可视性图在 **未知环境** 中实时更新，支持 **尝试性** 路径搜索。 | 对 UAV 在未知障碍区的快速路径规划提供了有效手段。 |

#### 小结  
- **通信不确定** 的安全设计（11）为 **多 UAV 协同** 的空域管理提供理论依据。  
- **几何围栏** 的 **α‑shape/Voronoi** 方法（12）解决了城市环境中 **高精度、动态** 围栏需求。  
- 与 **可视性图** 结合的 **FAR Planner**（13）可在 **未知障碍** 情形下快速生成安全路径，形成完整的 **UAV 空域安全闭环**。

---

### 5. 人机交互、信任与语义感知  

| 编号 | 论文标题 | 关键观点 / 方法 | 实验或评估 |
|------|----------|----------------|-----------|
| **10** | *Does human‑robot trust need reciprocity?* | - 综述 **双向/互惠** 信任在 **人‑人** 交互中的核心作用；<br>- 论证现有 HRI 研究多聚焦 **机器人可靠性**（单向），缺少 **人类对机器人行为的反馈**；<br>- 提出 **双向动态信任模型** 的概念框架。 | 通过文献梳理提出研究路径，未给出实验实现。 |
| **17** | *Probabilistic Semantic Data Association for Collaborative Human‑Robot Sensing* | - 将 **语义数据关联（SDA）** 抽象为 **概率语义数据关联（PSDA）**；<br>- 使用 **Gaussian mixture** 表示物体状态，**softmax** 处理人类语义输入的似然；<br>- 集成到 **递归混合贝叶斯** 融合框架。 | 在多目标搜索仿真中，PSDA 在 **人类语义误差** 与 **参考歧义** 较大时仍能保持稳健估计。 |
| **18** | *Enabling a Social Robot to Process Social Cues to Detect when to Help a User* | - 多模态融合：**眼球注视
