# 2024-09-30 · cs.CL · Part 1/1

> 论文数：64 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑09‑30 cs.CL 每日研究动态报告  
（共 64 篇论文）

---

## 1. 研究热点概览  

| 热点方向 | 代表性论文（序号） | 关键技术/方法 | 主要任务/应用 |
|----------|-------------------|---------------|----------------|
| **① 资源高效的领域/语言适配** | 1、14、18、23、48、62、57 | 域专用持续预训练 + **模型合并**、共享 backbone、**LoRA**、**seed‑guided data mining**、多语言 tokenizer | 金融指令微调、日语凭证 OCR、跨语言/低资源语言（非洲、葡萄牙语医疗） |
| **② 指令微调 / 零样本提示的创新** | 2、3、13、27、31、37、41、44、53、58 | **CTSD**、**UniSumEval**、**Contrastive Preference Optimization (CPO)**、**可读性控制**、**实例自适应 Zero‑shot CoT**、**词级 Intonation**、**任务复杂度数据集** | 机器翻译去重复、摘要评估、翻译偏好对齐、文本简化、文本到语音、数学/常识推理、词义消歧、个性化摘要、图表理解、聚类 |
| **③ 大模型评估与行为分析** | 7、8、9、10、11、12、15、21、28、29、30、36、42、45、46、61、64 | **Consistency Testing (ConTestS)**、**Influence Functions**、**Robust MSA**, **RAG‑based ASAS‑F**, **Transformer + 辅助特征**、**Zero‑shot跨语言情感**、**后训练压缩**、**Reference Trustable Decoding**、**LexEval**、**复制危机**、**Singlish 粒子 disentanglement**、**QAEncoder**、**Ranking‑over‑Scoring**、**Scheherazade**、**Gaussian Concept Subspace**、**FaithEval**、**CRISP** | 语言模型概率一致性、训练样本影响、情感分析鲁棒性、自动评分与反馈、抑郁检测、跨语言情感、模型压缩、低成本任务适配、中文法律评估、实验可复现性、新方言处理、检索‑生成对齐、医学论证评价、数学推理基准、概念表征、上下文忠实度、任务自适应预训练 |
| **④ 多模态 / 视觉‑语言融合** | 22、35、53、55、59、60、63、65 | **BSharedRAG**、**HELPD**、**Diagram 理解测试套件**、**SSR‑Connector**、**Ingest‑And‑Ground**、**Neurosymbolic AI**、**小模型偏好引导**、**LLM‑based 知识追踪** | 电商检索‑生成、视觉‑语言幻觉抑制、图表推理、实体消歧透明化、隐私问答 grounding、可解释归因、偏好学习、知识追踪 |
| **⑤ 伦理、安全、偏见、社会影响** | 19、24、32、33、50、54 | **信念‑基于欺骗框架**、**系统化文献回顾**、**误导信息阻断**、**预测文本性别偏见**、**可调道德立场**、**ESG 文本分类** | 事实‑欺骗区分、在线性别歧视检测、医疗误信息防御、协同写作中的性别偏见、模型道德立场、可持续发展信息抽取 |
| **⑥ 代码/任务复杂度 & 自动化** | 22、38、41、43、44、47、58、62 | **TaskComplexity 数据集**、**多领域西班牙文简化资源**、**西班牙语 WSD 资源**、**语义驱动主题模型**、**iCOPERNICUS**、**KV‑Compress**、**文本聚类为分类**、**Teuken 多语言 LLM** | 编程任务分类、文本简化、词义消歧、主题抽取、个性化摘要评估、长上下文压缩、聚类‑分类、面向欧盟的多语言模型 |
| **⑦ 低资源语言与方言技术** | 23、30、38、39、40、41、56、70（未列出） | **AfriHuBERT**、**Singlish 粒子 disentanglement**、**越南社交媒体词形标准化**、**罗马尼亚攻击语言检测**、**西班牙词义消歧**、**SLIME**（AD 解释） | 非洲语音表示、Singlish 语用粒子、越南文字规范化、罗马尼亚冒犯检测、中文法律、神经网络可解释性 |

> **科普说明**  
> - **持续预训练 (Continual Pretraining)**：在已有的大模型基础上继续使用新领域文本进行训练，以让模型“熟悉”该领域的专业词汇和表达。  
> - **LoRA (Low‑Rank Adaptation)**：只在少量参数上进行微调，保持大模型主体不变，显著降低算力需求。  
> - **RAG (Retrieval‑Augmented Generation)**：在生成答案时先检索外部文档，确保答案基于真实资料。  
> - **KV‑Cache**：Transformer 在生成时保存的键‑值对，用于加速后续的自回归计算，压缩它可以让模型处理更长的上下文。  

---

## 2. 代表性工作详解（按方向分组）

### 2.1 资源高效的领域/语言适配  

| # | 论文标题 | 核心贡献 | 方法亮点 | 任务/实验 |
|---|----------|----------|----------|------------|
| **1** | *The Construction of Instruction‑tuned LLMs for Finance without Instruction Data Using Continual Pretraining and Model Merging* | 首次在 **无指令数据** 前提下构造金融指令微调模型。 | 两步：① 在金融文本上继续预训练；② 将公开的 **指令微调向量** 与 **领域专用向量** 进行 **模型合并**，两者几乎独立，合并后即具备金融指令能力。 | 构建并开源 **日本金融指令 LLM**（nekomata‑14b‑pfn‑qfin‑inst‑merge），实验显示指令能力显著提升。 |
| **14** | *BSharedRAG: Backbone Shared Retrieval‑Augmented Generation for the E‑commerce Domain* | 提出 **共享 backbone** 的 RAG 结构，检索与生成共用同一预训练模型，避免两套模型的知识割裂。 | ① 使用电商专属语料 **持续预训练** 形成 **domain‑specific backbone**；② 在同一 backbone 上分别装配 **LoRA 检索** 与 **LoRA 生成**。 | 在两个电商数据集上检索 **Hit@3** 提升 5%~13%，生成 **BLEU‑3** 提升 23%。 |
| **18** | *1 Trillion Token (1TT) Platform* | 构建面向 **数据共享与收益分配** 的平台，鼓励企业/个人贡献高价值文本数据；实现 **透明利润分成**。 | 通过 **智能合约** 与 **收入追踪**，确保贡献者按比例获益。 | 为大模型数据来源提供新商业模式，促进跨机构合作。 |
| **23** | *AfriHuBERT* | 将 **mHuBERT‑147** 扩展到 **1 226** 种非洲语言（+10 K 小时语音），实现 **跨语言语音识别** 与 **语言识别**。 | **继续预训练** + **跨语言词表**；在 **FLEURS** 基准上 SLID F1 ↑ 3.6%，ASR WER ↓ 2.1%。 | 为 6 億非洲用户提供更友好的语音技术，展示在低资源 ASR 中的竞争力。 |
| **48** | *Adapting LLMs for the Medical Domain in Portuguese* | 首次系统评估 **葡萄牙语医疗 LLM**（ChatBode‑7B、InternLM2）在 **PEFT‑QLoRA** 微调下的表现。 | 对比 **Catastrophic Forgetting** 与 **安全/完整性** 指标，发现 **InternLM2** 最佳，且 **ChatBode‑7B** 在语法上仍有优势。 | 为葡萄牙语医疗助理提供基准，推动多语言医疗模型研发。 |
| **57** | *DoPAMine: Domain‑specific Pre‑training Adaptation from seed‑guided data Mining* | 自动化 **领域数据挖掘**：利用 LLM 生成 **seed**，再在 **Common Crawl** 中抓取真实文本，实现 **规模化领域预训练**。 | 在金融与医疗两大 7B 模型上持续预训练，零样本/5‑样本任务提升 **4‑7%**。 | 为需要专属领域数据的企业提供 **低成本、真实数据** 的解决方案。 |
| **62** | *Teuken‑7B‑Base & Teuken‑7B‑Instruct: Towards European LLMs* | 面向 **欧盟 24 种官方语言** 的多语言 LLM，60% 非英文数据，配自定义 tokenizer。 | 在 **ARC‑EU、HellaSwag‑EU、TruthfulQA‑EU** 等基准上表现优异，示范 **真正的多语言大模型**。 | 为跨语言公共服务（政府、教育）提供本土化模型。 |

#### 共同趋势
- **不再依赖巨量标注指令数据**：① 通过 **模型合并**（论文 1）或 **seed‑guided挖掘**（论文 57）实现领域适配；② **LoRA** 与 **共享 backbone**（论文 14）实现检索‑生成协同；③ **多语言 tokenizer** 与 **非英文预训练**（论文 62）提升跨语言能力。  
- **商业化与开放数据**：**1TT 平台**（论文 18）提出盈利共享机制，为大模型数据生态提供新路径。  

---

### 2.2 指令微调、零样本提示与可解释评估  

| # | 论文标题 | 核心贡献 | 方法亮点 | 任务/实验 |
|---|----------|----------|----------|------------|
| **2** | *Contrastive Token Learning with Similarity Decay for Repetition Suppression in Machine Translation* | 解决 NMT 中 **重复/单调** 现象。 | **CTSD**：基于 **注意力权重** 与 **token 距离** 的对比学习 + **相似度衰减**；同时发布 **电商标题翻译数据集**。 | 在阿里巴巴 8 条多语言站点上线，A/B 测试显示用户点击率与转化率提升。 |
| **3** | *UniSumEval: Towards Unified, Fine‑Grained, Multi‑Dimensional Summarization Evaluation for LLMs* | 首个 **多维细粒度** 摘要评估基准，覆盖 **输入长度、领域** 多种情境。 | 采用 **AI 辅助数据创建**，自动标注 **幻觉文本**，并帮助人工细粒度标注。 | 对 9 种最新 LLM 进行评测，提供 **细致性能画像**。 |
| **13** | *Is Preference Alignment Always the Best Option to Enhance LLM‑Based Translation?* | 系统评估 **CPO**（Contrastive Preference Optimization）在机器翻译中的利弊。 | 发现 **CPO** 在高质量数据上提升对齐指标，但导致 **神经‑词汇指标不稳定**；基线 **单模型生成** 已足够。 | 对比 **SFT** 与 **CPO**，提供 **多指标** 分析，提醒研究者权衡。 |
| **27** | *Analysing Zero‑Shot Readability‑Controlled Sentence Simplification* | 探索 **指令调优 LLM** 在 **可读性‑控制文本简化** 的零样本能力。 | 通过 **不同上下文信息**（任务描述、示例、目标级别）进行 Prompt 设计，评估 **可读性 vs. 语义保持** 取舍。 | 发现模型在 **最低可读性** 目标上表现差，指标误导问题突出。 |
| **31** | *Word‑wise intonation model for cross‑language TTS systems* | 提出 **词级音调模型**，降低 **音节重音位置变异** 对 TTS 影响。 | 采用 **动态时间规整 (DTW) 聚类** 与 **pitch 简化**；可与 **规则‑基或语言模型‑基** 预测结合。 | 在俄语实验验证可迁移至其他语言的 TTS 系统。 |
| **37** | *Instance‑adaptive Zero‑shot Chain‑of‑Thought Prompting* | 通过 **实例自适应**（IAP）改进 **Zero‑shot CoT**，每个问题动态挑选最佳 Prompt。 | 依据 **信息流分析**：Prompt 必须从问题获取语义，推理过程需兼顾直接与间接信息；使用 **Bandit** 机制进行 Prompt 选择。 | 在 **LLaMA‑2/3**、**Qwen** 上的 **数学、逻辑、常识** 任务提升显著。 |
| **44** | *Are Large Language Models In‑Context Personalized Summarizers? Get an iCOPERNICUS Test Done!* | 引入 **iCOPERNICUS** 框架评估 LLM **In‑Context Personalization Learning (ICPL)** 能力。 | 通过 **EGISES** 衡量对 **用户画像差异** 的敏感度，检验 **三类提示**（示例、阅读历史、画像对比）。 | 评测 17 个 LLM，发现 **大多数模型在 richer prompts 下表现下降**，说明真正的个性化仍未实现。 |
| **45** | *Scheherazade: Evaluating Chain‑of‑Thought Math Reasoning in LLMs with Chain‑of‑Problems* | 自动生成 **多步数学推理**（Chain‑of‑Problems）以构造更困难的基准。 | 两种 **前向/后向链式** 生成策略，加入 **随机分支**；在 **GSM8K‑Scheherazade** 上测试。 | 发现 **前沿模型**（除 **o1‑preview**）在链式难度提升时性能急剧下降，验证 **数学推理仍有瓶颈**。 |
| **46** | *Beyond Single Concept Vector: Modeling Concept Subspace in LLMs with Gaussian Distribution* | 将概念向量推广为 **高斯子空间 (GCS)**，提升概念干预的鲁棒性。 | 基于 **线性探针**，学习 **均值+协方差**；在 **情感驱动** 和 **生成流畅度** 任务上展示平衡。 | 为 **概念操控**、**情感 Steering** 提供更可靠的表示。 |
| **61** | *FaithEval: Can Your Language Model Stay Faithful to Context, Even If “The Moon is Made of Marshmallows”* | 新建 **FaithEval** 基准，分别测 **不可回答、矛盾、反事实** 三类上下文的忠实度。 | 采用 **四阶段自动 + 人工验证** 流程，收集 **4.9k** 高质量样例。 | 实验表明 **即便是最先进的模型**（包括商用）在忠实度上仍有显著缺陷，大模型规模并非决定因素。 |

#### 共同趋势
- **细粒度、多维
