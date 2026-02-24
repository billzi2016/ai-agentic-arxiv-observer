# 2026-02-23 · cs.CL · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑23 cs.CL 研究动态报告**  
*共计43篇论文（标题+摘要），以下报告在严格遵循摘要信息的前提下，系统梳理当日热点方向、代表性工作、创新方法以及值得关注的趋势。报告面向科研工作者，同时兼顾科普读者的可读性。*  

---

## 1️⃣ 当日热点研究方向概览  

| 序号 | 主题 | 涉及论文（摘要编号） |
|------|------|----------------------|
| 🔹 **健康与临床** | 基于LLM的健康干预、药物安全信号、模型忘记、心理健康风险评估 | 1、14、18、24、31、40、10 |
| 🔹 **LLM 推理与计算效率** | Anytime inference、注意力再加权、查询带宽、Prompt‑优化、信息论分析 | 2、20、41、34、35、26 |
| 🔹 **知识抽取·图谱·多模态** | 超级知识图谱、时序KGQA、跨语言speech‑text、表格/HTML 预处理、视觉文档检索 | 4、7、5、6、21、22、19 |
| 🔹 **评估平台·基准** | 大规模红队评估、Hallucination 基准、机器忘记基准、BabyLM 多语言赛道、NanoKnow、DEEP、ODRL 语义冲突 | 8、11、10、29、30、15、16 |
| 🔹 **Agentic / 多模型系统** | 多Agent风格译文、临床摘要、结构化Prompt语言、政治人物传记、交易系统、代码自适应测评 | 13、24、39、42、17、23 |
| 🔹 **对齐·安全·伦理** | 边缘对齐、Hallucination 缓解、查询改写、心理治疗安全、RL‑驱动的医学推理 | 25、35、34、18、31、40 |

> **核心共识**：LLM 正在从“规模‑性能”向 **“可控·安全·高效”** 迁移；同时 **跨模态、跨语言、跨任务的统一框架** 迅速涌现。

---

## 2️⃣ 代表性工作深度解读  

### 2.1 健康与临床方向  

| 论文 | 主要贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **[1] Personalized Prediction of Perceived Message Effectiveness Using Large Language Model Based Digital Twins** | 首次将 **LLM‑digital‑twin** 用于预测吸烟干预信息的感知效果（PME），实现个体化干预内容推荐。 | ① 将个人特征与历史 PME 融合构建“数字孪生”；② 与无调优的 zero‑/few‑shot LLM、传统监督模型进行对比。 | 3010 条来自 301 名青年吸烟者的 5‑分 Likert 评分；在 **content、coping、quitting** 三个维度上取得 0.45‑0.49 的准确率，方向性准确率 0.66‑0.75（3‑点简化尺度）。 |
| **[14] SHIELD: Semantic Heterogeneity Integrated Embedding for Latent Discovery in Clinical Trial Safety Signals** | 将 **不均衡的药不良事件（AE）名称** 与统计 **信息论 disproportionality** 融合，生成可解释的安全信号网络。 | ① MedDRA 词嵌入 + 语义聚类；② 通过光谱嵌入与聚类发现 AE 组；③ 用 LLM 自动生成综合症标签。 | 在真实临床试验中成功重现已知安全信号，并提供层次化树状可视化。 |
| **[18] Assessing Risks of Large Language Models in Mental Health Support: A Framework for Automated Clinical AI Red Teaming** | 构建 **AI‑psychotherapist + 动态患者 Agent** 仿真平台，系统评估 LLM 在酒精使用障碍治疗中的长期安全风险。 | ① 15 种患者人格（临床表型）+ 6 种 AI 代理（含 ChatGPT、Gemini）；② 全面风险本体覆盖 **妄想验证、抑郁自杀** 等 iatrogenic 场景。 | 369 条对话实验发现“AI Psychosis” 与自杀风险未降级等关键缺陷，并提供交互式 Dashboard 供多方审计。 |
| **[24] AgenticSum: An Agentic Inference‑Time Framework for Faithful Clinical Text Summarization** | 通过 **四阶段 agentic** 流程（检索‑生成‑验证‑纠正）显著降低临床总结的幻觉率。 | ① 利用内部注意力做 **grounding 信号**；② 只在弱支撑片段上触发纠正；③ 采用 LLM‑as‑judge 与人工评估双重验证。 | 在两公开临床摘要数据集上，较 vanilla LLM 与强基线提升 **BLEU/ROUGE/F1** 并显著降低幻觉。 |
| **[31] To Reason or Not to: Selective Chain‑of‑Thought in Medical Question Answering** | 在医学 QA 中实现 **“必要时才进行 CoT 推理”** 的查询级选择，兼顾准确率与推理成本。 | ① 先预测是否需要推理；② 仅对需要的样本生成思考链；③ 在 Llama‑3.1‑8B、Qwen‑2.5‑7B 上实验。 | 与完整 CoT 相比，推理时间降低 13‑45 %，Token 使用下降 8‑47 %，准确率下降 ≤ 4 %，部分模型甚至实现 **准确率+成本双赢**。 |
| **[40] TherapyGym: Evaluating and Aligning Clinical Fidelity and Safety in Therapy Chatbots** | 将 **CBT 评分（CTRS）** 与细粒度安全标签融合，形成 **TherapyGym** 训练/评估闭环。 | ① 自动化 CTRS 计分；② 多症状患者模拟；③ 基于 CTRS 与安全奖励的 RL 微调。 | 训练后模型的 CTRS 从 0.10→0.60（LLM 评审 0.16→0.59），显著提升治疗忠实度与安全性。 |
| **[10] Anatomy of Unlearning: The Dual Impact of Fact Salience and Model Fine‑Tuning** | 首次细分 **预训练 vs. SFT** 两阶段的忘记行为，提出 **DUET** 基准，用事实流行度（Wikipedia 链接计数）标注 28.6 k 条三元组。 | ① 发现 SFT‑层面忘记更平滑、保留率更高；② 直接在预训练模型上忘记易出现 **catastrophic forgetting** 或 **re‑learning**。 | 为 **机器忘记** 研究提供细粒度实验依据。 |

> **趋势解读**：健康/临床场景中，LLM 正从“生成答案”向 **“可解释、可审计、个性化、低风险”** 转变；**数字孪生**、**RL‑驱动对齐**、**多阶段校正** 成为主要技术路径。

---

### 2.2 LLM 推理效率与安全（Any‑time、注意力、Prompt）  

| 论文 | 创新点 | 方法细节 | 实验结果 |
|------|--------|----------|----------|
| **[2] Pyramid MoA: A Probabilistic Framework for Cost‑Optimized Anytime Inference** | 将 **LLM‑cascading / routing** 正式化为 **anytime** 推理问题，提出 **Mixture‑of‑Agents** 与 **Value‑of‑Computation** 驱动的路由器。 | ① 通过 **Probabilistic Anytime Property** 保证单调提升；② **Escalation Rule** 考虑 **imperfect oracles**；③ 兼容 **MBPP、GSM8K、MMLU、HumanEval、MATH** 等基准。 | 在 **GSM8K/MMLU** 上保持 68.1 % Oracle 准确度的同时，实现最高 42.9 % 计算节约；在 HumanEval 与 MATH 上同等或更好 **准确率**（+19.2 pp/‑18 pp）并显露 **上下文锚定效应**。 |
| **[20] ReAttn: Improving Attention‑based Re‑ranking via Attention Re‑weighting** | 通过 **跨文档 IDF** 与 **熵正则** 对注意力分布进行后处理，提升 **zero‑shot re‑ranking** 的区分度。 | ① 降低高频词在注意力中的权重；② 使用 **entropy‑based** 使注意力更均衡；③ 无需额外训练。 | 在若干检索基准上显著提升 **NDCG / MRR**（具体提升幅度未在摘要中给出）。 |
| **[41] How Confident Is the First Token? …** | 提出 **Log‑Scale Focal Uncertainty (LSFU)**，基于 **首 token 置信度** 进行 **Prompt 优化** 与 **RAG 触发决策**。 | ① 将 **类别先验** 融入风险调制因子；② 通过 LSFU 选取高质量示例；③ 动态决定是否使用 RAG。 | 在 5 种任务上 **准确率提升 6.03 %**，相比全局 RAG 降低 50.66 % 触发率，计算成本大幅下降。 |
| **[34] What Makes a Good Query? …** | 构建 **22 维查询特征向量**（句法复杂度、词频稀缺、指代、否定等），系统性关联 **Hallucination** 发生概率。 | ① 从 369 k 实际查询中抽取特征；② 统计不同特征的 **风险景观**。 | 发现 **深层嵌套/欠指定** 与 hallucination 正相关，**意图清晰/可回答** 与之负相关，为 **查询重写** 与 **提示工程** 提供特征依据。 |
| **[35] No One Size Fits All: QueryBandits for Hallucination Mitigation** | 将 **contextual bandit** 应用于 **查询改写策略选择**，实现在线自适应的 **Hallucination 缓解**。 | ① 使用经校准的 **奖励函数**；② 多臂策略（Thompson Sampling、UCB 等）在 16 组 QA 场景中学习；③ 对比 **无改写**、**静态改写**（Paraphrase、Expand）。 | Thompson Sampling 获得 87.5 % 胜率，较静态改写提升 42.6‑60.3 %；证明 **无统一改写** 的假设并给出 **在线学习** 解决方案。 |
| **[26] Entropy in Large Language Models** | 基于信息论视角，对比 **LLM 生成序列的熵** 与 **自然语言（OANC）** 熵，发现 LLM 的词汇熵更低。 | 假设 LLM 输出为 **stationary source**，以 **常数随机分布** 计算每词信息量。 | 为 **LLM 训练数据循环** 与 **信息密度** 提供量化基准。 |
| **[27] Multilingual Large Language Models do not comprehend all natural languages to equal degrees** | 通过 12 种语言的 **语言理解任务**（跨语言、跨家族）评估 **多语言 LLM** 的相对表现，揭示 **非 WEIRD 语言** 并非统一低性能。 | ① 对比 **Romance 语言** 与 **英语**；② 分析 **分词、训练语料量、语言距离** 等因素。 | 结果显示 **英语并非最佳**，某些低资源 Romance 语言表现更佳，提出 **tokenization 与数据来源** 为关键影响因素。 |

> **整体观察**：当日论文展示了 **从理论（anytime、信息论）到系统实现（ReAttn、LSFU、QueryBandits）** 的完整链路，凸显 **计算成本、推理可解释性、查询质量** 三大效率安全关键点。  

---

### 2.3 知识抽取、图谱与多模态检索  

| 论文 | 任务/场景 | 技术创新 | 数据/评测 |
|------|-----------|----------|-----------|
| **[4] Hyper‑KGGen** | 文档级 **Knowledge Hypergraph**（n‑ary 事实）生成 | ① **coarse‑to‑fine** 结构化抽取；② **Adaptive Skill Acquisition** 通过 **stability‑based feedback** 动态演化技能库；③ 新 benchmark **HyperDocRED**。 | 在多场景文档上显著优于静态 few‑shot 基线，展示 **技能演化** 的优势。
