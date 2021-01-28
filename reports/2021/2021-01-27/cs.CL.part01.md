# 2021-01-27 · cs.CL · Part 1/1

> 论文数：24 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑01‑27 cs.CL（计算语言学）每日研究动态报告  

**数据来源**：当日 arXiv（cs.CL）共 24 篇论文的题目与摘要。  

**撰写原则**  
- 仅依据摘要内容，严禁凭空推断。  
- 所有专有名词、模型、数据集、方法名称均保留英文原词。  
- 报告结构化、信息密度高，兼顾技术细节与科普性，使非专业读者亦可把握核心贡献。  

---

## 1. 当日热点方向概览  

| 方向 | 关联论文（编号） | 研究动机或应用场景 |
|------|------------------|-------------------|
| **多语言/跨语言学习与迁移** | 1、7、12、16、17 | 语言资源稀缺时，如何利用多语言预训练模型或元学习实现跨语言文本分类、依存句法解析、对话状态追踪等任务。 |
| **层次结构与图结构的深度建模** | 5、8、18、20 | 细粒度实体类型层次、 taxonomy 扩展、医学诊断编码层次以及发音/音位层次的结构化建模，均借助超曲率（hyperbolic）空间或图神经网络。 |
| **噪声鲁棒与安全/公平** | 6、13、23 | 标签噪声、对抗式风格攻击、生成式语言模型偏见，关注模型在不完美数据或对抗环境下的可靠性与公平性。 |
| **新数据集与评测资源** | 2、9、20、23 | 从 OIE、文档图像阅读、发音挖掘到偏见测评，提供规模化、场景化的基准以推动下游任务发展。 |
| **任务层次与解释性分析** | 3、4、10、11、19、21、24 | 包括句子排序、角色链接、语言模型多任务视角、摘要人工评估方法、BERT 语法信息演化、两段式语音识别以及组合性学习的认知模型。 |
| **语言模型与预训练创新** | 10、17、21 | 将语言模型视作多任务学习系统、为韩语专门设计轻量化 ALBERT、利用 Transformer 实现两段式语音识别的 deliberation。 |

> **总体趋势**：在资源受限的语言或任务上，研究者倾向于 **共享表示**（Transformer、多语言、元学习） 与 **结构化先验**（层次/图/超曲率） 的结合；与此同时，**数据质量（噪声、偏见）** 与 **评测方法** 的系统化也成为热点。

---

## 2. 代表性工作详解（按方向拆分）

### 2.1 多语言 / 跨语言迁移  

| 编号 | 题目 | 核心贡献 | 方法特色 | 任务/数据集 | 实验亮点 |
|------|------|----------|----------|-------------|----------|
| **1** | *Exploring multi-task multi-lingual learning of transformer models for hate speech and offensive speech identification in social media* | 首次将 **多任务 + 多语言** Transformer 用于 HASOC 2019 三子任务的仇恨/攻击性言论检测。 | ① 多任务学习（独立任务头） ② 回译（back‑translation）扩增数据 ③ 多语言联合训练。 | 目标语言：多种印欧语言；任务：二分类/细粒度标签。 | 证明组合方式在保持约略精度的前提下，可显著降低推理计算成本；代码已开源。 |
| **7** | *PPT: Parsimonious Parser Transfer for Unsupervised Cross-Lingual Adaptation* | 提出 **PPT**，一种无需源语言数据、只依赖预训练 arc‑factored 依存解析器的 **自监督跨语言迁移** 框架。 | ① 直接使用目标语言未标注文本进行自训练 ② 支持投射（projective）与非投射（non‑projective）解析 ③ 可混合多源语言模型。 | 目标语言：低资源语言（远亲与近亲皆测试） | 在多语言基准上显著超越当时最先进的直接迁移方法；提供了多源语言选择的分析。 |
| **12** | *Multilingual and cross-lingual document classification: A meta‑learning approach* | 将 **元学习**（meta‑learning）引入文档分类的少样本跨语言适配，兼顾 **few‑shot** 与 **多语言联合训练** 两种设定。 | 系统比较多种元学习算法，并在此基础上加入 **简单但有效的调节**（adjustment）提升稳定性。 | 任务：文档分类；语言：多语言，尤其是资源稀缺语种。 | 在若干语言上设立 **新 SOTA**，且在多数语言上保持与最优模型持平，仅使用极少标注数据。 |
| **16** | *An Empirical Study of Cross-Lingual Transferability in Generative Dialogue State Tracker* | 对基于 **多语言预训练 seq2seq** 的 **生成式对话状态追踪**（DST）在跨语言迁移上的可传递性进行系统实验。 | 对比 **joint‑training** 与 **pre‑training** 在跨语言、跨本体（ontology）数据上的表现。 | 任务：DST（DSTC9）| 发现当前方案的 **跨语言迁移能力较弱**，提供了细粒度实验与讨论，为后续改进指明方向。 |
| **17** | *KoreALBERT: Pretraining a Lite BERT Model for Korean Language Understanding* | 首个面向 **韩语** 的 **ALBERT**（轻量化 BERT）预训练模型 **KoreALBERT**，并引入 **Word Order Prediction (WOP)** 目标。 | 参数更少、训练更快；在 6 项韩语 NLU 任务上均优于对应的 **Korean BERT**。 | 任务：情感分析、自然语言推理等韩语 NLU | 实验证实 **多句子编码** 场景下 WOP 有显著提升；模型已公开发布。 |

**共性与差异**  
- **共性**：均利用大规模多语言预训练表示（Transformer）或元学习框架，力图在 **标注稀缺** 或 **跨语言** 场景提升性能。  
- **差异**：  
  - 1 侧重 **任务层面的多任务学习**（hate speech），并加入 **回译** 增强；  
  - 7 强调 **无源数据的自训练** 以及 **解析结构的投射**；  
  - 12 采用 **元学习** 的快速适配机制，关注 **few‑shot** 场景；  
  - 16 关注 **生成式 DST** 的跨语言可迁移性，实验报告 **迁移效果不足**；  
  - 17 将 **轻量化模型** 与 **语言特有的词序预测** 结合，专注单语（韩语）提升。  

### 2.2 层次结构与图/超曲率建模  

| 编号 | 题目 | 关键创新 | 结构化建模方式 | 目标任务 | 实验结果 |
|------|------|----------|----------------|----------|----------|
| **5** | *FGNET‑RH: Fine‑Grained Named Entity Typing via Refinement in Hyperbolic Space* | 首次将 **超曲率（hyperbolic）空间** 与 **图结构** 融合，用于 **细粒度实体类型**（数百类）分类。 | ① LSTM 编码实体上下文 ② 在超曲率空间构建图进行 **mention 表示精炼** ③ 采用层次型嵌入提升对噪声标签的鲁棒性。 | FG‑NET 数据集 | 在严格准确率上提升 **最高 3.5%**。 |
| **8** | *Enquire One's Parent and Child Before Decision: Fully Exploit Hierarchical Structure for Self‑Supervised Taxonomy Expansion* | 提出 **HEF** 框架，**全方位利用** taxonomy 的层次结构进行 **自监督** 扩展。 | ① 使用子树做自监督样本 ② **Coherence Modeling** 融合超义关系检测与树独有特征 ③ **Fitting Score** 同时评估路径与层级选择。 | Taxonomy 扩展（3 个公开基准） | **准确率提升 46.7%**，MRR 提升 **32.3%**，显著超越已有方法。 |
| **18** | *Inheritance‑guided Hierarchical Assignment for Clinical Automatic Diagnosis* | 将 **继承驱动的层次分配** 与 **共现图传播** 结合，用于 **临床诊断编码**（MIMIC‑III）。 | ① 层次化联合预测缓解代码不平衡 ② GCN 捕获诊断码之间的关联 ③ 多注意力聚焦长文档关键信息。 | 自动诊断（ICD‑9/10）| 在 MIMIC‑III 上实验表明 **显著提升**，验证层次+图的协同效应。 |
| **20** | *Mining Large‑Scale Low‑Resource Pronunciation Data From Wikipedia* | 自动 **从 Wikipedia 表格** 抽取 **819 语言** 的发音信息（音位表、G2P 映射），其中 **63 种低资源语言** 包含完整 G2P。 | 将松散表格解析成结构化 **TSV**，并公开发布。 | 发音/音素资源构建 | 为多数低资源语言提供首批可公开获取的 G2P 数据，推动语音技术跨语言化。 |

**共性**：皆认知到 **层次/图结构** 本身蕴含的 **语义层级**，通过 **超曲率空间**（5）或 **图神经网络**（18）进一步 **精炼表示**，并在 **自监督**（8）或 **继承机制**（18）中发挥。  

**差异**：  
- 5 聚焦 **实体类型层级**，采用 **hyperbolic embeddings**；  
- 8 更侧重 **taxonomy** 的整体 **一致性**（coherence）与 **位置选择**；  
- 18 结合 **医学本体图** 与 **注意力** 处理 **长文档** 诊断；  
- 20 则是 **数据构建** 工作，提供 **层次结构的原始资源**，为后续建模提供基石。  

### 2.3 噪声鲁棒性、对抗安全与公平性  

| 编号 | 题目 | 研究焦点 | 关键技术 | 任务/数据集 | 结果要点 |
|------|------|----------|----------|-------------|----------|
| **6** | *Towards Robustness to Label Noise in Text Classification via Noise Modeling* | 通过 **噪声模型** 识别并缓解训练集标签噪声。 | ① 基于 **beta mixture model** 对每条样本打噪声概率 ② 使用该概率引导噪声模型与分类器的联合学习。 | 两个文本分类任务 | 与基线相比提升 **准确率**，并显著降低对噪声的过拟合。 |
| **13** | *Adversarial Stylometry in the Wild: Transferable Lexical Substitution Attacks on Author Profiling* | 探索 **对抗式文体攻击**（adversarial stylometry）在无模型/数据访问情况下的可转移性。 | 基于 **Transformer** 的 **lexical substitution** 攻击；在弱标注语料上训练以提升 **跨模型迁移**。 | 作者画像 / 个人属性推断 | 攻击可将目标模型性能压至 **随机水平**，且生成文本对人类更难检测。 |
| **23** | *BOLD: Dataset and Metrics for Measuring Biases in Open‑Ended Language Generation* | 系统化 **开放式语言生成偏见** 的评测基准。 | 构建 **BOLD** 数据集（23 679 条英文 prompts），覆盖 5 大偏见维度；提出 **toxicity、psycholinguistic norms、text gender polarity** 等自动指标。 | 生成式语言模型（GPT‑2、CTRL、ELMo 等） | 实验显示这些模型在所有维度上均比 Wikipedia 人类文本表现出更严重的偏见，突显 **公平性评测的迫切需求**。 |

**共性**：均针对 **数据/模型不完美**（标签噪声、文体信息泄露、生成偏见）提出 **检测 + 对抗/改进** 的方法；强调 **可转移性**（13）与 **自动化评测指标**（23）。  

**差异**：6 側重 **统计噪声建模**；13 聚焦 **对抗文本改写**，并在 **无监督** 环境下测试；23 则提供 **大规模评测基准** 与 **多维度指标**，面向 **生成模型的社会公平**。

### 2.4 数据集与评测资源  

| 编号 | 题目 | 数据规模 | 主要用途 | 开源情况 |
|------|------|----------|----------|----------|
| **2** | *LSOIE: A Large‑Scale Dataset for Supervised Open Information Extraction* | 比次大 OIE 数据集 **大 20 倍**（基于 QA‑SRL 2.0 转换） | OIE 系统训练与评估 | 数据、模型、代码已公开 |
| **9** | *VisualMRC: Machine Reading Comprehension on Document Images* | 30 k+ Q‑A 对，覆盖 10 k+ 文档图片 | 评测 **视觉+语言** 阅读理解 | 提出视觉感知的 seq2seq 模型，代码未在摘要中说明 |
| **20** | *Mining Large‑Scale Low‑Resource Pronunciation Data From Wikipedia* | 819 语言发音表，63 种语言含 G2P | G2P 模型训练、低资源语言语音技术 | TSV 数据公开 |
| **23** | *BOLD: Dataset and Metrics for Measuring Biases in Open‑Ended Language Generation* | 23 679 English prompts（5 偏见域） | 偏见评测、模型公平性分析 | 数据与指标公开 |

**趋势**：规模化、跨模态（文本+图像）以及 **公平性/偏见** 成为数据构建的新焦点。研究者倾向于 **公开数据与代码**，推动社区快速复现与迭代。

### 2.5 任务层次、解释性与认知模型  

| 编号 | 题目 | 任务 | 方法亮点 | 关键发现 |
|------|------|------|----------|----------|
| **3** | *Neural Sentence Ordering Based
