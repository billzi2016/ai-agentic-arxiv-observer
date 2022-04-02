# 2022-04-01 · cs.CL · Part 1/1

> 论文数：30 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑04‑01  cs.CL 当日研究动态报告**  
（共 30 篇论文，本文依据所有摘要，严格不增删信息，尽量完整呈现每篇工作的核心贡献、方法亮点、实验场景与数据集，并对同类研究进行归纳比较，帮助非专业读者快速把握当前热点与发展趋势）

---  

## 一、热点概览  

| 研究方向 | 主要议题 | 代表性工作（篇号） |
|----------|----------|-------------------|
| **语音识别与声学建模** | 儿童语音、低资源语言、CTC‑based 强鲁棒训练、语言模型 rescoring、无标签数据微调 | 1、3、4、5、7、11、14、25 |
| **医学文本生成与评估** | 放射影像报告摘要、临床试验效果预测、咨询记录生成与评测、公开医学对话数据集 | 6、10、12、20 |
| **语言模型少样本学习 & Prompt 机制** | 对比学习式 Prompt 调优、无人工标注 Prompt、对比学习增强的自监督 | 2 |
| **跨域/跨平台信息抽取** | 文档级关系抽取、关系抽取的非实体线索、网络暴力跨平台检测、假新闻知识增强 | 8、13、21 |
| **知识与结构引入的语言理解** | 语义图、图神经网络、图增强对比学习、语法信息显式注入、句法图 Transformer、层次化对比学习 | 6、8、16、29、30 |
| **模型压缩与高效推理** | 结构化剪枝、特征结构蒸馏、无标签数据微调、数据增强 (CipherDAug) | 14、18、28、26 |
| **情感、情绪、情绪识别** | 语音情感识别对语言信息的利用、情感模型的语言特征探测 | 17 |
| **生成式任务的解码与不确定性** | CTC 中间预测条件化、CTC 推理改进、序列‑to‑‑序列不确定性分析 | 3、4、5、22 |
| **对话式 QA 与检索** | 开放域对话式问答、多方面改进、层次化学习 | 9、24 |
| **多任务学习与主动学习** | 论证结构抽取、流式 SLU、端到端 RNN‑T、主动学习标注效率 | 25、27 |

> **趋势一**：在 **CTC‑based ASR** 中，研究者逐渐从单纯的声学模型改进转向 **中间预测的噪声增强、条件化与多轮推理**（3、4、5），以提升对删除/插入/替换错误的鲁棒性。  
> **趋势二**：**少样本学习** 正在摆脱人工 prompt 的依赖，利用 **对比学习** 与 **连续 Prompt 编码**（2）实现端到端的 few‑shot 调优。  
> **趋势三**：**医学文本** 生成与评估进入“自动化+可解释”阶段，除了使用 **图神经网络 + 对比学习** 进行放射报告摘要（6），还出现 **多文档摘要+分类** 预测临床试验有效性（10）以及 **真实医生评测** 与自动度量对齐的工作（20）。  
> **趋势四**：**模型压缩** 方向不再只依赖蒸馏，**结构化剪枝**（18）与 **特征结构蒸馏**（28）在保持精度的同时实现 10 倍以上的加速；同时 **无标签数据在微调阶段的利用**（14）成为降低预训练成本的可行路径。  
> **趋势五**：**跨平台/跨域信息抽取** 越来越关注 **非实体线索** 与 **平台特异性噪声**，分别在文档关系抽取（8）与网络暴力检测（13）中得到验证。  

---  

## 二、详细工作拆解  

### 1. 语音识别与声学模型（ASR）  

| 篇号 | 题目 | 任务/数据集 | 方法核心 | 实验效果 |
|------|------|-------------|----------|----------|
| **1** | *Filter-based Discriminative Autoencoders for Children Speech Recognition* | 儿童语音识别（CMU Kids）以及英式口音 PF‑STAR 域适应 | 将 **说话人信息 + 音高特征** 作为辅助输入送入 **编码器**，生成更纯净的音素嵌入；解码器利用相同辅助信息重构声学特征；训练同步最小化 **ASR 损失 + 重构误差** | 相比基线 WER 下降 7.8%（相对），在 PF‑STAR 上同样取得优势 |
| **3** | *InterAug: Augmenting Noisy Intermediate Predictions for CTC‑based ASR* | CTC‑based ASR（自监督声学编码器） | 在 **自条件 CTC** 框架内，将 **错误的中间预测**（通过 **特征空间 & token 空间噪声增强**）喂给后续层，迫使网络学习 **纠错**；通过多次噪声‑纠正循环实现 **迭代细化**，无需额外解码器 | 在模拟删、插、替错误的实验中显著提升鲁棒性，使基线模型得到进一步提升 |
| **4** | *Alternate Intermediate Conditioning with Syllable‑level and Character‑level Targets for Japanese ASR* | 日语口语识别（Corpus of Spontaneous Japanese） | 引入 **音节层** 与 **字符层** 两种中间预测，利用 **Self‑conditioned CTC** 让上层在 **音节‑字符双向交互** 中获得条件信息，缓解汉字“一对多/多对一”映射问题 | 超越传统多任务和 Self‑conditioned CTC，取得显著改进 |
| **5** | *Better Intermediates Improve CTC Inference* | CTC 推理（LibriSpeech） | 将 Self‑conditioned CTC 形式化为 **潜在中间预测的概率模型**；提出 **beam‑search 搜索中间** 与 **多轮条件** 两种推理方式，使中间结果更精准 | 在 test‑clean / test‑other 上相对提升 3% / 12% |
| **7** | *Effect and Analysis of Large‑scale Language Model Rescoring on Competitive ASR Systems* | Conformer‑Transducer 基线 ASR （近 SOTA） | 将 **GPT‑2 / BERT / RoBERTa** 作为 **N‑best 重打分器**；研究 **双向性、预训练、领域微调、上下文增强** 对性能的贡献，进行词汇层面分析 | 各组件均带来一致性提升，验证 LLM 在最强基线上的增益潜力 |
| **11** | *Text‑To‑Speech Data Augmentation for Low Resource Speech Recognition* | Quechua（粘着语、低资源） | 两步生成：① 用 **seq2seq** 生成 **合成文本**；② 用 **TTS** 生成 **合成语音**；将合成对加入训练 | 结合合成文本 & 语音后，WER 改善 8.73% |
| **14** | *WavFT: Acoustic model finetuning with labelled and unlabelled data* | Gujarati、Bengali 低资源语音 | 在微调阶段加入 **未标注语音**；目标为 **交叉熵 + 对比损失**（学习上下文声学表示） | 对 Gujarati / Bengali 分别实现 11.2% 与 9.19% 的相对 WER 降低 |
| **25** | *Multi‑task RNN‑T with Semantic Decoder for Streamable Spoken Language Understanding* | 大规模 SLU（业界数据 + FSC） | **流式多任务 Transducer**：在同一模型中 **自回归预测 ASR 与 NLU**，语义解码器融合已预测的 **word‑pieces 与 slot tags**，实现端到端、低时延 | 在 ASR 与 NLU 两项指标上均优于传统两阶段 E2E SLU |

> **研判**：从 **声学特征过滤**（1）到 **噪声中间预测**（3、4、5）再到 **语言模型二次打分**（7）与 **未标注数据微调**（14），ASR 社区正从“改进声学模型”转向“利用中间信息、跨模态与大规模语言理解”。  

### 2. 医学与临床文本处理  

| 篇号 | 题目 | 任务/数据集 | 方法亮点 | 实验结论 |
|------|------|-------------|----------|----------|
| **6** | *Graph Enhanced Contrastive Learning for Radiology Findings Summarization* | 放射影像报告摘要（OpenI、MIMIC‑CXR） | 将 **原始检验文字** 编码后构建 **实体 + 依存树图**；使用 **GNN** 捕捉词间关系；加入 **对比学习**（正样本＝遮蔽非关键词，负样本＝遮蔽关键词）强化关键词表示 | 在两大数据集上显著提升 impression 生成质量 |
| **10** | *Predicting Intervention Approval in Clinical Trials through Multi‑Document Summarization* | 临床试验有效性预测（自建数据集，包含试验 + 关联 PubMed 摘要） | 步骤：① 抽取所有相关 PubMed 摘要 → ② 自动抽取 **证据句** → ③ 基于证据句生成 **短摘要** → ④ 用 **BERT 分类器** 预测干预有效性 | 通过摘要压缩提升预测准确率，验证多文档摘要在临床决策中的潜力 |
| **12** | *PriMock57: A Dataset Of Primary Care Mock Consultations* | 医生‑患者对话（57 条模拟咨询） | 公开 **音频 + 逐句转录 + 诊疗笔记**，提供高质量基准用于 **医学对话 ASR** 与 **笔记生成** | 为医学语音/文本研究突破数据隐私壁垒提供重要资源 |
| **20** | *Human Evaluation and Correlation with Automatic Metrics in Consultation Note Generation* | 医学笔记生成质量评估（基于 PriMock57） | 5 位临床医生完成 **听写 → 手写 → 自动生成笔记的后编辑**，并抽取全部错误；随后分析 **18 种自动评价指标** 与人类判断的相关性 | **字符级 Levenshtein 距离** 与人工评分相关性最高，甚至超过 BERTScore 等模型指标，提醒评估社区关注更简单的字符级度量 |

> **研判**：医学文本任务正从 **单一生成**（6、10）走向 **数据完整评估**（20），并通过 **公开模拟数据**（12）降低隐私壁垒。对比学习与图结构在医学报告摘要中的结合展示了“知识驱动”生成的可行路径。  

### 3. 少样本学习与 Prompt 调优  

| 篇号 | 题目 | 任务/数据集 | 创新点 |
|------|------|-------------|--------|
| **2** | *Making Pre‑trained Language Models End‑to‑end Few‑shot Learners with Contrastive Prompt Tuning* | 信息检索（IR）系统中的语言理解任务 | **CP‑Tuning**：完全端到端的 **连续 Prompt 编码**（无需手工设计 Prompt/Verbalizer）；引入 **成本敏感对比学习**，通过对易/难样本赋予不同权重，实现 **类映射的自动化** 与 **Prompt 的任务不变性**；在多个 PLM 与 IR 任务上均优于现有方法 |

> **研判**：该工作标志着 **Prompt 技术** 正在从“手工撰写”向 **自动学习、对比驱动** 迁移，降低了实际部署的工程成本。  

### 4. 跨域/跨平台信息抽取  

| 篇号 | 题目 | 任务 | 方法 |
|------|------|------|------|
| **8** | *NC‑DRE: Leveraging Non‑entity Clue Information for Document‑level Relation Extraction* | 文档级关系抽取（多句实体间关系） | 将 **Encoder‑Decoder** 框架视为 **预训练语言模型 + GNN**；新增 **Decoder‑to‑Encoder attention** 以引入 **非实体线索词**（不是实体提及却提供重要线索） |
| **13** | *Cyberbullying detection across social media platforms via platform‑aware adversarial encoding* | 跨平台网络暴力检测（3 大平台） | 基于 **Transformer + 对抗学习**，利用 **未标注的源/目标平台数据** 学习 **平台共通表征**，同时抑制平台特有偏差；在 BERT 与 RoBERTa 上验证效果 |
| **21** | *Evaluation of Fake News Detection with Knowledge‑Enhanced Language Models* | 假新闻检测（LIAR、COVID‑19） | 将 **Wikidata** 作为外部知识库，引入 **知识增强模块**（多种集成方式）到 PLM；在 LIAR 上显著提升准确率，而在 COVID‑19 上因 KB 时效性不足表现一般 |

> **研判**：信息抽取正从 “只看实体” 转向 **利用非实体线索**（8）与 **平台/领域外部知识**（13、21），说明 **跨域鲁棒性** 与 **知识融合** 成为提升模型通用性的关键。  

### 5. 知识/结构驱动的语言理解  

| 篇号 | 题目 | 任务 | 关键技术 |
|------|------|------|----------|
| **6**（前已提） | … | 放射报告摘要 | 图神经网络 + 对比学习 |
| **16** | *Automatic Biomedical Term Clustering by Learning Fine‑grained Term Representations* | 生物医学概念聚类（BIOS 知识图） | **CODER++**：在对比学习中引入 **动态硬正/负样本**，提升对细微文本差异的敏感度 |
| **29** | *COOL, a Context Outlooker, and its Application to Question Answering and other NLP Tasks* | 各类 NLP（包括 QA） | **Outlook Attention**（局部注意）增加 **词邻近与对偶约束**；在多个 Transformer 基础模型上提升表现 |
| **30** | *Syntax‑informed Question Answering with Heterogeneous Graph Transformer* | 问答（SQuAD） | 将 **依存+成分句法图** 编码为 **异构图**，再用 **Heterogeneous Graph Transformer** 融合到预训练语言模型中；在 BERT 基线上
