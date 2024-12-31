# 2024-12-25 · cs.SE · Part 1/1

> 论文数：6 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑12‑25  cs.SE 研究动态报告**  
（共 6 篇论文，全部来自软件工程（Software Engineering）方向）

---

## 1. 本日热点方向概览  

| 方向 | 关键技术 | 代表论文 | 主要价值 |
|------|----------|----------|----------|
| **LLM 驱动的自动测试 / 模糊测试** | 大语言模型（LLM）在测试用例筛选、可读性提升中的作用 | 【1】SAFLITE、【4】可读性提升 | 把传统的高覆盖率搜索‑based 测试与 LLM 的语义理解相结合，显著提升 bug 触发率或让自动生成的测试代码更易被人类维护人员接受。 |
| **LLM 在缺陷定位、代码质量评估中的输入结构敏感** | 输入顺序、上下文大小、排序策略对 LLM 性能的影响 | 【2】输入顺序偏差实验 | 揭示 LLM 仍然高度依赖“怎么喂给它”——如何组织代码片段直接决定 Fault Localization（FL）效果，提供实用的上下文切分与排序方案。 |
| **面向日志生成的微调数据集自动构建** | 自动抽取、对齐日志相关 issue，构造“高质量 vs. 问题”对齐数据集 | 【3】AUCAD | 用大规模真实 issue 自动生成训练数据，显著提升 LLM 在自动生成日志语句时的准确性与可用性。 |
| **代码质量（Code Smell）评估基准** | 新建评测基准 CodeSmellEval 与度量指标 PSC | 【5】CodeSmellEval | 为 LLM 生成代码的“好坏”提供量化标准，首次系统性评估模型产生代码味道的倾向。 |
| **大规模项目中的 Literate Programming 与 Prompt Engineering** | Interoperable Literate Programming（ILP）概念、结构化 Prompt | 【6】LP 复兴 | 把古老的 Literate Programming 思想与现代 LLM 结合，帮助模型在跨文件、跨模块的大项目中保持上下文一致性与可解释性。 |

> **科普提示**：以上所有工作都是在“让机器更好地帮人写代码、写测试、写文档、写日志，甚至帮我们找 bug”这一大目标下展开的。它们共同的挑战是：**“语言模型懂代码吗？”** 这几篇论文分别从 **“懂得挑选有用的测试”**、**“懂得看懂代码顺序”**、**“懂得写符合规范的日志”**、**“懂得不写烂代码”**、**“懂得用自然语言解释大型项目”** 五个层面给出了答案。

---

## 2. 代表性工作深度剖析  

### 2.1 以 LLM 增强自动化测试（论文 【1】、【4】）  

| 论文 | 核心贡献 | 方法特色 | 任务场景 | 实验对象 / 数据集 |
|------|----------|----------|----------|-------------------|
| **SAFLITE**（《SAFLITE: Fuzzing Autonomous Systems via Large Language Models》） | - 提出 **SaFliTe** 预测模块，用 LLM 判断每条模糊测试用例是否满足预设安全准则；<br>- 将 SaFliTe 嵌入四种已有 UAV 模糊测试工具，显著提升 bug 触发概率。 | - 以 **GPT‑3.5、Mistral‑7B、Llama2‑7B** 为后端；<br>- 输入为 “测试目标描述 + 当前 AS（Autonomous System）状态”；<br>- 输出是对用例安全性/相关性的概率评估。 | 针对**无人机自主控制系统**（ArduPilot、PX4、PX4‑Avoidance）的模糊测试。 | - 四个 fuzzing 工具：PGFuzz、DeepHyperion‑UAV、CAMBA、TUMB；<br>- 采用 UAV Testing Competition 赛题作为基准。<br>**效果**：与 PGFuzz 对比，SaFliTe 在每轮迭代中选中导致 bug 的操作概率提升 **93.1 %**；DeepHyperion‑UAV、CAMBA、TUMB 的违规触发率分别提升 **234.5 %、33.3 %、17.8 %**。 |
| **Improving the Readability of Automatically Generated Tests using Large Language Models**（《可读性提升》） | - 设计 **可读性改写流水线**：保留搜索‑based 生成器的覆盖率不变，仅对测试方法名、变量名、注释等进行 LLM 重写。<br>- 人类实验表明改写后测试与开发者手写的可读性无显著差距。 | - 先用传统搜索‑based 测试生成工具（如 EvoSuite、Randoop 等）产生高覆盖率的单元测试；<br>- 再调用 **9 种工业/开源 LLM**（包括 GPT‑4、CodeLlama、Claude 等）对代码进行 **语义保持的文本改写**（prompt：“请把下列测试代码改成易读的形式，保持原行为不变”。） | 单元测试自动生成的**可维护性**问题。 | - 9 种 LLM 在 **工业项目 + 开源项目** 上做改写实验；<br>- 人类可读性评估：10 位专业开发者对改写前后代码进行打分；<br>- 统计显示 LLM 改写后可读性 **等同于** 人工编写的测试。 |

**共性与差异**  
- **共性**：两篇均以“**LLM + 传统工具**”的 **Hybrid** 方式提升现有测试技术的两大维度——**有效性**（bug 触发率）和 **可读性**（维护友好度）。两者都采用 **后置**（plug‑in）方式，不改变原有测试生成器内部算法，因而容易迁移到其他平台。  
- **差异**：SAFLITE 侧重 **安全判别**（是否值得执行），通过 **LLM 预测** 来过滤低价值用例；而《可读性提升》关注 **语言层面的可读性**，核心是 **文本改写**，并通过 **人类评审** 验证可读性提升。  

### 2.2 LLM 对软件缺陷定位与代码质量的输入敏感性（论文 【2】）  

| 论文 | 核心贡献 | 方法特色 | 关键实验 | 结论 |
|------|----------|----------|----------|------|
| **Order Matters! An Empirical Study on Large Language Models' Input Order Bias in Software Fault Localization** | - 首次系统性量化 **输入顺序偏差** 对 LLM‑based Fault Localization（FL）效果的影响；<br>- 提出 **上下文切分** 与 **基于 DepGraph 排序** 的缓解方案。 | - 使用 **Kendall Tau** 计算不同方法顺序与 LLM 输出之间的距离；<br>- 两套基准：Java 项目 vs Python 项目。<br>- “完美顺序”（ground‑truth 方法最前）与 “最差顺序”（ground‑truth 最后）对比实验。 | - Top‑1 准确率：Java 从 **57 %** 降至 **20 %**，Python 从 **38 %** 降至 **≈3 %**（顺序反转）。<br>- 将代码拆分为 **更小的上下文块** 后，性能差距分别从 **22 % → 6 % → 1 %**。<br>- 用 **DepGraph 排名** 进行方法排序可提升 Top‑1 到 **48 %**，优于 **CallGraphDFS**。 | 输入顺序是 LLM FL 的核心决定因素，**上下文粒度** 与 **结构化排序** 能显著缓解该偏差。 |

**科普解释**：想象你让 ChatGPT 阅读一段代码并找出错误，如果把真正有错误的函数放在最前面，模型容易发现；如果把它放在最后，模型几乎会忽略。这说明模型记忆和注意力受限，需要我们**“把最重要的信息先给它”**。  

### 2.3 自动化构建日志生成数据集（论文 【3】）  

| 论文 | 核心贡献 | 方法特色 | 数据集规模 | 实验结果 |
|------|----------|----------|-----------|----------|
| **AUCAD: Automated Construction of Alignment Dataset from Log‑Related Issues for Enhancing LLM‑based Log Generation** | - 提出 **AUCAD** 工作流，自动从 **GitHub Issue** 中抽取 **日志相关** 的改动，形成 **高质量 ↔ 问题日志** 对齐数据对。<br>- 用该数据集对 Llama 系列模型进行 **后训练（post‑training）**，显著提升自动生成日志的精准度。 | - 步骤：① Issue 检索 → ② 过滤与日志相关的标签/关键词 → ③ 抽取对应的 **前后代码快照**（方法级） → ④ 标注 **日志语句变化**（新增、修改、删除）。<br>- 生成 **808 条方法对**（每对包含 “好日志” 与 “差日志”）。 | - 1,537 条日志相关 Issue<br>- 覆盖 88 个开源项目<br>- 形成 808 对代码片段 | - 对 Llama‑2‑7B/13B 等模型进行微调后，**人类评审** 与 **自动指标**（BLEU、Exact Match）均显著高于未微调的 LLM 基线，证明对齐数据集的有效性。 |

**科普解释**：大多数开发者在写代码时会在 **Issue**（Bug 报告或功能需求）里讨论日志该怎么写。AUCAD 把这些讨论自动抓取出来，组成“前后对比”的数据，像老师给学生的**改错对照**，用来再教会 LLM 正确写日志。

### 2.4 代码味道（Code Smell）评估基准（论文 【5】）  

| 论文 | 核心贡献 | 方法特色 | 评估对象 | 关键发现 |
|------|----------|----------|----------|----------|
| **How Propense Are Large Language Models at Producing Code Smells? A Benchmarking Study** | - 建立 **CodeSmellEval** 基准，用 **Propensity Smelly Score (PSC)** 定量评估 LLM 生成代码的“味道”。<br>- 发布 **CodeSmellData**：包含多类方法级代码味道的标注数据。 | - PSC 计算方式：对每个生成片段，统计出现的 **已知 smell**（如 **Simplifiable‑Condition、Consider‑Merging‑Isinstance**）的频次并归一化。 | 两个最新模型：**CodeLlama**、**Mistral**（均为 7B‑12B 规模） | - 两模型均倾向生成 **Simplifiable‑Condition**（约 23 %）和 **Consider‑Merging‑Isinstance**（约 15 %）等常见 smell。<br>- 说明即使在 “只要能跑通” 的评测中表现优秀，模型仍会产生潜在可维护性问题。 |

**价值**：为业界提供了首个 **质量导向**（而非仅准确率）的 LLM 代码生成评测框架，后续可以与安全、性能等维度一起构建 **多维评估体系**。

### 2.5 Literate Programming 与 LLM 在大项目中的协同（论文 【6】）  

| 论文 | 核心贡献 | 方法特色 | 实验平台 | 关键结果 |
|------|----------|----------|----------|----------|
| **Renaissance of Literate Programming in the Era of LLMs: Enhancing LLM‑Based Code Generation in Large‑Scale Projects** | - 提出 **Interoperable Literate Programming (ILP)**：将 **Literate Programming（LP）** 文档化结构化后，作为 **“可跨文件、可跨模块的 Prompt”** 供 LLM 使用。<br>- 设计 **简洁 Prompt 工程**，让 LLM 能在文档层面理解项目整体组织。 | - 使用 **模板化 LP 文档**（代码块 + Markdown 说明）<br>- 将文档切分为 **层级 Prompt**（项目概览 → 子模块 → 单个函数），递进式喂入 LLM<br>- 支持 **Scheme** 与 **Python** 两种语言 | - **RepoBench** 基准（包含若干中大型开源项目）<br>- 多种 LLM：CodeLlama‑34B、GPT‑4、Claude‑2 等 | - 在 ILP 条件下，模型在 **代码生成成功率**、**语义完整性** 上均较传统“一段 Prompt”提升 **12‑18 %**。<br>- 对跨文件依赖的正确性提升尤为明显。 |

**科普解释**：传统的 Literate Programming 把代码和解释写在同一个文档里，让人类更好阅读。作者把这种写法转化成 **结构化提示**，让 LLM 能一次“看到”
