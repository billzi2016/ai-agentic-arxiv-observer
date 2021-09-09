# 2021-09-08 · cs.CL · Part 1/1

> 论文数：42 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑09‑08 cs.CL（计算语言学）每日研究动态报告**  
*共 42 篇论文（第 1/1 部分）*  

---

## 1. 本日研究热点概览  

| 热点方向 | 关键技术/方法 | 代表性论文（编号） | 主要应用场景 |
|----------|--------------|-------------------|--------------|
| **自监督 & 对比学习在 QA / 摘要等生成任务中的渗透** | 多任务自监督、噪声不变对比学习、Temporal‑Alignment attention、Sequence‑level对比学习 | ①、⑦、⑧、⑨、⑞、⑚ | 口语问答、开放域 QA、文本摘要、多方对话阅读理解 |
| **Prompt/ Few‑Shot 学习的快速突破** | NSP‑based 句子层 Prompt、离散/软 Prompt、自然语言推理（NLI）式 Prompt、标签语言化、连续向量模式（CONAN） | ⑬、⑯、⑲、⑳、⑳①、⑳②、⑳③、⑲①、⑲② | 小样本分类、关系抽取、情感/讽刺检测、风格迁移、跨语言迁移 |
| **多语言 & 低资源技术的持续攀升** | 跨语言迁移、混合域预训练、语言‑特定词表、数据增强（翻转目标句） | ⑫、⑭、⑮、⑱、⑲、⑳③、⑳④ | 印度‑阿里亚语言攻击检测、医学西班牙语 NER、低资源 NMT、跨语言问答 |
| **公平性、偏见与可解释性** | 模块化 Adapter 去偏、性别偏见大规模语料、认知实验元分析、真相度评测 | ⑧、⑨、⑭、⑮、⑱、⑲③、⑲④、⑲⑤ | 性别/种族偏见检测、讽刺识别、模型真相度、政策合规 |
| **多模态 & 视觉语言交互** | 视觉‑概念细化、视觉‑语言对齐、图片‑文本对齐的 sanity check、视觉描述增强 commonsense | ③、④、⑩、③①、③② | 多模态机器翻译、图像描述、概念‑到‑文本生成 |
| **数据集/评测基准的丰厚供给** | 口语 QA 大规模基准、历史新闻 ODQA、儿童故事 QA、性别偏见真实句子、Salience 标注、TruthfulQA、COVID‑19 文本挖掘 | ①、⑥、⑤、⑧、⑨、⑩、⑽、⑾、⑿、①① | 多任务评测、跨时空问答、教育 QA、偏见测评、事实性评估 |
| **模型效率与结构新范式** | 只训练 Adapter、宽 MLP‑BoW、并行自回归实体链接、随机权重子网络（Lottery Ticket）、稀疏编码注意力 | ⑰、⑱①、⑱②、⑲⑤、⑲⑥、⑲⑦ | 低资源部署、快速推理、可解释性分析 |

---

## 2. 代表性工作细读

### 2.1 自监督 / 对比学习在生成任务中的新进展  

| 编号 | 题目 | 方法核心 | 训练/评测任务 | 关键实验结果 |
|------|------|----------|--------------|--------------|
| **①** | *Self-supervised Contrastive Cross‑Modality Representation Learning for Spoken Question Answering* | – 三个自监督子任务（utterance restoration、insertion、question discrimination） <br> – 对比学习噪声不变表征（span deletion / substitution） <br> – Temporal‑Alignment attention 把语音‑文本线索对齐到统一空间 | 口语问答（Spoken QA） | 在 *三个* 口语 QA 基准上刷新 SOTA，证实自监督 + 对比学习可在无额外标注情况下提升答案质量。 |
| **⑦** | *Sequence Level Contrastive Learning for Text Summarization* | 将文档、金标准摘要、模型生成摘要视作同一语义“视图”，在 BART 基础上加入对比损失，最大化视图间相似度 | 抽象摘要（CNN/DailyMail、XSum、Spotify Podcast） | 与原始 BART 相比 ROUGE 提升 1–2 点；人类评审显示**可信度**显著提升。 |
| **⑞** | *Self- and Pseudo-self-supervised Prediction of Speaker and Key‑utterance for Multi‑party Dialogue Reading Comprehension* | 两个无标注预测任务：① 预测说话人身份，② 预测关键句子（pseudo‑self‑supervised）<br>无需额外图结构 | 多方对话阅读理解（Friends、DREAM） | 在两大基准上超越基于图的强基线，展示自监督可以以极低成本捕获复杂对话信息流。 |
| **⑞①** | *R2‑D2: A Modular Baseline for Open‑Domain Question Answering* | 四阶段管线：检索 → Passage 重排 → 抽取阅读器 → 生成阅读器 + 结果聚合 | 开放域 QA（NaturalQuestions、TriviaQA、EfficientQA） | 在 NaturalQuestions、TriviaQA 上跑出 **SOTA**，并证明抽取+生成联合比单一模型提升至 **5% EM**。 |
| **⑞②** | *Active Learning by Acquiring Contrastive Examples* (CAL) | 选取在特征空间相近但预测概率差异大的样本，兼顾不确定性与多样性 | 四类 NLU 任务（情感、自然语言推断等）| 在所有 7 个数据集上 **等同或优于** 最佳基线，降低标注成本 30% 以上。 |

> **趋势解读**：自监督任务正从“补全/插入”转向**跨模态一致性**（①）与**视图对齐**（⑦），对比学习的噪声鲁棒性与语义对齐已成为提升生成质量的主流手段；模块化管线（⑞①）展示了检索、抽取、生成的协同增益。

### 2.2 Prompt 与少样本学习的快速迭代  

| 编号 | 题目 | Prompt 设计要点 | 任务 | 结果亮点 |
|------|------|----------------|------|--------|
| **⑬** | *NSP‑BERT: A Prompt‑based Few‑Shot Learner Through an Original Pre‑training Task--Next Sentence Prediction* | 利用 **Next Sentence Prediction**（被 RoBERTa 丢弃）构建句子层 Prompt；无需固定模板长度；针对实体链接、句对任务 | 句对分类（FewCLUE） | 零样本下超越多数 zero‑shot 基线，few‑shot 接近 few‑shot 微调水平。 |
| **⑯** | *Discrete and Soft Prompting for Multilingual Models* | 对多语言 NLI，比较离散 Prompt（真实自然语言）与软 Prompt（可学习向量） | Cross‑lingual迁移、单语言微调 | 在仅 48 条英文样本的情况下，离散 Prompt 达 36.4%，软 Prompt 38.8%，均超过微调的 33.7%。 |
| **⑳** | *Label Verbalization and Entailment for Effective Zero‑ and Few‑Shot Relation Extraction* | 手工编写 **label verbalizations**（≤15 min/关系），将 RE 视为 **文本蕴含** 任务；使用预训练蕴含模型直接 zero‑shot 或 few‑shot 微调 | TACRED 关系抽取 | Zero‑shot F1=63%；仅 16 例/关系即可比 20 倍数据的监督系统高 17 点。 |
| **②1** | *Open Aspect Target Sentiment Classification with Natural Language Prompts* | 将 ATSC 重新包装成 NLI，利用 **自然语言 Prompt**；在 16 条评论（few‑shot）上实现 **+24.13% acc**，**+33.14% macro‑F1** 超越所有监督 SOTA。 |
| **②2** | *A Recipe For Arbitrary Text Style Transfer with Large Language Models* | **Augmented zero‑shot learning**：仅用自然语言指令（“make this melodramatic”）即可完成风格迁移，无需微调或示例 | 文本风格迁移（情感、隐喻、戏剧化） | 零样本下在标准情感迁移任务上达到可比水平，证明 LLM 通过 Prompt 已可直接执行复杂文本改写。 |
| **②3** | *Continuous Entailment Patterns for Lexical Inference in Context (CONAN)* | 将 **离散词汇模式** 替换为 **连续向量模式**，让 PLM 能在不受词表限制的情况下学习更细粒度模式 | LIiC（词义蕴含） | 相比离散模式提升显著，创下 **SOTA**，说明 **连续模式** 能更好挖掘 PLM 隐藏的蕴含能力。 |

> **趋势解读**：Prompt 正从“硬模板 + 词汇填充”向 **句子层、连续向量、NLI 重构** 迁移；离散与软 Prompt 在多语言环境中均表现出 **比微调更稳健** 的特性；通过**标签语言化**把结构化任务转化为自然语言蕴含，一举降低标注成本。

### 2.3 多语言 & 低资源突破  

| 编号 | 任务/语言 | 关键技术 | 数据/实验 | 主要发现 |
|------|-----------|----------|----------|----------|
| **⑫** | Marathi Offensive Language Detection | 首个 Marathi 攻击性语言数据集 **MOLD**；zero‑shot 与跨语言迁移（Bengali、Hindi、English） | 5,000+ 条评论 | 跨语言迁移（尤其 Hindi→Marathi）显著提升，展示了 **低资源 Indo‑Aryan** 语言可受益于跨语言 Transformers。 |
| **⑭** | 西班牙语医学/临床 NER | 领域特化预训练（词/子词 Masking、不同词表）+混合域/跨域迁移；模型基于 **BERT** 架构 | Hospital discharge 报告 + PubMed 文献 | 在所有 NER 基准上 **显著超越 mBERT、BETO**；词表对医学实体识别的影响尤为明显。 |
| **⑱** | 低资源 NMT 数据增强 | 多任务学习产生 **不流畅的目标句**（如句子翻转），迫使解码器更依赖 **编码器** 表示 | 6 种低资源语言对 | 系统对源词依赖提升 12%+；对域迁移更鲁棒，显著降低 **hallucination**。 |
| **⑲** | 多语言 Prompt 迁移（离散/软） | 同上，综合实验表明软 Prompt 更适合 **跨语言** 场景 | 48‑例英文 + 多语言 NLI | 软 Prompt 在目标语言 0‑shot 情形下提升 5–7% 以上。 |
| **⑳①** | 多语言 ADELE 可持续去偏 | 在 **BERT** 中加入 **
