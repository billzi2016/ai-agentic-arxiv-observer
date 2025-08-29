# 2025-08-22 · cs.SE · Part 1/1

> 论文数：20 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑08‑22 cs.SE 研究动态报告**  
（基于当日 20 篇论文标题与摘要的完整解读，严格忠实原文信息）

---

## 一、热点概览

| 方向 | 关键议题 | 代表性论文 |
|------|----------|-----------|
| **LLM 在软件工程全链路的渗透** | 自动化测试、代码审查、缺陷修复、代码生成、文档、需求管理等端到端支撑 | 1、2、3、5、6、7、10、14、18、20 |
| **LLM 能力评估与新基准** | 可信度度量、覆盖度、竞赛级基准、注意力对齐 | 5、9、12、19、20 |
| **资源高效化与小模型** | 量化小模型（int8）在 APR 中的竞争力、语义切分降低上下文噪声 | 15、16 |
| **多模态与可解释/公平** | 融合视觉信息的 MLLM、基于人眼注视的注意力对齐、政策驱动的信任/公平模型 | 4、6、19 |
| **行业/领域特化的 AI 辅助** | 数字孪生‑sUAS、智慧城市建模、STPA 需求管理（eVTOL）、高能物理 HPC 软件 | 4、8、17、18 |

> **总体趋势**：LLM 正从“能够做”向“可靠、可解释、资源友好”迈进；同时，针对真实工业缺陷、复杂系统（数字孪生、航空）以及软件过程全生命周期的支撑需求迅速增长。

---

## 二、代表性工作深度解析

### 2.1 AI‑驱动的软件测试与验证
| # | 论文 | 关键贡献 | 方法要点 | 实验/案例 |
|---|------|----------|----------|-----------|
| 1 | **Breaking Barriers in Software Testing: The Power of AI‑Driven Automation** | 首个将 **自然语言处理 (NLP)**、**强化学习 (RL)** 与 **预测模型** 融合于 **政策驱动的信任与公平模型** 的全栈测试框架。 | 1. 将需求文档的自然语言自动翻译为可执行测试用例；2. RL 循环持续优化测试序列；3. 用实时结果分析进行验证并检测偏见。 | 在真实项目的案例研究中：缺陷检测率显著提升、测试工作量下降、发布周期加速。 |
| 10 | **SATORI: Static Test Oracle Generation for REST APIs** | 提出 **SATORI** —— 基于 **Large Language Models** 解析 **OpenAPI Specification** 的 **静态测试 Oracle** 推断方法。 | - 解析响应字段的名称、描述等属性；- 用 LLM 生成预期行为描述；- 与 **PostmanAssertify** 集成，实现自动化断言生成。 | 在 12 种工业 API（17 个操作）上，单操作可生成 **上百条有效 Oracle**，F1 = 74.3% 超过动态方法 **AGORA+**（69.3%），两者结合覆盖 90% 真实标注 Oracle，捕获 18 条严重缺陷并促使文档更新。 |
| 4 | **Validating Terrain Models in Digital Twins for Trustworthy sUAS Operations** | 聚焦 **环境数字孪生 (EDT)** 中 **地形模型** 的验证，支撑小型无人机 (sUAS) 在未知/复杂环境下的安全飞行。 | - 融合 USGS 数据与卫星影像构建高分辨率地形；- 采用 **三维验证流程**（粒度测试 → 仿真 → 真实）并结合 **软件工程原则**。 | 在多机 sUAS 平台搭载 “Terrain‑Aware Digital Shadow” 进行实地验证，复现了传感器噪声、GPS 不准、视觉检测不确定性等边缘条件。 |

**共同点**：均利用 AI（LLM、RL、数据融合）提升测试/验证的自动化与可信度；**差异**在于 **目标对象**（通用软件 vs REST API vs sUAS 领域）和 **技术组合**（NLP+RL+公平模型 vs LLM‑Spec解析 vs 多源遥感融合）。这些工作表明 AI 正向 **测试从被动、人工转向主动、系统化** 迈进。

---

### 2.2 LLM 在代码修复 / 自动程序修复（APR）中的实践

| # | 论文 | 核心创新 | 方法细节 | 实验结果 |
|---|------|----------|----------|----------|
| 3 | **From Benchmark Data To Applicable Program Repair: An Experience Report** | 结合 **形式化规格 (JML)** 与 **大语言模型** 生成高质量单元测试，提升对 **复杂生产代码**（边缘情况、异常处理）的修复能力。 | - 用 JML 规范增强 LLM 生成的 test；- 发现 JML 对 **NullPointer/IndexOutOfBounds** 等常见错误贡献小，但对 **逻辑、字符串处理** 错误显著提升。 | 在标准基准上优于现有技术，但在真实工业缺陷上仍受限于 **JML 表达力不足**。作者正探索 **contract automata、示例编程、测试用例修复** 并引入 **人类反馈**。 |
| 15 | **How Small is Enough? Empirical Evidence of Quantized Small Language Models for Automated Program Repair** | 证明 **小语言模型 (SLM)** 在 **int8 量化** 后仍能保持与 LLM 相当的 APR 精度，显著降低内存需求。 | - 在 **QuixBugs** 基准上对比 SLM 与 LLM；- 评估 **int8 量化** 对修复准确率的影响。 | SLM 的修复准确率 **不逊于 LLM**，int8 量化对准确率几乎无影响，却将内存使用下降至原来的 **1/10**。 |
| 16 | **ARSP: Automated Repair of Verilog Designs via Semantic Partitioning** | 通过 **语义分区** 降低大模块的上下文噪声，提升 LLM 在 **Verilog** 硬件描述语言中的补丁质量。 | 1. **Partition LLM** 将设计划分为语义紧凑的片段；2. **Repair LLM** 对每片段生成补丁；3. 合并编辑时保持非相关逻辑不变；4. 用 **合成片段对** 训练两阶段模型。 | 在工业规模 Verilog 模块上实现 **pass@1 = 77.92%，pass@5 = 83.88%**，超越 Claude‑3.7 等商业 LLM 与工具 **Strider、MEIC**；语义分区相较整体调试提升 **pass@1 +11.6%，pass@5 +10.2%**。 |

**共性**：三篇均体现 **“LLM + 辅助信息”**（形式化规格、模型量化、语义切分）对提升 APR 可行性的思路。**差异**在于**目标语言**（通用代码、Java/JML、Verilog）以及**技术聚焦点**：规范驱动（3）vs 资源高效（15）vs 上下文噪声消除（16）。

---

### 2.3 LLM 能力评估、可信度与新度量

| # | 论文 | 评估对象 | 创新度量/方法 | 关键发现 |
|---|------|----------|--------------|----------|
| 5 | **The Fools are Certain; the Wise are Doubtful: Exploring LLM Confidence in Code Completion** | 多模型、多语言的 **代码补全** 可信度 | 使用 **Perplexity、Entropy、Mutual Information** 作为 **intrinsic confidence** 度量；跨 4 种语言、2254 文件的实验 | 强类型语言（Java）Perplexity 低，脚本语言（Shell）高；语言层级排名在不同 LLM 上相对稳定；代码注释略提升 Perplexity 但不改变语言排名。 |
| 9 | **Metamorphic Coverage** | **变形测试 (Metamorphic Testing)** 的覆盖度 | 定义 **Metamorphic Coverage (MC)**：测量 **成对测试输入** 在代码中触发的 **差异执行路径**；与传统 **行覆盖**、**变异测试** 对比 | MC 与 64/50 发现的 bug 位置重叠；与行覆盖相比，**正相关性更强**；敏感度提升 **4×**，计算成本仅 **1/359** 变异测试。 |
| 12 | **AetherCode: Evaluating LLMs' Ability to Win In Premier Programming Competitions** | LLM 在 **竞赛级编程**（IOI、ICPC）上的表现 | 构建 **高难度、高覆盖** 的题库，配套 **专家验证的完整测试集**（自动+人工混合） | 通过更具挑战性的题目与严谨测试，揭示现有 LLM 与顶尖人类选手的 **显著差距**，为后续基准设立更高标准。 |
| 19 | **EyeMurator: Improving Code Language Models by Mimicking Human Visual Attention** | 将 **人类眼动注意力** 注入 **CodeLLM** 训练 | 通过眼动追踪获得 **扫描路径 → token‑level attention 权重**，在 fine‑tune 时**增广损失**，实现模型对人类注意力的对齐 | 在 **StarCoder、Llama‑3.2、DeepSeek‑Coder** 上提升 **CodeBLEU > 30**、**BERTScore > 22**；消融实验证实提升来自注意力对齐。 |
| 20 | **LLM Agents for Generating Microservice‑based Applications** | LLM Agent 生成 **微服务架构** 代码的难度评估 | 设计 **规格难度评分**（业务逻辑、外部服务、数据库、非功能需求）并对不同难度等级进行实验 | 在 **中等难度** 规格上，使用 **GPT‑3o‑mini** 的 Agent 表现尚可；在 **高难度** 时错误率显著上升；细粒度生成策略可提升正确率。 |

**趋势解读**  
- **intrinsic 度量**（Perplexity、MC）正逐渐替代传统 **line coverage** 与 **mutation testing**，
