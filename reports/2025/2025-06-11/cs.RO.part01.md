# 2025-06-11 · cs.RO · Part 1/1

> 论文数：35 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑11 cs.RO（机器人）当日研究动态报告  

**数据来源**：35 篇 arXiv 预印本（第 1 / 1 部分），全部为标题+摘要。  
**撰写原则**：严格依据摘要内容，保留所有专有名词、模型、数据集名称；不作无依据的推断；面向非专业读者进行科普解释；信息密度高、结构清晰。

---

## 一、热点方向概览

| 方向 | 代表性子主题 | 关键技术/方法 | 典型应用 |
|------|--------------|--------------|----------|
| **1. 全身/腿足运动控制与动态任务** | • 人形全身控制  <br>• 四足动态抓取  <br>• 约束足点的分层 MPC  <br>• 注意力地图编码 | Hierarchical RL、SkillBlender、SkillBench、Attention‑based map encoding、Layered MPC、Learning‑enhanced MPC | 日常服务机器人、灾后搜救、仓储搬运 |
| **2. 多模态感知与深度/触觉补全** | • 透明/反射物体深度补全  <br>• 磁性柔性触觉  <br>• 图像‑点云语义分割  <br>• 视觉伺服‑自适应控制 | DCIRNet、eFlesh、FUSION (DGCNN+CNN)、Adaptive IBVS、Visual‑Servoing with Youla Parameterization | 机器人抓取、手术协作、工业装配、海底定位 |
| **3. 大模型 (LLM / VLM) 与机器人交互** | • LLM 边缘推理  <br>• 任务语言规划  <br>• 视觉‑语言‑动作 (VLA)  <br>• 失败检测 | llama_ros、ChatGPT‑based mission planner、SAFE、OpenVLA、π₀、π₀‑FAST、Qwen2.5‑VL‑7B‑Instruct | 人机协作、精准农业、工业现场、通用机器人 |
| **4. 场景生成、仿真平台与数据驱动安全评估** | • 对抗式交通场景  <br>• 高保真赛车仿真  <br>• 机器人全身基准 (SkillBench)  <br>• 场景概率建模 | Adv‑BMT (Bidirectional Motion Transformer)、R‑CARLA、Gaussian Mixture Copula Models、SkillBench | 自动驾驶验证、赛车、机器学习驱动的安全评估 |
| **5. 学习策略、持续学习与强化微调** | • 扩散策略加速  <br>• 端到端强化微调  <br>• 任务调度递归最小二乘  <br>• 动作自动回溯 (CoA) | TUDP、R2SE、Analytic Task Scheduler (ATS)、Chain‑of‑Action | 操作任务学习、长时漂移鲁棒性、连续任务切换 |
| **6. 特殊领域机器人系统** | • 手术圆形订书机  <br>• 低成本手持抓取示教装置  <br>• 水下多机器人定位  <br>• 虚拟夹具 & 风险评估 | 机器人手术器械三驱动结构、UMI、Aucamp、Probabilistic Virtual Fixtures、行为树风险评估 | 医疗手术、农业采摘、海底探测、工业安全设计 |

> **总体趋势**：① **层次化/分层学习** 让机器人能在复杂、时变任务中快速切换技能；② **多模态感知**（视觉、深度、触觉）与 **统一深度/动作生成模型** 成为提升抓取和操作精度的关键；③ **大语言/视觉‑语言模型** 正从研究原型向边缘部署（ROS2、Quantized LLM）渗透；④ **仿真‑实测闭环** 通过高保真仿真平台（R‑CARLA、SkillBench）和统计场景模型（GMC）显著缩小 Sim‑to‑Real 差距；⑤ **安全与可靠性** 通过 **失败检测**、**虚拟夹具**、**行为树** 等机制获得系统级保障。

---

## 二、代表性工作细分（按方向组织）

### 1. 全身与腿足运动控制

| 编号 | 题目 | 核心贡献 | 方法要点 | 评估/实验 |
|------|------|----------|----------|-----------|
| **[1] SkillBlender** | 通过 **Skill Blending** 实现通用人形全身运动 | - 首个层次化强化学习框架，先学习任务无关的 **goal‑conditioned 原始技能**，再在运行时 **动态混合** 完成复杂的 loco‑manipulation。<br>- 引入 **SkillBench**（跨形体、跨技能、跨任务的模拟基准）以及兼顾 **准确性** 与 **可行性** 的评估指标。 | Hierarchical RL → 预训练 primitive skills → meta‑policy 动态选择 + 混合。 | 在 3 种人形、4 种原始技能、8 项挑战任务上显著超越全部基线；行为自然、避免 reward hacking。 |
| **[2] Bipedal Balance Control** | 通过 **全身肌肉骨骼模型** 仿真人类站立与坠落 | - 建立层次化控制流水线，模拟 **肌肉层级** 与 **姿态** 动态，量化平衡期间的空间‑时间特性。<br>- 模拟 **肌肉损伤** 对平衡的影响，并复现临床坠落接触模式。<br>- 展示 **股关节外骨骼** 在扰动下提升平衡、降低肌肉努力。 | Musculoskeletal whole‑body simulation + hierarchical control. | 与临床数据对齐的跌倒接触模式；提供针对失衡人群的干预依据。 |
| **[4] Scoop‑and‑Toss** | 四足机器人利用腿部实现 **动态物体收集** | - 通过在单腿装配 **勺形附件**，实现 **scoop → toss** 两阶段动作，无需额外机械臂。<br>- 采用 **两层专家策略**（scoop/toss、接近）+ **meta‑policy** 动态切换。 | Hierarchical policy (expert + meta). | 在仿真/实机上完成多目标收集任务，证实腿部可兼作快速操作工具。 |
| **[14] Attention‑Based Map Encoding** | 用 **注意力‑驱动的地图编码** 学习通用的多足 locomotion | - 将 **机器人本体感知** 与 **环境高度图** 通过注意力网络联合编码，内置于端到端 RL 控制器。<br>- 网络能够在稀疏可踏点的复杂地形上聚焦关键区域，实现 **精确、敏捷** 的步态规划。 | End‑to‑end RL + attention map encoder (trained jointly). | 在 12‑DoF 四足与 23‑DoF 人形上实测，能够在未见的室内外场景中保持鲁棒性。 |
| **[26] Locomotion on Constrained Footholds** | **层次化 MPC**：先离散变量采样 → 再平滑连续 MPC | - 采用 **gradient‑free 采样** 选取离散变量（步态、支撑序列），随后用 **经典平滑 MPC** 求解连续控制。<br>- 实时满足约束、保持最优性，显著快于纯采样或纯 MPC。 | Sampling for discrete + smooth MPC for continuous. | 在四足跨越间隙、不同高度地形上仿真；在人形跨越间隙任务中亦可实现。 |
| **[20] Hierarchical Learning‑Enhanced MPC** | **图神经网络 + RL** 估计 **cost‑to‑go**，用于动态人群导航 | - GNN 负责局部 **cost‑to‑go** 预测（目标推荐），随后 **时空路径搜索** 生成参考轨迹，供非凸 MPC 强化约束执行。<br>- 引入 **incremental action‑masking** 与 **privileged learning**，实现端到端训练且无需高保真仿真。 | RL‑trained GNN (cost‑to‑go) → spatio‑temporal planner → MPC. | 仿真与真实机器人实验均达 SOTA，计算效率显著提升。 |

> **技术共性**：大多采用 **层次/分层** 结构：低层技能或离散决策 → 高层策略（元策略、MPC、RL）进行全局优化。**注意力或图神经网络** 用于感知稀疏环境，提升对**稀疏可踏点**的感知与规划能力。

### 2. 多模态感知、深度/触觉补全与视觉伺服

| 编号 | 题目 | 核心贡献 | 方法要点 | 评估 |
|------|------|----------|----------|------|
| **[5] Time‑Unified Diffusion Policy (TUDP)** | **统一时间维度的扩散动作生成**，提升实时性 | - 将扩散 **velocity field** 统一到 **单一时间步**，配合 **action discrimination** 分支，实现 **快速、准确** 的动作采样。<br>- **动作‑级训练** 让模型隐式学习成功/失败的区分。 | Diffusion policy → time‑unified denoising + action‑wise discrimination. | RLBench 多任务测试中单视角成功率 83.8%，迭代次数减少时仍保持优势。 |
| **[8] DCIRNet** | **透明/反射物体的深度补全** 与抓取提升 | - 融合 **RGB + 不完整深度**，使用 **多模态特征融合模块** 与 **多阶段监督 + 深度细化**，显著降低边缘模糊。<br>- 在 dexterous grasping 中提升 44% 抓取成功率。 | Multimodal encoder + iterative refinement + multi‑stage loss. | 在公开数据集上领先其他方法；在真实机器人抓取实验中验证。 |
| **[28] eFlesh** | **可定制磁性触觉传感器**，低成本且易于制造 | - 采用 **切割‑单元 (cut‑cell) 微结构** 与 **磁力计** 检测法，实现 **0.5 mm 位置** 与 **0.27 N 正常力** 的高精度。<br>- 开源 **CAD→STL** 转换工具，支持任意形状定制。<br>- 通过 **学习的滑移检测模型** 达到 95% 泛化精度。 | Magnet‑based tactile sensing + micro‑cell tiles + data‑driven slip detection. | 与视觉‑唯一策略比较，使用 eFlesh 的结合策略提升 40% 成功率，四项精准任务平均 91% 成功。 |
| **[11] FUSION (Dual‑Stream) for Sim2Real Point‑Cloud Segmentation** | **Sim2Real 迁移** 在工业 HRC 环境的 3D 语义分割 | - 双流网络：**DGCNN** 捕获局部几何，**CNN+残差** 处理全局上下文，形成 **FUSION**。<br>- 在仿真与真实点云上均实现 **97.76%** 分割精度，显著优于已有方法。 | Dual‑stream (graph + CNN) + domain adaptation (Sim2Real). | 在真实工业协作装配实验中验证。 |
| **[34] Adaptive IBVS with Youla Parameterization** | **基于前馈‑反馈的自适应视觉伺服**，能在特征出视野时仍保持稳定 | - 引入 **Youla 参数化** + **特征估计回环**，在 3D 特征离开视野后通过前馈维持运动；特征回到视野后使用传统 IBVS 保持最终姿态精度。<br>- 在线线性化‑解耦的自适应控制器在全工作范围内保持鲁棒。 | Adaptive controller = Youla + feature estimator; online linearization. | 多种工业机器人仿真场景验证，显示出强鲁棒性与实施简易性。 |
| **[33] Probabilistic Dynamic‑, Trajectory‑ & Vision‑Based Virtual Fixtures** | **统一概率虚拟夹具框架**，在手‑机协同任务中实现**全自动‑半自动‑手动** 三模式切换 | - 基于 **概率动力系统** 提供粗略引导；在需要高精度时切换到 **基于轨迹的概率位置夹具**；最精确阶段使用 **视觉伺服夹具**。<br>- 自动化模块通过学到或感知的 **不确定性** 决定切换时机。 | Probabilistic DS + position fixture + visual servo, unified switch logic. | 在多机器人实验中展示多模式无缝切换，易于编程。 |

> **关键趋势**：**融合多源信息（RGB、深度、磁力、视觉）**，并通过 **概率或层次化** 机制提升感知鲁棒性；**生成模型 (Diffusion, Autoregressive)** 逐渐用于动作生成，以克服实时性瓶颈。

### 3. 大语言模型、视觉‑语言‑动作与任务规划

| 编号 | 题目 | 核心贡献 | 方法要点 | 实验/应用 |
|------|------|----------|----------|-----------|
| **[12] llama_ros** | 将 **量化 LLM**（via llama.cpp）部署到 **ROS 2**
