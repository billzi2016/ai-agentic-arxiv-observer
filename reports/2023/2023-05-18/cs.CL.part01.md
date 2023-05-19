# 2023-05-18 · cs.CL · Part 1/1

> 论文数：58 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# **2023‑05‑18 cs.CL 每日研究动态报告**  
（共 58 篇论文）

> **报告撰写原则**  
> - 仅依据摘要描述，未出现的内容绝不推测。  
> - 所有专有名词、模型、数据集、方法名均保留原英文。  
> - 兼顾科研深度与科普可读性；面向非专业读者的解释放在每段后括号中。  
> - 同一研究方向的论文先做共性概括，再逐篇点出差异与亮点。  

---

## 1. 热点方向概览

| 方向 | 关键议题 | 代表性论文（编号） |
|------|----------|-------------------|
| **① 大语言模型（LLM）能力拓展** | 通过**具身/多模态/检索**等外部知识提升推理、规划、事实一致性等 | 1、30、31、44、47 |
| **② Prompt 与 In‑Context 学习** | “Prompt flatness”“Dynamic ICL”“Efficient prompting”等新度量与调度策略 | 8、45、46、44、18 |
| **③ 数据增强与低资源学习** | 低资源 NER、ASR、Speech、Bio‑NER、跨语言等的合成/自训练方案 | 3、25、26、27、33、34、41 |
| **④ 噪声标签与偏差校正** | 真实噪声基准、偏见评估、性别公平改写等 | 7、54、42、49、46 |
| **⑤ 任务‑特化模型创新** | 具身经验强化 LM、层次脚本生成、增量理解、分子‑文本混合预训练等 | 1、20、21、24、28、32、36、38 |
| **⑥ 多语言/跨语言资源** | 事件抽取、关系抽取、框架解析、历史报纸等多语言数据集 | 19、23、24、27、32、41 |
| **⑦ 检索/知识增强** | 使用网络/文档、密集检索生成训练数据的高效方案 | 30、2、30、24、30 |
| **⑧ 模型效率与结构简化** | 低参数高性能的 Transformer 变体、非自回归 ASR、轻量化解码等 | 28、14、15、39、34 |
| **⑨ 评估基准与方法** | 新的噪声标签基准、文档层级评估、事实一致性评价等 | 7、43、46、10、11、12、40 |

下面按这些方向逐一展开，并对每篇论文做简要但完整的说明。

---

## 2. 代表性工作与核心贡献

### 2.1 大语言模型的外部知识融合

| 编号 | 论文 | 核心贡献 | 方法亮点 | 任务/实验 | 关键结果 |
|------|------|----------|----------|-----------|----------|
| **1** | **Language Models Meet World Models: Embodied Experiences Enhance Language Models** | 首次通过**世界模型（VirtualHome）**收集具身经验来微调 LLM，补足仅文本训练的物理推理缺陷。 | - 采用 **EWC** 与 **LoRA** 保持语言通用性；<br>- 目标导向规划 + 随机探索产生 18 项下游任务的训练数据。 | 规划、对象永久性、目标完成等物理推理任务。 | 小模型（1.3B/6B/13B）经微调后在 18 项任务上平均提升 **64.28 %**，媲或超越 ChatGPT。 |
| **30** | **The Web Can Be Your Oyster for Improving Large Language Models** | 将检索自 **Web** 的实时信息与 LLM 结合，形成 **UNIWEB**，首次在统一 **text‑to‑text** 框架中加入**自适应检索**与**持续知识学习**。 | - 通过模型预测置信度决定是否检索；<br>- **Salient‑span prediction** 预训练任务缩小检索‑生成差距。 | 16 项知识密集任务（问答、事实推理等）。 | 在所有基准上显著超越传统检索增强模型。 |
| **31** | **SpeechGPT: Empowering Large Language Models with Intrinsic Cross‑Modal Conversational Abilities** | 打通**语音‑文本**的跨模态对话，构建 **SpeechInstruct** 数据集并采用三阶段训练，使单一 LLM 能直接感知并生成语音。 | - 离散语音表示；<br>- **Modality‑adaptation pre‑training → Cross‑modal instruction fine‑tuning → Chain‑of‑modality instruction fine‑tuning**。 | 多模态指令遵循、跨语言对话等。 | 展示出在多模态指令上的强大跟随能力，验证“一模型多模态”可行性。 |
| **44** | **Aligning Instruction Tasks Unlocks Large Language Models as Zero‑Shot Relation Extractors** | 通过把**关系抽取（RE）**映射为**问答（QA）**任务（**QA4RE**），解决 LLM 在指令微调中 RE 任务稀缺的问题。 | - 将 RE 句子转化为 QA 形式；<br>- 零‑shot评估 4 数据集，共 6 个 LLM（含 GPT‑3.5、Claude）。 | 零‑shot RE | 在所有基准上超过传统零‑shot RE 基线，显示“任务对齐”可显著激活 LLM 的 RE 能力。 |
| **47** | **LIMA: Less Is More for Alignment** | 仅用 **1 000** 条精挑细选的指令‑响应对微调 **65B LLaMa**（不使用 RLHF），即可获得与 **GPT‑4**、**Bard**、**DaVinci003** 竞争的表现。 | - 纯监督微调；<br>- **少量高质量示例 ≈ 大规模 RLHF** 效果。 | 多任务通用对话、规划、推理等 | 人类评估显示在 43 %‑65 % 的对比中 LIMA 与更大模型等效或更佳，暗示**预训练是知识的主要来源**，指令微调只需极少数据。 |

> **科普说明**：这些工作共同说明，**大型语言模型的知识**不必只靠训练时的文本，**检索外部信息、具身交互或少量高质量指令**都能显著提升模型的推理、事实准确性和对话能力。

### 2.2 Prompt 与 In‑Context 学习新范式

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **8** | **Flatness‑Aware Prompt Selection Improves Accuracy and Sample Efficiency** | 引入 **prompt flatness**（基于参数扰动的鲁棒性度量）来评估 Prompt 效用。 | - 理论证明与 **Prompt‑\*‑Similarity**、**Entropy** 等指标的关系；<br>- 与已有度量组合提升 5 % 准确率、10 % Pearson 相关。 | 6 类文本分类基准 |
| **45** | **Efficient Prompting via Dynamic In‑Context Learning** | **DynaICL**：根据输入复杂度和算力预算，动态决定在 Prompt 中放多少示例。 | - 训练 **meta‑controller** 预测最优示例数；<br>- 同一模型、不同任务均可自适应。 | 两类资源受限场景，节省 **46 %** token 使用。 |
| **46** | **TrueTeacher: Learning Factual Consistency Evaluation with Large Language Models** | 用 LLM（教师）标注 **模型生成摘要** 的事实一致性，生成 1.4 M 合成数据训练轻量级学生模型。 | - 不依赖人工写的摘要；<br>- 多语言、覆盖更广的错误类型。 | **TRUE** 基准 + 多语言实验 | 学生模型在事实一致性评估上超越同规模最强模型，且比教师 LLM 更廉价。 |
| **44** | 同上（任务对齐） | 通过将 RE 转为 QA，实现 **Prompt‑task 对齐**，显著提升零‑shot RE。 |
| **18** | **TEPrompt: Task Enlightenment Prompt Learning for Implicit Discourse Relation Recognition** | 为 **IDRR** 设计三任务 **DRR、SSC、ACP** 的共同 Prompt 学习框架，间接提升主任务。 | - 共享参数的 **多任务 Prompt**；<br>- 只在测试时使用 **DRR** 输出。 | 同等条件下超越 ConnPrompt | 归功于 **任务间特征共享**。 |

> **科普说明**：Prompt 就是给语言模型的“指令”。这些工作表明，**如何挑选、布局甚至动态决定 Prompt 大小**直接决定模型的表现与算力消耗。

### 2.3 低资源与数据增强

| 编号 | 论文 | 核心贡献 | 方法亮点 | 数据集/任务 | 关键提升 |
|------|------|----------|----------|-------------|----------|
| **3** | **BioAug: Conditional Generation based Data Augmentation for Low‑Resource Biomedical NER** | 基于 **BART** 的 **条件生成** 数据增强框架，专为 BioNER 设计。 | - **Selective masking + knowledge augmentation** 的 **文本重构任务** 训练；<br>- 生成与原句“相似‑损坏”版本再恢复。 | 5 个 BioNER 基准 | **1.5‑21.5 %** 绝对提升，生成更真实且多样。 |
| **25** | **Making More of Little Data: Improving Low‑Resource Automatic Speech Recognition Using Data Augmentation** | 在四种少资源语言上探索 **自训练** 与 **TTS 生成** 的数据增强。 | - 用已有 ASR 生成伪标签再重训；<br>- 对 Gronings 使用已有 **TTS** 合成。 | Gronings、West‑Frisian、Besemah、Nasal | 相对 WER 降 **20.5 %**（自训练）/ **25.5 %**（TTS） |
| **26** | **NollySenti: Leveraging Transfer Learning and Machine Translation for Nigerian Movie Sentiment Classification** | 构建 **NollySenti**（5 语言电影评论）并探讨跨域、跨语言迁移。 | - 迁移自 **Twitter** 域vs 同域 **English**；<br>- 采用 **MT** 把英文数据翻译成低资源语言。 | 英文、Hausa、Igbo、Pidgin、Yoruba | 同域转移 + MT 提升 **12 %** 左右（5 %+7 %），人评证翻译保持情感。 |
| **27** | **Multi‑CrossRE: A Multi‑Lingual Multi‑Domain Dataset for Relation Extraction** | 规模最大的 **跨语言 RE** 数据集（26 语言），提供 **6** 领域。 | - 机器翻译自 **CrossRE**，并人工校验 7 种语言 200+ 句。 | 26 语言 RE | 基线在各语言上保持与原 English 结果相近，证实质量。 |
| **33** | **Silver Syntax Pre‑training for Cross‑Domain Relation Extraction** | 用 **依存句法** 中与实体最短路径的 **syntactic relations** 进行大规模自监督预训练。 | - 直接利用高精度语法解析器获取低成本数据。 | 6 个跨域 RE 设定 | 5/6 设置提升，且无需额外标注。 |
| **34** | **Generalized Multiple Intent Conditioned Slot Filling** | 解除 **单意图唯一** 限制，改为 **JSON 生成** 多意图‑槽位结构。 | - 使用 **T5** 微调；<br>- 预训练数据由 **DBpedia + 现有槽位数据** 构成；<br>- 还使用 **GPT‑3** 合成数据。 | 多意图对话 | 兼容未见意图，表现提升。 |
| **41** | **mLongT5: A Multilingual and Efficient Text‑To‑Text Transformer for Longer Sequences** | 将 **LongT5** 与 **mT5** 、 **UL2** 预训练任务结合，实现 **多语言长文本** 能力。 | - 采用 **滑动窗口** 及 **稀疏注意力**；<br>- 多语言摘要、问答。 | 多语言摘要/QA 基准 | 超越 **mBART、mBERT**。 |
| **38** | **Self‑supervised Fine‑tuning for Improved Content Representations by Speaker‑invariant Clustering** | **Spin**：用 **speaker‑perturbed** 语音进行 **聚类 + swapped prediction**，在 45 分钟内消除说话人信息，只保留内容。 | - 仅需 **45 min** 单 GPU；<br>- 改进 **ASR** 与 **声学单元发现**。 | 语音内容表示 | 超越前沿自监督方法。 |

> **科普说明**：在 **标注成本高**（如医学实体、少数语言）或 **数据极少**（少资源 ASR）场景，**合成或自训练数据** 已经能够显著弥补样本匮乏，甚至在某些任务上接近人工标注的效果。

### 2.4 噪声标签、偏差与公平性

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **7** | **NoisywikiHow: A Benchmark for Learning with Real‑world Noisy Labels in NLP** | 首个 **真实噪声** 大规模 NLP 基准，模拟 **人类标注错误**（实例依赖、多源噪声）。 | - 多噪声源 + 多噪声水平；<br>- 支持系统性 LNL 方法评估。 | 5 类 NLP 任务 | 提供全新实验平台，实验揭示了不同 LNL 方法的优势与局限。 |
| **54** | **CHBias: Bias Evaluation and Mitigation of Chinese Conversational Language Models** | 建立 **中文对话模型** 的偏见评估数据 **CHBias**，覆盖 **性别、年龄、外貌** 等常被忽视的维度。 | - 对 **CDial‑GPT、EVA2.0** 进行评估；<br>- 多种去偏方法实验验证。 | 中文对话生成 | 去偏后保持对话流畅性，显著降低社会偏见。 |
| **42** | **Exploiting Biased Models to De‑bias Text: A Gender‑Fair Rewriting Model** | 通过 **机器翻译的回译** 生成 **性别偏见文本** → **性别公平文本**，实现对德语等形态复杂语言的去偏。 | - **逆向生成**（从公平文本到偏见文本）避免规则编辑；<br>- 只需 **翻译模型** 即可。 | 英文、德文 | 人类评估显示去偏显著提升，且保持语言自然度。 |
| **49** | **Comparing Biases and the Impact of Multilingual Training across Multiple Languages** | 调研 **意大利、中文、英语、希伯来、西班牙** 五语言在情感分析任务中的 **社会偏见**，并比较 **单语 vs 多语** 训练的影响。 | - 将英文本 bias 模板迁移到 4 种语言；<br>- 评估
