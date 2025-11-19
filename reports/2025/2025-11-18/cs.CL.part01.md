# 2025-11-18 · cs.CL · Part 1/1

> 论文数：46 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑18 cs.CL 研究动态报告  
（共 46 篇论文）

---

## 一、热点方向概览  

| 方向 | 关键议题 | 代表性工作 | 主要技术趋势 |
|------|----------|------------|--------------|
| **1. 知识‑检索增强的“大模型 + 专业领域”** | 将大规模语言模型（LLM）与结构化或半结构化专业知识库深度耦合，实现灾害情报、医学编码、音乐、金融 ESG 等垂直任务的可信推理。 | MoRA‑RAG、HiEAG、Synthetic Clinical Notes、MuCPT、EulerESG、AfriSpeech‑MultiBench、MedBench v4、Tell Me | **Mixture‑of‑Retrieval、Agentic Chunking、RAG‑全流程闭环、合成数据驱动的长尾扩展、元数据‑驱动的检索增强、跨模态检索+情感检索** |
| **2. 图/超图与结构化推理的新路径** | 用图结构（或超图）捕获文本中多粒度关系，实现情感分析、选答、事实抽取等任务的更高鲁棒性。 | HyperABSA、Relation‑Extraction + KG‑MCQ、SMRC、SMRC‑MCTS、Symbolic Localization (SymLoc) | **动态超图构造、层次聚类加速‑fallback、基于符号语言学的注意力方差定位、交叉模态知识图匹配、Monte‑Carlo Tree Search 对推理路径进行细粒度监督** |
| **3. 对齐、安全、鲁棒性** | 研究 LLM 在对齐失效、幻觉、偏见、标签长度偏差等方面的根因，并提出低成本破解/防御或校准方法。 | Stealth Fine‑Tuning、TSSF、SymLoc、NCC、ConInstruct、HiEAG‑解释、Label‑Length‑Bias、Bias‑in‑, ‑out、Entropy‑Guided Reasoning Compression、Verbalized Probability Distribution | **自生成 CoT 攻击、加权层次安全判断、符号触发注意力方差分析、全标签归一化校准、层级‑Prompt‑调优、熵驱动的压缩‑⇔‑探索平衡、基于概率分布的信心估计** |
| **4. 教育、心理健康与交互式代理** | 利用 LLM/Agent 框架实现工具使用、情感规划、数学错误纠正等场景的自适应交互。 | Agent‑R1、SMRC、Tell Me、ConInstruct、SMRC‑MCTS、Agent‑R1 RL 框架、Val‑or、Deep‑Prompt‑Per‑Sample (GPS) | **端到端强化学习的 MDP 抽象、学生推理对齐、任务‑层次的指令冲突检测、基于 LLM‑judge 的科学发现、Per‑sample Prompt 生成** |
| **5. 新基准与数据集构建** | 为评估提供更原始、跨域、低资源或高难度的测试平台。 | ATLAS、HazardRecQA、LiveRAG、AfriSpeech‑MultiBench、AraLingBench、MedBench v4、Claim‑Extraction Metric (Czech/Slovak)、HEBTEASESUM、Quadratic Heaps’ Law、Strategic Innovation Management | **全新原创题目、Item‑Response‑Theory 难度标注、跨语言人类标注、医学/政治/科学多学科混合、历史文本自动标注、长尾 ICD 合成、口语‑噪声多方位 ASR** |

---

## 二、代表性工作深度解读  

### 1️⃣ MoRA‑RAG：面向多灾害情报的检索增强 LLM 框架  
- **任务场景**：后灾害侦察报告（文字叙述）→ 多灾害交互理解与推理。  
- **核心贡献**  
  - **Mixture‑of‑Retrieval**：对不同灾害类型（7 种）维护专属数据库，查询时动态路由，提高检索命中率。  
  - **Agentic Chunking**：在检索前对报告进行上下文保持的块划分，防止跨块信息丢失。  
  - **Verification Loop**：迭代检查答案证据是否足够，若不足则自动细化查询并重新检索，显著降低幻觉。  
- **实验**：构建 HazardRecQA（90 场灾害、7 类），MoRA‑RAG 在多模型上最高 94.5% 准确率，超越零样本 LLM 30% 与现有 RAG 系统 10%。  
- **意义**：展示了“结构化+动态检索+自检循环”在高风险领域的可信信息提取范式，为灾害韧性决策提供可审计的情报。

### 2️⃣ HiEAG：层次化证据增广生成用于跨模态误信息检测  
- **任务**：多模态（图文）“上下文外”误信息检测，重点评估图文与外部事实证据的一致性。  
- **创新**  
  - **Evidence Reranking**：使用 **Automatic Evidence Selection Prompting (AESP)** 自动挑选最相关证据。  
  - **Evidence Rewriting**：通过 **Automatic Evidence Generation Prompting (AEGP)** 把证据转化为适配 MLLM 的自然语言形式。  
  - **解释生成**：在检索‑生成‑验证三阶段提供可解释的判断理由。  
- **结果**：在多个公开 OOC 误信息基准上，HiEAG 的整体准确率均超过前沿 SOTA，且通过指令微调提升了对罕见检索场景的适配能力。  

### 3️⃣ Synthetic Clinical Notes for Rare ICD Codes  
- **痛点**：ICD 编码呈长尾分布（MIMIC‑III 中稀有码数千），导致宏观 F1 低。  
- **方法**  
  - 基于真实共现模式、ICD 描述、同义词与层次结构，构造 **结构化 Prompt**，使用 LLM 合成 90 k 条包含 7 902 个稀有码的出院摘要。  
  - 在 **PLM‑ICD**、**GKI‑ICD** 两种 SOTA Transformer 上进行微调。  
- **实验**：宏观 F1 小幅提升（≈ +1.2%），微观 F1 基本持平，证明高质量合成数据能在公平性（长尾）上带来可测的增益。  

### 4️⃣ HyperABSA：从图到超图的多层关系建模  
- **背景**：ABSA 中常出现“一条评论多种情感”与“短文本上下文稀疏”。  
- **技术要点**  
  - 动态 **超图** 构造：对每条样本进行层次聚类，自动生成跨多个 aspect‑opinion 的超边。  
  - **加速‑回退截断 (acceleration‑fallback cutoff)**：自适应决定聚类层次，兼顾效率与细粒度。  
- **效果**：在 Lap14、Rest14、MAMS 三数据集上均超越强图基线，尤其在 RoBERTa 背景下提升显著。  

### 5️⃣ SymLoc：符号化定位幻觉的首个框架  
- **问题**：LLM 幻觉往往由符号触发（否定、数字、实体等），但现有定位方法忽视了符号的特殊语义。  
- **方法**  
  - 基于 **Symbolic Linguistic Knowledge**（词法/句法符号表）追踪每层注意力对这些符号的处理。  
  - 量化 **Attention Variance**，发现 2‑4 层的注意力方差急剧放大，否定词导致“灾难性”不稳定。  
- **发现**：即使是更大的 Gemma 系列模型，幻觉率仍在 78 %–84 % 区间，说明幻觉根源是 **早期符号语义处理失效**，而非生成阶段的噪声。  

### 6️⃣ DeepEL：LLM 深度贯穿实体链接全流程  
- **传统缺口**：LLM 只被用于消歧或表征阶段，缺乏端到端协同。  
- **DeepEL 设计**  
  - **全流程嵌入**：检索、候选生成、消歧、答案验证全部使用 LLM。  
  - **自我验证机制**：基于全句上下文的全局信息，LLM 能自行纠正先前的消歧结果。  
- **实验**：10 个 EL 基准上 F1 提升 2.6%（跨域提升 4%），验证了深度 LLM 融合的有效性。  

### 7️⃣ ATLAS：高难度跨学科科学推理基准  
- **规模**：≈ 800 条原创题目，覆盖数学、物理、化学、生物、CS、地球科学、材料科学七大领域。  
- **特点**  
  - **原创性 + 防污染**：全部题目由博士以上专家全新设计或大幅改编。  
  - **开放式答案**：要求 LaTeX 多步推理，而非简单多项选择。  
  - **LLM‐judge 评估**：通过多模型评审实现细粒度评分。  
- **初步结果**：主流模型在 ATLAS 上出现显著性能分层，提供了区分“前沿 AGI”与“普通大模型”的可靠尺子。  

### 8️⃣ ConInstruct：冲突检测与解决指令基准  
- **发现**：多数专有 LLM 能检测冲突（F1 ≈ 91%），但 *很少* 主动告知用户或请求澄清。  
- **意义**：指向指令遵循能力的盲点——模型在冲突情境下仍倾向“一刀切”，需要在对话交互层面加入冲突解释机制。  

### 9️⃣ GPS：通用‑样本级 Prompt 生成器  
- **优势**：不需任务特定微调，只通过强化学习在多任务上学习“每个输入的最佳提示”。  
- **表现**：在 GSM8K 上达到 SOTA，在文本简化、摘要、分类等任务上均居于前列，展示了 **Prompt‑as‑a‑service** 的可行路径。  

### 10️⃣ 其他值得关注的创新  

| 主题 | 论文 | 亮点 |
|------|------|------|
| **自监督压缩** | Entropy‑Guided Reasoning Compression | 通过熵导向的双向训练，使 CoT 长度压缩至 20% 且保持/提升精度。 |
| **信心估计** | Let the Model Distribute Its Doubt | 让 LLM 输出全概率分布，促进更细致的置信度评估，Brier 分数提升约 6× 计算效率。 |
| **多语言/低资源** | AfriSpeech‑MultiBench、HEBTEASESUM、AraLingBench、Kurdish Tokenization、Historical NLP Ground Truth | 系统性提供非英语、低资源语言的评估/数据构建方案，推动全球化 NLP。 |
| **
