# 2023-11-28 · cs.CL · Part 1/1

> 论文数：36 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2023‑11‑28 cs.CL 每日研究动态报告  
**数据来源**：本日 arXiv cs.CL 类别共 36 篇论文（标题+摘要）。  
**撰写原则**：严格依据摘要信息，保留所有专有名词、模型/数据集名称的原英文写法；不进行无据推断；面向非专业读者，兼具科普性与信息密度。

---

### 一、热点方向概览  

| 方向 | 代表性论文 (编号) | 关键趋势 |
|------|-------------------|----------|
| **LLM 对齐与评估** | 1、6、15、16、19、34 | ① 引入文化维度、政治立场等人为价值多样性；② 通过**指令调优**的 LLM 实现高质量文本定位；③ 对方言、参考译文的评估鲁棒性提出新基准；④ 开源大模型（**Falcon** 系列）实现竞争力；⑤ 对比开源 vs. ChatGPT 的进步，系统化评估“追平”任务。 |
| **通用模型 Prompt‑Engineering** | 2、26、28、34 | ① 精心设计 Prompt（**Medprompt**）即可让通用模型在医学、法律等专业任务上超越专门微调模型；② 参数高效微调的**rsLoRA** 通过改进缩放系数提升高秩适配器的学习效率；③ **Conditional Prompt Tuning** 与 **Mixture of Prompt Experts (MoPE)** 让跨模态融合只需极少可训练参数。 |
| **医学/临床 NLP 与评估** | 2、5、7、10、20、21、30 | ① 从 **Medprompt** 到 **Ascle**、**Text2Tree**、**RadLing** 等，围绕**问答、摘要、简化、翻译、结构化抽取**提供完整工具链；② **Radiology‑Aware COMET** 评估指标与 **Pragmatic Report Generation** 强调报告的实际沟通意图；③ 系统化回顾 **临床自由文本去标识化** 研究进展。 |
| **细粒度情感/ABSA** | 9、32、33、34 | ① 提出 **EASQE** 四元组任务，细化“实体‑方面‑观点‑情感”；② **SynthFusion** 与 **SDEMTIA** 通过多树图或依存语法增强模型鲁棒性，减轻解析错误影响。 |
| **对话系统与多语言资源** | 12、13、14 | ① 大模型驱动的对话系统演进全景（从 PLM 到 LLM）；② **CharacterGLM** 为中文角色对话提供可定制化角色属性；③ **Claire French Dialogue Dataset (CFDD)** 为法语开放模型提供 1.6×10⁸ 词的高质量对话语料。 |
| **文本相似度/去重** | 8、23 | ① 基于 siamese 网络的**分布阈值**方法，为高专属性信息（如姓名、编码）提供可解释的相似度判别；② **RETSim** 与新基准 **W4NT3D** 关注多语言、对抗性文本去重/检索的鲁棒性。 |
| **图网络与多任务预训练** | 25、27、28 | ① **MultiGPrompt** 通过多预训练任务 + 双层 Prompt 扩展图模型的少样本迁移能力；② 探索**LLM 置信度估计**（SC Agreement Frequency）在医学诊断中的可靠性；③ **Conditional Prompt Tuning** 让一种模态的表示调控另一模态的 Prompt，实现高效跨模态学习。 |
| **其他新颖探索** | 3、4、11、18、22、24、29、30、31、35、36 | 包含**说话风格字幕**（StyleCap）、**条件因果关系**抽取、**最佳参考译文**构建、**语言吸引子距离**对人类与模型的语法加工影响、**韵律与文本冗余**定量、**噪声指令对 VLN 预训练**的无害性、**语言模型通用性评估框架**、**系统化审视去标识化技术**、**NLI 方式的疗法情感分类**、**生成式聊天机器人在业务流程语言中的适配性**、以及**社交焦虑检测的混合/集成模型**等。

---

### 二、代表性工作详细解读  

#### 1. LLM 对齐与文化/政治评估  

- **CDEval** (1)  
  - 建立首个**文化维度基准**，覆盖 6 种文化维度、7 个领域。构建流程：利用 **GPT‑4** 自动生成问题，再经人工验证。实验显示主流 LLM 在不同文化维度上表现出显著差异，提示在跨文化应用中必须将文化因素纳入对齐目标。  

- **Positioning Political Texts with LLMs** (6)  
  - 使用指令调优模型（GPT‑4、Llama 3、MiXtral、Aya）**询问并取平均**的方式，对推文、议会演讲等多语言政论文本进行政策/意识形态定位。与专家标注、投票数据的相关系数 > 0.90，证明此“询问‑平均”策略在短文本跨语言情境下优于传统监督分类器。  

- **A Benchmark for Evaluating MT Metrics on Dialects** (15)  
  - 针对 **Swiss German** 方言（无统一正字法）构建数据集与评估挑战集，发现主流 MT 评估指标在方言层面几乎失效，尤其在句子粒度。提出首批适配方言的度量改进方案，彰显评估工具面对语言多样性仍显薄弱。  

- **The Falcon Series of Open Language Models** (16)  
  - 公开三款因果解码器模型：**Falcon‑7B / 40B / 180B**，其中 180B 训练至 **3.5 T** token（公开记录最长），在公开基准上逼近 **PaLM‑2‑Large**，且推理成本更低。论文附带**数据抽取（600 B token）**与 **分布式训练代码**，意在促进开源大模型生态。  

- **ChatGPT 的一周年回顾** (19)  
  - 综合列举所有公开任务中 **开源 LLM** 已声称与 **ChatGPT** 持平或超越的案例，形成系统化对比表，突显开源社区在短期内的快速追赶。  

- **A Survey of Prompting Techniques in LLMs** (34)  
  - 对现有 **Prompt** 方法进行 **taxonomy**（Few‑Shot、Chain‑of‑Thought、Self‑Consistency 等），并指出仍缺少的 **可解释性、跨任务通用性** 等问题，为后续研究提供方向图谱。

#### 2. 通用模型的 Prompt‑Engineering 与高效微调  

- **Medprompt** (2)  
  - 通过系统化 **Prompt 组合**（包括Chain‑of‑Thought、Self‑Consistency 等）在 **GPT‑4** 上实现 **MultiMedQA** 套件 9 项基准均刷新 SOTA，超越 **Med‑PaLM 2**，且调用次数降低至原来的 1/10。进一步在电气工程、机器学习、法律等 7 领域验证 **跨域通用性**。  

- **A Rank Stabilization Scaling Factor for Fine‑Tuning with LoRA** (26)  
  - 发现 LoRA 原始的 **rank / rank** 缩放导致高秩适配器学习受阻；理论与实验证明 **除以 √rank**（即 **rsLoRA**）可让更高秩的适配器在保持推理成本不变的前提下显著提升微调性能。  

- **Conditional Prompt Tuning for Multimodal Fusion** (28)  
  - 首次把一种模态的表示**作为条件**来生成另一模态的 **Prompt**（冻结的跨模态编码层），并提出 **MoPE**（Mixture of Prompt Experts）实现实例级 Prompt 动态路由。实验在三大跨模态数据集上获得 **SOTA**，参数增量仅 **0.7 %**，展示 **参数高效** 与 **架构无关** 的优势。  

#### 3. 医学/临床 NLP 与专用评估  

- **Ascle** (5)  
  - 为医学文本生成提供全套 **Python Toolkit**，集成最新 **LLM**（四大生成任务：问答、摘要、简化、翻译）以及 12 项常用 NLP 功能和临床数据库检索，面向 **非程序员** 设计，已开源。  

- **Text2Tree** (7)  
  - 通过 **ICD 代码树** 的层级信息在 **Cascade Attention** 中嵌入，提出 **Similarity Surrogate Learning** 与 **Dissimilarity Mixup Learning** 两种策略，显著提升在 **极度不平衡** 的医学文本分类上的表现，兼容公开数据集与真实医院记录。  

- **Radiology‑Aware Model‑Based Evaluation Metric** (10)  
  - 将 **COMET** 架构迁移到放射学报告评估，训练四个医学专属 checkpoint（含 **RadGraph** 知识图谱），在 200 篇报告上与放射科医生评分的相关性达到 **0.78** 以上，显示该指标可在缺乏人工标注的情况下可靠衡量生成质量。  

- **Pragmatic Radiology Report Generation** (20)  
  - 概念转向 **“实用主义”**：在生成报告时将检查指征（为何拍片）作为输入，清洗 Ground‑Truth 中不可从影像推断的信息，显著提升 **Negative F1 (+4.3)**、**Positive F1 (+6.3)** 与 **BLEU‑2 (+11.0)**，有效抑制模型幻觉。  

- **General‑Purpose vs. Domain‑Adapted LLMs for Extraction of Structured Data from Chest Radiology Reports** (21)  
  - 对比 **RadLing**（专用医学适配 LLM）与 **GPT‑4** 在结构化抽取任务上的 **F1**（97% vs 78%），并展示如果把 **RadLing** 的嵌入作为 **GPT‑4** 的 few‑shot 示例，可提升后者至 **92%**，突显 **领域适配** 与 **少样本提示** 的互补性。  

- **Methods to Estimate LLM Confidence** (27)  
  - 在医学诊断场景下评估 **GPT‑4** 的自我置信度指标：**SC Agreement Frequency**（Self‑Consistency 一致性）在 ROC‑AUC 上显著优于 **Intrinsic Confidence** 与 **CoT Length**，但整体仍显示模型对自身准确率的感知有限。  

#### 4. 细粒度情感分析与结构化抽取  

- **Entity‑Aspect‑Opinion‑Sentiment Quadruple Extraction (EASQE)** (9)  
  - 引入 **四元组** (实体‑方面‑观点‑情感) 任务，解决传统 ABSA 中 **隐式方面** 与 **实体‑属性共存** 的信息丢失。构建四套基于 **SemEval** 的数据集，提出 **Trigger‑Opinion** 两阶段序列标注框架，实验表明在所有数据集上 **显著超越 SOTA**。  

- **SynthFusion** (32)  
  - 将多个依存句法解析器输出 **图融合** 后送入 GNN，提升对 **解析错误** 的鲁棒性，且无需额外计算。实验在 **SemEval14** 与 **Twitter14** 上均实现 **最佳** 性能且模型规模不变。  

- **SDEMTIA** (33)  
  - 通过 **Syntactic Dependency Embedded Interactive Network (SDEIN)** 把依存关系显式嵌入，多任务交互学习（实体抽取 + 情感分类），在 **BERT** 作为特征提取器的帮助下，显著提升 ABSA 各子任务的 F1。  

#### 5. 对话系统、语言模型演进与多语言资源  

- **A Survey of the Evolution of Language Model‑Based Dialogue Systems** (12)  
  - 梳理从 **Task‑Oriented** 到 **Open‑Domain** 对话系统的历程，以 **LM 里程碑**（ELMo → BERT → GPT‑3 → ChatGPT 等）为主线，归纳了 **数据、任务、模型** 三大维度的变化，并指出 **安全、可解释性、长程记忆** 为未来关键挑战。  

- **CharacterGLM** (13)  
  - 基于 **ChatGLM** 构建 6B‑66B 参数的系列模型，支持 **角色属性（身份、兴趣、经历等）** 与 **语言风格（情感、交互模式）** 的可配置化，实验显示在 **一致性、拟人性、参与度** 三项人工评估上优于主流闭源模型（GPT 系列）。  

- **Claire French Dialogue Dataset (CFDD)** (14)  
  - 汇聚 24 份法语对话来源（剧本、转录），总计约 **1.6 × 10⁸** 词，分为 8 类子语料，提供统一格式、公开下载，旨在促进 **多语言、开源 LLM** 的法语对话研究。  

#### 6. 文本相似度、去重与鲁棒评测  

- **A Distribution‑Based Threshold for Determining Sentence Similarity** (8)  
  - 基于 **Siamese 网络** 生成相似/不相似句对的距离分布，定义统计阈值用于判别相似度。通过将 **分布特征 + 距离函数** 融合为评分机制，实现对 **高专属性信息**（如身份证号）敏感的相似性判别，并能迁移到 **STS‑Bench** 等公开基准。  

- **RETSim: Resilient and Efficient Text Similarity** (23)  
  - 轻量化 **多语言** 深度模型，针对 **近重复文本检索、数据去重、垃圾邮件聚类** 场景；提出 **W4NT3D**（Wiki‑40B 4dversarial Near‑T3xt Dataset）用于评估在 **对抗噪声** 环境下的鲁棒性，实验显示相较 **MinHash** 与传统文本嵌入 **显著提升**。  

#### 7. 图网络、跨模态与其他新颖探索  

- **MultiGPrompt** (25)  
  - 首次在图学习中引入 **多任务预训练 + 双层 Prompt**（composed + open），通过 **预任务 token** 融合不同自监督目标，提升在 **少样本** 场景下的下游任务表现（6 个公开图数据集）。  

- **Conditional Prompt Tuning for Multimodal Fusion** (28) 已在第 2 节详述。  

- **Does VLN Pretraining Work with Nonsensical or Irrelevant Instructions?** (24)  
  - 在 **Vision‑and‑Language Navigation** 预训练中加入 **噪声指令**（无意义或不相关）对下游 **R2R** 表现几乎无负面影响，甚至优于仅使用干净指令的情形，强调 **视觉轨迹数量** 对学习比指令质量更关键。  

- **Assessing the influence of attractor‑verb distance** (18)  
  - 通过实验比较人类与两种神经网络在 **主谓一致** 任务中的错误率，发现 **吸引词（attractor）距离** 越近错误率越高；人类
