# 2026-03-09 · cs.RO · Part 1/1

> 论文数：75 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑09 机器人学（cs.RO）当日研究动态报告**  
**共计 75 篇论文（第 1/1 部分）**  

---

## 一、整体热点概览  

| 研究方向 | 代表性关键词 | 近期趋势 |
|---------|--------------|----------|
| **语言驱动的感知‑动作闭环** | Vision‑Language‑Action (VLA)、大模型、开放词汇、任务分解 | 通过大语言模型 / 视觉语言模型实现 **open‑vocabulary 目标定位 → 6‑DoF 抓取 / 交互**，并在 **后处理路由、子任务分解** 上加入轻量化微调或离线学习，提高跨任务、跨机器人鲁棒性。 |
| **观测标准化与任务感知** | 任务‑感知视图、语义‑几何表示、可视化‑触觉融合 | 将原始 RGB→ **L0 / L1** 统一图像表示，或 **视角‑不变的触觉预测**，显著提升对 **外观变化、遮挡、光照** 的鲁棒性。 |
| **多策略路由与专家组合** | Policy‑Router、Mixture‑of‑Experts、专家分配、VLM‑驱动路由 | 采用 **训练‑free** 或 **轻量微调** 的路由框架，将已有的 **VA / VLA / 代码‑基** 策略统一调度，提升泛化且无需额外大规模训练。 |
| **自主导航 / 运动规划** | Decoupled reasoning‑planning、光流‑驱动、极限运动、磁定位 | 在 **自动驾驶、无人机竞速、UAV‑UGV 协同、室内/室外多机器人** 场景中，出现 **大模型+轻量控制器**、**动态安全约束**、**磁感定位** 等多模态融合的趋势。 |
| **柔性/水下机器人建模 & 控制** | 结构‑流体耦合、Lie‑Group、微分平坦、肌肉‑驱动 | 通过 **CMA‑ES、Lie‑Group SE(3)、微分平坦** 等全局最优化或几何框架，实现 **高保真水下/软体机器人** 的动力学辨识与实时控制。 |
| **触觉、力感知与接触‑丰富交互** | Tactile‑RGB、Force‑FF、Force‑Aware RL、视觉‑触觉预测 | 通过 **视-触预测、力场模型、元学习** 等手段，显著提升 **细粒度接触、装配、拆卸** 场景的成功率。 |
| **不确定性、可靠性与人机协同** | Aleatoric/Epistemic 分解、主动偏好学习、社会机器人交互 | 细粒度的 **不确定性分解** 与 **类型感知的纠正策略** 成为提升 **安全、可解释性** 的关键；同时对 **年龄、负面机器人态度** 的用户差异化研究也在推进。 |
| **层次/符号‑神经混合规划** | Bilevel Symbolic‑Neural、Skill‑State Graph、Probabilistic Feature Fields | 将 **符号规划** 与 **连续动力学模型** 融合，以 **快速检验** 与 **跨任务迁移** 为目标；**Probabilistic Feature Fields** 为未来的“语义搜索”提供数据驱动先验。 |
| **大模型与通用强化学习的结构化创新** | Aero‑Promptness、DAAM、Mirrored‑VLA、Ener‑Based Bimanual | 引入 **几何/能量约束**、**神经‑物理混合**、**多专家残差** 等概念，使 **通用大模型** 在 **高维多体、对称、动力学限制** 场景下依然保持可解释与可控。 |
| **数据/基准资源** | FoMo、ScanRefer、EmbodiedScan、MATLAB‑RCM、MedMassage‑12K | 多样化 **跨季节、跨域、跨任务** 数据集不断释放，推动 **零标注、零-shot** 与 **跨模态学习**。 |

---

## 二、语言驱动的感知‑动作闭环（VLA 系列）

| 序号 | 论文标题 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|----------|------------|
| **[1]** | *Viewpoint‑Agnostic Grasp Pipeline using VLM and Partial Observations* | 首个 **端到端语言导向抓取** 系统，将自然语言指令 → RGB 开放词汇检测 → 实时 6‑DoF 抓取，显著提升对遮挡/视角变化的鲁棒性。 | - 使用 **VLM（开词汇检测+Promptable segmentation）** <br>- **两阶段点云补全** + **深度补偿** <br>- 采用 **安全启发式** 评估可达性、碰撞、余地 | 在四足机器人臂端执行 **桌面杂乱抓取**，成功率 90%（对比基线 30%）。 |
| **[13]** | *AffordGrasp: Cross‑Modal Diffusion for Affordance‑Aware Grasp Synthesis* | 将 **语言–几何–姿态** 跨模态扩散模型用于 **人类手抓姿** 合成，兼顾 **几何稳定性** 与 **交互语义**。 | - **自动化注释管线** 为 HO‑3D、OakInk 等数据集提供细粒度语言标签 <br>- **双条件扩散**（对象几何 + 语义） <br>- **分布校正** 确保接触一致 | 四个指令增强基准上显著领先，提升抓姿质量、语义准确率与多样性。 |
| **[44]** | *AtomVLA: Scalable Post‑Training for Robotic Manipulation via Predictive Latent World Models* | 首次提供 **子任务感知的离线后训练** 框架，利用大语言模型 **自动分解** 高层指令为 **细粒子任务**，并在 **预测潜在世界模型** 中进行评分。 | - **LLM‑驱动子任务分解** <br>- **潜在世界模型** 评估动作块 <br>- **Group Relative Policy Optimization**（无需真实机器人在线回滚） | 在 LIBERO / LIBERO‑PRO 基准上分别达 **97%** 与 **48%**，真实平台（Galaxea R1 Lite）验证跨任务长时序鲁棒性。 |
| **[71]** | *OmniGuide: Universal Guidance Fields for Enhancing Generalist Robot Policies* | 提出 **通用引导场** 机制，将 **3D 基础模型、语义 VLM、人体姿态模型** 统一映射为 **可微分能量函数**，在采样 VLA 行动时提供 **吸引/排斥** 力场。 | - **任务‑特定 attractor/repeller** <br>- **能量函数** 可与任何 VLA 结合 <br>- 兼容 **GR00T、π0.5** 等最新通用模型 | 在仿真与真实任务中实现 **显著提升**（成功率、安全率），效果可与专用引导方法相媲美。 |
| **[45]** | *CRED: Counterfactual Reasoning and Environment Design for Active Preference Learning* | 通过 **环境设计 + 反事实推理** 为 **主动偏好学习** 生成高信息量轨迹，提升从用户交互中学习奖励函数的效率。 | - **环境生成** 使得轨迹对比更具辨别力 <br>- **反事实采样** 让用户“如果…会怎样”成为查询核心 | 交互实验表明相较 SOTA，奖励学习 **更快收敛**、用户满意度更高。 |
| **[56]** | *Scale‑Plan: Scalable Language‑Enabled Task Planning for Heterogeneous Multi‑Robot Teams* | 通过 **LLM‑辅助的 PDDL 精简**，在大规模多机器人任务中快速过滤无关对象/动作，生成 **紧凑问题图** 再交给传统规划器。 | - **浅层 LLM 推理** → 动作图 <br>- **图搜索 + 过滤** 产生最小子集 <br>- 引入 **MAT2‑THOR** 基准 | 在多机器人协作基准上显著提升 **规划时间** 与 **成功率**，克服 LLM 幻觉问题。 |

> **科普解释**：这些工作都围绕 **“让机器人听懂人话并把话转化为动作”** 展开。核心难点是 **跨模态（语言 ↔ 视觉 ↔ 动作）匹配、遮挡/噪声鲁棒以及长序列任务的误差累积**。通过 **大语言/视觉模型、扩散生成、子任务拆分** 等技术，研究者把 **高层语义** 与 **低层控制** 以多阶段、可微分或离线微调的方式衔接，既保留大模型的通用理解，又在执行层面实现安全可靠。

---

## 三、任务感知与观测标准化（视觉‑几何‑触觉融合）

| 序号 | 论文标题 | 核心贡献 | 方法亮点 | 实验场景 |
|------|----------|----------|----------|----------|
| **[2]** | *Choose What to Observe: Task‑Aware Semantic‑Geometric Representations for Visuomotor Policy* | 通过 **SAM3** 分割目标及机器人，本体 **L0/L1** 统一视觉‑几何输入，使策略在 **OOD 背景/颜色变换** 下保持原有表现。 | - **语义重绘** + **Depth Anything 3** 的深度写入 <br>- 3‑channel 图像保持与传统网络兼容 | 多任务（RoboMimic Lift、ManiSkill 夹取、RLBench）以及两项真实 Franka 任务，均实现 **近 100%** 原始成功率 + 大幅 OOD 稳健性提升。 |
| **[15]** | *Adaptive Vision‑Based Control of Redundant Robots with Null‑Space Interaction for Human‑Robot Collaboration* | 将 **自适应视觉误差** 与 **null‑space 人机交互** 同时嵌入，实现在 **未知环境** 下的 **安全协作**。 | - **视觉误差自适应控制** + **交互控制（null‑space）** <br>- **Lyapunov 证明** 收敛性 | 在 AR 引导的机器人臂实验中实现 **任务误差收敛** 与 **碰撞规避**，展示在人机协同中的可行性。 |
| **[24]** | *FlowTouch: View‑Invariant Visuo‑Tactile Prediction* | 提出 **基于局部 3D Mesh 的视角不变触觉预测**，解决传统视觉‑触觉映射对视角敏感的问题。 | - **场景重建 + Flow Matching** <br>- 通过 **3D Mesh 编码** 抽象出视角不变特征 | 在仿真与真实数据上均能生成可用于 **抓握稳定性预测** 的触觉图，展示 **跨感官、跨域** 的泛化能力。 |
| **[25]** | *Seed2Scale: A Self‑Evolving Data Engine for Embodied AI via Small‑to‑Large Model Synergy* | **小模型收集 + 大模型评估** 的闭环数据生成框架，使训练数据规模 **指数级增长**，并通过 **质量自动筛选** 防止模型崩塌。 | - **SuperTiny** 负责并行探索 <br>- **大型 VLM** 评估成功率 <br>- 目标模型在每轮迭代中 **性能提升 131%** | 在各种 Embodied AI 基准上优于传统数据增强方案，提供 **低成本、可扩展** 的数据生成路径。 |
| **[41]** | *3PoinTr: 3D Point Tracks for Robot Manipulation Pretraining from Casual Videos* | 首次基于 **随意人类视频** 学习 **3D 点轨迹** 作为机器人策略的中介表示，显著降低对 **精确演示** 的依赖。 | - **Transformer → 3D 点轨迹** <br>- **Perceiver‑IO** 整合轨迹 → 行为克隆 <br>- 通过 **部分遮挡监督** 保持鲁棒性 | 在模拟与真实任务中，仅用 **20 条机器人标注** 即可超越纯行为克隆基线，展示 **跨体态、跨任务** 的迁移潜力。 |
| **[48]** | *Interactive World Simulator for Robot Policy Training and Evaluation* | 构建 **交互式世界模型**（Consistency Model + Latent Dynamics），实现 **10 分钟以上**、**15 FPS** 的长时序交互仿真。 | - **像素‑层一致性模型** + **潜在动力学** <br>- 支持 **大规模模拟数据生成** 供离线模仿学习 | 在刚体、柔体、堆叠等 8 项真实任务中，使用模型生成数据训练的策略与实际采集数据训练的策略 **性能相当**。 |
| **[52]** | *Diff‑Muscle: Efficient Learning for Musculoskeletal Robotic Table Tennis* | 将 **微分平坦 (differential flatness)** 用于 **肌肉激活 → 关节空间** 降维，配合 **层次强化学习** 完成高速乒乓对打。 | - **K‑MAC** 将肌肉激活映射为关节轨迹 <br>- **HRL** 高层规划 + 低层动作细化 | 在双机器人乒乓实验中实现 **连续对打**，显著超越基线，展示 **高维肌肉空间可被有效压缩**。 |

> **科普解释**：  
- **任务感知** 通过 **语义分割 + 深度补全** 把“我该抓什么？”转化为 **彩色编码的统一图像**，让原本对光照/颜色极敏感的网络变得稳健。  
- **视角不变的触觉预测** 则是把 **“我手指在摸到的感觉”** 先在 **三维模型** 上模拟，再映射到 **触觉图像**，解决了只能在接触时才获取信息的局限。  
- **自演化数据引擎** 与 **点轨迹预训练** 表明，**大幅降低对人工标注的依赖** 正在成为机器人学习的关键趋势。

---

## 四、策略路由、专家组合与多
