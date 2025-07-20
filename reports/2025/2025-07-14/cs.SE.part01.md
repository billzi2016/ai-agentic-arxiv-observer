# 2025-07-14 · cs.SE · Part 1/1

> 论文数：25 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2025‑07‑14 cs.SE 研究动态报告  
（共 25 篇论文，按主题聚类、核心贡献、技术亮点与可能的行业影响逐一阐述）

---

## 一、总体热点概览

| 热点方向 | 论文数量 | 关键技术/概念 | 研究驱动 |
|----------|----------|--------------|----------|
| **大语言模型（LLM）在软件工程全链路的应用** | 13 | 代码理解与生成、仓库级调试、自动化修复、规范/断言生成、库导入可靠性、上下文多轮对话 | 代码生成基准已趋于成熟，研究焦点转向**仓库尺度**、**多文件协同**、**安全/可靠性** |
| **软件安全与漏洞** | 4 | LLM 主动生成漏洞、库导入安全、最坏情况分析（WCA）、JIT‑VP 可信评估 | 伴随 LLM 使用的安全隐患被系统化量化，强调**真实场景数据不平衡**带来的评估偏差 |
| **软件测试/质量保障** | 3 | Snapshot 测试自动 triage、自动断言生成、自动化 APR | 从**单元级**向**系统级/跨文件**迁移，强调 **人机协同** 与 **可解释性** |
| **敏捷实践与团队协作** | 4 | Agile Map、四天工作制、配对编程角色模型、GenAI 辅助 backlog Grooming | 关注 **组织行为** 与 **AI 工具** 对工作方式的影响，力图提供可操作的管理决策框架 |
| **需求/可信 AI、软硬件协同** | 2 | AMDiRE + PerSpecML、AssertCoder 多模态断言生成 | 将 **需求工程** 与 **机器学习** 融合，响应 AI 系统可信性、硬件验证的法规需求 |
| **其他** | 3 | ROS 交互 Bug 经验、UAV 软件流水线、可视化文档 Helveg、强化学习在 SE 的系统综述、适应性 AI Bot 综述 | 侧面映射 **机器人系统可靠性**、**航空软硬件**、**开发者认知** 与 **AI‑驱动工具的演进** |

> **解读（面向非专业读者）**：今年 7 月的 SE 论文呈现出两大趋势：① **LLM 进入“真实项目”层面**——不再只在小函数或单一文件上评测，而是要在上千文件的代码库、持续集成环境甚至交互式 Bug 修复中发挥作用；② **安全、质量、团队协同** 逐步被纳入 AI 赋能的评估范式，研究者开始系统地量化 AI 带来的风险与收益。

---

## 二、代表性工作细分（按方向）

### 1. 代码 LLM 与仓库级“反射”（Code Reflection）

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验规模与结果 |
|------|----------|----------|----------|----------------|
| **[1]** | **Turning the Tide: Repository‑based Code Reflection** | - 首个面向 **多文件仓库** 的代码理解与生成基准 **LiveRepoReflection**（1 888 例，6 种语言）<br>- 公开高质量指令微调数据 **RepoReflection‑Instruct**，用于训练 **RepoReflectionCoder** | 两轮对话：① 代码生成 → ② 基于错误信息的自动修复 | 在 40+ LLM 评测中，表现形成排行榜；基准难度被证实高于 HumanEval/LiveCodeBench |
| **[24]** | **Kodezi Chronos: A Debugging‑First Language Model for Repository‑Scale Code Understanding** | - 业务定位为 **调试** 而非生成，专为跨文件、多库的错误定位设计<br>- 引入 **Adaptive Graph‑Guided Retrieval**（支持 10 M 行代码）<br>- 持久化调试记忆（15 M 次调试会话） | 7‑层 **Fix‑Test‑Refine** 流程 + 检索‑增强的图结构 | 在 5 000 真实场景中，修复准确率 67.3%，远超 Claude‑4.1 (14.2%)、GPT‑4.1 (13.8%)；在 SWE‑bench Lite 达到 80.33%（领先 20 分） |
| **[18]** | **CodeAssistBench (CAB): Dataset & Benchmarking for Multi‑turn Chat‑Based Code Assistance** | - 首个 **多轮、项目级** 的代码助理评估基准<br>- 自动化从 GitHub Issue 构建 runnable container，覆盖 7 种语言、214 项目、3 286 真实问答 | LLM‑驱动的噪声过滤、上下文抽取、容器化验证流水线 | 传统单轮 StackOverflow 基准 70‑83% 正确率，而在 CAB 场景仅 7.22‑16.49%（显示了真实项目的困难） |
| **[17]** | **A Code Comprehension Benchmark for Large Language Models for Code** | - 关注 **语义理解**（而非表层 token 预测）<br>- 提出 **Subjectivity Grading Task** 用于评估模型对代码意图的把握 | 大规模微调后对比 **Codestral‑22B**、**QWQ‑32B** 等 | 微调后 QWQ‑32B 准确率从 70% 提升至 83.47%；Codestral‑22B 在该任务上最高 87.66% 微准确率 |

> **非专家说明**：传统的代码生成模型像是“会写作文”的学生，只会模仿常见句式。上述工作把模型推到“阅读整本教科书并解答老师提问”的层面，涉及跨文件依赖、真实项目的编译运行以及代码调试的循环迭代。

### 2. 自动化程序修复（APR）与规格生成

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验结果 |
|------|----------|----------|----------|----------|
| **[7]** | **Accelerating Automatic Program Repair with Dual Retrieval‑Augmented Fine‑Tuning and Patch Generation on Large Language Models** | - **SelRepair**：将 LLM 微调与双向 RAG（语义+结构相似度）结合，显著压缩检索 token 长度 | 采用 **Selection Gate** 判定检索结果，降低推理时间 | 在 Java 数据集上 Exact‑Match 达 26.29% / 17.64%，推理时间降低 ≥6.42% |
| **[8]** | **Breaking the Myth: Can Small Models Infer Postconditions Too?** | - 证明 **7B 参数模型**经专门微调后可生成高质量后置条件，性能可匹敌 GPT‑4o 等巨型模型 | 细粒度数据集（提示、推理日志、后置条件） + 保持仓库依赖信息 | 在 Defects4J 上语义/语法正确率均优于多数大模型，展示“小模型+专门数据”可实现成本‑效益平衡 |
| **[14]** | **AssertCoder: LLM‑Based Assertion Generation via Multimodal Specification Extraction** | - 首个 **多模态**（文本、表格、图、公式）硬件规范到 SystemVerilog Assertion (SVA) 的自动抽取与生成框架 | 模态感知预处理 + 多步 Chain‑of‑Thought 提示 + 变异验证环路 | 在 3 项真实 RTL 设计上功能正确率提升 8.4%，变异检测提升 5.8% |

> **非专家解释**：自动程序修复相当于让 AI 当“代码医生”，先诊断病因，再开药方。SelRepair 利用“双检索”让模型更快找到相似的“药方”；AssertCoder 则把硬件工程师的“设计说明”转化成机器可验证的“健康体检表”。

### 3. LLM 与安全 / 漏洞相关研究

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验结论 |
|------|----------|----------|----------|----------|
| **[5]** | **Explicit Vulnerability Generation with LLMs: An Investigation Beyond Adversarial Attacks** | - 首次系统评估 **开源 LLM**（Qwen2、Mistral、Gemma）在 **主动生成漏洞代码** 时的成功率 | 两种实验设计：① **Dynamic Prompting**（系统变换漏洞类型、人格、措辞）② **Reverse Prompting**（从真实漏洞逆向生成 prompt） | 所有模型均能高频生成请求的漏洞；Gemma 在内存类漏洞（如缓冲区溢出）准确率 98.6%；专业人格提升生成成功率 |
| **[22]** | **How Robust are LLM‑Generated Library Imports? An Empirical Study using Stack Overflow** | - 调查 6 大 LLM 在 **库导入** 方面的可靠性 | 对真实 Stack Overflow Python 题目进行 prompting，统计库类型、许可、可直接使用程度 | 4.6% 的库因 import 名称与安装包不匹配导致自动化失败，仅 2/6 模型提供安装指导；模型倾向选择成熟、流行、宽松许可的第三方库 |
| **[19]** | **Toward Realistic Evaluations of Just‑In‑Time Vulnerability Prediction** | - 构建 **1M+ commits**（FFmpeg、Linux）真实数据集，揭示现有 JIT‑VP 方法在真实不平衡环境下的失效 | 对 8 种 SOTA 方法做 PR‑AUC 评估并尝试 **Loss 加权、过采样、欠采样** | 在 Linux 上 PR‑AUC 从 0.805 暴跌至 0.016（下降 98%），传统 imbalance‑处理手段几乎无效 |
| **[20]** | **GenAI‑Enabled Backlog Grooming in Agile Software Projects: An Empirical Study** | - 将 **GPT‑4o** 嵌入 Jira，实现自动 **duplicate 检测、合并、删除** | 使用向量数据库 + 余弦相似度；全流程 Design‑Science 迭代 | 100% 精度、工时缩减 45%，展示 GenAI 在 **需求管理** 上的可行性（但仍属安全/合规范围） |

> **非专家说明**：这几篇共同揭示了 AI 代码助手的“暗面”。模型可以**主动写出漏洞**，也可能在依赖库选择上**给出不可直接使用的答案**，而传统的安全预测模型在真实项目中的表现更差，说明 **数据不平衡** 是亟待解决的根本问题。

### 4. 软件测试、质量保障的新工具

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验表现 |
|------|----------|----------|----------|----------|
| **[6]** | **LLMShot: Reducing snapshot testing maintenance via LLMs** | - 首个利用 **Vision‑Language Model (VLM)** 对 UI snapshot 测试失败进行语义分类的系统 | 通过 **Gemma‑3**（12B/4B）对 UI 图像进行 “变化根因” 识别；创建真实 iOS 应用的标注数据集 | 12B 模型召回率 >84%；4B 模型在 CI 场景已具备实用性能；提示‑驱动的 “ignore” 机制仍有局限 |
| **[11]** | **Helveg: Diagrams for Software Documentation** | - 将 **交互式节点‑链接图** 与 **API 文档** 相结合，帮助开发者快速把握大型 C# 代码库结构 | 重新设计 **glyph**、交互方式与 UI，以提升可读性与直观性 | 通过两轮用户实验验证可视化带来的导航效率提升，仍有改进空间 |
| **[10]** | **An Empirical Study of Interaction Bugs in ROS‑based Software** | - 第一次系统化分析 **ROS** 项目的 **交互 Bug（iBugs）**，划分为系统内部、硬件、环境三类 | 收集 121 条 iBugs，归因根因、修复策略及影响范围 | 揭示 ROS 系统交互层面的可靠性盲点，为未来自动检测提供基准 |

> **非专家解释**：Snapshot 测试就像 UI 的“照片对比”。LLMShot 让机器“看图说话”，自动判断是 UI 改版还是真实回归错误。Helveg 则把代码文档变成可拖拽的城市地图，帮助新人快速找到目标。ROS 的 iBug 研究提醒我们，**机器人系统的可靠性往往隐藏在各组件交互之中**。

### 5. 敏捷实践、组织行为与 AI 辅助

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 关键洞见 |
|------|----------|----------|----------|----------|
| **[3]** | **Modelling Interrelations Between Agile Practices: The Agile Map** | - 通过文献梳理与专家访谈构建 **Agile Map**，系统描述 60+ 敏捷实践之间的**相互依赖**与**冲突** | 采用系统化建模方法（概念图 + 关系矩阵），提供实践组合选择的理论支撑 | 为团队在 **Tailoring**（裁剪）敏捷时提供“配方手册”，降低盲目组合风险 |
| **[4]** | **When Less is More: A systematic review of four‑day workweek conceptualizations and their effects on organizational performance** | - 综合学术与网络资料，对 **四天工作制** 的概念、组织与社会效应进行系统综述 | 采用 **系统文献回顾 + 网页内容分析**，提出 **元框架** 对齐概念与效应 | 为 IT 企业在考虑压缩工时时提供决策指引，强调“情境‑匹配”重要性 |
| **[12]** | **Qualitative Analysis of the Teacher and Student Roles in Pair Programming** | - 通过 17 场配对编程录像与 6 场访谈，提炼 **教师/学生角色**的 6+2 个行为面向 | 开放编码 + 轴向编码方法，归纳正向行为与反模式 | 为培养配对编程技能提供具体行为清单，可用于培训与团队评估 |
| **[20]** | **GenAI‑Enabled Backlog Grooming in Agile Software Projects: An Empirical Study** | - 将 **GPT‑4o** 融入 Jira，实现需求 **去重、合并、剔除** 的全自动化 | 向量检索 + 大模型语言理解 + 设计科学循环迭代 | 100% 精度、工时削减 45%，展示 GenAI 在 **敏捷需求管理** 的实用价值 |
| **[21]** | **Towards a Closer Collaboration Between Practice and Research in Agile Software Development Workshop: A Summary and Research Agenda** | - 首次国际工作坊汇聚业界与学术，系统梳理 **研究‑实践壁垒** 与未来议题 | 采用参与式研讨 + 议题共创，形成 **研究议程**（包括度量、教育、工具） | 为后续跨界合作提供路线图，强调需求的 **可操作性与验证** |
| **[23]** | **Past, Present and Future: Exploring Adaptive AI in Software Development Bots** | - 综述 **自适应 AI Bot** 的演进，从规则系统到基于大模型的对话助理，讨论 **数据隐私、伦理** 与
