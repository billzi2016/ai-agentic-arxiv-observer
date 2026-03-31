# 2026-03-25 · cs.SE · Part 1/1

> 论文数：26 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑25 cs.SE 日度研究动态报告  

**报告撰写原则**  
- 严格依据摘要内容，禁止杜撰或推断。  
- 保留所有英文专有名词（模型、数据集、方法名）。  
- 采用层次化结构，先概括同类研究的共性，再逐篇阐释其创新点、实验设置与关键结论。  
- 兼顾科研专家与非专业读者，加入科普式解释，使技术细节易于理解。  

---

## 一、热点方向概览

| 方向 | 涉及论文（编号） | 主要研究问题 | 共性技术/思路 |
|------|----------------|--------------|---------------|
| **1. LLM‑驱动的代码生成、评估与鲁棒性** | 1, 6, 11, 13, 15, 16, 18, 21, 12 | 代码代理（Code Agents）在多轮交互、长时任务或复杂需求下的失效原因、可信度、质量衰减和公平性 | - 多轮轨迹（trace）分析<br>- 证据式鲁棒性（certified robustness）<br>- 迁移学习/微调 vs. 小模型<br>- 评估基准（SWE‑bench、SlopCodeBench）<br>- 偏差/公平性量化（TRACE） |
| **2. AI‑增强的自动化测试与质量保障** | 2, 7, 15, 23, 24, 10, 14, 21, 18, 16 | 从 UI 可访问性报告、GUI 测试、变异测试、元测试到补丁审查的全链路自动化，关注可解释性、效果提升与人机协同 | - 大语言模型（LLM）+ 检索增强（RAG）<br>- Persona‑化（Personified‑LLM）<br>- 结构化可视化与法律/人文语境（HEAR）<br>- 代码变异与缺陷定位（SMART） |
| **3. 需求工程与规格一致性** | 5, 8, 9, 11, 14, 20 | 需求冲突检测、规格缺失、功能需求建模、标签‑代码对应关系等，强调可持续性、图谱检索与几何方法 | - 知识图谱检索 vs. 向量检索（KGR/VSR）<br>- k‑NN 几何覆盖分析（GeoGap）<br>- 规范化的功能需求模型（DI/SSI） |
| **4. 运行时行为发现与系统可靠性** | 3, 4, 19, 25, 1, 20 | 动态 API 发现、云异常根因、工业协议适配、面向太空系统的数据导向建模，聚焦对黑盒系统的自动化洞察 | - 图‑聚类两阶段（APISENSOR）<br>- 因果冲击分析（Praxium）<br>- MCP 适配器 + Mock‑First 评估（IndustriConnect） |
| **5. 软件供应链安全、治理与组织流程** | 10, 22, 26, 14 | 通过“气味”(smell)、治理文档、标签‑代码对齐等手段提升供应链透明度、协作效率与社区可持续性 | - Smell 检测工具（Dirty‑Waters）<br>- 角色语法抽取（Institutional Grammar）<br>- 里程碑驱动敏捷执行（MDAX） |

下面分别对每个方向进行深度解读，并在每个子节中逐篇呈现 **核心贡献、方法特点、实验对象/数据集、关键结果**。  

---

## 二、热点方向 1 – LLM‑驱动的代码生成、评估与鲁棒性  

### 1. 方向共性解读  
1）**代码代理的“轨迹”重要性**：传统评测只关注一次性输出（Pass@k），无法发现代理在长对话或多步编辑中的细节失误。  
2）**鲁棒性认证**：从经验性防御（Adversarial Training）转向 **证据式鲁棒性**（certified robustness），提供理论保证。  
3）**模型规模与能耗平衡**：小模型（7‑8B 参数）在特定检索增强下可接近大模型表现。  
4）**多模态与协同**：多代理协同、人格化、以及对齐机制成为提升代码质量的关键手段。  

### 2. 逐篇详述  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验对象/数据集 | 关键结果 |
|------|----------|----------|----------|----------------|----------|
| **1** | *Willful Disobedience: Automatically Detecting Failures in Agentic Traces* | 首个系统化评估 **agentic trace**（多轮对话 + 工具调用）的框架。 | - 从 **prompt 与系统指令** 自动抽取行为规则<br>- 用规则检验执行轨迹的合规性 | 424 条来自 **τ²‑bench** 的客服场景（电信、零售、航空） | 能区分不同模型的行为，捕获了 Outcome‑only 评分漏掉的 **specification violation**，提供细粒度域/指标分析 |
| **6** | *Enhancing and Reporting Robustness Boundary of Neural Code Models for Intelligent Code Understanding* | 提出 **ENBECOME**：黑盒、无需梯度的 **随机语义保持扰动**，在推理阶段直接提升并证实鲁棒性。 | - **推理时随机扰动** 实现决策平滑<br>- 同时输出 **认证鲁棒半径**（1.63） | 多种 NCM（CodeBERT、CodeLlama 等）在缺陷检测与代码分类任务上 | 平均攻击成功率从 42.43% 降至 9.74%，准确率仅下降 0.29%；实现了可证的鲁棒边界 |
| **11** | *The Specification Gap: Coordination Failure Under Partial Knowledge in Code Agents* | 系统性量化 **多代理代码生成的协同缺口**，并提出 **AST‑based 冲突检测器**。 | - 将规格从完整（L0）到极简（L3）层层剥离<br>- 通过 **AST 对比** 检测冲突，精度 97%（无需额外 LLM 调用） | 51 个类生成任务，使用 Claude Sonnet/Haiku 两个模型，三次独立运行 | 当规格信息降至 L3 时，两代理集成准确率跌至 25%；单代理仅降至 56%；冲突检测器几乎不受规格削弱影响 |
| **13** | *Composer 2 Technical Report* | 发布 **Composer 2**：专为软件工程任务训练的 **大规模强化学习** 模型。 | - 双阶段训练：Continual Pre‑training → RL‑based **长程规划** 与 **多步执行** 强化 | 在自建的 **CursorBench**（真实大规模代码库任务）以及公开的 Terminal‑Bench、SWE‑bench Multi‑lingual | 在 CursorBench 上准确率提升至 **61.3%**（比前代提升显著），在公开基准上已接近 SOTA |
| **15** | *Boosting LLMs for Mutation Generation* | 提出 **SMART**：融合 **检索增强生成（RAG）+ 微调**，显著提升 **变异测试** 效率与质量。 | - 从真实缺陷库中 **向量检索** 相关代码片段<br>- 结合 **代码块聚焦** 与 **监督微调** | 1,991 真实 Java 缺陷（Defects4J、ConDefects）对比 LLMut、LLMorpheus | 有效性提升：真实缺陷检测率 **92.61%**（vs 57.86%）<br>可重复性（非重复率）提升至 95.62% |
| **16** | *Comparing Developer and LLM Biases in Code Evaluation* | 建立 **TRACE** 框架，自动抽取评估 Rubric 并量化 **模型‑人类偏差**。 | - 支持三种交互模式：聊天、IDE 自动完成、指令编辑<br>- 自动化 **Rubric 项目抽取** 与 **偏差统计** | 13 种 LLM（包括 GPT‑4o）在 3 类交互情境下对比 | 最佳 LLM 仍比人工评审差 **12‑23%**；发现 35 项显著偏差，主要聚焦在 **代码解释长度**、**风格偏好** 等传统质量维度 |
| **18** | *Coherence Collapse: Diagnosing Why Code Agents Fail After Reaching the Right Code* | 提出 **TRAJEVAL**：对代码代理轨迹进行 **参考‑补丁对齐** 分段分析，发现 **Coherence Collapse** 现象。 | - 无需重新训练，直接对 **执行轨迹** 做三段划分（Search‑Read‑Edit）<br>- 通过 **编辑质量** 指标定位错误 | 16,758 条轨迹（3 架构×7 模型），覆盖 SWE‑Agent、OpenHands、LiveSWEAgent | 60‑69% 失误源于 **正确函数已被编辑后破坏**；“Coherence Collapse”在多数模型中普遍存在 |
| **21** | *SlopCodeBench: Benchmarking How Coding Agents Degrade Over Long‑Horizon Iterative Tasks* | 首个 **长程迭代** 基准，衡量代码代理在 **结构侵蚀** 与 **冗余** 方面的衰减。 | - 设定 36 题、196 个检查点，要求代理自行 **扩展/重构** 代码<br>- 引入 **显式质量引导** 进行对比实验 | 15 种编码代理（open/closed），与 473 个开源 Python 项目做对照 | 最高通过率仅 14.8%；77% 轨迹出现结构侵蚀，75.5% 出现冗余；与人类仓库相比，代理代码 **2.3×** 更冗长、**2.0×** 更侵蚀 |
| **12** | *Gendered Prompting and LLM Code Review: How Gender Cues in the Prompt Shape Code Quality and Evaluation* | 第一次系统性探讨 **性别提示** 对 LLM 代码生成与审查的影响。 | - 分析真实编码提示的语言特征<br>- 受控实验对比 **性别化提示** 与 **评审人物** | 3 项子实验（真实提示统计、受控用户实验、LLM 模拟评审） | 生成阶段功能差异不显著，但在 **代码审查** 中，模型对女性作者代码的 **批准率更高**，且提示风格影响代码长度与可维护性 |

### 3. 方向趋势与启示  
- **轨迹可解释性** 将成为代码代理评估的标准（AgentPex、TRAJEVAL、SlopCodeBench）。  
- **证据式鲁棒性**（ENBECOME）展示了在不暴露模型内部的前提下提供安全保证的可行路径。  
- **小模型+检索增强**（SMART、KGR/VSR）为降低能源消耗提供实证支持。  
- **人格化/多代理协作**（PersonaTester、Coherence Collapse）正一步步填补自动化测试与真实人类行为之间的差距。  

---

## 三、热点方向 2 – AI‑增强的自动化测试与质量保障  

### 1. 方向共性解读  
- **从“检测”到“解释”**：HEAR 通过加入 **同理心** 与 **法律风险** 解释，提升非技术干系人的可读性。  
- **多样化测试行为**：PersonaTester 通过 **Persona 注入** 模拟不同用户的测试思维，让自动化达到 **crowdsourced** 级别的覆盖。  
- **变异与元测试**：SMART 显著提升变异质量，进而改进 **故障定位** 与 **测试用例优先级**。  
- **大模型审查偏见**：TRACE 揭示审查模型在 **可解释性维度** 上的系统性偏差，提示在部署前需进行公平性校准。  

### 2. 逐篇详述  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验对象/数据集 | 关键结果 |
|------|----------|----------|----------|----------------|----------|
| **2** | *Bridging the Interpretation Gap in Accessibility Testing: Empathetic and Legal‑Aware Bug Report Generation via Large Language Models* | **HEAR** 框架将技术性可访问性缺陷转化为 **具同理心、面向利益相关者的叙事**。 | - **语义切片 + 视觉定位** 重建 UI 场景<br>- 注入 **残障角色 persona**<br>- 多层
