# 2026-04-01 · cs.SE · Part 1/1

> 论文数：25 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑04‑01 cs.SE 研究动态报告  

**信息来源**：本日报告基于当日 25 篇已录入 arXiv 的论文标题与摘要，所有阐述均严格忠实原文，未进行任何推断或杜撰。  

---

## 一、当日热点研究方向概览  

| 方向 | 代表性议题 | 关键技术/模型 | 主要实验对象/数据集 |
|------|-----------|--------------|-------------------|
| **LLM‑驱动的软件工程** | 代码生成、工具库演化、智能体训练、代码审计、缺陷预测、隐私提前识别 | Chat‑type LLM、GPT‑系、Claude、Gemini、Deep SHAP、CMA‑ES、RAG、检索增强生成、知识图谱、迭代反馈 | 99 任务的工具进化基准、11 579 IDE 会话、24 款 Android 应用、662 份智能合约、5 000 条以太坊合约、9 + 8 + 36 个 REST API、443 个 Jupyter Notebook、110 k PR 数据等 |
| **安全与可靠性** | 智能合约漏洞检测与自动修复、REST API 安全模糊、后门/对抗/公平性修复、代码泄露检测、容器化可重复实验 | LLM+静态分析、检索-增强生成、知识图谱、CMA‑ES、DERivative‑Free Optimisation、SERSEM、容器化流水线 | Smart contract（Ethereum）库、REST API（EvoMaster、WFD）、StarCoder2‑3B/7B、Jupyter Notebook |
| **软件质量评估/治理** | LLM 生成工具库质量、静态分析一致性、代码质量与维护性、研发流水线迁移、CI/CD 现代化、实验可重复性 | EvolveTool‑Bench、Tool Quality Score、Call‑graph语义一致性研究、容器化自动化、COBOL CI/CD 容器化 | 99 任务、四大 Java 静态分析框架、COBOL 项目、Jupyter Notebook |
| **开发者行为与教育** | IDE 中 AI 助手使用实证、AI 助手对开源贡献影响、基于热点的经验教学 | Conversation‑driven 编程 (Cursor / Copilot)、长期 PR 行为分析、AI 助手课堂实验 | 11 579 IDE 会话、≈110 k PR、单学期学生实验 |
| **方法论与评估改进** | 多‑LLM 修订流水线拆解、训练轨迹质量（STITCH）、实验可解释性、评估可复现性指导 | 4+1 视图模型、Thought‑Action‑Result (TAR) 轨迹、层次化补丁生成、抽象图（hyper‑co‑change） | SWE‑bench、Multi‑SWE‑bench、HarmonyOS (ArkTS)、Apache 项目缺陷预测、GitHub 大规模 PR 集合 |

> **总体趋势**：LLM 已不再仅是“代码生成器”，而成为完整软件工程工作流的“第一类公民”。研究正从单一任务完成率转向 **库健康、工具演化、系统安全、研发流程治理** 等多维度质量度量；与此同时，大规模真实数据的**行为分析**与**可重复实验平台**也在快速完善，为后续理论模型提供了坚实的实证基线。

---

## 二、LLM 在软件工程中的多维应用  

### 2.1 代码生成与工具库进化  

| 论文 | 核心贡献 | 方法亮点 | 实验与发现 |
|------|----------|----------|------------|
| **EvolveTool‑Bench**（[1]） | 首次把 **LLM 生成的工具库** 看作独立软件制品，提出库层面质量度量（reuse、redundancy、composition success、regression stability、safety）以及每个工具的 **Tool Quality Score**（correctness、robustness、generality、code quality）。 | 将工具演化的 **code‑level** 与 **strategy‑level** 两种路径（ARISE、EvoSkill、one‑shot）进行横向对比；提供面向 99 项真实任务、两种模型的 **head‑to‑head** 测试平台。 | 在 **任务完成率相近（63‑68%）** 的情况下，库健康差距最高达 **18%**，证明仅靠完成率无法捕获潜在的安全/维护风险。 |
| **Programming by Chat**（[3]） | 首次在真实 IDE 环境中对 **AI 助手** 的对话式编程行为进行大规模行为学分析，涵盖 74 998 条开发者消息、11 579 场对话、1 300 个仓库。 | 采用 **进步式规格化**（progressive specification）概念，分析开发者如何在对话中不断细化任务；提出 **“外部化计划 → 持久化工件 → AI 自主性约束”** 的三大协作模式。 | 发现：① 开发者倾向于 **迭代细化** 而非一次性完整指令；② **诊断‑理解‑验证** 工作大量迁移至 AI；③ 开发者通过 **上下文注入** 与 **行为约束** 主动管控 AI 自主性。 |
| **STITCH**（[9]） | 提出 **Less‑Is‑More** 训练框架，用少量高质量轨迹（≤ 1 k）取代大规模噪声轨迹，实现 **代码/Agent** 能力显著提升。 | **Sliding‑memory Trajectory Inference and Task Chunking Heuristic**：先过滤噪声，再保留关键决策 token，形成 **coarse‑to‑fine** 训练信号。 | 在 **SWE‑bench Verified**、**Multi‑SWE‑bench**（Java）和 **HarmonyOS（ArkTS）** 上，分别实现 **63.16%**、**43.75%**、**61.31%** 的相对提升，验证少量高质量轨迹的有效性。 |
| **Revision or Re‑Solving?**（[14]） | 系统性拆解 **多‑LLM 修订流水线** 的收益来源，区分 **re‑solving、scaffold、content** 三类增益。 | 通过 **四种匹配实验**（强/弱模型、草稿质量、信息类型）实现细粒度因果分析。 | 在 **MCQ** 任务中，收益主要来自 **强模型直接求解**；在 **代码生成** 任务中，草稿的 **结构 scaffolding** 对提升至关重要。 |

> **解读**：从 **工具库质量评估 → 对话式编程行为 → 训练数据质量**，研究正形成一条从 “**生成** → **演化** → **评估**” 的完整链路。工具库健康度量为后续 **安全审计** 与 **CI/CD** 提供了量化依据，行为分析则帮助设计更符合开发者工作流的交互模型。

### 2.2 智能合约安全与自动修复  

| 论文 | 贡献 | 技术要点 | 实验结果 |
|------|------|----------|----------|
| **LibScan**（[5]） | 首创 **LLM + 规则** 双重分析框架，定位 **8 类库误用**（misuse）并通过 **迭代自校正** 提升检测可靠性。 | 将 **LLM 语义推理** 与 **静态规则** 融合，构建 **结构化知识库**（来源于大规模误用案例）。 | 在 662 份真实智能合约上，检测准确率 **85.15%**，比现有工具高 **≥ 16%**。 |
| **SCPatcher**（[6]） | 通过 **检索增强生成 + 知识图谱** 实现 **智能合约自动修补**。 | 构建 5 000 份已验证合约的 **函数层级关系图**，用于 **knowledge‑guided generation**，再使用 **Chain‑of‑Thought** 推理细化修补。 | 综合修补率 **81.5%**，编译通过率 **91.0%**，显著优于传统基于 LLM 的直接生成。 |
| **Enhancing REST API Fuzzing**（[7]） | 在现有 REST API 模糊测试工具 **EvoMaster** 中加入 **访问策略违规检测** 与 **SQL 注入 / XSS** 语义检测的自动 oracle。 | 自动生成可执行的安全测试用例（Java、Kotlin、Python、JS），在 fuzz 完成后进行 **安全测试阶段**。 | 在 52 个 API（包括 9 人工、8 人为漏洞、36 WFD）上，成功发现多种安全缺陷，验证了 oracle 的通用性与实用性。 |
| **Fuzzing with Agents?**（[23]） | 探索 **AI 代码代理** 自动合成 **target‑specific 输入生成器**（Gentoo），并评估是否可省去传统的 coverage‑guided mutation。 | LLM 代理获取目标源码与终端，迭代产生生成器；可选 **predicate‑level coverage** 反馈。 | 在 7 个真实 Java 库上，agent‑生成器在 4/7 基准实现 **显著更高的分支覆盖**；对人写生成器，coverage 与 mutation仍是关键，而对 agent 生成器则 **非显著**。 |

> **解读**：围绕 **智能合约** 与 **REST API** 的 **检测 → 自动修复 → 生成器** 三层链路正逐步成熟。**LLM + 知识图谱** 的结合提升了修补的精准度；而 **AI 代理生成特化测试生成器** 则有望在未来取代传统的模糊测试循环，降低人工编写成本。

### 2.3 软件质量评估、缺陷预测与可靠性  

| 论文 | 贡献 | 方法 | 实验 |
|------|------|------|------|
| **Detecting Call Graph Unsoundness**（[11]） | 揭示四大 Java 静态分析框架（Soot、SootUp、WALA、Doop）在 **call‑graph** 语义一致性上的系统性缺陷。 | 通过 **精度偏序**（precision partial orders）比较不同 **算法** 与 **配置** 的增益/破坏，发现 **lambda、reflection、native** 等特性导致精度失效。 | 验证了 **算法精度** 与 **配置交互** 能产生 **协同失效**；跨框架对比表明不存在统一的 **ground truth**。 |
| **Leveraging Commit Size Context**（[17]） | 将 **提交规模** 融入缺陷预测，以 **100 维向量化** 的 “commit‑size aware process metrics” 替代传统标量。 | 使用 **hyper‑co‑change 图** 表示提交中的多文件关联，计算 **向量中心性** 捕捉规模感知的节点重要性。 | 在 9 个 Apache 项目上，使用 5 种常见分类器，预测性能持续提升，且统计显著。 |
| **Reliability of LLMs for Design Synthesis**（[10]） | 探讨 LLM 在 **UML 类图** 设计合成中的方差、prompt 敏感性与 **preference‑based few‑shot** 对齐策略。 | 设计三套 **prompting**（标准、规则注入、偏好注入）并在 **2×3×10×3×3** 的实验矩阵上评估 3 种 LLM（ChatGPT‑4o‑mini、Claude‑3.5、Gemini‑2.5）。 | 偏好注入提升 **设计意图符合度**，但仍存在 **非决定性**；模型本身的行为差异是可靠性瓶颈。 |
| **Controlling the Reproducibility Gap**（[15]） | 提供面向 **学术 Jupyter Notebook** 的自动化 **容器化** 与 **执行评估** 流水线。 | 自动推断依赖、生成容器镜像、隔离执行并对结果进行四类分层评估（依赖解决、逻辑错误、漂移、回归）。 | 在 443 份 Notebook 中，容器化解决 **66.7%** 依赖错误，但仍有 **53.7%** 表现出低输出保真度（运行错误或随机性），凸显 “容器化 → 可重复性” 仍需进一步方法创新。 |
| **Portable and Secure CI/CD for COBOL**（[13]） | 报告传统 **COBOL** CI/CD（基于 Jenkins + Groovy）迁移至 **OCI‑compliant 容器化** 的工业案例。 | 将平台特定脚本抽象为 **容器镜像**，统一依赖并提供 *抽象层* ；通过预构建镜像提升构建效率。 | 迁移后 **运行时间降低 82%**，显著降低技术债务并提升安全合规性。 |

> **解读**：当前研究正从 **工具层面**（call‑graph、缺陷预测）转向 **流程层面**（CI/CD、容器化），并把 **LLM** 融入 **设计合成** 与 **质量评估**。对 **规模感知**（commit size）以及 **多维度质量度量** 的关注，为后续 **自动化治理** 与 **可解释性** 打下基础。

### 2.4 开发者行为、AI 助手与教育实验  

| 论文 | 主要发现 | 研究方法 | 影响 |
|------|----------|----------|------|
| **Programming by Chat**（[3]） | AI 助手正在把 **诊断、理解、验证** 等认知工作外包给模型；开发者通过 **持续的计划外部化** 与 **上下文注入** 主动管理 AI。 | 大规模自然语言对话日志分析（74 998 条消息）。 | 为 IDE 级 AI 助手的交互设计提供实证依据（如更细粒度的上下文控制、计划持久化）。 |
| **Investigating Autonomous Agent Contributions**（[12]） | 收集约 **110 k** PR，分析 5 种主流编码代理（Codex、Claude、Copilot、Jules、Devin）的 **合并频率、文件类型、评审交互**；发现 **Agent 贡献随时间增长**，但 **代码 churn** 较人类更高。 | 构建长期追踪数据集，统计 merge、review、issue 关联度；估算 **survival / churn** 率。 | 揭示 AI 代码生成在 **长期维护** 阶段的潜在风险，提示后续需要 **维护型评估** 与 **质量控制**。 |
| **Harnessing Hype to Teach Empirical Thinking**（[16]） | 使用 AI 编码助理的“热点”提升学生对 **经验研究方法** 的兴趣与批判性思考。 | 一学期教学实验（课堂观察 + 调查），让学生围绕 AI 助手进行小规模 **经验性实验**。 | 为 SE 教育提供“**热点‑驱动**”的教学模式，证明技术潮流可作为 **经验研究** 的切入口。 |
| **Reproducible, Explainable, and Effective Evaluations of Agentic AI**（[22]） | 对 18 篇近三年 Agentic AI 在 SE 领域的评估做系统性梳理，指出 **TAR 轨迹** 公开不足导致复现困难。 | 文献计量 + 评估方法对比，提出 **公开 Thought‑Action‑Result** 数据的指南。 | 为 **Agentic AI 评估标准化** 打下框架，强调 **可解释性** 与 **可复现性** 必须透明化。 |

> **解读**：AI 助手已经从 **单次代码建议** 演进为 **协同编程伙伴**，其对开发者工作流、开
