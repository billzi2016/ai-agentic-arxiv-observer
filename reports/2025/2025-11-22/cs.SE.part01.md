# 2025-11-22 · cs.SE · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑11‑22  cs.SE（软件工程）当日研究动态报告**  
（共 8 篇论文，全部基于摘要原文撰写，严格忠实原意，专有名词、模型/数据集名称保持英文原文）  

---

## 1. 当日热点方向概览  

| 方向 | 关键技术/概念 | 代表性论文 |
|------|--------------|-----------|
| **低代码 / 可视化 AI 开发平台** | 低代码架构、工作流可视化、AI 模块即插即用 | 【1】A Low‑Code Methodology for Developing AI Kiosks |
| **LLM 在软件工程全链路的渗透** | ① 规范化‑测试自动化（自然语言 → 正式规范 → 测试）<br>② 多智能体测试流水线（API）<br>③ 程序修复细粒度定位<br>④ 发布说明 ↔ 开发制品的追踪<br>⑤ 层次化规划模型生成 | 【2】Synthesizing Precise Protocol Specs…<br>【4】MASTEST: A LLM‑Based Multi‑Agent System For RESTful API Tests<br>【3】Enhancing Automated Program Repair…<br>【7】Establishing Traceability Links…<br>【6】Towards a General Framework for HTN Modeling with LLMs |
| **安全、可靠与合规** | 事件链建模用于 ADS/ADAS 时序安全；浏览器代理的安全边界与体系结构 | 【5】Event‑Chain Analysis for Automated Driving…<br>【8】Building Browser Agents: Architecture, Security, and Practical Solutions |
| **多模型/多智能体协同** | 结合 LLM 与传统编程模块、使用多模型（GPT‑4o、DeepSeek V3.1）进行协同作业 | 【4】MASTEST、【8】Browser Agents |

整体趋势：**LLM 已从“生成代码/测试用例”逐步向“提供细粒度内部信号、支撑全流程工程实践”演进；与此同时，对安全、可解释性、合规性的关注显著提升。**  

---

## 2. 详细工作汇总（按研究子方向划分）

### 2.1 低代码平台助力 AI 应用部署  
**代表论文：** 【1】 *A Low‑Code Methodology for Developing AI Kiosks*  

**核心贡献**  
1. **提出 DIZEST 平台**：一种专为 AI 驱动 kiosk 设计的低代码平台，提供“可视化工作流设计 + AI 模块即插即用”。  
2. **系统性对比**：与 Jupyter Notebook、ComfyUI、Orange3 等主流低代码/可视化工具在 **交互性、性能、可扩展性** 三大维度做了量化比较，实验显示 DIZEST 在所有关键指标上均优于对手。  
3. **真实案例验证**：在“照片 kiosk”场景下，DIZEST 显著提升了 **系统互操作性、用户体验和部署灵活性**（如快速切换 AI 识别模型、无代码调度打印/上传流程）。  

**技术要点**  
- **工作流图形化编辑器**：用户通过拖拽节点完成数据流和控制流定义，节点内部封装了 AI 推理服务（如图像分类、OCR）以及传统业务逻辑。  
- **统一执行引擎**：运行时自动进行资源调度、模型加载缓存、异常容错，解决传统 kiosk 系统的 “结构刚性、性能瓶颈”。  
- **协作框架**：支持多人协同编辑，变更同步基于 Git‑style 版本控制，保证团队协作的可追溯性。  

**对行业的意义**  
- 降低 AI kiosk 开发门槛，使业务人员能够“所见即所得”地配置 AI 功能。  
- 为其他垂直场景（自助终端、支付机）提供可复制的低代码实现模板。  

---

### 2.2 LLM 驱动的规格化‑测试全链路  
**包含论文：** 【2】 *Synthesizing Precise Protocol Specs from Natural Language for Effective Test Generation*  
**包含论文：** 【4】 *MASTEST: A LLM‑Based Multi‑Agent System For RESTful API Tests*  

#### 2.2.1 共同点  
- **目标一致**：把**自然语言描述**（协议 RFC、OpenAPI 文档）转化为**机器可用的正式规范或测试脚本**，实现 **大规模、自动化的测试生成**。  
- **两段式/多阶段流水线**：先提取结构化要素，再进行正式化/代码生成，保持 **可追溯性**（每个测试用例可对应回原始文本）。  
- **采用大型语言模型（LLM）**：分别使用 GPT‑4 系列或其他商用 LLM（DeepSeek V3.1），并在此基础上加入 **后处理规则或人为审查**，确保生成质量。  

#### 2.2.2 论文细节对比  

| 维度 | 【2】AUTOSPEC | 【4】MASTEST |
|------|--------------|--------------|
| **输入** | RFC 自然语言协议说明（SMTP、POP3、IMAP、FTP、ManageSieve）| OpenAPI/Swagger 规格文件 |
| **两阶段** | 1️⃣ LLM 抽取 *protocol elements*（消息字段、状态码等）<br>2️⃣ 基于 *I/O grammar* 形式化规范，并用于 **fuzzing** | 1️⃣ LLM + 编程代理生成 **unit / system test scenarios**<br>2️⃣ LLM 生成 **Pytest 脚本**<br>3️⃣ 执行脚本、分析响应、统计覆盖率 |
| **核心技术** | - **协议要素抽取**：利用 LLM 的实体识别能力<br>- **形式化规范合成**：I/O grammar + 自动化 refactoring<br>- **可审查、版本化**的 **human‑readable** 规范 | - **多智能体协同**：LLM‑agent 负责生成场景；编程 agent 负责脚本生成、执行、结果解析<br>- **人类在环**：支持审查/纠正生成的测试 artefacts<br>- **评估指标**：场景覆盖、操作覆盖、数据类型正确性、状态码覆盖、脚本语法正确率 |
| **实验对象** | 五大互联网协议的 **真实实现**（邮件服务器、FTP 服务器等） | 五个公开 RESTful API（分别来自不同开源/商业项目） |
| **关键结果** | - **客户端消息类型回收率** 92.8%<br>- **服务器消息类型回收率** 80.2%<br>- **消息接受率** 81.5%（在真实系统上的通过率） | - **脚本语法正确率** 100%（所有生成的 Pytest 脚本均可直接运行）<br>- **DeepSeek** 在 **数据类型正确性** 与 **状态码检测** 上领先<br>- **GPT‑4o** 在 **API operation coverage** 最佳<br>- 人工修正次数极少，主要是语义层面的微调 |
| **创新点** | 将 **自然语言 → 正式规范** 视为 **两阶段可解释过程**，强调 *可审计、可增量* 的规范演化；首次把 **I/O grammar** 用于协议 fuzzing。 | 引入 **LLM+程序化 agent 的混合体系**，形成完整的 **API 测试流水线**；首次在同一系统中比较两大商业 LLM 的细粒度测试能力。 |

**对行业的意义**  
- **规格化**：实现了从 RFC / OpenAPI 到可执行测试的“一键”转换，显著降低手工编写测试用例的成本。  
- **可追溯性**：两阶段设计保持了原始自然语言与生成 artefacts 的映射，便于审计、合规检查。  
- **模型选型参考**：对比结果为企业在 **GPT‑4o 与 DeepSeek** 之间的选型提供了数据支持（各有侧重）。  

---

### 2.3 细粒度定位与质量感知的自动化程序修复  
**论文：** 【3】 *Enhancing Automated Program Repair via Faulty Token Localization and Quality‑Aware Patch Refinement*  

#### 2.3.1 研究背景  
现有 LLM‑驱动的 APR（Automated Program Repair）主要依赖 **粗粒度外部反馈**（如单元测试通过/失败）来迭代生成补丁，缺少对 **补丁内部错误根源** 的感知，导致 **补丁迭代效率低、错误传播**。  

#### 2.3.2 关键创新  
1. **TokenRepair 两层精炼框架**  
   - **内部反射（Internal Reflection）**：对生成的补丁进行 **token‑level 不确定性波动分析**，定位 **低置信度或可疑 token**。  
   - **链式思考（Chain‑of‑Thought）引导的重写**：仅对这些可疑 token 进行 **针对性重写**，避免整体重写导致的副作用。  
2. **质量感知外部反馈**：在每轮迭代前使用 **质量评估器** 对候选补丁进行打分，过滤低质量补丁后再进入细粒度修正。  

#### 2.3.3 实验与结果  
- **Defects4J 1.2**：修复 **88** 个缺陷，较基线提升 **8.2%~34.9%**（取决于使用的底层 LLM）。  
- **HumanEval‑Java**：成功修复 **139** 个缺陷，提升 **3.3%~16.1%**。  
- 相比仅依赖测试结果的传统 APR，TokenRepair **显著降低了无效补丁的生成概率**，提高了整体修复效率。  

#### 2.3.4 对软件工程的影响  
- **细粒度定位** 为 LLM‑APR 注入了类似“调试器”的功能，使其不再是盲目的生成过程。  
- **质量过滤** 让自动化修复更适用于 **持续集成/持续部署（CI/CD）** 流水线，降低了误修风险。  

---

### 2.4 LLM 在层次化规划模型（HTN）生成中的探索  
**论文：** 【6】 *Towards a General Framework for HTN Modeling with LLMs*  

#### 2.4.1 研究动机  
LLM 已经能够生成 **PDDL**（Planning Domain Definition Language）等平面规划模型，但在 **层次任务网络（Hierarchical Task Network, HTN）** 这一更复杂的规划范式上表现不佳。  

#### 2.4.2 方法概述  
- **L2HP**：在已有的 **L2P**（LLM‑driven PDDL generation library）基础上扩展，支持 **HTN** 结构的生成。设计目标是 **通用性** 与 **可扩展性**，即框架能够适配不同的 LLM、不同的 HTN 语法。  
- **实验设计**：在 **PlanBench** 数据集上比较 **AP（平面规划）** 与 **HP（层次规划）** 两种建模任务的生成成功率与语法有效性。  

#### 2.4.3 实验结果  
| 任务 | 解析成功率 | 语法有效率 |
|------|------------|-----------|
| AP (平面) | ≈ 36% | 20% |
| HP (层次) | ≈ 36% | **1%** |

- **解析成功率**（能否把 LLM 输出解析为模型结构）在两类任务上相当，但 **语法有效率** 在 HP 场景显著下降，说明 LLM 生成的层次化模型多出现 **结构错误、关键字缺失** 等问题。  

#### 2.4.4 启示  
- **层次化规划** 对 LLM 的 **结构化推理** 能力提出了更高要求，单纯的“语言生成”不足以满足。  
- 需要 **后处理校验器、约束引导** 或 **强化学习** 来提升生成质量。  

---

### 2.5 发行说明 ↔ 开发制品的自动化追踪  
**论文：** 【7】 *Establishing Traceability Links between Release Notes & Software Artifacts: Practitioners' Perspectives*  

#### 2.5.1 问题背景  
在开源项目中，**Release Notes**（发布说明）常用于向用户说明 “What / Why / How”。若缺乏与 **Pull Request、Commit、Issue** 的可追溯链接，会导致技术债务难以定位、维护成本升高。  

#### 2.5.2 方法概览  
1. **数据集构建**：从 GitHub 抽取 **3,500 条质量验证过的追踪链接实例**，作为基准数据集。  
2. **LLM‑驱动链接生成**：采用 **Gemini 1.5 Pro** 等商用 LLM，结合 **时间相近特征**（提交时间与 Release 时间的接近度），构建三对链接预测模型：  
   - Release Note ↔ PR  
   - Release Note ↔ Commit  
   - Release Note ↔ Issue  
3. **评估**：使用 **Precision@1** 评估第一候选的准确率。  

#### 2.5.3 关键结果  
- 对 **PR** 链接预测，Precision@1 **达 0.73**（即 73% 的情况下模型直接给出正确的对应 PR）。  
- 对 **Commit** 与 **Issue** 的精度略低（文中未给出具体数值），但仍显著高于随机基线。  
- **实践调查**：33 位开源社区从业者中，**16%** 认为此类自动追踪“非常重要”，**68%** 认为“比较重要”。  

#### 2.5.4 行业价值  
- 为 **持续交付** 提供自动化的追踪维系手段，降低手工标注成本。  
- 可集成到 **项目管理平台**（如 GitHub Projects、GitLab）中，实现 **Release Note → 代码更改** 的“一键跳转”。  

---

### 2.6 ADS/ADAS 时序安全的白盒分析  
**论文：** 【5】 *Event‑Chain Analysis for Automated Driving and ADAS Systems*  

#### 2.6.1 背景  
自动驾驶/高级驾驶辅助系统必须满足 **UN、NCAP、ISO、NHTSA** 等多机构规定的 **系统反应时间上限**，否则会导致安全合规风险。传统的 **黑盒** 时序验证只能提供整体通过率，缺乏细粒度根因分析。  

#### 2.6.2 方法核心  
- **事件链建模（Event‑Chain Modeling）
