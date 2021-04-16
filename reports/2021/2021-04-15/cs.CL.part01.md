# 2021-04-15 · cs.CL · Part 1/1

> 论文数：71 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑04‑15 cs.CL（计算语言学）每日研究动态报告  

**数据来源**：当天 arXiv cs.CL 分类下的 71 篇论文（标题 + 摘要）。报告全部依据摘要撰写，未加入任何推断或捏造内容。所有专有名词、模型/数据集/方法名称保持原英文形式。

---

## Ⅰ 热点研究方向概览

| 方向 | 代表性关键词 | 主要关注点 | 近期代表论文（编号） |
|------|-------------|------------|----------------------|
| **（1）低资源/跨语言技术** | 多语言翻译、跨语言迁移、少量样本、语言子集、零样本 | 如何在 **标注数据极少** 或 **无平行数据** 的情况下完成任务（机器翻译、语义解析、实体抽取等）。 | 9、19、25、26、42、55、56 |
| **（2）模型鲁棒性 & 偏见** | 性别/政治偏见、对抗攻击、隐私泄露、无监督评估、后处理 | 评估并削减 **模型在性别、政治、健康等敏感维度的偏见**，以及 **对抗攻击** 与 **隐私风险**。 | 29、33、36、58、63、70 |
| **（3）多模态/检索增强** | 检索-生成、知识增强、对话、信息检索 | 将 **检索模块** 与生成模型结合，提升 **事实一致性**、**效率** 与 **可解释性**。 | 3、11、45、67 |
| **（4）预训练模型的任务适配** | 任务‑特定微调、局部/全局稀疏、层次结构、提示学习 | 通过 **结构化输入/输出、稀疏化、层次注意力、提示‑tuning** 等手段，让 **通用预训练模型** 更好服务于具体任务。 | 4、14、15、30、41、61 |
| **（5）数据/评估资源创新** | 自动生成数据、无参考评估、可视化工具、任务‑级基准 | 解决 **数据稀缺** 与 **评价失效** 的根本问题，提供 **合成数据、跨任务评估套件**。 | 39、43、48、71 |
| **（6）语言学习与语言产生的认知视角** | 语言游戏、迭代学习、语义漂移、语言结构学习 | 探索 **语言协议的学习动力学**、**语义漂移的抑制** 与 **语言结构的形成**。 | 7、54 |
| **（7）特定语言/领域专用模型** | 中文纠错、中文多粒度预训练、医学波斯、法律子语言 | 为 **中文、医学波斯、法律英语** 等特定语料构建 **专用预训练模型**。 | 2、4、51、65 |
| **（8）生成任务的规划/组合** | 摘要组合、内容规划、句子排列、实体链 | 通过 **多模型组合、内容规划、句子顺序扰动** 提升 **文本生成** 的多样性、准确性与可控制性。 | 5、10、49、71 |

> **解读**：从整体来看，2021‑04‑15 的论文聚焦在 **“让大模型在资源受限、跨语言、跨领域的环境中更安全、可解释与高效”**，并在 **评估方法**、**偏见检测**、**任务适配** 三条主线并进。   

---

## Ⅱ 代表性工作深度解析  

下面挑选 **每个热点方向中的 1‑2 篇最具代表性的论文**，详细说明其核心贡献、技术要点、实验设置及实际意义。  

### 1️⃣ 低资源 / 跨语言技术  

| 编号 | 论文 | 核心贡献 |
|------|------|-----------|
| **9** | *Low‑Resource Task‑Oriented Semantic Parsing via Intrinsic Modeling* | **创新**：把本体标签（intent/slot）视作 **内在属性**（类型、语言表层），在 **离线+在线** 两阶段构建 “inventory”。训练时将 **utterance + inventory** 送入 seq2seq 预训练 Transformer，使模型直接输出包含本体属性的 **解析框架**。<br>**实验**：在 TOPv2 派生的 10‑样本低资源基准上，EM 提升 **+15% 绝对（44% 相对）**，显著优于复制‑生成基线。<br>**意义**：在极少标注情况下即可快速适配新业务域，降低标注成本。 |
| **19** | *Adaptive Sparse Transformer for Multilingual Translation* | **创新**：提出 **稀疏+自适应子网络**，通过显式学习 **共享 vs 语言‑专用参数**。每次前向只激活与当前语言对对应的子网，保持 **推理成本不变**。<br>**实验**：在 OPUS‑100（100 语言）上，分别在 one‑to‑many、many‑to‑one、zero‑shot 任务提升 **+2.1 / +1.3 / +6.2 BLEU**，且未增加推理时间。<br>**意义**：解决 **负迁移** 与 **计算开销** 双重难题，推动大规模多语言模型实际部署。 |
| **42** | *Zero‑Shot Cross‑lingual Semantic Parsing* | **创新**：构建 **多任务 encoder‑decoder**，仅使用 **英文‑逻辑形式对** 进行监督，同时在每个目标语言上使用 **单语自然语言语料** 进行对齐任务（语言无关的 latent 表示）。<br>**实验**：在多语言语义解析任务上显著超越 **翻译‑基线**，在部分语言甚至接近有监督上限。<br>**意义**：彻底摆脱对平行标注的依赖，实现 **真正的零样本跨语言解析**。 |

### 2️⃣ 模型鲁棒性与偏见  

| 编号 | 论文 | 核心贡献 |
|------|------|-----------|
| **29** | *First the worst: Finding better gender translations during beam search* | **方法**：在 **解码阶段** 对 n‑best 列表进行 **性别特征重排序** 与 **解码时性别约束**（不改变模型或数据），提升 **WinoMT** 上的性别准确率，且无需额外双语数据。<br>**意义**：展示 **推理层面** 也能显著缓解 **性别偏见**，为实际部署提供低成本补丁。 |
| **33** | *Unmasking the Mask – Evaluating Social Biases in Masked Language Models* | **方法**：提出 **All Unmasked Likelihood (AUL)** 与 **AULA**（加入注意力权重），通过 **预测全部 token** 而非仅 mask，克服了 **低预测准确度、上下文噪声、频率偏差** 的缺陷。实验显示 AUL 更准确捕捉 MLM 中的性别、种族等社会偏见。 |
| **58** | *Are Multilingual BERT models robust? A Case Study on Adversarial Attacks for Multilingual QA* | **攻击**：基于 **对抗性插入句子** 对 **MLQA** 系统进行攻击，效果比单语攻击更强（最大 **85%** 性能下降），并发现模型对 **英文/问题语言** 有强偏好。加入攻击样本进行对抗训练可显著恢复性能。 |
| **63** | *Does BERT Pretrained on Clinical Notes Reveal Sensitive Data?* | **安全性评估**：在 **MIMIC‑III** 上训练的临床 BERT，使用 ** probing + 更复杂攻击** 试图恢复 **患者姓名、疾病** 等 PHI。简易 probing 无法直接泄露，但更高级攻击仍有潜在风险，提醒 **模型共享** 必须配套严格的隐私防护。 |

### 3️⃣ 检索增强与知识融合  

| 编号 | 论文 | 核心贡献 |
|------|------|-----------|
| **3** | *Ultra‑High Dimensional Sparse Representations with Binarization for Efficient Text Retrieval* | **技术**：提出 **UHD（超高维）稀疏表示**，直接控制稀疏度并实现 **二值化**，可用倒排索引实现 **高效检索**。采用 **BERT 多层嵌入分桶/合并** 捕获多层次语义。<br>**实验**：在 **MS MARCO** 与 **TREC CAR** 上超过所有已有稀疏模型。 |
| **11** | *Designing a Minimal Retrieve‑and‑Read System for Open‑Domain QA* | **系统**：通过 **文档压缩、索引裁剪、模型蒸馏等 5 项 orthogonal 策略** 把检索‑阅读系统的存储需求降低 **160×**，且在 **边缘设备** 上仍然 **超越纯参数模型** 的准确率。 |
| **45** | *Retrieval Augmentation Reduces Hallucination in Conversation* | **框架**：在对话生成中加入 **神经检索-在环**（检索‑排序‑编码‑解码），显著降低 **事实幻觉**，在两大知识驱动对话基准上取得 **SOTA**。 |

### 4️⃣ 预训练模型的任务适配  

| 编号 | 论文 | 核心贡献 |
|------|------|-----------|
| **4** | *Lattice‑BERT: Leveraging Multi‑Granularity Representations in Chinese Pre‑trained Language Models* | **创新**：在 **字符+词** 双粒度上构建 **lattice 图**，并在 Transformer 自注意力层加入 **lattice position attention**，辅以 **masked segment prediction** 任务。<br>**效果**：在 11 项中文 NLU 任务上平均 **+1.5%**，实现 **base‑size** 模型的 **SOTA**。 |
| **14** | *Integration of Pre‑trained Networks with Continuous Token Interface for End‑to‑End Spoken Language Understanding* | **CTI（Continuous Token Interface）**：把 **ASR** 与 **NLU** 的词表统一，直接将 **ASR 输出的噪声 token** 送入 **NLU**，省去 **Gumbel‑Softmax** 等桥接模块。<br>**实验**：在 **SLURP** 数据集上在 **意图分类** 与 **槽位填充** 均取得 **SOTA**。 |
| **15** | *Span Pointer Networks for Non‑Autoregressive Task‑Oriented Semantic Parsing* | **思路**：把 **帧生成** 从 **文字生成** 变为 **句子 span 预测**（端点 [i,j]），解耦 **长度预测** 与 **语义填充**，实现 **粗‑细层次** 结构。<br>**结果**：在 **TOPv2** 达 **87% EM**，且 **latency‑70%**、**memory‑83%** 相比传统非自回归解析器显著下降。 |

### 5️⃣ 数据与评估资源创新  

| 编号 | 论文 | 核心贡献 |
|------|------|-----------|
| **39** | *Generating Datasets with Pretrained Language Models* | **方法**：利用大型 PLM 的 **生成能力** 零标注构造 **句对数据集**（如语义相似度），随后 **微调** 小模型得到 **高质量句向量**，在多个 STS 基准上超过强基线。 |
| **43** | *Data‑QuestEval: A Referenceless Metric for Data‑to‑Text Semantic Evaluation* | **创新**：为 **Data‑to‑Text** 任务构建 **多模态 Q‑A** 流程，训练合成的 **多模态问答模型** 用作 **无参考评估**，在 **WebNLG** 与 **WikiBio** 上实现 **SOTA** 人类相关性。 |
| **48** | *SummVis: Interactive Visual Analysis of Models, Data, and Evaluation for Text Summarization* | **工具**：提供 **交互式可视化**（词汇/语义层面）帮助研究者定位 **摘要模型的错误模式**（如事实不一致、抽象度不足），并公开 **多模型输出**。 |
| **71** | *A Survey of Recent Abstract Summarization Techniques* | **综述**：系统评估 **T5、Pegasus、ProphetNet** 在 **英、印尼语** Wikipedia 摘要任务上的表现，指出 **覆盖率、密度、压缩率** 是影响 **ROUGE** 的关键因素，并提供 **跨语言迁移** 的实用建议。 |

### 6️⃣ 语言学习与语言产生的认知视角  

| 编号 | 论文 | 核心贡献 |
|------|------|-----------|
| **7** | *Multitasking Inhibits Semantic Drift* | **理论+实验**：证明 **多任务训练** 能在 **latent language policies (LLPs)** 中 **消除语义漂移**，并在复杂策略游戏中提升 **样本效率**。 |
| **54** | *The Effect of Efficient Messaging and Input Variability on Neural‑Agent Iterated Language Learning* | **模拟**：在 **iterated language learning
