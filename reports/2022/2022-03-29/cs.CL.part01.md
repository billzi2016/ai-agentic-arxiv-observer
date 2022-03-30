# 2022-03-29 · cs.CL · Part 1/1

> 论文数：24 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑03‑29 cs.CL（计算语言学）当日研究动态报告**  

---

## 一、热点研究方向概览  

| 方向 | 涉及论文 | 主要关注点 |
|------|----------|------------|
| 法律与专业领域的词向量 / 关系抽取 | ①、④ | 构建法律/波斯语专业语料、评估词嵌入、数据增强，提高专业任务的泛化能力 |
| 语音识别、语音翻译与说话人信息保留 | ②、⑥、⑧、§13、§16、§18、§19 | 增强端到端 ASR 稳健性（长度扰动、记忆库、LF‑MMI、并行解码等），优化语音分段、保留说话人重音信息，改进姓名捕获与离散表示学习 |
| 大语言模型规模、训练与解码策略 | ⑩、⑭、⑮、⑟ | 计算最优模型尺寸、解码多样性‑质量权衡、提示工程跨任务评估、低成本剪枝 |
| 机器翻译质量评估与鲁棒性 | ③、⑳、⑦ | 代码生成的对抗扰动评估、指标数据方差、名词复数语义建模 |
| 多语言/跨语言预训练 & 文本生成 | ⑦、⑧、⑲、⑯、⑲、⑳ | 通过文档链接、句子‑BERT 等手段提升跨文档、跨语言推理能力 |
| 关键短语、城市交通等跨学科应用 | ⑤、⑳、⑳、⑳ | 长文献关键短语标注、城市交通类型预测、文本规范化混合模型 |
| 其它创新方法 | ⑦、⑲、⑥、⑩、⑮ | 词向量的语义聚类、离散语音表征共训练、快速后训练剪枝框架等 |

> **总体趋势**：  
> 1. **从模型规模转向训练效率与数据利用**（如 Chinchilla、LF‑MMI、快速剪枝）。  
> 2. **增强鲁棒性和实际场景适配**（长文档关键短语、真实口音 Benchmark、对抗扰动评估）。  
> 3. **跨文档、跨语言知识的显式建模**（LinkBERT、文档链接、句子‑BERT），以提升多跳推理和少样本学习。  
> 4. **端到端系统与传统规则系统的混合**（WFST + 神经 LM、记忆库、双流解码），兼顾准确性、可解释性与低延迟。  

---

## 二、代表性工作及详细解读  

### 1. 法律与波斯语专业语义表示  

| 编号 | 核心贡献 | 方法要点 | 实验/数据 |
|------|----------|----------|-----------|
| **①** “An Evaluation Dataset for Legal Word Embedding: A Case Study On Chinese Codex” | 首次构建 **Legal Analogical Reasoning Questions Set (LARQS)**，含 1 134 条类比推理题，用于评价中文法律词向量的质量。 | 1）从 2 388 条中文法典语料抽取五类法律关系；2）采用传统类比推理（a:b :: c:d）进行模型准确率评估。 | 发现法律关系在词向量中普遍存在，提示法律领域词向量可直接用于文档分类、合同审查、机器翻译等下游任务。 |
| **④** “Improving Persian Relation Extraction Models by Data Augmentation” | 通过数据增强提升波斯语关系抽取的鲁棒性，弥补波斯语资源匮乏的局面。 | 1）在唯一公开的波斯语关系抽取数据集 **PERLEX**（基于 SemEval‑2010‑Task‑8）上进行文本预处理；2）使用同义替换、随机插入/删除等增强手段扩大数据规模；3）分别采用 **ParsBERT** 与 **multilingual BERT** 进行实验。 | 在共享任务中获得 **Macro‑F1 = 64.67%**（测试阶段），在原始 PERLEX 上提升至 **83.68%**，证明增强对模型泛化显著有益。 |

> **共性**：两篇工作均聚焦**特定语言/领域的词/关系表示**，通过**专属评估集或数据增强**提升模型可用性。  
> **区别**：①侧重词向量的类比评估，提供**标准化的法学类比数据集**；④则侧重**关系抽取任务**，通过**增广策略**直接提升下游任务性能。  

---

### 2. 语音识别、语音翻译与说话人特征保留  

| 编号 | 任务场景 | 创新技术 | 实验设置 & 成果 |
|------|----------|----------|-----------------|
| **②** “Improving Generalization of Deep Neural Network Acoustic Models with Length Perturbation and N‑best Based Label Smoothing” | 自动语音识别 (ASR) 中的 **RNNT** 声学模型 | 1）**Length Perturbation**：随机删除/插入帧，以改变特征序列长度；2）**N‑best based Label Smoothing**：利用 N‑best 解码假设生成噪声标签，实现标签平滑。 | 在 **Switchboard‑300h** 与内部 **Japanese‑500h** 上分别验证，二者单独均提升泛化，组合后在 SWB300 基线上实现 **state‑of‑the‑art** 表现。 |
| **⑥** “Short‑Term Word‑Learning in a Dynamically Changing Environment” | 端到端 ASR 对 **新词**（专有名词、数字等）识别的短期学习 | 引入 **外部词/短语记忆库**，并研究 **动态词汇获取** 方法（从支持文档抽取关键词）；分析 **检测率 vs. 误报率** 的权衡。 | 在 F1 分数上从 **0.30 → 0.80**，误报仅轻微上升，证实记忆库可显著提升 OOV 词识别。 |
| **⑧** “Speech Segmentation Optimization using Segmented Bilingual Speech Corpus for End‑to‑end Speech Translation” | 语音翻译（ST）中的 **句子级切分** | 构建 **双语分段语料库**，训练二分类模型进行语音段落检测；提出 **VAD + 模型混合** 方法。 | 在 cascade 与 end‑to‑end ST 系统上均优于传统基于停顿的 VAD，混合方案进一步提升翻译 BLEU。 |
| **§13** “Integrating Lattice‑Free MMI into End‑to‑End Speech Recognition” | 将 **判别训练准则 LF‑MMI** 融入端到端 ASR（AED 与 NT） | 1）在 **训练阶段** 引入 LF‑MMI；2）在 **解码阶段** 同时使用 LF‑MMI 评分，实现训练‑解码一致性；3）避免 MBR 需在线解码的效率瓶颈。 | 在 **Aishell‑1/2** 上分别得到 **CER = 4.10% / 5.02%**，刷新 SOTA；训练效率显著提升。 |
| **⑯** “Streaming parallel transducer beam search with fast‑slow cascaded encoders” | **低延迟流式 ASR**，兼顾速度与精度 | 两路 **非因果编码器**（快、慢）并行运行；提出 **同步并行束搜索**，慢编码器在后期纠错快编码器的错误。 | 在 LibriSpeech 与内部数据上实现 **WER 降低 ≤20%**，且只略增 token 延迟；通过参数共享降低内存，适合边缘设备。 |
| **⑱** “Seq‑2‑Seq based Refinement of ASR Output for Spoken Name Capture” | 电话/客服系统中 **人名捕获**（spelling） | 基于 **Seq2Seq** 轻量模型，模仿拼写纠错、消除口语不连贯与文本规范化；对“说出并拼写姓名”指令进行端到端纠正。 | 相比基于 LM 的规则系统显著提升捕获准确率（具体指标未给出），证明轻量神经层可代替繁复规则。 |
| **⑲** “Autoregressive Co‑Training for Learning Discrete Speech Representations” | 自监督学习 **离散语音表征**（phoneme‑级） | 采用 **信息论共训练** 框架，目标等价于 **HuBERT** 与 **向量量化** 的统一形式；实验显示生成的离散表征与真实音位关联度更高。 | 对比 HuBERT‑style 训练，得到更强的音素对齐能力，为后续语音合成/ASR 提供更干净的离散特征。 |

> **共性分析**：  
> - **鲁棒性提升**是核心：①‑⑥ 通过数据增强或记忆库；②、⑥、⑫ 利用 **判别准则**、**label smoothing**；⑧、⑫ 则通过 **更合理的语音切分**。  
> - **训练‑解码一致性**被强调（LF‑MMI、并行快慢编码器），解决了 MBR 的训练‑推理脱节问题。  
> - **实际场景需求**驱动：真实口音（Earnings‑22）、姓名捕获、法律文本、长文档翻译，都要求系统在**低资源、低延迟**下仍保持高准确。  

---

### 3. 大语言模型规模、训练与推理效率  

| 编号 | 关键发现 | 方法/模型 | 实验表现 |
|------|----------|-----------|----------|
| **⑩** “Training Compute‑Optimal Large Language Models” | 发现**当前大模型普遍训练不足**；提出 **模型规模 ↔ 训练 token 数目应等比例增长** 的原则。 | 训练 **400+** 模型（70 M‑16 B 参数），在相同计算预算下，构建 **Chinchilla (70 B, 4×数据)**。 | 在 **MMLU** 上达到 **67.5%**（比 Gopher 高 7%），整体在多数下游任务上均优于 GPT‑3、Jurassic‑1、Megatron‑Turing NLG。 |
| **⑭** “On Decoding Strategies for Neural Text Generators” | 系统性评估 **解码策略**（beam、top‑k、top‑p、temperature 等）在 **机器翻译、故事生成、对话等多任务** 中的不同表现。 | 人工与自动评价结合，分析 **多样性‑质量权衡** 与 **长度偏差** 的任务依赖性。 | 发现 **beam search** 的长度偏差并非跨任务通用；多样性需求高度任务化，为后续 **自适应解码** 提供实验依据。 |
| **⑮** “Evaluating Prompts Across Multiple Choice Tasks In a Zero‑Shot Setting” | 大语言模型的 **prompt 设计** 对零样本表现有显著影响。 | 收集并标准化 **多任务 prompts**，在固定的多项选择数据集上进行跨任务实验。 | 结果显示：加入 **选项文字** 的 prompt 与 **未在预训练中出现的 phrasing** 均能提升性能；代码与数据公开（GitHub）。 |
| **⑟** “A Fast Post‑Training Pruning Framework for Transformers” | 针对 **Transformer** 推理成本，提出 **无需再训练的快速剪枝** 框架。 | 1）基于 **Fisher 信息** 的轻量掩码搜索；2）**掩码重排** 与 **激活重建**；3）结构化稀疏（head、filter）剪枝。 | 在 **BERT‑base** 与 **DistilBERT** 上，FLOPs 降低 **2×**，推理延迟降低 **1.56×**，准确率下降 < 1%；剪枝全流程 **<3 min**（单 GPU），比传统再训练剪枝快 **>100 倍**。 |

> **趋势解读**：  
> - **算力利用最优化**成为主流（Chinchilla 与快速剪枝），凸显“大模型不等于大数据”理念。  
> - **解码与提示层面的细粒度调控**（⑭、⑮）为模型在不同任务中的表现提供了“微调”手段，提示未来研究可能聚焦 **自适应解码/Prompt‑Tuning**。  

---

### 4. 机器翻译鲁棒性、评估与语义建模  

| 编号 | 关注点 | 方法/实验 |
|------|--------|-----------|
| **③** “Can NMT Understand Me? Towards Perturbation‑based Evaluation of NMT Models for Code Generation” | 代码生成（自然语言 → 编程代码）的 **鲁棒性评估**。 | 构建 **扰动集合**（同义词替换、字符噪声、结构扰动等）并提出对应 **衡量指标**；对现有 NMT 模型做初步实验，发现 **结构扰动** 对性能冲击最大。 |
| **⑳** “Investigating Data Variance in Evaluations of Automatic Machine Translation Metrics” | **MT 评价指标** 的 **数据方差** 问题。 | 对多个 **Newstest** 子集进行实验，发现同一指标在不同数据上排名会显著变化；分析 **数据点稀疏** 与 **非 i.i.d. 假设** 为主要原因。 |
| **⑦** “Semantic properties of English nominal pluralization: Insights from word embeddings” | 探索 **英语复数** 在词向量空间中的 **语义簇**，以及 **复数形成的向量化建模**。 | 提出 **CosClassAvg**（基于同类词平均），对比 **FRACSS**（固定复数向量），在方向和长度上均表现更佳；进一步在 **tripone‑to‑semantic** 映射实验中验证对**听者模型**的帮助。 |

> **共性**：三篇工作均围绕 **语言模型的鲁棒性与评估可靠性** 展开，分别从 **对抗扰动、评估数据多样性、语义表示细粒度** 三个层面提供了新的实验方法和洞见。  

---

### 5. 跨文档/跨语言预训练与跨学科应用  

| 编号 | 任务/领域 | 创新点 |
|------|-----------|--------|
| **⑦**（同上） | 语言学层面的 **词形‑语义关系** | 基于 **分布式语义** 的复数聚类方法。 |
| **⑧**（同上） | 语音翻译的 **句子级切分** | 利用 **双语分段语料** 训练二分类切分模型。 |
| **⑲**（同上） | **离散语音表征** | 信息论共训练统一 HuBERT 与向量量化的训练目标。 |
| **⑲**（LinkBERT） | **文档链接预训练**（Wikipedia 超链接、PubMed 引用） | 两阶段自监督：**MLM** + **Document Relation Prediction**；在 **HotpotQA、TriviaQA、BioASQ、USMLE** 上实现显著提升。 |
| **⑳**（城市运输） | **城市交通类型预测** | 利用 **sentence‑BERT** 对 Wikipedia 页面生成城市向量；后续 **Logistic Regression** 分类四类交通特征，AUC 分别 0.87、0.86、0.61、0.94。 |
| **⑳**（关键短语） | **长文献关键短语抽取** | 发布 **LDKP** 两套大规模数据集（~1.3 M、~0.1 M 篇文献），提供全文 & 元信息，弥补仅有标题/摘要的局限。 |
| **⑳**（文本规范化） | **WFST + 神经 LM** 混合 **Text Normalization** | 先用 **非确定性 WFST** 生成所有候选，再用 **神经语言模型** 进行 shallow‑fusion 选优，兼顾规则系统的可靠性与神经模型的
