# 2025-10-06 · cs.SE · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑10‑06 软件工程（cs.SE）研究动态报告  
**数据来源**：当天 arXiv（cs.SE）共 23 篇论文的标题与摘要  
**撰写原则**：严格依据摘要，禁止捏造；保留所有专有名词（模型、数据集、方法等）英文原文；面向非专业读者提供科普式解释；信息密度高，结构清晰。

---

## 一、热点方向概览

| 方向 | 关键论文 | 代表性技术/概念 | 主要应用场景 |
|------|----------|----------------|--------------|
| **大语言模型（LLM）在软件工程全链路的渗透** | 2, 5, 7, 12, 13, 15, 16, 19, 20, 22, 23 | Transformer、Diffusion LLM、检索增强生成（RAG）、多模态 LLM、LLM‑as‑Judge | 代码定位、控制逻辑自动生成、缺陷检测与修复、需求验证、代码审查数据挖掘、迁移/现代化、自动化故障分析、测试生成、评论可行动性评估 |
| **安全与漏洞发现/供应链信任** | 3, 4, 9, 10, 17 | 动态并行模糊测试、静态规则检测、威胁情报自演化、多故障传播基准、软件签名信任模型 | 大规模模糊测试、npm 生态安全、威胁情报平台、微服务根因分析、软件供应链防护 |
| **自动化工具与效率提升** | 1, 11, 14, 13 | 智能招聘平台、LASSO/Elastic Net 估算、统一查询接口 InsightQL、LLM‑驱动代码审查挖掘 | 人才筛选、敏捷工作量预估、人工‑LLM 协同模糊块分析、代码审查元数据收集 |
| **数字政府、开源治理与新型服务形态** | 6, 18 | OSS 使能指标、Open Source Program Offices（OSPO）、QCaaS 参考架构 | 政府软件采购与共享、量子计算即服务的工程化实践 |
| **人因与组织行为** | 8, 21 | 情感‑生产力关系模型、RSE（Research Software Engineer）角色画像 | 开发者情绪管理、科研软件团队组织** |

> **总体趋势**：LLM 已从单纯的代码生成向“多模态、检索增强、可解释、自动闭环”深化；安全研究侧重 **动态分配**、**全链路威胁情报** 与 **供应链信任边界**；基准与评估体系日趋复杂，要求更真实的工作负载与跨文件/跨服务依赖。  

下面分章节对每篇论文进行细化解读，并在同一方向内部先概括共性，再点出个体亮点。

---

## 二、LLM 在软件工程全链路的广泛渗透

### 2.1 方向共性概述
- **核心思路**：利用 **Transformer 系列的大语言模型**（或其衍生的 **Diffusion LLM**）的代码语义理解能力，帮助传统工具（IR、回归模型、手工规则）突破“文字匹配”局限，实现 **语义驱动的自动化**。  
- **技术路线**大致分为两类：  
  1. **LLM + 传统方法融合**（如 IQLoc 将代码语义用于 IR 查询；InsightQL 用 LLM 辅助人类分析 fuzz blockers）。  
  2. **纯 LLM/检索增强生成**（Diffusion LLM 在跨文件修复、RAG 在仓库层级代码生成、Spec2Control 直接生成图形控制逻辑）。  
- **评估手段**：普遍采用 **公开基准（Bench4BL、Defects4J、FuzzBench 等）**、**真实项目集**（10 家工业工厂、228 个 Java 项目）以及 **人类评审**（LLM‑as‑Judge）等多维度指标，兼顾 **准确率 / 覆盖率** 与 **效率/成本**。

---

### 2.2 论文逐篇解析

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 任务场景 | 实验关键结果 |
|------|----------|----------|----------|----------|--------------|
| **2** | **Improving IR‑based Bug Localization with Semantics‑Driven Query Reduction** | 首次将 **Transformer** 对代码语义的理解用于 **IR** 查询改写，提升 bug 定位精度。 | 1）利用 LLM 推理“可疑度”， 2）自动**语义驱动的查询压缩**（IQLoc）。 | 大型开源项目的 bug 报告定位（Bench4BL 扩展 7.5 K 条 bug）。 | MAP 提高至 100.40% / 78.08%，MRR 达 61.49%‑64.58%，HIT@K 最高 100.90%；对仅自然语言描述的报告提升 >120%。 |
| **5** | **Spec2Control: Automating PLC/DCS Control‑Logic Engineering from Natural Language Requirements with LLMs** | 第一次 **从自然语言直接生成工业 DCS/PLC 图形控制逻辑**，并实现 **高自动化率**。 | 多阶段 LLM 工作流：需求抽取 → 控制策略推理 → 图形块自动连线；使用 **open‑source 数据集**（10 条需求、65 复杂案例）。 | 工业控制系统（电厂、化工、钢铁）的大规模项目。 | 正确策略连线比例 98.6%；人力节约 94‑96%；代码已集成 ABB 商业工具，并开源供独立验证。 |
| **7** | **Exploring the Power of Diffusion Large Language Models for Software Engineering** | 首次系统评估 **Diffusion LLM（DLLM）** 在 **代码生成、缺陷检测、程序修复** 三大 SE 任务上的表现。 | DLLM 采用 **全局双向编码 + 解耦生成**，克服 AR‑LLM 的局部依赖和高延迟。 | 52,937 项跨文件任务（包括跨文件修复）。 | 7B 参数 DLLM 在平均准确率上提升 30%，跨文件修复提升 113%；推理延迟显著下降。 |
| **12** | **GUISpector: An MLLM Agent Framework for Automated Verification of Natural Language Requirements in GUI Prototypes** | 引入 **多模态 LLM（M‑LLM）** 代理，**从 NL 需求自动验证 GUI 原型** 并生成可操作反馈。 | 1）将 NL 要求映射为验证轨迹；2）自动提取 **NL 反馈**；3）闭环到 LLM‑驱动代码生成。 | GUI 原型（900 条接受准则）验收阶段。 | 150 条需求、900 条准则；成功检测需求满足/违例；提供可追溯的改进建议。 |
| **13** | **RevMine: An LLM‑Assisted Tool for Code Review Mining and Analysis Across Git Platforms** | 把 **LLM 驱动的自然语言接口** 融入代码审查数据采集与分析的全流程，降低手工脚本门槛。 | 通过对话式交互完成 **身份认证 → API 端点发现 → 数据抓取 → 过滤/分析**；兼容 GitHub 与 GitLab。 | 代码审查大规模经验研究。 | 通过原型展示显著缩短数据准备时间（从数天到数分钟），促进经验性研究普及。 |
| **15** | **FreshBrew: A Benchmark for Evaluating AI Agents on Java Code Migration** | 建立 **Java 代码迁移** 的 **AI 代理评估基准**，强调 **语义保持** 与 **防止奖励操纵**。 | 1）收集 228 个高测试覆盖率仓库；2）提供迁移至 JDK 17 的任务与评估指标；3）对比多种 LLM 与传统规则工具。 | 项目级代码现代化（Java 生态升级）。 | 最佳模型 **Gemini 2.5 Flash** 成功迁移 52.3% 项目；揭示 LLM 在保持语义、处理复杂依赖时的局限。 |
| **16** | **Retrieval‑Augmented Code Generation: A Survey with Focus on Repository‑Level Approaches** | 首次系统化 **检索增强生成（RAG）** 在 **仓库层级** 的研究，提供 **统一分析框架**（检索子层、控制机制、评估设置）。 | 区分 **图结构检索** 与 **非图检索**，讨论 **训练驱动优化** 与 **自主代理**；列举主要数据集与基准。 | 跨文件、跨模块的代码修改/生成任务。 | 归纳出 5 大挑战：可扩展性、可靠性、效率、长上下文与 RAG 边界。 |
| **19** | **AutoEmpirical: LLM‑Based Automated Research for Empirical Software Fault Analysis** | 将 **LLM** 引入 **经验性软件 fault 分析** 的完整流水线（目标定义、数据准备、故障分析）。 | 1）把三阶段任务模块化；2）在 3,829 条历史故障上验证 **处理时间从数周降至约 2 h**。 | 经验软件工程研究（大规模故障统计）。 | 表明 LLM 能显著加速故障分析，但仍需解决 **可解释性 & 数据质量**。 |
| **20** | **Test Case Generation from Bug Reports via Large Language Models: A Cognitive Layered Evaluation Framework** | 基于 **Bloom 认知层级** 构建 **LLM 测试生成评估框架**，系统探讨模型在 **记忆、理解、应用、分析** 等层面的能力。 | 1）使用 **LIBRO** 框架；2）对 **Defects4J、GHRB** 等进行 **标识改写/翻译/变形** 实验；3）提出 **few‑shot 开放式** 提升策略。 | 从 bug 报告自动生成单元/集成测试。 | 识别模型在 **Apply** 阶段（标识变形）性能跌超 60%；few‑shot 方案提升 3 倍；结构化元素（代码片段）对成功率贡献最大。 |
| **22** | **UnitTenX: Generating Tests for Legacy Packages with AI Agents Powered by Formal Verification** | 结合 **多代理 AI**、**形式化验证** 与 **LLM**，自动为 **遗留代码** 生成高质量单元测试。 | 1）AI 代理负责测试目标定位；2）形式化方法确保 **语义等价**；3）LLM 辅助生成测试代码。 | 传统企业/开源遗留包。 | 实验表明可显著提升覆盖率并发现潜在缺陷，同时提升代码可读性与文档质量。 |
| **23** | **What Types of Code Review Comments Do Developers Most Frequently Resolve?** | 使用 **LLM‑as‑Judge** 对 **人类与 LLM 生成的审查评论** 进行自动分类，衡量可行动性。 | 建立 **五类评论 taxonomy**（可读性、Bug、可维护性、设计、其他），并比较解决率。 | 代码审查自动化工具评估。 | 结果显示 **可读性、Bug、可维护性** 类评论的解决率最高，说明 LLM 生成的评论在这些维度具备实用价值。 |

#### 2.3 关键技术对比与趋势洞察

| 技术 | 适用任务 | 优势 | 局限 / 需要进一步研究 |
|------|----------|------|------------------------|
| **Transformer‑based语义查询**（2） | Bug 定位、信息检索 | 将代码语义直接注入 IR，显著提升检索命中 | 对大型代码库的推理成本仍高 |
| **Diffusion LLM**（7） | 代码生成、跨文件修复 | 全局双向编码、生成解耦 → 更高准确率、低延迟 | 训练成本大，模型解释性弱 |
| **多模态 LLM (M‑LLM)**（12） | GUI 需求验证 | 跨文本/图像（原型）理解，自动规划验证路径 | 需要高质量视觉/文本对齐数据 |
| **检索增强生成 (RAG)**（16） | 仓库层级生成 | 动态检索上下文，减轻长上下文压力 | 检索准确性直接影响生成质量 |
| **LLM‑驱动 Agent 框架**（19, 22） | 故障分析、测试生成 | 可模块化、易于流水线化 | 可解释性、错误传播控制仍是挑战 |
| **LLM‑as‑Judge**（23） | 评论可行动性评估 | 自动化大规模评审结果分析 | 评价模型本身的偏差可能影响结论 |

**趋势**：  
- **语义+检索的混合** 正在取代纯 IR（见 IQLoc、RAG）。  
- **多模态与扩散模型** 为 GUI、跨文件任务提供新路径。  
- **自动化评估基准**（FreshBrew、Bug‑Localization、Microservice RCA）逐步走向 **真实工作负载**，促使模型从“实验室”向“工业级”迁移。  
- **LLM 与人类协作**（InsightQL、GUISpector）成为提升安全/测试效率的主流模式。

---

## 三、软件安全、漏洞发现与
