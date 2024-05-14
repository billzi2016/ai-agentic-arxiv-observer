# 2024-05-13 · cs.CL · Part 1/1

> 论文数：47 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑05‑13 cs.CL 日度研究动态报告  

（共 47 篇论文，按照主题聚类、核心贡献、方法特点、实验对象/数据集与应用场景梳理，兼顾科普解读）

---

## 一、热点方向概览  

| 方向 | 代表性工作 | 关键技术/创新点 | 主要实验/数据集 |
|------|-----------|----------------|----------------|
| **检索增强生成（RAG）及其评估** | ① *Evaluation of Retrieval‑Augmented Generation: A Survey*；③ *Evaluating large language models in medical applications: a survey*（涉及医学 RAG）<br>② *Benchmarking Retrieval‑Augmented Large Language Models in Biomedical NLP*<br>③ *Control Token with Dense Passage Retrieval* | ① 统一评估框架 Auepora，系统化度量 Retrieval 与 Generation 两端的 relevance、accuracy、faithfulness。<br>② 引入多提示+多选的 Text‑to‑SQL 方案（间接提升 RAG 在结构化查询中的表现）。<br>③ 通过控制标记改进 DPR 检索准确率（+13% Top‑1）。<br>④ 设计四大鲁棒性能力（未标注、反事实、多样、负向意识）并搭建 9 个医学数据集的测试平台。 | RAG 基准集合（包括自然语言→代码、医学 QA、事实核查等）；医学数据集（BioASQ、PubMed、MIMIC 等）；医学领域的 *BIRD*、*Spider*（间接关联）。 |
| **大模型安全、对齐与公平** | ⑧ *PARDEN: Defending against Jailbreaks via Repetition*<br>⑨ *Optimizing Class‑Level Probability Reweighting Coefficients for Equitable Prompting Accuracy*<br>⑩ *Many‑Shot Regurgitation (MSR) Prompting* | ① 通过“让模型重复自身输出”检测 jailbreak，避免自我审查的 domain‑shift，TPR=90% 时将 FPR 降低 11 倍。<br>② 基于离散非线性整数规划的后处理重加权，使分类/QA 中的类不平衡下降 61%，整体准确率提升 18%。<br>③ 通过分段‑多轮对话的黑盒攻击，量化模型在已见 vs 未见训练数据上的 verbatim 再现率。 | Llama‑2、Claude‑2、GPT‑3.5/4 等主流模型；公开的 *harmful behaviours* 数据集；对比不同长度阈值下的 LCS 统计。 |
| **低资源语言与多语言模型** | ⑪ *LlamaTurk: Adapting Open‑Source Generative Large Language Models for Low‑Resource Language*<br>⑫ *OpenLLM‑Ro – Technical Report on Open‑source Romanian LLMs*<br>⑬ *UCCIX: Irish‑eXcellence Large Language Model*<br>⑭ *Thai Universal Dependency Treebank*<br>⑮ *Multilingual Entity Linking Using Dense Retrieval* | ① 连续预训练 + 指令微调提升低资源语言的 perplexity 与下游任务表现；词表扩展收益有限。<br>② 首个专为罗马尼亚语训练的基础/聊天模型，提供训练细节与评估基准。<br>③ 只用极少文本（远低于标度律）在 Llama‑2‑13B 上实现 12% 性能提升。<br>④ 发布 3,627 条泰语 UD 句法树，提供基于 transformer 的基准。<br>⑤ 通过双语双塔 dense retrieval 构建跨语言 EL，实现 9 语言的可复现性能。 | BIRD/Spider（对比多语言 SQL）、MRC、NER、EL 多语言数据集；泰语 UD、罗马尼亚、爱尔兰语 QA/MT‑bench。 |
| **数据‑驱动、训练策略与效率** | ⑥ *Strategic Data Ordering: Enhancing Large Language Model Performance through Curriculum Learning*<br>⑦ *EMS‑SD: Efficient Multi‑sample Speculative Decoding*<br>⑧ *Zero‑Shot Tokenizer Transfer*<br>⑨ *DEPTH: Discourse Education through Pre‑Training Hierarchically* | ① 基于 prompt 长度、attention 分数、loss 进行 curriculum 排序，略优于随机洗牌（Mistral‑7B、Gemma‑7B 实验验证）。<br>② 多样本 speculative decoding 通过动态 token 对齐消除 padding，保持显存/算力不增的情况下提升速度。<br>③ 超网络学习任意新 tokenizer 的 token embedding，跨语言、跨代码任务表现接近原模型，仅需 <1B 继续训练即可弥合剩余差距。<br>④ 采用 “Sentence Un‑Shuffling + Span‑Corruption” 双目标预训练，快速获得句子层次语义/篇章表征，GLUE、DiscoEval、NI 上均优于 T5。 | Mistral‑7B、Gemma‑7B、Llama‑2、Mistral‑7B、T5、XLM‑R、Mistral‑7B（实验平台）。 |
| **工具化/任务特化模型** | ⑨ *MuMath‑Code: Combining Tool‑Use Large Language Models with Multi‑perspective Data Augmentation*<br>⑩ *Plot2Code: A Comprehensive Benchmark for Evaluating Multi‑modal Large Language Models in Code Generation from Scientific Plots*<br>⑪ *KET‑QA: A Dataset for Knowledge Enhanced Table Question Answering*<br>⑫ *TANQ: An open domain dataset of table answered questions*<br>⑬ *Auto FAQ Generation* | ① 将代码生成与外部 Python 解释器结合，配合多视角数据增强 + 两阶段微调，70B 版在 GSM8K、MATH 上刷新开源记录。<br>② 132 条手工挑选的 matplotlib 高质量图像 + GPT‑4 生成的描述，提供代码通过率、文本匹配、GPT‑4V 视觉评分三维评估。<br>③ 引入 KB 子图与表格双模信息，用检索‑推理管线显著提升 EM（最高 +6.5×）。<br>④ 首个需要 **自动构表** 的开放域 QA 数据集，基准 Gemini‑Flash F1≈60.7，仍落后 12.3 分的人类水平。<br>⑤ 从斯坦福哲学百科抽取显著句子 → 文本摘要 → 问题生成 → 过滤，71% 问题被评为有意义。 | Llama‑2‑7B/13B/70B、Gemini‑Flash、InfoXLM‑Large、BM25、GPT‑4V、Mistral‑7B、BERTScore、COMET、SacreBLEU、HOPES（人类评估）。 |
| **评测基准、噪声与鲁棒性** | ⑪ *NoiseBench: Benchmarking the Impact of Real Label Noise on Named Entity Recognition*<br>⑫ *RAID: A Shared Benchmark for Robust Evaluation of Machine‑Generated Text Detectors*<br>⑬ *An Empirical Study on the Robustness of Massively Multilingual Neural Machine Translation*<br>⑭ *EconLogicQA* | ① 真实噪声（专家、众包、自动标注、LLM）共六类，比传统模拟噪声更具挑战性，SOTA 噪声‑鲁棒模型仍远未达上限。<br>② 6M 条生成文本、11 种模型、8 领域、11 种对抗攻击、4 种解码策略的统一检测基准，暴露现有检测器在 adversarial/novel‑model 场景下的脆弱。<br>③ 为印尼‑中文构建噪声评估集，分析模型规模 vs 噪声类型的错误关联。<br>④ 经济、商业、供应链领域的多事件序列推理基准，要求模型捕捉时间与逻辑关系；多模型评测显示当前 LLM 在序列推理仍有显著差距。 | NER 标注数据（CoNLL/Yoannet 等）、RAID、ID‑ZH‑MTRobustEval、EconLogicQA、GSM8K、MATH、GSM8K‑extra。 |
| **行为实验、认知模型与解释性** | ⑮ *MacBehaviour: An R package for behavioural experimentation on large language models*<br>⑯ *Interpreting Latent Student Knowledge Representations in Programming Assignments*<br>⑰ *An information‑theoretic model of shallow and deep language comprehension*<br>⑱ *A predictive learning model can simulate temporal dynamics and context effects…* | ① R 包统一接口调用 60+ LLM，支持实验设计、刺激呈现、响应概率记录，用于复现 “声音‑性别关联” 现象。<br>② InfoOIRT 通过信息正则化促使潜在学生知识向可解释维度（代码风格、技能掌握等） disentangle，兼具生成与解释能力。<br>③ 以信息量与处理时间的 trade‑off 构建 shallow‑deep comprehension 模型，解释 N400、P600 及阅读时长。<br>④ 用预测学习的声学预测模型重现大脑对连续语音的时间动态与上下文泛化特征。 | 3 大 LLM（GPT‑3.5、Llama‑2、Vicuna‑1.5）实验；真实学生代码数据集；EEG 读取时间数据集；无标签语音语料（LibriSpeech）与脑-语音对齐数据。 |
| **语言学、句法资源** | ⑲ *Thai Universal Dependency Treebank*<br>⑳ *Using Model‑Theoretic Approaches to Uncover Linguistic Organization*<br>⑲ *Does Dependency Locality Predict Non‑canonical Word Order in Hindi?* | ① 3,627 条泰语 UD 树，提供 transformer‑based 依存解析基准。<br>② 用模型理论（模型‑定理）分析 Kaqchikel、Karuk、Yurok 的复数‑动作标记，展示该方法在语言组织发现上的潜力。<br>③ 实证检验 dependency length 与 Hindi OSV 句序的关系，发现信息可预测性（givenness、surprisal）比依存长度更具决定性。 | Universal Dependencies 框架、Hindi‑Urdu Treebank、Kaqchikel/Karuk/Yurok 语料。 |
| **应用驱动的行业/专业系统** | ① *News Recommendation with Category Description by a Large Language Model*<br>② *UCCIX: Irish‑eXcellence Large Language Model*（低资源语言技术的产业化）<br>③ *CANTONMT: Investigating Back‑Translation and Model‑Switch Mechanisms for Cantonese‑English NMT*<br>④ *MetaReflection: Learning Instructions for Language Agents using Past Reflections*<br>⑤ *Divergent Creativity in Humans and Large Language Models* | ① 用 LLM 自动生成新闻类别描述，提升 MIND 数据集上 AUC 最多 5.8%。<br>② 只用少量爱尔兰语文本在 Llama‑2‑13B 上微调，实现 12% 超越更大模型的性能；提供 IrishQA、MT‑bench。<br>③ 结合 back‑translation 与模型切换，NLLB‑mBART 在 Cantonese‑English 上获得 SacreBLEU=16.8，匹配商业翻译。<br>④ 离线 RL（Meta‑Reflection）使用过去的 self‑reflection 经验构建语义记忆，提升 GPT‑4 基线 4–16.8%。<br>⑤ 用 Divergent Association Task 与大规模人类数据对比，证明 LLM 在语义多样性上已超过普通人但仍低于高创意人类。 | MIND、NLLB‑mBART、Llama‑2‑13B、InfoXLM‑Large、GPT‑4、GPT‑3.5、Claude‑2。 |

> **总体趋势**：  
> 1. **评估体系细化**：从统一的 RAG 评估框架到真实噪声 NER、机器生成文本检测（RAID）再到跨语言实体链接，研究者正把“评测”从单一指标扩展到多维度、真实噪声与跨模态场景。  
> 2. **安全/对齐成为主流**：基于重复的 jailbreak 检测、类级概率再加权、黑盒内容再现（MSR）等方法表明，模型安全与公平已进入系统化阶段。  
> 3. **低资源语言突破**：通过“continual‑training + instruction‑fine‑tuning”、词表扩展不显著、只需少量数据即可在爱尔兰语、罗马尼亚语、泰语等取得显著成绩，预示多语言技术正从“高资源主导”向“通用可适配”转变。  
> 4. **数据与训练策略创新**：Curriculum‑based 数据排序、speculative multi‑sample 解码、零‑样本 tokenizer 转移、层次化话语预训练（DEPTH）等，使得 **同等算力下的模型性能提升** 成为可操作的工程手段。  
> 5. **多模态/工具增强模型**：工具‑使用 LLM（MuMath‑Code）+ 多视角数据增强、图‑到‑代码（Plot2Code）等，展示 “语言+工具” 的组合正解锁更高阶推理与代码生成能力。  

---

## 二、代表性工作深度拆解  

### 1. 统一评估 RAG 的 *Auepora*（论文 [1]）  
- **核心贡献**：首次提出 **统一评估流程（A Unified Evaluation Process of RAG, Auepora）**，系统化度量 **检索**（relevance、recall）与 **生成**（accuracy、faithfulness）两端的指标。  
- **方法细节**：在每个 RAG 基准（如 *RealTimeQA、KILT*）中，分别统计检索输出与生成答案的 **输出‑真实对**，并通过 **交叉对齐** 计算综合分值。  
- **实验**：对比 12 组公开 RAG
