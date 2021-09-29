# 2021-09-28 · cs.CL · Part 1/1

> 论文数：29 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑09‑28 cs.CL 每日研究动态报告  

## 一、整体概览  

本日共收录 **29 篇** 计算语言学（Computer Science → Computation and Language）领域的预印本，涵盖 **多语言跨模态理解、知识库问答、对话系统、语言偏见与公平、可解释与低资源模型、少样本学习与生成控制、以及面向特定行业的应用** 等多个热点方向。以下报告按研究主题进行归类，先给出每一方向的共性洞察，再逐篇阐释核心贡献、技术路线、任务场景与实验验证，力求让非专业读者也能把握每项工作的实质意义。

> **注**：所有专有名词、模型名称、数据集名称均保留原文（英文）不作翻译，确保信息的完整可检索性。

---

## 二、热点方向与代表性工作  

### 1、**多语言跨模态与视觉–语言推理**  
- **共性趋势**：传统视觉‑语言数据集（如 ImageNet）几乎全部基于英语检索，导致模型在非英语言/文化上表现下降。新工作趋向 **从本土语言语者出发** 采集概念与图像，以构建真正多语言、多文化的评测基准。  
- **代表性论文**  
  - **[1] Visually Grounded Reasoning across Languages and Cultures**  
    - **创新点**：提出 **MaRVL**（Multicultural Reasoning over Vision and Language）数据集，概念与图像由 **印尼语、中文、斯瓦希里语、泰米尔语、土耳其语** 的母语者自行挑选，随后让同语者针对图像对生成真假陈述。  
    - **实验发现**：主流跨语言预训练模型（如 mBERT、ViLT 等）在英语监督下的高性能 **难以迁移**，在目标语言上表现远低于专门的英语基线。此结果呼吁社区重新审视“语言‑文化通用”能力的评估标准。  

### 2、**知识库问答（KBQA）通用化**  
- **共性趋势**：现有 KBQA 系统多聚焦 **单一知识库**（DBpedia / Wikidata）且仅支持 **多跳推理**。新方案通过 **模块化设计** 与 **规则扩展**，实现对 **不同 KB** 甚至 **时间推理** 的统一处理。  
- **代表性论文**  
  - **[2] SYGMA: System for Generalizable Modular Question Answering Over Knowledge Bases**  
    - **三大模块**：① KB‑agnostic 问题理解；② 可插拔的推理规则（支持多跳、时间等）；③ KB‑specific 映射与答案抽取。  
    - **实验**：在 DBpedia 与 Wikidata 两大 KB 上分别评测多跳与新建 **TempQA‑WD1**（时间 KBQA）基准，SYGMA 在所有设置上均优于专门针对单一 KB 调优的系统，展示了真正的 **跨库、跨推理类型** 可扩展性。  

### 3、**多语言对话与任务导向系统**  
- **共性趋势**：对话系统数据仍以 **英文书面对话** 为主，真实口语（含 ASR 错误）与跨语言迁移仍是瓶颈。两类新工作分别从 **口语噪音** 与 **跨语言迁移** 两个维度提升系统鲁棒性。  
- **代表性论文**  
  - **[4] "How Robust r u?": Evaluating Task‑Oriented Dialogue Systems on Spoken Conversations**  
    - **贡献**：发布 **口语任务导向对话基准**，覆盖多域对话状态追踪与知识驱动响应。实验表明，仅用书面数据训练的 SOTA 模型在此基准上显著退化，使用 **n‑best ASR 结果融合** 可部分恢复性能。  
  - **[10] Cross‑lingual Intermediate Fine‑tuning improves Dialogue State Tracking**  
    - **思路**：先对多语言预训练模型进行 **跨语言中间任务微调**（利用 200K 条并行电影字幕），再在极少目标语言对话标注上微调。  
    - **结果**：在 **MultiWoZ（英‑中）** 与 **Multilingual WoZ（英‑德、英‑意）** 上，**Joint Goal Accuracy 提升 20%+**，并在仅 10% 目标语言数据或零样本设置下仍保持优势，验证了“**中间任务桥接语言差异**”的有效性。  

### 4、**语言偏见与公平性评估**  
- **共性趋势**：从 **词向量层面** 到 **下游任务层面**，性别/族群偏见仍普遍存在。最新工作既提供 **新的度量方法**（如 gyrocosine、标记属性偏差），也提供 **对应的去偏方法与专用测试集**。  
- **代表性论文**  
  - **[15] Identifying and Mitigating Gender Bias in Hyperbolic Word Embeddings**  
    - **新度量**：**gyrocosine bias** 用于在超球面（Poincaré）空间中量化性别倾向。  
    - **去偏方法**：**Poincaré Gender Debias (PGD)**，在保持语义结构的前提下显著降低偏置。  
  - **[24] Marked Attribute Bias in Natural Language Inference**  
    - **观察**：NLI 数据中出现 **标记属性偏差**（即模型倾向于把男性实体视为默认属性），现有去偏嵌入并未缓解。提出 **新的后处理去偏方案**，在标记属性测试集上刷新最佳成绩。  
  - **[25] Second Order WinoBias (SoWinoBias) Test Set for Latent Gender Bias in Coreference Resolution**  
    - **贡献**：构建 **SoWinoBias** 测试集，捕捉 **潜在性别偏见**（不出现显式性别词）。评估表明多数现有去偏技术仍难以完全消除此类隐式偏差。  

### 5、**可解释、低资源与微模型**  
- **共性趋势**：对实际部署尤其是 **医疗、心理健康、法律等高风险领域**，模型的 **解释性、少样本学习能力与资源效率** 成为关键。  
- **代表性论文**  
  - **[5] Instance‑Based Neural Dependency Parsing**  
    - **方法**：采用 **实例‑基推理**，将训练集中每条依存边作为“记忆”，在预测时通过相似度比较直接检索并标记边，因而每个输出都有可追溯的**实例解释**。在标准依存解析基准上仍保持竞争性能。  
  - **[16] Micromodels for Efficient, Explainable, and Reusable Systems: A Case Study on Mental Health**  
    - **架构**：**微模型**（micromodel）由若干解释性子模块组成，可嵌入领域知识并在 **抑郁、PTSD、 自杀风险** 三大任务上实现 **强鲁棒低资源表现**，且提供全过程可解释的决策路径。  
  - **[9] Active Learning for Argument Mining: A Practical Approach**  
    - **核心**：系统性比较 **多种主动学习策略** 在 **Argument Unit Recognition and Classification (AURC)** 上的效果，实验显示仅标注 **约 30%** 的样本即可达到与全数据训练相近的深度学习性能，显著降低标注成本。  

### 6、**少样本学习、提示工程与高效推断**  
- **共性趋势**：利用 **大模型的强通用能力**，通过 **提示（Prompt）**、**教师‑学生蒸馏** 或 **Adapter** 等轻量化技术，在 **极少标注** 的情形下仍能取得可观性能。  
- **代表性论文**  
  - **[6] Template‑free Prompt Tuning for Few‑shot NER**  
    - **创新**：无需手工设计模板，直接把 **实体位置的词** 视作 **LM 预测的 pivot word**；并通过 **自动搜索** 确定最佳标签词。实验显示在少样本 NER 场景下 **比传统模板方法快 1930 倍**，且精度更高。  
  - **[3] Exploring Teacher‑Student Learning Approach for Multi‑lingual Speech‑to‑Intent Classification**  
    - **流程**：用 **mBERT** 作为教师模型，以合成的 **中英双语语音** 为学生模型的训练信号。学生模型在多语言意图分类任务上从 **89.40%→91.02%**，验证了 **跨模态蒸馏** 能有效缓解语料不足。  
  - **[19] Single‑dataset Experts for Multi‑dataset Question Answering**  
    - **技术**：为每个阅读理解数据集训练轻量 **Adapter**（Houlsby et al., 2019）形成 **MADE（Multi‑Adapter Dataset Experts）**，共享底层 Transformer。MADE 在同分布上超越统一多任务模型，且 **参数平均** 后在零样本/少样本迁移上表现更佳，展示了 **模块化适配** 的实用价值。  

### 7、**生成控制与文本简化**  
- **共性趋势**：大模型生成的文本往往缺乏 **细粒度约束**（情感、风格、毒性等）。同样，**简化文本** 能提升下游阅读理解系统的表现。  
- **代表性论文**  
  - **[8] PPL‑MCTS: Constrained Textual Generation Through Discriminator‑Guided MCTS Decoding**  
    - **框架**：将约束视为 **树搜索的奖励函数**，使用 **Discriminator** 评估每个候选序列的约束符合度；搜索策略包括 **Monte Carlo Tree Search (MCTS)** 与 **基于重排的简单方法**。在 **法语／英语情感控制** 以及 **影评极性** 两项任务上实现 **SOTA**，且无需对语言模型进行微调。  
  - **[22] Text Simplification for Comprehension‑based Question‑Answering**  
    - **贡献**：构建 **Simple‑SQuAD**（SQuAD 的简化版），并通过 **风格迁移 + 自动阈值筛选** 生成简化句子。实验显示，使用简化文本后 **Exact Match 提升 2.04%、F1 提升 1.74%**，说明简化对阅读理解有实际增益。  

### 8、**标注质量、数据集构建与评测基准**  
- **共性趋势**：标注过程本身的 **主观性与噪声** 对模型训练与评估影响巨大。多篇工作聚焦 **标注者分歧、跨语言标注、低资源标注成本** 等议题，并提供相应基准。  
- **代表性论文**  
  - **[7] Agreeing to Disagree: Annotating Offensive Language Datasets with Annotators' Disagreement**  
    - **做法**：收集 **三套英文推特数据集**，每条推文拥有 **5 位众包标注**。实验表明，挑选 **高一致性** 样本用于训练可提升模型鲁棒性，而保留**低一致性**（即模糊）样本在测试集上可更好衡量模型对争议语言的处理能力。  
  - **[14] On Homophony and Rényi Entropy**  
    - **方法**：提出 **样本 Rényi 熵** 量化语言同音现象，重新审视前人关于同音*倾向*的实验方法，并指出原实验的**方法学缺陷**。重新实验后未发现显著的同音偏向或反向压力，提示该语言现象的理论解释仍需更细致的实证。  
  - **[21] Temporal Information and Event Markup Language: TIE‑ML**  
    - **目标**：提供一种 **极简的时间/事件标注方案**（仅 3 类标签），相较于 **TimeML** 更易上手且不损失信息映射能力，适用于快速构建时间标注语料库。  

### 9、**行业与特定任务的创新**  
- **[12] Nana‑HDR**：面向 **中文 TTS** 的 **非注意力、非自回归混合模型**（Transformer‑Dense‑Fuse Encoder + 单层 RNN Decoder + Duration Predictor），在自然度与鲁棒性上与主流模型持平。  
- **[13] One to rule them all**：针对 **印地语、马拉地语** 与 **英语** 的 **联合仇恨/冒犯言论检测**，采用 **多语言 Transformer** 并实现 **Macro‑F1 0.80‑0.86**，展示跨语言联合训练的有效性。  
- **[17] Actionable Entities Recognition Benchmark for Interactive Fiction**：提出 **Actionable Entities Recognition (AER)** 任务，区别于传统 NER，关注**剧情可交互的实体**；提供 **5550 条描述** 的新基准，为交互式叙事系统提供可操作的语义输入。  
- **[26] Generating Summaries for Scientific Paper Review**：发布 **NeurIPS‑Review** 数据集（2013‑2020），评估 **神经摘要模型** 在自动生成审稿摘要任务上的可行性，首次量化该任务的难度并指出未来方向。  
- **[27] RAFT**：真实场景 **few‑shot 文本分类** 基准，涵盖 **长文本推理、多类别** 等挑战；实验显示 **GPT‑3** 仍落后于 **非专家人类**，为评估实际价值提供了更贴近部署的基线。  
- **[28] Word‑level confidence estimation for RNN transducers**：轻量 **神经置信度模型**，在 **RNN
