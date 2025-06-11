# 2025-06-04 · cs.SE · Part 1/1

> 论文数：24 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑04 计算机软件工程（cs.SE）每日研究动态报告  

**总体概览**  
本日共收录 **24 篇** 论文，围绕 **LLM（大语言模型）在软件工程全链路的渗透**、**软件供应链安全**、**跨语言代码生成与检索**、**自动化调试/测试/维护**、以及 **新兴业务场景（区块链、文化遗产、Lean 4）** 等热点展开。可以看到三大趋势：

1. **“LLM + 结构化/外部知识”** 成为提升准确性、可解释性和成本效益的主流思路，例如结合概率模型、外部记忆、检索增强（RAG）或知识图谱。  
2. **开源模型的闭环提升**：通过**推理迁移、强化学习、细调数据集**等手段，显著缩小与闭源商业模型的性能差距。  
3. **从单一语言向多语言/跨语言迁移**：跨语言检索增强代码生成、设计模式检测以及多语言特征树构建等方向开始出现系统化的数据集与方法论。  

下面按照研究主题分块，先概括共性，再逐篇详述每篇工作的核心贡献、技术亮点、实验对象及潜在应用价值。文中所有模型、数据集、方法名称均保留原文（英文）不做翻译，便于技术检索。

---

## Ⅰ. 逆向工程、二进制分析与智能化支持  
### 1. 代表性工作  

| 编号 | 题目 | 核心贡献 | 方法特点 | 实验/评估 | 适用场景 |
|------|------|----------|----------|-----------|----------|
| **[1]** | Beyond C/C++: Probabilistic and LLM Methods for Next-Generation Software Reverse Engineering | 提出**概率二进制分析 + 微调 LLM** 的混合框架，针对 **Rust、Go、Mojo** 等新兴系统语言的二进制进行逆向 | - 用概率模型捕捉不确定性 → 更稳健的推理<br>- LLM 负责上下文感知的语义推断，突破传统基于 C/C++ 的启发式 | 论文为“proposal”，未给出完整实验，但提供了概念验证思路 | 逆向工程、恶意代码分析、二进制审计、补丁生成等 |

### 2. 关键技术趋势  
- **不确定性建模**：传统符号执行往往在信息缺失时直接失败，本文用**概率推断**提供置信区间，降低 “hallucination”。  
- **LLM 微调**：针对二进制的语义信息进行专门训练，使模型能够“阅读”汇编指令的高级语义。  
- **语言多样化**：从单一的 C/C++ 迁移到 Rust/Go/Mojo，预示逆向工具链必须兼容更丰富的 ABI 与编译特性。

---

##Ⅱ. 软件供应链安全与 SBOM（Software Bill of Materials）  
### 1. 代表性工作  

| 编号 | 题目 | 核心贡献 | 主要发现 | 研究方法 |
|------|------|----------|----------|----------|
| **[2]** | Software Bill of Materials in Software Supply Chain Security – A Systematic Literature Review | 对 **40 篇** 论文进行系统性综述，明确 SBOM 在 **漏洞管理、透明度、组件评估、风险评估、供应链完整性** 五大应用场景的价值 | - 采纳壁垒包括生成工具、隐私、标准化、分发成本等  <br>- 将这些壁垒映射到 **ISO/IEC 25019:2023** 的质量‑in‑use 模型，发现 **可信度、可用性、适用性** 是主要缺口 | 文献计量 + 质量模型映射，未做实验实现 |

### 2. 发展趋势与建议  
- **自动化生成 & 标准统一**：需研发语言无关、成本低的 SBOM 生成工具。  
- **机器学习赋能**：文献中缺少 ML 用于 SBOM 评估的案例，预示后续可以用 **LLM、图模型** 来自动化组件风险分析。  
- **安全监管与合规**：ISO/IEC 25019:2023 成为评估框架，对企业合规路径提供了标准化参考。

---

##Ⅲ. 跨语言检索增强代码生成（RACG）与多语言代码分析  
### 1. 共同挑战  
- 传统 RACG（Retrieval‑Augmented Code Generation）大多聚焦单语言，跨语言迁移时 **知识转移不均**，受 **语言亲缘关系** 与 **LLM 预训练语料多样性** 影响。  
- 代码内部的自然语言注释在检索增强时的作用被 **代码专用检索器** 大幅削弱。

### 2. 代表性工作  

| 编号 | 题目 | 数据集 / 实验 | 关键发现 |
|------|------|----------------|----------|
| **[3]** | Across Programming Language Silos: A Study on Cross-Lingual Retrieval‑augmented Code Generation | 构建 **13‑语言、≈14k 条实例** 的跨语言 RACG 数据集（公开 GitHub） | ① 直接注入不易实现知识迁移 ② 迁移效果受语言亲缘度和 LLM 预训练覆盖度决定 ③ 代码专用检索器削弱自然语言信息 |

| 编号 | 题目 | 核心贡献 | 方法概述 |
|------|------|----------|----------|
| **[9]** | Multi‑Language Detection of Design Pattern Instances | 提出 **DP‑LARA**，利用 **LARA** 框架的 **虚拟 AST**（统一多语言抽象语法树）实现 **Java 与 C/C++** 的设计模式检测 | - 虚拟 AST 抽象跨语言共同特征 <br>- 实验证明跨语言检测性能不受影响，兼容性好  |
| **[13]** | Automatic Multi‑level Feature Tree Construction for Domain‑Specific Reusable Artifacts Management | 用 **FTBUILDER** 自动在 Linux 发行版生态中构建 **多层特征树**，核心是 **LLM 生成特征摘要** + 聚类 | - 通过三阶段（爬取‑聚类‑LLM 摘要）实现全自动 <br>- 相比官方树提升 **Silhouette + 9%**、**GValue + 11%**，并显著降低人工时间 |

### 3. 趋势解读  
- **统一抽象层（Virtual AST / Feature Tree）+ LLM**：可在多个语言之间共享语义信息，降低语言耦合成本。  
- **跨语言检索语料质量关键**：未来需要 **多语言、跨语言代码库** 的大规模索引，支持检索增强的多语言模型。  

---

##Ⅳ. LLM‑驱动的调试、错误定位与缺陷修复  
### 1. 共同点  
- 采用 **LLM 进行故障定位/修复** 已成为热点，**外部记忆 / 项目上下文**、**RAG**、**强化学习** 为提升效能的关键手段。  
- 大多数工作在 **Defects4J**、**工业日志**、**CI/CD 失效数据** 上做基准评测，展示 **时间/成本显著降低**。

### 2. 代表性工作  

| 编号 | 题目 | 创新点 | 实验结果（基准） |
|------|------|-------|------------------|
| **[4]** | Improving LLM‑Based Fault Localization with External Memory and Project Context | **MemFL**：外部记忆（项目静态摘要 + 动态调试迭代）+ 三步定位流程 | 在 Defects4J 上 **定位率提升 12.7%**，执行时间 **仅 21%**，API 成本 **33%**，复杂项目提升 **27.6%** |
| **[5]** | LogSage: An LLM‑Based Framework for CI/CD Failure Detection and Remediation with Industrial Validation | 完整端到端框架（噪声过滤 → 结构化诊断提示 → RAG‑驱动修复 + 工具调用） | 367 条 GitHub CI/CD 失效案例：**精度 > 98%**、**召回 near‑perfect**、F1 提升 **38%**；ByteDance 线上一年处理 **1.07M** 次，整体精准度 > 80% |
| **[11]** | Boosting Open‑Source LLMs for Program Repair via Reasoning Transfer and LLM‑Guided Reinforcement Learning | **Repairity** 三阶段：闭源模型推理轨迹抽取 → 开源模型有监督微调 → LLM‑guided RL 细化 | 在多基准上让 **Qwen2.5‑Coder‑32B‑Instruct** 性能提升 **8.68%**，与闭源 **Claude‑Sonnet3.7** 差距从 **10.05% → 1.35%** |
| **[12]** | VisCoder: Fine‑Tuning LLMs for Executable Python Visualization Code Generation | 构建 **VisCode‑200K**（200K 条代码‑指令‑渲染对，含 45K 多轮纠错对话）并在 **Qwen2.5‑Coder‑Instruct** 上微调 | 在 **PandasPlotBench** 上超越开源基线，逼近 **GPT‑4o‑mini**；通过自我调试协议验证迭代修正能力 |
| **[14]** | CETBench: A Novel Dataset constructed via Transformations over Programs for Benchmarking LLMs for Code‑Equivalence Checking | 首个专注 **代码等价性检查** 的数据集，基于 **随机代码变换** 生成正负样本 | 发现即便是轻微变换也导致 SOTA LLM 性能骤降；提供 **微调方案** 显著提升等价性判断 |
| **[18]** | Characterizing Multi‑Hunk Patches: Divergence, Proximity, and LLM Repair Challenges | 建立 **HUNK4J**（372 个多块补丁）以及 **hunk divergence**、**spatial proximity** 两大度量 | 6 种 LLM 在高 divergence / 分散补丁上成功率明显下降，最分散 **Fragment** 类全失效，提示需 **divergence‑aware** 修复策略 |
| **[20]** | Leveraging Reward Models for Guiding Code Review Comment Generation | **CoRAL**：利用强化学习 + 奖励模型，奖励依据（语义相似度 + 可被二级模型实现） | 与最新基线相比，在评论质量与可用性上均有显著提升（量化指标未给出） |
| **[22]** | DCE‑LLM: Dead Code Elimination with Large Language Models | 小模型 **CodeBERT + attribution‑based 行选择器** → LLM 生成解释与补丁 | **F1 > 94%**（未使用） 对比 **GPT‑4o** 提升 **30%**，支持多语言，自动化程度高 |
| **[21]** | BINGO! Simple Optimizers Win Big if Problems Collapse to a Few Buckets | 发现 SE 多目标优化数据往往只占 **4,096** 中极少 *bucket*，提出 **LITE / LINE** 简单随机选择器，实现 **10,000 倍** 加速 | 超越复杂优化器（如 **DEHB**）的效果，提示在实际 SE 场景可采用极简方法 |

### 3. 综合趋势  
- **外部记忆+项目上下文**（MemFL）显著提升定位精度，表明 **工程化知识** 对 LLM 仍是关键增强点。  
- **RAG 与检索增强**（LogSage）在实际工业流水线中已实现 **规模化部署**，验证了 LLM 在 DevOps 场景的可行性。  
- **闭源模型推理迁移**（Repairity）和 **强化学习奖励模型**（CoRAL）为 **开源 LLM** 提供了高效的“追赶”路径，降低了对商业模型的依赖。  
- **多块补丁**（HUNK4J）和 **代码等价性**（CETBench）两个新数据集揭示了 **现有 LLM 在跨文件、跨变换情境下的局限**，未来需要 **结构化推理** 与 **全局语义一致性** 的新方法。

---

##Ⅴ. 业务流程管理、行业案例与人机协同  
### 1. 代表性工作  

| 编号 | 题目 | 场景 | 方法亮点 | 价值主张 |
|------|------|------|----------|----------|
| **[6]** | From Theory to Practice: Real‑World Use Cases on Trustworthy LLM‑Driven Process Modeling, Prediction and Automation | 包含 **制造业、药物安全、可持续纺织、BPMN 设计** 四大行业 | - LLM + **不确定性感知可解释 ML** <br>- 对话式 BPMN 设计 <br>- 知识图谱增强的药物安全监控 | 强调 **透明‑效率、通用‑专化、人与 AI 的协同** |
| **[16]** | A Reference Architecture for Gamified Cultural Heritage Applications Leveraging Generative AI and Augmented Reality | 文化遗产的 **游戏化 + AR** 交互 | - 生成式 AI 为 **自适应叙事** 与 **个性化内容** 提供动力 <br>- AR 实现 **沉浸式、位置感知** 体验 | 为文博数字化提供 **可扩展、模块化** 框架 |
| **[19]** | On the Practices of Autonomous Systems Development: Survey‑based Empirical Findings | 对 **自主系统** 开发实践进行首次长期追踪调查 | - 关注 **模型驱动软件工程（MBSwE）**、复用、V&V <br>- 通过 2019 与 2024 两轮问卷对比，洞察行业演进 | 为学术与企业提供 **现状基准**，指导后续方法研发 |
| **[23]** | Research and Analysis of Employers' Opinion on the Necessary Skills that Students in the Field of Web Programming Should Possess | 探讨 AI 时代 **Web 开发人才需求** 变化 | - 通过雇主调研识别 **框架/库使用** 与 **基础原理** 的权衡 | 为高校课程改革提供 **数据支撑** |

### 2. 关键趋势  
- **LLM 结合不确定性建模**（[6]）为关键业务流程提供 **审计与可解释性**，符合监管要求。  
- **生成式 AI 与沉浸式技术**（AR）结合形成 **新型交互体验**，预示文博、教育等领域的软硬件融合将加速。  
- **行业调研与需求分析**（[19]、[23]）提醒研究者关注 **实际工程流程、标准与人才供给**，避免技术脱离需求。

---

##Ⅵ. 区块链智能合约与自动化工具  
### 1. 工作概览  

| 编号 | 题目 | 创新点 | 实验/评估 | 应用意义 |
|------|------|--------|-----------|----------|
| **[8]** | Automated Mechanism to Support Trade Transactions in Smart Contracts with Upgrade and Repair | 基于 **BPMN→Smart Contract** 的 **多层嵌套交易** 机制，新增 **合同修复** 流程（TABS+R） | 在原有 **TABS+** 基础上扩展，实现 **事务层级回滚/修复** | 为金融/供应链区块链提供 **可演化、可修复** 的合约框架 |
| **[10]** |
