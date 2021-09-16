# 2021-09-15 · cs.CL · Part 1/1

> 论文数：68 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑09‑15 cs.CL 研究动态报告  
（共 68 篇论文）  

---

## 一、热点方向概览  

| 方向 | 代表性论文（编号） | 主要诉求 |
|------|-------------------|----------|
| **生成与解码技术升级** | 1、5、6、8、30、68 | 提升数据‑到‑文本、自动完成、受约束标题、文档层面改写以及不完整查询的 Text‑to‑SQL 能力。 |
| **多语言 / 跨语言模型** | 2、15、35、38、42、51、36、39 | 解决模型容量、词汇分配、跨语言迁移、主题漂移以及低资源语言的生成/检索任务。 |
| **对抗训练、鲁棒性与安全** | 3、18、31、46、50、9 | 降低对抗扰动计算成本、放宽 Mixup 线性约束、探讨负面提示对模型的影响、评估语言模型的语法知识、对抗性文本的可靠性。 |
| **自监督、变分/离散 VAE 与对齐** | 4、17、47 | 通过 Stackelberg 博弈、离散潜变量、监督对比学习提升半监督、风格迁移等任务的表现与可解释性。 |
| **模型压缩、效率与增量** | 22、55、43、41、40 | 通过改进 Feed‑Forward 网络、适配子词表、基于排序的 NAS、流式语音翻译的分段检测、增量 Transformer 的递归实现。 |
| **知识提取、 probing 与解释** | 9、12、13、15、25、26、54、14 | 评估 fine‑tune 后的语言模型语言知识、质量估计、诗歌/文学与语义的长期关联、医学知识库能力、整数嵌入的数学语义、语义极化测度、表示与任务的兼容性、残差/层归一化在 MLM 中的作用。 |
| **任务特设方法与资源** | 10、20、24、28、44、45、58、59、60、61、62、63、64、65、66、67、68 | 低资源 NER、阿拉伯诗歌情感分析、对话情感、翻译质量评估、任务导向对话的 KB 过滤、ontology 匹配、标题 POS 标注、欧式 vs. 超球面嵌入、标注置信度校准、对话状态追踪、RNN‑T 解码压缩、因果设计、批评‑偏好转换、Few‑Shot NER、数据选择‑微调互补、翻译度/翻译体检测、前缀‑SQL 生成等。 |
| **数据集与标注平台** | 39、56、52、53、57、58、41 | 大规模多语言平行文本、完整 OIE 标注平台、全覆盖的实体链接语料、代码文档基准、对比评估套件、新闻标题 POS、流式翻译分段检测等。 |

> **总体趋势**  
> 1. **生成质量与语义忠实度并重**——从传统的注意力解码（论文 1）到跨句子重排的文档级改写（论文 8）以及对约束词的硬性保证（论文 6），研究者正尝试在保持流畅性的同时显著降低“信息缺失”错误。  
> 2. **多语言模型从“统一词表”向“自适应词表+主题适配”转变**——VoCap（35）提出语言‑感知词表容量分配；跨语言迁移（38）表明单语言模型在目标语言上仍可竞争；主题迁移 TableQA（42）则将词表注入与专属生成相结合。  
> 3. **计算成本的系统性削减**——ARCH（3）通过缓存对抗扰动实现最高 70% 计算省时；EfficientBERT（22）聚焦 FFN 优化实现 6.9× 参数压缩；RankNAS（43）把 NAS 任务转为对“好/坏”结构的排序，极大降低搜索代价。  
> 4. **对抗/安全评估进入细粒度阶段**——从对抗 Mixup（18）到对语言模型的 synonym‑based 攻击（46）再到毒性干预的副作用分析（50），社区正从“是否可攻击”转向“何种干预会产生偏差”。  
> 5. **知识与解释的可视化、量化**——Edge‑Probing 在 QA 微调后仍保持稳定（9），而残差/层归一化在 MLM 中的实际作用被重新定位（14）；SWEAT（26）提供了跨语料极化度量，展示了语言模型对社会立场的敏感性。  

---

## 二、重点工作详述  

### 1. 生成与解码的结构创新  

| 编号 | 题目 | 关键贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **1** | *Attention Is Indeed All You Need: Semantically Attention‑Guided Decoding for Data‑to‑Text NLG* | 通过解码时重新利用 Encoder‑Decoder 交叉注意力，显式推断属性是否已被提及，随后对 beam‑hypotheses 重新打分。 | 解释性强的 **semantic‑guided rescoring**；兼容 T5、BART。 | 在 3 大数据集上显著降低语义错误，保持 SOTA 文本质量。 |
| **5** | *Improving Text Auto‑Completion with Next Phrase Prediction* | 引入 **Next Phrase Prediction (NPP)** 作为自监督目标，使模型在部分查询后生成更丰富的短语。 | 中间层 NPP 目标 + 领域特定中间微调。 | 在电子邮件、学术写作两大域的自动完成任务中超越基线。 |
| **6** | *Transformer‑based Lexically Constrained Headline Generation* | 采用 **双向生成（前向‑后向）** 保证给定短语必出现，并提出可控生成顺序的策略。 | 通过在 Transformer 中显式控制生成顺序；在日文新闻语料上实验。 | 与传统 Transformer 方法同等 ROUGE，且生成顺序更佳。 |
| **8** | *Towards Document‑Level Paraphrase Generation with Sentence Rewriting and Reordering* | 首次提出 **文档层面** 改写，使用 **graph‑GRU** 编码句子间的连贯性图，支持句子重写与排序。 | 构造伪文档级平行数据；CoRPG 在 BERTScore 与多样性上领先。 | 自动评估 + 人工评估证明语义保持与多样性提升。 |
| **30** | *End‑to‑End Learning of Flowchart Grounded Task‑Oriented Dialogs* | 将 **故障排除流程图** 作为隐式知识库，使用检索‑增强生成（FloNet）实现零样本迁移。 | 无显式标注的 flowchart‑utterance 对齐；检索‑增强解码。 | 在 FloDial 数据集上实现对未见 flowchart 的零样本能力。 |
| **68** | *Prefix‑to‑SQL: Text‑to‑SQL Generation from Incomplete User Questions* | 把 **不完整用户提问** 视作新任务，构建 **PAGSAS** 基准（124K 前缀），并提出 **SAVE** 评价指标。 | 采用 Curriculum Learning 增量加入缺失 token 数量。 | T5 等强基线仍难突破基准，Curriculum Learning 可提升最高 9% 召回。 |

**趋势解读**：生成任务正从“一次性输出”转向 **交互式、约束式、层次化** 的生成框架；解码过程中的 **可解释信息（注意力、图结构）** 被显式利用以提升语义覆盖率。

---

### 2. 多语言、跨语言与低资源技术  

| 编号 | 题目 | 贡献概述 | 方法要点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **2** | *A Conditional Generative Matching Model for Multi‑lingual Reply Suggestion* | 在回复建议（RS）任务上，提出 **Conditional Generative Matching (CGM)**，在 VAE 框架里加入语言条件先验和混合密度。 | 通过 latent alignment 实现语言区分；变分优化提升多语言表达。 | 相比基线 ROUGE 提升 10%（低资源语言 16%），多样性提升 80%。 |
| **15** | *Can Language Models be Biomedical Knowledge Bases?* | 构建 **BioLAMA**（49K 医学三元组）评估医学 LM 的事实检索能力。 | 按照 5‑shot + 5‑shot 评估；发现模型高度依赖 **模板噪声**。 | 最高 Acc@5 为 18.51%，但大部分预测受模板支配。 |
| **35** | *Allocating Large Vocabulary Capacity for Cross‑lingual Language Model Pre‑training* | 提出 **VoCap** 估算每种语言所需词表容量，并使用 **k‑NN 目标采样** 加速大词表 softmax。 | 兼顾词表规模与预训练速度；公开代码与词表。 | 实验证明跨语言预训练受益且训练速度提升。 |
| **38** | *Cross‑lingual Transfer of Monolingual Models* | 将 **单语模型** 通过域适配转移到英语，证明 **语义信息保留**、**句法在迁移中学习**。 | 同时使用有标签与无标签数据的联合目标；对源语言任务表现出现下降。 | 在 GLUE 上超越原始英文模型。 |
| **42** | *Topic Transferable Table Question Answering* | 针对 **主题漂移** 构建 WikiSQL‑TS / WikiTQ‑TS 基准，提出 **T3QA**：词表注入 + 文本‑to‑text 生成式数据增强 + 逻辑形式重排序。 | 通过 T5/GPT‑2 生成主题专属训练对话。 | 在新基准上实现合理基线，证明主题适配的必要性。 |
| **51** | *When Does Translation Require Context?* | 采用 **MuDA** 框架系统识别需要上下文的翻译现象，评估 14 对语言对的上下文感知 MT。 | 自动标签器 14 种语篇现象；发现现有上下文感知模型改进有限。 | 代码/数据公开，促进 MT 语篇研究。 |
| **36** | *Miðeind's WMT 2021 submission* | 采用 **Transformer‑base** + **back‑translation** 循环，随后 fine‑tune **mBART‑25** 再次生成 back‑translation。 | 双阶段迭代式迁移学习。 | 参赛 WMT 2021（英‑冰）取得竞争成绩。 |
| **39** | *The ELITR ECA Corpus* | 构建 **264k** 文档对、**41.9M** 句对的多语言（506 方向）平行语料。 | 结合机器翻译 + **Bleualign** 自动对齐。 | 为跨语言模型提供大规模金标准。 |

**趋势解读**：  
- **词表与容量的细粒度分配**（VoCap）正成为提升跨语言覆盖的关键。  
- **主题/领域适配**（T3QA、CGM）通过 **数据生成** 与 **词表注入** 有效缓解数据分布偏斜。  
- **低资源评估基准**（BioLAMA、MuDA、PAGSAS）正在聚焦特定知识域的检索与推理能力。

---

### 3. 对抗训练、鲁棒性与安全  

| 编号 | 题目 | 关键发现 | 方法/实验 |
|------|------|----------|-----------|
| **3** | *ARCH: Efficient Adversarial Regularized Training with Caching* | 将对抗扰动 **缓存**（每数个 epoch）并使用 **K‑NN** 采样降低内存；训练时间降低最多 **70%**，且在 NMT、NLU 上表现甚至更好。 |
| **18** | *Adversarial Mixing Policy for Relaxing Locally Linear Constraints in Mixup* | 在 Mixup 的混合系数上加入 **对抗噪声**，放宽严格线性约束；在 5 项文本分类基准上错误率下降最高 **31.3%**（低资源设置 17.5%）。 |
| **31** | *Scope resolution of predicted negation cues* | 两步法（cue 检测 + scope 解析）显示 **LSTM‑only** 模型对 cue 误差最为鲁棒；CRF 与后处理对不准 cue 更敏感。 |
| **46** | *BERT is Robust! A Case Against Synonym‑Based Adversarial Examples* | 人类评估发现 **96‑99%** 的同义词攻击不保留语义；通过 **数据增强** 与 **后处理** 可将成功率降至 <5%。 |
| **50** | *Challenges in Detoxifying Language Models* | 自动毒性指标与人类感知不完全一致；消毒策略虽降低自动分数，却削弱对边缘群体语言的覆盖与整体文本质量。 |
| **9** | *Can Edge Probing Tasks Reveal Linguistic Knowledge in QA Models?* | Fine‑tuned QA 模型的 EP 结果基本不变；在纠正 EP 数据集偏差后才出现预期的知识提升，暗示 **EP 本身受 spurious correlation** 影响。 |

**趋势解读**：对抗技术正从 **全局扰动** 向 **局部、代价低的缓存或系数扰动** 迁移；与此同时，**评估可靠性**（如 EP、毒性度量）受到更多关注，研究者呼吁更严谨的数据与人类标注校准。

---

### 4. 自监督、变分与对比学习  

| 编号 | 题目 | 创新点 | 任务/实验 |
|------|------|--------|-----------|
| **4** | *Self‑Training with Differentiable Teacher* (DRIFT) | 将 Teacher‑Student 视为 **Stackelberg 博弈**，学生为 leader，教师为 follower，利用 **可微伪标签** 与 **可微样本权重** 计算 **Stackelberg 梯度**。 | 在半监督/弱监督分类与 NER 上显著领先。 |
| **17** | *Disentangling Generative Factors in Natural Language with Discrete VAEs* | 使用 **离散潜变量**（而非连续）并强制相互独立，以捕获文本的离散生成因子。 | 在解耦度和风格迁移任务上优于连续/离散基线。 |
| **47** | *SupCL‑Seq: Supervised Contrastive Learning for Downstream Optimized Sequence Representations* | 将 **监督对比学习** 迁移到序列表示；通过 **dropout mask 采样** 生成增强视图，并使用 **supervised contrastive loss**。 | GLUE 各任务显著提升（CoLA +6%、MRPC +5.4% 等）。 |

**趋势解读**：**可微分的学习框架**（DRIFT）以及 **离散潜空间**（Discrete VAE）正被探索以提升模型在 **少标签、可解释性** 方面的表现；**监督对比学习** 进一步证实了“对
