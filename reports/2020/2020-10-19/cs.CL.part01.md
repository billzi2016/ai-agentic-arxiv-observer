# 2020-10-19 · cs.CL · Part 1/1

> 论文数：31 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑10‑19 cs.CL（计算语言学）每日研究动态报告**  
（共 31 篇最新论文，以下内容全部基于摘要，未作任何捏造）

---

## 一、热点方向概览

| 方向 | 涉及篇数 | 代表性主题 |
|------|----------|------------|
| 信息抽取 / 知识图谱（KG） | 5 | 开放属性抽取、跨语言关系分类、少样本 KG 完成、知识图谱补全用于药物再利用 |
| 科学文献处理与摘要 | 2 | 无监督多文档摘要、BART‑based 科学/通俗摘要 |
| 机器翻译（MT）与多语言 NMT | 6 | 非自回归翻译、模块化多语言模型、 Elastic Weight Consolidation 预训练、文档级上下文、术语约束的后编辑、低资源语音‑文本翻译 |
| 问题生成 / 问答（QA） | 6 | 多跳问题生成、自然问题→非自然问题投射、干扰项生成、摘要导向问句、技术领域 QA、鲁棒 Text‑to‑SQL |
| 句法/结构分析 & 语言模型探查 | 7 | 名字标注的全局注意、BERT 知识保持/遗忘、无监督成分句法解析、冷启动主动学习、越南语成分句法、句子边界检测、跨语言实体链接 |
| 生成式辅助任务 / 交叉模态 | 3 | 查询感知点评生成、代码检索对抗学习、生成式干扰项过滤 |
| 专业领域应用 | 4 | COVID‑19 药物再利用、智能医疗问诊系统、公共卫生可解释事实核查、字幕驱动的低资源 ST 语段切分 |
| 数据集/评测资源 | 3 | RELX 跨语言关系分类、PySBD 句子切分、ColloQL NLS‑SQL 数据集 |

> **总体趋势**：  
> 1. **跨模态/跨语言融合** 越来越受关注，尤其是把 KG、语言模型和多语言预训练统一到同一框架（如 1、11、12、19、22）。  
> 2. **“少数据”技术**（主动学习、少样本 KG、无监督/弱监督生成）在实际工业场景的落地潜力凸显。  
> 3. **文档级/全局信息** 被广泛引入到传统的句级任务（如 3、8、15、31），显示出提升细粒度推理的能力。  
> 4. **可解释性与人机交互** 成为评估新模型的关键维度（14、30、31），尤其在医学/公共健康等高风险领域。

---

## 二、信息抽取 & 知识图谱（KG）方向

| # | 论文 | 任务 | 方法亮点 | 实验/结果 |
|---|------|------|----------|-----------|
| 1 | **Knowledge‑guided Open Attribute Value Extraction with Reinforcement Learning** | 为新出现实体抽取属性值 | 将 Knowledge Graph 作为“外部知识”，利用 Deep Q‑Network 进行序列化比较，过滤噪声答案；框架可嵌入任意 IE 系统 | 在多个基线上提升 **16.5–27.8 %** 的抽取准确率 |
| 11 | **The RELX Dataset and Matching the Multilingual Blanks for Cross‑Lingual Relation Classification** | 跨语言关系分类 | 两种模型：Multilingual BERT 基线 + 通过 distant supervision 预训练的多语言模型；提供 **RELX**（5 语种）和 **RELX‑Distant**（数十万远程标注句） | 新模型在全部语言上显著超越基线 |
| 14 | **Unsupervised Expressive Rules Provide Explainability and Assist Human Experts Grasping New Domains** | 无监督聚类+规则解释 | 通过可读规则将未标注文档聚类到显著类别，规则本身即为解释；大量人类实验评估规则的可解释性与实用性 | 规则在目标类别识别上表现优异，用户研究证实可解释性 |
| 19 | **Drug Repurposing for COVID‑19 via Knowledge Graph Completion** | 基于 KG 的药物再利用 | 从 PubMed & COVID‑19 文献抽取 **SemRep** 三元组 → 过滤 + BERT 分类器 → 构建 KG → 5 种 SOTA KG 完成模型（TransE 成绩最好） | 识别出已知药物以及 **5** 个新候选（paclitaxel 等），并给出机制解释 |
| 22 | **Adaptive Attentional Network for Few‑Shot Knowledge Graph Completion** | 少样本 KG 完成（Link Prediction） | 动态邻居编码器 + query‑aware 聚合器，分别对实体角色与参考对贡献进行自适应加权 | 在两个公开数据集上在不同 shot 设置下均创 **SOTA** |

**共性总结**  
- **外部结构化知识**（KG、远程监督）被用来 **提升噪声过滤** 或 **补全稀缺事实**。  
- **强化学习/自适应注意力** 成为在少样本或弱监督环境下捕捉细粒度语义的主要手段。  
- **可解释性**（14）和 **跨语言可迁移**（11）是实现实际业务化的关键。

---

## 三、科学文献处理与摘要生成

| # | 论文 | 任务 | 方法 | 关键创新 |
|---|------|------|------|----------|
| 2 | **SciSummPip: An Unsupervised Scientific Paper Summarization Pipeline** | 多文档科学摘要（LongSumm 共享任务） | 基于 **SciBERT** 的句子表征 + PageRank 进行内容选择 + 句子图聚类 + 生成摘要；加入摘要长度约束以适应科学文档 | 在训练集和blind test上均显著优于基线，BERTScore 验证模块鲁棒性 |
| 6 | **Dimsum @LaySumm 20: BART‑based Approach for Scientific Document Summarization** | 生成 **通俗（lay）摘要** | 采用 **BART** 生成模型 + 句子标签作为额外监督信号（引导模型关注可读性） | 在 CL‑LaySumm 2020 共享任务中取得 **Rouge‑1 F1 = 46.00 %** |

**共性**：两篇均采用 **预训练语言模型**（SciBERT、BART）做句子/文档表征，强调 **无监督/弱监督** 与 **任务特化约束**（摘要长度、句子标签）对科学文献的适配性。

---

## 四、机器翻译（MT）与多语言 NMT

| # | 论文 | 方向 | 方法核心 | 实验亮点 |
|---|------|------|----------|----------|
| 3 | **Infusing Sequential Information into Conditional Masked Translation Model with Self‑Review Mechanism** | 非自回归翻译 | 在 CMTM 中加入左‑to‑right 掩码 → **Self‑Review** 机制让解码器自行检查每个词是否需要替换 | 在 WMT14/16 上 **+1 BLEU** 于多种 NA‑MT 基线；经蒸馏后甚至超越左到右 Transformer，解码更快 |
| 12 | **Revisiting Modularized Multilingual NMT to Meet Industrial Demands** | 模块化多语言 NMT（M2）| 只在同语言对之间共享模块；通过 **多路训练** 与 **模块增量** 方式避免容量瓶颈 | 增量模块的零-shot 性能可比监督模型，且更易维护，符合工业部署需求 |
| 13 | **Unsupervised Pretraining for Neural Machine Translation Using Elastic Weight Consolidation** | 预训练+EWC 迁移 | 用两语言模型初始化 encoder/decoder → 在平行数据上 **EWC** 防止忘记单语 LM 任务 | 与仅使用语言模型正则化的方法同等 BLEU，收敛速度 **2‑3×** 更快；但若任务不相近，EWC 效果下降 |
| 15 | **Diving Deep into Context‑Aware Neural Machine Translation** | 文档级上下文 NMT | 系统性比较 4 种文档级模型 across 4 领域；分析 pronoun、标题翻译等细粒度任务 | 没有单一“最优”模型；对特定任务（代词消解）有明显提升；**文档级 back‑translation** 有效弥补文档对齐数据缺口 |
| 20 | **Incorporating Terminology Constraints in Automatic Post‑Editing** | 术语约束的 APE | 同时构建 **自回归** 与 **非自回归** APE 模型，训练时加入 **词汇约束**；用数据增强提升复制能力 | 在 EN‑DE 上保留 **95 %** 术语且提升整体 BLEU；提出的增广技巧显著提升鲁棒性 |
| 25 | **Subtitles to Segmentation: Improving Low‑Resource Speech‑to‑Text Translation Pipelines** | ASR 输出段落切分（为后续 MT 做准备） | 采用 **字幕** 数据训练分段模型；加入 POS 与依存标签（从未切分的 ASR 输出来的噪声句法信息） | 在立陶宛语、保加利亚语上提升分段质量；下游 MT、跨语言检索与人工评估均有正向收益 |

**趋势解读**  
- **非自回归 + 序列审查**（3）展示了在保持高速度的同时弥补顺序依赖的思路。  
- **模块化共享**（12）和 **EWC**（13）体现了工业界对 **可维护、快速收敛** 的强需求。  
- **文档级上下文**（15）仍是提升细粒度翻译质量的关键，但没有“一刀切”方案。  
- **术语约束**（20）和 **前处理分段**（25）显示了机器翻译在 **专业、低资源** 场景的细化需求。

---

## 五、问题生成与问答（QA）系统

| # | 论文 | 任务 | 方法 | 关键贡献 |
|---|------|------|------|----------|
| 5 | **Multi‑hop Question Generation with Graph Convolutional Network** | 多跳问句生成（HotpotQA） | **MulQG**：多跳编码 + GCN 融合证据段落 → Encoder Reasoning Gate 融合多层信息 | 自动化 **段落级** 多跳推理，无需句子级标注；在人评估中多跳完整度提升 **20.8 %** |
| 10 | **Understanding Unnatural Questions Improves Reasoning over Text** | 程序员‑解释器框架的 CQA | 先用 **synthetic (question, action)** 对生成 “机器式”非自然问题 → 训练语义解析器；再学习 **自然问题→非自然问题** 投射模型 | 仅靠合成数据即可 **超越** 基于真实标注的最先进模型 |
| 18 | **Better Distractions: Transformer‑based Distractor Generation and Multiple Choice Question Filtering** | MCQ 干扰项生成 | 在 **RACE** 上 fine‑tune **GPT‑2** 生成三条干扰项；用 **BERT** QA 模型过滤不可回答的题目 | 文本生成指标上突破前作；人评证实干扰质量高，过滤对提升无显著影响 |
| 24 | **Summary‑Oriented Question Generation for Informational Queries** | 生成摘要导向的自解释式问题（SQ） | **BERT‑based Pointer‑Generator** 在 **Natural Questions** 数据上训练 → 生成可变长度答案段落的提问 | 在 NQ 上实现 **BLEU‑4 = 20.1**（SOTA）；对新闻文本迁移表现更好，且经人类评审确认更易被 QA 系统回答 |
| 26 | **Technical Question Answering across Tasks and Domains** | 技术论坛 QA（检索+阅读理解） | 可调节的 **joint learning** 框架：统一训练文档检索与阅读理解模块 | 在 **TechQA** 数据上显著超过已有最先进方法，对低资源技术领域表现尤佳 |
| 31 | **ColloQL: Robust Cross‑Domain Text‑to‑SQL Over Search Queries** | 口语化自然语言 → SQL | 数据增强 + **sampling‑based content‑aware BERT**（ColloQL） 处理噪声搜索式查询；新建 NLS‑SQL 评测集 | 在 WikiSQL 上不使用执行导向解码即可达到 **84.9 % (logical)** 与 **90.7 % (execution)**，为目前最佳非导向模型 |

**共性与趋势**  
- **“噪声”或 “非自然” 输入** 被视为提升模型鲁棒性的关键（10、31），通过 **投射或数据增强** 把真实用户查询映射到模型易处理的形式。  
- **图结构/跨段落推理**（5）和 **多任务联合学习**（26）表明，**信息检索 + 推理** 的端到端框架正在成为技术领域 QA 的主流。  
- **干扰项/多选题生成**（18）与 **摘要导向提问**（24）显示了生成式技术在**教育**和**搜索交互**中的新需求。

---

## 六、句法/结构分析 & 语言模型探查

| # | 论文 | 任务 | 方法 | 主要发现 |
|---|------|------|------|----------|
| 8 | **Global Attention for Name Tagging** | NER（人名标注） | 融合 **局部、文档、语料库** 级上下文；通过 **global attention** + gating** 动态加权 | 在 CoNLL‑
