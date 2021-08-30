# 2021-08-29 · cs.CL · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑08‑29 cs.CL（计算语言学）当日研究动态报告  

## 一、总体概览  
本日共收录 **19 篇** 论文，围绕以下几大热点展开：

| 热点方向 | 论文数量 | 主要任务/应用 |
|----------|----------|----------------|
| **低资源与少样本学习** | 4 | 事件抽取（DEGREE、FSEC），跨度微调（Span Fine‑tuning），零样本视频定位 |
| **OOD 与鲁棒性** | 4 | OOD 检测（kFolden、NoiER、k‑Fold Ensemble、噪声熵正则化），对抗防御（Adversarial Word Substitution） |
| **可解释/解释性** | 2 | 宣传手法可解释检测（Propaganda Detection），说明‑先‑预测 vs 预测‑先‑说明 |
| **图神经网络在文本任务中的应用** | 3 | 强调选择、抽取式摘要、多模态化化学实体识别 |
| **模型压缩与 NAS** | 1 | 通过干扰减轻提升 BERT NAS 效率（MAGIC‑T / MAGIC‑A） |
| **工具与平台** | 2 | 总结工具 SummerTime，情感主题句标注 |
| **多语言/方言 ASR** | 1 | 阿拉伯‑英代码切换语音识别 |
| **教育与测验生成** | 1 | 答案候选生成 |
| **其他细分语法/标注工作** | 1 | Mischievous Nominal Constructions（UD） |

> **趋势提示**  
1. **生成式框架成为低资源任务的主要突破口**（DEGREE、Zero‑shot NLVL、Span Fine‑tuning），通过“把任务映射为生成”来充分挖掘大模型的语言能力。  
2. **OOD 与对抗鲁棒性继续交叉融合**——kFolden 用“训练时模拟 OOD”做数据增强，NoiER 通过噪声熵正则直接从分布 Collapse 出发，显示出在不依赖外部数据的情况下提升可靠性的思路日益成熟。  
3. **图结构建模在细粒度文本任务中获得突破**，尤其是把句法树、词相似图或多模态图引入到 **强调选择**、**抽取式摘要** 与 **化学实体类型** 中，说明结构信息仍是提升表现的关键。  
4. **解释性与可解释性的需求上升**，从宣传手法可解释检测到对 “解释‑先‑预测” 与 “预测‑先‑解释” 的系统性比较，凸显模型可解释性已经从“可视化”向“任务层面解释”迁移。  

下面按主题分别展开，先概括共性，再逐篇细述每篇论文的核心贡献、方法细节、实验设置及值得关注的创新点。

---

## 二、低资源 / 少样本学习  

### 2.1 共性概括  
- **生成式思路**：将传统的判别式任务（事件抽取、跨度标注）转化为**条件生成**或**序列到序列**任务，利用大规模预训练模型的生成能力在少量标注数据上快速适应。  
- **提示（Prompt）或伪标签**：通过精心设计的模板或提示为模型提供 **语义指引**，实现对隐藏信息的弱监督利用。  
- **端到端联合学习**：触发词（triggers）与论元（arguments）同训练，提升知识共享与依赖捕获。

### 2.2 代表性论文  

| # | 论文 | 任务 | 创新点 | 数据/实验 |
|---|------|------|--------|-----------|
| 1 | **DEGREE: A Data‑Efficient Generation‑Based Event Extraction Model** | 端到端事件抽取（低资源） | ① 将抽取任务改写为**条件生成**，模型输出符合预设模板的自然语言句子；② **手工 Prompt** 为模型提供事件描述信息，实现弱监督；③ **端到端 joint learning** 让触发词与论元共享语义空间。 | 在少量标注数据上（具体数据集未列明）显著超过基线；对比实验表明 Prompt、弱监督和 joint training 三者的累加效果。 |
| 9 | **Behind the Scenes: An Exploration of Trigger Biases Problem in Few‑Shot Event Classification** | Few‑Shot 事件分类 | 揭示 **Trigger Bias**（触发词与事件类同质性）导致的 **上下文旁路** 问题；提出 **Trigger‑Uniform Sampling (TUS)** 与 **COnfusion Sampling (COS)** 两种元任务采样方式；用 **对抗训练 + 触发词重构** 缓解偏差。 | 在 Few‑Shot 设定下，改进模型在新事件上的泛化能力；实验显示对抗 & 重构提升 +5% 左右的准确率。 |
| 10 | **Span Fine‑tuning for Pre‑trained Language Models** | Span‑level 表征微调（适配下游任务） | **在微调阶段动态决定 Span 划分**（通过预采样的词典），并通过 **层次 CNN** 融合 Span 信息到 PLM 表征中；相比固定 Pre‑training 时的 Span，引入 **任务感知的弹性**。 | 在 GLUE 基准上提升显著（具体增幅未给出），同时保持与原 PLM 相同的计算成本。 |
| 17 | **Zero‑shot Natural Language Video Localization** | 零样本自然语言视频定位 | 完全 **无配对标注**：利用随机文本、未标记视频和目标检测器生成 **伪监督的时间区间‑句子对**；训练一个简易 NLVL 模型。 | 在 Charades‑STA 与 ActivityNet‑Captions 上跑出 **超过弱监督基线**，且与使用更强监督的模型相竞争。 |

> **技术解读**  
- **Prompt‑Driven Generation**：DEGREE 通过让模型“把事件说成一句话”，把抽取过程隐藏在语言生成中，从而在少数据情况下仍能靠语言模型的丰富先验完成抽取。  
- **Bias‑Aware Sampling**：FSEC 通过在元学习任务构造阶段控制触发词分布，防止模型只记住 trigger 而忽视上下文，提升真实场景的鲁棒性。  
- **任务‑驱动 Span**：Span Fine‑tuning 用层次 CNN 捕捉跨度内部的局部结构，使 PLM 能在不同任务上自主调节 “多词块” 的颗粒度。  

---

## 三、OOD 检测与对抗鲁棒性  

### 3.1 共性概括  
- **训练时模拟 OOD**：kFolden 与其衍生方法通过 **在训练数据中隐藏一个类别**，让子模型在看到未知标签时学会 **均匀分配概率**，从而在推理时自然区分 OOD 与 In‑Domain。  
- **噪声/对抗正则化**：NoiER 通过 **噪声熵正则（Noise Entropy Regularisation）** 增大模型对噪声输入的预测熵，缓解分布 Collapse；HAT4RD 则在 **层级嵌入空间** 加入对抗扰动，提升社交媒体谣言检测的稳健性。  
- **不依赖外部 OOD 数据**：所有方法均强调 **无需额外 OOD 数据**，直接在已有标注训练集上实现检测能力。  

### 3.2 代表性论文  

| # | 论文 | 任务 | 创新点 | 关键实验 |
|---|------|------|--------|----------|
| 2 | **$k$Folden: $k$‑Fold Ensemble for Out‑Of‑Distribution Detection** | 文本分类 OOD 检测 | **$k$ 子模型** 每次隐藏一种标签，实现自然 OOD 模拟；**Ensemble** 通过多数投票兼顾分类准确率与 OOD 检测。 | 在多种文本分类数据集上（如 AGNEWS、IMDB 等）实现 **更高的 AUROC** 同时提升 In‑Domain 准确率。 |
| 18 | **NoiER: An Approach for Training more Reliable Fine‑Tuned Downstream Task Models** | OOD 检测（分布 Collapse） | **噪声熵正则**：在 fine‑tuning 时加入噪声后最大化输出熵，防止模型对噪声产生高置信度；**无需额外模型或数据**。 | 对比原始 fine‑tuned BERT，在 OOD 评测上 **平均提升 55%**（AUROC）。 |
| 5 | **Searching for an Effective Defender: Benchmarking Defense against Adversarial Word Substitution** | 对抗词替换防御 | **系统性 Benchmark**：在统一攻击设置下评测多种防御；提出 **新颖的防御方法**（未细述）在 AGNEWS、IMDB 上 **显著提升干净与对抗准确率**。 | 最高准确率提升数个百分点，且在干净数据上不降性能。 |
| 16 | **HAT4RD: Hierarchical Adversarial Training for Rumor Detection on Social Media** | 社交媒体谣言检测（鲁棒性） | **层级对抗训练**：在 **帖子级** 与 **事件级** 嵌入层加入对抗扰动；使用 **梯度上升** 产生扰动，模型采用 SGD 最小化对抗风险。 | 在 Twitter 与 Weibo 三数据集上 **超越 SOTA**；可视化显示损失平面更平坦，泛化更好。 |

> **技术解读**  
- **kFolden** 的核心思路相当于在训练时“把一类当作 OOD”，让模型学会 **均匀分配**，这在推理阶段自然可用于 **未知类别检测**，且不需要额外 OOD 样本。  
- **NoiER** 直接在 loss 中加入 **噪声熵项**，使模型在面对噪声输入时输出更不确定，从而**降低分布 Collapse** 的风险。  
- **HAT4RD** 在多层级（帖子、事件）分别施加对抗扰动，使模型在更大尺度上学会 **对抗噪声**，从而提升跨平台的鲁棒性。  

---

## 四、可解释性与解释生成  

| # | 论文 | 任务 | 创新点 | 关键结论 |
|---|------|------|--------|----------|
| 6 | **Interpretable Propaganda Detection in News Articles** | 宣传手法检测 + 可解释性 | **手工设计的宣传技法特征**（定性描述）+ 与 **预训练语言模型** 融合；特征本身即提供解释。 | 结合特征后模型在新闻宣传检测上 **达到 SOTA**，且解释直接对应具体宣传技巧。 |
| 19 | **Are Training Resources Insufficient? Predict First Then Explain!** | 解释‑先‑预测 vs 预测‑先‑解释 | 通过理论与实验对比展示 **Predict‑then‑Explain (PtE)** 在 **数据稀缺** 环境下更高效；只在解释阶段使用少量解释数据。 | PtE 在解释数据少于 EtP 时 **显著提升** 预测准确率与解释质量，且训练成本更低。 |

> **解读**：两篇工作均从 **“解释是模型可接受性的前提”** 出发，但路径不同——一是 **通过显式特征**（宣传技巧）让用户直接看到模型依据；二是 **结构上把解释放在后置**，从资源角度证明 **先预测再解释** 更经济。两者共同说明 **可解释 NLP 正在从“后期可视化”向“任务层面解释”转型**。

---

## 五、图神经网络在细粒度文本任务中的深化  

| # | 论文 | 任务 | 图结构 | 关键技术 |
|---|------|------|--------|----------|
| 4 | **Sentence Structure and Word Relationship Modeling for Emphasis Selection** | 强调选择（短句） | **句法结构图**（基于依存树） + **词相似图**（基于词向量相似度） | 两个图分别送入 **Graph Neural Network (GNN)**，节点表征融合后用于词级强调预测。 |
| 11 | **Multiplex Graph Neural Network for Extractive Text Summarization** | 抽取式摘要 | **多模态图（Multiplex）**：语义相似图、自然连接图（文档层）+ **词级图**（句内结构） | 提出 **Multi‑GCN** 同时学习多种关系；构建 **Multi‑GraS** 摘要模型，显著提升 CNN/DailyMail 上的 ROUGE。 |
| 14 | **Fine‑Grained Chemical Entity Typing with Multimodal Knowledge Representation** | 化学实体细粒度分类 | **跨模态图**：文本实体 + 化学结构图（分子图） | 使用 **跨模态注意力** 将结构信息注入文本表征；在新建 **CHEMET** 数据集上超越 SOTA。 |

> **技术要点**  
- **句法图 + 词相似图** 体现了“结构 + 语义相似性”双重视角，使模型在强调选择时能够捕获 **相邻词的共同强调趋势**。  
- **Multiplex GCN** 的创新在于 **并行建模多种句子间关系**（如 discourse、主题相似等），并同步 **词级内部关系**，实现层次化信息融合。  
- **化学实体的跨模态表示** 把 **分子结构图**（如 SMILES 转化的图）与文本描述对齐，通过 **cross‑modal attention** 学习更细致的实体类别判别。  

---

## 六、模型压缩、结构搜索与高效训练  

| # | 论文 | 任务 | 创新点 | 实验表现 |
|---|------|------|--------|----------|
| 7 | **Analyzing and Mitigating Interference in Neural Architecture Search** | BERT 架构搜索（NAS） | 通过 **梯度相似度** 量化 **共享权重干扰**；提出 **MAGIC‑T**（渐进式修改） 与 **MAGIC‑A**（输入/输出相似化） 两种干预；在 **GLUE** 上提升 **rank correlation** 并发现比 RoBERTa/ELECTRA 更优的子结构。 | 最高在 GLUE dev/test 上分别比 RoBERTa₍base₎提升 1.1/0.6，ELECTRA₍base₎ 提升 1.6/1.1。 |

> **解读**：权重共享在 NAS 中省时省算，但不同子模型的梯度冲突会导致 **评价误差**。MAGIC‑T 通过 **只改动一层** 的方式保持搜索路径平滑，MAGIC‑A 则通过 **对齐输入/输出分布** 缓解干扰，二者合力显著提升 **搜索质量** 与 **最终模型性能**。

---

## 七、工具箱、平台与资源  

| # | 论文 | 目标用户 | 关键特性 |
|---|------|----------|----------|
| 3 | **SummerTime: Text Summarization Toolkit for Non‑experts** | 非专业用户、产品工程师 | 汇聚 **多任务模型**（查询摘要、对话摘要、多文档摘要）+ 数据集&评估指标一站式访问；提供 **易用 API** 与可视化对比；附解释文档帮助模型选型。 |
| 8 | **Extractive and Abstractive Sentence Labelling of Sentiment‑bearing Topics** | 情感分析研究者、业务分析师 | **抽取式**：句子排序 + 句子‑主题相关性 + 方面‑情感共同覆盖；**抽象式**：句子融合生成简短标签；在 **三大真实数据集** 上分别提升标签覆盖度与可读性。 |
| 13 | **Generating Answer Candidates for Quizzes and Answer‑Aware Question Generators** | 教育技术研发者、课程设计者 | 直接 **从文本段落生成固定数量的答案候选**，为后续 **自动提问生成** 提供输入；在多个基准上优于传统抽取式答案模型。 |
| 15 | **Mischievous Nominal Constructions in Universal Dependencies** | UD 语料库
