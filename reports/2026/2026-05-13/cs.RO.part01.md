# 2026-05-13 · cs.RO · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑13 cs.RO 研究动态报告**  
*共 48 篇论文，覆盖机器人感知、规划、控制、协作、可靠性以及大模型驱动的机器人智能等多个前沿方向。下面按照主题对全部工作进行系统梳理，先概括热点与共性，再逐篇解析核心贡献、技术要点、实验验证及潜在影响。报告面向科研人员、工业研发以及对机器人技术感兴趣的非专业读者，所有专有名词、模型、数据集均保留原文英文表述。*  

---

## 一、热点方向概览

| 方向 | 代表性论文 (序号) | 核心议题 |
|------|-------------------|----------|
| **联合估计‑预测‑规划 & 安全过滤** | 1、2、14、17、31、45、46、47、48 | 在动态环境或高风险场景下，如何在同一因子图或优化框架中安全地融合状态估计、预测与规划；采用有向因子、分布鲁棒 (DR) 安全过滤、几何 POC 近似、等变滤波 (EqF)、因果建模 (CaAD) 等手段提升安全性与一致性。 |
| **Vision‑Language‑Action (VLA) 大模型创新** | 10、12、18、19、21、22、28、30、39、41 | 通过 RL 微调、工具化 (VLAs‑as‑Tools)、人类行为理解、双目/立体视觉、块级离散扩散、旋转潜在动作、注意力加权 (AttenA+)、交互式引导 (GTA‑VLA) 等方式，让 VLA 能在长时序、视觉变化、多人交互等复杂情境下保持鲁棒性与可解释性。 |
| **多机器人协同感知与协作** | 3、26、32、40、41 | 通过遮挡‑链路目标传输、基于排名的气体源定位、协作式隧道爬行、语言导向的搜索路径以及 loiter‑slot 引导，实现资源受限的多体协同与可靠定位。 |
| **触觉推断与多模态感知** | 7、33 | 构建大规模带触觉标签的 egocentric 视频数据集 (EgoTouch) 并提出视觉‑到‑触觉预测框架 (TouchAnything)；以及仅凭 RGB 单目相机实现开放词汇 3D 场景图 (LEXI‑SG)。 |
| **软硬混合、连续体与磁驱动机器人** | 15、29、32 | 软硬混合链路系统用于运动分析与假肢动力学，磁性连续体机器人实现磁力可调转向，四足机器人在窄隧道中的强化学习‑蒸馏训练。 |
| **不确定性校准、鲁棒安全与可信验证** | 4、2、14、16、45、48 | 采用基于观察的局部校准 (OCULAR)、Wasserstein‑DR 安全过滤、可移动圆形 POC 近似、排名特征的无标定气体源定位、CVaR‑约束 RL + 神经网络可达性验证、以及自监督动作表征学习 (SCAR)。 |
| **高效实时规划与优化** | 34、46、24、43 | 嵌入式 SDP 求解器 (TinySDP)、凸集图优化 (GCS)、面向时变流场的遍历覆盖 (Ergodic Coverage)、以及基于演示的自适应遍历模仿 (Ergodic Imitation)。 |
| **人机交互、社会感知与合作** | 18、20、28、30 | 人体姿态与意图的几何‑语义推理 (HCSG)、主动/被动/前瞻式协作模式评估、对关键动作段加权的注意力 (AttenA+)、交互式空间引导的 VLA (GTA‑VLA)。 |
| **系统评测、仿真与基准** | 27、35、42 | 标准化的交通代理模型集成 (OSI/FMI)、责任归属式对抗场景生成 (CARS)、以及对 dexterous hand 研究的系统性综述 (Survey)。 |

> **整体趋势**：从“单机器人单任务”向“多模态多机器人协同”快速迁移；安全、可靠性与可解释性成为核心驱动；大模型（VLM/VLA）与传统因子图/优化方法的深度融合，为长时序、复杂交互提供统一框架；低算力嵌入式求解和数据‑高效学习(如 Few‑Shot、Self‑Supervised)在实际部署中的重要性显著提升。

---

## 二、代表性工作与核心技术细分

下面按主题对每篇论文进行**核心贡献、方法创新、实验验证与应用场景**的完整阐述。为避免重复，首先概括同一主题的共性，再在每篇后标注细节差异。

### 1. 联合估计‑预测‑规划 & 安全过滤  

| 序号 | 工作名称 | 关键创新 | 实验与结果 |
|------|----------|----------|------------|
| **1** | **DynoJEPP: Joint Estimation, Prediction and Planning in Dynamic Environments** | - 在因子图中引入**有向因子** (directed factor) 以强制信息单向流动，防止预测/规划回流污染状态估计。<br>- 进化出 **Cooperative DynoJEPP**，将合作对象行为纳入预测与轨迹规划。 | 在静态与动态导航实验中，去除有向因子导致 **80%+** 的碰撞率；加入有向因子后安全通过率提升至 **≈95%**。 |
| **2** | **Distributionally Robust Safety Under Arbitrary Uncertainties: A Safety Filtering Approach** | - 将 **Wasserstein ambiguity set** 纳入备份‑基础安全过滤框架。<br>- 将高维 DR 轨迹优化降为 **一维切换时间搜索**，并提供 **有限样本** 可靠性保证。 | 在 Dubins 车、赛道赛车、战斗机三类系统仿真中，运行时长 **<5 ms**，安全率保持 **≥99.5%**，显著优于传统 Monte‑Carlo 方法。 |
| **14** | **MoCCA: A Movable Circle Probability of Collision Approximation** | - 只用 **单圆** 进行车辆几何近似，但通过 **可移动圆心** 最小化相对距离，实现比固定圆更低的保守性。<br>- 给出 **误差上界** 与 **安全距离margin** 的闭式表达式。 | 在真实交通数据集上，与 Monte‑Carlo 采样对比，计算时间 **下降 10‑15×**，且 POC 误差 ≤ **0.02**（在 15 m 以内）。 |
| **17** | **Galilean State Estimation for Inertial Navigation Systems with Unknown Time Delay** | - 引入 **Galilean 对称性** 建模时延‑耦合的 INS。<br>- 推导 **等变滤波 (EqF)**，同步估计姿态、位置与时间延迟。 | 在两架固定翼 UAV（延迟 90 ms、120 ms）实飞 2‑3 min，EqF 在 RMSE 上比 EKF **降低 30%**，且保持 **一致性**（NEES 曲线在 95% 置信区间内）。 |
| **31** | **Causality‑Aware End‑to‑End Autonomous Driving via Ego‑Centric Joint Scene Modeling (CaAD)** | - **因果图** 建模 ego 与周围 agents 的相互影响。<br>- 通过 **joint‑mode embeddings** 对策略进行因果对齐。 | 在 Bench2Drive 与 NAVSIM 两套基准上，Driving Score **87.53**、Success Rate **71.81%**，超出最强基线 **+5.2%**。 |
| **45** | **Safety‑Constrained Reinforcement Learning with Post‑Training Reachability Verification for Robot Navigation** | - 在 TD3 基础上加入 **CVaR** 约束进行风险‑敏感 RL。<br>- 训练后使用 **Taylor‑Model** 神经网络可达性验证，给出 **安全率** 量化。 | 在 10 种导航场景中，安全率 **98.3%**，成功率 **≈96%**；实车 Clearpath Jackal 成功完成 5 条真实路径，验证 sim‑to‑real 转移。 |
| **46** | **Motion Planning for Autonomous Vehicles using Optimization over Graphs of Convex Sets** | - 将自由空间离散为 **凸集图 (GCS)**，在每个凸块内部使用 **Bezier + 多项式时间尺度** 实现凸约束轨迹。<br>- 在小滑移、线性轮胎模型下保持 **动态可行性**。 | 在 CommonRoad 场景中，求解时间 **≈18 ms**（比非线性非线性 OCP **快 2‑3 倍**），路径与非线性最优解 **误差 < 3 %**。 |
| **47** | **MAPLE: Latent Multi‑Agent Play for End‑to‑End Autonomous Driving** | - 采用 **latent rollout** 进行多车协同闭环训练，避免外部仿真器。<br>- 结合 **多任务奖励 + 多样性奖励**，提升对未见交互的鲁棒性。 | 在 Bench2Drive 上，成功率 **+3.8%**，交互安全指标提升 **25%**，训练时长比基于 CARLA 的方法 **缩短 40%**。 |
| **48** | **SCAR: Self‑Supervised Continuous Action Representation Learning** | - **逆‑前向动力学双网络** 学习统一的 **连续动作潜在空间**；正则化为标准高斯并加入 **对抗不变性** 消除 embodiment 噪声。<br>- 可作为跨 embodiment 世界模型的 **通用动作接口**。 | 在 Procgen 与 Robotwin 上，使用 SCAR 的潜在动作代替原始动作，跨 embodiment 微调成功率提升 **≈12‑18%**，跨任务迁移效果也更稳健。 |

**共性**：所有工作都围绕 **安全/可靠** 的核心需求展开，立足 **理论可证性**（如误差上界、非渐进校准、可达性证明）与 **计算可行性**（一维搜索、凸图、EqF、块级扩散），并在 **真实机器人或高保真仿真** 中完成验证。不同点在于处理的不确定来源（分布鲁棒、时间延迟、感知噪声、因果交互）以及采用的数学工具（Wasserstein, Galilean 对称, 因果图, 低维搜索等）。

---

### 2. Vision‑Language‑Action (VLA) 大模型创新  

| 序号 | 工作名称 | 创新要点 | 数据集 / 任务 | 实验亮点 |
|------|----------|----------|----------------|----------|
| **10** | **What to Ignore, What to React: Visually Robust RL Fine‑Tuning of VLA Models** | - 在 PPO 中加入 **成对不变性 (Invariance) 与敏感性 (Sensitivity)** 辅助目标，区分任务‑保持 vs 任务‑改变的视觉变体。<br>- 采用 **配对视觉变体** 进行行为层面指导。 | ManiSkill3，使用 **OpenVLA** 与 **π₀.₅** 两种 VLA 架构。 | 在 5 种 OOD 视觉转移（新干扰、纹理、目标姿态、视角、光照）中，平均提升 **OpenVLA +9.1%、π₀
