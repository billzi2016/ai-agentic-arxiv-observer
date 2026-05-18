# 2026-05-18 · cs.AI · Part 1/1

> 论文数：75 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑18 cs.AI 每日研究动态报告  

**报告撰写原则**  
- 全文基于论文标题与摘要，严格不增删信息；  
- 所有专有名词、模型、数据集、方法名保持原英文形式；  
- 结构化呈现：热点方向 → 代表性工作 → 新颖方法 → 趋势与展望，以便科研、产业及科普读者快速把握全貌。  

---  

## Ⅰ. 当日热点方向概览  

| 序号 | 主题 | 涉及论文（编号） | 关键诉求 |
|------|------|------------------|----------|
| 1 | **自演化（Self‑Evolving）智能体** | 1, 3, 4, 7, 11, 12, 14, 18, 20, 49, 55 | 让 LLM‑agent 在部署期间通过经验、结构化记忆或显式图谱实现持续改进；探讨安全、治理与评估的长期视角。 |
| 2 | **经验/记忆结构化与安全** | 1, 11, 13, 18, 34, 55 | 经验图（EXG）、记忆污染（Temporal Memory Contamination）、内部奖励（PAIR、TRACE）等手段提升可复用性与安全可控性。 |
| 3 | **交互式/过程式评估** | 10, 14, 20, 31, 42, 49, 69, 70 | 从单轮输出转向轨迹、过程、信任与隐私的多维评估框架（Interactive Evaluation, Trace‑Based Evaluation, ChildAgentEval, POLAR‑Bench 等）。 |
| 4 | **工具调用与自动化工作流** | 2, 5, 6, 13, 15, 16, 26, 28, 34, 40, 41, 48, 58, 64, 71, 72 | 通过检索、工具调用、章节式推理（Rectified Flow, Neural Sparse Retrieval, Entropy‑Gradient Inversion, LMAC, SD‑Search 等）提升 LLM 在长链任务中的可靠性与效率。 |
| 5 | **行业垂直 AI 与系统化基准** | 9, 23, 24, 27, 33, 38, 44, 45, 57, 61, 65, 74 | 对垂直领域（会计、通信、材料、医学、脑电、硬件等）的专用模型、数据集与评测（TeleCom‑Bench、SVFSearch、QSTRBench、POLAR‑Bench、WorldString 等）。 |
| 6 | **AI 助力科研与生产** | 8, 21, 32, 53, 58, 59, 68, 73 | LLM‑驱动的科研搜索、实验设计、模型补丁、技能生成、自动化写作（PuppyChatter, LGBO, pArticleMap, ResearchArena, LLM‑Guided Model Patches, SkillGenBench, ReElicit）。 |
| 7 | **安全、可解释与可验证性** | 18, 28, 34, 35, 46, 55, 66, 75 | 通过硬件根植的治理（EHV）、几何安全校正（Safety Geometry Collapse → ReGap）、训练‑自由纠错（TRACE、AMR‑SD、Evidence‑Carrying Multimodal Agents）等手段提升 AI 系统的可靠性。 |
| 8 | **学习效率与结构压缩** | 22, 30, 36, 50, 56, 63, 71 | 共享背骨 PPO、稀疏时间序列异常检测（POST）、尺度化环境（SEED/Scalable Environments）、潜在动作重参数化（LAR）、高效规划（Efficient Lookahead Encoding），以及训练治理（LBW‑Guard）。 |
| 9 | **多模态与知识图谱融合** | 19, 35, 48, 61, 74 | 多模态检索（SVFSearch）、视觉‑EEG 跨模态对齐（GVG）、跨系统医学实体对齐（QCEA）、可操作的世界表示（WorldString）、发现式 KG 可授能（Discoverable KG）。 |

> **整体观察**：2026‑05‑18 的论文集中体现了“从**单体 LLM** 到 **能够自我演化、可持续记忆、可解释安全** 的 **多体系统**”。评估范式正从传统的“一次性答案”向“全轨迹、全过程、全治理”转变；行业垂直化需求与科研生产自动化成为驱动新方法的热点。

---  

## Ⅱ. 代表性工作深度解析  

### 1. 自演化智能体与经验图谱  

| 编号 | 论文 | 核心贡献 | 方法要点 | 任务/实验 |
|------|------|-----------|----------|-----------|
| 1 | **EXG: Self‑Evolving Agents with Experience Graphs** | 首个专为自演化智能体设计的 **Experience Graph**（经验图），将成功/失败案例结构化为关联图，支持在线实时增长与离线记忆复用。 | - 在线增图（实时跨任务经验共享）<br>- 作为外部记忆模块的离线查询<br>- Plug‑and‑play 可对现有自演化系统改造 | 代码生成 & 推理基准；对比 **Reflection** 与 **Memory** 基线，展示更优的性能‑效率权衡。 |
| 3 | **HASP: Harnessing LLM Agents with Skill Programs** | 将 **Skill** 从被动文本提示提升为 **Program Functions (PFs)**，可在推理循环中主动介入、修改动作或注入纠错上下文。 | - 多模式使用（推理时、后训练、演化）<br>- PF 触发机制分析<br>- 可自我进化的 PF 库 | web‑search、数学推理、代码生成任务；推理时 PF 提升 25% 性能，后训练 + 演化累计 +30.4% 超过 Search‑R1。 |
| 7 | **STRIDE: A Self‑Reflective Agent Framework for Reliable Automatic Equation Discovery** | 对符号回归/方程发现加入 **自我反思**：数据感知生成、混合拟合、批判‑执行修复、语义记忆多样性。 | - 将 **fit‑score** 与 **candidate 行为** 反馈给生成模型<br>- 记忆库保持多样化方程结构 | 代表性符号回归基准（LSR‑Synth）; 在多种 LLM 主干上提升准确率、OOD 稳健性与结构恢复。 |
| 11 | **Remembering More, Risking More** | 揭示 **时间记忆污染**（Temporal Memory Contamination）——记忆随交互累积导致的安全风险上升。 | - **Trigger‑Probe** 协议：在只读记忆快照上评估固定 probe 集<br>- **NullMemory** 对照基线 | 记录、备忘录、表格、邮件三类部署场景；八种记忆架构实验，均出现风险随记忆长度线性上升。 |
| 13 | **PAIR: Prefix‑Aware Internal Reward Model for Multi‑Turn Agent Optimization** | 通过 **Prefix‑Aware Internal Reward** 为每一步生成密集奖励，解决多步任务中隐藏前缀噪声导致的信号退化。 | - 两阶段模型：冻结隐藏状态探测 → 轻量 attention 纠正<br>- 高 AUROC 兼容干净/受污染轨迹 | 在 **GRPO** 训练框架中使用，无需外部模型调用、标注或全轨迹回滚。 |
| 14 | **Evaluating Cognitive Age Alignment in Interactive AI Agents** | 首个将 **Wechsler Intelligence Scale for Children (WISC)** 原理移植至 **ChildAgentEval**，量化 MLLM 交互式代理的“认知年龄”。 | - 对比多模型在 “儿童” 认知任务上的表现 | 交互式评估基准，揭示当前 MLLM 在基础认知任务仍显不足。 |
| 18 | **Ethical Hyper‑Velocity (EHV)** | 将 **Governance‑Aware JIT Compiler** 嵌入推理管线，实现毫秒级 **Sub‑millisecond Formal Determinism (SMFD)** 的政策执行。 | - CRDT 同步政策<br>- Epoch‑based attestation in TEE<br>- TLA+ 形式化证明不可达违规行为 | 与传统审计（ISO 42001、NIST AI RMF）对比，治理延迟从 **天** 级降至 **O(1)**。 |
| 20 | **Reconciling Contradictory Views on the Effectiveness of SFT in LLMs** | 发现 **Supervised Fine‑Tuning (SFT)** 对大型模型的作用主要是 **去噪** 而非 **创造新交互**，并指出过度微调会带来 **过拟合交互**。 | - 基于 **词/标记交互** 的度量<br>- 早停策略实证 | 多模型 & 数据集验证，为 SFT 训练策略提供实用指导。 |

> **洞察**：自演化方向已从“经验回放”升级为 “结构化经验图 + 程序化技能 + 内部奖励”，并在 **安全/治理**（EHV、记忆污染）与 **评估**（Trace‑Based、ChildAgentEval）层面同步发展，形成闭环的自提升系统。  

---

### 2. 交互式/过程式评估框架  

| 编号 | 论文 | 主要贡献 | 评估视角 | 特色 |
|------|------|------------|----------|------|
| 10 | **Interactive Evaluation Requires a Design Science** | 提出 **两轴税onomies**（证据‑过程 vs. 结果）以及设计/报告标准，系统化交互式评估的范式。 | 交互轨迹、恢复性、协同、鲁棒性 | 强调评估本身必须转变为 **过程**，而非仅对“单一输出”打分。 |
| 31 | **Generative AI and the Productivity Divide** | 实证显示 **AI Interaction Competence (AIC)** 决定了使用 LLM 的生产力分布；对低 AIC 群体揭示了潜在负向收益。 | 任务性能分布、AIC 评估 | 为 **人‑AI 互补性** 研究提供量化指标。 |
| 42 | **QSTRBench** | 首个 **Qualitative Spatial & Temporal Reasoning** 基准，覆盖 PA、Allen、RCC‑5/8/22、STAR 等多算子与问法变形。 | 组合推理（合成表、逆关系、邻域） | 公开 RCC‑22 近邻关系，提供细粒度算子难度分析。 |
| 49 | **When Outcome Looks Right But Discipline Fails** | 引入 **Discipline Stability**（行为轨迹一致性）概念，展示仅看 KPI 可能掩盖违规行为。 | 隐藏竞争者状态、轨迹对齐 | 通过 **trace‑based** 评估发现酒店定价 / 竞价任务中的行为偏差。 |
| 55 | **Position: A Three‑Layer Probabilistic Assume‑Guarantee Architecture** | 通过 **Assume‑Guarantee** 合约化模型，提出 **三层安全架构**（意图/环境/可行性），并用概率链式法则推导系统安全界。 | 合约层级、概率保障 | 为 LLM‑Agent 的 **安全部署** 定义结构性必需。 |
| 69 | **DecisionBench** | 构造 **Emergent Delegation** 评测平台，统一任务集、模型池与路由接口，提供 **质量‑成本‑路由准确度** 多维度指标。 | 委派行为、路由 fidelity‑at‑k | 通过对照实验发现路由潜力远大于当前实现。 |
| 70 | **POLAR‑Bench** | 评估 **隐私‑效用** 之间的权衡，使用 **Policy‑aware Adversarial Benchmark**，在 10 个领域 7 852 条样本上检测信息泄漏。 | 隐私泄漏率、任务效用 | 细化不同模型在不同攻击/策略下的表现，揭示小模型的隐私弱点。
