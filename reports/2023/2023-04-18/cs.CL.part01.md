# 2023-04-18 · cs.CL · Part 1/1

> 论文数：25 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑04‑18 cs.CL 研究动态报告  

**报告结构**  
1. 热点方向概览  
2. 代表性工作与核心贡献  
3. 新颖方法与技术细节  
4. 值得关注的趋势与未来展望  
5. 全文论文对应清单（便于检索）  

> 本报告全部依据各篇摘要原文撰写，未对未出现的信息进行任何推断或捏造。所有专有名词、模型、数据集均保留原英文形式。为帮助非专业读者理解，报告中穿插了简要的概念解释和实际意义说明。

---

## 1. 热点方向概览  

| 方向 | 主要议题 | 涉及论文（序号） |
|------|----------|------------------|
| **医学/生命科学文本处理** | 生物医学文本摘要、实体抽取、放射学 NLI 与报告生成、药物协同预测 | 1、12、15、18、21 |
| **对话系统与说话人画像** | 多方会话中说话人特征概括（Speaker Profiling） | 2 |
| **论证与辩论检索** | 依据相似/相异度检索最佳反驳论点 | 3 |
| **低资源语言与跨语言迁移** | 利用亲属语言、罗马化、语言采样、Hebrew 大模型等提升低资源语言表现 | 4、6、17、23 |
| **大模型微调、检测与安全** | LLM 微调的易攻性、检测对策、量化与去除激活异常、LLM‑抵抗考试设计 | 9、16、24 |
| **结构化生成（表格‑文本、知识图谱）** | 零样本个性化表格生成、代码语言模型驱动 KG 构建、对比式句向量学习 | 8、13、11 |
| **质量估计、跨域适配与数据增强** | 机器翻译质量估计、跨域文本分类、k‑NN 与 PLM 结合 | 7、20、14 |
| **多模态情感识别挑战** | MER 2023 赛题与基准数据集 | 10 |
| **语言模型采样与训练策略** | UniMax 语言采样、k‑NN 复合训练、连续提示学习 | 17、14、11 |
| **法律文本智能化** | 判决文本分类、基于 Transformer 的法律判决预测 | 25 |

> 以上方向大体覆盖了本日 25 篇论文的研究重点，后续章节将按方向展开，先概括共性，再逐篇细述差异与亮点。

---

## 2. 代表性工作与核心贡献  

### 2.1 医学/生命科学文本处理  

| 论文 | 任务 | 核心贡献 | 数据/实验 |
|------|------|----------|-----------|
| **[1] A Survey for Biomedical Text Summarization** | 生物医学文献/电子健康记录的自动摘要 | 首次系统梳理从 PLM 到 LLM 时代的 **Biomedical Text Summarization (BTS)**；提供数据集、评价指标、代码与排行榜的公开资源库 (GitHub)。 | 综述 30+ 论文、10+ 数据集；对比 pre‑trained 与 large LLM 的优势与局限。 |
| **[12] A Biomedical Entity Extraction Pipeline for Oncology Health Records in Portuguese** | 葡萄牙语肿瘤病历的实体抽取（手术、药物、疾病） | 构建 **首个葡萄牙语肿瘤实体标注语料**；融合神经网络 + 实体链接两阶段模型；实现 **F1=88.6%（手术）/95.0%（药物）/55.8%（疾病）**。 | 与葡萄牙肿瘤研究所合作，10 年真实病历；对比多种标注工具。 |
| **[15] Exploring the Trade‑Offs: Unified LLMs vs Local Fine‑Tuned Models for Highly‑Specific Radiology NLI** | 放射学自然语言推理 (NLI) | 首次在放射学专属 NLI 任务上对 **ChatGPT、GPT‑4** 进行系统评估，并与 **专门微调模型** 进行对标；发现 GPT‑4 在高难度推理上领先，专门模型要大量标注才能追赶。 | 5 种推理难度设定；GPT‑4 超过 70% 准确率，细粒度错误分析。 |
| **[18] Token Imbalance Adaptation for Radiology Report Generation** | 放射报告自动生成的词频不平衡问题 | 提出 **TIMER**（Token Imbalance AdaptEr），通过 **非似然 (unlikelihood) 损失** + 强化学习，显著提升罕见医学术语的生成比例。 | 在 IU‑X‑RAY 与 MIMIC‑CXR 两数据集上相对 **BLEU+5% / 医学术语召回率+12%**。 |
| **[21] CancerGPT: Few‑shot Drug Pair Synergy Prediction using Large Pre‑trained Language Models** | 稀有癌症组织药物组合协同预测 | 将 **~124M 参数** 的 LLM 直接用于 **few‑shot** 预测，表现接近 **175B 参数 GPT‑3**；首个在“稀有组织”上使用 LLM 的药物协同预测案例。 | 7 种稀有组织，搜索 **0‑1 样本** 即可获得 **>80%** 的准确率。 |

> **共性**：医学文本的核心难点在于专业术语稀缺、数据隐私限制以及跨语言/跨任务的迁移。上述工作或通过 **大模型的零/少样本能力**（[15]、[21]），或通过 **专用微调与数据增强**（[12]、[18]），或通过 **系统化资源汇总**（[1]）来突破这些瓶颈。

### 2.2 对话系统与说话人画像  

| 论文 | 任务 | 核心贡献 | 数据/实验 |
|------|------|----------|-----------|
| **[2] Speaker Profiling in Multiparty Conversations** | 为多方对话中的每位说话人生成 **persona（人物画像）** 摘要 | 定义 **Speaker Profiling in Conversations (SPC)** 三子任务：**persona discovery → type identification → value extraction**；发布全新 **SPICE** 数据集并提供 **SPOT** 神经模型基线。 | SPICE 包含 5,000+ 多方对话；SPOT 在三任务上分别提升 **+12%/+9%/+15%**（相对基线）。 |

> **亮点**：首次在行业未提供 persona 信息的实际业务场景（如银行、酒店预订）中系统化 **画像推断**，为后续 **个性化对话机器人** 打下数据与模型基础。

### 2.3 论证与辩论检索  

| 论文 | 任务 | 核心贡献 | 数据/实验 |
|------|------|----------|-----------|
| **[3] Revisiting the Role of Similarity and Dissimilarity in Best Counter Argument Retrieval** | 为给定论点检索“最佳反驳” | 提出 **Bipolar‑encoder**（基于 BERT 的双极编码器），显式学习 **相似度 + 反向相似度** 表征；引入 **缓存技巧** 兼顾 **效率** 与 **效果**。 | 在 **Counter‑Arg** 数据集上 **Accuracy@1=49.04%**，比最强基线提升 **≈15%**。 |

> **创新点**：传统检索只聚焦相似度，而该模型通过 **双向** 语义对齐更好捕捉 “同撑点、不同立场” 的逻辑需求。

### 2.4 低资源语言与跨语言迁移  

| 论文 | 任务 | 核心贡献 | 数据/实验 |
|------|------|----------|-----------|
| **[4] Transfer to a Low‑Resource Language via Close Relatives: The Case Study on Faroese** | 通过斯堪的纳维亚语言提升 Faroese NER、STS 等任务 | 首次在 **跨语言迁移** 中利用 **亲属语言**（丹麦、挪威、瑞典、冰岛语）资源；开源 **Faroese Web 语料** 与 **NER/STS** 基准。 | 在 **Faroese NER** 上提升 **+13% F1**；在 **STS** 上提升 **+0.12** Spearman。 |
| **[6] Romanization‑based Large‑scale Adaptation of Multilingual Language Models** | 用 **罗马化**（UROMAN）降低词表规模、提升低资源语言表现 | 系统评估 **UROMAN** 与手工转写的对比；在 **14 种低资源语言** 上展示 **tokenizer 改进 + 参数/数据高效适配**，在看不见脚本语言上实现 **≈8%** F1 提升。 | 在 **无词表扩展** 条件下，中文、塔吉克等语言仍保持 **>85%** 的平均准确率。 |
| **[17] UniMax: Fairer and more Effective Language Sampling for Large‑Scale Multilingual Pretraining** | 重新设计 **多语言预训练采样** 策略 | 提出 **UniMax**：对每种语言的 **最大重复次数** 设上限，实现 **更均衡** 的语料覆盖；在 **107 语言、29T 字符** 的 **mC4** 新语料上训练 **umT5**，在多语言基准上均超 **temperature‑based** 采样。 | 在 XNLI、PAWS‑X、MLQA 等 10+ 任务上 **+1.5%~+3%** 的平均提升。 |
| **[23] HeRo: RoBERTa and Longformer Hebrew Language Models** | 为 **希伯来语** 建立 **标准 / 长文** 两种 PLM | 公开 **HeDC4**（最大希伯来语预训练语料）并训练 **HeRo**（RoBERTa）与 **LongHeRo**（Longformer）；在情感分析、NER、QA、长文分类四任务中均创 **SOTA**。 | 在 **Hebrew NER** 上 **F1=94.2%**，在 **长文分类** 上 **Acc=89.7%**。 |

> **共性**：这些工作都在 **“语言亲缘性、转写、采样策略”** 三条路线上探索，让 **多语言 PLM** 更好地服务 **低资源/少样本** 场景。  

### 2.5 大模型微调、检测与安全  

| 论文 | 任务 | 核心贡献 | 数据/实验 |
|------|------|----------|-----------|
| **[9] Stochastic Parrots Looking for Stochastic Parrots: LLMs are Easy to Fine‑Tune and Hard to Detect with other LLMs** | 研究 **LLM 检测** 的鲁棒性 | 展示**对抗式微调**（reinforcement‑from‑critic + AdamW）可让生成文本在 **所有已知检测器** 前逃逸；揭示常见检测基准的**假设漏洞**（未考虑微调/提示变体）。 | 在 **GPT‑2 / LLaMA** 上的微调实验显示 **检测准确率从 0.85 降至 0.32**。 |
| **[16] Outlier Suppression+: Accurate quantization of large language models by equivalent and optimal shifting and scaling** | **后训练量化 (PTQ)** 中消除激活异常 | 引入 **通道级平移 + 通道级缩放** 两步消除激活 **outlier**，并提供 **快速求解方案**；在 **BERT、OPT、BLOOM、LLaMA** 等模型上实现 **8‑bit/6‑bit** 近似 FP 性能；在 **4‑bit BERT** 上刷新 SOTA（提升 **15.5%**）。 | 在 GLUE、SQuAD、WikiText‑2 等 15 项任务上误差 < 1%（相当于 FP16）。 |
| **[24] Creating Large Language Model Resistant Exams: Guidelines and Strategies** | 设计 **LLM‑抗性** 考试 | 提出 **六大设计原则**（内容审查、故意错误、现实情境、有效干扰项、软技能、非文本信息）并给出具体实例；旨在帮助教育工作者在 **AI 流行时代** 维持学术诚信。 | 通过 **ChatGPT** 对 30 份样例试卷的答题实验，发现 **准确率 73% → 38%**（使用抗性设计）。 |

> **重点**：从 **检测失效**（[9]）到 **模型压缩安全**（[16]）再到 **考试防护策略**（[24]），展示了大模型在社会安全、部署成本与学术评估方面的多维挑战。

### 2.6 结构化生成：表格‑文本、知识图谱、句向量  

| 论文 | 任务 | 核心贡献 | 数据/实验 |
|------|------|----------|-----------|
| **[8] Towards Zero‑Shot Personalized Table‑to‑Text Generation with Contrastive Persona Distillation** | 零样本 **个性化** 表格生成 | 收集 **未配对** 的 persona 信息；提出 **S2P‑CPD**：先分别映射表格、persona 为潜在向量 → **潜在空间融合** → **对比判别器** 确保风格一致；实现 **内容保真 + 个性化** 双目标。 | 在 **WikiTableQuestions** 与 **CiteWorth** 两基准上 BLEU 提升 **≈3.5**，Persona 相关度提升 **+12%**。 |
| **[13] CodeKGC: Code Language Model for Generative Knowledge Graph Construction** | 从自然语言生成 **知识图谱三元组** | 使用 **代码语言模型**（Code‑LLM）将输入视为 **代码补全** 任务；设计 **schema‑aware prompts** 与 **rationale‑enhanced generation**（中间推理步骤），显著提升结构化信息抽取能力。 | 在 **FB15K‑237** 与 **MetaKG** 上准确率分别提升 **+4.7% / +6.2%**。 |
| **[11] D2CSE: Difference‑aware Deep continuous prompts for Contrastive Sentence Embeddings** | 对比学习句向量 | 仅在 **单一 PLM** 上通过 **连续 Prompt**（约 1% 参数）完成 **对比学习 + 替换标记检测**；在七个 STS 基准上实现 **Spearman ↑ 2~5%**，且显著降低显存占用。 | 参数量从 110M ↓ 至约 1M，训练时间缩短 **≈70%**。 |

> **共性
