# 2022-09-16 · cs.CL · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑09‑16 cs.CL 每日研究动态报告  
（共 23 篇论文，正文全部依据摘要，未进行任何捏造）

---

## 一、热点方向概览  

| 方向 | 核心议题 | 代表性论文（编号） |
|---|---|---|
| **1️⃣ 可解释/可追溯推理 & 知识‑驱动生成** | 将神经网络的强大表征能力与符号推理的可解释性结合；构建能给出**基于事实的证据树**或**可视化解释**的系统。 | 2、5、8、10、12、22 |
| **2️⃣ 对话系统的自适应与多模态交互** | 在开放域或任务导向对话中，兼顾 **真实性、风格、情感**，并利用 **多模态信息**（如贴图、语音噪声）进行生成或状态跟踪。 | 6、7、11、15 |
| **3️⃣ 少样本/提示学习（In‑Context Learning）敏感性分析** | 探索大模型在 **few‑shot / chain‑of‑thought (CoT)** 场景下的 **鲁棒性、选取策略**，并提出针对敏感预测的过滤/提示技术。 | 1、4、21 |
| **4️⃣ 语言模型内部机制与偏见消除** | 深入剖析 **功能词、代词省略、统计偏差** 对模型表征的影响，提出 **特征子空间** 或 **数据增强** 手段提升鲁棒性。 | 9、13、16、17 |
| **5️⃣ 大规模/跨语言数据集构建** | 通过新语料库（汉语修辞、故事情境、UI 截图、植物名词）提供 **更具挑战性的评测**，推动模型在真实场景中的泛化。 | 3、10、14、19、22、23 |
| **6️⃣ 低资源/弱标注学习** | 采用 **弱监督、半监督、迁移学习** 解决标注成本高的问题，如技能抽取、机器翻译后编辑等。 | 9、20、23 |

> **总体趋势**：2022 年 9 月的 CL 研究正向 **“神经‑符号混合、可解释推理、少样本自适应、跨模态/跨语言、数据驱动鲁棒性”** 四个维度同步演进。多数工作不再仅追求指标的提升，而是强调 **模型行为可审计、对真实使用情境的适配**。

---

## 二、代表性工作详解  

### 1️⃣ 可解释/可追溯推理 & 知识‑驱动生成  

| 编号 | 论文标题 | 关键贡献 | 方法概览 | 任务/实验 |
|---|---|---|---|---|
| **2** | **NELLIE: A Neuro‑Symbolic Inference Engine for Grounded, Compositional, and Explainable Reasoning** | 首个在 **自然语言文本** 上实现 **全程可解释的 entailment‑tree 推理** 的系统；兼顾 **半结构化与纯文本** 两类知识库。 | 将传统 **Prolog‑style** 推理框架的手工规则替换为：① **神经语言模型** 生成候选规则；② **Guided generation** 进行搜索；③ **稠密检索** 提供事实支撑；形成 **proof‑tree**。 | 在公开的推理基准上超越同规模的**Tafjord et al., 2022**系统，同时给出基于文本的解释树。 |
| **5** | **Answering Numerical Reasoning Questions in Table‑Text Hybrid Contents with Graph‑based Encoder and Tree‑based Decoder**（RegHNT） | 将 **表格 + 文本** 混合内容的数值推理表述为 **表达式树生成**，并用 **关系图** 捕捉跨模态对齐。 | ① **Relational Graph** 结合问题、表格、段落三方对齐；② **Encoder** 生成统一表征；③ **Tree Decoder** 递归生成算术表达式。 | 在 **TAT‑QA** 基准上实现 **state‑of‑the‑art** 成绩，显著优于原始 encoder‑decoder 方法。 |
| **8** | **PINEAPPLE: Personifying INanimate Entities by Acquiring Parallel Personification data for Learning Enhanced generation** | 首次构建 **PersonifCorp**（并行的“人物化 ↔ 文字化”句对），并展示 **专门的 seq2seq** 能生成富有 **动画感、创意** 的拟人化句子。 | 1) 收集并自动生成“去人性化”句子形成对齐语料；2) 在此语料上微调 **Transformer**（BART/ T5 等）进行 **personification** 任务。 | 自动与人工评测均表明 **动画性、趣味性** 显著提升；生成多样且富有创意。 |
| **10** | **Possible Stories: Evaluating Situated Commonsense Reasoning under Multiple Possible Scenarios** | 设计 **“同一情境下多种可能结局”** 的评测框架；提供 **4.5K** 题目、**1.3K** 故事文本，覆盖 **反事实、读者情感、虚构信息** 等多维推理。 | 采用 **多选题** 形式：每题候选答案均为相同的候选结局，要求模型在不同情境下选出合适的一个。 | 多模型（PaLM、GPT‑3、CODEX）最高 **60.2%**（未微调）远低于人类 **92.5%**，揭示当前模型缺乏 **情境依赖的常识推理** 能力。 |
| **12** | **Entity‑based Claim Representation Improves Fact‑Checking of Medical Content in Tweets** | 通过 **实体‑关系‑实体** 三元组或最短包含实体的短语，将社交媒体中的 **自然语言医学主张** 转换为 **结构化声明**，从而让现有 Fact‑Checking 模型能够直接迁移。 | 1) 使用 **实体关系抽取** 将推文压缩为 **entity‑relation‑entity**；2) 与现有医学 Fact‑Checking 数据集（如 SciFact）对齐。 | 在多个医学 Fact‑Checking 模型上实验，**整体准确率提升**，证明结构化表征的有效性。 |
| **22** | **ScreenQA: Large‑Scale Question‑Answer Pairs over Mobile App Screenshots** | 首个将 **UI 截图** 与 **跨模态 QA** 结合的 **86k** 题目数据集，提供 **完整答案、短答案、对应 UI 元素 (bbox)** 四种子任务。 | 基于 **RICO** 数据库手工标注；支持 **视觉+文本** 双输入的模型评估；实验验证 **零样本、微调、迁移** 三种设定的可行性。 | 在公开的 **Open‑weight**（BLIP、Flamingo）与 **专有** 模型上进行对比，展示 **跨域迁移**（移动 → 网页）能力。 |

> **科普小结**：这些工作共同的目标是让机器在给出答案的同时，能够**指向**其依据的**事实来源**（例如知识库条目、表格单元、UI 元素），并以 **树形、图形或实体‑关系** 的形式呈现，帮助使用者判断答案的可靠性，降低 **“幻觉”**（模型自行编造）的风险。

---

### 2️⃣ 对话系统的自适应与多模态交互  

| 编号 | 论文标题 | 关键贡献 | 方法要点 | 实验/评估 |
|---|---|---|---|---|
| **6** | **Selecting Stickers in Open‑Domain Dialogue through Multitask Learning** | 首次将 **贴图（sticker）选择** 视作 **多模态对话生成** 任务，提出 **三任务辅助学习**（对话历史、情感、贴图语义）。 | 主任务为贴图匹配；三个 **auxiliary tasks** 分别帮助模型捕捉 **上下文、情感、语义**；使用 **多任务学习** 框架共享编码器。 | 在最新的贴图选择数据集上 **显著提升** 准确率；消融实验证实每个辅助任务均有正向贡献。 |
| **7** | **SF‑DST: Few‑Shot Self‑Feeding Reading Comprehension Dialogue State Tracking with Auxiliary Task** | 提出 **ontology‑free**、**few‑shot** 对话状态跟踪（DST）框架，利用 **self‑feeding belief state**（将历史对话摘要作为输入）提升多轮对话的鲁棒性。 | 1) **自喂 belief state** 作为额外输入；2) 新增 **slot‑gate** 辅助任务，判断槽位是否出现；3) **Few‑shot** 训练策略。 | 在 **MultiWOZ 2.0** 四个语言域的 **few‑shot** 设置下取得 **最佳** 成绩。 |
| **11** | **The Whole Truth and Nothing But the Truth: Faithful and Controllable Dialogue Response Generation with Dataflow Transduction and Constrained Decoding** | 将 **规则‑基** 内容选择（dataflow transduction）与 **神经‑语言模型** 结合，实现 **真实、信息完整且风格受控** 的对话生成。 | ① **Dataflow Transduction**：用声明式规则把对话动作／结果映射为 **上下文无关文法**；② **Constrained Decoding**：在该文法约束下让神经模型生成自然语言。 | 人工评估显示系统在 **流畅性、相关性、真实性** 三维均超越纯规则或纯神经的基线。 |
| **15** | **Adaptive Natural Language Generation for Task‑oriented Dialogue via Reinforcement Learning**（ANTOR） | 首次在 **任务导向对话 NLG** 中引入 **用户理解模型（NLU）** 作为 **奖励函数**，实现对 **语音识别错误、用户词汇水平** 的自适应生成。 | 强化学习框架：奖励 = **NLU 正确解析** 系统生成的句子；使用 **MultiWOZ** 进行模拟实验。 | 在噪声环境和不同用户语言水平下，ANTOR 能生成 **更易被 NLU 正确理解** 的回复。 |

> **科普小结**：对话系统不再仅追求“说得好听”，而是要“说得对”。这些论文通过 **多任务学习、状态自喂、规则约束、强化学习** 等手段，让系统更好地 **理解上下文、情感以及外部环境**，并在生成时保持 **真实、可控制** 的特性。

---

### 3️⃣ 少样本 / 提示学习（In‑Context Learning）敏感性  

| 编号 | 论文标题 | 关键发现 / 方法 | 主要实验 |
|---|---|---|---|
| **1** | **On the Relation between Sensitivity and Accuracy in In‑context Learning** | ① **标签偏差** 会掩盖 ICL 真正的 **敏感度**；② **敏感度** 与 **准确率** 高度负相关。 | 提出 **SenSel**：在 few‑shot 推断时先评估预测对 **扰动** 的敏感度，若敏感则 **abstain**。在 **10** 分类数据集上显著优于 **confidence‑** 与 **entropy‑based** 基线。 |
| **4** | **Text and Patterns: For Effective Chain of Thought, It Takes Two to Tango** | 通过 **反事实提示**（只改动符号/模式/文本）系统性剖析 **CoT** 的成功要素。发现：① **模式** 本身对 CoT 成效贡献不大；② 中间步骤主要作用是 **提示模型复制正确符号**；③ **文本** 为 **模式** 注入常识。 | 在 **PaLM、GPT‑3、CODEX** 三大模型、四个任务上做对照实验，得到上述结论。 |
| **21** | **Psychologically‑informed chain‑of‑thought prompts for metaphor understanding in large language models** | 将 **认知心理学** 中的隐变量（如 *映射关系*、*情感维度*）通过 **CoT 提示** 注入 LLM，帮助模型在 **隐喻理解** 的 **改写任务** 上产生更符合人类推理的答案。 | 在 **GPT‑3** 两个最大规模模型上进行 **隐喻改写** 实验，使用 CoT 提示后 **性能提升**（具体数值摘要未给出）。 |

> **科普小结**：大模型在 **few‑shot** 环境里对 **提示词的细微变化** 极其敏感。研究表明：**对敏感的预测往往错误**，因此可以先过滤；而 **CoT 的中间步骤** 更多是 “**标记**” 而非 “**思考**”。加入 **心理学结构** 的提示还能让模型更好地模拟人类的隐喻推理。

---

### 4️⃣ 语言模型内部机制与偏见消除  

| 编号 | 论文标题 | 研究焦点 | 方法/发现 |
|---|---|---|---|
| **9** | **An Empirical Study of Automatic Post‑Editing** | 数据增强对 **机器翻译后编辑 (APE)** 的影响。 | 1) 高质量 **源‑机器译对** 的人工合成数据比低质量更有效；2) **领域内** 人工数据提升显著，**跨域** 数据会
