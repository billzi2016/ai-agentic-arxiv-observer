# 2025-07-16 · cs.SE · Part 1/1

> 论文数：16 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑07‑16   软件工程（cs.SE）研究动态报告**  
*信息来源：当日 arXiv 文章标题 & 摘要（共 16 篇）*  

---

## 一、整体概览  

本日的 cs.SE 版块呈现出 **四大热点方向**：

| 热点方向 | 关键痛点 | 主要创新手段 | 代表性论文（对应编号） |
|---|---|---|---|
| **LLM‑驱动的软件测试与安全** | 传统测试往往只能覆盖常规边界，难以发现极端或隐蔽缺陷。 | ① **极端测试**（利用 LLM 生成违背约束的输入）<br>② **多反馈模糊测试**（LLM 生成种子 + 进化式变异 + 运行时覆盖反馈）<br>③ **智能合约与量子电路的专用微调** | 1、3、11 |
| **AI 辅助的代码生成、评估与优化** | 代码生成模型在跨语言、库版本兼容性、性能提升等真实工程场景仍表现不足。 | ① **版本‑条件化基准**（GitChameleon 2.0）<br>② **性能优化基准**（SWE‑Perf）<br>③ **检索‑生成一体化的注释系统**（RAGSum）<br>④ **基于 Transformer 的重构推荐**（ROSE） | 6、7、8、9、10 |
| **软件工程可视化、过程挖掘与决策支持** | 过程合规检查缺乏统一的任务视角；定价、可用性等业务决策工具仍偏手工。 | ① **任务分类学**（为可视化提供结构化任务框架）<br>② **LLM‑驱动的 SaaS 智能定价抽取**（AI4Pricing2Yaml）<br>③ **基于语言决策的 A/B 可用性评估系统** | 2、4、5 |
| **系统模型、项目评估及底层工具行为研究** | 智能电网信息模型缺少统一的早期评估方法；传统项目成功度量忽视多维度模糊性；Git 核心算法行为未知。 | ① **三阶段模型评估方法**（智能电网信息/数据模型）<br>② **模糊逻辑项目成功度量**<br>③ **Git Diff & Merge 行为深度剖析** | 12、13、16 |

> **非专业读者小科普**  
> - **LLM**（大语言模型）是能够理解并生成自然语言或代码的深度学习模型。本文中常见的 LLM 如 *CodeT5、CodeBERT、Qwen2.5‑Coder* 等，已被用于“读懂代码”“生成测试用例”“推荐重构”等任务。  
> - **模糊测试（Fuzzing）**：向程序喂入大量随机或变异的输入，以触发异常或安全漏洞。  
> - **过程挖掘（Process Mining）**：从系统日志中抽取实际业务流程，并与理论模型对比，以检查是否合规。  
> - **智能合约**是区块链上自动执行的代码，安全缺陷往往导致巨额资产损失。

---

## 二、热点方向详解 & 代表性工作

### 1. LLM‑驱动的软件测试与安全

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/验证 |
|---|---|---|---|---|
| **[1]** | *Extremal Testing for Network Software using LLMs* | 首次系统化**极端测试**思路：让 LLM 先给出输入约束（如 DNS 名称长度），再生成违背这些约束的极端输入。 | 两阶段交互式 Prompt：① 生成约束；② 生成违约测试用例。演示在 **HTTP、BGP、DNS** 实现中发现新 bug；进一步可生成过滤代码并向 **Shortest‑Path** 等中心化算法扩展。提出使用 **agentic AI** 实现全自动闭环。 | 手动实验验证了 3 项网络协议实现均出现未被现有测试覆盖的缺陷。 |
| **[3]** | *LLAMA: Multi‑Feedback Smart Contract Fuzzing Framework with LLM‑Guided Seed Generation* | 将 **LLM 生成的种子** 与 **进化式变异**、**符号执行** 结合，形成完整的 **多反馈模糊测试框架**。 | - **层次化 Prompt**：先让 LLM 产出语义合法的初始种子；<br>- **轻量预模糊阶段**筛选高潜力输入；<br>- **多反馈优化**：同时利用运行时覆盖、依赖图等信息调节种子生成、选择与变异调度；<br>- **自适应变异概率** + **符号执行** 抽离卡点。 | 在 148 条已知漏洞中检测出 132 条（覆盖率 91% 指令、90% 分支），显著超越现有最先进的智能合约模糊器。 |
| **[11]** | *QSpark: Towards Reliable Qiskit Code Generation* | 针对 **量子电路（Qiskit）** 编程的 LLM 错误率问题，提供 **专注微调 + RL 优化** 的解决方案。 | - 使用 **GRPO（Group Relative Policy Optimization）** 与 **ORPO（Odds‑Ratio Preference Optimization）** 两种强化学习目标，对 **Qwen2.5‑Coder‑32B** 进行细粒度微调；<br>- 采用 **人工标注的合成数据集**（含错误类型、纠正建议）。 | 在 **Qiskit HumanEval** 上 ORPO 达 **Pass@1 56.29%**（比 Granite‑8B‑QK 提升约 10%），在通用 **HumanEval** 上两者也均超过 63%。仍未能解决高级任务，指明后续改进方向。 |

**趋势解读**  
- LLM 已由“代码生成”跨向“**约束推理**”与**自动化测试用例**的生成。  
- 多反馈闭环（覆盖、依赖、变异）成为提升模糊测试效率的关键手段。  
- 量子编程等新兴技术领域也开始受益于 LLM 微调，表明 **AI‑assisted 开发** 正向更专业的子领域渗透。

---

### 2. AI 辅助的代码生成、评估与优化

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/验证 |
|---|---|---|---|---|
| **[6]** | *MERA Code: A Unified Framework for Evaluating Code Generation Across Tasks* | 首个针对 **俄语代码生成** 的系统化评测框架，补足了非英文语言评估的空白。 | - 11 项任务覆盖 8 种编程语言；<br>- 明确 **实用编码技能**（如 类型推断、API 调用、错误处理）分类；<br>- 开源代码库 + 统一评分体系 + Leaderboard。 | 对公开 LLM 与商业 API 进行基准测试，揭示在 **非英语言** 场景下的显著性能差距。 |
| **[7]** | *GitChameleon 2.0: Evaluating AI Code Generation Against Python Library Version Incompatibilities* | 引入 **库版本条件化** 的执行基准，首次让模型必须在指定的依赖版本下生成可运行代码。 | - 328 条任务，每题附 **特定库版本** 与 **可执行单元测试**；<br>- 对 **LLM、代码助手、RAG 系统** 进行统一评测。 | 主流企业模型的成功率仅 **48‑51%**，凸显 “库演进” 带来的实际困难。 |
| **[8]** | *SWE‑Perf: Can Language Models Optimize Code Performance on Real‑World Repositories?* | 第一次系统化评估 LLM 在 **真实仓库层面** 的代码性能优化能力。 | - 140 条实例来源于公开的性能提升 Pull Request；<br>- 包含 **完整代码库、目标函数、性能测评、专家补丁、可运行环境**；<br>- 对比 **Agentless** 与 **OpenHands** 两类方法。 | 现有 LLM 在性能提升上远低于专家水平，暴露出 **“性能优化”** 仍是未被充分攻克的难点。 |
| **[9]** | *When Retriever Meets Generator: A Joint Model for Code Comment Generation* | 将检索（Retrieval）与生成（Generation）紧密耦合，提出 **RAGSum** 框架提升代码注释质量。 | - 基于 **CodeT5** 的单模型实现；<br>- **对比预训练** 让代码向量更适合最近邻搜索；<br>- **复合损失** 同时优化检索准确度与生成误差；<br>- **自我细化循环** 进一步润色输出。 | 在 Java、Python、C 三语种基准上，BLEU、METEOR、ROUGE‑L 均显著超过三大基准。 |
| **[10]** | *ROSE: Transformer‑Based Refactoring Recommendation for Architectural Smells* | 将 **架构层面的“味道”**（如 God Class）转化为 **可执行的重构建议**，填补检测 → 修复的空缺。 | - 使用 **CodeBERT** 与 **CodeT5** 两个预训练模型；<br>- 将任务建模为 **三类分类**（对应三类常见重构方案）；<br>- 在 **2M+** 重构实例（11,149 项 Java 项目）上微调。 | CodeT5 获 **96.9%** 准确率、**95.2%** F1，显著领先于 CodeBERT 与传统方法。 |
| **[14]** | *Single Conversation Methodology: A Human‑Centered Protocol for AI‑Assisted Software Development* | 提出 **单会话开发方法论（SCM）**：在一次长上下文对话中完成需求、设计、实现全流程，强调**开发者主动性**与**可追溯性**。 | - 明确四大原则：认知清晰、可追踪、模块化、文档化；<br>- 给出具体阶段与最佳实践；<br>- 对比传统“碎片化”使用 LLM 的弊端。 | 论文为概念性工作，未提供实验数据，但为 **AI‑augmented 开发流程规范化** 提供了理论框架。 |

**趋势解读**  
- **评测基准细分化**：从语言多样性（MERA‑Code）到库版本兼容（GitChameleon 2.0）再到性能优化（SWE‑Perf），评估的粒度正向真实工程需求靠拢。  
- **检索‑生成一体化** 逐步取代单纯的生成模型，RAGSum 展示了通过“先找相似代码再生成注释”可显著提升质量。  
- **Transformer 在修复建议**（ROSE）上表现已接近专家水平，预示未来的 **自动化重构工具** 将从“检测”延伸到“推荐”。  
- **开发流程制度化**（SCM）表明业界已意识到 **LLM 交互成本** 与 **可维护性** 的重要性，未来可能出现更多以“对话”为核心的 IDE 插件。

---

### 3. 软件工程可视化、过程挖掘与业务决策支持

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/验证 |
|---|---|---|---|---|
| **[2]** | *A Task Taxonomy for Conformance Checking* | 为 **过程合规检查** 提炼出系统化的 **任务分类学**，帮助研究者定位可视化的“分析目标”。 | - 从 **目标、方法、约束类型、数据特征、数据目标、数据基数** 六维度定义任务；<br>- 将 **过程挖掘** 与 **可视分析** 融合，促进跨学科合作。 | 该论文主要为概念框架，没有实验；提供了后续可视化工具评估的理论基础。 |
| **[4]** | *From Static to Intelligent: Evolving SaaS Pricing with LLMs* | 首次利用 LLM **自动化提取 SaaS 网页定价**，生成 **机器可读的 iPricing**（YAML）模型。 | - 基于 **网页抓取 + LLM 信息抽取** 的两阶段管线（Info Extractor + 转换器）；<br>- 解决 HTML → 结构化定价模型的转换瓶颈。 | 在 30 家商业 SaaS（150+ 价目）上 **100%** 提取成功；但仍出现 **幻觉（hallucination）**、复杂结构与动态内容的挑战。 |
| **[5]** | *An Online A/B Testing Decision Support System for Web Usability Assessment Based on a Linguistic Decision‑making Methodology* | 将 **语言决策** 与 **A/B 测试** 结合，用于 **Web 可用性** 评估的决策支持系统。 | - 引入 **Design Thinking** 与 **语言决策理论**，通过角色扮演与 **System Usability Scale (SUS)** 收集数据；<br>- 在线系统可实时对比两套 UI 设计的可用性。 | 在墨西哥瓜达拉哈拉大学的 **Moodle** 平台上进行案例研究，验证了方法的可行性。 |

**趋势解读**  
- **过程合规与可视化** 正在从“工具即服务”转向 **任务导向的分类**，为后续可视化评估提供统一语言。  
- **LLM 在业务数据抽取**（如 SaaS 定价）显示出高效的结构化转化能力，但 **幻觉风险** 仍需通过后处理或人机校验来抑制。  
- **语言决策** 与 **A/B 测试** 的结合展示了 **跨学科方法**（人机交互、决策科学）在提升 Web 可用性评估中的潜力。

---

### 4. 系统模型评估、项目成功度量与底层工具行为研究

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/验证 |
|---|---|---|---|---|
| **[12]** | *Enhancing Smart Grid Information Exchanges: A Three‑Phase Method for Evaluating Information and Data Models during their Development Process* | 提出 **三阶段评估框架**，将 **显式质量特征审查** 与 **隐式系统级兼容性测试** 同时用于智能电网信息/数据模型的早期验证。 | - 结合 **设计科学研究** 方法论；<br>- 可适配信息模型与数据模型的不同设计阶段；<br>- 引入一套 **质量特征清单**（完整性、一致性、可扩展性等）。 | 论文主要提供方法论，未给出大规模实证；但对智能电网模型研发提供了可操作的评估指南。 |
| **[13]** | *A Fuzzy Approach to Project Success: Measuring What Matters* | 将 **模糊逻辑** 引入项目成功度量，构建层级 **Type‑1 Mamdani 模糊系统**，重点突出对终端用户的持续正面影响。 | - 对传统 Likert 量表的 **上下文敏感性** 与 **多维度特性** 进行模糊化；<br>- 通过规则库降低对二手指标（如内部满意度）的依赖。 | 论文为概念模型，计划后续进行 **实证验证**；为项目管理领域提供了 **更灵活的成功度量框架**。 |
| **[16]** | *Analyzing and Evaluating the Behavior of Git Diff and Merge* | 深入剖析 **Git** 的核心算法（diff、merge）在极端场景下的异常行为，提供了理论与实证两方面的洞见。 | - 发现 **Histogram Diff** 在单行改动时可能导致全文件标记为改动的
