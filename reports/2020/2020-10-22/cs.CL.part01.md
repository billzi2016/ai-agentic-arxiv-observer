# 2020-10-22 · cs.CL · Part 1/1

> 论文数：47 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑10‑22 cs.CL（计算语言学）研究动态报告**  
（共 47 篇论文，全文依据摘要撰写，未加入任何未出现的信息）

---

## 1. 热点方向概览

| 方向 | 涉及篇数 | 主要技术/数据 | 代表性任务 |
|------|----------|----------------|------------|
| **多跳／跨语言问答与生成** | 1·19·31·34·46 | Graph‑augmented Transformer、跨语言检索、合成问答对 | Multi‑hop Question Generation、跨语言开放检索 QA、信息检索‑问答、零-shot 生成 |
| **语音/口语处理（识别·翻译·流式）** | 5·6·11·18·41 | Transformer‑Transducer、Masked Acoustic Modeling、语言模型无依赖迭代伪标注、Slavic 语种识别 | 流式语音识别、端到端语音‑文本翻译、语言识别 |
| **半监督/自监督学习** | 2·6·7·9·22·39·40·45·46 | 多参考图、对抗蒸馏、校准正则、无标签数据增强、知识抽取 | 关系抽取、领域适应、模型校准、NER 增强、跨语言 QA 合成 |
| **大规模预训练模型的多语言/双语扩展** | 20·36·31·46·16·40·44 | 双语 BERT、mT5、跨语言检索、低资源 NLI 数据集、图谱构建 | 双语语言模型、跨语言生成、低资源 NLI、知识图谱 |
| **可解释/可控生成（风格、事实、对抗）** | 14·17·33·30·41·44 | Lexical‑style 强化学习、判别式多风格、句子层级对抗、负样本抑制、模态‑时间图 | 风格迁移、法律/客服对话、对抗文本、模型偏差检测 |
| **任务特化的结构化学习** | 3·8·10·12·13·15·28·29·32·42·43·47 | 对抗主题模型、词向量对话行为、实体对齐、跨拷贝对话、乌克兰名词短语、双线性常识融合、语义标签、Schema‑guided 对话、参数重要性分析、关键短语自蒸馏、指令理解测试、政治句向量 | 观点‑情节分离、对话行为、跨语言实体对齐、对话生成、乌克兰 NLP 基础设施、常识 NLI、组合泛化、任务转移、模型解释、关键短语抽取、语言模型指令理解、政治会议摘要 |
| **应用领域聚焦** | 4·21·23·24·35·37·38·43·45·48 | 双语教学助理、俄语仇恨言论偏差、ABSA 结构、极低资源翻译、科学声明验证、大小写感知、差分隐私扰动、指令测试、元学习域泛化 | 编码教学、仇恨检测、情感分析、低资源 MT、医学声明、模型鲁棒性、隐私保护、跨语言指令、域泛化 |

> **总体趋势**：  
> 1. **跨语言与低资源**仍是核心挑战，出现了“双语 BERT、mT5、跨语言 QA 合成、低资源 NLI 数据集”等多种策略。  
> 2. **自监督/半监督**技术从图结构（Multiple Reference Graph）延伸到纯声学（Masked Acoustic Modeling）和纯文本（无标签数据增强）等，更强调对大量未标注数据的直接利用。  
> 3. **生成模型的可控性和安全性**受到关注：风格强化学习、对抗式解码、负样本抑制、指令理解测试等均在探索如何让模型“听话”。  
> 4. **流式和低延迟**的需求驱动了 **Transformer‑Transducer** 与 **language‑model‑free IPL** 等轻量化训练/推理方案。  
> 5. **模型解释与参数分析**（如注意力与 FFN 权重重要性、负样本对模型的“恶劣”影响）帮助研究者理解大模型到底“靠什么”取得成功。

---

## 2. 代表性工作与核心贡献

### 2.1 多跳/跨语言问答与生成

| 论文 | 核心创新 | 任务/数据 | 关键实验 |
|------|----------|-----------|----------|
| **[1] Stronger Transformers for Neural Multi-Hop Question Generation** | ① 标准 Transformer 已经在多跳生成上领先 5 BLEU；② 再加入实体关系图的 **graph‑augmented Transformer** 进一步提升；③ 提出辅助 **contrastive objective** 与 **数据过滤** 对性能贡献更大。 | 多文档多跳问答生成（需跨文档推理） | 在公开多跳 QA 数据集上取得显著 BLEU 提升，评估了图增强与非图基线的互补效应。 |
| **[19] AI‑lead Court Debate Case Investigation** | 端到端 **Trial Brain Model (TBM)** 能依据历史原告‑被告对话与预定义知识生成法官提问；显式建模“审判意图”。 | 法庭辩论场景的提问生成 | 在真实法庭数据集上实现比传统生成模型更精准的提问。 |
| **[31] XOR QA: Cross‑lingual Open‑Retrieval Question Answering** | 首个面向 **跨语言开放检索 QA** 的数据集（40 k 问题，7 种语言），并定义三项检索子任务；提供 **机器翻译 + 跨语言预训练模型** 基线。 | 非英语语言的检索回答 | 基线系统在跨语言检索上表现仍不足，说明任务难度大。 |
| **[34] Challenges in Information‑Seeking QA** | 系统性分析 **段落检索** 与 **答案可得性预测** 两大瓶颈；手工标注 800 条不可回答案例，划分出“难以检索”“答案缺失”等类别。 | 信息检索型 QA（天然问答） | 通过金段落与答案可得性信息，模型可超越人类；但 **答案可得性预测** 仍是主要短板。 |
| **[46] Towards Zero‑Shot Multilingual Synthetic Q&A Generation** | 只用英文标注数据训练单一生成模型，随后生成 **多语言** QA 配对；合成样本在 **XQuAD** 上显著缩小零样本与有监督之间差距。 | 跨语言阅读理解零样本提升 | 人工评价显示多数合成对语法合理，实验验证对小模型尤其有效。 |

> **共性**：均围绕 **跨文档/跨语言** 推理展开；除 [1] 强调 **模型结构**（graph‑augmented Transformer），其余多聚焦 **数据构造** 与 **任务定义**（跨语言检索、法庭提问、合成 QA）。  
> **区别**：[1] 与 [19] 属生成模型本体创新；[31] 与 [46] 则在 **数据资源** 与 **评测基准** 上作贡献；[34] 则提供 **错误分析**，为后续改进指明方向。

---

### 2.2 语音/口语处理（识别·翻译·流式）

| 论文 | 主要方法 | 场景/数据 | 结果亮点 |
|------|----------|-----------|----------|
| **[5] Developing Real‑time Streaming Transformer Transducer** | 将 **Transformer‑XL** 与 **chunk‑wise streaming** 结合，形成 **streamable Transformer Transducer (T‑T)**，支持低延迟解码。 | 大规模语音识别数据（未指明具体规模） | 在流式条件下 **胜过** 混合模型、RNN‑Transducer 与流式 Transformer‑Encoder‑Decoder；显著降低 Look‑ahead 需求。 |
| **[11] SlimIPL: Language‑Model‑Free Iterative Pseudo‑Labeling** | **Iterative Pseudo‑Labeling**（IPL）改为 **无语言模型（LM）** 生成硬标签；加入 **动态缓存** 降低对超参数的敏感；训练资源仅 3.5‑4× 传统半监督方法。 | 小数据量 ASR（10 h/100 h 标注） | 在 10 h 标注下与自监督方法持平；在 100 h 标注下 **state‑of‑the‑art**，且无需语言模型。 |
| **[6] MAM: Masked Acoustic Modeling for End‑to‑End Speech‑to‑Text Translation** | 引入 **Masked Acoustic Modeling (MAM)** 进行自监督声学预训练，仅使用 **未转写的音频**；在 8 条语言对上测试。 | 端到端 E2E‑ST（无需 ASR 转写） | 在全无转写条件下提升 +1.1 BLEU；加上 MAM 预训练提升 +2.3 BLEU；与使用 ASR 多任务学习的方案相当。 |
| **[18] BUT Speech Translation Systems** | **Jointly‑trained ASR + MT**：ASR 目标为辅助损失，二者通过 **隐藏表征** 连接；在 **n‑best** 解码时共享隐藏层。 | 英语→德语离线口语翻译 | 与独立模型相比，联合训练 + 集成显著提升翻译质量，缓解了 ASR‑to‑MT 的误差累积。 |
| **[41] Rediscovering the Slavic Continuum in Representations** | 用深度网络进行 **口语语言识别**，分析隐层表征与语言亲缘关系；发现 **感知可混淆度** 是表示相似性的最佳预测因子。 | 斯拉夫语系语音数据 | 证明模型内部表征在语言学上是有意义的，为多语言语音识别提供解释视角。 |

> **趋势**：在保持 **高识别/翻译质量** 的同时，**降低延迟与资源需求** 成为关键（Transformer‑Transducer、无 LM IPL）。此外，**自监督声学预训练**（MAM）展示了在缺少转写的极端低资源场景中的可行性。

---

### 2.3 半监督 / 自监督学习

| 论文 | 创新点 | 任务/数据 | 实验结论 |
|------|--------|-----------|----------|
| **[2] Exploit Multiple Reference Graphs for Semi‑supervised Relation Extraction** | 将 **实体、动词、语义引用** 组合成 **Multiple Reference Graph (MRefG)**，用图结构把未标记样本 **语义/词汇** 关联到已标记样本，代替直接映射到类别。 | 关系抽取（两个公开数据集） | 与最先进的半监督基线相比，显著提升抽取准确率。 |
| **[7] Knowledge Distillation for BERT Unsupervised Domain Adaptation** | 将 **ADDA**（对抗域适配）与 **知识蒸馏** 结合，形成 **AAD** 框架；只使用 **未标记目标域数据**。 | 跨域情感分类（30 对域） | 在所有对比实验中刷新无监督域适配 SOTA，显著缓解 BERT 的域漂移。 |
| **[9] Calibrated Language Model Fine‑Tuning for In‑ and Out‑of‑Distribution Data** | 引入 **On‑manifold**（数据流形内插） 与 **Off‑manifold**（生成离流形样本并逼迫输出均匀） 两种正则，提升模型 **校准**（ECE、OOD 检测）。 | 文本分类（6 数据集） | 在期望校准误差、误分类检测、OOD 检测上均优于已有校准方法。 |
| **[22] An Analysis of Simple Data Augmentation for Named Entity Recognition** | 将 **随机替换、删除、拼接** 等简易增强直接用于 **NER**，在 **i2b2‑2010（医学）** 与 **MaSciP（材料科学）** 上评估。 | NER（小样本） | 对 RNN 与 Transformer 基线均有明显提升，尤其在训练数据稀缺时效果显著。 |
| **[39] Unsupervised Data Augmentation with Naive Augmentation and without Unlabeled Data** | 重新评估 **UDA**，发现 **随机单词替换** 已能提供与复杂增强相媲美的增益；并且 **不使用任何未标记数据**（纯监督）仍可获益。 | 多任务（文本分类、序列标注） | 证明 UDA 的核心价值在 **一致性正则**，而非特定增强手段。 |
| **[40] Language Models are Open Knowledge Graphs** | 直接在 **预训练语言模型** 上一次前向传播即可抽取 **实体‑关系** 三元组，构建 **无监督 KG**。与 Wikidata、TAC‑KBP 对比显示 **覆盖新事实**。 | 知识抽取 | 该方法无需微调即可生成可用 KG，展示语言模型内部的潜在结构化知识。 |
| **[45] Meta‑Learning for Domain Generalization in Semantic Parsing** | 使用 **MAML‑style** 元学习，把 **源域的梯度提升** 设为 **目标域性能提升** 的代理，促进 **零样本领域的语义解析**。 | Spider、Chinese Spider（SQL 语义解析） | 在零样本域上显著提升基线解析准确率，验证元学习对跨域泛化的有效性。 |

> **共性**：所有工作均尝试 **减少对大量标注数据的依赖**，通过 **图结构、对抗、知识蒸馏、数据增强、元学习** 等手段利用未标记或弱标记信息。  
> **亮点**：MRefG 在语义/词汇层面对未标记样本的**关联**，AAD 通过 **蒸馏+对抗** 兼顾任务性能与领域对齐；MAM 证明 **声学自监督** 能在无文字标签的情况下提升翻译质量。

---

### 2.4 大规模预训练模型的多语言/双语扩展

| 论文 | 目标 | 核心技术 | 关键发现 |
|------|------|----------|----------|
| **[20] Towards Fully Bilingual Deep Language Modeling** | 训练 **芬兰‑英语双语 BERT**，验证是否可在不牺牲任一语言性能的前提下学习两种“远亲”语言。 | 增大词表、BERT‑Base 规模、双语语料混合预训练 | 在 GLUE 与芬兰 NLP 基准上分别匹配对应单语 BERT，显著优于 **mBERT**。表明 **足够容量+适当词表** 能实现双语等效学习。 |
| **[36] mT5: A massively multilingual pre‑trained text‑to‑text
