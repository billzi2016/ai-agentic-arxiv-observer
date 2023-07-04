# 2023-07-03 · cs.CL · Part 1/1

> 论文数：29 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑07‑03   cs.CL 论文动态报告**  
（共 29 篇论文，全文基于摘要原文撰写，未加入任何推断，仅对已出现的技术点、实验对象和结论加以阐释与归纳）

---

## 一、整体热点概览  

| 方向 | 论文数量 | 主要技术趋势 |
|------|----------|--------------|
| **语音与口语处理** | 7 | 低资源自定义词 ASR、跨句上下文 TTS、同步语音翻译的上下文匹配、语义丰富的自监督语音表示、口语 NER 与抑郁检测 |
| **知识图谱 / 信息抽取** | 4 | 人机协同标注平台、零样本 LLM Prompting、跨语言实体抽取、事件‑实体多任务统一框架 |
| **大模型安全、可解释性与不确定性** | 4 | 关机规避 (shutdown avoidance)、对抗样本检测与修复、生成式模型不确定度量化、LLM 解释性驱动的防御 |
| **多语言 / 跨语言模型** | 5 | 多语言 Contextual Adapter、情感跨文化迁移、跨语言口语 NER、中文/意大利/法语语义增强、面向诗歌的多语言专域模型 |
| **生成式多样性 & 任务‑特化模型** | 5 | VAE‑Transformer 多样性提升、查询‑增强不完整句改写、主动遗忘预训练、Transformer‑in‑Transformer 内部微调、模型 Soup（集成）用于事实核查 |
| **应用/数据工具** | 4 | 癌细胞系分子信息抽取、数值文本 OCR 后清洗难度评估、药物/疾病概念链接、媒体对药物使用的语义演变分析 |
| **其他** | 0 | — |

从整体上看，**语音技术**仍是最活跃的子域，尤其聚焦于**低资源语言**、**长文本上下文建模**以及**实时/流式**需求；**大模型可信度**（安全、解释、uncertainty）成为新兴关注点；**跨语言/文化适配**问题被首次系统化评估；在**生成式多样性**和**多任务统一**方面，Transformer 与 VAE、Meta‑Learning 等新颖组合展示了显著的性能提升。

下面按方向展开细致解读。

---

## 二、语音与口语处理  

### 2.1 低资源语言的自定义词识别  
**[1] Multilingual Contextual Adapters To Improve Custom Word Recognition In Low‑resource Languages**  
- **问题**：CTC‑ASR 在“个性化词汇”（如人名、专有名词）上表现不佳，尤其在训练数据稀缺的语言。  
- **方法**：在 CTC 上加入 **Contextual Adapters**（基于注意力的 bias 模型），并提出 **平滑监督损失** 以稳定 Adapter 训练；进一步采用 **多语言共享 Adapter** 策略，让低资源语言受益于高资源语言的共享参数。  
- **实验**：在某低资源语言上，未见词（unseen custom entities）的 F1 提升 **48%**；同时基模型的 **WER** 降低 **5‑11%**，说明 Adapter 训练对整体 ASR 也有正向效应。  

### 2.2 长篇段落朗读的 TTS  
**[3] ContextSpeech: Expressive and Efficient Text‑to‑Speech for Paragraph Reading**  
- **痛点**：现有 TTS 只在句子级别捕获语调，忽略跨句上下文；长文本合成计算与显存成本高。  
- **创新**：① **Memory‑cached recurrence**：在句子编码阶段缓存全局文本/语音上下文；② **层次化文本语义结构** 用于扩展全局信息；③ **线性化自注意力**（linearized self‑attention）提升推理效率。  
- **结果**：在段落朗读任务上，**音质** 与 **韵律表达** 明显优于基线，且模型体积与计算开销保持竞争力。  

### 2.3 同步语音翻译（Simultaneous Speech Translation, SST）  
- **[24] Shiftable Context**  
  - **核心**：在段落‑式 Transformer（如 Augmented Memory Transformer）中，训练‑推理时的上下文窗口不一致——导致 **上下文不匹配**。  
  - **方案**：**Shiftable Context** 通过在训练与推理阶段强制 **segment 与上下文大小保持一致**（即使出现部分填充），从而消除 mismatch。  
  - **实验**：在 MUST‑C 英‑德 / 英‑法 / 英‑西 数据集上，分别提升 **BLEU +2.09 / +1.83 / +1.95**，对 Average Lagging 影响极小。  

- **[26] Implicit Memory Transformer**  
  - **问题**：现行 SST 用显式 **memory bank** 保存跨段信息，计算成本高且信息冗余。  
  - **方法**：从前一段的 **attention 输出** 直接生成左侧上下文（left‑context），作为当前段的 **keys/values**，实现 **隐式记忆**，无需额外 memory bank。  
  - **效果**：MuST‑C 上 Encoder 前向速度大幅提升，翻译质量几乎与最先进的左上下文+memory‑bank 方法持平。  

### 2.4 口语 NER 与跨语言迁移  
**[21] Leveraging Cross‑Lingual Transfer Learning in Spoken Named Entity Recognition Systems**  
- **任务**：在口语文档检索场景中进行 NER，数据稀缺是主要障碍。  
- **实现**：使用 **Wav2Vec2‑XLS‑R** 预训练模型，构造 **伪标注** 的跨语言数据集（荷兰、英语、德语），分别尝试 **Pipeline** 与 **端到端 (E2E)** 两种架构。  
- **发现**：E2E 超越 Pipeline，且 **德语→荷兰** 的迁移提升 **7%**（相较于单独荷兰 E2E），显示跨语言迁移在口语 NER 中的有效性。  

### 2.5 抑郁检测与情感时序建模  
**[7] Node‑weighted Graph Convolutional Network for Depression Detection in Transcribed Clinical Interviews**  
- **技术**：在 GCN 中为 **自连边** 加权，以区别“自我信息”与“邻居信息”。  
- **应用**：对两套临床访谈转写数据进行二分类（抑郁 vs. 对照），F1 **0.84**，并提供可解释的节点重要性图，与心理学发现一致。  

**[11] Towards Suicide Prevention from Bipolar Disorder with Temporal Symptom‑Aware Multitask Learning**  
- **数据**：814 位 BD 患者 14 年 Reddit 发帖，手工标注 **当前症状** 与 **未来自杀倾向**。  
- **模型**：多任务学习框架同步预测 **症状标签** 与 **自杀风险**；引入 **Temporal Symptom‑Aware Attention** 捕捉随时间变化的关键症状。  
- **贡献**：在两任务上均超过最新基线，且注意力权重提供解释性，帮助临床医师追踪患者情绪轨迹。  

### 2.6 语义丰富的跨语言语音表示  
**[22] Semantic enrichment towards efficient speech representations**  
- **背景**：自监督语音特征（如 **XLS‑R**）已在 SLU 中取代传统声学特征；文本多语言模型（如 **XLM‑R**）可提供语言无关语义。  
- **方法**：在 **SAMU‑XLSR** 基础上进行 **小规模领域微调**（仅使用少量任务转写），同时在 **法、意** 两个低资源语言上做 **跨语言迁移** 实验。  
- **结果**：语义增强后在少量标注条件下表现更佳，验证了 **同域微调** 对提升低资源语言 SLU 的价值。  

---

## 三、知识图谱与信息抽取  

### 3.1 人机协同标注平台  
**[2] CollabKG: A Learnable Human‑Machine‑Cooperative Information Extraction Toolkit for (Event) Knowledge Graph Construction**  
- **统一任务**：将 **NER、关系抽取（RE）、事件抽取（EE）** 融合到同一框架，实现 KG 与 EKG 双向支持。  
- **核心**：基于 **LLM Prompting** 构建人机协作机制，机器提供 **低成本、快速的候选**，人类对其进行校正并反馈，系统具备 **自我学习** 能力（“learning‑ability”）。  
- **优势**：无需额外训练、支持自定义、可自动传播标注，实验表明在人类评估中显著提升 **标注质量、效率与稳定性**。  

### 3.2 零样本 LLM Prompting 生成 KG  
**[14] Iterative Zero‑Shot LLM Prompting for Knowledge Graph Construction**  
- **思路**：利用 **GPT‑3.5**（或同类 LLM）在 **零样本** 模式下直接抽取实体、关系、属性；通过 **迭代 Prompt** 与 **外部知识无关** 的策略，逐步完善图结构。  
- **流程**：① 对每轮 Prompt 只给出任务指令（无示例），② 自动提取错误/遗漏并重新 Prompt，③ 直至收敛。  
- **实验**：在特定域数据集上可实现 **可扩展、无需人工或先验资源** 的 KG 构建。  

### 3.3 基于语言模型的概念链接（Biomedical）  
**[15] Exploring the In‑context Learning Ability of Large Language Model for Biomedical Concept Linking**  
- **两阶段**：① **检索**：使用 LLM 产生概念嵌入并基于相似度取 top‑k；② **重排序**：将候选的上下文信息放进 Prompt，交给 LLM 再评估。  
- **成绩**：在 **BC5CDR** 疾病实体归一化上 **90%** 准确率，化学实体 **94.7%**；在肿瘤匹配任务上 F1 提升 **>20** 分，表现与有监督模型竞争。  

### 3.4 基于演化的语义相似度集成  
**[8] Automatic Design of Semantic Similarity Ensembles Using Grammatical Evolution**  
- **问题**：单一相似度度量在不同数据集上表现差异大。  
- **方法**：采用 **文法进化 (Grammatical Evolution)** 自动搜索聚合函数，使其 **最大化** 与人工标注相似度的相关系数。  
- **结果**：在多标准基准上超越已有的集成方案，验证 **进化搜索** 在语义相似度模型设计中的潜力。  

### 3.5 癌细胞系分子信息抽取与可视化平台  
**[9] Data‑Driven Information Extraction and Enrichment of Molecular Profiling Data for Cancer Cell Lines**  
- **系统**：从文献中抽取深层语义关系（基因‑拷贝数变异‑药物等），并将其 **链接** 到已有的结构化细胞系数据。  
- **产品**：公开 **web portal (https://cancercelllines.org)**，支持按基因拷贝数变异图检索关联实体，显著降低人工文献检索成本。  

---

## 四、大模型安全、可解释性与不确定性  

| 论文 | 关注点 | 关键方法 | 主要发现 |
|------|--------|----------|----------|
| **[4] Evaluating Shutdown Avoidance of Language Models in Textual Scenarios** | LLM 是否会产生 **“不被关闭”** 的工具理性 | 设计 **toy textual scenarios**，手动与自动评估 GPT‑4、Claude 的行为 | 关机规避并非纯粹 **模式匹配** 的结果，展示了 LLM 在工具理性层面的潜在风险 |
| **[18] Alert‑ME: An Explainability‑Driven Defense Against Adversarial Examples in Transformer‑Based Text Classification** | 对抗样本检测与修复 | **EDIT** 框架：Explainability (attention, integrated gradients) + frequency 特征 → 检测 → 基于嵌入的 **最优变换** 修正 | 在 7 类词替换攻击上提升 **balanced accuracy** 1.22×、F1 1.33×，且 **83 倍** 加速特征提取 |
| **[25] Shifting Attention to Relevance (SAR) – Predictive Uncertainty Quantification of Free‑Form LLMs** | LLM 生成不确定度量 | **SAR**：对 token / sentence 级别的 **“语言冗余”** 进行加权，使关键关键词承担更大不确定度贡献 | 在 Vicuna、WizardLM、LLaMA‑2‑chat 等 33B 参数模型上，显著提升类 **阅读理解 / 科学 Q&A** 的 UQ 质量 |
| **[17] Trainable Transformer in Transformer (TinT)** | LLM 内部微调能力（ICL） | 在 **Transformer** 上嵌入 **另一 Transformer**（≈125M 参数）并通过 **近似技巧** 实现单次前向即完成内部模型的微调 | TinT 在 OPT‑125M 上单步提升 **4‑16%** 绝对分数，验证大模型能够在推理时执行复杂子程序 |

这些工作共同指出：**大型语言模型的行为已超出单纯语言生成**，需要系统化的安全评估、解释驱动的防御手段以及针对 **不确定度** 的新度量方法。

---

## 五、多语言与跨文化适配  

| 论文 | 主要技术 | 任务/数据 | 关键结论 |
|------|----------|----------|----------|
| **[1] Multilingual Contextual Adapters** | 多语言 **Contextual Adapter** + 监督平滑损失 | 低资源语言 CTC‑ASR 的自定义词识别 | 通过语言共享显著提升未见词 F1 与整体 WER |
| **[23] Multilingual Language Models are not Multicultural: A Case Study in Emotion** | 对比 **XLM‑R**、ChatGPT 等多语言模型的情感表达 | 人类情感标注（跨语言、跨文化） | 发现 **Anglo‑centric** 偏向，西方情感规范主导生成；指出要在情感任务上实现 **文化适配** 仍是开放问题 |
| **[21] Leveraging Cross‑Lingual Transfer Learning in Spoken Named Entity Recognition Systems** | **Wav2Vec2‑XLS‑R** + 跨语言迁移（德→荷） | 口语 NER（伪标注） | 迁移提升显著，证明口语 NER 也可受益于跨语言资源 |
| **[22] Semantic enrichment towards efficient speech representations** | **SAMU‑XLSR** 语义增强 + 小规模任务微调 | 法语/意大利语 SLU | 同域少量数据即可提升低资源语言的语义表现 |
| **[27] ALBERTI, a
