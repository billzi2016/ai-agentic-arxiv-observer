# 2025-09-07 · cs.SE · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑09‑07 cs.SE 研究动态报告  

**报告撰写原则**  
- 仅依据论文摘要内容撰写，严禁捏造信息。  
- 所有专有名词、模型、数据集、方法名称均保留英文原文。  
- 兼顾学术深度与科普易懂，力求每句话都携带实质信息。  

---

## Ⅰ. 当日热点方向概览  

| 方向 | 关键议题 | 代表论文 |
|------|----------|----------|
| **LLM‑驱动的代码生成与仓库级智能** | 如何突破 LLM 的上下文窗口限制，实现跨文件、跨项目的结构化代码补全与工具化服务。 | *GRACE*、*Code2MCP*、*Agentic Software Engineering* |
| **LLM 在特定行业/任务的自动化** | 面向 GIS、科学计算库、二进制安全补丁等专业场景评估或提升 LLM 能力。 | *GeoAnalystBench*、*Code2MCP*（科学领域库）、*Empirical Study of Code LLMs for Binary Security Patch Detection* |
| **LLM 与软件工程教育/需求工程** | 探索 LLM 在 RE 课堂教学中的作用、学生认知以及法律需求概念的系统梳理。 | *Students' Perception of LLM Use in Requirements Engineering Education*、*A Rapid Review Regarding the Concept of Legal Requirements in Requirements Engineering* |
| **预训练模型（PTM）作为新型软件依赖** | 将 PTM 视作“Software Dependencies 2.0”，分析其在开源项目中的复用、文档化与管理模式。 | *Software Dependencies 2.0* |
| **评估基准与测评框架** | 为 LLM 在特定领域提供可复现、经过专家验证的基准，推动科研社区统一评测。 | *GeoAnalystBench* |

> **整体趋势**：从“LLM 生成代码”向“LLM 与结构化代码图、工具协议、智能体协作共生”演进；同时出现针对行业任务的细化评估以及对 PTM 生态的系统化认识。  

---

## II. 代表性工作细分与核心贡献  

### 1. 代码生成与仓库感知的结构化方法  

| 论文 | 核心贡献 | 方法亮点 | 实验对象 / 数据集 |
|------|----------|----------|-------------------|
| **GRACE: Graph‑Guided Repository‑Aware Code Completion through Hierarchical Code Fusion** | 首次将 **多层次代码图**（文件结构、AST、调用图、类层次、数据流）与 LLM 融合，实现跨仓库代码补全。 | - **Hybrid Graph Retriever**：结合 GNN‑based 结构相似度与文本检索。<br>- **Graph Attention Re‑ranker**：优先保留拓扑相关子图。<br>- **结构融合机制**：在保持函数调用、继承等依赖的同时，将检索子图与局部上下文拼接输入 LLM。 | 使用 **DeepSeek‑V3** 作为底座 LLM，Benchmark 包括公开的仓库级代码补全数据集（如 CodeXGLUE‑Repo、CoNaLa‑Repo），在 **Exact Match (EM)** 与 **Edit Similarity (ES)** 上分别提升 **8.19% / 7.51%**。 |
| **Code2MCP: Transforming Code Repositories into MCP Services** | 提出了**自动化把 GitHub 项目转化为 Model Context Protocol (MCP) 服务**的完整流水线，解决了工具池构建的根本瓶颈。 | - **多 Agent 工作流**：代码分析 Agent、环境配置 Agent、工具函数设计 Agent、服务生成 Agent；<br>- **自我纠错循环**：通过运行时反馈动态调整生成的服务描述。<br>- **低人工干预**：仅需少量人为验证即可上线服务。 | 在 bioinformatics、数学、流体力学等**科学计算库**上成功部署，展示了对 **非传统 MCP 服务器**（即缺失的工具）填补能力。代码已开源。 |

**共性**：两篇均聚焦**“LLM + 结构化/工具化”**的融合，强调**检索+生成**的双阶段流程；区别在于 GRACE 侧重**代码补全的语义与结构对齐**，而 Code2MCP 侧重**把已有代码包装成统一的工具接口**（MCP）。两者都采用 **agent‑based** 或 **graph‑based** 机制来克服原始 LLM 的上下文限制。

---

### 2. LLM 在专业任务中的评估与提升  

| 论文 | 目标任务 | 方法/实验设计 | 关键发现 |
|------|----------|----------------|----------|
| **GeoAnalystBench: A GeoAI benchmark for assessing large language models for spatial analysis workflow and code generation** | 评估 LLM 在**空间分析工作流**（Python 代码）中的完整性与质量。 | - 50 条真实 GIS 任务（如空间关系检测、最优选址）。<br>- 评估维度：工作流有效性、结构对齐、语义相似度、**CodeBLEU**。<br>- 对比 **ChatGPT‑4o‑mini** 与 **DeepSeek‑R1‑7B** 等模型。 | 商业模型在 **有效性 95%**、**CodeBLEU 0.39** 上领先；开源模型仅约 **48.5%** 有效性、**0.272** CodeBLEU。空间推理任务仍是所有模型的薄弱环节。 |
| **Empirical Study of Code Large Language Models for Binary Security Patch Detection** | 探索 LLM 在 **二进制安全补丁检测**（SPD）中的潜力。 | - 构建 **19,448** 条二进制补丁数据（汇编 + 伪代码）。<br>- 评估 **19** 种代码 LLM（不同规模）。<br>- 两阶段实验：① 直接 prompting（表现不佳）② 微调（在伪代码上取得最佳）。 | 直接 prompting 不能识别安全补丁；经过 **伪代码** 微调后，模型表现显著提升，证明 **领域特化微调** 对二进制 SPD 必不可少。 |

**共性**：两篇都提供**严谨的任务基准**，并指出 **现有 LLM 在特定领域推理上仍有显著差距**。GeoAnalystBench 关注的是 **高层工作流** 与 **代码生成质量**，而二进制 SPD 则关注 **低层字节码语义**，二者一起描绘了从 **宏观业务流程** 到 **微观机器指令** 的全景评估需求。

---

### 3. 代理智能体在软件工程的系统化构想  

| 论文 | 提出内容 | 关键概念 | 预期影响 |
|------|----------|----------|----------|
| **Agentic Software Engineering: Foundational Pillars and a Research Roadmap** | 构建 **SE 3.0**——以 **智能代理** 为中心的目标导向软件工程范式。 | - **双模态**：SE for Humans ↔ SE for Agents。<br>- **四大支柱**（Actors、Processes、Tools、Artifacts）在两种模态下的不同实现。<br>- **工作台**：<br>  • **Agent Command Environment (ACE)**：人类指挥、审阅 **Merge‑Readiness Packs (MRPs)**、**Consultation Request Packs (CRPs)**。<br>  • **Agent Execution Environment (AEE)**：代理执行任务、在不确定时请求人类帮助。<br>- **Structured Agentic Software Engineering (SASE)** 视角下的协同流程。 | 为 **agent‑human 双向协作** 提供概念框架与研究路线图，推动从“代码生成”向**完整软件生命周期管理**的智能体化转变。对 SE 教育、工具研发、可信度评估都有长远影响。 |

此文是 **概念层面的开创**，与前两篇**技术实现**（GRACE、Code2MCP）形成呼应：一方面提供 **实现技术**（图检索、MCP 协议、Agent 框架），另一方面提供 **宏观治理模型**（双模态、工作台设计），共同指向 **Agentic SE** 的全栈愿景。

---

### 4. LLM 在需求工程教育及法律需求概念的梳理  

| 论文 | 研究对象 | 主要发现 |
|------|----------|----------|
| **Students' Perception of LLM Use in Requirements Engineering Education** | 179 名学生（两所大学、两类教学模式）对 RE 课堂中 LLM 的使用感受。 | - LLM 提升了需求获取、文档编写的**理解度**。<br>- 学生担忧 **学术诚信、过度依赖、AI 内容融入困难**。<br>- **个人任务**模式比 **团队 Agile 项目** 更易让学生感受到收益。 |
| **A Rapid Review Regarding the Concept of Legal Requirements in Requirements Engineering** | 文献快速综述，聚焦 **Legal Requirements (LRs)** 在 RE 研究中的概念与操作化。 | - 现有研究多把 LR 当作 **规范性**、但缺少统一定义。<br>- LR 常被视作 **功能或非功能需求**，特征是**模糊、复杂、频繁变更、与其他需求重叠**。<br>- 文献缺乏 **实证证据**，导致概念混乱与知识空白。 |

两篇虽侧重点不同（教学实践 vs. 概念理论），都反映出 **RE 领域对 LLM 与法律需求的认知尚在萌芽**，提示未来需要 **更系统的评估框架与实证研究**。

---

### 5. 预训练模型（PTM）作为新型软件依赖  

| 论文 | 研究目标 | 方法与发现 |
|------|----------|------------|
| **Software Dependencies 2.0: An Empirical Study of Reuse and Integration of Pre‑Trained Models in Open‑Source Projects** | 揭示在 OSS 项目中 **PTM** 的复用与管理现状，提出 **Software Dependencies 2.0** 概念。 | - 采用 **混合方法**：对 **PeaTMOSS** 数据集（28,575 个仓库）中的 **401** 个随机抽样仓库进行量化分析与质性访谈。<br>- 发现 PTM 常通过 **模型文件、配置文件、文档** 三类方式声明依赖，且 **复用流程** 包括 **下载、适配、微调、部署** 三个阶段。<br>- PTM 与传统库的交互模式表现出 **跨语言、跨框架耦合** 的新特征，潜在影响项目可维护性。 |

该工作为 **LLM/Eg.** 等大型模型在软件生态中的**依赖管理**提供了首批系统性洞察，呼应了 **Agentic SE** 中对 **工具/模型治理** 的需求。

---

## III. 新颖方法详解（技术实现层面）

| 方法 | 创新点 | 为什么重要 |
|------|--------|------------|
| **Hybrid Graph Retriever (GRACE)** | 将 **结构相似度（GNN）** 与 **文本相似度** 融合，利用 **图注意力网络** 重新排序。 | 超越单纯关键词检索，捕获代码的调用链、继承关系等深层语义，显著提升跨文件补全质量。 |
| **结构融合机制 (GRACE)** | 在 LLM 输入中保留 **子图拓扑**（函数调用、类层次），而非简单串联文本。 | 解决 LLM 只能处理线性序列的局限，使模型在生成代码时能够遵守原有依赖结构。 |
| **多 Agent 工作流 (Code2MCP)** | 四类专职 Agent 按**分析 → 环境 → 工具设计 → 服务生成**顺序协同，配合 **自我纠错循环**。 | 将庞大的开源代码库系统化转化为 **MCP** 服务，解决工具池匮乏的瓶颈，实现“一键式”服务化。 |
| **MCP (Model Context Protocol)** | 为 LLM 与外部工具交互提供统一的 **调用约定**（输入/输出、元数据）。 | 为 **Agentic SE** 的“工具调用”提供底层标准，促进不同模型、不同平台之间的互操作性。 |
| **Agent Command / Execution Environments (ACE / AEE)** | 明确划分 **人类指挥层** 与 **代理执行层**，并设计 **MRPs / CRPs** 作为信息交互载体。 | 让人机协作拥有可审计、可追溯的工作流，避免“黑箱”式的自动化，提升可信度。 |
| **二进制 SPD 微调 (Binary‑SPD)** | 通过 **伪代码** 表示将汇编层信息抽象化，再进行 **领域微调**。 | 伪代码保留逻辑结构，帮助 LLM 在缺乏源码的情况下学习安全补丁的特征，提升检测准确率。 |
| **软件依赖 2.0 结构化模型** | 将 **PTM** 看作 **“代码+行为”** 的复合资产，提出 **三阶段复用流水线**（下载、适配、微调）。 | 为 OSS 项目管理 PTM 提供概念框架，帮助开发者评估 **可维护性、版本兼容性** 等风险。 |

---

## IV. 实验与评估概览  

| 论文 | 数据集规模 | 关键指标 | 对比基线 |
|------|------------|----------|----------|
| GeoAnalystBench | 50 项真实 GIS 任务 | 工作流有效性、结构对齐、语义相似度、**CodeBLEU** | ChatGPT‑4o‑mini vs. DeepSeek‑R1‑7B |
| GRACE | 多公开仓库代码补全基准（如 CodeXGLUE‑Repo） | **Exact Match (EM)**、**Edit Similarity (ES)** | DeepSeek‑V3 + Graph‑RAG baselines |
| Code2MCP | 多个科学计算库（bioinformatics、数学、流体力学） | 成功部署的 MCP 服务数量、自动化程度（人工干预次数） | 手动包装 vs. 自动化管线 |
| Binary‑SPD | 19,448 条二进制补丁（汇编 & 伪代码） | 检测准确率、召回率、F1 | 传统二进制特征模型、未微调的 code LLM |
| Software Dependencies 2.0 | 401 个 OSS 项目（PeaTMOSS 抽样） | PTM 声明方式比例、复用阶段分布、模型间耦合度 | 无系统化分析的传统库依赖研究 |
| Agentic SE (概念路标) | — | 通过 **工作台原型** 展示的流程可行性 | 传统 Human‑Centric SE 流程 |

> **实验趋势**：评测从“单一代码片段准确率”向 **工作流完整性**、**跨文件结构一致性**、**领域特化性能**扩展；同时出现 **大规模真实任务基准**（GeoAnalystBench）和 **二进制安全** 这类过去鲜有数据集的创新。

---

##
