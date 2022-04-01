# 2022-03-31 · cs.CL · Part 1/1

> 论文数：26 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑03‑31 cs.CL 当日研究动态报告  

## 一、整体热点概览

| 方向 | 涉及篇数 | 主要技术/资源 |
|------|----------|---------------|
| **预训练语言模型（PLM）为何及如何捕获知识** | 2（[1]、[4]） | 因果分析、领域特化微调（ESG） |
| **低资源/多语言 NLP** | 6（[2]、[6]、[8]、[9]、[11]、[23]） | Bangla、印地语等多语言数据集、跨语言嵌入、自动标点、可读性评估 |
| **多模态与跨模态情感/偏见检测** | 4（[3]、[5]、[6]、[13]） | 融合图像‑文本、声‑文跨模注意力、Span‑based结构预测 |
| **对话系统与信息检索** | 3（[12]、[19]、[24]） | 对话结构建模、开源对话PLM、In‑context learning |
| **生成式模型训练与评估** | 3（[7]、[22]、[25]） | 非确定性目标分布、信息‑熵解释、GPT‑3 在生物启发设计中的迁移 |
| **自监督语音表示与域适应** | 3（[16]、[17]、[18]） | 剪枝辅助域适应、任务‑感知剪枝、词混合‑GRU |
| **数据集与工具发布** | 4（[10]、[14]、[15]、[26]） | 大规模中文对话语音、轻量化域适应、规则‑Flat‑Lattice Transformer、跨设备联邦学习大模型 |
| **其他新颖方法** | 4（[20]、[21]、[25]、[26]） | k‑最近邻 NER、信息论视角的阅读结束效应、GPT‑3 生物‑工程类设计、联邦学习模型压缩 |

> **科普提示**：在自然语言处理（NLP）中，“预训练语言模型”（PLM）指的是在海量文本上先学习语言规律，再通过微调完成具体任务的模型。近年来，研究者把 PLM 与多模态（图像、语音）结合、在低资源语言上进行迁移、或通过自监督方式让模型更具通用性，已经成为主流趋势。

---

## 二、代表性方向深度拆解

### 1. 预训练语言模型的知识捕获与领域适配  

| 论文 | 核心贡献 | 方法要点 | 实验/数据 |
|------|----------|----------|-----------|
| **[1] How Pre-trained Language Models Capture Factual Knowledge? A Causal‑Inspired Analysis** | 首次用因果启发的量化方法评估 PLM 生成事实答案时依赖的词汇类型。发现模型更倾向使用“位置接近”和“高共现”词，而非真正的“知识关联”词；但后者的有效性更高。结论：PLM 在事实知识上依赖不充分的线索。 | 将候选词分为 three 类（knowledge‑dependent、positionally close、highly co‑occurred），统计它们对填空结果的贡献比例，进一步比较有效性。 | 采用典型的 cloze‑style 事实填空任务（如 “Dante was born in [MASK]”），对多个主流 PLM 进行分析。 |
| **[4] ESGBERT: Language Model to Help with Classification Tasks Related to Companies Environmental, Social, and Governance Practices** | 构建面向 ESG 领域的专属 PLM（ESGBERT），在 ESG 文本分类上显著提升准确率。 | 在大量 ESG 相关文本（报告、披露、10‑Q 等）上对 BERT 进行二次微调得到领域模型，再在具体 ESG 分类任务上微调。 | 与原始 BERT 与基线模型比较，在环境子任务上取得更高精度。 |

**共性**：两篇均围绕“PLM 在特定知识/领域的表现”展开，一篇从 **分析** 角度探究模型内部依赖，另一篇从 **改进** 角度通过领域微调提升任务表现。  

**差异亮点**  
- [1] 侧重方法论（因果分析），提供了评估 PLM 知识利用的度量框架，可用于后续模型诊断。  
- [4] 侧重应用，展示了领域特化预训练能够在实际金融/投资情境下提升 NLP 系统效能。

### 2. 低资源与多语言 NLP  

| 论文 | 目标语言/任务 | 新数据集 / 方法 | 关键结果 |
|------|----------------|----------------|----------|
| **[2] Bangla hate speech detection …** | 孟加拉语社交媒体仇恨言论分类（7 类） | 1D‑CNN 提取局部特征 → Attention‑based LSTM/GRU 解码器，注意力解码器最高 77% 准确率 | 7 425 条 Facebook 评论数据集 |
| **[6] M‑MELD: A Multilingual Multi‑Party Dataset for Emotion Recognition in Conversations** | 5 语言（英、希、波、法、西）情感对话识别 | 扩展 MELD 至多语言版，提出 DiscLSTM 融合序列与对话话语上下文 | 多语言基线均优于单模文本模型 |
| **[8] Effectiveness of text‑to‑speech pseudo labels …** | Maithili、Bhojpuri、Dogri 低资源语音 | 通过 TTS 合成的伪标签进行强制对齐，生成标注后用于 wav2vec 2.0 训练 | 开源数据+模型，验证可用于低资源 ASR |
| **[9] indic‑punct: …** | 11 种印度语言的标点恢复 & 逆文本归一化 | 基于 IndicBERT 的标点预测 + 手写 WFST 规则实现逆归一化 | 公开代码/数据，提升 ASR 输出可读性 |
| **[11] A bilingual approach … (karstology domain)** | 英语‑克罗地亚特定领域形容词抽取 | 词向量 + 语义相似度分析，评估形式与语义相似词 | 为术语构建提供新方法 |
| **[23] A Baseline Readability Model for Cebuano** | 菲律宾 Cebuano 可读性评估 | 手工特征 + multilingual BERT 嵌入 → Random Forest | 约 87% 综合指标，首次公开基线模型与数据 |

**共性**：均聚焦 **资源匮乏语言**，通过 **跨语言迁移**、**伪标签** 或 **轻量特征** 的方式提升任务表现。  

**创新点**  
- [2] 将注意力机制引入 encoder‑decoder 结构，首次在孟加拉语仇恨言论上报告 77% 准确率。  
- [6] 发布 **M‑MELD**，是首个覆盖 5 种语言的多方情感对话数据集，并提出可迁移的 DiscLSTM。  
- [8] 首创利用 TTS 生成的伪标签进行强制对齐，为低资源语言提供 **开放标注管道**。  
- [9] 将 **IndicBERT** 与 **WFST** 规则结合，实现 11 种语言的自动标点和逆归一化。  
- [23] 通过 **随机森林** 与手工特征达成较高可读性评估，打开了菲律宾语言可读性研究的大门。

### 3. 多模态情感/偏见检测  

| 论文 | 任务 | 跨模态融合方式 | 成果 |
|------|------|--------------|------|
| **[3] Misogynistic Meme Detection …** | 跨模态（图像+文字）辨别厌女 meme | 使用多种 transformer‑based 语言模型 + 预训练视觉模型，早期融合 | 在 SemEval‑2022 Task 5 两子任务上取得竞争性成绩，显著优于基线 |
| **[5] MMER: Multimodal Multi‑task Learning for Speech Emotion Recognition** | 语音情感识别（文本+声学） | 早期融合 + 跨模态自注意力，辅以三项辅助任务 | 在 IEMOCAP 上创 SOTA；大量消融实验验证各模块贡献 |
| **[13] A Character‑level Span‑based Model for Mandarin Prosodic Structure Prediction** | 中文 TTS 音系结构预测（文字层面） | 基于字符级 BERT + 自注意力编码器，Span 表示 + CKY 解码 | 在两个真实数据集上显著超越序列‑to‑序列基线；实现端到端字符到韵律标签的预测 |
| **[6]（同上）** | 对话情感识别（多语言） | 采用跨语言编码器 + DiscLSTM 统一序列与对话上下文 | 在多语言情感对话基准上优于多数单模态文本模型 |

**共性**：**早期融合**（将多模态信息在网络初层合并）和 **跨模态自注意力** 是提升多源信息利用的关键手段。  

**亮点**  
- [3] 将 **图像+文本** 的上下文信息通过多模态预训练模型统一建模，展示了在社会偏见检测中的可行性。  
- [5] 引入 **三个辅助任务**（如情感强度、情感类别等），强化主任务学习，使得模型在情感细粒度上更稳健。  
- [13] 利用 **Span‑based CKY** 解析思路，为中文韵律树预测提供了结构化概率解码方式，突破了传统 seq2seq 的误差累积问题。

### 4. 对话系统、信息检索与文本生成  

| 论文 | 研究重点 | 方法/模型 | 关键发现 |
|------|----------|-----------|----------|
| **[12] A survey of neural models for the automatic analysis of conversation** | 全面回顾神经对话分析模型（情感、对话行为等） | 综述 RNN‑Attention、Transformer、社会科学视角 | 强调对话的 **共建性**（co‑construction）应是模型未来关注点，为生成更自然对话提供方向 |
| **[19] PanGu‑Bot: Efficient Generative Dialogue Pre‑training from Pre‑trained Language Model** | 基于 PANGU‑alpha 的中文开放域对话生成 | 在大规模 PLM 基础上继续微调，对话质量、知识、Safety 三维评估 | 超越 CDIALGPT、EVA 系列；但仍在知识准确性与安全性上有改进空间 |
| **[24] Leveraging pre‑trained language models for conversational information seeking from text** | 过程文档中的信息抽取（对话式查询） | GPT‑3 原生模型 + 两种 **in‑context learning** 定制（概念定义、few‑shot 示例） | 展示了 GPT‑3 在少量示例下可完成增量问答，指出 **控制流关系** 仍是瓶颈 |

**共性**：均利用 **大规模预训练模型**（GPT‑3、PANGU‑alpha 等）进行 **少样本/对话式** 任务，体现了 “预训练 + 少量调优” 的趋势。  

**差异**  
- [12] 偏理论综述，提出 **对话共建** 为未来模型设计的核心概念。  
- [19] 提供完整的对话生成系统评测，关注 **质量‑知识‑安全** 三维指标。  
- [24] 侧重 **信息检索** 场景，展示 **in‑context learning** 能缓解训练数据匮乏的问题。

### 5. 生成式模型的概率‑质量关系与新应用  

| 论文 | 研究问题 | 方法论 | 实验结论 |
|------|----------|--------|----------|
| **[7] BRIO: Bringing Order to Abstractive Summarization** | 传统最大似然训练只聚焦单一参考，导致推理时分布偏差 | 通过 **非确定性目标分布**，对多个候选摘要根据质量分配概率质量 | 在 CNN/DailyMail (ROUGE‑1 = 47.78) 与 XSum (49.07) 上刷新 SOTA；概率估计更贴合摘要质量 |
| **[22] On the probability‑quality paradox in language generation** | 高概率文本不一定高质量，解释其信息论根源 | 将文本质量视为 **负对数概率** 与 **信息熵** 的接近度，提供实验验证 | 高质量文本的 信息量 更接近分布熵；为解码策略提供理论依据 |
| **[25] Generative Pre‑Trained Transformers for Biologically Inspired Design** | 用 PLM 桥接生物‑工程设计的类比生成 | 基于 GPT‑3 微调三类 “concept generator”，再微调评估模型判断跨域关联度 | 在轻量飞行汽车概念生成实验中，生成的 BID 概念表现出良好关联性与创新性 |

**共性**：三篇均围绕 **生成质量评估** 或 **生成任务的跨域迁移**，使用 **信息论** 或 **任务特化微调** 来解释或提升模型产出。

### 6. 自监督语音表示、剪枝与域适应  

| 论文 | 问题 | 方法 | 主要收益 |
|------|------|------|----------|
| **[16] PADA: Pruning Assisted Domain Adaptation for Self‑Supervised Speech Representations** | SSL 语音模型在目标域上易过拟合 | 在 OOD 预训练模型上 **剪枝**（Task‑Agnostic/Task‑Aware），提出 **Cross‑Domain Task‑Aware Pruning (CD‑TAW)** 后再微调 | 在 Switchboard 2 h 子集上相对 WER 降低 20.6%（无 LM） |
| **[17] Analyzing the factors affecting usefulness of Self‑Supervised Pre‑trained Representations for Speech Recognition** | 探索 SSL 预训练数据的域、语言、规模对低资源 ASR 的影响 | 多因素实验 + “继续预训练” 方案 | 预训练数据与目标任务越相似、数据量越大，ASR 性能提升显著；给出改进 SSL 泛化的建议 |
| **[18] Scientific and Technological Text Knowledge Extraction Method based on Word Mixing and GRU** | 从中文科技文献中抽取三元组（实体‑关系‑实体） | **词混合向量映射 + GRU + Self‑Attention** 的端到端联合抽取模型 | 在中文科技文本上提升抽取效果（相比传统 pipeline） |

**共性**：关注 **自监督语音/文本表示的跨域适应**，通过 **剪枝**、**继续预训练** 或 **混合特征** 的方式提升低资源或特定领域的任务表现。

### 7. 数据集、工具与训练效率提升  

| 论文 | 贡献 | 关键特性 |
|------|------|----------|
| **[10] Open Source MagicData‑RAMC** | 180 h 标注中文对话语音，15 个领域，提供说话人时间戳、话题标签 | 支持 ASR、说话人分离、主题检测、TTS 等多任务实验 |
| **[14] Domain Adaptation for Sparse‑Data Settings: What Do We Gain by Not Using BERT?** | 对比多种 **小数据** 任务下的模型（含非 BERT 方法），指出 **轻量模型** 训练速度可快 175 K 倍，且性能损失有限 | 为资源受限环境提供 **成本‑效益** 指南 |
| **[15] An End‑to‑end Chinese Text Normalization Model based on Rule‑guided Flat‑Lattice Transformer** | 将 **规则** 融入 **Flat‑Lattice Transformer**，实现端到端中文文本归一化 | 发布首个大规模中文文本归一化数据集，显著提升准确率 |
| **[26] Scaling Language Model Size in Cross‑Device Federated Learning** | 通过 **部分模型训练、量化、通信高效优化器** 等技术，在跨设备联邦学习中成功训练 21 M 参数 Transformer 与 20
