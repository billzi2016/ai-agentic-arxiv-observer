# 2025-07-28 · cs.SE · Part 1/1

> 论文数：15 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑07‑28 cs.SE 当日研究动态报告  

**数据来源**：本报告基于 arXiv 2025‑07‑28 当日 cs.SE（软件工程）板块公开的 15 篇论文的标题与摘要，严格遵循原文信息，未进行任何捏造或推断。  

---

## 一、当日热点方向概览  

| 方向 | 代表性论文（编号） | 关键技术/主题 |
|------|-------------------|----------------|
| **1️⃣ LLM 在软件工程全链路的渗透** | 3、4、5、8、9、14、15 | 代码生成、自动测试、缺陷修复、代码补全、架构设计、类型推断、评估基准 |
| **2️⃣ 软件供应链安全与依赖可视化** | 2、6、7、10 | SBOM + SCA 融合图谱、API‑Snapshot 兼容性检测、面向 NoSQL 的白盒模糊、结构化输入的图约束生成 |
| **3️⃣ 新型软件测试与错误放大技术** | 4、6、7、10、12 | 需求意图驱动的测试生成、快照式兼容性检测、搜索式模糊、图‑约束输入生成、黑盒稀有事件回归 |
| **4️⃣ 量子软件调试的统计方法** | 1 | 通过概率度量区分程序 bug 与硬件噪声 |
| **5️⃣ 开发者行为与工具采纳的社会技术研究** | 11、13 | GenAI 使用动因、编辑对 Stack Overflow 回答质量的影响 |

> **整体趋势**：LLM 成为软件工程几乎所有子领域的“底层驱动”，但同时伴随对 **可解释性、评估基准、隐蔽因素** 的关注；在安全层面，**图模型** 与 **快照** 成为增强供应链可视化和兼容性检测的主要手段；测试方面，**需求驱动**、**结构化约束** 与 **黑盒放大** 正在从理论走向工具实现。

---

## 二、代表性工作及核心贡献（按方向展开）

### 1️⃣ LLM 在代码生成、测试、修复、补全、架构设计与类型推断的全景

| 编号 | 题目 | 任务场景 | 方法亮点 | 实验/评估 |
|------|------|----------|----------|------------|
| **3** | **GeoJSEval: An Automated Evaluation Framework for Large Language Models on JavaScript-Based Geospatial Computation and Visualization Code Generation** | 评估 LLM 在 JavaScript 地理空间计算/可视化代码生成的能力 | 首个 **多模态、函数级** 自动评测框架；包含 **GeoJSEval‑Bench**（432 函数任务、2071 结构化测试用例），覆盖 5 大前端地理库和 25 类数据 | 对 18 种主流 LLM 进行横向比较，发现 **空间语义理解** 与 **函数调用准确率** 为主要瓶颈 |
| **4** | **Generating Project‑Specific Test Cases with Requirement Validation Intention** | 依据需求验证意图自动生成项目专属单元测试 | **IntentionTest** 采用 **检索‑编辑** 流程：先检索项目内部可复用测试作为参考，再利用 LLM 按“测试目标 + 前置条件 + 期望结果”编辑；引入真实需求意图描述 | 在 3 680 条测试上比四个基线提升 **28.1%‑37.6%** 杀死率、**16.9%‑23.9%** 覆盖率，且生成的通过率提升 **23.7%‑49.0%** |
| **5** | **LLM‑Based Repair of Static Nullability Errors** | 修复 Java 静态空指针（nullability）检测后残留的误报/真阳错误 | **NullRepair** 将 LLM 嵌入 **决策流图**，结合 **200 条真实错误的手工分析**；利用安全/不安全使用区间、错误‑free 示例作为 Prompt 上下文，迭代交互生成补丁 | 在 12 个真实项目（共 1 119 条错误）上修复 **63%**；所有单元测试在 10/12 项目全部通过，另两项目 ≥ 98% 通过 |
| **8** | **Enhancing Project‑Specific Code Completion by Inferring Internal API Information** | 在项目内部 API 未显式导入的情形下提升代码补全准确性 | 建立 **内部 API 知识库**：自动收集使用实例与语义描述；在检索‑增强生成（RAG）框架中为 LLM 提供 “隐式 API” 线索；并推出 **ProjBench**（去除泄露 import 的真实项目基准） | 在 ProjBench 与 CrossCodeEval 上 **代码精确匹配** 提升 **22.72%**，**标识符匹配** 提升 **18.31%**；与现有基线联合使用时提升更达 **47.80%** / **35.55%** |
| **9** | **Repairing vulnerabilities without invisible hands. A differentiated replication study on LLMs** | 验证 LLM 漏洞修复是否依赖“训练数据泄漏”或完美定位等隐形条件 | 通过 **人为偏移** 漏洞定位（将提示中的行号错误移动 n 行）来破坏模型记忆；两阶段 LLM（生成‑审查）管线；采用 **Agresti‑Coull‑Wilson** 统计误差率 | 对 **Vul4J** 与 **VJTrans** 基准的实验显示，定位错误导致正确补丁率显著下降，表明 **“不可见之手”** 对先前高报绩效的贡献不容忽视 |
| **14** | **MAAD: Automate Software Architecture Design through Knowledge‑Driven Multi‑Agent Collaboration** | 自动化生成软件架构蓝图并给出质量属性评估报告 | **MAAD** 采用 **四角色多智能体系统**（Analyst、Modeler、Designer、Evaluator）并配合 **知识库驱动**；对标 **MetaGPT** 基线进行案例与对比实验；评估使用 **GPT‑4o、DeepSeek‑R1、Llama 3.3** 三种 LLM | 在 11 份行业需求规格上，MAAD 产出更完整的架构组件与结构化评估报告；GPT‑4o 在生成质量上领先，凸显 **LLM 选型** 对 MAS 效果的关键性 |
| **15** | **TypyBench: Evaluating LLM Type Inference for Untyped Python Repositories** | 评估 LLM 在整个 Python 项目层面的类型推断能力 | 构建 **TypyBench** 基准，提出 **TypeSim**（语义相似度）与 **TypeCheck**（跨文件类型一致性）两项指标；覆盖 50 个高质量仓库 | 实验表明 LLM 在 **TypeSim** 上得分尚可，但在 **嵌套类型** 与 **仓库级一致性** 上表现不佳，提示后续研究需从 **一致性** 入手 |

> **共性**：大多数工作都围绕 **“LLM + 结构化/领域知识”** 进行设计——从 **检索‑增强**、**决策流图**、**知识库** 到 **多智能体协作**，试图克服单纯大模型的“上下文盲区”。  
> **差异亮点**：  
> - 3 号工作提供 **统一化、自动化的评估平台**（GeoJSEval），填补了地理空间代码生成的评测空白。  
> - 4 号工作把 **需求意图** 形式化为可检索的“测试目标”信息，直接提升生成测试的业务相关性。  
> - 5 号工作在 **静态分析** 与 LLM 交互之间加入 **安全区域划分**，大幅降低误修复风险。  
> - 8 号工作首次系统化 **内部 API 推断**，解决了代码补全中 “隐式依赖” 的痛点。  
> - 9 号工作采用 **定位偏移实验**，提供了对 LLM 漏洞修复可信度的严谨审视。  
> - 14 号工作把 **多智能体系统** 与 **LLM** 深度结合，展示了在高层次设计（架构）任务上的可行路径。  
> - 15 号工作则从 **评测方法** 入手，提出了 **跨仓库一致性** 的新评价维度。

---

### 2️⃣ 软件供应链安全、依赖可视化与兼容性检测

| 编号 | 题目 | 关注点 | 方法创新 | 实验规模 |
|------|------|--------|----------|----------|
| **2** | **VDGraph: A Graph‑Theoretic Approach to Unlock Insights from SBOM and SCA Data** | 将 **SBOM**（Software Bill of Materials） 与 **SCA**（Software Composition Analysis） 结果统一映射为 **知识图谱**，揭示跨层依赖‑漏洞传播路径 | 将两类工具输出转化为 **VDGraph**（基于 Neo4j 的图模型），形式化冲突解决；通过 **深度查询** 发现 “风险集中点” 与 **依赖深度**（大多数漏洞出现在第 3 层及更深） | 在 21 个流行 Java 项目上完成图构建并进行风险点定位 |
| **6** | **Client‑Library Compatibility Testing with API Interaction Snapshots** | 检测库升级带来的 **行为破坏**（BBC） 而非仅编译错误 | **Gilesi** 框架在运行时拦截 API 调用，记录 **协议、输入/输出、异常** 为快照；库升级后比较快照差异，自动判定兼容性破坏 | 在若干真实 client‑library 对（人工植入 BBC）上展示能够检测到传统回归测试遗漏的兼容性问题 |
| **7** | **Search‑Based Fuzzing For RESTful APIs That Use MongoDB** | 为 **MongoDB** 交互的 RESTful API 提供结构化的白盒模糊测试 | 在 **EvoMaster** 基础上加入 **运行时数据库状态捕获** 与 **直接注入 NoSQL 数据** 的能力，解决数据库状态难以准备的问题 | 对 6 个开放源码 RESTful API 实验，代码覆盖提升 **最高 18%**，并超越 4 种领先的黑盒模糊工具 |
| **10** | **Generating Highly Structured Test Inputs Leveraging Constraint‑Guided Graph Refinement** | 针对 AI 系统处理的 3D **mesh / point‑cloud** 等高度结构化数据进行有效测试输入生成 | **GRAphRef** 将结构化数据抽象为 **属性图**，在 **相邻相似性** 引导的变异后使用 **约束修复** 步骤保证结构合法；对比 AFL、MeshAttack、Saffron 等基线 | 在 8 个真实的 mesh‑processing AI 系统上显著提升 **结构合法率** 与 **语义保持率**（预测一致性） |

> **共性**：四篇工作均采用 **图结构**（依赖图、快照图、约束图）或 **运行时记录** 的方式提升 **可视化、可追溯** 与 **自动化检测** 能力；它们共同指出 **供应链/依赖层面的风险** 主要聚集在 **深层次、跨项目的传递**，并提供了 **工具链**（Neo4j、Gilesi、EvoMaster‑Mongo、GRAphRef）作为可直接复用的实现。

---

### 3️⃣ 软件测试与错误放大创新

| 编号 | 题目 | 关键技术 | 目标/优势 |
|------|------|----------|-----------|
| **4** | 需求意图驱动测试生成（见上） | 检索‑编辑 + LLM | 生成更贴合需求的高质量测试 |
| **6** | API Snapshot 兼容性检测（见上） | 快照记录 + 差异对比 | 捕获行为破坏而非编译错误 |
| **7** | MongoDB‑aware 白盒模糊（见上） | 动态数据库状态捕获 + NoSQL 注入 | 提升覆盖率、捕获状态依赖缺陷 |
| **10** | 结构化输入的图‑约束生成（见上） | 图映射 + 约束修复 | 保证生成输入的结构合法性、语义一致 |
| **12** | **Black‑Box Bug‑Amplification for Multithreaded Software** | 将 **稀有事件回归** 视为 **概率预测**，训练 **回归模型**（ensemble）在黑盒下指导输入搜索 | 在 17 种并发 bug 上实现 **10 倍** 以上的触发率提升，
