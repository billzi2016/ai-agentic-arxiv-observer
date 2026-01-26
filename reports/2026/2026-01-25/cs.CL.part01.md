# 2026-01-25 · cs.CL · Part 1/1

> 论文数：32 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑25  cs.CL（计算语言学）每日研究动态报告**  
（共 32 篇论文，依据摘要信息撰写，未进行任何捏造）

---

## 一、当天的热点方向概览

| 方向 | 涉及论文（编号） | 关键议题 |
|------|------------------|----------|
| **1. 多语言 & 低资源语言建模** | 2、3、10、15、24、30 | 资源高效的单语模型、跨语言对齐、低资源语言偏见、语言多样性采样、在计算受限情况下的推理 |
| **2. 长上下文、检索增强与记忆优化** | 4、9、30、31、32 | KV 缓存削减、结构化图检索、查询‑条件软压缩、跨平台公共舆情融合、状态表示对动态推理的影响 |
| **3. 可解释性、伦理 & 社会价值** | 1、7、10、17、18、22、23 | 极端主义情感传播、无监督道德抽取、低资源语言性别偏见、采样多样性‑稳定性权衡、结构信息的学习与利用、临床解释框架 |
| **4. 多模态与视觉推理** | 6、23、24 | 视觉隐喻识别、文化常识知识图谱、在小模型上通过语义多样性探索推理策略 |
| **5. 生成文本可控 & 任务特化微调** | 12、13、15、16、19、20、21、32 | 注视‑导向可读性控制、跨视图异常检测、函数调用数据多样性、情感聚焦治疗链式思考、并行长程研究代理、生成式 NER、基于 Shapley 的 LoRA 参数分配、状态设计对动态推理的影响 |
| **6. 应用驱动系统（翻译、信息抽取、质量评估等）** | 14、25、26、27、28、29 | 小型意英翻译模型、中文倦怠检测、机器翻译质量对比、工资单数值推理、姓名地址结构化、网页语言识别基准 |

---

## 二、代表性工作细分与核心贡献

### 2.1 多语言 & 低资源语言建模

| 编号 | 论文标题 | 研究对象 | 主要创新 |
|------|----------|----------|----------|
| **2** | **UrduLM: A Resource‑Efficient Monolingual Urdu Language Model** | 乌尔都语（约 2.3 亿使用者） | - 采集 33 GB 高质量乌尔都语语料；<br>- 设计 BPE 分词器，降低 20‑30% 令牌化开销；<br>- 预训练 100 M 参数 **decoder‑only** 模型；<br>- Few‑shot 评测中，在情感分类上达 66.6% 准确率、语法纠错 BLEU>30，效果相当于 30 倍参数的多语言模型。 |
| **3** | **Align to the Pivot: Dual Alignment with Self‑Feedback for Multilingual Math Reasoning** | 多语言数学推理（尤其低资源语言） | - 将模型的 **主语言** 设为“枢轴”，先把问题翻译成该语言；<br>- 用枢轴语言的推理答案对目标语言的推理过程进行自监督反馈；<br>- 不依赖外部奖励模型，兼具翻译与推理对齐，实验显著提升跨语言数学解题能力。 |
| **10** | **Cross‑Lingual Probing and Community‑Grounded Analysis of Gender Bias in Low‑Resource Bengali** | 孟加拉语（低资源） | - 多种偏见抽取手段（词典、分类器、翻译对比、GPT 生成）对比；<br>- 现场调研（农村、低收入社区）提供真实语境；<br>- 发现英文偏见检测框架在孟加拉语上受语言与文化差异限制，强调社区驱动的本地化方法。 |
| **15** | **Linguistic and Argument Diversity in Synthetic Data for Function‑Calling Agents** | 功能调用（function‑calling）代理的训练数据 | - 通过优化 **通用多样性度量**（覆盖查询语言和参数空间）自动生成多样化合成数据；<br>- 与最先进基线比较，在 BFCL 基准上提升 7.4% 准确率，且保持生成正确性。 |
| **24** | **SD‑E²: Semantic Exploration for Reasoning Under Token Budgets** | 小模型（3‑B）在复杂推理任务中的探索效率 | - 引入 **语义多样性奖励**（基于冻结句向量的覆盖度与两两不相似度），与答案正确性、效率共同优化；<br>- 在 GSM8K 上比同尺度基线提升 27.4% 以上，发现平均 9.8 种语义不同的解题策略。 |
| **30** | **Rethinking Soft Compression in Retrieval‑Augmented Generation: A Query‑Conditioned Selector Perspective** | 检索增强生成（RAG）软压缩 | - 将编码器从“全压缩”改为 **查询‑条件信息选择**（decoder‑only selector）；<br>- 用大规模难度分层合成 QA 数据进行 curriculum learning；<br>- 与非压缩基线同等或更好性能，计算/延迟降低 33.8‑84.6%。 |

> **共性**：所有工作都围绕**资源受限**（语言、算力或上下文）进行方法创新，强调**自监督/无监督**或**轻量化**的技术路线，以期在低资源场景下实现可竞争的性能。  
> **差异**：2 与 3 侧重于 **模型内部对齐**（语言与推理），10 关注 **社会偏见的本地化评估**，15 与 24 则把 **数据多样性与探索策略** 视为提升模型能力的关键，30 通过 **查询‑条件选择** 重新定义了检索压缩的目标。

---

### 2.2 长上下文、检索增强与记忆优化

| 编号 | 论文标题 | 研究对象 | 关键技术 |
|------|----------|----------|----------|
| **4** | **S³‑Attention: Attention‑Aligned Endogenous Retrieval for Memory‑Bounded Long‑Context Inference** | 多文档/长文本推理的显存限制 | - 使用 **稀疏自编码器** 将 KV 投影映射为离散特征 ID；<br>- 在 CPU 上构建倒排索引，仅保留 **top‑k 关键证据跨度**，完全放弃 KV 缓存；<br>- 实验显示在统一 LongBench 预算下，S³‑Hybrid 与全上下文推理差距极小。 |
| **9** | **HyperGraphPro: Progress‑Aware Reinforcement Learning for Structure‑Guided Hypergraph RAG** | Graph‑RAG（结构化检索） | - **超图检索** 同时考虑语义相似度与图连通性；<br>- **进度感知的 stepwise RL** 为每一步提供密集奖励（依据中间推理进度），克服仅靠最终奖励的稀疏性；<br>- 在多跳 QA 基准上提升准确率与生成质量。 |
| **30** | **Rethinking Soft Compression in Retrieval‑Augmented Generation: A Query‑Conditioned Selector Perspective** | RAG 软压缩 | 见上表 2.1（同属检索增强），强调 **查询‑条件信息选择** 取代全压缩。 |
| **31** | **Multi‑source Heterogeneous Public Opinion Analysis via Collaborative Reasoning and Adaptive Fusion** | 多平台（文字、视频）舆情分析 | - 跨平台协同注意力对齐语义，同时保留源特征；<br>- 分层自适应融合自动调节不同模态/平台权重；<br>- 支持 OCR、ASR、视觉情感分析的多模态抽取，显著提升话题聚类与情感 F1。 |
| **32** | **State Design Matters: How Representations Shape Dynamic Reasoning in Large Language Models** | 动态推理（顺序决策） | - 系统性实验比较 **状态粒度**（长文本 vs summary）、**结构**（自然语言 vs 结构化 JSON）与 **空间 grounding**（文本 vs 图像/地图编码）对多任务表现的影响；<br>- 发现自然语言 Summary 最稳健，结构化编码对代码能力强的模型有利，**构造过程本身** 带来的空间推理提升尤为重要。 |

> **共性**：针对 **记忆/显存瓶颈**，这些工作均尝试 **在推理阶段动态检索或压缩信息**，而不是在训练时一次性编码全部上下文。  
> **差异**：4 通过 **稀疏特征 + CPU 索引** 完全抛弃 KV；9 引入 **结构感知的超图** 与 **进度奖励**；30 把 **选择** 机制搬到 decoder；31 在 **多模态跨平台** 场景中融合检索与 LLM 推理；32 则从 **状态表示层面** 探索对动态推理的根本影响。

---

### 2.3 可解释性、伦理 & 社会价值

| 编号 | 论文标题 | 研究对象 | 核心贡献 |
|------|----------|----------|----------|
| **1** | **Beyond the Rabbit Hole: Mapping the Relational Harms of QAnon Radicalization** | QAnon 极端化过程中的亲友情感影响 | - 采集 12 747 条 r/QAnonCasualties 社区叙事；<br>- 使用 **BERTopic** + LDA 绘制激进化轨迹与 6 种人格原型；<br>- 通过 LLM‑辅助情感检测与回归，将人格原型映射到 **具体情绪伤害**（如愤怒‑厌恶 vs 恐惧‑悲伤）。 |
| **7** | **Unsupervised Elicitation of Moral Values from Language Models** | 预训练语言模型中潜在道德推理 | - 提出 **Internal Coherence Maximization (ICM)** 算法，无需标注即可抽取道德判断；<br>- 在 NormBank、ETHICS 基准上优于所有已标注模型；<br>- ICM 生成的标签用于微调后，可媲美或超越人工标注质量，且显著降低种族、经济地位、政治偏见错误率（降幅 > 50%）。 |
| **10** | **Cross‑Lingual Probing and Community‑Grounded Analysis of Gender Bias in Low‑Resource Bengali** | 孟加拉语性别偏见 | - 多方法抽取性别偏见（词典、分类、翻译对比、GPT 生成）；<br>- 两次田野调研提供真实语境验证；<br>- 证明英文‑中心的偏见检测框架在孟加拉语上失效，呼吁 **本地化社区驱动** 的偏见检测。 |
| **17** | **D‑Models and E‑Models: Diversity‑Stability Trade‑offs in the Sampling Behavior of Large Language Models** | LLM 采样概率的多样性与稳定性 | - 将模型分为 **D‑type**（高变动、低任务对齐）和 **E‑type**（稳健、任务对齐好）；<br>- 在代码生成、推荐等任务上系统评估两类模型的 **多样性‑可靠性** 权衡；<br>- 为实际部署提供 “何时选 D‑model，何时选 E‑model” 的指导原则。 |
| **18** | **On the Emergence and Test‑Time Use of Structural Information in Large Language Models** | LLM 对抽象结构的学习与利用 | - 通过专门构造的语言结构转换数据集，检测模型是否学习 **结构信息**；<br>- 发现在 **复杂推理** 任务上结构学习出现，但 **测试时的结构化生成** 仍受限。 |
| **22** | **A Monosemantic Attribution Framework for Stable Interpretability in Clinical Neuroscience Large Language Models** | 临床神经科学 LLM 的可解释性 | - 构建 **单义嵌入空间** 与层级解释框架，显著降低不同 attribution 方法之间的方差；<br>- 输出稳定的输入层级重要性分数，为阿尔茨海默病等诊断提供可信解释。 |

> **共性**：这些工作均关注 **模型行为的社会价值或安全性**，并尝试 **在无需大量标注的情况下** 挖掘或评估潜在的伦理风险。  
> **差异**：1 以 **社会网络叙事** 为数据源，聚焦 **亲友情感伤害**；7 提出 **无监督抽取** 道德标签并提升公平性；10 与 **田野调研** 结合，凸显 **语言‑文化特异性**；17 聚焦 **采样统计特性**，为系统选型提供经验法则；18 关注 **结构信息的显性‑隐性差距**；22 将 **单义嵌入** 用于 **医学** 场景的解释。

---

### 2.4 多模态与视觉推理

| 编号 | 论文标题 | 研究对象 | 亮点 |
|------|----------|----------|------|
| **6** | **A Computational Approach to Visual Metonymy** | 视觉转喻（图像隐喻） | - 首次提出 **视觉转喻** 的计算框架，结合大
