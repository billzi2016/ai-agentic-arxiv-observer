# 2026-03-31 · cs.SE · Part 1/1

> 论文数：33 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑31 cs.SE 每日研究动态报告  

**撰写者**：arXiv 学术舆情分析师  
**数据来源**：当日 cs.SE（软件工程）分类下 33 篇论文的标题与摘要  
**报告目的**：为研究人员、行业技术负责人以及非专业读者提供一份**完整、结构化、可读性强**的研究动态概览。报告严格依据摘要信息，绝不增添、推测未出现的细节，所有模型、数据集、方法名称均保留原英文写法。

---

## Ⅰ 热点方向概览  

| 序号 | 方向 | 主要关注点 | 代表性论文（编号） |
|------|------|------------|-------------------|
| 1 | **LLM + 形式化验证 / 规范合成** | 将大型语言模型的生成能力与交互式证明、自动化验证相结合，实现“边写边证”。 | 1 WybeCoder、29 VeriAct |
| 2 | **基于语义的缺陷定位与调试** | 通过结构化语义信息（而非仅靠覆盖）定位根因、生成日志、复现 bug。 | 2 SemLoc、4 ReLog、9 Bug‑introducing‑commit、10 LTGDroid、24 Fault‑localization granularity、27 Risk‑aware batch testing |
| 3 | **代码生成的自我改进与可解释推理** | 在缺少教师模型或完整测试oracle的情况下，用自监督、行为共识、动态推理提升生成质量。 | 8 ConSelf、17 Think‑Anywhere、15 SkillReducer、31 KAIJU、21 Terminal Agents |
| 4 | **轻量化模型、能耗与可持续 AI** | 通过量化、GNN、动态日志、数字戒 sobriety 等手段降低算力、能源消耗。 | 6 VulGNN、14 Ditto、7 Digital Sobriety、20 LLM‑based environmental analysis、18 Phyelds（针对边缘学习） |
| 5 | **大规模数据集与实践评估** | 构建新数据集、对真实工业流水线进行横向评估，提供实验基准。 | 12 HackRep、13 Non‑compliant ML, 33 Commit‑Message SM, 23 GenAI‑supported learning、25 Unified architecture metamodel |
| 6 | **复合式开发方法论 / 工程化工具链** | 将需求、架构、测试、部署闭环化；提供可视化因果模型、自动化修复流水线等。 | 16 BayesInsights、11 EcoScratch、19 Parallelizable‑loops、22 Microservice‑topology、32 IACDM、5 FSM design、28 State‑machine SMFs |

> **趋势洞察**：  
> - **从“静态+一次性”向“运行时+迭代式”转变**（如 ReLog、EcoScratch、ConSelf）。  
> - **Agent‑centric 研发循环**：代码生成、验证、修复、日志、调度统一在同一 LLM 代理中闭环（WybeCoder、VeriAct、KAIJU、SkillReducer）。  
> - **能耗与成本意识进入核心评估**（Ditto、Digital Sobriety、LLM‑Environmental‑Footprint）。  
> - **数据驱动的行业标杆快速出现**（HackRep、Microservice topology、Commit‑Message SM）。  

---

## Ⅱ 代表性工作与详细解读  

下面按热点方向展开，对每篇论文的 **核心贡献、方法亮点、实验任务与结果** 进行逐条阐述。为方便阅读，已在每个小节先给出该方向的共性总结，再分别说明每篇论文的独特点。

### 1️⃣ LLM + 形式化验证 / 规范合成  

| 编号 | 题目 | 核心贡献 | 方法特点 | 评测基准 & 结果 |
|------|------|----------|----------|-------------------|
| **1** | **WybeCoder: Verified Imperative Code Generation** | 首个把 **“prove‑as‑you‑generate”**（边写边证）理念落地于 **imperative** 代码的系统。代码、循环不变式、证明在同一回合共同演化。 | - 基于 Lean 的交互式证明框架，自动生成验证条件（VC）并交给 SMT 求解器。<br>- 将两套 Lean 功能基准 **Verina** 与 **Clever**（原本用于函数式规格）转换为等价的命令式规格，实现统一评测。<br>- 通过 **agentic** 框架在生成过程中动态合成不变式、调度子目标。 | 在 **Heapsort** 等复杂算法上，随着算力提升可合成 **数十个** 合法不变式、**数十个** 子目标，最终生成 **数百行** 验证代码。<br>**解题率**：Verina 74 % / Clever 62 %（中等算力），显著超越以前的基准。 |
| **29** | **VeriAct: Beyond Verifiability – Agentic Synthesis of Correct and Complete Formal Specifications** | 把 **规格合成** 的评价从“通过验证器”提升到 “**规范正确且完整**”。提出 **Spec‑Harness** 框架检验 JML 规格的语义完整性。 | - 系统化比较传统与 Prompt‑based JML 生成方法。<br>- 通过 **结构化验证反馈**（Spec‑Harness）迭代优化 Prompt（类似强化学习的闭环）。<br>- 引入 **verification‑guided agentic** 循环：LLM 规划 → 代码执行 → 验证 → 反馈 → 重新规划。 | 在两个公开基准上，VeriAct 生成的规格 **既能通过** JML 验证器，又在 **Spec‑Harness** 中表现出 **更高的正确/完整率**（具体数值未列出，但明确超过 “优化后仍有天花板” 的基线）。 |

**共性解读**  
- 两篇工作都把 **LLM 生成** 与 **形式验证** 结合成闭环，突破了“只生成后再手动验证”的传统流程。  
- 关键创新在于 **自动化的错误反馈**：WybeCoder 通过 Lean/SMT 直接回馈不变式生成；VeriAct 则通过 **Spec‑Harness** 的符号检查提供更细粒度的规格错误信息。  
- 这种 **agentic verification** 思路为后续 **自动化软件安全、可信代码库构建** 提供了可复制的范式。

---

### 2️⃣ 基于语义的缺陷定位、调试与日志生成  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 评测对象 & 关键指标 |
|------|------|----------|----------|-------------------|
| **2** | **SemLoc: Structured Grounding of Free‑Form LLM Reasoning for Fault Localization** | 将 LLM 的自由文本推理 **结构化** 为 “约束‑程序锚” 对，构建 **语义违背光谱**（semantic violation spectrum）供后续统计。 | - 中间表示把每条 LLM 生成的属性映射到 **typed program anchor**（变量、函数等）。<br>- 通过运行时检查得到 **约束 × 测试** 矩阵，类比传统覆盖光谱。<br>- **反事实验证**（counterfactual verification）剔除过度宽松约束，定位真正因果违背。 | 数据集 **SemFault‑250**（250 个 Python 程序单一语义错误）。<br>Top‑1 准确率 **42.8 %**，Top‑3 **68 %**；仅需检查 **7.6 %** 可执行代码行。 |
| **4** | **Logging Like Humans for LLMs: Rethinking Logging via Execution and Runtime Feedback** | 提出 **ReLog**：基于 **运行时反馈** 的迭代式日志生成框架，评估目标从“与人工日志相似”转向 **下游调试效用**。 | - LLM 生成日志 → **编译执行** → 通过实际 **debugging 任务**（缺陷定位、修复）评估质量。<br>- 采用 **迭代细化**：每轮根据运行时信息重新生成/修正日志。 | 基准 **Defects4J**（直接 & 间接调试两种设置）。<br>直接场景 F1 **0.520**、修复 97 例；间接场景 F1 **0.408**（源码不可得）。 |
| **9** | **How and Why Agents Can Identify Bug‑Introducing Commits** | 将 **LLM‑agent** 与 **SZZ** 传统思路结合，仅用 **简短可 grep 的模式** 在大量候选提交中搜索，引入 **显著的 F1 提升**。 | - 从 **fix commit diff 与信息** 中抽取搜索模式；<br>- 通过 LLM 自动化搜索大规模候选集合。 | 在最流行的 **Linux kernel** 数据集上，F1 从 **0.64** 提升至 **0.81**（相比 2005 SZZ 的 0.54）。 |
| **10** | **Enhancing LLM‑Based Bug Reproduction for Android Apps via Pre‑Assessment of Visual Effects** | **LTGDroid**：先在当前 UI 页面 **执行所有可能的 UI 操作**，记录视觉变化，利用这些视觉“证据”指导 LLM 选取最有可能复现 bug 的操作序列。 | - 在探索阶段 **收集 UI‑action → visual effect** 映射。<br>- LLM（GPT‑4.1）根据视觉 cue 进行 **action planning**。 | 75 条来自 45 款 Android 应用的 bug 报告。<br>复现成功率 **87.51 %**（比最强基线提升 49.16 %），平均耗时 **20.45 min**，成本 **≈ $0.27**/bug。 |
| **24** | **A Study on the Impact of Fault Localization Granularity for Repository‑Scale Code Repair Tasks** | 探讨 **定位粒度**（行、函数、文件）对大规模自动修复的影响，提供 **Agentless** 框架的改造以注入 **ground‑truth localization**。 | - 只在 **prompt** 中加入真实定位信息，排除定位错误的干扰。<br>- 在 **SWE‑Bench‑Mini** 的扩展上比较三种粒度的修复成功率。 | **函数级** 粒度修复率最高；但进一步细分显示 **任务依赖** 明显（不同缺陷适配不同粒度）。 |
| **27** | **Risk‑Aware Batch Testing for Performance Regression Detection** | 将 **机器学习预测的回归风险** 与 **自适应批量测试策略** 融合，以 **Mozilla Firefox** CI 为案例实现资源与时效的双赢。 | - 使用 **ModernBERT / CodeBERT / LLaMA‑3.1** 预测每次 commit 的回归风险（ROC‑AUC 最高 0.694）。<br>- 基于风险分数构建 **Risk‑Aged Priority Batching (RAPB‑la)** 等算法。 | 相比生产基线：测试执行减 **32.4 %**，平均反馈时间缩 **3.8 %**，最大发现缺陷时间降低 **26.2 %**，年省成本约 **$491 K**。 |
| **11** | **EcoScratch: Cost‑Effective Multimodal Repair for Scratch Using Execution Feedback** | 针对 **Scratch**（面向青少年的可视化编程）开发 **轻量化、成本感知的自动修复管线**，在 **文本‑vs‑多模态** 证据之间进行 **自适应升级**。 | - 控制器决定是 **仅文本** 还是 **多模态（视频）** 证据，以及 **JSON Patch** 与 **验证** 预算。<br>- 对每一次尝试记录 **运行时能耗、金钱成本、轨迹**。 | 12 种模型 × 100 项修复 → 4800 条轨迹。<br>最高成功率 **30.3 %**，且比非适应性多模态基线 **成本 & 能耗** 更低；纯文本方案仍为 **最低成本底线**。 |

**共性解读**  
- **结构化语义** 与 **运行时反馈** 成为定位与调试的关键突破口，取代了单纯的覆盖统计。  
- **迭代式**（日志、UI 视觉）和 **风险感知**（批量测试）两条
