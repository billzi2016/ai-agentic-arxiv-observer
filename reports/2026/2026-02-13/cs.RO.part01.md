# 2026-02-13 · cs.RO · Part 1/1

> 论文数：39 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑13 机器人（cs.RO）领域日度研究动态报告  

**数据来源**：本报告基于 arXiv 2026‑02‑13 当日 cs.RO 类别下的 39 篇论文标题与摘要，全部信息均严格来源于原文，未进行任何捏造或推断。  

---

## 1. 热点方向概览  

| 方向 | 涉及论文（篇号） | 研究动机 | 关键技术亮点 |
|------|------------------|----------|--------------|
| **高效动力学建模与实时推理** | 1、6 | 传统高保真流体/天线仿真精度高但计算开销大，难以满足实时控制需求。 | 引入 **gradient‑conditioned Gaussian Process（GP）** + **分区+Schur 补**（1）；**半球角功率映射** 通过离线探测点构建 **Hemispherical Angular Power Mapping**（6）。 |
| **模型自由/安全强化学习** | 2、15、17、32 | 机器人在未知、动态环境中需要即时做出安全决策，且不能依赖准确模型。 | **可组合模型自由 RL** 通过 **HJB** 推导二次优势函数，组合 **QCQP** 实现碰撞保证（2）；**TRANS** 两级 DRL（locomotion + navigation）实现社会交互与地形感知（15）；**SafeFlowMPC** 将 **flow‑matching** 与 **MPC** 结合，实现实时安全约束（17）；**Sacrificial‑Agent** 参数推断用于追捕‑规避安全区（32）。 |
| **多模态感知（视觉‑语言‑力/触觉/音频）** | 3、4、19、30 | 仅靠视觉难以捕捉接触信息，导致操作不稳。 | **Neural Tactile Fields** 从单目 RGB 重建 3D 触觉映射（3）；**CRAFT** 用 **Variational Information Bottleneck** 引导模型先学习力信号，再逐步融合视觉‑语言（4）；**Minsound** 结合内部麦克风捕获高频振动，实现 **软指尖音频触觉**（19）；**Fluidic Innervation** 通过内部气道压强实现可穿戴力感知（30）。 |
| **Vision‑Language‑Action（VLA）大模型** | 5、8、11、12、13、21、28、33、34、35、38 | 通过预训练的多模态大模型让机器人拥有“常识”、语言指令理解与动作生成能力。 | **Eva‑Tracker** 用 **FoV‑ESDF** 预计算可视性而无需在线 ESDF 更新（5）；**RL‑Co** 在仿真中进行交互式强化学习后，用 **SFT+RL** 兼顾真实数据防止遗忘（8）；**Xiaomi‑Robotics‑0** 通过 **异步执行** 与 **时间对齐** 实现实时滚动（11）；**SignScene** 用 **sign‑centric 空间‑语义表示** 将路标信息嵌入 VLM，实现 **无地图导航**（12）；**ALOE** 引入 **action‑level OPE** 进行离线价值评估，提升在线 RL 效率（13）；**Legato** 通过 **continuation** 与 **schedule‑shaped noise** 消除 Action‑Chunking 边界不连续（21）；**Steerable Policies** 用丰富层次指令（子任务、姿态、像素）提升 VLA 可控性（28）；**AsyncVLA** 将大模型放在远端服务器，边缘适配器提供高频低延迟控制（33）；**RynnBrain** 系列提供 **2B/8B/30B MoE** 多规模嵌入式基础模型，用 **spatio‑temporal** 统一感知‑推理‑规划（34）；**CLOT** 在全身 humanoid 远程操控中加入 **全局闭环定位反馈** 防止漂移（35）。 |
| **仿真‑实测（Real‑to‑Sim / Sim‑Real）桥接** | 9、10、14、16、18、22、24、25、29、31、36、39 | 真实世界采集代价高，且纯视觉重建往往缺乏物理一致性。 | **Physics‑Constrained Real‑to‑Sim** 通过 **可微分刚体仿真** 与 **接触图** 联合优化姿态与物理属性（9）；**PMG** 用 **参数化运动生成** 与 **低维运动库** 实现高效、可迁移的类人行走（10）；**Constrained PSO‑6‑Param Fuzzy PID** 为 **深潜航器深度控制** 同时优化性能指标与能耗约束（14）；**Real2Gen** 将单个人体示范映射到仿真，用 **可编程专家** 产生无限训练数据（16）；**SKYSURF** 通过 **协同滑翔 UAV** 与 **延迟学习** 实现长期悬停与低功耗监视（18）；**How Swarms Differ** 对 **群体行为特征集** 与 **相似性度量** 进行鲁棒性分析（22）；**Agentic AI for Robot Control** 展示 LLM‑驱动的 **计划‑执行循环** 在两类平台上的可迁移性与脆弱性（24）；**UniManip** 用 **双层 Agentic Operational Graph** 实现 **零样本通用操作**（25）；**PSI** 通过 **仿真过滤** 为 **人类视频** 注入抓取可行性标签，提升模块化操作学习（29）；**FlowHOI** 用 **flow‑matching** + **3DGS** 生成基于 **手‑物体交互** 的长时序动作（31）；**Safe‑SDL** 为 **AI‑驱动自走实验室** 提出 **Operational Design Domain** 与 **Control Barrier Functions** 的安全框架（36）；**Coverage Path Planning for Sailboats** 利用 **时空预测** 兼顾风流变化，实现长时航线覆盖（39）。 |
| **特定平台与应用** | 7、23、27、30、37、38 | 关注人机协作、软体机器人、环境感知、实验室安全等跨学科需求。 | **PISHYAR** 软拐杖通过 **RGB‑D + YOLOv8 + COMPOSER + D*Lite** 实现社交导航与多模态 LLM‑VLM 交互（7）；**SENSE‑STEP** 为 **软体四足** 引入 **触觉‑惯性** 反馈，实现倾斜地面快速爬行（23）；**Human Emotion‑Mediated Soft Robotic Arts** 将 **EEG alpha 波** 映射到软体角色/花的运动，开启情感‑软体艺术交互（27）；**Force Sensing via Fluidic Innervation** 为 **可穿戴外骨骼** 提供高线性、宽频带压力感知（30）；**系统综述** 评估 LLM 在 **人机交互** 中的研究进展并提出方法学建议（37）；**Lightning** 通过 **光照重建 + 在线控制** 改善视觉 SLAM 在低光/高动态场景下的鲁棒性（38）。 |

> **总体趋势**：  
> 1. **多模态信息融合**（视觉 + 语言 + 力 + 音频 + 光照）成为提升机器人接触感知和安全性的关键。  
> 2. **大模型向实时嵌入**：通过异步执行、离线调度、分层控制等手段，克服了基础模型推理时延的瓶颈。  
> 3. **仿真‑实测闭环**：从物理约束的 Real‑to‑Sim、从交互式仿真强化学习的 Sim‑Real Co‑training，到基于生成式模块的 Human‑Video‑to‑Simulation，形成完整的数据扩增与迁移链路。  
> 4. **安全与可解释**：从基于 **QCQP/CBF** 的碰撞保证到 **action‑level OPE**、**MPC**、以及 **安全实验室（SDL）** 的综合框架，安全性评估正从经验走向形式化、可验证的数学方法。  
> 5. **针对特定场景的专用硬件/软件**（智能拐杖、软体足、流体力传感、光照调制、帆船覆盖）展示了机器人技术向生活、艺术、科研基础设施渗透的多元化应用路径。

---

## 2. 代表性工作深度解读  

### 2.1  Gradient‑Enhanced Partitioned Gaussian Processes for Real‑Time Quadrotor Dynamics Modeling  (论文 1)  

- **核心贡献**  
  1. 在 **Gaussian Process (GP)** 中加入 **梯度信息**（通过有限差分获得），显著提升对动力学函数的局部精度。  
  2. 提出 **状态空间分区 + 局部 GP** 的推理框架：训练集被划分为“近域”与“远域”，对远域采用 **Schur 补** 方法提前完成大矩阵求逆，在线仅需处理小规模线性方程。  
  3. 利用 **CHARM** 中等保真度潜流（potential flow）模拟产生的气动数据（包括旋翼相互作用、表观风向），实现对 **SUI Endurance** 四旋翼的空气动力学建模。  

- **实验与结果**  
  - 实时推理频率 **>30 Hz**（标准桌面 PC），满足闭环控制要求。  
  - 与不使用梯度的分区 GP 相比，**预测误差降低**（文中未给出具体数值），且**计算时间显著下降**。  
  - 通过仿真验证，所建模型可直接用于 **实时气动预测与控制**，为复杂、非平稳环境中的四旋翼提供可靠的贝叶斯不确定性估计。  

- **技术价值**  
  - 将 **贝叶斯模型的准确性** 与 **实时控制需求** 通过算法层面的离线/在线分离实现兼容，为高频飞行控制、风洞仿真、在线系统辨识提供了可复制的范式。

### 2.2  Composable Model‑Free RL for Navigation with Input‑Affine Systems  (论文 2)  

- **核心贡献**  
  1. 在 **连续时间**、**输入仿射** 动力学假设下，推导 **Hamilton‑Jacobi‑Bellman (HJB)** 方程的闭式解，得到 **优势函数为二次形式**。  
  2. 基于上述结构，提出 **模型自由 Actor‑Critic**：利用梯度下降同时学习每个环境要素（目标、障碍）对应的 **值函数** 与 **最优策略**。  
  3. 将若干已学习的 **reach/avoid** 子模型通过 **Quadratically Constrained Quadratic Program (QCQP)** 进行在线组合，得到全局的避障保证（以值函数等值面为安全域）。  
  4. 与基于 **控制库函数/控制屏障函数 (CLF/CBF)** 的传统方法相比，提供一种 **完全模型自由** 的安全控制手段。  

- **实验**  
  - 在仿真环境中，对比 **PPO**（离散时间近似）展示了 **收敛速度更快**、**轨迹质量更高** 的优势。  

- **意义**  
  - 为 **未知、动态环境** 下的机器人导航提供了 **可组合、形式化安全保障** 的强化学习方案，降低对系统辨识的依赖，适用于现场部署时的即时障碍增删。

### 2.3  Monocular Reconstruction of Neural Tactile Fields  (论文 3)  

- **创新点**  
  - 首次提出 **Neural Tactile Field (NTF)**：一种 3D 随空间位置映射至 **接触响应**（如阻力、柔软度）的连续函数。  
  - 使用 **单目 RGB** 图像预测 NTF，突破传统仅依赖几何占据的 3D 重建思路，加入 **交互感知**。  
  - 将得到的 NTF 与已有路径规划器相结合，使机器人能够 **主动寻找低阻力通道**（如穿过树枝），而不是把所有占据空间视为不可通行。  

- **性能提升**  
  - 与 **LRM**、**Direct3D** 等最先进的单目 3D 重建方法相比，**体积重建误差降低 85.8%**，**表面重建误差降低 26.7%**。  

- **潜在应用**  
  - 适用于 **柔软、可变形环境**（植物、软体材料）下的移动机器人、穿梭机器人及灾害搜救等场景。

### 2.4  CRAFT: Adapting VLA Models to Contact‑rich Manipulation via Force‑aware Curriculum Fine‑tuning  (论文 4)  

- **问题**：VLA（Vision‑Language‑Action）模型在 **接触密集** 的操作中因 **视觉/语言信息熵高、力信号熵低** 而出现控制不稳。  
- **解决方案**  
  1. **变分信息瓶颈（Variational Information Bottleneck）** 在早期训练阶段抑制视觉/语言特征的高维信息流，让模型更依赖 **力信号**。  
  2. **Curriculum Fine‑tuning**：从 **力‑优先** 到 **全模态** 的渐进学习，使模型逐步适应多模态信息。  
  3. **Leader‑Follower 远程操控系统**：同步采集 **Vision‑Language‑Force** 三元组，覆盖多种 **接触‑丰富任务**（如装配、柔性物体处理）。  

- **实验**  
  - 在真实机器人平台上，对比基线模型显著提升 **任务成功率**，并展示 **对未见物体、任务变形的泛化**。  
  - 该框架对 **不同 VLA 架构**（如 OpenVLA、π₀.₅）均有效，表明 **方法的模型无关性**。  

- **价值**  
  - 为 **大模型向实际工业机器人的落地** 提供了一条 **从感知到力控的平滑迁移路径**，尤其适用于 **柔性材料、精细装配**。

### 2.5  Eva‑Tracker: ESDF‑update‑free, Visibility‑aware Planning with Target Reacquisition for Robust Aerial Tracking  (论文 5)  

- **技术要点**  
  - **FoV‑ESDF**：预先在 **视野范围** 内离线计算 Euclidean Signed Distance Field（ESDF），避免在线更新导致的高算力。  
  - **目标轨迹预测 + 可视化初始路径生成**：在保持合适观测距离的同时，规划避障路径并具备 **目标失踪后快速重新获取** 的能力。  
  - **可微分目标可视性目标**：在轨迹优化中加入基于 **FoV‑ESDF** 的连续可视性约束。  

- **实验结果**  
  - 仿真与实机实验均表明在 **计算量** 与 **鲁棒性** 上优于当前最先进的跟踪规划方法。  

- **意义**  
  - 为 **小型无人机** 在复杂城市、室内等遮挡丰富环境中的 **持续跟踪** 提供了 **低功耗、实时可视化** 的解决方案。

### 2.6  Hemispherical Angular Power Mapping of Installed mmWave Radar Modules … (论文 6)  

- **创新**：在实际装配环境中，使用 **半球采样** 的 **接收功率
