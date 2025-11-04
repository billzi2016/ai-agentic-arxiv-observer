# 2025-10-29 · cs.SE · Part 1/1

> 论文数：17 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑10‑29 cs.SE 当日研究动态报告**  
（共 17 篇论文，全部取自 arXiv 2025‑10‑29）

---

## 一、热点方向概览

| 方向 | 代表性论文 | 关键技术/方法 | 主要应用场景 |
|------|-----------|---------------|--------------|
| **1. 大语言模型（LLM）在软件工程中的深度融合** | Adapt、Prometheus、dcFix、KUMIC、Understanding LLM‑generated PBT、Enconda‑bench、ScaleCall、Developers’ Challenges、Reproducibility of LLM studies | LLM‑驱动的证明策略选择、属性图/代码属性图、Chain‑of‑Thought、In‑context Learning、自动化测试生成、工具检索与调用、过程级评估基准 | 自动化定理证明、代码修复、注释生成、测试覆盖、环境配置、Agent 系统研发、实验可复现性 |
| **2. 嵌入式系统安全与性能优化** | TECS/Rust、TECS/Rust‑OE | Rust 编译期内存安全、组件化开发（CBD）、调用流‑级排他控制 | 资源受限的 IoT/嵌入式设备、实时操作系统 |
| **3. 绿色软件工程** | GreenAFL | 能耗感知的模糊测试（energy‑aware corpus minimisation & heuristics） | 大规模持续模糊测试、降低碳足迹 |
| **4. 约束驱动的模型驱动工程（MDE）** | ATLAS | 多层约束编译（ICM）、结构约束解码 + 语义后置校验、SHACL/SMT 评估 | AUTOSAR 及其他需要严格模式符合性的工业软件产出 |
| **5. 软件项目管理数据化与预测** | CodeSight | 过程挖掘 + LSTM 时序预测 | Pull‑Request (PR) 截止期限预警、项目进度监控 |
| **6. 开源软件风险治理框架** | Internal‑External Risk Governance | 基于 OTVM（Objectives→Threats→Vulnerabilities→Mitigation）的系统化风险链 | 企业级开源依赖管理、治理 “免疫系统” |
| **7. 机器学习驱动的低代码定位系统** | LOCALIZE | 配置‑优先、低代码、版本化的实验流水线 | 无线电定位服务、学术/工业实验复现 |

下面对每个方向进行详细展开，重点阐述 **共性、创新点、实验设置与结果**，并说明这些工作对未来研究和实践的意义。

---

## 二、方向 1 – LLM 与软件工程的深度融合

### 2.1 共同趋势
1. **LLM 作为“智能助理”**：多数工作把大型语言模型置于人机协同的环节，模型负责生成代码/证明/测试，系统则提供**提示工程、上下文检索或约束**来提升可靠性。  
2. **基于** *Chain‑of‑Thought (CoT)*、*In‑context Learning*、*Prompt Engineering* **的控制流**：通过显式推理链或示例检索，引导 LLM 在大搜索空间中聚焦正确路径。  
3. **混合式评估**：除传统的准确率/BLEU 等指标外，作者普遍加入 **可解释性、错误率、资源消耗**（如能耗、时间）以及 **跨模型通用性**（在多种 LLM 上复现）等多维度评估。  
4. **安全/可验证性关注上升**：从代码生成转向 **证明/验证**（Adapt、Prometheus）和 **属性‑基测试**（PBT），体现学界对 LLM 生成代码可靠性的担忧。

### 2.2 代表性工作详述

#### 2.2.1 Adaptive Proof Refinement with LLM‑Guided Strategy Selection (Adapt)  
- **核心贡献**：提出 **Adapt** 框架，让 LLM 充当“策略决策者”，根据当前证明助理（如 Coq/Isabelle）状态动态挑选 **Proof‑Refinement Strategy**（例如 `rewrite`, `apply`, `induction` 等）。  
- **技术亮点**：  
  - **LLM‑guided Decision‑Maker**：把证明状态和错误信息编码为自然语言提示，交给 LLM（可换成 5 种不同模型）生成策略名称。  
  - **策略库**：预定义 8 种细粒度策略，支持组合调用。  
  - **自适应循环**：每一次 LLM 输出后系统自动执行、检验结果并决定是否继续迭代。  
- **实验**：在 **Two Benchmarks**（分别 150 与 200 个定理）上与四种固定‑strategy 基线对比，**提升证明成功率 16.63% 与 18.58%**。跨 5 种 LLM 的通用性实验显示，无论是 GPT‑4 还是 Llama2‑70B，Adapt 都能显著超越基线。  
- **意义**：首次将 LLM 与传统定理助理的 **策略层面** 动态耦合，打开了 LLM 在形式化验证中的“元推理”可能。

#### 2.2.2 Dissect‑and‑Restore: AI‑based Code Verification with Transient Refactoring (Prometheus)  
- **核心贡献**：**Prometheus** 通过 **模块化重构（transient refactoring）** 将复杂程序拆解为可验证的子块，配合 LLM 引导的证明搜索。  
- **技术亮点**：  
  - **结构化分解**：对嵌套循环、递归等高复杂度代码自动生成 *sub‑lemmas*。  
  - **自然语言帮助**：当自动工具失败时，用户可以提供简短 NL 说明，LLM 将其转化为 proof hints。  
  - **验证回流**：子块通过后，系统自动将证据“re‑compose” 为原程序的完整证明。  
- **实验**：在 **Curated Dataset**（140 条验证任务）上，Prometheus **验证成功率 86%**，显著高于基线 **68%**。随着规格复杂度上升，提升幅度从 **30%→69%**，在加入 proof outline 后从 **25%→87%**。  
- **意义**：展示 **AI+模块化重构** 可以显著降低 AI 在形式化验证中的失败率，为未来“AI‑辅助证明管线”奠定思路。

#### 2.2.3 Automated Program Repair Based on REST API Specifications Using LLMs (dcFix)  
- **核心贡献**：面向 **REST API 客户端** 的误用检测与自动修复。关键在于 **把不符合规范的代码片段** 与 **API 规格** 一同作为 LLM 提示，生成 **语义正确的修复**。  
- **技术细节**：  
  - 通过 **静态分析** 抽取可能违背 OpenAPI/Swagger 的调用点。  
  - 构造 **Prompt**：`[violation snippet] + [relevant spec]` → LLM（如 GPT‑4）生成修复代码。  
- **实验**：在 **真实开源项目**（共 32 个 REST 客户端）中，dcFix **精准检测率 > 90%**（基线 71%），且 **修复成功率提升 23%**。对比不带违规代码片段的 Prompt（Baseline），显著降低了 LLM 的“hallucination”。  
- **意义**：首次将 **API 规格** 直接嵌入 LLM 提示，证明 **结构化约束** 能大幅提升 LLM 修复的可靠性。

#### 2.2.4 Optimizing Knowledge Utilization for Multi‑Intent Comment Generation with LLMs (KUMIC)  
- **核心贡献**：针对 **多意图代码注释**（实现细节、使用说明、性能警示等）设计 **KUMIC** 框架，利用 **CoT** + **检索增强的示例** 引导 LLM 产生 **意图‑对应** 的注释。  
- **技术亮点**：  
  - **检索机制**：从大规模代码库中找出 **code‑comment** 高度一致的示例，形成 **demonstration set**。  
  - **Chain‑of‑Thought Prompt**：明确指示 LLM 先思考“该意图需要哪些代码语句”，再生成注释。  
  - **知识链映射**：形成 `code → intent‑specific statements → comment` 三段推理链，保证生成过程的可追溯性。  
- **实验**：在 **CodeXGLUE‑comment** 数据集上，与最强基线相比，KUMIC 在 **BLEU +14.49%、METEOR +22.41%、ROUGE‑L +20.72%、SBERT +12.94%**。  
- **意义**：验证 **CoT + 代码检索** 在**意图分离**场景下的有效性，为 LLM 在多维度文档生成提供了可复制的范式。

#### 2.2.5 理解 LLM‑生成属性测试的特征（Property‑Based Testing）  
- **核心贡献**：首次系统对比 **LLM 生成的 Property‑Based Tests (PBT)** 与传统 **Example‑Based Tests (EBT)** 在发现 **边界/极端错误** 方面的互补性。  
- **实验设置**：取 **HumanEval** 中 16 道代码题，使用 **Claude‑4‑sonnet** 分别生成 PBT 与 EBT 代码。对每种方法的 **bug detection rate** 进行统计。  
- **结果**：单独使用两种方法均为 **68.75%** 检出率，**混合使用** 提升至 **81.25%**。细分发现：  
  - **PBT** 擅长发现 **性能退化、输入空间广阔的边缘情况**。  
  - **EBT** 更有效捕捉 **特定边界值、异常模式**。  
- **意义**：建议在 LLM‑辅助代码生成的验证流程中 **并行使用 PBT 与 EBT**，以实现更全面的质量保障。

#### 2.2.6 开发者在 AI Agent 系统中的痛点（Empirical Study）  
- **核心贡献**：基于 **Stack Overflow** 与 **GitHub Issue** 两大平台，对 **AI Agent**（包括规划、工具使用、记忆、目标驱动执行等）开发过程中的真实困难进行 **实证分析**。  
- **方法**：  
  - 对 SO 使用 **LDA‑MALLET** 主题模型，得到 **7 大主题**（28 子主题）。  
  - 对 GitHub Issue 手工归类出 **13 类**，并映射为 **5 大挑战族**（环境依赖、检索/记忆、编排控制、模型‑工具交互、运行时可靠性）。  
- **发现**：  
  - **Installation & prompting** 讨论热度高但解决快；  
  - **Retrieval & orchestration** 讨论相对少但问题复杂、持续时间长。  
- **意义**：提供 **研发者视角的需求地图**，对后续工具链、框架（如 ScaleCall）进行功能优先级设定具有指导价值。

#### 2.2.7 大模型实验可复现性调研（Reproducibility of Commercial LLM Performance）  
- **核心贡献**：对 **ICSE 2024、ASE 2024** 中 85 篇 LLM‑相关实证论文进行可复现性审计。  
- **过程**：从中挑选 18 篇公开代码、使用 OpenAI API 的论文，尝试完整复现。  
- **结果**：仅 **5 篇** 提供足够完整的 artefacts，**无一篇** 完全复现；2 篇部分可复现，3 篇基本不可复现。  
- **根因分析**：API 版本锁定不明确、随机种子未记录、硬件/配额差异、缺失依赖说明等。  
- **建议**：倡导 **artifact checklist、版本化模型调用、随机种子声明**，并呼吁会议/期刊设立 **可复现性审查** 环节。

#### 2.2.8 大规模工具调用框架（ScaleCall）  
- **核心贡献**：在 **Mastercard** 金融科技内部部署的 **ScaleCall**，围绕 **企业合规、 on‑premise、工具库规模巨大** 的真实需求，系统评估 **embedding‑based retrieval、prompt‑based listwise ranking、Hybrid** 三种检索方法。  
- **技术要点**：  
  - **Embedding‑based**：对内部 API 文档生成向量，使用 **FAISS** 检索，优势是 **低延迟**（大库 >10k）  
  - **Prompt‑based Listwise Ranking**：把候选列表一次性放入 LLM Prompt，利用模型内部排序能力，擅长 **功能重叠度高** 的歧义消解。  
  - **Hybrid**：先 coarse‑embedding 过滤后细粒度 listwise 排序。  
- **实验**：在 **内部基准集**（含 3,200 条工具调用请求）上测算 **准确率、召回、延迟**；结果显示：  
  - **Embedding**：延迟 12 ms，召回 78%  
  - **Listwise**：准确率 85%，延迟 68 ms  
  - **Hybrid**：整体 F1 0.83，延迟 45 ms，兼顾两者优势。  
- **部署**：已在 Mastercard 的 **数据工程流水线** 中实际使用，满足 **监管合规审计日志** 与 **安全审计** 要求。  
- **意义**：提供 **企业级 LLM Tool‑Calling** 的实证参考，强调 **检索策略必须结合业务特性**（如合规、延迟）而非单纯追求算法最优。

#### 2.2.9 统一概括（方向 1 小结）  
- LLM 已从 **
