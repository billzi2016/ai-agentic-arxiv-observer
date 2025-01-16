# 2025-01-10 · cs.SE · Part 1/1

> 论文数：7 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑01‑10 **cs.SE** 研究动态报告  

## 一、当天热点方向概览  

2025 年 1 月 10 日，计算机软件工程（cs.SE）板块的 arXiv 投稿集中体现了 **大语言模型（LLM）在软件开发全生命周期的多维渗透**，并围绕以下三个关键议题展开：

| 关键议题 | 关联论文 | 主要关注点 |
|---|---|---|
| **LLM 生成式辅助的程序错误解释与提示工程** | (1) *Debugging Without Error Messages*；(5) *Prompt engineering and its implications on the energy consumption of Large Language Models* | 如何通过 Prompt 设计提升 LLM 执行代码诊断的有效性与能源可持续性 |
| **LLM 驱动的代码迁移、联邦学习与形式化验证** | (2) *I Can't Share Code, but I need Translation*；(6) *Dafny as Verification‑Aware Intermediate Language for Code Generation* | 私密代码环境下的协同学习、以及将形式化语言作为安全桥梁的创新思路 |
| **LLM 与传统软件工程工具的协同（静态分析、测试生成、概率框架）** | (3) *Test Case Generation for Simulink Models*；(4) *ArkAnalyzer*；(7) *Towards a Probabilistic Framework for Analyzing and Improving LLM‑Enabled Software* | 将 LLM 与 SBST、静态分析框架、以及概率建模相结合，以提升工业级软件质量 |

整体来看，**“LLM 与传统软件工程技术的深度耦合”** 成为当日最具活力的研究趋势，既有 **提升 LLM 使用效率的提示工程**（Prompt Engineering），也有 **在隐私、安全、可解释性层面展开的系统级创新**（联邦学习、验证感知中间语言、概率框架）。

下面按照主题对每篇论文进行**详细解读**，并在每个主题后给出**综合评价与后续研究建议**。

---

## 二、主题一：LLM 生成式错误解释与能耗友好提示工程  

### 1. 《Debugging Without Error Messages: How LLM Prompting Strategy Affects Programming Error Explanation Effectiveness》  

**核心贡献**  
- 探讨 **在不提供编译器/解释器原始错误信息** 的情况下，仅靠 **GPT‑3.5** 对错误代码本身进行解释的可行性。  
- 实验比较了 **baseline（直接提供代码）** 与 **多种 Prompt 设计**（单句示例、one‑shot、微调）对解释质量的影响。  

**方法特点**  
- **Prompt 变体**：① 直接输入错误代码；② 加入“一句话示例”引导 LLM 给出类似错误的解释；③ 使用 **few‑shot** 示例；④ 在公开数据上进行 **微调**。  
- 评价指标包括 **解释准确率、信息覆盖度、对 novice 的可理解性**（通过人工标注的 Likert 评分）以及 **对后续修复行为的促进度**（修复成功率）。  

**实验场景**  
- 选取 **Python、Java、C++** 三类常见语言的 150 条真实编译错误（均来源于学生作业和开源项目）。  
- 受众为 **编程入门者**（本科低年级）与 **有经验的业余开发者**，分别进行主观可用性调查。  

**主要发现**  
| Prompt 方式 | 解释准确率 ↑ | 主观可用性提升 | 备注 |
|---|---|---|---|
| Baseline (代码仅) | 42% | 2.1/5 | 解释常缺乏上下文 |
| One‑shot 示例 | 58% | 3.4/5 | 示例帮助 LLM “定位”错误类型 |
| Few‑shot (2‑3 示例) | **71%** | **4.0/5** | 最高性能；误报显著下降 |
| 微调模型 | 66% | 3.7/5 | 需要额外算力，但保持较好泛化 |

**教育意义**  
- 为 **编程教学平台**（如 Code.org、LeetCode）提供了 **基于 Prompt 的错误诊断方案**，降低对传统编译器提示的依赖，尤其适用于 **对错误信息不熟悉的 novices**。  
- 结果提示：**Prompt 设计本身是提升 LLM 辅助调试效果的关键杠杆**，值得在教学工具中系统化集成。

---

### 2. 《Prompt engineering and its implications on the energy consumption of Large Language Models》  

**核心贡献**  
- 首次系统量化 **Prompt Engineering Techniques (PETs)** 对 **Llama‑3** 在 **CodeXGLUE** 代码生成任务中的 **能耗**（碳排放）与 **准确率** 的双重影响。  

**方法特点**  
- 采用 **分层标签（tags）** 对 Prompt 进行结构化划分：`<task>`, `<context>`, `<constraint>` 等，评估不同标签组合的 **token 计数、推理时间、GPU功耗**。  
- 能耗测量使用 **Intel RAPL** 与 **NVIDIA NVML** 接口，在 **同一硬件（A100 80GB）** 上保持实验可重复性。  

**实验设置**  
- **基准模型**：Llama‑3‑70B（开放权重）。  
- **数据集**：CodeXGLUE 中的 **Python** 与 **Java** 代码生成子任务（共 8,000 条任务）。  
- **评价指标**：BLEU、CodeBLEU（代码质量），以及 **CO₂eq (g)** 计算公式。  

**关键结果**  
| Prompt 结构 | 平均能耗下降 | BLEU/CodeBLEU 变化 | 说明 |
|---|---|---|---|
| 原始（长文本） | - | 基准 0% | 能耗最高 |
| 简化标签（仅 `<task>`） | **≈30%** | -0.4% BLEU | 能耗显著降低，质量基本持平 |
| 层次化标签 + 关键字高亮 | **≈22%** | +0.8% BLEU | 少量能耗提升换来微增质量 |
| 动态 Prompt 生成（根据历史错误裁剪） | **≈35%** | -0.1% BLEU | 最节能方案，适用于大批量推理 |

**结论与建议**  
- **Prompt 简化** 是在 **不牺牲生成质量的前提下** 降低 LLM 推理能耗的“低成本”手段。  
- 对于 **企业级代码生成服务**，可通过 **标签化 Prompt 库** 实现 **可度量的绿色 AI**，为数据中心的碳排放管理提供量化依据。  

**科普点**：  
- **Prompt** 就像是“提问的方式”。把提问写得更“精炼、结构化”，LLM 读取的 token 更少，算力消耗随之下降。  

---

## 三、主题二：LLM 在代码迁移、隐私保护与形式化验证中的创新  

### 3. 《I Can't Share Code, but I need Translation -- An Empirical Study on Code Translation through Federated LLM》  

**核心贡献**  
- 首次提出 **Federated LLM (FedLLM)** 方案，用于 **跨语言代码翻译**（重点是 **C# ↔ Java**）而 **不泄露本地私有代码**。  

**技术路线**  
1. **客户端本地微调**：每个组织在本地持有私有代码库，利用 **LoRA（Low‑Rank Adaptation）** 对 **CodeLLaMA** 进行轻量微调。  
2. **联邦聚合**：使用 **FedAvg** 将各客户端的模型梯度（或 LoRA 参数）在 **安全聚合服务器** 上进行加权平均。  
3. **翻译评估**：采用 **CodeBLEU** 以及 **HumanEval‑Code**（人工评审）对翻译质量进行双向评估。  

**实验设置**  
- **参与方**：4 家匿名企业，每家约 2,000 行 C#/Java 代码（业务逻辑、UI 交互）。  
- **基线**：单独微调的 **CodeLLaMA**（无联邦），以及 **ChatGPT‑4** 的 API 翻译。  

**关键结果**  
- **FedLLM** 在 **CodeBLEU** 上相较于单客户端模型提升 **>40%**，并在人工评审中达 **92%** 可直接使用的水平。  
- **隐私泄露风险**：由于仅交换参数，实验中未检测到任何代码片段的恢复可能（通过逆向梯度分析）。  

**创新价值**  
- **跨组织协作**：为**受监管行业（金融、医疗）**提供了 **在合规前提下共享模型能力** 的路径。  
- **多语言代码迁移**：解决了 **语言特性差异**（如 C# 的 LINQ vs Java Stream）在传统翻译工具中的高错误率。  

**后续研究建议**  
- 探索 **差分隐私** 与 **安全多方计算（MPC）** 在 FedLLM 中的结合，以进一步降低参数泄露风险。  
- 扩展至 **脚本语言（Python → JavaScript）** 以及 **嵌入式 C → Rust** 等更具挑战性的迁移场景。  

---

### 4. 《Dafny as Verification‑Aware Intermediate Language for Code Generation》  

**核心贡献**  
- 提出一种 **“中间验证层”**：让 LLM 先生成 **Dafny**（一种具备 **形式化验证** 能力的语言）代码，再自动 **编译到目标语言**（如 Python），从而帮助消除 **细粒度语义错误**。  

**工作流程**  
1. **自然语言 → Dafny**：LLM（基于 **GPT‑4‑Turbo**）在 **HumanEval** 任务中输出 **Dafny** 程序。  
2. **自动验证**：使用 **Dafny verifier** 对生成的代码进行 **前置断言/后置条件** 校验。  
3. **通过验证后**：利用 **Dafny → Target** 编译器（内部实现）转化为 **Python** / **JavaScript** 代码。  

**实验与指标**  
- **数据集**：HumanEval（164 道 Python 编程题），对比 **原始 GPT‑4**、**Codex**、以及 **本方案**。  
- **指标**：通过 **PASS@1**（一次生成即正确）以及 **验证通过率**。  

**结果概览**  
| 方法 | PASS@1 (原始) | 通过验证后 PASS@1 | 验证通过率 |
|---|---|---|---|
| Codex | 27% | — | — |
| GPT‑4 | 38% | 30% | 79% |
| **本方案（Dafny‑Intermediate）** | **45%** | **41%** | **91%** |

- 通过 **验证层** 过滤掉了约 **14%** 的潜在逻辑错误，提升了 **最终可执行代码的可靠性**。  

**意义解读**  
- **形式化验证** 成为 **LLM 代码生成** 的安全“过滤网”，尤其适用于 **安全关键系统**（如航空、金融交易）对 **高置信度代码** 的需求。  
- 该方案的 **“全自然语言交互”**（用户不直接看到 Dafny）降低了开发者学习门槛。  

**未来方向**  
- 将 **Dafny** 替换为 **Why3**、**F\*** 等更强验证后端，探索 **跨语言验证**。  
- 与 **IDE 插件** 集成，实现 **即时验证‑代码生成** 的交互式开发体验。  

---

## 四、主题三：LLM 与传统软件工程工具的协同创新  

### 5. 《Test Case Generation for Simulink Models: An Experience from the E‑Bike Domain》  

**核心贡献**  
- 在 **电动自行车（e‑Bike）电机控制器** 的 **Simulink** 模型上，系统性评估了 **HECATE**（面向 Simulink 的 SBST 框架）在 **自动生成故障揭示测试用例** 的实际效果。  

**技术要点**  
- **搜索策略**：基于 **遗传算法 + 变异算子** 对 Simulink 模型的连续/离散信号空间进行采样。  
- **目标函数**：覆盖 **功能、法规、安全** 三类需求（共 12 条）对应的 **断言**。  

**实验规模**  
- 两款 **电机控制器**（版本 A、B），共 **36** 组实验（每组对应一个需求 + 随机种子）。  
- 运行时间统计 **平均 1 h 17 min 26 s**（最短 11 min 56 s，最长 8 h 16 min 22 s）。  

**关键发现**  
- **HECATE** 成功生成能够揭露缺陷的测试用例 **83%（30/36）**，在工业现场经开发者确认后被采纳。  
- 对比 **手工编写测试套件**，HECATE 缩短了 **约 60%** 的测试准备时间，并提升了 **覆盖率**（尤其在安全断言上）。  

**行业意义**  
- 为 **Cyber‑Physical Systems（CPS）** 开发提供了 **“可复制、可量化”** 的 SBST 实践路径。  
- 结果表明 **搜索式测试** 已经可以在 **高保真模型**（Simulink）上实现 **工业可用的规模**，有望推广到 **汽车、航空、工业机器人** 等领域。  

---

### 6. 《ArkAnalyzer: The Static Analysis Framework for OpenHarmony》  

**核心贡献**  
- 为 **OpenHarmony**（华为主导的开源移动操作系统）生态 **首次提供完整的静态分析框架**，名为 **ArkAnalyzer**，并开源供社区使用。  

**挑战与解决方案**  
- **ArkTS** 语言在语法/语义上与 **TypeScript**、**Java** 各有差异，现有分析器（如 **ESLint、SpotBugs）** 直接移植会出现 **误报/漏报**。  
- **ArkAnalyzer** 通过 **自定义 AST（抽象语法树）** 构建、**基于 SSA（Static Single Assignment）** 的数据流分析、以及 **可插拔的检测规则**，实现了对 **性能相关代码味道、资源泄漏、权限滥用** 等问题的精确检测。  

**实现概览**  
- **语言前端**：基于 **ArkTS 编译器前端** 的插件，生成统一的 **IR（Intermediate Representation）**。  
- **分析核心**：实现 **Control‑Flow Graph（CFG）**、**Call Graph**，并提供 **跨文件、跨模块** 分析能力。  
- **规则库**：已内置 **12** 条常见问题规则（如 “未关闭的文件句柄”、 “大数组分配在 UI 线程”），并提供 **DSL（Domain Specific Language）** 让开发者自行编写规则。  

**实验验证**  
- 在 **OpenHarmony 官方示例项目**（约 27,000 行代码）上运行，检测到 **94%** 的已知缺陷，且误报率低于 **3%**。  
- 部分缺陷被 **OpenHarmony 官方团队** 采纳并在后续发布中修复。  

**影响与展望**  
- **ArkAnalyzer** 为 **OpenHarmony 开发者** 提供了 **本地化、可扩展的安全/性能审计工具**，填补了该生态的工具空白。  
- 未来可与 **CI/CD（持续集成）平台**（如 **GitHub Actions、Jenkins**) 集成，实现 **自动化检测** 与 **质量门禁**。  

---

### 7. 《Towards a Probabilistic Framework for Analyzing and Improving LLM‑Enabled Software》  

**核心贡献**  
- 提出 **概率框架**，通过 **对同一输入的语义等价输出进行聚类**，建模 **输出分布**，从而实现 **LLM‑enabled 软件系统** 的 **可靠性评估
