# 2026-03-15 · cs.CL · Part 1/1

> 论文数：32 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑15 计算语言学（cs.CL）每日研究动态报告**  
（共 32 篇论文，全部基于标题与摘要撰写，未加入任何推断或捏造）

---

## Ⅰ. 当日热点方向概览  

| 方向 | 主要研究议题 | 代表性论文（编号） |
|------|--------------|-------------------|
| **① 参数高效的 LLM 适配与行业垂直化** | 只调少量参数或使用新型训练 curriculum，使大模型在医疗、保险、硬件等专业领域取得高性能且不牺牲通用能力。 | 1、4、5、18、24、25 |
| **② 评估体系的重新审视** | 从单一的词表相似度向认知、语言学、情感、决策稳定性等更深层次指标转变。 | 3、11、12、28、29 |
| **③ 大规模领域数据集建设** | 自动或半自动生成医学、科学、法律、文学、音频等专属数据集，以支撑模型的专项训练与基准评测。 | 2、6、7、15、16、20、21、22、27 |
| **④ 生成式模型的可控创作** | 通过结构化规划、情节树、主题‑驱动或工具增强，使长篇叙事、诗歌、代码、物理题目等更具结构完整性与多样性。 | 13、14、31、20 |
| **⑤ 安全、隐私与可审计性** | 发现并量化模型在隐私泄露、隐蔽知识、长尾安全失效等方面的弱点，提出高效检测或防御手段。 | 7、11、26 |
| **⑥ 推理、链式思考与解码策略创新** | 通过早停监控、规划‑检索分离、动态概率带等技术，提高推理效率、降低冗余并提升结果可解释性。 | 5、17、23、29 |
| **⑦ 跨模态与持续用户画像** | 利用传感器流与多模态工具，使 LLM 能在不依赖对话历史的情况下持续捕获用户行为特征。 | 30、31 |
| **⑧ 语言模型的心理与社会属性** | 探索模型是否具备“动机”、情感感知、科学品味等人类‑式心理结构，并评估其在决策中的表现。 | 10、19、28 |

> **趋势解读**  
> 1. **“垂直专业化 + 参数高效”** 正快速从概念走向落地，尤其在医疗与保险等法规严格的领域。  
> 2. **评估范式正从表层指标向认知‑语言学深层对齐**，人类与 LLM 评判的一致性成为新标配。  
> 3. **大规模、可验证的数据集**（如医学隐私基准、科学多跳 QA、语音‑文化基准）为模型安全、可解释和跨语言能力提供了必要的实验支撑。  
> 4. **生成式创作的结构化规划**（如“双向 MCTS”中文小说、工具‑增强链式思考）正缓解长文本的一致性与多样性问题。  
> 5. **安全和隐私的长尾失效** 仍是开放挑战，专门的多样化采样或检测方法在实验中显示出显著优势。

---

## Ⅱ. 代表性工作详述（按方向分组）

### 1️⃣ 参数高效的 LLM 适配与行业垂直化  

| 编号 | 题目 | 方法核心 | 任务/场景 | 关键实验结果 |
|------|------|----------|-----------|--------------|
| **1** | **Selective Fine-Tuning of GPT Architectures for Parameter-Efficient Clinical Text Classification** | 只解冻 GPT‑2 最后一个 Transformer 块、LayerNorm 与轻量分类头；其余 94% 参数冻结 | 放射科报告（MIMIC‑IV‑Note）二分类（CheXpert‑style） | 只更新 <6% 参数，达 91% 准确率；相比全模型微调保持相近性能、显著降低计算成本 |
| **4** | **QiMeng-CodeV‑SVA: Training Specialized LLMs for Hardware Assertion Generation via RTL‑Grounded Bidirectional Data Synthesis** | 通过大规模开源 RTL 引导 LLM 生成真实 SVAs；双向翻译（NL↔SVA）做语义等价筛选 | NL→SVAs（硬件验证） | CodeV‑SVA‑14B 在 Func.@1 上 NL2SVA‑Human 达 75.8%，NL2SVA‑Machine 达 84.0%，媲美 GPT‑5、DeepSeek‑R1 |
| **5** | **Mitigating Overthinking in Large Reasoning Language Models via Reasoning Path Deviation Monitoring** | 监测高熵转移 token 产生的 “reasoning path deviation index”，作为 early‑exit 判据；无需额外代理模型 | 多任务 CoT 推理（数学、常识等） | 在多种 LRLM 上实现比现有 early‑exit 方法更大幅度的性能提升，且不损失推理完整性 |
| **18** | **An Industrial-Scale Insurance LLM Achieving Verifiable Domain Mastery and Hallucination Control without Competence Trade-offs** | ① 可验证数据合成系统生成分层保险数据；② progressive SFT‑RL curriculum（Verified Reasoning RLVR + AI Feedback RLAIF）动态调节数据比例与奖励 | 保险业务（核保、理赔、合规） | INS‑S1 在 39k+ INSEva 基准上显著领先 DeepSeek‑R1、Gemini‑2.5‑Pro，Hallucination Rate 降至 0.6% |
| **24** | **Parameter-Efficient Quality Estimation via Frozen Recursive Models** | 采用 Tiny Recursive Model（TRM）递归机制；冻结预训练 XLM‑R 嵌入，仅微调少量参数 | 低资源语言对齐质量评估（8 对语言） | 冻结 TRM‑QE 在 Hindi/Tamil 上 Spearman 0.370，匹配全微调模型，参数效率提升 37× |
| **25** | **PA3: Policy‑Aware Agent Alignment through Chain‑of‑Thought** | 训练模型在推理时主动检索并调用业务政策（PolicyRecall 采用 Jaccard），并通过 Hallucination Penalty 做 GRPO 微调 | 业务规则密集的对话助理 | 相比基线提升 16 分，且使用 40% 更少的上下文词数 |

**共同点**：全部通过**“少量可训练参数 + 结构化任务约束”**实现行业级性能；侧重**防止灾难性幻觉**（保险 LLM、Policy‑Aware）或**提升推理效率**（overthinking early‑exit、递归 QE）。  
**差异亮点**：  
- 1 采用 **层级冻结**，强调保留大模型语言表征；  
- 4 引入 **RTL‑驱动的双向数据合成**，解决硬件 DSL 数据极度匮乏的问题；  
- 5 通过 **高熵 token** 检测思路，直接在原始推理路径上做 early‑exit；  
- 18 在 **端到端奖励混合**（RLVR+RLAIF）与 **可验证数据** 双管齐下，实现 “无妥协” 的专业化；  
- 24 展示 **递归结构与冻结嵌入** 的极致参数压缩；  
- 25 将 **业务政策检索** 融入 CoT，显著降低上下文长度。

---

### 2️⃣ 评估体系的重新审视  

| 编号 | 题目 | 评估问题 | 评价方法/创新 | 主要发现 |
|------|------|----------|----------------|----------|
| **3** | **Rethinking Evaluation in Retrieval‑Augmented Personalized Dialogue: A Cognitive and Linguistic Perspective** | 现有 BLEU/ROUGE 等表层指标忽视对话的一致性、连贯性 | 使用人类与 LLM 评审，对比 **LAPDOG** 框架的回复；聚焦对话历史完整性、人格一致性、检索内容冲突 | 人类/LLM 判别与词表相似度指标严重分歧，呼吁 “认知‑语言学驱动的评估框架” |
| **11** | **Exposing Long‑Tail Safety Failures in Large Language Models through Efficient Diverse Response Sampling** | 长尾不安全回答难以通过单一 prompt 探测 | 提出 **Progressive Diverse Population Sampling (PDPS)**：在固定安全 prompt 下，通过 stochastic token‑level 采样 + 多样性筛选，生成大规模候选并保留语义多样子集 | PDPS 在多模型上以 8‑29% 成本捕获与 IID 采样相近的 jailbreak 成功率，显著提升安全评估覆盖度 |
| **12** | **Extending Minimal Pairs with Ordinal Surprisal Curves and Entropy Across Applied Domains** | 传统 minimal pair 只能提供二元对比，缺失不确定性信息 | 采用 **surprisal 曲线**（负对数概率）对每个评分尺度点建模，额外计量 **熵** 作为不确定性指示 | 四个跨域任务均能通过曲线最小值定位期望答案，熵成功区分模糊 vs 明确样本 |
| **28** | **Whether, Not Which: Mechanistic Interpretability Reveals Dissociable Affect Reception and Emotion Categorization in LLMs** | LLM 情感单元是“关键词检测”还是“情感感知” | 四种 mechanistic interpretability 手段（线性探测、因果激活修补、knockout、表征几何）在无情感关键词的临床情境下检验 | **情感接收**（detect affect）几乎完美（AUROC=1），**情感分类** 较依赖关键词；证实两者可分离 |
| **29** | **Inclusion‑of‑Thoughts: Mitigating Preference Instability via Purifying the Decision Space** | MCQ 中干扰选项导致模型答案震荡 | **IoT**：先对问题进行“可行选项过滤”，只保留 plausibility 高的选项，再执行 chain‑of‑thought；记录过滤过程提升解释性 | 在算术、常识、教育基准上显著提升 CoT 正确率，计算开销几乎不变 |
| **30** | **SensorPersona: An LLM‑Empowered System for Continual Persona Extraction from Longitudinal Mobile Sensor Streams** | 传统对话历史捕捉不到用户的实际行为画像 | 使用 **层次化人物推理**：从连续传感器流抽取物理模式、心理特质、生活经历；结合 **增量聚类验证** 与 **时间证据感知** 更新 | 在 20 余位用户 3 个月数据上召回提升 31.4%，对话中 persona‑aware 回复胜率 85.7% |

**共性**：均指出 **传统单尺度、基于表层相似度的评估不足**；通过 **人类／LLM 双评审、信息熵、因果分析或多样性采样** 引入更具认知或语言学解释力度的度量。  
**亮点**：  
- 3 强调 **“对话是一种协同活动”**，从宏观对齐层面提出评估框架；  
- 11 证明 **“输出空间多样化”** 同样是安全漏洞的发现渠道；  
- 12 将 **“序数评分 + 信息熵”** 引入多领域评测，提供了“置信度”信息；  
- 28 用 **四种解释手段** 直接验证情感模块的内部机制，为安全评估提供了新工具；  
- 29 通过 **问题过滤** 把噪声选项剔除，体现了 **“决策空间净化”** 的思路；  
- 30 把 **传感器数据** 融入 LLM persona 推理，拓宽了评估主体的来源。

---

### 3️⃣ 大规模领域数据集建设  

| 编号 | 数据集/资源 | 生成或收集方式 | 目标任务 | 规模 / 关键特性 |
|------|------------|----------------|----------|----------------|
| **2** | **Vavanagi**（Hula 语言平台） | 社区自行翻译、录音、长者审查；社区治理层级达到 Level 5 | 英文‑Hula 并行句对、语音 | 12 k 句对、9 k Hula 词汇，77 译者、4 审核者 |
| **6** | **IM‑SciQA**（multi‑hop scientific QA） | LLM 提取单跳 QA → 基于语义对齐 + 引文构建跨文档关系 | 多文档推理 QA | 411 k 单跳 QA + 13.7 k 多跳 QA，来源 8,211 篇 PubMed Central |
| **7** | **MedPriv‑Bench** | 多代理 + 人类‑in‑the‑loop 生成敏感医学上下文 + 查询，使用 RoBERTa‑NLI 检测泄露 | 医疗开放式问答的隐私‑效用两难 | 9 大型 LLM 评测，泄露测量与人类评审 85.9% 一致 |
| **15** | **Persian Poets Phonetic Corpus** | 1,116,306 行诗句 → grapheme‑to‑phoneme → 6 种声音特征计量 | 语音风格历史分析 | 控制五大古典格律；展示诗人间可辨音系差异 |
| **16** | **PARSA‑Bench**（Persian Audio‑Language Benchmark） | 16 项任务（诗歌韵律、传统音乐、 code‑switch 等）共 8 k+ 样本 | 音频理解、语调感知、文化任务 | 首个波斯语音频大模型基准，显现 “诗韵检测” 近随机表现 |
| **20** | **ClassicalMechanicsV1**（IPG 生成） | Agentic 工作流 + Formula‑as‑Code；生成 Python 可执行求解代码 | 经典力学题目 | 1,335 题（从 165 种子扩展），含 102 种公式，平均 3.05 公式/题 |
| **21** | **MALINT**（Malicious Intent Dataset） | 人类标注 + 事实核查员合作，捕获 “恶意意图” 与事实错判 | 多语言（6 语种）误信息意图分类 & inoculation 研究 | 12 k 句子，提供 Intent‑augmented 推理框架 |
| **22** | **Multilingual TinyStories** | SARVAM‑M + 组合式 Prompt + Google Translate，严格过滤 | 低资源印度语言小模型训练 | 132,942 故事、93.9 M token，覆盖 17 种语言 |
| **27** | **Melville Influence Corpus**（计算语义相似度） | 文
