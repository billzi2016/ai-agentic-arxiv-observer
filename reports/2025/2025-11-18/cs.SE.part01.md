# 2025-11-18 · cs.SE · Part 1/1

> 论文数：13 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑18 cs.SE 研究动态报告  

**数据来源**：当日 arXiv cs.SE 共 13 篇论文的标题与摘要（全文未公开）。本报告严格依据摘要内容撰写，未进行任何臆测或补充。  

---

## 一、热点方向概览  

| 序号 | 方向 | 涉及论文（标题） | 关键技术/概念 |
|------|------|------------------|--------------|
| 1 | **LLM‑驱动的代码/测试自动化** | *FlakyGuard*、*Keeping Code‑Aware LLMs Fresh*、*KTester*、*MermaidSeqBench*、*Technique to Baseline QE Artefact Generation*、*LLM‑Assisted Thematic Analysis* | 图结构化代码检索、增量微调、知识‑驱动提示、结构化图表生成基准、可量化的 QE 产出评估、定性研究协助 |
| 2 | **LLM + 日志/异常检测的净化与安全** | *LogPurge*、*Watchdogs and Oracles* | 规则增强的两阶段过滤、运行时验证（RV）与 LLM 的互补、预测式安全监控 |
| 3 | **面向安全/认证的过程与工具改进** | *A Practical Implementation of Customized Scrum‑Based Agile Framework*、*FHIRconnect* | Scrum 在 DO‑178C 环境下的深度裁剪、面向医疗的 openEHR↔FHIR 迁移 DSL |
| 4 | **人因与职业动机的实证研究** | *How Does Cognitive Capability and Personality Influence Problem Solving…*、*Why Do We Code?* | 认知推理测试、人格量表、Gioia 方法学、EPE 过程模型 |
| 5 | **基础设施自动化** | *Automatic Pipeline Provisioning* | CI 管线快速部署的概念化框架 |

> **总体趋势**：  
> 1. **LLM 在软件工程全链路的渗透**——从代码检索、单元测试生成、日志清洗、到需求/测试文档的质量基线，研究正从“使用 LLM”向“让 LLM 与软件工程过程深度共生”演进。  
> 2. **模型新鲜度与持续学习**——代码库频繁重构导致模型漂移，增量微调（Inc‑FT）和基于 **git‑diff** 的训练数据生成受到关注。  
> 3. **安全/可靠性 ↔ LLM** 的双向强化——将 LLM 用作规格抽取或异常模式识别的“前置”，并以 **Runtime Verification (RV)** 为“后盾”，形成安全闭环。  
> 4. **可评估基准与质量度量的系统化**——MermaidSeqBench、LLM‑as‑judge、以及 QE 产出度量技术，显示社区正试图摆脱“黑盒”评价，构建可复现、细粒度的评估体系。  
> 5. **人因与组织因素的再度聚焦**——在技术快速迭代的背景下，认知能力、人格特质以及动机模型被系统化研究，以指导教育、招聘与职业路径规划。  

---  

## 二、代表性工作详解  

### 1. LLM‑驱动的代码与测试自动化  

| 论文 | 任务场景 | 方法亮点 | 实验对象/数据 |
|------|----------|----------|----------------|
| **FlakyGuard: Automatically Fixing Flaky Tests at Industry Scale** | 修复生产环境中的不确定性单元测试（flaky test）。 | ‑ 将代码抽象为 **图结构**，利用 **选择性图遍历** 只抓取与 flaky test 最相关的上下文；<br>‑ 结合 LLM 生成根因解释与修复补丁。 | 真实工业仓库中的可复现 flaky test（数量未透露），修复成功率 **47.6 %**，开发者接受率 **51.8 %**。 |
| **Keeping Code‑Aware LLMs Fresh: Full Refresh, In‑Context Deltas, and Incremental Fine‑Tuning** | 使能 “代码‑到‑文件路径” 的 LLM 随代码库演进保持准确。 | ‑ 对比三大更新策略：① **Full Refresh**（全量再训练）；② **In‑Context Learning (ICL)** 注入 **git‑diff** 或 **英文摘要**；③ **Incremental Fine‑Tuning (Inc‑FT)**，并通过 **NEW:OLD** 混合防止灾难性遗忘；<br>‑ 提出 **alias‑aware evaluation**（正确计入重命名）和 **Forgetting Probe**（测量旧路径残留）。 | 四个热门项目：Flask、SQLAlchemy、Pandas、Poetry。Inc‑FT 在 **混合集** 上表现最佳；ICL 在 **训练不可得** 时提升新代码召回最快；Full Refresh 为上限。 |
| **KTester: Leveraging Domain and Testing Knowledge for More Effective LLM‑based Test Generation** | 自动生成单元测试，兼顾 **正确性** 与 **可维护性**。 | ‑ 静态分析抽取 **项目结构 + 使用知识** 供 LLM 使用；<br>‑ **测试域知识** 引导的 **测试案例设计** 与 **测试方法生成** 两阶段流水线；<br>‑ **多视角 Prompt**（覆盖不同测试启发式）+ **结构化模板**；<br>‑ 通过 **自动化正确性/覆盖率** 与 **人工可读性** 双重评估。 | 多个开源项目（具体项目未列明），在 **6 项关键指标** 中均优于基线，**执行通过率提升 5.69 %**，**代码覆盖率提升 8.83 %**，且生成更少的测试用例。 |
| **MermaidSeqBench: An Evaluation Benchmark for NL‑to‑Mermaid Sequence Diagram Generation** | 评估 LLM 将自然语言描述转为 **Mermaid** 时序图的能力。 | ‑ 构建 **132 条人审+LLM 合成** 的基准；<br>‑ 采用 **LLM‑as‑a‑judge** 对 **语法、激活链、错误处理、实用性** 四大维度进行细粒度评分；<br>‑ 对多种主流 LLM 进行横向对比，揭示模型间的 **能力鸿沟**。 | 基准公开，已对 **多种 SOTA LLM**（如 GPT‑4、Claude、Llama‑2 系列）进行实验，结果显示不同模型在 **结构完整性** 与 **错误恢复** 上差异显著。 |
| **Technique to Baseline QE Artefact Generation Aligned to Quality Metrics** | 自动化生成 **需求、测试用例、BDD 场景** 等 QE 产出并进行质量基线。 | ‑ 结合 **LLM 生成 → 逆向生成 → 基于 Rubrics 的迭代精炼**；<br>‑ 量化指标覆盖 **清晰度、完整性、一致性、可测性**；<br>‑ 通过 **逆向生成**（即从生成的产出再生成原始输入）提升低质量输入的纠正能力。 | 12 个项目实验，逆向生成的产出在 **质量指标** 上超过低质量输入，且在高质量输入下保持 **高标准**。 |
| **LLM‑Assisted Thematic Analysis: Opportunities, Limitations, and Recommendations** | 将 LLM 融入 **软件工程定性研究**（主题分析）。 | ‑ 通过 25 位 ISERN 资深研究者的 **工作坊+彩色画布** 方法，系统归纳 LLM 在 **开放编码、主题生成、审阅** 中的 **机会** 与 **局限**；<br>‑ 明确提出 **Prompt 素养**、**持续人工监督** 为保障研究严谨性的关键。 | 结论为 LLM 可提升 **效率** 与 **规模**，但不能取代 **研究者的解释权** 与 **偏差控制**。 |

#### 代表性贡献的对比与差异  

| 维度 | FlakyGuard | Keeping Code‑Aware LLMs Fresh | KTester | MermaidSeqBench | QE Artefact Technique |
|------|------------|------------------------------|--------|------------------|-----------------------|
| **核心创新** | 图结构化代码检索 + 只取相关上下文 | 系统化三类更新策略 + alias‑aware 评估 | 项目+测试域知识驱动的两阶段生成 + 多视角 Prompt | 人工‑LLM 双重构建的 **NL→Diagram** 基准 | 逆向生成 + Rubrics‑驱动的迭代精炼 |
| **目标** | 自动修复 flaky test | 维持代码‑路径检索模型新鲜度 | 生成高质量、易维护的单元测试 | 评估并推动 LLM 结构化图表生成 | 自动生成并可量化 QE 文档质量 |
| **实验焦点** | 工业真实 flaky test | 四大开源项目的文件路径查询 | 开源项目的测试覆盖率与可读性 | 多种 SOTA LLM 的 diagram 质量 | 12 项目 → 质量指标对比 |
| **优势** | 只取最相关代码，成功率提升 22 % | 在不同更新成本场景下提供最优选项 | 兼顾准确性、覆盖率、可维护性且生成更少 | 提供细粒度、可复现的 benchmark | 逆向生成助力低质量输入的纠错 |

---

### 2. LLM + 日志/异常检测的安全强化  

| 论文 | 任务 | 方法 | 实验 |
|------|------|------|------|
| **LogPurge: Log Data Purification for Anomaly Detection via Rule‑Enhanced Filtering** | 从 **混杂的日志流** 中自动抽取 **高质量的正常样本**，供异常检测模型训练。 | 两阶段过滤：① **LLM** 先剔除聚类异常模式并增强系统规则；② **Divide‑and‑Conquer** 将剩余污染区块拆解为子任务，再次使用第一阶段的 LLM+规则流程。 | 在 **两个公开数据集 + 一个工业数据集** 上去除 **98.74 %** 异常，保留 **82.39 %** 正常样本；相较最新无监督日志筛选方法，F1 **提升 35.7 % / 84.11 % / 149.72 %**（对应三套数据）。 |
| **Watchdogs and Oracles: Runtime Verification Meets Large Language Models for Autonomous Systems** | 为 **学习驱动的自主系统** 提供 **安全可信** 的运行时监控。 | 概念性 **RV ↔ LLM** 双向集成：<br>‑ RV 负责 **硬性安全守护**（形式化不变式监控、预测性违规预警）；<br>‑ LLM 辅助 **规格捕获、预测推理、处理不确定性**；<br>‑ 讨论 **认证路径** 与 **研究挑战**（如 LLM 的错误率、可解释性）。 | 以 **vision paper** 形式提出路线图，无实验；为后续学术与工业合作提供 **研究议程**。 |

**共性**：两篇工作均把 **LLM 视为“智能过滤/解释层”**，并通过 **形式化/规则** 的外壳消解 LLM 的不确定性。  

**差异**：LogPurge 实现了完整的 **两阶段流水线** 并提供了 **量化实验**；Watchdogs and Oracles 更侧重 **概念构建** 与 **安全认证** 的方法论探讨，为未来在 **自动驾驶、机器人** 等领域的实现提供框架。  

---

### 3. 面向安全/认证的过程与工具  

| 论文 | 研发背景 | 方法核心 | 实证结果 |
|------|----------|----------|----------|
| **A Practical Implementation of Customized Scrum‑Based Agile Framework in Aerospace Software Development Under DO‑178C Constraints** | DO‑178C（航空软件最高安全等级）要求 **严格的文档、独立验证**。 | 在 Scrum 基础上 **裁剪**：① 多学科 **Product Owner**；② **双重接受准则**（合规 + 功能）；③ **独立测试/文档团队**；④ **认证联络人**；⑤ 重复 Sprint 中的 **V&V** 活动。 | 与传统 Waterfall 项目对比：<br>‑ **总工作量** ↓76 %；<br>‑ **缺陷检测时间** ↓75 %；<br>‑ **缺陷修复时间** ↓78 %；<br>‑ **缺陷密度** ↓>50 %；<br>‑ 仍满足 **DAL‑A** 认证。 |
| **FHIRconnect: Towards a seamless integration of openEHR and FHIR** | 医疗信息系统中 **openEHR** 与 **HL7 FHIR** 的数据模型差异导致 **互操作性** 难题。 | 提出 **DSL + 开源执行引擎 (openFHIR)**：<br>‑ **三层架构**（抽象层、映射层、执行层）实现 **65 %** 映射复用；<br>‑ 支持 **国际 archetype** 的 **双向** 转换；<br>‑ 提供 **本地自定义** 扩展能力。 | 成功映射 **24** 国际 archetype → **15** FHIR profile，覆盖 **7** 临床领域；开源代码已发布，为社区提供 **标准化、可复用** 的转换工具链。 |

**趋势解读**  
- **过程敏捷化** 与 **高安全标准** 的融合正在从理论验证转向 **可量化、可复制** 的工业案例（如航空 Scrum）。  
- **领域特化语言 (DSL)** 成为 **跨标准互操作** 的关键手段，尤其在 **健康医疗**；开源引擎的出现预示 **社区驱动** 的标准化将加速。  

---

### 4. 人因、动机与职业路径研究  

| 论文 | 研究对象 | 关键发现 | 实际意义 |
|------|----------|----------|----------|
| **How Does Cognitive Capability and Personality Influence Problem Solving in Coding Interview Puzzles?** | 80 名受试者（40 专业从业者、40 学生） | ‑ **语法推理得分** 与 **编码面试表现** 正相关。<br>‑ **Conscientiousness** 与 **Openness** 为最强的正向人格预测因子；<br>‑ **Neuroticism** 与表现呈微弱负相关。 | 对 **教育**（加入结构化推理训练）与 **招聘**（人格测评）提供实证依据；暗示在面试场景中可以通过 **认知测试** 辅助甄选。 |
| **Why Do We Code? A Theory on Motivations and Challenges in Software Engineering from Education to Practice** | 15 位深度访谈对象（学生 + 在职工程师） | 提出 **Exposure‑Pursuit‑Evaluation (EPE) 过程模型**：<br>‑ 早期 **影响力曝光** 触发 **内在动机**；<br>‑ 非影响力曝光需要 **外在推动**（职业、认可）。<br>‑ **好奇心** 与 **避免其他选项** 为教育阶段特有动机；<br>
