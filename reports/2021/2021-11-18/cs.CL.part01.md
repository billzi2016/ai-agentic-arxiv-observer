# 2021-11-18 · cs.CL · Part 1/1

> 论文数：16 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑11‑18 cs.CL 每日研究动态报告**  
（共计 16 篇论文，覆盖语言模型、跨语言、低资源、模型鲁棒性、效率、以及文本生成与新闻分析等热点）

---

## 1. 当日热点方向概览  

| 方向 | 论文数量 | 关键问题 | 典型代表 |
|------|----------|----------|----------|
| **多语言/特定语言的预训练模型** | 4 | 传统英文‑centric 的 PLM 难以直接服务西班牙语、阿拉伯语等用户生成内容；如何在保持规模的同时提升语言/域适配能力 | RoBERTuito、DeBERTaV3 / mDeBERTa、Supporting Undotted Arabic、Automatic Arabic Offensive Training |
| **模型鲁棒性与生成创新性** | 3 | 大规模生成模型是否在“抄袭”训练数据？微小训练变动是否导致行为不稳？ | RAVEN、ALBERT + SWA、SummaC（NLI‑驱动一致性检测） |
| **低资源、数据增强与跨语言迁移** | 3 | 低资源语言的标注稀缺；怎样通过合成或迁移提升 POS、依存、语义角色等序列标注任务？ | To Augment or Not to Augment、Dynamic‑TinyBERT（效率侧面）、Cross‑Language Plagiarism Detection |
| **专用任务的结构化预训练** | 2 | 表格语义解析、跨语言抄袭检索需要显式建模问题‑Schema 或实体‑关系对齐 | Linking‑Enhanced Pre‑Training、CL‑OSA |
| **社交媒体 / 代码混合文本** | 3 | 代码混合情感、攻击性/冒犯性检测在印度南部语言（Tamil、Malayalam、Kannada）以及阿拉伯语“去点”文本中的挑战 | Dravidian‑CodeMix Sentiment、Pegasus@Dravidian‑CodeMix‑HASOC、Supporting Undotted Arabic |
| **效率与动态推理** | 2 | 轻量化模型在资源受限场景的部署；如何在单一模型内兼顾多预算需求？ | TinyBERT、Dynamic‑TinyBERT |
| **新闻动态建模** | 1 | 将 NLP 与时间序列模型（Hawkes）结合，捕捉新闻报道的语义演化 | How News Evolves? |

> **整体趋势**：从“更大、更通用”的大型 PLM 逐步转向“更小、更专用、更多语言”的模型；同时，**评估**（鲁棒性、复制度、一致性）和**数据增强/知识图谱**成为提升低资源表现的关键手段。  

---

## 2. 代表性工作细分

### 2.1 多语言 / 特定语言预训练模型  

| 论文 | 核心贡献 | 方法亮点 | 任务 / 数据集 | 实验结果 |
|------|----------|----------|---------------|----------|
| **RoBERTuito**（西班牙语社交媒体） | 首个面向西班牙语用户生成文本的大规模 PLM，使用 > 5 亿条推文进行预训练。 | 采用 BERT‑style Transformer；公开模型与预训练语料至 HuggingFace。 | 推文情感、情绪、语言代码切换（LinCE），以及若干西班牙语 NLU 基准。 | 在所有用户生成文本任务上超越现有西班牙语 PLM；在 LinCE 英‑西代码切换任务中取得最高分；在英文基准上亦具竞争力。 |
| **DeBERTaV3 / mDeBERTa** | 用 ELECTRA‑style **RTD**（Replaced Token Detection）取代 MLM，提高样本效率；提出 **Gradient‑Disentangled Embedding Sharing** 消除生成器‑判别器的“拉锯”冲突。 | 1) RTD 预训练；2) 嵌入共享梯度分离；3) 同等规模下的训练配置。 | GLUE（8 任务）+ XNLI（跨语言）等 NLU 基准。 | DeBERTaV3‑Large 在 GLUE 上 91.37%（+1.37% over DeBERTa），在 XNLI 零样本跨语言上 79.8%（+3.6% over XLM‑R）。 |
| **Supporting Undotted Arabic** | 探索无需额外微调的 **“去点”** 阿拉伯文字（用点省去）对现有预训练模型的适配性。 | 1) 直接使用原始模型的 **字符级 tokenization**；2) 通过 **Unicode 正规化**、字符映射等轻量手段恢复点信息。 | 两个 Arabic downstream 任务（情感分析、命名实体识别）。 | 在其中一任务几乎达到 100% 正确率，表明现有模型对去点文本仍保持较强理解力。 |
| **Automatic Expansion & Retargeting of Arabic Offensive Language Training** | 自动收集 **实体‑特定** 冒犯推文，实现针对性攻击检测的训练数据扩增。 | 1) 利用 **Twitter 回复** 的反对倾向；2) 识别持续攻击同一目标的账号；3) 自动标注实体‑冒犯对。 | Arabic offensive language detection（实体‑特定）。 | 用深度模型提升 F1 13%；SVM 提升 79%；加入自动收集的多实体样本整体提升 48%。 |

**共性**：均围绕 **大规模未标注语料**（推文、网页）进行自监督预训练或自动标注，目标是提升 **语言/域适配** 能力；同时 **开源**（模型、数据）以推动社区复现。  
**差异**：RoBERTuito 强调 **用户生成内容**（噪声、口语化）; DeBERTaV3 侧重 **训练效率** 与 **梯度冲突** 解决；Arabic 系列关注 **文字系统的变体**（去点、实体攻击），体现了 **语言内部多样性** 的实际挑战。

---

### 2.2 模型鲁棒性、生成创新与一致性  

| 论文 | 核心问题 | 方法/评估框架 | 关键发现 |
|------|----------|--------------|----------|
| **How much do language models copy from their training data? (RAVEN)** | 大模型是否在生成中“记忆”训练文本？ | 设计 **RAVEN 套件**：对 n‑gram、句法树结构进行 **相似度/重复度** 检测；同时人工审阅生成文本的语义合理性。 | LSTM/Transformer/Transformer‑XL/GPT‑2 在 **局部结构**（n‑gram）复制率显著高于人类；在 **全局句法** 方面可与或超越人类；GPT‑2 仍会出现 **千字级** 完全复制；语义错误（自相矛盾）较频繁。 |
| **How Emotionally Stable is ALBERT? (SWA)** | 训练随机种子对模型行为的影响有多大？ | 将 **ALBERT** 与 **Stochastic Weight Averaging (SWA)** 结合，利用 **CheckList** 测试项目评估稳健性；用 **Fleiss’ Kappa** 与 **overlap ratio** 量化错误一致性。 | SWA 降低整体错误率，并提升种子间一致性（Kappa↑），但仍保留模型固有的 **bias**（如对否定词的误判）。 |
| **SummaC**（NLI‑based 摘要一致性检测） | 传统 NLI 模型因 **粒度不匹配**（句级 vs 文档级）而在摘要一致性检测上表现不佳。 | **SummaC‑Conv**：将文档切分为句子，对每对 **(摘要句, 文档句)** 计算 NLI 分数并聚合；在 **6** 大型不一致检测数据集上评估。 | 在 **SummaC** 基准上达到 74.4% 的平衡准确率，提升约 5%；证明 NLI 仍是高效判别器，只需**粒度匹配与分数聚合**。 |

**共性**：均关注 **模型行为评估**（复制、鲁棒、事实一致），使用 **细粒度对齐**（句法、句子级）或 **集成策略**（SWA、Score‑Aggregation）来提升或量化可靠性。  
**亮点**：RAVEN 引入**结构层面**的复制度度量；SWA 通过 **参数轨迹平均** 提升随机性稳健性；SummaC 把 **NLI** 重新包装为 **文档级** 检测工具，解决了输入粒度错配。

---

### 2.3 低资源、数据增强与跨语言迁移  

| 论文 | 研究目标 | 增强/迁移手段 | 评测任务 & 语言 | 主要结论 |
|------|----------|--------------|----------------|----------|
| **To Augment or Not to Augment?** | 系统评估 **文本增强** 在低资源序列标注中的效果。 | 三大类：**句法层**（裁剪、重排），**token 层**（随机插入、同义词替换），**字符层**（字符交换、误拼）。 | POS、依存句法、语义角色标注；覆盖 **印欧、亚非多语系**（包括形态丰富语言）。 | **依存句法** 受益最大，其次是 POS；**字符层** 方法最稳健；对 **分析型语言**（如越南语）提升有限。 |
| **Dynamic‑TinyBERT** | 在固定一次预训练的前提下，**按计算预算动态调节** 推理长度与层数。 | **序列长度削减** + **超参数优化**（层数、头数）形成 **动态推理图**；只需一次训练即可覆盖多预算。 | Span Question Answering、GLUE 等；对比 BERT、原 TinyBERT、DistilBERT。 | 在 **≤ 1 % 失真**的情况下实现最高 **3.3×** 加速；消除为每个预算单独训练 TinyBERT 的需求。 |
| **Cross‑Language Ontology‑Based Similarity Analysis (CL‑OSA)** | 跨语言抄袭检索，尤其是**意义层面的翻译**（sense‑for‑sense）。 | 将文档映射为 **Wikidata 实体向量**，利用 **开源知识图谱** 进行相似度计算；无需机器翻译或平行语料。 | 五个跨语言语料库（含日‑英等远距离对）。 | 在 **PlagDet** 分数上对 **同义翻译** 场景提升 **> 2×**，且可直接扩展至 Web 规模。 |

**共性**：均以 **“少数据”** 为出发点，利用 **外部知识**（知识图谱、字符/句法变换）或 **模型内部可调资源**（序列长度）实现性能提升。  
**差异**：To Augment or Not to Augment 侧重 **synthetic data** 质量对不同语言/任务的差异；Dynamic‑TinyBERT 关注 **推理效率** 而非数据规模；CL‑OSA 则把 **跨语言知识对齐** 直接转化为检索特征，突破传统机器翻译依赖。

---

### 2.4 专用结构化任务的预训练  

| 论文 | 任务 | 预训练创新 | 实验平台 |
|------|------|------------|----------|
| **Linking‑Enhanced Pre‑Training for Table Semantic Parsing** | 将自然语言提问映射到数据库 **Schema**（Spider、SQUALL）。 | 1) **Question‑Schema Linking Objective**：显式建模问句与表结构实体的对应；2) **Schema‑aware Curriculum Learning**（从易到难）。 | 在 Spider、SQUALL 上显著优于基线（无显式链接的模型）。 |
| **Cross‑Language Ontology‑Based Similarity Analysis (CL‑OSA)** | 跨语言抄袭检索（文档层）。 | 利用 **Wikidata 实体向量** 进行语义对齐；无需平行/可比语料。 | 在 5 大跨语言数据集上均领先现有检索方法。 |

两篇都说明 **结构化语义信息（表格 Schema、实体图）** 在预训练阶段加入，可显著提升 **语义对应** 能力；但 **CL‑OSA** 侧重 **跨语言**，而 **Linking‑Enhanced** 聚焦 **单语表格问答**。

---

### 2.5 社交媒体、代码混合与情感分析  

| 论文 | 语言/场景 | 方法 | 结果 |
|------|----------|------|------|
| **Dravidian‑CodeMix Sentiment (FIRE 2021)** | Tamil‑English、Malayalam‑English、Kannada‑English 代码混合 | 多模型融合、特征工程 + BERT‑style 预训练 | 加权平均 F1：Tamil 0.711、Malayalam 0.804、Kannada 0.630（21‑15‑15 参赛系统）。 |
| **Pegasus@Dravidian‑CodeMix‑HASOC** | 同上的攻击性文本检测 | 两个 **Transformer** 原型（Pegasus 变体）| 在 HASOC 任务中均进入 Top‑8。 |
| **Supporting Undotted Arabic** | “去点”阿拉伯文（故意规避审查） | 直接使用原预训练模型 + Unicode 正规化 | 在两项下游任务中表现接近满分。 |
| **Automatic Expansion of Arabic Offensive Language** | 实体‑特定冒犯检测 | 基于 Twitter 回复的对立信号 + 持续攻击账号筛选 | 深度模型 F1 提升 13%，SVM 提升 79%，整体训练集扩大 48%。 |

**趋势**：社交媒体的 **噪声、代码混合、文字变形** 正快速推动 **特定语言/变体的定制数据与模型**——从 **数据收集**（自动扩展）到 **模型适配**（去点、代码混合）形成闭环。

---

### 2.6 新闻演化建模  

| 论文 | 创新点 | 方法框架 | 发现 |
|------|--------|----------|------|
| **How News Evolves?** | 将 **时间序列** 与 **语义图** 结合，捕捉新闻报道的动态结构变化。 | ① 将每日新闻转为 **有向多图**（Subject‑Predicate‑Object 三元组） ② 对图的 **拓扑特征** 生成多元计数序列 ③ 用 **离散时间 Hawkes 过程** 拟合并
