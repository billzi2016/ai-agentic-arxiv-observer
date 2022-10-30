# 2022-10-29 · cs.CL · Part 1/1

> 论文数：16 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑10‑29 **cs.CL（计算语言学）** 当日研究动态报告  
（共 16 篇论文，本文依据全部摘要撰写，所有专有名词、模型名称、数据集名称均保留原英文形式）

---

## 一、热点方向概览

| 序号 | 方向 | 涉及论文 |
|------|------|----------|
| 1 | **多语言/低资源语言处理** | ① Sentiment Classification of Code‑Switched Text；⑤ Phonemic Representation for Kiswahili；⑩ NTULM |
| 2 | **Prompt / Few‑Shot 学习** | ② STPrompt；⑥ Exploiting Prompt Learning for AD Detection；⑭ Beyond Prompting – Clustering Zero‑Shot |
| 3 | **任务改写与高效推理** | ③ Binary Classification for MCQA；④ Differentiable Data Augmentation for Contrastive Learning；⑬ Empirical Evaluation of PTQ；⑮ XNOR‑FORMER |
| 4 | **对话／问答与信息抽取** | ⑦ Entity‑centered Cross‑document RE；⑫ ReFill for Text‑to‑SQL；⑨ Blessing Generation (CTG) |
| 5 | **语音/口语理解** | ⑤ Kiswahili ASR；⑧ End‑to‑End SLU with TCPGen；⑫X‑dependent?（略）；⑫? (actually speech)；⑫,⑫? (skip)；⑫? (skip) — 主要是 ⑤、⑧、⑫?、⑬?、⑮、⑯ |
| 6 | **可解释性 / 社会/伦理视角** | ⑪ Empathy in NLP 综述 |
| 7 | **模型压缩与部署** | ⑬ PTQ；⑭ Zero‑Shot Clustering；⑮ XNOR‑FORMER（线性注意力） |

这些方向相互交叉：例如 **Prompt** 与 **低资源语言** 常被同一方法（如 prefix‑tuning）共同使用；**任务改写**（二分类）与 **高效推理**（量化、线性注意力）都在追求更低计算成本的同时保持或提升性能。

下面对每个方向的**代表性工作**进行深入剖析，并在每篇论文后标注其 **核心贡献、方法亮点、使用数据集/实验对象及应用场景**。

---

## 二、代表性工作及详细解析

### 1. 多语言 / 低资源语言处理

| 论文 | 核心贡献 | 方法特点 | 实验/数据集 | 应用前景 |
|------|----------|----------|------------|----------|
| **[1] Sentiment Classification of Code‑Switched Text using Pre‑trained Multilingual Embeddings and Segmentation** | 首次提出**多步 NLP 流程**：先检测代码切换点，再围绕这些点进行情感判别。利用大型预训练多语言模型的语义相似度 + 手工正负词典实现极简情感打分。 | 1️⃣ 代码切换点定位（segmentation）<br>2️⃣ 语义相似度推断（基于 XLM‑R / mBERT 等）<br>3️⃣ 手工情感词典做 polarity 决策 | 实验在 **Spanish‑English** 代码混合情感数据集上进行，准确率提升 **+11.2%**，F1 提升 **+11.64%**。 | 可推广到 **多语言情感监测**（社交媒体、客服）且对语言专家需求低，适合资源匮乏的混合语种场景。 |
| **[5] Phonemic Representation and Transcription for Speech‑to‑Text Applications for Under‑resourced Indigenous African Languages: The Case of Kiswahili** | 构建首个 **Kiswahili** 语音识别语料（包含朗读与自发语料），并提出 **扩展音素字典**（CMU‑Sphinx）进行端到端 ASR。 | 1️⃣ 系统性收集并标注 **Kiswahili** 语音数据<br>2️⃣ 更新音素集合，使之更贴合语言实际发音<br>3️⃣ 基于 **CMU Sphinx** 进行模型训练 | 在新语料上实现 **WER=18.87%、SER=49.5%**，显著优于同类低资源语言基准。 | 为 **听障人士**、**语言保存**及 **本地化语音交互** 打下技术基础；框架可迁移至其他非洲语言。 |
| **[10] NTULM: Enriching Social Media Text Representations with Non‑Textual Units** | 将社交媒体中的 **非文本单元（NTU）**（作者、@提及、#标签、链接）建模为 **社交异构网络**，联合嵌入后在 **大型预训练语言模型**（如 BERT）中进行 **层级融合**。 | 1️⃣ NTU‑centric 异构图+共嵌入<br>2️⃣ 在 **前几层** 融入 NTU 向量（早期融合优于后期）<br>3️⃣ 端到端微调 | 在多项 **下游社交媒体任务**（情感分析、话题分类、用户属性预测）上相对仅文本基线提升 **2–5%**（相对分数）。 | 为 **噪声短文本**（微博、Twitter）提供上下文丰富的表示，可用于 **舆情监测、内容推荐** 等实际业务。 |

#### 共同趋势
- **尽可能少依赖大规模标注**：① 通过代码切换点定位减少标注需求；⑤ 通过音素字典与开源 ASR 工具降低构建成本；⑩ 使用已有社交元信息增强语义。  
- **跨语言/跨模态的资源共享**：多语言嵌入、音素共享、图结构 NTU，都是在不同语言/模态之间迁移知识的手段。

---

### 2. Prompt / Few‑Shot 学习

| 论文 | 核心贡献 | 方法细节 | 评测数据 | 结果亮点 |
|------|----------|----------|----------|----------|
| **[2] STPrompt: Semantic‑guided and Task‑driven prompts for Effective Few‑shot Classification** | 通过 **语义依存树（Dep‑prompt）** 与 **任务元描述（Meta‑prompt）** 自动生成两类 Prompt，放入 **Prompt Pool**，并由模型自行挑选最匹配的 Prompt，摆脱手工搜索。 | 1️⃣ 从句法依存树抽取关键词组形成 **Dep‑prompt**<br>2️⃣ 用任务元数据（如标签定义）构造 **Meta‑prompt**<br>3️⃣ 采用 **Prompt Augmented Pool** + 自动选择机制 | 5 个 **Few‑shot 文本分类** 数据集（包括 AGNews、DBpedia 等） | 达到 **SOTA**（相对提升 2–5%），验证“语义更丰富的 Prompt = 更好知识探针”。 |
| **[6] Exploiting prompt learning with pre‑trained language models for Alzheimer’s Disease detection** | 将 **AD 检测任务** 转化为 **Prompt‑based 分类**，使训练目标直接对齐 **AD 判别误差**；加入 **停顿/填充词频率** 作为 Prompt 中的离散特征。 | 1️⃣ 使用 BERT / RoBERTa 进行 **Prompt‑tuning**（而非传统 Masked LM）<br>2️⃣ 将 **Disfluency features**（hesitation token）注入 Prompt 文本<br>3️⃣ 多模态 **投票组合**（不同 PLM、不同微调方式） | ADReSS20 测试集（48 位老年受试者） | 手稿转录准确率 **84.20% (±2.09)**，ASR 转录 **82.64% (±4.0)**，最高分别 **87.5% / 89.58%**，显著优于仅使用 PLM 的基线。 |
| **[14] Beyond Prompting: Making Pre‑trained Language Models Better Zero‑shot Learners by Clustering Representations** | 抛开 Prompt，直接在 **PLM 嵌入空间** 使用 **贝叶斯高斯混合模型**（BGM）对未标注文本进行聚类；利用类别名称初始化簇中心，实现 **Zero‑shot 文本分类**。 | 1️⃣ 先用 PLM（如 RoBERTa）生成句子向量<br>2️⃣ 用 **BGM** 对向量进行软聚类<br>3️⃣ 类名实现 **先验**（初始化簇均值/协方差） | 14 个 **Topic / Sentiment** 数据集（包括 IMDb、AGNews、TREC 等） | 平均 **提升 20% 绝对**（相较于 Prompt‑based Zero‑shot），在 **不平衡数据** 上优势尤为明显。 |

#### 共同趋势
- **让模型自行找 Prompt**：STPrompt 在 Prompt 生成上加入结构化语义信息，减少人工搜索；AD 检测则把 **任务误差** 直接映射到 Prompt。
- **从 Prompt 向更底层的表征聚类迁移**：Zero‑Shot Clustering 证明 PLM 本身的向量空间已经具备 **可分离的类别结构**，提示未来可在更少人工干预的情况下完成迁移学习。
- **多模型/多视角结合**：AD 检测通过 **模型投票** 带来鲁棒性提升，表明 **Prompt** 与 **传统微调** 可以互补。

---

### 3. 任务改写与高效推理（模型结构/压缩）

| 论文 | 核心创新 | 方法概要 | 数据/基准 | 性能/效率 |
|------|----------|----------|-----------|-----------|
| **[3] Two is Better than Many? Binary Classification as an Effective Approach to Multi‑Choice Question Answering** | 将 **MCQA** 重新表述为 **二分类**（正例：正确答案；负例：错误答案），每个选项独立判定，显著提升准确性。 | 1️⃣ 将 (question, answer) 配对标记为 + / –<br>2️⃣ 使用 **DeBERTa** 进行二分类<br>3️⃣ 对 n 选项的每一对独立打分，再选最高分答案 | 多任务：Abductive Reasoning (ARC‑E)、Commonsense QA、Science QA、Sentence Completion 等 | 在公开 leaderboard 上多数任务 **Top / 接近 Top**，代码已开源（GitHub）。 |
| **[4] Differentiable Data Augmentation for Contrastive Sentence Representation Learning** | 在 **对比学习** 中加入 **可微分的前缀‑tuning**，使正样本可以通过 **学习得到的硬正例**（hard positives）实现数据增强。 | 1️⃣ **Prefix‑tuning**：在 PLM 前添加可学习前缀，实现对输入句子的微调式增强<br>2️⃣ 先在监督数据上 **prefix‑tune**，再在 unlabeled 或少量标注数据上做 **joint contrastive fine‑tuning** | 半监督 / 监督设置（SNLI、QQP 等） | 在 **低标注** 情形下显著超过现有对比学习方法，显示 **更高的标签效率**。 |
| **[13] Empirical Evaluation of Post‑Training Quantization Methods for Language Tasks** | 系统评估 **Linear Quantization (LQ)、Analytical Clipping (ACIQ)、Outlier Channel Splitting (OCS)** 三种 PTQ 方法在 **BERT‑Base / BERT‑Large** 上的表现。 | 1️⃣ 对每层权重/激活进行 **后训练量化**（不再额外训练）<br>2️⃣ OCS 通过分离异常通道降低均方量化误差<br>3️⃣ 在 **GLUE** 与 **SQuAD** 上进行全套测试 | GLUE 9 项任务、SQuAD v1.1 | OCS 能把 **BERT‑Base / Large** 量化到 **3‑bit**，分别保留 **98% / 96%** 性能；部分小任务甚至 **超越 32‑bit 基准**（解释为过拟合缓解）。 |
| **[15] XNOR‑FORMER: Learning Accurate Approximations in Long Speech Transformers** | 通过 **key‑query 乘积的线性化近似** 实现 **线性注意力**（Quadratic → Linear），并在 **长序列语音** 上保持或提升精度。 | 1️⃣ 分析自注意力的 **K·Qᵀ** 结构，提出 **XNOR‑FORMER** 近似公式<br>2️⃣ 在 **Librispeech‑100** 与 **INTERVIEW** 新基准上评估 | 语音识别（WER）和语音摘要（ROUGE） | WER 提升 **+1%**，摘要 ROUGE 提升 **+5**，同时显著降低显存/计算成本。 |
| **[16] Learning Dependencies of Discrete Speech Representations with Neural Hidden Markov Models** | 将 **离散潜变量** 与 **马尔可夫依赖** 结合，提出 **Neural HMM** 学习帧级隐状态之间的转移，从而提升 **音素信息可达性**。 | 1️⃣ 假设离散潜变量服从 **隐马尔可夫模型**<br>2️⃣ 用神经网络 parameterize 发射/转移概率<br>3️⃣ 保持参数规模与传统独立离散模型相同 | 语音任务：音素分类、音段分割、聚类纯度 | 与独立离散模型比较，显示 **更好** 的音素分割 **（更高的聚类纯度）**，验证依赖建模的实用价值。 |

#### 共同趋势
- **任务层面的重新表述**（二分类、硬正样本）往往比单纯调参更有效。  
- **模型压缩与线性化**（PTQ、XNOR‑FORMER）正向 **边缘部署** 迈进，且 **量化不一定导致性能下降**，有时还能带来正则化效应。  
- **可微分增强**（Prefix‑tuning）与 **结构化依赖**（Neural HMM）提供了 **从数据层面提升表征质量** 的新路径。

---

### 4. 信息抽取、问答与可控生成

| 论文 | 关键贡献 | 方法亮点 | 数据集 | 结果概览 |
|------|----------|----------|--------|----------|
| **[7] Entity‑centered Cross‑document Relation Extraction** | 引入 **实体‑层文档上下文过滤器**（基于桥接实体）以及 **跨路径实体关系注意力**（Cross‑Path Entity Relation Attention），显著抑制噪声并利用跨文档路径交互。 | 1️⃣ 过滤器保留仅包含 **桥接实体** 的文本片段<br>2️⃣ 注意力层在不同文档路径之间共享实体信息 | CodRED（跨文档 RE 数据集） | F1 提升 **≥10%** 超越前沿方法。 |
| **[12] Diverse Parallel Data Synthesis for Cross‑Database Adaptation of Text‑to‑SQL Parsers** | **ReFill** 框架通过 **检索‑编辑**
