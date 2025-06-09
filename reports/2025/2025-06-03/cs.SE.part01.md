# 2025-06-03 · cs.SE · Part 1/1

> 论文数：17 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑06‑03 cs.SE 当日研究动态报告**  
（共 17 篇论文，全部基于作者提供的标题与摘要撰写，未进行任何推断）

---

## 一、热点方向概览

| 方向 | 涉及论文 | 主要关注点 |
|------|----------|-----------|
| **LLM 在软件工程任务中的深度集成** | 1、4、7、9、10、14、15、16、17 | 自动化测试、代码编辑、单元测试生成、错误定位与修复、数据污染、检索增强生成（RAG）等 |
| **面向特定系统的可靠性与调试** | 2、5、6、12、13 | 向量数据库缺陷、用户态调试框架、BPMN→智能合约转换、研发协作、开源模型目录化 |
| **软件建模与方法论创新** | 3、4、12 | 文本 vs. 图形概念建模、计算思维在 LLM 推理中的引入、跨社区合作规范 |
| **公平性与伦理评估** | 14 | 大语言模型（LLM）在公平性检测中的系统化方法 |
| **智能合约与区块链工程** | 6、11 | BPMN 自动化转智能合约、Solidity 多目标代码生成 |

> **总体趋势**：  
> 1. **LLM 成为软件工程全链路的核心驱动力**——从需求建模、测试生成、代码编辑、错误定位到部署运维，几乎每个环节都有专门的 LLM‑enhanced 方法出现。  
> 2. **“工具+LLM”模式**日益成熟：利用图结构、元编程、元推理或多模型协同（如 Prompt Engineering、Speculative Decoding、Metamorphic Testing）来弥补 LLM 本身的局限（如 hallucination、局部推理慢）。  
> 3. **可靠性、可解释性与安全性**成为关注焦点：针对向量数据库、智能合约、调试框架、数据污染与公平性等进行系统化分析与基准构建，旨在为大规模部署提供可信依据。  
> 4. **跨学科协作与资源标准化**开始受到正式化倡议（如 R‑SER 合作十条、HF 模型目录），为后续工具生态与评价基准奠定基础。

---

## 二、代表性工作详解

### 1. LLM 驱动的 Web 应用自动化测试  
**论文**：Automated Web Application Testing: End-to-End Test Case Generation with Large Language Models and Screen Transition Graphs  

**核心贡献**  
- 将 **Screen Transition Graph (STG)** 与 **Large Language Models (LLMs)** 结合，自动生成覆盖复杂导航流程的测试用例。  
- 对 **表单填写** 引入 **State Graph**，能够捕捉条件表单的状态转移，自动产生 Selenium 脚本。  
- 提供 **完整的表单交互数据集**，用于评估表单交互测试的效果。  

**技术要点**  
- **图结构**提供全局导航视图，LLM 在此基础上进行自然语言到测试场景的映射。  
- **Selenium** 作为执行层，将 LLM 产生的指令转化为可运行的浏览器自动化脚本。  

**实验结果**  
- 在所建测试集上提升了 **测试覆盖率** 与 **鲁棒性**（具体数值未在摘要中给出），证明了图‑LLM 融合的有效性。

---

### 2. 向量数据库管理系统（VDBMS）缺陷实证研究  
**论文**：Toward Understanding Bugs in Vector Database Management Systems  

**核心贡献**  
- 首次对 **15 个主流开源 VDBMS**（共 1 671 条 bug‑fix pull request）进行手工分析。  
- 构建 **缺陷分类体系**（症状、根因、修复策略），发现 **5 大症状**，其中超过 **50% 为功能失效**。  
- 挖掘 **31 种重复出现的故障模式**，以及 **12 种常见的修复策略**，突出程序逻辑错误的重要性。  

**意义**  
- 为 VDBMS 的可靠性研究提供了系统化的 **经验数据** 与 **改进指引**，填补了向量检索系统缺乏可靠性模型的空白。

---

### 3. 文本 vs. “Thinging Machine”概念建模  
**论文**：Textual-Based vs. Thinging Machines Conceptual Modeling  

**核心贡献**  
- 对比 **纯文本描述**、传统 **图形化（UML 类图）** 与 **Thing‑Machine (TM)** 两种建模方式。  
- TM 建模以 **五大原子动作**（create、process、release、transfer、receive）以及 **时序特性** 为核心，可通过 **削减动作**（仅保留 create、process）降低图的复杂度。  
- 实验证明 TM 在 **模型简化、编辑效率** 方面优于传统图形化方法。  

**展望**  
- 期待专用 **TM 建模工具** 能进一步提升开发者的建模效率。

---

### 4. 将“计算思维”嵌入 LLM 推理  
**论文**：Computational Thinking Reasoning in Large Language Models  

**核心贡献**  
- 提出 **Computational Thinking Model (CTM)**，在 LLM 推理过程中显式加入 **分解、抽象、归约、仿真** 等计算思维步骤。  
- 通过 **实时代码执行** 与 **强化学习 (RL) 奖励**（鼓励问题简化、模块化规划、迭代验证），让 LLM 能 “思考” 并 **验证** 其答案。  

**实验**  
- 在 **代码生成** 与 **数学推理** 基准上，CTM 超越传统推理模型与工具增强基线，提升 **准确率、解释性、可推广性**（具体数值未披露）。  

**科普解释**  
- 传统 LLM 像“语言管家”，仅靠语言模式预测答案；CTM 像“程序员”，先把大题拆成小块，用代码实际跑一遍再确认答案，降低了“幻觉”风险。

---

### 5. libdebug：面向用户态的可编程调试库  
**论文**：Poster: libdebug, Build Your Own Debugger for a Better (Hello) World  

**核心贡献**  
- 提供 **Python API**，以 **用户态二进制** 为目标，实现 **可编程调试**（如自定义系统调用、断点处理）。  
- 与 **GDB** 对比，**系统调用/断点延迟** 中位数降低 **3‑4 倍**。  

**应用场景**  
- 软件工程、逆向工程、软件安全等需要 **自动化、快速调试** 的场景。  

---

### 6. BPMN → 智能合约的嵌套协同事务转换（TABS+）  
**论文**：Transforming Automatically BPMN Models to Smart Contracts with Nested Collaborative Transactions (TABS+)  

**核心贡献**  
- 在原有 **TABS** 框架基础上，引入 **BPMN 协同事务**（多个参与者的嵌套事务）自动识别与转换。  
- 自动生成 **Transaction Mechanism**，在合约层面保证 **事务属性**（原子性、一致性）。  
- 开发 **TABS+ 工具** 演示可行性，并提供 **成本估算**（未给出具体数值）。  

**意义**  
- 大幅降低开发者在 **多方协作业务** 上手写复杂 Solidity 事务代码的工作量。

---

### 7. EfficientEdit：面向代码编辑的 Speculative Decoding  
**论文**：EfficientEdit: Accelerating Code Editing via Edit‑Oriented Speculative Decoding  

**核心贡献**  
- 结合 **Speculative Decoding** 与 **编辑定位**，实现 **原始代码段复用** 与 **编辑内容的高质量草稿生成**。  
- 引入 **动态验证机制**，在保持生成质量的前提下实现 **10.38×–13.09×** 的解码加速，超越现有加速方案 **最高 90.6%**。  

**技术亮点**  
- **Edit‑Oriented Draft Model** 负责快速给出草稿；主模型在草稿上进行验证与修正，形成 **两阶段** 推理。  

---

### 8. 代码智能中的数据污染影响再评估  
**论文**：Rethinking the effects of data contamination in Code Intelligence  

**核心贡献**  
- 系统化划分 **四类污染场景**（input‑only、output‑only、unpaired、paired）并构建对应实验组。  
- 对 **RoBERTa、GPT‑2、LLaMA、StarCoder** 在 **代码翻译、生成、摘要** 三大任务上进行对比。  

**关键发现**  
- 对 **PLM**（预训练语言模型）而言，即使是 **paired污染** 也不显著提升性能，只有 **直接推理或小规模微调** 时才会出现污染效应。  
- 对 **LLM**（如 GPT‑4、LLaMA‑3）则在 **预训练+推理** 流程中对 **paired污染** 极为敏感，性能会被高估。  

**意义**  
- 打破“数据污染必然导致性能虚高”的传统认知，为 **代码模型评估** 提供更细致的实验设计参考。

---

### 9. 多代理 LLM 生成 JUnit 测试（CANDOR）  
**论文**：Hallucination to Consensus: Multi‑Agent LLMs for End‑to‑End JUnit Test Generation  

**核心贡献**  
- **CANDOR** 采用 **Prompt Engineering** 与 **多代理（Panel）协作**，将 **多个推理 LLM** 组织成讨论会，形成 **共识** 的单元测试 **断言（oracle）**。  
- 引入 **Dual‑LLM Pipeline**：一个负责生成详细推理，另一个负责压缩为结构化的断言评估，降低冗余输出。  

**实验结果**  
- 与 **EvoSuite** 同等代码覆盖率下，**Mutation Score** 明显更高；在 ** oracle 正确性** 上超越 **TOGLL**（基于微调的最先进方法） **≥ 21.1%**。  
- 通过 **消融实验** 验证了每个专用代理对整体质量的贡献。  

**科普说明**  
- 传统自动化测试工具往往只能产生 **回归** 测试（依据已有行为），而 CANDOR 通过 LLM 理解 **用户需求**，生成更贴近“预期行为”的断言。

---

### 10. 基于突变信息的 LLM 单元测试生成（MUTGEN）  
**论文**：Mutation‑Guided Unit Test Generation with a Large Language Model  

**核心贡献**  
- 将 **突变分数（Mutation Score）** 直接反馈进 **LLM Prompt**，引导模型有针对性地生成能够 **杀死突变体** 的测试用例。  
- 实现 **迭代生成**：每轮生成后评估剩余未杀死的突变体，再次提示 LLM 进行补充。  

**实验**  
- 在 **204 个被测代码**（两个基准）上，MUTGEN 在 **突变分数** 上显著超过 **EvoSuite** 与 **纯 Prompt** 方法。  
- 对不同 **突变算子** 的效果进行深入分析，指出 LLM 在处理某些算子时的局限性。  

**价值**  
- 将 **测试质量的硬指标**（突变分数）转化为 **生成式模型的学习信号**，提升了 LLM 生成测试的 **实际故障检测能力**。

---

### 11. 多目标优化的 Solidity 代码生成（PrefGen）  
**论文**：A Preference‑Driven Methodology for High‑Quality Solidity Code Generation  

**核心贡献**  
- 扩展 **Direct Preference Optimization (DPO)**，在训练/微调阶段加入 **区块链特有的度量**（Gas、Security）作为 **偏好目标**。  
- 构建 **四维评估指标**：Pass@k（功能正确性）、Compile@k（语法）、Gas@k（运行成本）、Secure@k（安全性）。  

**实验**  
- 在公开数据集上实现 **Pass@5 = 66.7%、Gas@5 = 58.9%、Secure@5 = 62.5%**，显著优于仅关注功能正确性的基线。  

**意义**  
- 证明 **多目标、度量驱动** 的微调方式可以在 **智能合约** 生成中同时兼顾 **可执行性、成本** 与 **安全**，为工业化部署提供更可靠的代码生成方案。

---

### 12. RSE 与 SE 研究者协作十条指南  
**论文**：Ten Simple Rules for Catalyzing Collaborations and Building Bridges between Research Software Engineers and Software Engineering Researchers  

**核心贡献**  
- 系统提炼 **10 条合作策略**（文化认知、目标共建、资源共享、机构支持等），帮助 **Research Software Engineers (RSE)** 与 **Software Engineering Researchers (SER)** 建立 **高效、可持续** 的合作关系。  

**价值**  
- 为 **学术‑工业跨界项目**、**开源工具共建** 提供组织层面的最佳实践，间接推动上述技术（如 libdebug、TABS+）的落地与评估。

---

### 13. Hugging Face 模型在软件工程任务中的目录化  
**论文**：Cataloguing Hugging Face Models to Software Engineering Activities: Automation and Findings  

**核心贡献**  
- 基于 **147 项 SE 任务**（从需求到运维）构建 **两阶段验证**（人工 + LLM 辅助），筛选出 **2 205** 个适用于 SE 的 **Pre‑Trained Models (PTMs)**。  
- 统计揭示：**代码生成/编码** 任务占比最高；**文本生成** 为主流 ML 任务；仅 **9.6%** 的模型报告基准成绩且多数低于 **50%**。  

**意义**  
- 为 **SE 从业者** 提供了 **模型选型指南**，并指出了 **文档透明度** 与 **评测缺失** 的生态痛点，为后续**标准化评估**提供基准。

---

### 14. GenFair：大语言模型公平性元测试框架  
**论文**：GenFair: Systematic Test Generation for Fairness Fault Detection in Large Language Models  

**核心贡献**  
- 采用 **等价划分、突变算子、边界值分析** 生成 **高多样性、真实感、交叉性** 的测试输入；通过 **元变换（Metamorphic Relations）** 产生跟随测试并比较 **语气（tone）** 差异，以检测 **公平性违规**。  
- 对 **GPT‑4.0** 与 **LLaMA‑3.0** 的实验显示 **Fault Detection Rate (FDR)** 分别达到 **0.73 / 0.69**，显著高于传统 **CheckList** 与 **ASTRAEA**（分别约 **0.54 / 0.39**）。  
- 在 **语法/语义多样性指标**（syntactic = 10.06, semantic = 76.68）以及 **连贯性**（syntactic = 291.32, semantic = 0.7043）上均领先。  

**价值**  
- 为 **LLM 部署** 前的公平性审计提供 **自动化、可扩展** 的方法，帮助企业与研究机构发现细粒度的 **交叉人口偏见**。

---

### 15. LLM 在自动程序修复（APR）上的通用性评估  
**论文**：Exploring Generalizable Automated Program Repair with Large Language Models  

**核心贡献**  
- 对 **13 种最新 LLM**（包括开源与闭源）在 **Java、JavaScript、Python、PHP** 四语言基准上进行 **横向评
