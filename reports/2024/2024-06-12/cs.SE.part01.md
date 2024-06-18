# 2024-06-12 · cs.SE · Part 1/1

> 论文数：20 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑06‑12 cs.SE 研究动态报告  
（共 20 篇论文，已全部梳理）

---

## 1. 本日热点概览  

| 方向 | 关注点 | 代表性论文（篇号） |
|------|--------|-------------------|
| **系统安全与不安全代码的审计** | Rust unsafe 封装、深度学习库的安全差分测试、DL 框架漏洞、代码图缺陷检测、软件签名 | ①、②、⑤、⑦、⑨、⑩、⑲、⑳ |
| **大模型（LLM）在软件工程中的方法创新** | LLM 生成对手实现、代码生成、需求‑GUI 对齐、测试用例生成、测试基准、失效新闻分析、包幻觉检测 | ②、⑥、⑨、⑩、⑭、⑮、⑯、⑰、⑲、⑳ |
| **日志与异常检测** | 分布式数据库多节点日志异常、跨系统状态模型学习 | ③、④ |
| **软件供应链与可复现性** | PTM（预训练模型）注册表研究、软件签名实践、包幻觉（供应链攻击） | ⑦、⑧、⑳ |
| **面向业务的自动化测试** | 场景化移动 App 测试、质量属性驱动的 ML 测试、数据增广的神经测试 | ⑫、⑮、⑰、⑧ |
| **形式化验证、架构与教育** | Dafny benchmark、边缘系统参考架构、定性研究方法、文献综述教学、开源项目教学平台 | ⑭、⑯、⑪、⑬、⑱ |

> **总体趋势**  
> 1. **LLM 融入软件工程的深度渗透**：从自动生成 API 对手、代码补全、需求‑GUI 映射，到测试基准与失效分析，LLM 正在成为“通用助理”。  
> 2. **安全审计视角从单点向系统全链路迁移**：Rust unsafe、DL 框架 CVE、软件签名、包幻觉、新闻失效等多维度并行研究，显示学界对 **软件供应链全景安全** 的强烈关注。  
> 3. **数据驱动的异常检测与测试**：多节点日志、状态机学习、事件知识图（EKG）以及覆盖引导的模糊测试，都在尝试把 **多源、多维数据** 直接用于自动化质量评估。  
> 4. **可扩展性与工程化**：从压缩的 Code Property Graph（CPG）到大规模批量新闻抓取，再到 1 M+ 行代码的快速静态分析，研究者普遍强调 **在真实大规模系统上的可运行性**。  

以下按研究方向展开，先概括共性，再逐篇说明每篇论文的核心贡献、方法要点、实验对象及其意义。

---

## 2. 系统安全与不安全代码审计  

### 2.1 共同点与挑战  
* **目标**：在不放弃性能的前提下，发现或防止 **内存安全 / 供应链安全** 失效。  
* **方法趋势**：① 建模不安全代码的依赖图或结构模式（①）；② 通过大模型生成或对比实现以发现差异（②、⑩）；③ 静态/动态图混合分析提升检测吞吐（⑤、⑱）；④ 结合行业访谈获取实践障碍（⑦）。  
* **实验对象**：真实开源项目（Rust 项目、TensorFlow/PyTorch、巨型代码库、公开新闻）、工业访谈、CVE 数据库。  

### 2.2 代表性论文  

| 篇号 | 题目 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|------|----------|----------|----------|
| **①** | *Characterizing Unsafe Code Encapsulation In Real‑world Rust Systems* | 提出 **Unsafety Isolation Graph** 来模型化 Rust 中 unsafe 代码的封装方式；归纳出 **4 种隔离类型 + 9 种结构模式**，用于审计子图；发现两类常见缺陷。 | 图模型化、子图划分为审计单元。 | 在 4 个真实 Rust 项目上验证，能够有效描述 unsafe 封装并定位问题。 |
| **②** | *Enhancing Differential Testing With LLMs For Testing Deep Learning Libraries* | **DLLens**：利用 LLM 合成跨库 “counterpart” 实现并生成约束驱动的多样化测试输入；相较于已有技术，API 覆盖提升 1.84×，分支覆盖提升 7.23%，发现 71 条 bug（其中 59 条已确认）。 | LLM‑驱动的 API 组合合成 + 静态路径约束抽取；利用 LLM 对库内部知识的理解。 | 对 TensorFlow 与 PyTorch 两大库进行大规模实验；手工验证 71 条 bug。 |
| **⑤** | *Scalable Defect Detection via Traversal on Code Graph* | **QVoG**：压缩版 **Code Property Graph (CPG)**，配合声明式查询语言与机器学习提升缺陷检测效率；对 1M+ 行代码项目从 19 min 降至 15 min。 | 图压缩 + 可宣言查询 + ML 泛化检测。 | 与 CodeQL 对比，展示在大型代码库上的时间优势。 |
| **⑦** | *An Industry Interview Study of Software Signing for Supply Chain Security* | 通过对 18 位安全从业者（13 家企业）的深度访谈，构建 **软件供应链工厂模型** 并归纳技术、组织、人为三大挑战；揭示签名重要性认知分歧以及外部事件对采纳的影响。 | 定性访谈 + 模型抽象。 | 访谈数据、编码分析，提供实践指引。 |
| **⑨** | *A Software Engineering Perspective on Testing Large Language Models* | 建立 LLM 测试的 **taxonomy**，并对现有工具、基准进行映射评估，指出研究‑实践空白（如测试输入生成、鲁棒性评估不足）。 | 分类法 + 初步工具/基准调研。 | 综述性工作，供后续研究定位。 |
| **⑩** | *FAIL: Analyzing Software Failures from the News Using LLMs* | **FAIL** 系统：自动抓取新闻、聚类同一故障、基于已有后置分析 taxonomy 抽取结构化信息；在 137 k 篇新闻中识别 2 457 起故障，F1 = 90%。 | LLM‑驱动信息抽取 + V‑measure 聚类；大规模新闻爬取。 | 与手工标注 31 起故障对比验证，展示趋势（故障严重性上升）。 |
| **⑲** | *On Security Weaknesses and Vulnerabilities in Deep Learning Systems* | 首次系统化收集 **DL 框架**（TensorFlow, Caffe, OpenCV, Keras, PyTorch）的 CVE；构建双流分析框架，统计 3 049 条漏洞，指出 **CWE** 在 DL 生命周期中更难检测/修复。 | 两流数据（CVE 与开源代码） + CWE 对齐分析。 | 发布完整复现包；提供漏洞分布与修复难度统计。 |
| **⑳** | *We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code‑Generating LLMs* | 大规模评估 **代码生成 LLM** 的 **package hallucination**（错误的依赖推荐）现象：商业模型平均 5.2%，开源模型 21.7%；共 205 474 条独特虚假包名。提出若干 **减轻策略**（prompt 改进、检索过滤），显著降低幻觉率。 | 16 种 LLM × 2 语言 × 2 数据集 → 576 k 代码样本；统计分析 + 对策实验。 | 对比不同 LLM、参数、策略的幻觉率；提供代码与数据集公开。 |

**综合评价**  
- **模型化+图分析**（①、⑤）是提升大规模代码安全审计的关键手段。  
- **LLM 作为“对手生成器”**（②、⑩）展现出在 **差分测试** 与 **新闻失效分析** 中的高效信息抽取能力。  
- **供应链视角**（⑦、⑧、⑳）进一步把安全边界延伸至 **签名、预训练模型库、依赖管理**，形成闭环。  

---

## 3. 大模型（LLM）在软件工程的多维应用  

### 3.1 统一特征  
* **LLM 作为知识/代码生成引擎**：在需求‑实现匹配、对手实现、测试用例、包推荐等环节提供自动化支撑。  
* **结合结构化信息**（如代码属性图、事件知识图）提升生成的可控性与质量。  
* **评估方法**：大规模基准（如 DLLens、FAIL、Package Hallucination）或定性访谈（如软件签名）+ 人工验证。  

### 3.2 详细论文  

| 篇号 | 题目 | LLM 角色 | 方法关键点 | 实验对象 |
|------|------|----------|------------|----------|
| **②** | *Enhancing Differential Testing With LLMs For Testing Deep Learning Libraries* | **对手实现合成** + **路径约束抽取** | LLM 组合两库 API 生成等价实现；静态分析抽取约束用于输入生成。 | TensorFlow、PyTorch 的 200+ API |
| **⑥** | *Interlinking User Stories and GUI Prototyping: A Semi‑Automatic LLM‑based Approach* | **需求‑GUI 对齐**：检测未实现的用户故事并推荐 GUI 组件 | 将用户故事映射到 GUI 元素；LLM 生成组件建议。 | 收集的真实 GUI 项目用户故事数据集 |
| **⑨** | *A Software Engineering Perspective on Testing Large Language Models* | **测试方法组织**：提供 LLM 测试主题分类 | 归纳测试输入生成、鲁棒性、可解释性等子领域；映射现有工具/基准。 | 文献综述 + 现有工具（如 OpenAI eval） |
| **⑩** | *FAIL: Analyzing Software Failures from the News Using LLMs* | **新闻信息抽取和聚类** | LLM 辅助抓取、事实抽取、taxonomy 标注；高精度聚类同一故障。 | 137 k 篇 2010‑2022 年新闻 |
| **⑭** | *DafnyBench: A Benchmark for Formal Software Verification* | **提示生成**：LLM 自动生成 verification hints | 让 GPT‑4 / Claude 3 生成足够的 hints 使 Dafny 完成验证；评估成功率随重试次数、代码规模变化。 | 750+ 程序, 共 53 k 行代码 |
| **⑮** | *Using Quality Attribute Scenarios for ML Model Test Case Generation* | **质量属性驱动的测试用例** | 将 QA 场景转化为系统/模型层面测试用例，集成进 MLTE 工具。 | 实际用户反馈 + MLTE 案例 |
| **⑰** | *FuzzAug: Data Augmentation by Coverage‑guided Fuzzing for Neural Test Generation* | **数据增广**：将覆盖引导的模糊测试生成的输入并入神经测试训练集 | 通过传统模糊测试获取多样化、覆盖丰富的测试语句，扩充训练数据两倍。 | 多语言神经测试基准（包括新兴语言） |
| **⑳** | *We Have a Package for You! …* | **依赖推荐校验**：检测 LLM 生成代码中的“package hallucination” | 规模化生成代码、统计包名错误率、提出缓解策略（prompt 重写、检索校验）。 | 16 种 LLM、两种语言（Python/JS） |

**趋势解读**  
- **LLM 结合结构化约束**（②的路径约束、⑰的覆盖引导）已成为提升生成可靠性的主流做法。  
- **评估体系的成熟**：从定性访谈（⑦）到量化基准（⑭）再到大规模自动化分析（⑩、⑳），为结果可信度提供多层保障。  

---

## 4. 日志与异常检测  

| 篇号 | 题目 | 目标系统 | 关键创新 | 实验结果 |
|------|------|----------|----------|----------|
| **③** | *Multivariate Log‑based Anomaly Detection for Distributed Database* | 分布式数据库（多节点） | 首个 **多变量、多节点** 日志公开数据集；提出 **MultiLog**，基于全局多维日志建模。 | 在新数据集上提升约 12% 相对 SOTA（单节点日志） |
| **④** | *Uses of Active and Passive Learning in Stateful Fuzzing* | 有状态协议/系统 | 探索 **active / passive 学习**（状态机推断）在 **fuzzing** 中的三大用途：基准、实现差异发现、模糊器提升。 | 论述性论文，无具体实验；提供概念框架与潜在应用场景 |

**共同点**：均强调 **跨组件/跨节点信息结合** 对异常定位的价值；从单点日志转向 **全局视角**（③）或 **状态模型推断**（④），为后续的 **多模态安全检测** 打下基础。

---

## 5. 软件供应链与可复现性  

| 篇号 | 题目 | 研究对象 | 主要发现 |
|------|------|----------|----------|
| **⑦** | *An Industry Interview Study of Software Signing for Supply Chain Security* | 软件签名实践（18 位安全专家） | 归纳三类挑战（技术/组织/人为）；签名重要性认知分歧；外部安全事件显著影响采纳。 |
| **⑧** | *What do we know about Hugging Face? …* | **Hugging Face** PTM 注册表 | 通过 SLR 与量化验证，证实：① PTM 周转率远高于传统软件；② 文档质量与流行度强相关。 |
| **⑳** | *We Have a Package for You! …* | 代码生成 LLM 的 **package hallucination** | 统计公开的幻觉率；提出降低策略；强调此类错误是供应链威胁的全新向量。 |

**洞察**：  
- **供应链安全** 已从 **签名**、**文档质量**、**依赖推荐准确性** 三个维度同步展开，形成从 **入口防护**（签名）到 **生态健康**（文档、依赖）再到 **运行时风险**（幻觉）的闭环。  

---

## 6. 面向业务的自动化测试  

| 篇号 | 题目 | 业务场景 | 方法核心 |
|------|------|----------|----------|
| **⑫** | *Practical, Automated Scenario‑based Mobile App Testing* | 移动 App 场景测试 | **ScenTest**：从众包测试报告抽取 **事件知识图 (EKG)**，依据 GUI 图像理解生成场景驱动的测试脚本。 | 在真实 App 上发现 80+ Bug，显著超过基线。 |
| **⑮** | *Using Quality Attribute Scenarios for ML Model Test Case Generation* | ML 模型在系统中的质量属性（如安全性、可靠性） | 将 **QA 场景** 转为系统/模型级测试用例，集成于 **MLTE** 工具。 | 用户反馈显示能提前捕获集成/部署阶段的故障。 |
| **⑰** | *FuzzAug: Data Augmentation by Coverage‑guided Fuzzing for Neural Test Generation* | 神经网络生成的单元测试数据稀缺 | 用 **coverage
