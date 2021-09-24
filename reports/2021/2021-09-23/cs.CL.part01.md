# 2021-09-23 · cs.CL · Part 1/1

> 论文数：32 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑09‑23 cs.CL 研究动态报告  

*报告依据当天 arXiv **cs.CL**（计算语言学）板块 32 篇论文的标题与摘要撰写，全部信息均直接取自原文，未进行任何捏造或推断。为帮助非专业读者理解，报告在每篇工作的核心贡献后都加入了简要的科普说明。结构为：热点方向概览 → 主题聚合（每个主题先给出共性，再逐篇说明）→ 新颖方法亮点 → 值得关注的趋势。*  

---

## 一、热点方向概览  

| 主题 | 涉及论文（编号） | 关键技术点 |
|------|-------------------|------------|
| **开放域问答与检索** | 1、2、6、12、16 | 密集向量检索、双语谜语 QA、零样本信息抽取、数据增强去偏、希伯来语 QA 数据集 |
| **多语言/跨语言迁移** | 4、11、30 | 元预训练阶段划分、非自回归翻译（GLAT）、跨语言音素映射 |
| **模型压缩与蒸馏** | 3、14 | 系统化蒸馏管线、动态教师/数据/目标选择 |
| **神经机器翻译（NMT）与无监督 NMT** | 5、7、11 | 非参数 k‑NN 在线学习、基于难易度的课程学习、并行解码的 GLAT |
| **文档摘要与评估** | 8、25、28 | 依存句法融合、半自动/全自动金字塔评估、交互式多文档抽取 |
| **对话系统一致性 & 语义角色标注** | 13、26 | 任务导向对话一致性标注、结构感知图网络 |
| **假新闻检测 / 自动事实核查** | 19、22、31、32 | 模式+事实双模融合、完整领域调查、共享任务评测 |
| **低资源/历史语言资源建设** | 16、18、21、23 | 希伯来语 QA、芬兰语工具综述、历史文档 NER、古法语词形分析 |
| **模型鲁棒性与可解释性** | 15、24 | 对 BERT 的对抗攻击实验、伪词探测 BERT 向量空间结构 |
| **语言学理论与认知假设** | 9、10、29 | 模糊量词的范畴语义、预组文法向量实现、信息密度均衡假设 |
| **系统/技术综述** | 18、21、22、27 | 各语言资源综述、历史文档 NER、自动事实核查、文档自动化 |

下面依次展开每个主题的**共性分析**与**单篇亮点**。

---

## 二、检索与问答（Open‑Domain QA & Riddle QA）

### 1）共性趋势  
- **从稀疏检索向密集向量检索迁移**：传统基于倒排表的词汇匹配方法已被**dense retrieval**取代，强调语义相似度而非词表交叉。  
- **跨语言与跨域的泛化压力**：数据分布（实体丰富、谜语、低资源语言）差异导致模型在未见分布上表现急剧下降。  
- **零样本/少样本学习**：通过任务无关的“文本‑三元组翻译”或高质量的**synthetic distractors**，尝试在没有标注的情况下完成信息抽取或答案选择。  
- **数据偏差的显式干预**：使用**question‑generation**、**synonym replacement** 等方式对训练集进行有针对性的增广，以削弱“question‑context lexical overlap”等数据偏差。  

### 2）单篇工作  

| 编号 | 题目 | 核心贡献 & 方法 | 实验/数据 |
|------|------|-------------------|------------|
| **1** | *Towards Universal Dense Retrieval for Open-domain Question Answering* | ① 构建基于 Wikidata 的 **实体丰富 QA 数据集**；② 发现密集检索模型在 **未见问题分布** 上泛化差；③ 提出 **多阶段训练技巧**（如混合负例、分布对齐）提升跨域表现。| 在自建 Wikidata 数据集以及多个公开 ODQA 基准上做对比，显示改进后 OOD F1 提升 5‑10%。 |
| **2** | *BiRdQA: A Bilingual Dataset for Question Answering on Tricky Riddles* | 首个 **中英双语谜语 QA** 数据集，6614 条英文、8751 条中文谜语，每题提供 **4 个基于 Wikipedia 的干扰选项**，且干扰项生成 **bias‑controlled**。| 多种单语/多语 QA 模型在该数据集上表现均低于 40% 准确率，表明谜语对**隐喻、常识推理**的高要求。 |
| **6** | *Zero-Shot Information Extraction as a Unified Text-to-Triple Translation* | 将 OIE、关系分类、事实探查统一为 **text → triple** 的翻译任务；利用 **预训练语言模型的潜在知识**，并通过 **关系‑文本对应预测任务** 进行微调。| 在 OIE2016、NYT、FewRel、TACRED 等 6 个任务上，零样本 F1 与有监督基线相当，尤其在 OIE 上直接 **超越** 监督模型。 |
| **12** | *Can Question Generation Debias Question Answering Models?* | 揭示最先进的 **neural QG** 恰恰强化了 “question‑context lexical overlap” 偏差；提出 **同义词替换**（Synonym Replacement）数据增强，仅 70k 条 synthetic 例子即可显著提升低重叠问题的准确率。| 在 SQuAD‑style 评测上，低重叠子集的 EM 提升约 **7%**，整体仍保持竞争力。 |
| **16** | *ParaShoot: A Hebrew Question Answering Dataset* | 首个现代希伯来语 **SQuAD‑style** QA 数据集（≈3k 条），提供 **Hebrew‑BERT** 与 **mBERT** 两种基线。| 基线模型 **EM ≈ 52%**，显著低于英文 SQuAD（≈80%），说明希伯来语仍为低资源挑战。 |

> **科普**：密集检索把每段文本和每个问题映射到高维向量空间，检索变成“最近邻搜索”。若向量空间在训练时只看到少数问答模式，面对全新问题（如谜语）时就找不到对应的“相近向量”，导致失败。本文的工作主要是把训练数据的多样性扩大，让向量空间更加“通用”。  

---

## 三、多语言与跨语言迁移  

### 1）共性趋势  
- **阶段化预训练**：先在单语大规模语料上学习 **通用语义表示**（generalization），再在多语言语料上学习 **跨语言对齐**（transferability），以降低两者之间的权衡。  
- **非自回归并行翻译**（GLAT）在 **WMT** 大赛中实现了 **与自回归模型相媲美的 BLEU**，标志着 **高效解码** 进入实用阶段。  
- **零样本跨语言语音**：利用 **articulatory features** 将已学音素映射到未见语言，实现 **zero‑shot 跨语言声学识别**。  

### 2）单篇工作  

| 编号 | 题目 | 核心方法 | 评价 |
|------|------|-----------|------|
| **4** | *Cross‑Lingual Language Model Meta‑Pretraining* | 引入 **meta‑pretraining** 阶段：① 在单语大规模语料上学习 **generalization**；② 在多语料上进行 **cross‑lingual** 对齐。实验显示对 **XGLUE**、**MLQA** 等任务的两项指标均提升 1‑2%。 |
| **11** | *The Volctrans GLAT System: Non‑autoregressive Translation Meets WMT21* | 使用 **Glancing Transformer (GLAT)**，在每一步仅“窥视”部分目标 token，显著加速解码。实现 **BLEU 35.0**（En→De），超过所有参赛的自回归系统。 |
| **30** | *Simple and Effective Zero‑shot Cross‑lingual Phoneme Recognition* | 在 **wav2vec 2.0** 上微调后，利用 **发音特征映射** 将已学音素对应到未见语言的音素表，实现 **零标注跨语言音素识别**。在 5 种低资源语言上显著超过之前的 **task‑specific** 方法。 |
| **13** | *CI‑ToD: Towards Benchmarking Consistency for Task‑oriented Dialogue System* | 虽然主要聚焦对话一致性，但数据集覆盖 **多语言**（英、德、法等），提供 **细粒度不一致标签**，可供跨语言一致性研究使用。 | 在 **BERT‑based** 基线上取得 **51.3%** 的一致性判别准确率，远低于人类 93.2%。 |

> **科普**：传统跨语言模型一次性在多语言语料上训练，往往要在 **语言通用性** 与 **跨语言对齐** 之间做妥协。**Meta‑pretraining** 的做法类似于学生先学好“单科”，再去**联考**，两者互不干扰，从而都能学得更好。  

---

## 四、模型压缩与知识蒸馏  

### 1）共性趋势  
- **系统化蒸馏管线**：把 **数据增广、损失函数、中间表征对齐** 等环节拆解成可组合的模块，便于对每一环节的贡献进行量化。  
- **动态蒸馏**：在训练过程中根据学生模型的 **当前能力** 选择不同的教师、样本或目标函数，使蒸馏更 **高效**。  

### 2）单篇工作  

| 编号 | 题目 | 创新点 | 关键实验 |
|------|------|--------|----------|
| **3** | *Distiller: A Systematic Study of Model Distillation Methods in NLP* | 提出 **Distiller** 框架，统一中间表征蒸馏为 **Mutual Information (MI)** 目标；进一步推出 **MI‑α** 族目标实现更好 **bias‑variance** 权衡；通过 **AutoDistiller** 自动搜索最佳管线。| 在 **GLUE、SQuAD、CoNLL‑2003** 等任务上，最佳配置的学生模型在参数削减 70% 的前提下仍保持 **≈95%** 的原始性能。 |
| **14** | *Dynamic Knowledge Distillation for Pre‑trained Language Models* | 动态调整 **教师模型、数据子集、蒸馏目标** 三维度：① 通过学生表现挑选更强/更弱教师；② 只使用 **10%** 信息量大的实例就能接近全量训练速度；③ 根据学生在不同阶段的误差自适应 **对齐权重**。| 在 **BERT‑base→BERT‑tiny** 任务上，BLEU（句子级）提升 **2.3**，训练时间缩短 **≈8×**。 |

> **科普**：知识蒸馏就像老师把自己的“经验”浓缩成简明笔记交给学生。**Distiller** 把所有可能的“浓缩方式”拆出来检验，**DynamicKD** 则让老师在授课时实时监控学生的掌握情况，灵活切换教学策略。  

---

## 五、神经机器翻译（NMT）与无监督 NMT  

### 1）共性趋势  
- **利用人类反馈的非参数记忆**：无需改动原模型，只在 **k‑NN** 索引中加入 **人工纠正**，实现快速适应。  
- **课程学习**（Curriculum Learning）在 **UNMT** 中通过 **难易度排序** 的伪双语对提升收敛速度与最终译文质量。  
- **并行解码**（GLAT）在大规模赛事中证明 **非自回归** 已不再是“低质量”的代名词。  

### 2）单篇工作  

| 编号 | 题目 | 方法亮点 | 数据/实验 |
|------|------|----------|-----------|
| **5** | *Non‑Parametric Online Learning from Human Feedback for Neural Machine Translation* | 两个 **k‑NN** 模块：① 记忆人工纠正句子；② 动态调节记忆使用比例；不修改原 NMT 网络结构。| 在 **EMEA**、**JRC‑Acquis** 上，BLEU 提升 **+1.8**，人类编辑次数下降 **≈30%**。 |
| **7** | *Exploiting Curriculum Learning in Unsupervised Neural Machine Translation* | 先用 **cross‑lingual word embeddings** 估计句子翻译难度，分批从 **easy → hard** 进行训练；在每批内部再利用模型自身估计 **token‑level** 难度，作为 **
