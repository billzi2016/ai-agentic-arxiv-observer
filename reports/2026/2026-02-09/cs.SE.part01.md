# 2026-02-09 · cs.SE · Part 1/1

> 论文数：14 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑09 cs.SE 研究动态报告**  
（共 14 篇论文）  

---

## 一、整体热点概览  

| 研究方向 | 代表性论文 | 核心关注点 |
|----------|------------|------------|
| **LLM 在软件工程全链路的渗透与评估** | ModARO、VibeRepair、Scylla、DeepQuali、Scrum‑LLM 调查、系统映射报告、Prompt vs Agent 可复现工作 | 代码生成/修复、需求质量评估、敏捷管理、系统性文献工作、自动化复现 |
| **上下文学习与检索** | SWE‑ContextBench、AIDev、ArkEval | 如何让编码代理在多轮任务中复用历史经验 |
| **程序修复与质量基准** | VibeRepair、ArkEval、Scylla、Software‑Testing‑at‑Network‑Layer | 规格驱动修复、网络层 API 质量、成本‑效率度量 |
| **软件架构与系统层面自动化分析** | ModARO、DRAGON、OSS 可持续性预测 | 微服务架构重建、超大规模仓库分类、项目生命周期建模 |
| **实验平台与数据集建设** | DRAGON 数据集、ArkEval 基准、AIDev 数据集、SWE‑ContextBench | 为后续研究提供可重复、规模化的基准资源 |

> **科普提示**：这些热点基本围绕“让 AI 能够更安全、更高效、更可解释地参与软件的设计、实现、维护和评估”。从“代码层面”到“项目层面”，从“单个模型”到“多代理体系”，研究者正尝试构建完整的“AI‑助力软件工程”生态。

---

## 二、主题深度拆解  

### 1. LLM 在软件工程全链路的渗透与评估  

#### 1.1 代码生成、自动修复与多代理评估  

| 论文 | 主要贡献 | 方法亮点 | 实验规模与关键结果 |
|------|----------|----------|-------------------|
| **VibeRepair: Specification Vibing for Automated Program Repair** | 首次把 **“行为规范”**（behavior‑specification）作为 APR 的核心中介，而非直接编辑代码。 | 1）将 buggy 代码翻译为结构化规范；2）对规范进行对齐与修复；3）基于修正后的规范再合成代码。<br>4）在困难案例上加入“按需推理”模块，可调用程序分析与历史 bug‑fix 证据，且控制成本。 | 在 **Defects4J v1.2** 修复 174 个 bug（比最强基线多 28，提升 19%），v2.0 修复 178 个（提升 23%）。在真实世界基准（训练期后收集）同样保持优势，证明了跨域泛化能力。 |
| **ArkEval: Benchmarking and Evaluating Automated CodeRepair for ArkTS** | 为 **HarmonyOS** 生态的 **ArkTS**（TypeScript 扩展）首次构建 **自动修复基准**。 | - 从华为官方仓库抽取 400+ 项目，经过多轮过滤得到 **502** 可复现 issue。<br>- 采用 LLM（Claude 等）生成测试并投票过滤，保证了高质量的可判定性。<br>- 使用检索增强的修复工作流评估 4 种最新 LLM。 | 实验显示现有 LLM 在低资源语言 **ArkTS** 上仍受限，修复成功率明显低于 Java/TS 基准，突显了 “低资源语言 → 自动修复” 的研究空白。 |
| **Scylla: Understanding the multi‑headed agentic daemon of the coding seas** | 提出 **Cost‑of‑Pass (CoP)**——实现“**付费得到一次正确解**”的量化指标，用于比较 **多代理、提示、工具链** 的成本‑效益。 | - 基于七层测试梯度（T0‑T6）进行 **结构化消融**，逐层加入 prompt、skill、tool、multi‑agent 等因素。<br>- 使用 **Claude Sonnet 4.5** 作为被测工具，评估者为同供应商的三种 LLM（Opus 4.5、Sonnet 4.5、Haiku 4.5），实现 **模型无关、CLI‑友好** 的评估框架。 | 结果表明 **增加架构复杂度并不一定提升质量**；在多数场景下，简约配置的 CoP 更低，提供了 **“复杂度 ≠ 效率”** 的经验法则。 |
| **Comparing AI Coding Agents: A Task‑Stratified Analysis of Pull Request Acceptance** | 对 **5 种主流 coding agent**（OpenAI Codex、GitHub Copilot、Devin、Cursor、Claude Code）在 **7,156** PR 中的接受率进行细粒度、时间序列比较。 | - 将 PR 按 **9 类任务**（文档、特性、修复等）分层；<br>- 计算 **每周接受率变化**，发现 **Devin** 为唯一呈正增长（+0.77 %/周）。 | 文档类 PR 的接受率最高（82.1 %），特性类最低（66.1 %），任务类型差异 **超出** 各 agent 之间的差异；说明 **任务属性是决定 AI 帮手效果的首要因素**。 |
| **AIDev: Studying AI Coding Agents on GitHub** | 构建规模最大的 **AI 生成 PR 数据集**：**932,791** Agentic‑PR，覆盖 5 种 agent、116,211 个仓库、72,189 位开发者。 | - 额外提供 **33,596** 高质量子集（星标 >100），并附带评论、审查、关联 issue 等元信息。<br>- 为后续 **AI 采纳、生产率、协作模式** 研究提供基准。 | 数据集已公开，可直接用于 **机器学习、社会技术分析、工具评测** 等多种研究方向。 |

**共性与趋势**  
- **从“生成代码”向“生成规范/上下文/评估”转变**：VibeRepair 把规范摆到中心，DeepQuali、Scrum‑LLM 调查把需求与管理放到 LLM 的使用场景里。  
- **成本与效率显式量化**：Scylla 的 CoP、Devin 的接受率增长、Prompt vs Agent 的成功率（31‑96 %）都在提供**可比的经济/时间指标**。  
- **数据驱动评测**：AIDev、SWE‑ContextBench、ArkEval、DRAGON 均提供 **大规模、可重复** 的基准，说明社区正从“单点实验”迈向“平台化评测”。  

#### 1.2 需求工程与敏捷管理  

| 论文 | 研究对象 | 关键发现 |
|------|----------|----------|
| **DeepQuali: Initial results of a study on the use of large language models for assessing the quality of user stories** | 使用 **GPT‑4o** 对两家小型公司项目的 user story 进行质量评估。 | - 专家对 **整体评分与解释** 的一致性高；<br>- 对细节评分的分歧提示 **专家经验仍是关键因素**；<br>- 受访专家认可该方法，但批评缺乏工作流集成。 |
| **Adoption of Large Language Models in Scrum Management: Insights from Brazilian Practitioners** | 70 名巴西从业者（其中 49 人活跃使用 Scrum，33 人使用 LLM 助手）。 | - 85 % 的受访者自评 **中高级** 熟练度，52 % 每日使用。<br>- 主要收益：**生产力提升 (78 %)、手工工作减少 (75 %)**。<br>- 主要风险：输出“几乎正确”(81 %)、**机密泄露 (63 %)**、**幻觉 (59 %)**。 |
| **On the Use of a Large Language Model to Support the Conduction of a Systematic Mapping Study** | 完成一次系统映射研究全流程的 LLM 支持实验（ChatGPT‑like）。 | - LLM 大幅压缩 **重复性任务** 的时间，并提升 **抽取标准化**。<br>- 代价是 **prompt 设计成本高、偶发幻觉、需人工验证**，尤其对经验不足的研究者影响显著。 |

**共性**：LLM 在需求与管理层面已经进入 **“辅助决策”** 阶段，但 **可靠性、隐私与工作流集成** 仍是瓶颈。  

#### 1.3 自动化可复现性  

| 论文 | 方法对比 | 成功率 |
|------|----------|--------|
| **Automating Computational Reproducibility in Social Science: Comparing Prompt‑Based and Agent‑Based Approaches** | - **Prompt‑based**：多轮、结构化 prompt 询问 LLM。<br>- **Agent‑based**：LLM‑驱动的自动化代理自行检查、修改代码并循环运行。 | - Prompt‑based 成功率 **31‑79 %**（随错误复杂度波动）。<br>- Agent‑based 成功率 **69‑96 %**，在所有复杂度层级均显著更高。 |

**趋势**：**Agent‑based 自动化** 已显示出在 **错误诊断、代码修复** 方面的优势；未来可能成为科研复现的标准助手。  

### 2. 软件架构与系统层面的自动化分析  

| 论文 | 研究问题 | 方法 / 工具 | 关键发现 |
|------|----------|------------|----------|
| **ModARO: A Modular Approach to Architecture Reconstruction of Distributed Microservice Codebases** | 如何在技术栈多样、仓库碎片化的微服务系统中实现 **可复用的架构重建**？ | - 引入 **extractor**（模块化抽取器）可针对任意技术编写并跨项目复用。<br>- 支持跨仓库聚合，集成 CI/CD。 | 在 **10 个开源微服务项目** 中成功重建架构，且在 **8 位业界从业者** 的用户研究中对 **可用性** 与 **效果** 均优于最先进基线。 |
| **Software Testing at the Network Layer: Automated HTTP API Quality Assessment and Security Analysis of Production Web Applications** | 系统层面的 **HTTP API 质量** 与安全隐患缺少统一检测手段。 | - 使用 **Playwright** 进行浏览器仪器化，收集 **108** HAR 文件（3 次独立运行）。<br>- 设计 **8 条 heuristic anti‑pattern 检测器**，生成 0‑100 的综合质量分。 | 质量分呈 **宽阈**：最简服务器渲染站点得 100，商业内容站点最低 56.8。<br>- **冗余请求** 与 **缺失缓存头** 各影响 **67 %** 的站点。<br>- **第三方依赖** 超过 20 %占比的站点占 **72 %**。 |
| **Predicting Open Source Software Sustainability with Deep Temporal Neural Hierarchical Architectures and Explainable AI** | 如何把 **OSS 生命周期** 看成多维度、随时间演化的过程，以更准确预测可持续性？ | - 结合 **表格特征 + 24 个月时间序列**，使用 **层次化深度时间神经网络** 完成 **多阶段分类**（对应不同协作/维护模式）。<br>- 加入 **XAI** 解释各特征对预测的贡献。 | 在大规模 OSS 数据集上 **≥94 %** 的整体准确率；解释性分析显示 **贡献活动** 与 **社区特征** 为最重要信号。 |
| **DRAGON: Robust Classification for Very Large Collections of Software Repositories** | 大规模仓库缺少 **README** 时如何仍实现高质量主题分类？ | - 完全基于 **文件/目录名称**（可选 README）构建轻量特征；<br>- 训练在 **825k** 仓库上，提供 **最大公开标签数据集**。 | F1@5 从 **54.8 %** 提升至 **60.8 %**；即使无 README，性能仅下降 **6 %**，错误多数为 “语义相近的误判”。 |

**共性**：  
- **跨层面、跨数据源的自动化** 成为主流：从 **微服务源码** 到 **网络层流量** 再到 **OSS 时间序列**，研究者均采用 **机器学习 + 轻量特征** 或 **行为规格** 的方式提升 **可解释性** 与 **可复用性**。  
- **数据稀缺性**（缺 README、低资源语言）不再是致命障碍，**结构化轻量特征** 与 **检索增强** 能显著缓解。  

### 3. 基准、数据集与评测平台建设  

| 资源 | 内容 | 规模 | 价值 |
|------|------|------|------|
| **SWE‑ContextBench** | 1,100 个 base task + 376 相关 task，跨 51 个仓库、9 语言，模拟 **上下文复用** 场景。 | 1,476 任务 | 首次量化 **上下文检索对编码 agents 效率/准确率** 的影响，明确 “好上下文 ≈ 高准确率、低成本”。 |
| **ArkEval** | 502 可复现的 ArkTS issue，配套 **LLM‑生成测试+投票** 流程。 |
