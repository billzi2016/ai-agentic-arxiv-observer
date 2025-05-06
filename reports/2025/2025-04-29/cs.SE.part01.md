# 2025-04-29 · cs.SE · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑04‑29 cs.SE（软件工程）当日研究动态报告**  
（共 23 篇论文，依据摘要原文撰写，所有专有名词、模型、数据集、方法名保持英文原样）

---

## 一、热点方向概览  

| 热点方向 | 主要研究议题 | 代表性论文（编号） | 关键趋势 |
|----------|--------------|-------------------|----------|
| **1️⃣ 大模型（LLM）在软件工程中的应用与评估** | • 代码生成、错误修复、需求分析、设计说明、自动测试、软件安全 | 1、5、6、7、10、11、12、13、14、15、16、18、20、22 | ① LLM 逐步从“代码生成”向“全流程助理”延伸（如 ARCS、CrashFixer、LELANTE）。<br>② 伴随规模化部署，**安全、可信、可解释** 成为核心关注（Hallucination、LLMSC 漏洞、PEFT 低资源微调）。 |
| **2️⃣ 自动化测试与测试用例生成** | 基于进化算法、搜索、LLM、注释驱动等方法提升单元测试、系统级测试的效率与覆盖率 | 4、6、10、16、21 | ① 进化算法仍是重要的**基线**，但正在与 LLM、RAG 融合形成混合式方案。<br>② 直接利用自然语言或代码注释生成测试（LELANTE、基于注释的 TestGen）表现出可观的成功率。 |
| **3️⃣ 隐私、软件安全与供应链风险** | 隐私‑preserving 开发工具评估、代码安全检测与自动修复、LLM 供应链漏洞传播分析 | 3、12、15 | ① 实证评估（SLR）揭示现有隐私工具缺乏工业级验证。<br>② 对 **LLM 供应链** 的结构化风险（依赖图、漏洞传播）进行首次量化。 |
| **4️⃣ 软件追踪性与需求/规格管理** | 税onomies‑trace 链、需求沟通障碍、神经‑符号规格合成 | 8、9、20 | ① **Taxonomic Trace Links（TTL）** 用领域分类间接维护追踪，缓解传统 trace 的粒度与责任问题。<br>② 结合 **形式化符号分析**（Frama‑C）提升 LLM 生成的规范质量。 |
| **5️⃣ 开发实践与教育** | Notebook 方法命名、反思性学习、量子软件工程研究路线、低代码公平性基准平台 | 2、19、23、17 | ① Jupyter Notebook 方法命名呈现出 **简洁‑偏离传统** 的特征，可为教学工具提供数据支撑。<br>② 反思性学习在工作‑学习混合培养中表现出显著成长曲线。<br>③ 量子软件工程仍处于**概念化与标准化**阶段，亟需国产化路线图。 |

---

## 二、代表性工作细分与核心贡献  

### 1️⃣ LLM 在全流程软件工程中的渗透  

| 编号 | 题目 | 核心贡献 | 方法/模型亮点 | 实验对象 / 数据集 | 主要结论 |
|------|------|----------|----------------|-------------------|----------|
| **1** | *AI in Software Engineering: Perceived Roles and Their Impact on Adoption* | 首次从**心理模型**层面系统剖析开发者对 AI‑powered 开发工具的角色认知，提出 **Support** 与 **Expert** 两大角色分类。 | 采用 38 份访谈 + 102 份问卷的 **混合定性‑定量** 方法，进行因素分析。 | 开发者对 AI 的 **多角色认知** 与 **感知有用性/易用性** 正相关。建议工具采用 **自适应设计** 满足不同心理模型。 |
| **5** | *An Empirical Study on Common Defects in Modern Web Browsers Using Knowledge Embedding in GPT‑4o* | 利用 **GPT‑4o** 对 Chromium 与 Firefox 的缺陷进行 **自动化分类**，并与传统 TF‑IDF + K‑Means 方法对比。 | LLM‑驱动的 **语义嵌入 + 聚类** 流程。 | Firefox 在高缺陷组件上显著多于 Chromium，证明 LLM 在缺陷聚类上的优势。 |
| **6** | *CrashFixer: A crash resolution agent for the Linux kernel* | 第一个 **面向 Linux kernel** 的 LLM‑based 自动修复系统，基于 **kGymSuite** 完成大规模实验平台改造。 | 在 **kGym** 基础上实现 **hypothesis‑first** 修复策略；使用 **LLM** 生成补丁并通过 **编译/回归测试** 验证。 | 在公开及未公开的内核 crash 中，CrashFixer 能提出 **至少两条** 可行补丁，展示假设驱动的有效性。 |
| **7** | *ARCS: Agentic Retrieval‑Augmented Code Synthesis with Iterative Refinement* | 提出 **检索‑先行‑生成‑执行‑修复** 的闭环框架，无需对模型进行微调。 | 采用 **RAG** + **状态‑动作** 形式化，提供 **小/中/大** 三层控制器；在 HumanEval、TransCoder、LANL 科学代码上实现 **pass@1 最高 87.2%**。 | 证明检索前置显著降低 **hallucination**，并在大模型（Llama‑3.1‑405B）上取得领先。 |
| **10** | *ComplexVCoder: An LLM‑Driven Framework for Systematic Generation of Complex Verilog Code* | 针对 **大型、多层次 RTL** 设计，提出 **两阶段生成 + 中间表示 + 规则对齐 + domain‑specific RAG** 的完整流水线。 | 采用 **Intermediate Representation (IR)** 与 **rule‑based alignment**，并在 **55‑行 Qwen2.5 (32B)** 小模型上实现接近 GPT‑3.5 性能。 | 在 55 条真实 Verilog 基准上，功能正确率提升 **14.6%–22.2%**。 |
| **11** | *CoCo‑Bench: A Comprehensive Code Benchmark For Multi‑task Large Language Model Evaluation* | 构建覆盖 **code understanding / generation / modification / review** 四大维度的 **多语言、多难度** 基准，配合 **人工审校** 保证数据质量。 | 评测 7 大主流 LLM，揭示模型在 **代码审查** 等任务上的显著差异。 | 为 LLM‑code 研究提供 **统一、全面** 的评估平台。 |
| **12** | *Understanding Large Language Model Supply Chain: Structure, Domain, and Vulnerabilities* | 首次系统性绘制 **LLM 供应链依赖图**（PyPI、NPM），量化 **结构密度** 与 **漏洞传播**。 | 构建 15,725 节点 / 10,402 条边的有向图，标记 180 条 CVE。 | “局部稠密、全局稀疏”拓扑导致 **关键 hub（如 transformers）** 的安全风险极高，推荐针对 hub 实施 **重点加固**。 |
| **13** | *Using LLMs in Generating Design Rationale for Software Architecture Decisions* | 评估 LLM 在 **生成软件架构决策论证**（Design Rationale）中的可行性。 | 收集 100 条来自 SO、GitHub 的架构决策，使用 **zero‑shot / CoT / agent** 三种 prompting；测算 Precision≈0.27、Recall≈0.66、F1≈0.36。 | 虽然整体质量仍低于人工，但约 **65%‑70%** 的新增论点被专家认为 **有价值**，显示出 LLM 在**补充性论证**方面的潜力。 |
| **14** | *Hallucination by Code Generation LLMs: Taxonomy, Benchmarks, Mitigation, and Challenges* | 综述 **代码生成幻觉**（hallucination）的类型、现有基准、消除技术与未解挑战。 | 提出 **幻觉分类体系**（语义/结构/执行层面），列举 **CodeBLEU‑Hallucination、HumbleEval** 等基准。 | 为后续研究提供 **统一词表与评估框架**，呼吁更多 **可解释检测** 与 **修复机制**。 |
| **15** | *Secure Coding with AI -- From Detection to Repair* | 基于真实 **DevGPT** 数据集（2,315 条 C/C++/C# 代码）评估 LLM（GPT‑4.1、GPT‑5、Claude Opus 4.1）在 **安全漏洞检测与修复** 上的进步。 | 使用 **静态扫描 + 人工复核** 标注 56 处漏洞；对比 2024‑10 与 2025‑09 两轮实验。 | 检测率从约 50% 提升至 **75‑80%**，修复率同幅提升；但 LLM 仍会 **自信误报**，提示使用者需保持警惕。 |
| **16** | *LELANTE: Leveraging LLM for Automated Android Testing* | 将 LLM 直接映射自然语言测试描述到 **UI 操作**，实现 **免脚本** 的 Android 测试。 | 采用 **screen refinement** → **structured prompt** → **chain‑of‑thought** 动作生成；使用 **模型蒸馏** 降低成本。 | 在 390 条跨 10 应用的测试用例上，成功率 **73%**，展示 LLM 能桥接自然语言与 UI 交互的可行性。 |
| **18** | *An Empirical Study on the Capability of LLMs in Decomposing Bug Reports* | 探究 LLM（ChatGPT、DeepSeek）在 **将复杂 bug 报告拆解为子任务** 的能力。 | 采用 **zero‑shot** 与 **few‑shot（示例）** 两类 prompting；评测 127 条 privacy‑related bug。 | 基于 few‑shot，ChatGPT 拆解率提升 **140%**，DeepSeek **163.6%**；仍受 **提示质量** 强烈影响。 |
| **20** | *Seeking Specifications: The Case for Neuro‑Symbolic Specification Synthesis* | 将 **LLM（Deepseek‑R1）** 与 **符号分析（Frama‑C PathCrawler、EVA）** 融合，实现 **C → ACSL** 形式化规范生成。 | LLM 提示中注入符号分析结果；分别考察 **意图 vs 实现** 两类规格的质量。 | 符号信息的加入显著提升 **注解覆盖率与准确性**，展示 **神经‑符号协同** 的前景。 |
| **22** | *A Systematic Literature Review of Parameter‑Efficient Fine‑Tuning for Large Code Models* | 汇总 28 篇 PEFT 相关工作，构建 **任务‑维度（生成 vs 非生成）** 的分类体系。 | 分析 **Adapter、LoRA、Prompt‑tuning** 等技术在 **代码摘要、克隆检测等** 任务的效能与资源消耗。 | 提供 **公开 taxonomy 与 GitHub 代码库**，帮助社区在资源受限环境下高效部署大模型。 |

> **总体观察**：上述工作展示了 LLM 已从“**辅助工具**”向“**自动化代理**”跃迁，涵盖从需求沟通、设计论证、代码合成、缺陷定位、测试执行到安全修复的完整软件生命周期。与此同时，**可靠性（幻觉、供应链漏洞）**与**资源高效（PEFT、轻量模型）**成为评价与部署的核心维度。

### 2️⃣ 自动化测试与测试生成  

| 编号 | 题目 | 关键贡献 | 方法特色 | 实验规模 |
|------|------|----------|----------|----------|
| **4** | *Automated Unit Test Case Generation: A Systematic Literature Review* | 系统梳理 **遗传算法（GA）** 与 **粒子群优化（PSO）** 在单元测试生成中的最新进展与挑战。 | 发现 **混合算法、与 mutation testing、神经网络** 的结合是热点；指出 **可读性、mock 支持** 仍是瓶颈。 | 覆盖 100+ 论文，归纳 3 大改进方向。 |
| **6**（已在 LLM 部分出现） | *CrashFixer* | 将 LLM 与 **系统级内核测试平台 (kGymSuite)** 结合，实现大规模 crash 修复。 | 强调 **hypothesis first** 流程，提高定位准确性。 | 在 50K 文件、20M 行内核代码上验证。 |
| **10**（已在 LLM 部分出现） | *ComplexVCoder* | 两阶段生成 + RAG 提升 **复杂 Verilog** 测试与验证的代码质量。 | 引入 **domain‑specific retrieval** 与 **规则对齐**。 | 55 条真实 RTL 基准，功能正确率显著提升。 |
| **16**（已在 LLM 部分出现） | *LELANTE* | 通过 LLM 自动解读自然语言测试描述并直接驱动 UI。 | **Screen refinement** + **CoT** 动作计划。 | 390 条跨 10 应用的测试用例，成功率 73%。 |
| **21** | *Automated Test Generation from Program Documentation Encoded in Code Comments* | 利用 **Javadoc** 注释作为测试目标，采用 **搜索式** 生成测试用例并自动生成 **oracle**。 |
