# 2021-04-18 · cs.CL · Part 1/1

> 论文数：71 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑04‑18 cs.CL 每日研究动态报告**  
（共 71 篇论文，全文基于摘要信息撰写，未加入任何推断或臆造）

---

## 1. 本日研究热点概览

| 热点方向 | 代表性工作（论文编号） | 主要贡献 |
|---------|---------------------|----------|
| **多模态/视觉‑语言偏见与数据** | 1、2、63 | ① 揭示 **VL‑BERT** 中的性别偏见（1） ② 发布 **SIMMC 2.0**、**LayoutXLM** 两大沉浸式对话/文档多模态数据集（2、63） |
| **领域‑特化预训练** | 4、34、55、64、68 | 法律任务 **CaseHOLD** 与域预训练收益（4） ② 零‑shot 跨语种 NMT **SixT**（34） ③ 对比学习提升 OOD 检测（55） ④ 自动发现掩码策略的中间预训练研究（64） ⑤ 医疗笔记摘要的注意力模型（68） |
| **模型可解释性 / 偏见检测** | 6、15、25、43、47、55、57、71 | 分布式 NLI 预测人类判断分布（6） ② 位置解耦注意力 **DIET**（15） ③ 角色/人口属性偏见分析 **UnitPersonaBias**（25） ④ 敏感度/稳定性新指标（43） ⑤ 隐私感知评价指标（47） ⑥ OOD 检测对比学习（55） ⑦ 流式 MT 延迟评估（57） ⑧ 对话澄清的标注方案（71） |
| **Prompt / 参数效率 / 轻量化** | 12、15、18、23、30、40、44、51、58 | **软提示（Prompt Tuning）** 随模型规模提升而接近全模型微调（12） ② 更快的 **DIET** 位置编码（15） ③ **REALM++** 在无需结构改动的情况下提升 5.5% QA 准确率（18） ④ 低资源语言 **AmericasNLI** 零‑shot表现极差（23） ⑤ **CEAR** 用 BERT 跨实体注意力提升 KBC（30） ⑥ 只微调 **Cross‑Attention** 即可完成 MT 迁移（40） ⑦ **Prompt‑order** 敏感性的自动检测方法（44） ⑧ **CATs** 通过自适应层止点实现统一的推理加速（51） |
| **生成任务的鲁棒性与评估** | 8、17、22、32、41、49、59、60、66 | 合成对抗 QA 数据提升 3.7 F1（8） ② Token‑级、无参考的 **HaDes** 幻觉检测基准（17） ③ 概念保留框架 **EDE**（22） ④ 生成式上下文对选择强化多跳 QA（32） ⑤ **Natural Instructions** 展示跨任务指令学习（41） ⑥ 细粒度 RL 奖励改进关键短语生成（49） ⑦ **ParaPattern** 无监督生成自然语言推理步骤（59） ⑧ **GPT3Mix** 通过大模型混合生成增强文本（60） ⑤ **Grounded language learning** 通过搜索交互实现语义组合（66） |

从整体上看，**“多模态+偏见”**、**“大规模预训练的领域适配”**、**“Prompt/软提示的规模效应”**、以及**“生成式任务的鲁棒评估”** 成为当天最活跃的研究主题。

---

## 2. 关键数据集与基准

| 数据集 | 论文编号 | 任务/场景 | 规模/亮点 |
|--------|----------|----------|-----------|
| **SIMMC 2.0** | 2 | 沉浸式任务导向对话（购物） | 11 K 对话、117 K utterances、基于逼真 3D 场景 |
| **CaseHOLD** | 4 | 法律案件关键持有判定（多选） | 53 K+ 题目，BiLSTM 基线 F1≈0.4 |
| **HaDes** | 17 | Token‑级幻觉检测（无参考） | 通过 Wikipedia 片段扰动得到的标注集 |
| **PaCo** | 19 | 常识前置条件推理 | 12.4 K 前置条件，构建 3 种评估任务 |
| **Giza++‑Enhanced** | 20 | 词对齐低/高资源场景 | 在 Ro‑En、De‑En、En‑Fr 上分别提升 8.5/10.9/12 AER |
| **News‑Hashtag** | 21 | 微博标签生成（检索‑生成） | 用新闻检索器作为检索器，显著提升 |
| **AmericasNLI** | 23 | XNLI 扩展到 10 种美洲土著语言 | 零‑shot表现仅 38.6% |
| **GooAQ** | 24 | 多样答案类型的开放 QA（5 M 问题） | 包含短文本、长文本、结构化集合等 |
| **DCH‑2** | 33 | 中英双语客服对话，含多标注 | 4 390 对话，19/20 标注者 |
| **MLQuestions** | 50 | 领域自适应的 UDA 数据集（ML & Bio） | 35 K 未对齐问句、50 K 未对齐段落、3 K 对齐对 |
| **XFUND** | 63 | 多语言视觉文档理解 | 7 语言、手工标注键值对 |
| **SciCo** | 53 | 科学概念层次跨文档共指 | 3×ECB+规模，专门的层次共指标注 |
| **Natural Instructions** | 41 | 61 种任务指令 + 193 k 示例 | 统一任务描述，跨任务评估基准 |
| **C4（文档分析）** | 35 | 大规模网页爬取语料的元数据分析 | 揭示专利/军方、机器翻译等噪声来源 |

这些数据集为后续 **多模态对话、法律推理、跨语言转移、生成式鲁棒性** 等方向提供了标准评测平台，预计将在 2021–2022 年继续产生大量下游工作。

---

## 3. 模型创新与方法突破

### 3.1 多模态与视觉‑语言模型

| 论文 | 核心方法 | 发现 / 贡献 |
|------|----------|-------------|
| **1** “Worst of Both Worlds” | 将文本偏见分析方法扩展至 **VL‑BERT**，通过受控案例展示模型倾向强化性别刻板印象而非真实视觉描述 | 首次系统性证实视觉‑语言预训练模型的跨模态偏见叠加效应 |
| **2** “SIMMC 2.0” | 两阶段对话模拟 + 人工改写，生成多样指代表达；提供四个基准任务（对话状态追踪、属性检索等） | 为沉浸式多模态对话研究奠定实验基础 |
| **63** “LayoutXLM” | 对文本、版面、图像三模态进行跨语言预训练；在新建 **XFUND** 上显著超越 mT5 等 SOTA | 首个对 **7 种语言** 的视觉文档理解统一建模，展示跨语言多模态的潜力 |

### 3.2 领域‑特化预训练与跨语言迁移

| 论文 | 任务 | 预训练策略 | 关键结果 |
|------|------|------------|----------|
| **4** “When Does Pretraining Help?” | 法律案例持有判定（CaseHOLD）等 3 项法律任务 | 在 3.5 M 法律判决上进行 **domain‑pretraining**（自定义词表） | 在 CaseHOLD 上提升 F1 7.2%（相当于 BERT 的 12%） |
| **34** “SixT” | 零‑shot NMT（任意 → English） | 使用 **Multilingual Pretrained Encoder**（如 XLM‑R）＋两阶段训练 + 位置解耦 encoder / 容量增强 decoder | 平均提升 7.1 BLEU，优于 mBART、CRISS、m2m‑100 |
| **55** “Contrastive OOD Detection” | OOD 检测 | 对预训练 Transformer 加 **对比损失**，随后使用 **Mahalanobis** 距离 | 接近 100% 检测准确率，显著优于传统基准 |
| **64** “Masking Policies” | 中间预训练 (MLM) 的掩码策略优化 | 通过直接监督或元学习自动发现最优掩码 | 在 TriviaQA 等 9 项任务上超越手工掩码（如实体掩码） |

### 3.3 参数效率、压缩与稀疏化

| 论文 | 方法 | 实验/效果 |
|------|------|----------|
| **7** “From Fully Trained to Fully Random Embeddings” | 仅保留少量任务‑特定信息的 **部分随机嵌入**，实现 5.3× 参数压缩 | 在 EN→DE/FR NMT 上，性能跌幅可忽略，部分模型甚至击败 SOTA |
| **10** “Rethinking Network Pruning” | **Knowledge‑aware Sparse Pruning** 在 pre‑train‑fine‑tune 流程中保留关键信息 | 在 GLUE 上实现 20× 权重/FLOPs 压缩，几乎无精度损失 |
| **12** “The Power of Scale for Parameter‑Efficient Prompt Tuning” | **软提示（Prompt Tuning）** 随模型规模放大而逼近全模型微调 | 在 T5‑XXL（>10B）上，差距几乎消失，且迁移鲁棒性提升 |
| **40** “Cross‑Attention is All You Need” | 仅微调 **Cross‑Attention** 参数实现语言对迁移 | 与全模型微调效果相近，减少灾难性遗忘并降低存储需求 |
| **51** “Confident Adaptive Transformers (CATs)” | 在中间层加入 **预测头** 与 **一致性分类器**，依据置信度提前终止计算 | 在 4 项任务上实现 2‑3× 推理加速，且通过 **conformal prediction** 保证一致性上界 |

### 3.4 Prompt / 指令学习与 Few‑Shot 适配

| 论文 | 关键思路 | 成果 |
|------|----------|------|
| **44** “Fantastically Ordered Prompts” | 通过 **entropy** 统计在人工生成的 “伪开发集” 上挑选高效示例顺序 | 在 11 项文本分类任务上提升 13% 相对性能 |
| **41** “Cross‑Task Generalization via Natural Language Instructions” | 收集 61 项任务的 **人类指令** 与示例，使用生成式 PLM 进行指令驱动的跨任务学习 | 引入指令后，在未见任务上提升约 19%，但仍距上限有显著差距 |
| **62** “CrossFit” | 定义 **few‑shot cross‑task学习基准**，提供 160 项统一 Text‑to‑Text 任务 | 实验证明上游任务选择极大影响下游 few‑shot 表现，开启系统化任务迁移研究 |
| **58** “SimCSE” | **对比学习**（dropout 作为噪声）得到高质量句向量，监督版加入 NLI 正负样本 | 在 STS 基准上分别提升 4.2%（无监督）和 2.2%（监督） |

### 3.5 生成式任务的鲁棒性与评估

| 论文 | 目标 | 方法亮点 |
|------|------|----------|
| **8** “Improving QA Robustness with Synthetic Adversarial Data” | 用合成对抗数据提升 QA 对人类攻击的鲁棒性 | 生成‑筛选管线将少量人工对抗示例扩展至规模化，实现 3.7 F1 提升，且人类攻击成功率降至 8.8% |
| **17** “A Token‑level Reference‑free Hallucination Detection Benchmark” | 句子/文档层面检测不足，提出 **token‑level**, **reference‑free** 幻觉检测 | 构建 **HaDes** 数据集，提供多种基线并进行详细误差分析 |
| **22** “Extract, Denoise and Enforce” | 检查 seq2seq 是否保留输入概念 | 自动抽取关键词、去噪并在解码时强制作为词汇约束，显著提升概念覆盖率 |
| **32** “Generative Context Pair Selection for Multi‑hop QA” | 用生成式模型决定 **上下文对** 是否能生成当前问题 | 与 SOTA 同等性能，且在对抗集上提升 4.9% |
| **59** “Flexible Generation of Natural Language Deductions” | 无监督生成逻辑推导句子（substitution 等） | 自动构造 Wikipedia‑导向的训练对，BART‑based 模型在 EntailmentBank 上取得 85% 合法率 |
| **60** “GPT3Mix” | 使用 **GPT‑3** 进行数据增强和软标签蒸馏 | 在多分类任务上显著超过传统文本增强方法 |
| **66** “Language in a (Search) Box” | 从搜索引擎交互中学习 **grounded semantics**（无标注） | 通过密集表示学习获得可组合的名词短语语义，超越 word2vec、BERT |

### 3.6 知识存储、图谱与常识推理

| 论文 | 贡献 |
|------|------|
| **14** “Knowledge Neurons” | 用**知识归因**方法定位 BERT 中存储特定事实的神经元，展示编辑（更新/删除）单个事实而无需微调的可能 |
| **30** “CEAR” | 用 **BERT** 进行跨实体注意力重排，提升 KBC（OLPBench）到新 SOTA |
| **48** “SalKG” | 将 **KG** 解释的 **显著性（saliency）** 作为监督信
