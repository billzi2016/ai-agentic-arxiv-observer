# 2026-04-29 · cs.SE · Part 1/1

> 论文数：31 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑04‑29 cs.SE 日度研究动态报告**  
（共 31 篇论文，全文基于摘要内容撰写，保持原始专有名词、模型、数据集等英文不译）

---

## 📌 一、当日热点方向概览

| 热点方向 | 涉及论文（序号） | 主要关注点 |
|----------|------------------|------------|
| **LLM 与 Agentic AI 在软件工程全链路的渗透** | 1、2、5、6、7、10、11、24、25、29、31、20 | LLM 在数据处理、自动化文档、代码生成、测试驱动、能源优化、研究软件协同等多层面的创新与风险 |
| **软件可靠性、缺陷预测与残留缺陷分析** | 13、14、15、16、18、22 | 通过机器学习、图模型、微服务异构特征、智能基准等手段提升缺陷定位、根因定位、代码质量评估 |
| **自动化代码生成、文档与评估基准** | 6、7、22、23、24、28、30 | 面向 RepoKG、语义克隆、类级别生成基准（ClassEval‑Pro）以及 CI‑Repair‑Bench 等新基准的构建与评估 |
| **CI / CI‑Repair 与自动化修复** | 21、26、27、28 | 热修复行为、CI 失败复现（PhantomRun）、模块化测试改进（Emote）以及面向 CI 工作流的修复基准 |
| **微服务根因定位与异构图学习** | 14、23 | 异构图（NexusRCL）与结构化安全测试的融合 |
| **边缘计算与车联网计算卸载** | 4 | 多层计算卸载流水线 + 改进的粒子群优化（PSO） |
| **软件工程教育、技能匹配与未来人才需求** | 12、30 | 高校课程与行业需求的匹配、AI‑时代的教育改革 |
| **安全与能源监控** | 19、25、18 | RAPL 能源监控开销、LLM‑驱动的能耗参数优化、智能合约安全范式对比 |

> **总体趋势**：LLM 正从“代码补全”向 **Agentic AI**（可自行规划、跨库、跨阶段执行）演进；与此同时，**可靠性**（缺陷预测、根因定位）与 **可复现的自动化修复** 仍是工业落地的关键瓶颈；大量 **新基准**（ClassEval‑Pro、CI‑Repair‑Bench、NexusRCL 等）正出现，以支撑细粒度评测。

---

## 📚 二、代表性工作详细梳理

### 1️⃣ LLM 与 Agentic AI 在软件工程全链路的渗透

| 论文 | 核心贡献 | 方法特点 | 任务场景 & 实验 |
|------|----------|----------|----------------|
| **[1] LLM‑Assisted Empirical Software Engineering** | 系统化综述 50 篇 2020‑2025 年 LLM 在 ESE 中的使用，划分 69 种任务。 | 通过**定性+定量**分析，归纳 LLM 在**数据处理/分析**阶段的自动化占比，指出“决策支持”仍稀缺。 | 报告复现性不足、hallucination、prompt‑sensitivity 等问题；提供 5 条研究议程。 |
| **[2] Agentic AI in the Software Development Lifecycle** | 提出 **六层参考架构**，首次对 **Agentic SDLC (A‑SDLC)** 与传统 SDLC 进行对比。 | 归纳 **Claude Code、OpenHands、MetaGPT** 等系统的“仓库级/特性级”执行能力；给出 **SWE‑bench Verified** 性能从 1.96%→78.4% 的时间线。 | 综合文献、企业案例，定量报告 **13.6%‑55.8%** 的时间节约；指出 5 大未解问题（评估、治理、技术债务、技能再分配、注意力经济）。 |
| **[5] Speculative Decoding on Software Engineering Tasks** | 首次对 **Speculative Decoding (SD)** 在代码生成、编辑、修复等 SE 场景进行系统评测。 | 对比 **model‑based**（基于小模型预测）与 **model‑free**（基于外部语言模型）两大类 SD 策略，探讨 **任务可预测性** 对加速效应的影响。 | 发现 **小模型** 获得更高加速比；模型‑free 更适用于仓库层次的编辑/修复；给出 **参数调优指南**。 |
| **[6] RepoDoc** | 采用 **仓库知识图 (RepoKG)** 为文档生成提供结构化语义支撑，实现增量更新。 | 三阶段：① KG 构建（抽取实体&关系）② 模块聚类（层次化）③ **基于 Agent 的生成**（查询 KG，生成跨引用文档 & Mermaid 图）。 | 在 24 个跨 8 种语言的仓库上，**API 覆盖提升 32.5%**、文档完整度提升 10.4%，生成速度提升 3×，增量更新耗时下降 73%。 |
| **[7] Identifying Semantic Clones of Solidity Functions** | 通过 **代码+注释** 语义分析，检测 Solidity 语义克隆；首次利用 LLM 为缺失注释代码生成摘要。 | 建立 300k 合约数据集，手工验证 1,155 对函数，精度 59%（同义函数 84%），召回 97%。加入 **LLM‑generated summaries + BERT sentence‑transformer**，对无注释代码的克隆检测精度提升至 75%。 | 为智能合约安全审计提供 **语义层面** 的克隆检测基准。 |
| **[10] Recommendations for Efficient and Responsible LLM Adoption** | 从三家企业的 **多案例研究 + 在线调查** 提炼 **七条可操作建议**（AI 助手定位、利益相关者满意度、任务范围、工作流影响、监督机制、技能需求、法规映射）。 | 汇总 **用户访谈、主题分析、调查量表**，对每条建议进行实证可信度评估。 | 调查显示 **90%+** 受访者认同建议的相关性，为企业制定 LLM 使用治理提供参考。 |
| **[11] TDD Governance for Multi‑Agent Code Generation via Prompt Engineering** | 将 **Test‑Driven Development (TDD)** 原则形式化为 **prompt‑level 与 workflow‑level** 的治理机制。 | 设计 **机器可读 manifesto**，在四层架构中分别控制 **plan、generate、repair、validate**；实现 **相位排序、bounded repair loops、validation gates、atomic mutation**。 | 通过实验表明可提升 LLM 代码生成的 **稳定性 & 可重复性**。 |
| **[24] Beyond Accuracy: LLM Variability in Evidence Screening for SLRs** | 对 12 个 LLM（OpenAI、Google Gemini、Anthropic、Llama）与 4 种传统分类器在 **系统综述筛选** 任务上进行对比。 | 实验变量：**temperature=0**、不同输入组合（摘要、标题、关键词）。 | 发现 **LLM** 存在显著 **非确定性**，摘要缺失导致性能骤降，加入标题/关键词提升不显著；整体上 **未必优于传统模型**，提示在实际工作流中需进行 **pilot‑validation**。 |
| **[25] LLM‑Guided Runtime Parameter Optimization for Energy‑Efficient Model Inference** | 人机协同的 **LLM‑辅助参数调优** 框架，用 **Chat‑based LLM** 迭代搜索能耗最优参数。 | 通过 **增强 prompt 模板**，平均 **3.4 次** 收敛到能耗阈值（对比基线 5.2 次），并在不同硬件上实现 **更低每 token 能耗**，优于 Sobol 采样。 | 为大模型推理系统提供 **快速、硬件感知** 的能耗优化手段。 |
| **[29] Theory Under Construction** | 提出 **Comet‑H**——基于 **上下文多臂老虎机** 的 **prompt 自动机**，用于同步研究代码、理论与基准。 | 工作流包括 **ideation → implementation → evaluation → grounding → paper‑writing**，每一步均通过工作区 “deficit” 进行提示选择，配置 **半衰期** 记忆防止长悬而未决任务。 | 在 46 个真实科研软件仓库上实验，显示 **F1 = 0.768**（对比基线 0.364），验证了 **LLM‑驱动研发循环的可行性**。 |
| **[31] Self‑Evolving Software Agents** | 结合 **BDI**（信念‑欲望‑意图）模型与 LLM，使软件代理能够 **自我演化目标、推理与代码**。 | 设计 **Evolve 模块**，在执行循环中捕获经验、发起需求、让 LLM 产生设计与实现代码并部署。 | 实验显示代理在动态多智能体环境中能够 **自主发现新目标并生成可执行行为**，但在 **行为继承 & 稳定性** 上仍有局限。 |
| **[20] Cognitive Atrophy and Systemic Collapse in AI‑Dependent SE** | 提出 **“Epistemological Debt”** 概念，警示 **LLM 替代人类思考** 带来的认知/系统退化风险。 | 以 **2026 Amazon** 大规模故障案例为佐证，阐述 **“mechanized convergence”** 导致的软件生态同质化与脆弱性。 | 呼吁在 **AI‑辅助开发** 中必须加入 **严格的人机交互与教育机制**，防止“认知萎缩”。 |

#### 共同点与差异化亮点

- **共性**：所有工作均围绕 **LLM** 在软件工程不同环节的 **自动化、加速、或风险** 进行探索；强调 **实验可复现**（如公开数据、代码仓库）以及 **人机协同**（如 Prompt Engineering、Human‑in‑the‑Loop）。
- **差异**  
  - **[1] 与 [2]**：前者聚焦 **LLM 作为“工具”** 的 **任务层面**（数据处理、实验分析），后者则描绘 **“Agentic”** 系统在 **整个 SDLC** 的 **全局执行** 能力与架构。  
  - **[5] 与 [25]**：分别在 **推理加速**（Speculative Decoding）和 **能耗优化** 上展示 LLM 的 **二次利用**（加速推理、调参）。  
  - **[6]、[7]、[22]**：围绕 **结构化语义**（KG、语义克隆、类级别基准）提出 **新数据结构/评测方式**，推动 **代码生成质量评估**。  
  - **[10]、[11]、[24]**：关注 **治理、可重复性与评估变异**，提供 **行业/学术实践指南**。  
  - **[20]**：唯一从 **社会技术角度**（认知债务）警示 LLM 过度使用的长期风险。

### 2️⃣ 软件可靠性、缺陷预测与根因定位

| 论文 | 核心贡献 | 方法/实验 |
|------|----------|-----------|
| **[13] Will It Break in Production?** | 对 **Python** 系统的残余缺陷进行 **跨项目** 预测，证实 **传统特征模型**（RandomForest、XGBoost、CatBoost）优于 **LLM 与无监督模型**。 | 使用 4,000+ 标注缺陷 + 83 维度特征（产品、过程、统计、Python‑specific），**Recall 0.85‑0.9**，关键特征为 **年龄、代码变更率、开发者活跃度、文件/类大小**。 |
| **[14] Which Types of Heterogeneity Matter for Root Cause Localization in Microservice Systems?** | 提出 **NexusRCL**：一个 **半监督异构图** 框架，将 **服务节点** 与 **宿主节点** 视为不同类型，捕捉 **跨层异构故障传播**。 | 在两个工业基准上，Top‑1 准确率提升 **49.85%**，Top‑5 提升 **32.70%**；引入 **主动学习** 降低标注成本。 |
| **[15] What Makes Software Bugs Escape Testing?** | 大规模对比 **前置缺陷 vs. 后置缺陷**（C/C++、Java），揭示 **残余缺陷** 与 **代码演化、变更频率** 强关联。 | 14k+ 缺陷数据，发现后置缺陷多出现在 **老旧、高频修改、代码 churn** 区块，修复时间更长、复杂度更高。 |
| **[16] Reproducible Automated Program Repair Is Hard** | 系统化分析 **Defects4J** 在 **APR** 复现实验中的 **数据集质量问题**：约 **21.6%** 缺陷无法满足严格复现要求，另 **7.1%** 测试集过于宽松。 | 提出 **更严格的缺陷数据集要求**，并实现 **APR 评估框架** 自动检测 flaky test、欠指定测试。 |
| **[18] Comparing Smart Contract Paradigms** | 对比 **Solidity（命令式）** 与 **Move（资源导向）** 两种智能合约语言的 **安全检查密度** 与 **代码规模**。 | 实验显示 Move 将显式安全检查密度降低 **60%**（6.7% → 16.8%），但代码行数增大 **47%**，复杂度相当。开发者调研表
