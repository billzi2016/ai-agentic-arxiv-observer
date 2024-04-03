# 2024-04-02 · cs.CL · Part 1/1

> 论文数：75 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑04‑02 cs.CL 研究动态报告**  
（共 75 篇论文，全部基于摘要原文撰写，未添加推测）

---

## Ⅰ 热点方向概览

| 方向 | 代表性议题 | 主流技术/创新 | 关键论文（编号） |
|------|------------|--------------|-------------------|
| **LLM 能力评估与改进** | 数值理解、对比集、幻觉抑制、极端推理、元评估、跨语言评估 | Anchor‑based numeral embedding、Contrast‑set生成、主动学习采样、极化校准、结构化提示、知识蒸馏 | 1、3、4、16、31、32、42、50、51 |
| **LLM 与软件工程的融合** | API 函数调用、函数调用超低延时、代码类型预测、规划域生成 | 条件掩码、模型蒸馏、程序化推理、主动学习、嵌入式函数调用 | 2、21、32、60、75 |
| **多模态 / 跨语言检索** | 语音‑文本匹配、跨语言检索、跨模态 NER、情感分析、跨语言视觉‑文本 | LLM‑初始化双编码器、知识增强检索、跨语言语义映射、视觉知识注入 | 7、34、22、30、55、74 |
| **医学/法律/行业垂直应用** | 病理报告肿瘤分期、法律论证、合同规范抽取、疫情事件检测 | 零标注 Prompt、指令微调、医学信息抽取、事件本体、知识图谱问答 | 5、40、62、14、58 |
| **社会舆情、偏见与伦理** | 刻板印象检测、性别辱骂、媒体偏见、道德评判、使用‑提及区分、群体领袖评估 | 多类分类+可解释 AI、主动学习标注、事件关系图、对比数据增强、提示引导 | 9、24、20、18、45、46、28 |
| **资源与基准建设** | 日语/韩语/非洲语模型、跨语言数据集、知识库问答基准、医学/法律/金融数据集 | 大规模公开预训练、跨语言自监督、元评估数据、对抗检索、RAG 基准 | 11、39、43、41、48、54、49 |
| **新颖方法论与工具** | 条件掩码、主动学习、结构化 Prompt 搜索、模块化推理、软标签、解释驱动训练、元学习 | SAMMO、CMAT、HADAS、Prompt‑KD、LM²、Self‑StrAE、Patch 数据集、REMATCH | 2、4、12、23、64、65、52、57 |

> **整体趋势**：  
> 1. **从“规模”转向“质量”**——大量工作聚焦在“如何让已有 LLM 更可靠、更可解释”，通过 **主动学习、对比数据、解释驱动的微调** 等手段降低对人工标注的依赖。  
> 2. **跨模态、跨语言融合** 正在突破单一文本的限制，尤其是 **LLM 预训练不需要语音/视觉数据**（论文 7）以及 **多语言弱资源的自监督**（论文 43、28）。  
> 3. **行业定制化** 越来越多采用 **零标注 Prompt**（5、40）或 **指令微调**（58）来快速落地。  
> 4. **安全/伦理** 成为独立热点：**幻觉、偏见、模型滥用检测**（4、33、24）以及 **模型自训练崩塌**（63）被系统化研究。  

---

## Ⅱ 热点方向深度报告

### 1️⃣ LLM 能力评估与改进

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 评测任务/数据 |
|------|----------|----------|----------|----------------|
| 1 | **Laying Anchors: Semantically Priming Numerals in Language Modeling** | 首次提出 **Anchor‑based** 语义预置，使 LLM 能在 **1~10 B** 的数值范围内学习数学上有根基的表示。 | 依据语料中数字分布生成锚点，直接在语言模型词表中植入数值语义。 | 多项数值理解任务（见内文），覆盖 **in‑domain / out‑domain** 数字。 |
| 3 | **Evaluating Large Language Models Using Contrast Sets** | 构造 **动/形/副词同义替换** 的对比集，检验 NLI 模型是否真实理解蕴含。 | 使用自动同义词替换保持语义，同时显著降低 **ELECTRA‑small** 在对比集上的准确率（72.5%），并通过 **对比增强微调** 恢复至 85.5%。 | SNLI 及其对比集。 |
| 4 | **Hallucination Diversity‑Aware Active Learning for Text Summarization** | 首个 **主动学习** 框架（HADAS）用于缓解 LLM 摘要幻觉，兼顾 **语义帧 / 语篇 / 可验证性** 三类细粒度幻觉。 | 通过多样性采样挑选最具代表性的幻觉样例进行少量人工标注，再用于微调。 | 三个摘要数据集，多个骨干模型。 |
| 16 | **Polarity Calibration for Opinion Summarization** | 引入 **极化校准（Polarity Calibration）** 通过强化学习把生成摘要的情感倾向与输入评论匹配。 | 奖励函数 = 极化距离 + 内容保真 + 语言自然度。 | 商品评论、政治议论文摘要。 |
| 31 | **Beyond Accuracy: Evaluating the Reasoning Behavior of Large Language Models – A Survey** | 综合评测 **推理行为** 的方法，指出多数 LLM 依赖表层模式而非深层推理。 | 归纳 **知识归因、因果分析、思维链** 等评估范式。 | 综述全景（不涉及实验）。 |
| 32 | **Understanding How CodeLLMs (Mis)Predict Types with Activation Steering** | 发现 LLM 在 **类型预测** 上存在对表层语法的脆弱性；提出 **激活引导（Activation Steering）** 通过内部激活调节激活隐含的语义机制。 | 对比 **Prompt**、**激活引导**，后者在跨语言（Python ↔ TypeScript）上更稳健。 | 自构造的对抗代码数据集。 |
| 42 | **Dissecting Paraphrases: The Impact of Prompt Syntax and supplementary Information on Knowledge Retrieval** | 构建 **34 M** 句式变体的探针 **CONPARE‑LAMA**，系统评估 **句法形式 vs. 补充信息** 对 PLM 知识检索的影响。 | 发现 **子句式（clausal）** 在加入额外信息时最有利。 | 多关系的知识检索实验。 |
| 50 | **Deconstructing In‑Context Learning: Understanding Prompts via Corruption** | 将 Prompt 划分为 **任务描述、示例输入、标签、内联指令** 四块，系统化探究 **结构/语义扰动** 对 1.5B‑70B 模型的影响。 | 发现 **重复文本** 提升性能，**30B+** 模型对语义更敏感；即使指令被语义破坏仍有提升。 | 10 数据集，分类/生成任务。 |
| 51 | **Long‑context LLMs Struggle with Long In‑context Learning** | 首次构建 **LongICLBench**，评测 15 种长上下文模型在 **2K‑50K** 输入的极端标签分类能力。 | 指出模型在 **标签空间大（174 类）** 时表现大跌，偏向后出现的标签。 | 6 数据集、28‑174 类。 |
| 57 | **Rematch: Robust and Efficient Matching of Local Knowledge Graphs** | 提出 **Rematch** AMR 相似度指标，兼顾 **结构相似** 与 **语义相似**，并引入 **RARE** 评价基准。 | 速度提升 5 倍，语义相似度在 STS‑B、SICK‑R 上领先 1‑5% 点。 | AMR 图匹配任务。 |
| 59 | **Emergent Abilities in Reduced‑Scale Generative Language Models** | 在 **1M‑165M** 参数、**简化预训练语料** 条件下，验证 **零样本学习** 能力仍可出现，表现相当于 **6×** 更大模型。 | 揭示 **数据简化+规模** 的指数关系。 | 多任务零样本评估。 |
| 60 | **LM²: A Simple Society of Language Models Solves Complex Reasoning** | 将 **分解‑求解‑验证** 三个子模型模块化（Decomposer、Solver、Verifier），并通过 **策略学习** 实现协同。 | 在 **MATH、JEEBench、MedQA** 上分别提升 8.1%‑9.7%。 | 复杂推理基准。 |
| 63 | **Collapse of Self‑trained Language Models** | 研究 **GPT‑2** 进行 **自训练（Self‑training）** 的长期效果，发现模型出现 **重复与崩塌** 的生成错误。 | 结果警示无约束自训练的风险。 | GPT‑2 自训练实验。 |

**趋势解读**  
- **对抗/对比数据** 仍是提升鲁棒性的首选（1、3、4、23、35）。  
- **主动学习** 正在从 **标注成本** 转向 **多样性驱动采样**（4、23、35、46）。  
- **解释驱动与激活调控**（32、52）展示了 **模型内部知识** 可被显式调动的潜力。  
- **长上下文与复杂推理** 仍是显著瓶颈（51、60），需要更高效的 **记忆/检索** 机制。

---

### 2️⃣ LLM 与软件工程、函数调用

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 对比/基线 |
|------|----------|----------|----------|-----------|
| 2 | **Octopus: On‑device language model for function calling of software APIs** | 构建 **Octopus** 系列（2B/3B/7B）专门微调以提升 **API 调用** 正确率。 | 采集 API 文档数据集、**条件掩码** 确保输出格式，提出 **新基准** 评测 API 调用能力。 | 超越 **GPT‑4** 在 API 调用任务上的表现。 |
| 21 | **Octopus v2: On‑device language model for super agent** | 2 B 参数模型在 **准确率、延迟、上下文长度** 上均优于 **GPT‑4**，上下文长度降低 95%。 | 结合 **RAG‑based 函数调用** 的 35 × 延迟提升。 | 对比 Llama‑7B + RAG。 |
| 32 | **Understanding How CodeLLMs (Mis)Predict Types with Activation Steering** | 如上，针对代码类型预测强化模型内部语义激活。 | **Activation Steering** 超越传统 Prompt。 |
| 60 | **LM²** | 如上，分解/求解/验证模块化为 **函数调用** 场景提供可复用框架。 |
| 75 | **Large Language Models as Planning Domain Generators** | 调研 7 种 LLM 在 **自然语言描述 → PDDL 规划域** 的自动生成能力。 | 对 9 个规划域、3 种描述风格进行自动评估；参数规模越大表现越好。 | 基准：手工生成域模型。 |

**趋势解读**  
- **本地部署** 与 **隐私/成本** 需求驱动 **小模型高效函数调用**（2、21）。  
- **程序化 Prompt** 与 **模型内部机制调度**（32、60）为 **自动化编程** 开辟新路径。  
- **规划域生成** 展示 LLM 在 **AI 规划** 领域的可迁移性，说明 **自然语言到结构化任务** 的桥梁正在形成。

---

### 3️⃣ 多模态 / 跨语言 检索与理解

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|----------|----------|----------|-----------|
| 7 | **Transforming LLMs into Cross‑modal and Cross‑lingual Retrieval Systems** | 用 LLM 初始化 **多模态双编码器**，实现 **102 语言** 语音‑文本匹配，仅在 21 语言上训练。 | 通过 LLM 多语言文本理解跨语言匹配，**Recall@1** 提升 10% 绝对。 | 跨语言语音‑文本检索。 |
| 34 | **SCANNER: Knowledge‑Enhanced Approach for Robust Multi‑modal Named Entity Recognition of Unseen Entities** | 两阶段 **实体候选‑知识检索**，并引入 **自蒸馏** 抵御噪标注。 | 多模态（图像+文本）实体识别，显著提升对 **未见实体** 的召回。 | MNER / GMNER 基准。 |
| 22 | **M2SA: Multimodal and Multilingual Model for Sentiment Analysis of Tweets** | 将已有英语推文情感数据 **扩展为多模态**（文本+图片），提供 **跨语言（多语言）** 基准。 | 发现 **情感调优的大模型文本编码器** 在多模态配置中仍是最佳。 | 多语言推文情感。 |
| 30 | **Self‑StrAE at SemEval‑2024 Task 1** | 在 **Self‑Structuring AutoEncoder** 中加入 **词汇重建** 与 **通道扩张**，在仅 **10 M** token 训练数据下仍保持高质量嵌入。 | 参数极简
