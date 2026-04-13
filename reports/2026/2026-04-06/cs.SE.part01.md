# 2026-04-06 · cs.SE · Part 1/1

> 论文数：16 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑04‑06 cs.SE 研究动态报告  

**总体概览**  
本日收录的 16 篇论文集中展现了 **LLM 在软件工程全链路的渗透与深化**：从源代码迁移、自动修复、微服务测试、统计/金融系统实现，到代码安全、数值稳定性、能耗优化以及工程治理，都出现了以 **“安全、可靠、可审计、可扩展”** 为核心的技术突破。与此同时，**评测基准、数据集、行业实证** 也在快速完善，为学术与工业落地提供了可重复的实验支撑。

以下报告按 **技术主题** 进行归类，先给出该主题的共性趋势，再对每篇论文的核心贡献、方法细节、实验对象与结果进行逐条展开，最后给出**值得关注的研究趋势** 与**潜在影响**。

---

## 1. LLM‑驱动的安全迁移与代码可靠性提升  

### 1.1 共同趋势  
- **两阶段或多阶段流水线**：先在局部（函数、单元）完成翻译或修复，再通过全局验证或回滚保证整体可编译。  
- **ABI / Wrapper 机制**：在不破坏调用方的情况下引入安全边界，降低对调用者的联动修改成本。  
- **基于“代理”(agent) 的全局推理**：利用 LLM agent 读取整个代码库、依赖信息以及运行时验证结果，完成跨函数/跨模块的安全修正。  
- **严格的编译/测试闭环**：每一步都在真实代码库上进行编译或运行时测试，确保生成的代码既 **安全** 又 **功能正确**。

### 1.2 代表性工作  

| 编号 | 论文 | 关键创新 | 实验平台 / 数据 | 主要结果 |
|------|------|----------|----------------|----------|
| **[1] ENCRUST** | **Encapsulated Substitution and Agentic Refinement on a Live Scaffold for Safe C‑to‑Rust Translation** | ① **Encapsulated Substitution**：对每个 C 函数生成 ABI‑preserving wrapper（shim + safe inner）<br>② **Agentic Refinement**：全局 LLM agent 负责处理 static mut 全局、未翻译的 wrapper 等**跨函数**不安全构造<br>③ 两阶段 **回滚 + 类型‑导向 wrapper 消除**，实现安全、可编译的逐函数迁移 | 7 个 GNU Coreutils 程序 + 8 个 Laertes 基准库（共 15 项） | 所有 15 项在完整测试向量下保持 **100% 正确**，unsafe 构造数量显著下降（平均降低约 73%），且编译成功率为 100%。 |
| **[2] Agent‑CoEvo** | **Beyond Fixed Tests: Repository‑Level Issue Resolution as Coevolution of Code and Behavioral Constraints** | 将 **代码补丁** 与 **测试补丁** 视为共同进化体；多智能体框架 **Agent‑CoEvo** 中，代码 agent 与测试 agent 交替评估、语义重组，实现 **行为约束的动态更新**。 | SWE‑bench Lite 与 SWT‑bench Lite（共 400+ issue） | 在两套基准上 **成功修复率提升 12%‑18%**，且生成的测试用例覆盖率更高，证明“代码‑测试共演”比传统“代码‑固定测试”更稳健。 |
| **[3] MIRAGE** | **Online LLM Simulation for Microservice Dependency Testing** | **在线 LLM 依赖模拟**：在测试运行时实时调用 LLM，基于依赖的源码、调用方代码及生产 Trace 生成响应；保持跨请求状态，弥补传统 **record‑replay**、**pattern‑mining** 的静态局限。 | 3 大微服务系统（Google Online Boutique、Weaveworks Sock Shop、自研系统）<br>110 条测试场景 | **状态码 Fidelity 99%**、**响应结构 Fidelity 99%**（对比 record‑replay 62% / 16%），且在白盒模式下所有 8 项完整集成测试结果与真实依赖一致。 |
| **[6] 数值稳定性评估** | **Assessing Large Language Models for Stabilizing Numerical Expressions in Scientific Software** | 两任务：<br>① **不稳定性检测**（生成触发错误的输入）<br>② **表达式重写**（提升数值稳定性）<br>对比 **传统数值分析技术** 与六个主流 LLM。 | 2 470 条高难度数值表达式（含嵌套条件、超高精度字面量） | 在 **检测** 与 **重写** 两项上 LLM 与传统方法持平；在传统方法失效的 17.4% 表达式上，LLM **成功稳定化率 97.9%**，整体提升 65.4%。但在涉及 **控制流** 与 **高精度字面量** 时仍表现不足。 |
| **[7] StatsClaw** | **An AI‑Collaborative Workflow for Statistical Software Development** | **多代理 Claude‑Code** 架构：<br>• **Planning Agent** 生成 **实现、模拟、测试** 三份相互独立的规格<br>• **Builder、Simulator、Tester** 各自执行且互不可见，形成信息隔离；确保实现不泄露真实参数，测试保持客观。 | 实际研发的 R 与 Python 包（Probit 估计、其他统计模型）共 3 项 | 在全部实验中 **实现正确性 100%**，并显著降低人工审查负担（平均时间下降 63%）。 |
| **[10] Nidus** | **Externalized Reasoning for AI‑Assisted Engineering** | 将 **V‑模型** 形式化为 **治理运行时**，三类 LLM（Claude、Gemini、Codex）在 **自托管** 环境中生成 100 k 行系统代码；每次 commit 前通过 **可判定约束库**（Obligation Set）进行 **形式化验证**。 | 100 k 行工业系统（内部项目） | 所有 commit 均满足当前约束，约束集合单调增长；实现 **递归自治理**、**无中心调度的stigmergic 协调** 与 **不可伪造的合规证据**。 |
| **[13] Compiled AI** | **Deterministic Code Generation for LLM‑Based Workflow Automation** | **编译式 AI**：LLM 在 **编译阶段** 生成仅限于已验证模板的业务函数，随后工作流**不再调用 LLM**，实现 **确定性、审计友好** 的执行。四阶段 **生成‑验证‑部署‑监控** 流程。 | 两类任务：<br>① Function‑calling (BFCL, 400 条)<br>② 文档智能 (DocILE, 5 680 张发票) | 功能调用完成率 96%（零运行时 token），在 1 000 次交易后 **成本降低 57×**；文档任务 **关键字段抽取 80%**、**行项目识别 80.4%**，安全检测 **96.7%**（prompt injection）与 **87.5%**（静态代码安全）无误报。 |

**意义**  
- **安全迁移**（C→Rust）与 **数值/统计安全** 被证明可以通过 **局部-全局双层 LLM 代理** 实现，且在真实大型代码库上保持 **编译成功与功能完整**。  
- **行为约束共进化** 与 **在线依赖模拟** 打破了传统“静态‑测试‑后置校验”模式，为 **交互式、持续集成** 的 LLM 应用提供了可行路径。  
- **治理运行时** 与 **编译式 AI** 为 **高可信场景（金融、医疗）** 带来了 **可审计、可预测** 的解决方案。

---

## 2. 原子技能、基准与评测体系的系统化建设  

### 2.1 共同趋势  
- 将 **复杂软件工程任务** 拆解为 **可度量的原子技能**（定位、编辑、单元测试生成、问题复现、代码审查），并在 **强化学习 (RL)** 或 **多代理协同** 中独立优化。  
- **新基准** 与 **数据集**（能源气味、交易系统、测试生成）被系统化、对齐真实工业需求，提升评测的 **外部有效性**。  
- 对 **现有基准缺陷** 进行审计，提出 **更符合实际使用场景** 的评估标准。

### 2.2 代表性工作  

| 编号 | 论文 | 核心贡献 | 数据 / 基准 | 关键发现 |
|------|------|----------|-------------|----------|
| **[4] Energy Smells** | **A Validated Taxonomy on Software Energy Smells** | ① **语言无关的 12 类能源气味**，65 个根因；② **21 000+ Python 函数对** 能耗、时延、内存 3 维度测量；③ 使用 **多步 LLM pipeline** 将最上层 3 000 对差异映射到根因 | 开源数据集（能耗剖面 + LLM 标注） | 71% 代码样本同时出现多个气味；**内存相关气味** 单独修复可带来最高能耗下降（平均 12%）；能耗优化 **不能等同于性能优化**（能耗‑性能相关性 < 0.5）。 |
| **[5] SysTradeBench** | **Iterative Build‑Test‑Patch Benchmark for Strategy‑to‑Code Trading Systems** | 首个 **全流程交易系统基准**：策略文档 → 代码 → 审计日志 → 漂移诊断。提供 **多维度评分卡**（规范符合度、风险纪律、可靠性、样本外稳健性、成本效益）。 | 12 条量化交易策略 + 17 种 LLM（包括 GPT‑4、Claude‑2 等） | 顶级模型在 **规范符合度** 超过 91.7%；迭代第 2 步已出现 **代码收敛**，说明 **LLM 迭代+审计** 能在“受监管”金融系统中实现 **快速原型+安全审计**。 |
| **[8] Atomic Skills** | **Scaling Coding Agents via Atomic Skills** | 定义 **5 大原子技能**（定位、编辑、单元测试生成、问题复现、代码审查），通过 **联合 RL** 同时提升，避免任务间负迁移。 | 5 原子技能 + 5 复合任务（bug‑fix、重构、ML‑engineer、代码安全等） | 在 5 原子技能上平均提升 **18.7%**，在 5 复合任务上也实现 **显著正向迁移**（最高提升 23%），验证 **原子化学习** 可成为 **编码代理的可扩展基石**。 |
| **[9] Typify** | **A Lightweight Usage‑driven Static Analyzer for Precise Python Type Inference** | 基于 **符号执行 + 迭代不动点 + 上下文检索** 的 **使用驱动** 静态分析，完全摆脱数据驱动模型的训练成本。 | ManyTypes4Py、Typilus 两大公开数据集（共数千个项目） | 在变量、参数、返回值三类预测上 **整体准确率 ≥ 92%**，持续超越 **Type4Py、HiTyper** 以及 **Pyre**；且 **推理时间** 仅为深度学习模型的 **1/10**，具备极佳的 **解释性与可扩展性**。 |
| **[11] Edit, But Verify** | **Empirical Audit of Instructed Code‑Editing Benchmarks** | 对现有 **CanItEdit** 与 **EDIT‑Bench** 两大编辑基准进行 **完整审计**：语言分布、编辑意图、测试覆盖度、重复代码等。 | 213 题目（Python 为主） | 发现 **90%+** 评测聚焦 Python，缺失 TypeScript、前端/后端编辑场景；测试用例数偏少（Median 13 / 4），且 **覆盖率不足**（EDIT‑Bench 59% 场景低覆盖），导致 **模型表现** 受限。提出 **6 条基准设计准则**，为后续更真实的编辑基准提供路线图。 |
| **[14] CovQValue** | **Curiosity‑Driven Planning for LLM Test Generation** | 将 **贝叶斯探索** 引入 LLM 测试生成：使用 **coverage map** 作为后验；通过 **LLM 估计 Q‑value** 选取最具信息增益的“计划”。 | 新建 **RepoExploreBench**（迭代测试生成基准）+ 已有 **TestGenEval Lite** | 对 3 种主流 LLM（GPT‑4、Claude‑2、Gemini）实现 **51‑77%** 更高分支覆盖；在迭代基准上提升 **40‑74%**，显著突破 **贪婪覆盖** 的瓶颈。 |

**意义**  
- **原子化技能** 为 LLM 编码代理的 **可持续放大** 提供了理论与实验支撑；与此同时，**多维度基准**（能源、金融、测试）让研究者能够在更贴近工业需求的环境里评估模型。  
- 对现有 **编辑基准的审计** 暴露了行业评测的 **局限性**（语言单一、场景缺失），推动了 **基准多样化** 与 **测试覆盖度提升** 的方向。

---

## 3. 安全、漏洞与攻击自动化  

| 编号 | 论文 | 创新点 | 实验对象 | 成果 |
|------|------|--------|----------|------|
| **[12] Vulnsage** |
