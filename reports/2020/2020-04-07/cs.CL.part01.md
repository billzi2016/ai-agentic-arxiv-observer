# 2020-04-07 · cs.CL · Part 1/1

> 论文数：47 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑04‑07  cs.CL 研究动态报告**  
（共 47 篇论文，约 13 主题方向）

---

## 一、当日热点方向概览  

| 方向 | 论文数量 | 研究核心 | 代表性贡献 |
|------|----------|----------|------------|
| **语言模型可解释性 & 表征分析** | 7 | 信息论探测、子词分词、性别偏见、解释可信度 | [1] 信息论探针、[42] 子词 BPE vs Unigram、[11] 性别偏差对抗、[41] 可解释性评估、[46] GAN‑imit‑learning（利用大模型做奖励），[30] QA 表征学习批判，[24] 在线持续学习评估 | 
| **推理与自然语言推断 (NLI) / 语用推理** | 4 | 实体蕴含、暗示与前提、跨语言 NLI 数据 | [2] IMPPRES 语用推断集、[22] KorNLI/KorSTS、[30] 模型对 NLI/QA 数据的学习分析、[33] 多方对话层级 Transformer（用于 QA） |
| **知识驱动生成 & 常识推理** | 6 | 多源知识融合、元学习、生成式 QA、开放域 QA | [3] 多知识源+Meta‑Learning 生成推理文本、[8] 知识融合+语义排序（OpenBookQA、QASC）、[19] 变分 QAG 提升鲁棒性、[46] TextGAIL（GAN‑imit learning）、[45] Graph‑to‑Tree（结构化输出）、[33] 层级 Transformer（对话 QA） |
| **对话系统 & 多轮交互** | 6 | 大规模口语对话数据、说话人感知、状态跟踪、摘要 | [4] Interview 大规模媒体访谈语料、[34] Speaker‑Aware BERT、[26] Context‑&‑Schema Fusion DST、[33] 层级 Transformer（多方对话 QA）、[35] 多注意力显著性估计（摘要）、[23] 窗口式长文本摘要 |
| **机器翻译 & 跨语言学习** | 7 | 无监督/弱监督 NMT、长度约束、视觉辅助、重译 vs 流式 | [13] 跨语言监督提升 UNMT、[14] 自诱导 Curriculum SSNMT、[15] 长度‑约束翻译、[16] 视觉‑同步 NMT、[38] 重译 vs 流式、[40] 动态数据选取‑迭代回译、[6] 图结构在多跳 QA（与检索式 MT 关联） |
| **结构化预测（SQL、关系抽取、NER）** | 9 | Text‑to‑SQL、细粒度实体/关系、跨语言、低资源 | [10] RYANSQL（递归 sketch‑fill）、[31] 加权注意力 GCN（FG‑NET），[32] 双/交叉注意力实体链接、[37] DG‑SpanBERT 长距离 RE、[20] 德语细粒度实体+事件语料、[21] 业务产品 NER/RE、[17] 关系抽取综述与展望、[25] 低成本域适配（Bio NER & Covid‑19 QA）、[45] Graph‑to‑Tree（语义解析） |
| **医学/生物文本处理** | 3 | 多标签医学文本分类、药物反应语料、汉语 G2P | [5] 示例审计 + 零样本序列标注（MIMIC‑III），[39] RuDReC 药物评论语料 & BERT，[12] g2pM 中文多音字基准 |
| **其他新颖任务** | 5 | 句子填空阅读、法律视角仇恨言论、语言建议、词义分解、持续学习 | [9] 中文句子克漏（SC‑MRC），[28] 法律框架的仇恨言论检测，[36] TuringAdvice（情境建议生成），[47] Capsule‑Network 词义分解，[24] CALM 在线持续学习基准 |

> **总体趋势**：  
> 1. **解释性与公平性** 成为主流，研究者不仅评估表征到底“知道”多少，还关注分词、偏见、解释可信度的系统评价。  
> 2. **多源知识融合** 与 **元学习** 被广泛用于提升常识推理与生成质量。  
> 3. **跨语言/低资源** 方案继续突破：借助弱监督、跨语言共享或自监督课程学习，显著提升零资源翻译与 NER。  
> 4. **对话系统** 正从“小规模”转向“大规模真实语料”，并在说话人信息、视觉辅助上取得可观提升。  
> 5. **结构化预测**（SQL、关系抽取、实体链接）朝着 **图‑到‑树**、**注意力‑GCN**、**双/交叉注意力** 方向演进，强调对长距离依赖的建模。  

---

## 二、代表性工作细分（按主题逐篇概述）

### 1. 语言模型可解释性与公平性  

| 编号 | 题目 | 关键方法 | 主要实验 | 结论 |
|------|------|----------|----------|------|
| **[1]** | *Information-Theoretic Probing for Linguistic Structure* | 将探针视为 **互信息** 估计；不限制探针复杂度，只取最高性能探针以得到更紧的 MI 上界。 | 在 **BERT** 表征上对 11 种语言（包括 10 种低资源语言）进行 MI 估计，对比线性、MLP、深层探针。 | 更复杂的探针提供更准确的语言信息度量，挑战了“越简单越好”的传统假设。 |
| **[42]** | *Byte Pair Encoding is Suboptimal for Language Model Pretraining* | 系统比较 **BPE** 与 **Unigram LM** 两种子词分词，对比形态匹配度与下游任务表现（GLUE、机器翻译）。 | 在 **英语** 与 **日语** 两种语言上，使用相同的 Transformer MLM 结构进行预训练并微调。 | Unigram LM 在形态对齐与多数下游任务上匹配或超越 BPE，建议未来预训练倾向采用 Unigram。 |
| **[11]** | *Neutralizing Gender Bias in Word Embedding with Latent Disentanglement and Counterfactual Generation* | **Siamese Auto‑Encoder + Gradient Reversal** 进行语义/性别潜在空间解耦；随后 **Counterfactual Generation** 生成性别转化词向量并几何对齐。 | 在 **WEAT**、**ECT** 等性别偏见评估以及下游任务（核心ference、情感分析）上测试。 | 在去偏的同时保持或提升语义信息，显著优于传统线性子空间投影方式。 |
| **[41]** | *Towards Faithfully Interpretable NLP Systems* | 对 **解释可信度** 的概念化，提出 **三大假设**（faithfulness‑definition、evaluation‑metric、graded‑faithfulness）并提供评估指南。 | 综述现有解释评估方法（梯度、遮蔽、对抗）并对比二值 vs 分级评估。 | 呼吁放弃二值“faithful”概念，采用更细粒度、任务相关的度量，以推动真实可解释系统的研发。 |
| **[30]** | *What do Models Learn from Question Answering Datasets?* | 系统评估 **BERT** 在 5 大 QA 数据集上的 **泛化、鲁棒性、错误容忍** 等维度。 | 通过脱离分布测试、噪声注入、问句变形等实验，发现单一数据集无法覆盖所有挑战。 | 提供了 QA 数据集设计的缺陷诊断，建议构建更具多样性与挑战性的评估集合。 |
| **[24]** | *Evaluating Online Continual Learning with CALM* | 新的 **CALM** 基准：在语言模型任务中交替出现不同语言/领域的流式数据，无显式任务划分。 | 提出 **Gating‑based Products‑of‑Experts** 以及新衡量 **catastrophic forgetting** 的指标。 | 证明在真实流式场景下，显式任务边界并非必要，隐式相似性学习可显著提升持续学习性能。 |
| **[46]** | *TextGAIL: Generative Adversarial Imitation Learning for Text Generation* | 将 **大规模预训练模型** 作为 **奖励函数**（contrastive discriminator），结合 **PPO** 稳定训练的 **GAN‑imit‑learning** 框架。 | 在 **Story Generation、Dialogue Generation** 等条件/无条件生成任务上，与 MLE 基线对比。 | 通过更可靠的奖励信号，提升生成文本的质量与多样性，展示了 GAN 与预训练模型的协同潜力。 |

> **科普说明**：  
> - **探针（probe）**：把已有的语言模型当作特征提取器，训练一个小分类器去预测语法/语义标签；如果小分类器表现好，就说明模型内部隐含了对应信息。  
> - **互信息**：衡量两个随机变量（这里是“表征”和“语言属性”）之间共享信息的量；上文把探针的表现转化为对互信息的估计，从而更客观地度量“模型知道多少”。  
> - **子词分词**：把文本切分成更小的单元（如“un‑##breakable”），不同算法切分方式会影响模型对形态的感知，进而影响下游任务表现。  

---

### 2. 推理、自然语言推断与语用推理  

| 编号 | 题目 | 方法/数据 | 实验重点 | 关键发现 |
|------|------|-----------|----------|----------|
| **[2]** | *Are Natural Language Inference Models IMPPRESsive?* | **IMPPRES**（>25k 语用推理对）+ 评估 BERT、InferSent、BOW 在 **MultiNLI** 上的迁移 | 标量暗示（some→some‑not‑all）与前提触发词（only）在 NLI 中的推理表现 | BERT 能捕获多数语用暗示（如“some”的蕴含），且对否定内部的前提仍保持正确；但仍有未学到的语用推理类型。 |
| **[22]** | *KorNLI and KorSTS* | 将 **English NLI/STS** 训练集机器翻译成 **Korean**（训练）并人工翻译 **dev/test** | 基线模型（BERT‑Korean、XLM）在韩语 NLI/STS 上的表现基准 | 为韩语 NLU 提供首批大规模基准，填补语言资源空缺。 |
| **[33]** | *Transformers to Learn Hierarchical Contexts in Multiparty Dialogue for Span‑based QA* | 三层预训练任务（Token‑LM, Utterance‑LM, Utterance‑Order）+ 多任务 fine‑tune（utterance prediction + span QA） | 在 **FriendsQA** 上对比 BERT、RoBERTa | 层级预训练显著提升对话式问答的定位准确率（+3.8%/+1.4%）。 |
| **[30]**（已在可解释性章节） | 同上 | 同上 | 同上 | 同上 |

> **科普说明**：  
> - **语用推理**（pragmatic inference）指的是根据语言使用的常识（如“some”暗示“not all”）进行的推断，超出字面意义。  
> - **NLI**（自然语言推断）任务要求模型判断一句话是否蕴含、矛盾或中立于另一句，是检验模型“理解能力”的核心基准。  

---

### 3. 知识驱动的生成与常识推理  

| 编号 | 题目 | 知识来源 | 核心模型 | 任务 & 数据 |
|------|------|----------|----------|--------------|
| **[3]** | *Inferential Text Generation with Multiple Knowledge Sources and Meta-Learning* | **ConceptNet**（结构化）+ **搜索引擎自然语言片段** | **Key‑Value Memory Network** 融合多源； **Meta‑learning** 将其他关系当作 meta‑train，目标关系为 meta‑test | 事件推理文本生成（Event2Mind、ATOMIC） |
| **[8]** | *Knowledge Fusion and Semantic Knowledge Ranking for Open
