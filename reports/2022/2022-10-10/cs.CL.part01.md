# 2022-10-10 · cs.CL · Part 1/1

> 论文数：41 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑10‑10 cs.CL 每日研究动态报告  
（共 41 篇论文，全部基于摘要信息撰写）

---

## 1️⃣ 本日热点方向概览

| 方向 | 涉及篇数 | 主要议题 |
|------|----------|----------|
| **参数高效微调 / 轻量化模型** | 4（[1] PASTA、[4] XPrompt、[38] Multi‑CLS BERT、[22] Knowledge Prompts） | 只调少量参数即可获得接近全量微调的性能，降低部署成本。 |
| **事实核查与信息可信度** | 4（[2] CrowdChecked、[20] CURT、[20] Claim‑Span Identification、[23] 自动检测已核查 Claim） | 利用已有事实核查记录或社交媒体标注，构建大规模训练数据；提升自动核查系统的召回率与可解释性。 |
| **模型鲁棒性 / 安全评估** | 5（[5] AUC 失效分析、[25] Robust Contrastive Pretraining、[21] 不确定性量化、[24] Metaphorical Paraphrase、[34] Faithful TempRel） | 诊断传统评价指标的局限，提出噪声鲁棒或置信度校准方法。 |
| **多语言、低资源 & 跨模态** | 7（[15] YFACC、[3] QNLP‑Japanese、[30] SMiLE、[35] Multilingual Distillation、[29] 知识蒸馏转移集、[31] CORE、[28] Hierarchical3D Adapters） | 关注低资源语言（Yorùbá、儿童文本）、跨语言知识迁移、视觉‑语言对齐、知识图谱链接预测等。 |
| **常识、语义推理与知识注入** | 5（[12] 儿童文本与常识、[13] Idiom‑aware NMT、[22] Knowledge Prompts、[18] BoOQA、[30] SMiLE） | 探索如何让模型更好地捕获隐式常识、方向性蕴含、成语/隐喻等。 |
| **可解释性与评价指标** | 4（[33] REV、[36] SESCORE、[34] Dirichlet‑Priored TempRel、[43] 不在本列表） | 从信息论到错误合成，提供更细粒度、可信的评估手段。 |
| **生成任务的控制/多模态** | 4（[7] Duality Fine‑tuning for Headline Generation、[19] 可读性可控生物医学摘要、[26] 知识丰富图像描述、[28] 长视频‑文本摘要） | 在数据稀缺、阅读水平、跨模态信息等约束下实现高质量生成。 |

> **简要结论**：当日研究聚焦于 **“更少参数、更高鲁棒、更强跨语言/跨模态”** 三大趋势。尤其是参数高效微调与噪声鲁棒性成为热点，说明社区正努力将大型预训练模型落地到资源受限或安全敏感的真实场景。

---

## 2️⃣ 代表性工作详解（按方向分类）

### 2.1 参数高效微调 / 轻量化模型  

| 论文 | 关键创新 | 适用模型 & 任务 | 实验亮点 |
|------|----------|-----------------|----------|
| **PASTA**（[1]） | 只修改 **特殊 token**（如 `[CLS]`、`[SEP]`）的表示，并在每层自注意力前加入微调；参数占比仅 **0.029 %**。 | BERT 系列在 **文本分类、NER** 等 NLU 任务；可直接部署多任务模型。 | 在多项基准上几乎匹配全量微调，展示特殊 token 在语言模型中的核心作用。 |
| **XPrompt**（[4]） | 采用 **Lottery Ticket Hypothesis** 与 **层次化结构化剪枝** 消除 “负面” Prompt token，得到 **极小 Prompt**。 | 对 **11B 以下** 的 PLM 进行 **SuperGLUE** 任务微调。 | 在中小规模模型上显著缩小 Prompt 与全量微调的性能差距。 |
| **Multi‑CLS BERT**（[38]） | 在同一模型内部引入 **多个 CLS token**，通过多目标学习鼓励它们学习不同的决策视角，实现**类似 5‑路 ensemble**的效果，却只需一次前向传播。 | GLUE / SuperGLUE 上的 **CLS‑based** 分类任务。 | 在仅 100 条训练样本的极端小数据情境下，甚至超越 BERT‑Large，计算/显存仅为传统 ensemble 的 **1/4**。 |
| **Knowledge Prompts (KPs)**（[22]） | 将 **软 Prompt** 视作 **外部记忆**，在 **知识库** 上进行自监督训练，使其捕获结构化知识；可独立于下游任务使用。 | 任何冻结的 PLM；在 **知识密集型任务**（问答、事实抽取）上提升。 | 实验显示 KPs 能显式建模训练数据的结构，并在多任务上提升表现。 |

**共性**：均围绕 **“只调少量参数”** 展开，通过 **特殊 token、Prompt 剪枝、多 CLS、软知识 Prompt** 四种策略实现。  
**差异**：PASTA侧重 **模型内部 token 表示**，XPrompt 使用 **结构化剪枝**，Multi‑CLS 强调 **内部 ensemble**, 而 KPs 把 **知识注入** 视为微调手段。

---

### 2.2 事实核查与信息可信度  

| 论文 | 数据来源 | 方法核心 | 主要贡献 |
|------|----------|----------|----------|
| **CrowdChecked**（[2]） | 通过 **用户在推特中附带的事实核查链接** 自动收集 **33 万** tweet‑article 对。| 在噪声标注下使用 **自适应训练（modified self‑adaptive training）** 进行 **远程监督** 学习。 | 在 CLEF’21 CheckThat! 测试集上提升 **2%** 绝对分数；公开代码/数据。 |
| **CURT / Claim Span Identification**（[20]） | 手工标注 **7.5k** 推特，提供 **token‑level** claim span。| 使用 **Adapter‑based RoBERTa（DABERTa）** 进行序列标注，并提供 **标注指南**。 | 在多指标上比基线提升 **≈1.5 分**，为自动划分 claim 提供高质量训练资源。 |
| **Empowering the Fact‑checkers!**（[20]）| 同上，聚焦于 **自动抽取 claim‑worthy 片段**，帮助人工核查。| 任务定义为 **Claim Span Identification (CSI)**，并对模型进行 **误差分析、消融实验**。 | 通过公开大规模标注数据与基准，推动事实核查系统向 **细粒度抽取** 方向发展。 |
| **Detecting Previously Fact‑Checked Claims**（[2]）| 与上文 **CrowdChecked** 同属，强调 **已有核查记录的复用**。| 端到端框架结合 **噪声数据** 与 **远程监督**，解决训练数据稀缺。| 在 CLEF’21 基准上实现 **state‑of‑the‑art** 提升。 |

**共性**：均利用 **社交媒体中的弱标注**（用户自带链接、手工标注）扩充训练数据，解决 **已核查 claim 稀缺** 的痛点。  
**差异**：CrowdChecked 更侧重 **大规模数据挖掘与噪声学习**，而 CURT/CSI 强调 **精细粒度的 token‑level 标注** 与 **模型适配（Adapter）**。

---

### 2.3 模型鲁棒性、评价指标与安全

| 论文 | 关注点 | 方法/分析 | 关键发现 |
|------|--------|------------|-----------|
| **AUC 失效模式 & 替代指标**（[5]） | 选择 **AUC** 评估 **选择性回答**（selective answering）在安全关键任务中的局限。| 提出 **三种新指标** 纠正 AUC 的偏差，实验 10 种模型。| 大模型并不必然在选择性回答上更好，提示需重新审视安全评估标准。 |
| **Robust Contrastive Pretraining (RCP)**（[25]） | 跨语言 **噪声鲁棒性**（拼写、语法错误）。| 在 **多语言预训练** 阶段加入 **数据增强 + 对比损失**。| 在五语言、四任务的 zero‑shot 设置中提升 **sentence‑level +3.2%**、**seq‑labeling +10 F1**。 |
| **Uncertainty Quantification 大规模实证**（[21]） | PLM **校准**（confidence）在 **领域迁移** 下的表现。| 系统比较 **ELECTRA vs. 其他 PLM、Temp Scaling vs. MC‑Dropout、Focal Loss** 等组合。| 推荐 **ELECTRA + 大模型 + Temp Scaling + Focal Loss** 为最可靠的配置。 |
| **Directional Inference (BoOQA)**（[18]） | LMs 在 **方向性蕴含**（predicate entailment）上的学习能力。| 构建 **BoOQA** 多语言基准，评估现有 LM‑prompt 模型。| 现有模型在方向性推理上表现差，说明 NLI 评测未覆盖此类推理。 |
| **Faithful TempRel Extraction**（[34]） | 事件时间关系抽取的 **可信度** 与 **偏差抑制**。| 使用 **反事实分析、加入时态特征、Dirichlet Prior + 温度标定**。| 在 MATRES 系列数据上提升 **faithfulness**，尤其在分布转移时表现更稳。 |

**共性**：均指出 **传统评估指标或训练方式** 在安全/鲁棒情境下的不足，并通过 **新指标、对比学习、贝叶斯置信度、反事实分析** 等手段改善。  
**趋势**：从 **“准确率”** 转向 **“可信度、鲁棒性、可解释性”**，为模型在实际部署（尤其是安全关键领域）奠定基础。

---

### 2.4 多语言、低资源与跨模态

| 论文 | 数据/语言 | 任务 | 关键技术 |
|------|----------|------|----------|
| **YFACC**（[15]） | **Yorùbá**（低资源语言）+ 6k Flickr 图像 | 跨语言 **关键词定位**（视觉‑语音对齐） | 单说话人音频 + 英文视觉标签 → attention‑based VGS 模型 |
| **儿童文本与常识**（[12]） | 多语种 **儿童读物** 语料 | 常识知识抽取（增强 LM） | 微调 **childBERT**（少量儿童文本）显著提升 **commonsense** 任务表现 |
| **SMiLE**（[30]） | 多语言 **知识图谱**（四数据集） | 链接预测（Link Prediction） | **Schema‑augmented 多层对比学习** + 负样本采样 |
| **Multilingual Distillation with Contrastive Learning**（[35]） | 低资源语言句子对 | 语句相似度/平行语料过滤 | 对比学习 + 蒸馏，超越 LASER、LaBSE |
| **Knowledge Distillation Transfer Sets**（[29]） | 多语言 **teacher‑student** 蒸馏 | NLU（Domain / Intent / NER） | 通过 **任务专属数据** 作为 **transfer set**（比通用语料更有效） |
| **CORE**（[31]） | 英文 **NLI / Sentiment** 数据 | Counterfactual Data Augmentation | **检索 + 编辑**（dense retrieval + LLM few‑shot）生成多样化对立样本 |
| **Hierarchical3D Adapters**（[28]） | TV 剧 **长视频 + 对话转录** | 长视频‑文本摘要 | **Adapter**（层次结构）只调 **3.8%** 参数，显著提升多模态摘要效果 |

**共性**：通过 **数据层面的创新**（低资源语料、跨语言噪声集、检索增强）或 **模型层面的适配**（Adapter、对比学习）实现 **跨语言/跨模态的性能提升**。  
**差异**：YFACC 侧重 **视觉‑语音对齐**，儿童文本工作侧重 **常识显式化**，SMiLE 与 [35] 关注 **知识图谱、句子向量**，而 CORE 与 [28] 则在 **生成任务** 中利用检索或层次适配提升多样性与效率。

---

### 2.5 常识、语义推理与知识注入

| 论文 | 目标 | 方法 | 结果亮点 |
|------|------|------|----------|
| **Knowledge Prompts**（[22]） | 将 **世界知识** 以软 Prompt 形式注入 PLM | 自监督学习于 KG 数据 → 软 Prompt 记忆 | 在多项知识密集任务上提升，验证 Prompt 可捕获结构化信息 |
| **Idiom‑aware NMT**（[13]） | 自动评估 **成语/惯用语** 的字面翻译错误 | 新建 **自动化指标** + 控制实验（有/无成语） | 单词级预训练显著降低成语翻译错误，说明上下文信息可被有效利用 |
| **BoOQA**（[18]） | 评估 **方向性蕴含**（predicate entailment） | 多语言基准，排除数据泄漏与偏置 | 证明现有 LM‑prompt 不能学会方向性推理，呼吁更健全评测 |
| **Metaphorical Paraphrase Generation**（[24]） | 生成 **隐喻式改写**（不仅动词） | 掩码‑生成框架 + 隐喻语言模型 | 人类评估显示系统生成的隐喻更具创意；用于数据增强提升隐喻句分类 F1 +3% |
| **SMiLE**（[30]） | 在链接预测中融合 **图谱模式（schema）** 作为上下文 | 多层对比学习 + schema‑guided负样本 | 在四大 KG 基准上均优于 SOTA，展示 schema 对上下文建模的价值 |

**共性**：均尝试 **让模型从“表层统计”跃迁到“结构化/语义化”理解**，无论是通过软 Prompt、专用评测指标还是 schema‑引导的对比学习。  
**趋势**：从 **“大模型 + 大数据”** 向 **“结构化知识 + 细粒度评测”** 转变，促进模型对 **隐喻、成语、方向性蕴含** 等深层语言现象的掌握。

---

### 2.6 可解释性、评价指标与生成质量

| 论文 | 任务 | 新指标 / 方法 | 主要发现 |
|------|------|---------------|----------|
| **REV**（[33]） | 评估 **自由文本推理（rationale）** 的信息量 | 基于 **conditional V‑information** 的信息论度量 | 与人工评分高度一致，能够捕获 rationale 中 **新增信息** |
| **SESCORE**（[36]） | NLG 自动评估（MT、
