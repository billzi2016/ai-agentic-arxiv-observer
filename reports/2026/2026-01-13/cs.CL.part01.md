# 2026-01-13 · cs.CL · Part 1/1

> 论文数：67 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑13 cs.CL 每日研究动态报告**  
（全文基于当日 67 篇论文的标题与摘要撰写，严格不加入未出现的信息；专有名词、模型/数据集/方法名称均保留原英文）

---

## 一、热点方向概览

| 方向 | 关键技术/概念 | 代表性论文（编号） |
|------|---------------|--------------------|
| 1️⃣ 对齐与奖励建模 | **AdaJudge**、自适应多视角聚合、奖励模型基准 **RM‑Bench / JudgeBench** | 1 |
| 2️⃣ 检索‑增强生成（RAG）与工具调用 | 交互式查询建议、动态少样本学习、**Generation‑Augmented Generation (GAG)**、**RAGShaper**、**LogiSafetyGen**、**D²Plan**、**Agentic Context Evolution (ACE)** | 2、14、12、19、55 |
| 3️⃣ 代理记忆与高效检索 | **SwiftMem**（查询感知索引）、**TableCache**（KV‑Cache 预计算）、**Fine‑Mem**（细粒度奖励对齐）、**Mem2ActBench**（记忆‑行动评估） | 9、54、26、67 |
| 4️⃣ 多语言/低资源适配 | Urdu 大模型 **Qalb**、医学多语言共推 **Med‑CoReasoner**、跨语言对齐/steering **CLaS‑Bench**、历史实体链接 **MHEL‑LLaMo**、翻译模型 **TranslateGemma** | 6、17、22、32、62 |
| 5️⃣ 推理/链式思考新范式 | **Adaptive Causal Prompting (ACPS)**、**Multiplex Thinking**、**T‑SPIN**、**DART**、**Imagine‑then‑Plan (ITP)**、**Agentic Retrieval‑Augmented Reasoning (GraphSearch)** | 3、57,13,18,60,39 |
| 6️⃣ 安全、可靠性与评估基准 | **RMCB**（推理模型置信度基准）、**BenchOverflow**（输出溢出基准）、**SRA**（拒绝向量手术消融）、**STAR**（推理时后门检测）、**Entropy Sentinel**（基于熵的准确性监控） | 5,31,30,34,61 |
| 7️⃣ 结构化/电路‑驱动微调 | **Circuit‑Targeted SFT (CT‑SFT)**、**Beyond Transfer Accuracy**、**Faithful Circuits**、**Relational Knowledge Distillation** | 7,15,10 |
| 8️⃣ 任务‑导向对话与多轮交互 | **WISE‑Flow**、**User‑Oriented Multi‑Turn Dialogue Generation**、**PATS**、**AgriAgent**、**Prompt‑Based Clarity Evaluation**、**Role‑Consistency for Counselor Training** | 8,16,20,21,11,59 |
| 9️⃣ 多模态/跨域推理 | **FRTR**（表格‑多模态推理）、**GAMMA**（地理位置感知多模态生态预测）、**OpenDecoder**（文档质量感知 RAG） | 52,56,64 |
| 🔟 其它理论/方法创新 | **Algorithmic Stability in Infinite Dimensions**、**Safe Language Generation in the Limit**、**OrderProbe**、**DeepResearch Bench II**、**Multicultural Spyfall** | 35,44,40,36,63 |

---

## 二、代表性工作详细解读

### 1️⃣ 对齐与奖励建模 —— AdaJudge
- **核心贡献**：突破传统奖励模型的**静态池化**限制，提出**自适应多视角判定（AdaJudge）**。通过 **Gated Refinement Blocks** 将原始 Transformer 表征转化为判别导向空间；随后用 **Adaptive Multi‑View Pooling** 动态路由并融合证据，取代单一的均值/最大池化。
- **实验**：在 **RM‑Bench** 与 **JudgeBench** 两大公开基准上，对比多种离线奖励模型和传统池化基线，AdaJudge 显著提升了评分准确性与鲁棒性。

### 2️⃣ 检索‑增强生成（RAG）与工具调用

| 编号 | 论文标题 | 方法亮点 | 任务/评测 |
|------|----------|----------|-----------|
| 2 | **Query Suggestion for Retrieval‑Augmented Generation via Dynamic In‑Context Learning** | 首次研究 **“不可回答查询的建议”**，利用 **动态 Few‑Shot 学习** 从相关工作流中检索示例，实现自学习，能够在真实用户查询上生成 **可答复且相似** 的建议，提升安全性。 | 三个真实世界问答基准（两套未标注的用户查询） |
| 12 | **Evaluating Implicit Regulatory Compliance in LLM Tool Invocation via Logic‑Guided Synthesis** | 将法规转化为 **LTL（线性时序逻辑）** 谓词，配合 **逻辑‑引导的模糊测试** 生成安全轨迹；构建 **LogiSafetyBench**（240 条任务），评估 13 种 SOTA LLM 在功能完成与合规性上的权衡。 | 代码生成任务（Python） |
| 14 | **Generation‑Augmented Generation (GAG)** | 把私有领域知识视作**独立模态**，通过 **多槽潜在记忆** 与 **跨层融合** 注入到冻结的基础模型，保持 **常量预算** 并实现 **选择性激活**。在材料科学与免疫学两大私有领域 QA 基准上，显著超越检索‑增强与参数‑有效微调基线。 | 私有领域 QA（材料/免疫）+ 通用 QA |
| 19 | **D²Plan: Dual‑Agent Dynamic Global Planning** | 引入 **Reasoner‑Purifier 双代理**：Reasoner 负责全局计划并随检索反馈调节；Purifier 负责检索相关性过滤及关键信息压缩。两阶段训练（SFT + RL）配合 **plan‑oriented rewards**，有效抑制检索噪声与推理劫持。 | 多跳检索‑增强 QA 基准 |
| 55 | **To Retrieve or To Think? An Agentic Approach for Context Evolution (ACE)** | 采用 **元认知式** 决策：中心 Orchestrator 通过 **多数投票** 动态决定是继续检索还是在现有上下文中推理，显著降低不必要的检索开销并提升多跳 QA 的准确率。 | 多跳 QA 数据集 |
| 50 | **RAGShaper** | 自动合成 **噪声‑密集信息树 + 对抗干扰**，强制教师代理在检索噪声中进行错误纠正，从而生成更鲁棒的 RAG 轨迹。实验显示在噪声环境下的显著提升。 | 复杂检索任务基准 |
| 39 | **GraphSearch** | 首次将 **图结构** 融入检索‑增强推理，提供 **Graph‑aware Query Planner** 与 **Hybrid Scoring Retriever**，支持 **零样本图学习**（节点分类、链接预测），在多领域基准上取得 SOTA。 | 零样本图学习 |

### 3️⃣ 代理记忆与高效检索

| 编号 | 论文标题 | 方法核心 | 评测 |
|------|----------|----------|------|
| 9 | **SwiftMem** | **查询感知索引**：在时间维度上使用 **log‑time 范围查询**，在语义维度上使用 **DAG‑Tag** 层级标签；加入 **Embedding‑Tag 共整合** 防止碎片化。检索速度提升 **47×**，精度保持竞争。 | LoCoMo、LongMemEval |
| 54 | **TableCache** | 将表结构 **KV‑Cache** 预计算，保留 **主外键** 关系并通过 **Table Trie** 实现高效查询；结合 **查询重排** 提升缓存命中。实现 **3.62×** 首 token 延迟加速，性能几乎不损失。 | Text‑to‑SQL 基准 |
| 26 | **Fine‑Mem** | 引入 **Chunk‑level Step Reward**（基于子任务 QA）和 **Evidence‑Anchored Reward Attribution**（依据记忆证据进行奖励分配），解决奖励稀疏问题。实验在 **Memalpha** 与 **MemoryAgentBench** 上显著提升成功率。 | 长时记忆任务 |
| 67 | **Mem2ActBench** | 新建 2,029 条长对话记忆链，评估 **记忆‑行动** 能力（如工具参数的记忆使用），发现七大现存记忆框架仍远未达到主动记忆利用的水平。 | 记忆‑驱动任务评估 |
| 8 | **WISE‑Flow** | 将历史交互转化为 **工作流（workflow）**，在部署时对齐执行轨迹并进行 **前置条件可行性推理**，显著降低新任务错误重复率。 | ToolSandbox、τ²‑bench |

### 4️⃣ 多语言/低资源适配

| 编号 | 论文标题 | 贡献要点 | 评测 |
|------|----------|----------|------|
| 6 | **Qalb**（Urdu LLM） | 在 **LLaMA‑3.1 8B** 基础上 **继续预训练 1.97B token**（Urdu + 英文防遗忘），随后在 **Alif Urdu‑Instruct** 上微调；在 7 项 Urdu 任务上平均得分 **90.34**，领先前一模型 **3.24** 分。 | Urdu 分类、情感、推理等 7 项基准 |
| 17 | **Med‑CoReasoner** | 通过 **语言‑感知共推理**：英文与本地语言双向推理 → 概念抽象 → 本地临床知识检索 → 对齐。提升 7 语言医学长问答 / NLI 平均 **5%**，对低资源语言贡献尤大。 | MultiMed‑X（7 语言） |
| 22 | **CLaS‑Bench** | **跨语言对齐与 Steering** 基准（32 语言），统一评估 **Residual‑Stream DiffMean**、Probe、语言特定神经元、Sparse Autoencoder 等多种内部 steering 方法的 **语言控制** 与 **语义保持**。DiffMean 在后层表现最优。 | 语言‑控制评分（Harmonic‑Mean） |
| 32 | **MHEL‑LLaMo** | **无监督** 历史实体链接：先用 **BELA** bi‑encoder 检索候选，再用指令调优 LLM 完成 NIL 预测与候选排序；通过 **SLM 置信度** 将易例直接走 SLM，难例交给 LLM，降低成本并防止幻觉。 | 6 个 19 世纪/20 世纪欧语 EL 基准 |
| 62 | **TranslateGemma** | 基于 **Gemma‑3** 系列的机器翻译模型；两阶段微调：**合成+人工平行数据** → **RL**（MetricX‑QE、AutoMQM）多奖励；在 **WMT25**（10 语言对）人评上领先基线模型，且小模型效率更高。 | 人评 + 自动指标（55 语言对） |
| 43 | **XMPIE** | **跨语言、跨模态** 成语/习语数据集（34 语言 + 图像），每条 idiom 附 5 张从**成语 → 文字 → 随机** 的图片，支持 **文本↔图像** 的跨模态迁移评估。 | 多语言/多模态 idiom 理解 |

### 5️⃣ 推理/链式思考新范式

| 编号 | 论文标题 | 方法创新 | 关键实验 |
|------|----------|----------|----------|
| 3 | **ACPS**（Adaptive Causal Prompting with Sketch‑of‑Thought） | 用 **结构因果模型** 计算查询对答案的因果效应，并自适应选择 **前门 / 条件前门** 调整；将 **冗长 CoT** 换成 **简洁 Sketch‑of‑Thought**，显著降低 Token 用量。 | 多推理基准 + 多模型，对比 CoT |
| 13 | **T‑SPIN** | 在 **Self‑Play Fine‑Tuning** 中加入 **历史优势**（初始策略产生的 proto‑synthetic）与 **熵约束**，消除奖励消退与参考‑生成失配。使用 25% 标注样本即可媲美全监督微调。 | 多任务实验（数学、代码等） |
| 18 | **DART** | **Rollout‑Tree** 强化学习框架：在长 CoT 中动态构建树状展开，自动发现可插入工具的时机；基于 **树‑级优势估计** 对有益的子轨迹进行奖励。 | AIME、GPQA‑Diamond |
| 57 | **Multiplex Thinking** | **Token‑wise Branch‑and‑Merge**：每一步采样 K 个候选 token，嵌入聚合为 **multiplex token**，保持词向量先验并形成可微分分布；支持 RL 直接优化。实验在数学推理基准上超越传统 CoT 与离线 RL。 | 多数学推理数据集 |
| 60 | **Imagine‑then‑Plan (ITP)** | 结合 **world model** 与 **自适应 look‑ahead**：在内部世界模型中想象多步轨迹，根据 **目标‑进度折中** 决定想象深度，将想象信息与当前观测融合形成 **Partially Observable & Imaginable MDP**。 | 多代理基准实验 |
| 39 | **GraphSearch** | 将检索‑增强推理扩展至 **图结构**：**Graph‑aware Query Planner** 与 **Hybrid Scorer** 结合拓扑信息，可递归或无约束检索；在 **零样本节点分类 & 链接预测** 上达到或超越监督基线。 | 多图学习基准 |

### 6️⃣ 安全、可靠性与评估基准

| 编号 | 论文标题 | 基准/方法 | 发现 |
|------|----------|-----------|------|
| 5 | **RMCB**（Reasoning Model Confidence Benchmark） | 347 k 推理轨迹 + 6 大型推理模型；10+ 表征‑基方法（序列、图、文本）横向比较。**AUROC 与 ECE 互斥**：文本编码最佳 AUROC (0.672)，结构感知模型最佳 ECE (0.148)。更复杂模型未必优于简单序列基线。 | 置信度估计上存在性能上限 |
| 31 | **BenchOverflow** | 9 种普通文本 Prompt（不含 jailbreak）导致模型输出 “Overflow”。提供 **CSR@1k/3k/5k**、ECDF 等度量，展示 **不同模型家族拷贝差异**。加入 **简洁提醒** 可显著削减右尾。 | 输出长度是可量化的可靠性/成本风险 |
| 30 | **Surgical Refusal Ablation (SRA)** | 通过 **Concept Atoms** 与 **光谱残差化** 把拒绝向量正交化，避免对模型核心能力的漂移。实验在 5 种模型上实现 **
