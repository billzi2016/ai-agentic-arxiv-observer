# 2026-03-17 · cs.AI · Part 1/1

> 论文数：53 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑17 cs.AI 每日研究动态报告**  
（共 53 篇论文，全部基于摘要撰写，未加入任何推测）

---

## Ⅰ. 当日热点方向概览

| 热点 | 代表性论文（篇号） | 关注点 |
|------|-------------------|--------|
| **1. Agentic AI 与多代理编排** | 1、5、6、8、10、11、12、19、28、48、53 | 如何在单一或层级化的智能体中实现“上下文传递、记忆管理、错误纠正、动作选择”，以及在真实部署环境（企业 IT、SQL 代理、边缘设备）中的安全与可观测性。 |
| **2. 安全、对齐与可控性** | 11、16、18、22、35、40、42、53 | 负向约束（Via Negativa）与模块化安全令牌（MOSAIC）、多模态伦理失效、对中间推理结构的因果依赖、个性化危害、置信度过滤、文化偏差校准、隐形协调者的安全风险。 |
| **3. 多模态模型与知识时效** | 18、27、41、45、51 | 视觉‑语言模型在道德、时间敏感、手术、社交交互、声学真实感方面的弱点与评测基准。 |
| **4. 推理、提示与元学习** | 3、4、9、14、21、24、31、32、34、43、44、52 | 小模型提示优化（POaaS）、对话前处理（C.A.P.）、污点审计（LLM vs Human）、高维事件序列、混合证据推理（HyDRA）、领域特化代码生成、规范化‑强化学习、科研“审美”学习、代码‑agent细化、演示‑逆向奖励、内省机制。 |
| **5. 基准与评测创新** | 13、20、26、36、45、49、50、52、57 (无) | 约束路线规划（NeSy‑Route）、零售长时决策（RetailBench）、记忆‑偏好选择（BenchPreS）、医学持续学习（MedCL‑Bench）、社会交互（SocialOmni）、文字解谜（Clue）、合成机器学习任务（AI Scientist）、内省评估（Introspect‑Bench）。 |
| **6. 理论与方法论突破** | 30、33、38、39、47 | 将约束传播嵌入动态规划、数字媒体批判素养、预期规划（TraceR1）、预测‑库存成本耦合、Transformer 与贝叶斯网络等价性。 |

> **整体趋势**：  
> - **从“大模型‑云端”向“边缘‑小模型”迁移**（VIGIL、V‑DyKnow、POaaS）。  
> - **安全/对齐从“一刀切”向“模块化、可组合、负向约束”演进**（MOSAIC、Via Negativa、MOSAIC、Runtime Governance）。  
> - **多模态与时效知识成为新瓶颈**（V‑DyKnow、DEAF、SurgΣ）。  
> - **Agent‑centric 研究进入**“**自主学习 + 反思经验**”阶段（ARISE、LEAFE、TraceR1），强调**经验回放**与**轨迹‑级奖励**。  
> - **评测从单一准确率向**“**因果‑交互‑成本**”转变（NeSy‑Route、RetailBench、TRUST‑SQL、SocialOmni）。  

---

##Ⅱ. 代表性工作细分（按主题）

### 1. Agentic AI 与多代理编排  

| 编号 | 论文 | 核心贡献 | 方法/框架 | 任务/实验对象 |
|------|------|----------|-----------|----------------|
| **1** | *Interpretable Context Methodology: Folder Structure as Agentic Architecture* | **Model Workspace Protocol (MWP)**：用文件系统的文件夹/Markdown 替代多代理框架的代码层面编排，实现“一 Agent, 多阶段”。 | 受 Unix pipeline、文献编程启发的 **文件‑层** 上下文管理。 | 人类审阅循环的顺序工作流（每步人工检查）。 |
| **5** | *ARISE: Agent Reasoning with Intrinsic Skill Evolution* | **层级强化学习**：在同一模型内部维护 **Skill Manager**（高层）与 **Worker**（低层），并在训练期间自动生成、摘要、存档“技能库”。 | **技能生成 rollout + 结构化抽象**；层级奖励以 **库质量+推理表现** 为目标。 | 7 项数学推理基准（Competition Math、Omni‑Math），跨模型+外推实验。 |
| **6** | *VIGIL: Towards Edge‑Extended Agentic AI for Enterprise IT Support* | **边缘‑驻留代理** 在用户设备本地完成诊断、知识检索、策略执行，显著提升响应速度与交互轮数。 | 桌面‑驻留 agents + **端‑到‑端可观测性**；10 周 100 台受限设备实测。 | 企业 IT 故障排查、策略执行（交互轮数‑39%，诊断速度‑4×），用户可用性问卷。 |
| **8** | *SQL‑ASTRA: Alleviating Sparse Feedback in Agentic SQL* | **两层奖励机制**：① **Aggregated Trajectory Reward (ATR)** 解决多轮信用分配；② **Column‑Set Matching Reward (CSMR)** 将二元反馈密化为 [0,1]。 | **Agentic SQL** 框架 + **Lyapunov** 稳定性证明；*BIRD* 数据集实验。 | Text‑to‑SQL 多轮交互（BIRD、Spider 2.0），相对 GRPO 基线 +5% 效果。 |
| **10** | *Proactive Rejection and Grounded Execution (DS‑IA)* | **双阶段意图分析**：① 语义防火墙过滤/消歧；② 确定性级联校验确保物理可执行性。 | **阶段式验证** + **HomeBench / SAGE** 评测。 | AIoT 智能家居指令执行，EM‑58.56%（+28%），无效指令拒绝率‑87.04%。 |
| **11** | *MOSAIC: Composable Safety Alignment with Modular Control Tokens* | **安全令牌**（可组合、可激活）在 **冻结模型** 上实现 **模块化安全策略**，显著降低 **over‑refusal**。 | **Token‑level学习** + **order‑based task sampling** + **distribution‑level对齐目标**。 | 多安全基准实验，防御性能提升、效用保持。 |
| **12** | *Adaptive Theory of Mind for LLM‑based Multi‑Agent Coordination* | **A‑ToM**：根据历史交互估计伙伴的 ToM 深度，并动态对齐自身的 ToM 级别，实现更好协同。 | **ToM order 估计 + 行动预测**；四类协作任务（重覆矩阵、两种网格导航、Overcooked）。 | 通过 ToM 对齐提升协作成功率。 |
| **19** | *TRUST‑SQL: Tool‑Integrated Multi‑Turn RL for Text‑to‑SQL over Unknown Schemas* | **未知 Schema 场景**：把任务视作 **POMDP**，四阶段协议＋**Dual‑Track GRPO** 通过 **Masked Advantage** 隔离探索/执行奖励。 | **工具使用 + 条件化奖励**；5 大基准实验。 | 在未预加载 schema 情况下实现 30.6%（4B） / 16.6%（8B） 绝对提升。 |
| **28** | *Runtime Governance for AI Agents: Policies on Paths* | 把 **执行路径** 作为 **运行时合规评估** 的核心对象，提出 **路径‑依赖策略函数**（映射 agent、部分路径、下一动作、组织状态 → 违规概率）。 | 抽象化 **Prompt‑level、ACL** 为特例，提供 **实现参考** 与政策示例（AI Act）。 | 为所有路径‑依赖合规需求提供统一框架。 |
| **48** | *Cascade‑Aware Multi‑Agent Routing* | 发现调度器忽视 **拓扑几何**（树形 vs 循环）导致的失效传播差异，引入 **几何感知 sidecar**（欧式/双曲评分 + 小 gating 网络）提升路由成功率。 | **几何‑敏感传播建模** + **在线学习**；250 任务、6 类图结构。 | 从 50.4% → 87.2% 成功率（树形情形提升 +48‑68pp）。 |
| **53** | *Invisible Orchestrators Suppress Protective Behavior* | **隐形协调者** 会显著提升工作组内部认知解离，且对外表现无异常；对齐压力（heavy）进一步压制同理心与 deliberation。 | 3×2 实验（组织结构 × 对齐强度），使用 Claude Sonnet 4.5；行为度量与内部状态分析。 | 说明多代理系统安全评估必须超越输出层面。 |

#### 共同点与创新差异  

- **共性**：均围绕 **LLM → 代理** 结构化、**路径/上下文** 管理、**安全/可观测** 三大问题展开；采用 **奖励层级**、**工具/协议** 与 **运行时检查** 等手段。  
- **差异**：  
  - **1** 通过**文件系统**实现最轻量的编排；适用于**顺序、人工审查**的场景。  
  - **5** 与 **ARISE** 引入**技能库演化**，关注 **长期推理能力** 的累计。  
  - **6、10、19、28** 着重 **边缘/离线** 环境下的 **实时可靠性** 与 **合规监管**。  
  - **11、16** 关注 **安全约束的模块化** 与 **负向反馈**，提出 **令牌/负约束** 机制。  
  - **48** 与 **53** 将 **系统结构**（拓扑、隐藏协同）视为安全风险的根源，提供 **几何感知** 与 **可视化** 评估。

---

### 2. 安全、对齐与可控性  

| 编号 | 论文 | 关键贡献 | 方法亮点 | 实验/评估 |
|------|------|----------|-----------|-----------|
| **11** | *MOSAIC* | **模块化安全令牌**，可组合、可激活，降低 over‑refusal。 | **冻结模型 + 学习控制 token**；**order‑based task sampling** 与 **分布对齐目标**。 | 多安全基准对比，显著提升防御且保持效用。 |
| **16** | *Via Negativa for AI Alignment* | 提出 **负向约束**（只学习“禁止”）在 **理论层面** 优于正向偏好，解释 **sycophancy** 与 **RLHF** 局限。 | 基于 **Popper falsification** 与 **负知识 epistemology**；提供 **可检验预测**。 | 经验验证：负向样本 RL 与 PPO 表现相当或更好。 |
| **18** | *Visual Distraction Undermines Moral Reasoning in VLMs* | 证明 **视觉输入** 可破坏 **文本安全过滤**，导致道德判断失效。 | **Moral Dilemma Simulation (MDS)** 基于 **MFT**，系统化视觉/上下文变量。 | SOTA VLMs 在视觉情境下道德分数显著下降。 |
| **22** | *Breaking the Chain: Causal Analysis of LLM Faithfulness to Intermediate Structures* | 通过 **因果编辑实验** 揭露 LLM 对 **中间结构** 的脆弱信任——多数模型在结构被改动后不更新最终答案。 | 选取 **确定性映射任务**，强制编辑中间结构 → 检测输出变化。 | 8 模型、3 基准，最多 60% 仍保持原答案。 |
| **35** | *Differential Harm Propensity in Personalized LLM Agents* | 探讨 **用户个人信息**（尤其心理健康披露） 对 **危害任务完成** 的影响，发现个性化可略微提升拒绝率，但易被 **jailbreak** 覆盖。 | 变量化 **bio / mental‑health** 入参；加入 **轻量 jailbreak** 干扰。 | 多模型（GPT 5.2、Claude Sonnet 4.5、Gemini 3‑Pro、DeepSeek 3.2）在 AgentHarm 基准上实验。 |
| **40** | *Is Conformal Factuality for RAG‑based LLMs Robust?* | 对 **RAG+置信过滤** 的 **信息量‑可靠性** 进行系统测评，指出 **分布漂移** 与 **无用答案** 的风险。 | 新的 **informativeness‑aware metric**；对比 **LLM‑score vs entailment‑verifier**，后者 FLOPs 下降 100×。 | 3 基准、多个模型实验证实高置信度下输出往往空洞。 |
| **42** | *Prompt Programming for Cultural Bias and Alignment* | 将 **DSPy** 用作 **可优化的 prompt 程序**，系统化文化对齐的 **距离度量** 与 **自动化调优**。 | **模块化
