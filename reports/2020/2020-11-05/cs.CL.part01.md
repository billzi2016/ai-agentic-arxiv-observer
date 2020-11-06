# 2020-11-05 · cs.CL · Part 1/1

> 论文数：26 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑11‑05 cs.CL（计算语言学）研究动态报告**  
*共 26 篇论文（第 1/1 部分）*  

---

## 一、热点方向概览  

| 方向 | 代表性论文 | 关注要点 |
|------|-----------|----------|
| **生成内容可信度与错误检测** | [1] Detecting Hallucinated Content…、[4] Investigating Societal Biases in a Poetry Composition System、[22] Machine Generation and Detection of Arabic Manipulated and Fake News | ① Token‑层面的**幻觉（hallucination）**检测；② 创意生成（诗歌、贴图）中的**社会偏见**评估与缓解；③ 面向阿拉伯语的**伪造新闻生成与检测**，提供大规模标注数据。 |
| **时间/事件知识的建模** | [2] Improving Event Duration Prediction via Time‑aware Pre‑training | 将**外部时间知识**通过阅读新闻句子进行预训练，显著提升事件时长预测的准确性。 |
| **多模态/跨模态表示学习** | [3] Adversarial Context‑Aware Network Embeddings…、[8] NUAA‑QMUL at SemEval‑2020 Task 8、[10] Imagining Grounded Conceptual Representations…、[26] Learning to Respond with Your Favorite Stickers | ① 利用**对抗机制**融合文本与结构信息，可对未见节点生成嵌入；② 结合 **BERT**（文本）+ **DenseNet**（图像）进行 meme 情感判别；③ **想象（Imagination）模块**在视觉问答游戏中实现零‑shot 表征；④ 通过 **Key‑Value Memory** 融合用户贴纸偏好与多轮对话信息。 |
| **跨语言/多语言实体链接与问答** | [6] Entity Linking in 100 Languages、[20] EXAMS: A Multi‑Subject High School Examinations Dataset…、[7] Improving Commonsense Question Answering… | ① **双编码器**实现 100+ 语言、2000 万实体的统一链接；② 构建 **EXAMS** 跨语种、跨学科的考试问答基准；③ 多知识源（ConceptNet、Wikipedia、Cambridge Dictionary）迭代检索提升常识 QA。 |
| **知识驱动的推理与解释** | [13] CODER: Knowledge‑infused cross‑lingual medical term embedding、[21] HoVer: A Dataset for Many‑Hop Fact Extraction…、[23] Explain by Evidence… | ① 在 **UMLS** 知识图上做对比学习，用于医学术语标准化；② **HoVer** 提供 4‑hop 证据检索与事实验证的挑战；③ 基于记忆的可解释网络显式追溯错误来源。 |
| **低资源/数据增强** | [9] Data Augmentation and Terminology Integration for Domain‑Specific Sinhala‑English‑Tamil SMT、[1] Hallucination detection fine‑tuned on synthetic data、[5] Context‑Aware Answer Extraction… | ① 通过形态学 **case‑marker** 扩展词表，提升斯里兰卡语/泰米尔语 SMT；② 利用 **自动插入幻觉** 的合成数据训练检测模型；③ 在 QA 中加入 **上下文预测** 辅助任务，缓解答案出现多次导致的歧义。 |
| **对话/人机交互的情感与亲密度** | [16] Quantifying Intimacy in Language、[4] Societal Biases in Poetry、[26] Sticker Response Selector | 建立 **亲密度预测模型**（Pearson r = 0.87），并在大规模语料（80.5 M）上验证性别、社交距离等社会心理规律；在对话系统中引入 **用户偏好记忆** 与多模态融合，实现贴纸推荐。 |
| **语篇/篇章层面的结构信息** | [15] MEGA‑RST Discourse Treebanks…、[17] From Sentiment Annotations to Sentiment Prediction through Discourse Augmentation | 通过 **远程监督**（sentiment‑标注）大规模构建 RST 语篇树库 **MEGA‑DT**；利用该树库的 **TreeLSTM‑hierarchical attention** 改进长文情感分类。 |
| **端到端语音识别（ASR）** | [19] Alignment Restricted Streaming RNN‑T、[24] Improving RNN‑Transducer Based ASR with Auxiliary Tasks | 引入 **对齐约束** 重新定义 RNN‑T 损失，显著降低 token emission latency 并提升 WER；通过 **辅助任务**（同任务或上下文依赖音素状态）进一步压缩错误率。 |
| **元嵌入与词向量融合** | [12] Learning Efficient Task‑Specific Meta‑Embeddings with Word Prisms | 利用 **正交线性变换** 对多源词向量进行任务感知融合，推理成本低且在 6 项下游任务上均实现改进。 |

---

## 二、代表性工作深度解析  

### 1. 生成内容可信度与错误检测  

- **[1] Detecting Hallucinated Content in Conditional Neural Sequence Generation**  
  - **任务**：对机器翻译（MT）与抽取式摘要的生成序列进行**逐 token 幻觉检测**（即是否在输入中出现）。  
  - **方法**：利用 **预训练语言模型（如 BART、RoBERTa）** 在**合成数据**上微调——合成数据通过自动在目标序列中插入幻觉得到。  
  - **创新**：提出 **token‑level 标注集**，并在此基础上设计 **细粒度损失**，在低资源 MT 中显著提升 BLEU；同样可用于 **word‑level 质量估计**（supervised / unsupervised）。  
  - **实验**：在多项公开 MT 与摘要基准上均超过强基线；代码与数据已开源。  

- **[4] Investigating Societal Biases in a Poetry Composition System**  
  - **任务**：评估并 **缓解诗歌创作系统** 中的社会偏见。  
  - **方法**：通过 **情感风格迁移（sentiment style transfer）** 进行数据增强，期望在检索下一句时降低偏见倾向。  
  - **结论**：实验显示该增强手段对 **偏见缓解** 有潜在效果，为创意语言任务的公平性研究提供了新方向。  

- **[22] Machine Generation and Detection of Arabic Manipulated and Fake News**  
  - **任务**：自动生成 **阿拉伯语** 伪造新闻，并构建检测模型。  
  - **关键技术**：仅依赖 **真实新闻语料 + POS 标注器**，通过规则变换生成“被操纵”文本；发布 **AraNews**（大规模 POS‑标注新闻数据集）。  
  - **结果**：在人为标注实验中展示机器操纵对文本可信度的负面影响；检测模型在 **macro‑F1 = 70.06** 上刷新阿拉伯语假新闻检测记录。  

> **趋势洞察**：从整体来看，**细粒度错误标注（token‑level）**、**数据增强** 与 **跨语言数据资源建设** 正在成为提升生成系统可靠性的核心手段。

### 2. 时间/事件知识的建模  

- **[2] Improving Event Duration Prediction via Time‑aware Pre‑training**  
  - **任务**：预测事件持续时间（**区间/数值** 两种形式）。  
  - **方法**：使用大量 **含时间信息的新闻句子** 进行 **时间感知预训练**，分别训练 **R‑pred**（预测区间/单位）和 **E‑pred**（预测具体数值）。  
  - **表现**：**E‑pred** 在所有基准上显著超越先前工作，且在 **无监督设置** 仍优于基线。  

### 3. 多模态/跨模态表示学习  

- **[3] Adversarial Context Aware Network Embeddings for Textual Networks**  
  - **任务**：在 **文本网络**（如学术引文、社交网络）中学习节点表示，且做到 **未见节点** 的嵌入。  
  - **创新**：  
    1. **对抗框架**：文本嵌入判别器 vs. 结构嵌入生成器。  
    2. **互注意 + 拓扑注意** 的文本嵌入网络。  
    3. 对 **未见节点** 通过文本判别器提供监督。  
  - **实验**：在链路预测与节点分类上分别提升 **7% / 12%**（对未见节点）和 **2%**。  

- **[8] NUAA‑QMUL at SemEval‑2020 Task 8: Utilizing BERT and DenseNet for Internet Meme Emotion Analysis**  
  - **任务**：对 **Internet meme** 进行情感（正面、负面、讽刺等）分类。  
  - **方法**：文本使用 **BERT**，图像使用 **DenseNet**，两者 **拼接** 形成多模态特征。  
  - **发现**：在该任务中 **DenseNet** 超越 **ResNet**；但加入文本特征并不一定带来提升，提示 **图像特征在 meme 情感判断中更具决定性**。  

- **[10] Imagining Grounded Conceptual Representations from Perceptual Information in Situated Guessing Games**  
  - **任务**：在 **GuessWhat?!** 视觉猜词游戏中，学习 **无需类别标签** 的跨模态概念表征。  
  - **核心**：提出 **Imagination 模块**（基于 **正则化自编码器**），在训练时利用上下文与属性生成 **类别感知 latent 向量**。  
  - **成果**：在 **CompGuessWhat?! 零‑shot** 场景提升 **8.26%** 的游戏准确率；对 **Oracle** 与 **Guesser** 的整体准确率分别提升 **2.08%** 与 **12.86%**。  

- **[26] Learning to Respond with Your Favorite Stickers: A Framework of Unifying Multi‑Modality and User Preference in Multi‑Turn Dialog**  
  - **任务**：在多轮对话中推荐最合适的 **sticker**（贴纸）。  
  - **模型**：**PESRS**（Preference‑Enhanced Sticker Response Selector）  
    1. **卷积网络** 编码贴纸图像；  
    2. **自注意力** 编码对话历史；  
    3. **深度交互网络** 进行贴纸‑对话匹配；  
    4. **Key‑Value Memory** 捕捉用户最近的贴纸使用偏好；  
    5. **融合网络** 结合短期/长期偏好与匹配得分。  
  - **结果**：在真实大规模对话数据上各指标均创 **SOTA**，验证了用户偏好记忆的重要性。  

### 4. 跨语言/多语言实体链接与问答  

- **[6] Entity Linking in 100 Languages**  
  - **新设定**：把 **语言特定的实体提及** 统一映射到 **语言无关的 Knowledge Base**（如 Wikidata）。  
  - **模型**：基于 **dual encoder**，加入 **改进特征表示、负样本挖掘、实体配对辅助任务**。  
  - **规模**：覆盖 **100+ 语言、2000 万实体**，在公开跨语言 EL 任务上刷新 **SOTA**。  
  - **数据**：公开 **Mewsli‑9** 大规模多语言评测集，提供 **频率分析** 以帮助后续零‑/少样本评估。  

- **[20] EXAMS: A Multi‑Subject High School Examinations Dataset for Cross‑Lingual and Multilingual Question Answering**  
  - **内容**：收集 **24,000+** 高中考试题，涉及 **16 种语言、8 大语言族、24 门学科**。  
  - **目标**：提供 **细粒度跨语言‑跨学科 QA** 基准，检验模型的 **多语言知识迁移与推理** 能力。  
  - **实验**：主流多语言预训练模型（XLM‑R、mT5 等）均在部分语言/学科上表现不佳，显示出 **跨学科推理** 的新挑战。  

- **[7] Improving Commonsense Question Answering by Graph‑based Iterative Retrieval over Multiple Knowledge Sources**  
  - **任务**：在 **CommonsenseQA** 上提升常识问答。  
  - **方法**：  
    1. **图结构迭代检索**：从 ConceptNet、Wikipedia、Cambridge Dictionary 多源知识库中抽取相关概念/实体；  
    2. **预训练语言模型** 编码问题、检索到的知识与选项；  
    3. **Answer‑choice‑aware attention** 融合所有表征。  
  - **结果**：在 CommonsenseQA 获得 **SOTA**（显著超越已有方法），并通过消融实验验证检索模块与注意力模块的贡献。  

### 5. 知识驱动的推理与解释  

- **[13] CODER: Knowledge‑infused cross‑lingual medical term embedding for term normalization**  
  - **任务**：医学术语标准化（跨语言）。  
  - **技术**：在 **UMLS** 知识图上进行 **对比学习**（利用实体本身及其关系三元组），注入医学专业知识。  
  - **评测**：在 **零样本标准化、语义相似度、关系分类** 三项基准上均超过现有生物医学词向量、概念嵌入及上下文化模型。  

- **[21] HoVer: A Dataset for Many‑Hop Fact Extraction And Claim Verification**  
  - **贡献**：提供 **HoVer** 数据集，要求模型从 **最多四篇 Wikipedia 文章** 中抽取多跳证据并判断 claim “Supported” 与 “Not‑Supported”。  
  - **难点**：涵盖 **多句式、多跳、核心指代** 等复杂语言现象。  
  - **基线**：最新语义匹配模型随跳数增加性能急剧下降，突显 **多跳推理** 的研究空白。  

- **[23] Explain by Evidence: An Explainable Memory‑based Neural Network for Question Answering**  
  - **思
