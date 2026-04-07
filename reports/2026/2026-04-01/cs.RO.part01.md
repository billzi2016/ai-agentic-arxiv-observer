# 2026-04-01 · cs.RO · Part 1/1

> 论文数：37 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑04‑01 机器人学（cs.RO）当日研究动态报告  

**全文以中文呈现，所有专有名词、模型、数据集、方法名称均保留英文原文。报告在保证严格依据摘要的前提下，尽可能完整、细致地对 37 篇论文的核心贡献、技术要点、实验验证及其在机器人领域的意义进行概括。结构采用“热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势”，并对同一研究方向的多篇工作先归纳共性，再逐篇指出差异与亮点。**

---

## Ⅰ. 热点方向概览

| 方向 | 涉及篇目 | 研究焦点 |
|------|----------|----------|
| **环境感知与多模态融合** | 1, 3, 12, 13, 14, 15, 32 | 从风场推断、热‑红外 / LiDAR 融合、轻量全景分割、触觉视觉融合、可穿戴触觉显示等，提升机器人在复杂、光照或天气受限场景下的感知可靠性。 |
| **运动规划与控制（模型/数据驱动）** | 4, 5, 8, 20, 21, 31 | 通过扩散轨迹生成、语义不确定性、可达性时标、无限时域遍历、Stein 变分鲁棒 MPC、开放环 POMDP 简化等，探索在缺少精准动力学模型或存在深层不确定性时的高效规划方法。 |
| **多机器人协作与大规模 SLAM** | 7, 17, 18, 23, 27 | 包含证书驱动的闭环 MAPF、Gaussian Splatting 多机器人 SLAM、全景视觉‑惯性 SLAM、无人机航拍交通交互数据集、基于 MAPPO 的异构团队协作。 |
| **模仿学习 / 强化学习在真实机器人中的落地** | 6, 9, 10, 22, 24, 25, 28 | 从纯人类轨迹学习的 EgoNav、视角扩展的多摄像头模仿学习、利用并联弹性关节的能耗优化、在线策略切换的 BAT、结合极值搜索的 RL、全身感知驱动的桌乒系统、以及软手的力感知转移。 |
| **软体 / 可穿戴机器人** | 13, 14, 16, 32, 33 | 软手、基于 Vision Transformer 的触觉模型、双动作软绷带康复手套、轻量化气动指尖触觉、视觉‑力矩自适应融合。 |
| **数据集、基准与工具链** | 19, 23, 29, 30, 34, 35, 36, 37 | 面向救援的生命体征软抓手、城市混合交通 UAV 数据集、物理‑感知 LiDAR 天气仿真、闭环 VLM 自动驾驶基准、LLM 偏好学习、等变 Transformer、远端刚度梁、边‑端‑云认知练习平台。 |

> **总体趋势**：  
> 1) **感知多模态化**：利用热红外、LiDAR、触觉、全景视觉等互补信息，构建在光照、天气、遮挡等极端条件下仍鲁棒的感知管线。  
> 2) **数据/模型无关的规划**：扩散、核估计、Stein 变分等非参数或半参数方法，使得即使缺少完备动力学模型也能实现安全高效的轨迹生成。  
> 3) **大规模协作与通信优化**：在多机器人团队中通过证书、压缩高斯Splatting、MAPPO 等手段，显著降低通信负担、提升实时性。  
> 4) **“从人到机”的跨模态迁移**：通过大规模人类轨迹、虚拟现实捕获的接触力、语言模型等，实现机器人在新环境或新任务中的零-shot 能力。  
> 5) **软体与可穿戴技术的实用化**：从单手软体到全身软体、从实验室原型到轻量化可穿戴，强调人体工学、能耗与可部署性。  

下面对每一方向的代表性工作进行详细展开。

---

## Ⅱ. 代表性工作详解

### 1. 环境感知与多模态融合

#### 1.1 本地风场推断与能源感知导航  
- **论文**：Real Time Local Wind Inference for Robust Autonomous Navigation  
- **核心贡献**：首次将 **LiDAR** 的距离测量与稀疏 **in‑situ 风速** 传感器融合，实时预测局部风场；随后将预测的风场作为先验嵌入到 **receding‑horizon optimal controller** 中，实现能耗最小化与障碍规避。  
- **技术要点**：  
  - 使用 **深度学习**（未指明网络结构）学习从 LiDAR 点云到风速场的映射；  
  - 通过 **流体力学** 的物理引导提升预测的物理一致性；  
  - 在 **嵌入式飞行计算平台** 上实现 10 Hz 以上的实时推断。  
- **实验**：在城市风场仿真中，加入风场信息后 crash rate 降低约 **30%**，能耗降低约 **22%**；在开放式风洞的实飞实验验证算法可在 **sub‑scale** 机器人上实时运行。  

#### 1.2 TIR‑LiDAR 人体跟踪  
- **论文**：A Dual‑Stream Transformer Architecture for Illumination‑Invariant TIR‑LiDAR Person Tracking  
- **核心贡献**：提出 **双流 Transformer**（热红外 + 深度）用于在全光照不确定环境下的 **person tracking**。  
- **创新**：  
  - **Sequential Knowledge Transfer**：将大量 **thermal‑trained** 模型的结构先验迁移到 TIR‑D 域；  
  - **Fine‑grained Differential Learning Rate Strategy**：对预训练层采用较低学习率，针对深度线索快适应。  
- **结果**：在自建的数据集上 **Average Overlap (AO) = 0.700**、**Success Rate (SR) = 58.7%**，显著优于单模 RGB‑transfer 与单模基线。  

#### 1.3 轻量级全景分割（LiPS）  
- **论文**：LiPS: Lightweight Panoptic Segmentation for Resource‑Constrained Robotics  
- **核心贡献**：在保留 **query‑based decoder** 的前提下，重新设计特征提取与特征融合通路，实现显著的计算降低。  
- **性能**：在标准 benchmark 上 **FPS 提升至 4.5 倍**，计算量降低 **6.8×**，但分割精度几乎不下降（接近重量级模型）。  

#### 1.4 触觉感知的 Vision Transformer（TacViT）  
- **论文**：How to Train your Tactile Model: Tactile Perception with Multi‑fingered Robot Hands  
- **核心贡献**：将 **Vision Transformer (ViT)** 引入 **触觉图像** 处理，利用全局自注意力克服不同传感器（镜头、光照、磨损）导致的域差异。  
- **实验**：在五指手掌的触觉数据集上，TacViT 对 **未见传感器** 的迁移精度显著高于传统 **CNN**，表明该结构对新传感器的“一键部署”具有潜力。  

#### 1.5 可穿戴指尖触觉（双电机）  
- **论文**：A wearable haptic device for edge and surface simulation  
- **核心贡献**：基于 **双电机** 机制的 **24.3 g** 轻量指尖装置，能够分别呈现 **edge** 与 **surface** 触感；通过 **6 × 6** 柔性传感阵列验证两种刺激模式的差异。  
- **用户实验**：5 位受试者对四种触感（轻/重 边/面）分类准确率 **93%**，响应时间平均 **2.79 s**，证明设备可在 VR 场景中显著提升交互真实感。  

#### 1.6 气动纤维柔性触觉（轻量化）  
- **论文**：A soft and lightweight fabric‑based pneumatic interface for multimodal fingertip tactile feedback  
- **核心贡献**：利用 **热塑性聚氨酯‑涂层纤维** 通过 CNC 热封制造 **四腔气动** 指尖装置，重量仅 **2.1 g**，实现 **无绳** 操作。  
- **实验**：15 人的心理物理测试显示三类触觉模式（接触配置、滑动方向、振动频率）分类准确率 > **90%**，确认该气动方式是实现轻量多模触觉的可行路径。  

#### 1.7 软手 SoftHand Model‑W 与集成手腕  
- **论文**：SoftHand Model‑W: A 3D‑Printed, Anthropomorphic, Underactuated Robot Hand with Integrated Wrist and Carpal Tunnel  
- **核心贡献**：在 **Pisa/IIT SoftHand** 基础上加入 **2‑DoF 近端腕关节** 与 **拮抗腱** 机制，实现 **手‑臂协同** 的 4 维主动自由度。  
- **实验**：在 **立方体堆叠** 与 **平面盘旋** 两项任务中，加入腕关节后手臂关节运动量降低 **约 30%**，完成时间显著缩短，证明近端自由度对复杂抓取的价值。  

#### 1.8 多指触觉模型的通用化（TacViT）  
- **论文**：How to Train your Tactile Model: Tactile Perception with Multi‑fingered Robot Hands（已在 1.4 提及）  
- **额外说明**：通过 **global self‑attention** 跨指共享特征，提升对 **不同手指** 的感知一致性，降低对每个传感器单独收集大量标注数据的需求。  

### 2. 运动规划与控制（模型/数据驱动）

#### 2.1 行为得分扩散（BSD）—无模型轨迹规划  
- **论文**：Behavioral Score Diffusion: Model‑Free Trajectory Planning via Kernel‑Based Score Estimation from Data  
- **核心贡献**：提出 **BSD**：在 **diffusion denoising** 框架内，用 **三重核加权**（diffusion proximity、state context、goal relevance）在 **仅 1 000 条预收集轨迹** 上估计 **score 函数**，实现 **模型‑free** 轨迹规划。  
- **关键点**：  
  - **Nadaraya‑Watson** 估计形成非参数回归，噪声 schedule 控制核带宽，实现从全局行为到局部细化的多尺度插值。  
  - 采用 **shielded rollout** 保证安全。  
- **实验**：在四种机器人（3‑D~6‑D 状态）停车场景中，BSD 达到 **98.5%** 的基准模型平均奖励，仅使用 **1 000 条轨迹**；相较最近邻检索提升 **18‑63%**，确认 diffusion 步骤对数据驱动规划的关键作用。  

#### 2.2 语义不确定性下的任务+动力学规划  
- **论文**：Sampling‑based Task and Kinodynamic Motion Planning under Semantic Uncertainty  
- **核心贡献**：将 **LTL<sub>f</sub>** 任务约束、**非线性动力学** 与 **环境语义标签不确定性** 融合为 **Partially Observable Stochastic Hybrid System (POSHS)**。  
- **算法**：提出 **anytime** 采样‑基方法，结合 **决策树** 与 **采样运动规划**，保证 **渐进最优** 并具形式化 **soundness** 证明。  
- **实验**：在标记不确定的环境中，算法相较基线（如概率地图 + RRT*）在成功率、路径成本等指标上均有显著提升。  

#### 2.3 可达性感知的路径时标缩放  
- **论文**：Reachability‑Aware Time Scaling for Path Tracking  
- **核心贡献**：针对 **双积分平面系统**（速度、加速度受限），提出 **基于可达性的一步加速度余量** 并在离线对样条路径进行 **标量速度缩放**，保证在线 Pure‑Pursuit 追踪时不超出加速度上限。  
- **实现**：离线在路径的每段评估加速度余量，生成 **标量速度曲线**；在线使用同样的 look‑ahead QP 结构实现跟踪。  

#### 2.4 无限时域遍历（Ergodic）控制  
- **论文**：Infinite‑Horizon Ergodic Control via Kernel Mean Embeddings  
- **核心贡献**：利用 **kernel mean embedding** 记录状态访问分布的 **扩展误差状态**，实现 **无限时域** 的遍历控制，克服传统 ergodic 控制只能在有限时间窗口内求解的计算瓶颈。  
- **理论**：证明 **递归误差状态** 可将过去访问信息与未来控制解耦，保证 **渐近收敛**，并在 2‑D/3‑D 覆盖任务上保持遍历性。  

#### 2.5 Stein 变分不确定性自适应 MPC  
- **论文**：Stein Variational Uncertainty‑Adaptive Model Predictive Control  
- **核心贡献**：将 **Stein Variational Gradient Descent (SVGD)** 用于 **分布鲁棒** 控制，直接在粒子层面逼近任务相关的 **参数不确定性分布**，避免传统 **worst‑case** 方法的过度保守。  
- **实验**：在若干非线性系统中，SV‑MPC 在保持鲁棒性的同时显著提升名义性能，优于 **nominal、ensemble、传统 DRO** 基线。  

#### 2.6 开放‑环 POMDP 简化与安全跳过重规划  
- **论文**：Open‑loop POMDP Simplification and Safe Skipping of Replanning with Formal Performance Guarantees  
- **核心贡献**：提出 **拓扑‑基 belief tree** 将 **open‑loop** 与 **closed‑loop** 规划动态交织，通过 **可计算的上/下界** 判断是否直接执行宏动作而跳过重新规划，并提供 **形式化性能保证**。  
- **求解器**：包括基于采样的实现与 anytime 版本，实验表明在多种 POMDP 场景中实现 **数倍至十倍** 的计算加速，同时保持理论保证。  

### 3. 多机器人协作与大规模 SLAM

#### 3.1 证书驱动闭环 MAPF（CDCBS）  
- **论文**：Certificate‑Driven Closed‑Loop Multi‑Agent Path Finding with Inheritable Factorization  
- **核心贡献**：在 **ACCBS** 基础上，引入 **certificate trajectories**（冲突‑自由的后备路径）以及 **fleet budget**（剩余代价上界），实现 **闭环更新过滤**
