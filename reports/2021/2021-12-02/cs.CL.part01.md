# 2021-12-02 · cs.CL · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑12‑02 计算语言学（cs.CL）每日研究动态报告  

## 一、整体概览  

当天共收录 **19 篇** 预印稿，研究热点可概括为以下几类：

| 主题 | 涉及论文 (编号) | 关键技术关键词 |
|------|----------------|----------------|
| 1️⃣ 语义解析与关系抽取 | 1、4、3 | 神经语义解析、弱监督、Multi‑Teacher Distillation、知识增强 PLM |
| 2️⃣ 可控/少样本生成 | 2、11、12、14、8 | 关键词引导、Self‑training、Keyphrase Dropout、Fusion‑in‑Decoder、抽象摘要 |
| 3️⃣ 对比学习在生成与情感任务中的应用 | 5、6、10 | 对比学习、事实一致性、跨模态融合、ScaleVLAD |
| 4️⃣ 评测方法与基准重构 | 9、13 | 几何/调和均值重新排名、InfoLM 自动评价 |
| 5️⃣ 结构化代码与多模态信息利用 | 7、10 | AST 编码、局部特征聚合 (VLAD)、多尺度融合 |
| 6️⃣ 专业领域垂直模型 | 16、19、15、18 | 多任务与弱监督、法律检索、情感一致性评估、对话分析的迁移学习 |
| 7️⃣ 社会文化分析示例 | 17 | NLP 用于影视剧文本情感与话题变化分析 |

下面将按主题展开，先概括共性，再逐篇详细说明每篇工作的核心贡献、方法细节、实验设置与应用场景，并对值得关注的趋势作出解读。

---

## 二、主题一：语义解析与关系抽取  

### 1）共性趋势  

- **弱监督/弱标注**：通过 **动态规划 on denotations (DPD)**、**多模型软标签** 等方式，降低对高质量标注的依赖。  
- **知识注入**：将外部结构化知识（KG triples）直接融合进 PLM，提升对长尾实体的理解。  
- **一致性保障**：既关注 **预测一致性**（交集），也利用 **预测分歧**（差集）来提供额外学习信号，提升模型鲁棒性。

### 2）代表性工作  

| 编号 | 题目 | 方法核心 | 实验与结果 |
|------|------|----------|-----------|
| **[1] SMARTER** | *Context‑Dependent Semantic Parsing for Temporal Relation Extraction* | - 将时间关系抽取视为 **神经语义解析**，构建基于 **typed lambda calculus** 的可执行逻辑形式。<br>- 训练阶段使用 **DPD** 对逻辑形式进行弱监督；推断阶段直接执行逻辑形式得到 **Temporal Relation Graph**。 | 在标准时间标注数据集上，SMARTER 能捕获 **TimeML** 中缺失的交叉（intersection）概念，并显著提升关系一致性（无冲突预测）。 |
| **[4] Multi‑Teacher Distillation (MTD)** | *From Consensus to Disagreement: Multi‑Teacher Distillation for Semi‑Supervised Relation Extraction* | - 将 **多模型** 视作教师；利用 **交集** 生成硬标签，利用 **差集** 生成 **软标签**（类分布）传递给学生模型。<br>- 框架可直接嵌入任何已有的 **SSRE** 方法。 | 在两个公开数据集（如 **SemEval‑2010 Task‑8** 等）上，MTD 在保持极低计算开销的前提下，使基线 SSRE 方法的 F1 提升 **3‑5%**。 |
| **[3] DKPLM** | *Decomposable Knowledge‑enhanced Pre‑trained Language Model for Natural Language Understanding* | - 在 **预训练 / 微调 / 推理** 三阶段**分解**知识注入，从而避免每次调用外部 KG 编码器。<br>- 只对 **长尾实体** 注入 **pseudo token**（由相关三元组组成），并在预训练阶段加入 **Relational Knowledge Decoding** 任务，实现对三元组的重构学习。 | 在 **zero‑shot 知识探测** 与多项 **知识感知 NLU** 任务上，DKPLM 超越同类 KEPLM **≥4%** 的准确率，并在推理时实现 **1.8‑2.2×** 的速度提升。 |

### 3）趋势解读  

- **“从一致到分歧”** 的学习范式开始受到关注，尤其在标注稀缺的关系抽取场景。  
- **知识分解** 让知识增强模型在 **推理时** 不再受制于大量 KG 检索，具备更高的工业落地潜力。  
- **神经语义解析** 与 **可执行逻辑形式** 的结合，为时间、因果等高层次语义关系的解释提供了更可解释的路径。

---

## 三、主题二：可控/少样本生成  

### 1）共性趋势  

- **可控性** 通过 **关键词提供**、**意图控制** 或 **自监督筛选** 实现，使生成文本更贴合特定教育、学术或业务需求。  
- **少样本学习** 采用 **自训练**、**数据增强**（如 **KPDrop**）来弥补标注不足，提升 **absent keyphrase** 或 **逻辑形式** 的生成质量。  
- **跨模型对比**（如 **PTT5** vs **Longformer**）验证在特定语言（巴西葡萄牙语）和长文场景下的效果差异。

### 2）代表性工作  

| 编号 | 题目 | 方法亮点 | 实验评估 |
|------|------|----------|----------|
| **[2] 教育问答生成** | *Improving Controllability of Educational Question Generation by Keyword Provision* | - 提出 **关键词引导** 的 QG 设定，允许用户指定关键概念；<br>- 在原有最强模型上提升 **BLEU‑4** 从 **11.96 → 20.19**。 | 在教育阅读材料上进行人工评估，关键词引导模型在 **难度分布** 与 **多样性** 上均显著优于基线。 |
| **[11] LOGEN** | *Few‑shot Logical Knowledge‑Conditioned Text Generation with Self‑training* | - 只需 **20–100 条** 逻辑形式种子，利用 **自训练** 生成伪逻辑形式；<br>- 通过 **内容‑结构一致性** 过滤提升生成质量。 | 在 **Logic2Text** 系列少样本基准上，LOGEN 的 **BLEU / ROUGE** 超过原有少样本方法 **≈8%**。 |
| **[12] KPDrop** | *Improving Absent Keyphrase Generation* | - 训练时 **随机删除** 文本中的显式关键词，使其转变为 “缺失” 关键短语，从而教模型生成 **absent** 关键短语。<br>- 与现有 **Seq2Seq** 基线统一集成，模型结构保持不变。 | 在 **KP20k** 与 **KPTimes** 数据集上，Absent‑Recall 提升 **3‑5%**，且在 **半监督** 场景仍保持优势。 |
| **[14] PLSUM** | *Generating PT‑BR Wikipedia by Summarizing Multiple Websites* | - 两阶段框架：**抽取** → **抽象**；抽象阶段比较 **PTT5** 与 **Longformer** 两种最新 Transformer。<br>- 为巴西葡萄牙语维基构建了 **数千条** 多源摘要数据。 | 在 **Rouge‑L**、**BLEU** 和人工可读性评估中，Longformer 在处理 **长篇多网页** 输入时表现更稳健，但 PTT5 在摘要流畅度上略胜一筹。 |
| **[8] CiteMI** | *Towards Generating Citation Sentences for Multiple References with Intent Control* | - 引入 **Fusion‑in‑Decoder** 结构，能够同时编码 **多篇长文**（被引用文献）和 **引用上下文**；<br>- 将 **Citation Intent**（如 *背景、对比、结果*）作为输入控制信号。 | 在新建的 **CiteMI** 数据集上，加入意图信息后 **BLEU** 与 **Intent Accuracy** 均提升 **≈10%**，实现了对 **多引用** 场景的首次系统化建模。 |

### 3）趋势解读  

- **生成可控性** 正从 “生成‑后修正” 向 **输入层面的约束**（关键词、意图）迁移，这对教育、科研写作等高可信度场景尤为重要。  
- **少样本 + 自训练** 组合展现出在 **结构化数据到文本** 的转换任务中强大的适应性，降低了对大规模标注数据的依赖。  
- 针对 **多源长文**（如维基、引用）生成的工作展示了 **跨文档聚合** 技术的初步突破，预示未来会有更多围绕 **文献综述**、**知识图谱生成** 的研究。

---

## 四、主题三：对比学习在生成与情感任务中的应用  

### 1）共性趋势  

- **对比学习** 不再局限于视觉领域，已被系统化用于 **文本情感表示**、**摘要事实一致性** 与 **多模态情感融合**。  
- 通过 **正负样本构造**（如原文‑噪声、事实‑非事实），模型在 **编码器** 或 **解码器** 上学习 **“事实感知”** 或 **“情感细粒度”** 表征。  
- 这些方法往往 **不改变模型架构**，只通过 **额外的对比损失** 实现性能提升，具备很好的可迁移性。

### 2）代表性工作  

| 编号 | 题目 | 对比学习设计 | 实验亮点 |
|------|------|--------------|----------|
| **[5] Emotions are Subtle** | *Learning Sentiment Based Text Representations Using Contrastive Learning* | - 在 **BERT** 基础上加入 **对比学习** 头部，正样本为相同情感标签的句子，负样本为不同情感句子。<br>- 通过 **类平衡上采样** 进一步缓解数据倾斜。 | 在 **DynaSent** 上，Fine‑tuned 对比模型的 **Accuracy** 提升 **≈2.3%**；跨域（如 SST‑2 → Amazon）迁移效果同样优于仅微调 BERT。 |
| **[6] CO2Sum** | *Contrastive Learning for Factual‑Consistent Abstractive Summarization* | - **Encoder‑侧**：对比原文与 **事实扰动版**（删除/替换关键实体）以强化输入的事实感知。<br>- **Decoder‑侧**：对比 **正确输出** 与 **事实错误的伪摘要**，促进模型生成 **事实一致** 的文本。<br>- 两者可同时使用，互为补充。 | 在 **XSum** 与 **CNN/DailyMail** 基准上，使用 **BART-large** 为 backbone 时，**FactCC** 评分提升 **≈12%**，且 **ROUGE** 基本不降。 |
| **[10] ScaleVLAD** | *Improving Multimodal Sentiment Analysis via Multi‑Scale Fusion of Locally Descriptors* | - 采用 **VLAD（Vectors of Locally Aggregated Descriptors）** 对 **文本、视频、音频** 的 **多尺度特征** 进行聚合。<br>- 引入 **自监督 Shifted Clustering Loss**，保持不同样本的融合特征分散。 | 在 **IEMOCAP、MOSI、MOSEI** 三大情感基准上，F1 提升 **3‑5%**，尤其在 **跨模态对齐度** 较低的长视频段落上表现显著。 |

### 3）趋势解读  

- 对比学习已成为 **提升模型“事实感知” 与 “情感细粒度”** 的标准工具，未来可能进一步结合 **知识图谱对比**（事实‑知识对比）和 **跨语言对比**（多语言情感对齐）。  
- **Encoder‑Decoder 双侧对比** 的思路在 **摘要** 与 **机器翻译** 等生成任务中具备推广价值，可在不增加解码器参数的前提下显著提升模型可信度。  

---

## 五、主题四：评测方法与基准重构  

### 1）共性趋势  

- 对 **Benchmark 计分方式** 的批判性审视日益增多，尤其关注 **平均方式的偏差** 和 **人与模型的可比性**。  
- 研发 **基于预训练语言模型的评价指标**（InfoLM），摆脱传统 **BLEU/ROUGE** 对字面匹配的依赖，实现 **语义层面的相似度度量**。  

### 2）代表性工作  

| 编号 | 题目 | 创新点 | 实验结果 |
|------|------|--------|----------|
| **[9] How not to Lie with a Benchmark** | *Rearranging NLP Leaderboards* | - 对 **GLUE / SuperGLUE / XGLUE / XTREME** 的整体排名方式进行数学审视，分别使用 **几何均值** 与 **调和均值** 替代传统 **算术均均值**。<br>- 通过重新排序展示部分模型在 **高难度任务** 上被 **平均值** 过度掩盖的真实表现。 | 重新排序后，**人类水平** 在 **SuperGLUE** 仍未达标；部分模型（如 **T5‑large**）在 **几何均值** 下相对提升 **≈4%** 的排名。 |
| **[13] InfoLM** | *A New Metric to Evaluate Summarization & Data2Text Generation* | - 将 **未训练的预训练 Masked LM**（如 **RoBERTa**）的 **遮蔽概率** 视为信息量，构建 **InfoLM** 系列度量（InfoLM‑Precision、InfoLM‑Recall、InfoLM‑F1）。<br>- 通过 **信息论** 的 **KL 散度** 与 **交叉熵** 组合，使度量对 **同义替换** 更鲁棒。 | 在 **SummEval** 与 **WebNLG** 两大评测集上，InfoLM 与 **人类直接评估** 的 **Spearman** 相关系数提升 **10‑12** 分，显著超过 **BLEU/ROUGE**。 |

### 3）趋势解读  

- 计分方式的 **数学合理性** 直接影响研究导向，未来对 **多任务、多语言** 基准或将采用更细粒度的 **加权几何/调和均值**。  
- **InfoLM** 的出现预示评测指标正
