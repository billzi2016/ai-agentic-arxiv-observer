# 2021-04-14 · cs.CL · Part 1/1

> 论文数：44 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑04‑14 cs.CL 每日研究动态报告  

**总览**  
本日共计 44 篇论文，覆盖了 **跨语言/方言迁移、低资源自监督、模型可解释性与神经符号结合、知识驱动生成、句向/文本表示、模型压缩与高效注意力、偏见与安全、以及多模态/对话系统** 等多个热点方向。多篇工作在**自监督+自训练**、**软提示（soft prompt）学习**、**结构化知识注入**以及**可解释性分析**上提出新颖范式，显示出 NLP 正在从“大模型即好”向“**高效、可解释、跨语言、低资源**”的方向快速演进。

下面分主题对所有工作进行系统梳理，既给出每篇论文的核心贡献，也指出该方向的共性、差异与值得关注的趋势。

---

## 一、跨语言/方言零资源迁移与自监督学习  

| 论文 | 任务/场景 | 方法亮点 | 数据集 | 关键实验结果 |
|------|-----------|----------|--------|--------------|
| **[1] Zero‑Resource Multi‑Dialectal Arabic NLU** | NER、POS、讽刺检测 (SRD) 在阿拉伯方言 (DA) 上的零资源迁移 | 采用 **自训练**：在仅有现代标准阿拉伯语 (MSA) 标注的情况下，用大量未标注 DA 文本进行自标注迭代 | 多个 DA 方言（埃及、沙特等）| 在 NER 上 F1 提升约 **10%**，POS 提升 **2%**，SRD 提升 **4.5%**；实现三任务新 SOTA 并开源模型。 |
| **[7] Large‑Scale Self‑ and Semi‑Supervised Learning for Speech Translation** | 语音‑文本翻译 (ST) | 结合 **wav2vec 2.0** 预训练、**单轮自训练** 与 **语言模型解码**（使用 CommonCrawl）| CoVoST‑2（4 语种）| BLEU 平均提升 **2.6**，且仅使用 ST 语料，无额外平行数据。 |
| **[30] Sparse Attention with Linear Units** (ReLA) | 神经机器翻译的稀疏注意力 | 将 **softmax** 替换为 **ReLU**，配合层归一化或门控，实现天然稀疏；训练/解码速度与原始 Transformer 相当 | 5 个机器翻译任务（WMT‑14 En‑De 等）| 翻译质量媲美多种稀疏‑softmax 基线，稀疏率高、部分 heads 自动“关闭”。 |
| **[33] UDALM: Unsupervised Domain Adaptation through Language Modeling** | 文本分类（Amazon Review）跨域适配 | **混合损失**：分类 + MLM；使用目标域未标注文本进行自适应；以 **A‑distance** 指标分析域距离 | 12 对 Amazon 评测域 | 准确率 **91.74%**，比前 SOTA 提升 **1.11%**，并提供基于混合损失的早停准则。 |
| **[19] Domain Adaptation and Multi‑Domain Adaptation for NMT: A Survey** | NMT 领域适配综述 | 系统划分为 **数据选择/生成、模型结构、参数适配、推理层** 四大类；重点讨论 **catastrophic forgetting** 与 **多域共享** 机制 | — | 为后续工作提供了方法树形图和评价基准。 |
| **[31] Predicting Discourse Trees from Transformer‑based Neural Summarizers** | 从摘要模型推断文档层次化话语结构 | 直接利用 **self‑attention** 矩阵生成 RST‑style 话语树；验证 **依存+成分** 信息在单头中被捕获 | CNN/DailyMail、XSum 等摘要数据 | 获得跨模型、跨数据集的通用话语信息，证明摘要模型隐式学到结构。 |
| **[32] Is Everything in Order? A Simple Way to Order Sentences** (Re‑BART) | 句子排序（文本重组） | 将排序任务视为 **条件文本‑to‑marker 生成**；使用 **BART** 进行 **位置标记** 预测 | 7 大公开数据集（ROCStories、SIND 等）| 在 PMR 与 Kendall‑τ 上均创 **SOTA**，并在 zero‑shot 设置保持强迁移能力。 |

**共性与趋势**  
- **自训练 + 大规模未标注数据** 成为提升零资源或跨域性能的主流手段（[1]、[7]、[33]）。  
- **稀疏/线性注意力**（[30]）和 **混合目标**（[33]）展示了在保持或提升性能的同时显著降低计算成本的可能。  
- **跨任务迁移**（[31]）揭示了大型生成模型内部潜在的结构化知识，提示未来可以直接利用注意力图进行二次任务（如话语结构、信息抽取）而无需额外标注。  

---

## 二、低资源 / 少标注学习与新型数据集  

| 论文 | 任务 | 创新点 | 关键数据集 | 结果概览 |
|------|------|--------|------------|----------|
| **[3] Learning How to Ask: Querying LMs with Mixtures of Soft Prompts** | Prompt‑based 知识抽取 | **软提示**（连续向量）通过梯度下降学习；使用 **混合提示** 并自动加权 | 多个英文 PLM（GPT‑2、BERT）与知识抽取任务 | 相比手工 Prompt，F1 提升 **30‑60%**；随机初始化几乎等同于手工初始化。 |
| **[4] Masked Language Modeling and the Distributional Hypothesis** | MLM 预训练理论 | 将输入句子 **随机词序** 仍能学习有效表示；验证 **高阶共现统计** 为成功关键 | 人工构造的乱序语料 + 传统下游任务（GLUE 等） | 在多数下游任务仍保持高精度，且语法探针显示仍有表面语法能力，暗示评测工具不足。 |
| **[6] NAREOR: The Narrative Reordering Problem** | 故事顺序重写 | 首次正式定义 **Narrative Reordering** 任务并提供 **NAREORC** 数据集（基于 ROCStories 的非线性重排）| NAREORC | BART/T5 能产生可接受的重排文本，但仍显著低于人工重写，说明任务难度高。 |
| **[11] WARM: A Weakly (+Semi) Supervised Model for Solving Math Word Problems** | 解数学文字题 | 只使用 **最终答案** 进行弱监督；通过 **答案 → 方程** 生成再训练监督模型；新增 **英‑Hindi** 两语料 10k 条 | Math23K、AllArith、英/印地语新数据集 | 在 Math23K 上比最强弱监督基线提升 **4.5%**；在 AllArith 上提升 **32%**；半监督进一步提升。 |
| **[12] Natural‑Language Multi‑Agent Simulations of Argumentative Opinion Dynamics** | 论证动力学仿真 | 使用 **LLM** 生成的 **人工代理（ADAs）**，具备最小信念模型 & 生成新论点的能力；对比被动 vs 主动生成的极化效果 | 自定义英语争论对话 | 发现 **主动生成** 的论点显著改变极化趋势，验证“论点的产生”在集体讨论中的核心作用。 |
| **[13] Ask what's missing and what's useful: Improving Clarification Question Generation using Global Knowledge** | 澄清问题生成 | 通过 **全局‑局部视图差异** 识别缺失信息；学习 “有用 vs 无用” 过滤器再生成提问 | 多任务澄清问数据（OpenDialKG）| 在自动指标和人类评估上均显著超越基线。 |
| **[14] Enhancing Word‑Level Semantic Representation via Dependency Structure for Expressive TTS** | 表情化 TTS | 将 **BERT** 嵌入经 **依存结构** 重构，使用 **关系门控图网络（RGGN）** 传递语义 | 中文/英文 TTS 数据（AISHELL‑3、LJSpeech）| 合成音质和表达力提升，表明语义依存信息对 TTS 重要。 |
| **[16] I Wish I Would Have Loved This One, But I Didn't – A Multilingual Dataset for Counterfactual Detection in Product Reviews** | 反事实句检测 | 首个 **多语言（英、德、日）** 电子商务评论数据集；提供专业标注，兼容已有英文数据；对比机器翻译生成的跨语言样本表现差 | Amazon Review 3 语种 | 基于 BERT/大模型的检测在 3 语种均保持鲁棒；机器翻译方式表现不佳，强调语言特异性。 |
| **[24] TSDAE: Using Transformer‑based Sequential Denoising Auto‑Encoder for Unsupervised Sentence Embedding Learning** | 无监督句向学习 | 基于 **Transformer** 的 **Seq‑Denoising AE**，在噪声恢复任务中学习句向；在四个异构领域数据集上均超前 6.4 分 | 多领域 STS/QA 数据 | 获得 **93.1%** 的监督上限性能，验证 **自监督** 可极大缩小监督差距。 |
| **[25] UPB at SemEval‑2021 Task 1: Combining Deep Learning and Hand‑Crafted Features for Lexical Complexity Prediction** | 词汇复杂度预测 | 融合 **Transformer**、**预训练词向量**、**GCN**、**Capsule 网络** 与 **手工特征**；多子任务统一优化 | SemEval‑2021 Lexical Complexity 数据 | MAE < 0.07，Pearson > 0.73，逼近最高分，仅差 5‑6% 的排名差距。 |
| **[27] Detecting Cross‑Geographic Biases in Toxicity Modeling on Social Media** | 毒性检测偏见 | 弱监督 **跨地域词汇偏差检测** 方法；在公开毒性模型上发现 **地理‑语言** 误差簇；人工验证其与人类感知一致 | 多语言社交媒体评论 | 揭露数据泄露（如时间信息）导致的假正例；提供纠偏基线。 |
| **[28] IGA : An Intent‑Guided Authoring Assistant** | 写作辅助 | 通过 **意图标签**（描述、对比、改写等）让用户在文本中插入控制指令；在标注的 **意图‑文本对** 上微调大模型 | 自建意图标注数据（约 30k 对）| 自动与人工评估均表明 IGA 在创意写作任务上优于普通改写系统。 |
| **[29] Translating synthetic natural language to database queries: a polyglot deep learning framework** | NL‑to‑SQL/GraphQL 通用框架 | **Polyglotter**：不依赖手工标注，使用 **自监督语义匹配** + **元学习** 适配多种 DB 引擎（SQL、Cypher）| 合成和真实数据库（IMDb、MusicBrainz）| 在多语言、多查询类型下均表现优于传统 Seq2Seq 基线，展示“零标注”跨库迁移的可行性。 |
| **[34] Modeling Human Mental States with an Entity‑based Narrative Graph** | 叙事人物心理状态建模 | 构建 **Entity‑based Narrative Graph (ENG)** 捕获人物‑事件‑情感交互；使用 **任务自适应预训练** 与 **符号推理** | 角色心理状态数据（ELI5‑Story）| 在人物状态预测与欲望实现任务上均显著提升，证明实体‑图结构对叙事理解的价值。 |
| **[35] TWEAC: Transformer with Extendable QA Agent Classifiers** | 多 QA 代理选择 | **元‑QA 系统**：在 Transformer 上训练 **可扩展的代理分类器**，支持 **>100** 专业 QA 代理；提供 **监督/无监督** 两种选择器 | 100+ 专业 QA 代理的 1k 示例数据集 | 选取准确率 **94%**，证明单模型可高效管理大量子系统。 |
| **[36] SummScreen: A Dataset for Abstractive Screenplay Summarization** | 剧本摘要 | 首个 **
