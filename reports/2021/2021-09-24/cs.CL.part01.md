# 2021-09-24 · cs.CL · Part 1/1

> 论文数：29 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑09‑24 cs.CL 研究动态报告**  
（共 29 篇论文，涵盖语言公平、模型效率、低资源跨语言、知识图谱、专业领域等多个前沿方向）  

---

## 一、热点方向概览  

| 方向 | 涉及论文 | 关键关键词 |
|------|----------|------------|
| **语言公平与偏见消除** | 1 | Detect and Perturb, DEPEN, 敏感属性中和 |
| **自动评分系统的鲁棒性与解释** | 2 | AES, oversensitivity / overstability, BERT‑bag‑of‑words |
| **模型效率与自适应计算** | 3、22、27 | DACT‑BERT, Sparsefinder, Task‑MoE, 计算成本、稀疏注意力 |
| **低资源/跨语言学习** | 6、10、12、13、14、15 | DECRA, Unsupervised MT, SE‑GNN, ItaCoLA, SD‑QA |
| **词向量与稀有词表示** | 4 | DefiNNet, DefBERT, 传统词典定义 |
| **知识图谱嵌入的外推能力** | 5 | SE‑GNN, Semantic Evidence |
| **数据增强与少量标注** | 6、9、16 | DECRA, Retention vs Extraction, BootstrapGAN |
| **关系抽取与评估新范式** | 9、18 | Retention, SAIS, 中间步骤监督 |
| **跨语言问答与可解释性** | 12、14、15 | 语义对齐, ItaCoLA, SD‑QA |
| **专业医学 NLP** | 19、21 | GERNERMED, 医患对话摘要 |
| **文本生成的属性控制** | 20、23 | Faithful Target Attribute, Schema‑guided NLG |
| **多模态对话与有害内容检测** | 24、25、26 | GIF‑回复选择, 粗粒度检索, HarMeme |
| **新任务与脚本事件建模** | 17、28 | Text‑based NP Enrichment, MCPredictor |
| **拼写/错误纠正** | 29 | 自动纠错, 西班牙语 OCR 文本 |

> **整体趋势**：在 **公平性**、**可解释性** 与 **效率** 三条主线的交叉点上，研究者正通过 **梯度约束重写**、**注意力稀疏预测**、**任务级 MoE** 等手段，兼顾模型性能与资源消耗；同时 **低资源语言** 与 **跨语言迁移** 的需求推动了 **自监督、无监督** 与 **数据增广** 方法的快速迭代。

---

## 二、方向深度分析与代表性工作

### 1. 语言公平与偏见中和  
**核心问题**：自然语言往往隐含性别、种族等敏感属性，可能导致不公平决策。  
**代表工作**：  
- **[1] Detect and Perturb: DEPEN**  
  - **方法**：先用梯度信息检测句中敏感成分并遮盖，随后在解码阶段加入 **neutralizing constraint**（使敏感属性的预测分布趋向均匀），实现 **gradient‑based rewriting**。  
  - **实验**：在推荐信与求职简历两种场景下，生成的句子保持原语义（如候选人是否合格）而在性别/种族属性上实现中性化，流畅度与原句相当。  
**趋势**：未来可能将 **对抗学习** 与 **因果推断** 结合，进一步提升对微妙偏见的检测与去除能力。

### 2. 自动作文评分（AES）的鲁棒性与解释  
**核心问题**：AES 系统在少量文字改动下表现出 **overstability**（分数不变）或 **oversensitivity**（分数剧变），说明模型仍像 **bag‑of‑words**。  
- **[2] AES Systems Are Both Overstable And Oversensitive**  
  - **解释方法**：利用最新可解释性技术（如特征重要性可视化）量化 **coherence、content、vocabulary、relevance** 对分数的贡献。  
  - **发现**：BERT‑based AES 仍主要依据若干关键词决定分数，缺乏上下文理解，且学习到数据集偏差。  
  - **防御**：提出 **detection‑based protection models**，可在评分前检测异常归因模式并标记潜在对抗样本。  
**趋势**：对 AES 系统的 **因果解释模型** 与 **对抗检测** 将成为标准安全措施。

### 3. 模型效率与自适应计算  
#### 3.1 自适应层数  
- **[3] DACT‑BERT**：在 BERT 推理时引入 **Differentiable Adaptive Computation Time**，模型在训练时学习在不同层之间动态停顿，仅执行必要的 Transformer block。实验表明在受限算力条件下仍保持竞争性能。  

#### 3.2 稀疏注意力预测  
- **[22] Predicting Attention Sparsity in Transformers**：提出 **Sparsefinder**，先通过轻量网络预测 **entmax** 稀疏注意力的稀疏图，再计算真正的注意力，从而降低二次计算。对机器翻译（decoder）和掩码语言模型（encoder）分别评估了 **稀疏度–召回率** 的 Pareto 曲线，为稀疏注意力模型的基准提供新视角。  

#### 3.3 任务级 Mixture‑of‑Experts  
- **[27] Beyond Distillation: Task‑level Mixture‑of‑Experts**：在大型 MoE 翻译模型中，改用 **task‑level routing**（而非 token‑level），直接抽取子网络（如 32‑expert、533M 参数）进行部署。相比传统蒸馏，**保留全部 BLEU 增益**且 **推理吞吐提升 1.9‑2.6 倍**。  

**整体洞察**：自适应层数、稀疏注意力预测和 **任务粒度的专家路由** 成为压缩大模型的三大技术路线，预计在 **多语言服务** 与 **边缘设备** 上快速落地。

### 4. 低资源学习与跨语言迁移  

| 论文 | 方法亮点 | 数据/评估 |
|------|----------|----------|
| **[6] DECRA**（低资源分类） | **k‑beta augmentation** 提升生成文本多样性；使用 **MLM loss** 代替微调，放宽约束，使生成数据更贴近类别边界。| 三个公开低资源基准，整体提升 3.8%。 |
| **[10] Unsupervised MT (DE↔DSB)** | ① **双语言专注** 训练策略；② **词表初始化新方法**（提升 3.2/4.0 BLEU）；③ **先在线后离线逆向翻译**（再提升 2.76 BLEU）。| WMT 2021 低资源赛，DSB→DE 第 1（并列），DE→DSB 第 3。 |
| **[12] Post‑pretraining Alignment for Cross‑lingual QA** | 在多语言预训练模型上加入 **后置对齐 fine‑tuning**，使用跨语言对齐数据提升 QA 表现；系统性分析 **数据规模** 与 **语言选择** 对对齐效果的影响。| 新建跨语言 QA 数据集（公开），实验显示对齐显著提升。 |
| **[13] Transformers Generalize Linearly** | 研究 Transformer 在结构化语法任务上的 **线性而非层次** 泛化趋势；指出在数据匮乏情况下，Transformer 更倾向线性映射。| 合成语法映射实验。 |
| **[14] ItaCoLA**（意大利 CoLA） | 构建 **ItaCoLA** 近 1 万条句子接受度标注；评估跨语言 **Multilingual Transformer** 在 **in‑domain / out‑of‑domain** 以及九类语言现象上的迁移能力。| 与 English CoLA 对比，验证跨语种可迁移。 |
| **[15] SD‑QA**（口语方言 QA） | 将 5 语种、24 方言、68k 音频构建 **spoken QA** 基准；提供 **ASR + QA** 双端公平性分析，探讨方言、说话人属性对性能的影响。| 公开数据、基线系统及公平性评估。 |

**趋势**：  
- **词表初始化** 与 **双语专注** 成为低资源机器翻译的关键技巧。  
- **后置对齐** 与 **跨语言接受度评估** 为跨语言 QA 提供了系统化的提升路径。  
- 对 **Transformer 结构化泛化** 的负面发现提醒社区在使用 Transformer 处理语法敏感任务时需额外约束或结构化引导。

### 5. 稀有词向量的传统词典利用  

- **[4] Lacking the embedding of a word? Look it up into a traditional dictionary**  
  - 两种方案：**DefiNNet**（基于定义的神经网络）和 **DefBERT**（使用 BERT 对定义进行编码）。  
  - 实验显示两者在 **OOV**、**稀有词** 上分别超越 **FastText**（n‑gram）和 **BERT OOV** 方法，验证 **传统词典定义** 可直接转化为高质量词向量。  

**趋势**：未来可能在 **词向量** 与 **词义定义** 的多模态融合上进一步探索，尤其在 **低资源语言** 与 **专业术语** 场景。

### 6. 知识图谱嵌入（KGE）外推机制  

- **[5] How Does Knowledge Graph Embedding Extrapolate to Unseen Data: A Semantic Evidence View**  
  - 提出 **三层 Semantic Evidence (SE)**：从 **relation、entity、triple** 级别抽取可解释的外推信号。  
  - 基于 SE 设计 **SE‑GNN**：在 GNN 中显式建模每层 SE 的邻居模式，通过多层聚合实现更强的外推能力。  
  - 在 **FB15k‑237** 与 **WN18RR** 上取得 **state‑of‑the‑art** 完成知识图谱补全，并在 **未见三元组** 上显示更好外推。  

**趋势**：解释性 **SE** 与 **GNN** 结合的思路有望推广至 **稀疏图** 与 **跨域知识迁移**。

### 7. 数据增强与少量标注的创新  

- **[6] DECRA**（已在 4）  
- **[9] Separating Retention from Extraction in End‑to‑end Relation Extraction**  
  - 通过实验验证 **Retention**（模型记住训练集三元组）是现有 RE 基准的主要性能来源。提出 **pipeline + intermediate type representation** 可以降低对记忆的依赖。  
- **[16] BootstrapGAN**（实体集合扩展）  
  - 将 **GAN** 框架引入 **bootstrapping**：生成器负责产生新实体，多个判别器对应不同迭代阶段的 **expansion boundary**。迭代对抗学习使生成的实体质量和边界学习同步提升，得到 **state‑of‑the‑art** 实体集合扩展效果。  

**趋势**：对 **生成‑判别** 双向学习的利用，将在 **弱监督** 与 **自动标签扩展** 中越来越普遍。

### 8. 关系抽取与评估新范式  

- **[9]**（已述）强调 **Retention vs Extraction**，提示评测应剥离记忆效应。  
- **[18] SAIS**（Supervising and Augmenting Intermediate Steps）  
  - 设计 **多任务中间监督**（如实体类型、上下文检索）并 **基于这些中间任务进行数据增强** 与 **模型集成**。  
  - 在 **DocRED、CDR、GDA** 上实现 **SOTA**，在 **证据检索** F1 上提升 5.04%。  

**趋势**：**中间步骤显式监督** 与 **证据驱动的数据增强** 将成为文档级 RE 的新标准。

### 9. 跨语言问答与可解释性  

- **[12]**（已述）提供 **对齐 fine‑tuning** 流程，发布跨语言 QA 数据集。  
- **[14] ItaCoLA** 展示 **跨语言可接受度判断** 的可迁移性，验证 **多语言 Transformer** 能在 **语言学现象** 级别保持鲁棒。  
- **[15] SD‑QA** 将 **ASR 错误、方言多样性** 融入 QA 基准，提供 **公平性评估**（对不同用户属性的偏差分析）。  

**趋势**：**跨语言对齐** 与 **方言适配** 成为构建真正全球化 QA 系统的关键，未来可能结合 **对抗鲁棒训练** 与 **多任务对齐** 进一步提升。

### 10. 专业医学 NLP  

- **[19] GERNERMED**（德语医学 NER）  
  - 首个 **开源** 德语医学实体识别模型，使用 **机器翻译** 将公开英文医学数据转为德语，兼顾 **隐私保护** 与 **模型可发布**。  
- **[21] Leveraging Pretrained Models for Automatic Summarization of Doctor‑Patient Conversations**  
  - 使用 **BART** 在医生‑患者对话转录上进行 **两阶段摘要**（块级摘要 → 重写），解决 **长文本** 与 **噪声** 问题。  
  - 在 **ROUGE** 与 **概念指标** 上超越人类标注者，提供详细 **消除幻觉** 与 **医学概念保留** 的分析。  

**趋势**：利用 **机器翻译** 生成 **高质量医学语料** 与 **层次化摘要** 将推动 **非英语医疗 NLP** 的快速落地。

### 11. 文本生成的属性控制  

- **[20] Faithful Target Attribute Prediction in NMT**
