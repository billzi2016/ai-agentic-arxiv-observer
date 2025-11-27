# 2025-11-21 · cs.RO · Part 1/1

> 论文数：34 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2025‑11‑21 cs.RO 日研报  
**总览**：本日共收录 34 篇机器人学（cs.RO）论文，涉及 **感知硬件、移动与飞行平台、跨形体学习、语言‑视觉‑行为统一、规划与验证、以及大规模数据集/仿真** 等七大热点方向。整体趋势表现为：

1. **硬件‑感知端向压缩采样、单像素/软体结构等创新，显著降低布线与计算开销**；  
2. **多机群协同与动态环境导航** 逐步从传统势场向 **预测‑多帧约束、向量成本博弈** 等更具前瞻性的决策框架迁移；  
3. **跨平台、跨形体的统一动作/语言表示** 正在通过 **相机外参校准、LLM‑驱动的设计与推理** 获得突破；  
4. **大规模、对齐的三维/多模态数据集**（MobileOcc、FORWARD、RoboCOIN 等）为 **通用机器人基础模型（Foundation Models）** 的预训练提供了关键支撑；  
5. **安全、可验证的行为规划** 通过 **Signal Temporal Logic、向量成本游戏、以及 regulator‑in‑the‑loop** 等技术实现了更可解释、可监管的系统。  

下面对每个热点方向进行细分概述，并对所有 34 篇工作逐一给出核心贡献、方法要点、实验场景及潜在应用。报告兼顾 **技术细节** 与 **科普解释**，方便非专业读者快速把握研究价值。

---

### 1️⃣ 触觉感知与硬件压缩采样  
| # | 论文 | 核心贡献 | 方法亮点 | 实验/结果 | 可能应用 |
|---|------|----------|----------|-----------|----------|
| 1 | **Single‑Pixel Tactile Skin via Compressive Sampling** | 首次在硬件层面实现 **单像素** 触觉皮肤：整个传感阵列只需 **1 条输出**，其余为少量输入线。 | 每个感知单元配备微型 MCU，直接在硬件中完成 **分布式压缩感知**（weighted analog sum）。支持 **自适应重建**：仅用 7% 数据即可完成快速定位，随后逐步提升分辨率。 | 在 3500 FPS 采样率下完成 **物体分类**，8 ms 投射冲击被重建为 23 帧；实现了 **高实时性** 与 **低布线复杂度**。 | 大面积机器人皮肤、假肢触觉、人与机器的高速交互界面。 |

**科普**：传统触觉阵列需要上千根线直接读取每个点的数据，导致布线混乱、带宽瓶颈。该工作把所有点的信号在硬件内部“压缩”成一个总和，只在需要时解压，类似把一本书的内容浓缩成一句话，再在阅读时慢慢展开细节，极大降低成本并提升速度。

---

### 2️⃣ 多无人机（UAV）群体路径规划与动态避障  
| # | 论文 | 核心贡献 | 方法亮点 | 实验/结果 | 可能应用 |
|---|------|----------|----------|-----------|----------|
| 2 | **Multi‑UAV Swarm Obstacle Avoidance Based on Potential Field Optimization** | 将 **改进的多机器人形成势场（MRF‑IAPF）** 与单机 **改进APF** 融合，解决传统势场导致路径冗余与突变的问题。 | 三类交互力（障碍排斥、机间相互作用、目标吸引）+ **碰撞风险评估 + 子目标辅助**。 | 相比传统 APF，显著降低路径长度、提升航向平滑度；在 **静态未知障碍** 环境中成功保持编队。 | 大规模编队巡检、灾害搜救、空中物流。 |
| 8 | **Reflection‑Based Relative Localization for Cooperative UAV Teams Using Active Markers** | 首次利用 **标记反射（原本的干扰）** 进行 **相对定位**，不依赖事先的尺寸或标记布局。 | 对不规则表面（含动态水面）建模不确定性；无需标记阵列、适用于 **异构机队**。 | 室内/室外实验显示 **30 m+** 有效范围、定位精度优于现有方法。 | 多机协作、海上无人机编队、复杂环境定位。 |
| 29 | **LEARN: Learning End‑to‑End Aerial Resource‑Constrained Multi‑Robot Navigation** | 轻量 **两阶段安全驱动 RL** 框架，专为 **nano‑UAV**（Crazyflie）设计。 | 低分辨率 ToF + 简易运动规划 → **注意力‑based RL**；资源占用极低。 | 仿真提升 10% 性能；6 架 Crazyflie 实机全在板上运行，最高 2 m/s，穿越 0.2 m 隙缝。 | 微型无人机团队、室内外快速勘测、低成本灾害监测。 |

**科普**：在群体飞行中，传统的势场方法会把每只无人机当作“电荷”，但电荷之间的排斥常导致波动和不必要的绕行。这些工作通过**引入更细致的交互力模型、子目标辅助以及利用原本被视为噪声的光学反射**，让无人机团队在复杂环境中更加稳健且省资源。

---

### 3️⃣ 语义占据感知与人类‑机器人共存  
| # | 论文 | 核心贡献 | 方法亮点 | 实验/结果 | 可能应用 |
|---|------|----------|----------|-----------|----------|
| 3 | **MobileOcc: A Human‑Aware Semantic Occupancy Dataset for Mobile Robots** | 首个专注 **行人丰富环境** 的 3D 语义占据数据集。 | **网格优化**：从单张图像重建可变形人形体，结合 LiDAR 点云进行细化。提供 **占据预测** 与 **行人速度预测** 两大基准。 | 基准实验显示在不同传感输入（单目、双目、全景）上均可取得可复现的基准分数；方法对 3D 人体姿态数据同样有效。 | 移动机器人导航、社交机器人、城市机器人。 |
| 15 | **FORWARD: Dataset of a forwarder operating in rough terrain** | 高分辨率 **多模态森林机械** 数据集，包含 18 h 实际作业、激光点云、IMU、摄像头等。 | 采集并标注 **作业要素、路径、负载、轨迹**，提供 **道路通行性、障碍感知、自动化控制** 基准。 | 数据集公开，可用于 **森林机械自主控制、燃料消耗预测、环境感知**。 | 森林机械自动化、智慧林业、仿真平台校准。 |
| 6 | **H‑GAR: A Hierarchical Interaction Framework via Goal‑Driven Observation‑Action Refinement for Robotic Manipulation** | 将 **目标驱动的观察生成** 与 **动作细化** 融合，提升围绕目标的连续操控一致性。 | 两阶段：① 目标观察 + 粗动作草图；② **Goal‑Conditioned Observation Synthesizer (GOS)** 生成中间观察；③ **Interaction‑Aware Action Refiner (IAAR)** 用历史动作记忆细化动作。 | 在模拟和真实机械臂任务上取得 **SOTA**；实现更高的目标一致性与动作连贯性。 | 高精度装配、服务机器人、交互式加工。 |
| 12 | **Simulation of Active Soft Nets for Capture of Space Debris** | 首个 **软体网捕获空间碎片** 的完整仿真平台（基于 MuJoCo），涵盖 **网体动力学、碰撞、轨道力学**。 | 对不同 **柔顺度** 的网体进行比较；配合 **滑模控制** 提升捕获成功率。 | 软网在 **100%** 测试案例中成功捕获 Envisat；柔顺度高的网体表现更好。 | 太空垃圾清理、在轨服务、软体机器人研究。 |
| 13 | **Leveraging CVAE for Joint Configuration Estimation of Multifingered Grippers from Point Cloud Data** | 用 **条件变分自编码器 (CVAE)** 从点云直接回推多指抓手的关节角度。 | 只需 **关键结构点云**，在 0.05 ms 内给出配置；在 MultiDex 数据上精度匹配 SOTA。 | 速度极快，适用于 **实时抓取规划** 与 **视觉‑触觉闭环**。 | 机器人抓取、手部姿态估计、智能制造。 |
| 14 | **MonoSpheres: Large‑Scale Monocular SLAM‑Based UAV Exploration through Perception‑Coupled Mapping and Planning** | 首次实现 **基于稀疏单目 SLAM** 的大范围 **3D 探索**。 | 通过 **超采样自由空间、深度不确定性标记** 解决稀疏深度；规划层采用 **快速重规划 + 视场感知控制**。 | 在真实室内/室外无结构环境中完成 **首次单目 3D 探索**；实现 78 k m² 规模。 | 低成本无人机勘测、灾后快速测绘、救援。 |
| 16 | **Robot Confirmation Generation and Action Planning Using Long‑context Q‑Former Integrated with Multimodal LLM** | 引入 **长上下文 Q‑Former** 捕获完整视频的前后依赖，提升 **机器人动作确认** 与 **步骤规划**。 | 视频整体建模 + 文本嵌入直接喂入 LLM 解码器；在 **YouCook2** 上提升确认准确率。 | 实验表明 **确认生成质量** 对后续规划至关重要。 | 人机协作、工业装配、家庭助理。 |
| 22 | **Feasibility of Embodied Dynamics Based Bayesian Learning for Continuous Pursuit Motion Control of Assistive Mobile Robots** | 使用 **贝叶斯推理** 将脑‑电（EEG）解码映射到 **加速度‑层面的运动模型**，实现 **连续追踪控制**（非离散指令）。 | 采用 **ARD 特征选择 + 在线学习**；在 16 h EEG 数据上相较传统方法 **误差降低 72%**。 | 为残障人士的轮椅提供更自然、实时的速度/方向控制。 | 脑‑机接口、辅助机器人、智能轮椅。 |
| 28 | **Vision‑Guided Optic Flow Navigation for Small Lunar Missions** | 轻量 **光流 + 激光测距** 组合，实现 **CPU‑Only** 的月面降落姿态估计。 | 采用 **最小二乘运动场反演**，针对 **平面/球面** 月面几何进行深度建模；稀疏 Lucas‑Kanade 特征。 | 在合成月南极图像上对 **复杂地形** 误差 <10%，对常规地形 <1%。 | 小型月球探测器、低功耗深空导航。 |

**科普**：占据感知类似于在三维空间里画出“哪些位置被占用了”。这些工作从 **细粒度的人体建模**、**森林机械的全景记录** 到 **软体网捕获太空垃圾**，展示了机器人如何在 **复杂、动态且充满人类活动的环境** 中精准感知并安全决策。

---

### 4️⃣ 跨形体动作统一与大语言模型驱动的机器人设计  
| # | 论文 | 核心贡献 | 方法亮点 | 实验/结果 | 应用前景 |
|---|------|----------|----------|-----------|----------|
| 4 | **Unify Robot Actions in Camera Frame** | 首次提供 **训练‑无关、机器人‑独立的相机外参标定流水线 (CalibAll)**，把不同平台的动作映射到统一的 **相机坐标系**。 | 粗到细：**时间 PnP** 初始化 → **可微渲染** 精细化；生成 **TCP‑pose** 与辅助标注；覆盖 4 类机器人、16 套数据共 97 k 片段。 | 在仿真与真实机器人任务上，跨形体预训练使用统一动作取得 **SOTA**。 | 跨平台操作库、机器人云端学习、统一数据收集。 |
| 5 | **MfNeuPAN: Proactive End‑to‑End Navigation in Dynamic Environments via Direct Multi‑Frame Point Constraints** | 引入 **多帧点约束**（当前 + 未来帧）进行 **主动式导航**，突破单帧感知的局限。 | 预测模块预估移动障碍的未来轨迹；导航控制利用 **多帧约束** 实现**预防式规避**。 | 仿真与真实实验显示在未知动态环境中更稳健、更高效。 | 自动驾驶、物流机器人、仓库动态避障。 |
| 9 | **Efficient Robot Design with Multi‑Objective Black‑Box Optimization and Large Language Models** | 将 **LLM** 融入 **黑盒优化** 循环，实现 **设计空间的语义引导采样**。 | 同步进行传统采样 + LLM 生成采样，LLM 接收问题设定与反馈；提升收敛速度。 | 实验证明在机器人结构搜索中显著提升采样效率；讨论了 LLM 的局限性（如误导性建议）。 | 快速原型、可解释的机器人形体搜索、设计自动化。 |
| 10 | **TP‑MDDN: Task‑Preferenced Multi‑Demand‑Driven Navigation with Autonomous Decision‑Making** | 提出 **多需求导航** 基准与 **AWMSystem**（BreakLLM、LocateLLM、StatusMLLM）实现 **任务偏好驱动** 的长航线导航。 | 使用 **MASMap**（3D 点云 + 2D 语义）构建空间记忆； **Dual‑Tempo** 结合零样本规划与强化学习细控； **Adaptive Error Corrector** 实时纠错。 | 在多需求场景中显著超越现有基线的感知准确度与导航鲁棒性。 | 家庭助理、仓储机器人、个人化服务机器人。 |
| 18 | **Agility Meets Stability: Versatile Humanoid Control with Heterogeneous Data** | 首个 **统一的单一政策** 同时实现 **高动态敏捷动作** 与 **极端平衡**，通过 **异构数据**（人类动作捕捉 + 合成平衡）训练。 | **混合奖励**：所有数据共享跟踪目标；仅在合成平衡数据上加入平衡先验；**自适应采样 + 动作特定奖励整形**。 | 在 Unitree G1 上实现 **舞蹈、跑步** 与 **“Ip Man”式深蹲** 零-shot；展示了单模型的多样能力。 | 人形服务机器人、救援、娱乐表演。 |
| 19 | **Vector Cost Behavioral Planning for Autonomous Robotic Systems with Contemporary Validation Strategies** | 将 **向量成本双矩阵博弈** 推广至 **任意多目标**，并配合 **
