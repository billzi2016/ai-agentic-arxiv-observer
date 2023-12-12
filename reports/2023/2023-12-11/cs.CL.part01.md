# 2023-12-11 · cs.CL · Part 1/1

> 论文数：29 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑12‑11 cs.CL 研究动态报告  
（共 29 篇论文）

---

## 一、热点方向概览  

| 方向 | 关键议题 | 代表性论文（编号） |
|------|----------|-------------------|
| **1️⃣ 知识图谱与 LLM 融合** | 将显式的常识/专业知识注入大模型，缓解“幻觉”并提升专门任务表现。 | 1、11、26、17 |
| **2️⃣ 多模态 Meme 与社交媒体分析** | 统一文本‑图像特征进行主题/立场挖掘，提供统一工具链。 | 3、4、18 |
| **3️⃣ Prompt / 微调范式深化** | 大模型通过软提示、元提示或任务无关的 Prompt 直接完成多任务。 | 5、13、15、23 |
| **4️⃣ 安全、可控生成** | 在降低毒性/偏见的同时保持流畅度、事实性。 | 6、9、10、16、19 |
| **5️⃣ 多语言 / 数据不平衡学习** | 任务顺序、预训练‑微调策略帮助低资源语言/任务。 | 7、8、21 |
| **6️⃣ 检索粒度与增强** | 细粒度（命题）检索提升检索增强语言模型的效果。 | 24、25 |
| **7️⃣ 评测基准与透明化** | 情感/偏见/因果等新基准，推动开源训练全流程。 | 14、15、22、29 |
| **8️⃣ 细粒度实体、设计知识建模** | 超细粒度实体类型、专利知识图谱结构化等。 | 12、17 |
| **9️⃣ 低资源语音/对话** | 数据增强在超低资源语言意图识别的功效。 | 13 |
| **10️⃣ 模型分析与解释** | 揭示 PLM 中词义上下文化位置、标签平滑作用等。 | 20、21、26 |

> **整体趋势**：  
> - **知识‑驱动**（KG、数据库、专利）正成为提升 LLM 稳定性与专业性的核心手段。  
> - **多模态、跨语言** 的统一框架（尤其是 meme 与社交媒体）在社会化 AI 场景中快速落地。  
> - **Prompt 化** 继续渗透，从软提示到元提示再到自动化 Prompt 生成，形成“一模型多任务”范式。  
> - **安全/公平** 与 **透明开放** 的需求同步增长，出现了从**毒性门控**到**偏见评估框架**的系统化方案。  

下面对每篇论文进行更细致的解读，先按方向归类，再在同一方向内部比较差异与亮点。

---

## 二、方向 1️⃣：知识图谱与 LLM 融合  

### 1. IEKG: A Commonsense Knowledge Graph for Idiomatic Expressions (1)  
- **贡献**：构建 **IEKG**，在 ATOMIC2020 基础上扩展出成语（idiomatic expression, IE）的常识图谱。  
- **方法**：将预训练语言模型（PTLM）转化为 **knowledge model (KM)**，通过图谱让模型显式编码 IE 的隐喻解释。  
- **实验**：多种 PTLM（BERT、RoBERTa 等）经 IEKG 注入后，在自动评测与人工标注的 IE 理解任务上显著提升，且能迁移到未见过的 IE。  
- **应用**：增强自然语言理解（NLU）系统对非组合意义的处理，尤其在机器翻译、情感分析等对成语理解要求高的场景。

### 2. KnowGPT: Knowledge Graph based Prompting for Large Language Models (11)  
- **贡献**：提出 **KnowGPT** 框架——在不改动闭源 LLM 参数的前提下，用 **hard prompt** 把知识图谱（KG）中的关键事实注入模型。  
- **核心模块**：① **知识抽取**：从 KG 中筛选最具信息量的三元组；② **上下文感知 Prompt 构造**：自动生成 “事实+问题” 形式的指令。  
- **实验**：在 OpenbookQA、CommonsenseQA 等 3 大基准上取得 **92.6%** 正确率，逼近人类水平，显著优于仅使用原始 Prompt 或检索‑后‑生成方案。  

### 3. ConvD: Attention Enhanced Dynamic Convolutional Embeddings for Knowledge Graph Completion (26)  
- **贡献**：针对知识图谱补全任务提出 **ConvD**，用 **动态卷积核**（由关系嵌入自适应生成）代替固定卷积核，提升实体‑关系交互。  
- **创新点**：① 动态卷积直接把 **relation embeddings** 变形为多个内部卷积核；② **先验知识‑优化的注意力** 为每个卷积核分配权重。  
- **结果**：在 FB15k‑237、WN18RR 等四大 KG 完成数据集上平均提升 **3.3%–14.7%**，且参数量下降 **50%–85%**。  

### 4. Linguistic and Structural Basis of Engineering Design Knowledge (17)  
- **贡献**：大型专利语料（33,881 张专利）转化为 **knowledge graph**，系统分析专利描述的语言与结构模式。  
- **发现**：实体/关系的 Zipf 分布揭示 **64** 类通用实体语法与 **37** 类关系语法；四种 3‑node 与 4‑node 子图模式对应 **序列、聚合、层级** 三大结构。  
- **意义**：为 LLM 在工程设计领域生成符合专业语言的答案提供结构化的 **语料‑图谱‑模式** 指南。

#### 方向小结  
- **共性**：均以显式的三元组/图谱形式提供外部事实，避免模型单纯凭统计学习产生幻觉。  
- **差异**：IEKG 偏向 **常识/语言**（成语），KnowGPT 侧重 **通用 KG 检索‑Prompt**，ConvD 专注 **KG 完成的表征学习**，而 (17) 探索 **专利领域的语言结构**。  
- **亮点**：动态卷积（ConvD）和自动 Prompt 生成（KnowGPT）展示了 **图谱与深度模型的更紧耦合**，为后续“知识‑驱动 LLM”提供可复制的技术路径。

---

## 三、方向 2️⃣：多模态 Meme 与社交媒体分析  

### 1. PromptMTopic: Unsupervised Multimodal Topic Modeling of Memes using Large Language Models (3)  
- **任务**：在 **无监督** 条件下，对 **文本+图片** 组合的 meme 进行主题建模。  
- **方法**：利用大语言模型的 **prompt** 能力，把图像通过 OCR/视觉特征转化为文本提示，再让 LLM 进行 **跨模态主题推断**。  
- **实验**：在三大真实 meme 数据集上，主题一致性、可解释性均优于传统 LDA、BERTopic 等基线，并能捕获文化热点（如政治讽刺、网络梗）。  

### 2. MATK: The Meme Analytical Tool Kit (4)  
- **贡献**：提供 **开源库**，统一管理 meme 数据、模型、评估基准，填补 “缺少统一复现平台” 的空白。  
- **功能**：① 数据加载 & 预处理（文本、图像、元信息）；② 多模态模型（ViLT、CLIP、BLIP）训练与评估；③ 可视化分析（注意力热图、特征重要性）。  
- **意义**：降低 meme 研究的技术门槛，促进 **模型公平比较** 与 **可解释性研究**。  

### 3. UstanceBR: a social media language resource for stance prediction (18)  
- **资源**：巴西葡萄牙语 Twitter 语料，**86.8k** 带标签立场（赞成/反对/中立）与用户网络信息。  
- **特点**：提供 **文本 + 社交网络结构** 双模态特征，支持 **零样本** 立场迁移实验。  
- **基线**：使用 BERT+图网络（GAT）等方法得到的基线在本语料上达到 **约 73%** F1。  

#### 方向小结  
- **共性**：都关注 meme/社交媒体的 **多模态** 与 **文化语义**，并提供或使用 **统一评测**。  
- **差异**：PromptMTopic 强调 **无监督主题发现**，MATK 提供 **工具链与复现基准**，UstanceBR 则侧重 **立场预测** 与 **网络结构**。  
- **趋势**：随着 meme 在公共舆论中的影响力提升，**统一资源、可解释的跨模态模型** 将成为主流需求。

---

## 四、方向 3️⃣：Prompt / 微调范式深化  

### 1. Generative Large Language Models Are All‑purpose Text Analytics Engines (5)  
- **核心**：把 7 项临床 NLP 任务统一为 **text‑to‑text** 格式，使用 **GatorTronGPT**（20B 参数）进行 **soft prompt** 微调。  
- **创新**：只更新 **可训练的向量（soft prompts）**，保持 LLM 参数冻结，实现 **一次模型，多任务部署**。  
- **成果**：在概念抽取、关系抽取、概念归一化、缩写消歧、自然语言推理等任务上，5/7 超越任务专属 transformer，平均提升 **3%–10%**。  

### 2. On Meta‑Prompting (23)  
- **理论**：使用 **范畴论** 建模 **in‑context learning（ICL）** 与 **meta‑prompting（生成 Prompt 的 Prompt）** 的抽象行为。  
- **发现**：在形式上说明 **任务不可知性**（task‑agnostic）和 **不同 meta‑prompting 方法的等价性**，并通过实验证实 meta‑prompting 能提升生成质量。  

### 3. GPTBIAS: A Comprehensive Framework for Evaluating Bias in Large Language Models (15)  
- **方法**：基于 **GPT‑4** 自动生成 **Bias Attack Instructions**，让模型在“攻击性提示”下暴露潜在偏见。  
- **输出**：提供 **bias score**、偏见类型、受影响人群、关键词、产生原因以及改进建议，提升评估的 **可解释性**。  

#### 方向小结  
- **共性**：均把 **Prompt** 看作 **模型与任务的桥梁**，并通过 **软提示 / 自动 Prompt 生成** 实现 **“一模型多任务”** 或 **偏见检测**。  
- **差异**：(5) 强调 **实际任务的软提示微调**，(23) 提供 **理论框架**，(15) 则利用 **强大的 LLM（GPT‑4）** 生成 *攻击性* Prompt 来测评偏见。  
- **趋势**：Prompt 正从 **工程技巧** 演化为 **可形式化、可评测、可自动化** 的核心研究对象。

---

## 五、方向 4️⃣：安全、可控生成  

### 1. GTA: Gated Toxicity Avoidance for LM Performance Preservation (6)  
- **问题**：现有 **Controllable Text Generation（CTG）** 方法在抑制毒性时往往牺牲流畅度、主题一致性等指标。  
- **方案**：在任意 CTG 方法前加入 **Gate**（阈值）决定是否执行毒性过滤，从而 **最小化对原始生成的干预**。  
- **结果**：在多数据集（RealToxicityPrompts、HateSpeech）上保持与原 CTG 方法相近的毒性降低率，同时显著提升 **困惑度、语法正确率**。  

### 2. Unlocking Anticipatory Text Generation: A Constrained Approach for Large Language Models Decoding (9)  
- **核心**：把文本生成视为 **future‑constrained** 优化问题，使用 LLM 预测 **约束满足度**（如关键词出现、事实一致性），并在解码时引导搜索。  
- **实验**：在 **关键词约束生成**、**毒性降低** 与 **问答事实性** 三项任务上均超越基线解码（如 nucleus sampling），证实约束引导的有效性。  

### 3. Decoupling SQL Query Hardness Parsing for Text‑to‑SQL (10)  
- **思路**：将 **SQL 难度** 与自然语言问题解耦，先估计查询的硬度，再根据难度选择不同的解码策略（轻/重模型），降低整体解析压力。  
- **表现**：在 Spider 开发集上刷新 **Fine‑tuning** 方案的 SOTA 成绩。  

### 4. BoschAI @ Causal News Corpus 2023 (16)  
- **任务**：因果关系抽取与 **cause/effect span** 标注。利用 **多层序列标注 + 合成数据增强**，在 Subtask‑2 中取得 **72.8 F1**（领先 13 分）。  

### 5. TaCo: Targeted Concept Erasure Prevents Non‑Linear Classifiers From Detecting Protected Attributes (19)  
- **目标**：在不重新训练整个模型的情况下，消除 **latent representation** 中的敏感属性信息，使 **非线性** 分类器也难以恢复。  
- **方法**：针对性矩阵投影 + 对抗学习，显著降低性别/种族属性检测准确率（下降 30%+），且对主任务（如情感分类）几乎无损。  

#### 方向小结  
- **共性**：均在 **约束 / 过滤** 层面控制生成质量，兼顾 **安全** 与 **保真**。  
- **差异**：GTA 侧重 **模型内部门控**，Unlocking 提出 **解码层约束**，TaCo 关注 **内部表示公平性**，而 (10) 和 (16) 则把约束用于 **特定结构化任务**（SQL、因果抽取）。  
- **趋势**：从 **粗粒度的毒性过滤** 向 **细粒度、任务感知的约束/消歧** 转变，且越来越多地 **保留原模型性能**。

---

## 六、方向 5️⃣：多语言 / 数据不平衡学习  

### 1. Order Matters in the Presence of Dataset Imbalance for Multilingual Learning (7)  
- **实验**：对多任务学习（MTL）中的 **高低资源任务顺序** 进行系统化比较。  
- **方法**：先在 **高资源语言** 上预训练 → 再在 **混合任务**（高/低资源）上微调。  
- **发现**：此 **两阶段训练** 在 NMT 与多语言语言建模上 consistently 超过 static‑weighting 基线，尤其在 **极度不平衡
