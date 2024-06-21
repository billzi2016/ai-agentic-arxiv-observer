# 2024-06-20 · cs.CL · Part 1/1

> 论文数：91 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑06‑20 cs.CL（计算语言学）每日研究动态报告  

**全文基于 91 篇当天 arXiv 论文的标题与摘要，严格遵守原文信息，未加入任何推测。**  

---

## Ⅰ 整体热点概览  

| 方向 | 关键子主题 | 代表性论文（编号） |
|------|------------|-------------------|
| **1. 生成式 AI 与教学、个性化** | 活动学习题目生成、个性化 AI 伴侣、用户画像驱动的写作 | 1、7、37 |
| **2. 论证、说服与价值取向** | 自由文本理性化、辩论/政治/品牌偏见、人格/国家人格影响 | 2、10、11、27、57 |
| **3. 性别、种族、社会偏见与对齐** | 性别偏差对齐数据、输入冲突幻觉、隐式偏见评估、政治多视角对齐 | 3、4、15、30、31、52 |
| **4. 安全、可控性与模型解释** | 安全神经元、模型合并安全、模型审计（安全对齐/黑盒攻击） | 26、66、18、61 |
| **5. 医疗/临床对话及诊断推理** | 医疗对话系统、诊断推理、医学知识图谱、传感器-语言模型、放射报告摘要 | 5、45、54、55 |
| **6. 多语言 / 跨语言推理** | 零-shot跨语言CoT、语言扩展、跨语言真相传递、语言特定 LLM 适配 | 6、22、36、50、81 |
| **7. 推理能力提升（CoT、元推理、系统2）** | 元推理基准、Chain‑of‑Thought 蒸馏、系统2 思考、时间推理、视觉‑语言推理 | 8、32、33、59、65、64 |
| **8. 检测与评估的新基准** | 元推理基准 MR‑Ben、科学事件抽取 EXCEEDS、数据泄漏检验 ITD、隐私泄漏与 unlearning、数据选择评估 | 9、20、24、68、71、73 |
| **9. 检索增强与规划** | 自动跨语言对齐规划 AutoCAP、问答规划（KG‑驱动、Iterative Retrieval）、RAG 增强、表‑文本多跳 QA | 6、38、39、84、82 |
| **10. 大模型效率与压缩** | 低功耗评估指标 xCOMET‑lite、模型合并与对齐、模型参数‑性能关系 | 63、66、19 |
| **11. 交互式/多模态代理** | 长文本图结构 GraphReader、视觉推理 Whiteboard‑of‑Thought、LVLM 主动交互 MACAROON | 62、65、25 |
| **12. 隐私、去除记忆** | 序列遗忘 POP、用户级 DP、隐私泄漏评估 | 21、44、21 |
| **13. 数据生成与标注方法** | Guideline‑Centered Annotation (GCAM)、自我想象数据用于对齐、自动生成低资源 QA | 23、25、49 |
| **14. 其他实用工具与理论** | 层次图分子‑语言对齐 HIGHT、词概率计算、模型长上下文失效分析 | 14、64、73 |

> **总体趋势**：  
> 1. **对齐与公平性**仍是核心议题，出现了专门的对齐数据集（GenderAlign）、多视角政治对齐以及对品牌/国家偏见的系统性评估。  
> 2. **推理能力**从传统 CoT 向 **元推理、系统2、时间推理** 扩展，出现了专门的元推理基准 MR‑Ben 与多任务时间推理模型 Timo。  
> 3. **跨语言/多语言**方法趋向 **自动语言选择与加权**（AutoCAP）以及 **语言‑特定 LLM 适配**（mHuBERT‑LoRA 等）。  
> 4. **安全/可解释**研究出现了 **安全神经元** 与 **模型合并安全** 两条新路径。  
> 5. **检索‑增强 + 规划**成为提升小模型复杂 QA 能力的主要手段，尤其是 **KG‑驱动规划** 与 **Iterative Retrieval**。  
> 6. **隐私与数据泄漏**（ITD、POP、DP‑User）正从事后评估转向训练阶段的主动防护。  

---  

## Ⅱ　代表性工作与核心贡献（按方向组织）

### 1️⃣ 生成式 AI 在教育与个性化  
| 编号 | 题目 | 贡献要点 |
|------|------|----------|
| **1** | **Generative AI for Enhancing Active Learning in Education** | 通过 **GPT‑4 充当老师、GPT‑3.5 充当学生** 的迭代式对话，生成符合 **主动学习** 原则的 Grade‑9 数学题目；实验表明 GPT‑4 能产生更精准、难度可调的题目，并显著提升 GPT‑3.5 处理更复杂问题的能力。 |
| **7** | **AutoPal: Autonomous Adaptation to Users for Personal AI Companionship** | 提出 **层级框架 AutoPal**，利用 **Persona‑Matching 数据集** 学习在交互中自动调节 AI 伴侣的性格，实现 **自适应、平滑的角色迁移**；实验验证了在情感支持场景下的有效性。 |
| **37** | **Step‑Back Profiling: Distilling User History for Personalized Scientific Writing** | 将 **用户历史（作者特征、偏好）** 摘要化为 **简短个人档案**，并在 **科学写作** 任务（PSW 数据集）中进行条件生成；在 LaMP 等 7 项个性化基准上提升 3.6 分，展示了 **用户历史蒸馏** 的可行性。 |

### 2️⃣ 论证、说服与价值取向  
| 编号 | 题目 | 关键成果 |
|------|------|----------|
| **2** | **Persuasiveness of Generated Free‑Text Rationales in Subjective Decisions** | 对 **9 种 LLM**（包括 Llama‑2‑70B‑chat）在 **配对论证排名** 任务中生成自由文本理由进行评估；发现开源模型在 **说服力** 上可超越 GPT 系列；通过 **提示或自我精炼** 可进一步提升说服度。 |
| **10** | **Exploring Changes in Nation Perception with Nationality‑Assigned Personas in LLMs** | 为 4 种 LLM 分配 **193 种国家人格**，量化模型对各国的评价偏差；发现西欧倾向被普遍偏好，且不同人格造成 **地区性偏好**；结果呼应 AI 人权宣言对公平性的要求。 |
| **11** | **“Global is Good, Local is Bad?”: Understanding Brand Bias in LLMs** | 构建 **品牌偏见数据集**（四类品牌），揭示 LLM 在 **全球品牌** 上的正向关联与在 **本土品牌** 上的负向关联；显示 **国家‑来源效应** 对品牌推荐的影响。 |
| **27** | **Aligning Large Language Models with Diverse Political Viewpoints** | 用 **瑞士国会候选人 10 万评论** 进行多视角对齐，使模型能够 **生成更准确的党派立场**，并提出 **多视角概要生成** 方法。 |
| **57** | **Translating Across Cultures: LLMs for Intralingual Cultural Adaptation** | 首次系统化 **文化适配任务**，构建评估框架并分析 LLM 在 **跨文化概念映射** 上的表现；指出自动适配虽有潜力但仍存在显著错误。 |

### 3️⃣ 性别、种族及隐式社会偏见  
| 编号 | 题目 | 主要贡献 |
|------|------|----------|
| **3** | **GenderAlign: An Alignment Dataset for Mitigating Gender Bias in Large Language Models** | 公开 **8k 对话对**（chosen / rejected），对 **性别偏见** 进行细粒度标注（4 类），实验证明在微调后可显著降低 LLM 的性别偏见。 |
| **4** | **Large Language Models are Skeptics: False Negative Problem of Input‑conflicting Hallucination** | 发现 LLM 在 **输入冲突** 的情况下倾向产生 **错误的否定**（“false negative”），并提出 **上下文/查询改写** 能有效缓解。 |
| **15** | **Evaluating Implicit Bias in Large Language Models by Attacking From a Psychometric Perspective** | 从 **心理测量学** 出发设计 **Disguise / Deception / Teaching** 三类攻击，构建 **双语 2.7k 与 12.7k 实例** 基准，证实 **开源模型**（如 Llama‑2‑70B‑chat）仍易受隐式偏见攻击。 |
| **30** | **On the Representational Capacity of Neural Language Models with Chain‑of‑Thought Reasoning** | 理论化 **CoT** 的表示能力，证明 **Transformer / RNN + CoT** 能等价于 **概率图灵机**，为后续对 **偏见/推理** 的形式化分析奠定基础。 |
| **52** | **Modeling Human Subjectivity in LLMs Using Explicit and Implicit Human Factors in Personas** | 通过 **显式（人口统计）** 与 **隐式（名字）** 人格提示，评估 LLM 在 **主观标注**（有毒性检测）与 **信念生成** 中对人类主观性的捕捉程度；发现 **显式人格** 效果有限，**隐式人格** 更难被模型捕捉。 |

### 4️⃣ 安全、可控与模型解释  
| 编号 | 题目 | 亮点 |
|------|------|------|
| **26** | **Towards Understanding Safety Alignment: A Mechanistic Perspective from Safety Neurons** | 使用 **激活对比** 与 **激活补丁** 定位约 **5 %** 的 **安全神经元**；仅通过 **对这些神经元的激活修正** 即可恢复 **>90 %** 的安全表现，且不损失有用功能，解释了 **对齐税**（安全与有用性冲突）。 |
| **66** | **Model Merging and Safety Alignment: One Bad Model Spoils the Bunch** | 通过 **合并多模型** 时注入 **合成安全/领域数据**，实现 **安全‑感知的模型合并**；实验显示可在保留领域专长的同时提升整体安全性。 |
| **18** | **Prompt Injection Attacks in Defended Systems** | 系统性评估 **黑盒 Prompt Injection** 对 **三层防御**（检测、过滤、恢复） 的有效性，并提出 **漏洞检测与防御** 方法。 |
| **61** | **Connecting the Dots: LLMs can Infer and Verbalize Latent Structure from Disparate Training Data** | 研究 **归纳式跨上下文推理 (OOCR)**，展示 LLM 能在 **缺失显式示例** 的情况下自行 **拼接散落信息**，但对小模型不可靠，提示 **安全审计** 必须考虑模型的“隐式知识”。 |

### 5️⃣ 医疗对话与诊断推理  
| 编号 | 题目 | 核心创新 |
|------|------|----------|
| **5** | **Reasoning Like a Doctor: Improving Medical Dialogue Systems via Diagnostic Reasoning Process Alignment** | 通过 **Abductive + Deductive 推理建模** 与 **思维过程对齐**（Emulation 框架）生成解释性回答；在两大医学对话数据集上提升了 **透明度** 与 **诊断准确率**。 |
| **45** | **medIKAL: Integrating Knowledge Graphs as Assistants of LLMs for Enhanced Clinical Diagnosis on EMRs** | 将 **知识图谱** 与 **LLM** 结合，使用 **加权实体重要性** 与 **残差网络式融合** 再加 **路径重排**，在中文 EMR 数据上显著提升诊断表现。 |
| **54** | **LLaSA: A Sensor‑Aware LLM for Natural Language Reasoning of Human Activity from IMU Data** | 提出 **SensorCap**（IMU‑caption）与 **OpenSQA**（因果问答）两大资源，训练 **7B/13B LLaSA** 能在 **原始 IMU 数据** 上进行解释性推理，超越 GPT‑3.5/4‑mini。 |
| **55** | **Improving Expert Radiology Report Summarization by Prompting Large Language Models with a Layperson Summary** | 采用 **先生成通俗摘要再生成专业摘要** 的两步 Prompt，显著提升 **MIMIC‑CXR / CheXpert** 等数据集上的 **召回、准确率**，尤其在 **跨域** 场景提升最高 5%。 |

### 6️⃣ 跨语言 / 多语言推理  
| 编号 | 题目 | 要点 |
|------|------|------|
| **6** | **AutoCAP: Towards Automatic Cross‑lingual Alignment Planning for Zero‑shot Chain‑of‑Thought** | 自动 **语言选择** 与 **权重分配** 两阶段 Prompt，使零-shot CoT 在多语言上取得 **SOTA**，克服手工语言配置的局限。 |
| **22** | **Seamless Language Expansion: Enhancing Multilingual Mastery in Self‑Supervised Models** | 在 **mHuBERT** 上加入 **LoRA 适配** 与 **数据组合/再聚类**，实现对 **普通话** 的高保真迁移（MOS ↑1.6，WER ↓61.7%），并保持原语言表现。 |
| **36** | **On the Evaluation Practices in Multilingual NLP: Can Machine Translation Offer an Alternative to Human Translations?** | 系统评估 **MT 替代人工翻译** 在 198 语言上的可行性，发现对 **低资源语言** 的评估易被高估。 |
| **50** | **Selected Languages are All You Need for Cross‑lingual Truthfulness Transfer** | 提出 **FaMSS**，通过 **语言选择 + 翻译指令微调** 在多语言真相任务上显著缩小 **语言差距**。 |
| **81** | **1+1>2: Can Large Language Models Serve as Cross‑Lingual Knowledge Aggregators?** | 基于 **低资源知识检测 → 语言选择 → 答案融合** 的框架，提升 LLM 在不同语言间的答案一致性，尤其在 **资源稀缺语言** 上表现突出。 |

### 7️⃣ 推理能力深化（CoT、系统2、时间/空间推理）  
| 编号 | 题目 | 贡献 |
|------|------|------|
| **8** | **MR‑Ben: A Meta‑Reasoning Benchmark for Evaluating System‑2 Thinking in LLMs** | **5,975** 题目，要求模型 **定位并分析** 自动生成的推理步骤错误，揭示多数模型（除 **o1 系列**）在 **元推理** 上仍落后。 |
| **32** | **Timo: Towards Better Temporal Reasoning for Language Models** | 通过 **38 项时间任务** 的系统评估与 **自我批评时间优化**，在 7B/13B 规模上实现 **+10% / +7.6%** 的平均准确率；设
