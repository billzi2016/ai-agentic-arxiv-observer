# 2021-10-15 · cs.CL · Part 1/1

> 论文数：63 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑10‑15 cs.CL 每日研究动态报告  

## 一、总体概览  

2021‑10‑15 cs.CL（Computation and Language）共收录 **63 篇** 论文，涉及跨语言/多语言建模、模型安全与公平、提示/元学习、文本生成与摘要、对话系统、代码检索、实体/知识抽取、语音技术以及模型压缩等多个热点方向。  

- **跨语言 / 多语言** 相关工作最多（≈ 15 篇），体现了“语种多样化 + 低资源迁移”仍是社区的核心驱动。  
- **安全、鲁棒与公平**（误信息、后门、社会偏见）在 QA、对话、语言模型解释等任务中得到系统化研究，标志着从 **“性能最高”** 向 **“安全可靠”** 的转向。  
- **提示学习、在‑上下文微调、元学习** 成为提升少样本适应性的关键技术，出现了从 **软提示迁移** 到 **任务子空间** 的系统性探索。  
- **摘要与生成** 方向不再局限于单文档，而是聚焦 **跨文档摘要、分段摘要、长文档抽取** 与 **压缩率控制**，显示出对信息组织与可控生成的更高需求。  
- **对话系统** 正在向 **统一式、跨模态、可解释** 的方向融合：从 **对话拆 disentanglement**、**情感‑因果抽取** 到 **统一聊天+任务导向体系**。  
- **模型效率**（压缩、稀疏、蒸馏、快速检索）在代码检索、GPT/Transformer 压缩、低资源语音、即时语音翻译等任务中得到广泛关注。  

下面分主题对每篇论文的核心贡献、技术特点、实验任务与主要实验结果进行详细梳理，并在每个主题内部先概括共性，再逐篇指出差异与亮点。  

---  

## 二、热点方向一：跨语言 & 多语言建模  

### 1. 方向共性  

- **利用跨语言共享资源**（实体链接、语言层级、写法统一等）来降低低资源语言的学习成本。  
- **多语言预训练模型**（M‑BERT、mBART、XLM‑R等）作为统一的特征提取器，进一步通过 **知识蒸馏**、**层次结构** 或 **自监督** 进行细化。  
- 强调 **负迁移**（negative transfer）检测与缓解，尤其在 **many‑to‑many**、**many‑to‑one** 场景下。  

### 2. 代表性工作  

| 论文 | 关键方法 | 任务/数据集 | 主要发现 |
|------|----------|--------------|----------|
| **[1] A Multilingual Bag‑of‑Entities Model** | 在 M‑BERT 上加入 **多语言实体特征**（Wikidata 同一实体统一 ID），实现 **零样本跨语种文本分类** | MLDoc、TED‑CLDC、SHINRA2020‑ML | 通过共享实体嵌入显著提升 zero‑shot 分类/实体类型化，优于最先进模型 |
| **[6] Hierarchical Knowledge Distillation (HKD)** | 按语言**类型学**构建语言组，先训练 **教师‑助理模型** 再自适应蒸馏至最终多语言模型 | TED multilingual (53 语种) | 有效抑制负迁移，平均提升约 **1 BLEU** |
| **[10] Cross‑Lingual Fine‑Grained Entity Typing** | 使用 **跨语言 Wikipedia 超链接** 构建训练数据，统一 **100+ 语种** 的细粒度实体类型预测 | 未见语言（如日语、塔米尔等） | 在未见语言/实体上显著超越字符串匹配基线 |
| **[33] Breaking Down Multilingual Machine Translation** | 对 **编码器/解码器** 分别进行单语/多语初始化，对比 **many‑to‑one** 与 **one‑to‑many** 的迁移效应 | 多语言 MT 基准 | 多语言训练对 **编码器** 通常有益；对 **解码器** 仅在低资源语言时有效 |
| **[35] mLUKE** | 在 24 语种的 **实体‑增强预训练**（实体 ID ↔ 词向量），在 downstream 跨语言任务中使用实体信息 | 多任务跨语言迁移、mLAMA | 实体嵌入提升语言无关特征抽取，prompt‑based 事实检索更准确 |
| **[34] milIE** | **迭代 OpenIE**：先抽取易抽取槽位再条件化抽取难槽位，支持 **多语言**（中、阿拉伯、加利西亚） | OpenIE 评测 | 迭代式模块化显著提升 F1，首个阿拉伯/加利西亚 OpenIE 基准 |
| **[3] Alternative Input Signals for MMT** | 用 **音标/拉丁化/音译** 统一不同文字系统，训练 **多源自我集成**（self‑ensemble）模型 | 印度语系 & 土耳其语系 | 在写法差异大时提升 **1.3 BLEU**，极少数据（5%）时提升 **+5 BLEU** |
| **[42] Why don’t people use character‑level MT?** | 系统性 **文献+实验调查** 对比字符级 vs 子词级 MT | WMT 竞赛数据 | 虽字符模型在噪声鲁棒性上稍好，但整体仍落后于子词模型，解释了其缺乏实际部署的原因 |
| **[47] Tricks for Training Sparse Translation Models** | 结合 **温度加热** 与 **密集预训练** 改善 **BASELayers** 稀疏多语言模型 | 多语言翻译基准 | 让稀疏模型收敛速度提升 **>2×**，性能超越普通稀疏基线 |
| **[18] Multilingual Speech Recognition using Knowledge Transfer across Learning Processes** | 将 **语言 ID 向量** 以及 **元学习目标 + SSL** 融合，跨任务显式转移学习 | 6 语种 ASR（内部数据） | 预训练+LEAP+SSL 组合在整体 WER 上下降 **≈ 3.5 %** |
| **[23] Scribosermo** | **微控制器级** (Raspberry Pi) 小模型，使用 **英语预训练模型迁移** 至德/法/西 | 德语等 STT 基准 | 在资源受限硬件上实现实时识别，尤其在德语上超越现有方案 |

> **趋势解读**  
> - **实体统一** 与 **语言层级** 成为跨语种知识共享的核心手段（[1],[35],[10]）。  
> - **写法统一**（音译、音标）可显著缓解 **字形差异** 带来的负迁移（[3]），对 **低资源语言** 训练尤为关键。  
> - **层次化蒸馏**（[6]）与 **稀疏/温度技巧**（[47]）显示出对 **多语言模型规模与负迁移** 的细粒度控制正在成为主流研究路径。  

---  

## 三、热点方向二：模型安全、鲁棒与公平  

### 1. 方向共性  

- **误信息 / 后门** 攻击被系统性注入评估，并提出 **检测或防御机制**（信息增益、鲁棒扰动、联合检测等）。  
- **社会偏见**（性别、种姓、宗教、种族）在 **多语言**、**问答**、**对话** 中的呈现方式被量化，提示 **文化‑语言特异性**。  
- **解释性** 与 **公平度量** 通过 **注意力、显著性** 或 **自监督任务** 进行可视化/量化。  

### 2. 代表性工作  

| 论文 | 关键贡献 | 任务/数据 |
|------|----------|-----------|
| **[2] Attacking Open‑domain QA by Injecting Misinformation** | 构建 **human‑written / model‑generated 虚假文档** 注入检索语料，评估对 **open‑domain QA** 的冲击 | 多模型、MLDoc、SQuAD‑style QA | 少量污染即导致 **大幅性能下降**；提出“误信息‑感知 QA”需求 |
| **[8] RAP: Robustness‑Aware Perturbations for Backdoor Defense** | 根据 **干净/中毒样本的鲁棒性差距** 生成 **词级扰动** 区分两者，提供理论可行性证明 | 情感与毒性检测 | 防御效果优于现有在线防御，计算开销低 |
| **[16] Socially Aware Bias Measurements for Hindi** | 首次在 **Hindi** 语料上衡量 **种姓/宗教** 偏见，发现与英文学偏见在词汇层面不同 | Hindi 语言模型 | 强调 **文化‑语言特异性** 在偏见评估中的重要性 |
| **[43] BBQ: A Hand‑Built Bias Benchmark for QA** | 手工构造 **19 项社会偏见** 的 QA 题目，分别测试 **上下文不足** 与 **上下文充足** 两种情形 | 英语 QA | 在信息不足时模型倾向 **刻板答案**，即使信息充分仍有 **3–5 %** 的偏见提升 |
| **[63] Detecting Gender Bias in Transformer‑based Models** | 利用 **注意力矩阵 (Q,K)** 计算性别‑职业关联得分，定位 **偏见入口** 与 **偏见流向** | BERT + Wikipedia | 注意力层（尤其 Q、K）比嵌入层更具偏见；层间出现 **周期性放大/削弱** |
| **[40] The World of an Octopus: How Reporting Bias Influences a Language Model's Perception of Color** | 创建 **CoDa** 颜色分布数据集，比较 **文本模型**、**多模态模型** 与 **人类感知** 的差异 | 521 常见物体颜色 | 文本模型更贴合 **报道偏差**（倾向“不说明显事实”），多模态模型能部分纠正 |
| **[30] Generating Natural Language Adversarial Examples through an Improved Beam Search** | 通过 **改进的 Beam Search** 高效生成对抗样本；攻击成功率 100% 且查询次数比基线减少 **4–6.5 倍** | IMDB、SST‑2 等四数据集 | 高效且具 **良好迁移性**，对模型安全评估价值大 |
| **[58] Generated Knowledge Prompting for Commonsense Reasoning** | 先让语言模型 **生成外部知识** 再作为额外输入，实现 **knowledge‑free** 的常识推理提升 | NumerSense、CommonsenseQA 2.0、QASC | 在未使用结构化 KB 情况下取得 **SOTA**，展示大模型自生成知识的潜力 |
| **[59] Probing as Quantifying Inductive Bias** | 将 **Probe** 重新定义为 **归纳偏置度量**，提出 Bayesian 框架解决传统 probing 的悖论 | 多任务实验 | 发现 **fastText** 在某些任务的归纳偏置优于 **BERT** |
| **[61] Evaluating the Faithfulness of Importance Measures** | 提出 **Recursive ROAR**：递归遮蔽 “重要” token 并重新训练，以衡量解释的 **faithfulness** | 8 数据集、LSTM‑Attention、RoBERTa | 重要性度量的可信度 **依赖模型和任务**，挑战了之前的统一结论 |

> **趋势解读**  
> - **误信息/后门** 攻击从 **检索层**（[2]）到 **模型内部扰动**（[8]）都得到系统化防御，说明 **安全评估已进入标准实验管线**。  
> - **跨语言/文化偏见** 正在从 **英美数据** 向 **Hindi、中文、其他语言** 拓展，研究逐步关注 **语言特有的社会结构**（[16]）。  
> - **报告偏差** 与 **多模态弥合**（[40]）首次定量展示文本模型对常识“缺失”的根源，为 **
