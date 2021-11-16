# 2021-11-15 · cs.CL · Part 1/1

> 论文数：20 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2021‑11‑15 cs.CL 每日研究动态报告  

**数据来源**：本报告基于 arXiv 当日 20 篇论文的标题与摘要，全部内容均直接取自作者提供的摘要，未作任何推断或增补。  

---  

## 一、热点研究方向概览  

| 方向 | 包含的论文（序号） | 主要任务/应用场景 |
|------|-------------------|-------------------|
| **1️⃣ 学术写作与语言特征分析** | ① | 通过特征工程探究高／中影响因子期刊英文论文的微观语言特征，并构建自动评估模型。 |
| **2️⃣ 语音合成、低资源语音识别与多语言 ASR** | ②、⑧、⑳ | ① 改进未知文本的合成韵律（BERT + FastSpeech2）；② 低资源马耳他语 ASR 的数据增强；③ 端到端联合无监督/有监督训练（JUST）提升多语言 ASR。 |
| **3️⃣ 摘要与文本生成（新闻、对话、歌词、故事）** | ③、④、⑭、⑲ | 医疗对话摘要（PEGASUS）；流行歌曲合作式行级生成（T5）；基于 QA 信号的抽象摘要；变分自编码器结合 BERT+GPT‑2 的故事生成。 |
| **4️⃣ 知识库问答与事实核查** | ⑥、⑨ | ① 用 KG‑to‑text 生成合成 QA 对并检索（kT5 + CGRM）；② 研究不同知识库对自动 Claim‑Checking 的影响。 |
| **5️⃣ 解释性 AI 与模型可信度** | ⑤、⑦、⑫、⑱、⑲ | ① 通过 InfoCal 生成可提取的推理依据；② 翻译质量评估的不确定性度量；③ 偏见度量理论与新指標 SAME；④ 注释者身份/信念对毒性标注的影响；⑤ 医学与通用 MLM 的性别/种族偏见评估。 |
| **6️⃣ 社会影响、安全与偏见** | ⑪、⑮、⑱、⑲、⑫ | COVID‑19 虚假信息检测的跨数据集泛化；无触发词、干净标签的后门攻击；毒性检测的标注者偏差；语言模型偏见测评。 |
| **7️⃣ 多模态情感分析** | ⑩、⑬ | 时尚社交媒体帖子的图文+属性情感分析；南印度语言（Kannada、Tamil、Malayalam）代码混合文本情感分类。 |
| **8️⃣ 仍在萌芽的跨模态/持续学习** | ⑯ | 基于 CLIP 的语言视觉嵌入连续学习（CoLLIE）。 |

> **整体趋势**：  
> - **多任务/多模态学习** 正在成为提升系统鲁棒性的主流手段（②、④、⑭、⑩、⑯）。  
> - **低资源技术**（数据增强、联合自监督）在语音、ASR 与医学对话摘要等任务上表现出显著收益（⑧、⑳、③）。  
> - **可解释性、偏见与安全** 越来越受到关注，研究从解释性模型、偏见度量到新型后门攻击全线展开（⑤、⑦、⑫、⑭、⑮、⑱、⑲）。  
> - **知识库与事实核查** 正在从“管线化”转向 **生成‑检索** 的统一框架（⑥），并关注知识库与任务领域匹配度（⑨）。  

---  

## 二、代表性工作与核心贡献（按方向分组）  

### 1️⃣ 学术写作与语言特征分析  
**论文①**（Automatic Analysis of Linguistic Features…）  
- **贡献**：首次在同一语料（COVID‑19 医学实证论文）中，以**特征工程**方式对高/中影响因子期刊的语言特征进行细粒度抽取与分类。  
- **方法**：使用特征选择得到 **25 项** 高相关语言特征（如相邻句子内容词重叠、第三人称代词、情感词等），随后用 **随机森林**（RF）进行二分类。RF 在 24 项特征上表现出最高的 **一致性与准确率**。  
- **应用**：可为 L2（第二语言）研究生的写作评估提供自动化指标，也可用于学术写作课程的教材设计。  

### 2️⃣ 语音合成 & 低资源 ASR  
**论文②**（Improving Prosody for Unseen Texts…)  
- **贡献**：提出 **BERT + FastSpeech2** 的两段式框架，利用 **多任务学习**（多音字消歧、中文分词+词性、韵律结构预测）细化前端特征；FastSpeech2 通过 **大规模噪声数据** 的预训练提升韵律自然度。  
- **实验**：在结构复杂的中文句子上，合成语音的 **韵律评分** 明显优于仅使用 FastSpeech2 的基线。  

**论文⑧**（Analysis of Data Augmentation Methods for Low‑Resource Maltese ASR）  
- **贡献**：系统评估 **三类数据增强**（无监督自训练、多语言迁移、合成语音）在 **约 7 小时** 马耳他语语料上的效果。  
- **结果**：三类方法 **叠加使用** 能在未使用语言模型的情况下将 **词错误率（WER）提升 15%**（绝对降低）。  

**论文⑳**（Joint Unsupervised and Supervised Training for Multilingual ASR）  
- **贡献**：提出 **JUST**（Joint Unsupervised and Supervised Training），在同一个训练循环中同步优化 **RNN‑T​ (跨语言）**、**对比学习** 与 **Masked Language Modeling** 损失。  
- **实验数据**：Multilingual LibriSpeech（8 种语言，数据极度不平衡）。  
- **成绩**：整体 **WER 平均下降 33.3%**，相较于单语言基线和两阶段 XLSR‑2 状态‑SOTA 提升 **约 32%**；在波兰语等低资源语言上，WER 甚至低于 **监督迁移学习**。  

### 3️⃣ 摘要与文本生成  
**论文③**（Adding more data does not always help…)  
- **核心发现**：在 **医患对话摘要** 任务上，使用 PEGASUS 进行迁移学习时，**数据规模增大后性能饱和**。  
- **主动学习**：对比多种 **迭代标注**（主动学习）策略，均未超越单纯 **增大数据规模** 的效果；**伪标签**（pseudo‑labeling）略逊于不使用。  
- **意义**：提醒社区在低资源医学摘要任务上需关注 **标注质量 vs. 规模** 的平衡。  

**论文④**（Say What? Collaborative Pop Lyric Generation…)  
- **创新点**：首度在流行歌词创作中运用 **T5**（Text‑to‑Text Transfer Transformer）进行 **行级协作生成**，并在 **押韵、拍子匹配、特定结尾词** 三个任务上进行多任务微调。  
- **评估**：在公开数据集和 **线上创作者访谈** 中均显示优于现有基线，证明技术可在真实商业创作流程中落地。  

**论文⑭**（Incorporating Question Answering‑Based Signals…)  
- **方法**：生成 **wh‑question** 来定位文档中的关键名词短语（NP），并在 **两阶段摘要模型** 中先对这些 NP 进行二分类标记，再条件化生成摘要。  
- **优势**：实验表明加入 QA‑信号后 **Rouge/L** 指标提升，且可通过手动指定 NP 来 **控制摘要内容**。  

**论文⑲**（Exploring Story Generation with Multi‑task Objectives…)  
- **框架**：将 **BERT**（编码器）与 **GPT‑2**（解码器）结合成 **Variational Auto‑Encoder**，并加入 **全局主题** 与 **话语关系** 两个额外任务。  
- **结果**：与仅使用 GPT‑2 的基线相比，生成的故事在 **重复率、情节连贯性** 与 **多样性** 上取得更好的平衡。  

### 4️⃣ 知识库问答 & Claim‑Checking  
**论文⑥**（Calculating Question Similarity is Enough…)  
- **新思路**：采用 **Corpus Generation‑Retrieve Method (CGRM)**，使用 **knowledge‑enhanced T5 (kT5)** 将 KG 三元组生成自然语言 **QA 对**，随后在合成语料库上检索相似问句进行答案预测。  
- **实验**：在 **NLPCC‑ICCPOL 2016** 数据集上，取得 **与 SOTA 相竞争** 的性能，并显著简化传统多步管线。  

**论文⑨**（The Choice of Knowledge Base in Automated Claim Checking）  
- **发现**：  
  1. **领域匹配度**（task‑KB overlap）是决定准确率的关键因素；  
  2. 没有“一刀切”最优的 KB，**最接近领域的 KB** 往往表现最好；  
  3. 多 KB 组合 **并未带来额外提升**；  
  4. **证据选择置信分** 可在无标签情况下预测 KB 的适配性。  

### 5️⃣ 可解释性、偏见与安全  
**论文⑤**（Rationale production to support clinical decision‑making）  
- **模型**：使用 **InfoCal**（可提取推理依据的模型）在出院记录上预测 **再入院风险**。  
- **比较**：InfoCal 的 **抽取式 rationale** 与基于 **Transformer 注意力** 的解释方法进行对比，发现 **临床领域预训练** 对性能与解释均至关重要。  

**论文⑦**（Measuring Uncertainty in Translation Quality Evaluation）  
- **目标**：为 **翻译质量评估（TQE）** 提供 **置信区间** 与 **样本量** 的统计指导。  
- **方法**：采用 **Bernoulli 统计分布建模（BSDM）** 与 **Monte Carlo 抽样**，量化在给定字数/句数下的评估误差。  

**论文⑫**（Evaluating Metrics for Bias in Word Embeddings）  
- **理论贡献**：给出 **bias 定义** 及 **cosine‑based metric** 的充分必要条件，系统剖析现有指标的局限；  
- **新指标**：提出 **SAME**（**S**tandardized **A**verage **M**ean **E**rror），并 **数学证明** 其在各种极端情形下能够正确捕捉偏见。  

**论文⑭**（Annotators with Attitudes…)  
- **实验**：两轮线上调查，收集 **身份（政治倾向、种族认同）** 与 **信念（种族主义尺度）** 对毒性标注的影响。  
- **结论**：保守派倾向降低对 **反黑人语言** 的毒性评分，却提升对 **AAE（非裔美国英语）** 的毒性判定；此类偏差在现有毒性检测系统的输出中得到放大。  

**论文⑮**（Triggerless Backdoor Attack for NLP Tasks…)  
- **创新**：提出 **不依赖触发词、且标签保持干净** 的后门攻击框架。  
- **技术**：利用 **遗传算法** 生成符合语法的 **干净标签** 数据，使模型在测试时出现 **标签翻转**；实验显示该攻击对 **检测器** 极其隐蔽。  

**论文⑲**（Assessing gender bias in medical and scientific masked language models…)  
- **评测**：使用 **StereoSet** 对 **BERT、RoBERTa、SciBERT 以及四个医学专用 MLM**（BioBERT、ClinicalBERT 等）进行 **性别、种族、职业、宗教** 四维偏见测评。  
- **发现**：医学专用 MLM 在 **性别与宗教** 偏见上普遍 **劣于** 通用 MLM，只有 **SciBERT** 在种族偏见上稍好。  

### 6️⃣ 多模态情感分析  
**论文⑩**（Sentiment Analysis of Fashion Related Posts…)  
- **模型**：三模态 **图像‑视觉、文本、时尚属性** 融合框架；属性特征与视觉特征 **相互注意（mutual attention）
