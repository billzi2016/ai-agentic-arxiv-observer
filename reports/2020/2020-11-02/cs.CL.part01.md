# 2020-11-02 · cs.CL · Part 1/1

> 论文数：38 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑11‑02 cs.CL 研究动态报告**  
*共 38 篇论文（第 1/1 部分）*  

---

## 一、热点方向概览  

| 序号 | 主题 | 关键论文（代表） |
|------|------|-------------------|
| 1 | **多轮/多模态对话与视觉问答** | 1. *Reasoning Over History: Context‑Aware Visual Dialog* |
| 2 | **机器翻译安全、持续学习与低资源预训练** | 2. *Targeted Attack on Black‑Box NMT*、4. *Catastrophic Forgetting in Continual NMT*、22. *Emergent Communication Pretraining for Few‑Shot MT*、30. *Zero‑shot Multilingual SLT* |
| 3 | **低资源语言资源建设** | 3. *IndoLEM & IndoBERT*、5. *Liputan6*、33. *Ottoman Turkish HTR*、34. *Amharic Semantic Models* |
| 4 | **语义解析、语义表示与常识推理** | 7. *Seq2Seq learns Reflexive Anaphora*、13. *PERIN*、14. *ACP graph for CommonsenseQA*、17. *COSMO*、19. *Survey of Context‑Dependent Semantic Parsing* |
| 5 | **信息检索与深度模型行为分析** | 9. *ABNIRML*、11. *Influence Patterns in BERT* |
| 6 | **文本摘要、生成与评估** | 5. *Liputan6*、8. *Meeting Summarization & Jargon*、28. *Biased TextRank*、31. *Question‑Specific Rewards*、32. *TWR‑VAE*、38. *BERT‑flow* |
| 7 | **模型可解释性、细粒度表现与评估方法** | 11、23、36、37 |
| 8 | **主动学习与标注效率** | 15. *Reducing Confusion in Active Learning for POS Tagging* |
| 9 | **结构化语义与跨框架映射** | 21. *Comparison by Conversion: UCCA ↔ STREUSLE* |
| 10| **语音与跨语言任务的统一建模** | 12. *Dual‑decoder Transformer (ASR+ST)*、18. *Lattice‑Transformer for SLU*、16. *Context‑Aware Cross‑Attention for NAT* |

> **总体趋势**：  
> 1. **跨模态对话** 与 **多轮推理** 正在从单轮 VQA 向能够记忆对话历史的模型迁移，核心技术是把 **控制状态** 加入注意力机制（CAM）。  
> 2. **安全与鲁棒性** 逐渐受到关注，尤其是 **黑盒攻击** 通过微量数据污染即可显著改变高质量 NMT 系统的输出。  
> 3. **低资源语言** 的数据集与预训练模型正快速增多（印尼语、阿姆哈拉语、奥斯曼土耳其语），推动了非英语 NLP 的生态平衡。  
> 4. **语义解析** 正从单句图结构扩展到 **上下文依赖**、**跨语言**、**常识** 场景，图‑语言混合表示（AMR + ConceptNet、Permutation‑invariant PERIN）成为热点。  
> 5. **模型解释** 方向不再局限于注意力可视化，出现了 **信息流 Influence Patterns**、**距离‑基聚类**、**细粒度表现对比** 等更系统的分析框架。  
> 6. **生成模型的评估与降噪**（如 TextRank、VAE、BERT‑flow）在摘要、问答、机器翻译等任务中被细致审视，强调 **语义一致性** 与 **训练目标对齐**。  

---

## 二、代表性工作深度解读  

### 1. 多轮视觉对话  
- **论文**：*Reasoning Over History: Context‑Aware Visual Dialog*  
- **核心贡献**：在强大的 **MAC network** 上加入 **Context‑aware Attention and Memory (CAM)**，使模型能够在每轮问答中检索并利用先前对话的 **control states**。在 **CLEVR‑Dialog** 上实现 **98.25%** 的准确率，较前沿提升 **30% 绝对值**。错误分析显示对 **指代消解** 有显著改进。  
- **技术要点**：  
  - 将历史对话的控制向量视作可查询记忆；  
  - CAM 通过额外的注意力层动态决定本轮所需的推理路径；  
  - 与原 MAC 的 **模块化推理步骤** 完全兼容。  
- **意义**：提供了将 **单轮 VQA** 迁移到 **多轮对话** 的通用范式，对后续视觉对话、机器人交互等任务具有示范价值。

### 2. NMT 安全与持续学习  
- **Targeted Attack on Black‑Box NMT (论文 2)**  
  - **攻击思路**：在训练阶段对公开的并行语料进行 **微量中毒**（≤0.006%），利用网络爬取的网页插入专门构造的错误句对。  
  - **实验场景**：从 **scratch training** 与 **pre‑train & fine‑tune** 两种主流训练流程均可触发 **>50%** 的目标攻击成功率。  
  - **防御讨论**：提出数据清洗与异常检测等对策，提醒产业界对 **大规模公开语料** 的信任风险。  

- **Catastrophic Forgetting in Continual NMT (论文 4)**  
  - **研究视角**：从模型 **模块**（编码器/解码器子层）与 **参数（神经元）** 两层次分析遗忘根因。发现 **通用域** 知识主要集中在 **特定模块**（如底层编码层），而 **新域适应** 依赖另一些模块。  
  - **实验覆盖**：多语言对（英‑德、英‑法等）与多领域（新闻、口语）验证，结果在不同条件下保持一致。  

- **Emergent Communication Pretraining for Few‑Shot MT (论文 22)**  
  - **创新点**：首次在 **referential games** 中让模型通过 **图像‑语言** 交互自行发展“语言”，随后作为 **adapter** 接入 NMT。  
  - **效果**：在 **500** 与 **1000** 训练实例的少样本场景下，BLEU 增幅 **59–147%** 与 **65–197%**（相对于纯 RNN 基线）。  
  - **附加贡献**：提出 **最大‑后验推断正则化** 与 **自适应层**，显著抑制 **catastrophic forgetting**。  

- **Zero‑shot Multilingual SLT (论文 30)**  
  - **方法**：在 **MultiNMT** 框架中为每种语言使用独立的 **Encoder‑Decoder**，并加入 **Adapter** 将 **speech encoder** 融入该结构，实现 **零资源** 跨语言口语翻译。  
  - **实验**：四语言（英、德、法、荷）上，BLEU 与 **双语基线相差 ≤0.2**，且 **Adapter** 可提升 **+6 BLEU**（相对 MultiSLT 基线）~**+1 BLEU**（端到端基线）。  

### 3. 低资源语言资源建设  
- **IndoLEM & IndoBERT (论文 3)**  
  - **数据**：七任务 **IndoLEM**（形态、句法、语义、篇章层面），覆盖 **200M** 印度尼西亚语使用者。  
  - **模型**：基于 **BERT** 结构的 **IndoBERT**，在 **IndoLEM** 上多数任务取得 **SOTA**，显著领先现有多语言模型（如 mBERT）。  

- **Liputan6 Summarization (论文 5)**  
  - **规模**：`215,827` 对新闻‑摘要配对，构成印尼语大型摘要基准。  
  - **实验**：使用 **multilingual BERT** 与 **monolingual IndoBERT** 进行 **extractive** 与 **abstractive** 实验，提供详尽 **ROUGE** 错误分析，指出 **ROUGE** 对印尼语的局限性。  

- **Ottoman Turkish HTR (论文 33)**  
  - **任务**：对 19‑20 世纪 **Ottoman Turkish** 报纸进行手写文本识别，输出 **Latin** 文本（而非阿拉伯脚本）。  
  - **技术**：在 **Transkribus** 平台上训练 **HTR** 模型，克服 **脚本映射** 与 **时空方差** 的挑战，展示了跨脚本 OCR 的可行路径。  

- **Amharic Semantic Models (论文 34)**  
  - **模型族**：Word2Vec、Distributional Thesaurus、Contextual（RoBERTA）以及基于网络嵌入的 **DT‑embedding**。  
  - **结果**：专门针对 **Amharic** 训练的模型在 **词义相似度、文本分类** 等任务上均优于 **多语言预训练模型**，尤其 **RoBERTA‑based** 表现最优。  

### 4. 语义解析与常识推理  
- **Permutation‑invariant Semantic Parsing (PERIN, 论文 13)**  
  - **框架**：**PERIN** 采用 **图‑全局不变** 的设计，能够在 **AMR、DRG、EDS、PTG、UCCA** 五大框架以及四种语言上统一建模。  
  - **成绩**：在 **CoNLL‑2020 MRP** 共享任务中获 **多框架最佳**，展示了跨框架 **通用语义解析** 的可行性。  

- **ACP Graph for CommonsenseQA (论文 14)**  
  - **方法**：将问题的 **AMR** 与外部常识图 **ConceptNet** 融合，随后 **prune** 成 **AMR‑ConceptNet‑Pruned (ACP)** 子图，用以解释推理路径并进行答案预测。  
  - **结果**：在 **CommonsenseQA** 上超越基线，且提供了 **可解释的推理链**（从语义图到常识链路）。  

- **COSMO (论文 17)**  
  - **模型**：**Conditional SEQ2SEQ‑based Mixture Model**，在生成 **context‑dependent clauses** 时动态构建 **knowledge graph**，实现 **zero‑shot** 常识问答。  
  - **提升**：在相同任务上比最优模型提高 **+5.2%** 的准确率。  

- **Sequence‑to‑Sequence Reflexive Anaphora (论文 7)**  
  - **发现**：标准 **seq2seq**（带/不带注意力）的循环单元能够在 **训练数据** 包含足够的 **先行词** 与 **上下文** 时，学习到 **抽象的指代规则**，实现对未见先行词的泛化。  

- **Survey of Context‑Dependent Semantic Parsing (论文 19)**  
  - **内容**：系统梳理了 **对话/评论历史** 对语义解析的提升，列举了 **数据集、模型、评估**；指出当前 **对话上下文建模** 仍缺统一基准，提出 **开放问题**（如跨轮迁移、稀疏上下文）。  

- **Comparison by Conversion (论文 21)**  
  - **手段**：两种 **rule‑based** 与 **delexicalized supervised** 转换方法，把 **STREUSLE**（句法＋词义）映射到 **UCCA**。  
  - **结论**：转换后 **UCCA** 与 **STREUSLE** 的表现接近 **完全监督** 的 UCCA 解析器，表明两者在 **表示冗余** 上有显著交叉，但仍保留重要差异（如事件结构 vs. 语义角色）。  

### 5. 信息检索与深度模型行为分析  
- **ABNIRML (论文 9)**  
  - **框架**：提供 **Diagnostic Probes**（写作风格、事实性、同义改写、词序敏感度）来系统评估 **神经 IR**（BERT、T5 等）行为。  
  - **关键发现**：如 **T5、ColBERT** 对 **事实性** 内容有偏好；模型对 **词序** 敏感度显著高于传统 **BM25**，验证了 “**不再依赖精确词匹配**” 的观点。  

- **Influence Patterns in BERT (论文 11)**  
  - **概念**：通过 **路径抽象（Influence Patterns）** 定量描述信息在 **Transformer** 中的流动，发现 **skip connections** 的信息贡献往往超过 **attention heads**。  
  - **意义**：为 **模型解释** 提供了超越传统 **注意力可视化** 的更细粒度证据，也解释了 **层间一致性** 与 **性能** 的正相关性。  

### 6. 文本摘要、生成与评估  
- **Liputan6 (论文 5)** 与 **Meeting Summ
