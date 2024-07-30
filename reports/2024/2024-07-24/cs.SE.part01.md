# 2024-07-24 · cs.SE · Part 1/1

> 论文数：12 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑07‑24 cs.SE 每日研究动态报告  

**本文基于当日 12 篇论文的标题与摘要撰写，严格遵守原文信息，未进行任何推断或添删。为帮助非专业读者理解，报告在每个技术点后提供简要科普解释。**  

---  

## 一、热点研究方向概览  

| 方向 | 主要研究议题 | 代表性工作（论文编号） |
|------|--------------|------------------------|
| **1️⃣ LLM 与大模型在软件工程中的深度融合** | • 代码执行与调试  <br>• 业务流程/工作流异常检测  <br>• 专业工具链的自动化调度  <br>• 跨语言/跨项目缺陷定位 | 2、10、11、12 |
| **2️⃣ 安全漏洞、补丁与修复的自动化评估** | • 函数级别漏洞严重度评估  <br>• 安全补丁追踪与排序  <br>• 自动化补丁质量排序  | 4、5、7 |
| **3️⃣ 软件过程、需求工程与可验证建模** | • 文化因素对需求工程的影响  <br>• UML 行为模型的形式化验证  <br>• 生成式 AI 在证据驱动 SE（EBSE）中的应用蓝图 | 3、6、9 |
| **4️⃣ 软件仓库/组件的智能匹配与分类** | • 自动分类 GitHub Action  <br>• 基于图匹配的业务/IT 组件对齐  <br>• 利用历史修复特征提升补丁排序  | 1、8、7（亦属安全方向） |

> **科普提示**：  
> - **LLM（Large Language Model）**：在自然语言处理领域表现卓越的超大规模神经网络，近年来被移植到代码生成、代码理解等软件工程任务中。  
> - **Few‑shot / In‑context Learning**：在仅提供极少示例（甚至零示例）的情况下，让模型通过提示或上下文自行学习任务。  
> - **Multi‑task Learning**：一个模型一次性学习多个相关子任务，能够共享表示提高整体效能。  

---  

## 二、代表性工作深度概述  

### 1️⃣ LLM 与大模型在软件工程中的深度融合  

| 编号 | 论文标题 | 关键贡献 & 方法 | 实验对象/数据集 | 主要实验结果 |
|------|----------|----------------|----------------|--------------|
| **[2]** | **SelfPiCo: Self‑Guided Partial Code Execution with LLMs** | - 将开源 LLM **Code Llama** 纳入交互式循环，实现**自我引导的代码片段执行**。<br>- 采用 **few‑shot in‑context learning** + **chain‑of‑thought**（思路链）触发模型的逻辑推理，动态生成缺失变量的 dummy 值并逐步修正。<br>- 通过执行结果反馈不断更新预测，实现**持续学习**。 | - 开源项目代码行（整体）<br>- Stack Overflow 代码片段 | - 在全部代码行上可执行率分别为 **72.7 %**（开源项目）和 **83.3 %**（Stack Overflow），比最新基线 **Lexecutor** 高 **37.9 %** / **33.5 %**。<br>- 成功检测运行时类型错误 18 条（GitHub 项目）和 33 条（Stack Overflow），展示实用价值。 |
| **[10]** | **MathViz‑E: A Case‑study in Domain‑Specialized Tool‑Using Agents** | - 设计**多步推理 + 工具使用**的 LLM 代理，实现自然语言指令 → 数学求解器 + 绘图工具 → 视觉化结果。<br>- 构建 **MathViz‑E 数据集**（专门的数学指令‑解答‑图形对），并实现**自动评估器**，通过对比生成的表达式与参考真值进行量化。<br>- 开源代码和数据，促进该子领域复现与扩展。 | - 自建的 **MathViz‑E** 数据集（未在摘要中给出规模）。 | - 未提供具体精度数值，但通过 **auto‑evaluator** 能快速评估系统输出的正确性，证明方法可行。 |
| **[11]** | **Large Language Models for Anomaly Detection in Computational Workflows** | - 探索两条 LLM 使用路线：<br> 1️⃣ **Supervised Fine‑Tuning (SFT)**：在标注的工作流异常句子上微调模型用于二分类。<br> 2️⃣ **In‑Context Learning (ICL)**：通过少量示例的提示实现**零/少样本**异常检测，无需微调。<br>- 引入 **chain‑of‑thought prompting** 提升可解释性。 | - 多套 **工作流数据集**（具体名称未列出）。 | - 实验表明 **LLM** 在 **SFT** 与 **ICL** 两种方式下均展现出**有效的异常检测能力**，且 ICL 在快速部署场景中表现突出。 |
| **[12]** | **BLAZE: Cross‑Language and Cross‑Project Bug Localization via Dynamic Chunking and Hard Example Learning** | - **Dynamic Chunking**：根据代码语义动态划分代码块，缓解 LLM **上下文窗口限制** 导致的连续性丢失。<br>- **Hard Example Learning**：挑选难例进行 **GPT‑based** 精调，强化跨项目、跨语言的定位能力。<br>- 构建 **BEETLEBOX** 数据集，覆盖 **5 种语言**（Java、C++、Python、Go、JavaScript），共 **26 321** 条缺陷。 | - **BEETLEBOX**（跨语言）<br>- **SWE‑Bench**、**Ye et al.**（公开基准） | - Top‑1 准确率提升最高 **120 %**，Mean Average Precision 提升 **144 %**，Mean Reciprocal Rank 提升 **100 %**，显著超越 6 种最先进基线。 |

> **科普**：  
> - **Partial code execution**（部分代码执行）指在缺少完整上下文（如未声明的变量、缺失的库）时，仍尝试运行代码片段并捕获异常。传统方法只能硬编码 dummy 值，而 **SelfPiCo** 让模型自己推断合适的填充值。  
> - **Chain‑of‑thought prompting** 是让 LLM 先写出解题思路，再给出答案，提升模型对复杂推理的表现和可解释性。  

### 2️⃣ 安全漏洞、补丁与修复的自动化评估  

| 编号 | 论文标题 | 关键贡献 & 方法 | 数据/实验对象 | 主要实验结果 |
|------|----------|----------------|----------------|--------------|
| **[4]** | **Automated Code‑centric Software Vulnerability Assessment: How Far Are We?** | - 首次对 **函数级别** 的 **SV（Software Vulnerability）评估** 进行系统化实验，使用 **CVSS** 多维评分。<br>- 对比 **6 种多分类 ML** 与 **5 种多分类 DL** 模型；进一步引入 **Multi‑task Learning** 让单一 DL 模型同步预测全部 CVSS 项目（如影响范围、危害程度）。 | 9 993 条已标注的 **C/C++** 漏洞函数 | - **ML** 在准确率/训练时长上与 **DL** 持平甚至更佳，且训练时间显著更短。<br>- **Multi‑task DL** 相比单任务模型提升 **8 %–22 %** 的 **Matthews Correlation Coefficient (MCC)**。 |
| **[5]** | **PatchFinder: A Two‑Phase Approach to Security Patch Tracing for Disclosed Vulnerabilities in OSS** | - **两阶段**框架：<br> 1️⃣ **Hybrid Patch Retriever**：结合 **词汇** 与 **语义** 匹配（基于 **CVE** 描述与代码变更）进行初步检索，过滤候选提交。<br> 2️⃣ **End‑to‑end Re‑ranking**：在 **监督微调** 语境下训练深度模型，学习 **CVE ↔ commit** 的语义关联，输出关联分数并排序。 | - 4 789 条 **CVE**（来源 532 个 OSS 项目）<br>- 实际投递 533 条补丁，其中 482 条获 **CVE Numbering Authority** 确认 | - **Recall@10 = 80.63 %**，**MRR = 0.7951**。<br>- **Manual Effort@10** 降至 **2.77**，比现有最佳方法提升 **1.94×**。 |
| **[7]** | **Ranking Plausible Patches by Historic Feature Frequencies** | - **PrevaRank**：利用历史开发者提交的修复特征（如改动模式、代码上下文）对任意 **APR（Automated Program Repair）** 产生的“似是而非”补丁进行二次排序。<br>- 仅使用 **简单启发式**，易于集成到任何 APR 工具。 | - 81 个开源 Java 项目的历史修复库（用于训练）<br>- 8 个 **Defects4J** 数据集（用于测试）<br>- 8 种 Java APR 工具 | - 正确补丁被提升至 **Top‑3** 的比例提升 **27 %**（相较于原工具）。<br>- 对不同 APR 工具和缺陷类型均表现稳健，开销几乎可忽略。 |

> **科普**：  
> - **CVSS（Common Vulnerability Scoring System）** 为漏洞提供统一的严重度量指标，包含 **Confidentiality、Integrity、Availability** 等维度。  
> - **Patch tracing** 指在海量代码提交中寻找修复某一已公开漏洞（CVE）的对应补丁，传统方法依赖手工搜索或简单关键字匹配，**PatchFinder** 用机器学习把语义关联引入检索与排序。  

### 3️⃣ 软件过程、需求工程与可验证建模  

| 编号 | 论文标题 | 关键贡献 & 方法 | 研究对象/数据 | 结论与意义 |
|------|----------|----------------|----------------|------------|
| **[3]** | **Cultural influence on RE activities: An extended analysis of state of the art** | - 对 2019‑2023 年 **17 篇**关于 **文化对需求工程（RE）** 影响的研究进行 **系统文献综述（SLR）**，并与 2000‑2018 年的旧 SLR 对比。<br>- 从 **Hofstede 模型**（六维文化维度）映射出 **33 项**文化因素对 RE 活动的影响。 | - 17 篇最新文献（共 33 条文化影响） | - 强调 **国家文化** 在需求获取、优先级设定、沟通等 RE 步骤中的关键作用，为跨国开发团队提供实证参考。 |
| **[6]** | **Formalizing UML State Machines for Automated Verification – A Survey** | - 系统回顾 **1997‑2021** 期间关于 **UML 行为状态机** 的 **形式化语义** 工作，聚焦于让模型可用于 **模型检查**（自动化验证）。<br>- 分析不同形式化手段（如 **过程代数、Petri 网、时序逻辑**）的优势与局限。 | - 近 25 年的学术文献（未列出具体数量） | - 为研究者提供完整的 **技术路线图**，帮助在设计阶段利用形式化方法提前捕获设计缺陷，降低后期成本。 |
| **[9]** | **Generative AI in Evidence‑Based Software Engineering: A White Paper** | - 综述 **生成式 AI（GAI）**（如 ChatGPT、Claude）在 **EBSE（Evidence‑Based Software Engineering）** 中的快速渗透与潜在价值。<br>- 提出构建 **完整模型套件**（包括数据收集、自动文献抽取、系统评价）并进行 **实证验证** 的未来工作路线。 | - 经验观察（未提供实验数据） | - 为 EBSE 社区指明 **AI‑助力的系统综述与地图研究** 的发展方向，鼓励构建可重复、可扩展的 AI‑驱动工具链。 |

> **科普**：  
> - **SLR（Systematic Literature Review）** 是一种严格的文献调研方法，确保覆盖所有相关工作并进行结构化分析。  
> - **UML（Unified Modeling Language）** 状态机用于描述对象的状态转换，形式化后可交给 **模型检查器** 自动验证系统属性（如死锁、不可达状态）。  

### 4️⃣ 软件仓库/组件的智能匹配与分类  

| 编号 | 论文标题 | 关键贡献 & 方法 | 数据/实验对象 | 主要结果 |
|------|----------|----------------|----------------|----------|
| **[1]** | **Automatic Categorization of GitHub Actions with Transformers and Few‑shot Learning** | - 基于 **README.md** 内容，利用 **Transformer**（深度语言模型）对 **GitHub Actions** 自动分配 **一或多类** 标签（即功能分类）。<br>- 引入 **few‑shot** 学习方式，减少对大量标注数据的依赖。 | - 所有公开的 GitHub Actions（规模未明） | - 与最先进的基线相比，**Gavel** 在分类准确率上实现显著提升，验证了 **Transformer + few‑shot** 在实际仓库元数据自动化中的有效性。 |
| **[8]** | **Component Matching as a Graph Matching Problem** | - 将 **业务架构** 与 **IT/应用
