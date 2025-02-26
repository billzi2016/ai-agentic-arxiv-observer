# 2025-02-26 · cs.AI · Part 1/1

> 论文数：26 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑02‑26 cs.AI 研究动态报告  
（共 26 篇论文）

---

## 一、热点方向概览  

| 热点方向 | 关键技术 / 研究问题 | 牵头论文（代表） |
|----------|-------------------|-------------------|
| **LLM 驱动的多智能体规划与协作** | 利用大语言模型的世界知识、推理与调度能力，提升多机器人/多代理任务的效率、鲁棒性与可解释性。 | TrajLLM、Data‑Efficient Multi‑Agent Spatial Planning with LLMs、REALM‑Bench、Nexus、PLANTOR、Complex LLM Planning via Automated Heuristics Discovery、Multi‑LLM Collaborative Search (MoSA) |
| **LLM 在特定领域的深度垂直化** | 将 LLM 与专属数据集、知识图谱或实验数据相结合，解决医学、工业、农业、材料等高风险或专业领域的任务。 | CNS‑Obsidian、Talking to the brain、Talking like P&IDs、Building Knowledge Graphs Towards a Global Food Systems Datahub、WOFOSTGym、Agentic Mixture‑of‑Workflows for Multi‑Modal Chemical Search |
| **LLM 对齐、可控记忆与隐私** | 通过零标注数据构造、知识图谱审计、机器忘记（unlearning）等手段，降低标注成本并提升模型合规性。 | ZEBRA、Holistic Audit Dataset Generation for LLM Unlearning via Knowledge Graph Traversal and Redundancy Removal |
| **可解释/自我纠错的推理机制** | 让模型在推理过程中自行评估、纠错或生成可解释的中间产物，包括自我奖励、启发式搜索、程序化规范等。 | Self‑rewarding correction for mathematical reasoning、ClassInvGen、TheoremExplainAgent、Program Synthesis Dialog Agents for Interactive Decision‑Making |
| **AI 智能度评估与安全** | 用“生存游戏（Survival Game）”等框架量化 trial‑and‑error 效率；分析多智能体系统在被攻击时的安全‑协作权衡。 | Evaluating Intelligence via Trial and Error、Multi‑Agent Security Tax |
| **知识图谱一致性与跨网络对齐** | 处理从异构来源抽取而来的不一致 KG，或在跨网络场景中利用 OT 与嵌入共同提升对齐质量。 | Dealing with Inconsistency for Reasoning over Knowledge Graphs (Survey)、Joint Optimal Transport and Embedding for Network Alignment |

> **科普提示**：在上述热点中，“LLM”指 **Large Language Model**（如 GPT‑4、Claude‑3、LLaVA‑Next 等），它们拥有海量的语言与世界知识；“多智能体系统（MAS）”是指多个自主的智能体通过对话或协同完成复杂任务的框架。

---

## 二、代表性工作深度解读  

### 1. LLM‑驱动的多智能体规划与协作  

| 论文 | 核心贡献 | 方法亮点 | 任务场景 / 实验对象 | 备注 |
|------|----------|----------|-------------------|------|
| **TrajLLM** (1) | 首个将 LLM 融入 **人类轨迹模拟** 的层级框架，能自动生成 persona、活动序列与目的地预测。 | 采用 **LLM + 物理模型** 双重模拟；引入 **摘要‑加权密度（summarization & weighted density）** 机制管理记忆规模。 | 城市交通、公共卫生、城市规划等宏观社会问题的仿真。 | 代码公开，演示交互式 Demo。 |
| **Data‑Efficient Multi‑Agent Spatial Planning with LLMs** (5) | 通过 **零-shot prompting** 与极少量微调，实现出租车调度 **比传统方法少 50 倍交互** 的学习效率。 | ① **一次性 rollout** 预测；② **语言提示**（加入易计算的路网信息）显著提升性能。 | 交通网络上多车辆（agent）接客任务。 | 展示 LLM 的 **语义推理** 与 **环境适应** 能力。 |
| **REALM‑Bench** (6) | 首个面向 **真实、动态** 规划调度的系统评测套件，提供 14 级递进难度任务、2 条可扩展维度和 15 种对比基线。 | 包括 **单体 LLM**、**多智能体框架**（LangGraph、AutoGen、CrewAI、Swarm）以及 **传统调度算法**（LPT、SPT 等）。 | 物流、生产调度、灾害响应等需要实时适应的场景。 | 公开基准，旨在推动 **可伸缩、鲁棒** 的 AI 规划系统。 |
| **Nexus** (13) | 轻量化 **Python** 多智能体框架，提出 **多监督层级（multi‑supervisor hierarchy）** 与 **简化工作流** 设计。 | 通过 **pip 安装**、开放许可证，降低构建门槛；实验显示在 **HumanEval、VerilogEval‑Human、MATH、VTR** 上取得 **业界最高** 表现。 | 编码、硬件验证、数学推理、时序闭合等多模任务。 | 强调 **可扩展性** 与 **跨领域迁移**。 |
| **PLANTOR** (14) | 将 **LLM** 与 **Prolog** 知识库结合，实现 **时间依赖、资源约束、并行执行** 的混合整数规划；最终产出 **行为树（Behaviour Tree）** 可直接部署于 **ROS2**。 | 两阶段知识库生成（LLM 自动化、少量人工反馈） + **混合整数线性规划**；保证 **形式化正确性** 与 **解释性**。 | 多机器人装配、拱形建筑等 **协同装配** 场景。 | 展示 LLM 在 **可解释规划** 中的实际落地路径。 |
| **Complex LLM Planning via Automated Heuristics Discovery (AutoHD)** (16) | 在推理时让 LLM **显式生成启发式函数**，并通过 **启发式进化** 自动改进，完全 **无需额外训练**。 | ① 生成 **评估函数** 形成搜索导向；② 进化过程提升鲁棒性；③ 产生可解释的 **启发式表达式**。 | 多种复杂规划基准（如路径规划、逻辑推理）。 | 提供 **可解释性** 与 **高效搜索** 的新范式。 |
| **Multi‑LLM Collaborative Search (MoSA)** (9) | 引入 **Mixture‑of‑Search‑Agents（MoSA）**，在 **Monte Carlo Tree Search** 框架下让多 LLM 同步探索、迭代细化搜索路径。 | 多模型互补、搜索树扩展与 **聚合**，显著提升数学与常识推理基准。 | 复杂推理任务（数学证明、常识问答）。 | 将 **多模型协同** 与 **搜索算法** 融合，突破单模型推理瓶颈。 |

> **科普**：上述工作表明，LLM 不再是单纯的“文本生成器”，而是可以充当 **规划师、调度员、推理器**，并且通过**提示工程、结构化知识库、搜索启发式**等方式，使其在真实世界的多代理系统中发挥作用。

### 2. LLM 的垂直行业落地  

| 论文 | 垂直领域 | 关键创新 | 数据来源 / 实验 | 结果亮点 |
|------|----------|----------|----------------|----------|
| **CNS‑Obsidian** (22) | 神经外科视觉语言模型 | 用 **23,984 篇经审稿的神经外科文献** 生成 263k 训练样本（指令、MCQ、诊断）并微调 **34B LLaVA‑Next**；在 **NYU Langone** 临床辅助实验中与 **GPT‑4o** 对比。 | 真实临床咨询场景（70 例） | 在合成问答上与 GPT‑4o 持平，真实问答上 **准确率 46.8% vs 65.7%**（仍显差距），但展示 **小模型可接近大模型** 的潜力。 |
| **Talking to the brain** (2) | 脑科学语义表征 | 将 **多模态 LLM** 通过 **视觉问答（VQA）** 提取图像语义，再映射到 **fMRI** 活动；构建 **脑语义网络** 并验证层次化组织。 | fMRI 实验数据（面孔、建筑等刺激） | LLM 表征成功预测神经激活，揭示皮层语义层级；为 **自然刺激** 的脑研究提供新工具。 |
| **Talking like P&IDs** (11) | 工程图纸（P&ID）自然语言交互 | 将 **P&ID** 转为 **DEXPI** 图模型（属性图），配合 **图‑RAG**（Retrieval‑Augmented Generation）与 LLM，实现 **自然语言查询** 与 **错误抑制**。 | 开源 pyDEXPI 包、真实工艺图 | 让工程师能用口语检索与解释管线图，降低 **图纸阅读负担**。 |
| **Building Knowledge Graphs Towards a Global Food Systems Datahub** (21) | 可持续农业（小麦） | 采用 **KNARM** 方法论构建 **本体 + KG**，整合公共数据、实验数据、Workshop 产出，形成模块化语义层。 | 公开数据 + KSU 实验 + 工作坊信息 | 为 **全球食物系统** 统一词库奠基，助力后续 **统计/AI 分析**。 |
| **WOFOSTGym** (17) | 农业强化学习 | 将 **WOFOST** 农作物模型包装为 **Gym** 环境，支持 23 种年作物 + 2 种多年作物，提供 **多农场、部分可观测、非马尔可夫** 任务。 | RL 代理在不同土壤/作物上学习 | 为 **RL‑驱动的农业管理** 提供首个 **多年作物** 平台，促进 **绿色农业决策支持**。 |
| **Agentic Mixture‑of‑Workflows for Multi‑Modal Chemical Search (CRAG‑MoW)** (26) | 材料/化学发现 | 将 **多工作流 (Workflows)** 与 **自校正检索增强生成（CRAG）** 结合，利用 **开放 LLM** 进行分子、聚合物、NMR 检索；提供 **同一问题多 LLM 对比**。 | 小分子、聚合物、化学反应、NMR 数据集 | 达到 **与 GPT‑4o 相当** 的性能，但在用户偏好评测中更受青睐；展示 **多工作流协同** 的潜力。 |
| **CNS‑Obsidian** 与 **Talking to the brain** 两篇共同说明：LLM 在 **医学影像/脑科学** 的语义映射已初具可用性，但仍受限于**数据规模**与**模型容量**。 |

### 3. 对齐、记忆与隐私  

| 论文 | 目标 | 方法概述 | 关键发现 |
|------|------|----------|----------|
| **ZEBRA** (3) | **零标注** 构造偏好对齐数据 | 通过 **模型行为知识**（在基准上的表现）二值化响应对，完全不需要实例级标注。 | 在对齐任务上 **接近** 传统 **instance‑supervised** 方法的效果，成本大幅下降。 |
| **Holistic Audit Dataset Generation for LLM Unlearning via Knowledge Graph Traversal and Redundancy Removal (HANKER)** (4) | 为 **机器忘记（unlearning）** 评估提供大规模、无冗余的审计数据集 | 利用 **知识图谱遍历** 细粒度覆盖并去除冗余，生成 **69k‑111k** 条审计案例；分析冗余导致 **ROUGE**、**Entailment** 指标虚高。 | 揭示 **数据冗余** 对记忆度量的严重扭曲，提供更可靠的 **unlearning** 基准。 |

> **科普**：对齐是让模型的输出更符合人类价值观；unlearning 则是让模型在法律或伦理要求下“忘记”特定信息。ZEBRA 与 HANKER 分别从 **数据生成成本** 与 **评估可信度** 两个角度推动了这一方向的成熟。

### 4. 可解释、自动纠错、程序化推理  

| 论文 | 任务 | 创新点 | 实验表现 |
|------|------|--------|----------|
| **Self‑rewarding correction for mathematical reasoning** (25) | 数学自我纠错 | 两阶段：① **序列拒绝采样** 生成长链思考轨迹；② **规则‑RL** 强化学习提升自评估能力。 | Llama‑3、Qwen‑2.5 在自纠错上媲美外部奖励模型体系。 |
| **ClassInvGen** (10) | 为 **C++** 类生成 **可执行类不变式** 与测试输入 | 将 **LLM 生成纯函数** 与 **测试/变异** 框架结合，提供 **规范验证** 手段；对比 Daikon 与纯 LLM 方法表现更佳。 | 在标准数据结构上 **显著提升** 规格完整性；案例展示其在高可信代码库中的可迁移性。 |
| **TheoremExplainAgent** (19) | 为数学定理生成 **长篇（>5 min）视频** 解释（Manim 动画） | 采用 **agent‑centric 规划** 将文本推理转为 **动画脚本生成**；推出 **TheoremExplainBench**（240 定理、5 评估指标）。 | o3‑mini 代理实现 **93.8% 成功率**、整体评分 **0.77**；但仍存布局细节缺陷，说明 **多模态解释** 仍有提升空间。 |
| **Program Synthesis Dialog Agents for Interactive Decision‑Making (ProADA)** (24) | 交互式判断用户是否符合福利/补助等条件 | 将 **对话规划 → 程序合成**，利用 **结构化数据缺口** 决定下一步提问；对比 ReAct‑style GPT‑4o 只得 35.7 F1，ProADA 提升至 55.6 F1。 | 证明 **程序化推理** 能显著降低 **幻觉** 与 **问答轮次** 的权衡。 |
| **Multi‑LLM Collaborative Search (MoSA)** (9) | 复杂问题的**搜索式推理**
