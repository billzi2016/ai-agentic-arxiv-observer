# 2023-10-24 · cs.CL · Part 1/1

> 论文数：97 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑10‑24 cs.CL（计算语言学）日度研究动态报告**  
*共收录 97 篇论文（标题 + 摘要），以下报告在严格遵循原文摘要的前提下，对核心贡献、方法亮点、实验场景与数据资源进行系统梳理。为便于非专业读者理解，报告配以简要科普说明，同时保留所有专有名词、模型/数据集名称（原文不译）。*  

---

## Ⅰ. 当日热点研究方向概览  

| 方向 | 论文数量（≈） | 关键技术/概念 | 代表性数据/基准 |
|------|--------------|----------------|-----------------|
| **长时对话与对话理解** | 7 | 时间感知、Theory of Mind、情境推理、价值/情感判别 | GapChat、FANToM、δ‑Rules‑of‑Thumb、NoteChat、Process‑of‑Elimination (POE) |
| **主题/语义建模 & 文本结构分析** | 5 | 短文本扩展、话题度量、信息瓶颈、对比学习 | BERTopic、Short‑Text‑Topic‑Model、CONTRASTE、Indicator Tasks |
| **伦理、价值与社会偏见** | 6 | 可撤销伦理上下文、社会身份偏见、价值剖析、L​LM 安全 | δ‑Rules‑of‑Thumb、Self‑Guard、Generative Bias Survey、Value‑Disagreement, Moral Reasoning |
| **知识图谱与多跳推理** | 4 | 树搜索、关系频率‑逆实体频率、时间知识图、数值推理 | NuTrea、MarkQA、Re‑Temp、KR‑KGQA |
| **模型压缩、效率与部署** | 9 | Off‑site‑Tuning、记忆筛选、压缩插件、检索‑增强、结构化剪枝 | CRaSh、TRAMS、TCRA‑LLM、Variator、LoRAShear、Mixture‑of‑Tokens、Retrieval‑based Knowledge Transfer |
| **多语言/低资源语言资源** | 6 | 语言特异性 FFN、跨语言矩阵分解、低资源 LID、Nko MT | Joint Matrix Factorization, Unveiling Multilinguality, GlotLID, Nko MT tools |
| **新型评测基准 & 数据集** | 10+ | 交互式 ToM、法律相似案例、材料科学信息抽取、社交情绪、章节‑级评估 | FANToM、K‑HATERS、MUSER、MuLMS、De‑RoT, BLESS, DeSIQ, etc. |
| **合成数据、模拟与仿真** | 5 | 扩散‑生成扫描路径、合成专利简化、对话模拟、合成消极文本 | ScanDL、Synthetic Patent Simplification、NoteChat、Synthetic Scanpaths |
| **LLM 安全与检测** | 5 | 伪造检测、情感特征、对抗‑jailbreak、知识编辑、Prompt‑安全 | F3, Survey on LLM‑Generated Content, Self‑Guard, Emotion‑aware Detector, Knowledge Editing Survey |
| **其他应用驱动** | 10+ | 职业路径预测、产品描述生成、医学摘要、ASR 长时上下文、医学常识图谱增强 | CareerBERT, LLAMA‑2‑7B e‑commerce, Biomedical Summarisation, TRAMS, Accent‑specific codebooks |

> **科普提示**：  
> - **Long‑term dialogue**（长时对话）指在天、周、月甚至多年间断后重启的交互，需要模型对“时间间隔”有感知，才能在话题选择与信息补全上更自然。  
> - **Theory of Mind (ToM)** 是指模型推断对话伙伴的心理状态、意图等；传统评测多是阅读短篇叙事，FANToM 将其搬到信息不对称的问答交互中，更具挑战性。  
> - **Off‑site‑Tuning (OFT)** 与 **Retrieval‑augmented LLM** 等方法，是在保证隐私或算力受限的场景下，将大模型的知识“迁移”给小模型的技术路线。  

---

## Ⅱ. 代表性工作细分 & 关键贡献  

### 1️⃣ 长时对话与对话理解  

| 论文 | 任务/场景 | 创新点 | 实验/评估 |
|------|-----------|--------|-----------|
| **Mind the Gap Between Conversations for Improved Long‑Term Dialogue Generation** | 多轮跨时对话（GapChat 数据集） | 首次显式建模“对话间隙时间”，对时间表示（离散/连续）和事件进度进行系统比较 | 人类评估显示时间感知模型在话题相关性与信息获取两项指标上优于基线 |
| **FANToM: A Benchmark for Stress‑testing Machine Theory of Mind in Interactions** | 信息不对称的 QA 对话 | 建立交互式 ToM 基准，设计多种必须进行同一推理的问答题，验证模型是否产生“幻觉式 ToM” | 主流 LLM（包括 ChatGPT、GPT‑4）在该基准上显著逊色于人类，甚至加入 chain‑of‑thought 仍表现不佳 |
| **What Makes it Ok to Set a Fire? … Defeasible Moral Reasoning** | 可撤销伦理情境生成（δ‑Rules‑of‑Thumb） | 采用 **Iterative Self‑Distillation** + **Critic‑filter** + **Self‑Imitation** 生成 1.2M 条带有上下文与理由的道德情景；比人类标注的有效性、可多样性均提升 | 基于 GPT‑3.5‑seed 的生成质量 85.9‑99.8% 被人工评审认可 |
| **Interpreting Answers to Yes‑No Questions in User‑Generated Content** | Twitter Yes/No 问答语义解读 | 构建 4,442 条问答对，分析语言特征并展示现有 LLM（包括微调后）在该任务上仍显不足 | 人类标注与模型输出的差距显著 |
| **Can You Follow Me? Testing Situational Understanding in ChatGPT** | 状态追踪（SU） | 通过合成环境动态追踪模型对 “环境状态” 的记忆能力，发现 ChatGPT 缺乏持久的状态记忆，易受幻觉更新干扰 | 对比多轮查询后状态保持率，提出改进方向 |
| **Process of Elimination for Multiple Choice Reasoning (POE)** | 多选题推理 | 两步评分：先筛除错误选项，再对剩余选项作预测；在 8 项零样本推理任务上提升显著，尤其在逻辑推理上效果突出 | 对比直接评分、CoT，显示约 5–10% 绝对提升 |
| **Self‑Guard: Empower the LLM to Safeguard Itself** | LLM jailbreak 防御 | 两阶段：①提升模型对有害内容的自评能力；②让模型在生成时主动检测自身输出；在多种 jailbreak 攻击下保持稳健，且不牺牲原始任务性能 | 对比安全微调与外部过滤器，展现更低的误报/漏报率 |

**共性**：所有工作均围绕 **“对话/交互中信息的动态建模”** （时间、情境、价值、状态）展开；采用 **数据增强 + 迭代自蒸馏 / 过滤** 或 **二阶段推理** 的方式提升模型对细粒度信息的感知与控制。

**差异**：  
- GapChat 侧重 **时间感知**；  
- FANToM 着眼 **交互式 ToM**；  
- δ‑Rules‑of‑Thumb 主攻 **伦理情境可撤销**；  
- POE/Process‑of‑Elimination 为 **推理策略层面的改进**；  
- Self‑Guard 与安全关联，强调 **模型自省**。

### 2️⃣ 短文本/主题建模与语义信息抽取  

| 论文 | 方法 | 关键点 |
|------|------|--------|
| **Let the Pretrained Language Models “Imagine” for Short Texts Topic Modeling** | 使用 PLM 生成长文本扩展 → 再做主题建模 + 噪声抑制 | 解决短文本共现稀疏，显著提升 Coherence 与主题质量 |
| **Beyond Sentiment: Leveraging Topic Metrics for Political Stance Classification** | 将 **BERTopic** 提取的主题转化为 **dummy 变量**（topic metrics） | 在 3 套政治语料上对比 LDA/NMF，话题一致性提升 17–54%， stance 分类提升最高 18.95% |
| **CONTRASTE: Supervised Contrastive Pre‑training With Aspect‑based Prompts For Aspect Sentiment Triplet Extraction** | 基于 **Aspect‑based Prompt + Contrastive Learning** 生成 “aspect‑aware sentiment representation” | 同时提升 ASTE、ACOS、TASD、AESC 四项任务，达新 SOTA |
| **Expression Syntax Information Bottleneck for Math Word Problems (ESIB)** | 采用 **Variational Info‑Bottleneck** 只保留表达式语法信息 | 在两大 MWP 基准上取得 SOTA，且生成的解答更具多样性 |
| **Is Prompt All You Need? Indicator Tasks vs Probing** | 引入 **Indicator Tasks**（非训练的查询） | 在性别去偏与形态学信息消除实验中，比传统 probe 更准确反映嵌入空间的属性 |

**趋势**：从 **“只提取潜在主题”** 向 **“利用 PLM 生成扩展、对抗噪声、使用对比学习强化语义表示”** 转变。尤其是 **BERTopic、Prompt‑based 对比学习** 成为提升任务（情感/立场/抽取）的新范式。

### 3️⃣ 伦理、价值与社会偏见  

| 论文 | 研究焦点 | 方法/数据 |
|------|----------|-----------|
| **Defeasible Moral Reasoning (δ‑RoT)** | 通过上下文与理由来调节行为的道德可撤销性 | 迭代自蒸馏 + Critic 过滤 + Self‑Imitation，产生 1.2M 条高质量数据 |
| **Generative Language Models Exhibit Social Identity Biases** | 检测 **ingroup‑positive / outgroup‑negative** 偏见 | 在 56 大 LLM 上做填空实验，发现偏见普遍且可通过数据筛选、指令微调缓解 |
| **Do Differences in Values Influence Disagreements in Online Discussions?** | 将 **个人价值** 估计用于预测在线争论 | 使用大型价值预测模型生成价值画像，价值差异与争论标签显著相关 |
| **Self‑Guard** | 防止 LLM 被 jailbreak 攻击 | 两阶段自评 + 自检，实现安全性提升且不损失生成质量 |
| **Fighting Fire with Fire (F3)** | 利用 LLM 生成与检测误导信息 | 通过 **GPT‑3.5‑turbo** 生成伪造语料，再用 zero‑shot 语义推理进行辨别，准确率 68‑72% |
| **Survey on Detection of LLM‑Generated Content** | 完整综述检测技术、基准与挑战 | 首篇系统性 LLM 生成内容检测综述，提供公开基准列表 |

**共性**：强调 **“可解释、可撤销、可控”** 的伦理设计；采用 **大规模合成数据 + 人类评审** 来构建高质量评测；并对 **社会偏见** 进行量化测评。

### 4️⃣ 知识图谱、复杂推理与数值推理  

| 论文 | 任务 | 关键技术 |
|------|------|----------|
| **NuTrea: Neural Tree Search for Context‑guided Multi‑hop KGQA** | 多跳 KGQA | **Tree‑search GNN** + **RF‑IEF** 节点嵌入（考虑全图频率） |
| **MarkQA** | **NR‑KBQA**（数值 + 多跳） | 设计 **PyQL** 逻辑程序，自动构建 150K 规模的数值推理问答 |
| **Re‑Temp** | **Temporal KG Completion (extrapolation)** | **Relation‑aware temporal embeddings** + **skip‑flow** 机制防信息泄漏 |
| **TCRA‑LLM** | 检索‑增强 LLM 推理成本削减 | **Summarization‑compression** (T5) 与 **Semantic‑compression** 两阶段压缩，降低 65% token 量，精度略升 |

**共性**：面对 **“长链推理、数值推理、时间演化”** 的挑战，普遍采用 **结构化搜索/树搜索** 或 **显式关系/时间建模** 来提升路径可解释性和鲁棒性。

### 5️⃣ 模型压缩、效率与部署  

| 论文 | 方法 | 亮点 |
|------|------|------|
| **CRaSh (Clustering‑Removing‑Sharing)** | Offsite‑Tuning 训练‑免费 **层级聚类** → 移除冗余层 → 分享关键层 | 在数十亿参数模型上显著提升 OFT 性能，说明 LLM 具 **模块化** 结构 |
| **TRAMS** | **Training‑free Memory Selection**：基于简单注意力得分筛选记忆 | 在 WikiText‑103 / enwik8 上无需额外训练即可提升长程依赖 |
| **Variator** | **Plug‑and‑Play Compression Plugins** （序列压缩） | 只增加 0.9% 参数，节省 53% 计算，保持 <2% 性能下降 |
| **LoRAShear** | **结构化 LoRA 剪枝 + 动态微调** | 只用单 GPU 2 天将 LLM 参数削减 20%，性能衰减 1% |
| **Mixture of Tokens (MoT)** | 连续 MoE，通过 **跨样本 token 聚合** 实现参数扩展 | 训练速度提升 3×，性能匹配最先进稀疏 MoE |
| **Retrieval‑based Knowledge Transfer (RetriKT)** | 小模型检索 LLM 知识库 + **软提示 + PPO** | 1% 参数模型在 SuperGLUE/GLUE 上显著提升 |
