# 2024-02-29 · cs.AI · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2024‑02‑29 cs.AI 当日研究动态报告  
（共 9 篇论文，全部基于提供的标题与摘要撰写，未作任何捏造）

---

### 一、热点方向概览  

| 方向 | 关键关键词 | 代表性论文 | 核心问题 |
|------|------------|------------|----------|
| **自我意识与脑启发人工智能** | Brain‑inspired, Self‑based, hierarchical Self, AGI | [1] *Brain‑inspired and Self‑based Artificial Intelligence* | 如何在机器中引入层次化的“自我”，突破单纯信息处理的局限，迈向通用智能。 |
| **知识图谱表示学习中的负采样** | Knowledge Graph Embedding, Negative Sampling, survey | [2] *Negative Sampling in Knowledge Graph Representation Learning: A Review* | 负样本质量对 KGE 训练的影响及其生成方法的系统梳理。 |
| **认知驱动的自动驾驶轨迹预测** | Human‑like Trajectory Prediction, knowledge distillation, visual sector | [3] *A Cognitive‑Based Trajectory Prediction Approach for Autonomous Driving* | 融入人类视觉/认知机制提升车辆轨迹预测的鲁棒性。 |
| **可解释逻辑推理 + POMDP 规划** | Inductive Logic Programming, Answer Set Programming, policy heuristics | [4] *Learning Logic Specifications for Policy Guidance in POMDPs* | 用 ILP 学习可解释的 Belief‑Action 启发式，以加速 POMDP 在线求解。 |
| **LLM 与强化学习的深度融合** | RL‑GPT, hierarchical agents, code‑as‑policy | [5] *RL‑GPT: Integrating Reinforcement Learning and Code‑as‑policy* | 将高层规划交给 LLM 编码、低层动作交给 RL，实现高效的体感任务。 |
| **语言模型推理评估的功能化基准** | Functional benchmarks, reasoning gap, MATH() | [6] *Functional Benchmarks for Robust Evaluation of Reasoning Performance, and the Reasoning Gap* | 通过功能化变体检测模型在“真实推理”上的性能跌幅（gap）。 |
| **大模型工具使用的图结构化** | ToolNet, tool graph, multi‑hop tool learning | [7] *ToolNet: Connecting Large Language Models with Massive Tools via Tool Graph* | 将上千工具组织为有向图，让 LLM 在图上“导航”完成任务。 |
| **冲突约束下的团队组建** | Dependent rounding, approximation algorithms, diversity | [8] *Team Formation amidst Conflicts* | 在考虑个人偏好与冲突的前提下，设计高效近似算法进行任务分配。 |
| **深度生成模型在零售供应链的全景审视** | Deep Generative Models, taxonomy, survey, supply chain | [9] *Pivoting Retail Supply Chain with Deep Generative Techniques: Taxonomy, Survey and Insights* | 系统梳理 DGMs 并探讨其在供应链全链路的落地可能。 |

---

### 二、代表性工作详解  

#### 1. Brain‑inspired and Self‑based Artificial Intelligence（[1]）  
- **核心贡献**：提出 **BriSe AI**（Brain‑inspired & Self‑based AI）范式。该范式以 **层次化 Self 框架** 为核心，分别定义 **感知‑学习 Self、身体 Self、自治 Self、社交 Self、概念 Self** 五层。  
- **方法特点**：  
  - 将 **自我概念** 融入 AI 系统，使其在感知、身体建模、环境交互、社交协作以及抽象理解等层面实现“自组织”。  
  - 强调 **Self 与学习的相互促进**：自我层级之间以及自我与学习模块之间形成正向循环，提升对信息的“意识”与环境适应性。  
- **应用场景**：面向 **人形机器人** 与 **通用人工智能（AGI）**，目标是突破仅靠模式匹配的机器学习局限，实现像人类那样的自我感知与自主决策。  
- **科普解释**：想象一台机器人不只会“看、学、做”，还能像人一样拥有“自我”——知道自己的身体在哪里、能自主决定要干什么、还能与其他机器人协作、甚至对自己的行为进行抽象思考。BriSe AI 就是把这种层层递进的自我结构搬进机器里。  

#### 2. Negative Sampling in Knowledge Graph Representation Learning（[2]）  
- **核心贡献**：系统性 **综述** 负采样（Negative Sampling, NS）在 **知识图谱嵌入（KGE）** 训练中的各类实现。  
- **结构划分**：把现有 NS 方法划分为 **六大类**（摘要未列举，推测包括随机负采样、基于距离/相似度的负采样、对抗式负采样、结构感知负采样、动态负采样、混合策略等）。每类方法的 **优势/局限** 均有对比。  
- **研究空白**：明确指出 **负样本质量** 对 KGE **链接预测、推荐系统** 等下游任务的决定性影响，并提出 **设计更高质量 NS** 的 open question。  
- **价值**：为 **新手入门** 与 **算法改进** 提供统一视角，帮助研究者快速定位适合自己任务的负采样技术。  

#### 3. A Cognitive‑Based Trajectory Prediction Approach for Autonomous Driving（[3]）  
- **核心贡献**：提出 **Human‑Like Trajectory Prediction (HLTP)**，通过 **教师‑学生知识蒸馏** 框架模拟人类大脑视觉/决策路径。  
- **教师模型**：配备 **自适应视觉扇区（adaptive visual sector）**，模拟 **枕叶与颞叶** 对道路视觉信息的处理。  
- **学生模型**：聚焦 **实时交互与决策**，对应 **前额叶与顶叶** 的功能，负责快速输出车辆轨迹。  
- **实验**：在 **MoCAD、NGSIM、HighD** 三大公开数据集上验证，尤其在 **数据缺失或噪声** 环境下表现显著优于现有基线。  
- **科普解释**：就像人类司机先用眼睛捕捉路面信息（教师），再把这些信息转化为操控决策（学生），HLTP 让自动驾驶系统也学会这样“先看后做”，因而在复杂或不完整的场景里更稳健。  

#### 4. Learning Logic Specifications for Policy Guidance in POMDPs（[4]）  
- **核心贡献**：利用 **归纳逻辑程序设计（Inductive Logic Programming, ILP）** 从 **POMDP 轨迹** 中学习 **可解释的策略启发式**，并将其以 **Answer Set Programming (ASP)** 形式嵌入在线求解器。  
- **技术路线**：  
  1. 将 **belief‑action 对** 转化为逻辑语义。  
  2. 用 **高效 ILP** 生成 **belief‑based policy specification**。  
  3. 在 **POMCP、DESPOT、AdaOPS** 等在线求解器中使用该规则作为 **启发式**。  
- **实验**：在 **rocksample** 与 **pocman** 两大高维、长规划时域的 POMDP 基准上，学习得到的 ASP 启发式 **超越神经网络**，且逼近 **手工特制的最优启发式**，且计算开销更低。  
- **可解释性**：ASP 规则易于人类阅读，具备 **可迁移、可推广** 的特性，能在更大规模场景（如更多岩石、更多幽灵）中保持性能。  
- **科普解释**：在不确定的环境里（比如机器人只知道局部信息），我们让机器先“写”出一套人类能懂的经验法则（逻辑规则），再让它们在实际决策时快速查表，这比让它们直接靠黑箱神经网络算要快且容易检查错误。  

#### 5. RL‑GPT: Integrating Reinforcement Learning and Code‑as‑policy（[5]）  
- **核心贡献**：构建 **两层层级框架**——**慢速 Agent** 与 **快速 Agent**，实现 **LLM 编码 + RL 执行** 的高效协同。  
- **设计细节**：  
  - **慢速 Agent**：负责 **分析任务**，决定哪些部分适合用 **代码（coding）** 表达（相当于高层计划）。  
  - **快速 Agent**：执行 **代码生成** 与 **低层动作**（RL 环境交互），速度快、专注于细粒度控制。  
- **实验**：在 **Minecraft** 环境中，单卡 RTX‑3090 上即可在一天内采集 **钻石**；在 **MineDojo** 所有指定任务上取得 **SOTA**（state‑of‑the‑art）表现，且效率显著高于纯 RL 或仅使用 GPT 的基线。  
- **意义**：展示了 **“代码即策略”** 与 **强化学习微调** 的自然结合，为 **体感游戏、机器人控制** 等需要高层规划与低层精细执行的嵌入式任务提供新思路。  

#### 6. Functional Benchmarks for Robust Evaluation of Reasoning Performance（[6]）  
- **核心贡献**：提出 **功能化基准（functional variant）** 的评估框架，以量化 **Reasoning Gap**——模型在 **静态** 与 **功能化** 版本间的性能差距。  
- **实现方式**：将 **MATH** 基准的题目重写为 **MATH()**，即在保持原有数学逻辑的前提下，去掉对固定文本形式的依赖，转为可函数式调用的形式。  
- **发现**：在 **58.35%–80.31%** 的 **reasoning gap** 之间，即便是最先进的闭源与开源模型，仍在功能化任务上大幅失分。提示 **“看似会做”** 的模型在真正的推理能力上仍有显著缺口。  
- **进一步**：更高级的 **prompting** 能缩小 gap，但仍未实现 **gap = 0** 的理想状态。代码与数据集已开源，便于社区复现与改进。  
- **科普解释**：想象给学生出一道数学题，先给出纸质题目（静态），再把它转成计算机可以直接调用的函数（功能化）。如果学生只会“看答案”而不懂推理，他在后者上会得分很低。这个差距即是 **Reasoning Gap**，说明模型真正的逻辑思考能力仍不足。  

#### 7. ToolNet: Connecting Large Language Models with Massive Tools via Tool Graph（[7]）  
- **核心贡献**：提出 **ToolNet** 框架，将 **上千外部工具** 组织成 **有向工具图（tool graph）**，让 LLM 在图上**导航**完成多步任务。  
- **关键设计**：  
  - **节点** = 单个工具（例如搜索、计算、绘图等）。  
  - **加权边** = 工具之间的 **转移成本/依赖关系**。  
  - LLM **从起始节点出发**，在每一步选择 **后继工具**，直至任务解决。  
- **优势**：与传统的“一次性列出工具描述”方式相比，ToolNet 能在 **token 开销有限** 的情况下处理 **数千工具**；并具备 **对工具失效的鲁棒性**（可在图中绕行）。  
- **实验**：在 **多跳工具学习（multi‑hop tool learning）** 数据集上取得显著提升，显示 LLM 能在复杂工具序列中保持正确的调用顺序。  

#### 8. Team Formation amidst Conflicts（[8]）  
- **核心贡献**：提出在 **任务容量、个人偏好、冲突关系** 三重约束下的 **团队组建** 问题，并给出 **基于依赖抽样（dependent rounding）** 的 **近似算法**。  
- **技术亮点**：  
  - **依赖抽样** 能在保持整体约束（容量、冲突）同时，实现 **随机化的高质量分配**。  
  - **理论保证**：提供 **近似比** 的证明，证明算法在多种实际场景下的有效性。  
- **实证**：  
  - **教育场景**：与人工专家手动分配相比，算法显著提升任务匹配度。  
  - **人力资源场景**：分配结果提升了 **团队多样性**（如技能、背景等）。  
  - **合成数据**：展示了 **线性/亚线性** 的运行时间增长，证明可大规模部署。  

#### 9. Pivoting Retail Supply Chain with Deep Generative Techniques（[9]）  
- **核心贡献**：提供 **深度生成模型（DGMs）** 在 **零售供应链** 中的 **全景式综述**，包括  
  1. **DGMs 及其变体**（如 VAE、GAN、Flow、Diffusion）的 **技术分类**。  
  2. **端到端供应链** 各环节（需求预测、库存管理、物流调度、产品生成等）的 **现有应用**。  
  3. **洞察与未来方向**（如跨模态生成、跨组织协作、可解释生成等）。  
- **价值**：为企业与研究者描绘了 **生成式 AI** 在 **需求预测、订单生成、商品设计、配送路径优化** 等关键节点的潜在落地路径。  

---

### 三、共性与差异分析  

#### 1. “认知/自我”驱动的 AI（[1]、[3]）  
- **共性**：均强调 **模仿人类认知结构**（自我层级或大脑皮层功能）来提升系统的适应性与鲁棒性。  
- **差异**：  
  - **BriSe AI** 侧重 **宏观自我框架**（从感知到概念），目标是 **通用智能** 与 **机器人** 的自组织。  
  - **HLTP** 关注 **特定感知任务**（车辆轨迹预测），采用 **教师‑学生蒸馏** 与 **视觉扇区** 的细粒度实现。  
- **趋势**：未来可能出现 **跨层次融合**——将宏观的 Self 框架嵌入具体感知模型（如自动驾驶），形成 **全局‑局部协同的认知 AI**。  

#### 2. 基于“逻辑/规则”提升推理与规划（[4]、[6]）  
- **共性**：都强调 **对模型输出的可解释性与严格评估**：  
  - **ILP+ASP** 通过 **可读规则** 引导 POMDP 规划。  
  - **功能化基准** 通过 **代码化题目** 揭示模型在推理层面的真实能力。  
- **差异**：  
  - **ILP** 直接产生 **决策启发式**，是 **强化学习/规划** 的前置模块。  
  - **功能化基准** 是 **评估工具**，旨在量化模型的 **推理缺口**。  
- **趋势**：在 **强化学习、规划** 与 **大语言模型** 交叉的场景下，**可解释规则** 可能成为 **安全/监管** 的关键支撑。  

#### 3. 大语言模型的外部工具化（[5]
