# 2023-08-18 · cs.CL · Part 1/1

> 论文数：20 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑08‑18 cs.CL 研究动态报告  

**报告编制原则**  
- 完全依据各篇摘要，避免任何推断或杜撰。  
- 专有名词（模型、数据集、方法等）保持原英文形式。  
- 结构分为 **热点方向 → 代表性工作 → 新颖方法 → 发展趋势**，并在每一节给出足够的技术细节，使非专业读者也能把握核心贡献。  

---

## 一、热点方向概览  

| 方向 | 主要关注点 | 代表性论文（编号） |
|------|------------|-------------------|
| **1️⃣ 大语言模型（LLM）在垂直领域的迁移与微调** | 将通用 LLM 通过 **prompt‑engineering、领域词汇融合、专用 tokenizer** 等手段，直接服务于材料科学、硬件编程、医学、光学字符识别、日志分析等专业任务。 | 2、4、8、9、14、19 |
| **2️⃣ LLM 推理/计划能力的提升** | 通过 **Chain‑of‑Thought、Tree‑of‑Thought、Graph‑of‑Thought、Fast+Slow 思维混合** 等框架，使 LLM 在多步、跨模态或数学推理上更高效、更可靠。 | 10、12、15、16 |
| **3️⃣ LLM 安全、对齐与可解释性** | 红队攻击、逻辑谬误、对话透明度、零接触网络（Zero‑Touch Networks）中的人机交互。 | 1、6、13、18 |
| **4️⃣ 数据/基准构建与评测方法创新** | 通过 **错误模拟、对抗示例、跨语言阅读理解、关系抽取示例扩展** 等方式，为模型训练与评估提供更具挑战性且贴近真实场景的资源。 | 7、13、16、17、18、20 |
| **5️⃣ 文档自动化与跨模态系统** | 系统层面的 **Document Automation（DA）** 框架、**光学音乐识别（OMR）**、以及 **LLM+OCR** 的结合，探索从输入材料到结构化输出的全链路自动化。 | 3、5、14 |
| **6️⃣ 角色扮演与对话生成** | 通过 **角色记忆注入、改进 Prompt** 等技术，使对话式 LLM 更好地模拟特定虚构人物的言行。 | 11 |

> **整体趋势**：2023‑08‑18 的论文体现了 LLM 已从 “通用语言理解” 向 **“垂直专业化”**、**“可控推理”** 与 **“安全可解释”** 三大维度快速渗透的局面。大多数工作使用 **少量标注、Prompt/Adapter、或轻量化微调** 即能在特定任务上获得显著提升，显示出 **“大模型 + 小数据”** 的新范式正在成熟。

---

## 二、代表性工作详述  

### 1️⃣ 大语言模型在垂直领域的迁移与微调  

| 编号 | 论文标题 | 核心任务 | 方法亮点 | 数据集 / 实验结果 |
|------|----------|----------|----------|-------------------|
| **2** | **KESDT: knowledge enhanced shallow and deep Transformer for detecting adverse drug reactions** | 社交媒体 ADR（不良药物反应）检测 | - **浅层融合**：将 **domain keywords** 直接注入 Transformer 的输入层，实现关键词与上下文的交互。<br>- **深层融合**：将 **同义词集（synonym sets）** 通过嵌入层注入，扩充语料。<br>- 损失函数采用 **Focal Loss** 缓解样本不平衡。 | 在 **TwiMed、Twitter、CADEC** 三个公开 ADR 数据集上，F1 分别提升 **4.87% / 47.83% / 5.73%**，显著超越最先进基线。 |
| **4** | **Accelerated materials language processing enabled by GPT** | 材料科学文献的 **分类、命名实体识别（NER）、抽取式问答** | 采用 **Prompt Engineering** 替代专用模型结构：<br>- 文档分类：仅用少量数据的 **few‑shot prompt** 即可达到与复杂模型相当的准确率。<br>- NER：设计 **entity‑centric prompts**，在三个公开材料 NER 数据集上实现 **少样本提升**。<br>- 抽取式 QA：GPT‑based 直接生成答案，同时能够 **自动纠错** 注释。 | 三大任务均取得 **与先前专用模型相当或更优** 的性能，展示了 “GPT + Prompt” 可大幅降低标注成本的潜力。 |
| **8** | **Scope is all you need: Transforming LLMs for HPC Code** | 高性能计算（HPC）代码（Fortran）自动补全与语义理解 | - **Tokompiler**：专为编译语言设计的 tokenizer，将 **语言原语（keywords, operators, type signatures）** 直接映射为 token，避免传统子词切分的语义损失。<br>- 基于此对 **SPT‑Code** 与 **Polycoder** 进行 **From‑Scratch 预训练**，使用 GitHub 上的 Fortran 项目语料。 | 在标准 **normalized‑perplexity** 测评中，困惑度降至 **≈ 1**，相较于传统 tokenizer 的 LLM 提升显著；代码补全准确率亦有可观提升。 |
| **9** | **Predictive Authoring for Brazilian Portuguese Augmentative and Alternative Communication** | 辅助沟通系统（AAC）中 **图标（pictogram）预测** | 采用 **BERTimbau**（葡萄牙语 BERT）微调；尝试三种图标表示方式：① **caption（文字描述）**、② **definition（概念解释）**、③ **synonyms（同义词集合）**；并探索 **图像特征** 的融合。 | 实验显示 **使用 caption** 的 **准确率最高**，**synonyms** 能显著降低 **perplexity**；图片特征未显著提升。为 AAC 系统提供了 **词汇/概念层面的表示方案**。 |
| **14** | **OCR Language Models with Custom Vocabularies** | 领域特定 OCR（如支票、处方） | - 动态生成 **domain‑specific word‑level LM**，在运行时 **attach** 到通用语言模型。<br>- 提出 **改进的 CTC Beam Search**，在解码时保留对未来词汇完成的可能性，实现 **更长的假设保留**。 | 在专用文档（支票、医学处方等）上 **显著降低 Word Error Rate**，验证了“词表定制+解码增强”对 OCR 精度的关键贡献。 |
| **19** | **Learning Representations on Logs for AIOps** | IT 运营日志的 **格式检测、分类、解析** | 训练专用 **LLM（基于 BERT / GPT‑3）**，使用 **公开 + 企业私有日志** 进行自监督预训练；在下游任务上 **few‑shot / zero‑shot** 微调。 | 在多个 AIOps 任务上 **超越现有模型**（包括传统机器学习与通用 LLM），表明 **日志领域的专用预训练** 能显著提升自动化运维的效率。 |

> **对非专业读者的科普**：上述工作共同的核心思路是“**让大模型说本行话**”。传统上，大模型需要海量标注数据才能学会专业术语，而这些研究通过 **提示（prompt）**、**词表定制**、**关键词/同义词注入** 等轻量手段，使模型在只有少量或无标注的情况下，就能理解并生成专业语言，大幅降低了进入门槛。

### 2️⃣ LLM 推理/计划能力的提升  

| 编号 | 论文标题 | 目标任务 | 创新方法 | 实验亮点 |
|------|----------|----------|----------|----------|
| **10** | **WizardMath: Empowering Mathematical Reasoning for Large Language Models via Reinforced Evol-Instruct** | 数学解题（GSM8k、MATH） | - **RLEIF（Reinforcement Learning from Evol‑Instruct Feedback）**：使用 **进化式指令** 生成的多样化数学指令作为强化学习奖励信号。<br>- 仅在 **少量** 数学数据上进行 **RL 微调**。 | **WizardMath‑Mistral 7B** 在两大基准上 **显著领先同尺度开源模型**； **WizardMath 70B** 在 **GPT‑3.5‑Turbo、Claude 2、Gemini Pro、GPT‑4（早期版）** 之上取得**更好**成绩，展示了 “少样本 + RL” 组合的强大效能。 |
| **12** | **Tree-of-Mixed-Thought: Combining Fast and Slow Thinking for Multi-hop Visual Reasoning** | 多跳视觉推理（PTR、CLEVER） | - **层次化计划搜索**：将 **一次性快速生成（Fast）** 与 **递归树形思考（Slow）** 融合，形成 **Tree‑of‑Mixed‑Thought**。<br>- 兼顾 **推理步骤数** 与 **解答精度**。 | 在 **PTR** 与 **CLEVER** 数据集上实现 **更高准确率** 且 **推理步骤显著减少**，验证了“快慢思维混合”在复杂视觉任务中的有效性。 |
| **15** | **Graph of Thoughts: Solving Elaborate Problems with Large Language Models** | 各类推理任务（如排序） | - 把 LLM 输出视为 **有向图**（节点为“思考”，边为依赖）。<br>- 支持 **信息聚合、反馈回路、子图提炼**，超越传统的链式或树形思考。 | 在 **排序任务** 上比 **Tree‑of‑Thought** 提升 **62%** 质量，同时 **降低 31%** 推理成本，表明 **图结构** 能更灵活地组织思考链。 |
| **16** | **Taken by Surprise: Contrast effect for Similarity Scores** | 零/少样本文本分类与聚类的相似度度量 | - 引入 **Surprise Score**：基于 **整体向量分布** 归一化的相似度，模拟人类对相对稀有相似性的感知。 | 在 **零/少样本分类** 与 **聚类** 实验中，准确率/ARI 比传统 **Cosine** 提升 **10–15%**，说明 “对比效应” 可显著改善相似度度量的鲁棒性。 |

> **科
