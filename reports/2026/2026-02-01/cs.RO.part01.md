# 2026-02-01 · cs.RO · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑01 cs.RO（机器人）日度研究动态报告**  

---  

## 一、热点方向概览  

| 序号 | 热点方向 | 涉及论文（篇号） | 关键技术关键词 |
|------|----------|-----------------|----------------|
| 1 | **去中心化群体形态控制与多机协同** | 1、14、15 | Meanshift‑based 质量分布、4‑D 时空规划、LLM‑驱动行为树、视觉感知安全过滤 |
| 2 | **几何感知运动规划（Riemannian / 时空）** | 2、14、21 | Riemannian 度量、mid‑point 逼近、流匹配 (Flow‑Matching) 结构化轨迹先验 |
| 3 | **风险感知端到端自动驾驶（长尾场景）** | 3 | 大规模视觉‑语言模型、长尾风险提示、三模态感知融合 |
| 4 | **层级模仿学习 / 轨迹分段与技能发现** | 4 | 弱监督宏观‑微观分段、Vector‑Quantized VAE、Option‑based 层级策略 |
| 5 | **跨形态视觉‑运动策略的自适应学习** | 5、7、11 | 对比提示学习、跨形体数据共训、RWKV‑KAN 高效骨干、动作一致正则化 |
| 6 | **大语言模型生成行为树用于协同作业** | 6 | LLM‑自动 BT 生成、全局 Blackboard 同步标记 |
| 7 | **统一触觉感知与力估计** | 8、12 | 基于形状的力推断、跨传感器潜在力空间、无 F/T 传感器约束 |
| 8 | **失效感知的双臂远程操作** | 9 | 保守价值学习 (Conservative Value Learning)、阻抗共享人机交互 |
| 9 | **Vision‑Language‑Action (VLA) 模型的高效推理** | 10、13、11 | Completion‑State Gating、Latent Reasoning、Flow‑Matching 轻量化 |
|10| **主动感知与信息驱动导航** | 16 | 强化学习 + 摄像头主动控制、体素信息增益奖励 |
|11| **多域（空‑地‑水）机器人设计与控制** | 17 | 惯性偏心重心、FOC 驱动统一推力、Hybrid‑NMPC‑PID |
|12| **无监督域适应与实例一致语义分割** | 18 | 3D 体素映射 + Foundation Model 实例分割、伪标签自监督 |
|13| **语义驱动的地图‑无导航与结构化轨迹先验** | 19、21 | CVAE 轨迹生成、VLM‑语义检索、几何成功概率场、Flow‑Matching 优化 |
|14| **可穿戴机器人用于止血** | 20 | 可形变环形结构、充气气囊、力学刚度实验 |

> **总体趋势**：在**系统级闭环**的需求推动下，研究正向 **“感知‑规划‑控制”** 的全链路统一迈进。大模型（VLM、LLM）为高层语义提供“通用知识”，而几何/物理模型、流匹配、保守价值学习等技术则负责 **实时、可靠的底层执行**。跨形态、跨域、跨传感器的 **通用表示学习** 成为提升样本效率和零样本适应的关键。

---  

## 二、关键技术与代表性论文详述  

### 1. 去中心化群体形态控制与多机协同  

| 论文 | 核心贡献 | 方法亮点 | 实验场景 |
|------|----------|----------|----------|
| **[1] Meanshift Shape Formation Control Using Discrete Mass Distribution** | 提出 **离散质量分布** 代替传统连续密度，解决复杂形状建模难题；设计 **全去中心化 mean‑shift 控制律** 与 **质量估计器**，实现 **形状自适应 + 群体规模弹性**。 | - 离散质量函数在采样点上定义，免去连续密度函数的求解。<br>- 质量估计在机器人间局部通信完成，理论上保证渐近收敛。<br>- 采用 mean‑shift 迭代实现全局分布匹配。 | 大规模仿真 + 真实机器人实验验证了形成“字母 A”、 “星形”等复杂图形，并在加入/移除机器人时保持形状。 |
| **[14] SPOT: Spatio‑Temporal Obstacle‑free Trajectory Planning for UAVs in an Unknown Dynamic Environment** | 4‑维时空规划 **无地图** 直接从视觉感知生成安全航线；引入 **备份规划模块** 防止动态障碍导致的死锁。 | - 将障碍预测与 **Safe Flight Corridor (SFC)** 结合，实时生成时空安全通道。<br>- 采用视觉分割‑跟踪实现动态/静态障碍区分。<br>- 规划器在不知道全局地图的情况下仍能保证全局可达性。 | Quadrotor 在室内外未知环境中实测，展示对快速移动障碍的及时规避，整体成功率高于同类基于地图融合的方案。 |
| **[15] SkySim: A ROS2‑based Simulation Environment for Natural Language Control of Drone Swarms using Large Language Models** | 构建 **LLM + 安全过滤** 的双层控制框架，使非专业用户可用自然语言指挥 **Crazyflie** 群体；安全层采用 **Artificial Potential Field** 实时微调轨迹。 | - ROS2 + Gazebo 完整仿真堆栈，支持 3、10、30 架规模的 swarm。<br>- LLM（Gemini 3.5 Pro）生成几何指令 → 空间路径点 → APF 修正。<br>- 20 Hz 控制频率，保证实时安全。 | 在多种几何原语（圆、线、字母）指令下，空间推理准确率 100%，未出现碰撞事故，验证了 **语言‑感知‑控制** 的闭环可行性。 |

**共性**：均围绕 **“高层语义 → 低层安全执行”** 进行层次化设计；**去中心化**（[1]）与 **无地图感知**（[14]）为多机协同提供了可扩展的技术基石；**LLM** 与 **安全过滤**（[15]）展示了大模型在行为生成中的潜在安全风险与缓解路径。

---

### 2. 几何感知运动规划（Riemannian / 时空）  

| 论文 | 核心贡献 | 方法亮点 | 实验对象 |
|------|----------|----------|----------|
| **[2] Geometry‑Aware Sampling‑Based Motion Planning on Riemannian Manifolds** | 首次在**采样‑基**规划中直接使用 **Riemannian 度量**，实现高维系统的 **几何保真** 路径搜索。 | - **Mid‑point 近似** 证明三阶精度匹配真实测地线距离。<br>- 基于 **自然梯度** 的局部重traction 规划器，兼容任意 Riemannian 度量（如动能度量）。<br>- 与数值 Geodesic Solver 相比，计算复杂度显著降低。 | 2‑link 平面臂、7‑DoF Franka 手臂（动能度量）以及 **SE(2)** 非完整约束（小车）实验，均获得比 Euclidean 采样规划显著更低的路径代价。 |
| **[14] SPOT**（同上） | 将 Riemannian 思想隐式体现在 **时空安全走廊** 的生成中，使得轨迹在 **速度‑加速度** 空间上保持最短且安全。 | - 采用 **4‑D** (x,y,z,t) 规划空间，隐式嵌入动态障碍的运动模型。 | 同上，针对 UAV 动态避障。 |
| **[21] StepNav: Structured Trajectory Priors for Efficient and Multimodal Visual Navigation** | 将 **几何成功概率场** 与 **Flow‑Matching** 结合，构建 **结构化、多模态** 轨迹先验，取代随机噪声的生成方式。 | - 首先通过几何场定位所有可行走廊，形成 **离散轨迹集合**（多模态）。<br>- 将该集合用于 **条件 Flow‑Matching** 的初始化，大幅降低生成步骤。<br>- 引入平滑‑安全正则化，确保物理可行。 | 室内视觉导航实验（模拟 + 实际机器人），在成功率、路径长度、推理延迟上均超越基于随机噪声的生成式规划。 |

**共性**：**几何先验**（Riemannian、时空走廊、成功概率场）在采样/生成阶段被显式利用，显著提升 **路径质量** 与 **计算效率**。这些工作表明，**几何信息的直接建模** 正在从“后处理优化”转向“规划层面固有”。  

---

### 3. 风险感知端到端自动驾驶（长尾场景）  

| 论文 | 核心贡献 | 方法亮点 | 实验验证 |
|------|----------|----------|----------|
| **[3] HERMES: A Holistic End‑to‑End Risk‑Aware Multimodal Embodied System with Vision‑Language Models for Long‑Tail Autonomous Driving** | 首次将 **长尾风险线索**（Hazard‑centric cues）注入到 **VLM‑驱动** 的端到端驾驶网络；提出 **三模态驾驶模块**（多视角感知、历史运动、语义引导）实现 **风险感知轨迹规划**。 | - **Foundation‑model‑assisted 标注管线** 自动生成 **Long‑Tail Scene Context** 与 **Planning Context**，包括危险指示与安全偏好。<br>- **Tri‑Modal Fusion** 在感知层融合视觉、历史轨迹、语言提示，形成风险权重的控制信号。<br>- 通过对 **长尾混合交通** 数据集的专门评估，展示对罕见场景的鲁棒提升。 | 在真实采集的长尾数据集上，成功率与安全指标均明显优于同类 VLM‑驱动和传统端到端基线。 |

**趋势**：随着 **大模型** 在感知层的普及，**风险提示** 与 **安全偏好** 正在通过结构化标签与多模态融合方式嵌入到端到端决策回路中，形成 **“感知‑语言‑风险‑控制”** 的闭环。  

---

### 4. 层级模仿学习与技能发现  

| 论文 | 核心贡献 | 方法亮点 | 任务评测 |
|------|----------|----------|----------|
| **[4] Offline Discovery of Interpretable Skills from Multi‑Task Trajectories** | 设计 **LOKI** 三阶段框架，实现 **离线、无奖励、无子任务标注** 的技能发现并用于层级模仿。 | - **弱监督宏观分段**：基于 **Alignment‑enforced Vector Quantized VAE**，利用粗粒度任务标签进行宏观切分。<br>- **微观分段**：自监督序列模型 + 迭代聚类细化子技能边界。<br>- **Option‑based** 上层策略引入 **learned termination β**，实现明确的技能切换。 | 在 **D4RL Kitchen** 基准上取得显著成功率提升，且所发现的技能在语义上与人类直觉匹配，能够组合成全新任务。 |

**共性**：通过 **分层分段 + 向量量化** 的方式，将长时间序列自动切割为 **可解释、可复用的子技能**，为 **离线大规模演示数据** 的利用提供了新的思路。  

---

### 5. 跨形态与通用机器人行为模型  

| 论文 | 核心贡献 | 方法亮点 | 实验对象 |
|------|----------|----------|----------|
| **[5] Learning Adaptive Cross‑Embodiment Visuomotor Policy with Contrastive Prompt Orchestration (CAPO)** | 引入 **对比提示学习** 与 **自适应提示编排**，在视觉‑动作‑语言三维空间中分离任务特征与域特征，实现 **跨形态零样本适应**。 | - **Hybrid Contrastive Learning**：视觉‑动作‑文本三路对比，生成多模态提示库。<br>- **Prompt Orchestration**：依据实时观测动态加权组合提示，生成最优状态表示。<br>- 抑制源域过拟合，提升对 **illumination、FoV、旋转** 等变化的鲁棒性。 | 在多个跨形态基准（不同相机视角、机器人尺寸）上，CAPO 在样本效率与零样本性能上均显著优于 SOTA。 |
| **[7] A Systematic Study of Data Modalities and Strategies for Co‑training Large Behavior Models for Robot Manipulation** | 大规模 **共训实验**（4 000 h 机器人/人类数据 + 5 0M 视觉‑语言样本），系统评估 **五类共训模态**（vision‑language、密集语言标注、跨形体机器人、人体视频、离散动作 token）以及 **单/多阶段训练策略** 对策略泛化的影响。 | - 发现 **视觉‑语言 + 跨形体机器人** 数据显著提升对分布转移、未知任务的泛化；<br>- **离散动作 token** 效果有限；<br>- **链式思考 (CoT) 轨迹** 并未在本基准提升性能。 | 评估 89 种策略，涉及 58 000 次仿真滚动 + 2 835 次真实滚动，提出 **组合有效模态** 能实现 **快速微调** 适应长时序 dexterous 任务。 |
| **[11] KAN‑We‑Flow? Advancing Robotic Manipulation with 3D Flow Matching via KAN & RWKV** | 将 **RWKV‑KAN** 轻量化骨干引入 **3D Flow Matching**，实现 **高效、单步** 的动作生成；提出 **
