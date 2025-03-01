# 2025-02-28 · cs.CL · Part 1/1

> 论文数：63 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑02‑28 cs.CL 当日研究动态报告  

**报告撰写原则**  
- 全文依据论文摘要，未出现的信息不做推断。  
- 专有名词、模型/数据集名称保持英文原样（如 *WebNLG、RAG、LLM‑as‑a‑judge* 等）。  
- 结构分为热点方向、代表性工作、创新方法与技术细节、值得关注的趋势四部分，逐篇给出核心贡献、方法要点、实验任务与数据来源。  

---

## 1. 热点方向概览  

| 方向 | 涵盖论文（篇号） | 主要关注点 |
|------|-------------------|------------|
| **检索增强生成（RAG）与多模态/法律/医疗扩展** | 4 LexRAG、15 GraphCheck、36 PASemiQA、62 Ext2Gen、63 SuperRAG、12 AdaVIB (视觉‑语言)、41 RuCCoD、37 Cohort‑to‑SQL、61 AgroLLM | ① 构建面向法律、半结构化数据、医学、农业等领域的专属 RAG 基准；② 引入多路径推理、布局感知、信息瓶颈等手段提升检索‑生成的真实性与鲁棒性。 |
| **可控/安全生成与幻觉抑制** | 9 JAM、13 ADMP、28 SaRFT、53 NBF、56 Hidden‑Meanings、12 AdaVIB、40 Semantic Volume、50 SCORE | ① 将因果推理、动态安全‑效用偏好、神经屏障函数等融入解码过程；② 通过信息瓶颈、语义体积等度量检测或减轻幻觉；③ 提出系统化的鲁棒性评估框架。 |
| **内部推理、链式思考（CoT）与隐式表征** | 16 LongRePS、34 Latent Memory、35 CODI、44 FANformer、17 TMPC、18 CompSub/LCS、7 Two‑Stage Training、14 Triple Phase、30 Set‑Theoretic Compositionality、31 Multimodal Idiomaticity | ① 通过过程监督、连续空间自蒸馏、周期性建模等提升长上下文、复杂推理的效率与准确性；② 从理论层面解释 Transformer 的两阶段学习或跨语言“相似度”现象。 |
| **多语言、文化多样性与低资源** | 27 WebFAQ、21 Javanese Honorific、29 Arabizi、31 Multilingual Idiomaticity、57 Jawaher、51 Palm、24 Demographic‑Prompting、25 Gender‑Bias DB、39 ECLeKTic、22 Zero‑Shot Dependency | ① 构建大规模多语言检索、问答、成语/谚语、敬语、方言等资源；② 评估 LLM 在跨语言知识迁移、性别/人口属性偏差方面的能力。 |
| **模型可解释性、信念/能力局部化** | 3 Belief Unlearning、32 Capability Localization、47 Author Representations、42 Token‑Level Ensembling、11 RaDME、46 Post‑Training Survey、52 Uncertainty Survey、44 FANformer | ① 通过前向‑后向束搜索辨别错误信念、使用神经元局部化捕获通用能力；② 探索不同词表、隐藏层对下游任务的贡献；③ 系统化回顾后训练与不确定性估计方法。 |
| **专业垂直应用** | 1 Rule‑Based Data‑to‑Text、6 Item‑Difficulty Prediction、8 BERT+BiLSTM Sentiment、41 RuCCoD、54 Llamarine、59 PsychBench、61 AgroLLM、63 SuperRAG、37 Cohort‑SQL | ① 将 LLM/传统模型用于教育评估、情感分析、医学编码、航海、精神健康、农业咨询等真实业务场景。 |

---

## 2. 代表性工作细分  

### 2.1 检索增强生成（RAG）系列  

| 论文 | 贡献 | 方法要点 | 实验/数据 |
|------|------|----------|------------|
| **[4] LexRAG** | 首个面向多轮法律咨询的 RAG 基准，提供 1,013 条 5‑轮对话 + 17,228 条候选法律条文。 | 搭建 **LexiT** 工具包，实现检索‑生成完整流水线；使用 **LLM‑as‑a‑judge** 评估对话质量。 | 多模态法律检索与生成实验显示现有模型在法律对话的检索准确率和法律合规性仍不足。 |
| **[15] GraphCheck / DP‑GraphCheck** | 将声明转化为实体‑关系图，支持多路径、多跳推理的事实核查。 | **DP‑GraphCheck** 通过轻量策略选择在直接提示与全图推理间切换，提高效率。 | 在 **HOVER** 与 **EX‑FEVER** 上取得更高验证准确率且计算成本相对降低。 |
| **[36] PASemiQA** | 首个同时利用文本与关系信息回答半结构化数据查询的 RAG 框架。 | 先生成 **plan** 确定需要检索的文本/关系片段，再用 **LLM agent** 执行遍历抽取。 | 在多个半结构化数据集上实现显著的准确率提升，验证计划驱动的检索‑生成优势。 |
| **[62] Ext2Gen** | “提取‑再生成”统一框架，联合证据选择与答案生成，消除独立压缩模块的需求。 | 通过 **preference‑aligned** 对比学习，使生成过程直接抑制噪声检索，兼容查询改写等检索增强。 | 在噪声检索环境下超越 **Recomp / CompAct / EXIT** 等基线，提升鲁棒性。 |
| **[63] SuperRAG** | 引入 **布局感知图建模**，在多模态文档（文本、表格、图形）中保持结构信息。 | 基于文档布局解析生成多模态图，连接不同块后喂入 RAG 流水线。 | 四个跨模态问答基准显示显著性能提升，证明布局信息对复杂检索‑生成任务的重要性。 |
| **[12] AdaVIB**（视觉‑语言） | 通过 **Variational Information Bottleneck** 动态约束视觉特征流，降低对象幻觉。 | 依据视觉 token 与 LLM 词嵌相似度的平滑度自适应注入噪声。 | 两个对象幻觉基准上显著降低 hallucination，兼容多种 VL‑LLM 架构。 |

### 2.2 可控 / 安全生成  

| 论文 | 贡献 | 方法要点 | 实验 |
|------|------|----------|------|
| **[9] JAM** | 将因果分析嵌入潜在向量，实现 **可解释、可控** 的文本生成。 | 通过 **cause‑effect 关系** 在潜在空间中识别并调节关键向量，配合 **HHH**、毒性、GPT‑4 对齐评测。 | 在多项毒性与伦理指标上比前沿 CTG 方法提升 **22 %**，且计算效率更高。 |
| **[13] ADMP** | 动态调节安全‑效用偏好，解决“角色扮演”场景的安全‑效用权衡。 | 引入 **风险耦合** 概念，依据风险程度自适应切换 **安全** 与 **效用** 偏好；加入 **Coupling Margin Sampling** 检测高风险对话。 | 实验表明在安全指标提升的同时保持原有对话实用性。 |
| **[28] SaRFT** | 首个系统性评估 **角色扮演微调** 对安全性的影响并提出平衡方案。 | 在 **RoleBench** 上训练 95 种角色‑特化 LLM，提出 **Safety‑Aware Role‑Play Fine‑Tuning**。 | 在 **LLaMA‑3‑8B‑Instruct、Gemma‑2‑9B‑it、Qwen2.5‑7B‑Instruct** 上均显著降低违规生成，兼容 LoRA 与全参数微调。 |
| **[53] NBF** | 基于 **神经屏障函数 (Neural Barrier Function)** 的多轮对话安全驱动框架。 | 将对话建模为状态空间，学习 **安全预测器** + NBF 实时过滤潜在危害查询。 | 在多模型多轮 jailbreak 场景下，安全保持率高于传统 **prompt‑filter、对齐** 方法，且保持帮助性。 |
| **[56] Hidden‑Meanings** | 揭示 LLM 能在非语言符号（如 Byzantine 音乐符号）中隐式捕获意义的现象，并用于 **jailbreak**。 | 系统性实验评估 13 种主流模型对 “无意义”序列的解释能力，展示对齐漏洞。 | 在 **GPT‑4o mini** 上使用简单模板即可实现 **0.4** 的攻击成功率。 |
| **[40] Semantic Volume** | 提出 **外部/内部不确定性** 统一度量 **Semantic Volume**，基于嵌入 Gram 矩阵行列式。 | 通过查询/回答扰动后语义空间散度衡量不确定性，无需模型内部访问。 | 在内部/外部不确定性检测任务上均优于现有基线，提供可解释的熵关系解释。 |
| **[50] SCORE** | 构建 **系统化一致性与鲁棒性评估（SCORE）** 框架，量化模型在不同提示、答案排序等扰动下的波动。 | 多次重复同一基准的不同设置，提供 **鲁棒性排行榜**。 | 公开代码，已在 MMLU‑Pro、AGIEval 等基准上展示显著的准确率波动（10 %‑6 %）。 |

### 2.3 推理、链式思考与内部表征  

| 论文 | 贡献 | 方法要点 | 数据/实验 |
|------|------|----------|-----------|
| **[16] LongRePS** | 为长上下文 LLM 引入 **过程监督**（reasoning‑path supervision），提升 CoT 效果。 | **自采样** 生成潜在推理路径，设计专用质量评估，训练模型生成高质量 CoT。 | 在 **MuSiQue**、多语言 QA 长上下文任务上 LLaMA/Qwen 的准确率分别提升 **13.6/3.8** 点，跨域也有显著提升。 |
| **[34] Latent Memory** | 将 **隐式记忆模块 (IMM)** 融入 GPT，提供内部非语言化推理。 | IMM 存
