# 2022-10-27 · cs.CL · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑10‑27 cs.CL 日度研究动态报告**  
（共 48 篇论文，按主题划分、详尽概述、对比分析、趋势展望）

---

## Ⅰ. 核心热点概览

| 热点方向 | 涉及篇数 | 代表性工作 | 主要技术/任务 |
|---|---|---|---|
| **对话系统与会话生成** | 7 | 1、35、37、29、30、24、45 | Persona‑adaptive、视角迁移、医学术语、细粒度上下文、数学题推理、对话拆分、风格可控 |
| **生成式解码与文本质量提升** | 4 | 2、13、38、45 | 对比解码（Contrastive Decoding）、截断采样（η‑sampling）、能量重排、最近邻记忆控制 |
| **检索与密集检索（DR）** | 3 | 5、14、24 | 检索导向掩码、分布鲁棒学习、双层对比学习 |
| **语言模型偏见与伦理** | 3 | 7、20、40 | 性别化心理健康偏见、伦理干预对图像生成、翻译准确性挑战集 |
| **低资源、跨语言与迁移学习** | 7 | 6、17、19、34、41、42、44 | 有限标注自监督ASR、Amharic‑English MT、CTC对齐、超大算力调研、主动学习、检索增强LLM、零资源语音 |
| **模型压缩与高效推理** | 5 | 12、31、36、48、34 | 知识蒸馏 vs 量化、形态压缩嵌入、协同压缩+早退出、Fast DistilBERT、百万GPU 时钟预算 |
| **预训练与表征改进** | 6 | 5、21、22、23、27、28 | 检索感知掩码、边界感知BERT、乌兹别克语标注、科学知识图谱、对话自监督对比、稀有词嵌入插补 |
| **对比学习与监督增强** | 4 | 9、10、11、24 | 字典辅助对比、分离表示增强、异常样本剔除、双层对比 |
| **评估指标与可解释性** | 4 | 4、40、41、43 | GPT‑based 可读性评分、翻译准确性挑战、COMET‑QE 选句、端到端 SLU 组合模型 |
| **任务特化的生成/分类** | 5 | 28、30、32、33、39 | LSI 稀有词、数学题自洽推理、失语严重度评估、数据拼接增强、心理治疗联盟预测 |
| **理论与算式层面的研究** | 2 | 3、25 | 自由能原理与句法、递归结构对比人类 |
| **其他** | 1 | 26 | “语言驱动的科学 AI”概念化 |

> **总体趋势**：2022 年 10 月份的 cs.CL 研究聚焦在**提升生成质量、降低资源依赖、增强模型可解释与公平性**三个维度，并伴随**模型压缩与高效推理**的持续进展。对话系统仍是重要应用场景，但从传统 Persona‑generation 拓展到**医学术语、情感/视角迁移、精细上下文建模**，显示出跨领域融合的强烈需求。

---

## Ⅱ. 详细工作阐述与对比

### 1. 对话系统与会话生成

| 编号 | 题目 | 核心贡献 | 方法要点 | 任务/实验 |
|---|---|---|---|---|
| **1** | *Personalized Dialogue Generation with Persona‑Adaptive Attention* | 提出 **Persona‑Adaptive Attention (PAA)**，自适应平衡对话上下文与人物设定的权重；加入 **Dynamic Masking** 消除冗余信息并正则化。 | - 基于注意力机制的加权融合<br>- 动态掩码在训练时随机屏蔽无关 token | 在 Persona‑Chat、DSTC7 等基准上，自动指标与人工评估均显著优于强基线；在 20‑30% 训练数据下仍保持竞争力。 |
| **35** | *He Said, She Said: Style Transfer for Shifting the Perspective of Dialogues* | 首次定义 **视角迁移**（第一人称 → 第三人称）为对话风格迁移任务，包含指代解析、情感归因等多层语言理解。 | - 多模版/seq2seq 基线<br>- 通过转化后对话摘要任务提升抽取式新闻摘要的 zero‑shot 表现 | 在 SAMSum 语料上实验，迁移后摘要模型在 ROUGE 上提升 3‑4 分；公开代码供后续研究。 |
| **37** | *Terminology‑aware Medical Dialogue Generation* | 引入 **医学术语感知注意力** 与 **术语识别辅助任务**，弥补医学对话系统中专业词汇缺失的问题。 | - 双流注意力（通用语言 + 术语向量）<br>- 术语识别辅助损失 | 在自建医学对话数据集（含术语标注）上，BLEU、Distinct 指标均超过 SOTA GPT‑2 / T5 基线。 |
| **29** | *FCTalker: Fine and Coarse Grained Context Modeling for Expressive Conversational Speech Synthesis* | 将 **细粒度（单词）** 与 **粗粒度（句子）** 两层上下文信息同步注入 TTS 模型，实现更自然的会话式语调。 | - Fine‑grained 编码基于 **Dialogue‑BERT**<br>- Coarse‑grained 编码基于对话层次向量 | 在 **ESD** 与 **VCTK** 对话式 TTS 数据上 MOS 超过 4.2，显著优于基线 FastSpeech2。 |
| **30** | *Self‑consistent Reasoning For Solving Math Word Problems* | 通过 **自洽推理 (Self‑consistent Reasoning, SCR)** 消除 MWP 中的 **spurious correlations**，使用子网络剪枝产生分布校准。 | - 先训练 roberta2tree<br>- 剪枝得到子网络，比较两者输出 KL 距离进行校正 | 在 **Math23K** 与 **ASDiv** 两大公开数据集上，准确率提升约 2‑3%。 |
| **24** | *Conversation Disentanglement with Bi‑Level Contrastive Learning* | 采用 **双层对比学习**：① 让同一会话的 utterance 互相靠近；② 让每个 utterance 接近其所属会话原型。支持 **有标签** 与 **无标签** 两种训练模式。 | - 句子层对比 + 会话原型对比<br>- Beam search + filtering 保证高质量拆分 | 在 Ubuntu、Reddit 等多方对话拆分数据集上，新模型在 **F1**、**ARI** 上均刷新 SOTA。 |
| **45** | *Nearest Neighbor Language Models for Stylistic Controllable Generation* | 将 **最近邻记忆库** 与 **风格标签** 结合，实现 **礼貌、正式、毒性** 等风格可控生成。 | - 为每种风格单独构建 NN datastore<br>- 解码时检索最相似上下文 | 在 **Politeness**、**Formality** 两大数据集上，BLEU 与人类偏好评分均显著提升；但不同风格的增益差异大，提示需进一步研究预训练数据的风格分布。 |

**共性与差异**  
- **共性**：所有工作均试图在 **上下文‑人物／术语‑风格** 之间找到更细粒度的交互建模方式，往往通过 **注意力/对比学习/记忆检索** 等机制实现信息的动态加权。  
- **差异**：  
  - 1 侧重 **权重自适应 + 动态掩码**（训练层面），而 35、37 则聚焦 **任务层面的结构改造**（视角/术语）。  
  - 24 引入 **无监督拆分**，强调 **会话结构发现**，突破了多数对话模型只能在已有对话上下文中生成的局限。  
  - 45 将 **风格控制** 与 **最近邻检索** 结合，展示了外部记忆对生成质量的提升潜力。  

**值得关注的趋势**  
- 从 **全局人物设定** → **细粒度术语/风格** 的迁移，说明对话系统正向更高的 **可解释、可控** 方向发展。  
- **对比学习** 与 **记忆检索** 成为梳理多方对话信息的主要手段，预计未来会融合到更大规模的多模态对话模型中。

---

### 2. 生成式解码与文本质量提升

| 编号 | 题目 | 核心贡献 | 方法要点 | 实验/评估 |
|---|---|---|---|---|
| **2** | *Contrastive Decoding: Open‑ended Text Generation as Optimization* | 首创 **对比解码 (Contrastive Decoding, CD)**，最大化 **large‑LM (expert)** 与 **small‑LM (amateur)** 似然差值，同时加上 **plausibility constraint**。 | - 通过两模型输出概率差做对比目标<br>- 无需额外训练，仅在解码时计算 | 在 **Wikipedia、News、Story** 三大领域，GPT‑2‑1.5B 与 OPT‑13B 上的 CD 超过 nucleus、top‑k 等 4 种基线，在人类评估上显著提高连贯性与多样性。 |
| **13** | *Truncation Sampling as Language Model Desmoothing* | 将 **截断采样** 视为对语言模型 **平滑分布** 的去除（desmoothing），提出 **η‑sampling**——基于熵的概率阈值动态截断。 | - 通过熵估计设定截断阈值<br>- 对高概率词不再盲目截断 | 在 **长文生成**、**重复避免** 的人类评测中，η‑sampling 产生更合理的词序列；对比 top‑p 的“Trump 现象”表现更自然。 |
| **38** | *Improving abstractive summarization with energy‑based re‑ranking* | 使用 **能量模型** 依据 **CTC / ROUGE‑like** 指标对生成的摘要进行 **后置重排**，实现质量感知的自动挑选。 | - 训练能量网络最小化目标指标<br>- 支持单/多指标组合 | 在 **CNN/DailyMail、XSum** 等数据集上，使用 ROUGE‑L、CTC 做重排后，摘要自动评分整体提升约 1.5‑2%。但人类评估提示在 **高度抽象** 的摘要上仍受限于指标可靠性。 |
| **45** | *Nearest Neighbor Language Models for Stylistic Controllable Generation*（已在对话章节出现）| 通过 **最近邻检索** 引入风格约束，间接提升生成的可读性与一致性。|同上|同上|

**共性**：三篇工作均把 **“如何挑选/生成更好词”** 视为 **后处理（重排）或解码层面的优化**，而不是重新训练语言模型。它们分别从 **对比信号**、**熵驱动截断**、**能量重排** 三个角度提出 **无需额外大规模预训练** 的改进路径。

**差异**：  
- CD 依赖 **两级 LM** 的差异，强调 **大模型的错误更易在小模型中放大**，适合 **模型规模不一** 的场景。  
- η‑sampling 通过 **全局熵阈值** 自动调节截断力度，兼容所有 LM。  
- 能量重排则需要 **额外的评分模型**（如 ROUGE、CTC），在 **摘要** 领域表现更佳。

**趋势**：解码阶段的 **“可解释、可调节”** 机制正成为提升生成质量的热点，未来可能与 **检索增强**、**对比学习** 融合，形成多层次的生成控制框架。

---

### 3. 检索与密集检索（Dense Retrieval, DR）

| 编号 | 题目 | 核心贡献 | 方法要点 | 数据/评估 |
|---|---|---|---|---|
| **5** | *Retrieval Oriented Masking Pre‑training Language Model for Dense Passage Retrieval* | 将 **掩码策略** 从随机改为 **检索导向 (ROM)**，依据 **term importance** 增大重要 token 被 Mask 的概率，从而在预训练阶段直接注入检索信息。 | - 统计 BM25/IDF 等重要度<br>- 不改变模型结构/MLM 目标 | 在 **MS‑MARCO、TREC‑DL** 等基准上，ROM‑预训练的模型比普通 MLM 提升 1‑2% 的 Recall@10。 |
| **14** | *COCO‑DR: Combating Distribution Shifts in Zero‑Shot Dense Retrieval with Contrastive and Distributionally Robust Learning* | 零样本密集检索的 **分布偏移** 对策：① **Continual Contrastive (CO) 学习** 在目标语料上继续预训练；② **Implicit DRO (iDRO)** 对源查询簇重新加权，提升对稀有查询的鲁棒性。 | - 交叉任务对比学习<br>- 采样重权的 DRO 目标 | 在 **BEIR** 零样本检索基准上，COCO‑DR‑Base（BERT‑Base）跑赢 60× 更大模型；COCO‑DR‑Large 超越 **GPT‑3 embedding**（500× 参数）在多数子任务中取得最高得分。 |
| **24** | *Conversation Disentanglement with Bi‑Level Contrastive Learning*（已在对话章节出现）| 通过 **双层对比学习** 将同一会话中的 utterance 拉近，同时把每条 utterance 拉向其会话原型，实现 **对话拆分**（conversation disentanglement）——本质上是 **密集检索** 的一个特殊场景（检索同一会话的 utterance）。 | 同上 | 在 **Ubuntu、Reddit** 数据集上，F1 提升 4‑5%。 |

**共性**：三篇均围绕 **“检索‑友好表征”** 进行 **预训练阶段的任务设计**（ROM、CO‑contrastive、双层对比），强调 **在无监督/低资源环境下提升向量空间的分布对齐**。

**差异**：  
- ROM 直接修改 **Masking 采样分布**，操作最轻量；  
- COCO‑DR 通过 **两阶段学习（pre‑train + fine‑tune）** 兼顾 **目标域适配** 与 **源域鲁棒**；  
- 24 则把 **对话结构** 当作 **类内/类间对比**，提供了 **有标签与无标签** 两种使用方式。

**趋势**：检索任务的 **预训练目标自适应** 正逐步取代传统的 **通用 MLM**，未来可能出现 **统一检索‑生成** 的多任务预训练框架。

---

### 4. 语言模型
