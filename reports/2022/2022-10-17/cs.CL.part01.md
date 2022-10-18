# 2022-10-17 · cs.CL · Part 1/1

> 论文数：46 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑10‑17 cs.CL 当日研究动态报告  

**整体概览**  
本日 46 篇论文集中，围绕 **对话系统 / 任务导向交互**、**关系抽取与跨模态信息抽取**、**低资源学习与数据增强**、以及 **模型可信度 / 可解释性** 四大热点展开。多数工作都是在 **大规模预训练语言模型**（GPT‑2/3、BERT、T5、FLAN 等）之上加入 **任务‑特化的结构或学习目标**，力图在 **多语言/多模态/少样本** 场景下提升效果并降低对人工标注的依赖。下面分别从每个热点划分专题，对代表性工作进行归纳，详细列出每篇论文的核心贡献、方法亮点以及实验场景。

---

## 1️⃣ 热点方向概览  

| 方向 | 关键问题 | 典型方法/创新点 | 主要实验/数据集 |
|------|----------|----------------|------------------|
| **任务导向对话系统 & 用户模拟** | - 如何让用户模拟器跟上大模型对话系统的进化？ <br>- 长期对话中记忆的更新与失效管理 <br>- 个性化/情感一致性 | • **GUS**：基于 GPT‑2 的生成式用户模拟器 + Goal State Tracking <br>• **Memory‑Management**：以非结构化文本形式保存记忆并主动删减失效信息 <br>• **MCP**：自监督多层对比学习构造用户画像 <br>• **Mars**：对话上下文‑状态双向对比学习提升 belief/action 表示 <br>• **RARR**：利用外部检索为任意生成模型生成证据并进行后编辑 | MultiWOZ‑2.1、MultiWOZ‑2.0、CamRest676、CrossWOZ、自建长对话记忆数据集 |
| **关系抽取 / 事件检测 / 合同条款抽取** | - 标注成本高、标签缺失严重 <br>- 跨语言、跨模态（语音）场景 <br>- 合同/金融文档的复杂结构 | • **SSR‑PU**：正‑负无标签（PU）学习 + 先验漂移校正 + squared ranking loss <br>• **ConReader**：显式建模 *Long‑range Context*、*Term‑Definition*、*Similar Clause* 三类隐式关系 <br>• **SpeechRE**：直接在语音上做端到端关系抽取，比较 pipeline vs. encoder‑decoder <br>• **Few‑shot Event Detection (HCL‑TAT)**：双视图对比学习 + 任务自适应阈值 <br>• **CrossRE**：跨域多标签 RE 基准，提供注释元数据 <br>• **KPI‑EDGAR**：金融报告中 KPI 实体+关系抽取新数据集 & 加权 F1 | MultiWOZ、MultiWOZ‑2.1、CoNLL‑style 文档 RE、Financial EDGAR 报告、自建合同数据 |
| **低资源学习 & 数据增强** | - 语言对、任务方向的资源稀缺 <br>- 如何利用未标注数据/伪标签提升性能 | • **M2M100 + 交叉词向量对齐**（Livonian 翻译） <br>• **Pseudo‑OOD (POORE)**：在 IND 数据上生成伪 OOD 样本并加入正则化 <br>• **PeerDA**：利用 *Peer* 关系进行 Span‑level 数据增强 <br>• **UDIT**：未标注文本 + 伪标签生成，增强 Instruction Tuning <br>• **TabT5**：表格‑文本混合预训练，解决 Table‑to‑Text & 公式生成 <br>• **DiffuSeq**：基于扩散模型的 Seq2Seq 生成，提升多样性 <br>• **Code‑Switching Augmentation**：音频拼接生成跨语言说话数据 | WMT‑22 Livonian、Financial KPI、跨语言新闻 (Potrika)、ASR CS、Few‑shot NER (SpanProto) |
| **模型可信度 / 可解释性 / 偏差** | - LLM 生成内容的真实性、社会偏见、OOD 检测 <br>- 解释方法在时序/跨域下的稳健性 | • **RARR**：检索‑编辑闭环，提高生成文本的外部证据归因 <br>• **Energy‑based OOD**：能量函数 + margin 学习，区分 IND/OOD <br>• **POLYJUICE / MiCE** 对比文本反事实解释的 Faithfulness、Stability、Proximity 指标 <br>• **WEAT / SEAT for NLG Metrics**：量化评估指标本身的性别偏见 <br>• **Temporal Concept Drift**：分析时序变化对特征归因方法的影响 <br>• **Prompt‑GPT‑3 Reliability**：四维可靠性（泛化、偏见、校准、事实性）提示工程 | 多任务 QA、对话、情感分析、金融文本、新闻分类等广泛任务 |
| **多模态/知识图谱** | - 跨模态信息干扰、不同模态重要性权衡 <br>- 如何在大规模 KG 上实现语言‑结构深度融合 | • **MoSE**：模态‑拆分嵌入 + 集成推理，缓解模态冲突 <br>• **Joint Multilingual KG Completion & Alignment (JMAC)**：结构不一致降低 + 种子扩大 + triple 迁移 <br>• **DRAGON**：文本‑KG 双向自监督预训练 (MLM + KG‑Link Prediction) <br>• **TabT5**：表格‑文本 Encoder‑Decoder 预训练 + 表格专属嵌入 | FB15K‑237、WN18RR、多语言 KG、表格数据集（WikiTables） |

---

## 2️⃣ 代表性工作深度拆解  

### 2.1 任务导向对话系统系列  

| 编号 | 论文 | 核心贡献 | 方法特点 | 任务/实验 |
|------|------|----------|----------|-----------|
| 1 | **A Generative User Simulator with GPT‑based Architecture and Goal State Tracking** | 首个将 **GPT‑2** 作为用户模拟器并引入 **Goal State Tracking** 的端到端可训练框架 | - 生成式 US <br>- 跨域多任务目标状态（slot/value）显式追踪 <br>- 与多种 DS（基于 RL）同场评估 | 在 **MultiWOZ‑2.1** 上对比 ABUS、ablation 模型，人类与自动评测均显著提升 |
| 6 | **Keep Me Updated! Memory Management in Long‑term Conversations** | 新任务：**记忆管理**——在多轮/多会话对话中主动 **删除** 失效或冗余记忆 | - 记忆用 **非结构化文本描述** 表示 <br>- 记忆更新策略：基于置信度/时效性筛除 <br>- 采用两阶段评估（Engagingness / Humanness） | 自建长对话记忆数据集，多轮会话后期表现尤为突出 |
| 7 | **MCP: Self‑supervised Pre‑training for Personalized Chatbots with Multi‑level Contrastive Sampling** | 用 **对比学习** 从用户历史对话中自动构造 **用户画像**，缓解数据稀疏 | - 三种对比对：Response‑pair、Sequence‑augmentation、User‑pair <br>- 预训练后在 **生成** 阶段直接注入用户向量 | 在两个真实对话数据集（Persona‑Chat、Dial‑Persona）上显著超越 SOTA |
| 19 | **Semi‑Supervised Knowledge‑Grounded Pre‑training for Task‑Oriented Dialog Systems** | 首次在 **SereTOD 2022** 赛道上展示 **半监督 + 强化学习** 的中文 TOD 方案 | - 知识库（KB）与对话历史统一编码 <br>- 同时使用 **标注+未标注** 数据进行预训练 <br>- 结合 RL 微调提升成功率 | 在 **MobileCS** 中文 TOD 数据集上 BLEU +7.64、Success +13.6，夺冠 |
| 22 | **Mars: Modeling Context & State Representations with Contrastive Learning for End‑to‑End Task‑Oriented Dialog** | 通过 **对话上下文 ↔ 状态（belief/action）** 的双向对比学习，提高状态预测质量 | - 两套对比目标：Context‑vs‑State, State‑vs‑State <br>- 证明 “上下文”和 “状态” 表示越分散越好 | 在 **MultiWOZ‑2.0、CamRest676、CrossWOZ** 均刷新 SOTA |

**共性**：均围绕 **大模型**+**任务特化**（目标追踪、对比学习、知识融合）展开，实验均在 **MultiWOZ 系列** 或 **中文大规模 TOD** 数据上验证，显示 **跨语言/多域** 能力正在快速提升。

**差异亮点**  
- GUS 侧重 **用户侧生成**，而 Mars、MCP 侧重 **系统侧状态建模**。  
- Keep‑Me‑Updated 引入 **主动记忆删除**，是对话系统中 **长期记忆更新** 的首个探索。  
- RARR（见 2.4）虽不是对话系统本身，却提供 **生成可信度提升** 的通用后处理，对对话生成同样适用。

---

### 2.2 关系抽取与事件检测  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 数据/实验 |
|------|------|----------|----------|-----------|
| 3 | **A Unified Positive‑Unlabeled Learning Framework for Document‑Level Relation Extraction** | 首次在 **文档级 RE** 中使用 **PU 学习**，解决标注稀疏、先验漂移问题 | - SSR‑PU：Shift‑aware PU + **Squared Ranking Loss**（Bayesian 一致） <br>- 通过 **none‑class** 作为自适应阈值 | 在 **DocRED** 等文档 RE 数据集上提升约 **14 F1**，同时在全监督与极少标注场景均领先 |
| 8 | **Towards Relation Extraction From Speech** | 定义 **SpeechRE** 任务，首次提供 **语音‑到‑关系** 的端到端基准 | - 两路：pipeline（ASR+text RE） vs. **Encoder‑Decoder** 端到端模型 <br>- 构建 **TTS‑合成** 训练集 + 众包真实测试集 | 在自建英文口语数据集上展示 **ASR 误差** 对 RE 的显著影响 |
| 12 | **HCL‑TAT: A Hybrid Contrastive Learning Method for Few‑shot Event Detection with Task‑Adaptive Threshold** | 结合 **双视图对比学习** 与 **任务自适应阈值**，提升触发词识别与事件分类 | - 支持集‑‑‑支持集、原型‑‑‑查询 两种对比 <br>- 可调阈值抑制触发词误检 | 在 **FewEvent** 基准上显著超越 SOTA |
| 2 | **ConReader: Exploring Implicit Relations in Contracts for Contract Clause Extraction** | 系统化抽取 **合同** 中的 **三类隐式关系**（长程上下文、术语‑定义、相似条款） | - 多层图注意力捕捉 **Long‑range Context** <br>- 组合 **Term‑Definition** 与 **Similar Clause** 关系 | 在两个 CCE 基准（合同条款分类）上取得 **SOTA**，并在 **zero‑shot** 场景保持竞争力 |
| 38 | **CrossRE: A Cross‑Domain Dataset for Relation Extraction** | 构建 **跨域六语言/领域** RE 基准，提供 **难例标注元数据**（解释、标记难度） | - 多标签跨域设置 <br>- 公开 **annotation meta‑data** 供后续鲁棒性研究 | 基准测试展示现有模型在跨域上仍有 **显著下降**，为多域适应提供新挑战 |
| 30 | **KPI‑EDGAR: A Novel Dataset and Accompanying Metric for Relation Extraction from Financial Documents** | 金融报告专用 **实体‑关系** 数据集，提出 **加权 F1** 以适应实体对模糊边界 | - 通过 **EDGAR** 系统构建 **KPIs ↔ 数值** 对齐 <br>- 四个基线模型作对照 | 为金融信息抽取提供首个公开基准，鼓励金融语义解析研究 |

**共性**：  
- **对稀缺标注的再利用**（PU 学习、对比学习、任务自适应阈值）是主流趋势。  
- **跨模态/跨语言**（SpeechRE、CrossRE、合同 CCE）逐步进入
