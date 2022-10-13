# 2022-10-12 · cs.CL · Part 1/1

> 论文数：53 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑10‑12 cs.CL 研究动态报告  
**共 53 篇论文**（约 13 万字摘要），涵盖医学文本、模型压缩、评估指标、多模态、知识图谱、低资源语言、对话系统、少样本学习、数据集建设等多个前沿方向。以下报告在严格遵循摘要内容的前提下，按主题归类、逐篇概括核心贡献与实验设置，并对整体趋势作出科普式解读，帮助非专业读者快速把握当日学术脉动。

---

## 1. 整体概览  

1. **医学健康 NLP**（4 篇）继续深化对临床文本的可读性、推理与模型专属性。  
2. **模型压缩与鲁棒训练**（5 篇）聚焦 dropout、稀疏化、梯度剪枝等正则手段，力图在保持性能的同时降低参数规模。  
3. **评价指标与元评估**（5 篇）对经典困惑（如 perplexity）进行批判，提出更可靠的质量度量与评估框架。  
4. **多模态与视觉文档理解**（3 篇）利用 CLIP、ERNIE‑Layout 等视觉‑语言预训练，提升 hateful meme、文档信息抽取等任务。  
5. **知识图谱检索与补全**（4 篇）把信息检索+阅读理解引入 KG 完成（IR4KGC），以及时间感知的图卷积（TwiRGCN）。  
6. **低资源/跨语言与多语言**（6 篇）包括非自回归机器翻译、医学专用 MT、零资源语音关键词定位、代码切换 ASR、跨语言语音自然度预测等。  
7. **对话系统长上下文建模**（3 篇）提出利用历史检索或压缩表示（DialoGen、SUMBot、Context‑generation QA）突破传统“最近 k 句”瓶颈。  
8. **少样本/多任务预训练**（5 篇）通过任务前缀、Meta‑learning、跨客户端知识转移等策略提升少样本意图识别与情感分析。  
9. **数据集与资源构建**（7 篇）公开了医药术语、教育问答、Reddit 健康对话、挪威推特 POS、教育多选题等高质量标注资源。  
10. **其他创新**（13 篇）包括形式语义几何、常识推理与知识‑in‑the‑loop QA、历史视角的 NLP 反思等，对理论与方法论均有深度探索。

---

## 2. 主题细分与论文梳理  

### 2.1 医疗健康语言处理  
| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **[1] MedJEx** | 首个公开的 **MedJ**（18 K+ 句子）医药术语标注数据；提出 **MedJEx** 医学术语抽取模型，在 8 个生物医学 NER 基准上提升 6 项指标。 | 两阶段训练：先在 **Wikipedia 超链接** span 数据上学习“词-定义对应”，再在 MedJ 上微调；同时引入 **contextualized masked LM score** 来辨别生僻医学词。 | 在 MedJ 上显著超越 SOTA；跨任务实验显示辅助 Wikipedia 数据提升所有 8 项生物医学 NER。 |
| **[31] RedHOT** | 构建 **RedHOT**（22 K Reddit 帖子）标注语料，标记 **medical claim / experience / question** 以及细粒度的 **Population‑Intervention‑Outcome (PIO)**。 | 首次将 “证据检索” 任务从社交媒体 claim 出发，利用噪声监督训练密集检索模型。 | 医生评审显示检索系统可达 0.70+ AUROC；代码、数据均开放。 |
| **[11] Clinical MT with MMPLMs** | 首次尝试 **Meta‑AI** 大规模多语言模型 (wmt21‑dense‑24‑wide) 在 **完全未见** 的西班牙语‑医学域上进行 **transfer learning**。 | 只使用 **250k** 对齐的临床 EN‑ES 句对，对 **clinical case / term / ontology** 三子任务进行微调。 | 在三个测试集上几乎追平已在预训练阶段见过西班牙语的 NLLB，证明了跨语言、跨域的迁移潜力。 |
| **[49] Clinical Inference BERT** | 在 **UCSF 7500 万** 去标识化临床笔记上训练 **Clinical‑BERT**（Bidirectional Encoder Decoder from Transformers）。 | 引入 **领域专有词汇表** 与大规模临床语料，提升长文档编码与推理能力。 | 在公开临床语言推理基准（概念识别、关系抽取）与内部出院摘要任务上均优于同规模公开模型。 |
| **[18] NICE** | 针对 **entity overshadowing**（高频实体压制语义相关实体）提出 **NICE**：利用 **实体类型信息** 进行迭代上下文加权。 | 通过类型约束削弱频率先验，提升对稀有/语义相关实体的召回。 | 在标准实体链接数据上对 “overshadowed” 子集实现 **+3.2%** F1 提升。 |

**趋势解读**  
- **数据驱动**：MedJ、RedHOT、UCSF 大规模临床语料的公开显著降低科研门槛。  
- **外部知识迁移**：Wiki 超链接、跨语言 MMPLM 等“外部语料”在提升专业术语抽取与医学翻译方面表现突出。  
- **细粒度推理**：从单纯实体抽取到 PIO、类型约束，模型正向利用医学知识结构。  

---

### 2.2 模型压缩、稀疏化与鲁棒微调  
| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **[2] AD‑DROP** | 通过 **自注意力归因分数** 引导 dropout，主动丢弃 **高归因** 注意位置，防止模型在少量数据上过拟合。 | 引入 **Cross‑tuning**；在多任务微调基准上始终提升。 | 在 GLUE、SuperGLUE 等 12 项任务上相对提升 **0.5‑2.0%**。 |
| **[20] Static Model Pruning (SMP)** | 首次证明 **第一阶剪枝**（不伴随 fine‑tuning）即可直接适配下游任务；提出 **新掩码函数** 与 **目标函数**。 | 直接在稀疏化阶段学习任务权重，省去额外的 fine‑tuning 步骤。 | 在 BERT‑Base 上 90% 稀疏度仍保持 **+1.1%** 推理准确率。 |
| **[34] GMP\*** | 重新调优 **Gradual Magnitude Pruning**（GMP），在 **BERT‑Base/Large** 上实现 **SOTA** 或超越二阶剪枝。 | 通过 **学习率、剪枝频率、层级权重** 的细粒度调参，展示基线与复杂方法之间的差距。 | 在 GLUE、SQuAD1.1、CoNLL‑NER 等六项基准上均取得 **+2‑4%** 性能提升。 |
| **[35] Style‑Masked LM (SMLM)** | 将 **文本风格迁移** 重构为 **style‑masked language modeling**，使用 **Explainable Attention** 高效定位风格词。 | 省去生成式解码器，直接在 BERT‑style 预训练框架下完成风格转化。 | 在多个风格迁移数据集（Discourse Manipulation、Sentiment）上与 SOTA 同等或更好。 |
| **[30] SQuId** | 构建跨 65 种语言的 **Speech Naturalness** 预测模型，验证 **跨语言迁移** 在声学质量评估上的可行性。 | 统一大模型一次性学习全部语言特征，显著优于单语基线 50%。 | 在 1M+ 主观评分上实现 **Pearson 0.83**（最高）并对 **零资源语言** 有正向迁移。 |
| **[32] Context‑generation QA** | 两阶段 **closed‑book QA**：先让 LLM 生成 **检索上下文**，再在该上下文上回答；通过对生成上下文的 **边缘化** 抑制噪声。 | 完全**不需要外部知识库**，且不增加可学习参数。 | 在 NaturalQuestions、TriviaQA、WebQuestions 上 **68.6%** 正确率，逼近 open‑book 方法。 |

**趋势解读**  
- **正则化向“知情”方向演进**：AD‑DROP 用注意力归因决定 dropout 位置，SMLM 用注意力解释风格词，显露模型内部信号。  
- **剪枝不再是后处理**：SMP 与 GMP\* 让稀疏化直接成为“训练即压缩”，降低部署成本。  
- **跨语言/跨任务迁移**：SQuId 与 Context‑generation 展示了 **“一模型多语言/多任务”** 的潜力。  

---

### 2.3 评价指标与元评估  
| 论文 | 核心结论 | 方法/实验 |
|------|----------|-----------|
| **[3] Perplexity is Unreliable** | **PPL** 在短文本、重复文本、标点符号等方面表现异常，不能作为通用文本质量度量。 | 系统性实验显示 **(i) 短句 PPL 更高**，**(ii) 重复 span 降低 PPL 稳定性**、**(iii) 标点对 PPL 影响显著**。 |
| **[33] SenseLAMA & SynBERT** | 将 **WordNet** 融入词表扩展为 **sense‑level vocab**，构建 **SenseLAMA** 评估集；发现 BERT 在 sense‑level 事实推断上仍有大量盲点。 | 通过 “词义‑扩展” 让模型在 **cloze** 任务中拥有更大预测空间；实验显示 **SynBERT** 在 9 条语言对的 **0.62** avg. 召回率优于原始 BERT。 |
| **[45] PriMeSRL** | 现行 **Smatch** 已不能精细衡量 AMR 解析质量；提出 **PriMeSRL** 考虑 **predicate sense** 与 **argument propagation**，更贴近人工评估。 | 在两大 AMR 解析器上使用 PriMeSRL，整体 **F1** 下降 5‑7%，但对真实错误有更高惩罚。 |
| **[50] DATScore** | 在 **BARTScore** 基础上加入 **数据增强翻译**（source/ reference 双向 augmentation）并提出 **分数加权/平均** 策略，显著提升机器翻译评价的 **人类相关性**。 | 在 WMT 2021/2022 所有语言对上 **Spearman** 提升 0.02‑0.04，尤其对低资源语言提升更明显。 |
| **[42] Deductive Reasoning of PLMs** | 系统评估 PLM 在 **演绎推理**（逻辑规则）上的泛化能力；发现模型 **不具备稳健的演绎推理**，且微调后产生 **灾难性遗忘**。 | 通过规则合成数据及对抗修改实验，展示 PLM 在简单逻辑任务上 **0–30%** 正确率，微调后对已有知识抹除率高达 **70%**。 |

**趋势解读**  
- **指标自省**：从 PPL、BARTScore 到 Smatch，研究者正审视传统度量的局限性并提供更细粒度、结构化的评估框架。  
- **知识层次评估**：SenseLAMA、PriMeSRL 等工作把**语义层次**或**结构层次**引入评估，推动模型解释性与公平性检测。  

---

### 2.4 多模态与视觉文档理解  
| 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **[6] Hate‑CLIPper** | 首个 **跨模态交互特征矩阵 (FIM)**，基于 **CLIP** 编码器对图片‑文字进行显式交互，提升 hateful meme 检测。 | 通过 **feature interaction matrix** 捕获图文细粒度互依；仅使用简单分类头即可超越人类水平（AUROC 85.8 > 82.65）。 | 在 Hateful Memes Challenge、Propaganda Memes、TamilMemes 三数据集上均刷新 SOTA。 |
| **[17] ERNIE‑Layout** | 在视觉‑文档预训练中加入 **布局知识**：序列化重排、阅读顺序预测、空间感知注意力、区域替换预测。 | **Spatial‑aware disentangled attention** 与 **reading order** 任务让模型显式学习排版结构。 | 在 Key Information Extraction、Document Image Classification、Doc QA 等四大任务上均创 **SOTA**。 |
| **[24] “Back to the Future”** | 从 **历史学** 视角审视 NLP 数据集与模型；通过 **neopron
