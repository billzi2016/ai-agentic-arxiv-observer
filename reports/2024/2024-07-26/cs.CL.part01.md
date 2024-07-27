# 2024-07-26 · cs.CL · Part 1/1

> 论文数：28 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑07‑26 cs.CL 研究动态报告**  
（共 28 篇论文，按研究主题归类并逐篇归纳核心贡献、方法、实验对象与实际意义）

---

## 一、热点方向概览

| 主题 | 代表性论文数量 | 关键技术/关键词 |
|------|----------------|-----------------|
| 数据增强与鲁棒性 | 4 | guidance‑based augmentation、retrieval‑augmented NER、噪声学生学习、CycleGAN、对抗噪声 |
| 公平性、偏见与伦理 | 4 | LMs 公平性定义、性别偏见 MT、欧盟语言偏差检测、攻击性语言通用性 |
| 专用数据集与资源构建 | 3 | CORD‑19‑Vaccination、Shakespeare‑Milton 多模态语料、Figure‑seg 图形完整性数据 |
| 对话系统、共情与医问答 | 6 | commonsense‑enhanced 多轮响应、EyeDoctor、WASSA 共情检测、Socialbot+ASP、ECS 多维评估 |
| 医疗预测与临床 NLP | 2 | ClinicRealm 大模型临床预测基准、EyeDoctor（医学问答） |
| 多模态与视觉‑语言 | 2 | Every‑Part‑Matters (EPM) 框架、ChatSchema 多模态信息抽取 |
| 解码与生成策略 | 2 | Adaptive Contrastive Search、Many‑Shot ICL for Molecular Design |
| 大模型持续预训练与提示工程 | 5 | Llama‑3‑SynE、Prompt‑based 过程模型抽取、KG‑Prompt 因果发现、Modular RAG、OfficeBench |
| 语音与跨语言技术 | 3 | DLG‑MoE 代码切换 ASR、语音感知的跨语言声学建模、低资源 ASR CycleGAN |
| 隐私与安全 | 1 | 文档层级差分隐私在 NMT 中的粒度选择 |

从整体上看，**大模型的多场景落地**（医疗、对话、建筑法规、化学设计等）仍是主流；**数据稀缺**、**模型鲁棒性**、**公平性与偏差**是驱动新方法的两大核心动力；**提示工程与模块化设计**正在从“单一检索‑生成”向更灵活的系统架构演进。

---

## 二、数据增强与鲁棒性

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|----------|-----------|
| 1 | **Guidance‑Based Prompt Data Augmentation in Specialized Domains for Named Entity Recognition** | 首次提出**引导式提示数据增强**，通过抽象上下文与句法结构生成多样化句子，保持实体‑上下文关联。 | 采用“抽象化上下文+句子结构”两层指导，生成既有词汇多样性又保句式多样性的训练样本。 | 在专业领域 NER 任务上显著提升模型表现（具体数字未给出），验证了对实体词表和句式的双向扩充效果。 |
| 12 | **Learning Robust Named Entity Recognizers From Noisy Data With Retrieval Augmentation** | 解决 **噪声文本**（拼写错误、OCR 错误）下的 NER，**不依赖金标准文本**。 | 三种检索方式：稀疏词表相似、密集语义相似、自检索任务特定文本；检索后拼接并通过 Transformer 自注意力进行特征融合。 | 在多种噪声 NER 基准（拼写错误、OCR）上实现显著提升；采用 **多视图训练**，推理时不再依赖检索。 |
| 28 | **Improving Noisy Student Training for Low‑Resource Languages in End‑to‑End ASR using CycleGAN and Inter‑Domain Losses** | 在 **极低资源**（≤5 h 标注）情况下，结合 CycleGAN 与 **噪声学生** 训练，显著降低词错误率。 | ① 仅使用外部文本训练 CycleGAN‑inter‑domain‑loss 模型；② 自动超参数调优的 **增强版 CycleGAN**；③ 与噪声学生框架无缝集成。 | 在 6 种非英语语言（Voxforge、Common Voice）上，WER 比基线 teacher ↓20%，比 baseline student ↓10%。 |
| 8 | **The formation of perceptual space in early phonetic acquisition: a cross‑linguistic modeling approach** | 用 **无监督自编码器** 探索婴儿早期声学感知的感知空间形成，聚焦 **上下文‑自由声学信息**。 | 在 English 与 Mandarin 上分别训练，自然语言的上下文被剔除，模拟婴儿仅凭声学输入学习。 | 实验表明，模型在 **本族语与非本族语** 条件下的感知空间相似，支持“普遍聆听”假设，对语言习得理论有贡献。 |

> **趋势提示**：从“纯数据增强”向 **检索‑增强 + 多视图学习** 迁移；在极端噪声或低资源场景下，**跨模态/跨语言的生成模型**（CycleGAN）正成为提升鲁棒性的关键手段。

---

## 三、公平性、偏见与伦理

| 编号 | 论文标题 | 核心贡献 | 方法/实验要点 | 关键结论 |
|------|----------|----------|----------------|----------|
| 2 | **Fairness Definitions in Language Models Explained** | 首次对 **Transformer 架构（encoder‑only / decoder‑only / encoder‑decoder）** 中的公平性定义进行系统梳理并提供 **新 taxonomy**。 | 综述现有公平性概念，搭配实验展示不同定义在实际 LMs 上的表现差异；公开代码仓库。 | 为研究者在特定模型与任务中选择合适公平性度量提供指南，指出定义之间的相互冲突与取舍。 |
| 22 | **The power of Prompts: Evaluating and Mitigating Gender Bias in MT with LLMs** | 调研 **LLM 与传统 NMT** 在英→西、英→加两语种的性别偏见。 | 采用四大公开测试集（包括 WinoMT），比较 LLM（未微调）与 SOTA NMT；探索 **提示工程**（链式思考 + 指令微调）以降低偏见。 | 基础 LLM 偏见更严重；特定提示可将性别偏差降低 **12%**，缩小 LLM 与 NMT 之间的差距。 |
| 15 | **The BIAS Detection Framework: Bias Detection in Word Embeddings and Language Models for European Languages** | 为 **欧盟语言**（多语言）提供 **系统化偏差检测框架**，兼顾语言与地域特性。 | 架构包括多语言词向量与语言模型的偏差检测模块；持续更新代码与数据集（具体细节待后续论文披露）。 | 为政策制定者与技术研发提供跨语言可复用的偏差审计工具。 |
| 19 | **Towards Generalized Offensive Language Identification** | 评估现有 **攻击性语言检测** 系统在 **跨域** 与 **真实业务** 场景下的 **通用性**。 | 设计新基准，回答三大研究问题：① 训练数据/模型的跨域迁移能力；② 采用 LLM Prompt 与传统微调的差距；③ 实际部署的鲁棒性。 | 发现多数系统在 **离线数据集** 上表现良好，但在真实、跨域环境中显著退化，呼吁构建更具 **domain‑agnostic** 的检测方法。 |

> **趋势提示**：公平性研究正从 **概念层面**（定义、taxonomy）向 **实践层面**（提示工程、跨语言检测框架）跃进；**Prompt‑based 微调** 成为快速纠偏的有效手段。

---

## 四、专用数据集与资源构建

| 编号 | 论文标题 | 资源特性 | 构建方法 | 典型应用 |
|------|----------|----------|----------|----------|
| 3 | **Constructing the CORD‑19 Vaccine Dataset** | 30 k 条聚焦 COVID‑19 疫苗的论文，新增语言、作者人口、关键词、主题等列。 | 使用 **fastText** 语言识别、Google Search API 获取作者国家、**YAKE** 提取关键词、LDA 生成主题；部分手工标注 + BERT‑PubMed 微调用于问答与摘要分类评估。 | 适用于 **医学文本挖掘、信息抽取、问答系统** 等疫苗研究方向。 |
| 18 | **Creating an Aligned Corpus of Sound and Text: The Multimodal Corpus of Shakespeare and Milton** | 对 Shakespeare 与 Milton 诗歌进行 **音频‑文本对齐**（行、词、音节、音素层），并提供韵律标注。 | 自动对齐 + 手工校对，构建可视化平台。 | 为 **诗歌朗读、韵律生成、跨模态对齐** 提供基准。 |
| 14 | **Every Part Matters: Integrity Verification of Scientific Figures Based on Multimodal Large Language Models** | 新任务 **Figure Integrity Verification**，并构建 **Figure‑seg** 大规模数据集（图文细粒度对齐）。 | 半自动 pipeline 生成图形分块与对应文本；采用 **MLLM**（如 GPT‑4V）进行对齐、类比推理。 | 促进 **科学图表理解、自动审稿、数据可信度检测**。 |

> **趋势提示**：跨模态、细粒度对齐的 **数据集** 正在快速增长，支撑 **LLM+视觉**、**语音‑文本** 的多模态学习；同时 **行业特化**（医学、建筑法规、文学）数据仍是推动模型落地的关键。

---

## 五、对话系统、共情与医问答

| 编号 | 论文标题 | 任务/场景 | 创新点 | 实验结果 |
|------|----------|-----------|--------|----------|
| 4 | **Multi‑turn Response Selection with Commonsense‑enhanced Language Models** | 多轮对话回复选择 | **SinLG**：Siamese 网络 + PLM + GNN，外部常识图构建子图并通过 **相似度损失** 将 GNN 知识迁移至 PLM。 | 在 PERSONA‑CHAT 两个变体上提升 **准确率**，且在线推理仅使用 PLM，保持效率。 |
| 5 | **A Role‑specific Guided Large Language Model for Ophthalmic Consultation Based on Stylistic Differentiation** | 眼科问诊对话 | **EyeDoctor**：角色感知（医生‑患者）引导 + 动态扩展的疾病知识库；基于 **大规模预训练模型** 微调。 | Rouge‑1 提升 7.25%，F1 提升 10.16%（相较于 ChatGPT），验证角色区分与知识库增广的效益。 |
| 6 | **Towards More Accurate Prediction of Human Empathy and Emotion…** | 文本/对话情感、共情检测（WASSA 2022/2023） | 多阶段改进：① FFNN + 四种句向量；② 类别不平衡抽样；③ 词汇资源增强；④ 集成模型。 | 在情感与共情任务上实现 **显著提升**（具体指标未列），展示了 **特征工程 + 集成** 的有效结合。 |
| 7 | **A Reliable Common‑Sense Reasoning Socialbot Built Using LLMs and Goal‑Directed ASP** | 娱乐聊天（电影、书籍） | **AutoCompanion**：LLM → predicate 转换 + **s(CASP)**（目标导向 ASP）进行常识推理与话题保持。 | 通过真实对话示例证明：① 正确性提高；② 话题连贯与精准度受 s(CASP) 控制；③ 避免跑题。 |
| 10 | **Towards a Multidimensional Evaluation Framework for Empathetic Conversational Systems** | 评估框架 | 引入 **三层评估**：结构维度（3 个共情维度）、行为维度（共情行为类型）、整体维度（共情词典）。 | 在 SOTA ECS 与 LLM 上实验，展示框架可量化评估细粒度共情表现。 |
| 25 | **Many‑Shot In‑Context Learning for Molecular Inverse Design**（虽聚焦化学，却采用对话式交互） | 交互式分子设计 | 结合 **多模态 LLM** 与 **迭代半监督 ICL**：将高质量生成分子加入训练集，并支持文本指令编辑结构。 | 显著提升分子逆向设计的 **成功率** 与 **可解释性**，为科学发现提供易用交互界面。 |

> **整体解读**：  
> 1️⃣ **常识与角色感知**（SinLG、EyeDoctor、AutoCompanion）被视为提升对话质量的关键因素。  
> 2️⃣ **共情评估**从单一指标走向 **多维度、行为层面**，推动公平、可解释的对话系统研发。  
> 3️⃣ **LLM 与外部推理系统（ASP、GNN）** 的协同被证实可以在 **效率** 与 **推理深度** 之间取得平衡。

---

##
