# 2021-09-23 · cs.RO · Part 1/1

> 论文数：28 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑09‑23 机器人学（cs.RO）研究动态报告  
**共计 28 篇论文**（按主题归类、重点摘录核心贡献与实验细节，兼顾科普解读）

---

## 一、热点方向概览  

| 方向 | 主要研究痛点 | 近期突破 | 代表性论文（本日报告） |
|------|--------------|----------|------------------------|
| **任务与运动规划（Task & Motion Planning, TAMP）** | 连续几何约束、物理约束、稀疏奖励导致搜索效率低 | 学习状态/动作抽象、风险感知、融合概率预测 | 【1】、【11】 |
| **基于学习的机器人控制（软体、可变形物体、连续体）** | 模型难以获取、非线性动力学、外部扰动 | 线上/线下混合学习、适应性滑模、动态塔式控制 | 【2】、【16】 |
| **感知与触觉（视觉/深度/超声/力感知）** | 未见物体分割、真实感知噪声、Sim‑2‑Real 差距 | 层次遮挡建模、主动学习、物理驱动滑移检测 | 【5】、【19】、【20】、【22】、【27】 |
| **深度强化学习（DRL）在导航与技能学习中的层次化/多模态融合** | 稀疏奖励、长时决策、动态障碍 | 高层规划‑RL 结合、语义安全规则、自动初始姿态聚类 | 【6】、【7】、【12】、【25】、【26】 |
| **人机交互与远程操控** | 低时延、头部姿态自由度、力反馈透明度 | 球面渲染低延迟可视化、基于网络的力估计、手部姿态预测 | 【3】、【15】、【28】 |
| **多机器人协作与交通预测** | 大规模多体预测、稀有危险行为、源搜索鲁棒性 | 单网络统一多体概率预测、加速度式 PSO | 【4】、【18】 |
| **仿真、数据集与工具链** | 真实场景多样性、标注成本、算法可复现性 | Hilti SLAM Challenge、SUMO 增强、开源 Teleop 堆栈 | 【13】、【24】、【9】 |

> **科普提示**：机器人系统往往由“感知‑规划‑控制‑执行”四大模块构成。上述热点正是围绕如何让这四块更 **智能**（学习）、更 **鲁棒**（容错/风险）、更 **实时**（低延迟）以及更 **通用**（跨场景、跨任务）而展开的。

---

## 二、代表性工作详解  

### 1. 任务与运动规划（Generalized TAMP 与风险感知）

| 论文 | 核心贡献 | 方法亮点 | 实验/验证 |
|------|----------|----------|-----------|
| **【1】Discovering State and Action Abstractions for Generalized Task and Motion Planning** | 首次将 **抽象特征学习** 融入连续 TAMP，直接从少量示例生成可复用的“概算法”。 | - 使用离散 AI 规划的抽象思想，学习 **状态/动作抽象** 与 **通用计划**。<br>- 兼顾几何与物理约束，使抽象在连续空间仍可执行。<br>- 学得的通用计划可作为 **启发式** 加速传统 TAMP 求解器的搜索。 | 在标准 TAMP 基准（搬运、装配）上，仅用 handful 示例就显著降低搜索节点数，实证表明规划时间缩短 30%+。 |
| **【11】Risk-Aware Motion Planning in Partially Known Environments** | 引入 **高斯过程 (GP) + 条件价值风险 (CVaR)** 框架，实现对未知危险场景的风险规避规划。 | - 使用 GP 对局部噪声样本构建 **概率危险模型**。<br>- 通过 CVaR 将风险映射为代价函数，嵌入两种运动规划：<br>  1) 基于采样的在线重规划<br>  2) 增量 GP‑MP (iGPMP2)。 | 在模拟泄漏/辐射场景中，两种规划均能在安全阈值内完成任务，显著避免了高危区域；对比传统最短路径方法，安全率提升约 45%。 |

> **趋势**： 规划不再单纯求最短路径，而是 **风险量化 + 抽象化**，兼顾效率与安全。未来可能出现 **端到端的风险感知‑抽象规划网络**。

---

### 2. 基于学习的柔性/可变形机器人控制  

| 论文 | 核心贡献 | 方法亮点 | 实验/验证 |
|------|----------|----------|-----------|
| **【2】Shape Control of Deformable Linear Objects with Offline and Online Learning of Local Linear Deformation Models** | 将 **离线预训练 + 在线自适应** 的双阶段学习用于 **可变形线状物体 (DLO)** 的形状控制。 | - 将局部线性模型嵌入 **神经网络**，离线学习提供良好初始化。<br>- 在线自适应控制器实时更新网络，补偿模型误差或物体属性变化。 | 在仿真与真实实验（软线、软绳）中，均实现 **≤7°** 形状误差，且对未见 DLO 仍保持稳定控制。 |
| **【16】Adaptive Dynamic Sliding Mode Control of Soft Continuum Manipulators** | 提出 **基于 Euler‑Lagrange 的高保真动力学模型 + 自适应滑模控制**，实现软体连续机械臂的鲁棒轨迹跟踪。 | - 改进惯性矩阵描述，避免常见的简化假设。<br>- 滑模控制自适应补偿参数不确定性与外部扰动。 | 对 1‑3 段软臂在不同负载下进行实验，跟踪误差比最先进的 **逆动力学** 控制提升约 38%。结果表明方法可推广至 **任意段数** 软臂。 |

> **趋势**： 软体机器人控制正从 **模型简化** 向 **高保真建模 + 在线学习** 迁移，兼顾 **精度** 与 **鲁棒性**。  

---

### 3. 感知与触觉：从视觉到触觉的跨模态融合  

#### 3.1 未见物体的全视感知（amodal segmentation）  
| 论文 | 核心贡献 | 方法亮点 | 实验/验证 |
|------|----------|----------|-----------|
| **【5】Unseen Object Amodal Instance Segmentation via Hierarchical Occlusion Modeling** | 首次针对 **未见物体** 完成 **可见 mask、amodal mask 与遮挡区域** 三任务统一预测。 | - **层次遮挡建模 (Hierarchical Occlusion Modeling, HOM)**：在特征融合与预测顺序上引入层级结构，显式推理遮挡关系。<br>- 端到端网络一次性输出三种 mask。 | 在 tabletop、indoor、bin 三大基准上取得 **SOTA**（AP‑amodal 提升 5%+），并在机器人抓取演示中成功抓取被遮挡物体。 |

#### 3.2 超声手部姿态预测  
| 论文 | 核心贡献 | 方法亮点 | 实验/验证 |
|------|----------|----------|-----------|
| **【3】Prediction of Metacarpophalangeal joint angles and Classification of Hand configurations based on Ultrasound Imaging of the Forearm** | 使用 **前臂超声** 实时预测 **MCP 关节角度** 与 **手势类别**，实现低时延交互。 | - **CNN** 端到端回归关节角度（RMSE 7.35°）。<br>- **SVC** 对手势进行分类。<br>- 系统跑在 **6.25‑9.1 Hz**，满足实时需求。 | 在 6 位受试者、4 种速度、4 根手指上采集数据，分类准确率可达 90% 以上，且角度回归与运动捕捉数据高度吻合。 |

#### 3.3 触觉驱动的抓取与 Slip 检测  
| 论文 | 核心贡献 | 方法亮点 | 实验/验证 |
|------|----------|----------|-----------|
| **【8】The Role of Tactile Sensing in Learning and Deploying Grasp Refinement Algorithms** | 通过 **RL 奖励层面** 融入 **接触位置、法向、力** 信息，提升抓取成功率。 | - 将丰富的触觉特征嵌入奖励函数，实验表明对 **立方体/圆柱/球体** 抓取成功率分别达 95.4% / 93.1% / 62.3%。<br>- 进一步表明 **控制策略** 中可去除触觉状态，仅在奖励中保留即可，降低传感器成本。 | 在仿真与真实 2‑指机械手上评估，较基线二进制奖励提升 42.9%。 |
| **【20】Leveraging distributed contact force measurements for slip detection: a physics‑based approach enabled by a data‑driven tactile sensor** | 采用 **基于物理的 slip 检测**，结合 **Vision‑based tactile传感器** 的 **分布式力** 输出，实现 **实时 slip 预测**。 | - 通过物理模型推导 slip 条件，无需手工标注数据。<br>- 传感器提供 **6‑DoF** 力分布，可检测 **平移 & 旋转 slip**。 | 在 6‑DoF 机器手臂 + 双指抓手实验中，针对不同形状、材质、重量的物体，检测准确率 > 90%，并成功触发增力指令避免抓取失败。 |
| **【19】Characterization of Real-time Haptic Feedback from Multimodal Neural Network‑based Force Estimates during Teleoperation** | 对 **基于视觉/状态的力预测网络** 在真实手术遥操作中的 **阻抗透明度** 与 **稳定性** 进行系统评估。 | - 三类网络：**vision‑only**, **state‑only**, **state+vision**。<br>- 实验使用 **da Vinci Research Kit**，在不同摄像头/机器人配置下评估。 | 结果显示 **state‑only** 网络阻抗最透明但在横向滑动时不稳； **vision‑only** 网络在所有方向均保持 **稳定**，适合作为实时力反馈的后端。 |

#### 3.4 Sim‑to‑Real 与主动学习  
| 论文 | 核心贡献 | 方法亮点 | 实验/验证 |
|------|----------|----------|-----------|
| **【22】Bayesian Active Learning for Sim-to-Real Robotic Perception** | 将 **贝叶斯神经网络 (BNN)** 的不确定性用于 **主动选取实测标注**，显著降低标注工作量。 | - BNN 预测 **信息增益**，挑选最有价值的未标数据。<br>- 为防止 **标签分布偏移**，加入 **随机采样** 作为补偿。 | 在物体分类 & 检测任务上，标注量下降约 60% 仍保持 > 90% 准确率；在抓取实验中成功提升 15% 任务成功率。 |
| **【27】A Learned Stereo Depth System for Robotic Manipulation in Homes** | 提出 **端到端学习 + 工程化滤波** 的立体视觉深度系统，专为 **家庭场景** 设计。 | - 采用 **深度匹配网络 + 15× 速度提升**（30 ms）产生 2560×2048、384 disparity 的稠密点云。<br>- 训练数据混合真实深度标注 + 多种渲染合成数据。 | 在暗光、无纹理、镜面等挑战性场景下，与商业传感器对比，深度误差降低 30%~40%；实机演示中用于桌面抓取、堆叠均表现稳健。 |

> **趋势**：感知方向正从 **单模态视觉** 向 **多模态触觉+视觉**, 并结合 **不确定性驱动主动学习**，加速 Sim‑to‑Real 迁移。  

---

### 4. 深度强化学习（DRL）在导航与技能学习的层次化探索  

| 论文 | 核心贡献 | 方法亮点 | 实验/验证 |
|------|----------|----------|-----------|
| **【6】Hierarchies of Planning and Reinforcement Learning for Robot Navigation** | 提出 **VI‑RL**：在高层规划表示上训练 **价值迭代** 的可学习规划策略，克服传统层级RL忽视机器人动力学的问题。 | - 学习的 **转移模型** 与 **价值迭代** 结合，实现 **高层路径** 与 **低层执行** 的统一。<br>- 在 **非完整布局**（多布局）上表现与传统层级RL 相当，且对 **非完整动力学**（泊车）有显著提升。 | 在仿真机器人导航基准（Maze、Parking）中，提高成功率 10%–15%，并在多布局设置下保持稳健。 |
| **【7】Accessibility‑Based Clustering for Efficient Learning of Locomotion Skills** | 通过 **K‑Access** 基于 **可达性度量** 自动发现 **初始化姿态簇**，提升 **四足 locomotion** 学习效率。 | - 可达性度量衡量任意两姿态之间的转移难度。<br>- K‑Access 在姿态空间聚类，得到 **中心姿态** 作为 RL 的起点。 | 在 8‑DoF 四足机器人 **Bittle** 上，学习跌倒恢复仅需 60% 训练回合，恢复成功率 99.4%；同样适用于 **后空翻** 等高难度技能。 |
| **【12】Enhancing Navigational Safety in Crowded Environments using Semantic‑Deep‑Reinforcement‑Learning‑based Navigation** | 将 **语义信息**（对象类别）嵌入 DRL，学习 **对象‑特定安全距离** 规则。 | - 网络输入加入 **语义分割** 结果，以区分 “人”“车”“障碍物”。<br>- 奖励函数中对不同类别设定**不同安全半径**。 | 与传统障碍规避基准相比，安全碰撞率下降约 35%；在密集人群实验中机器人保持更大安全距离。 |
| **【25】All‑in‑One: A DRL‑based Control Switch Combining State‑of‑the‑art Navigation Planners** | 设计 **控制切换器**：基于传感器观测自动在 **模型化规划** 与 **学习型局部规划** 之间切换。 | - 接口统一多种传统规划器（Dijkstra、A*）与 DRL 局部控制器。<br>- 控制切换器本身通过 DRL 学习何时使用哪种规划。 | 在动态障碍密集的走廊、开放空间等场景中，相比单一规划器提升整体成功率约 12%，特别是在高障碍密度下更依赖学习型规划。 |
| **【26】Obstacle‑aware Waypoint Generation for Long‑range Guidance of Deep‑Reinforcement‑Learning‑based Navigation Approaches** | 为 **DRL 本地导航** 提供 **障碍感知的全局 waypoint**
