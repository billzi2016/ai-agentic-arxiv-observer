# 2024-12-28 · cs.CL · Part 1/1

> 论文数：18 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑12‑28  cs.CL 当日研究动态报告**  
（共 18 篇论文，全部基于摘要原文撰写，未加入任何推测）

---

## Ⅰ. 当日热点方向概览

| 序号 | 主流研究主题 | 涉及论文（序号） |
|------|--------------|-----------------|
| 1️⃣  **LLM 在长文本/多模态信息抽取与上下文补全** | 1、6、8、13、17 |
| 2️⃣  **面向低资源语言的模型与数据集建设** | 5、9、11、12、18 |
| 3️⃣  **LLM‑as‑judge·多代理评估框架** | 7、8、15 |
| 4️⃣  **任务‑侧提示、示例选择与对齐技术** | 2、3、4、16、14 |
| 5️⃣  **情感、社交与心理学相关的细粒度语言现象** | 1、4、10、15 |
| 6️⃣  **知识鲁棒性与事实可靠性** | 14、5 |
| 7️⃣  **工具使用与自动化工作流** | 2、8、18 |

> **共性**：几乎所有工作均围绕 **大模型**（LLM）展开，但侧重点各有不同——有的把大模型当作 **信息抽取/生成的核心引擎**（如长文、混合文档、数学证明），有的把大模型当作 **评判/对齐的裁判**（多代理争辩、情感打分），还有的关注 **低资源语言的公平性与可用性**（非洲语言、波斯语、约鲁巴语、UNSPSC 分类）。  
> **趋势**：① **多模态/长文**的 token 限制仍是瓶颈，研究者倾向于 **分块‑摘要‑提示工程** 或 **自动信息抽取框架**；② **多代理协作**（M‑MAD、MACT）被用来提升评判的细粒度和鲁棒性；③ **任务‑导向的提示/示例选择**（STAYKATE、GDPO）正逐步取代传统监督学习；④ **低资源语言**的数据集建设正在加速，且 **小模型**（mini‑GPT、AfriTeVa‑V2）在特定语言上已可匹敌数十倍参数的大模型。  

下面对每个主题进行 **细致拆解**，并分别介绍每篇论文的 **核心贡献、方法特征、实验对象/数据集、关键结果**。

---

## Ⅱ. 主题细分与论文深度解读

### 1️⃣ LLM 在长文本 / 多模态信息抽取与上下文补全

| 论文 | 任务场景 | 方法核心 | 数据集/实验 | 主要发现 |
|------|----------|----------|-------------|----------|
| **[1] Bridging Context Gaps** | 社交小组录音对话的摘录共享，帮助不同小组理解对方的经验与观点。 | 采用 **LLM** 为摘录**生成社会相关的上下文**（contextualized excerpt），提升可读性、同理心与整体理解。实验通过 **主观（用户问卷）** 与 **客观（阅读理解指标）** 双重评估。 | 新发布的 **Human‑annotated Salient Excerpts (HSE)** 数据集，包含人工标注的关键摘录。 | LLM 能显著提升摘录的理解度，但在捕捉“关键社会因素”时仍有局限。 |
| **[6] Extract Information from Hybrid Long Documents Leveraging LLMs** | 处理 **Hybrid Long Documents (HLD)**——包含大量文字与表格的财经报告等，长度远超 LLM token 上限。 | 提出 **Automated Information Extraction (AIE)** 框架：① 文档分块＋摘要选取 ② **表格序列化**（轻量化序列化方式即可） ③ **Prompt engineering** 促进 LLM 对表格的推理。 | 新建 **Financial Reports Numerical Extraction (FINE)** 数据集，专注于财务报告的数值抽取。 | 实验表明：① 选取与摘要的策略决定抽取效果；② 简单表格序列化已足够；③ AIE 在多场景下具备良好适应性。 |
| **[8] Efficient Multi‑Agent Collaboration with Tool Use for Online Planning in Complex Table Question Answering** | 复杂表格问答（需要多步推理、跨表格组合）。 | **MACT** 框架：① **Planning Agent** 负责任务分解与路径规划；② **Coding Agent** 负责生成可执行代码并调用 **external tools**（如表格检索、算术运算）。全部使用 **开源、未微调** 的 LLM（如 LLaMA‑2、Mistral）。 | 在 **4 个 TQA 基准**（WikiTableQuestions、TabFact 等）上对比 SOTA；在 3 项指标上刷新记录，在 2 项上与 **GPT‑4** 持平。 | 证明只靠 **多代理协作 + 工具使用** 即可突破微调模型的性能瓶颈，且保持可复现性。 |
| **[13] LLM Reasoning Engine** | 数学推理（尤其是语言层面的表达多样性）。 | 1）**问题改写**：对数学题进行 **question paraphrase**，产生多样化的语言表征；2）**专门的训练目标**（如公式识别、步骤衔接）引导模型聚焦数学概念。 | 四个公开数学推理数据集（如 GSM‑8K、MATH 等）上对比多种 LLM（GPT‑4、Claude 等）。 | 通过语言多样化与专门目标，可显著提升 LLM 在数学推理上的 **准确率 & 步骤完整性**。 |
| **[17] Large Language Models for Mathematical Analysis** | 形式化数学分析（序列、极限、无穷级数、凸函数等）——需要 **严格证明** 而非数值计算。 | 构建 **DEMI‑MathAnalysis** 数据集，收录 **证明型** 题目；设计 **指导框架**（Proof‑Guided Fine‑Tuning）帮助模型学习证明结构。 | 对 **多种 LLM**（包括 Llama‑2、GPT‑4）进行微调并测评证明完整性、逻辑连贯性。 | 微调后模型在 **逻辑严谨性、完整性** 上得到显著提升，展示了 LLM 在形式化数学领域的潜在可行性。 |

#### 小结  
- **共性**：均在 **“LLM 长文/表格/数学”** 场景下**拆块、序列化、提示** 或 **多代理+工具** 组合来突破 token 限制与推理复杂度。  
- **差异**：1）[1] 聚焦**社会情境**的上下文补全；2）[6] 强调 **自动化信息抽取** 与 **表格序列化**；3）[8] 通过 **规划+编码双代理** 实现 **工具调用**；4、5）[13] 与 [17] 侧重 **数学语言多样化** 与 **形式化证明** 的训练技巧。

---

### 2️⃣ 面向低资源语言的模型与数据集建设

| 论文 | 语言/任务 | 方法亮点 | 数据集 | 关键实验 |
|------|-----------|----------|--------|----------|
| **[5] Comparative Analysis of Listwise Reranking with Large Language Models in Limited‑Resource Language Contexts** | 非洲低资源语言的 **文档检索‑重排**（listwise reranking） | 直接 **Prompt‑based** 调用四种商业 LLM（RankGPT‑3.5、Rank4o‑mini、RankGPTo1‑mini、RankClaude‑sonnet），并在 **跨语言** 环境下进行评估。 | 使用公开的 **African‑language benchmark**（未指明名称） | 所有 LLM 在 **nDCG@10、MRR@100** 上显著超越传统 **BM25‑DT**，证明 LLM 可作为 **成本低廉的重排器**。 |
| **[9] Building a Rich Dataset to Empower the Persian Question Answering Systems** | 波斯语 **开放域问答** | 采集 **NextQuAD**（7,515 篇上下文、23,918 QA 对），并使用 **ParsBERT** 与 **XLM‑RoBERTa** 两个预训练模型进行微调；最终 **ensemble** 采用 **mean logits**。 | 与 **PersianQA、ParSQuAD** 进行跨数据集迁移测试 | 在 **NextQuAD** 开发集上取得 **EM 0.95、F1 0.97**；迁移至其他两套数据集后 EM 提升 **0.39 / 0.14**（分别对应 PersianQA 与 ParSQuAD‑manual），展示模型的 **跨数据集泛化**。 |
| **[11] YAD: Leveraging T5 for Improved Automatic Diacritization of Yorùbá Text** | 约鲁巴语 **自动加字符**（diacritization），属于 **文字标准化** 任务 | ① 构建 **YAD** 基准数据集；② 预训练 **T5‑Yorùbá**（从头开始）并与 **多语言 T5** 做对比；③ 评估 **模型规模** 与 **训练数据量** 对效果的影响。 | YAD 数据集（规模未披露） | 实验显示 **从头预训练的 T5‑Yorùbá** 明显优于 **多语言 T5**，且 **更大模型 + 更多数据** 进一步提升加字符准确率。 |
| **[12] AfriHG: News headline generation for African Languages** | 16 种非洲语言的 **新闻标题生成**（seq2seq） | 对比 **mT5‑base**、专为非洲语言设计的 **AfriTeVa‑V2**（313M 参数）以及 **Aya‑101 LLM**（13B+）三类模型。 | 合并 **XLSum** 与 **MasakhaNEWS** 形成 **AfriHG** 数据集。 | 结果表明：**AfriTeVa‑V2**（Africa‑centric）优于 **mT5‑base**，且 **微调 AfriTeVa‑V2** 的性能可与 **Aya‑101** 的 **Prompt**（13B）相媲美，凸显 **小模型+领域专注** 的竞争力。 |
| **[18] Leveraging Large Language Models For Optimized Item Categorization using UNSPSC Taxonomy** | 商业 **商品描述 → UNSPSC 代码**（标准化分类） | 直接 **Prompt LLM**（未细化模型）进行 **zero‑shot** 分类，评估 **准确率** 与 **效率**（人工成本） | 多来源商品描述数据（未披露具体规模） | 实验显示 LLM 在保持 **高准确率** 的同时，显著降低人工标注工作量，验证 LLM 在 **企业级标准化任务** 的可行性。 |

#### 小结  
- **共性**：所有工作均提供 **首个或新的公开数据集**（HSE、FINE、NextQuAD、YAD、AfriHG），为低资源语言的进一步研究奠定基线。  
- **差异**：[5] 侧重 **检索‑重排**，使用 **商业 LLM** 直接 Prompt；[9] 关注 **开放域 QA**，采用 **双模型 ensemble**；[11] 与 [12] 均表现出 **小模型＋领域微调** 能够匹敌或超越更大模型；[18] 则把 LLM 用作 **业务流程自动化** 的分类工具。  
- **趋势**：**语言特化模型**（AfriTeVa、T5‑Yorùbá）正逐步替代“一刀切”的多语言模型；**Prompt‑only** 与 **少量微调** 成为低资源场景的主流做法。

---

### 3️⃣ LLM‑as‑Judge 与多代理评估框架

| 论文 | 评估对象 | 框架核心 | 关键实验 |
|------|----------|----------|----------|
| **[7] M‑MAD: Multidimensional Multi‑Agent Debate for Advanced Machine Translation Evaluation** | 机器翻译（MT）质量评估 | 1) 将 **MQM（Multidimensional Quality Metrics）** 拆解为 **独立维度**（准确性、流畅性等）；2) 多个 LLM **debate**（争辩）在每个维度给出评分；3) **聚合** 维度结果得到最终判断。 | 与所有已有 LLM‑as‑judge 方法比较，并与 **reference‑based 自动指标**（BLEU、ChrF）竞争。使用 **GPT‑4o mini** 仍能超过 SOTA。 |
| **[8] MACT**（同上） | 复杂表格问答的 **答案生成** 质量 | 通过 **Planning + Coding** 两代理协作，并使用 **工具**（代码执行、表格检索）实现 **可解释的推理路径**；评估采用 **四大表格 QA 基准**。 | 在 3/4 基准上领先 SOTA，且在 2/4 基准上匹配 **GPT‑4** 的表现。 |
| **[15] Scoring with Large Language Models: A Study on Measuring Empathy of Responses in Dialogues** | 对话中 **同理心**（empathy）打分 | 构建 **特征‑驱动评分框架**：① LLM 生成 **MITI Code**（Motivational Interviewing Treatment Integrity）与 **显式子因子**；② 通过 **嵌入**、**特征选择** 训练二分类器，逼近 **微调 LLM** 的性能。 | 通过 **特征 ablation** 证明仅使用 **嵌入** 已能接近通用 LLM，加入 **MITI** 与 **显式子因子** 可进一步逼近微调模型。 |
| **[16] GDPO** | **群体偏好对齐**（Distributional Preference Optimization） | 1) 用 **统计估计** 获得群体信念分布；2) 将 LLM 对 **belief‑conditioned** 偏好进行对齐；3) 与 **Direct Preference Optimization (DPO)** 对比，强调 **分布式** 而非单一多数偏好。 | 在 **synthetic** 与 **真实电影评论** 数据上，GDPO 能显著缩小与目标分布的差距，并在 **多样性指标** 上优于 DPO。 |

#### 小结  
- **共通点**：采用 **多代理/多维度** 结构让 LLM 产生 **更细致、可解释的评判**，而不是一次性的黑盒分数。  
- **区别**：[7] 专注于 **机器翻译**，强调 **MQM 维度解耦**；[8] 把 **规划+代码** 代理用于 **复杂推理** 场景；[15] 从 **特征工程** 角度解释 LLM 打分过程；[16] 则是 **对齐层面** 的创新，关注 **偏好分布** 而非单一标签。  
- **趋势**：**对齐/评估的多模态化**（多代理、工具、维度拆解）正逐步取代单一模型的 “LLM‑as‑judge” 思路，且与 **可解释性**、**公平性** 的需求相呼应。

---

### 4️⃣ 任务‑侧示例选择、对齐与偏好优化

| 论文 | 任务 | 方法 | 数据/实验 | 主要结论 |
|------|------|------|----------|----------|
| **[2] OneKE** | **从网页 / PDF 书籍抽取结构化知识**（多域） | **Dockerized** 多 Agent 系统 + **可配置 schema**（知识库）实现 **schema‑guided** 抽取；支持 **错误调试、后处理**。 | 在 **多个公开 benchmark**（未列出）上对比，展示 **跨域适
