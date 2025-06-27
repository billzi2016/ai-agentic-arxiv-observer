# 2025-06-20 · cs.SE · Part 1/1

> 论文数：10 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑20 cs.SE 研究动态报告  

**来源**：当日 arXiv（cs.SE）共 10 篇论文（标题 + 摘要）。  
**撰写原则**：全部基于摘要原文，仅对概念进行解释性阐释；专有名词、模型、数据集、方法名称保持原英文不译；报告结构分为热点方向、代表性工作、创新方法、值得关注的趋势四大块，并对每篇论文的核心贡献、技术特点、应用场景、实验对象进行完整描述。

---

## 一、热点方向概览

| 方向 | 关键关键词 | 代表性论文（编号） |
|------|------------|-------------------|
| 1️⃣ **可信赖 AI（鲁棒性、可靠性、可解释性、责任归属）** | Robustness、Reliability、Accountability、Explainable Testing、Fairness、Explanation Needs | ①、②、④、⑥ |
| 2️⃣ **软件系统的自动化验证与测试** | V&V、BDD、Behavior‑driven Development、iv4XR、长时段回归、自动化游戏测试 | ②、⑤、⑥ |
| 3️⃣ **大语言模型（LLM）在软件工程中的新角色** | Code LLM、Code Authorship Attribution、Unlearning、SWE‑Bench、Prompt Sensitivity、Semantic Mutation | ⑦、⑧、⑨、⑩ |
| 4️⃣ **量子计算在软件工程优化中的探索** | Quantum Optimization、Search‑Based Software Engineering (SBSE) | ③ |
| 5️⃣ **跨界方法论（从原理到工具）的系统化梳理** | Systematic Literature Review、Roadmap、Benchmark Design、指标体系 | ①、③、⑨、⑩ |

总体来看，**“可信赖 AI 与自动化测试”**以及**“LLM 在软件工程的任务化落地”**是本日最为活跃的两大研究潮流；量子优化仍处于**系统性评估阶段**，提供了对未来可能突破的宏观视角。

---

## 二、代表性工作详解

### 1. 可信赖 AI 与责任归属  

| 编号 | 标题 | 核心贡献 | 方法/工具 | 任务场景 | 实验/案例 |
|------|------|----------|-----------|----------|-----------|
| ① | **Accountability of Robust and Reliable AI‑Enabled Systems: A Preliminary Study and Roadmap** | 首次系统化提出 **鲁棒性‑可靠性‑责任归属** 三位一体的评估框架，梳理概念演进、挑战与方法，并用案例展示测试需求 | 文献回顾 + 案例研究（未指明具体系统） | 面向所有实际部署的 AI 系统（例如工业控制、智能客服） | 通过一个真实案例说明如何在测试中加入 **accountability** 维度 |
| ② | **Revolutionizing Validation and Verification: Explainable Testing Methodologies for Intelligent Automotive Decision‑Making Systems** | 将 **可解释性** 融入 ADS（自动驾驶系统）V&V 流程，提出 LLM 生成可解释测试场景、实时仿真验证、测试 Chatbot | 需求精化、LLM 生成测试场景、Test Oracle、Explanation Generator、Test Chatbot | 自动驾驶决策模型（多模态感知 + 复杂决策） | 计划开展实证研究，对比传统手工测试的诊断效率与透明度 |
| ④ | **Identifying Explanation Needs: Towards a Catalog of User‑based Indicators** | 建立 **解释需求指示器目录**（行为、系统事件、情感）并通过线上自报告实验验证其关联性 | 在线调研、指标统计、关联分析 | 任何需要 **运行时解释触发** 的交互系统（如智能助手、AI 驱动的业务系统） | 收集 17+8+14 项指标，形成可在 telemetry 中实时监测的触发条件 |
| ⑥ | **Software Fairness Testing in Practice** | 通过 22 位业界从业者访谈，揭示 **公平性测试** 在实际 AI 项目中的落地瓶颈（概念模糊、工具缺乏、数据质量） | 访谈法 + 主题编码 | AI/ML 产品（推荐系统、金融风控、招聘） | 归纳出“概念‑工具‑度量‑时间”四大痛点，为后续工具化提供需求清单 |

**共性**：四篇工作均聚焦 **“AI 系统可信赖的评估/治理机制”**，强调 **可解释性** 与 **责任归属**（①、②、④）或 **公平性**（⑥）是实现信任的关键要素。它们的区别在于：①偏宏观的概念框架与路线图；②提供具体的 **测试方法** 与 **LLM 辅助生成**；④聚焦 **用户侧的需求触发信号**，为解释系统提供自适应的触发机制；⑥则从 **行业实践视角** 揭示公平性测试的落地难点。

**创新点**：  
- 将 **LLM** 用于生成 **解释性测试场景**（②）是首次在 ADS V&V 中引入大模型的尝试。  
- **PROD**（后文见第 3 类）与 **解释需求指示器**（④）共同展示了从 **模型层面** 与 **用户行为层面** 双向实现解释需求的趋势。  
- 通过 **访谈数据**（⑥）明确了学术‑业界之间的“概念‑工具”落差，为后继的 **可操作工具链** 指明了方向。

### 2. 自动化验证与测试（游戏、长时段回归）

| 编号 | 标题 | 核心贡献 | 方法/工具 | 场景 | 实验对象 |
|------|------|----------|-----------|------|----------|
| ②（同上） | 同上（自动驾驶） | 将解释性嵌入 V&V 流程 | LLM、仿真、Chatbot | 自动驾驶 | 未来计划的仿真实验 |
| ⑤ | **Behavior Driven Development for 3D Games** | 将 **BDD** 融入 **iv4XR** 框架，实现 **人可读的测试脚本** 与 **长时段自动回归**，降低游戏测试门槛 | iv4XR + BDD（Gherkin‑style 语法）+ tactical programming | 复杂 3D 游戏（Space Engineers、LabRecruits） | 工业合作案例显示能够自动化回归、长玩测试 |

**共性**：两篇均强调 **“可读、可维护、自动化”** 的测试表达；分别在 **自动驾驶**（安全关键）与 **3D 游戏**（娱乐交互）两个高复杂度领域落地。区别在于 ② 侧重 **解释性、实时诊断**，而 ⑤ 侧重 **语言层面的可读性（BDD）** 与 **长时间段的回归场景**。

**创新点**：  
- **iv4XR + BDD** 的组合让非专业测试人员也能编写自动化脚本，解决了 **技术壁垒**（⑤）。  
- **Explainable Testing**（②）则通过 **Test Chatbot** 实现 **交互式诊断**，为安全关键领域提供了新型的人机协作模式。

### 3. 大语言模型在软件工程的任务化探索

| 编号 | 标题 | 核心贡献 | 方法/模型 | 数据集/基准 | 实验对象 |
|------|------|----------|-----------|--------------|----------|
| ⑦ | **Reassessing Code Authorship Attribution in the Era of Language Models** | 首次大规模实证评估 **Transformer‑based Code LMs**（两大模型 + 五小模型）在 **代码作者归属**（CAA）任务上的表现，辅以可解释性分析 | Code‑specific LMs（如 CodeBERT、CodeGPT 等） | 6 套数据（共 12k 代码片段、463 位开发者） | CAA 任务的准确率、鲁棒性 |
| ⑧ | **Large Language Model Unlearning for Source Code** | 提出 **PROD** 方法，实现 **源码级精确遗忘**，在不显著削弱模型整体能力的前提下删除特定代码片段 | 目标 token 零概率 + 重新归一化 | 三个下游任务（版权代码、非安全代码、废弃 API）+ PDR 指标 | 多系列 LLM（不同规模） |
| ⑨ | **Dissecting the SWE‑Bench Leaderboards** | 首次全景式审视 **SWE‑Bench** (Lite & Verified) 上 80 种 LLM/Agent 方案的提交者属性、LLM 使用情况、系统架构 | 统计分析、架构分类 | SWE‑Bench（真实 Issue + PR） | 79+99 条提交（共 178 条记录） |
| ⑩ | **Re‑Evaluating Code LLM Benchmarks Under Semantic Mutation** | 构建 **prompt 语义保留变体框架**，在 8 项代码基准、10 个开源 LLM 上测试 100 种同义 prompt，量化 **Prompt Sensitivity** 对模型排名的影响 | 语义等价模板生成 + 统计评估 | 8 代码基准任务 | 10 开源 LLM（如 Llama‑2‑Code、StarCoder 等） |

**共性**：四篇均围绕 **LLM 在软件工程中的可靠性** 与 **可控性** 展开：①、⑧ 关注 **模型内部记忆/遗忘**，⑨、⑩ 关注 **评估框架的公平性与鲁棒性**。它们共同呈现出 **“LLM → 任务 → 可解释/可控/可评估”** 的研究路线。

**创新点**：  
- **PROD**（⑧）实现 **“外科手术式忘记”**，通过仅削减目标 token 的概率，显著降低忘记对整体语言能力的副作用。  
- **Prompt 语义保持变体**（⑩）展示了即使是细微的提示词差异，也会导致 **模型表现大幅波动**，为基准设计提出了严苛的稳定性要求。  
- **SWE‑Bench 领袖画像**（⑨）提供了 **产业生态图谱**（专有 LLM 占优、Agent 与非 Agent 并存），帮助社区了解当前竞争格局与技术路线。

### 4. 量子优化在软件工程中的系统综述

| 编号 | 标题 | 核心贡献 | 方法/算法 | 关注子领域 | 研究空白 |
|------|------|----------|-----------|------------|----------|
| ③ | **Quantum Optimization for Software Engineering: A Survey** | 首次系统性回顾 **量子/量子启发式算法** 在 SE 优化问题中的应用，筛选 77 篇核心文献，绘制研究热点与空白 | Quantum Annealing、Variational Quantum Algorithms 等 | SE Operations、Software Testing | 其他 SE 活动（如需求工程、维护）亟待研究 |

**创新点**：在 **SBSE**（搜索式软件工程）社区中引入 **量子计算** 视角，为后续 **量子‑SE 跨界** 项目提供了文献地图与研究议程（如量子资源约束、噪声容忍算法）。

---

## 三、创新方法亮点（从技术层面抽丝剖茧）

| 方法名称 | 所属论文 | 关键技术点 | 为何创新 |
|----------|----------|------------|-----------|
| **Explainable Test Scenario Generation (LLM‑driven)** | ② | 使用大语言模型自动生成带解释的测试场景；加入 **Test Oracle** 与 **Explanation Generator**；实时仿真验证 | 将 LLM 从 **代码生成** 扩展到 **测试需求**，首次把 **可解释性** 直接注入 V&V 流程 |
| **Explanation‑Need Indicators Catalog** | ④ | 通过用户行为、系统事件、情感状态三大维度构建 **17+8+14** 项运行时可捕获指标；关系分析映射到解释需求强度 | 将 **解释触发** 由人为阈值转向 **数据驱动、实时感知**，为自适应解释系统奠定基础 |
| **Behavior‑Driven Development for iv4XR** | ⑤ | 将 **Gherkin‑style** BDD 语句映射到 iv4XR 自动化代理；加入 **tactical programming** 支持长期（长玩）测试 | 把 **业务可读语句** 直接转化为 **游戏代理动作**，显著降低非技术人员编写自动化脚本的门槛 |
| **PROD (Precise Removal Of Disallowed tokens)** | ⑧ | 将待遗忘 token 的输出概率直接置零，随后重新归一化分布；兼顾 **忘记质量** 与 **模型效用** | 与传统的 **后训练微调** 不同，PROD 通过 **概率层面裁剪**，实现“精准忘记、低副作用” |
| **Semantic‑Preserving Prompt Mutation Framework** | ⑩ | 设计 **100 组语义等价** 的 Prompt 模板；对每组进行 **绝对/相对** 性能统计；引入 **Prompt Sensitivity** 概念 | 为代码基准提供 **多样化、鲁棒的评估** 手段，防止单一 Prompt 造成的评价偏差 |
| **SWE‑Bench Leaderboard Profiling** | ⑨ | 对所有提交进行 **提交者类型、产品可用性、LLM/Agent 使用、体系结构** 四维分析；绘制生态分布图 | 首次提供 **黑箱 leaderboard** 背后的 **白箱画像**，帮助研究者定位创新点与商业化趋势 |

---

## 四、值得关注的趋势与前瞻

1. **从“安全/公平”到“可解释·可追责” 的完整闭环**  
   - ① 提出 **责任归属** 为可信赖 AI 的根本；②、④ 在 **测试/运行时** 引入解释需求的技术实现；⑥ 把 **公平性** 作为伦理层面的可验证指标。这表明学术界正从 **单一属性**（如鲁棒性）转向 **多维度、可审计** 的 AI 质量体系。

2. **LLM 正向渗透到软件工程的每个环节**  
   - **代码生成** 已成熟，当前研究关注 **代码忘记**（⑧）、**作者归属**（⑦）、**评估方法稳健性**（⑩），以及 **实际部署生态**（⑨）。这三条主线共同指向 **LLM 的治理**：即如何让模型记得该记得的、忘记该忘记的，同时提供 **可靠的评估**。

3. **测试与验证的“人机协同”正在形成**  
   - **Explainable Testing + Chatbot**（②）与 **BDD‑driven iv4XR**（⑤）展示了 **自然语言/行为语言** 与 **自动化执行引擎** 的双向映射。未来可能出现 **对话式测试平台**，开发者只需描述需求，系统自动生成、执行、解释测试。

4. **量子计算仍处于“概念验证+系统梳理”阶段**  
   - ③ 的系统性综述显示 **SE 操作、测试** 已有一定量子探索，但 **需求工程、维护等** 仍是空白。可预期在 **量子硬件成熟**（如更低错误率的超导/离子阱平台）后，针对 **高维搜索**（如大规模测试用例生成）会出现 **专用量子求解器**。

5. **基准设计的“鲁棒性危机”**  
   - ⑩ 揭露 **Prompt Sensitivity** 会导致模型排名大幅波动，提示社区需要 **多 Prompt、统计稳健** 的评估框架。结合 ⑨ 的 leaderboard 调研，未来基准可能演进为 **多维度、可解释、可追溯** 的 **“Benchmark‑as‑Service”**。

6. **行业与学术之间的落差仍然显著
