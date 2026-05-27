# 2026-05-26 · cs.CL · Part 1/1

> 论文数：109 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑26 cs.CL（计算语言学）每日研究动态报告**  
*共 109 篇论文（第 1/1 部分）*  

---

## 1. 本篇报告的组织方式
| 区块 | 涵盖的主题（按论文编号） |
|------|--------------------------|
| **A. 公平性、偏见与安全** | 1‑7、13‑15、21‑26、31‑33、44‑46、55‑58、80‑86、90‑93、95‑98、104‑107 |
| **B. 教育与学习支撑** | 2‑3、65‑66、70‑71、73‑75、82‑84、94‑99、103‑106 |
| **C. 编程、硬件与硬件‑语言接口** | 10、12、18、24、30、34、36‑38、40‑42、47‑50、52‑57、61‑64、69‑71、78‑80、88‑90、92‑95、98‑102、108 |
| **D. 检索‑增强生成（RAG）与知识库** | 8、11、13、21、23、27、31、39、41、45、48、51、56、60‑63、66‑68、70‑74、81、85‑89、91‑97、99‑101、109 |
| **E. 多语言、低资源与跨语言迁移** | 13、22、36、44、46、59、67、68、76‑79、95‑97、106‑108 |
| **F. 语义与结构探针、语言模型内部机制** | 4、14、15、24‑27、30‑33、37、41、57、58、62、68‑71、76‑79、82‑84、87‑89、94‑105、108‑110 |
| **G. 评测基准、度量与元评估** | 15、24、30、31、33、38‑41、45‑49、55、59‑61、71‑77、83‑89、94‑101、105‑109、111‑115 |
| **H. 资源构建（数据、语料、工具）** | 35、36、44、46、59、67、68、70、76‑79、85‑87、92‑95、106‑108、112‑115 |

> **注**：为保证报告的完整性，下面对每篇论文都给出 **核心贡献、方法要点、实验任务/场景、主要数据或应用方向** 的简要描述。对同一研究方向的论文先概括共性，再逐篇点出差异与亮点。

---

## 2. A. 公平性、偏见与安全

| 编号 | 题目 | 核心贡献 & 方法 | 任务/实验对象 |
|------|------|----------------|----------------|
| **1** | *Annotator Positionality as Signal: Psychometric Weighting for Anti‑Autistic Ableism Detection* | 提出 **心理度量加权的偏见感知框架**，基于标注者的自我定位生成社区‑近似真值；证明传统多数投票会显著低估自闭症社区的立场。 | 对 LLM 输出进行**反自闭症歧视**检测；使用大规模自闭症社区标注数据。 |
| **4** | *Probing Minimalist Phase Structure in LLMs* | 通过 **wh‑movement** 刺激，展示 UD‑层次探针无法捕获的 **相位边界** 与 **相位内部凝聚** 信息；使用 **激活修补** 验证因果作用。 | 13 种 LLM（4 家族）在结构探针实验上。 |
| **5** | *Vectors Are Not Neutral: Sensitive‑Information Inference from Exported LLM Representations in Summarization* | 揭示 **导出向量**（最后 token hidden state、平均池化向量）在临床摘要任务中可泄露患者种族；提出 **SurfaceLoRA** 只对目标向量做梯度反转。 | 临床出院摘要（MIMIC‑III）隐私审计。 |
| **6** | *Model Unlearning Objectives Vary for Distinct Language Functions* | 将 **危险知识** 与 **毒性** 两类不良属性分别设定 **余弦‑元学习 RMU** 与 **层‑专属探针方向** 的去学习目标；在 4 种 7‑8B 开源模型上验证。 | 去学习 **危险知识** 与 **毒性** 两类属性。 |
| **7** | *Towards Error‑Free EHRs: Reasoning‑Intensive Consistency Verification Between Clinical Notes and Structured Tables* | 构建 **EHR‑ReasonCon** 基准（8 048 条实体），并提出 **EHR‑Inspector**（分段‑实体‑时间抽取 + 表‑探索工具）实现推理密集的笔记‑表一致性验证。 | MIMIC‑III 结构化 EHR，医学专家评估。 |
| **13** | *Hubness, Not Anisotropy, Drives Cross‑Lingual Retrieval Asymmetry in Multilingual Embedding Models* | 系统实验表明 **中心点（hub）** 是跨语言检索不对称的根因，提出 **CSLS** 纠正方案，显著提升互检互邻召回率。 | 5 种生产级多语言编码器（Gemini 等）+ 6 518 对成语/谚语平行句。 |
| **14** | *LATTE: Forecasting Peer Anchored Preference Trajectories for Personalized LLM Generation* | 通过 **同行锚定差异化状态**（去除共享 item 基线）并使用轻量 **序列预测器** 预测用户偏好轨迹，再用 **状态‑到‑Token Bridge** 注入单个软 token。 | Amazon Reviews 2023、MemoryCD，提升 ROUGE‑L。 |
| **15** | *Granuscore: A Reference‑Free Measure of Granularity for Text Analysis and Question Answering* | 基于 **层次嵌入空间** 的结构化度量，无需参考答案即可评估文本粒度；在人类语料与四个 QA 基准上展示区分度。 | 语料粒度评估、QA 结果粒度分析。 |
| **21** | *NestedKV: Nested Memory Routing for Long‑Context KV Cache Compression* | **多尺度 cosine anomaly** 打分 + **head‑adaptive mixing** 与 **惊讶门控** 实现训练‑免费 KV 缓存压缩；在 4K‑32K 长度基准上显著提升效能。 | Qwen3、Llama‑3.2 多模型长上下文任务。 |
| **22** | *An In‑Vitro Study on Cross‑Lingual Generalization in Language Models* | 人工构造两个人工语言，控制词形、词汇距离、词表大小等因素，系统评估 **tokenization** 对跨语言迁移的影响。 | 700+ 实验组（不同 tokenizer、词表等）。 |
| **24** | *PRISM: A Multi‑Dimensional Benchmark for Evaluating LLM Peer Reviewers* | 四维度（深度、创新、缺陷定位、建设性）综合评估自动化审稿系统；使用 **论证抽取 + 检索‑增强验证** 取代表面 ROUGE。 | ICLR/ICML/NeurIPS 论文审稿对比（人类 vs LLM）。 |
| **26** | *KARMA: Karma‑Aligned Reward Model Adaptation* | 在 Reddit 对话上训练 **Karma 预测奖励模型**，并用 RL 微调 LLM；发现 **仅使用对话上下文的奖励模型** 更好提升对话实用性，却降低事实性。 | 通过 Reddit 数据 fine‑tune，评估社交规范与事实性权衡。 |
| **27** | *SEEK: Semantic Evidence Extraction via Adaptive ChunKing for Multilingual Fact‑Checking* | 动态块级划分（语义主题转折）构造 **完整语义证据块**，并用 LoRA 细调多语言 LLM；在 X‑FACT、RU22Fact 上提升宏‑F1≥10%。 | 多语言事实核查。 |
| **28** | *Quality Without Usefulness: LLM‑Generated XAI Narratives as Trust Heuristics Rather Than Decision Aids* | 在能源时序预测任务中控制 NLE 质量，发现 **高质量 NLE 并不提升决策准确性**，反而提升自信并误导 OOD 检测。 | 5 项控制实验，2 730 条判断。 |
| **29** | *EmoDistill: Offline Emotion Skill Distillation for Language Model Agents in Adversarial Negotiation* | 将 **情绪选择（IQL）** 与 **情绪表达（LoRA SFT + JPO）** 两阶段离线蒸馏；在四个高风险谈判场景中显著提升效用。 | 对抗性谈判对话。 |
| **30** | *SeDT: Sentence‑Transformer Decision‑Transformer Conditioning for Multi‑Turn Conversation Reliability* | 通过 **返回‑价值（return‑to‑go）** 标记重要历史片段，无需额外训练；在 Lost‑in‑Conversation 基准上恢复 16‑38% 的性能。 | 多轮对话任务（9 种 LLM+3 任务）。 |
| **31** | *Psychological Constructs in Shared Semantic Space* | 将 **心理构念** 映射为词向量空间方向；使用 **监督语义差分** 获得 **VAD 坐标**；实现情感、人格等构念的跨数据集对齐。 | 27 种 GoEmotions、Big Five 维度。 |
| **33** | *ContextGuard: Structured Self‑Auditing for Context Learning in Language Models* | （摘要缺失，推测为）提供 **结构化自审** 机制，使 LLM 在复杂上下文任务中检测并纠正对上下文的误解。 | 可能为上下文推理基准。 |
| **44** | *KZ‑SafetyPrompts: A Kazakh Safety Evaluation Prompt Dataset for Large Language Models* | 首个 **哈萨克语** 安全评估数据集（5 717 条），覆盖 11 大类风险；GPT‑4o 基准显示 28% 拒绝率，类别差异明显。 | 哈萨克语安全对齐评估。 |
| **45** | *Efficient Agentic Reinforcement Learning with On‑Policy Intrinsic Knowledge Boundary Enhancement* | 动态 **双路径（有工具/无工具）** 对比判断 **知识边界**，在 RL 训练中生成 **目标‑导向监督信号**；削减 18% 工具调用，提升 1.85% 准确度。 | 7 大 QA 基准，agentic RL 场景。 |
| **46** | *AlbanianLLMSafety: A Safety Evaluation Dataset for Large Language Models in Albanian* | 首个 **阿尔巴尼亚语** 安全评估（2 951 条），11 类风险；提供跨语言安全基准。 | 低资源语言安全评估。 |
| **55** | *Attribute‑Based Diagnosis of LLM Alignment with Hate Speech Annotations* | 将 **10 大属性**（去人性化、暴力等）分解为回归特征，重建连续仇恨评分；在 Llama 3.1、Qwen 2.5 上 R² 达 0.71。 | 仇恨语检测微调与分析。 |
| **56** | *Share More, Search Less: Collaborative Parallel Thinking for Efficient Test‑Time Scaling* | 在并行 TTS 中 **信息共享**：提取中间发现、构建去重信息池、在后续搜索步骤广播；在 HMMT、AIME 上显著提升效能‑准确率 Pareto 前沿。 | 采样预算受限的推理任务。 |
| **58** | *ExTax: Explainable Disinformation Detection via Persuasion, Emotion, and Narrative Role Taxonomies* | **17 维* 说服‑情感‑叙事角色** 税onomies + **熵驱动标签平滑**；在 5 大跨域基准上 Macro‑F1 0.846。 | 虚假信息检测、可解释性。 |
| **80** | *It's Not Always Sycophancy: Measuring LLM Conformity as a Function of Epistemic Uncertainty* | 两阶段 **MUSE** 框架：先测 **不确定性** 再测 **顺从程度**，区分 **sycophantic** 与 **不确定性驱动** 的顺从。 | LLM 与用户推翻对话实验。 |
| **81** | *Separating Semantic Competition from
