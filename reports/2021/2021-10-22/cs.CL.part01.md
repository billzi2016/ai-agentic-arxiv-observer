# 2021-10-22 · cs.CL · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑10‑22 cs.CL 研究动态报告  
**时间**：2021‑10‑22 **类别**：计算语言学（cs.CL） **篇数**：9 篇  

---

## 一、热点主题概览

| 热点方向 | 涉及论文 | 关键技术关键词 |
|---|---|---|
| 对话/生成模型的曝光偏差与输出特异性 | 1 《Adaptive Bridge between Training and Inference for Dialogue》、5 《Lightweight Decoding Strategies for Increasing Specificity》 | adaptive switching、word‑level cosine similarity、frequency / PMI‑based解码 |
| 反事实（counterfactual）技术用于模型解释与调试 | 2 《Text Counterfactuals via Latent Optimization and Shapley‑Guided Search》、6 《Double Trouble: How to not explain a text classifier's decisions using counterfactuals synthesized by masked language models?》 | latent space optimization、Shapley values、Input‑Marginalization、Leave‑One‑Out、LIME |
| 多模态/跨媒体生成（图像→文本、列表式答案） | 3 《SciCap: Generating Captions for Scientific Figures》、4 《ListReader: Extracting List‑form Answers for Opinion Questions》 | end‑to‑end neural captioning、SCICAP 数据集、heterogeneous Graph Neural Network (GNN) |
| 文本资源的清洗与再利用 | 7 《Cleaning Dirty Books: Post‑OCR Processing for Previously Scanned Texts》 | OCR 错误检测与纠正、去重、语言模型驱动的对齐 |
| 教育测评的多模态行为分析 | 8 《A Framework for Learning Assessment through Multimodal Analysis of Reading Behaviour and Language Comprehension》 | 眼动追踪、口语/写作自动评分、线性混合效应模型（LMER） |
| 领域专用预训练语言模型 | 9 《ClimateBert: A Pretrained Language Model for Climate‑Related Text》 | ClimateBERT、二次预训练、气候文本专属词汇表 |

> **整体趋势**：2021 年底的 cs.CL 研究正围绕「**生成质量的可控提升**」与「**模型可解释性**」两大方向展开，且在 **多模态资源构建**、**领域特化模型**、**大规模文本清洗** 等实际应用层面显露出强劲的落地潜力。

---

## 二、核心贡献与技术细节

### 1. 对话生成与文本生成的特异性提升  

#### (1) 《Adaptive Bridge between Training and Inference for Dialogue》  
- **问题背景**：对话生成属于“一对多”场景（同一上下文可对应多个意义不同、表达各异的回复），导致 **曝光偏差（exposure bias）** 更为严重。传统的最大似然估计（MLE）倾向学习所有参考回复的共同词汇，易生成“我不知道”“哈哈？”之类的平庸回答。  
- **核心方法**：提出 **adaptive switching mechanism**。模型在每个生成步骤依据 **词向量余弦相似度** 自动在两种学习模式之间切换：  
  1. **Ground‑truth learning**：使用真实标注的对话回应进行教师强制（teacher forcing）。  
  2. **Generated learning**：使用模型自身已生成的词进行自回归训练（schedule sampling 的简化版）。  
  该切换是 **可学习的参数**，在训练过程中通过梯度更新，实现从“靠近真实”到“适应自身输出”的平滑过渡。  
- **实验**：在中文 **STC**（短文本对话）数据集和英文 **Reddit** 对话数据集上，指标（BLEU、Distinct‑n）及人类评审均显著超越 SOTA 曝光偏差方法；对 **NMT** 任务的迁移实验同样带来显著提升，验证了方法的通用性。  

#### (2) 《Lightweight Decoding Strategies for Increasing Specificity》  
- **问题背景**：大规模语言模型（如 GPT‑2）在自由生成时常产生 **模糊、通用** 的文本，尤其在摘要或问答场景中会削弱可读性与信息价值。  
- **提出两种** **unsupervised** **解码后处理**：  
  1. **Word‑Frequency‑Based**：在每一步生成时，对候选词的 **frequency rank** 进行惩罚，鼓励低频、信息量更大的词被选中。  
  2. **Point‑wise Mutual Information (PMI)‑Based**：计算候选词与已生成上下文的 PMI，偏好 **协同出现概率高且整体稀有** 的词。  
- **评估**：在 **prompt completion** 任务中进行人类评估，发现两种策略均显著提升**特异性**（Specificity）得分，且 **可理解性（Sensibility）** 下降幅度仅在 5% 左右。简要实验在 **summarization** 上也表明生成的摘要更具细节。  
- **意义**：方法不依赖模型结构改动，只是对已有概率分布做后处理，易于在各种生成系统中即插即用。

> **合成观察**：两篇工作都在**训练/解码层面**针对生成的“常见 / 平庸”倾向提出**自适应**或**后处理**方案，显示出学界正探索更细粒度的生成控制手段，而不是单纯扩大模型规模。

---

### 2. 反事实（Counterfactual）技术在解释与调试中的新进展  

#### (1) 《Text Counterfactuals via Latent Optimization and Shapley‑Guided Search》  
- **目标**：在保持文本可读性的前提下，最小化改动以 **逆转分类器的预测**，帮助人类理解模型决策边界。  
- **技术路线**：  
  1. **潜在空间优化**：将输入文本映射到预训练语言模型（如 BERT）隐空间，直接在连续空间进行梯度优化，使目标类别的预测概率提升。  
  2. **语言模型解码**：从优化后潜在向量采样，使用语言模型生成 **候选文本**（保持语法与流畅性）。  
  3. **Shapley 值引导**：计算各潜在改动的 **Shapley value**（组合效应的公平分配），在 **beam search** 中优先探索贡献最大的改动集合。  
- **实验**：在多个文本分类基准上（包括情感分析、垃圾邮件检测）对比白盒/黑盒基线，取得更高的 **成功率**（预测翻转成功比例）和 **质量**（语言流畅度、改动最小度）。消融实验表明 **潜在优化** 与 **Shapley 引导** 均是性能提升的关键因素。  

#### (2) 《Double Trouble: How to not explain a text classifier's decisions using counterfactuals synthesized by masked language models?》  
- **研究动机**：近年来许多解释方法基于 **Input‑Marginalization (IM)**，即用 BERT 替换（mask）某个 token 后生成“自然”对抗样本，再比较前后预测差值作为归因。  
- **关键发现**：  
  1. **评估偏差**：原论文使用的 **DeletionBERT** 指标本身对 IM 有倾斜，使得对 IM 的正面结论不可靠。该偏差同样影响 **Insertion、Sufficiency、Comprehensiveness** 等删减类指标。  
  2. **系统评测**：在 **6 种指标** 与 **3 套数据集**（包括情感、新闻和法律文本）上进行严格对比，发现 **IM 与最简单的 Leave‑One‑Out (LOO) 基线** 的表现基本持平，甚至在某些指标上 IM 逊色。  
  3. **原因分析**：  
     - 单词删除对分类器整体准确率影响有限，导致归因信号弱。  
     - 高度可预测的词（如停用词）在 IM 生成的对抗样本中几乎不改变预测，导致它们的归因值接近 0，忽视了它们可能的重要作用。  
  4. **对比 LIME**：通过让 **LIME** 采样过程使用 BERT 生成更自然的替换文本（即 **BERT‑LIME**），在 **ROAR** 系列指标上显著提升解释质量。  
- **结论**：并非所有基于 **masked language model** 生成的反事实都能提升解释可靠性，评估方法的选择尤为关键。  

> **合成观察**：这两篇论文共同表明 **潜在空间优化 + 合理归因评估** 是提升文本模型解释性的未来方向；简单的“用 BERT 替换”并不一定比传统 LOO 更好，方法论的严谨性仍是关键。

---

### 3. 多模态/跨媒体生成新尝试  

#### (1) 《SciCap: Generating Captions for Scientific Figures》  
- **任务意义**：科研论文的 **图表** 常携带大量信息，然而实际排版中图注质量参差不齐，影响跨学科阅读与自动信息抽取。  
- **资源建设**：构建 **SCICAP** 数据集——从 2010‑2020 年的计算机科学 arXiv 论文中抽取 **292 000+** 论文，得到 **2 百万+** 图像与对应手工筛选/清洗的图注。预处理步骤包括：  
  1. **Figure‑type 分类**（区分图表、结构图、流程图等），  
  2. **子图识别** 与 **局部裁剪**，  
  3. **文字归一化**（去除噪声、统一单位），  
  4. **图注筛选**（保留信息完整的 caption）。  
- **模型基线**：采用 **Encoder‑Decoder** 架构，视觉编码器使用 ResNet‑152，文本解码器采用 Transformer。针对 **graph plot**（占所有图表的 19.2%）进行重点实验。  
- **实验结论**：模型能基本捕捉图表的轴标签、数据趋势等要素，但在 **抽象概念、图例解释** 上仍表现不足，说明生成科学图注的难点在于 **跨模态推理** 与 **专业术语的精确复现**。  

#### (2) 《ListReader: Extracting List‑form Answers for Opinion Questions》  
- **任务背景**：传统抽取式阅读理解（MRC）只能输出 **连续的短文本**，而真实用户的 **非事实型**（如何、为什么）问题往往需要 **列表式**、**多段落且不连续** 的答案。  
- **模型创新**：  
  1. **异构图神经网络（Heterogeneous GNN）**：将候选文本片段（句子、短语）视为节点，基于 **内容相似度**、**位置关系**、**语义关系** 构建多种边，显式捕获片段间的关联。  
  2. **Co‑extraction 机制**：模型既可以抽取 **span‑level**（最小连续片段）也可以抽取 **sentence‑level**（完整句子），提升在不同语言、不同答案粒度下的适配能力。  
- **数据与实验**：自行构建了 **两套大规模多语言数据集**（中文、英文），涵盖问答社区与评论平台的意见问题。实验结果显示，比传统 **BiDAF、BERT‑QA** 等基线提升 **7‑12%** 的 Exact Match 与 F1。分析可视化证明 GNN 能有效聚合散落的答案线索。  

> **合成观察**：两篇工作均体现 **跨模态/跨粒度信息融合** 趋势：SciCap 侧重 **视觉→文本**，ListReader 侧重 **文本内部结构的非连续抽取**。技术上都借助 **图结构建模** 来捕捉元素间的隐式关联，预示未来的 QA 与图文生成将更依赖 **图神经网络** 与 **更细粒度的语义对齐**。

---

### 4. 文本资源清洗与再利用  

#### 《Cleaning Dirty Books: Post‑OCR Processing for Previously Scanned Texts》  
- **背景**：数以千万计的古籍、公共领域书籍已被 OCR 扫描，但 **识别错误** 与 **重复扫描** 仍导致文本库质量低下，限制了大规模语言模型的训练与学术分析。  
- **技术路线**：  
  1. **去重（Deduplication）**：利用 **语言模型（LM）对齐评分**（基于 Perplexity 与句子相似度）在 **有错误的 OCR 文本** 与 **同一作品的其他扫描** 之间发现对应关系。  
  2. **错误检测与纠正**：将 **成对对齐的文本** 视为噪声‑清洁对，训练 **错误纠正模型**（Encoder‑Decoder）在不依赖原始图像的情况下预测正确词形。  
  3. **单本纠正**：对仅出现一次的扫描，采用 **自监督的噪声对比学习**（Noise Contrastive Estimation）提升纠错精度。  
- **规模与效果**：在 **Project Gutenberg**（19 347 篇）和 **HathiTrust**（96 635 篇）上实验，成功为 **17 136 本**（58 808 次扫描）识别出 **canonical 版本**。单本纠错实验显示 **纠正错误数目是引入错误的 6 倍以上**。另外，还统计了 **扫描质量** 与 **出版年份、地理位置** 的关联，发现旧出版物与非英语地区的扫描错误率更高。  
- **意义**：展示了 **纯文本层面的 OCR 错误修复** 已具备可行性，降低了对原始图像的依赖，为后续大规模语言模型的 “干净” 训练提供了重要支撑。

---

### 5. 教育测评的多模态行为分析  

#### 《A Framework for Learning Assessment through Multimodal Analysis of Reading Behaviour and Language Comprehension》  
- **研究动机**：传统语言学习评估往往仅基于单一测验（如选择题），忽视 **阅读过程、口语、写作** 等多维行为对学习效果的影响。  
- **实验设计**：  
  1. **眼动追踪（Eye‑tracking）**：记录 EFL 学习者在 **Repeated Reading (RR)** 过程中的注视点、停留时长等指标。  
  2. **自由文本摘要**：收集阅读后学员的书面摘要，使用文本特征（词汇丰富度、句法复杂度）进行自动评分。  
  3. **口语复述**：通过录音获取口头摘要，提取语音特征（流畅度、停顿、词汇使用）进行评估。  
- **建模方法**：对每种模态分别提取 **特征向量**，随后使用 **机器学习模型 + 线性混合效应模型（LMER）** 对学习者
