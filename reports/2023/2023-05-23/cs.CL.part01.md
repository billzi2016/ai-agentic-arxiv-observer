# 2023-05-23 · cs.CL · Part 1/1

> 论文数：222 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑05‑23  cs.CL（计算语言学）每日研究动态报告**  
（共 222 篇论文，按照主题进行归类、提炼核心贡献、方法与实验，供研究者、技术评审与业务方参考）

---

## 一、整体热点概览

| 序号 | 热点方向 | 关键议题 | 代表性论文（编号） |
|------|----------|----------|-------------------|
| 1 | **跨语言 / 低资源语言技术** | 语言适配、跨语言指令微调、少样本学习、语言模型的多语言表示、语言识别与翻译 | 2, 4, 8, 10, 11, 12, 14, 15, 16, 18, 31, 34, 38, 44, 45, 48, 49, 58, 66, 71, 84, 85, 92, 109, 110, 111, 115, 119, 121, 133, 135, 137, 140, 150, 152, 156, 176, 183, 190, 197, 202, 215 |
| 2 | **大语言模型（LLM）对齐、事实性与安全** | 知识对齐、误信息生成、Hallucination 检测、偏见消解、可解释推理、可信度评估、对话安全 | 5, 13, 22, 23, 26, 28, 29, 32, 39, 42, 43, 46, 48, 49, 54, 55, 56, 58, 64, 66, 71, 73, 77, 78, 84, 87, 92, 95, 101, 109, 112, 114, 119, 124, 127, 131, 133, 138, 139, 140, 144, 147, 151, 155, 167, 169, 176, 184, 186, 190, 199, 200, 201, 203, 205, 219, 220 |
| 3 | **多模态融合 / 视觉‑语言** | 跨模态注意力、视觉知识注入、图像‑文本检索、模块化视觉语言模型、视觉概念理解 | 3, 6, 24, 30, 36, 37, 57, 63, 69, 71, 75, 79, 84, 93, 99, 100, 111, 112, 115, 119, 121, 124, 130, 135, 138, 146, 149, 156, 158, 165, 169, 176, 188, 197, 206 |
| 4 | **知识图谱与逻辑推理** | 逻辑查询建模、几何操作、可解释的层级融合、结构化预测、递归语言结构学习 | 1, 4, 25, 27, 31, 33, 43, 44, 46, 63, 70, 71, 83, 86, 92, 104, 107, 108, 111, 115, 124, 136, 146, 153, 162, 167, 169, 176 |
| 5 | **信息抽取 / 关系抽取 / 事件抽取** | NER、跨语言 NER、自监督对比学习、结构化输出、噪声鲁棒标签生成 | 8, 11, 12, 14, 15, 16, 19, 20, 24, 26, 27, 31, 41, 49, 54, 58, 71, 78, 84, 87, 89, 92, 98, 109, 115, 124, 139, 150, 160, 167, 179, 182, 186, 190, 197, 204, 213 |
| 6 | **对话系统 / 任务导向对话** | 情感/情绪识别、对话状态跟踪、澄清提问、多轮检索、对话评估、情绪控制 | 3, 7, 9, 17, 21, 35, 40, 41, 45, 48, 53, 57, 72, 78, 89, 92, 101, 104, 108, 110, 113, 124, 127, 131, 138, 147, 152, 155, 175, 181, 185, 190, 203, 210, 216 |
| 7 | **评估方法、基准与数据集建设** | 挑战集、自动指标、用户研究、对齐数据、鲁棒性、语言可解释性 | 5, 12, 13, 22, 24, 28, 31, 33, 36, 38, 41, 45, 49, 50, 52, 62, 63, 70, 71, 78, 84, 91, 96, 100, 106, 108, 115, 119, 122, 126, 129, 138, 144, 150, 155, 168, 170, 176, 179, 185, 190, 197, 203, 207, 209, 213, 215, 218, 220, 221 |
| 8 | **模型压缩、知识蒸馏、低算力实现** | 小模型推理、非参数检索、稀疏 FFN、参数高效微调、模型共享 | 17, 24, 30, 46, 50, 55, 57, 63, 81, 84, 92, 98, 108, 111, 120, 124, 132, 138, 147, 151, 155, 168, 174, 180, 184, 190, 215, 218 |
| 9 | **任务/方法创新** | 目标引导对话、意图识别、橙色的控件、因果干预、对话生成鲁棒性、层次学习、字符‑词混合模型 | 1, 3, 5, 7, 9, 12, 13, 14, 16, 18, 20, 22, 25, 27, 30, 31, 33, 34, 35, 37, 40, 44, 46, 48, 50, 53, 55, 56, 57, 61, 65, 66, 67, 68, 71, 73, 78, 80, 83, 87, 89, 91, 93, 95, 98, 100, 102, 103, 105, 108, 111, 116, 118, 119, 121, 124, 127, 131, 136, 138, 140, 144, 148, 151, 155, 158, 161, 165, 171, 176, 179, 184, 186, 188, 192, 199, 203, 207, 209, 214, 217, 219, 221 |

> **注**：以上归类并非互斥，部分论文跨多个主题（如 **跨语言+对齐**、**多模态+对话**），已在表中标注首次出现的主题以便快速定位。

---

## 二、主题详细拆解与代表性工作

### 1️⃣ 跨语言 & 低资源语言技术

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|------|----------|----------|----------|
| **2** | *Translation and Fusion Improves Zero-shot Cross-lingual IE* | 首次提出 **TransFusion** 框架，利用英文翻译 + 注释融合提升低资源语言 IE；推出 **GoLLIE‑TF** 进行 zero‑shot 跨语言迁移。 | 语言翻译 + 结果融合；多模型（GPT‑4、decoder‑only、encoder‑only）实验验证 5–14 F1 提升。 | 12 种多语言 IE 数据集（50 语言）。 |
| **4** | *Query Structure Modeling for Inductive Logical Reasoning Over KGs* | 为 **归纳** 逻辑查询设计**文本线性化+指令**策略；提出几何操作的专用 attention+maxout 结构。 | 步进指令指导 PLM 执行投影、交集、并集；分层几何操作建模。 | 2 个归纳推理数据集＋3 个传递式基准。 |
| **10** | *InstructAlign: High‑and‑Low Resource Language Alignment via Continual Crosslingual Instruction Tuning* | **持续跨语言指令微调**，在保持已有语言能力的同时对新语言对齐，防止灾难性遗忘。 | 交叉语言并行指令库 + 递增微调；对低资源语言只需少量平行数据。 | 多语言指令微调实验，显著提升低资源语言理解。 |
| **11** | *Improving Self‑training for Cross‑lingual NER with Contrastive and Prototype Learning* | 将 **对比学习** 与 **原型标签** 融合进自训练循环，提升跨语言 NER 伪标签质量。 | 对比自训练聚类 + 原型驱动伪标签，提升表示对齐与噪声抑制。 | 多语言 NER 迁移，多对比实验验证。 |
| **12** | *EDIS: Entity‑Driven Image Search over Multimodal Web Content* | 规模 100 万网页图像‑文本对的 **跨模态检索** 基准，强调 **实体感知** 与 **全候选集合**。 | 必须结合实体抽取、跨模态对齐；提供检索基准与难度分析。 | 多语言网页检索，支持跨语言检索研究。 |
| **15** | *AxomiyaBERTa: A Phonologically‑aware Transformer Model for Assamese* | 对低资源、形态丰富的 **Assamese** 语言，仅用 MLM 训练，加入 **phonological signals** 与 **embedding disperser**。 | 实现 SOTA NER、Cloze QA、跨文档指代；展示 phonology 在语言建模中的价值。 |
| **16** | *mPMR: A Multilingual Pre‑trained Machine Reader at Scale* | 引入 **机器阅读理解式预训练**（MRC‑style）以统一跨语言 **序列分类 + 区间抽取** 能力。 | 直接从 MRC 预训练迁移，提升零样本跨语言任务表现。 |
| **18** | *Cross‑lingual Knowledge Transfer and Iterative Pseudo‑labeling for Low‑Resource Speech Recognition with Transducers* | 结合 **跨语言知识迁移** 与 **迭代伪标签**，在无手工标注情况下用 DNN‑HMM 产生的转录训练 **Transducer** ASR。 | 18% → 35% WER 降低；展示端到端跨语言 ASR 的可行路径。 |
| **31** | *mPLM‑Sim: Better Cross‑Lingual Similarity and Transfer in Multilingual Pretrained Language Models* | 利用 **多语平行语料** 从 mPLM 中抽取语言相似度；在选择 source 语言时显著提升 zero‑shot 迁移（+1‑2%）。 |
| **34** | *Few‑Shot Data Synthesis for Open‑Domain Multi‑Hop QA* | **LLM 驱动的数据合成**（<10 条真实对），生成数百万多跳 QA 例子，用于微调小模型，达到接近 GPT‑3.5 的效果。 |
| **38** | *Exploring Large Language Models for Classical Philology* | 为 **古希腊** 训练四种模型（RoBERTa / T5 × 单语 & 多语），系统评估形态‑句法任务，展示 T5 在古典语言生成上的优势。 |
| **44** | *Exploring Self‑supervised Logic‑enhanced Training for LLMs* | **LogicLLM**：自监督后训练（MERIt 变体）并在 **FLAN‑T5 / LLaMA** 上加入逻辑任务，显著提升两个逻辑基准。 |
| **48** | *Enhancing LLMs Against Inductive Instructions with Dual‑critique Prompting* | 通过 **Dual‑critique** 提示提升模型对 **误导/假设** 指令的鲁棒性，覆盖多种风格与复杂度。 |
| **49** | *Aligning Large Language Models through Synthetic Feedback* | **ALMoST**：使用 **synthetic feedback**（对比不同尺寸 LLM 响应）进行奖励建模 → RL 微调，超越 InstructGPT / Alpaca 等开源对齐模型。 |
| **58** | *Enhancing Black‑Box Few‑Shot Text Classification with Prompt‑Based Data Augmentation* | 将 **小模型** 通过 Prompt 生成增广数据，然后在 **黑盒 LLM**（如 GPT‑3）上训练分类器，显著超越现有黑盒few‑shot 方法。 |
| **71** | *Revealing User Familiarity Bias in Task‑Oriented Dialogue via Interactive Evaluation* | 交互式用户实验对比 **closed‑goal** 与 **open‑goal**（vague）交互；发现 92% 对话在 open‑goal 下出现灾难性失败，揭示 “pretending” 行为。 |
| **84** | *MasakhaPOS: Part‑of‑Speech Tagging for Typologically Diverse African Languages* | 首个覆盖 20 种非洲语言的 POS 数据集；通过 **跨语言迁移 + 参数高效微调** 达到显著提升。 |
| **85** | *Condensing Multilingual Knowledge with Lightweight Language‑Specific Modules* | **LMS** 方法只用低秩矩阵生成语言‑特化模块，配合 **Fuse Distillation** 合并专家，突破 MoE 参数规模瓶颈，在多语 MT 获得 +1.73 BLEU。 |
| **92** | *When your Cousin has the Right Connections: Unsupervised Bilingual Lexicon Induction for Related Data‑Imbalanced Languages* | 仅使用 **高资源语言的掩码模型** 推断低资源语言词表，针对 **Bhojpuri / Magahi** 等极低资源语言实现近 0% 性能，提供免费 BLI 资源。 |
| **110** | *When Does Monolingual Data Help Multilingual Translation: The Role of Domain and Model Scale* | 系统分析 **DAE vs BT** 在 100 条语言对、不同域、不同模型规模下的效果；发现规模提升能显著弥补 DAE 的弱点。 |
| **119** | *ZeroSCROLLS: A Zero‑Shot Benchmark for Long Text Understanding* | 在 **SCROLLS** 基础上构建 **zero‑shot** 长文基准，评估 6 大模型，Libre‑Claude 超越 ChatGPT，仍在聚合任务上表现欠佳。 |
| **121** | *Fine‑tuned LLMs Know More, Hallucinate Less with Few‑Shot Sequence‑to‑Sequence Semantic Parsing over Wikidata* | 通过 **WikiWebQuestions** 细粒度 SPARQL 任务展示微调 LLM（LLaMA+Alpaca）在少量样本下即可达到 76%/65% 正确率，且与 GPT‑3 结合提升至 96% 覆盖率。 |
| **133** | *Enhancing Chat Language Models by Scaling High‑quality Instructional Conversations* | **UltraChat** 1.5 M 多轮高质量指令对话数据，微调 LLaMA 产出 **UltraLLaMA**‑，在多任务基准上超 Vicuna。 |
| **143** | *SciMON: Scientific Inspiration Machines
