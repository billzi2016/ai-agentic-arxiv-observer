# 2025-07-04 · cs.SE · Part 1/1

> 论文数：10 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑07‑04 CS.SE 当日研究动态报告**  
（共收录 10 篇论文，涵盖软件工程中的库迁移、可复现软件包装、LLM 在需求工程、代码重构、自动化修复、提示工程、文档辅助以及安全‑可靠性等多条前沿方向）

---

## 一、热点研究方向概览

| 方向 | 代表性论文（数量） | 核心关注点 |
|------|-------------------|------------|
| **C/C++ 库迁移与依赖管理** | 1 篇 | 大规模实证分析、跨包管理工具迁移特征、迁移原因模型 |
| **科研软件可复现性与包装规范** | 1 篇 | “scikit‑package” 体系、面向非专业软件工程师的工具与路线图 |
| **LLM 在软件工程全链路的应用** | 5 篇（3、6、7、8、10） | 需求工程提示工程指南、自动化技术债务修复、提示优化 DSL、基于形式化规范的 APR、细粒度代码智能基准 |
| **人机交互与组织行为** | 1 篇 | 软件团队中的幽默研究、理论与实践框架 |
| **安全可靠的运行时不确定性量化** | 1 篇 | 将环境因素引入贝叶斯网络进行动态安全评估 |
| **专属领域 LLM 辅助的文档/代码交互** | 1 篇 | ReservoirChat‑RAG + 知识图谱，提升特定库（ReservoirPy）的答疑与编码能力 |

> **总体趋势**：  
> 1. **LLM 迁移至软件工程深层任务**——从需求捕获、代码重构、错误修复到细粒度基准评估，学术界正系统化 LLM 的方法论与评测框架。  
> 2. **针对传统语言生态的系统化实证**——首次对 C/C++ 包管理与库迁移进行大规模量化，对比 Python/JS/Java，填补长期缺口。  
> 3. **可复现性与工程化实践的工具化**——“scikit‑package”为科研代码的打包、测试、文档提供统一流水线，回应科研软件质量危机。  
> 4. **安全性量化与因果分析结合**——通过 HARA + 故障树 + Bayesian Network 在运行时实时评估自动驾驶感知模块的不确定性。  
> 5. **组织行为与社会因素的融合探索**——将幽默这一软性因素系统化为 SE 团队效能提升的潜在调节器。

---

## 二、代表性工作深度解读

### 1. C/C++ 库迁移全景分析  
**论文**：*Analyzing C/C++ Library Migrations at the Package‑level*  

- **数据规模**：19,943 个 C/C++ 项目，覆盖七种包管理工具（如 vcpkg、Conan、CMake‑FetchContent 等）。  
- **核心贡献**  
  1. **构建首个 C/C++ 库迁移数据集**，并公开供后续研究使用。  
  2. **迁移特征对比**：迁移数量随时间的增长趋势与 Java 相似；但迁移目标库高度集中（83.46% 只迁往单一目标），说明推荐系统的实现难度相对可控。  
  3. **领域分布**：迁移主要集中在 GUI、Build、OS 开发，明显少见于 Testing、Logging 等在 Python/JS/Java 中占主导的领域。  
  4. **迁移动因**：归纳出四类 C/C++‑特有原因——编译时间缩短、依赖管理统一、二进制兼容性、平台支持等。  
- **方法**：利用包管理工具的依赖元数据抓取、迁移记录抽取、手工标注迁移理由，随后进行统计对比与聚类分析。  
- **实验/实验对象**：对比三种已研究语言（Python、JavaScript、Java）的迁移频率、目标库数目、迁移原因分布。  

> **意义**：为 C/C++ 开发者提供迁移决策依据；为工具开发者指明可实现的自动迁移推荐点；亦为依赖管理工具的改进提供了需求画像。

---

### 2. 科研软件包装标准化 – scikit‑package  
**论文**：*scikit-package -- software packaging standards and roadmap for sharing reproducible scientific software*  

- **目标**：帮助非专业软件工程师（尤其是科研人员）快速将分析脚本提升至 “installable package”。  
- **核心组成**  
  1. **教学式教程**：从函数抽象到完整的 package（含 setup.cfg、pyproject.toml、CI）逐层示例。  
  2. **自动化工作流**：集成 GitHub Actions、tox、pytest、Sphinx，形成“一键可复现”流水线。  
  3 **社区维护**：提供统一的工具集合（如 `skpkg-cli`），并制定包装规范（版本语义、文档结构、依赖声明）。  
- **创新点**：将 **“低门槛 + 高自动化”** 结合，尤其强调 **“代码复用层次”**（块 → 函数 → 包），为科研软件的长期维护奠定基础。  

> **实践价值**：降低科研代码共享的技术壁垒，直接推动开放科学与可重复实验的落地。

---

### 3. LLM 在需求工程中的 Prompt Engineering 指南  
**论文**：*Prompt Engineering Guidelines for Using Large Language Models in Requirements Engineering*  

- **研究缺口**：已有的 Prompt Engineering 经验大多聚焦代码生成或对话系统，缺少面向 **需求工程（RE）** 的系统化指引。  
- **工作流程**  
  1. **系统综述**：系统检索并收集已有 prompt 设计原则（如指令清晰度、示例选择、上下文限制）。  
  2. **专家访谈**：对 RE 领域的 12 位资深从业者进行半结构化访谈，验证这些原则在需求获取、需求分析、需求验证等具体活动中的适用性。  
- **主要发现**  
  - RE 任务对 **准确性与完整性** 要求极高，常规的 “Few‑Shot 示例” 并不足以约束模型输出的边界。  
  - 需要 **领域专属的 prompt 模板**（如 “请列出功能需求的前置条件并注明对应利益相关者”）。  
  - 现有指南在 **业务规则表达、冲突检测** 方面仍薄弱，呼吁后续研究补足。  
- **未来方向**：构建 RE 专用的 Prompt 评估基准、探索自动化 Prompt 生成与验证框架。

---

### 4. 自动化技术债务修复 – ACE  
**论文**：*ACE: Automated Technical Debt Remediation with Validated Large Language Model Refactorings*  

- **核心动机**：程序理解占开发者时间的 ~70%，技术债务（可读性、复杂度）往往被忽视。  
- **系统架构**  
  1. **代码抽取与特征化**：基于抽象语法树（AST）获取函数、类的复杂度指标。  
  2. **LLM 生成改进方案**：利用经 **Human‑in‑the‑Loop 验证** 的 LLM（如 GPT‑4、Claude）生成 refactor 建议（如命名统一、提取函数、注释补全）。  
  3. **双重验证**：  
     - **客观质量**：使用 SonarQube、CodeQL 等工具评估代码质量提升。  
     - **程序正确性**：自动运行单元测试与回归测试，确保行为不变。  
- **实验**：在开源项目（约 120 个）中部署 ACE，收集开发者的即时反馈，显示 **70%+** 的技术债务问题得到自动化处理，且用户满意度显著提升。  

> **创新价值**：首次将 **“LLM 生成 + 自动化验证”** 融合为闭环的技术债务治理流水线，为大规模代码库的可维护性提升提供了可操作路径。

---

### 5. Prompt 优化框架 DSPy 的多场景评估  
**论文**：*Is It Time To Treat Prompts As Code? A Multi‑Use Case Study For Prompt Optimization Using DSPy*  

- **概念**：将 Prompt 看作可声明式、可自我改进的代码，使用 **DSPy（Declarative Self‑improving Python）** 实现 **自动化 prompt 搜索 & 迭代**。  
- **五大用例**：  
  1. **Guardrail Enforcement**（防止模型输出违规内容）  
  2. **Hallucination Detection in Code**（检测代码生成的幻觉）  
  3. **Code Generation**（提升代码生成质量）  
  4. **Routing Agents**（任务分配路由器）  
  5. **Prompt Evaluation Criterion**（通过精选示例提升评价任务准确率）  
- **实验结果**：  
  - **Prompt Evaluation**：准确率从 46.2% 提升至 64.0%（+17.8%）。  
  - **Router Agent**：精细化 prompt 让性能从 85.0% 提升至 90.0%，但在换用更小模型时未能保持提升，说明 **模型规模仍是瓶颈**。  
  - **其他场景**：提升幅度有限，提示了 **不同任务对 prompt 优化的敏感度差异**。  
- **方法亮点**：DSPy 同时优化 **指令** 与 **示例选择**，通过 **声明式约束** 自动搜索最优组合，提供了 **“Prompt-as‑Code”** 的可编辑、可复现的工程实践。

---

### 6. 基于形式化规范的 LLM 程序修复 – Dafny  
**论文**：*Specification‑Guided Repair of Arithmetic Errors in Dafny Programs using LLMs*  

- **背景**：Dafny 是面向 **形式化验证** 的语言，靠 pre‑/post‑conditions、invariants 保证程序正确性。  
- **工作流**  
  1. **故障定位**：利用 Hoare 逻辑推导每条语句的状态，定位违反规范的算术表达式。  
  2. **LLM 生成修复**：在 **GPT‑4o mini、Llama‑3、Mistral‑7B、Llemma‑7B** 中挑选候选代码片段。  
  3. **验证回环**：将候选代码重新交给 Dafny 编译器验证，只有通过所有规范的即为最终修复。  
- **实验**：在 **DafnyBench**（真实项目集）上实现 **89.6%** 的故障定位覆盖；其中 **GPT‑4o mini** 的修复成功率最高 **74.18%**。  
- **意义**：首次把 **形式化规范** 作为 LLM 修复的“金标准”判定器，显著提升 APR 的可靠性，打开了 **形式化+生成式 AI** 的协同新局面。

---

### 7. 针对 Autonomous Valet Parking 的运行时安全不确定性量化  
**论文**：*Enhancing Uncertainty Quantification for Runtime Safety Assurance Using Causal Risk Analysis and Operational Design Domain*  

- **挑战**：深度学习感知模块对环境变化极度敏感，传统不确定性量化缺乏环境上下文。  
- **方法**  
  1. **风险因果分析**：基于 **HARA** 与 **故障树** 明确关键运行条件（如光照、障碍物密度）。  
  2. **统一 Bayesian Network**：将 **环境观测**、**模型数据不确定性**、**任务风险** 三者共建 BN。  
  3. **运行时推理**：实时将感知的环境变量注入 BN，得到安全估计的 **期望值** 与 **方差**。  
- **案例**：在 **Automated Valet Parking（AVP）** 的 **Object Detection** 子系统上验证，展示了在不同光照条件下安全置信度的动态变化。  

> **创新点**：把 **因果风险模型** 与 **贝叶斯不确定性** 融合，并通过实时感知数据激活，提供了比静态 Monte‑Carlo 更具解释性的安全度量。

---

### 8. Reservoir Computing 专属 LLM 辅助文档 – ReservoirChat  
**论文**：*ReservoirChat: Interactive Documentation Enhanced with LLM and Knowledge Graph for ReservoirPy*  

- **目标**：降低 **Reservoir Computing**（时序神经网络）库 **ReservoirPy** 的使用门槛，并提升 LLM 对特定领域代码的准确度。  
- **技术路径**  
  1. **Retrieval‑Augmented Generation (RAG)**：检索内部文档、示例代码后拼接至 prompt。  
  2. **知识图谱**：将库的类、函数、参数关系建模为图谱，供 LLM 在生成答案时参考。  
  3. **交互式 ChatGPT‑style 界面**：用户可在同一窗口写代码、调试、查询概念。  
- **实验结果**：  
  - 在 **代码生成** 任务上，基于 **Codestral‑22B** 的模型相较原始模型提升 **约 18%** 的准确率。  
  - 对通用知识问答，ChatGPT‑4o 与 NotebookLM 稍占优势，但在 **ReservoirPy 细节** 上表现更佳。  

> **价值**：展示了 **“领域特化 + 外部知识”** 组合是提升 LLM 在专业工具使用时可靠性的有效路径。

---

### 9. 代码智能细粒度基准 – CoreCodeBench  
**论文**：*CoreCodeBench: Decoupling Code Intelligence via Fine‑Grained Repository‑Level Tasks*  

- **动机**：现有 LLM 代码评测（如 SWE‑bench）把一个仓库的全部功能当作单一指标，导致 **能力混淆** 与 **数据泄漏**。  
- **核心设计**  
  1. **CorePipe** 自动化框架：将 Python 仓库拆解为 **Atomized Tasks**（如 API 使用、异常处理、文档生成、单元测试写作等），每类任务对应独立的评测子集。  
  2. **可控难度**：通过调节任务的 **输入复杂度**、**依赖层级** 实现难度渐进，防止模型在同一任务上饱和。  
  3. **高质量数据**：保留 78.55% 的有效任务，相比 SWE‑bench‑Verified 的 31.7% 有显著提升。  
- **实验洞察**  
  - 主流 LLM（GPT‑4‑Turbo、Claude‑3、CodeLlama‑34B）在 **“代码理解”** 与 **“代码生成”** 两类任务上的排名出现交叉，证明 **代码能力是多维的**。  
  - 部分模型在 **文档生成** 上表现优秀，但在 **异常处理** 上表现平平，提示了 **针对性训练** 的必要性。  
- **开放资源**：CorePipe、数据集均已开源，提供 **可复现、可扩展** 的评测生态。  

> **前景**：为 LLM 代码能力提供细粒度诊断，帮助研究者定位模型薄弱环节，进而指导 **任务导向的微调** 与 **数据增强**。

---

### 10. 软件工程中的幽默——文献综述与分类框架  
**论文**：*The Role of Humour in Software Engineering -- A Literature Review and Preliminary Taxonomy*  

- **研究空白**：虽然幽默在创意、团队凝聚力上被广泛认可，但在 **软件工程团队** 中的系统性研究仍稀缺。  
- **工作产出**  
  1. **系统性文献回顾**：覆盖心理学、社会学、组织行为学等 70 余篇相关文献。  
  2. **初步分类**：基于 **理论（如 Benign Violation Theory）**、**风格（讽刺、自嘲、情境笑话）**、**模型（情绪调节模型）**、**量表（Humor Styles Questionnaire）** 进行四层次划分。  
  3. **实践指南**：提出 **“负责使用幽默”** 的原则，提醒避免跨文化
