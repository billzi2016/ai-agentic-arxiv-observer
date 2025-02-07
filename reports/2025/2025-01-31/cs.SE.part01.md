# 2025-01-31 · cs.SE · Part 1/1

> 论文数：13 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑01‑31 cs.SE 当日研究动态报告**  
（共计 13 篇论文，全部基于摘要原文进行梳理，未作杜撰或推断）

---

## 一、热点概览——LLM 赋能软件工程全链路

2025 年 1 月份的 arXiv 计算机软件工程（cs.SE）板块呈现出 **“大模型 + 软件工程”** 的强烈聚焦：

1. **Prompt 与交互优化**：如何在不真实运行 LLM 的情况下，快速预判 Prompt 的效果（Paper 1）。  
2. **安全与缺陷管理**：利用 LLM 自动识别 CWE、评估严重性并探讨模型产生的安全风险（Paper 2、13）。  
3. **软件可追溯性、代码演化与维护**：通过 Prompt‑tuning、对抗训练或多代理系统，实现 Issue‑Commit 链接恢复、遗留系统自动升级、微服务自主管理（Paper 3、4、7）。  
4. **低资源语言与跨语言代码生成**：细化微调、少量示例学习、跨语言翻译预训练的相对优势（Paper 5）。  
5. **LLM 在测试、需求工程、模糊测试中的新角色**：需求获取、系统测试适配性分析、非文本输入的 Grammar‑aware Fuzzing（Paper 9、10、12）。  
6. **面向社会的可访问性与工程实践**：盲/低视力工程师的创新实践、DSL 的演化实证、增量软件 Delta 管理方法（Paper 8、11、6）。

整体来看，**LLM 正从“代码生成”单一功能向“全生命周期智能助理”** 迁移，伴随的研究重点逐渐转向 **Prompt 预测、自动化运维、质量保障、风险评估** 等更高层次的问题。

---

## 二、代表性工作及细分主题

下面按照研究主题对 **LLM 相关** 的 9 篇论文进行归类、共性总结并逐篇指出独特贡献。

### （1）Prompt 预测与优化  
**核心共性**：所有工作都试图降低 **“试错成本”**，让开发者在正式调用大型模型前先获得可靠的效果预判。  

| 论文 | 方法概览 | 任务场景 | 关键实验指标 | 亮点/创新 |
|------|----------|----------|---------------|-----------|
| **Paper 1 – Predictive Prompt Analysis** | 引入 **Syntactic Prevalence Analyzer (SPA)**，基于 **Sparse Autoencoders (SAE)** 学习 Prompt 与 LLM 输出中目标语法结构出现频率的映射。 | 代码合成任务——预测 Prompt 能否诱导 LLM 生成指定语法结构。 | Pearson **0.994** 的相关系数，推断时间仅为全模型运行的 **0.4 %**。 | 首次提出 **“Predictive Prompt Analysis”** 概念，实现极高预测精度，几乎实时完成；为后续 Prompt 自动化调优提供了可行的前置步骤。 |

**值得关注的趋势**：未来可能出现 **Prompt‑to‑Performance 预测模型**，与自动 Prompt 搜索（如 AutoPrompt、MetaPrompt）相结合，实现 **闭环优化**。

---

### （2）LLM 在安全漏洞管理与风险评估中的应用  
**共性**：利用 LLM 的自然语言理解能力，对 **CWE** 标识、严重性评估以及模型本身的安全风险进行自动化处理。  

| 论文 | 方法 | 数据源 | 评估指标 | 结果 | 亮点 |
|------|------|--------|----------|------|------|
| **Paper 2 – Streamlining Security Vulnerability Triage with LLMs** | **CASEY**：基于 **GPT** 的多层次 Prompt，输入 CVE 描述 + 语境信息，输出 CWE 编号与严重性等级。 | 扩展版 **National Vulnerability Database (NVD)**（人工标注的 CWE 与 Severity）。 | CWE 识别准确率 **68 %**、严重性预测 **73.6 %**、两者同时正确 **51.2 %**。 | 证明 LLM 在安全三元组抽取（CVE‑CWE‑Severity）上具备可接受的水准。 |
| **Paper 13 – SOK: Exploring Hallucinations and Security Risks in AI-Assisted Software Development** | 系统性调研 + 实验评估，分析 GitHub Copilot、ChatGPT、Cursor AI、Codeium 在 **安全漏洞、代码质量、幻觉** 等方面的表现。 | 用户调研、公开漏洞库、人工标注的 “安全/不安全” 代码片段。 | 失真率、漏洞注入率、偏见指标等（具体数值在摘要未给出）。 | 把 **风险评估** 与 **情境使用** 结合，提醒业界在生产环境使用 LLM 时需 **安全审计** 与 **防护机制**。 |

**比较与差异**：Paper 2 更侧重 **自动化 triage**（高效过滤），而 Paper 13 则聚焦 **模型本身的安全风险**（幻觉、泄露）。两者相辅：前者提供工具，后者提供风险框架。

---

### （3）软件可追溯性与 Issue‑Commit 链接恢复  
| 论文 | 方法 | 任务定义 | 实验平台 | 关键指标 |
|------|------|----------|----------|----------|
| **Paper 3 – MPLinker** | **Multi‑template Prompt‑tuning** + **Adversarial Training**，将 Issue‑Commit 链接恢复重构为 **cloze**（填空）任务。 | 给定 Issue 与 Commit，判断两者是否对应。 | 6 个开源项目（具体项目未列出） | **F1‑score 96.10 %**、Precision 96.49 %、Recall 95.92 %、MCC 94.04 %、AUC 96.05 %、ACC 98.15 %——显著优于现有 SOTA。 |
| **亮点**：① 利用 **Prompt** 把语义信息直接注入 PLM，避免额外分类头；② **对抗训练** 提升鲁棒性，防止过拟合；③ 开源复现实验代码，推动可重复研究。 |

---

### （4）自学习微服务管理  
| 论文 | 方法 | 场景 | 实验 | 结果 |
|------|------|------|------|------|
| **Paper 4 – Enabling Autonomic Microservice Management through Self-Learning Agents** | **ServiceOdyssey**：基于 **Curriculum Learning** 与 **迭代探索** 的自学习代理，能够在缺乏先验配置的情况下自行学习微服务的运行状态与调度策略。 | **Sock Shop** 示例微服务系统 | 原型实现展示了在无人工配置前提下完成 **自动伸缩、故障恢复**。 | 证明 LLM 与强化学习相结合，可在 **微服务自治** 场景实现 “零配置” 管理。 |

**创新点**：首次将 **LLM + Curriculum Learning** 用于 **微服务自治**，突破了传统模型对**固定配置**的依赖。

---

### （5）低资源编程语言的代码生成  
| 论文 | 研究对象 | 方法 | 主要发现 |
|------|----------|------|----------|
| **Paper 5 – Enhancing Code Generation for Low-Resource Languages: No Silver Bullet** | 两种低资源语言 **R** 与 **Racket**，以及 6 种不同规模的 LLM（从小型到超大模型）。 | (i) **Fine‑tuning**（受限数据量）； (ii) **三种 In‑Context Learning** 变体（few‑shot、chain‑of‑thought 等）； (iii) **跨语言翻译预训练** 目标（高‑低资源语言互译）。 | ① 小模型 **Fine‑tuning** 最有效；② 随模型规模增大，**In‑Context Learning** 的提升效果逐渐显著且成本低；③ 对于超大模型，Fine‑tuning 可能 **降低** 性能（数据不足导致权重漂移）。 |

**实用结论**：对 **低资源语言**，**Prompt‑driven** 的少量示例往往是**最安全且成本最低**的提升手段。

---

### （6）多代理系统实现遗留 Web 应用升级  
| 论文 | 方法 | 评估方式 | 关键发现 |
|------|------|----------|----------|
| **Paper 7 – Autonomous Legacy Web Application Upgrades Using a Multi‑Agent System** | 基于 **LLM** 的 **多代理流水线**（每个阶段负责特定文件），使用 **Zero‑Shot Learning (ZSL)** 与 **One‑Shot Learning (OSL)** Prompt。 | 对比单一 LLM 直接执行，统计 **错误类型**、**满足需求的数量**、**上下文保持度**。 | 多代理系统在复杂任务上 **上下文保持更好**，在部分案例中 **输出质量高于基线模型**；同时验证了 **LLM 能高精度更新小型过时文件**。 |
| **亮点**：首次将 **多任务协同** 与 **LLM** 结合，实现 “持续上下文” 的跨文件代码重构，奠定了 **LLM‑Orchestrated 重构流水线** 的概念。 |

---

### （7）LLM‑驱动的非文本输入模糊测试  
| 论文 | 核心思路 | 实现细节 | 实验平台 | 结果 |
|------|----------|----------|----------|------|
| **Paper 9 – Low‑Cost and Comprehensive Non‑textual Input Fuzzing with LLM‑Synthesized Input Generators** | 让 LLM 直接 **生成 Python 输入生成器**（遵循目标文件格式的语法），随后交给工业级变异器 **AFL++** 进行细粒度突变。 | 两阶段：① LLM 合成/改写生成器；② AFL++ 本地搜索。 | 测试 **TIFF、MP4、PDF** 三类格式，使用 **UNIFUZZ、FuzzBench、MAGMA** 三个平台。 | 在 **代码覆盖率** 与 **发现缺陷数量** 上均超越 **AFL++、Fuzztruction、FormatFuzzer** 等 SOTA 工具。 |
| **创新**：通过 **“全局搜索（LLM）+局部搜索（AFL++）”** 的混合策略，显著降低 LLM 调用次数（成本），兼顾全局探索与细粒度突变。 |

---

### （8）LLM 在需求工程中的表现  
| 论文 | 研究设计 | 评价维度 | 关键结果 |
|------|----------|----------|----------|
| **Paper 10 – Analysis of LLMs vs Human Experts in Requirements Engineering** | 人‑LLM 对比实验：在**时间盒**与**提示盒**约束下，分别让人类专家与 LLM（未指明具体模型）生成需求文档。 | 对齐度、完整性、感知来源、生成速度、成本。 | LLM 产出在 **对齐度 (+1.12)** 与 **完整性 (+10.2 %)** 上优于人类；感知上用户仍倾向认定 “更对齐的” 为 **人类产出**；生成速度是人类的 **720×**，成本仅 **0.06 %**。 |
| **结论**：LLM 能在 **高效、低成本** 的前提下提高需求文档质量，但仍需解决 **可信度认知** 与 **解释性** 的问题。 |

---

### （9）模型幻觉与安全风险综合评估（与论文 2 的对比）  
Paper 13 的价值在于提供 **行业指南**：在实际使用 GitHub Copilot、ChatGPT 等工具时，需要 **安全审计、代码审查、数据泄漏检测**。它不提供具体模型或算法，而是从 **风险治理** 的高度提醒研发团队：  
- **幻觉（Hallucination）**：生成不符合规范的代码或错误的安全建议。  
- **安全风险**：潜在的代码注入、信息泄漏、版权冲突。  
- **对策**：集成静态分析、代码签名、AI‑审计日志。

---

## 三、非 LLM 方向的创新工作

| 论文 | 研究对象 | 主要贡献 | 实验/案例 |
|------|----------|----------|-----------|
| **Paper 6 – SmartDelta Methodology** | 软件增量开发（Delta） | 提出 **SmartDelta Methodology**：六阶段增量工程框架，帮助企业识别、管理 **Delta**（版本变化、变体）带来的质量风险；并展示 **7 项工具**（覆盖需求、构建、测试、部署等）。 | 通过工业合作案例验证方法在 **持续工程** 环境中的适用性。 |
| **Paper 8 – Development and Evolution of Xtext‑based DSLs on GitHub** | 基于 **Xtext** 的文本 DSL | 实证分析 **1002** 个 GitHub 仓库，手工标注 **226** 套完整 DSL，归类 **18** 类应用领域；揭示 **DSL 语法** 与 **实例** 的共生进化规律，发现 **“完美化（perfective）”** 改动占主导；提供 **公开数据集** 供后续研究使用。 | 通过统计展示 DSL 在 **数据管理、数据库** 等领域进化最快、维护周期最长。 |
| **Paper 11 – Creative Problem‑Solving: A Study with Blind and Low Vision Software Professionals** | 盲/低视力软件工程师（BLVSP） | 通过 **30 位受访者** 的半结构化访谈，提炼出 **创新适配策略**（自研工具、社区协作）及 **“创意 vs 优化”** 的职业差异；强调 **社区支持** 对提升工作可达性的关键作用。 | 为可访问性工具研发提供 **需求洞察** 与 **设计指引**。 |
| **Paper 12 – Causes and Effects of Fitness Landscapes in System Test Generation: A Replication Study** | 系统级测试（Web Service） | 复现 **EvoSuite** 对单元测试的适配度分析，转向 **EvoMaster**（系统测试），在 **23** 个 Web 服务上评估 **fitness landscape** 与搜索算法行为的关系。 | 为 **SBST** 领域提供 **系统级** 的景观分析基线，帮助设计更适配系统测试的搜索策略。 |

---

## 四、新颖方法与技术亮点

| 方法/概念 | 论文 | 关键技术 | 贡献价值 |
|----------|------|----------|----------|
| **Predictive Prompt Analysis (SPA)** | 1 | **Sparse Autoencoders** 捕
