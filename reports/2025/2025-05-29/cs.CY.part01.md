# 2025-05-29 · cs.CY · Part 1/1

> 论文数：13 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑05‑29 cs.CY 研究动态报告**  
（共 13 �篇论文，全部来源于 arXiv cs.CY）  

---

## 一、当日热点概览

| 热点方向 | 涉及篇目 | 关键问题 |
|----------|----------|----------|
| **AI 在内容治理与安全中的双刃剑** | 1️⃣ REDDIX‑NET、4️⃣ Generative AI for Cybercrime、10️⃣ SafeCOMM | ① 如何利用大语言模型（LLM）识别并阻断线上性服务等非法行为；② 大模型在被细化（fine‑tune）或公开使用后，是否会放大网络攻击、诈骗与有害回复的风险；③ 对策包括安全基准、红队评估与安全对齐技术。 |
| **LLM 在特定业务/专业领域的落地** | 2️⃣ Travel Satisfaction、3️⃣ Formative Assessment、6️⃣ Telehealth Accessibility、7️⃣ Hierarchical Bayesian Knowledge Tracing、9️⃣ Privacy‑Preserving Clinical LLM、13️⃣ TV Viewership Forecasting | 从旅游满意度、教学评估、远程医疗、工程教育到医学影像报告、娱乐节目收视，展示了 LLM “少样本+零样本”即能提供可用预测或自动化分析的趋势。 |
| **LLM 的伦理、社会感知与职业变迁** | 5️⃣ Problem‑Seeking、8️⃣ Prompt Engineer Job Market、12️⃣ Scholar Recommendation | 探讨公众对 AI 的焦虑与期待、出现的新职业（Prompt Engineer）的硬/软技能画像，以及 LLM 在学术推荐系统中的偏见与公平性。 |
| **模型评估、基准与对齐技术创新** | 1️⃣ REDDIX‑NET、4️⃣ Cybercrime Impact、9️⃣ Open‑Source Clinical LLM、10️⃣ TeleHarm、11️⃣ Prompt Engineering for Medical Confidence、12️⃣ Scholar Recommendation | 新数据集（REDDIX‑NET、TeleHarm）、安全基准、可信度校准、错误分析等，为后续模型研发提供统一评价框架。 |
| **安全/隐私兼顾的开源大模型** | 9️⃣ Open‑Source LLM for CMR、10️⃣ SafeCOMM、12️⃣ Scholar Recommendation | 通过本地部署、隐私保护、模型再对齐（SafeInstruct / SafeLoRA / SafeMERGE）展示了在医疗、通信、学术等高敏感场景下的可行路径。 |

> **科普提示**：  
> 大语言模型（LLM）是“会说话的神经网络”，它们可以理解并生成自然语言。由于训练数据规模巨大，LLM 在很多任务上已经可以媲美或超过专门设计的模型，但这种“一站式”能力也带来了 **误用风险、偏见放大、隐私泄露** 等新挑战。当前社区的主流做法是：① **构建专用数据集与基准** 以严格测评；② **少样本/提示工程** 降低对大量标注数据的依赖；③ **安全对齐**（Safety‑Alignment）和 **隐私保护**（Privacy‑Preserving）技术确保模型在真实业务中的可控性。

---

## 二、代表性工作深度梳理

### 1. 内容治理与网络安全（1、4、10）

| 论文 | 核心贡献 | 方法/数据 | 关键发现 |
|------|----------|-----------|----------|
| **1️⃣ REDDIX‑NET** | 首个专门用于 **在线性服务（线上卖淫）** 监管的多分类数据集与基准。 | - 通过 Reddit 大规模爬虫得到数千条 NSFW 帖子<br>- 将用户划分为 6 种行为类别（如“寻求服务”“提供服务”等）<br>- 使用 **GPT‑4、LlaMA‑3‑3‑70B‑Instruct、Gemini 1.5 Flash** 等 6 大 LLM<br>- 评估指标包括宏观 F1、精准率、召回率等高级量化指标 | GPT‑4 与 Gemini 1.5 Flash 在分类准确率上领先，能够捕获细粒度行为差异；情感与评论分析进一步揭示了高峰活跃时段和不同类别的交互风格，为平台提供 **可扩展的自动化监管框架**。 |
| **4️⃣ Unintentional Consequences: Generative AI Use for Cybercrime** | 从社会技术视角阐释生成式 AI 如何 **放大网络犯罪**。 | - 依据 **Affordance Theory** 与 **Technological Amplification** 构建理论模型<br>- 两大实证数据：AbuseIPDB（464 M 条恶意 IP 报告）和 Chainabuse（281 k 条加密诈骗报告）<br>- 采用 **Interrupted Time‑Series** 分析，以 2022‑11‑30（ChatGPT 公开）为冲击点 | 冲击后每周恶意 IP 报告增加约 **1.12 M 条**，加密诈骗每周增加 **722 条**，且增长趋势持续。证明生成式 AI **降低攻击门槛、提升攻击效率**。 |
| **10️⃣ SafeCOMM** | 揭示 **电信领域微调 LLM** 会导致 **安全对齐退化**，并提供三种安全恢复方案。 | - 在三个电信数据集上进行轻度微调<br>- 提出 **TeleHarm**：首个电信专属红队基准（结合 DirectHarm 与 HexPhi）<br>- 对公开 **TeleLLM**（连续预训练电信语料）进行安全评估<br>- 实验对比 **SafeInstruct、SafeLoRA、SafeMERGE** 三种对齐防御 | 即使是轻量微调，也显著提升模型对有害查询的回答率；所有三种防御均能在 **不损失电信任务性能** 的前提下 **恢复安全对齐**，提出了 **SafeCOMM**（安全通信）模型框架。 |

> **趋势解读**：  
> - **监管需求上升**：从专项数据集（REDDIX‑NET）到行业红队基准（TeleHarm），学术界正快速提供可操作的测评工具。  
> - **安全对齐已成必需**：微调虽能提升业务表现，却会“偷走”原有的安全约束，需要 **后置安全指令调优**（SafeInstruct 等）或 **低秩适配**（LoRA）等技术补救。

---

### 2. LLM 在垂直业务场景的落地（2、3、6、7、9、13）

| 论文 | 场景 & 任务 | 方法创新 | 实验/数据规模 | 主要成果 |
|------|------------|----------|----------------|----------|
| **2️⃣ Applying LLMs to Travel Satisfaction Analysis** | 使用 LLM 预测 **旅行满意度**（上海居民调查） | - 零样本 vs. **Few‑Shot** 学习（仅数十条示例）<br>- 对比传统统计/机器学习方法 | - 调查数据量 **相对较小**（样本不足以满足传统模型假设） | Few‑Shot LLM 在校准后 **显著超越基线模型**，揭示了 **知识迁移与数据特征差异** 导致的行为错位。 |
| **3️⃣ A Practical Guide for Supporting Formative Assessment and Feedback Using Generative AI** | 综述 **生成式 AI 在形成性评估**（课堂即时反馈）中的应用 | - 从 **“了解学习者现状”“预测学习路径”“提供前进建议”** 三维框架剖析 LLM 角色<br>- 提出 **成本免费 LLM（如 ChatGPT）** 的教学使用指引 | 无实验，仅文献评估与案例分析 | 明确 LLM 在 **任务层、过程层、自我调节层** 反馈的局限，呼吁 **评估指标** 与 **AI‑aware 教学设计** 的同步发展。 |
| **6️⃣ Bridging the Gap: Enhancing Digital Accessibility for Medicaid Populations in Telehealth Adoption** | 探索 ** Medicaid 群体** 使用远程医疗的数字障碍 | - 提出 **包容性设计** 与 **AI 辅助工具**（如语音转文字、自动翻译）<br>- 强调 **政策‑技术协同** | 无实验，仅概念框架与案例建议 | 为 **低收入、农村或行动不便** 群体提供 **技术与制度双管齐下** 的可行路径，推动公平可及的 Telehealth。 |
| **7️⃣ Hierarchical Bayesian Knowledge Tracing in Undergraduate Engineering Education** | 统计建模 **工程教育中的学生知识掌握** | - **层次化贝叶斯模型** 捕捉技能难度 + 学生能力的多层次结构<br>- 大规模响应数据（Statics 课程） | - 统计样本规模 **上万条** 响应记录 | 能直观输出 **技能难度图、学生子群体**，在保持 **可解释性** 的同时提供 **高预测精度**，对教学干预具有直接指导价值。 |
| **9️⃣ Comparative analysis of privacy‑preserving open‑source LLMs regarding extraction of diagnostic information from clinical CMR imaging reports** | 本地部署 **开源 LLM** 完成 **心血管磁共振（CMR）报告** 的诊断信息抽取 | - 评估 9 种开源模型（Gemma‑2、Qwen‑2.5‑32B、Deepseek‑R1 等）<br>- 使用 **准确率、召回率、F1、混淆矩阵** 等标准指标 | - 109 份真实临床报告 | **Gemma2** 获得最高 **F1 = 0.98**，整体表现均超 **资深心脏科医师（F1 = 0.94）**，证明 **本地、隐私安全** 的 LLM 已具备临床实用性。 |
| **13️⃣ Optimizing Storytelling, Improving Audience Retention, and Reducing Waste in the Entertainment Industry** | 通过 **NLP** 分析剧集对白，提升 **电视节目收视预测** | - 抽取 **情感基调、认知复杂度、叙事结构** 向量<br>- 融合 **SARIMAX、滚动 XGBoost、特征选择** 模型<br>- 设计 **情节相似度**（欧氏距离）评分 | - 25 000+ 集剧本对话文本 + 传统收视数据 | 与仅使用历史收视比对，加入 NLP 特征后在部分剧集上 **显著提升预测准确度**，并提供 **创意评估指标** 给编剧与营销。 |

> **趋势解读**：  
> - **少样本/零样本能力** 成为商业化关键：只需几条示例（Travel Satisfaction）或完整的 **Prompt**（医学、教育）即可得到可用的模型输出。  
> - **隐私本地化部署** 正在突破瓶颈：在医疗（CMR 报告）与电信安全（SafeCOMM）等高敏感场景，开源模型已经能够 **匹配或超越专家水平**，而无需将数据上云。  
> - **跨学科数据融合**（如 NLP 与收视时间序列）显示出 **传统业务预测** 与 **语言理解** 的协同增益，预示娱乐、营销等行业将进一步拥抱大模型分析。

---

### 3. 职业、技能与社会感知（5、8、11、12）

| 论文 | 研究对象 | 主要结论 |
|------|----------|----------|
| **5️⃣ Exploring Societal Concerns and Perceptions of AI** | 157 条 YouTube 视频的元数据 | - 提出 **Problem‑Seeking vs. Problem‑Solving** 双层认知框架，认为人类的 **目标设定**（Problem‑Seeking）是 AI 目前缺失的核心能力。<br>- 公众讨论集中在 **隐私、就业替代、错误信息、乐观情绪、伦理担忧** 五大主题。<br>- 呼吁提升 **情感与数字素养**，将 AI 视为 **增幅器** 而非替代者。 |
| **8️⃣ Prompt Engineer: Analyzing Hard and Soft Skill Requirements in the AI Job Market** | LinkedIn 上 20 662 条招聘信息（其中 72 条 Prompt Engineer） | - Prompt Engineer 在招聘市场 **极为稀缺 (<0.5%)**，但其技能画像独特：AI 基础（22.8%）+ Prompt 设计（18.7%）+ 沟通（21.9%）+ 创造性问题解决（15.8%）。<br>- 与 Data Scientist、ML Engineer 的技能需求显著不同，提示教育与培训体系需针对性调整。 |
| **11️⃣ Evaluating Prompt Engineering Techniques for Accuracy and Confidence Elicitation in Medical LLMs** | 波斯语医学板考试题库（多专科） | - **Chain‑of‑Thought** 提高准确率，却导致 **过度自信**（AUC‑ROC 较高、Brier Score 较差）。<br>- **情感化 Prompt** 更显著放大信心分数，风险加大。<br>- 小模型（Llama‑3.1‑8B）整体水平不足；即使是 GPT‑4o 等商业模型，也未能实现 **置信度校准**。 |
| **12️⃣ Whose Name Comes Up? Auditing LLM‑Based Scholar Recommendations** | 6 种开源 LLM（Llama‑3‑8B/70B、Gemma2‑9B、Mixtral‑8×7B、等） | - 在物理学家推荐任务上表现 **不稳定**，尤其在 **学科、年代、资历** 维度上误差大，偏向 **资深、白人、欧美** 学者。<br>- Mixtral‑8×7B 稳定性最佳，Llama‑3.1‑70B 波动最大。<br>- 发现 **重复、格式错误、性别/种族偏见**，呼吁在学术搜索与推荐系统中加入 **公平性约束**。 |

> **趋势解读**：  
> - **Prompt Engineer** 已经从概念走向招聘，但规模仍小，**硬技能**（模型原理）与 **软技能**（沟通、创意）同等重要。  
> - 在 **高危领域**（医学、学术推荐）Prompt 设计不仅影响答案准确度，还决定 **置信度校准** 与 **公平性**，提示未来需要 **系统化 Prompt 评估框架**。  
> - 社会对 AI 的 **期待与焦虑并存**，尤其围绕 **人类目标设定**（Problem‑Seeking）与 **AI 的目标盲区**，为政策制定、公共教育提供了方向。

---

## 三、技术创新亮点（新颖方法与数据集）

| 创新点 | 论文 | 说明 |
|--------|------|------|
| **REDDIX‑NET 数据集 & 六类行为标注** | 1️⃣ | 首个针对 **在线性服务** 的细粒度分类语料，提供了从 **“寻求服务”** 到 **“宣传”** 的全谱标签。 |
| **Interrupted Time‑Series 评估模型** | 4
