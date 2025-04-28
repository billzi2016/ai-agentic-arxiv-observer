# 2025-04-28 · cs.AI · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑04‑28 cs.AI 日度研究动态报告**  

---

## 一、当日热点方向概览  

| 序号 | 方向 | 代表性论文（编号） | 主要技术关键词 |
|------|------|-------------------|----------------|
| 1 | **LLM‑驱动的自主智能体与工具集成** | 5、7、11、15、4 | Large Language Model (LLM)、Autonomous AI Agent、Tool Integration、Reinforcement Learning (RL)、Multi‑agent Collaboration |
| 2 | **图神经网络 + 强化学习 在网络/调度资源管理中的应用** | 1、8、6 | Graph Neural Network (GNN)、Graph Reinforcement Learning (GRL)、Deep Q‑Network (DQN)、Fast Downward、Symmetry Breaking |
| 3 | **可解释、低资源的模糊/规则系统在能源与工业场景的复兴** | 19、13、14 | Fuzzy Inference System、Genetic Algorithm (GA)、Neural Operator、Multimodal Instruction Dataset |
| 4 | **对 LLM 认识论、可信度与贝叶斯视角的系统评估** | 3、12、2 | Bayesian Epistemology、Group Variance Policy Optimization (GVPO)、Automated Meta‑analysis (AMA) |
| 5 | **AI 在科学研发、社会公益、法律治理中的落地实验** | 7、10、9、17、18 | Drug Discovery Pipeline、Body‑Worn Camera (BWC) Analytics、Group Well‑Being Ontology、Love Ontology、Unreal Ontology |
| 6 | **理论推动：理论心理学 / Theory of Mind 与 AI** | 16 | Theory of Mind (ToM) 研讨会论文集 |

> **核心观察**：  
> - **LLM 自主体** 仍是最热议题，涵盖从 **评测基准、工具调度、跨模型协作** 到 **实际行业落地（药物发现、社会公益）** 的全链路探索。  
> - **图结构 + RL** 成为网络运维与生产调度的主要技术路线，尤其在 **O‑RAN 负载均衡** 与 **动态任务分配** 两个实际场景取得了显著性能提升。  
> - 对 **模型可信度、推理可信度** 的 **贝叶斯与元认知** 视角研究开始增加，帮助解释 LLM 在不同证据下的“自信度”。  
> - **可解释模型**（模糊推理、神经算子）在 **能源预测、逆向优化** 领域展现出 **高准确性+可解释性** 的竞争优势。  
> - **本体论** 研究正尝试把 **社会/情感概念（群体福祉、爱、虚构实体）** 正式化，以支撑 AI 在 **伦理、法律、跨学科协同** 中的语义推理。

---

## 二、代表性工作详解（按方向划分）

### 1. LLM‑驱动的自主智能体与工具集成  

| 编号 | 论文标题 | 关键贡献 |
|------|----------|----------|
| **5** | *From LLM Reasoning to Autonomous AI Agents: A Comprehensive Review* | - **系统化梳理** 2019‑2025 年出现的约 60 项评测基准，涵盖推理、代码、检索、跨模态、任务编排等；<br>- 提出 **统一分类体系**（六大类）并归纳 **Agent Framework**（如 LangChain、AutoGPT）在 2023‑2025 年的演进；<br>- 详细描述 **Agent‑to‑Agent 协议**：Agent Communication Protocol (ACP)、Model Context Protocol (MCP)、Agent‑to‑Agent Protocol (A2A)；<br>- 给出 **未来研究建议**：高级推理、失败模式、多代理协同的安全性等。 |
| **7** | *Can AI Agents Design and Implement Drug Discovery Pipelines?* | - 构建 **DO Challenge** 基准，模拟 **虚拟筛选** 场景：从海量化合物库中挑选潜在药物，需自行选择模型、分配算力、处理多目标（有效性、毒性、成本）。<br>- 通过 **Deep Thought** 多代理系统在 2025 竞赛中 **超越多数人类团队**，展示了 **Claude 3.7 Sonnet、Gemini 2.5 Pro、o3** 在主代理角色的优势，**GPT‑4o、Gemini 2.0 Flash** 在辅助角色上表现突出。<br>- 实验揭示 **不稳定性** 与 **未达专家水平** 的问题，提示当前 AI 仍需在 **策略鲁棒性** 与 **专业知识整合** 上突破。 |
| **11** | *Towards Automated Scoping of AI for Social Good Projects* | - 提出 **Problem Scoping Agent (PSA)**：基于 LLM（未指明具体模型）自动生成 **完整项目提案**，包括目标、数据来源、技术路线、风险评估等。<br>- 通过 **盲审** 与 **AI 评估** 两种方式验证 PSA 生成的方案可与 **领域专家** 写作水平相当。<br>- 记录了 **真实落地难点**（如需求不完整、法规约束），并列出后续工作方向。 |
| **15** | *Agentic Reasoning and Tool Integration for LLMs via Reinforcement Learning* | - 开创 **ARTIST** 框架：在 LLM 生成的 **多轮推理链** 中，模型自行决定 **何时、如何、调用哪个外部工具**（如计算器、数据库、API），采用 **Outcome‑based RL** 进行无监督的策略优化，无需 **逐步标签**。<br>- 在 **数学推理** 与 **函数调用** 两大基准上实现 **最高 22%** 绝对提升；深入实验显示 **工具使用频率**、**决策深度** 与 **解答质量** 呈正相关。 |
| **4** | *Fitness Landscape of Large Language Model‑Assisted Automated Algorithm Search* | - 采用 **图结构** 表示 **算法空间**（节点=算法、边=变换），系统性刻画 **LLM‑辅助搜索（LAS）** 的 **适应度（fitness）** 分布。<br>- 在 **6 项算法设计任务** 与 **6 种主流 LLM** 上发现 **高度多峰、崎岖** 的景观，尤其在 **组合优化** 中尤为显著。<br>- 对比 **四种相似度度量**（结构、行为、性能、操作），提供 **景观‑算法匹配** 的经验法则，为后续 **搜索策略**（如多模态采样、局部搜索）提供指导。 |

#### 方向小结  
- **统一趋势**：从 **评测/基准** → **系统框架** → **具体行业落地** 的完整链条正逐步形成。  
- **技术差异**：**5** 侧重 **宏观综述与协议统一**；**7** 与 **11** 则展示 **特定任务（药物、社会公益）** 的 **端到端 AI 代理**；**15** 引入 **RL‑驱动的工具调用学习**，提供 **训练层面的创新**；**4** 通过 **适应度景观** 为 **LLM‑搜索** 的理论基础提供可视化解释。  

---

### 2. 图神经网络 + 强化学习 在网络/调度资源管理中的应用  

| 编号 | 论文标题 | 关键贡献 |
|------|----------|----------|
| **1** | *Graph Reinforcement Learning for QoS‑Aware Load Balancing in Open Radio Access Networks* | - 将 **QoS‑aware Load Balancing** 建模为 **Markov Decision Process (MDP)**，状态用 **图结构** 表示，**节点** 为 UE 与基站；<br>- 使用 **dueling Deep Q‑Network (DQN)** 并在 **网络层** 嵌入 **GNN**（保证 **节点顺序不变性**），实现 **规模弹性** 与 **空间依赖捕获**。<br>- 实验显示 **QoS 违规率降低 53%**，**Best‑Effort 第 5 百分位吞吐提升 4 倍**。 |
| **8** | *Automated decision‑making for dynamic task assignment at scale* | - 设计 **DRL‑based 决策支持系统**，核心创新：<br> ① **图结构观测 & 动作空间** 能兼容 **任意规模 DTAP**；<br> ② **奖励函数** 与 **最小化平均任务周期** 目标 **等价**，提供 **理论保证**。<br>- 在 **5 套真实业务日志**（经 Process Mining）上，所提 **DRL 代理** 均 **匹配或超越** 最佳基线，并在 **不同时间窗、跨实例** 上保持 **良好泛化**。 |
| **6** | *Learning Efficiency Meets Symmetry Breaking* | - 为 **规划问题** 引入 **图表示**，并在 **Fast Downward** 中实现 **两类对称性剪枝**（**动作剪枝** 与 **状态剪枝**），显著提升搜索效率。<br>- 在 **IPC 学习赛** 最新数据集上首次 **击败** 传统基准 **LAMA**，证明 **对称检测 + GNN‑引导搜索** 的有效性。 |
| **2** | *GVPO: Group Variance Policy Optimization for Large Language Model Post‑Training* | - 虽然核心针对 **LLM 后训练**，但提出的 **KL‑约束奖励最大化的解析解** 可直接迁移到 **RL 环境**（如上述调度任务），为 **梯度加权** 提供 **唯一最优** 保障，提升 **训练稳定性**。 |

#### 方向小结  
- **统一技术趋势**：**图结构** 统一 **状态/动作表征**，**GNN** 为 **特征聚合**，**off‑policy RL（DQN、DRL）** 为 **策略学习**；针对 **对称性** 的 **剪枝** 进一步压缩搜索空间。  
- **实验规模**：从 **仿真网络**（1）到 **真实业务日志**（8）再到 **国际规划竞赛**（6），展示了 **从实验室到真实工业** 的迁移能力。  

---

### 3. 可解释、低资源的模糊/规则系统在能源与工业场景的复兴  

| 编号 | 论文标题 | 关键贡献 |
|------|----------|----------|
| **19** | *NFISiS: New Perspectives on Fuzzy Inference Systems for Renewable Energy Forecasting* | - 在 **Takagi‑Sugeno‑Kang (TSK)** 与 **Mamdani** 两大框架上分别提出 **New Takagi‑Sugeno‑Kang** 与 **New Mamdani** **回归器**，支持 **用户自定义规则数量**，兼顾 **准确度** 与 **可解释性**。<br>- 采用 **遗传算法** 进行 **特征选择（wrapper）**，并组合 **随机集成**（Random New Mamdani Regressor、Random Forest New TSK）提升鲁棒性。<br>- 在 **光伏功率预测** 数据集上，**Genetic New TSK** 与 **Random Forest New TSK** 均超过 **传统机器学习** 与 **深度学习** 基准，且提供 **清晰的规则集合**。 |
| **13** | *Deep Generative Prior for First Order Inverse Optimization* | - 引入 **Deep Physics Prior (DPP)**：利用 **预训练神经算子** 作为 **先验分布**，使 **逆向优化** 能够使用 **一阶梯度**（即 **梯度下降**），突破传统 **贝叶斯/生成模型** 的高计算代价与 **噪声敏感**。<br>- 通过 **约束先验**，在 **半导体制造、结构工程** 等高维逆设计任务上实现 **可扩展** 与 **稳健** 的参数恢复。 |
| **14** | *mrCAD: Multimodal Refinement of Computer‑aided Designs* | - 构建 **mrCAD** 数据集（6,082 场多人协作游戏），记录 **语言+绘图** 双模态指令与 **CAD** 修改过程，聚焦 **“细化”** 而非单纯 **“生成”。<br>- 基准实验显示 **视觉语言模型（VLM）** 在 **生成指令** 上表现优于 **细化指令**，突显 **细化任务** 需要 **更细粒度的跨模态推理**。 |
| **10** | *Towards AI‑Driven Policing: Interdisciplinary Knowledge Discovery from Police Body‑Worn Camera Footage* | - 提出 **多模态管线**：图像 + 音频 + NLP，使用 **说话人分离 + 转录 + LLM** 生成 **结构化行为摘要**（如 “尊重”“升级”）。<br>- 设计 **专属评估指标** 检测 **转录质量** 与 **行为检测准确率**，在 **RPD** 实际数据上验证可行性，为 **执法审计** 与 **培训** 提供技术
