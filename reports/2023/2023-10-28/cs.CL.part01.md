# 2023-10-28 · cs.CL · Part 1/1

> 论文数：22 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑10‑28 cs.CL 每日研究动态报告  

**总览**  
本日共收录 22 篇最新论文，主题横跨 **信息误导检测、文档级关系抽取、多语言法律摘要、LLM 计算效率与蒸馏、跨模态医学问答、结构化生成、模型解释与自纠** 等多个热点方向。以下报告遵循“先综述共性 → 再点出单篇亮点”的结构，对每篇工作的核心贡献、技术路径、实验设置以及可能的应用前景作细致梳理，兼顾专业深度与科普易懂性。

---

## Ⅰ. 热点方向一：信息误导与媒体偏见检测  

### 1. 共同研究背景  
- **目标**：自动识别政治宣传、阴谋论、党派倾向等潜在误导信息，帮助平台或监管机构在海量新闻/社交媒体中进行筛查。  
- **技术趋势**：从 **浅层词汇/情感特征** 向 **深层语篇、事件关系、跨文档对比** 转变；同时结合 **知识图谱/图神经网络** 与 **语言模型** 提供更强的上下文理解。  

### 2. 代表性工作  

| 编号 | 论文 | 核心思路 | 创新点 | 关键数据集 / 实验 |
|------|------|----------|--------|-------------------|
| **[1]** | *Discourse Structures Guided Fine‑grained Propaganda Identification* | 将 **PDTB**（语篇关系）与 **新闻句子角色** 融入宣传检测的两层教师模型，再通过 **特征融合** 或 **知识蒸馏** 为学生模型提供指导。 | 首次系统化利用 **局部与全局篇章结构**（因果、对比、评价等）进行细粒度（句/词）宣传定位。 | 在 **Propaganda Detection Task (PDT)** 基准上显著提升 **Precision/Recall**。 |
| **[2]** | *Identifying Conspiracy Theories News based on Event Relation Graph* | 为每篇新闻构建 **事件关系图**（节点=事件，边=共指/时间/因果/子事件），通过 **软标签** 让语言模型学习图信息，或用 **异构图注意网络** 直接产生图嵌入。 | 将 **事件层次结构** 视作检测阴谋论的决定性信号，首次提出 “事件感知语言模型”。 | 在大规模阴谋论新闻数据集上提升 **Precision/Recall**，并对未见媒体源保持鲁棒。 |
| **[14]** | *Crossing the Aisle: Unveiling Partisan and Counter‑Partisan Events in News Reporting* | 人工标注 **PAC** 数据集（8 511 条党派/反党派事件），提供 **事件层面的媒体偏见** 任务基准。 | 第一次从 **事件包含/遗漏** 角度衡量媒体偏向，而非仅靠语言风格。 | 基准实验展示任务难度，促进对 **新闻事件层偏见** 的模型研发。 |
| **[19]** | *All Things Considered: Detecting Partisan Events from News Media with Cross‑Article Comparison* | 采用 **潜变量框架**，通过 **跨文档对齐**（同一新闻事件的多篇报道）寻找 **党派选择性呈现**。 | 引入 **跨文章比较** 以捕捉隐蔽的党派事件选择，解决单篇文章信息不足的问题。 | 在同源新闻对比实验中显著优于单篇基线，公开代码与数据。 |
| **[11]** | *When Reviewers Lock Horn: Finding Disagreement in Scientific Peer Reviews* | 构造 **ContraSciView**（8.5 k 篇论文的 28 k 对评审），任务是自动检测评审之间的 **矛盾陈述**。 | 将 “评审分歧检测” 定义为 **对比句子对** 分类，首次提供大规模评审矛盾标注。 | 基线模型已能捕捉约 60% 矛盾，数据集向社区开放。 |

#### 3. 综合趋势  
- **从句子/词向事件/篇章层次迁移**：Propaganda、Conspiracy 与 Partisan Event 检测均展示了把 **因果、时间、对比、共指等结构** 融入模型的有效性。  
- **跨文档视角**（[19]）打开了检测媒体偏见的新维度，提示未来工作可利用 **多源新闻对齐**、**跨平台图谱** 来提升鲁棒性。  
- **数据标注投入**仍是瓶颈：两个大型事件标注数据集（PAC、ContraSciView）将成为后续研究的重要基准。  

---

## Ⅱ. 热点方向二：文档级结构化信息抽取  

| 编号 | 论文 | 任务 | 方法亮点 | 数据集 / 结果 |
|------|------|------|----------|----------------|
| **[5]** | *Anaphor Assisted Document‑Level Relation Extraction* | DocRE（跨句实体关系抽取） | 引入 **Anaphor‑Assisted (AA)** 框架，显式建模指代词，改进实体跨句交互方式（不再仅靠句子/文档超节点）。 | 在 **DocRED** 等公开数据上刷新 SOTA。 |
| **[9]** | *ASTormer: An AST Structure‑aware Transformer Decoder for Text‑to‑SQL* | Text‑to‑SQL 结构化代码生成 | 用 **Transformer Decoder** 替代 RNN，加入 **AST 节点类型 & 位置的绝对/相对嵌入**，兼容多种遍历顺序。 | 在 5 大 Text‑to‑SQL 基准上均领先传统 RNN‑based 解码器，推理速度提升约 30%。 |
| **[13]** | *TLM: Token‑Level Masking for Transformers* | Transformer 正则化 | 设计 **Token‑Level Masking (TLM)**，在自注意力连接上对 **token‑token** 进行随机遮蔽，迫使模型利用部分邻居信息。 | GLUE、ChineseGLUE、Rotowire 等 18 套实验均优于 **DropHead**，在 Rotowire 上创下 18.93 BLEU。 |
| **[12]** | *Probing LLMs for Joint Encoding of Linguistic Categories* | 语言模型内部表征分析 | 建立 **joint‑encoding 测试框架**，检验 POS 与依存关系等层次是否共享表示；跨语言实验显示多语言 LLM 同样存在此现象。 | 为解释 LLM 结构提供工具，启发未来 **多任务共享表示** 设计。 |
| **[18]** | *Open Visual Knowledge Extraction via Relation‑Oriented Multimodality Model Prompting* | 开放式视觉知识抽取 | 两阶段：① **开放关系区域检测**；② 用 **大规模多模态模型**（如 Flamingo/BLIP）通过**prompt** 生成 **自由格式** 知识。 | 在知识质量评测（准确性、独特性）上超出传统 **<verb‑obj>** 抽取，并提升下游视觉推理任务。 |

#### 综合评述  
- **结构感知**成为提升**生成/抽取质量**的核心手段：ASTormer 将 **抽象语法树** 融入 Transformer，TLM 通过 **token 级遮蔽** 强化局部依赖，AA 框架在 DocRE 中显式利用 **指代**。  
- **跨模态与跨语言**的探讨（OpenVik、Probing）显示 **统一的表示学习** 能支撑不同任务的知识共享，未来可能出现 **统一多模态抽取框架**。  

---

## Ⅲ. 热点方向三：多语言/跨语言法律与医学应用  

| 编号 | 论文 | 应用场景 | 关键技术 |
|------|------|----------|----------|
| **[4]** | *MILDSum: A Novel Benchmark Dataset for Multilingual Summarization of Indian Legal Case Judgments* | 将英文司法判决 **摘要** 生成至 **印地语**（跨语言法律摘要） | 构建 3 122 条三语（英文、印地语、英文摘要）数据集，提供多模型（seq2seq、mBART、Longformer）基准。 |
| **[8]** | *EHRXQA: A Multi‑Modal Question Answering Dataset for Electronic Health Records with Chest X‑ray Images* | 同时利用结构化 **EHR 表格** 与 **胸片** 进行问答 | 合并 **MIMIC‑CXR‑VQA** 与 **EHRSQL (MIMIC‑IV)**，提出 **NeuralSQL + 外部 VQA API** 的跨模态推理模型。 |
| **[21]** | *LLMs‑Healthcare: Current Applications and Challenges of Large Language Models in various Medical Specialties* | 综述 LLM 在 **癌症、皮肤科、牙科、神经退行性疾病、精神健康** 等领域的诊疗支持 | 系统梳理现有应用、数据来源、技术难点（安全、隐私、可解释性），并提出未来研究方向。 |
| **[20]** | *Translating away Translationese without Parallel Data* | 将 **翻译语体** 迁移为原始语言自然体（消除 translationese） | **自监督** 结合 **无监督** 损失（语言模型 loss + 语义相似度 loss），无需并行校验集；在二分类准确率上降至随机水平。 |
| **[22]** | *Emotion‑Oriented Behavior Model Using Deep Learning* | 为社交机器人的 **情感驱动行为**（表情、姿势）提供预测 | 使用 **CNN‑LSTM**, **BERT** 对 Twitter 文本进行情感分类（92%/55% 准确率），再通过 **BML** 渲染情感对应的面部/手势。 |

#### 趋势解析  
- **跨语言法律摘要**（MILDSum）填补了 **印度司法** 领域的资源空白，为提升司法公开度提供技术支撑。  
- **多模态医学 QA**（EHRXQA）首次将结构化表格与放射图像统一到同一问答任务，推动 **临床决策支持** 向更真实的 **多源信息** 融合迈进。  
- **翻译语体迁移**（[20]）展示了 **自监督 + 无监督混合** 的新范式，可能对跨语言预训练模型的 **域适应** 产生深远影响。  

---

## Ⅳ. 热点方向四：大模型计算效率、蒸馏与自纠  

| 编号 | 论文 | 目标 | 方法要点 | 关键实验 |
|------|------|------|----------|-----------|
| **[3]** | *Accelerating LLaMA Inference by Enabling Intermediate Layer Decoding via Instruction Tuning with LITE* | 在不牺牲生成质量的前提下 **加速 LLM 推理** | **LITE**：在中间层加入显式指令‐loss，使其具备“提前生成”能力；采用 **动态置信度 early‑exit** 在 token 级别提前停止。 | LLaMA‑2‑7B/13B 在 4 种指令集上实现 **37.9% / 46.4%** 计算节省，生成质量几乎不受影响。 |
| **[7]** | *Personalised Distillation: Empowering Open‑Sourced LLMs with Adaptive Learning for Code Generation* | 用更少数据提升开源 LLM 的 **代码生成** 能力 | **个人化蒸馏**：学生先自行解题，老师仅在错误样本上提供 **定向细化**（adaptive refinement），实现 **少样本** 高效学习。 | 仅 2.5‑3 k 条个性化数据，CodeGen‑mono‑16B 提升 7%（Pass@1=36.4%），StarCoder 提升 12.2%（Pass@1=45.8%）。 |
| **[10]** | *N‑Critics: Self‑Refinement of Large Language Models with Ensemble of Critics* | 减少 **毒性、事实幻觉**，提升模型可信度 | 采用 **批评者集合**（多模型或多视角）对生成进行 **自我反馈**，并在 **自回归** 过程中进行 **再抽样/修正**。 | 在多个基准上显著降低毒性分数、提升事实准确率，方法对模型结构无依赖。 |
| **[17]** | *Sequence‑Level Certainty Reduces Hallucination In Knowledge‑Grounded Dialogue Generation* | 控制 **对话生成的幻觉** | 定义 **序列级确定性**（概率确定性 & 语义确定性），在解码阶段 **抽样多个候选 → 基于确定性排序 → 选出最稳**。 | 在 3 大 KGDG 数据集上，CRR（P‑CRR / S‑CRR）均显著降低幻觉比例，兼容多种解码器。 |
| **[6]** | *Dense Retrieval as Indirect Supervision for Large‑space Decision Making* | 解决 **大标签空间**（上万甚至十万标签）的 **NLU 决策** 难题 | 把任务转为 **Dense Decision Retrieval (DDR)**：双编码器从 **决策词典** 中检索最匹配的标签向量，而非直接软最大化。 | 在极端多标签分类、超细实体类型、few‑shot 意图分类上分别提升 **P@1 +27.5%**, **F1 +1.17%**, **Accuracy +1.26%**。 |

#### 综合洞察  
- **中间层提前生成**（LITE）与 **双编码检索**（DDR）展示了 **层次化计算分配** 的新思路：不必等到最顶层即可得到可靠输出，显著削减推理成本。  
- **自适应蒸馏** 与 **自纠机制**（Personalised Distillation、N‑Critics、CRR）把 **教师/批评者** 角色转为 **动态、样本级别** 的交互，提升了 **少样本学习** 与 **生成可靠性**。  
- 这些方法共同指向 **“让大模型更快、更省、更可信”** 的研发趋势，为 LLM 向实际产品化迈进提供关键技术。  

---

## Ⅴ. 热点方向五：跨语言词汇对齐与语言模型可解释性  

| 编号 | 论文 | 任务 | 方法 | 结果 |
|------|------|------|------|------|
| **[15]** | *ProMap: Effective Bilingual Lexicon Induction via Language Model Prompting* | Bilingual Lexicon Induction（词典对齐） | 利用 **多语言/多方言 LM** 的 **prompt**，对 **seed dictionary** 进行 **padded prompting**，再与传统静态嵌入方法 **重排序**。 | 在丰富资源与稀缺资源语言上均创下 **SOTA**，且 **<10 条** 示例即可实现高质量对齐。 |
| **[12]** | *Probing LLMs for Joint Encoding of Linguistic Categories* | LLM 表征分析 | 构造 **joint‑encoding 测试**，验证 POS 与其依存关系在同层共享表示；跨语言实验表明多语言模型同样拥有此特征。 | 提供 **可复现的 probing 框架**，有助于后续 **多任务/多语言共享表示** 研究。 |
| **[16]** | *Are NLP Models Good at Tracing Thoughts: An Overview of Narrative Understanding* | 叙事理解综述 | 系统梳理 **叙事理解** 的任务划分、数据集、评价指标，提出 **模块化 LLM** 可能的升级路径。 | 为后续 **“情节/意图追踪”** 模型提供指路图。 |

#### 趋势概括  
- **Prompt‑based** 方法正从 **任务微调** 演变为 **直接调动 LM 知识**（ProMap），尤其在 **低资源语言** 场景表现突出。  
- 对 **语言内部结构** 的 **joint probing
