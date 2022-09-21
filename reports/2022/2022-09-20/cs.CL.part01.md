# 2022-09-20 · cs.CL · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑09‑20 cs.CL 研究动态报告**  
（共 23 篇论文，覆盖 Prompt、序列标注、机器翻译、多模态学习、医学信息抽取、低资源语言、对话生成、知识增强问答与主题模型等多条前沿方向）

---

## 一、热点方向概览

| 方向 | 关键技术/模型 | 代表论文（编号） | 主要应用场景 |
|------|--------------|------------------|--------------|
| **1. 自动 Prompt 与少样本学习** | 自动标签序列生成、手工模板优化、知识化 Verbalizer | 1、7、12（间接关联） | 序列‑to‑sequence 语言模型少样本任务、简历信息抽取、科学问答 |
| **2. 序列标注 & 结构化输出（含众包）** | 弱消歧、标签序列建模、上下文增强网络 | 2、3、4 | 词性/实体/引用抽取、复杂引用结构 |
| **3. 多模态对比学习 & 跨模态推理** | 非语言监督、三模注意力、因果分析、CoT 生成 | 5、8、17、12 | 句子嵌入、情感识别、对话生成、科学 QA |
| **4. 大规模机器翻译 & 评估效率** | 多语言双向/多向训练、超大 Transformer、轻量化评估指标 | 6、13 | 通用机器翻译、MT 评价速度/质量权衡 |
| **5. 医学/临床信息抽取与摘要** | 域通用掩码、动态预训练、细粒度抽取单元 | 9、22 | 症状事件抽取、出院摘要生成 |
| **6. 低资源语言 & 方言** | 形态学依存、方言社区构建、语言多样性分析 | 14、16、18 | 韩语依存、意大利方言保护、跨语言标签变体 |
| **7. 对话/客服生成与规划** | 多源多方面注意、因果中介、目标导向规划 | 10、8、15 | 电商负面评论回复、逻辑且相关的对话、目标导向对话计划 |
| **8. 知识增强问答 & 主题模型** | 动态相关图网络、贝叶斯层次主题、知识驱动图神经网络 | 21、23 | 常识问答、层次化主题发现 |
| **9. 语言行为与社交网络分析** | 文本挖掘 + 社交网络特征 | 11 | 创新者在企业内部论坛的语言与行为特征 |
| **10. 数据生成与意图槽位标注** | 大规模指令微调、Seq2Seq 数据合成 | 20 | 低资源意图分类和槽位标注的合成数据生成 |
| **11. 社交媒体主题分类** | 大规模推文标注数据集、基准评测 | 19 | 推文主题划分任务与基准数据 |

下面对每一热点方向进行深入阐述，并在每个子方向中逐篇说明核心贡献、方法细节、实验设置与结果亮点。

---

## 二、详细论文解读

### 1️⃣ 自动 Prompt 与少样本学习

| 编号 | 题目 | 方法核心 | 任务/数据 | 实验亮点 |
|------|------|----------|-----------|----------|
| **1** | *Automatic Label Sequence Generation for Prompting Sequence‑to‑sequence Models* | **AutoSeq**：① 采用自然语言 Prompt 在 Seq2Seq 模型上；② 引入 **label sequences**（可变长短语）取代单词标签；③ 使用 **beam search + 对比再排序** 自动产生标签序列。 | 多任务 Few‑shot 分类（文本分类、情感分析等）| 与无需手工模板的基线（软 Prompt、Adapter、单词搜索）相比显著提升；在若干任务上手工设计的模板仍被自动生成序列超越。|
| **7** | *A Few‑shot Approach to Resume Information Extraction via Prompts* | **Manual Knowledgeable Verbalizer (MKV)**：为简历文本构造专属模板和 verbalizer；对比 **Masked Language Model** 与 **Seq2Seq PLM** 的表现；针对样本不平衡设计规则化 verbalizer。| 简历结构化抽取（姓名、教育、经验等）| MKV 规则比现有自动 Prompt 方法更稳健；在样本稀缺情况下显著提升 Recall/F1，证明针对行业文本的 Prompt 设计价值。|
| **12**（间接关联）| *Learn to Explain: Multimodal Reasoning via Thought Chains for Science QA* | **CoT (Chain‑of‑Thought) 生成**：模型被训练生成讲义+解释，形成多跳推理链；利用 **ScienceQA** 大规模多模态数据集（21k 题）。| 多模态科学选择题 | 引入 CoT 后 GPT‑3 few‑shot 提升 1.2%，Fine‑tuned UnifiedQA 提升 3.99%；在提供解释作为输入时，GPT‑3 提升近 19%，展示解释对少样本学习的强大帮助。|

**共性**：三篇工作均围绕 **Prompt/模板的自动化或知识化**，目标是降低人工设计成本并提升少样本表现。  
**差异**：  
- 1 侧重 **Seq2Seq 大模型的自由生成空间**，提出可变长标签序列并使用对比再排序。  
- 7 专注 **行业文本（简历）**，提出 **MKV 规则化 verbalizer**，重在解决类别不平衡。  
- 12 更偏向 **解释式推理（CoT）**，把**多模态**信息与解释链结合，展示了“解释+少样本”双重效应。

**趋势**：Prompt 技术正从 **单标签词** 向 **长序列、行业化 verbalizer、解释链** 扩展；同时，自动化生成（beam search + contrastive re‑ranking）已成为主流手段。

---

### 2️⃣ 序列标注 & 结构化输出（含众包）

| 编号 | 题目 | 方法核心 | 任务/数据 | 实验亮点 |
|------|------|----------|-----------|----------|
| **2** | *Weak Disambiguation for Partial Structured Output Learning* | **WD‑PSL**：① 将 **piecewise large‑margin** 形式推广至部分结构化学习；② 为每个候选标签分配 **置信度**（weak disambiguation），抑制错误标注的负面影响；③ 引入 **2n‑slack cutting‑plane** 优化算法。| 序列标注（NER、POS 等）| 在多种 NLP 序列标注任务上显著提升，验证了 confidence‑based 软标注的有效性。|
| **3** | *Modeling sequential annotations for sequence labeling with crowds* | **SA‑SLC**：① 条件概率模型联合建模 **序列数据 + 注释者专业度**；② 类别分布估计标注者在 **局部/全局依赖** 捕获上的可靠性；③ **VLSE**（Valid Label Sequence Inference） 用于高效求解可能的真实标签序列，显著削减候选空间。| 众包标注的序列标注（NER、分块等）| VLSE 在保持标签质量的同时显著加速推断；实验展示在真实众包数据上优于传统多数投票或独立标注器模型。|
| **4** | *CofeNet: Context and Former-Label Enhanced Net for Complicated Quotation Extraction* | **CofeNet**：利用 **上下文 + 前标签** 信息增强网络，对 **源、触发词、内容** 三要素的可变长、嵌套结构进行统一抽取。| 引文抽取（PolNeAR、Riqua、PoliticsZH）| 在两公开数据集和一企业内部数据上均取得 **SOTA**，尤其在结构复杂的引用上提升显著。|

**共性**：三篇均针对 **结构化输出的歧义或复杂性** 提出 **增强信息（置信度、上下文、前标签）** 以提升标注质量。  
**差异**：  
- 2 关注 **部分标注**（只给出部分结构），通过 **large margin** 与 **confidence** 完成软消歧。  
- 3 侧重 **众包场景**，引入标注者专业度建模，并提供 **VLSE** 推断方法。  
- 4 重点是 **复杂引用抽取**，通过 **前标签** 机制捕获跨句子/跨段落的长距离依赖。

**趋势**：从 **硬标签** 向 **软标签/置信度** 迁移，模型设计更倾向于 **利用额外的结构或标注者信息** 来缓解标注噪声或复杂结构的挑战。

---

### 3️⃣ 多模态对比学习 & 跨模态推理

| 编号 | 题目 | 方法核心 | 任务/数据 | 实验亮点 |
|------|------|----------|-----------|----------|
| **5** | *Non‑Linguistic Supervision for Contrastive Learning of Sentence Embeddings* | **多模态多任务对比学习**：在文本对比损失之外，引入 **非语言模态（图像/音频）** 的对比损失；使用 **未配对** 的非语言数据，实现语言无关的预训练。| 7 个语义相似度基准 | 加入视觉/音频对比后，句子嵌入质量整体提升，验证了跨模态聚类任务对语言模型的正向迁移。|
| **8** | *Incorporating Causal Analysis into Diversified and Logical Response Generation* | **因果中介识别 + TGG‑CVAE**：① 通过 **因果分析** 发现生成偏差的 “confounder”；② 预测 **mediators** 并在 **auto‑regressive** 过程中注入；③ 用 **动态主题图（TGG）** 引导 CVAE，扩展语义空间并降低偏差。| 对话生成（多样性 & 逻辑）| 在自动指标和人工评价上均超过 SOTA，生成的回复更贴合上下文且更具信息量。|
| **17** | *An Efficient End‑to‑End Transformer with Progressive Tri‑modal Attention for Multi‑modal Emotion Recognition* | **ME2ET**：① **Progressive Tri‑modal Attention**（两轮注意力）在低层捕获 **文本‑声‑视** 交互并削减 token 长度；② 高层 **Tri‑modal Fusion Layer** 明确聚合三模特征。| 情感识别（CMU‑MOSEI、IEMOCAP）| 在保持或提升 SOTA 性能的同时，大幅降低计算/显存（≈ 40% 计算，≈ 30% 参数），并提供注意力可解释性分析。|
| **12**（同上）| *Learn to Explain: Multimodal Reasoning via Thought Chains for Science QA* | 通过 **CoT** 生成 **lecture + explanation**，实现跨模态（文本+图像）推理。| ScienceQA 多模态选择题 | CoT 能显著提升少样本与全数据训练表现，且解释能够帮助模型以更少数据达到同等水平。|

**共性**：四篇工作均围绕 **对比学习/因果分析/注意力机制** 在 **多模态** 环境下提升语义表征或生成质量，强调 **利用未配对、未标注的外部模态** 来增强语言模型的泛化与鲁棒性。  
**差异**：  
- 5 侧重 **Sentence Embedding**，在预训练阶段加入图像/音频对比，强调 **语言无关性**。  
- 8、12 关注 **生成任务**，分别通过 **因果中介** 与 **Chain‑of‑Thought** 注入外部信息，提高 **相关性与逻辑性**。  
- 17 重点是 **情感识别**，提出 **低层高效三模注意力**，兼顾 **效率与解释性**。

**趋势**：跨模态对比学习正从 **单一模态的自监督** 向 **多任务、多模态联合聚类** 迁移；同时，**因果/解释/CoT** 成为提升生成逻辑性和可解释性的关键手段。

---

### 4️⃣ 大规模机器翻译 & 评估效率

| 编号 | 题目 | 方法核心 | 数据/语言对 | 关键结果 |
|------|------|----------|------------|----------|
| **6** | *Vega‑MT: The JD Explore Academy Translation System for WMT22* | **多向双向** 训练：将所有参赛语言对统一为 **multidirectional** 模型；模型规模扩展至 **≈4.7B 参数**（Transformer‑Big 版）；使用 **cycle translation**、**bidirectional self‑training**、**generalization tuning**。| 7 语言对（Zh‑En, De‑En, Cs‑En, Ru‑En, Ja‑En 等）| 在 **sacreBLEU** 与 **COMET** 两大官方指标上多项 **第一/第二**；证实 **超大模型 + 多向知识共享** 在高资源 MT 中仍有显著提升空间。|
| **13** | *EffEval: A Comprehensive Evaluation of Efficiency for MT Evaluation Metrics* | 替换 **Transformer** 为 **TinyBERT**、**Linear/Quadratic WMD** 近似等轻量化技术；评估 **6 种参考/无参考指标** 在 **3** 个 MT 数据集上的 **计算速度、内存占用** 与 **质量**；探讨 **COMET** 通过 **Adapter** 加速训练。| MT 评价（BLEU、COMET、Reference‑Free 等）| **TinyBERT** 在质量‑效率间取得最佳平衡；CPU 加速幅度显著大于 GPU；**Adapter** 不仅加速训练，还在部分情况下提升指标质量。|

**共性**：两篇都围绕 **规模放大 vs. 资源消耗** 的平衡展开——一侧是 **超大翻译模型**（Vega‑MT），另一侧是 **轻量评价指标**（EffEval）。  
**差异**：  
- Vega‑MT 强调 **模型规模、语言共享与自训练**，目标是 **提升翻译质量**；  
- EffEval 则关注 **评估环节的效率**，提供 **轻量化模型与近似算法** 的系统评测，帮助部署成本敏感的 NLG 系统。

**趋势**：在 **大模型** 成为常态的同时，**效率评估** 与 **轻量化部署** 成为不可或缺的配套技术；对评估指标的系统化效率研究仍属新兴而重要的方向。

---

### 5️⃣ 医学/临床信息抽取与摘要

| 编号 | 题目 | 方法核心 | 任务/数据 | 关键发现 |
|------|------|----------|-----------|----------|
| **9** | *Generalizing through Forgetting — Domain Generalization for Symptom Event Extraction in Clinical Notes* | **动态掩码**：在源域中 **mask 高频症状词**，迫使模型学习更
