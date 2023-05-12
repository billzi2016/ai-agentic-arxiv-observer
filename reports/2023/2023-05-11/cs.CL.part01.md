# 2023-05-11 · cs.CL · Part 1/1

> 论文数：46 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑05‑11 **cs.CL** 研究动态报告  

**总览**  
当日收录的 46 篇论文覆盖了自然语言处理的多个前沿方向：  
1️⃣ **模型鲁棒性与安全**（对抗鲁棒、机器抹除、消除预测捷径）  
2️⃣ **多语言、低资源与公平性**（非洲语言、地理语言、医疗、法律、危机语言等）  
3️⃣ **终身学习与持续学习**（域增量、长尾 QA、持续关系抽取）  
4️⃣ **知识图谱与实体对齐**（无监督对齐、事实验证）  
5️⃣ **大模型训练与数据效率**（子集选择、跨语言提示、动机驱动检索）  
6️⃣ **评价基准与指标创新**（GeoGLUE、MultiCoNER‑2、SMATCH++、FactKG 等）  
7️⃣ **可解释性与人机交互**（概念归因、理性生成、标注者分歧建模）  
8️⃣ **任务方法创新**（机器翻译、摘要、文本‑SQL、长文问答、意图分类等）  

下面对每一方向进行系统梳理，先概括共性，再逐篇说明核心贡献、技术要点、实验场景与意义，力求让非专业读者也能把握研究脉络。

---

## 1️⃣ 对抗鲁棒性与机器抹除  

### 研究共性  
随着大规模预训练语言模型（如 BERT、GPT 系列）在各种下游任务上取得“超人”表现，模型对 **细微扰动**（对抗样本）的脆弱性日益受关注。另一相关议题是 **“被遗忘权”**（right‑to‑be‑forgotten），即在数据合规或隐私要求下让模型“忘记”特定训练实例。这两类工作都在探索 **如何在保持性能的同时提升模型的安全与合规性**。

### 代表性论文  

| 编号 | 论文 | 核心贡献 | 方法要点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **1** | **Randomized Smoothing with Masked Inference for Adversarially Robust Text Classifications** | 提出 **RSMI** 两阶段框架，将 **随机平滑 (Randomized Smoothing)** 与 **Mask‑Inference** 结合，有效提升文本分类的对抗鲁棒性。 | ① RS 将原分类器转化为平滑分类器，生成对扰动更稳定的表示；② MI 在输入序列中掩码关键 token，迫使模型利用上下文信息。 | 在多项公开对抗分类基准上提升 2–3 倍，代码/数据已公开。 |
| **3** | **KGA: A General Machine Unlearning Framework Based on Knowledge Gap Alignment** | 首次系统化 **NLP 领域** 的机器抹除，提出 **KGA** 框架通过 **知识差距 (knowledge gap)** 保持分布差异，从而实现忘记。 | 不恢复梯度，也不强迫模型逼近单一分布，而是显式保持“旧”与“新”分布之间的差距；设计了多任务（分类、翻译、对话生成）评估指标。 | 在大规模 NLP 数据集上显著优于已有基线，提供了全新评估维度。 |
| **27** | **Think Twice: Measuring the Efficiency of Eliminating Prediction Shortcuts of Question Answering Models** | 关注 QA 模型对 **数据偏见 / 预测捷径** 的依赖，提出统一度量 **shortcut reliance** 的方法，并评估多种去偏技术的真实效果。 | 通过构造 **已知偏特征**（spurious features）测量模型对其依赖程度；对比 OOD 评估与去偏后真实提升的差异。 | 实验证明多数去偏方法在 OOD 上的提升并非来源于真正消除偏特征，提示需更细粒度的稳健评估。 |

**趋势解读**  
- 对抗鲁棒性从 **纯噪声平滑** 向 **语义级上下文利用**（如 Mask‑Inference）演进。  
- 机器抹除不再局限于梯度恢复，而转向 **分布差异保持**，为法规合规提供更灵活方案。  
- 对模型“捷径”的测量开始系统化，暗示 **“鲁棒性 ≠ 仅在 OOD 上好”**，需要更细致的偏差诊断。

---

## 2️⃣ 多语言、低资源与公平性  

### 研究共性  
大型语言模型（LLM）已经商业化并提供 **API 即服务**，但其对 **非主流语言**（非洲、地理、医学、法律等）的支持仍极度不足。此类工作大多 **构建数据集 → 评估现有模型 → 提出提升思路**，旨在呼吁产业与学术界关注语言公平。

### 代表性论文  

| 编号 | 论文 | 语言/任务 | 关键发现 | 备注 |
|------|------|-----------|----------|------|
| **2** | **How Good are Commercial Large Language Models on African Languages?** | 8 种非洲语言（机器翻译、文本分类） | 商业 LLM（如 ChatGPT、Claude）在这些语言上表现显著低于英语，尤其在机器翻译上更差。 | 提出 **call‑to‑action** 呼吁更多非洲语言的覆盖。 |
| **5** | **GeoGLUE: A GeoGraphic Language Understanding Evaluation Benchmark** | 地理领域 6 项 NLU 任务（相似度、实体标注等） | 首个统一地理语言理解基准，评估结果显示通用模型在地理专用任务上仍有显著差距。 | 数据来源公开，为地理 NLP 打下基准。 |
| **10** | **SemEval‑2023 Task 2: Fine‑grained Multilingual NER (MultiCoNER 2)** | 12 语言、13 细粒度实体类型 | 复杂实体（如媒体标题、产品名）最难；外部知识融合是提升关键。 | 842 份提交，推动细粒度 NER 研究。 |
| **12** | **BanglaBook: A Large‑scale Bangla Dataset for Sentiment Analysis from Book Reviews** | 孟加拉语情感分析（158 k 书评） | 预训练模型（Bangla‑BERT）远胜手工特征模型，展示了大规模标注对低资源语言的价值。 |
| **21** | **Advancing Neural Encoding of Portuguese with Transformer Albertina PT‑*** | 葡萄牙语（巴西 & 欧洲） | 基于 DeBERTa 预训练，显著提升两种变体的下游任务表现，提供开放模型及数据。 |
| **22** | **The First Parallel Corpora for Kurdish Sign Language** | 库尔德手语 ↔ 库尔德口语（Sorani） | 构建首个平行语料，使用 **SMT** 取得 53.8% BLEU，展示手语机器翻译可行性。 |
| **30** | **AfriQA: Cross‑lingual Open‑Retrieval QA for African Languages** | 10 种非洲语言的跨语言检索问答（12 k+ 示例） | 证明自动翻译与多语言检索对这些语言仍低效，提供首个大规模评测。 |
| **34** | **Not All Languages Are Created Equal in LLMs: Improving Multilingual Capability by Cross‑Lingual‑Thought Prompting** | 7 语言、多任务（推理、生成） | 通过 **跨语言思考提示 (XLT)**，显著提升低资源语言的表现，缩小语言间差距。 |
| **46** | **Unicode Normalization and Grapheme Parsing of Indic Languages** | 7 种印地语系文字的 Unicode 正规化与音节解析 | 提供两套工具库，解决复杂字形的编码歧义，对所有使用 **Abugida** 脚本的 NLP 前处理至关重要。 |

**趋势解读**  
- **数据驱动**：几乎所有工作首先 **构建大规模标注数据**（GeoGLUE、BanglaBook、AfriQA、KiloGram 等），显示数据仍是促进低资源语言进步的根本。  
- **评估细化**：从粗粒度的 **准确率** 到 **细粒度实体**、**跨语言检索**，评测指标日趋多样化。  
- **提示工程**：**Cross‑Lingual‑Thought Prompting** 等轻量级方法已成为提升 LLM 多语言能力的热门手段。  

---

## 3️⃣ 终身学习、长尾分布与持续关系抽取  

### 研究共性  
真实场景中的任务 **持续出现新领域/新关系**，且数据呈 **长尾分布**（少数热门任务占多数样本，大量冷门任务样本稀缺）。该方向聚焦 **如何在不忘旧知的前提下快速适应新任务**，并通过 **Prompt、知识蒸馏、对比学习** 等手段共享知识。

### 代表性论文  

| 编号 | 论文 | 关键技术 | 目标任务 | 亮点 |
|------|------|----------|----------|------|
| **6** | **Domain Incremental Lifelong Learning in an Open World** | **Diana**：四层层级 Prompt（task‑level、instance‑level、unseen‑task、key vectors） | 多任务域增量学习，支持未见任务 | 在未见任务上的显著优势，代码已公开。 |
| **7** | **Long‑Tailed Question Answering in an Open World** | **OLTQA**：组件池 + 动态组合 + Retrieve‑then‑rerank + 两阶段 KD | 长尾 QA（包括未见任务） | 在 43 个 QA 数据集合上统一提升，展示长尾共享的有效性。 |
| **14** | **Serial Contrastive Knowledge Distillation for Continual Few‑shot Relation Extraction** | 串行蒸馏 + 对比学习（伪样本） | 少样本持续关系抽取 | 在两大基准上显著优于 SOTA，强调 **记忆‑转移‑防忘**。 |
| **15** | **Improving Continual Relation Extraction by Distinguishing Analogous Semantics** | 原型‑记忆‑无关、记忆增强、焦点蒸馏 | 解决 **相似关系** 带来的误判 | 通过 **关系原型** 与 **记忆增强** 直接提升对高度相似关系的区分度。 |
| **37** | **Enhancing Contrastive Learning with Noise‑Guided Attack: Towards Continual Relation Extraction in the Wild** | **NaCL**：噪声导向的对抗式对比学习 | **噪声‑CRE**（带标注错误的流式数据） | 在不同噪声率下均优于基线，首次把 **噪声鲁棒** 与 **持续学习** 融合。 |

**趋势解读**  
- **Prompt 体系化**：从 **Diana** 的层级 Prompt 到 **OLTQA** 的组件池，提示已成为连接不同任务知识的桥梁。  
- **对比学习＋蒸馏**：多篇工作表明 **对比学习** 能在少样本/噪声环境下保持表征区分，配合 **知识蒸馏** 能防止灾难性遗忘。  
- **长尾与噪声**：真实数据的长尾与噪声是并存的挑战，出现了 **噪声‑导向对抗**（NaCL）这类更实用的设想。

---

## 4️⃣ 知识图谱、实体对齐与事实验证  

### 研究共性  
知识图谱（KG）提供 **结构化、可追溯** 的世界知识，近年来在 **实体对齐** 与 **事实验证** 上的应用日益增多。核心难点在于 **综合语义与结构信息**（无监督或少监督）以及 **推理链的可解释性**。

### 代表性论文  

| 编号 | 论文 | 贡献 | 方法亮点 |
|------|------|------|-----------|
| **8** | **A Fused Gromov‑Wasserstein Framework for Unsupervised Knowledge Graph Entity Alignment** | 首个无监督实体对齐框架 **FGWEA**，使用 **Fused Gromov‑Wasserstein (FGW)** 同时对比语义嵌入与结构相似性。 | 三阶段渐进优化（语义匹配 → 高置信结构匹配 → 全局结构对齐），无需任何监督或超参数调优。 |
| **11** | **FactKG: Fact Verification via Reasoning on Knowledge Graphs** | 新数据集 **FactKG**（108k 句子），覆盖 5 种推理类型（单跳、合取、存在、多跳、否定）与口语/书面语风格。 | 基准实现展示 KG 在 **事实验证** 中的潜力，强调 **链式推理** 与 **语言–图谱映射** 的难点。 |
| **24** | **Detecting Idiomatic Multiword Expressions in Clinical Terminology using Definition‑Based Representation Learning** | 用 **BioLORD**（定义‑映射的生物医学语言模型）检测医学术语中的 **成语/短语**。 | 通过比较词组表示与其组成词的加权平均来衡量 “idiomaticity”，优于 SapBERT、CODER。 |

**趋势解读**  
- **结构‑语义一体化**（FGW）正成为无监督对齐的核心技术，能够在多语言、多图谱情境下实现 **跨语言实体链接**。  
- **事实验证** 越来越注重 **推理链**（多跳、否定等），数据集如 **FactKG** 为评估提供
