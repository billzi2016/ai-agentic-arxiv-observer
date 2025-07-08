# 2025-07-02 · cs.RO · Part 1/1

> 论文数：25 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑07‑02 cs.RO 研究动态报告  
**数据来源**：该日 arXiv cs.RO 板块共 25 篇论文（标题 + 摘要）。  
**报告目标**：在忠实原文的前提下，概括当日科研热点、提炼核心技术、归纳同类研究的共性与差异，并为非专业读者提供可读的科普说明。  

---

## Ⅰ 热点方向概览  

| 序号 | 方向 | 涉及篇数 | 关键技术关键词 |
|------|------|----------|----------------|
| A | **基于大语言模型 / 视觉语言模型的自动驾驶仿真与感知** | 1、2、3 | LLM few‑shot code generation、CARLA、Cosmos‑Transfer + ControlNet、VLM‑augmented planning、lane‑boundary aware向量图、Argoverse 2、nuScenes |
| B | **Vision‑Language‑Action（VLA）统一模型与动作代币化** | 4、12、16、18、24、20 | Episodic world model、Triple‑system、SE(3)‑Equivariance、Diffusion Policy、Modular MoE routing、Action‑token taxonomy、Adaptive multimodal conditioning |
| C | **机器人轨迹规划、控制与自监督学习** | 5、10、11、12、23、20 | Prescribed‑performance control、Riemannian‑metric RRT*、长细连杆碰撞检测、Spherical Diffusion Policy、Self‑supervised RNN |
| D | **量子‑经典混合优化在工业机器人中的应用** | 6 | 3‑D TSP、D‑Wave、GUROBI、OR‑Tools |
| E | **大模型驱动的实验室自动化** | 7 | 多代理系统、LLM + VLM + 机器人、细胞培养自动化 |
| F | **在线动态模型生成用于故障诊断** | 8 | 运行时系统模型、根因定位 |
| G | **柔性/可变形机器人硬件与可穿戴手术/脊柱/骨盆钻孔** | 9、13、14、15 | Form‑flexible 吸附夹爪、Concentric‑tube Steerable Drilling Robot (CT‑SDR)、S‑shape 隧道、骨水泥桥接 |
| H | **LLM 驱动的 UAV 闭环控制** | 19 | 语义轨迹描述、双 LLM 代码生成 + 评估 |
| I | **机器人可解释性与人机交互** | 21、22 | BDI 解释算法、RoboBrain 2.0 Embodied VL‑Foundation Model |
| J | **遥操作与灵巧手的任务类型化** | 17 | Dexterous manipulation‑type library、MLLM‑assisted retrieval |
| K | **海上机器人定位的惯性‑GPS 融合** | 25 | Invariant EKF、DRIFT 扩展、航向校正 |

> **总体趋势**  
> 1. **大模型（LLM/VLM）向机器人系统渗透**：从自动驾驶脚本生成（Paper 1）到全栈 VLA 框架（Paper 4、12、16）再到实验室自动化（Paper 7），语言模型正成为“通用指令接口”。  
> 2. **可解释/交互层面的强化**：VLAD（Paper 2）提供自然语言解释；BDI 解释实验（Paper 21）探索何时、何种解释更合用户需求；RoboBrain 2.0（Paper 22）在多模态推理中加入可解释结构。  
> 3. **几何/物理约束的等价建模**：Riemannian‑metric RRT*（Paper 10）与 SE(3)‑Equivariant Diffusion（Paper 12）展示了把空间对称性嵌入学习/规划中的新思路。  
> 4. **硬件与软体协同进化**：柔性吸附夹爪（Paper 9）与可变形钻孔机器人系列（Paper 13‑15）证明了“形状可变”机械设计在安全、灵活性上的价值。  
> 5. **量子计算首次进入工业机器人路径规划**（Paper 6），体现了“量子‑经典混合”在高维组合优化中的实用潜力。  

下面分方向进行**详尽解读**，每篇论文的核心贡献、方法特点、实验对象或应用场景均有明确阐述。

---

## Ⅱ 方向 A：基于大语言模型 / 视觉语言模型的自动驾驶仿真与感知  

### 1. 共同点与研究动机  
- **安全关键场景缺乏**：真实道路的极端/罕见事件难以在传统仿真中系统收集。  
- **大模型的跨模态知识**：LLM 能够从自然语言描述产生代码，VLM 能把视觉信息转化为语言指令，提供自动化、可解释的场景构造与决策过程。  

### 2. 代表性工作逐篇评述  

| 论文 | 核心贡献 | 方法亮点 | 评估数据 / 结果 |
|------|----------|----------|-------------------|
| **[1] LLM‑based Realistic Safety‑Critical Driving Video Generation** | 首次将 **LLM few‑shot code generation** 与 **CARLA** 场景脚本结合，自动合成 **安全关键**（collision、遮挡）驾驶情境，并通过 **Cosmos‑Transfer + ControlNet** 将渲染图转为逼真视频。 | - LLM 根据少量示例 Prompt 生成完整的 Python 脚本；<br>- 脚本直接控制交通参与者的行为/位置；<br>- 视频后处理提升感官真实感。 | 实验展示生成的场景种类丰富、碰撞事件多样，视频质量接近真实道路摄像头，证明了在 **rare‑edge‑case** 测评中的有效性。 |
| **[2] VLAD: A VLM‑Augmented Autonomous Driving Framework** | 将 **fine‑tuned VLM**（基于 LLaVA/Qwen‑VL/Llama）嵌入 **VAD**（端到端感知‑预测‑规划系统），实现 **高层导航指令** 与 **自然语言解释** 同时输出。 | - 通过自建的 **question‑answer** 数据集提升 VLM 的 **空间推理** 能力；<br>- VLM 生成文字形式的“前进到 X 车道、避让行人”等指令；<br>- VAD 接收指令并执行；<br>- 同时输出可解释的自然语言决策说明。 | 在 **nuScenes** 上实验，**碰撞率下降 31.82 %**，创造了 VLM‑增强自动驾驶的最新基准。 |
| **[3] LANet: A Lane Boundaries‑Aware Approach For Robust Trajectory Prediction** | 从 **lane‑centerline** 向 **lane‑boundary & road‑edge** 多向量图扩展，构建更完整的道路拓扑表示，以提升 **运动预测** 的精度与鲁棒性。 | - 设计 **feature‑fusion** 将不同向量图要素合并；<br>- **连接剪枝**（pruning）机制只保留与目标代理最相关的道路连接，确保计算效率；<br>- 在 **Argoverse 2** 上保持竞争性能并实现 **性能提升**。 | 在 AV2 数据集上实验表明，在保持计算负担不增的前提下，实现显著的 **轨迹误差下降** 与 **鲁棒性提升**。 |

### 3. 方向的亮点与潜在挑战  
- **亮点**：LLM 与 VLM 共同提供 **“自然语言 → 代码 → 场景”** 的闭环，降低人工脚本编写成本；VLM 的空间推理显著改进感知‑规划协同。  
- **挑战**：LLM 生成的脚本仍需 **安全验证**（防止逻辑错误导致仿真失真）；VLM 在极端天气、低光等条件下的鲁棒性仍待提升；两者的 **实时性** 仍是大规模仿真部署的关键瓶颈。

---

## Ⅲ 方向 B：Vision‑Language‑Action（VLA）统一模型与动作代币化  

### 1. 共同趋势  
- **统一多模态信息**：从视觉、语言到动作的连续流水线，用 **“action token”** 形式表达机器执行步骤。  
- **时间上下文增强**：引入 **episodic world model**、**时序扩散** 与 **跨模态注意力**，让机器人具备更长时域的计划能力。  

### 2. 逐篇解读  

| 论文 | 主要创新 | 关键技术细节 | 实验/评估 |
|------|----------|---------------|-----------|
| **[4] TriVLA: A Triple‑System‑Based Unified Vision‑Language‑Action Model** | 首次在 VLA 框架中正式建模 **episodic world model**，实现 **过去经验的累计‑召回‑预测**。 | - **System 1**（policy）通过 **flow‑matching + cross‑modal attention** 生成动作；<br>- **System 2** 为预训练 VLM（负责视觉‑语言 grounding）；<br>- **System 3** 为视频扩散模型，提供 **时序感知**；<br>- 通过记忆库实现经验回放。 | 在多项基准及真实操作任务上 **约 36 Hz** 实时运行，显著超越现有 VLA 基准，展现长时程规划与开放式意图理解能力。 |
| **[12] SE(3)‑Equivariant Diffusion Policy in Spherical Fourier Space** | 提出 **Spherical Diffusion Policy (SDP)**，在 **球面傅里叶空间** 实现 **SE(3) 等变性**，使策略对 3D 旋转/平移不变。 | - 将状态、动作嵌入球面傅里叶系数；<br>- 使用 **spherical FiLM** 层条件化去噪过程；<br>- 设计 **spherical temporal U‑Net** 保持时空等变性且高效。 | 在 20 项仿真任务和 5 项实物单臂/双臂任务中，性能提升 **显著**（相对基线提升 30 %+），证明了几何等变性对 3D 操作的关键性。 |
| **[16] MoIRA: Modular Instruction Routing Architecture for Multi‑Task Robotics** | 将 **Mixture‑of‑Experts (MoE)** 与 **外部文本路由** 融合，形成 **模块化、可插拔** 的多任务框架。 | - 使用 **embedding‑based similarity** 与 **prompt‑driven LLM inference** 两种 **zero‑shot** 路由方式；<br>- 选定 **gr00t‑N1** 与 **π₀** 作为底层 Vision‑Language‑Action 专家，配低秩适配器；<br>- 仅依据指令文本决定激活哪类专家。 | 在 **GR1 Humanoid**、**LIBERO Spatial/Goal** 基准上，持续超越单一通用模型，并与最新 MoE 方案相竞争；对指令变化表现出良好鲁棒性。 |
| **[18] A Survey on Vision‑Language‑Action Models: An Action Tokenization Perspective** | 首篇系统 **从“action token”视角** 归纳 VLA 研究，提出 **八大 token 类别**（语言描述、代码、可行性、轨迹、目标状态、潜在表示、原始动作、推理）。 | - 对比每类 token 的 **表达能力、训练难度、可解释性**；<br>- 分析当前工作在 token 设计上的缺口（如缺少统一的结构化 token）。 | 为后续 VLA 设计提供 **概念框架**，指明了**token 化**的研究空白（如兼顾可解释性与执行效率）。 |
| **[24] cVLA: Towards Efficient Camera‑Space VLAs** | 将 **VLM 对 2D 图像的强大感知** 直接映射为 **相机坐标系下的机器人末端位姿**，省去传统的 3D 重建与低层控制。 | - 采用 **next‑token prediction** 方式输出 **轨迹 waypoints**（相机空间）；<br>- 通过 **depth 图**、**解码策略** 与 **演示条件** 进一步提升实效；<br>- 轻量化设计实现 **sim‑to‑real** 迁移。 | 在模拟数据与真实机器人系统上均表现出 **高效学习** 与 **良好迁移**（无需大量 3D 标注），证明了 “相机空间 VLA” 的可行性。 |
| **[20] AC‑DiT: Adaptive Coordination Diffusion Transformer for Mobile Manipulation** | 关注 **移动底盘与机械臂的协同**，通过 **mobility‑to‑body conditioning** 与 **感知感受性多模态融合**，提升全身动作预测。 | - 首创 **基于底盘运动的条件化**，先提取 base representation 再作为 body 决策的上下文；<br>- **感知感受性** 在不同阶段动态调节 **2D 图像** 与 **3D 点云** 融合权重。 | 在模拟与真实移动操作任务中，显著降低 **累积误差**，验证了对 **不同感知需求** 的自适应调节优势。 |

### 3. 综合评价  

- **统一建模**：从 **TriVLA** 的三系统到 **SDP** 的几何等变，再到 **cVLA** 的相机空间映射，方向正从“单一模态‑指令”向“全局多模态‑时序记忆”进化。  
- **动作代币化**：Survey（Paper 18）提供了概念性分类，随后 **MoIRA**、**AC‑DiT** 等实际系统开始在 **token 设计** 与 **路由** 上做实验。  
- **可解释与可调度**：通过 **自然语言解释**（Paper 2、21）以及 **模块化路由**（Paper 16），VLA 正在从“黑箱”向“可审计、可调度”转变。  

---

## Ⅳ 方向 C：机器人轨迹规划、控制与自监督学习  

| 论文 | 关键贡献 | 方法要点 | 实验说明 |
|------|----------|----------|----------|
| **[5] Prescribed Performance Control of Unknown Euler‑Lagr
