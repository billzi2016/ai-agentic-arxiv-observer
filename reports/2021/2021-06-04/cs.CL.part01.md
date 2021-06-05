# 2021-06-04 · cs.CL · Part 1/1

> 论文数：41 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑06‑04 cs.CL 日常研究动态报告**  
（共 41 篇论文，约 13 k 字，信息密度高，面向专业与非专业读者）

---

## 一、热点方向概览

| 方向 | 代表性工作 | 关键问题 | 近期趋势 |
|------|------------|----------|----------|
| **对话系统 & 交互评估** | Self‑supervised Dialogue Learning for SCQA、DialoFlow、AIH、Retrieve & Memorize、ERICA、COINS、Improving Computer Generated Dialog | 对话连贯性、信息流动、事实一致性、情感呈现、可解释推理 | ① 引入自监督任务或动态信息流建模提升对话连贯；② 通过历史追溯与自动化评估提升一致性可测性；③ 融合多模态（表情、手势）或显式推理规则来增强人机亲和感。 |
| **语言模型压缩 & 可伸缩** | ERNIE‑Tiny、YOCO‑BERT、Scalable Transformers、BERTTune | 参数规模与推理成本、在多硬件约束下的“一次压缩、随处部署” | ① 采用渐进式蒸馏（任务‑适应、软硬标签）实现高压缩比；② 通过搜索空间与随机自然梯度实现弹性网络结构；③ 在大模型上加入任务感知的微调目标（BERTScore）提升翻译质量。 |
| **跨语言、跨域迁移** | AdvPicker、Cross‑language Sentence Selection、Language Scaling for Universal Suggested Replies、Grounding ‘Grounding’ in NLP | 低资源语言标注稀缺、跨语言表示不一致、数据隐私（地域限制） | ① 对未标注目标语言数据进行对抗式挑选或增强；② 通过多任务、适配器实现“一模型多语言”，并用持续学习缓解灾难性遗忘；③ 结合数据增强与对齐提示提升跨语言检索。 |
| **结构化语言任务（KG、SQL、实体对齐）** | Decoupled Dialogue Modeling & Semantic Parsing for Multi‑Turn Text‑to‑SQL、Knowing the No‑match、Entity Concept‑enhanced Few‑shot RE、NAST（风格迁移） | 对话上下文的显式重写、实体对齐中的悬挂实体、少样本关系抽取的概念支撑 | ① 将对话历史显式重写拆分为两步，实现端到端的高效多轮 SQL 解析；② 引入“悬挂实体检测”提升 Knowledge Graph 对齐鲁棒性；③ 用概念‑句子注意力把实体的隐含概念引入少样本关系抽取。 |
| **公平性、社会影响 & 评估方法** | Towards Equal Gender Representation…、How Good Is NLP?、Annotation Curricula、The R‑U‑A‑Robot Dataset、AgreeSum | 性别/注解者偏差、社会价值评估、标注效率、事实一致性度量 | ① 通过剔除冒犯词、构建性别均衡数据集显著降低模型偏见；② 提出系统化的社会价值评估框架；③ 用“标注课程”降低非专家标注成本；④ 建立检测机器人身份的专用数据集以防“聊天机器人欺骗”。 |

> **总览**：本日的论文聚焦在 **对话系统的连贯性与一致性、模型压缩的弹性与可部署、跨语言迁移的低资源解决方案** 三大热点；同时穿插了 **公平性、社会价值与新评估方法**，显示出 NLP 社区正从“追求更大模型”向“让模型更好、更公平、更易用”转型。

---

## 二、代表性工作深度解读

### 1. 对话系统与交互评估

| 编号 | 题目 | 任务场景 | 方法亮点 | 实验/结果 |
|------|------|----------|----------|-----------|
| **[1]** | **Self‑supervised Dialogue Learning for Spoken Conversational Question Answering** | 口语对话问答（SCQA），需要在对话顺序被扰动时仍保持答案一致性 | 三大自监督任务：*incoherence discrimination*（辨别对话不连贯）、*insertion detection*（检测插入句）、*question prediction*（预估问题），与预训练 SCQA 主任务联合学习 | 在 **Spoken‑CoQA** 上实现 **SOTA**，对话生成更连贯、响应更合适；自监督任务显著提升了模型对话核心指代与局部连贯性的捕捉。 |
| **[6]** | **Conversations Are Not Flat: Modeling the Dynamic Information Flow across Dialogue Utterances** | 开放域聊天生成 | 引入 **DialoFlow**：动态信息流模块 + 三个预训练目标（捕获每句话的语义影响） | 在 **Reddit** 与 **DailyDialog** 上显著超越 **DialoGPT**；提出 **Flow score** 自动评估指标（与人工评分 $r=0.9$），为后续对话质量测评提供新方向。 |
| **[7]** | **Addressing Inquiries about History (AIH)** | 评估聊天机器人 **事实/观点一致性** | 通过自动向聊天机器人提问历史相关的“追问”来诱发潜在矛盾；矛盾检测阶段可使用 NLI 模型或人工 | 在多种开放域聊天机器人上实现 **高相关性** 的一致性评估，评估结果与人工评分高度相关（排名相关系数显著）。 |
| **[18]** | **Retrieve & Memorize: Dialog Policy Learning with Multi‑Action Memory** | 任务导向对话（MultiWOZ 2.0/2.1） | *检索* 模块从训练集合中检索多个候选系统动作；*记忆增强* 多解码器网络基于候选动作生成最终动作 | 在 **系统动作预测** 与 **端到端响应** 两项指标上与 SOTA 持平或略优，且对不平衡动作分布有显著缓解。 |
| **[20]** | **ERICA: An Empathetic Android Companion for Covid‑19 Quarantine** | 疫情期间的情感陪伴机器人 | 对比网页虚拟代理 **Nora** 与实体 Android **ERICA** 的交互体验，重点关注非语言信息（表情、手势） | 实验表明 **Android** 在同理心感知、用户满意度上显著优于纯文本聊天机器人，突显 **多模态** 在情感对话中的价值。 |
| **[29]** | **COINS: Dynamically Generating Contextualized Inference Rules for Narrative Story Completion** | 故事续写（Narrative Story Completion） | 递归框架：<br>① 读取上下文句子；<br>② 动态生成 **推理规则**（显式的因果/时间关系）；<br>③ 用规则指导下一个句子生成 | 在自动与人工评测中均取得比 SOTA 更高的 **连贯性** 与 **常识合理性**，证明 **显式推理规则** 能提升大模型的可解释性与生成质量。 |
| **[30]** | **Improving Computer Generated Dialog with Auxiliary Loss Functions and Custom Evaluation Metrics** | 通用聊天生成（RNN） | 引入 **Maximum Mutual Information (MMI)** 与 **Entropy** 辅助损失，配合自定义评价指标（覆盖对话连贯、信息丰富度） | 在 **BLEU、Distinct‑1/2** 等指标上均有提升，证明辅助损失可在不改变模型结构的前提下提升对话 **多样性与连贯性**。 |

**共性与创新点**  
- **自监督/辅助任务**：[1] 与 [6] 通过额外任务显式捕获对话内部结构；[30] 使用信息论损失提升多样性。  
- **信息流建模**：传统的“平铺历史串”被 **动态信息流**（DialoFlow）或 **检索‑记忆**（Retrieve & Memorize）所取代，显示出对 **话轮之间影响** 的细粒度刻画正成为趋势。  
- **一致性评估**：AIH 通过自动历史追问实现 **低成本、一致性度量**，为聊天机器人质量控制提供了可复制的基准。  
- **多模态/显式推理**：ERICA 与 COINS 通过 **非语言信息** 或 **显式推理规则** 让模型从“黑盒”走向 **可解释、交互友好**。

---

### 2. 语言模型压缩与可伸缩

| 编号 | 题目 | 目标 | 技术路线 | 关键实验 |
|------|------|------|----------|----------|
| **[9]** | **ERNIE‑Tiny: A Progressive Distillation Framework for Pretrained Transformer Compression** | 将 12 层 BERT‑base 压缩至 4 层，并保持性能 | 四阶段蒸馏：① **General Distillation**（通用教师 + 通用数据） ② **General‑Enhanced**（教师换为 fine‑tuned） ③ **Task‑Adaptive**（任务数据） ④ **Task‑Specific**（加入软硬标签） | 在 **GLUE** 上 4‑层 ERNIE‑Tiny 保留 **98%** 性能，中文五任务上 **7.5×** 参数压缩、**9.4×** 推理加速；整体 SOTA。 |
| **[27]** | **You Only Compress Once (YOCO‑BERT)** | 一次压缩，可部署到任意资源限制的设备 | ① 构造 **10¹³** 架构搜索空间；② **Stochastic Nature Gradient** 进行 **exploit‑explore** 平衡的搜索；③ 针对目标约束的 **轻量分布优化**（无需再 fine‑tune） | 在 **GLUE** 上相较同等规模的 SOTA 蒸馏模型 **+2.1%~+4.5%** 准确率提升；训练复杂度 **O(1)**（对 N 种设备一次训练即可）。 |
| **[10]** | **Scalable Transformers for Neural Machine Translation** | 在同一模型内部兼容多尺度（大/中/小）Transformer | 通过 **参数裁剪**（cropping）实现子 Transformer；三阶段训练：① 主体预训练 ② **Word‑level Self‑Distillation** ③ **Sequence‑level Self‑Distillation** | 在 **WMT EN‑DE、EN‑FR** 上表现与单独训练的同规模模型持平，显著降低 **显存/计算** 开销。 |
| **[4]** | **BERTTune: Fine‑Tuning Neural Machine Translation with BERTScore** | 改进 NMT 对 **参考多样性** 的适应能力 | 将 **BERTScore** 软化为可微分的 **训练目标**（三种软预测生成方式） | 在 4 对语言对上 BLEU **+0.58pp**（3.28%） 与 BERTScore **+0.76pp**（0.98%）提升，证明 **语义嵌入评分** 可直接指导翻译模型。 |

**共性与趋势**  
- **渐进式蒸馏**（ERNIE‑Tiny）与 **一次压缩全覆盖**（YOCO‑BERT）展示了 **从通用到任务‑特化** 的逐层知识迁移已成为压缩主流。  
- **自监督/自蒸馏**（Scalable Transformers）通过 **内部子模型共享** 与 **自蒸馏** 消除了多模型训练的冗余，突出现代压缩既要 **高效** 又要 **弹性**。  
- **语义评分作为训练目标**（BERTTune）表明 **评价指标回流**（metrics‑as‑loss）正逐步渗透到模型微调阶段，特别是 **跨语言生成** 场景。

---

### 3. 跨语言、跨域迁移

| 编号 | 题目 | 目标语言/资源 | 方法概览 | 关键发现 |
|------|------|----------------|----------|----------|
| **[8]** | **Language Scaling for Universal Suggested Replies Model** | 多语言（ Outlook 邮件自动回复） | **多任务持续学习** + **语言适配器**；在不同地区数据不能直接共享的限制下，实现 **跨语言迁移** 与 **灾难性遗忘** 的平衡 | 在线实验显示 **CTR** 与 **字符节省** 显著提升，训练成本相较单语言模型 **下降 65%**。 |
| **[16]** | **Cross‑language Sentence Selection via Data Augmentation and Rationale Training** | 低资源语言（Somali、Swahili、Tagalog） | 对噪声平行句子进行 **数据增强**+**负采样**，并加入 **短语对齐提示**（rationale）作为二次目标 | 对比 SOTA MT+检索方案，表现 **持平或更好**；使用对齐提示后在所有语言对上 **一致提升**。 |
| **[17]** | **AdvPicker: Effectively Leveraging Unlabeled Data via Adversarial Discriminator for Cross‑Lingual NER** | 跨语言 NER（无标注目标语言） | 对抗学习框架：编码器从源语言学习实体知识，**Discriminator** 选取与源语言相似的目标语言样本 | 在标准跨语言 NER 基准上 **显著超越** 现有 SOTA，且 **不依赖外部资源**（词典、MT）。 |
| **[11]** | **Knowing the No‑match: Entity Alignment with Dangling Cases** | 知识图谱跨库对齐（存在无法匹配的实体） | **多任务学习**：同时做实体对齐与 **悬挂实体检测**（基于最近邻距离的三种判别） | 检测并剔除悬挂实体后，对齐 **准确率提升**；悬挂检测本身也能反馈对齐模型的鲁棒性。 |
| **[24]** | **Annotation Curricula to Implicitly Train Non‑Expert Annotators** | 众包/公民科学标注 | 将标注实例按照 **学习曲线** 排序（从易到难），使用 **启发式/交互式模型** 生成排序 | 实验表明 **标注时间显著下降**，质量保持 **高水平**；为低成本数据收集提供新思路。 |

**共性**  
- **对抗/选择式学习**（AdvPicker）与 **数据增强 + 对齐提示**（Cross‑language Sentence Selection）均突出 **在无标注目标语言下通过“挑选”或“强化”源语言知识**。  
- **多任务/持续学习**（Language Scaling, Annotation Curricula）帮助 **共享知识** 的同时控制 **灾难性遗忘**，与跨语言模型的 **地区数据孤岛** 问题高度契合。  
- **悬挂实体检测** 体现了 **实体对齐不应强行“一对一”，而是要显式建模“不匹配”**，对知识图谱合并有重要启示。

---

### 4. 文本生成、风格迁移与属性抽取

| 编号 | 题目 | 任务 | 创新点 | 实验亮点 |
|------|------|
