# 2026-03-31 · cs.CL · Part 1/1

> 论文数：54 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑31 cs.CL（计算语言学）当日研究动态报告**  

> 本报告基于当天公开的 54 篇论文标题与摘要编写，严格遵循原文信息，未进行任何推断或虚构。为帮助非专业读者快速把握核心贡献，文中对技术细节进行通俗解释，并在保持专有名词、模型/数据集名称原样（英文）不变的前提下，提供完整、信息密度高的概览与分析。  

---

## 一、热点方向概览  

| 序号 | 方向 | 涉及论文（标题） | 关键新颖点 |
|------|------|-------------------|-----------|
| 1 | **记忆‑增强与在线学习的自治代理** | APEX‑EM、MemFactory、Oblivion、Near‑Miss、MemRerank、MemRerank、MemFactory、Near‑Miss、MemRerank、Oblivion | ① **非参数经验记忆**（APEX‑EM）实现结构化程序级回放；② **统一化训练/推理框架**（MemFactory）提供插件化记忆管线；③ **衰减驱动的记忆控制**（Oblivion）模拟人类遗忘；④ **隐式政策失效检测**（Near‑Miss）捕捉“近失误”；⑤ **偏好记忆用于个性化排序**（MemRerank）展示记忆抽象化在电商中的价值。 |
| 2 | **低资源语言与多模态数据集建设** | SyriSign、SiPaKosa、Thiomi、FLEURS‑Kobani、ENEIDE、CADEL、Open Machine Translation for Esperanto、L‑ReLF、LLM Probe、ContextClaim、SNEAK、M‑MiniGPT4、The Thiomi Dataset、FLEURS‑Kobani、ContextClaim 等 | ① 新增 **阿拉伯手语**（SyriSign）与 **北库尔德语**（FLEURS‑Kobani）跨模态基准；② **佛教斯里兰卡‑巴利语**（SiPaKosa）大规模宗教文献语料；③ **非洲十语言**（Thiomi）配套音频、文本；④ **意大利历史文本**（ENEIDE）提供银标 NERL；⑤ **日语实体链接**（CADEL）填补日语 KB 评测空白；⑥ **多语言 VLLM**（M‑MiniGPT4）展示翻译数据驱动的跨语种视觉语言对齐。 |
| 3 | **LLM 安全、隐私与自我认知评估** | Do LLMs Know What Is Private Internally?、Do Language Models Know When They'll Refuse?、Is my model perplexed for the right reason?、CounselReflect、SNEAK、ContextClaim、Calibrated Confidence Expression for Radiology Report Generation、Privacy Sensitivity Distillation、Authorship Impersonation… | ① **概念层面隐私**（Privacy Sensitivity Distillation）将大型模型压缩为轻量评估器；② **拒绝行为前置预测**（Do Language Models Know When They'll Refuse?）证明自报告置信度可实现高精度过滤；③ **基于 token‑level perplexity 的解释框架**（Is my model perplexed…）提供可重复的语言学解释；④ **心理健康对话审计工具**（CounselReflect）实现多维度审计报告；⑤ **对抗性信息泄露评测**（SNEAK）首次量化 “信息共享‑保密” 权衡。 |
| 4 | **结构化推理、Chain‑of‑Thought 与任务‑导向提示** | LiteCoST、Hi‑CoT、Chain‑of‑Structured‑Thought (CoST)（LiteCoST 中），Hierarchical Chain‑of‑Thought Prompting（Hi‑CoT） | ① **结构化思考模板**（CoST）把思考过程映射为表格/图结构；② **层级 CoT**（Hi‑CoT）通过计划‑执行的层次化指令显著提升复杂推理效率与准确率。 |
| 5 | **面向特定任务的概念/语义对齐** | Learning Concepts, Not Tokens、Calibrated Confidence Expression for Radiology Report Generation、Learning Diagnostic Reasoning for Decision Support in Toxicology、Agenda‑based Narrative Extraction、Structural Feature Engineering for Generative Engine Optimization | ① **概念级自监督**（Learning Concepts, Not Tokens）让模型预测同义词集合，提升语义相似度；② **概念‑驱动的新闻叙事抽取**（Agenda‑based Narrative Extraction）把 LLM 用作筛选器，引导路径搜索；③ **结构特征工程**（GEO‑SFE）证明内容结构直接影响生成式搜索引擎的引用行为。 |
| 6 | **教育与社会技术** | Kwame 2.0、Baby Scale、Bringing Up a Bilingual BabyLM、Teaching Assistant in Africa、Human‑in‑the‑Loop 教学助理、Large‑Scale Coding Education、LLM Agents Predict Social Media Reactions | ① **双语教学助理**（Kwame 2.0）在人力‑AI 协同论坛中提供 15 个月实证；② **儿童规模语言模型**（Baby Scale）对比儿童语料与大模型学习路径；③ **多语言宝宝模型**（Bilingual BabyLM）展示兼容双语训练不会导致学习退化。 |
| 7 | **评价基准与工具** | L‑ReLF、LLM Probe、Rewrite the News、HumorRank、ContextClaim、SNEAK、Near‑Miss、MemRerank benchmark、LLM Essay Scoring、LLM Grading Calibration、LLM Agents Predict Social Media Reactions | ① **低资源词汇数据构建框架**（L‑ReLF）提供可复现的词典构建流水线；② **多语言安全/策略评估基准**（SNEAK、Near‑Miss、ContextClaim）填补评测空白；③ **幽默生成排行榜**（HumorRank）采用自适应瑞士赛制提供全局模型排序。 |

> **总体趋势**  
> 1. **记忆‑增强成为自治代理的核心**：从经验回放到忘却机制，再到偏好记忆的抽象化，研究者正逐步建立统一的记忆抽象层（MemFactory）以及针对特定场景的记忆控制策略（Oblivion、Near‑Miss）。  
> 2. **低资源语言生态快速扩张**：过去一年中，阿拉伯手语、北库尔德语、佛教斯里兰卡语、意大利历史语料等共计 9+ 个新数据集发布，且多数伴随 **开放代码/模型**，显著降低了资源不平等。  
> 3. **LLM 安全评估从“能否”转向“为何”**：除了传统的性能测评，研究聚焦于 **概念层面隐私**、**自我拒绝预测**、**token‑level perplexity 解释**，并提供工具箱（CounselReflect）实现可审计的安全对话。  
> 4. **结构化思考成为提升小模型推理的关键**：CoST 与 Hi‑CoT 表明，仅靠大模型的“黑箱”思考已难以满足算力/时延约束，结构化、层级化的推理模板可把 3‑7B 小模型的表现拉近 GPT‑4 级别。  
> 5. **教育与人机协作的真实部署案例激增**：Kwame 2.0、Baby Scale、Bilingual BabyLM 等项目展示了 LLM 在 **大规模在线教育**、**儿童语言学习**、**多语言教学** 中的可行性与局限。  

---

## 二、热点方向详细回顾  

### 1. 记忆‑增强与在线学习的自治代理  

| 论文 | 核心贡献 | 方法亮点 | 实验与效果 |
|------|----------|----------|-------------|
| **APEX‑EM** | 首个 **非参数** 在线学习框架，累积、检索、重用 **结构化程序‑情景经验**，完全不改动 LLM 权重。 | - **结构化经验表示**：记录计划步骤、产物、迭代错误分析、质量分数。 <br> - **PRGII 工作流**（Plan‑Retrieve‑Generate‑Iterate‑Ingest）配合多维任务验证器。 <br> - **双向记忆**：正向（成功经验）与负向（失败标注）并存，支持跨任务结构匹配。 | 在 **BigCodeBench**、**KGQAGen‑10k**、**Humanity's Last Exam** 三大基准上分别提升 29.4pp、48.3pp、22.8pp，且在 KGQAGen‑10k 超越了 oracle‑retrieval 上限（84.9% → 89.6%）。 |
| **MemFactory** | 提供 **统一、模块化** 的记忆管理框架（借鉴 LLaMA‑Factory），实现“记忆‑如‑乐高”组合式构建。 | - 抽象 **记忆生命周期** 为读取、写入两条路径，均为可插拔原子组件。 <br> - 内置 **GRPO**（Group Relative Policy Optimization）用于多维奖励的记忆策略学习。 <br> - 开箱即支持 **Memory‑R1、RMM、MemAgent** 等前沿范式。 | 在公开 MemAgent 任务上实现最高 **14.8%** 的相对性能提升，证明统一框架可显著降低研发门槛。 |
| **Oblivion** | 引入 **衰减驱动的记忆访问控制**，模拟人类忘却而非“一直可检索”。 | - **读路径**：依据当前不确定性与记忆缓冲容量决定是否查询； <br> - **写路径**：强化对答案贡献大的记忆，实现动态记忆强化。 | 在静态长序列交互和动态长时段任务上，显著降低检索延迟（≈30%）且保持或提升答案质量。 |
| **Near‑Miss** | 提出 **潜在政策失效检测**（latent policy failures）指标，捕捉“虽达标却未按规则检查”的近失误。 | - 基于 **ToolGuard** 将自然语言政策转为可执行 Guard 代码； <br> - 分析 **agent‑tool 调用** 轨迹是否充分受政策约束。 | 在 $\tau^{2}$‑verified Airlines 基准上，8‑17% 的轨迹出现近失误，提示仅关注最终状态的评估会遗漏重要安全缺陷。 |
| **MemRerank** | 为 **个性化商品重排序** 引入 **偏好记忆**，将长期购买历史压缩为查询‑无关向量。 | - 搭建 **1‑in‑5** 选拔任务评测框架，用于测量记忆质量与下游重排序效用。 <br> - 记忆提取器使用 **RL**，奖励直接来源于重排序表现。 | 与无记忆、原始历史、现成记忆基线相比，提升 **+10.61** 绝对点的 1‑in‑5 准确率，证实记忆抽象化在电商场景的实用价值。 |
| **MemRerank (benchmark)** | 为上述方法提供统一评估平台，配套数据集与指标。 | - 将用户历史压缩、检索、再排序串联为完整流水线。 | 同上。 |

**共性与差异**  
- **共性**：均围绕 **“不改模型权重”** 的记忆管理展开，强调 **结构化/可解释** 的经验表示以及 **强化学习**（GRPO、RL）用于记忆策略优化。  
- **差异**：APEX‑EM 侧重 **程序级回放**，适用于代码、查询等结构化任务；MemFactory 更偏 **平台化、模块化**，服务多种记忆范式；Oblivion 引入 **时间衰减** 机制，关注记忆访问的成本；Near‑Miss 聚焦 **政策合规** 的过程检测；MemRerank 则专注 **用户偏好** 的抽象与检索。  

**值得关注的趋势**  
- **统一记忆 API**（MemFactory）将可能成为未来 LLM‑Agent 开发生态的基础设施。  
- **过程级安全评估**（Near‑Miss）提醒社区：仅检测最终输出已不足以保证合规。  

---

### 2. 低资源语言与多模态语料库  

| 论文 | 语言/模态 | 数据规模 | 关键创新 |
|------|----------|----------|----------|
| **SyriSign** | 阿拉伯手语（SyArSL） | 1 500 视频 × 150 词条 | 首个 **阿拉伯手语** 文本‑视频平行语料；评估 **MotionCLIP、T2M‑GPT、SignCLIP** 三种生成/对齐模型。 |
| **SiPaKosa** | 僧伽罗语 + 巴利语（佛教文献） | 786 K 句子、9.25 M 词 | 通过 **Google Document AI OCR + 网页抓取** 生成高质量佛教语料；对 10 种预训练模型进行 **困惑度** 对比，显示专有模型优势 3‑6 倍。 |
| **Thiomi Dataset** | 十种非洲低资源语言（音频 + 文本） | 601 k 文本、385 k 音频 | 通过社区平台收集，提供 **ASR、MT、TTS** 基线；在 Swahili 上实现 **3.24% WER**（突破 8.3% 记录）。 |
| **FLEURS‑Kobani** | 北库尔德语 (KMR) 语音 | 5 162 句子、18 h 24 min | 为 **FLEURS** 扩展北库尔德语，实现 **ASR WER 28.11%**、**S2TT BLEU 8.68**；首个公开的北库尔德语基准。 |
| **ENEIDE** | 历史意大利文（NER + 链接） | 2 111 文档、8 000+ 实体 | 银标 **NERL** 数据集，覆盖 **人物、地点、组织、文学作品**，并提供 **Wikidata** 链接；跨时代（1798‑1978）为时序实体消歧提供资源。 |
| **CADEL** | 日语实体链接（行政网页） | 未公开具体规模 | 通过 **实体标注政策** 构建的日语 EL 语料，标注一致性高，包含大量 **日本特定实体**，为日语 EL 提供首批基准。 |
| **Open Machine Translation for Esperanto** | Esperanto ↔ 多语言 MT | 多语言对齐（6 方向） | 首次系统评估 **开源 MT**（规则、Encoder‑Decoder、LLM）在 **Esperanto** 上的表现，确认 **NLLB** 为最佳基线并开放模型。 |
| **M‑MiniGPT4** | 多语言视觉‑语言模型（11 语言） | 翻译 + 本地多语料 | 采用 **混合原生+翻译数据** + **并行文本对齐的多语言对齐阶段**，在 **MMMU** 上实现 **36%** 准确率，领先同重量级模型。 |
| **L‑ReLF** | 低资源词汇（摩洛哥达里语） | 通过 OCR + 手工后处理 | 提供 **Wikidata Lexemes** 兼容的结构化词表，展示 **OCR 偏向现代标准阿拉伯语** 的问题并给出纠正方案。 |
| **LLM Probe** | 低资源语言评估框架（示例：塞姆语） | 手工标注词典 + 形态标注 | 四大语言能力维度（词汇、POS、形态、翻
