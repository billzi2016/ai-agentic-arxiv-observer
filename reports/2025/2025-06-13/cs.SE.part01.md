# 2025-06-13 · cs.SE · Part 1/1

> 论文数：22 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑06‑13  软件工程（cs.SE）研究动态报告**  
（共 22 篇论文，全文基于作者提供的标题与摘要撰写，未进行任何虚构或推断）

---

## 一、总体概览

本日的 arXiv 论文呈现出 **“大语言模型（LLM）与软件工程深度融合”** 的显著主题。LLM 不再局限于代码生成，还被用于 **漏洞评估、单元测试、代码审查、需求形式化、日志检索、质量特征分类** 等几乎所有软件工程子领域。与此同时，**自动化漏洞修复、调试加速、测试管线、以及过程偏差可取性评估** 等传统软件质量保障技术也在引入 **RL、数字孪生、检索增强、概率模型** 等新技术，以提升效率和可靠性。

除技术创新外，**实证研究**（区块链项目 issue 分析、学生 vs. 专业人员实验、API 使用与测试匹配、Mindfulness 在开发者中的影响）继续为行业实践提供数据支撑。还有 **跨学科探索**（量子灵感神经网络、临床决策支持）显示了软件工程方法论的外延扩展。

以下分四个层次展开：  
1️⃣ **热点方向的共性与核心技术**  
2️⃣ **每一方向的代表性工作（逐篇补充核心贡献、方法、实验对象）**  
3️⃣ **新颖方法的技术细节与创新点**  
4️⃣ **值得关注的趋势与未来研究方向**  

报告中所有模型、数据集、技术名称均保留原英文写法，以便检索。

---

## 二、热点方向及共性

| 热点方向 | 代表性论文（序号） | 共性技术/概念 |
|----------|------------------|----------------|
| **LLM 在软件工程全链路的渗透** | 4、6、7、8、10、14、15、16、17、18、20、21 | - Prompt‑tuning / RL‑based prompt 调优 <br> - 多模态（代码 + 日志 + 视频） <br> - 检索增强（RAG） <br> - 零‑shot/少样本评估基准（LiveCodeBench Pro、TestCase‑Eval） |
| **自动化漏洞检测、评估与修复** | 4、7、8、15、20 | - LLM 驱动的 **Self‑Verification**（4、7、8） <br> - **RLVR**（ReVeal）<br> - 细粒度 **Pass@k, Pass@1** 等指标 <br> - 新的 C/C++ 基准 **Vul4C** |
| **测试、调试与过程质量提升** | 1、10、12、13、14、22 | - **Software‑in‑the‑Loop / Hardware‑in‑the‑Loop** 流水线（1）<br> - **Retrieval‑augmented generation (RAG)** 在代码审查（10）<br> - **Probabilistic Monotonicity Assessment (PMA)** 提速 Delta‑Debugging（13）<br> - **Instruction/Solution Probability** 剪枝归约（22） |
| **大规模实证与人因研究** | 3、5、9、11、12、16 | - **BERTopic** 对区块链 Issue 进行主题建模（3）<br> - 过程偏差可取性程序化框架（5）<br> - 学生 vs. 专业人员实验（11）<br> - 通过 **Crowdsourcing** 与 **LLM Prompt** 完成低数据质量特征分类（16） |
| **新型学习框架/神经网络架构** | 2、19、22 | - **ReVeal**：多回合 RL + Self‑Verification + TAPO（2）<br> - **Quantum‑Inspired Differentiable Integral Neural Networks (QIDINNs)**（19）<br> - **Instruction & Solution Probabilities** 作为 IP 搜索启发式（22） |

> **统一趋势**：**LLM 与传统软件工程工具的深度协同**（如静态分析、测试框架、自动化调试），并通过 **Prompt‑tuning、检索增强、强化学习** 等手段提升可解释性、稳健性和规模化能力。

---

## 三、代表性工作细分

### 1. LLM‑驱动的漏洞与安全工作
| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验对象/数据集 | 关键结论 |
|------|------|----------|----------|----------------|----------|
| **4** | *VulStamp: Vulnerability Assessment using Large Language Model* | 首个**无描述**的漏洞严重性评估框架。 | 结合 **静态分析** 与 **LLM** 提取 “意图信息”，采用 **RL‑based Prompt‑tuning** 缓解类别不平衡。 | 未指明具体数据集，但针对常见漏洞类型进行评估。 | 在缺少手工描述的前提下实现有效评估，证明 LLM 能捕获代码意图。 |
| **7** | *Leveraging GPT‑4 for Vulnerability‑Witnessing Unit Test Generation* | 使用 **GPT‑4** 自动生成针对已修复漏洞的单元测试。 | 分析 **代码上下文**、模型自我纠错能力、主观可用性。 | **VUL4J** 子集（真实漏洞 + 修复代码）。 | 生成语法正确率 66.5%，但语义正确率仅 7.5%；仍能提供可进一步人工完善的测试模板。 |
| **8** | *Identifying Helpful Context for LLM‑based Vulnerability Repair* | 系统评估 **GPT‑4o** 在零‑shot漏洞修复中的表现，并探讨 **上下文信息** 对结果的影响。 | 9 种不同 Prompt（含 CWE/CVE 信息、手工提取代码上下文），使用 **Top‑3** 组合策略。 | VUL4J 中 42 例 Java 漏洞，每种 Prompt 运行 3 次。 | CVE 信息显著提升修复率；最长的 Prompt 长度影响小；组合 Prompt 达到 **62%** 修复率，优于基线。 |
| **15** | *SoK: Automated Vulnerability Repair* | 系统化 **AVR** 工作流，构建 **Vul4C**（144 条 C/C++ 漏洞）作为首个统一评估基准。 | 对比 7 种 C/C++ 工具、2 种 Java 工具的 **漏洞分析 / 补丁生成 / 验证**。 | Vul4C（C/C++）+ Vul4J（Java） | 评估结果提供了工具优劣的基准，指明当前 AVR 在规模化、跨语言方面的局限。 |
| **20** | *Can LLMs Generate High‑Quality Test Cases for Algorithm Problems?* | 发布 **TestCase‑Eval**（500 题算法 + 100k 人工解）用于衡量 LLM 生成测试用例的 **Fault Coverage** 与 **Fault Exposure**。 | 评测 19 种开源/商业 LLM（包括 GPT‑4、Claude、LLaMA‑2 等）。 | Codeforces‑derived 算法题 | 为后续 LLM 测试生成提供统一、细粒度的评估基准。 |

### 2. LLM 在更广泛软件工程任务中的应用
| 编号 | 题目 | 主要贡献 | 方法特征 | 数据/实验 | 结果亮点 |
|------|------|----------|----------|----------|----------|
| **6** | *Augmenting the Generality and Performance of Large Language Models for Software Engineering* | 探索 LLM 在 **概念化、设计、非代码任务**（如需求分析）的表现；提出 **Hallucination Detection** 方法。 | 训练多种 LLM（开源+商用）在 **SE 基础知识基准** 上进行评测。 | 自建 SE 知识基准 | 初步实验显示不同 LLM 在非代码任务上的差异，提出检测模型“幻觉”的技术方向。 |
| **10** | *Retrieval‑Augmented Code Review Comment Generation* | 将 **RAG** 融入代码审查评论生成，利用检索到的历史审查实例引导生成模型。 | 随检索实例数量增加，模型在 **Exact Match** (+1.67%) 与 **BLEU** (+4.25%) 上均有提升；低频词生成提升 24.01%。 | Tufano et al. 代码审查基准 | 验证检索增强能显著改善低频关键字的生成，提供“检索+生成”混合范式。 |
| **14** | *An Empirical study on LLM‑based Log Retrieval for Software Engineering Metadata Management* | 结合 **LLM** 与 **信号日志 + 视频** 实现自然语言驱动的 **场景检索**，并提供 **Scenario Distance Graph**、**Relative Gap Indicator** 作为检索可靠性度量。 | 实现 API，使用 **SMART Health IT** 开放的 ADS 日志数据集。 | 自动驾驶系统（ADS）测试日志 | 在真实工业数据上展示了比纯 SQL 更高的检索效率与可解释性。 |
| **16** | *Classification of Quality Characteristics in Online User Feedback* | 在低数据环境下比较 **语言模式 (LP)**、**众包** 与 **LLM Prompt** 三种方法的多类质量特征分类。 | 使用 **crowdsourcing** 两轮迭代；LLM 采用 **majority‑vote** 融合。 | 在线用户反馈（移动 App） | 众包平均准确率 0.72，最佳 LLM 0.66，LP 受限于低召回；证明 LLM 与众包在构建标注数据方面的可行性。 |
| **17** | *A Short Survey on Formalising Software Requirements using Large Language Models* | 汇总 35 篇 LLM 辅助 **形式化规范**（Dafny、C、Java）的工作，提供发展路线图。 | 采用 **Elicit** 辅助文献检索，手工筛选。 | 文献综述 | 为研究者了解 LLM 在需求形式化中的最新进展提供指南。 |
| **18** | *LiveCodeBench Pro: How Do Olympiad Medalists Judge LLMs in Competitive Programming?* | 通过国际竞赛金牌选手标注 **LiveCodeBench Pro**，细致分析 LLM 在算法实现上的优势与短板。 | 评估前沿模型在 **中等难度**（Pass@1 = 53%） 与 **硬核难度**（0%）的表现；指出 **实现精准** 与 **算法推理** 的差距。 | Codeforces、ICPC、IOI 题库（持续更新） | 强调若无外部工具，LLM 仍难以匹敌人类高手；为后续模型研发提供细粒度诊断。 |
| **21** | *Enhancing Clinical Decision Support and EHR Insights through LLMs and the Model Context Protocol* | 开源 **MCP‑FHIR** 框架将 LLM 与 **FHIR** 数据连接，实现 **实时摘要、解释、个性化沟通**。 | 基于 **JSON** 配置的声明式访问；使用合成 EHR 数据进行评估。 | SMART Health IT Sandbox（FHIR R4） | 展示 LLM 在医疗信息系统中的可解释、可插拔应用路径。 |

### 3. 测试、调试与过程质量创新
| 编号 | 题目 | 关键贡献 | 技术要点 | 实验/案例 | 结论 |
|------|------|----------|----------|-----------|------|
| **1** | *A Step‑by‑Step Guide to Creating a Robust Autonomous Drone Testing Pipeline* | 提供 **完整四阶段（SIL → HIL → 受控实测 → 现场实测）** 测试流水线，配合 **标记式自主降落** 示例展示系统化验证方法。 | 展望 **Neurosymbolic + LLM**、**Co‑simulation** 与 **Digital Twin** 在测试中的潜在作用。 | 案例：无人机自主降落系统 | 为无人机从科研原型到任务关键平台提供可复制的安全验证路径。 |
| **13** | *Accelerating Delta Debugging through Probabilistic Monotonicity Assessment* | 引入 **PMA** 对搜索空间的 **单调性** 进行概率评估，从而在 **DDMIN** 过程中提前剔除无效子集。 | 与 **CHISEL**、**ProbDD** 对比：处理时间降低 59.2%（相对 CHISEL），删减速率提升 3.32×。 | 多种故障案例 | 在不牺牲归约质量的前提下，大幅提升 Delta‑Debug 的效率。 |
| **22** | *Instruction and Solution Probabilities as Heuristics for Inductive Programming* | 将 **指令出现概率** 与 **解的整体概率** 作为启发式剪枝，对 **Inductive Programming (IP)** 的搜索空间实现 **数十至百数量级** 的压缩。 | 两种概率统计方式（全局 vs. 按 IS）均表现显著；可与 **Instruction Subset (IS)** 叠加使用。 | 大规模人类代码样本 | 为 IP 提供了一套可推广的概率剪
