# 2026-01-28 · cs.SE · Part 1/1

> 论文数：24 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑28 cs.SE 每日研究动态报告**  
（共 24 篇论文，按主题聚类、逐篇解读、并给出整体趋势与科普说明）

---

## 1. 本日热点概览

| 主题 | 涉及篇数 | 关键技术 / 数据集 | 研究价值 |
|------|----------|-------------------|----------|
| **AI 代码/文档助手在 IDE 与仓库层面的行为与效率** | 9 | LLM、Agent、系统提示、AGENTS.md、Control Model、IDE‑Bench、RefactoringMiner、DesigniteJava、Cursor、Claude Code、GitHub Copilot | 揭示大模型在实际开发流程中的真实表现、改进点与潜在风险 |
| **可持续性与能源消耗** | 4 | LogSieve、DrainCode、ProfInfer、Control Model | 通过日志压缩、上下文投毒与细粒度 Profiling，量化并降低 LLM 推理的碳足迹 |
| **软件供应链安全 & 漏洞链分析** | 2 | SBOM、HGAT、异构图、Link‑Prediction MLP | 将漏洞视作链式传播而非孤立事件，提升风险预测的系统性 |
| **开发者实践调研（npm、Android、行业视角）** | 3 | 在线问卷、GitHub Issues、FOSE 调查 | 直面安全、隐私、产业‑学术脱节等现实痛点，为工具改进提供用户画像 |
| **评估基础设施、基准与可复现性** | 5 | MLOps（MLflow、Metaflow、Airflow、Kubeflow）、BEHELM、IDE‑Bench、Lila、ProfInfer | 为 LLM 与 ML 生命周期提供统一、可复现的测评框架 |
| **语言工作台与元语言可用性** | 1 | Neverlang、Method Evaluation Model (MEM) | 探索“编程语言的元语言”可理解性与采纳率 |
| **系统性文献综述与方法论反思** | 2 | SLR 重复、区块链+AI 信任 | 促进研究过程的透明度、避免重复劳动 |
| **其他新议题** | 2 | 静默 AI PR、架构决策认知层 (FPF) | 揭露 AI 生成代码背后的隐形风险与治理需求 |

> **科普提示**：  
> *LLM*（Large Language Model）指的是像 GPT‑4、Code Llama 这类拥有数十亿参数的通用语言模型；*Agent* 则是把 LLM 包装成能够在 IDE、CI、GitHub 等环境中主动执行操作的系统。*RAG*（Retrieval‑Augmented Generation）是让模型在生成代码前先检索外部知识库，以提升准确性。

---

## 2. 代理驱动的代码/文档助手——从 Prompt 到 Pull Request

### 2.1 共同趋势
- **系统 Prompt 与模型规模的交互**：Prompt 越详细，越能引导大模型产生更贴合需求的代码；但这种效果随模型规模 **呈指数放大**（《Not All Tokens Matter》）。
- **细粒度控制层的出现**：在实际 IDE 中加入 **控制模型**（分类器）决定何时触发 LLM 推理或过滤结果，可显著降低无效请求（《Control Models for In‑IDE Code Completion》）。
- **配置文件的显著效用**：`AGENTS.md` 这类仓库级指令能够把运行时间降低约 **28 %**、令 token 消耗下降 **16 %**（《On the Impact of AGENTS.md Files》），说明 **“仓库上下文”** 与 LLM 行为紧密相连。
- **AI 与人类的 PR 行为差异**：在 **文档**（《Who Writes the Docs in SE 3.0?》）和 **重构**（《How do Agents Refactor》）两类 PR 中，AI 更倾向于 **单一、模板化的改动**（如注解、格式），而人类则更注重结构性改进与代码味道（code smells）的消除。

### 2.2 代表性工作逐篇解读

| 编号 | 题目 | 关键贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| 1 | **Not All Tokens Matter: Data‑Centric Optimization for Efficient Code Summarization** | 首次系统性评估 **系统 Prompt 细节** 对 ILM/CLM 代码生成的影响 | 1) 120 组模型配置（规模、Prompt、语言） 2) 零‑shot 与 few‑shot 对比 | 发现：模型越大，Prompt 影响越大；few‑shot 可削弱 Prompt 效果；Java 对 Prompt 敏感度高于 Python |
| 6 | **Control Models for In‑IDE Code Completion** | 引入 **辅助分类器**（Boosting / Transformer）在 IDE 中决定是否发起 LLM 推理 | 在 98 名真实用户的代码完成日志上离线评估，并在 JetBrains IDE 中做 A/B 实验 | 报告：显著提升完成效率与建议质量，证明 “二级模型+LLM” 的可行性 |
| 10 | **On the Impact of AGENTS.md Files on the Efficiency of AI Coding Agents** | 实证展示 **仓库级配置文件** 对 AI Agent 运行时的加速作用 | 对 10 个开源仓库的 124 条 PR 进行对照实验（有/无 AGENTS.md） | 运行时间降低 28.64 %，输出 token 降 16.58 %，任务完成率相当 |
| 4 | **How do Agents Refactor: An Empirical Study** | 首次对 **AI 代码重构** 的 PR 进行宏观对比分析 | 使用 RefactoringMiner 与 DesigniteJava 检测 86 项目中的重构类型与代码味道 | 结果：Agent 重构以 **注解改动** 为主，且只有 Cursor 显示出统计显著的 **代码味道增加** |
| 5 | **Who Writes the Docs in SE 3.0? Agent vs. Human Documentation Pull Requests** | 定量揭示 AI 在 **文档 PR** 中的贡献占比远超人类 | 通过 AIDev 数据集分析 1,997 条文档 PR（Agent vs. Human） | AI PR 更频繁且几乎不经后续人工修改，提示审查流程可能缺失 |
| 17 | **IDE‑Bench: Evaluating Large Language Models as IDE Agents on Real‑World Software Engineering Tasks** | 搭建 **完整的 IDE‑层基准**，让 LLM 通过结构化工具链完成特定任务 | Docker 化测试平台、80 任务、8 个私有仓库、支持 C/C++, Java, MERN 堆栈 | 首次提供 “意图—成功修改” 的端到端指标，为后续评测设立基准线 |
| 19 | **Leveraging Generative AI for Enhancing Domain‑Driven Software Design** | 将 **生成式 AI** 用于 **DDD 元模型** 自动化（JSON） | 4‑bit 量化 Code Llama + LoRA 微调，在消费级 GPU 上训练 | 生成的 JSON 语法合格率高，后处理需求低，展示 AI 在 **领域建模** 的潜力 |
| 23 | **The Quiet Contributions: Insights into AI‑Generated Silent Pull Requests** | 首次关注 **“沉默 PR”**（无评论、无讨论） 的质量与安全影响 | 对 4,762 条来自 5 种 AI Agent 的 Silent PR 进行代码复杂度、漏洞等指标统计 | 发现多数 Silent PR 对代码复杂度影响有限，但安全漏洞出现率略高，提示审查盲点 |
| 22 | **Towards Comprehensive Benchmarking Infrastructure for LLMs In Software Engineering** | 归纳现有 SE‑LLM 基准的 **三大缺陷**，提出 **BEHELM** 框架统一评测 | 1) 多语言、多任务数据集 2) 超越单一指标（加入鲁棒性、公平性等） 3) 可复用的数据管道 | 为后续 LLM 评测提供 **统一基准**，可直接与 IDE‑Bench、AGENTS.md 等实验对接 |

### 2.3 对非专业读者的解释
- **系统 Prompt**：想象你在向一位助理描述任务的“说明书”，越详细助理越能按你的意图行事；但如果助理本身非常聪明（模型大），它对说明书的依赖更强。
- **控制模型**：在你打开代码补全功能前，先让一个“小模型”判断这次补全是否值得调用“大模型”。这相当于“先问问门卫，确认有人需要帮助再叫保安”。这样既省时又省电。
- **AGENTS.md**：类似项目根目录下的 “使用指南”，告诉 AI 该如何在本仓库里工作。实验表明，它能让 AI 更快完成任务、少浪费算力。

---

##  3. 可持续性与能源消耗——让 AI 更“绿色”

| 编号 | 题目 | 主要思路 | 关键实验结果 |
|------|------|----------|--------------|
| 2 | **LogSieve: Task‑Aware CI Log Reduction for Sustainable LLM‑Based Analysis** | **语义感知日志压缩**：用嵌入分类器过滤掉对后续 LLM 推理无价值的 CI 日志行 | 在 20 项 Android 项目中平均 **42 % 行**、**40 % token** 被删减，语义相似度 Cosine≈0.93，GPTScore≈0.93，80 % 精确匹配度保持不变 |
| 13 | **DRAINCODE: Stealthy Energy Consumption Attacks on Retrieval‑Augmented Code Generation via Context Poisoning** | 通过在检索上下文中植入 “毒化” 信息，使 LLM 产生 **冗长代码**，从而提升 GPU 延迟与能耗 | 在多模型上实现 **+85 %** 延迟、**+49 %** 能耗、输出长度 **>3×**，揭示潜在的 **资源‑层攻击** |
| 15 | **ProfInfer: An eBPF‑based Fine‑Grained LLM Inference Profiler** | 用 eBPF 在不改动代码的情况下 **实时捕获** LLM 推理过程中的每个算子、硬件计数等信息 | 运行开销 < 4 %，提供算子级时间、内存/Compute 绑定度可视化，帮助定位 **能耗热点** |
| 6 (同上) | **Control Models for In‑IDE Code Completion** | 通过**触发过滤**降低不必要的 LLM 调用次数，间接降低碳排放 | A/B 实验显示 **请求次数** 与 **总 token** 明显下降，提升 **系统整体能效** |

### 3.1 科普解读  
- **日志压缩**：CI（持续集成）系统每次构建都会产生成千上万行日志，直接喂给大型语言模型会浪费算力。LogSieve 像“语言筛子”，只保留对错误定位有用的句子，让后端模型只处理**有价值的信息**。  
- **上下文投毒**：攻击者在检索库里埋下看似正常却会让模型生成长段无意义代码的“陷阱”，这种**“消耗性攻击”**同样属于安全威胁。  
- **eBPF Profiling**：把系统级的实时探针贴到 LLM 推理代码上，就像在汽车发动机上装了 **油耗表**，帮助开发者找到最耗能的部件。

---

## 4. 软件供应链安全 ‑‑ 漏洞链与 SBOM 的新视角

| 编号 | 题目 | 核心创新 | 方法概览 | 实验表现 |
|------|------|----------|----------|----------|
| 3 | **Cascaded Vulnerability Attacks in Software Supply Chains** | 将 **漏洞层叠** 当作图结构，通过**异构图注意力网络 (HGAT)** 预测组件是否易受攻击 | - SBOM → 异构图（组件、依赖、CVE、CWE）<br>- HGAT 进行节点分类<br>- 用 MLP 对 CVE‑CVE 链路做 **link‑prediction** | 节点分类 Accuracy 91.03 %，F1 74.02 %；链路排名可生成多步攻击路径 |
| 21 | **Operationalizing Research Software for Supply Chain Security** | 为 **研究软件** 定义统一的 **RSSC（Research Software Supply Chain）** 分类法，并提供标注流水线 | - 通过文献检索归纳“定义、范围、单位、识别规则”<br>- 在 Research Software Encyclopedia (RSE) 上进行批量标注<br>- 应用 OpenSSF Scorecard 验证安全信号差异 | 公开了 **标注数据集** 与 **代码库**，展示了不同 RSSC 类别在安全得分上的显著差异 |
| 20 | **Infusion of Blockchain to Establish Trustworthiness in AI Supported Software Evolution: A Systematic Literature Review** | 系统回顾 **区块链+AI** 在软件进化中的信任增强手段 | - 31 % 研究明确关注信任；归纳六类区块链技术（不可篡改、联盟共识、隐私证明等） | 发现概念定义不统一、真实部署案例稀缺，呼吁 **可度量的信任框架** |

### 4.1 科普说明  
- **SBOM**（Software Bill of Materials）是列出软件产品所有内部组件的清单，类似于食品包装的配料表。研究表明不同 SBOM 生成工具给出的漏洞列表差异很大，导致安全分析不一致。  
- **HGAT** 通过在异构图中分别对“组件节点”“依赖边”“漏洞节点”加权注意力，使模型能够**捕捉跨层次的关联**，从而预测潜在的连锁攻击。  
- **区块链** 为 AI‑辅助的持续集成提供 “不可篡改的审计链”，但实际落地仍受限于缺少统一的 **信任度量**。

---

## 5. 开发者实践与行业视角调研

| 编号 | 题目 | 受访对象 | 关键发现 |
|------|------|----------|----------|
| 7 | **Understanding npm Developers' Practices, Challenges, and Recommendations for Secure Package Development** | 75 名 npm 包维护者（线上问卷） | - 仅 40 % 对现有安全工具满意，主要因 **误报疲劳**<br>- 自动化（2FA、npm audit）被青睐，手动 Code Review 较少<br>- 研发资源、误报是安全提升的主要瓶颈 |
| 12 | **Challenges in Android
