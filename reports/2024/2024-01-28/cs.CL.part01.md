# 2024-01-28 · cs.CL · Part 1/1

> 论文数：17 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑01‑28 cs.CL 研究动态报告**  
（共 17 篇论文，全文中文撰写，所有专有名词、模型/数据集/方法名称保留原文）

---

## 一、热点概览

| 方向 | 主要议题 | 代表性工作 |
|------|----------|------------|
| **低资源语言的语言/语音技术** | 词块化、端到端 TTS、数据采集 | *Byte Pair Encoding Is All You Need For Automatic Bengali Speech Recognition*、*MunTTS: A Text-to‑Speech System for Mundari* |
| **语言模型中的刻板印象、性别与社会偏见** | 细粒度刻板印象量化、CoT 促进公平、跨语言对比 | *Quantifying Stereotypes in Language*、*Evaluating Gender Bias in Large Language Models via Chain‑of‑Thought Prompting*、*UnMASKed: Quantifying Gender Biases in Masked Language Models through Linguistically Informed Job Market Prompts* |
| **结构化数据（表格、文本图）上的问答/推理** | 表格扩展、LLM‑GNN 融合、效率提升 | *Augment before You Try: Knowledge‑Enhanced Table Question Answering via Table Expansion*、*Efficient Tuning and Inference for Large Language Models on Textual Graphs* |
| **对话系统与渐进学习** | 多任务辅助、层级策略、教师‑学生进阶学习 | *TA&AT: Enhancing Task‑Oriented Dialog with Turn‑Level Auxiliary Tasks and Action‑Tree Based Scheduled Sampling*、*YODA: Teacher‑Student Progressive Learning for Language Models* |
| **LLM 与外部工具/知识库的协同** | 低成本工具调用、链式推理、可解释检测 | *RE‑GAINS & EnChAnT: Intelligent Tool Manipulation Systems For Enhanced Query Responses*、*Check News in One Click: NLP‑Empowered Pro‑Kremlin Propaganda Detection* |
| **法律/医学等垂直领域应用** | 先例检索+时序建模、症状抽取、多模态诊断 | *PILOT: Legal Case Outcome Prediction with Case Law*、*Fine‑Tuned Large Language Models for Symptom Recognition from Spanish Clinical Text*、*Evaluating LLM‑Generated Multimodal Diagnosis from Medical Images and Symptom Analysis* |
| **语言隐写与安全** | 基于条件概率的动态区间分配、可控生成 | *Dynamically Allocated Interval‑Based Generative Linguistic Steganography with Roulette Wheel* |

> **总体趋势**  
> 1. **低资源语言**正从“词表设计”向“端到端系统”快速迁移，强调在数据极度匮乏情况下的模型泛化。  
> 2. **偏见与刻板印象**研究从二分类（有/无偏见）转向细粒度量化与消减（CoT、语言学提示），并已扩展至多语言、跨模型比较。  
> 3. **结构化数据**（表格、文本图）与 **大型语言模型** 的融合正从“粗糙转文字”走向“保持结构并高效微调”。  
> 4. **教学式进阶学习（Curriculum/Teacher‑Student）** 与 **多任务/层次化辅助** 成为提升 LLM 推理可靠性的主流手段。  
> 5. 在 **法律、医学、政治信息检测** 等高风险垂直领域，研究者已经开始构建从检索到时序/多模态推理的完整流水线。  

下面对每篇论文进行更细致的解读，先在同类方向中归纳共性，再分别指出亮点与创新点。

---

## 二、低资源语言的语言与语音技术

### 1.1 词块化在印欧语系低资源语言中的最佳实践  
**论文**：*Byte Pair Encoding Is All You Need For Automatic Bengali Speech Recognition*  
**核心贡献**  
- 系统性实验找出 **BPE 子词数目** 对 **Bengali**（高度屈折的语言）ASR 性能的影响。  
- 发现 **500–1000** 个 BPE 词块在 **Out‑of‑Distribution（OOD）** 语料上表现最佳；过多词块导致 **过拟合**。  
- 与 **字符级**、**Unigram** 两种常用分词方法进行对比，BPE 在 **WER** 上分别降低 **2.64%（66.44→63.80）** 与 **3.54%（46.34→42.80）**。  

**方法细节**  
- 在 **LB‑ASRTD** 评估集和 **SHRUTI** 评估集（均包含 OOD 数据）上进行实验。  
- 通过 **token‑merge 数量** 调节，验证“少即是多”的子词策略对屈折语言的适配性。  

**对行业的意义**  
- 为 **Bengali**、乃至其他屈折语言提供 **分词超参数的经验法则**，可直接迁移到低资源的 **ASR** 系统构建中。  

### 1.2 端到端低资源语音合成  
**论文**：*MunTTS: A Text‑to‑Speech System for Mundari*  
**核心贡献**  
- 首次构建 **Mundari**（Austro‑Asiatic 低资源语言）的 **端到端 TTS** 系统。  
- 完成 **数据采集‑清洗‑标注** 流程，构建了公开可用的 **Mundari 语音/文字配对数据集**（规模在本文摘要中未给出，但属于“可观”。）  
- 通过 **efficient training tricks**（如小模型、数据增强）在 **数据稀缺** 环境下仍实现可接受的客观指标（MOS、声学相似度）与 **母语者主观评价**。  

**方法亮点**  
- 采用 **end‑to‑end** 语音模型（可能是类似 **Tacotron‑2 / FastSpeech**），在保持模型轻量的同时提升自然度。  
- 重点探讨 **低资源 TTS** 的 **训练效率** 与 **评估方式**（主观 + 客观），为其他濒危语言提供实证路径。  

**行业价值**  
- 为 **语言保育** 与 **数字化** 提供技术支撑，展示了在极少数据情况下仍可部署可用的 **语音合成** 系统。  

---

## 三、语言模型中的刻板印象与性别偏见

### 3.1 刻板印象的细粒度量化  
**论文**：*Quantifying Stereotypes in Language*  
**核心贡献**  
- 建立 **标注数据集**，对句子级刻板印象进行 **量化评分**（而非二元标签）。  
- 使用 **预训练语言模型（PLM）** 学习预测该分数，展示 PLM 能捕捉细微的 **社会偏见**。  
- 对 **仇恨言论、性别歧视、情感倾向、弱势/优势群体** 四类社交议题进行系统分析，验证 **刻板印象得分** 与这些议题之间的 **关联性** 与 **差异性**。  

**创新点**  
- 首次在语言层面提出 **“fine‑grained stereotype score”** 作为研究维度，为后续 **偏见检测** 与 **纠正** 提供更丰富的信号。  

### 3.2 CoT 促进性别公平的实证  
**论文**：*Evaluating Gender Bias in Large Language Models via Chain‑of‑Thought Prompting*  
**核心贡献**  
- 构造 **计数任务**（统计列表中女性词、男性词的数量）作为 **“不可扩展”（unscalable）任务** 的实验平台。  
- 在 **Chain‑of‑Thought（CoT）** 提示下，模型必须先逐词判断性别，再做总计。  
- 实验发现：**不使用 CoT** 时，大多数 LLM 在计数上出现明显 **性别倾向**（如低估女性词数），**使用 CoT** 可显著降低此类偏差，提升公平性。  

**方法要点**  
- CoT 通过 **逐步显式推理** 强迫模型展示内部逻辑，进而抑制无意识的社会偏见。  

### 3.3 多语言 Masked LM 的性别偏见评估  
**论文**：*UnMASKed: Quantifying Gender Biases in Masked Language Models through Linguistically Informed Job Market Prompts*  
**核心贡献**  
- 对 **六种主流 MLM（BERT、RoBERTa、DistilBERT、BERT‑multilingual、XLM‑RoBERTa、DistilBERT‑multilingual）** 进行 **性别偏见** 测评。  
- 设计两套 **Job‑Market Prompt**：① 让模型填入 **主语代词**（如 he/she），② 让模型输出 **动/副词/形容词** 的概率。  
- 结果显示所有模型均呈现 **性别‑刻板对应**（如“工程师”更倾向男性代词），但 **多语言模型** 的偏向程度相对较低。  

**启示**  
- 该工作提供了 **跨语言、跨模型的系统化偏见基准**，可为未来的 **去偏** 研究提供对照。  

### 3.4 小结与趋势  
- **从二分类到量化**：新一代研究不再满足于“有/无偏见”，而是提供 **连续评分** 以捕捉细微差别。  
- **CoT 与显式推理** 成为 **偏见抑制** 的潜在手段，说明 **模型内部可解释性** 与 **公平性** 并非冲突。  
- **多语言对比** 暗示 **训练语料多样性** 与 **模型架构** 对偏见水平有影响，未来或会出现 **语言公平指标** 作为模型评估的必备项。

---

## 四、结构化数据（表格、文本图）上的问答与推理

### 4.1 表格扩展式问答框架  
**论文**：*Augment before You Try: Knowledge‑Enhanced Table Question Answering via Table Expansion*  
**核心贡献**  
- 认识到 **原始表格** 常缺少回答所需信息，提出 **“表格扩展（Table Augmentation）”** 步骤。  
- 具体做法：① **构造增补表**（从外部知识库填补缺失信息），② 基于 **两张表** 生成 **SQL 查询** 进行答案检索。  
- 在 **三大表格 QA 基准（Spider?，具体未列）** 上均取得 **显著改进**，且实现 **代码开源**。  

**技术亮点**  
- **保持结构**：不同于直接把表格与外部知识转为文本，保留 **关系型结构**，兼顾 **可解释性** 与 **检索效率**。  
- **简洁 pipeline**：只需一次 **表格生成 + SQL**，比复杂的 **跨模态检索** 更易实现。  

### 4.2 文本图的高效 LLM‑GNN 融合  
**论文**：*Efficient Tuning and Inference for Large Language Models on Textual Graphs*  
**核心贡献**  
- 提出 **ENGINE**：一种 **参数/内存高效微调** 方法，利用 **可调 side‑structure** 将 **LLM 编码器** 与 **GNN** 连接。  
- 通过 **侧结构**（side‑network）在保持 **模型容量** 的同时，显著降低 **训练复杂度**。  
- 引入 **缓存（caching）** 与 **动态提前退出（dynamic early exit）** 两个变体，分别在 **训练速度提升 12×**、**推理速度提升至 5×**（性能损失 ≤ 1.17%）。  

**实验覆盖**  
- 在 **7 个文本图数据集**（包括网页、学术文章等）上 **取得最佳性能**，且 **训练成本最低**。  

### 4.3 小结与趋势  
- **结构信息保留**：在表格 QA 中，**先补表后查询** 的思路证明“保持原始结构”对外部知识整合更有效。  
- **高效微调**：通过 **side‑structure + 缓存 / 早退**，使得 **LLM‑GNN** 在资源受限的实际部署中成为可能。  
- 未来可能出现 **统一的结构化‑语言模型框架**，既能处理 **表格、图、树等多种结构**，又兼顾 **训练/推理效率**。

---

## 五、对话系统与渐进学习

### 5.1 任务导向对话的多任务与层级采样  
**论文**：*TA&AT: Enhancing Task‑Oriented Dialog with Turn‑Level Auxiliary Tasks and Action‑Tree Based Scheduled Sampling*  
**核心贡献**  
- 在 **编码阶段** 引入 **Turn‑Level Auxiliary Tasks (TA)**：利用 **中间状态标签**（如槽位、意图）进行 **多任务学习**，提升对话理解的 **表征稳健性**。  
- 在 **解码阶段** 设计 **Action‑Tree Based Scheduled Sampling (AT)**：将 **层级政策（policy）** 表示为树，依据树的相似度 **采样负向政策**，让模型在训练时面对与推理时相似的错误分布。  
- 在 **MultiWOZ** 系列数据集上 **无需持续预训练** 即取得 **SOTA**；与 **预训练 SOTA** 方法相竞争。  

**技术亮点**  
- **层级化政策树** 让模型在 **“错误的动作”** 场景下仍能保持 **答案不变**，有效抑制 **错误累计**。  
- **Turn‑Level 辅助** 强调 **历史状态信息** 的持续利用，突破仅使用“最新回合” 的局限。  

### 5.2 受教师‑学生启发的渐进学习框架  
**论文**：*YODA: Teacher‑Student Progressive Learning for Language Models*  
**核心贡献**  
- 受 **人类学习**（从基础到概括再到更难）启发，构建 **basic‑generalized‑harder** 循环的 **教师‑学生** 交互框架。  
- **教师** 为 **学生模型** 提供 **针对性反馈** 与 **难度递增的示例**，形成 **curriculum learning** 的动态版本。  
- 在 **数学推理**（GSM8K、MATH）任务上，对 **LLaMA‑2** 进行微调后 **SFT** 性能提升 **+17.01%（GSM8K）** 与 **+9.98%（MATH）**，并发现 **加入 curriculum learning** 可进一步提升 **鲁棒性**。  

**创新点**  
- 将 **教师‑学生对话** 形式化为 **交互式数据生成**，并直接用于 **模型微调**，实现了 **人类式的渐进学习**。  

### 5.3 小结与趋势  
- **多任务/层级策略** 与 **教师‑学生进阶学习** 均展示了 **利用结构化中间信息**（状态、策略树、教学反馈）来提升对话与推理的 **稳健性**。  
- 这两类方法都在 **数据稀缺或高复杂度任务** 中表现出 **显著增益**，预示着 **“结构化学习信号+渐进难度”** 将成为下一代 LLM 训练的核心范式。

---

## 六、LLM 与外部工具/知识库的协同

###
