# 2026-02-03 · cs.SE · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑03 cs.SE 每日研究动态报告  
**数据来源**：本日共收录 23 篇已在 arXiv 发布的 CS.SE（Software Engineering）论文，全部以标题 + 摘要形式提供。  
**报告目标**：在忠实原文信息的前提下，梳理当日研究热点、代表性工作、技术创新点以及值得关注的演进趋势，兼顾非专业读者的可读性。

---  

## Ⅰ. 当日研究热点概览  

| 主题 | 关联论文（序号） | 主要关注点 |
|------|------------------|-----------|
| **LLM 在软件工程中的全链路渗透** | 1、2、6、8、9、10、14、18、20、23 | 从缺陷定位、测试迁移、单元测试生成、代码摘要、全栈代码生成、代理训练、代码重构、跨任务微调等多维度探索 LLM 的能力与局限。 |
| **软件缺陷因果与因果推断** | 1、15、13 | 引入时间知识图谱、因果推断模型、LLM‑as‑annotator，提升对 Bug 引入根因的辨识与量化。 |
| **测试技术的自动化与质量提升** | 2、3、4、6、14、19、22 | 包括 unittest→pytest 的迁移、Bug‑reproducing test 的特征、贡献指南中的测试规范、基于 CoT 的单元测试生成、类级 TDD、深度学习库 API 输入分类、Simulink‑Stateflow 突变生成。 |
| **软件质量评估新基准** | 11、18、23 | RAL‑Bench（应用级生成评估）、SWE‑Refactor（代码重构基准）、多任务 PEFT（代码分析效能）等，强调功能‑非功能多维评估。 |
| **系统运行时 QoS 与资源调度** | 17 | 小语言模型（SLM）舰队的自适应路由，针对 latency/energy/质量波动的 MAPE‑K 控制回路。 |
| **AI 助手对开发者生产力的影响** | 16 | 调查与访谈相结合，提出六大长期/短期生产力因子。 |
| **研究组织与社区治理** | 5、21 | 探讨 SE 研究的“异质性”与开源生态的责任追踪。 |
| **安全／可靠性形式化与实验** | 12、13 | 基于模型检查+定理证明的机器人软件 Assurance Case 生成，及 LLM 标注的 flaky test 根因分析。 |

> **总体趋势**：LLM 已渗透到缺陷定位、自动测试、代码生成、代码重构、甚至运行时调度等全链路；与此同时，围绕“因果推断”“测试质量”“多维评估基准”等基础工程问题的系统性实验仍在快速展开。  

---  

## Ⅱ. 代表性工作深度解读  

### 1️⃣ AgenticSZZ：基于时间知识图谱的 Bug‑Inducing Commit 识别  
- **核心贡献**：首次将 **Temporal Knowledge Graph (TKG)** 引入软件演化分析，将传统的 SZZ “blame‑ranking”重新表述为 **图搜索**，显式建模提交之间的时间、结构因果关系。  
- **技术路径**：  
  1. **TKG 构建**：节点为 commit、文件、代码行，边捕获 “父‑子提交”“文件历史”“修改依赖”等时间顺序信息。  
  2. **LLM Agent 导航**：使用开源 LLM（实验对比了 5 种 open‑weight LLM）配合专用工具（候选探索、因果分析）在图上进行 **exploration‑exploitation** 迭代。  
- **实验与结果**：在 3 组公开数据集上 F1 提升 0.47‑0.79，最高相对提升 34%；ablation 证明 TKG 与 Agent 均有贡献，扩展搜索空间带来 60 例新增 TP。  
- **意义**：把 Bug 引入视作因果推断任务，为后续利用图神经网络或因果学习算法提供了结构化基础。

### 2️⃣ Testing Framework Migration with Large Language Models  
- **任务**：自动将 **unittest** 测试套件迁移至 **pytest**，降低手工改写成本。  
- **方法**：对 **GPT‑4o** 与 **Claude Sonnet 4** 进行 Zero‑shot、One‑shot、Chain‑of‑Thought 三类 Prompt 实验，温度取 0.0 / 1.0 两种。  
- **数据**：自 100 个热门 Python 开源项目抽取的真实迁移案例构成的 **curated dataset**。  
- **结果**：迁移后测试通过率 48.5%，失败 51.5%。Claude 更保守（保留类‑基测试），GPT‑4o 更激进（转为函数式）。  
- **影响**：证明 LLM 在“结构化代码迁移”上已有实用价值，但仍需针对语言特性和框架差异进行细粒度控制。

### 3️⃣ Synthesizing File‑Level Data for Unit Test Generation with Chain‑of‑Thoughts via Self‑Debugging  
- **痛点**：现有 UT 训练集缺少 **开发者层面的 CoT（Chain‑of‑Thought）**，导致 LLM 生成的测试缺少可解释性和准确性。  
- **创新**：  
  1. **Self‑Debugging 循环**：生成测试 → 触发错误/覆盖 → 让模型给出 **错误诊断 CoT** → 根据诊断自动修复。  
  2. **CoT Compression**：把原始与调试产生的 CoT 合并压缩为简洁、直接支撑测试正确性的解释。  
- **数据规模**：构建 **74,518** 条 `<method, test, CoT>` 训练样本。  
- **评估**：微调后模型在公开 UT 基准的 **assertion pass** 36.17%、分支覆盖 43.90%、突变得分 88.66%，显著超越商业模型 **o4‑mini**。  
- **价值**：提供了 “高质量 UT + 可解释 CoT” 的闭环数据管线，为后续基于 CoT 的调试与学习奠基。

### 4️⃣ SWE‑Master & SWE‑World：面向软件工程的 LLM 代理训练框架  
| 项目 | 关键特性 | 实验成绩 |
|------|----------|----------|
| **SWE‑Master** (9) | - **Teacher‑trajectory 合成**<br>- **Long‑horizon SFT** + **RL**（真实执行反馈）<br>- **Test‑time scaling (TTS)** | Qwen2.5‑Coder‑32B **resolve rate** 61.4% → 70.8% (TTS@8) |
| **SWE‑World** (10) | - **Docker‑free** 代理训练：使用 **LLM‑surrogate** 预测执行/测试结果，免除容器环境搭建<br>- **TTS** 同样适用于虚拟评估 | Qwen2.5‑Coder‑32B **resolve** 6.2% → 52.0% (SFT) → 68.2% (TTS) |

- **共同点**：都围绕 **SWE‑bench Verified**（真实代码修改任务）展开，强调 **可复现、开源** 的训练流水线。  
- **创新对比**：SWE‑Master 侧重 **真实执行反馈** 进行强化学习，而 SWE‑World 则通过 **learned surrogate** 完全摆脱 Docker，显著降低资源成本并提升训练/评估扩展性。

### 5️⃣ FullStack‑Agent：全栈 Web 代码生成的统一代理  
- **系统结构**：  
  1. **FullStack‑Dev**：多代理协同，具备 **Planning → Code Editing → Navigation → Bug Localization** 能力。  
  2. **FullStack‑Learn**：**Back‑Translation**（抓取/合成网站仓库 → 逆向生成 → 再训练）实现数据规模化自提升。  
  3. **FullStack‑Bench**：全方位 **frontend / backend / database** 测试集。  
- **性能提升**：对比前沿基线，前端 +38.2%、后端 +15.9%、数据库 +8.7%；自提升后 30B 模型三类测试分别提高约 9%（前端/后端）和 3%（数据库）。  
- **意义**：首次通过 **测试导向的全栈评估** 与 **回译自学习** 展示 LLM 代理在完整业务系统层面的可行性。

### 6️⃣ ExpSum：面向工业需求的代码摘要  
- **背景**：在 HarmonyOS 项目中，超过 **57.4%** 的自动摘要被开发者否决，主要因为缺乏行业术语、冗余实现细节等。  
- **方法**：四步 **expectation‑aware** 流程：  
  1. **函数元数据抽象**  
  2. **信息过滤**（剔除实现细节）  
  3. **领域知识检索**（HarmonyOS 专有词库）  
  4. **约束驱动 Prompt** 引导 LLM 生成结构化摘要。  
- **结果**：在 HarmonyOS 上 BLEU‑4 提升 **26.71%**，ROUGE‑L 提升 **20.10%**，且在公开基准上也保持领先。  
- **价值**：展示了 **“需求‑驱动 Prompt + 元数据约束”** 在提升工业可接受性的路径。

### 7️⃣ RAL‑Bench：应用级代码生成的功能‑非功能评估框架  
- **创新**：从 **单文件函数** 评估升至 **完整仓库**（多文件、依赖、可执行），并引入 **ISO/IEC 25010** 五维非功能质量（可维护性、安全性等）评估。  
- **实验发现**：在 16 种前沿 LLM 零-shot 条件下，最高功能通过率仅 **45%**，非功能维度表现更差，表明 **“代码生成+仓库级可运行”** 仍是难点。  

### 8️⃣ Causal Inference for Code Coverage Effect  
- **目标**：用 **因果图（DAG）** 与 **generalized propensity score** 调整混杂因素，量化 **代码覆盖率** 对 **Bug 引入** 的因果效应。  
- **数据**：来自成熟的 JavaScript/TypeScript 开源项目，包含 **bug‑inducing vs. non‑bug‑inducing** 提交记录。  
- **方法**：构建 **双重稳健（doubly robust）回归**，估计 **平均处理效应（ATE）** 与 **剂量‑响应曲线**（覆盖率阈值、递减效应）。  
- **意义**：为业界常用的 “覆盖率 → 质量” 经验提供 **统计因果证据**，将帮助制定更精准的测试投入策略。

### 9️⃣ 其他值得关注的工作  

| 编号 | 主题 | 亮点 |
|------|------|------|
| 1 | **Temporal Knowledge Graph** for BIC | 揭示 28% BIC 超出 blame 范畴，14% 完全无 blame。 |
| 3 | **Bug‑Reproducing Tests** | 统计显示其 LOC、断言数、复杂度与普通测试无显著差异，仅 **try/except** 与 **弱断言** 稍多。 |
| 4 | **Contribution Guidelines** | 78% 项目提供测试文档，偏重运行方式（83.5%），缺乏写作指导（37%）与集成/端到端测试。 |
| 5 | **SE 研究异质性** | 论文呼吁保持“funded‑model vs hands‑on‑model”两大传统研究模式的平衡。 |
| 7 | **Multi‑Level Testing of Conversational AI** | PhD 论文提出从语言层到 AI 组件再到多代理的分层测试框架，填补对话系统测试的空白。 |
| 12 | **Formal Evidence for Robotic AC** | 将 RoboChart 形式化模型与 **model checking + theorem proving** 融合，自动生成 Assurance Case 证据。 |
| 13 | **Flaky Tests in SAP HANA** | LLM‑as‑annotator 标注 559 条 Issue，发现 **并发** 是主要根因（23%）。 |
| 14 | **Class‑Level TDD** | 在 ClassEval‑TDD 基准上实现 **71%** 完全正确类，提升 12‑26 绝对点。 |
| 17 | **CALM** | 基于 **MAPE‑K** 的自适应路由，可将 latency 降 40%，能耗降 50%。 |
| 18 | **SWE‑Refactor** | 1,099 条真实 Java 重构案例，复合重构成功率低（OpenAI Codex 仅 39.4%）。 |
| 19 | **DL Library Testing with ML** | 用 **tensor shape** 抽象训练分类器，提升 ACETest 通过率 29%→61%。 |
| 20 | **FullStack‑Agent**（已在 5‑6 小节详细） | 端到端全栈网站生成、数据回译、自适应评测。 |
| 21 | **Accountability Workshop Report** | 通过 24 位专家讨论，提出 “责任追踪” 研究议程。 |
| 22 | **Simulink‑Stateflow Mutant Generation** | LLM 生成 mutants 速度提升 13×，等价/重复率大幅降低，few‑shot + 低‑中温度最佳。 |
| 23 | **Multi‑Task PEFT for Code Analysis** | 单一 PEFT 模块跨任务表现可媲美全模型微调，存储/计算成本削减最高 85%。 |

---  

## Ⅲ. 重点技术趋势与未来方向  

### 1. **LLM 与结构化软件图谱的深度融合**  
- **AgenticSZZ** 证明时间知识图谱（TKG）配合 LLM 代理能够进行因果搜索。预期未来会有 **图神经网络+LLM** 的混合
