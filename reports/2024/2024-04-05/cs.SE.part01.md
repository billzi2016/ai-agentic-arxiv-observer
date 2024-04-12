# 2024-04-05 · cs.SE · Part 1/1

> 论文数：6 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑04‑05 cs.SE 研究动态报告**  
（共 6 篇论文，覆盖代码质量度量、LLM 在软件安全与需求工程中的应用、AI 系统可持续性、基于 STPA 的安全建模、以及基于形式 ISA 语义的二进制符号执行）  

---

## 1. 当日研究热点概览  

| 热点方向 | 代表论文 | 关键关键词 |
|----------|----------|-----------|
| **LLM 在软件工程中的实践与评估** | [2] Pros and Cons! Evaluating ChatGPT on Software Vulnerability；[6] Prioritizing Software Requirements Using Large Language Models | ChatGPT、Large Language Models、Vulnerability Detection、Requirement Prioritization、Prompt Engineering |
| **代码修改与质量度量的关联分析** | [1] Towards Understanding the Impact of Code Modifications on Software Quality Metrics | Code Modification、Software Quality Metrics、Clustering、AI‑generated Descriptions |
| **AI 系统可持续性（Sustainability）综合评估** | [3] Balancing Progress and Responsibility: A Synthesis of Sustainability Trade‑Offs of AI‑Based Systems | Sustainability Trade‑offs、Energy Management、Employee Well‑being、Ethics & Society |
| **安全关键系统的模型检验与行为模型合成** | [4] From STPA to Safe Behavior Models | STPA、LTL（Linear Temporal Logic）、Desired Control Actions、SCCharts |
| **形式化 ISA 语义在二进制符号执行中的应用** | [5] Accurate and Extensible Symbolic Execution of Binary Code based on Formal ISA Semantics | Symbolic Execution、Formal ISA Semantics、RISC‑V、SMT、angr |

以上五大方向相互交叉（例如 LLM 与需求工程、可持续性与 AI 部署），显示 **AI+软件工程** 正在从“工具层面”向“治理层面”迅速延伸。

---

## 2. 方向细分的代表性工作与核心贡献  

### 2.1 LLM 在软件安全与需求工程中的实践  

#### 2.1.1 论文 [2] “Pros and Cons! Evaluating ChatGPT on Software Vulnerability”  
- **研究目标**：搭建一套可量化评估 **ChatGPT**（以及同类交互式 LLM）在软件漏洞相关任务上的表现的流水线。  
- **实验对象**：公开数据集 **Big‑Vul**，其中包含五类常见漏洞任务（漏洞检测、CWE 分类、严重性预测、定位、修复建议、CVE 描述生成）。  
- **关键发现**  
  - 在 **漏洞检测** 与 **CWE 分类** 等任务上，现有专用 SOTA 方法仍然优于 ChatGPT。  
  - 当提供额外上下文信息时，ChatGPT 的准确率可略有提升，但在 **严重性评级**（severity rating）和 **CWE 类型细分** 上仍表现不稳定。  
  - 对 **漏洞定位**（locating vulnerabilities）和 **CVE 描述生成**（CVE description generation）而言，ChatGPT 对不同 CWE 的表现差异显著，说明其对细粒度漏洞语义的把握仍有限。  
- **意义**：通过系统化的评估框架，论文不仅为后续改进 LLM 在安全领域的能力提供基准，也揭示了现阶段 LLM **“理解细微代码差异”** 与 **“生成高质量安全报告”** 的瓶颈。

#### 2.1.2 论文 [6] “Prioritizing Software Requirements Using Large Language Models”  
- **研究目标**：利用 LLM（通过 **AI agents** 与 **prompt engineering**）实现需求优先级的自动化排序，以支持 **敏捷项目管理**。  
- **系统实现**：一个基于 Web 的原型工具，核心流程为  
  1. 收集需求（自然语言描述） →  
  2. 通过预设 Prompt 调用 LLM 生成每条需求的 **价值/风险评分** →  
  3. 自动执行多种 **Prioritization Techniques**（如 MoSCoW、WSJF 等）并输出排序结果。  
- **实验与开放性**：代码已开源至 GitHub，便于学术复现与工业落地。  
- **亮点**：首次将 **多代理 LLM** 与 **传统需求工程方法** 深度结合，实现 **端到端** 的需求优先级推荐，展示了 LLM 在 **协同决策** 场景的潜力。

#### 2.1.3 方向共性与差异  
| 维度 | 论文 [2] | 论文 [6] |
|------|----------|----------|
| 任务定位 | **软件安全**（漏洞检测、定位、描述） | **需求工程**（需求优先级） |
| 方法核心 | 直接对话式调用 ChatGPT，评估其 **多任务/多语言** 能力 | 构建 **Web‑based** 平台，结合 **AI agents + Prompt Engineering** |
| 实验数据 | **Big‑Vul**（漏洞标注数据集） | 自行收集的需求案例，未使用公开大型需求库 |
| 成果表现 | 在多数安全子任务上仍落后于专用模型 | 演示了可行的 **自动化优先级** 流程，未与传统人工方法做对标实验 |
| 价值贡献 | 为 LLM 在安全领域提供 **客观基准** 与改进方向 | 为 **敏捷项目管理** 引入 LLM，提供 **可复用工具** |

> **科普提示**：LLM（大型语言模型）本质上是“阅读海量文字后生成新文字”的模型。本文展示的两种用法分别是“**找漏洞**”和“**排需求**”，前者更像是模型的**判别**能力，后者则是模型的**生成与决策**能力。

---

### 2.2 代码修改与软件质量度量的关联  

#### 论文 [1] “Towards Understanding the Impact of Code Modifications on Software Quality Metrics”  
- **研究动机**：软件维护过程中，开发者往往只能凭经验判断一次代码改动（commit）会对质量指标产生何种影响，缺乏系统化的量化依据。  
- **数据来源**：从 **GitHub** 上多个流行开源项目抽取 **单次代码修改**（约数万条），为每一次提交前后分别计算 **静态质量指标**（如 **Code Complexity、Coupling、Cohesion、Defect Proneness** 等）。  
- **技术路线**  
  1. **度量差值**：对每个修改计算上述指标的变化量。  
  2. **聚类**：使用 **机器学习聚类算法**（如 K‑means）基于指标变化对修改进行分组，形成若干 **“质量影响簇”**。  
  3. **AI 语言模型描述**：对每个簇使用大语言模型（可能是 ChatGPT‑4）生成**自然语言概要**，帮助人类快速理解该簇的共同特征。  
- **实验结果**：成功识别出若干相对独立的修改簇，每个簇均配有简洁的文字描述（如“引入新库导致依赖膨胀”，“重构循环结构提高可读性”等），并展示这些簇在质量指标上具有显著、可解释的统计差异。  
- **潜在价值**：为 **质量预测模型**、**自动审查工具**、以及 **维护决策支持系统** 提供了 **解释型的先验知识**，有望在未来帮助团队在提交代码前评估潜在质量风险。

> **科普说明**：质量指标可视为“代码健康体检表”。本研究即把每一次手术（代码修改）后体检结果的变化聚在一起，并让 AI 用通俗语言总结“这类手术通常会导致血压升高/血糖下降”，帮助开发者快速判断手术的风险。

---

### 2.3 AI 系统可持续性综合评估  

#### 论文 [3] “Balancing Progress and Responsibility: A Synthesis of Sustainability Trade‑Offs of AI‑Based Systems”  
- **研究目标**：在 AI 被日益嵌入企业软件系统的背景下，系统性梳理 **AI 采纳过程中的可持续性收益与成本**，为决策者提供透明的参考框架。  
- **方法论**  
  1. **快速文献综述**（Rapid Review）筛选出 **151** 篇与 AI 可持续性相关的学术工作，提炼出 **16** 个收益主题（最常见为 **Energy Management**）以及 **7** 个成本主题（最常见为 **Deployment Issues**）。  
  2. **行业访谈**：与一家荷兰金融机构进行 **6 场半结构化访谈**，收集实践视角，进一步得到 **11** 个收益主题（最高频为 **Employee Well‑being**）和 **7** 个成本主题（最高频为 **Environmental Issues**）。  
- **主要发现**  
  - **收益**：除节能管理外，AI 在 **提升员工福祉、业务创新、决策支持** 等方面被广泛认可。  
  - **成本**：部署难度、伦理社会风险、以及 **环境足迹**（如 GPU 能耗）是企业最关注的阻力。  
  - **冲突点**：同一因素常兼具正负两面（例如能源管理既可能降低运行成本，又可能因高性能硬件导致更高的碳排放）。  
- **贡献**：提供了一个 **可视化的、主题化的可持续性评估框架**，兼顾学术证据与行业经验，帮助组织在 **AI 采纳路线图** 中进行 **平衡权衡**。

> **科普提醒**：可持续性并不只是 “环保”。它涵盖 **经济、社会、环境、组织** 四个维度。本研究把这些维度拆解成易于理解的主题，帮助企业在“买 AI”前先算账。

---

### 2.4 基于 STPA 的安全行为模型生成  

#### 论文 [4] “From STPA to Safe Behavior Models”  
- **背景**：安全关键系统（如航空、汽车、工业控制）需要 **模型检验**（Model Checking）以验证其行为是否满足安全属性。传统做法是人工编写 **LTL**（线性时序逻辑）公式，过程繁琐且容易出错。  
- **创新点**  
  1. **自动化规则**：从 **STPA**（系统‑理论过程分析）风险分析结果自动生成对应的 **LTL** 安全属性。  
  2. **安全行为模型**：依据这些 LTL 公式合成 **Safe Behavior Model**，并通过 **Desired Control Actions** 扩展至 **活性（liveness）属性**，解决仅关注安全性（安全属性）而忽视系统进展的问题。  
  3. **实现技术**：以 **SCCharts**（一种用于描述状态机的图形化语言）为模型承载平台，展示了如何将自动生成的 LTL 嵌入到行为模型中。  
- **实验案例**：在一个示例系统（未指明具体领域）上完成了从 **STPA → LTL → SCCharts** 的完整链路，生成的模型虽非完整但已覆盖核心安全与活性需求，证明方法的可行性。  
- **价值**：该方法显著降低了 **安全属性形式化** 的人为工作量，为 **安全模型的快速迭代** 提供了技术支撑。

> **科普解释**：STPA 像是“事故树”分析，找出系统可能出错的地方；LTL 则是把这些“可能出错的情况”写成严格的数学公式；随后把公式塞进行为模型，机器就能自动检查系统是否会“违背安全规定”。本研究让这套流程自动化，省去手工写公式的痛苦。

---

### 2.5 基于形式 ISA 语义的二进制符号执行  

#### 论文 [5] “Accurate and Extensible Symbolic Execution of Binary Code based on Formal ISA Semantics”  
- **技术背景**：**符号执行**（Symbolic Execution）是利用 SMT 求解器分析二进制程序路径的强大技术。传统实现（如 **angr**）先把二进制翻译成 **Architecture‑Independent IR**（中间表示），再在 IR 上执行符号化。此过程要求 IR 与原始指令 **语义等价**，但实际中往往因手工实现失误导致漏洞。  
- **核心创新**  
  1. **正式 ISA 语义**：采用机器可读的 **formal specification**（如 **ISA‑Formal**、**Sail**）描述 **RISC‑V** 指令的精确定义，完全摆脱自然语言描述的歧义。  
  2. **直接符号执行**：基于这些形式化语义直接对二进制指令进行符号化，无需中间 IR 的转换步骤，从根本上提升 **语义准确性**。  
  3. **可扩展性**：原型实现仅覆盖一小部分指令集，但通过 **模块化插件** 可以轻松加入新指令；案例研究表明在加入 **五条新指令** 后仍保持高效。  
  4. **实验验证**：与 **angr** 对比，在多个基准程序上发现 **5 处未被 angr 检测到的 ISA 实现错误**，证明了形式化方法的潜在漏洞捕获能力。  
- **意义**：为二进制分析提供了 **“从指令到符号状态的一条路”**，兼具 **准确性** 与 **可维护性**，对未来 **安全审计、漏洞挖掘、硬件/ISA 研发** 均有重要参考价值。

> **科普角度**：想象你在读一本外语手册（二进制），传统做法是先把手册翻译成“通用语言”（IR），再根据翻译检查错误；如果翻译本身有误，就会漏掉错误。该论文直接使用“官方标准的严谨数学解释”来阅读手册，确保每个字都不被误解，从而更容易发现隐藏的错误。

---

## 3. 新颖方法与技术要点汇总  

| 论文 | 新颖点 | 使用的关键技术 | 实验对象/数据集 | 主要评估指标 |
|------|-------|----------------|----------------|--------------|
| **[1]** | 将 **代码修改的质量影响聚类** 与 **AI 语言模型自动描述** 结合 | 机器学习聚类（K‑means/DBSCAN），大型语言模型（如 GPT‑4） | 多个流行 GitHub 项目（数万次 commit） | 质量指标变化幅度、聚类内部一致性、描述准确性（人工评审） |
| **[2]** | 系统化 **ChatGPT** 在 **五类漏洞任务** 的评估框架 | Prompt 调用 ChatGPT，Big‑Vul 数据集，多语言/多任务评测 | Big‑Vul（包含 5 类漏洞任务） | 准确率、召回率、F1；与 SOTA 模型对比 |
| **[3]** | 首次融合 **文献综述 + 行业访谈** 形成 **可持续性主题框架** | 快速文献回顾（151 篇），半结构化访谈（6 场） | 金融行业实务案例 | 主题出现频次、利益/成本主题的对比分析 |
| **[4]** | 从 **STPA** 自动生成 **LTL**，并合成 **Safe Behavior Model** | 规则化 LTL 生成、Desired Control Actions 扩展、SCCharts 建模 | 示例安全关键系统（未披露） | 覆盖的安全/活性属性数量、模型完整性（手动审查） |
| **[5]** | 基于
