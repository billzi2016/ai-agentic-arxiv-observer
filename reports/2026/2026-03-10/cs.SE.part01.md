# 2026-03-10 · cs.SE · Part 1/1

> 论文数：16 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑10 cs.SE 当日研究动态报告**  
（共 16 篇论文，全文基于摘要原文，未进行任何臆断或增补）

---

## 一、报告概览

本日 cs.SE（软件工程）板块的论文集中围绕 **大型语言模型 (LLM) 在软件工程全链路的渗透** 与 **传统软件工程过程的制度化、可持续化** 两大主题展开。  
- **LLM‑驱动的自动化**：从需求建模、代码生成、测试用例、工具包装到 AI 代理的端到端评估，出现了“生成‑评估‑闭环” 的完整流水线。  
- **质量保障与可解释性**：出现了 **Interaction Smells**、**CR‑Bench**、**RoadLogic**、**SpecOps** 等专门检测、度量或消除缺陷的框架，显示社区正从 “能否生成” 向 “生成的质量是否可接受” 转向。  
- **教育、社区与治理**：针对 **专业教育课程**、**会议参与公平性** 与 **开源生态的维护风险** 的研究，体现了对 **人‑机协同** 与 **长期可持续性** 的关注。  

下面按研究热点划分，对每一方向的共性、代表性工作以及各篇论文的独特贡献作详尽阐述，力求让非专业读者也能快速把握核心概念。

---

## 二、热点方向与代表性工作

### 1. LLM 在需求与模型工程中的生成与评估  
| 论文 | 关键贡献 | 方法亮点 | 评估对象/数据集 | 主要结论 |
|------|----------|----------|----------------|----------|
| **[2] Class Model Generation from Requirements using Large Language Models** | 首次系统评测多款前沿 LLM（GPT‑5、Claude Sonnet 4.0、Gemini 2.5 Flash Thinking、Llama‑3.1‑8B‑Instruct）在 **UML 类图** 自动生成上的表现。 | - **双层验证框架**：LLM‑as‑Judge（Grok、Mistral）+ 人类评审<br>- **链式思考 (Chain‑of‑Thought) 提示** 用于实体、属性、关联抽取<br>- 直接输出 **PlantUML** 代码 | 8 个异构需求数据集，覆盖多领域；质量维度包括**完整性、正确性、标准符合度、可理解性、术语对齐**五项 | LLM 能产出结构连贯、语义合理的类图，且与人类评审的判定高度一致，证明 LLM 既是 **建模助理** 也是 **评估仲裁者**。 |
| **[4] Can ChatGPT Generate Realistic Synthetic System Requirement Specifications?** | 探索 **ChatGPT** 在无真实需求文本情况下合成 **系统需求规格书 (SyRS)** 的可行性。 | - 系统化 Prompt 模式 + LLM‑驱动质量自评 + 迭代 Prompt 优化<br>- 跨模型检查 + 专家问卷评估 (87 份) | 300 条合成需求，覆盖 10 个行业 | 62 % 专家认为合成需求“真实”，但仍出现**矛盾和缺失**，说明 LLM 的自评仍不足以取代人工审校。 |
| **[10] An Empirical Study of Interaction Smells in Multi‑Turn Human‑LLM Collaborative Code Generation** | 首次定义并量化 **Interaction Smells**（交互异味）——在多轮对话式代码生成中出现的细粒度质量问题。 | - 从 **WildChat** 与 **LMSYS‑Chat‑1M** 真实交互日志抽取样本<br>- **卡片分类法** 建立 3 大类 9 小类异味体系<br>- 对 6 款主流 LLM（GPT‑4o、DeepSeek‑Chat、Gemini 2.5、Qwen2.5‑32B/72B、Qwen3‑235B‑a22b）进行分布统计 | 约 2 万轮交互 | 大模型仍普遍出现 **意图质量、历史指令遵循、历史响应违背** 等异味；提出的 **Invariant‑aware Constraint Evolution (InCE)** 框架在 **WildBench** 上显著提升任务成功率并抑制异味。 |

**共性与趋势**  
- **生成‑评估闭环**：从需求到模型再到代码，LLM 既是“作者”，也是“审稿人”。  
- **质量维度细化**：不再满足单一的功能正确性，开始关注 **一致性、标准符合、上下文保持** 等细节。  
- **元学习与自检技术**：使用 **LLM‑as‑Judge**、**RAG（检索增强生成）**、**InCE** 等手段在生成时降低“幻觉”。  
- **实际应用前景**：虽然生成结果已有可用度，但 **专家审查仍是必不可少的把关环节**，尤其在安全关键领域。

---

### 2. LLM‑驱动的自动化测试、质量保障与真实环境评估  

| 论文 | 关键贡献 | 方法亮点 | 实验对象 | 结果要点 |
|------|----------|----------|----------|----------|
| **[5] Declarative Scenario‑based Testing with RoadLogic** | 首个 **开源** 框架把 **ASAM OpenSCENARIO DSL (OS2)** 的声明式场景转化为可执行仿真。 | - 使用 **Answer Set Programming** 生成满足约束的抽象规划<br>- **运动规划** 将抽象计划转为实际轨迹<br>- **Specification‑based 监控** 验证执行正确性 | 在 **CommonRoad** 环境中实例化 OS2 场景 | 数分钟即可生成**符合规范的**仿真，展示了声明式测试的系统化实现路径。 |
| **[8] EmbC‑Test: How to Speed Up Embedded Software Testing Using LLMs and RAG** | 将 **检索增强生成 (RAG)** 与 LLM 结合，实现 **嵌入式 C 代码** 的自动化单元测试生成。 | - 将项目特有文档、代码等作为检索库，降低 LLM 幻觉<br>- 自动生成 **syntactically correct** 测试，运行时通过率 85 % | 工业级嵌入式项目（C 语言） | 与手工编写相比 **节约约 66 %** 测试时间，模型每小时可产出约 **270 条** 测试用例。 |
| **[13] SpecOps: A Fully Automated AI Agent Testing Framework in Real‑World GUI Environments** | 第一次提供 **全自动、端到端** 的 LLM‑agent GUI 测试框架。 | - 四阶段 **专职 LLM 代理**：用例生成 → 环境准备 → 执行 → 验证<br>- 支持 **CLI、Web、浏览器插件** 三类真实代理<br>- 成本 < 0.73 USD，时长 < 8 分钟/测试 | 5 种真实世界 AI 代理 | 检测出 **164 处真实 bug**，F1 = 0.89，显著优于 AutoGPT 与手工脚本。 |
| **[15] CR‑Bench: Evaluating the Real‑World Utility of AI Code Review Agents** | 为 **代码审查 Agent** 量身定制 **细粒度基准 (CR‑Bench)** 与 **评估流水线 (CR‑Evaluator)。** | - 细化评价指标：**误报率、漏报率、问题定位成本** 等<br>- 对 **单轮** 与 **Reflexion‑based** 两类 Agent 进行对比 | 两款前沿模型（未指明具体名称） | 代码审查 Agent 常出现 **低信噪比**（大量误报），提示需在 **发现问题 vs. 产生噪声** 之间寻找平衡。 |

**共性与趋势**  
- **声明式与检索增强**：RoadLogic 使用 **Answer Set Programming**，EmbC‑Test 通过检索库降低幻觉，均体现“**先声明/检索，再生成**”的设计思路。  
- **真实环境落地**：SpecOps 与 CR‑Bench 把评估目标从“合成数据”迁移到 **实际 GUI、真实代码库**，表明 LLM 评估正走向 **工业级可靠性**。  
- **成本与效率**：所有方案均显著降低人工成本（如 4.4 倍、66 % 时间、省钱），暗示 **LLM + 自动化** 组合将在未来成为测试主流。  

---

### 3. 工具化、平台化与 Agentic 工作流  

| 论文 | 关键贡献 | 方法亮点 | 规模/场景 | 主要发现 |
|------|----------|----------|-----------|----------|
| **[3] ToolRosella: Translating Code Repositories into Standardized Tools for Scientific Agents** | 自动把 **开源科研代码库** 转化为 **统一的可调用工具**，解决 LLM‑agent 调用范围受限的问题。 | - 自动化 **仓库分析 → 接口构造 → 执行测试 → 迭代修复** 流程<br>- 采用 **迭代修复** 降低转化失败率 | 122 GitHub 仓库（35 子学科、6 大领域），转化成功率 61.5 %，速度比人工快 4.4 倍 | 最终得到 **1,580** 可调用工具，任务成功率 84 %，在缺乏现成工具的情境下显著提升 Agent 性能。 |
| **[11] DUCTILE: Agentic LLM Orchestration of Engineering Analysis in Product Development Practice** | 提出 **DUCTILE** 框架，实现 **LLM 代理** 与传统 **工程分析工具** 的 **“适配‑监督”** 协作。 | - LLM 负责 **自适应编排**（解释文档、检查输入、选择路径）<br>- 通过 **工程师监督** 完成最终判断<br>- 与 **确定性工具**（如结构分析软件）解耦 | 航空制造业结构分析任务，10 次独立运行均满足专家标准 | 证明 **Agent + 确定性工具** 的混合模式能够处理输入格式、单位、命名等异常，且保留了 **可审计、合规** 的优势。 |
| **[14] Context Before Code: An Experience Report on Vibe Coding in Practice** | 基于 **对话式代码生成**（“vibe coding”）的真实生产实践报告。 | - 强调 **上下文提示 + 明确架构约束**（项目隔离、记忆、访问控制）<br>- 通过 **检索增强生成 (RAG)** 提供引用式答案 | 两个内部平台：多项目 **agent learning** 平台、学术 **RAG** 系统 | 生成代码加速了脚手架搭建，但 **细粒度约束**（多租户、资源策略）仍需人工审查，形成 **“约束‑审计”** 的新工作流。 |
| **[9] Preparing Students for AI‑Driven Agile Development: A Project‑Based AI Engineering Curriculum** | 设计并实证 **AI‑驱动敏捷开发** 的项目式课程。 | - 将 **需求澄清、backlog、架构、编码、测试、文档** 全流程嵌入 AI 工具<br>- 采用 **混合定性‑定量** 评估 | 2 学期、7 个两周 Sprint、跨学科学生团队 | 学生在 AI 辅助下完成真实产品，表现出 **工具使用熟练度** 与 **人机责任感**，但教学需要 **快速迭代的课程设计** 与 **口头验证**。 |
| **[6] Experience Report on the Adaptable Integration of Requirements Engineering Courses into Curricula for Professionals** | 报告 **面向在职专业人士** 的需求工程课程整合经验。 | - 提出 **课程内容映射** 的系统化方法<br>- 强调 **模块化、动态** 课程结构 | 三套面向专业人士的 SEE（软件工程教育）课程 | 给出 **基本原则** 与 **可复用的映射框架**，为企业内训或继续教育提供实践参考。 |

**共性与趋势**  
- **从单一工具到生态系统**：ToolRosella、DUCTILE、SpecOps、RoadLogic 等均尝试 **“统一接口 + 自动化编排”**，目标是让 LLM 能在 **异构工具链** 中自由切换。  
- **人‑机协同的职责划分**：DUCTILE、Vibe Coding、AI‑Agile 课程都强调 **LLM 负责快速编排/生成，人工负责审计/约束**，形成“**代理‑监督**”的工作模式。  
- **可复用、可扩展的教学/培训框架**：针对职业教育的课程模块化方案（[6]）与 AI‑Agile 项目式教学（[9]）展示了 **教育体系正在适应 AI 工具的快速迭代**。  

---

### 4. 软件维护、技术债务与合规治理  

| 论文 | 核心贡献 | 方法/模型 | 实验规模 | 关键发现 |
|------|----------|----------|----------|----------|
| **[12] MALTA: Maintenance‑Aware Technical Lag, Estimation to Address Software Abandonment** | 提出 **MALTA** 框架，将 **维护活跃度** 纳入技术滞后评估，弥补传统 **Version Lag** 的盲点。 | - 三维度评分：**Development Activity Score (DAS)**、**Maintainer Responsiveness Score (MRS)**、**Repository Metadata Viability Score (RMVS)**<br>- 基于 **Debian 包 + GitHub 上游** 数据进行机器学习分类 | 11 047 个 Debian 包，1.7 M 次提交，4.2 M 次 PR | AUC = 0.783；有 **62.2 %** 原本被划为 “低风险” 的包被重新标记为 “高风险”，说明 **维护信息是判别遗弃的关键信号**。 |
| **[7] Towards Viewpoint‑centric Artifact‑based Regulatory Requirements Engineering for Compliance by Design** | 通过 **Artefact Model for Regulatory Requirements Engineering (AM4RRE)**，将 **法规合规** 融入软件需求全过程。 | - 观点（viewpoint）驱动的 **制品模型**，强调 **法律、跨职能沟通、一致性**<br>- 采用 **博士研究的中期成果** 进行概念化与初步验证 | 尚属概念性工作，尚未大规模实验 | 报告指出 **法规需求** 与普通需求的 **组织层面差异**，并呼吁业界提供 **实证数据** 来检验 AM4RRE 的落地可行性。 |
| **[1] The Future of Software Engineering Conferences: A New Zealand Perspective** | 分析 **地理隔离** 对 SE 学术会议参与的阻碍，并提出 **混合参与、成本敏感场地、治理改革** 等对策。 | - 通过调查与案例剖析识别 **高旅行成本、学术日历不匹配、代表性不足** 等三大障碍 | 以 **新西兰** 为聚焦点的调研 | 提出实现 **全球公平参与** 的具体建议，兼具 **政策层面** 与 **组织层面** 的可操作性。 |

**共性与趋势**  
- **从技术指标到组织/治理维度**：MALTA 把维护活跃度量化，AM4RRE 引入 **观点/法规视角**，显示学
