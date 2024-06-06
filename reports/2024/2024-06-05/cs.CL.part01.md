# 2024-06-05 · cs.CL · Part 1/1

> 论文数：64 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑06‑05 cs.CL 研究动态报告  
**（共 64 篇论文）**  

> 本报告依据每篇论文的标题与摘要，严格提炼核心贡献、技术要点、实验任务与数据集，力求在保持信息真实性的前提下，提供尽可能完整、易于科普的解读。结构分为 **热点方向**、**代表性工作**、**新颖方法与技术细节**、以及 **值得关注的趋势** 四大板块，兼顾学术深度与非专业读者的可读性。

---

## 1. 热点方向概览  

| 方向 | 涉及篇数 | 关键主题 |
|------|----------|----------|
| **医疗/医学文本生成与评估** | 1, 15, 25, 62, 38 | 医患对话摘要、医学知识多维评估、放射报告摘要、跨语言医学信息抽取 |
| **LLM 可信度、鲁棒性与评估方法** | 5, 22, 26, 32, 43, 44, 49, 55, 56 | 评分 Prompt 设计、选项顺序偏差、幻觉检测、置信度量化、模型理性、自动对齐、假新闻检测 |
| **多语言、低资源 & 跨语言基准** | 33, 41, 42, 45, 46, 63 | 双语 Text‑to‑SQL、非洲语言基准、土耳其测验生成、诗歌翻译、语义演变、跨语言数学推理 |
| **知识图谱、知识追踪与知识编辑** | 11, 18, 30, 34, 36 | 知识追踪、文档到 KG、意图发现不平衡、医学谬误重构、历史百科链接 |
| **对话系统、个性化与规划** | 8, 10, 13, 31, 40, 48, 23 | 编辑知识的推理、黑盒 LLM 个人化、开放式规划基准、端到端论证总结、论辩不当语言改写、教学对话系统 |
| **多模态、语音与长上下文** | 16, 24, 28, 50, 57, 64 | 文本注入提升 ASR、同步语音‑语音翻译、层次记忆片段关联、视觉‑文本双翼模型、双向链式推理、跨文档事件共指 |
| **高效解码、模型压缩与蒸馏** | 3, 4, 9, 17, 55 | 低秩 MBR、紧凑 1.1B 模型、偏好蒸馏、对抗式动量匹配、无额外数据自对齐 |
| **数学/符号推理与过程监督** | 6, 14, 57, 59, 61, 63, 54 | 数字与单位推理、预测反馈 ICL、双向链式推理、开源 Llama 推理、非单调推理、自动过程监督、信息抽取+计算工具 |
| **安全、攻击与防御** | 21, 27, 51, 22 | LLM 代理后门、ChatGPT 与加密货币诈骗、检索排序攻击、选项顺序与 token 偏差 |
| **数据集与评测基准** | 13, 30, 31, 33, 34, 41, 42, 60, 64 | 开放式规划基准、长尾意图发现基准、论证数据集、双语 Text‑to‑SQL、医学谬误数据、非洲语言基准、土耳其测验、专利生成错误分析、隐喻事件共指 |

> 这些方向在本日的 arXiv 论文中呈现出 **交叉融合** 的趋势：例如医疗文本生成与模型可信度评估相互渗透，知识图谱构建与多语言基准共同推动对低资源语言的支持。

---

## 2. 代表性工作（按方向划分）

### 2.1 医疗/医学文本生成与评估  

| 编号 | 论文标题 | 核心贡献 |
|------|----------|----------|
| **1** | *Exploring Robustness in Doctor‑Patient Conversation Summarization* | 对比 **general vs SOAP‑oriented** 两种摘要配置，系统评估了 **Fine‑tuning LM 与 GPT** 在 **跨域 SOAP 笔记** 上的表现；通过 **Linguistic Inquiry and Word Count** 分析发现 **格式不匹配不是性能下降主因**；并提供 **缺失信息与幻觉** 的细粒度案例。 |
| **15** | *MultifacetEval: Multifaceted Evaluation to Probe LLMs in Mastering Medical Knowledge* | 提出 **MultifacetEval 框架**（比较、校正、辨别、验证四维），并构建 **MultiDiseK** 与 **MultiMedQA** 两套多面评测数据；实验显示现有 LLM 在真实医学任务上 **深度、精确度、覆盖度均远低于公开基准**。 |
| **25** | *RadBARTsum: Domain Specific Adaption of Denoising Sequence‑to‑Sequence Models for Abstractive Radiology Report Summarization* | 两步适配：① 用 **实体掩码** 重新训练 BART 以强化医学实体理解；② 将 **Findings + Background** 作为输入，预测 **Impression**；在 **实体掩码** 的帮助下显著提升 **COMET/ROUGE** 等指标。 |
| **62** | *Exploring Multilingual Large Language Models for Enhanced TNM classification of Radiology Report in lung cancer staging* | 使用 **GPT‑3.5‑turbo** 自动抽取 **TNM** 分类，实验发现 **完整的 TNM 定义** 能显著提升 **T/N/M** 三项准确率；对 **日文报告** 的表现显著下降，凸显 **多语言 LLM 在医学结构化任务上的差异**。 |
| **38** | *Document‑level Claim Extraction and Decontextualisation for Fact‑Checking* | 将 **claim extraction** 重新定义为 **extractive summarization + de‑contextualisation**，实现对文档级 **可检验主张** 的自动抽取；在自动指标及专业审阅下均优于传统句级抽取方法。 |

> **科普说明**：这些工作共同说明，**医学文本**（对话、报告、病理描述）由于专业术语密集、结构化需求强，导致 **跨域**（不同医院、语言）模型表现不稳定；通过 **结构化掩码、任务专属提示、跨语言定义** 可以显著提升鲁棒性和可解释性。

### 2.2 LLM 可信度、鲁棒性与评估  

| 编号 | 论文标题 | 核心贡献 |
|------|----------|----------|
| **5** | *LLM as a Scorer: The Impact of Output Order on Dialogue Evaluation* | 实验发现 **“reason‑first”** 提示顺序在 LLM 打分时能带来更**全面、稳健**的评价；为 **LLM‑based 评分** 提供了更可靠的 Prompt 设计指南。 |
| **22** | *Unveiling Selection Biases: Exploring Order and Token Sensitivity in Large Language Models* | 系统量化 **选项顺序** 与 **Token 使用** 对 LLM 选择题答案的影响，提出 **缓解策略**（如随机化选项顺序、Token 重排）以提升 **鲁棒性**。 |
| **26** | *Towards Detecting LLMs Hallucination via Markov Chain‑based Multi‑agent Debate Framework* | 将 **事实核查** 流程分解为 **claim detection → evidence retrieval → multi‑agent verification**，利用 **Markov 链式辩论** 达到显著的 **幻觉检测提升**。 |
| **32** | *CSS: Contrastive Semantic Similarity for Uncertainty Quantification of LLMs* | 使用 **CLIP‑style 对比特征** 替代传统 NLI‑logits，提供更丰富的 **语义相似度向量** 来评估 **生成不确定性**，实验在 QA 数据集上显著提升 **AUROC/AURC**。 |
| **43** | *Cycles of Thought: Measuring LLM Confidence through Stable Explanations* | 将 **解释生成** 视作 **隐藏分类器**，通过 **解释蕴含** 计算后验分布，从而得到更**可靠的置信度分数**，在五个数据集上均优于自评或自洽方法。 |
| **44** | *Are language models rational? The case of coherence norms and belief revision* | 引入 **Minimal Assent Connection (MAC)** 与基于 **next‑token 概率** 的 **credence** 度量，检验 LLM 是否遵循 **逻辑/信念连贯性**；发现部分模型满足但多数不满足。 |
| **49** | *Analyzing LLM Behavior in Dialogue Summarization: Unveiling Circumstantial Hallucination Trends* | 对 **GPT‑4 与 Alpaca‑13B** 的对话摘要进行 **细粒度人工标注**，发现 **“Circumstantial Inference”**（基于间接证据的推断）是新型幻觉；提出两种 **Prompt‑based 错误检测** 方法提升检测率。 |
| **55** | *Is Free Self‑Alignment Possible?* | **AlignEZ** 通过 **自生成偏好对** + **表示编辑** 在不进行额外微调的情况下实现 **多目标对齐**；实验显示在 **通用对齐** 与 **数学推理** 上均有显著提升。 |
| **56** | *Evaluating the Efficacy of Large Language Models in Detecting Fake News* | 对 **GPT‑4、Claude‑3‑Sonnet、Gemini‑Pro、Mistral‑Large** 等六个模型在 **Kaggle 假新闻** 数据集上的检测能力进行对比，提供 **性能基线** 与 **模型选择建议**。 |

> **科普说明**：LLM 在生成文本时往往表现出“自信过度”。本系列工作从 **提示工程、对比特征、后验推理、结构化辩论** 等角度提供 **可度量的可靠性指标**，为实际部署（如客服、医疗问答）提供评估框架。

### 2.3 多语言、低资源与跨语言基准  

| 编号 | 论文标题 | 核心贡献 |
|------|----------|----------|
| **33** | *StatBot.Swiss: Bilingual Open Data Exploration in Natural Language* | 首个 **英‑德双语 Text‑to‑SQL** 基准，覆盖 **455 对 NL‑SQL**，显示 **GPT‑3.5‑Turbo、mixtral‑8x7b‑instruct** 在跨语言迁移上仍有显著缺陷。 |
| **41** | *IrokoBench: A New Benchmark for African Languages in the Age of Large Language Models* | 人工翻译 **17 种非洲语言** 的 **NLI、数学推理、MMLU** 基准；评测 10 种开源与 6 种专有模型，发现 **开源模型仅达最高专有模型的 63%**，并验证 **机器翻
