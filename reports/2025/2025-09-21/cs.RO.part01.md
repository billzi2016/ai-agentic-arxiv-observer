# 2025-09-21 · cs.RO · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑09‑21 cs.RO 研究动态报告**  
（共 23 篇稿件，依据标题+摘要原文撰写，未作任何捏造或推断）

---

## 一、当日热点方向概览

| 热点方向 | 核心技术趋势 | 代表性论文（编号） |
|---|---|---|
| **情感感知与自适应社会机器人** | 离线强化学习 (offline RL)、多模态情绪识别、机器人‑人交互安全性 | 1、17 |
| **基于大模型的多模态人‑机／机器人‑群交互** | 大语言模型 (LLM) 驱动的上下文生成、意图识别、任务规划；多模态输入（文本、语音、视觉） | 4、15、20、23 |
| **力感知、触觉与模仿学习的融合** | 双环控制、Transformer 模仿策略、无外部力/扭矩传感器的力估计、交互式运动规划 | 5、10、11、14 |
| **高动态与高风险任务的端到端学习** | 高速决策（GRU、GRU‑+‑LiDAR）、离线/在线 RL、低延时推理 | 2、3、9、12、13、18 |
| **几何/姿态表示与运动规划的理论突破** | SE(3) 抓取生成、刚体运动插值、Koopman‑基状态空间、凸优化定位、扩散模型的多样性生成 | 6、8、16、21 |
| **多智能体协同与分布式控制** | 去中心化 Transformer、扩散策略、噪声鲁棒的轨迹生成、音视协同导航 | 4、15、20、23 |
| **机器人系统平台与基准** | 开源框架、统一数据管线、真实‑仿真跨域评估 | 11、12、19、22 |

从整体上看，**“大模型 + 多模态感知”** 以及 **“离线/安全学习”** 成为两大驱动力：既要提升机器人的社会智能、交互自然度，又要在安全、数据稀缺的真实世界中实现可靠学习；与此同时，**几何‑物理耦合的理论方法**（如 Koopman、刚体插值）在提升模型可解释性和数据效率方面获得关注。

---

## 二、代表性工作细致解读

### 1. 社交机器人与情感适应
| 编号 | 题目 | 关键贡献 | 方法亮点 | 实验与结果 |
|---|---|---|---|---|
| **1** | *Towards an Adaptive Social Game‑Playing Robot: An Offline Reinforcement Learning‑Based Framework* | 首次系统性探索 **离线 RL** 在情感适配社交机器人中的可行性；提供多模态情绪识别 → 动作决策的完整架构。 | - 离线数据来源于真实人‑机游戏场景。<br>- 对比 **BCQ、DDQN、CQL** 三类离线 RL 算法的鲁棒性与偏差抑制。<br>- 集成情感识别模块（视觉+声学）与机器人行为生成。 | 实验显示 **BCQ、DDQN** 对超参数更稳健；**CQL** 在降低 Q 值过估计方面表现最佳。该工作为情感自适应行为的离线学习提供了基准。 |
| **17** | *Ratatouille: Imitation Learning Ingredients for Real‑world Social Robot Navigation* | 将 **离线模仿学习**（Behaviour Cloning）在真实社交导航中进行系统性改进，显著降低碰撞率。 | - 精心设计的网络结构与训练技巧（如数据增强、时序归一化）。<br>- 在 **11 小时** 实际校园数据上进行零次微调部署。 | 与原始 BC 相比，**碰撞/米下降 6×，成功率提升 3×**，并在公共食堂实测显示出强鲁棒性。强调 **“良好IL设计 ≫ 更多数据”** 的实证结论。 |

> **趋势解读**：两篇工作共同表明，**离线学习**（离线 RL / 离线 IL）是推动社交机器人在安全、舒适环境中快速迭代的关键路径。未来可期待更多离线‑在线混合（offline‑online) 框架以及情感‑行为闭环的闭式控制。

---

### 2. 基于大模型的多模态交互与多智能体协作
| 编号 | 题目 | 关键贡献 | 方法亮点 | 实验与结果 |
|---|---|---|---|---|
| **4** | *SwarmChat: An LLM‑Based, Context‑Aware Multimodal Interaction System for Robotic Swarms* | 将 **LLM**（如 GPT‑4）嵌入人‑群交互（HSI）全链路，支持 **文本、语音、遥控** 三模态自然语言指令。 | 四大 LLM 模块：Context Generator、Intent Recognition、Task Planner、Modality Selector，形成层次化信息流。<br>实现实时上下文感知与指令适配。 | 预实验表明 LLM 模块在意图识别、上下文生成方面准确率 ≥ 92%，用户满意度显著提升。 |
| **15** | *MAST: Multi‑Agent Spatial Transformer for Learning to Collaborate* | 提出 **去中心化 Transformer**（MAST）用于大规模 **分布式协作机器人系统**（DC‑MRS）的通信策略学习。 | - 新型位置编码 + 窗口注意力，实现 **局部计算、平移等变、置换等变**。<br>- 训练时采用 **中心化模仿学习**，部署时完全去中心化。 | 在 **去中心化任务分配/导航** 与 **覆盖控制** 两项基准上，MAST 超越传统基线 12%~18% 并对通信延迟保持鲁棒。 |
| **20** | *Scalable Multi Agent Diffusion Policies for Coverage Control* (MADP) | 首次将 **扩散模型** 用于 **去中心化机器人群** 的协同决策，生成高维动作分布。 | - 每个机器人基于自身观测 + 来自邻居的感知嵌入进行条件采样。<br>- 扩散过程内部采用 **空间 Transformer** 结构以实现去中心化推断。 | 在覆盖控制任务中，对不同密度/重要度函数的变化表现出 **良好泛化**，整体性能优于所有已有方法。 |
| **23** | *Advancing Audio‑Visual Navigation Through Multi‑Agent Collaboration in 3D Environments* (MASTAVN) | 将 **跨机器人通信** 与 **音视频双模态融合** 结合，提升紧急情境下的 **音源定位‑导航** 效率。 | - 两机器人共享音频特征、视觉特征，使用 **跨代理 Transformer** 进行信息融合。<br>- 在 **Replica、Matterport3D** 环境中实现 **任务完成时间显著下降**。 | 与单代理或非协同基线比较，成功率提升约 **21%**，完成时间缩短 **30%**，验证跨代理协同的实用价值。 |

> **趋势解读**：LLM 与 **扩散模型** 正在从单体决策向 **多智能体、跨模态协同** 迁移；去中心化 Transformer 结构成为实现大规模、低延迟通信的核心工具。未来研究可能聚焦 **“大模型‑分布式控制的统一框架”**（如 LLM‑驱动的分布式 Planner）。

---

### 3. 力感知、触觉交互与模仿学习
| 编号 | 题目 | 关键贡献 | 方法亮点 | 实验与结果 |
|---|---|---|---|---|
| **5** | *A Tactile‑based Interactive Motion Planner for Robots in Unknown Cluttered Environments* | 首创 **感知‑运动闭环**：机器人通过 **多模态触觉** 主动构建 **接触模型**，在无先验几何信息的拥挤环境中扩展自由运动空间。 | - 使用 **能量梯度** 在笛卡尔空间求解控制指令。<br>- 基于 **不动点定理** 的实时求解避免高维交互模型的计算爆炸。 | 在柜体实验中，I‑MP 将可行空间提升 **37.5%**，接触力保持在 **1.0 ± 0.7 N**，实现安全探索。 |
| **10** | *FILIC: Dual‑Loop Force‑Guided Imitation Learning with Impedance Torque Control* | 解决 **接触丰富操作** 中缺乏力信息的问题，提供 **低成本力估计** 与 **阻抗控制双环** 结构。 | - 通过 **关节扭矩 + Jacobian 逆** 估计端部力，结合 **数字孪生** 预测模型做补偿。<br>- 引入 **手持触觉/VR 可视化** 反馈提升示教质量。 | 在插入、装配等任务上，FILIC 对比仅视觉模仿或仅关节扭矩方法，显著提升 **安全性、柔顺性**，误差下降约 **40%**。 |
| **11** | *RoboManipBaselines: A Unified Framework for Imitation Learning in Robotic Manipulation across Real and Simulation Environments* | 提供 **跨域（仿真‑真实）统一的 IL 基准框架**，覆盖数据采集、模型训练、部署三个阶段。 | - 支持多种仿真平台、真实机器人、各类传感器（RGB、深度、触觉）。<br>- 预置 **数据增强、触觉模型集成** 等实验插件。 | 基准实验展示在多任务（抓取、推、装配）上实现 **可复现的 10%–20% 性能提升**，并为后续研究提供统一入口。 |
| **14** | *History‑Aware Visuomotor Policy Learning via Point Tracking* | 将 **点跟踪** 形成对象级历史向量，实现 **非马尔科夫** 的记忆增强视觉策略。 | - 采用 **object‑centric** 点云跟踪 → 紧凑历史表征。<br>- 可直接插入任意视觉策略网络，计算开销极低。 | 在涉及 **阶段识别、计数、长程记忆** 的六类任务上，整体成功率提升 **8%–15%**，显著优于传统图像序列堆叠方法。 |

> **趋势解读**：**触觉感知 + 模仿学习** 正在突破“仅视觉”局限；双环控制、低成本力估计以及历史记忆机制为 **真实世界的可靠操作** 打下基础。未来可能出现 **统一感知‑预测‑控制闭环的端到端框架**，并通过开源基准进一步标准化评估。

---

### 4. 高动态与高风险任务的端到端学习
| 编号 | 题目 | 关键贡献 | 方法亮点 | 实验与结果 |
|---|---|---|---|---|
| **2** | *HOGraspFlow: Taxonomy‑Aware Hand‑Object Retargeting for Multi‑Modal SE(3) Grasp Generation* | 在 **无几何先验** 条件下，将 **单张 RGB+HOI** 转化为 **多模态并行爪抓取**，实现 83%+ 成功率。 | - **Flow Matching (FM)** 生成 SE(3) 抓取姿态。<br>- 融合 **视觉语义、HOI 接触重建、抓取分类学先验**。<br>- 对比扩散版 **HOGraspDiff**，在分布保真度和优化稳定性上更优。 | 实体实验显示平均成功率 **> 83%**，并在对象不可知情况下保持高抓取质量。 |
| **3** | *End2Race: Efficient End‑to‑End Imitation Learning for Real‑Time F1Tenth Racing* | 为 **F1Tenth** 高速竞赛提供 **超低延时**（< 0.5 ms）端到端模仿学习方案。 | - 使用 **GRU** 捕获时间依赖，兼顾短期反应与长期策略。<br>- **Sigmoid‑based 归一化** 将 LiDAR 点云转化为 “空间压力 token”。 | 在 2400 场超车仿真中，安全率 94.2%，成功超车率 59.2%，明显领先现有方法。 |
| **9** | *OGR: Orchestrate, Generate, Reflect – A VLM‑Based Multi‑Agent Collaboration Framework for Automated Driving Policy Learning* | 用 **Vision‑Language Model** 多代理协作自动生成 **奖励‑课程** 对，实现 RL 策略的在线自适应演进。 | - **Orchestrator** 规划高层目标；<br>- **Generator** 两步“分析‑生成”产出奖励‑课程；<br>- **Reflector** 基于在线评估迭代优化。<br>- 引入 **记忆模块** 与 **人‑在‑环** 扩展奖励空间。 | 在 CARLA 中对比多种 RL 算法，OGR 在安全、泛化上均显著提升；真实车实验验证可行性。 |
| **12** | *CoPlanner: An Interactive Motion Planner with Contingency‑Aware Diffusion for Autonomous Driving* | 将 **扩散模型** 与 **情境感知** 融合，对多模态交互式轨迹生成与 **备选方案评估** 同时进行。 | - **Pivot‑conditioned diffusion** 保证短期轨迹一致性，长时段多分支采样捕获不确定性。<br>- **多情境评分** 同时衡量安全、进度、舒适度。 | 在 **nuPlan** 基准上，安全指标提升约 **18%**，舒适度提升约 **12%**，实现更稳健的城市驾驶。 |
| **13** | *Imagine2Act: Leveraging Object‑Action Motion Consistency from Imagined Goals for Robotic Manipulation* | 将 **想象的目标图像/3D点云** 与 **动作预测** 通过软姿势监督相耦合，提升高精度物体重排任务。 | - 基于语言指令生成 **想象目标**（image → 3D point cloud）。<br>- 融入 **object‑action consistency** 损失，强制端效运动与想象目标一致。 | 在仿真与实体实验中，对比 SOTA，成功率提升 **≈10%**，误差下降约 **30%**。 |
| **18** | *Combining Performance and Passivity in Linear Control of Series Elastic Actuators* | 系统性分析 **SEA** 的 **线性控制** 配置，证明 **执行器侧 PD 控制 + 阻尼** 能在低刚度下实现高增益、兼顾被动安全。 | - 对比 **负载侧** 与 **执行器侧** 控制；<br>- 通过仿
