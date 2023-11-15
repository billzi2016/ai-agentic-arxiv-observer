# 2023-11-14 · cs.CL · Part 1/1

> 论文数：91 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑11‑14 cs.CL 当日研究动态报告**  
（共 91 篇论文）  

---

## 一、热点方向概览

| 方向 | 代表性论文（序号） | 核心议题 |
|------|-------------------|----------|
| 跨语言/多语言模型的适配与评估 | 1、16、24、47、83 | 参数高效微调、跨语言对齐、低资源语言表现、模块化子网络 |
| 检索增强生成与知识图谱 (KG) 结合 | 2、3、30、62、88、91 | LLM‑驱动检索、KG‑问答零样本、检索‑引导对比学习、生成式检索 ID |
| 推理能力提升（CoT、Tree‑of‑Thought、对话自检） | 14、15、26、34、35、45、64、75 | 起始步骤重要性、反复自我校正、跨语言多步推理、多人协作式审稿 |
| 安全、伦理与内容审查 | 5、46、60、74、31 | 内容调度与审查差距、通用 jailbreak、系统安全基准、幻觉与错误分析 |
| 评价、基准与测评方法创新 | 8、12、19、33、41、48、68、90、94（无） | 可验证生成、synthetic query、时间问答、外部知识可信度、中文纠错评价、句法理解、对抗攻击可检测性 |
| 参数高效微调 / 知识更新 | 1、21、33、36、87、94（无） | Prompt‑tuning、先忘后学、指令自采样、外部记忆适配 |
| 多模态与跨模态信息抽取 | 25、32、54、86、94（无） | 语义地图、Sinkhorn 后处理、音素‑语音对齐、代码多语言基准 |
| 领域特化与实际应用 | 10、27、52、70、78、80 | 论文筛选、法律判决、医学摘要、ASR 个性化、金融合规、金融领域增量预训练 |

> **说明**：以下章节按上述方向展开，先给出该方向的共性观察，再逐篇列出每篇论文的核心贡献、方法要点、实验对象与应用场景，并对其中的创新点作简要解释，以帮助非专业读者把握技术意义。

---

## 二、跨语言 & 多语言模型

### 1. 共性观察
- **参数高效微调（PEFT）** 已成为提升多语言模型跨语言迁移的主流手段。  
- **语言分布不均**（高资源 vs 低资源）仍导致显著性能差距，尤其在 **词表/分词方案** 上的设计对低资源语言的帮助尤为关键。  
- **跨语言对齐**（对句子表示/输出层）只需极少量的对齐数据即可显著缩小高/低资源语言的差距。  
- **模块化子网** 与 **LoRA** 等低秩适配在 **少数据** / **跨语言迁移** 场景表现优于全量微调。

### 2. 代表性工作

| 序号 | 标题 | 核心贡献 |
|------|------|----------|
| **1** | *On the Analysis of Cross‑Lingual Prompt Tuning for Decoder‑based Multilingual Model* | 对 **XGLM**（decoder‑based multilingual）进行 **Prompt‑tuning** 与 **Full‑fine‑tuning** 对比；发现 **Prompt‑tuning** 只更新 **0.13 %** 参数，却在 **XNLI、PAWS‑X、POS、NER** 四项跨语言任务上等效或更优，尤其提升 **低资源语言**，并把提升归因于 **tokenization scheme**。 |
| **16** | *AfroBench: How Good are Large Language Models on African Languages?* | 构建 **64 种非洲语言、15 任务、22 数据集** 的 **AfroBench**，系统评估 **LLM** 与 **BERT/T5** 微调基线；显示 **英语** 与非洲语言之间的 **性能鸿沟**，并指出 **单语数据可用性** 对表现的关键影响。 |
| **24** | *Improving In‑context Learning of Multilingual Generative Language Models with Cross‑lingual Alignment* | 采用 **翻译对** 进行 **多语言对比学习**（句子内部对齐）和 **跨语言指令对齐**；仅用 **<0.1‰** 的预训练 token 就显著提升跨语言 in‑context 学习，内部表征分布更为统一。 |
| **47** | *Examining Modularity in Multilingual LMs via Language‑Specialized Subnetworks* | 用 **Training Data Attribution** 量化模型内部 **语言专属子网** 的自然出现程度；发现即使未显式模块化，语言专属子网会自发形成；而 **Sparse Fine‑tuning (SFT)** 反而可能降低专属性，增强跨语言共享。 |
| **83** | *Low‑Rank Adaptation for Multilingual Summarization: An Empirical Study* | 在 **多语言长文摘要** 场景下系统比较 **LoRA** 与 **Full‑fine‑tuning**；在 **高数据** 情况下两者相当，**低数据** 与 **跨语言迁移** 时 **LoRA** 更具优势；提出 **继续 LoRA 调优** 超越一次性全量微调。 |
| **84** | *Graph‑Induced Syntactic‑Semantic Spaces in Transformer‑Based Variational AutoEncoders* | 虽聚焦 VAE，但探索 **Transformer‑VAE** 中 **图结构** 与 **序列结构** 的双重潜在空间，对 **句法信息注入** 进行实验，为多语言模型在 **结构化句法** 表示上的潜在改进提供思路。 |

> **科普说明**：  
> - **Prompt‑tuning** 只在模型输入前添加少量可学习的 “提示向量”，不改变模型本体，因而对资源受限语言尤为友好。  
> - **LoRA** 把可学习的矩阵限制在低秩空间，显著降低显存与计算需求，适合在 **few‑shot** 或 **跨语言** 场景快速适配。  
> - **跨语言对齐** 通过对 **翻译句对** 做对比学习，让模型内部的句子向量在不同语言之间对齐，从而提升零样本或少样本学习能力。

---

## 三、检索增强生成 & 知识图谱（KG）融合

### 1. 共性观察
- **检索瓶颈** 已被证实是 **可验证生成**（Verifiable Generation）链路的最弱环节；传统稀疏检索器参数远小于 LLM，难以规模化。  
- **LLM‑驱动迭代检索**、**KG‑零样本问答**、以及 **检索‑引导对比学习** 正在突破这一瓶颈，使生成更 **事实可靠** 与 **可追溯**。  
- **生成式检索 ID**（如摘要式文档 ID）证明 **自然语言** 可直接用于检索索引，提升检索召回率。

### 2. 代表性工作

| 序号 | 标题 | 方法亮点 |
|------|------|----------|
| **2** | *LLatrieval: LLM‑Verified Retrieval for Verifiable Generation* | LLM **闭环反馈** 检索结果：若检索不到足以支持回答的文献，LLM 会 **反复更新检索请求**，直至满足 **supportability** 条件；在多项基线上实现 **SOTA**。 |
| **3** | *Bring Your Own KG: Self‑Supervised Program Synthesis for Zero‑Shot KGQA* | 使用 **LLM‑backed 符号代理** 探索未知 KG（随机起始节点 + 边标签），生成 **查询‑程序示例**，再利用 **检索增强推理** 预测程序；在 **GrailQA**、**MetaQA** 上分别提升 **27.89→?** 与 **58.02→?** 的 F1，且随探索深度与 LLM 能力提升。 |
| **30** | *Improving Hateful Meme Detection through Retrieval‑Guided Contrastive Learning* | 结合 **CLIP** 表示与 **检索**，构建 **hate‑aware嵌入空间**，通过 **检索‑引导对比学习** 增强对细微差别的敏感度，取得 **AUROC 87.0**，且支持 **增量添加新样本** 而无需重新训练。 |
| **62** | *Learning to Filter Context for Retrieval‑Augmented Generation* | 两阶段 **上下文过滤**：① 用 **词汇 & 信息论** 选出有用段落；② 训练 **过滤模型** 在测试时剔除无关上下文；在 **FLAN‑T5 / LLaMa‑2** 上提升 **抽取式 QA、长文本 QA、事实验证** 等六项任务的表现。 |
| **88** | *Summarization‑Based Document IDs for Generative Retrieval with Language Models* | 将 **文档摘要 / 关键短语** 直接作为检索 ID（**ACID**），替代传统整数/ n‑gram ID；在 **MSMARCO**、**NQ** 上提升 **Top‑10/20 Recall** 超过 **15 %**，展示 **可读自然语言 ID** 的有效性。 |
| **91** | *Non‑Parametric Memory Guidance for Multi‑Document Summarization* | 引入 **检索‑增强非参数记忆**：先用 **ANN** 检索相似候选句子，再在生成阶段通过 **copy‑mechanism** 融合记忆；在 **MultiXScience** 上提升摘要质量，说明 **外部记忆** 能补足信息不足的多文档摘要。 |

> **科普说明**：  
> - **可验证生成** 的核心是让模型不仅输出答案，还能提供 **可追溯的证据文档**。  
> - **检索‑引导对比学习** 通过拉近正样本（支持文档）与负样本（不相关文档）之间的向量距离，使模型更好地区分“是否为仇恨”或“是否为事实”。  
> - **生成式检索 ID** 让模型在生成检索词时直接输出 **摘要**，省去传统的倒排索引，提升检索的 **端到端** 效率。

---

## 四、推理能力提升：链式思考、Tree‑of‑Thought 与多模型协作

### 1. 共性观察
- **起始步骤** 对多步推理影响巨大；纠正起始一步可让 **小模型** 追赶大模型。  
- **自我校验**（Self‑Agreement、ART、FlipFlop）与 **多模态/多模型协作**（Peer Review、SAIE、MAgIC）在 **复杂推理** 场景普遍提升 **5–24 %** 的准确率。  
- **跨语言多步推理** 通过 **Cross‑ToT**（跨语言 Tree‑of‑Thought） 实现 **少交互** 高效推理。

### 2. 代表性工作

| 序号 | 标题 | 主要方法 |
|------|------|----------|
| **14** | *First‑Step Advantage: Importance of Starting Right in Multi‑Step Math Reasoning* | 通过 **更大模型** 引导 **小模型** 纠正起始步骤，提出 **QuestCoT**（先询问“如何开始”再链式推理），在 **GSM8K**、**SVAMP** 等数学数据集上提升 **+5–9 %**。 |
| **15** | *The ART of LLM Refinement: Ask, Refine, and Trust* | **ART** 框架在生成后 **提问** 判断是否需 **refine**，并 **排名** 初始与改进答案，实现 **+5** 分提升，且使用 **更小的判断模型** 节省代价。 |
| **26** | *Empowering Multi‑step Reasoning across Languages via Tree‑of‑Thoughts* | **Cross‑ToT** 将 **CoT** 推理树结构跨语言对齐，采用 **自洽跨语言提示**，显著降低交互次数并在多语言推理上取得 **SOTA**。 |
| **34** | *Towards Reasoning in Large Language Models via Multi‑Agent Peer Review Collaboration* | 模拟 **学术同行评审**：每个模型独立求解、评审他人、给出 **置信度**，随后 **修正**；在 **10** 个推理数据集上普遍超越单模型基线。 |
| **35** | *Just Ask One More Time! Self‑Agreement Improves Reasoning of Language Models* | **Self‑Agreement**：先采样多条推理路径，再让模型 **再次提问** 选择最被多数路径**赞同**的答案，兼容 **未知输入格式**，在六大推理基准上取得 **显著提升**。 |
| **45** | *Fast Chain‑of‑Thought: A Glance of Future from Parallel Decoding Leads to Answers Faster* | **FastCoT** 用 **并行解码 + 动态上下文窗口** 同时进行 **“先看未来”** 的并行推理与传统自回归，同时保持 **≈20 %** 推理加速、性能下降极小。 |
| **64** | *Aligning Large Language Models with Human Opinions through Persona Selection and Value–
