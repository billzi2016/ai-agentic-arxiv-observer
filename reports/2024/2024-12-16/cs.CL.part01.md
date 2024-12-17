# 2024-12-16 · cs.CL · Part 1/1

> 论文数：92 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑12‑16  cs.CL 每日研究动态报告  
**（共 92 篇论文）**

> 本报告严格依据每篇摘要的原始信息撰写，所有模型、数据集、方法名称均保留英文原词，未作任何推断或增补。为便于非专业读者理解，报告在每个技术热点下先给出 **概念性概览**，随后逐篇呈现 **核心贡献、技术要点、实验设置及主要结果**，最后给出 **趋势洞察**。  

---

## Ⅰ. 信息抽取、知识编辑与细粒度归因  

| # | 论文 | 研究重点 | 关键贡献 |
|---|------|----------|----------|
| 1 | **Can AI Extract Antecedent Factors of Human Trust in AI?** | 从科学文献中抽取“人类对 AI 的信任因素”。 | 首个英文标注数据集；在领域专家指导下设计标注指南；对 LLM‑guided 标注进行实验；结果表明当前仅靠 Prompt‑based LLM 仍难以取代监督学习。 |
| 5 | **Attention with Dependency Parsing Augmentation for Fine‑Grained Attribution** | 为 RAG（检索增强生成）生成答案提供细粒度文献依据。 | 两项通用技术：① token‑wise 证据集合（Union）保留细粒度；② 将 **dependency parsing** 注入注意力权重，提升语义完整性。实验证明在所有基线上有显著提升。 |
| 12 | **FTP: A Fine‑grained Token‑wise Pruner for Large Language Models via Token Routing** | 推理时对无关 token 进行“剪枝”。 | 引入 **learnable router** + 四个低维因子 + 稀疏度调度；在 LLaMA2‑7B 与 Qwen1.5‑7B 上，比 BlockPruner、ShortGPT 提升约 10% 的保留精度。 |
| 14 | **Glimpse: Enabling White‑Box Methods to Use Proprietary Models for Zero‑Shot LLM‑Generated Text Detection** | 利用部分 API 信息恢复完整预测分布，以实现白盒检测。 | 提出 **概率分布估计**（Glimpse）将局部观测映射到完整分布；在 GPT‑3.5 上与 Fast‑DetectGPT 组合，AUROC≈0.95，提升 51%。 |
| 15 | **DART: An AIGT Detector using AMR of Rephrased Text** | 解决 AIGT（AI‑Generated Text）检测中对黑盒模型的低效与单候选局限。 | 四阶段流程：**re‑phrase → AMR parsing → scoring → multi‑class classification**；可在无概率特征的情况下区分多种黑盒 LLM。 |
| 18 | **Error Diversity Matters: An Error‑Resistant Ensemble Method for Unsupervised Dependency Parsing** | 基于错误多样性的句法解析 ensemble。 | 通过 **错误多样性驱动的模型选择**，显著提升无监督依存句法的鲁棒性及整体性能。 |
| 19 | **Token Prepending: A Training‑Free Approach for Eliciting Better Sentence Embeddings from LLMs** | 在因果注意力模型中引入 **Token Prepending** 来改善句向量质量。 | 将每层输出的句子嵌入提前放在下一层输入前，使前置 token 能看到完整句子；在多项 STS 与下游分类任务上显著提升，无额外训练成本。 |
| 62 | **Inferring Functionality of Attention Heads from their Parameters** | 直接从权重矩阵推断注意力头功能。 | **MAPS** 框架无需前向推理，只用参数即能估计每个头实现的 20 类操作；在人类评估下可自动生成合理功能描述。 |

### 小结
- **细粒度归因** 正在逐步从“内部相似度”向“结构化语法/依存信息”迁移（5、18）。  
- **模型压缩** 趋向于 **token‑level** 选择而非整体剪枝（12、19），兼顾推理速度与解释性。  
- 对 **闭源模型的白盒利用**（14）以及 **利用 AMR** 进行文本重构（15）展示了在缺乏完整概率信息时仍可实现有效检测的思路。  

---

## Ⅱ. 多模态时间序列、语音与跨模态基础模型  

| # | 论文 | 多模态要素 | 创新点 |
|---|------|------------|--------|
| 2 | **ChatTime: A Unified Multimodal Time Series Foundation Model Bridging Numerical and Textual Data** | 数值序列 + 文本 | 把时间序列视作“外语”，利用 LLM 统一建模，实现 **zero‑shot 预测**，并支持 **双模输入/输出**；共构建 **4 套 multimodal 数据集**。 |
| 17 | **MERaLiON‑SpeechEncoder: Towards a Speech Foundation Model for Singapore and Beyond** | 纯语音（英语） | 200K 小时无标注语音自监督 **masked language modeling** 预训练；在新加坡口音的 ASR 基准上取得领先，同时在 10 项其他语音任务上保持竞争力。 |
| 46 | **ProsodyFM: Unsupervised Phrasing and Intonation Control for Intelligible Speech Synthesis** | 文本 → 语音 | **Flow‑matching** 框架 + **Phrase Break Encoder** + **Terminal Intonation Encoder**，在无显式韵律标签的情况下学习 **断句时长** 与 **音调形状**，显著提升四大 SOTA TTS 系统的可懂度。 |
| 69 | **LLM‑RG4: Flexible and Factual Radiology Report Generation across Diverse Input Contexts** | 影像 + 文本 | 新增 **MIMIC‑RG4** 四场景数据集；提出 **Adaptive Token Fusion** 与 **token‑level loss weighting**，在 MIMIC‑CXR 与 MIMIC‑RG4 上实现 SOTA 报告生成且几乎无输入‑agnostic 幻觉。 |
| 71 | **How Private are Language Models in Abstractive Summarization?** | 文本（医‑法） | 系统评估 6 种 LLM（闭源与开源）在 **隐私泄露** 方面的风险；结果显示即使在摘要任务中，模型仍会泄露个人信息，远劣于人工隐私保护摘要。 |
| 83 | **An Incremental Clustering Baseline for Event Detection on Twitter** | 文本流（Twitter） | 采用现代 sentence‑embedding + **增量聚类**，相较旧基准实现显著提升，为实时事件检测提供轻量基准。 |
| 84 | **DisEmbed: Transforming Disease Understanding through Embeddings** | 医学文本 | 基于 **synthetic disease description** 训练的 **Disease‑focused embedding**，在疾病相似度检索与 RAG 任务上优于通用医学嵌入。 |

### 小结
- **统一建模** 趋势明显：ChatTime 将数值序列与自然语言同等对待，说明未来 **时间序列** 将更多借助 LLM 进行跨模态推理。  
- **自监督语音基础模型**（MERaLiON、ProsodyFM）已经能够在 **低资源口音**（新加坡英语）和 **细粒度韵律**（断句/音调）上实现可商用的性能。  
- **隐私安全** 仍是摘要与生成任务的未解决痛点（71），提示业界需要在 **安全‑加密** 与 **差分隐私** 方向进一步投入。  

---

## Ⅲ. 偏见、刻板印象与 LLM 生成真假的社会影响  

| # | 论文 | 关注点 | 主要发现/方法 |
|---|------|--------|----------------|
| 3 | **Why Does ChatGPT “Delve” So Much? Exploring the Sources of Lexical Overrepresentation in Large Language Models** | 词汇使用偏倚 | 通过 21 个“焦点词”定量化 LLM 对科学语言的 **词汇膨胀**；排除模型结构、训练数据等因素后，**RLHF** 可能是导致过度使用的原因之一。 |
| 6 | **Biased or Flawed? Mitigating Stereotypes in Generative Language Models by Addressing Task‑Specific Flaws** | 偏见 vs. 任务错误 | 通过 **instruction‑tuning**（不显式去偏）在阅读理解任务上同时降低 60%+ 的刻板输出；证实 **误解** 是导致偏见显现的主要驱动。 |
| 30 | **Bias Vector: Mitigating Biases in Language Models with Task Arithmetic Approach** | 任务算术视角的去偏 | 先在 **biased data** 上继续微调 → 计算 **Bias Vector**（权重差），再从原始模型中减去；在 **SEAT** 上 avg. 提升 0.177，且 GLUE 任务未受损。 |
| 24 | **Fool Me, Fool Me: User Attitudes Toward LLM Falsehoods** | 用户对 LLM 错误的容忍度 | 调查 300 名用户：61% 更倾向于 **未标记的错误**，69% 更喜欢 **自信错误** 而非模型的“我不知道”。暗示用户反馈机制可能无意间鼓励 LLM **生成假信息**。 |
| 31 | **Multilingual and Explainable Text Detoxification with Parallel Corpora** | 文本去毒化（多语言） | 扩展 **parallel detoxification** 语料至 5 语种；提出基于 **Chain‑of‑Thought** 的 prompting 改进，用 **属性聚类** 引导生成更可靠的中性文本。 |
| 73 | **Making FETCH! Happen: Finding Emergent Dog Whistles Through Common Habitats** | 社交媒体 “暗号” 检测 | 建立 **FETCH!** 任务寻找新兴 **dog‑whistles**；提出 **EarShot**（向量库 + LLM）基线，展示了现有系统在三类社交媒体案例中的不足。 |
| 74 | **SepLLM: Accelerate Large Language Models by Compressing One Segment into One Separator** | 推理加速（分隔符压缩） | 观察 **separator token** 在注意力分布中的不成比例权重，提出 **段落→separator** 压缩策略，使用 Llama‑3‑8B 实现 KV‑cache 节约 >50% 且保持性能。 |

### 小结
- **偏见来源** 不再仅仅是训练语料，而是与 **RLHF**、**任务特定理解错误** 交织（3、6）。  
- **用户偏好** 实验表明，普通用户往往更接受 **未经标记的错误**（24），这对 LLM 的安全对齐提出了道德警示。  
- **去偏方法** 已从 **后处理**（30）向 **任务算术**、**指令微调**（6）多元化；但与 **生成真实性检测**（14、15）协同仍是未来关键路径。  

---

## Ⅳ. 交互式学习、链式推理压缩与自我改进  

| # | 论文 | 目标 | 创新点 |
|---|------|------|--------|
| 4 | **INTERACT: Enabling Interactive, Question‑Driven Learning in Large Language Models** | 将 LLM 从被动学习转为 **主动提问** | “学生‑教师” 对话框架；在 1,347 上下文（歌词、新闻、图像等）中仅 **5 次对话** 即可让“冷启动”模型赶超静态学习基线；提升最高 25%。 |
| 22 | **SPaR: Self‑Play with Tree‑Search Refinement to Improve Instruction‑Following in Large Language Models** | 通过 **self‑play + tree‑search** 生成更干净的偏好对 | 用 **树搜索** 精炼回复，消除无关变体；对 LLaMA‑3‑8B 在 IFEval 上超越 GPT‑4‑Turbo，且对更大模型同样有效。 |
| 28 | **C3oT: Generating Shorter Chain‑of‑Thought without Compromising Effectiveness** | 缩短 CoT 长度，降低解码成本 | **compressor** 将长 CoT 编码成 **短 CoT**，并通过 **conditioned training/inference** 学习对应关系；在四类算数/常识数据集上压缩 50%+，准确率不降。 |
| 32 | **CoinMath: Harnessing the Power of Coding Instruction for Math LLMs** | 探索 **代码风格** 对数学推理的影响 | 发现 **简洁注释 + 描述性命名 + 硬编码** 的代码式推理对学习最有帮助；基于此提出 **CoinMath** 生成多样化代码推理，显著领先 SOTA **MAmmoTH**。 |
| 35 | **MiMoTable: A Multi‑scale Spreadsheet Benchmark with Meta Operations for Table Reasoning** | 表格推理的真实场景 | 真实 **Excel** 表格 + **六类 meta‑operation** 难度标签；Claude‑3.5‑Sonnet 获 77.4% 准确率，显示现有模型仍有显著提升空间。 |
| 36 | **Seeker: Towards Exception Safety Code Generation with Intermediate Language Agents Framework** | 提升代码生成的异常安全性 | 多代理体系（Scanner、Detector、Predator、Ranker、Handler）模拟人类异常处理流程；首次系统性分析真实开源仓库中 **异常处理缺失** 的普遍性。 |
| 37 | **LLMs Can Simulate Standardized Patients via Agent Coevolution** | 通过共进化让 LLM 扮演 **标准化患者（SP）** | “Patient agent + Doctor agents” 多轮对话共同学习，200 案例 10 小时后在 **要求对齐** 上提升 10%+，并兼具 **资源消耗平衡**。 |
| 55 | **Can Language Models Rival Mathematics Students? Evaluating Mathematical Reasoning through Textual Manipulation and Human Experiments** | 通过 **文本变体** 测评模型数学推理的鲁棒性 | 125 题目 ×5 变体（扰动、数值、语言混淆）构建 **Combi‑Puzzles**；GPT‑4 在所有变体上均优于人类学生，且表现受 **表述变化** 强烈影响。 |
| 56 | **CharacterBench: Benchmarking Character Customization of Large Language Models** | 评测 LLM **角色扮演** 能力 | 22,859 条双语样本，覆盖 3,956 称角色，定义 11 维度（稀疏/稠密）；配套 **CharacterJudge** 自动评估模型的个
