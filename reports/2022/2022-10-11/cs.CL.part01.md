# 2022-10-11 · cs.CL · Part 1/1

> 论文数：71 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑10‑11  cs.CL 研报  
**文献总量：71 篇**（全文标题 + 摘要已全部读取）  

---

## Ⅰ. 当日研究热点概览  

| 序号 | 主题方向 | 代表性关键词 | 关注点 |
|------|----------|--------------|-------|
| 1 | **检索增强 / 记忆驱动机器翻译** | Retrieval‑augmented translation, fuzzy‑match TM, domain mismatch | 如何让翻译模型在**检索到的记忆**不匹配时仍保持稳健。 |
| 2 | **多语言/低资源语言资源构建** | BanglaParaphrase、Hanja Understanding、Ne‑Thai (Nepali) COVID‑19 tweets、ViPubmedT5、MTet、Chukchi ASR | 通过**合成/翻译/标注管线**快速提供高质量语料，降低资源瓶颈。 |
| 3 | **模型效率与稀疏化** | MoA、Mixture of Attention Heads、Regularized BN、Sparse‑Robust Subnetworks、Fisher‑mask SAM、Model Cascading、Shapley Head Pruning、Hierarchical Attention Transformer | 在 **参数/计算** 与 **性能** 之间寻找更优平衡；利用稀疏化或模块化提升速度或鲁棒性。 |
| 4 | **跨模态 / 多模态检索** | OTTeR、Mixed‑modality Table‑Text Retrieval、SAMU‑XLSR for SLU | **表格+文本**、**语音+文本** 等多源信息联合检索/理解的技巧。 |
| 5 | **对话系统与交互式生成** | Few‑shot DST、Code‑switched MT, Code‑switching, Dual‑graph News Rec., Story Generation (CHAE)、Grounded Reasoning (Mind’s Eye)、Semantic‑Diversity Dialogue | 强化**多轮对话**、**代码切换**、**细粒度控制** 以及**物理/情感** 交互。 |
| 6 | **提示 / 知识整合 / 可解释性** | Linear‑system Numerical Reasoning、Prompt‑Entailment Event Coding、Knowledge Integration (MUKI)、CLIP‑text phrase understanding、SEAL error‑analysis toolkit | 通过 **Prompt**、**线性系统**、**对比学习** 等手段在**推理**、**抽取**、**评估**层面提升模型使用率。 |
| 7 | **公平性、偏差与社会因素** | Multilingual Fairness (MozArt)、English Influence on multilingual fluency、Social‑Group‑Agnostic Debiasing、Stereotype Content Model | 评估 **语言模型** 在 **不同语言/社会群体** 上的公平性与偏差。 |
| 8 | **分析与评测新方法** | HieraDate (date reasoning),  Specificity benchmark,  Structural Alignment metric,  Viterbi decoding for DA‑Transformer,  Transformers’ generalization (weights vs context) | 新的数据集/度量/解码技术，帮助**更细粒度地了解模型行为**。 |
| 9 | **任务特定的知识注入** | Legal‑element contrastive learning、FrameNet‑Chinese Poetry、Entity Definition for ED、Keyphrase Extraction (PatternRank) | 将 **领域知识**（法律、框架、实体定义）直接注入模型，提高特化任务的准确率。 |

> **总体趋势**：在 *大模型已成常态* 的背景下，研究者更关注 **（1）模型的鲁棒性与资源适配**（跨语言、跨模态、代码切换、低资源语料），**（2）效率与稀疏化**（MoA、RBN、SRNets、Model Cascading），以及 **（3）可解释/可控生成**（Prompt、知识整合、细粒度控制）。与此同时，**公平性与偏差检测** 逐渐成为评估的重要维度。

---

## Ⅱ. 代表性工作细分（按方向）  

### 1️⃣ 检索增强 / 记忆驱动机器翻译  

| 编号 | 核心贡献 | 方法特点 | 实验/结果 |
|------|----------|----------|-----------|
| **[1]** | 发现现有 **检索增强 NMT** 在 **翻译记忆（TM）域不匹配** 时会严重退化；提出 **训练时随机混入不相关建议**（shuffling）提升模型对 **域不匹配 TM** 的容忍度。| 简单的 **suggestion‑shuffling** 让模型在训练阶段习得“辨别噪声”能力。| 在域不匹配的情况下 **BLEU 提升最高 5.8**，且在相关 TM 上仍保持竞争力。 |
| **[14]** | 为 **非自回归机器翻译（NAT）** 的 **DA‑Transformer** 设计 **Viterbi 解码**，在给定长度约束下找到全局最优的 **翻译+路径** 组合。| 将 **搜索问题** 转化为 **有向无环图的最短路**，确保最优解。| 实验显示 **保持原有解码加速**（≈2×）的同时，翻译质量显著提升。 |
| **[17]** | 将 **CTC** 与 **注意力** 结合形成 **Hybrid CTC/Attention**，在 **文本‑to‑文本** 与 **语音‑to‑文本** 两类翻译任务中弥补纯注意力模型的弱点。| CTC 提供 **单调独立对齐**，在训练/解码阶段帮助模型克服注意力的长程依赖问题。| 在六个基准翻译任务上 **显著超越纯注意力基线**。 |
| **[31]** | 首次在 **SignWriting**（手语书写系统） 与 **口语文本** 之间构建 **机器翻译**，并提出 **factorized 解码**、**解析/评估** 方法。| 将手语符号视为 **可因式化的序列**，借鉴 **神经因式化 MT** 技巧。| 在美式手语→英语任务上 **BLEU>30**；多语种双向实验 **BLEU>20**，验证中间文字表示的可行性。 |
| **[68]** | 探索 **代码切换（Arabic‑English）** 文本的 **形态学分词** 对 **MT** 的影响。| 对比 **形态感知**、**频率基**、**混合**三类分词方案，分析不同资源规模下的表现。| 在 **极低资源** 时混合分词最优；在资源充足时 **频率基** 分词已足够。 |

**共性结论**：检索/记忆、多模态以及非自回归结构在 **提升速度** 的同时，仍需 **对齐机制**（Viterbi、CTC、分词）来避免质量下降；**训练阶段引入噪声**（如 shuffling）是提升鲁棒性的有效低成本手段。

---

### 2️⃣ 低资源语言资源构建与跨语言迁移  

| 编号 | 核心贡献 | 数据 / 模型 | 实验亮点 |
|------|----------|------------|----------|
| **[5]** | **BanglaParaphrase**：通过 **合成‑过滤管线** 生成高质量的 **孟加拉文** 同义句数据。| 语义保持 + 多样性双过滤；公开 **GitHub** 与 **预训练模型**。| 与现有合成方法对比，**BLEU/ROUGE** 等指标显著提升。 |
| **[6]** | **HUE**：面向 **古代韩文（Hanja）** 文档的 **预训练 BERT** 与 **评估套件**（年代归属、话题分类、NER、摘要检索）。| 在 **14‑19 世纪两大语料**（《李氏朝议录》+《王室秘记》）上继续训练。| 与基线比 **显著提升**；对 **未研究的 DRRI** 数据集进行 **zero‑shot** 实验，展示迁移潜力。 |
| **[33]** | **COVID‑19 Nepali Tweets**：构建 **8 类** 话题的 Nepali 推文数据集并提供 **Web Dashboard**。| 比较 **mBERT** 与 **MuRIL**（针对 Nepali 的语言模型）在不同数据规模下的表现。| 在大数据集上 **MuRIL 超过 mBERT**，小数据集二者相近。 |
| **[46]** | **ViPubmedT5**：利用 **英‑越翻译模型** 将 **PubMed** 论文翻译为 **越南语**，并在此上进行 **Encoder‑Decoder** 预训练。| 20M 翻译摘要 → **ViPubmedT5**；再构建 **ViMedNLI**（医学 NLI）数据集。| 在 **摘要生成** 与 **首字母缩写消歧** 两项生物医学任务上取得 **SOTA**。 |
| **[47]** | **MTet**：最大规模 **英‑越平行语料**（4.2M + 2M 其它）以及 **EnViT5** 预训练模型。| 在 **BLEU** 上比前沿模型提升 **≈2**，且模型体积 **1.6×** 更小。 |
| **[58]** | **Chukchi ASR**：收集 **21.5 小时** 音频与 **112k 句子**，使用 **XLS‑R** 进行训练并报告 **CER**、**WER**。| 说明 **多形合语言** 的评估难点。| 在极少数据下仍实现 **可接受 CER**。 |
| **[60]** | **Decoupled Context LM**：将检索式 **外部上下文** 与 **语言模型主体** 通过 **Encoder‑Decoder** 解耦，使用 **检索‑增强** 方式。| 在 **自回归语言建模** 与 **OpenQA** 上表现与大型检索增强模型相当。 |
| **[59]** | **Streaming Punctuation**：针对 **长文本口述** 提出 **动态窗口** 解码，实现 **实时标点** 与 **分句**。| 在真实流式 ASR 场景下 **F0.5 提升 13.9%**，BLEU 也提升 **0.66**。 |
| **[61]** | **FrameNet‑Chinese Poetry**：将 **古汉语诗歌** 翻译为现代汉语后，尝试使用 **中文 FrameNet** 做语义标注并与 **英文 FrameNet** 比较。| 首次在 **古典诗歌** 场景下引入 **FrameNet**。|

**共性结论**：  
- **合成‑翻译‑过滤** 成为低资源语言快速扩充语料的主流手段。  
- **跨语言迁移**（如利用专属语言模型 MuRIL / ViPubmedT5）在 **中等/大规模** 数据上往往优于通用 mBERT。  
- **评测套件**（HUE、MozArt、HieraDate 等）与 **开放仪表盘**（COVID‑19 Nepali）提升了 **可复现性** 与 **实际应用价值**。

---

### 3️⃣ 模型效率、稀疏化与结构优化  

| 编号 | 创新点 | 关键技术 | 主要实验 |
|------|--------|----------|----------|
| **[8]** | **Mixture of Attention Heads (MoA)**：在 **Transformer** 的 **多头注意力** 中加入 **MoE 路由器**，每个 token 动态挑选 **k** 个专属头。| 通过 **稀疏门控** 实现 **条件计算**，显著提升 **MT / MLM** 效能。| 超越标准多头注意力，在多个基准上领先大模型。 |
| **[10]** | **Regularized Batch Normalization (RBN)**：为 **Transformer** 引入 **训练‑推理统计差异（TID）** 量化，并在 loss 中加入 **正则项** 降低 TID。| 让 **BN** 重新在 **NLP** 中竞争 **LN**。| 在 20 项任务上 **17/20** 中 RBN 与 LN 表现相当或更好。 |
| **[19]** | **Sparse‑Robust Subnetworks (SRNets)**：探索 **BERT** 在 **稀疏化**（剪枝）后仍能保持 **OOD 鲁棒性** 的可能性。| 多场景（Fine‑tuned、原始、无需微调）搜索稀疏子网并加入 **OOD 信息** 上限分析。| 在 3 项 NLU 任务上证实 **稀疏 + 鲁棒** 同时实现。 |
| **[39]** | **FSAM**：在 **Sharpness‑Aware Minimization (SAM)** 基础上
