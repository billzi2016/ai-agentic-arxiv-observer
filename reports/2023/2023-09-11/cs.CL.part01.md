# 2023-09-11 · cs.CL · Part 1/1

> 论文数：37 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑09‑11 cs.CL 研究动态报告**  
（共 37 篇论文，覆盖参数高效微调、模型压缩、LLM 行为与偏差、跨模态与多语言、知识库问答、专业领域应用及评价基准等方向）

---

## 一、热点方向概览

| 方向 | 代表性议题 | 核心技术/方法 | 主要贡献 |
|------|------------|---------------|----------|
| 参数高效微调 & 模型压缩 | DePT、极轻 MoE、量化、Weight Rounding | 软提示分解、低秩矩阵、轻量专家、4‑bit/2‑bit 量化、SignRound | 在不增大可训练参数的前提下显著降低算力/内存，甚至在 11B 规模模型上实现 <1% 参数更新 |
| LLM 生成质量、可读性、内容多样性 & 偏见检测 | 写作多样性、可读性对齐、偏见 Prompt 检测、阅读难度评估 | 对比实验、指令包装、Prompt‑based 评估 | 发现高质量的指令调优（InstructGPT）可能牺牲文本多样性；不同模型在可读性指标上差异显著 |
| 多模态 / 跨语言 / 代码混合 | CONFLATOR、Long‑Range Transformer、PAI‑Diffusion、ProMUSE、CrisisTransformers | 旋转位置编码、2D 相对注意力、LoRA+ControlNet、Prompt‑based 跨模态对齐 | 针对代码混合、长文档、中文文本‑图像、金融新闻等场景实现显著性能提升 |
| 多知识库问答 & 知识图谱构建 | Multi‑KB‑QA、SimpleGermKG、Legal Textual Entailment | 全/部分链接建模、KB‑embedding 编码、BioBERT‑抽取、规则/本体对齐 | 首次在 QA 中显式建模 “partial link”，以及在医学、法律等领域构建大规模 KG |
| 专业/低资源领域 LLM 应用 | 低资源分子发现、非洲 NER、医学社交决定因素抽取、网络运维、房地产 Benford 法则 | 伪数据生成、跨语言迁移、最小指令零样本、域适配 | 通过 LLM 生成伪数据、最小指令等方式突破数据稀缺 |
| 评价基准、可解释性与安全 | LeBenchmark 2.0、Ensemble Disagreement、Memory Injection、Deductive Competence、Readability Alignment | 自监督语音基准、模型间不一致度、注意力层记忆注入、格式/内容改动实验 | 提供更精准的评估工具，帮助发现 LLM 推理偏差与安全隐患 |

---

## 二、代表性工作详解

### 1. 参数高效微调（PEFT）与轻量化模型
| 论文 | 关键创新 | 评估任务与结果 |
|------|----------|-------------------|
| **DePT: Decomposed Prompt Tuning** | 将软提示拆解为 **更短的软提示 + 两个低秩矩阵**，两套学习率并行优化。保持原有可训练参数规模，却显著降低 **Transformer 的二次时间/空间复杂度**。 | 在 23 项 NLP 与视觉语言任务上，性能超过全部 SOTA PEFT，且在 LLM 规模增大时效率提升更明显；在 few‑shot 场景下同样兼容。 |
| **Pushing Mixture of Experts to the Limit** | 极端参数‑高效 MoE：仅 **更新轻量专家 (<1% 参数)**，其余专家保持冻结。 | 在 11B 参数模型上，指令微调成绩媲美全参数微调，且在未见任务上保持强泛化。 |
| **SignRound: Optimize Weight Rounding via Signed Gradient Descent** | 使用 **Signed Gradient Descent (SignSGD)** 在 200 步内优化 2‑4 bit 量化的 **舍入值与 weight clipping**，融合 QAT 与 PTQ 优点。 | 在 11 项零样本任务上，2‑bit 量化提升 6.9–33.2 % 准确率，4‑bit 量化几乎无损；无额外推理开销。 |
| **Understanding the Impact of Post‑Training Quantization** | 系统评测 **nf4、fp4、int8** 等 4‑bit/8‑bit 量化在 **temperature、max‑new‑tokens、top‑k** 等超参数下的行为。 | 发现 **nf4** 对低温度更鲁棒（Llama2），而 **fp4/fp4‑dq** 更适用于 Falcon；4‑bit 模型对温度 0.5–0.8 更敏感。 |

**意义**：这些工作展示了在保持或提升任务精度的同时，**显著削减训练/推理成本**，为大规模 LLM 部署提供了实用路径。

---

### 2. LLM 生成质量、可读性与内容多样性
| 论文 | 研究问题 | 主要发现 |
|------|----------|----------|
| **Does Writing with Language Models Reduce Content Diversity?** | 当多人共同使用同一 LLM（GPT‑3 / InstructGPT）协同写作时，是否导致文本多样性下降？ | 使用 **InstructGPT**（基于人类反馈的模型）会显著提升作者之间的相似度，降低词汇/内容多样性；GPT‑3 影响不显著。归因于模型自身输出的 **多样性下降**，用户贡献文本未受影响。 |
| **Flesch or Fumble? Evaluating Readability Standard Alignment** | 评估指令微调模型在 **FKGL、CEFR** 等可读性指标上的表现。 | **ChatGPT** 在可读性控制上表现最差，需要更细致的提示；相对开源模型 **BLOOMZ、FlanT5** 在保持阅读难度上更可靠。 |
| **Detecting Natural Language Biases with Prompt‑based Learning** | 通过 **手工 Prompt** 检测模型在 **性别、种族、性取向、宗教** 四类偏见。 | 在 **BERT、RoBERTa、T5** 上进行对比，人类评估与模型自评均表明不同模型的偏见表现差异显著；展示了 **Prompt** 可用于快速偏见探测的可行性。 |
| **Evaluating the Deductive Competence of Large Language Models** | 测试 LLM 在认知科学中的经典 **演绎推理** 任务上的能力。 | LLM 在标准形式的推理题上表现不佳；改变题目呈现方式虽有细微提升，但仍未能达到人类水平，且模型的表现与人类的模式 **不一致**。 |
| **Hi Model, generating ‘nice’ …** | 传统对话生成的 **交叉熵 / BLEU** 评价忽视语义与上下文。提出 **SemTextualLogue** 损失与 **Dialuation** 指标。 | 在任务导向与开放域对话上，新损失显著提升生成质量，并且 **Dialuation** 与人类评估的相关性明显高于 BLEU。 |

**意义**：在追求更高生成质量的同时，**多样性、可读性与偏见** 成为不可忽视的副作用；新型评价方法和 Prompt 技术为监控和改进提供了工具。

---

### 3. 多模态与跨语言 / 代码混合
| 论文 | 目标任务 | 创新点 |
|------|----------|--------|
| **CONFLATOR** | 代码混合（Hindi‑English）语言建模，任务包括 **情感分析、机器翻译**。 | 引入 **Switching Point（SP）** 信息，使用 **旋转位置编码** (rotatory positional encodings) 在 unigram 与 bigram 级别强调 SP；在两项任务上均超 SOTA。 |
| **Long‑Range Transformer Architectures for Document Understanding** | 长篇多页文档（业务文档）理解。 | 两个 **多模态长序列模型**（文本+布局），采用 **2D 相对注意力偏置** 引导注意力；在信息检索任务上在保持计算成本的同时提升精度。 |
| **PAI‑Diffusion** | 中文文本到图像的 **Diffusion** 生成。 | 提供 **通用+领域专用** 的中文扩散模型；结合 **LoRA、ControlNet** 实现细粒度风格迁移与编辑；全部模型、LoRA、ControlNet 均已开源。 |
| **ProMUSE** | 使用新闻文本与时间序列预测 **股票成交量**。 | 采用 **Prompt‑based 预训练语言模型** 处理金融新闻，提出 **跨模态对比对齐** + **保留单模态头** 的融合架构；在多个基准上显著优于已有方法。 |
| **CrisisTransformers** | 危机事件社交媒体文本（Twitter）分类、句子编码。 | 训练 **15 B+ 词** 的危机专用语料库，构建 **模型集合 + 句子编码器**；在 18 个公开危机数据集上统一超越强基线，句子编码提升 17.43%。 |
| **LeBenchmark 2.0** | 法语自监督语音模型评估框架。 | 收录 **14 000 h** 法语语料，提供 **10 种 wav2vec 2.0** 预训练模型及 **6 项下游任务**；对比 **冻结 vs 微调**、**任务通用 vs 任务专用** 的效能与碳足迹。 |

**意义**：针对 **长序列、代码混合、中文视觉生成、危机社媒** 等特定场景，**位置编码的改进、跨模态对齐及领域预训练** 成为提升性能的关键手段。

---

### 4. 多知识库问答与知识图谱构建
| 论文 | 任务 | 方法 |
|------|------|------|
| **Two is Better Than One: Answering Complex Questions by Multiple Knowledge Sources with Generalized Links** | **Multi‑KB‑QA**：利用多知识库的 **全链接（identical）** 与 **部分链接（partial）**。 | 首次提出 **partial link** 概念；建立 **Multi‑KB‑QA** 基准，编码所有链接关系于 KB‑embedding 中进行答案打分排序；实验显著超越传统单库 KB‑QA。 |
| **SimpleGermKG** | 从生物医学文献抽取 **胚系基因‑疾病关联** 并构建 KG。 | 使用 **BioBERT** 抽取实体，结合 **本体+规则** 标准化；采用 **部件‑整体** 关系连接实体与文献；最终得到 297 条基因、130 条疾病、46 747 条三元组。 |
| **Black‑Box Analysis: GPTs Across Time in Legal Textual Entailment Task** | 评估 **GPT‑3.5** 与 **GPT‑4** 在日文法律文本蕴含关系判断（COLIEE Task 4）上的表现。 | 分析模型在 **2006‑2021** 法规语料上的推理能力，探讨训练数据分布对法律蕴含任务的影响。 |

**意义**：在 **多源知识融合**、**专业实体抽取** 与 **跨语言法律推理** 方面，研究者正从 **链接多样性** 与 **领域专用抽取** 两条路线突破传统单一 KB 的限制。

---

### 5. 专业/低资源领域的 LLM 应用
| 论文 | 领域 | 核心贡献 |
|------|------|----------|
| **From Artificially Real to Real** | 低资源 **分子发现**（跨模态） | 通过 **检索式 Prompt** 让 LLM 生成高质量伪数据；在伪数据上进行 **域适配**，在模型规模、数据量、训练成本均显著下降；伪数据量越大提升越明显。 |
| **Analysing Cross‑Lingual Transfer in Low‑Resourced African NER** | 非洲低资源语言 **NER** | 系统评估 **自适应微调** 与 **转移语言选择** 对 **零样本迁移** 的影响；发现 **源‑目标数据重叠** 是迁移性能的最佳预测因子，优于语言亲缘或地理相似度。 |
| **Zero‑shot Learning with Minimum Instruction to Extract Social Determinants…** | 医疗记录 **社交决定因素 / 家族史** 抽取 | 仅用 **最小指令** 即可在 **GPT‑3.5** 上完成零样本抽取，F1 达 0.975（人口统计）、0.615（社交决定因素）、0.722（家族史），展示了 **少量提示** 也能实现实用抽取。 |
| **CrisisTransformers**（已在第 3 节） | 危机社交媒体 | 同上，专注灾害/冲突等危机语料的 **文本分类、句向量**。 |
| **Exploring the Law of Numbers: Evidence from China's Real Estate** | 经济学 **数字法则**（Benford 以外） | 通过 **中国房地产财务报表** 同时分析 **首位数、频率、长度** 三维特征，揭示数值多样性与潜在数据操纵的关系。 |
| **NetOps Capability of Pre‑Trained LLMs** | 网络运维（NetOps） | 构建 **NetEval** 评估集（5 732 题），覆盖 5 大子域；仅 **GPT‑4** 达到人类水平，其余公开模型表现有限，表明 **网络专业知识** 仍是 LLM 的薄弱环节。 |
| **NeCo@ALQAC 2023** | 越南低资源 **法律问答** | 通过 **相似度排序 + 深度学习** 完成文档检索；采用 **自适应技术** 处理不同提问类型，取得赛道第一。 |
| **Memory Injections** | 多跳推理 | 在 **GPT‑2** 注意力层注入 “记忆”（prompt‑specific 信息），显著提升多跳任务 token 概率（最高 424%），提供 **推理期间可编辑的外部知识** 方法。 |
| **PAI‑Diffusion**（已在第 3 节） | 中文图像生成 | 同上，解决中文词汇与字符之间的关联难题。 |
| **MAmmoTH** | 数学通用模型 | 基于 **MathInstruct**（13 个数学数据集+混合 CoT / PoT）进行 **混合指令微调**，在 **MATH** 上 7B 模型达 33%（领先 23%），34B 模型 44%（超过 GPT‑4 CoT）。 |

**意义**：通过 **LLM 生成伪数据、最小指令零样本、跨语言迁移** 等手段，研究者在 **化学、医学、法律、网络、经济** 等低资源或专业领域取得了 **显著的性能突破**，表明 **LLM 适配方法的多样化** 正在逐步降低行业门槛。

---

### 6. 评估基准、可解释性与安全性工具
| 论文 | 目标 | 方法 |
|------|------|------|
| **LeBenchmark 2.0** | 法语自监督语音模型评测 | 提供 **14 000 h** 语料、10 种 wav2vec 2.0 模型、6 项下游任务；对比 **冻结 vs 微调**、**任务通用 vs 任务专用**，并量化 **碳足迹**。 |
| **Effective Proxy for Human Labeling: Ensemble Disagreement Scores
