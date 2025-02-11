# 2025-02-10 · cs.CL · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑02‑10 cs.CL 每日研究动态报告**  
（共 73 篇论文，约 4.5 万字）  

---

## Ⅰ. 语义细粒度理解与概念推理  

| 论文 | 研究核心 | 方法亮点 | 实验/数据 | 主要结论 |
|------|----------|----------|-----------|-----------|
| **1 Is a Peeled Apple Still Red?** | 首次系统评估 LLM 在**概念组合**（属性继承、出现、取消）上的能力。 | 构建 **CCPT**（12.3K 标注三元组），提出基于认知心理学的 **关系形成模型** 进行生成增强。 | 在 OpenAI o1、GPT‑4 系列等 9 种 LLM 上跑 3 种任务（属性判定、生成、取消）。 | LLM 对“出现”属性的生成仍显弱；所提模型显著提升所有生成任务的准确率。 |
| **2 ConMeC** | 关注 **普通名词隐喻**（如 *desk* 代表“司机”）的检测。 | 造**6K** 句子标注数据集；使用 **Chain‑of‑Thought prompt** 对 LLM 进行隐喻判别；对比 **BERT‑sup** 与 3 其它隐喻数据集。 | LLM（GPT‑4o）在结构化隐喻上可媲美 BERT，但在需要细腻语义推理的实例上仍落后。 |
| **10 Non‑literal Understanding of Number Words** | 研究 LLM 对**数字的非字面**解释（夸张、pragmatic halo）。 | 将 **Rational Speech Act (RSA)** 框架拆解为可测组件；用 **Chain‑of‑Thought** 按 RSA 步骤提示。 | 在人类实验数据上对比 8 大 LLM；发现差异主要在 **推理过程** 而非知识库规模。 | RSA‑驱动的 CoT 提示显著让模型的数字解释更贴近人类。 |
| **34 Large Language Models Meet Symbolic Provers** | 用 LLM 生成 **一阶逻辑（FOL）** 题目并交给符号证明器校验，构造高质量推理数据 **ProverQA**。 | **ProverGen** 框架：LLM‑生成‑验证循环；提供完整中间推理步骤。 | 对 8 大 LLM 进行 zero‑shot 测试，均表现不佳；Llama‑3.1‑8B‑Instruct 微调后在 **in‑distribution** 与 **out‑of‑distribution** 上均提升 8‑12%。 |
| **13 Examining False Positives under Inference Scaling for Mathematical Reasoning** | 揭示在 **pass@N** 评估下，模型常出现“**假阳性**”——答案正确但推理错误的情况。 | 系统化比较 **多模型**、**多难度数据集**、**不同解码策略**；分析 false‑positive 对 **推理时间伸缩** 的影响。 | 发现：①假阳性普遍存在；②采样式推理伸缩并不能消除；③pass@N 评价极易被假阳性误导。 |
| **16 Emergent Response Planning in LLMs** | 通过 probing 表明 LLM 隐层已经编码 **整个响应的全局属性**（长度、结构、内容、置信度等），即“**前瞻性规划**”。 | 在 7 种模型上用线性探针对 hidden states 进行属性回归；分析随模型尺度的变化。 | 规模越大，属性信息越丰富；在生成过程的每一步都可检索到全局计划信息。 |
| **24 SynthDetoxM** | 解决 **多语种文本解毒** 数据匮乏。 | 采用 9 种开源 LLM **few‑shot** 生成并人工校验，构建 **16K** 对 (原句‑净化句) 的平行数据，覆盖德、法、西、俄四语种。 | 在 **MultiParaDetox** 基线上微调后，模型在所有语言上均取得 **+3.2%~+7.5%** F1 增益。 |
| **25 Systematic Outliers in Large Language Models** | 深入分析 **激活/权重/注意力异常值**（outliers）的形成机理。 | 将异常值划分为 **activation、weight、attention** 三类；理论证明其来源于 **self‑attention softmax**。 | 在 4 大 Transformer（GPT‑2、Llama‑2、Mistral、OPT）上验证，去除系统异常值可 **加速收敛 12%** 并提升模型压缩率。 |
| **27 A Survey of Theory of Mind in Large Language Models** | 系统回顾 LLM **Theory‑of‑Mind (ToM)** 能力的评估、内部表征、以及安全风险。 | 分类整理 **行为测评**（问答、情感推理）与 **表征测评**（内部状态捕获）；指出 **欺骗、隐私泄露** 等潜在风险。 | 提出 4 条研究路线：更细粒度的 ToM 基准、可解释的内部表征、对齐安全约束、跨模态 ToM 测评。 |
| **71 From Argumentation to Deliberation** | 在争论语境中构建 **Perspectivized Stance Vectors**，捕捉论者的 **视角化立场** 并量化细粒度(不)一致性。 | 基于 **概念抽取 + 立场预测** 的双层模型，输出每个议题的向量化姿态。 | 在 3 大公开辩论数据集上，实现 **≈12%** 的一致性预测提升，可直接用于冲突调解建议生成。 |

**趋势**：  
- 语义细粒度任务（概念组合、隐喻、数字非字面、法律、专利）正被系统化数据集（CCPT、ConMeC、LegalViz、Patent Novelty）所驱动。  
- **认知模型**（RSA、心理学关系形成）与 **符号推理**（ProverGen）相结合，成为提升 LLM 语义可解释性的关键路径。  
- 对 **错误类型**（假阳性、系统异常、 hallucination）进行结构化分析，为后续 **安全对齐** 提供了量化基准。

---

## Ⅱ. 长上下文处理、效率提升与推理可扩展性  

| 论文 | 核心贡献 | 技术要点 | 实验规模 | 性能提升 |
|------|----------|----------|----------|----------|
| **4 LCIRC** | 通过 **Recurrent Compression** 在不重新训练的前提下突破 LLM 长度限制。 | ①**递归压缩**将历史上下文压缩为可查询向量；②**Query‑Dependent** 只保留与当前查询相关的压缩信息。 | 在 4 大长文档 QA（Legal、Scientific、Finance）数据集上，使用 **GPT‑4o** 作为基座模型。 | 相比原始 4 k token 窗口，**有效上下文长度提升至 64 k**，显著改善 **Exact‑Match** 7.4%~12.3%。 |
| **9 Discourse‑Driven Evaluation** | 将 **话语结构** 作为长文档摘要事实一致性评估的信号。 | 将文档切分为 **Discourse‑Chunks**，利用 NLI 预测句级一致性，然后通过 **话语特征加权** 统一评分。 | 在 **SummEval、QMSum、MultiNews** 等 3 大基准上均超 2.1% ROUGE‑L，F1 提升 3.5%。 |
| **17 DebateBench** | 规模化 **长上下文辩论推理** 数据集（平均 32 k token/发言，1 h/辩论）。 | 包含 **演讲得分、阵营排名** 等多维标签，要求模型进行 **规则学习 + 多发言推理**。 | GPT‑4o、Claude‑Haiku、o1 在 256 条演讲上均 **<45%** 的准确率（显著低于人类 85%）。 | 暴露当前 LLM 在 **跨时段、跨说话者的层次推理** 能力缺口。 |
| **22 FailSafeQA** | 金融领域 **长上下文问答** 的鲁棒性基准，六大扰动（查询/上下文）组合。 | 使用 **LLM‑as‑Judge (Qwen2.5‑72B‑Instruct)** 进行细粒度 **Robustness / Grounding / Compliance** 评分。 | 24 种开源模型测试，最优模型 **Palmyra‑Fin‑128k‑Instruct** 在 17% 情景下出现 **信息捏造**。 | 说明即使拥有 128 k 上限，仍需 **防幻觉机制** 才能在金融任务中可靠。 |
| **39 Scaling Multi‑Document Event Summarization** | 对比 **压缩‑管线** 与 **全文本‑长模型** 两大路径的多文档摘要。 | 使用 Llama‑3.1、Command‑R、Jamba‑1.5‑Mini 等长上下文 Transformer；压缩管线包括 **检索‑层级‑增量**。 | 3 个 100‑文档/摘要的数据集。 | **全文本+检索** 在大多数指标上领先；但 **压缩中间阶段** 在信息保留率上仍有 6%‑9% 优势，提示混合方案潜力。 |
| **49 Exploiting Sparsity for Long Context Inference** | 通过 **Top‑k 稀疏注意力** 在 **1 M token** 级别实现低显存推理（≈16 GB）。 | 在每一步仅关注 **最相关 ≤2%** token；采用 **可调稀疏率** 保证兼容性。 | 在 RULER、AlpacaEval、Open‑LLM‑Leaderboard 上保持 **≥95%** 原始性能。 |
| **50 ReasonFlux** | 通过 **层级模板强化学习** 实现数学推理的显著突破。 | ①构建 **500+ 思考模板库**；②对 **模板序列** 进行 **层级 RL** 优化；③推理阶段 **自适应模板伸缩**。 | ReasonFlux‑32B 在 **MATH** 达 **91.2%**（+6.7% 超 o1‑preview），在 **AIME** 达 **56.7%**（超 o1‑preview 27%）。 |
| **51 OREAL** | 仅用 **二元奖励**（正确/错误）实现 **7B** 模型在 MATH‑500 上 **94.0%** pass@1。 | ①行为克隆正向轨迹；②负样本奖励重塑；③**Token‑level reward model** 聚焦关键推理 Token。 | 与同规模 **Distillation** 方法相比，提升 **≈3.5%**；实现 **小模型高效 RL** 的新范式。 |
| **52 ZPD for In‑Context Learning** | 用 **近端发展区（ZPD）** 框架解释 LLM ICL 的“有帮助示例”效应。 | ①基于 **Item Response Theory** 估计每条样本的 ZPD；②在推理阶段仅对落
