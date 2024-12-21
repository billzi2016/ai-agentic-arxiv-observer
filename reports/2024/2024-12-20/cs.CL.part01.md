# 2024-12-20 · cs.CL · Part 1/1

> 论文数：47 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑12‑20 cs.CL 日度研究动态报告  

**全文采用中文撰写，所有专有名词、模型、数据集、方法均保留原英文形式。**  

---

## 一、整体概览  

本日共收录 **47 篇** 计算语言学（cs.CL）方向的预印本文献，涉及 **多语言资源构建、心理健康检测、持续学习、工具使用、检索增强生成、模型评估与可靠性、安全伦理、以及新型模型结构** 等多个热点。  

- **多语言/低资源语言** 相关工作数量最多（≈12 篇），体现社区继续致力于打破“英‐中心”局面。  
- **心理健康 / 自杀风险** 的跨语言检测与资源建设出现两条主线：资源构建（词典、数据集）+ 多语言模型实证。  
- **持续学习** 方向有两类创新：**黑盒提示式**（CLOB、InCA）与 **外部连续学习器**（InCA）两种思路，均围绕 **不改变 LLM 参数** 的需求。  
- **工具使用 / 检索增强生成（RAG）** 仍是提升 LLM 实用性的核心，出现 **任务特征驱动的 TL‑Training**、**XRAG/ MRAG** 基准、以及 **Cache‑augmented Generation（CAG）** 的新范式。  
- **评估可靠性** 方面出现 **HREF、PROBAR、PROBAR、Logical Consistency、Input Attribution** 等多维度评估基准，兼顾 **人类标注、概率置信度、逻辑一致性**。  
- **安全、偏见与伦理** 继续受到关注：**MOMA、Deliberative Alignment、LLM Ethics Whitepaper、Human‑Readable Adversarial Prompts** 等提供方法论与实证。  
- **模型结构创新** 包括 **NeSyCoCo（神经‑符号组合）**、**BabyHGRN（RNN‑based）**、**Deep CNN + GAN** 等，对 **可解释性、样本效率、跨模态** 进行探索。  

以下按主题对代表性工作进行归类、对比与趋势分析。

---

## 二、热点主题与代表性工作  

### 1. 多语言 & 低资源语言资源建设  

| 编号 | 题目 | 核心贡献 | 数据/资源 | 方法亮点 |
|------|------|----------|-----------|----------|
| **[1]** | *A Review of the Marathi Natural Language Processing* | 系统回顾 Marathi NLP 演进，梳理 **tokenization、数据集、基准、评测指标**；并提供最新工具列表。 | 公开的 Marathi 语料、标注工具 | 综述性论文，涵盖 22 种印度官方语言的资源趋势。 |
| **[30]** | *π‑yalli: un nouveau corpus pour le nahuatl* | 建设 **π‑YALLI** 语料库，面向 **机器学习** 的 Nahuatl 文本；规划 **字形统一、分词、POS、摘要、机器翻译** 五大 NLP 任务。 | 约 2 M Token Nahuatl 文本 | 强调跨任务语言技术的统一接口。 |
| **[45]** | *Overview of the First Workshop on Language Models for Low‑Resource Languages (LoResLM 2025)* | 汇总 35 篇论文，覆盖 **8 个语系、13 个研究方向**，提供低资源语言模型发展全景。 | 论文集合（LoResLM 2025） | 为后续工作提供基准与社区交叉点。 |
| **[47]** | *A Breadth‑First Catalog of Text Processing, Speech Processing and Multimodal Research in South Asian Languages* | 细致梳理 2022‑2024 年 **21 种南亚低资源语言** 的文本/语音/多模态研究；使用 LLM‑driven 聚类与相关性分类。 | 论文与数据集列表 | 揭示了 **语料稀缺、评测缺失** 的共性瓶颈。 |
| **[31]** | *TelcoLM: collecting data, adapting, and benchmarking language models for the telecommunication domain* | 收集 800 M token、80 K 指令的 **电信专用语料**；仅通过 **指令微调** 即在 Llama‑2‑7B 上实现与更大模型竞争。 | 电信对话/文档数据 | 证明 **单轮指令微调** 可替代传统大规模原始文本微调。 |
| **[5]** | *Lexicography Saves Lives (LSL): Automatically Translating Suicide‑Related Language* | 将英文自杀词典自动翻译至 **200+ 语言**，并提供 **伦理指南、人工评估、公开网站**。 | 多语言自杀词典（200 语言） | 首次大规模跨语言自杀语言资源，强调 **伦理审查**。 |
| **[6]** | *The First Multilingual Model For The Detection of Suicide Texts* | 构建 **多语言自杀文本检测模型**（mBERT、XML‑R、mT5），使用 **SeamlessM4T** 将西班牙语数据翻译至 5 种语言。 | 6 语言（西、英、德、加、葡、意）tweets | mT5 F1 > 85%，验证 **跨语言迁移** 与 **翻译质量**。 |
| **[34]** | *Development of a Large‑scale Dataset of Chest Computed Tomography Reports in Japanese and a High‑performance Finding Classification Model* | 将 CT‑RATE（英文）机器翻译为日文，人工审校 150 份；训练 **CT‑BERT‑JPN** 实现 18 项结构化检出。 | 22 778 机器翻译报告 + 150 人审报告 | 展示 **机器翻译 + 专家校验** 在医学多语言数据构建中的可行性。 |

**共性与趋势**  
- **机器翻译 + 人工审校** 成为快速生成低资源语言医学/心理健康资源的主流路线（见 [34]、[5]、[6]）。  
- **指令微调**（[31]）被证实在 **高度专业化领域**（电信）可对抗更大通用模型，凸显 **数据量 vs. 任务针对性** 的权衡。  
- **伦理/偏见审查** 被显式加入资源构建流程（[5]），标志着 **社会责任化** 正在渗透资源层面。  

### 2. 心理健康 / 自杀风险跨语言检测  

| 编号 | 题目 | 任务 | 模型 & 数据 | 关键发现 |
|------|------|------|--------------|----------|
| **[5]** | Lexicography Saves Lives (LSL) | 词典构建 & 翻译 | 200 语言词典 + 人工评估 | 通过伦理指南降低跨文化误译风险。 |
| **[6]** | The First Multilingual Model For The Detection of Suicide Texts | 文本二分类（自杀倾向） | mBERT / XML‑R / mT5；SeamlessM4T 翻译的多语言推文 | mT5 达到 85%+ F1，表明 **跨语言迁移学习** 有效。 |
| **[42]** | Decoding Linguistic Nuances in Mental Health Text Classification Using Expressive Narrative Stories | Reddit ENS 分类（抑郁 vs. 非抑郁） | BERT、MentalBERT | BERT 对 **无显式关键词** 的文本更鲁棒，暗示 **深层语言特征** 超越词表匹配。 |
| **[27]** | Linguistic Features Extracted by GPT‑4 Improve Alzheimer’s Disease Detection based on Spontaneous Speech | 语言特征提取 + AD 检测 | GPT‑4 生成 5 项语义特征 + Random Forest | 与传统特征组合后显著提升检测准确率，验证 **LLM‑驱动特征工程** 的潜力。 |

**共性与趋势**  
- **跨语言模型（mT5、XML‑R）** 与 **机器翻译** 相结合成为提升低资源语言心理健康检测的主流做法。  
- **语言模型生成的高层语义特征**（[27]）正逐步替代传统手工特征，预示 **LLM‑辅助医学诊断** 将进一步深化。  
- 对 **伦理与文化适配** 的关注（[5]）在资源构建阶段已成硬性要求。

### 3. 持续学习（Continual Learning）与 In‑Context 学习  

| 编号 | 题目 | 设定 | 方法 | 结果 |
|------|------|------|------|------|
| **[2]** | Continual Learning Using Only Large Language Model Prompting (CLOB) | **黑盒 LLM**（仅 API 访问） | 通过 **verbal prompting** 实现增量学习；提出 **CIS**（Incremental Summarization）克服上下文长度限制 | 在多任务基准上远超传统微调基线。 |
| **[14]** | In‑context Continual Learning Assisted by an External Continual Learner (InCA) | ICL 中的 **提示长度膨胀** 问题 | 引入 **外部连续学习器（ECL）** 先筛选候选类别，只将少数类放入 prompt；实现可扩展的 CL | 相比纯 ICL，显著提升精度并避免 **catastrophic forgetting**。 |
| **[20]** | Can Input Attributions Explain Inductive Reasoning in In‑Context Learning? | 解释 ICL 中示例贡献 | 设计**synthetic inductive reasoning tasks**；评估 **gradient‑based IA** 与 **简单 IA** 方法 | 简单 IA 效果最佳；模型规模越大解释难度越高。 |

**共性与趋势**  
- **不改动模型参数** 已成为持续学习的重要方向，尤其针对 **API‑only LLM**（[2]）和 **提示长度限制**（[14]）。  
- 对 **解释性** 的需求同步提升，**输入归因**（[20]）提供了对 ICL 推理过程的首批可视化手段。  
- 未来可能出现 **提示‑优化 + 外部元学习器** 的复合框架，以兼顾 **可扩展性** 与 **解释性**。

### 4. 工具使用、检索增强生成（RAG）与新范式  

| 编号 | 题目 | 关注点 | 创新点 | 实验 |
|------|------|--------|--------|------|
| **[4]** | TL‑Training: A Task‑Feature‑Based Framework for Training Large Language Models in Tool Use | **工具调用** 细粒度错误分析 | 1）任务特征驱动的数据过滤 2）动态 token 权重 3）基于 PPO 的 reward 机制 | 在 4 公开 test set 上匹配或超越商业模型，仅用 1 217 条训练样本。 |
| **[11]** | XRAG: eXamining the Core – Benchmarking Foundational Components in Advanced Retrieval‑Augmented Generation | **RAG 组件基准**（pre‑retrieval、retrieval、post‑retrieval、generation） | 开源模块化代码库 + **故障诊断协议** | 对现有 RAG 系统的薄弱环节提供定位方案。 |
| **[12]** | MRAG: A Modular Retrieval Framework for Time‑Sensitive Question Answering | **时间感知检索** | 三阶段 **问题分解 + 证据检索/摘要 + 语义‑时间混合排序**；提出 **TempRAGEval** 基准 | 在时间扰动数据上显著提升检索与答案准确率。 |
| **[18]** | Don't Do RAG: When Cache‑Augmented Generation is All You Need for Knowledge Tasks | **长上下文 LLM** 替代实时检索 | 将全部知识预先 **缓存到扩展上下文** 中；在 **检索延迟、错误** 上优势明显 | 在若干基准上与 RAG 持平或更好，系统复杂度大幅下降。 |
| **[29]** | Ensembling Large Language Models with Process Reward‑Guided Tree Search for Better Complex Reasoning (LE‑MCTS) | **复杂推理** 中模型 ensemble | 将 step‑wise 推理建模为 **MDP**，使用 **Monte Carlo Tree Search** 结合 **process‑reward model** 进行模型选择 | 在 MATH、MQA 等数学推理基准提升 3.6%‑4.3%。 |

**共性与趋势**  
- **任务特征化**（TL‑Training）和 **模块化基准**（XRAG、MRAG）表明社区正从 **端到端黑盒** 向 **可解释、可拆解** 的 RAG 设计转变。  
- **长上下文缓存**（CAG）在 **知识库规模可控** 的场景中可能取代传统检索，尤其当 **LLM context window** 已突破 100k token。  
- **过程奖励导向的树搜索**（LE‑MCTS）展示了 **多模型协同推理** 的新思路，为解决 **开源模型推理瓶颈** 提供了可行路径。

### 5. 多模型 / 多模态集成  

| 编号 | 题目 | 方法 | 关键结果 |
|------|------|------|----------|
| **[3]** | Multi‑LLM Text Summarization | **中心化** vs **去中心化** 两种多 LLM 策略；k‑模型生成，多模型评估/选择 | 相比单模型基线提升 **最高 3×** 摘要质量。 |
| **[8]** | Mitigating Social Bias in Large Language Models: A Multi‑Objective Approach within a Multi‑Agent Framework (MOMA) | 多代理对输入进行 **因果干预**，破坏偏见 shortcut | 偏见降低至 **87.7%**，下游任务精度降幅 ≤ **6.8%**。 |
| **[29]** | LE‑MCTS (见上表) | 多模型树搜索 | 数学推理基准提升 3‑4%。 |
| **[21]** | Error‑driven Data‑efficient Large Multimodal Model Tuning | **学生‑教师** 误差驱动采样，零任务样本微调 | 在 7 项任务上平均提升 **7.01%**。 |
| **[24]** | Contrastive Learning for Task‑Independent Speech‑LLM Pretraining |
