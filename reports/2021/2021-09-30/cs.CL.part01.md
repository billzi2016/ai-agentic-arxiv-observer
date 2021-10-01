# 2021-09-30 · cs.CL · Part 1/1

> 论文数：25 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑09‑30 cs.CL（计算语言学）每日研究动态报告**  
*共 25 篇论文（第 1/1 部分）*  

---

## 一、整体概览与本日热点方向

| 序号 | 研究主题（关键词） | 代表性方法/模型 | 主要任务或应用场景 |
|------|-------------------|----------------|-------------------|
| 1、4、14、24 | **科学/新闻信息的可信度与偏误** | Certainty‑model、BERT + BiLSTM/CNN、CrossAug、Twitter‑embedding 预测 | 句子/文献不确定性度量、COVID‑19 假新闻检测、事实核查去偏、舆情预测 |
| 2、5、15、16、17 | **情感、风格与语义转移** | Sentiment‑aware SAM、对比学习‑Key‑Point、ConAttSD、Focused Contrastive Training | 情感翻译、文本风格转移、跨模态讽刺检测、语法可测试的对比学习 |
| 3、9、11、25 | **语言模型内部结构与高效使用** | Phonetic Word Embeddings、结构性 Priming、MREM PTQ、Self‑conditioning | 声学相似度嵌入、结构性启发式、后训练量化、概念‑激活生成 |
| 6、7、8、12、13、18、19、20、21、22、23 | **Transformer 在特定领域/任务的迁移与优化** | 金融超词检测、RoBERTa‑Encoder‑Decoder、低资源诗歌‑Transformer、对比学习‑Argument Summ., SCAN/Cogs 迁移、噪声蒸馏‑Multilingual AMR、SlovakBERT、辅助序列预测、MatSciBERT、Greek‑Legal 分类、Self‑Pretraining | 金融语义层次、时态标注、古波斯诗歌生成、论点抽取、语义解析、跨语言 AMR、斯洛伐克 NLP、系统化组合能力、材料科学信息抽取、希腊法律文本分类、半监督文本分类 |

***热点结论**：*  
1. **不确定性与可信度建模** 正在从传统的 hedges（语言模糊词）向多维度、句子层级、数据驱动的预测模型转变。  
2. **对比学习与数据增强** 成为提升模型鲁棒性、去除数据偏差的通用手段，尤其在事实核查、要点抽取、讽刺检测等任务上表现突出。  
3. **Transformer 的跨语言、跨领域适配** 仍是主流：从低资源波斯诗歌、希腊法律，到材料科学与金融语义，都依赖微调或知识蒸馏实现性能突破。  
4. **模型高效化（量化、模块化）** 以及 **可解释生成（self‑conditioning）** 逐步走向实用化，兼顾算力与公平性。

---

## 二、热点方向详解

### 1. 科学/新闻不确定性与假信息检测
| 编号 | 关键贡献 | 方法细节 | 实验对象与结果 |
|------|----------|----------|----------------|
| **[1] Measuring Sentence‑Level and Aspect‑Level (Un)certainty in Science Communications** | 提出同时预测**整体确定性**和**多维度（证据、结论、影响等）不确定性**的框架。 | 使用 2167 条人工标注的科学发现句子，基于 **预训练语言模型**（未指明具体模型）进行回归/分类预测。 | 在 431K 条新闻与摘要上验证，证实仅靠 hedges 解释力不足；模型可捕获更细粒度的不确定性，代码与数据已公开。 |
| **[4] COVID‑19 Fake News Detection Using BERT‑based Models** | 将 **BERT** 与 **BiLSTM / CNN** 叠加，探索冻结与不冻结参数的两种微调策略。 | 最佳方案：冻结 BERT 参数，仅在其上方加入 **BiLSTM**，实现 **SOTA**（具体指标未列出）。 | 通过关键词去除实验，进一步分析模型对关键字依赖程度。 |
| **[14] CrossAug: A Contrastive Data Augmentation Method for Debiasing Fact Verification Models** | 面向 **Fact Verification**（如 FEVER）提出 **对比式数据增强**，生成交叉配对的 claim‑evidence 对。 | 两阶段：① 生成新 claim 与 evidence；② 与原样本交叉配对形成对比样本。 | 在去偏数据集上提升 **3.6%**，整体提升 **10.13%**；低资源（1% 数据）下仍超基线。 |
| **[24] Variance of Twitter Embeddings and Temporal Trends of COVID‑19 cases** | 利用 **Twitter 词向量** 捕获语义维度（Significant Dimensions），预测疫情增长的时间提前量。 | 线性回归预测 15 天与 30 天后新增病例，R² 分别为 **0.80** 与 **0.62**。 | 通过语义维度解释疫情高峰的主题关联，为公共卫生决策提供早期信号。 |

> **科普解释**：科学论文常用“可能”“或许”等词来表达不确定性，传统研究只统计这些词（hedges）。本方向的工作把不确定性划分为多个维度（如证据可靠性、结论可靠性），并利用大模型自动估计，使得科学传播、新闻报道的可信度评估更细致、更自动化。与此同时，假新闻检测与事实核查则通过增强数据、对比学习等手段，让模型不被表层词汇误导，提升对真实信息的辨识能力。

### 2. 情感、风格与语义转移
| 编号 | 关键贡献 | 方法 | 数据/实验 |
|------|----------|------|-----------|
| **[5] Sentiment‑Aware Measure (SAM) for Evaluating Sentiment Transfer by MT Systems** | 定义 **sentiment‑closeness** 数值指标，用来评估机器翻译在 **情感传递** 上的失误。 | 对比传统 MT 质量指标（BLEU、METEOR 等）在仅有情感错误时的表现，证明 **SAM** 可显著提升这些指标与人工评审的相关性。 | 采用用户生成内容（UGC）如评论、推文的翻译实例。 |
| **[15] A Review of Text Style Transfer using Deep Learning** | 系统综述 **文本风格迁移** 研究，梳理从 **表示学习**（内容/风格分离）到 **生成模型**（GAN、Seq2Seq、预训练）的大趋势。 | 强调 **深度神经网络** 对风格迁移的推动作用，指出 **对齐/对抗学习**、**循环一致性** 等关键技术。 | 综述覆盖 2020‑2021 期间主要论文，未涉及新实验。 |
| **[16] Multi‑Modal Sarcasm Detection Based on Contrastive Attention Mechanism** | 提出 **ConAttSD**，在文字、声学、视觉三模态间利用 **对比注意力** 捕捉不一致信息，即讽刺常表现的“说一套做一套”。 | 对比特征即两模态间的差异向量，喂入分类器；在 **MUStARD** 多模态讽刺数据集上取得最佳结果。 |
| **[17] Focused Contrastive Training for Test‑based Constituency Analysis** | 将 **语言测试（syntactic test）** 生成的**负例** 与原句子共同用于 **对比学习**，提升模型对句法结构的判别能力。 | 只选取能被测试变换得到的正例进行训练，使正负样本在特征上更相似，增加学习难度；加入标注的测试位置信息。 |

> **科普解释**：机器翻译常把情感词翻错，导致翻译后“正面”变“负面”。本方向提出专门度量情感保真度的 **SAM**，帮助研发者量化并改进模型。风格迁移则是把一句话“变装”成另一种写作风格（如正式 → 口语），综述阐明了核心技术路径。讽刺检测需要同时看文字内容和说话时的语调、表情，**ConAttSD** 通过对比不同模态的差异捕捉讽刺的“矛盾”。而 **Focused Contrastive Training** 以语言学中的句法测试为依据，让模型更懂语法结构。

### 3. 语言模型内部结构、可解释性与高效化
| 编号 | 核心创新 | 方法概述 | 关键实验 |
|------|----------|----------|----------|
| **[3] Phonetic Word Embeddings** | 基于 **人类听觉感知** 设计 **声学相似度度量** 并学习 **连续向量空间**，使音似词聚在一起。 | 在 **英语、印地语** 两种语言上构建 *heterographic pun* 数据集进行评估；相较于已有方法在音似预测上取得显著提升。 | 公开代码、可视化嵌入空间，并讨论在 **拼写纠错、语言教学** 等场景的潜在应用。 |
| **[9] Structural Persistence in Language Models: Priming as a Window into Abstract Language Representations** | 引入 **结构性 Priming** 实验框架，用 **Prime‑LM** 语料库控制语义/句法因素，衡量 Transformer 对句法结构的持久性。 | 提出 **新度量**（未命名）评估 priming 强度，发现模型在 **层级句法信息** 上有一定保留但受语义影响。 | 为后续利用 priming 探索模型内部表示提供工具箱。 |
| **[11] Towards Efficient Post‑training Quantization of Pre‑trained Language Models** | 提出 **MREM (Module‑wise Quantization Error Minimization)**，对每个模块单独最小化量化误差，并采用 **模型并行训练** 实现 **4×** 加速（4 GPU）。 | 在 **GLUE** 与 **SQuAD** 上验证，量化后性能几乎可与 **QAT** 相匹配，且显著降低训练时间、显存和数据需求。 |
| **[25] Self‑conditioning pre‑trained language models** | 基于 **Product‑of‑Experts** 思想，识别 **概念专家单元**（few neurons）并在生成时激活，以实现 **概念‑条件生成**。 | 实验表明 **3 个单元** 足以在 345M 参数模型中引导生成；同样可用于 **性别偏见纠正**，在 **perplexity** 更低的情况下实现性别平衡。 |

> **科普解释**：传统的词向量关注词义相似性，这里 **Phonetic Embeddings** 转向“声音相似”，帮助机器区分发音相似但意义不同的词。**Priming** 则是语言学中的现象——读过一个结构后，后面的句子倾向使用相同结构，研究表明大模型在这方面也有“记忆”。**MREM** 让大型语言模型在不重新训练的情况下压缩到低位宽，以便在移动设备或边缘服务器部署。**Self‑conditioning** 发现模型内部隐藏“小专家”，只激活极少数神经元便能强制生成指定概念，这对控制模型输出（如避免性别偏见）极具价值。

### 4. Transformer 在特定领域的迁移、适配与增强

#### （1）金融、法律、材料、语言资源构建
| 编号 | 领域 | 任务 | 方法与亮点 |
|------|------|------|------------|
| **[6] DICoE@FinSim‑3** | 金融语义 | **超词（hypernym）检测** | 通过 **Investopedia** 定义扩充词汇，使用 **Logistic Regression** + 金融词向量 + 手工+距离特征；首次尝试 **OOV 替换**，排名第 4。 |
| **[22] Multi‑granular Legal Topic Classification on Greek Legislation** | 法律（希腊） | 文本分类（47k 条法规） | 比较 **传统机器学习、RNN、Transformer**；发现 **RNN + 领域词向量** 与 **跨语言/单语言 Transformer** 差距不大，提示低资源语言不一定需要单独预训练模型。 |
| **[19] SlovakBERT** | 斯洛伐克语 | 多任务评测（POS、情感、STS） | 首个 **Slovak** 掩码语言模型，公开 **预训练+微调** 权重，达到 **SOTA**；提供基准评估，填补斯洛伐克 NLP 资源空白。 |
| **[21] MatSciBERT** | 材料科学 | **抽象分类、实体识别、关系抽取** | 在材料文献语料上继续预训练 **BERT**，在三个下游任务上均超 **SciBERT**；可助材料发现与配方优化。 |

#### （2）跨语言/跨域知识蒸馏、低资源生成
| 编号 | 方向 | 方法 | 关键成果 |
|------|------|------|----------|
| **[18] Multilingual AMR Parsing with Noisy Knowledge Distillation** | 多语言 AMR 解析 | 以 **英語 AMR 解析器** 为 Teacher，对其他语言（德、意、西、汉）进行 **噪声输入 + 精确输出** 的蒸馏。 | 在四种外语上提升 **Smatch** 平均 **11.3** 点，中文最高 **+18.8**；英文性能保持与最新单语言模型持平。 |
| **[8] Prose2Poem** | 古波斯诗歌生成 | 在极少数据下 **从头训练 Transformer** 生成粗稿，再使用 **预训练 BERT 变体** 进行 **masked‑LM** 微调；两阶段 **启发式拼接** 产生符合诗歌韵律的文本。 | 人工与自动评估均表明生成诗歌具备创意与可读性，得到文学与非专业用户好评。 |
| **[7] BERT got a Date: Introducing Transformers to Temporal Tagging** | 时间表达识别 | 评估 **Transformer encoder‑decoder** 与 **RoBERTa** 为基线；加入 **弱标签（rule‑based）** 半监督数据。 | 在稀有时间类别上超越传统模型，代码已开源。 |
| **[12] Key Point Analysis via Contrastive Learning and Extractive Argument Summarization** | 论点要点抽取 | **Siamese 对比学习** 匹配论点‑要点 + **图结构抽取式摘要**；在 **Argument Mining** 共享任务中夺冠。 |
| **[13] Compositional generalization in semantic parsing with pretrained transformers** | 语义解析（SCAN、COGS） | 通过 **非英语、编程语言、蛋白质序列** 预训练模型对比，发现 **跨域预训练** 仍能提升 OOD 迁移；但 **蛋白质预训练** 反而降低性能，暗示 **预训练与目标域相似度** 关键。 |
| **[20] Inducing Transformer's Compositional Generalization Ability via Auxiliary Sequence Prediction Tasks** | 系统组合能力 | 设计两个 **辅助序列预测任务**（函数语义、参数语义）作为额外监督；在 **SCAN** 多个困难划分上从 **≤10%** 提升至 **100%**，仅用 5% 训练数据仍达 **97.8%**。 |
| **[23] Semi‑Supervised Text Classification via Self‑Pretraining** | 半监督文本分类 | **Self‑Pretraining**：两分类器交替抽取未标数据、迭代蒸馏、阈值‑free 机制；在三大社交媒体数据集上 **显著超越** 现有最优。 |

> **科普解释**：  
- **知识蒸馏** 类似老师教学生：先有一个在英文上表现优秀的解析器，再让它教一个多语言学生，使其在德、意、西、汉等语言上也能“懂”概念图。  
- **低资源生成**（如波斯诗歌）则先让模型学会基本的语言结构，再用已
