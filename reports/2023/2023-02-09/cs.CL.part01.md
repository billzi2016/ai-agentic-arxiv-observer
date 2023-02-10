# 2023-02-09 · cs.CL · Part 1/1

> 论文数：26 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑02‑09 cs.CL 每日研究动态报告  

**总览**  
本日 26 篇论文覆盖了 **生成式语言模型、对话评估、基准与数据集构建、提示工程、模型压缩与隐私、跨语言与低资源任务** 四大热点。多数工作聚焦 **“少样本/零样本”** 场景，尝试用 **prompt、知识适配、跨模态反馈** 等手段提升模型在资源受限或分布迁移环境下的可靠性；与此同时，**模型效率、可解释性和安全性** 也成为重要关注点。以下按研究方向组织，逐篇阐释核心贡献、技术细节、实验设置及值得关注的创新点。

---

## 1. 生成式语言模型 & 少样本/多文档任务

| 编号 | 论文 | 主要贡献与方法 | 实验任务/数据 | 关键结果 |
|------|------|----------------|---------------|----------|
| **[1]** | *Few-Shot Table-to-Text Generation with Prompt Planning and Knowledge Memorization* | 提出 **PromptMize** 框架：① **Prompt Planner** 通过生成实例级提示信号（prompt）来缩小表格结构与自然语言之间的拓扑差距；② **Knowledge Adapter** 在未标注语料中记忆领域专属知识，以供生成时检索。两者共同引导 PLM（预训练语言模型）进行 **few‑shot** 表格到文本生成。 | 三个公开的少样本 NLG 数据集：**Human**, **Song**, **Book**（均为开放域），评估采用人工评审和自动指标。（未列出具体模型名称） | 相比所有已公布的 SOTA 方法，在人工评价和自动度量上均取得显著提升，证明提示规划+知识记忆在低资源表格生成中的有效性。 |
| **[10]** | *Generating a Structured Summary of Numerous Academic Papers: Dataset and Method* | 构建 **BigSurvey**：首个规模化 **多文档结构化摘要** 数据集（7k+ 综述论文 → 430 k 参考摘要）。提出 **CAST**（Category‑based Alignment and Sparse Transformer）— 通过对输入文献按主题 **对齐** 并使用 **稀疏 Transformer** 处理超长序列，实现高效结构化摘要生成。 | 目标：将数十篇甚至上百篇论文的摘要压缩为符合章节结构的综述式摘要。 | 实验显示 CAST 超越多种先进的摘要模型（包括长文本专用模型），在 ROUGE 等指标上取得显著提升。 |
| **[8]** | *Data Augmentation for Robust Character Detection in Fantasy Novels* | 采用 **简单数据增强**（对实体名进行随机替换、拼写变形等）提升人物实体检测的召回率；为缓解因增强导致的精度下降，引入 **更宽的局部上下文窗口** 来帮助模型区分模糊实体。 | 在奇幻小说人物检测任务（NER）上进行评估。 | 数据增强使召回提升，且通过扩大上下文窗口可部分恢复因噪声带来的精度损失。 |
| **[13]** | *Augmenting NLP data to counter Annotation Artifacts for NLI Tasks* | 通过 **对比与对抗样本** 揭示 NLI 数据集中的 **Annotation Artifacts**（模型依赖训练数据的统计偏差），随后提出 **数据增强**（利用对抗样本）来削弱这些偏差。 | 对标经典 NLI 基准（如 SNLI、MNLI），评估增强前后模型的鲁棒性。 | 增强后模型在捕获真实推理能力上有明显提升，说明消除数据偏差对 NLI 的实用性至关重要。 |
| **[19]** | *Explanation Selection Using Unlabeled Data for Chain-of-Thought Prompting* | 在 **Chain‑of‑Thought (CoT)** 框架下，针对每个示例生成 **候选解释集合**（Leave‑One‑Out），使用 **两阶段评估**：① 基于 **log‑likelihood** 与 **新样例准确率** 的代理指标对单解释进行打分；② 通过在银标开发集上搜索解释组合得到最优 **解释子集**。 | 四类文本推理任务（QA、数学推理、NLI）。 | 实证表明所提代理指标与真实性能高度相关，且可在不使用标注解释的情况下显著提升 CoT 提示效果。 |
| **[23]** | *In-Context Learning with Many Demonstration Examples* | 设计 **EVALM**（Efficient Long‑range Transformer），支持 **8k** 令牌/批次训练，推理时可处理 **256k** 长度上下文（约 128 倍于 GPT‑3 上限）。利用该模型进行 **大规模示例展示**（multi‑shot）实验，探索示例数量对 **instruction‑tuning** 与 **in‑context learning** 的边际收益。 | 多任务 benchmark（包括多选 QA、文本分类等），评估不同上下文长度和示例数量对准确率的影响。 | 与传统 PLM 相比，EVALM 在平均准确率上提升 **4.1%**，且在约 **12k** 令牌长度时即可达到最佳性能，验证“更多示例 = 更好学习”在长上下文情况下成立。 |

**共性与差异**  
- **共性**：所有工作均针对 **资源受限** 场景（少样本、长文本、数据偏差）提出 **提示/增强/框架层面的改进**，并在 **真实数据集** 上进行系统评估。  
- **差异**：  
  - **PromptMize** 侧重 **表格结构 → 文本** 的拓扑映射；  
  - **CAST** 关注 **超长多文档输入的结构化摘要**，使用稀疏注意力；  
  - **Explanation Selection** 与 **EVALM** 则从 **推理层面**（解释与上下文）提升少样本学习效果。  
- **趋势**：提示工程与稀疏模型的结合正在成为少样本/长文本生成的主流手段；此外，对 **数据偏差** 的显式检测与消除（[13]）也逐渐被纳入生成式任务的前置步骤。

---

## 2. 对话系统与评估

| 编号 | 论文 | 主要贡献 | 实验与结果 |
|------|------|----------|------------|
| **[2]** | *A Transformer-based Response Evaluator for Open-Domain Spoken Conversation* | 在 Alexa Prize 社交机器人 **Athena** 中构建 **Athena‑RR**：基于 Transformer 的响应排序模型，输入 **对话上下文 + 对话状态**，学习对多生成器候选进行打分。与原有 **Athena‑Heuristic**（规则式）以及多款开源排序器比较。 | 在离线数据上 **Recall@1 = 70.79%**，显著优于基线；在 **6,358** 场实时 A/B 实验中，使用 Athena‑RR 的对话时长更长、用户评分更高。 |
| **[14]** | *Improving the Generalizability of Collaborative Dialogue Analysis with Multi-Feature Embeddings* | 提出 **MFeEmb**（Multi‑Feature Embedding），融合 **词汇、对话行为（Dialogue Acts）和情感** 三类特征，用于 **冲突/协作成功预测**。利用这些特征在 **领域迁移**（从一种任务对话向另一种）中显著提升鲁棒性。 | 在跨任务实验中，采用 Bontonou 等人（2021）提出的 **相似度度量** 评估泛化性，结果表明 MFeEmb 在少量标注的 **few‑shot** 场景下仍能保持高预测精度。 |

**共性**：两篇均关注 **多模型/多渠道** 对话系统的 **响应选择** 或 **合作冲突预测**，通过 **深度特征融合** 或 **上下文‑状态联合建模** 来提升对话的连贯性与合作效能。  

**差异**：  
- **Athena‑RR** 侧重 **实时响应排序**，强调 **评估指标（Recall@1）** 与 **用户体验**；  
- **MFeEmb** 则更关注 **对话内容的结构化特征**（行为、情感）在 **跨域迁移** 中的通用性。  

**趋势**：对话系统正逐步从**规则式**向**深度跨模态/多特征** 模型迁移，并在实际线上 A/B 测试中验证改进的商业价值。

---

## 3. 基准、数据集与标注创新（Human‑in‑the‑Loop、噪声消除）

| 编号 | 论文 | 创新点 | 评估方式 |
|------|------|--------|-----------|
| **[3]** | *Real-Time Visual Feedback to Guide Benchmark Creation: A Human-and-Metric-in-the-Loop Workflow* | 提出 **VAIDA**：在标注过程中向众包工人实时展示 **可视化反馈** 与 **改进建议**，实现 “human‑and‑metric‑in‑the‑loop”。方法对 **领域、模型、任务、度量** 均保持无关性。 | 通过 **NASA‑TLX** 用户研究显示工人压力下降、效率提升；生成的样本对 **BERT、RoBERTa、GPT‑3 few‑shot** 的攻击成功率分别下降 **31.3%、22.5%、14.98%**。 |
| **[4]** | *Global Constraints with Prompting for Zero-Shot Event Argument Classification* | 采用 **prefix + cloze prompt** 生成多篇新段落，再利用 PLM 评分，实现 **零标注** 的事件论元分类。随后通过 **跨任务/跨论元/跨事件** 的 **全局约束** 对初始预测进行正则化。 | 在 **ACE** 与 **ERE** 两套数据上（给定/不给定论元跨度）分别提升 **12.5%/10.9%** 与 **4.3%/3.3%** F1。 |
| **[6]** | *Detecting Contextomized Quotes in News Headlines by Contrastive Learning* | 构建 **QuoteCSE**：利用 **对比学习** 对新闻标题中的 **上下文化引述**（意图被扭曲的引号）进行检测，正负样本通过 **领域驱动** 方式构造。 | 数据集与代码已公开，实验显示对比学习能有效捕捉上下文不匹配的引述。 |
| **[7]** | *A Large-Scale Analysis of Persian Tweets Regarding Covid-19 Vaccination* | 使用 **Twitter** 数据结合 **话题建模 + Transformer 分类** 对伊朗公众的疫苗态度进行 **情感与主题分析**。 | 结果揭示关注点包括 **政府政策、疫苗安全/犹豫、副作用**，并呈现情绪（快乐、愤怒）随疫情发展波动的趋势。 |
| **[9]** | *NLP-based Decision Support System for Examination of Eligibility Criteria from Securities Prospectuses at the German Central Bank* | 构建 **Decision Support System**：基于 **Transformer + 决策树** 的混合模型，对 **证券招股说明书** 中的 **合规/不合规** 条款进行自动判别，并输出 **可解释的决策依据**。 | 在自建的 **域特定标注数据集** 上，对多数合规标准的自动判定准确率超过 **90%**。 |
| **[11]** | *Robust Question Answering against Distribution Shifts with Test-Time Adaptation: An Empirical Study* | 发布 **COLDQA** 基准，用于评估 **分布漂移**（噪声、语言/领域变化）下的 QA 鲁棒性；提出 **OIL（Online Imitation Learning）** 作为 **Test‑Time Adaptation (TTA)** 方法。 | 实验表明 TTA 可与传统 **Robustness Tuning** 相媲美，且 **RT + TTA** 组合进一步提升性能。 |
| **[12]** | *A Novel Approach for Auto-Formulation of Optimization Problems* | 在 **NL4Opt** 竞赛中，分别将 **子任务 1（实体识别）** 与 **子任务 2（问题表述生成）** 视作 **NER** 与 **生成**，使用 **对抗训练、后处理+集成** 与 **专门 Prompt**。 | 在官方排行榜分别取得 **F1 = 0.931**（第 4 名）和 **Acc = 0.867**（第 3 名），展示了 NLP 在自动化数学建模中的潜力。 |
| **[15]** | *Lightweight Transformers for Clinical Natural Language Processing* | 通过 **知识蒸馏（KD）+持续学习** 训练 **15‑65M 参数** 的轻量化临床专用 Transformer，分别在 **NLI、关系抽取、NER、序列分类** 等任务上与 **BioBERT / ClinicalBERT** 持平，且远超其他轻量模型。 | 评估覆盖多套临床数据集，公开模型与代码，开启了 **高效临床 NLP** 的复现路线。 |
| **[16]** | *Toolformer: Language Models Can Teach Themselves to Use Tools* | 让语言模型在 **自监督** 环境下学习 **何时、怎样调用外部 API**（计算器、搜索、翻译、日历），仅需 **少量示例** 即可训练。模型内部学会 **API 选择、参数生成、结果融合**。 | 在多项下游任务的 **zero‑shot** 表现上显著提升，且不牺牲原始语言建模能力。 |
| **[18]** | *A Large-Scale Multilingual Study of Visual Constraints on Linguistic Selection of Descriptions* | 在 **4 种语言、9 套图像‑描述语料**（共 600k 图像、3M 描述）上，训练 **视觉‑语言分类器** 预测语言属性（如动词及物性、数词使用）。发现 **视觉上下文** 对语言选择具有跨语言一致性。 | 通过对数值/实体计数标注的分析，以 **数词** 为案例进一步验证视觉对语言表达的约束。 |
| **[20]** | *FrameBERT: Conceptual Metaphor Detection with Frame Embedding Learning* | 在 **RoBERTa** 基础上加入 **FrameNet Embedding**，实现对 **概念隐喻** 的检测，兼具 **性能提升** 与 **可解释性**（利用显式帧信息解释预测）。 | 在隐喻检测基
