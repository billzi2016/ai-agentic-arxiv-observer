# 2023-10-24 · cs.SE · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑10‑24 cs.SE 当日研究动态报告  

**数据来源**：本日 arXiv 中 **cs.SE** 类别的 8 篇论文（标题 + 摘要）。  
**撰写原则**：严格依据摘要内容，不进行任何凭空推断；所有模型、数据集、方法名称均保留原英文；力求信息密度高、结构清晰、兼顾非专业读者的可读性。  

---

## 一、热点方向概览  

| 热点方向 | 代表性论文 | 关键技术/创新点 | 研究动机 |
|----------|------------|----------------|----------|
| **LLM + 自动化软件测试/模糊** | InputBlaster、GPTDroid、WhiteFox | ① 将 Large Language Model 用作 “测试生成器”或 “交互式对话体”  <br>② 通过 **in‑context learning**、**功能感知记忆提示**、**多智能体协同** 引导 LLM 产生高质量、语义合理的测试输入/程序 | 传统测试/模糊技术难以覆盖多样化输入、缺乏对内部实现的深度感知 |
| **大规模安全/缺陷样本生成** | VGX、GitBug-Actions | ① **自定义 Transformer**（价值流位置编码）+ 预训练目标捕获代码结构 <br>② **GitHub Actions** 自动化抓取并重现 bug‑fix，生成可执行基准 | 自动化学习防御（漏洞检测、自动修复）迫切需要规模化、噪声低的标注数据 |
| **经验性/治理研究** | Issue Management in Runtime Systems、Diversity in SE Conferences & Journals、In‑house ICT Procurement (Finland) | ① 大规模 Issue 数据统计与标签/指派关联分析 <br>② 系统化量化学术多样性（族裔、性别、地域） <br>③ 基于访谈的法律与实践冲突探索 | 为社区管理、政策制定、科研公平提供实证依据 |
| **跨领域融合趋势** | 所有论文均体现“LLM + 传统 SE 任务”或“数据驱动 + 社会治理”的交叉 | — | — |

> **核心洞察**：在本轮 arXiv 投稿中，**LLM** 正成为推动 **软件测试、模糊、漏洞数据构建** 的核心驱动力；与此同时，**可复现基准** 与 **经验性治理** 的需求也在快速增长，形成了技术与制度两条并行的研究链路。

---

## 二、代表性工作共性与差异分析  

### 1. LLM 驱动的测试/模糊（InputBlaster、GPTDroid、WhiteFox）  

| 共同点 | 细节 |
|--------|------|
| **把 LLM 视为“生成引擎”**：三篇工作均让 LLM 直接产生测试对象（文本输入、GUI 脚本、编译器测试程序）。 | - InputBlaster：LLM 生成 **测试生成器**（mutation rule + 示例）<br>- GPTDroid：LLM 充当“聊天伙伴”，基于 GUI 页面信息输出 **测试脚本**<br>- WhiteFox：LLM 先解析 **优化代码**，再生成触发该优化的 **高层程序** |
| **利用 LLM 的推理链/记忆**：通过 **reasoning chain**（InputBlaster）或 **functionality‑aware memory prompting**（GPTDroid）提升生成的连贯性与语义准确性。 | - “推理链”把约束条件显式写入 Prompt；<br>- “记忆提示”将已执行的功能信息保存并在后续对话中复用。 |
| **实验均在真实应用上验证**：均在 **Google Play** 主流 Android 应用或 **深度学习编译器** 上进行大规模评估，且均报告显著优于最强基线的检测/覆盖率提升。 | - InputBlaster：78% bug 检出率，提升 136%<br>- GPTDroid：覆盖率提升 32%，bug 检出率提升 31%<br>- WhiteFox：8× 测试触发深度优化，发现 101 个 bug（92 例新缺陷） |
| **LLM 与传统工具的组合**：三者均把 LLM 产出交给现有自动化框架（GUI 测试工具、编译器执行环境）做 **闭环反馈**。 | - InputBlaster 与 GUI 测试工具联动<br>- GPTDroid 将脚本实时送回 app 并获取反馈<br>- WhiteFox 用 **feedback‑driven generation** 迭代改进 |

| 差异点 | 具体表现 |
|--------|----------|
| **目标任务层级** | InputBlaster 关注 **文本输入层**（单一 widget），GPTDroid 关注 **完整 GUI 流程**（activity 级别），WhiteFox 关注 **编译器内部优化**（源代码层） |
| **Prompt 设计策略** | InputBlaster 把 **mutation rule + 示例** 作为 Prompt；GPTDroid 引入 **功能记忆**（长期状态保存）；WhiteFox 使用 **两阶段多智能体**（分析 → 生成） |
| **使用的 LLM 类型** | 未在摘要中指明具体模型，但均暗示使用 **ChatGPT‑类** 大规模模型；WhiteFox 明确为“LLM‑based analysis/generation agents”。 |
| **反馈机制** | InputBlaster 只在 **生成阶段** 用反馈提升；GPTDroid 在 **循环交互** 中实时使用 app 响应；WhiteFox 把 **优化触发结果** 直接回馈生成 Agent，实现 **在线自适应**。 |

### 2. 大规模缺陷/漏洞样本生成（VGX、GitBug-Actions）  

| 共同点 | 细节 |
|--------|------|
| **自动化、规模化**：均声称能够 **一次性产出数十万** 级别的可执行样本或基准。 | - VGX 生成 150 392 条漏洞样本<br>- GitBug-Actions 生成 **可重复执行** 的 Go 语言 bug‑fix 基准 |
| **利用现有平台/历史数据**：<br>• VGX 通过 **历史修复模式 + 人工知识** 构造注入模式；<br>• GitBug-Actions 利用 **GitHub Actions CI pipeline** 捕获真实的 bug‑fix 流程。 |
| **关注“可复现性”**：两篇工作都在强调生成样本在 **长期可执行、可重复**（尤其是 GitBug‑Actions），解决了已有基准随时间失效的问题。 |
| **实验验证**：均把生成的样本用于 **下游任务提升**（漏洞检测、定位、修复；或自动程序修复的训练）。 | - VGX：提升检测/定位/修复 F1 分别最高 330.80%、19.31%、99.30%；帮助发现 13 例真实 CVE。<br>- GitBug-Actions：通过示例展示 Go 基准的 **完整可执行性**（视频演示）。 |

| 差异点 | 具体表现 |
|--------|----------|
| **技术核心** | VGX 基于 **自定义 Transformer**（value‑flow‑based position encoding）以及 **代码编辑模式学习**；GitBug-Actions 则是 **CI 流水线捕获+本地化执行** 的工程实现。 |
| **目标语言/平台** | VGX 面向 **C/C++/Rust** 等系统语言的漏洞注入，侧重 **安全**；GitBug-Actions 针对 **Go** 生态的 bug‑fix。 |
| **评估角度** | VGX 侧重 **模型性能提升**（F1、Top‑k 准确率）以及 **真实漏洞发掘**；GitBug-Actions 侧重 **基准可复现性** 与 **工具链完整性**（未提供量化指标）。 |
| **生成方式** | VGX 先 **定位注入上下文** 再 **编辑代码**（基于模式）；GitBug-Actions 直接 **复制 CI 步骤**，无需手动编辑。 |

### 3. 经验性/治理研究（Issue Management、Diversity、In‑house ICT Procurement）  

| 共性 | 说明 |
|------|------|
| **数据/访谈驱动**：Issue Management 采用 **118 k 条 Issue**；Diversity 使用 **2010‑2022 年的会议/期刊数据**；Procurement 通过 **半结构化访谈** 收集定性信息。 |
| **聚焦社区运行机制**：分别从 **缺陷治理、学术多样性、公共采购法律** 三个维度探讨软件工程生态的组织与制度问题。 |
| **提供可操作建议**：Issue Management 给出 **六条改进建议**（摘要截断），Diversity 报告了 **族裔、地域不平衡** 并指出提升趋势，Procurement 揭示 **法律框架仍显复杂、争议不断**。 |

| 差异点 | 说明 |
|--------|------|
| **研究对象** | Issue Management → **开源运行时系统代码库**；Diversity → **学术出版物与委员会**；Procurement → **芬兰市政 ICT 内部采购**。 |
| **方法论** | Issue Management 重量化 **标签、指派、关闭率、时长**；Diversity 进行 **系统化量化 + 相关性分析**；Procurement 使用 **扎根理论**（grounded theory）进行概念抽象。 |
| **结论重点** | Issue Management 强调 **标签/指派对关闭率的正向影响**；Diversity 发现 **非洲、南美、澳大拉西亚** 代表性不足，但 **族裔多样性略有改善**；Procurement 指出 **法律框架仍不明晰，实践中存在冲突**。 |

---

## 三、单篇论文深度解读  

### 1. **VGX: Large-Scale Sample Generation for Boosting Learning‑Based Software Vulnerability Analyses**  

- **核心贡献**  
  1. **自定义 Transformer**：引入 **value‑flow‑based position encoding**，专门捕捉代码中值流的位置信息，提升模型对代码结构与上下文的感知能力。  
  2. **双阶段生成管线**：① 用上述 Transformer **定位可注入漏洞的代码上下文**；② 依据 **历史修复模式 + 人工漏洞注入经验**，在定位处进行 **代码编辑**，生成真实感的漏洞样本。  
  3. **大规模高质量数据**：成功生成 **150 392 条** 漏洞样本，并且在随机抽样的 10% 上验证了 **标签准确率显著提升**（最高 328.47%）。  
  4. **下游效益验证**：在 **漏洞检测、定位、自动修复** 三大任务上，加入 VGX 数据后，SOTA 方法的 F1 分数提升最高 **330.80%**，并帮助发现 **13 例实际 CVE**。

- **实验设置**  
  - 与 **四种 SOTA 基线**（基于 pattern、Transformer、GNN、pattern+Transformer）比较，F1 提升范围 **99.09%–890.06%**。  
  - 对 **检测/定位/修复** 三类任务分别使用对应的最新模型进行再训练评估。  

- **技术意义**  
  - 解决了 **学习型安全防御** 长期受限于“数据匮乏、噪声高”的瓶颈，为 **漏洞挖掘、自动修复** 提供了可持续的训练来源。  
  - 价值流位置编码的思路可能推广至其他 **代码理解任务**（如代码搜索、代码翻译）。  

---

### 2. **GitBug‑Actions: Building Reproducible Bug‑Fix Benchmarks with GitHub Actions**  

- **核心贡献**  
  1. **首次利用 GitHub Actions** 捕获 **真实的 bug‑fix CI 流程**，并在本地可控环境中完整重现。  
  2. **自动化构建可执行、长期可复现的基准**，解决了现有基准（如 Defects4J）在 **依赖失效、不可执行** 的缺陷。  
  3. **Proof‑of‑Concept**：构建了一个针对 **Go 语言** 的 bug‑fix 集合，全部具备 **可直接运行的测试套件**。

- **技术细节**  
  - **检测机制**：监控 GitHub Actions 中的 **'workflow_failed' → 'workflow_success'** 路径，自动定位修复提交。  
  - **本地执行**：利用容器化技术在 **隔离环境** 中复现 CI 步骤，确保依赖、环境一致性。  

- **实验与演示**  
  - 通过 **YouTube 视频**（链接已提供）展示了从检测到本地复现的全流程。  
  - 虽未提供量化指标，但强调了 **“全可执行、长期可复现”** 为后续研究提供了坚实基础。  

- **潜在影响**  
  - 为 **自动程序修复（APR）** 以及 **故障定位** 社区提供 **实时、真实、可跑的训练/评估数据**。  
  - 采用 **CI 为抓取入口** 的思路可迁移到 **其他语言或平台**（如 Java、Python），有望形成跨语言统一的基准生成框架。  

---

### 3. **Navigating ICT In‑House Procurement in Finland: Evaluating Legal Frameworks and Practical Challenges**  

- **研究目标**：探究芬兰市政 **ICT 内部采购** 的法律体系与实际运作之间的张力。  
- **方法**：对 **市政部门相关利益方** 进行 **半结构化访谈**，采用 **扎根理论**（grounded theory）进行编码与概念抽象。  
- **主要发现**：  
  - 法律框架复杂且仍在争议中，尤其在 **公平竞争** 与 **内部供应商优势** 之间的平衡。  
  - 实际操作中出现 **“灰色地带”**，如对供应商选择的非正式惯例。  
- **意义**：为 **公共采购政策制定者**、**学术研究者** 提供了第一手的定性证据，提示需要在 **立法层面** 与 **实践指南** 上同步改进。  

---

### 4. **Testing the Limits: Unusual Text Inputs Generation for Mobile App Crash Detection with Large Language Model** （InputBlaster）  

- **核心创新**  
  1. 将 **生成异常文本输入** 的任务抽象为 **“产生测试生成器 + 变异规则”** 的集合。  
  2. **LLM 负责生成这批生成器**，并通过 **in‑context learning**（在 Prompt 中示例）提升生成质量。  
  3. **推理链**（reasoning chain）把 **约束、规则** 明确写进 Prompt，确保生成器遵守上下文敏感的约束。  

- **实验**  
  - 在 **36 个文本输入控件** 上（覆盖
