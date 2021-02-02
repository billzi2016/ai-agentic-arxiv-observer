# 2021-02-01 · cs.CL · Part 1/1

> 论文数：24 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2021‑02‑01 cs.CL 研究动态报告  
**数据来源**：本日 arXiv 中计算机语言学（cs.CL）分类共 24 篇论文的标题与摘要。  
**撰写原则**：全部基于摘要原文，忠实呈现每篇工作的核心贡献、方法细节、实验对象与应用场景；专有名词、模型、数据集均保留英文原形；结构化、科普化、信息密度高。

---

## 一、热点方向概览  

| 方向 | 代表性任务 | 关键技术趋势 |
|------|-----------|---------------|
| **历史/少数语言资源构建与纠错** | OCR 后处理、手稿/口述文档数字化、语音多音字消歧 | 1）RNN + ConvNet + 注意力的混合网络；2）半监督学习利用海量未标注文本；3）众包和游戏化收集稀缺语料。 |
| **常识与知识在语言模型中的作用** | 常识三元组抽取、PP‑Attachment、跨语言知识库、模型一致性评估 | 1）利用词典定义进行知识挖掘；2）显式常识库（Patch‑Comm）与统计模型融合；3）多语言 LAMA、ParaRel 等 probing 框架检验 PLM 知识结构。 |
| **问答与答案选取的评估稳健性** | QA 基准、答案排序、跨数据集一致性、弱标注阅读理解 | 1）层次化排名（point / pair / list）结合多任务学习；2）“并发性”(concurrence)概念评估不同 QA 基准的可迁移性；3）自学习 (self‑teaching) 将多科目 QA 数据转化为弱标注 MRC。 |
| **文本风格迁移与生成** | 非平行式风格迁移、标签化生成（hashtag）、文明化改写 | 1）图结构 + Transformer (GTAE) 保持句法/语义；2）Seq2seq + BERT 生成社交媒体标签；3）CAE‑T5 通过去噪循环自编码实现毒性文本改写。 |
| **自动评估/批注与社会语言资源** | 文章评分、情感分析、抗议事件计数、表格度量识别、语言学单元发现 | 1）多任务学习在作文评分中把“特质”当作辅助任务；2）跨语言情感/攻击性检测 (mBERT / XLM‑RoBERTa)；3）表格头部度量识别结合指针‑Generator / BERT；4）Slot‑Attention 从字符序列无监督发现“单元”。 |
| **语音–语义端到端建模** | 声学到概念的直接转导、原始音频自监督语言建模 | 1）Seq2seq+注意力直接从声波预测概念 (Acoustic→Semantic)；2）离散语音单元 + 语言模型（CPC / wav2vec‑2.0 / HuBERT）实现无监督“口语语言建模”。 |
| **关系抽取与医学/社会议题** | 远程监督 RE、药物‑抑郁关联抽取 | 1）BERT‑增强标签/实例向量降低噪声；2）利用药物滥用本体 + DSM 词表进行知识注入、对比学习提升低标注场景效果。 |

> **总体趋势**：  
> 1. **资源稀缺驱动**——大量工作围绕历史文献、少数语言、口语/音频等缺少标注的数据进行**资源构建 + 噪声纠正**的闭环。  
> 2. **显式知识融合**重新受到关注，尤其在常识三元组、PP‑Attachment、跨语言 LAMA 等任务中，以提升模型可解释性与语言通用性。  
> 3. **跨任务/多任务学习**成为提升鲁棒性的主流手段，既体现在层次化答案排序，也体现在作文评分、攻击性检测等任务。  
> 4. **无监督/自监督**技术继续渗透到字符级单元发现、原始音频语言建模等低资源场景。  

下面分别对 24 篇论文进行**细致剖析**，在同一方向下先概括共性，后逐篇指出差异与亮点。

---

## 二、资源构建与纠错（7 篇）

### 1. 共性概述  
- **目标**：减少历史/少数语言资源的获取成本，提升 OCR、手稿转录或口语转写的质量。  
- **技术路线**：  
  - **深度混合网络**（RNN + ConvNet + 注意力）对 OCR 错误进行字符级纠正（[1]）。  
  - **半监督学习** 利用大量未标注文本，结合 **entropy‑thresholding** 与 **词典标注** 进行多音字消歧（[3]）。  
  - **众包/游戏化** 通过多人实时对抗的聊天机器人收集成语例句（[9]）。  
- **数据集**：历史德文书籍、Tejonẽno Yowlumne 叙事语料、中文多音字数据、两语种成语语料等。

### 2. 论文细节  

| 编号 | 题目 | 主要贡献 | 方法亮点 | 实验/结果 |
|------|------|----------|----------|-----------|
| **[1]** | *Neural OCR Post‑Hoc Correction of Historical Corpora* | 首个基于 **RNN+ConvNet** 的 OCR 后处理模型，针对历史印刷体的字形、正字法变化进行纠错。 | 1) 新颖 **注意力机制** 在字符层捕获输入输出相似性；2) 引入 **相似度加权 loss** 鼓励模型纠错行为。 | 在德文历史书籍上，原始词错误率 32.3% 下降 **> 89%**（显著提升）。 |
| **[2]** | *The Harrington Yowlumne Narrative Corpus* | 构建 20 篇手写 **Yowlumne** 叙事文本的 **金标准** 对齐、正规化、词形还原与 POS 标注。 | 使用 **Levenshtein** 对齐+手工检查，词典驱动的 **deterministic POS** 标注。 | 共计 57,136 字符、10,719 规范化词，为少数语言 NLP 提供首个可公开数据。 |
| **[3]** | *Polyphone Disambiguation in Mandarin Chinese with Semi‑Supervised Learning* | 首发 **半监督框架** 对 Mandarin 多音字进行发音选择，克服标注稀缺。 | 探索 **entropy‑thresholding** 与 **lexicon‑based** 伪标签生成；利用 **未标注文本** 增强模型。 | 在新建的多音字数据集上实现 **SOTA**，并公开该数据集。 |
| **[9]** | *Gamified Crowdsourcing for Idiom Corpora Construction* | 引入 **游戏化众包**（异步多玩家 bot）收集成语使用例句，首次实现 **crowd‑creating + crowd‑rating** 双向交互。 | 在两种语言上对比传统标注，评估 **激励机制**（游戏元素 vs 金钱奖励）对质量与参与度的影响。 | 实验证明该方法快速、质量高，且参与者感受到“有趣”，为成语库建设提供新范式。 |
| **[12]** | *Counting Protests in News Articles: A Dataset and Semi‑Automated Data Collection Pipeline* | 公布 **美国抗议事件**（2017‑2021）的大规模结构化数据集，包含 42,347 条事件、494 个标签。 | 半自动流水线：爬取 144,568 篇新闻 → 手动标注 URL、时间、地点等 → 用 **LSTM** 低维分类器计数事件。 | 基准 LSTM 在段落/句子层面的计数任务上表现可用，数据集为社会科学与 NLP 交叉提供资源。 |
| **[18]** | *Improving Distantly‑Supervised Relation Extraction through BERT‑based Label & Instance Embeddings* | 在 **远程监督 RE** 中加入 **实例向量** 与 **标签向量** 双重注意力，显著降低噪声。 | 1) 对实体对的 **子树** + 类型信息进行结构化输入；2) 用 **BERT** 生成 **label embeddings**，再作为注意力权重对实例进行加权。 | 在 NYT‑10 数据集上达 **AUC = 0.424**（SOTA），抓取更广的长尾关系。 |
| **[20]** | *"Is depression related to cannabis?": A knowledge‑infused model for Entity and Relation Extraction with Limited Supervision* | 将 **药物滥用本体 + DSM 词表** 注入模型，利用 **对比学习 + GPT‑3** 在极少标注情况下抽取“原因‑效果‑成瘾”三元组。 | 采用 **supervised contrastive learning** 与 **nearest‑neighbor** 生成高质量伪标签；模型在低资源情境下仍优于现有 RE 系统。 | 实验显示在社交媒体语料上显著提升抽取精度，为公共健康 NLP 应用提供可行路径。 |

**亮点对比**  
- **技术层面**：从 **深度融合网络**（[1]）到 **半监督标签生成**（[3]）再到 **游戏化众包**（[9]），展示了多样化手段对应不同资源瓶颈。  
- **数据规模**：[12] 的 42k 事件是少数语言资源中最大的结构化事件库；[2] 与 [3] 分别贡献了 **金标** 语料与 **多音字** 数据集。  
- **评估方式**：大多数工作提供 **定量评估**（错误率、AUC、准确率）并附 **公开数据/代码**，表明可复现性已成为常态。

---

## 三、常识与知识在预训练语言模型中的利用（5 篇）

### 1. 共性概述  
- 目标：检验或增强 **预训练语言模型（PLM）** 在常识、跨语言知识存储与一致性方面的能力。  
- 关键技术：  
  - **字典/定义** 产生 **commonsense triples**（[4]）。  
  - **显式常识库**（Patch‑Comm）与 **统计模型** 融合进行 **PP‑Attachment**（[13]）。  
  - **多语言 LAMA** 通过 **mask‑filled probing** 检测 **mBERT** 的知识覆盖（[10]）。  
  - **ParaRel** 用 **cloze‑style paraphrases** 测量 **PLM** 的 **一致性**（[15]）。  

### 2. 论文细节  

| 编号 | 题目 | 贡献 | 方法 | 结果 |
|------|------|------|------|------|
| **[4]** | *Commonsense Knowledge Mining from Term Definitions* | 首次系统评估 **词典定义** 作为常识三元组来源的可行性。 | 1) 基于 POS‑Pattern 抽取候选三元组；2) 对比 **三种现有 triple‑scoring** 模型的评分。 | 实验证明词典定义可提供 **有效且新颖** 的常识三元组，但现有评分模型仍面临挑战。 |
| **[10]** | *Multilingual LAMA: Investigating Knowledge in Multilingual Pretrained Language Models* | 将 **LAMA** 基准翻译至 **53 种语言**，评估 **mBERT** 作为多语言知识库的表现。 | 对 **TREx**、**GoogleRE** 进行机器翻译 → 在 **mBERT** 上做 **mask‑probe**。 | 发现 **语言间性能差异显著**；跨语言 **预测池化** 能提升整体准确率；但出现 **语言偏倚**（如意大利语倾向输出 Italy）。 |
| **[13]** | *Revisiting the Prepositional‑Phrase Attachment Problem Using Explicit Commonsense Knowledge* | 通过 **Patch‑Comm** 将 **commonsense KB** 直接用于 **PP‑Attachment** 决策。 | 若 KB 给出明确答案则直接使用；否则回退到 **统计推断**（类似 OOV 处理）。 | 在标准 PP‑Attachment 数据集上取得 **最佳/最稳** 的综合表现，展示 **显式常识** 能兼顾 **可解释性** 与 **准确性**。 |
| **[15]** | *Measuring and Improving Consistency in Pretrained Language Models* | 构建 **ParaRel**（328 条 38 类关系的 paraphrase cloze）评估 PLM **一致性**（同义改写下输出是否保持）。 | 测试多种 PLM（BERT、RoBERTa 等）；分析 **表示空间结构**；提出 **一致性提升方法**（细节未给出）。 | 实验显示 **所有 PLM** 在一致性上表现差，且不同关系差异大；改进方法成功提升一致性。 |
| **[22]** | *Self‑Teaching Machines to Read and Comprehend with Large‑Scale Multi‑Subject Question‑Answering Data* | 将 **多学科 QA** 数据 (ExamQA) 转化为 **弱标注 MRC**，并利用 **自教学** 框架提升阅读理解。 | 1) 使用搜索引擎返回的噪声片段作上下文；2) 通过 **自教学** 迭代重新标注。 | 在 C³（多选 MRC）上提升 **+5.1%** 准确率，在 CMRC‑2018（抽取式）上提升 **+3.8%** EM，证明跨域 QA 数据可有效支撑 MRC 训练。 |

**亮点对比**  
- **数据创新**：词典定义 ([4])、多语言翻译 LAMA ([10])、ParaRel ([15]) 为常识评估提供了新颖基准。  
- **方法多样**：显式知识库直接决策 ([13])、基于 **mask‑probe** 的跨语言探测 ([10])、以及 **自教学** 的弱标注循环 ([22])，体现了 **规则‑统计‑自监督** 的综合趋势。  
- **发现**：PLM 在 **跨语言** 与 **同义改写** 场景仍缺乏稳健性，一方面提示需要 **更丰富的知识注入**（如 Patch‑Comm），另一方面鼓励 **语言多样性** 的评测。

---

## 四、问答与答案选取的稳健评估（4 篇）

### 1. 共性概述  
- **核心问题**：不同 QA 基准之间的 **模型改进能否普适**，以及如何在 **弱标注** 环境下提升阅读理解。  
- **技术手段**：  
  - **层次化排名**（point→pair→list）结合 **多任务学习**（[5]）。  
  - **并发性 (concurrence)** 度量，量化 **不同 QA set** 对模型排序的相似度（[17]）。  
  - **自
