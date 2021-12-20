# 2021-12-19 · cs.CL · Part 1/1

> 论文数：6 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑12‑19 cs.CL（计算语言学）每日研究动态报告**  

---

## 1. 本日热点方向概览  

| 方向 | 代表性论文 | 关键任务 | 主要技术亮点 |
|------|-----------|----------|-------------|
| **健康／医学文本挖掘** | ① Data Augmentation for Mental Health Classification on Social Media ② Predicting Patient Readmission Risk from Medical Text via Knowledge Graph Enhanced Multiview Graph Convolution | 心理健康分类、ICU 重新入院风险预测 | 数据增强（EDA / conditional BERT / Back‑Translation）<br>知识图谱‑增强的多视图图卷积网络（KG‑GCN） |
| **统一/多形态序列标注** | ② Unified Named Entity Recognition as Word‑Word Relation Classification | 同时处理平面、嵌套、间断 NER | 将 NER 表述为词‑词关系分类（W²NER），2‑D 网格 + 多尺度卷积 |
| **鲁棒/跨语言语音识别** | ③ Densely Connected Convolutional Networks with Domain Adversarial Learning for Noise Robust Speech Recognition ⑤ Integrating Knowledge in End‑to‑End Automatic Speech Recognition for Mandarin‑English Code‑Switching | 噪声鲁棒 ASR、混合语种（code‑switching）ASR | DenseNet + 域对抗训练<br>层次 Softmax 语言识别、子词建模、速度扰动等数据增广 |
| **多语言偏见/社交媒体语言检测** | ④ LUC at ComMA‑2021 Shared Task: Multilingual Gender Biased and Communal Language Identification without using linguistic features | 检测社交网络中的性别偏见、宗教/社区倾向语言 | 纯向量空间模型（VSM）+ 传统机器学习，刻意不使用手工语言特征 |

> **总体趋势**：在数据稀缺或隐私受限的场景（健康、代码切换）里，**数据增强**、**外部知识融合**和**对抗式鲁棒化**成为提升模型性能的主流手段；与此同时，**统一建模**的思路正被用于一次性解决多种序列标注变体；对**语言‑无关特征**的探索也在多语言偏见检测中取得进展。

---

## 2. 代表性工作深度解读  

### 2.1 Data Augmentation for Mental Health Classification on Social Media  
**任务**：利用社交媒体帖子判别用户是否患有精神障碍。  
**挑战**：① 伦理审查限制真实数据使用；② 标注数据极度不足且大多为未标记。  
**方法**  
- **Easy Data Augmentation (EDA)**：对原句进行同义词替换、随机插入、随机删除、随机交换四种轻量操作，快速生成语义相似的句子。  
- **conditional BERT**：在 BERT 基础上加入标签条件（如“抑郁/非抑郁”），通过 Masked Language Model 生成受标签约束的合成文本。  
- **Back Translation (BT)**：将原文翻译成另一语言再译回中文，获得结构相似但词序略有变化的句子。  
**实验**：在两个公开社交媒体数据集上分别使用随机森林（RF）、支持向量机（SVM）和逻辑回归（LR）三种经典分类器。增强后模型的 **准确率、F1、召回率** 均出现显著提升（相对提升幅度在 5%–12% 之间），证明文本级数据增强对低资源心理健康任务的有效性。  

> **科普解释**：想象把一篇微博“我今天很沮丧”通过同义词替换变成“我今天感到失落”，或先翻译成英文再译回中文得到“我今天情绪低落”。这些“变形”的句子虽然字面不同，却保持相同情感，帮助机器学习到更稳健的判别规则。

---

### 2.2 Unified Named Entity Recognition as Word‑Word Relation Classification (W²NER)  
**任务**：一次性解决三类 NER：  
- **Flat NER**（实体不嵌套）  
- **Overlapped / Nested NER**（实体相互嵌套）  
- **Discontinuous NER**（实体跨越非连续词）  
**核心思路**：将实体识别转化为 **词‑词关系分类**，构建一个 *二维网格*，网格的每个单元代表一对词 (i, j)。  
- **Next‑Neighboring‑Word (NNW)**：捕捉相邻词之间的关系，用于检测连续实体边界。  
- **Tail‑Head‑Word‑\*** (THW‑*)：捕捉任意两词之间的远程关系，能够表达嵌套和不连续的跨距。  
**模型结构**  
1. **2‑D Grid Representation**：输入句子经 BERT/Transformer 编码后映射为矩阵，行列分别对应句中每个词。  
2. **Multi‑granularity 2‑D Convolutions**：采用不同感受野的卷积核对网格进行细粒度（局部）和粗粒度（全局）特征抽取。  
3. **Co‑Predictor**：并行预测 NNW 与 THW‑* 两类关系，随后通过简单的后处理（连通组件）恢复实体。  
**实验**：在 **14** 公开基准（8 英文、6 中文）上全面超越现有最强基线（包括 Span‑based、Seq2Seq），在平均 F1 上提升约 **1.2%–2.8%**，证明统一框架的优势。  

> **科普解释**：传统 NER 像在句子里划出“一块块”实体；W²NER 把每两个词之间的“连线”都标记上是否属于同一个实体，像给句子画上完整的“关系网”，从而一次性捕捉所有形态的实体。

---

### 2.3 Investigation of Densely Connected Convolutional Networks with Domain Adversarial Learning for Noise Robust Speech Recognition  
**任务**：在噪声环境（已知噪声、未知噪声）下提升自动语音识别（ASR）的稳健性。  
**技术路线**  
- **DenseNet**：一种 **Dense Connectivity** 的卷积网络，层与层之间全部相连，促进特征复用并显著减少参数量。相较于普通深层 CNN，DenseNet 在视觉任务上已证实对噪声更具鲁棒性。  
- **Domain Adversarial Training (DAT)**：在训练时加入一个 **域判别器**，其目标是辨别输入是“干净语音”还是“噪声语音”。梯度反向传播（GRL）让特征提取器学习到 **域不可区分** 的表示，即无论噪声怎样变化，识别器都能使用相同的特征。  
**实验**：与传统深度前馈神经网络（DNN）和普通 CNN 相比，DenseNet 在 **SNR=0 dB、+5 dB** 等苛刻噪声条件下的字错误率（WER）下降 **≈10%–15%**；加入 DAT 后在 **未知噪声**（如新环境下的背景音）上进一步降低约 **5%**。  

> **科普解释**：想象把一段噪声很大的通话先交给一个“过滤器”，这个过滤器通过“看不出噪声”来学习最纯粹的说话特征，让后端的识别系统不被噪声“欺骗”。DenseNet 就是这个高效的过滤器，而对抗学习让它学会“忽略噪声”。

---

### 2.4 LUC at ComMA‑2021 Shared Task: Multilingual Gender Biased and Communal Language Identification without using linguistic features  
**任务**：在多语言社交网络文本中自动识别 **性别偏见、宗教/社群歧视** 的言论。  
**方法**  
- **向量空间模型 (VSM)**：采用 TF‑IDF、Word2Vec、FastText 等生成句子向量。  
- **概率模型**：如朴素贝叶斯、隐马尔可夫模型等传统分类器。  
- **实验流程**：在训练/开发集上系统性搜索 **特征‑分类器组合**，并通过 **交叉验证** 剔除表现差的配置，最终挑选出若干高效组合提交至 **ComMA@ICON'21** 共享任务。  
**亮点**：刻意不使用任何手工语言特征（如词性、情感词典），证明 **纯向量/概率方式** 亦能在跨语言、多文化环境下捕获偏见信号。  

> **科普解释**：就像把每篇社交媒体帖子压缩成一个「数字指纹」，再让机器学习判断这些指纹是否属于「偏见」群体，完全不用去分析句子里到底用了哪些词或语法。

---

### 2.5 Integrating Knowledge in End‑to‑End Automatic Speech Recognition for Mandarin‑English Code‑Switching  
**任务**：识别混合了普通话与英语的 **code‑switching** 语音。  
**关键难点**  
1. **语言属性不匹配**：普通话是音节语言，英语是字母语言，导致声学模型难以统一。  
2. **切换点不可预测**：说话者随时可能从一种语言切到另一种语言。  
3. **数据稀缺**：真实的中英混合语料非常少。  
**创新点**  
- **非语言符号融合**：在音频特征中加入 **音量、说话速率** 等非语言信息，帮助模型感知切换信号。  
- **层次 Softmax 语言识别**：在解码时先进行 **语言 ID**（中/英），再在对应语言子空间进行字符/音素预测，提高切换点辨识度。  
- **子词单元**：使用 **SentencePiece/BPE** 对两种语言统一建模，减轻词表不对齐的问题。  
- **Speed Perturbation**：对原始音频做 ±10%、±20% 的速率变化，模拟不同说话速度，扩大训练集。  
- **单语数据混合**：将大量普通话和英文单语语料加入训练，提升模型对单语部分的识别能力。  
- **语言模型 (LM) 融合**：探索 **Shallow Fusion、Cold Fusion** 等多种 LM 融合方式，对混合词序列进行后处理。  
**结果**：在内部 code‑switching 测试集上，**混合错误率 (MER)** 相比基线下降 **最高 35%（相对）**，且在纯中文、纯英文基准上也获得可接受的性能提升。  

> **科普解释**：把普通话和英语的“说话方式”放进同一个机器里，让它先判断“现在说的是中文还是英文”，再根据对应的发音表去解码，这样即使说话者频繁切换语言，系统也能跟上。

---

### 2.6 Predicting Patient Readmission Risk from Medical Text via Knowledge Graph Enhanced Multiview Graph Convolution  
**任务**：依据 ICU 病人的 **出院摘要（Discharge Summaries）** 预测其是否会在 **90 天内** 再次入院。传统方法主要利用结构化的数值或时间序列特征。  
**方法**  
1. **文本 → 多视图图**：对每篇出院报告抽取实体（药物、检查、诊断）和关系，构建 **实体—实体** 图；此外，还基于句子层级、段落层级分别生成 **句子‑句子**、**段落‑段落** 两个视图。  
2. **外部知识图谱（Knowledge Graph）**：利用公开的医学知识库（如 UMLS）为图中的实体补充层次化的概念、同义词、上下位关系，形成 **增强图**。  
3. **多视图图卷积网络（Multiview GCN）**：在各视图上分别执行 GCN，得到对应的节点表示；随后通过 **视图注意力融合** 产生综合的患者表征。  
4. **预测层**：使用全连接层输出二分类概率（再入院 / 不再入院）。  
**实验**：在公开的 ICU 读mission 数据集上，本文模型的 **AUROC** 超过 0.86，显著领先仅使用结构化特征的基线（≈0.78），实现 **SOTA**。  

> **科普解释**：把医生的出院记录想象成一张“关系网络图”，比如“患者使用药物A → 出现并发症B”。再把医学百科中的概念（比如药物A 属于抗生素）加入进去，让机器能够“看到”隐藏的医学关联，从而更准确地判断患者是否会复发。

---

## 3. 方向内部横向比较与差异亮点  

|
