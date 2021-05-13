# 2021-05-12 · cs.CL · Part 1/1

> 论文数：36 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑05‑12 cs.CL 每日研究动态报告**  
（共 36 篇论文）

---

## 一、整体热点概览

| 热点方向 | 关键词 | 代表性趋势 |
|----------|--------|------------|
| **细粒度 NLU 挑战** | Headline Grouping、新闻聊天机器人、新闻 QA | 传统 NLU 已超越人类水平，研究者转向更细致、开放式的任务，强调数据结构化、跨轮对话与一致性检测。 |
| **常识与社会推理** | Commonsense KG、Defeasible 推理、SocialIQA、Social IQ‑A | 将外部常识图谱或显式推理机制注入大模型，以提升对社会情境、情感与因果推理的理解。 |
| **知识图谱对齐与结构化抽取** | KG Alignment、Scholarly Contribution Structuring、品牌重要性度量 | 结合概率推理、语义嵌入、语言图谱等，多模态/结构化信息抽取逐渐成熟。 |
| **多语言、低资源与跨语言迁移** | 跨语言情感检测、医学多标签分类、跨语言迁移分析 | 对跨语言预训练模型的迁移能力进行系统化评估，提出多任务、对抗训练等提升策略。 |
| **模型诊断、鲁棒性与公平性** | 性别偏见评估、诊断工具可靠性、OOD 检测、知识蒸馏 | 关注模型内部行为及其在真实环境中的风险，提出更可信的评估框架与防御手段。 |
| **语音、跨模态与信息抽取** | 端到端语音翻译、离散表示、长文档 KIE、跨模态讽刺检测 | 从“声音”到“视频”再到“布局”，跨模态学习成为提升任务表现的关键。 |
| **效率、压缩与少样本学习** | 词汇约束 NMT、Masked‑Span 预测、Few‑Shot Ensemble、MATE‑KD | 通过高效训练、知识蒸馏与集成方法，在保持性能的同时大幅降低计算成本。 |

---

## 二、细分方向与代表性工作

### 2.1 新闻理解与对话系统

| 论文 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|----------|----------|------------|
| **[1] News Headline Grouping as a Challenging NLU Task** | 首次提出 **Headline Grouping (HLG)** 任务及 **HLGD** 数据集（20 k 对 headline），人类 F1≈0.9，最优 Transformer 仅 0.75。 | 提出 **Headline Generator Swap**（无监督）模型，性能仅比最强监督模型低 3%。对高分模型进行一致性测试，发现预测不稳定。 | 二分类：两条新闻标题是否属于同一主题组。 |
| **[2] What's The Latest? A Question‑driven News Chatbot** | 构建自动新闻聊天机器人，关键在 **新闻组织 → 话题聊天室**、**自动生成问题**、**避免重复提问**的算法框架。 | 采用基于检索的主题聚类 + 问题生成模型 + 选择策略；通过可用性实验验证多轮对话可行。 | 多轮对话系统，面向真实新闻内容。 |
| **[21] Building a Question and Answer System for News Domain** | 实现基于 **SQuAD 2.0** 训练的新闻 QA 系统，比较 **Bi‑LSTM+Attention** 与 **BERT** 两种架构。 | BERT 版本显著提升（F1 ≈ 57.5），展示预训练模型在新闻阅读理解上的优势。 | Span‑based 阅读理解，新闻段落为上下文。 |

**共性与趋势**  
- 任务从单句分类向 **多轮、跨文档** 迁移，数据集更强调 **真实世界噪声** 与 **结构化组织**。  
- 无监督或弱监督手段（如 **Headline Generator Swap**）被用于降低标注成本。  
- 对话系统开始引入 **提问生成** 与 **多轮一致性** 检测，提升用户交互体验。

---

### 2.2 常识推理与社会情境理解

| 论文 | 核心贡献 | 方法亮点 | 任务 |
|------|----------|----------|------|
| **[3] Could you give me a hint? Generating inference graphs for defeasible reasoning** | 自动生成 **defeasible inference graphs**，利用与其推理相似的 NLP 任务进行迁移学习。 | 生成 230 k 条影响图；人类使用图后在推理任务上提升 20%。 | 生成可供人类参考的推理图谱。 |
| **[5] Incorporating Commonsense Knowledge Graph in Pretrained Models for Social Commonsense Tasks** | 提出 **隐式** 与 **显式** 两种方式将 **ConceptNet** 注入预训练模型，以提升 **SocialIQA** 表现。 | 在少量数据和全数据两种场景下均取得显著提升。 | 社会常识问答。 |
| **[30] Go Beyond Plain Fine‑tuning: Improving Pretrained Models for Social Commonsense** | 在 **Social IQA** 上基于 **RoBERTa / GPT‑2** 进行结构改进、外部常识语料融合等，取得排行榜前列。 | 多种架构变体与外部常识语料的系统性对比。 | 社会与情感常识推理。 |
| **[7] Probabilistic modeling of rational communication with conditionals** | 通过 **贝叶斯** 框架建模指示性条件句的语用推理，解释 **epistemic inference**、**conditional perfection** 等现象。 | 将听者的先验与因果结构统一在概率更新中；解释了 Douven (2012) 的三大悖论。 | 条件句的语用解释模型。 |
| **[22] Conversational Negation using Worldly Context in Compositional Distributional Semantics** | 引入 **worldly context**（先验知识）来修正逻辑否定，使生成的否定词更符合人类认知。 | 使用 **矩阵逆** 作为新的逻辑否定算子，结合 **密度矩阵** 捕获渐进蕴含；在人类评估上 Pearson = 0.635。 | 语义层面的否定建模。 |

**共性与趋势**  
- **外部知识**（概念图谱、推理图）正被系统性地 **嵌入** 进大模型，提升 **因果、社会与情感** 推理能力。  
- 研究开始关注 **可解释性**（如生成推理图）以及 **人机协同**（人类使用生成图提升表现）。  
- **概率/贝叶斯模型** 重新受到关注，用于解释语言的 **语用推理**，补足纯深度学习的解释空缺。

---

### 2.3 知识图谱、结构化抽取与品牌/气候知识平台

| 论文 | 核心贡献 | 方法亮点 | 任务/应用 |
|------|----------|----------|------------|
| **[13] Unsupervised Knowledge Graph Alignment by Probabilistic Reasoning and Semantic Embedding** | 提出 **PRASE** 框架：在 **PARIS**（概率推理）与 **语义嵌入** 之间交替迭代，兼顾逻辑一致性与结构相似性。 | 可与任意嵌入模型配合，实验显示 **SOTA** 对齐性能。 | 跨 KG 实体、关系对齐。 |
| **[4] UIUC_BioNLP at SemEval‑2021 Task 11** | 多阶段 **BERT‑CRF**、**BERT‑classifier** + 规则管道，实现对 NLP 论文贡献的 **句子‑短语‑三元组** 结构化。 | 在 Phase 2 取得 **第一**；提供代码与错误分析。 | 学术贡献抽取。 |
| **[24] The Semantic Brand Score** | 定义 **SBS**：基于 **社交网络** 与 **语义网络** 的品牌重要性度量，包含 **prevalence、diversity、connectivity** 三维。 | 可跨语言、跨产品使用；示例显示对 **股价预测** 有潜在价值。 | 品牌/词汇重要性测量。 |
| **[17] NLP for Climate Policy** | 综述四种 **NLP** 手段（主题自动抽取、情感分析、信念检测、气候知识图）在 **气候政策平台** 中的应用蓝图。 | 提出构建 **Climate Knowledge Graph** 的路线图，强调 **跨来源（议会、社交媒体）** 融合。 | 气候政策研究的知识平台。 |
| **[26] Kleister: Key Information Extraction Datasets Involving Long Documents with Complex Layouts** | 发布 **Kleister NDA** 与 **Kleister Charity** 两大长文档 KIE 数据集，包含 **文本+布局** 特征；提供 **BERT、LayoutLM、LAMBERT** 等基线。 | 最佳模型在 NDA 上 F1 = 81.77，在 Charity 上 F1 = 83.57，仍有提升空间。 | 长文档信息抽取（合同、财报）。 |
| **[27] Playing Codenames with Language Graphs and Word Embeddings** | 设计 **BabelNet‑WSF** 框架，利用 **BabelNet**、**word2vec、GloVe、fastText、BERT** 生成 Codenames 线索，提出 **DETECT** 权重提升效能。 | 在人工评测中实现 **精度 @2** 提升至 102.8%。 | 词游戏线索生成，检验常识关联。 |
| **[28] Black or White but never neutral: How readers perceive identity from yellow or skin‑toned emoji** | 通过控制实验发现 **emoji 皮肤色** 能够传递作者身份信息，与文字信息互补。 | 黄皮肤 emoji 被默认感知为 **White**，白人受试者感知更强。 | 社会语言学 → 设计更具包容性的 UI。 |

**共性与趋势**  
- **跨模态结构化**（文本+布局、图谱+语言）正成为信息抽取的主流方向。  
- **概率推理** 与 **深度嵌入** 的组合（如 **PRASE**）在 **KG 对齐** 上展示了新路径。  
- 行业应用（品牌评估、气候政策、法律合同）驱动了 **大规模公开数据集** 的建设（Kleister、Climate KG 等），为后续模型提供了实验平台。

---

### 2.4 多语言、低资源与跨语言迁移

| 论文 | 核心贡献 | 方法亮点 | 目标语言/任务 |
|------|----------|----------|----------------|
| **[15] Priberam Labs at the NTCIR‑15 SHINRA2020‑ML** | 使用 **Multilingual BERT** 对 **Wikipedia** 实体进行 **268** 类层级分类，探索 **zero‑shot** 语言的表现。 | 对比 **线性层**、**GRU**、层级信息融入；实现跨语言稳健。 | 多语言实体分类。 |
| **[16] Priberam at MESINESP Multi‑label Classification of Medical Texts** | 结合 **SVM、Priberam Search、BERT** 四模型，构建 **SVM‑rank** 集成，实现 **极端多标签**（几千类）医学文献分类。 | Ensemble 在 **MESINESP** 任务中居 **第2**（第6名整体），证明组合策略的有效性。 | 医学文献多标签分类。 |
| **[34] Multilingual Offensive Language Identification for Low‑resource Languages** | 将 **英文数据** 通过 **跨语言上下文嵌入** 与 **迁移学习** 投射到 **阿拉伯语、孟加拉语、丹麦语、希腊语、印地语、西班牙语、土耳其语**，在多个共享任务中取得 **0.75‑0.87** 的宏 F1。 | 验证 **跨语言预训练** 的鲁棒性；在资源匮乏语言上仍能竞争。 | 攻击性语言检测。 |
| **[33] Spelling Correction with Denoising Transformer** | 提出 **人类错误模式模拟** 的人工 typo 生成器，训练 **Transformer** 纠错模型；实现 **无标注** 情况下对 **阿拉伯、希腊、俄、Setswana** 四种低资源语言的拼写纠错。 | 对比常规噪声注入，显著提升纠错准确率；已在 **HubSpot** 产品中上线。 | 拼写纠错（短词/查询）。 |
| **[32] Analysing The Impact Of Linguistic Features On Cross‑Lingual Transfer** | 对近 **30** 种语言的 **mBERT** 迁移效果进行系统分析，发现 **句法特征**（而非整体相似度）预测迁移性能提升 2‑4 倍。 | 任务依赖性强：同一目标语言不同任务的最佳源语言各异。 | 跨语言迁移指导。 |
| **[10] !Qué maravilla! Multimodal Sarcasm Detection in Spanish** | 构建首个 **西班牙语** 多模态讽刺数据集（文本+音频+视频），提供 **文本、文本+音频、文本+音频+视频** 三种基线；全模态组合 F1 达 **93.1%**。 | 数据覆盖 **拉美** 与 **伊比利亚** 两大方言；展示多模态提升。 | 多模态讽刺检测。 |
| **[11] Supporting Land Reuse of Former Open Pit Mining Sites using Text Classification and Active Learning** | 结合 **OCR → 文本分类 → 主动学习 → GIS 可视化**，从大量 **矿山报告** 中抽取 9 类信息
