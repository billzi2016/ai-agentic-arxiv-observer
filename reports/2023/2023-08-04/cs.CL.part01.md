# 2023-08-04 · cs.CL · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑08‑04 cs.CL 研究动态报告  

## 一、热点方向概览  

| 方向 | 关键议题 | 代表性论文 (编号) |
|------|----------|-------------------|
| **1. 语音识别中的关键词强化与说话人分割** | 稀有专有名词的精准转写、多人说话场景的说话人划分 | ① N‑gram Boosting、⑥ Speaker Diarization of Scripted Audiovisual Content |
| **2. Prompt‑Learning 与不确定性建模** | 如何在少量或噪声标签的情境下从大模型中挖掘知识 | ② Prompt2Gaussia、⑧ Scaling Clinical Trial Matching (LLM 作为知识库) |
| **3. 精细化情感/意见抽取** | 中文金融文本的属性‑意见对抽取、新闻评论的行为建模 | ③ GCGTS、⑦ You talk what you read |
| **4. 大语言模型（LLM）在任务优化中的新范式** | 通过策略梯度、强化学习、零样本指令学习提升 Agent 与生成模型性能 | ⑤ Retroformer、⑫ ESRL、⑲ Toward Zero‑Shot Instruction Following |
| **5. 知识图谱 / 结构化信息抽取** | 将 LLM 与本体/KG 结合、解释模型决策、法律文本摘要 | ⑩ Explaining Relation Classification, ⑱ Text2KGBench, ⑳ Legal Summarisation through LLMs |
| **6. 医疗/临床语言模型与跨语言资源** | 西班牙语临床模型盘点、肿瘤临床试验匹配、低资源语言词典 | ⑧ Scaling Clinical Trial Matching, ⑪ Survey of Spanish Clinical LMs, ⑭ Sinhala‑English Parallel Word Dictionary |
| **7. 域适应与鲁棒性** | 从假新闻到极端偏见、伪标签自监督、Tsallis‑Entropy 自训练 | ⑨ From Fake to Hyperpartisan, ⑳ How Good Are SOTA Fake News Detectors, ⑳① Meta‑Tsallis‑Entropy Minimization |
| **8. 对话系统与多轮检索** | 历史轮选择、数据流式对话生成 | ⑯ Learning to Select the Relevant History Turns, ⑰ Dataflow Dialogue Generation |
| **9. 生成任务的评价与控制** | 摘要冗余感知、句子复杂度控制、句子改写 | ⑮ Redundancy Aware Multi‑Reference Sem‑nCG, ⑬ Learning to Paraphrase Sentences to Different Complexity Levels |
| **10. 社交媒体时序分析** | Twitter 语义/情感/话题随时间演变 | ④ Tweet Insights |

> **整体趋势**：2023 年 8 月的 CL 研究聚焦在「**如何让大模型更好地利用外部结构信息（本体、脚本、图结构）以及环境反馈进行自我改进**」以及「**跨语言、跨领域的高效迁移**」。实现路径包括：  
> - **结构化提示（Prompt） + 不确定性建模**（②），  
> - **策略梯度与强化学习** 进一步闭环优化 LLM 行为（⑤、⑫），  
> - **语义/结构解释** 为实际业务提供可审计的决策依据（⑩），  
> - **低资源语言资源建设** 为多语言 NLP 打下基础（⑭）。  

下面详细分块阐述每篇论文的核心贡献、技术要点、实验设置以及与同方向其他工作的联系。

---

## 二、代表性工作及细分贡献  

### 1. 语音/音频关键字与说话人识别  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 数据/实验 |
|------|------|----------|----------|-----------|
| **①** | **N‑gram Boosting: Improving Contextual Biasing with Normalized N‑gram Targets** | 提出 **两步关键字提升**（keyword boosting）机制，首次在 **归一化的 unigram 与 n‑gram**（而非单 token）层面进行偏置，实现对多字符、非标准发音词的稳健识别。 | 1）利用 **归一化 n‑gram 目标** 消除原始目标缺失；2）通过 **权重调节逻辑** 防止多词关键字被过度提升；3）在业务对话数据上提升 **26%**（相对）关键字识别率，LibriSpeech 上提升 **2%**。 | 私有业务对话数据（行业内部），以及公开 **LibriSpeech**。 |
| **⑥** | **Speaker Diarization of Scripted Audiovisual Content** | 利用 **拍摄脚本** 生成 **伪标签**，并设计 **半监督** 框架，大幅提升在多说话人、频繁换声场景下的说话人分割。 | 1）把脚本中的 **角色‑时间码** 与音频对齐生成粗标签；2）在此基础上进行 **自训–伪标** 循环；3）在 **66 部剧集** 测试集上相对提升 **51.7%**。 | 66 部 TV/电影脚本 + 对应音频。 |

#### 共同点与差异  
- **共同点**：均通过外部结构资源（业务词表、剧本）来补足纯音频模型的稀缺信息，实现 **数据增强 + 任务约束**。  
- **差异**：①侧重 **词级别的稀有词强化**，强调 **n‑gram 正规化** 与 **权重平衡**；⑥聚焦 **说话人追踪**，创新 **伪标签生成** 与 **半监督学习**，并在多人、频繁切换的长时序上表现突出。

### 2. Prompt‑Learning 与不确定性表达  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 数据/实验 |
|------|------|----------|----------|-----------|
| **②** | **Prompt2Gaussia: Uncertain Prompt‑learning for Script Event Prediction** | 首次将 **Prompt** 与 **Verbalizer** 表示为 **高斯分布**（随机变量），解决 **Prompt‑uncertainty** 与 **Label‑uncertainty** 的构造难题。 | 1）**Prompt estimator** 与 **Verbalizer estimator** 预测高斯均值/方差；2）通过 **最大化对数似然** 的方式进行端到端训练；3）在 **Script Event Prediction** 基准和新建大规模数据集上分别提升 **1.46% / 1.05%**。 | 官方 Script Event Prediction 基准 + 作者新建的大规模脚本数据集。 |

#### 与其他 Prompt 研究的关系  
- 传统 Prompt 只采用 **确定性 token**（例如手工设计的 [MASK] 位置），而②通过 **概率化** 让模型能够自适应 **情境多样性** 与 **标签模糊性**，为随后在 **LLM 作为知识库**（如⑧）提供了理论依据。

### 3. 金融中文情感抽取 & 新闻评论行为建模  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 数据/实验 |
|------|------|----------|----------|-----------|
| **③** | **Chinese Financial Text Emotion Mining: GCGTS** | 提出 **图‑基字符网格标注方案 (GCGTS)**，在字符层面引入 **句法图结构** 与 **局部卷积**，克服单纯字符编码忽视词内部关系的缺陷。 | 1）使用 **GCN** 融合 **依存句法**；2）在网格模型中加入 **图像卷积 (CNN)** 捕捉局部字符关系；3）对比 **SDRN**, **GTS** 等强基线，显著提升 F1。 | 金融新闻、研报等中文金融文本（公开或内部）。 |
| **⑦** | **You talk what you read: Understanding News Comment Behavior** | 将 **用户行为属性**（历史交互）与 **新闻情境** 融合，构建 **三段式 encoder‑decoder**，分别生成 **dispositional** 与 **situational** 表征，用于评论生成、摘要与观点预测。 | 1）**Dispositional encoder** 捕捉用户历史交互；2）**Situational encoder** 抽取新闻上下文；3）两者拼接后解码生成评论；4）在 **读者感知摘要** 与 **新闻观点预测** 两个下游任务中验证有效。 | 大规模新闻-评论数据（含用户交互日志）。 |

#### 共同技术趋势  
- 两篇论文均强调 **结构化语言信息**（句法图、用户历史）在 **细粒度情感/观点抽取** 中的重要性。  
- 与 **关键词增强**（①）类似，都在 **稀有/细微语义** 上做了专门设计，只是侧重点从 **音频** 转向 **文本**。

### 4. 大语言模型（LLM）在任务优化中的新范式  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验结果 |
|------|------|----------|----------|----------|
| **⑤** | **Retroformer: Retrospective Large Language Agents with Policy Gradient Optimization** | 提出 **回顾式模型（Retrospective Model）**，在环境反馈的 **奖励** 上通过 **Policy Gradient** 调整 **Agent Prompt**，实现 LLM 的 **自我改进**。 | 1）学习 **根因总结**（summarize root cause of failure）；2）基于 **奖励** 产生 **行动计划**；3）跨多任务多环境的 **端到端微调**。 | 在若干多步任务基准上超越未使用梯度的基线，显示 **学习效率提升**。 |
| **⑫** | **ESRL: Efficient Sampling‑based Reinforcement Learning for Sequence Generation** | 针对 **序列生成** 的 RL 采样成本，提出 **两阶段采样** 与 **动态采样**，显著降低内存与时间消耗。 | 1）**两阶段采样**：粗采样 → 精细采样；2）**动态采样** 根据梯度信息自适应样本数；3）在 **机器翻译**、**抽象摘要**、以及 **RLHF**（人类反馈强化学习）上均有提升。 | 与 **REINFORCE**, **MRT**, **PPO** 对比，训练速度提升 30%+，BLEU/ROUGE 指标均有 **正向增益**。 |
| **⑲** | **Toward Zero‑Shot Instruction Following** | 在 **零样本指令遵循** 场景下，利用 **关键句抽取** 与 **排序目标**（ranking objective）提升模型对任务定义的理解。 | 1）自动定位 **定义中的关键句**；2）引入 **高亮‑排序** 损失，使模型在关键句被突出时更倾向生成正确答案；3）在 **Super‑NaturalInstructions** 上创下 **SOTA**。 | 大幅提升零样本指令执行准确率（相对提升 10%+）。 |

#### 关联与创新点  
- **政策梯度**（⑤）与 **高效采样**（⑫）共同解决 **LLM 在交互环境中学习的效率**，前者关注 **Prompt 结构的回顾式更新**，后者关注 **训练过程中的采样成本**。  
- **Zero‑Shot Instruction**（⑲）则从 **任务描述** 入手，提供 **纯文本定义** 的学习方法，为 **Retroformer** 中的“环境反馈”提供更可靠的任务指令来源。

### 5. 知识图谱、模型解释与法律文本生成  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验设置 |
|------|------|----------|----------|----------|
| **⑩** | **Explaining Relation Classification Models with Semantic Extents** | 引入 **Semantic Extents** 概念，用于定位 **模型决策最关键的文本片段**，并提供 **人类‑模型对齐标注工具**。 | 1）基于 **梯度／注意力** 计算最具影响力的子句；2）提供 **annotation tool** 让人工标注同一概念；3）发现模型倾向 **shortcut** 学习，常规解释方法难以捕获。 | 与 **BERT**, **RoBERTa** 等预训练模型在 **科学文献关系分类** 数据集上对比，展示 **解释一致性提升**。 |
| **⑱** | **Text2KGBench: A Benchmark for Ontology‑Driven Knowledge Graph Generation from Text** | 首次提供 **本体驱动的 KG 生成基准**，包含 **Wikidata‑TekGen** 与 **DBpedia‑WebNLG** 两套数据，评估 **事实抽取** 与 **本体一致性**。 | 1）定义 **七项评价指标**（包括 **Hallucination**、**Ontology Conformance**）；2）提供 **自动 Prompt 生成**；3）基线 **Vicuna‑13B**, **Alpaca‑LoRA‑13B** 仍有显著提升空间。 | 13 474 条句子（Wikidata）+ 4 860 条句子（DBpedia），分别对应 10/19 个本体。 |
| **⑳** | **Legal Summarisation through LLMs: The PRODIGIT Project** | 在意大利 **税务司法** 场景，使用 **GPT‑4** 进行 **判决摘要、法律要点抽取、关键词标注**，并通过 **专家评审** 验证质量。 | 1）比较 **抽取式 vs. 生成式** 摘要方法；2）针对 **司法语言** 进行 **Prompt 细调**；3）构建 **原型系统** 供法官使用。 | 在 **意大利税务案件** 数据集上，专家评分显示 **满意度 > 80%**。 |

#### 综合观察  
- **解释性**（⑩）与 **本体约束**（⑱）都在 **结构化语义** 的层面提供 **可审计** 的输出，尤其适用于 **金融、法律** 等高风险领域。  
- **PRODIGIT**（⑳）是对 **LLM 实际业务落地** 的案例，验证了 **生成式模型** 在 **高专业性文本**（判决书）上的可用性，并为 **法律 AI** 的进一步标准化提供了参考。

### 6. 医疗/临床语言模型与跨语言资源  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 数据/实验 |
|------|------|----------|----------|-----------|
| **⑧** | **Scaling Clinical Trial Matching Using Large Language Models: A Case Study in Oncology** | 通过 **GPT‑4** 等前沿 LLM 自动 **结构化临床试验适应性标准**（AND/OR/NOT 嵌套）并匹配患者，显著提升手工筛选效率。 | 1）LLM 零样本输入 **Eligibility Criteria**，输出 **结构化逻辑树**；2）对比传统 **规则/机器学习** 基线，表现更好；3）指出 **上下文长度限制** 与 **长期记录抽取** 为主要瓶颈。 | 大型美国健康网络的真实肿瘤临床试验匹配
