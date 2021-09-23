# 2021-09-22 · cs.CL · Part 1/1

> 论文数：32 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑09‑22 cs.CL 研究动态报告**  
（共 32 篇论文，全文基于摘要，未作任何捏造）

---

## Ⅰ 热点方向概览

| 方向 | 代表性子主题 | 关键技术/模型 | 主要实验任务 |
|------|-------------|--------------|--------------|
| **多语言/跨语言模型** | 超大规模稀疏模型、机器翻译、语言相关性 | Mixture‑of‑Experts (MoE)、Transformer‑DLCL、ODE‑Transformer、mBERT/IndicBERT/MuRIL、Back‑translation、知识蒸馏 | 多语言机器翻译、跨语言微调、质量估计 (QE) |
| **对话系统与情感/质量评估** | 预训练对话编码、细粒度推理、情感驱动生成、对话质量诊断 | DialogueBERT、Fine‑grained Comparison Model (FCM)、模拟退火 (SA)、Actionable Conversational Quality Indicators (ACQIs) | 意图/情感识别、命名实体抽取、多轮对话推理、任务型对话质量预测 |
| **叙事理解 & 事件链** | 关键事件抽取、人物/风格建模 | Salience‑aware Event Chain extraction、主题建模、神经话题模型 + 正规化流 | 叙事预测、基于时间的问答、故事作者风格判别 |
| **问答与推理** | 开放书本 QA、数值推理、视觉‑语言组合推理、表格事实验证、随机 Beam 搜索 | 统一的 Passage‑Sentence joint ranking、NOAHQA 解释型推理图、COVR 实际图像、Program‑guided decomposition、Conditional Poisson Stochastic Beam Search (CPSBS) | HotpotQA、数值问答、VQA、TabFact、序列生成多样性 |
| **文本表示 & 知识结构** | 超曲率嵌入、上下文文档向量、跨语言句法/语义标注 | HyperExpan (HGNN + 超曲率空间)、SCDV+BERT(ctxd)、Universal Dependencies + 自动 LF 转换 | 税onomy 扩展、文档分类/相似度、儿童指向语料库标注 |
| **摘要 & 长文本生成** | 全局语义引导、外部资源辅助、递归摘要 | 主题模型 + 正规化流、MiRANews 多资源、递归 GPT‑3 + 人类反馈 | 新闻摘要、全文小说摘要、摘要事实可靠性 |
| **公平/安全/鲁棒** | 对比学习公平表征、后门‑免费分类、从粗到细的分类 | Contrastive Fairness Learning、BFClass（基于 Masked LM 判别器）、Coarse2Fine 生成伪标签 | 任务性能无损的偏差削减、后门检测、细粒度标签扩展 |
| **规模化训练** | 大规模稀疏模型系统、Transformer 形状/规模优化 | DeepSpeed‑MoE、改进的 T5 形状、混合并行 | 参数 10B+、训练/推理成本显著下降 |
| **社会语言学 & 健康** | 语言变量洞察社会态度、COVID‑19 假信息分析、老年痴呆语音检测 | 社交媒体词汇变量模型、跨语言情感框架、eGeMAPS + BERT | 性别/性取向态度、疫苗假新闻、痴呆早筛 |

---

## Ⅱ 代表性工作详解

### 1. 超大规模稀疏模型与多语言微调  
**[1] Scalable and Efficient MoE Training for Multitask Multilingual Models**  
- **贡献**：实现了可伸缩至**万亿参数**的 Mixture‑of‑Experts（MoE）系统，结合 **多维并行** 与 **异构存储**（CPU/GPU/DDR/HBM），在同等硬件上可训练 **8 倍更大的模型**。  
- **新训练技巧**：提升 MoE **样本效率** 的方法、**专家剪枝** 在推理阶段削减计算。  
- **实验**：在 50 语种的机器翻译和多语言生成任务上，用 **10 B** 参数模型实现 **state‑of‑the‑art** 性能。系统实现已开源至 **DeepSpeed**。

**[11] Role of Language Relatedness in Multilingual Fine‑tuning… (Indo‑Aryan)**  
- **贡献**：系统性探讨 **同族语言** 对多语言微调的正向影响。提出 **递增/贪心** 语言加入策略，证实 **并非所有相关语言都提升**，有的甚至导致性能下降。  
- **实验**：在 **mBERT、IndicBERT、MuRIL、两种自研 RoBERTa** 上，对 **Indo‑Aryan** 七语言（包括低资源 Oriya、Punjabi）进行 **文本蕴涵、实体分类、章节标题预测、POS** 等任务；**相对提升高达 150%**。  
- **启示**：为低资源语言提供 **精挑细选的语言组合**，可显著提高模型表现。

**关联**：两篇工作从不同层面（模型规模 vs 语言选择）展示了 **跨语言大模型** 的潜在收益，为后续 **多语言 MoE** 与 **微调策略** 的结合提供了思路。

### 2. 对话系统的理解、推理与质量诊断  
**[3] DialogueBERT**  
- **方法**：在 BERT 基础上加入 **四类嵌入**（turn、role、token、position）并设计 **5 种自监督任务**，针对 **对话层次结构** 进行预训练。  
- **数据**：70 M 真实业务对话。  
- **结果**：意图识别 **88.63%**、情感识别 **94.25%**、实体抽取 **F1 = 97.04**，显著领先多项基线。

**[9] FCM: Fine‑grained Comparison Model**  
- **核心**：引入 **历史一致性表征**，对每个候选回复与完整对话历史进行细粒度比较；同时利用 **说话者自身历史一致性** 进行二次过滤。  
- **实验**：在两套公开多轮对话推理数据集上，排名分数超过已有基线。

**[19] Simulated Annealing for Emotional Dialogue Systems**  
- **创新**：使用 **模拟退火** 在解码阶段以 **情感‑一致性 + 上下文连贯性** 为评分函数，迭代编辑生成的回复，显著提升 **情感准确率 12%**，且 **BLEU** 未下降。

**[31] Actionable Conversational Quality Indicators (ACQIs)**  
- **思路**：将对话质量指标转化为 **可执行的改进建议**（ACQI），并通过 **Turn‑based 向量嵌入** 训练分类器；在内部 LivePerson 系统与公开 **CMU LEGOv2** 数据上实现 **加权 F1 ≈ 79%**。  
- **价值**：若模型完美预测 ACQI，可将 **改进操作空间缩小 81%**，为工业级对话系统运维提供可操作性指导。

### 3. 叙事与事件链建模  
**[2] Salience‑Aware Event Chain Modeling**  
- **问题**：自然叙事中 “显著事件” 与背景信息交织，使得 **事件链抽取** 困难。  
- **方法**：**过滤非显著事件** 与 **辅助句子**，并在 **大语言模型** 上进行 **预训练**，提升 **叙事预测** 与 **基于事件的时间问答**。  

**[7] Tecnologica cosa: Modeling Storyteller Personalities in Boccaccio's Decameron**  
- **贡献**：构建 **中古意大利语** 故事讲述者数据集，使用 **监督分类** 与 **主题模型** 探索 **人物风格差异**，展示数字人文在 **稀缺语言** 场景的可行性。

**[15] Enriching and Controlling Global Semantics for Text Summarization**  
- **技术**：在 Transformer 摘要模型中引入 **基于正则流的神经主题模型** 以捕获全文 **全局语义**，并通过 **控制门** 调节全局信息对生成的影响。  
- **成果**：在 **CNN/DailyMail、XSum、Reddit TIFU、arXiv、PubMed** 五大数据集上均超过当前最优。

### 4. 问答、推理与检索  
**[5] Joint Passage & Sentence Ranking for OBQA**  
- **框架**：统一 **Passage‑ranking 与 Sentence‑selection**，加入 **一致性/相似性约束**，实现 **HotpotQA** 上句子召回 **提升 28%**（Exact Match）。

**[13] NOAHQA: Numerical Reasoning with Interpretable Graph QA Dataset**  
- **数据**：双语对话式数值推理数据，要求 **给出复合数学表达式** 与 **推理图**。  
- **基准**：最优模型 **EM = 55.5%**（人类 = 89.7%），并提供 **解释型推理图生成模型**（人类‑模型差距仍大）。

**[14] COVR: Visually Grounded Compositional Generalization with Real Images**  
- **构建**：基于真实图像 + 场景图自动生成 **问答对**，专注 **高阶量化/聚合** 推理，提供 **组合式分割**（零/少样本）评估。  
- **发现**：SOTA 语言‑视觉模型在此组合泛化上表现不佳。

**[27] Exploring Decomposition for Table‑based Fact Verification**  
- **思路**：将 **复杂表格陈述** 拆解为 **子问题**，利用 **弱监督语义解析器生成程序** 构造 **伪数据** 来训练分解模型，提升 **TabFact** 准确率至 **82.7%**（新 SOTA）。

**[28] Conditional Poisson Stochastic Beam Search**  
- **改进**：在传统 Beam Search 基础上使用 **条件泊松抽样**，实现 **无放回采样**，生成更**多样**且 **方差更低** 的 K‑best 集合；在高熵序列任务上优于 **Kool et al. 2019 SBS**。

### 5. 文本表示、知识结构与跨语言标注  
**[6] HyperExpan**  
- **技术**：在 **超曲率空间** 采用 **Hyperbolic GNN (HGNN)**，结合 **位置嵌入** 与 **概念特征**，实现 **Taxonomy Expansion** 的结构保持与概念推断。  
- **效果**：在公开 taxonomy 扩展基准上超过 Euclidean 表示的所有基线，达到 **SOTA**。

**[8] Unsupervised Contextualized Document Representation (SCDV+BERT(ctxd))**  
- **方法**：将 **BERT** 产生的上下文词向量用于 **SCDV** 的 **软稀疏聚类**，从而兼顾 **多义性消解** 与 **文档层级聚类**。  
- **实验**：在多项文本分类、概念匹配、句子相似度任务上均超越原始 SCDV、纯 BERT 以及 **少样本 / few‑shot** 场景。

**[24] Cross‑linguistically Consistent Semantic & Syntactic Annotation of Child‑directed Speech**  
- **流程**：先用 **Universal Dependencies (UD)** 完成句法标注，再通过 **自动转译** 将 UD 转换为 **Sentential Logical Forms (LFs)**。  
- **产出**：英文 *Adam*、希伯来文 *Hagar* 两套 **CDS+LF** 语料，提供跨语言一致的 **语义‑句法对齐**，并在 **语言习得模型** 上进行验证。

### 6. 摘要生成的多资源与递归方法  
**[17] MiRANews: Multi‑Resource‑Assisted News Summarization**  
- **创新**：利用 **多个辅助文档**（外部资源）帮助单篇新闻摘要，显著降低 **extrinsic hallucination**（事实不在原文）。  
- **数据**：27% 金标摘要事实更依赖于辅助文档；模型在该数据上 **减半**（55%）的幻觉率。

**[23] Recursively Summarizing Books with Human Feedback**  
- **方法**：结合 **人类反馈**（示例+比较）与 **递归任务分解**：先摘要章节，再递归摘要摘要，使用 **GPT‑3** 在行为克隆 + 奖励建模上微调。  
- **成果**：在 **BookSum** 上创下 **SOTA**，约 **5%** 书籍的机器摘要可匹配人工质量；生成的摘要还能驱动 **NarrativeQA** 取得 **SOTA**。

### 7. 公平性、鲁棒性与安全  
**[16] Contrastive Learning for Fair Representations**  
- **思路**：使用 **对比学习**：相同任务标签的实例拉近表示，**受保护属性**（e.g., 性别、种族）拉远。实现 **公平表示** 同时保持主任务性能，且在部分任务创出 **SOTA**。

**[20] BFClass: Backdoor‑free Text Classification Framework**  
- **机制**：预训练 **判别器** 检测每个 token 是否被 **MLM** 替换；利用它定位 **触发词**，再通过 **关联强度** 构建 **触发词集合**，最终清除 **95%** 的中毒样本，保持与干净数据相近的分类精度。

**[21] Coarse2Fine: Fine‑grained Text Classification on Coarsely‑annotated Data**  
- **框架**：仅利用 **标签表面名称** 作为弱监督，借助 **预训练生成模型** 进行 **标签条件微调** 与 **正则化约束**（粗细标签关系），生成伪训练样本并在无标签数据上迭代细化。实验显著超越零样本基线。

### 8. 规模化
