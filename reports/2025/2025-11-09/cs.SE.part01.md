# 2025-11-09 · cs.SE · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑11‑09 cs.SE 当日研究动态报告**  

---  

## 1. 引言  
本日报告收录了当日 **cs.SE（软件工程）** 类别的 9 篇最新论文。整体来看，**大语言模型（LLM）在软件工程各子领域的渗透** 已成为最显著的热点：从构建‑错误诊断、单元测试摘要、交互式 UI‑code 生成，到教学辅助、Issue 讨论内容抽取、形式化验证，再到实践者对 LLM 影响的感知与治理。除此之外，两篇关于**自适应系统方法论**的短文为后续不确定性与风险感知的研究奠定概念基础。下面按照**热点方向 → 代表性工作 → 新颖方法 → 研究趋势** 的结构展开，详细阐述每篇论文的核心贡献、技术要点、实验对象及潜在应用场景，力求让非专业读者亦能把握主要信息。

---  

## 2. 热点方向概览  

| 方向 | 涉及论文 | 关键技术关键词 |
|------|----------|----------------|
| **LLM‑驱动的构建错误诊断与自动修复** | 1 | 五阶段诊断流程、错误分类、LLM‑辅助修复（GPT‑5） |
| **面向断言的单元测试代码摘要** | 2 | Assertion‑aware Prompting、Benchmark (91 Java tests)、Codex / Qwen‑Coder 等 |
| **交互式 UI‑to‑Code 生成的 Agent 框架** | 3 | 多状态 UI 捕获、WebVIA‑Agent、UI2Code 模型、交互性验证 |
| **LLM 在软件开发实践中的社会技术影响** | 7 | Socio‑Technical Grounded Theory (STGT4DA)、访谈研究、利益‑挑战平衡 |
| **AI‑辅助编程教育（Next‑Step Hint）** | 5 | IDE‑内 Hint 系统、过程挖掘、交互场景 16 种、Kotlin 任务 |
| **Issue 报告中方案内容自动识别** | 8 | 嵌入、Prompt、Fine‑tune 三种策略、MLM/PLM/LLM 对比、Ensemble |
| **形式化验证（循环不变式）中的 LLM 应用** | 9 | Loop Invariant 生成与修复、辅助领域知识、示例驱动 |
| **自适应系统方法论阐述** | 4、6 | 不确定性、风险感知、方法学概述（Essay） |

> **共性**：除两篇概念性 essay 之外，**全部论文均围绕“LLM 如何在特定软件工程任务中提升自动化、准确性或可解释性”**展开；多数工作不仅提出模型或框架，还配备 **公开数据集、基准或代码**，强调可复现性与工业落地。  

---  

## 3. 代表性工作详解  

### 3.1 诊断和修复 Android 构建问题  
**论文**：*Diagnosing and Resolving Android Applications Building Issues: An Empirical Study*  

- **研究对象**：200 个开源 Android 项目（Java 与 Kotlin），重点关注 **构建失败** 的情况。  
- **方法论**：提出 **五阶段流程**（数据收集 → 构建执行 → 失败分类 → 修复策略设计 → LLM‑辅助评估）。在 135 个首次构建失败的项目中，手动与策略相结合的修复方案成功解决 **102 个（75.56 %）**。  
- **错误分类**：  
  1. **环境问题**（如 JDK/Sdk 版本不匹配）  
  2. **依赖与 Gradle 任务错误**  
  3. **配置问题**（build.gradle、manifest 等）  
  4. **语法/API 不兼容**  
- **LLM 角色**：使用 **GPT‑5** 自动生成错误修复建议，成功率 **53.3 %**。研究进一步发现 **编程语言（Java vs Kotlin）**、**项目年龄** 与 **应用规模** 对构建成功率有显著关联。  
- **实际价值**：为移动开发团队提供了系统化的故障定位与 AI 辅助修复路线图，可直接用于 CI/CD 流水线的错误自动化处理。

### 3.2 断言感知的单元测试代码摘要  
**论文**：*Assertion-Aware Test Code Summarization with Large Language Models*  

- **核心挑战**：传统代码摘要聚焦功能实现，而 **单元测试** 的核心信息在 **assertion 语义**（即期望行为）中。  
- **数据集**：构建了 **91 条真实 Java 测试用例** 与对应的 **开发者书写摘要**，形成首个面向测试的基准。  
- **实验变量**：对四种 LLM（Codex、Codestral、DeepSeek、Qwen‑Coder）在 **七种 Prompt 配置** 进行对比，评估指标包括 BLEU、ROUGE‑L、METEOR、BERTScore 以及 LLM‑based 评估。  
- **关键发现**：  
  - 仅使用 **assertion semantics** 的 Prompt 已足以提升摘要质量 **≈2.3 %**（BLEU/ROUGE 加分），且所需输入 token 更少。  
  - **Codex** 与 **Qwen‑Coder** 在与人工摘要的一致性上表现最佳；**DeepSeek** 虽词汇重合度高，但语义匹配不足。  
- **贡献**：首次系统化评估 **断言信息** 在 LLM 生成测试摘要时的作用，为后续自动化测试文档化提供明确的 Prompt 设计指南。

### 3.3 WebVIA：交互式 UI‑to‑Code 代理框架  
**论文**：*WebVIA: A Web-based Vision-Language Agentic Framework for Interactive and Verifiable UI-to-Code Generation*  

- **任务背景**：常规 UI‑to‑Code（如从设计稿到 HTML/CSS/JS）只能生成 **静态页面**，缺少交互行为。  
- **框架组成**：  
  1. **Exploration Agent**：自动捕获 UI 的多状态截图（如 hover、点击后变化），显著提升对交互流程的感知能力。  
  2. **UI2Code Model**（基于 Vision‑Language Model）经细调后能够输出 **可直接运行的交互式前端代码**。  
  3. **Validation Module**：自动化验证生成代码是否实现预期交互（例如通过浏览器自动化脚本检查事件响应）。  
- **实验**：  
  - 与通用代理（如 **Gemini‑2.5‑Pro**）对比，WebVIA‑Agent 在 UI 探索的 **稳定性** 与 **准确度** 上均有显著提升。  
  - 在 **交互式** 与 **静态** 两类 UI2Code 基准上，**WebVIA‑UI2Code** 相比原始模型提升了 **≈10‑15 %** 的代码可执行率和交互完整度。  
- **开源**：代码、模型均已发布，便于业界在实际前端开发流水线中试验。  

### 3.4 研发实践者视角：LLM 在软件开发中的利弊  
**论文**：*Walking the Tightrope of LLMs for Software Development: A Practitioners' Perspective*  

- **研究方法**：基于 **Socio‑Technical Grounded Theory for Data Analysis (STGT4DA)**，对 **22 位软件从业者**（2024‑10 至 2025‑09）进行三轮深度访谈。  
- **发现的价值层面**（个人、团队、组织、社会）：  
  - **益处**：提升开发者 **工作流连贯性**、帮助构建更清晰的 **开发者心智模型**、激发 **创业/原型快速迭代** 能力。  
  - **挑战**：可能削弱 **个人声誉**（因生成代码质量不稳定导致的责备）以及产生 **组织治理、伦理、合规** 问题。  
- **可操作建议**：提供针对每一级别的 **风险缓解指南**（如代码审查流程、模型使用培训、责任划分机制）。  
- **意义**：为管理层在制定 LLM 引入策略、制定使用规范提供了基于实证的决策依据。  

### 3.5 AI‑驱动的 Next‑Step Hint 在编程教学中的使用  
**论文**：*Understanding Student Interaction with AI-Powered Next-Step Hints: Strategies and Challenges*  

- **实验对象**：34 名学生在 **IDE** 中完成 Kotlin 编程任务，系统记录 **Hint 交互日志**。  
- **分析技术**：采用 **过程挖掘（Process Mining）**，从日志中抽取 **16 种常见交互情景**（如接受、忽略、改写 Hint 等）。  
- **访谈发现**：学生会 **改造部分 Hint**，或 **修改代码** 以让系统返回相似但稍有差别的 Hint，从而获得更有价值的信息。  
- **贡献**：公开了完整日志数据集，为后续教育技术研究（如自适应 Hint 生成、学习行为建模）提供基准。  

### 3.6 自动识别 Issue 报告中的解决方案内容  
**论文**：*Evaluating Language Model Applications for Identifying Solution-Related Content in Issue Report Discussions*  

- **任务定义**：在 Issue 讨论（以 **Mozilla Firefox** 为例）中定位 **解决方案相关的发言**（设计方案、代码实现、评估等）。  
- **方法对比**：  
  1. **Embedding‑based**（使用 LLM 生成向量）  
  2. **Prompt‑based**（直接让模型完成零样本分类）  
  3. **Fine‑tune**（对 LLM 进行监督微调）  
- **模型集合**：6 种传统 **MLM**、4 种 **PLM**（如 BERT、RoBERTa）与 2 种 **LLM**（如 LLaMA）共 **68** 种配置。  
- **结果**：  
  - **MLM + LLM‑embedding** 超越纯 TF‑IDF 特征。  
  - **Prompt** 效果较差。  
  - **Fine‑tuned LLM** 达到最高 **F1 = 0.716**（模型 **LLAMAft**），进一步 **Ensemble** 可提升至 **0.737**。  
  - 错误主要来源于 **误导性线索** 与 **上下文缺失**，提示未来模型需要更好的 **上下文感知**。  
- **迁移能力**：仅使用少量目标项目数据即可在其他项目上获得可观提升，验证了模型的 **跨项目通用性**。  

### 3.7 Loop Invariant 的生成与修复（形式化验证）  
**论文**：*LLM For Loop Invariant Generation and Fixing: How Far Are We?*  

- **任务背景**：在 **程序安全/形式验证** 中，需要为循环提供 **不变式**（Loop Invariant），以证明算法正确性。  
- **实验对象**：公开与私有的 **多种规模 LLM**（包括开源模型与商业闭源模型），覆盖不同参数规模。  
- **主要发现**：  
  - 纯 LLM 在 **生成不变式** 上可达 **78 %** 的成功率（即生成的断言能够通过验证器），但在 **修复错误不变式** 时仅 **16 %** 成功。  
  - 当提供 **领域知识**（如循环变量的取值范围）或 **示例**（类似循环的已知不变式）时，生成与修复的表现均显著提升。  
- **贡献**：首次系统评估 LLM 在 **形式化软件工程** 任务中的极限，为后续 **LLM‑+‑知识库** 的混合方法提供实验依据。  

### 3.8 自适应系统方法论两篇短文（Essay）  
- **论文 4**：*State of the Art on Self-adaptive Systems: An Essay*  
- **论文 6**：*Methodological Considerations for Self-adaptive Systems: An Essay*  

两篇均为 **概念性阐述**，围绕 **不确定性** 与 **风险感知** 的适配机制展开，为作者的 **PhD 研究** 打下理论与方法基础。虽然未提供实验数据，但明确指出 **自适应系统** 需要在 **模型、度量、决策** 三层面统一处理 **风险** 与 **不确定性**，这与本报告中 LLM 在风险/不确定性感知的趋势相呼应。  

---  

## 4. 新颖方法与技术细节  

| 方向 | 创新点 | 关键技术/模型 |
|------|--------|--------------|
| **构建诊断** | 五阶段系统化诊断流程 + LLM 修复建议 | GPT‑5 生成修复补丁、错误分类模型 |
| **测试摘要** | **Assertion‑aware Prompt**：仅传入断言语义，即可提升摘要质量并降低 token 消耗 | Codex、Qwen‑Coder 等代码 LLM |
| **UI‑to‑Code** | **Agentic** 架构：探索代理负责多状态捕获，UI2Code 负责交互代码生成，验证模块确保可执行性 | Fine‑tuned Vision‑Language Model（WebVIA‑UI2Code） |
| **实践者感知** | **STGT4DA**：将社会技术理论引入软件工程访谈分析，形成层级化利弊模型 | 质性编码、三轮访谈 |
| **教学 Hint** | **过程挖掘 + 半结构访谈**，提炼 16 种学生交互策略 | 交互日志、Kotlin 任务平台 |
| **Issue 内容抽取** | 系统比较 **Embedding、Prompt、Fine‑tune** 三大路线，并用 **Ensemble** 提升 F1 | LLAMAft（Fine‑tuned LLM） |
| **循环不变式** | 通过 **辅助信息（Domain Knowledge / 示例）** 扩展 LLM 生成/修复能力 | 多种开源/闭源 LLM（不同规模） |
| **自适应系统** | 对 **不确定性 / 风险** 进行方法学梳理，为未来 **LLM‑增强适配** 提供概念框架 | 概念模型、方法论框架 |

---  

## 5. 值得关注的研究趋势  

1. **LLM 与领域知识的混合**  
   - 循环不变式（论文 9）与 UI 交互（论文 3）均显示，仅凭 LLM 的“裸”生成能力仍受限；**外部知识或示
