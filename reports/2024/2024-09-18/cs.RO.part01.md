# 2024-09-18 · cs.RO · Part 1/1

> 论文数：52 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑09‑18 机器人学（cs.RO）研究动态报告**  
*共 52 篇论文（第 1/1 部分）*  

---

## 一、热点方向概览  

| 序号 | 主题 | 代表性论文（标题） | 关键技术点 |
|------|------|---------------------|------------|
| ① | **安全/风险感知路径规划** | ① *Learning‑accelerated A* Search for Risk‑aware Path Planning* | CSP → 新增安全维度的 **ASD‑A\***，Transformer‑based 启发式学习加速 |
| ② | **多模态运动预测与交互推理** | ② *RHINO*、⑤ *RMP‑YOLO*、①⁴ *Words2Wheels*、②⁴ *Reactive Collision Avoidance*、③⁰ *Ellipsoidal MPC* | 超图‑交互推理、缺失轨迹恢复、语言驱动风格定制、实时非线性 MPC、视觉‑深度融合 |
| ③ | **视觉‑惯性 SLAM 与高层语义映射** | ③ *SLAM assisted 3D tracking*、⑬ *Physically‑Based PBA*、³¹ *Uncertainty‑Aware V‑I‑SLAM*、⁴¹ *Eager‑Mode BA*、²⁵ *Factorized 3D Scene Graphs*、²⁶ *Particle‑based Semantic Occupancy* | 视觉‑几何‑深度学习耦合、非Lambertian 光照建模、概率占用映射、GPU‑加速稀疏求解 |
| ④ | **大模型（LLM / LMM）在机器人决策中的嵌入** | ④ *Words2Wheels*、¹⁷ *AlignBot*、²² *GauTOAO*、⁴⁴ *FOON*、²⁷ *LMMCoDrive*、⁴⁷ *Hierarchical LLMs‑in‑the‑Loop* | 语言驱动策略生成、任务‑层次规划、跨模态检索、协同调度、二层优化 |
| ⑤ | **多机器人协同与博弈控制** | ¹² *XP‑MARL*、³⁸ *RD3G*、³⁹ *SLIDE*、³⁷ *Bi‑objective Trail‑Planning*、⁴⁶ *Soft‑Capture RL*、⁴² *DynaMo* | 解决非平稳性、约束多玩家动态博弈、软捕获、视觉‑动力学习、双目标优化 |
| ⑥ | **感知‑驱动的抓取/交互与亲和力** | ⁶ *AOT*、¹⁵ *SpotLight*、²² *GauTOAO*、⁵¹ *Learning‑based Multi‑Contact Grasp*、²⁹ *Generative World Models for Manipulation* | 概念本体、功能亲和、全接触抓取、对象层次的世界模型 |
| ⑦ | **特殊平台（航空、软体、微型）** | ⑨ *Hook‑Based Aerial Payload*、¹⁹ *Flapping‑Wing Perching*、¹⁶ *Secure Quadrotor*、⁴⁰ *WeHelp*、⁴⁹ *Robotic Pollination* | 轨迹优化 + 互补约束、软抓手‑弹性机械、网络强化学习安全、辅助轮椅、微型机器人授粉 |
| ⑧ | **新颖感知与多模态融合** | ¹⁸ *Fusion in Context*、²³ *Human‑Robot Piano*、²¹ *RL with Lie‑Group Orientations*、⁴³ *Radar‑Odometry Point‑Cloud Extractors*、³⁵ *Acoustic Reflector Mapping* | 热成像+动作单元+语言、非语言同步、Lie 群姿态、雷达点云、声学回声映射 |
| ⑨ | **高效规划/采样/视角选择** | ³⁶ *Projection‑Based NBV*、⁴⁵ *C‑Uniform Trajectory Sampling*、³⁰ *Real‑Time Ellipsoidal MPC*、⁴⁴ *FOON*、⁴⁸ *Space‑Time Continuum* | 投影评估、控制均匀采样、Minkowski‑sum 约束、连续形体‑时间状态估计 |

> **总体趋势**：  
> 1. **学习加速的经典搜索**（如 A*、MPC）在满足安全约束的同时，借助 Transformer/深度网络显著提升实时性。  
> 2. **多模态、跨域信息融合**（视觉、深度、热、声音、语言）已成为提升感知鲁棒性与交互自然度的核心手段。  
> 3. **大模型渗透**：LLM/LMM 不再仅作语言接口，而是参与任务分配、策略生成、风险评估等高层决策环节。  
> 4. **协作博弈与非平稳学习**（XP‑MARL、RD3G、SLIDE）得到系统化方法论，尤其在自动驾驶/移动机器人集群中显现价值。  
> 5. **安全与鲁棒性**（Secure Quadrotor、RL‑with Lie Groups、Robust Reach‑Avoid Game）在实际部署阶段被严格验证，体现从算法到硬件的闭环验证趋势。

---

## 二、代表性工作详解  

### 1. 风险感知路径规划  
- **① Learning‑accelerated A* Search for Risk‑aware Path Planning**  
  - **问题**：在城市空域中，UAV 必须在满足安全阈值的同时最短路径（Constrained Shortest Path, CSP），该问题 NP‑hard，传统精确解法计算量大。  
  - **方法**：在传统 A* 基础上加入 **安全维度（ASD‑A\***），使搜索空间能够直接评估风险约束；进一步训练 **Transformer‑based 启发式网络** 来预测代价函数，从而大幅剪枝。  
  - **实验**：随机与真实城市模拟（包括建筑密集区），计算时间相比传统 CSP 求解下降 60% 以上，路径安全性满足预设阈值。  
  - **创新点**：首次将深度学习启发式与额外安全维度融合进 A*，实现了 **“学习加速的安全搜索”**。

### 2. 多模态运动预测与交互推理  
| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验场景 |
|------|------|----------|----------|----------|
| ② | **RHINO** | 用超图捕获车辆群体交互，实现多模态运动生成 | 多尺度 **Hypergraph Neural Network** + 关系推理；支持多种驾驶行为模式 | nuScenes、Waymo 开放数据集；显著提升预测精度（ADE/FDE 降 12%） |
| ⑤ | **RMP‑YOLO** | 先恢复缺失历史轨迹，再进行运动预测，兼容任意预测模型 | **Scene Tokenization** + **轨迹恢复模块**（基于局部地图拓扑与邻近交互） | Waymo Motion Prediction 竞赛 2024，获 **第三名**（SOTA） |
| ④ | **Words2Wheels** | 给定自然语言指令，自动生成风格化驾驶策略，无需示例数据 | **Style‑Customized Reward** + 大语言模型检索/适配；统计评估模块对齐用户偏好 | CARLA 仿真与真实车队实验，提升策略准确率 20%+ |
| ②⁴ | **Reactive Collision Avoidance** | 将感知、规划、控制统一为 **非线性 MPC + 自适应 CBF**，直接使用噪声 RGB‑D 进行实时避障 | NN‑增强深度修正 → 最小 TTC 关键点筛选 → 动态启发式约束调节 | 室内/户外四旋翼实验，零参数调优实现安全避障 |
| ③⁰ | **Real‑Time‑Feasible Collision‑Free Motion Planning For Ellipsoidal Objects** | 通过 **Minkowski‑sum 参数化** 实现椭球体间的可微分碰撞约束，嵌入 MPC | 预热轨迹给出紧凑的 over‑approx 参数，计算效率比分离平面法提升 2× | 自动驾驶车辆与 MAV 高速轨迹实验，实时（≤10 ms）求解 |

> **共同趋势**：从“只预测”转向 **“先修复 → 再预测”**（RMP‑YOLO），以及 **“从单车到群体/多模态交互”**（RHINO、Words2Wheels），凸显对 **动态不确定性** 的建模需求。

### 3. 视觉‑惯性 SLAM 与高层语义映射  
| 编号 | 题目 | 关键技术 | 实验验证 |
|------|------|----------|----------|
| ③ | **SLAM assisted 3D tracking for laparoscopic surgery** | ORB‑SLAM2 改进：**先验3D形状初始化、伪分割** + **姿态图约束** | In‑vivo / ex‑vivo 手术视频，鲁棒性提升 30%（快速运动、部分可见） |
| ⑬ | **Physically‑Based Photometric Bundle Adjustment** | 引入 **材质、光照、光路权重**，针对非Lambertian 场景的 PBA | 新建非Lambertian SLAM 数据集，位姿误差下降 18% |
| ³¹ | **Uncertainty‑Aware Visual‑Inertial SLAM with Volumetric Occupancy Mapping** | 深度网络输出 **深度+不确定性** → 通过 **概率融合** 形成稠密占用体素；子图对齐引入不确定性因子 | 两大基准（EuRoC、TUM‑VI）均超过最新 VIO 方法 10%+ |
| ⁴¹ | **Bundle Adjustment in the Eager Mode** | **PyTorch‑native BA**，稀疏自动微分 + GPU 加速；与 GTSAM、Ceres 对比快 18‑23× | 标准 BA 基准（BAL、TUM）展示显著加速 |
| ²⁵ | **Generation of Uncertainty‑Aware High‑Level Spatial Concepts in Factorized 3D Scene Graphs** | 用 **GNN** 在线从垂直平面学习 **房间/墙** 概念，自动生成可优化的因子及其协方差 | 仿真复杂建筑 + 真实工地实验，房间检测提升 20.7%，轨迹误差改进 19.2% |
| ²⁶ | **Particle‑based Instance‑aware Semantic Occupancy Mapping** | **S²MC‑PHD** 滤波器 + 记忆模块，联合估计占用、语义、实例 ID | Virtual KITTI‑2 与真实数据集，显著优于最新占用映射（mAP 提升 8%） |

> **趋势**：**从稀疏特征 SLAM 向密集占用 + 语义概念** 跨层次融合发展；**深度学习不确定性** 成为精细化映射的关键。

### 4. 大模型（LLM/LMM）在机器人决策中的渗透  
| 编号 | 题目 | 大模型角色 | 创新点 |
|------|------|------------|--------|
| ④ | **Words2Wheels** | LLM（GPT‑4 类）检索并自适应 **Driving Style Database**，生成 **Style‑Customized Reward** | 零示例风格生成，直接映射自然语言 → 控制奖励 |
| ¹⁷ | **AlignBot** | 微调 **LLaVA‑7B** 作为 GPT‑4o 的 **适配器**，将 **用户提醒（多模态）** 编码为指令 | 动态检索历史成功案例 → 任务规划成功率 86.8%（提升 65%） |
| ²² | **GauTOAO** | 零-shot **Vision‑Language Model**（CLIP/DINO）配合 **Gaussian 生成**，实现 **Task‑Oriented Affordance** | “静态相机，运动物体” 视角提升亲和力定位精度 |
| ⁴⁴ | **Bootstrapping Object‑level Planning with LLMs** | LLM 提取 **FOON**（功能对象网络） → 自动生成 **PDDL 子目标** | 对比直接 LLM 规划，成功率提升 30%+ |
| ²⁷ | **LMMCoDrive** | **Large Multimodal Model**（视觉+语言）处理 C‑BV 视图，输出 **调度+轨迹**，ADMM 优化 | 去中心化 AMoD 调度实验展示显著效率提升 |
| ⁴⁷ | **Hierarchical LLMs In‑the‑Loop Optimization** | LLM 用于 **任务配置与参数调节**（外层），内部为 **双层优化**（任务分配+路径规划） | 实时危害感知、监督者介入；真实机器人实验验证安全性 |

> **亮点**：LLM 已从 **“语言理解”** 进化为 **“任务抽象与约束生成”**，并且通过 **微调 + 检索**（AlignBot）或 **零‑shot VLM**（GauTOAO）实现了 **跨模态、跨域的即时规划**。

### 5. 多机器人协同与博弈控制  
| 编号 | 题目 | 关键问题 | 方法概述 | 实验成果 |
|------|------|----------|----------|----------|
| ¹² | **XP‑MARL** | MARL 中的 **非平稳性** | 基于 **优先级传播**：高优先级智能体先行动，动作通过 **Auxiliary MARL** 学习的优先级策略分配 | CAV 轨迹规划安全提升 84.4%，对比基线 12.8% |
| ³⁸ | **RD3G** | 多智能体约束动态博弈的 **求解速度** | **Newton‑based** 残差下降求解器，针对 **Generalized Sum Games** | 与其他同类求解器比较，收敛速度提升约 3× |
| ³⁹ | **SLIDE** | 在 **安全备份控制** 存在的前提下，让机器人 **最大化影响** 人类行为 | 人类模型为 **Goal‑Driven + Robot‑Conditioned**，在 **物理
