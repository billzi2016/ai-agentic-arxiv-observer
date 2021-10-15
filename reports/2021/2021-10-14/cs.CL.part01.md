# 2021-10-14 · cs.CL · Part 1/1

> 论文数：61 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑10‑14 cs.CL 每日研究动态报告  
（共计 61 篇论文，全文基于摘要撰写，未作任何捏造或推断）

---

## 一、热点方向概览  

| 方向 | 代表性论文（篇号） | 关键技术/资源 | 主要应用场景 |
|------|-------------------|----------------|--------------|
| 临床与生物医学 NLP | 1、16、42 | **MIMICause**、**eHealth**、**BI‑RADS BERT** | 病历因果抽取、中文医学语言模型、乳腺放射报告结构化 |
| 口语/语音‑文本交叉 | 2、17、47、60、61 | **Podcast intro detection**、**APL embeddings**、**Spoken ObjectNet**、**Posterior‑guided retriever**、**CORAA** | 播客结构分段、误读检测、跨语言语音检索、对话生成、巴西葡萄牙语 ASR |
| 多语言、跨语言与跨模态 | 5、13、21、25、30、31、43、54、58 | **GenTyDiQA**、**Rethinking self‑supervision**、**MB‑M2M NMT**、**RocketQA**、**SAM routing**、**LT4SG 研究方法**、**Composable sparse fine‑tuning**、**GlobalWoZ**、**CCQA** | 跨语言问答、文本连贯性、低资源翻译、稀疏模型、社会公益技术、跨语言对话、大规模 QA 预训练 |
| 模型鲁棒性与安全（对抗、噪声、幻觉） | 3、6、9、15、29、44、59、41、46 | **StyleAttack**、**Learnability‑robustness hypothesis**、**CaPE**、**Transformer‑nested‑recursion**、**Statistical noise modeling**、**Feature‑feedback under shift**、**Spurious‑correlation detection**、**Neural rationale critique**、**Delphi** | 文本风格攻击、扰动学习性解释、摘要幻觉抑制、递归结构缺陷、噪声适应、分布转移、解释可靠性、机器伦理 |
| 参数高效与模型再利用 | 4、30、43、48、53、63 | **bert2BERT**、**SAM routing**、**Composable SFT**、**UniPELT**、**P‑Tuning v2**、**LFPT5** | 迁移大模型、稀疏激活、可组合微调、统一高效调参、终身少样本学习 |
| 信息抽取与结构化预测 | 7、8、14、33、35、45、56、57、64 | **Transformer²**、**Neural‑Attention‑aware topic model**、**DANN**、**Query‑and‑extract Event Extraction**、**Triaffine NER**、**LAGr**、**Evidence‑supervised Doc‑IE**、**Cross‑topic stance 再现**、**WMDecompose** | 文本分段、主题建模、双关词定位、事件抽取、嵌套实体、语义解析、可解释文档抽取、立场检测、社会语料解释 |
| 文本生成、摘要与对话 | 9、22、27、34、38、39、40、52、54、55 | **CaPE**、**Seq2Seq‑as‑generation for ACSA**、**Few‑shot style transfer**、**RecInDial**、**SaFeRDialogues**、**CoCoSum**、**Sentence‑aware contrastive retrieval**、**RGF counterfactual QA**、**GlobalWoZ**、**Large‑scale sense induction** | 摘要事实性、情感类别生成、低资源风格迁移、对话推荐、对话安全反馈、比较性摘要、检索对比学习、对抗性 QA、跨语言任务导向对话、语义感知词义诱导 |
| 知识注入与常识推理 | 11、26、28、32、45、46 | **Symbolic Knowledge Distillation**、**Semantic‑mid‑tuning**、**PARE**、**MReD**、**LAGr**、**Delphi** | 从通用 PLM 生成常识图、结构化语义对齐、远程监督关系抽取、结构可控生成、图结构语义解析、机器伦理推理 |

> **总体趋势**  
1. **跨语言/跨模态力量增强**：从 **GenTyDiQA**、**MB‑M2M NMT**、**GlobalWoZ** 到 **CCQA**，均显示出大规模、多语言训练语料的构建与利用正成为提升模型普适性的关键。  
2. **模型效率与再利用**：**bert2BERT**、**SAM routing**、**Composable SFT**、**UniPELT**、**P‑Tuning v2** 等工作表明，**“大模型+高效微调”** 正取代“从零预训练”。  
3. **鲁棒性安全成为硬核议题**：**StyleAttack**、**CaPE**、**Transformer‑nested‑recursion**、**Feature‑feedback under distribution shift**、**Spurious‑correlation mitigation** 等展示了从对抗攻击到幻觉、噪声、伦理全链路的系统性关注。  
4. **结构化信息抽取与可解释性并进**：**Transformer²**、**Triaffine NER**、**LAGr**、**WMDecompose** 等方法通过 **层次/图结构** 或 **注意力机制** 强化 **语义连贯性** 与 **可解释证据**。  
5. **资源构建力度空前**：**MIMICause**、**Podcast intro**、**Spoken ObjectNet**、**CORAA**、**MReD**、**CCQA**、**GlobalWoZ** 等数据集为后续研究提供了 **噪声真实**、**多语言**、**跨模态** 的实验平台。

---

## 二、热点方向详解与代表性工作  

### 1. 临床与生物医学 NLP  

| 论文 | 核心贡献 | 方法亮点 | 任务与数据 |
|------|----------|----------|------------|
| **[1] MIMICause** | 首次提出 **因果关系类型** 的标注指南，构建 2714 条临床笔记因果标注语料；提供四种基于语言模型的因果抽取基线（macro‑F1 = 0.56）。 | 高 **Fleiss’ κ = 0.72** 表明标注一致性；从 **单句** 与 **跨句** 两种范围捕获显式/隐式因果。 | 目标：从 **MIMIC‑III**（2018 n2c2 任务）中抽取 **生物医学概念** 之间的因果方向与类型。 |
| **[16] eHealth** | 从零训练 **中文医学 PLM**；提出 **多层次文本判别**（token‑level + sequence‑level）预训练框架。 | 生成器‑判别器对抗式学习，能够 **恢复被破坏的 token**，并区分同源与异源序列扰动。 | 实验覆盖 11 项 **中文医学理解** 任务（如疾病分类、药物抽取），显著优于已有中文医学模型。 |
| **[42] BI‑RADS BERT** | 基于 **乳腺放射报告** 预训练 BERT，并加入 **章节分割** 辅助特征，实现 98% 的章节分类准确率。 | 将 **结构化段落信息** 融入 token 表示，实现 **字段抽取**（如密度、癌症史）整体 95.9% 的准确率，提升 17%。 | 任务：从自由文本乳腺报告中结构化提取 **BI‑RADS** 章节与关键临床字段。 |

**共性**：均聚焦 **专业领域文本**（医学）稀缺标注，利用 **自监督或弱监督** 预训练提升下游任务表现；**结构化信息（章节、因果、序列判别）** 被证明对提升模型可解释性与性能至关重要。  

**差异**：  
- **[1]** 侧重 **因果抽取**（关系层面），标注颗粒度为 **概念对**。  
- **[16]** 采用 **对抗式判别** 同时学习 **token 与序列** 级别表征，强调 **跨句一致性**。  
- **[42]** 把 **报告段落结构** 直接显式建模，展示了 **章节信息** 对下游字段抽取的强驱动。  

### 2. 口语/语音‑文本交叉  

| 论文 | 核心贡献 | 方法亮点 | 任务与数据 |
|------|----------|----------|------------|
| **[2] Podcast intro detection** | 首次构建 **400+ 集 podcast 自动转录** 数据集，标注每集 **intro** 位置；使用 **BERT‑based Transformer** 与 **词替换增强** 实现显著提升。 | 通过 **噪声强化**（ASR 错误模拟）证明模型可以捕获 **结构化段落信息**。 | 任务：从嘈杂的 **ASR 转录** 中定位 **介绍段**（提供主题、主持人、嘉宾信息）。 |
| **[17] APL embeddings for MD&D** | 将 **Acoustic、Phonetic、Linguistic** 三类嵌入联合用于 **误读检测与诊断**，在 **L2‑ARCTIC** 数据上提升 **9‑10%** 的关键指标。 | 通过 **ASR 预训练的 phonetic embeddings** 作为 **隐式音素信息**，弥补人工音素标注的稀缺。 | 目标：在 **二语学习者** 语音中检测误读并给出诊断。 |
| **[47] Spoken ObjectNet** | 构建 **跨模态、去偏差** 的 **Spoken ObjectNet**，基于 **ObjectNet** 图像控制，提供 **bias‑controlled spoken captions**。 | 采用 **语言模型校验** 与 **多种噪声消除** 方案提升 caption 质量；实验表明 **跨数据集评估** 显著下降，验证了偏差控制的有效性。 | 任务：评估 **跨模态检索**（图片‑语音、语音‑图片）时模型对 **真实场景偏差** 的鲁棒性。 |
| **[60] Hindsight** | 引入 **posterior‑guided retriever**：在训练时利用目标输出回溯检索最相关段落，提升检索 Top‑10 相关度 **23%**，生成响应更具 **信息依据**。 | 基于 **ELBo** 最大化的 **后验分布 Q**，实现检索‑生成的 **端到端协同学习**。 | 对话生成（Wizard of Wikipedia），检索增强的开放式对话。 |
| **[61] CORAA** | 首个 **巴西葡萄牙语** 大规模 **自然、随意语音** 语料（≈291h），包含 **欧洲葡萄牙** 小量；提供 **Wav2Vec‑2.0** 预训练模型（WERR ≈ 24%）。 | 通过 **人工校验** 保证转录质量；数据覆盖 **口语、噪声、方言**，填补了葡萄牙语 **随意语音** 资源空白。 | 任务：提升 **ASR** 在 **自然口语** 场景的鲁棒性与准确率。 |

**共性**：所有工作都在 **噪声真实**、**ASR 错误** 环境下进行，强调 **数据增强** 与 **跨模态对齐** 对模型鲁棒性的帮助。  

**差异**：  
- **[2] / [47]** 关注 **文本结构**（intro，caption）与 **多模态 bias**，侧重 **定位 / 检索**。  
- **[17] / [61]** 更聚焦 **语音特征** 与 **发音错误诊断 / ASR**。  
- **[60]** 则把 **检索** 视为 **生成的后验**，创新性在于 **训练阶段的 “回顾检索”**，提升了 **开放式对话** 的信息可靠性。

### 3. 多语言与跨语言技术  

| 论文 | 核心贡献 | 方法亮点 | 任务与数据 |
|------|----------|----------|------------|
| **[5] GenTyDiQA** | 将 **TyDiQA** 扩展为 **GenTyDiQA**（5 语言完整句子答案），提出 **跨语言 GenQA** 模型，利用 **多语言 passage** 进行答案生成。 | 跨语言 **answer‑sentence generation**，在 **Arabic、Bengali、Japanese、Russian** 上均超越句子检索基线。 | 任务：跨语言 **开放域问答**，生成完整答案而非仅检索句子。 |
| **[13] Rethinking self‑supervision** | 在 **对比学习** 中提升 **负样本密度**（硬负样本 + 全局负样本队列），显著提升 **文档连贯性** 评估。 | 采用 **momentum encoder** 与 **大规模负样本队列**，在真实任务上提升 **coherence** 评分。 | 目标：提升 **生成文本连贯性** 评估模型的普适能力。 |
| **[21] MB‑M2M NMT** | 系统性评估 **多桥（非英）多语种 NMT**，证实 **低资源语言对** 的平行语料可抽取；在 **非英‑中心** 数据有限的情况下，模型可 **超越枢纽翻译**。 | 将 **非英‑英‑英** 三向桥接模型与 **Any‑English**、**English‑Any** 对比，展示 **单模型全方向覆盖**。 | 任务：**多语种机器翻译**（many‑to‑many），包括低资源语言对。 |
| **[30] SAM routing** | 提出 **Switch‑and‑Mixture (SAM)** 层级路由，允许在同一 GPU 上 **激活多个专家**，在稀疏激活模型中显著提升 **激活专家数目** 与 **性能**。 | 通过 **层级路由** 在不增加通信成本的前提下 **并行激活** 多 expert，
