# 2022-11-06 · cs.CL · Part 1/1

> 论文数：13 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑11‑06 cs.CL 研究动态报告**  
（共 13 篇论文，覆盖语言模型鲁棒性、少样本学习、跨模态、法律/社交媒体文本理解、生成与翻译等前沿方向）

---

## 一、热点方向概览  

| 方向 | 代表性论文 | 关键技术 | 主要应用/任务 |
|------|-----------|----------|---------------|
| **模型鲁棒性 & 结构稀疏** | 1. *Robust Lottery Tickets for Pre‑trained Language Models* | 二值掩码 + Hard‑Concrete + L₀ 正则化 + 对抗训练 | 提升 PLM 在对抗样本上的准确性与鲁棒性 |
| **跨模态（语音⇔文本）桥接** | 2. *Bridging Speech and Textual Pre‑trained Models with Unsupervised ASR* | 无监督 ASR 作为中介 | 提升多任务 Spoken Language Understanding，突破 NMSQA 记录 |
| **低资源/少样本学习** | 3. *Prompt‑based Text Entailment for Low‑Resource NER*  <br>5. *Tuning Language Models as Training Data Generators for Augmentation‑Enhanced Few‑Shot Learning* | Prompt‑ET → Text Entailment 重构 NER<br>FewGen：自回归 PLM 生成标注样本 + 加权最大似然 + 元学习 | NER、GLUE 分类任务 |
| **模型校准 & 可解释性** | 4. *Calibration Meets Explanation* | 解释驱动的信度调节（CME），结合特征归因与温度缩放 | 提升黑盒模型在域内外的置信度可靠性 |
| **法律文本智能化** | 6. *Knowledge is Power: Understanding Causality Makes Legal judgment Prediction Models More Generalizable and Robust* <br>12. *Computing and Exploiting Document Structure to Improve Unsupervised Extractive Summarization of Legal Case Decisions* | 因果结构模型 (SCM) + OIE + CIESAM 数据过滤 + CASAM 因果注意力 <br>文档结构图‑加权排序 | 法律判决预测、案例摘要 |
| **社交媒体观点分析** | 8. *Improved Target‑specific Stance Detection on Social Media Platforms by Delving into Conversation Threads* | Branch‑BERT：利用会话树结构的上下文 | 疫苗接种等热点议题的立场判别 |
| **生成式语言模型创新** | 7. *Suffix Retrieval‑Augmented Language Modeling* <br>9. *Noisy Channel for Automatic Text Simplification* <br>13. *Parallel Attention Forcing for Machine Translation* | 检索增强的后缀模拟 (SUREALM) <br>噪声信道重排序 <br>调度/并行注意力强制 | 对话生成、句子简化、机器翻译 |
| **训练策略系统化** | 11. *Deliberation Networks and How to Train Them* | 统一的多阶段 Seq2Seq 训练框架（梯度/损失近似、教师强迫 vs. 自由运行） | 机器翻译、语音合成等多任务 |
| **领域适配综述** | 10. *On the Domain Adaptation and Generalization of Pretrained Language Models: A Survey* | 输入增强、模型优化、个性化三大类 taxonomy | 为所有上述任务提供迁移与适配指导 |

从整体上看，**“稀疏结构+对抗鲁棒性”**、**“跨模态无监督桥接”**、**“因果/结构化知识引入”** 以及 **“生成式模型的检索/噪声信道改进”** 成为本日最显著的技术趋势。

---

## 二、代表性工作深度解读  

### 1. 鲁棒性彩票票据（Robust Lottery Tickets）  
- **核心贡献**：首次在 PLM 中寻找兼具 **准确率** 与 **对抗鲁棒性** 的子网络（“彩票票据”）。  
- **方法亮点**  
  - 用 **binary weight mask** 表示子网络结构。  
  - 通过 **Hard‑Concrete** 分布对不可微的二值掩码进行梯度逼近，并用 **L₀ 稀疏正则** 控制子网络规模。  
  - 设计 **对抗损失** 引导掩码在对抗样本空间中保持性能。  
- **实验**：在多个对抗基准（如 TextFooler、PWWS）上显著超越原始 PLM 与先前的 Lottery Ticket 方法。  

### 2. 用无监督 ASR 搭桥语音 ↔ 文本（Bridging Speech and Textual Pre‑trained Models）  
- **创新点**：把 **未标注的自动语音识别 (Unsupervised ASR)** 当作 **“桥梁”**，直接把语音模型的隐表示映射到文本预训练模型（如 BERT）的 token 空间。  
- **系统结构**：  
  1. 语音自监督模型（如 wav2vec 2.0）产生音频特征。  
  2. 无监督 ASR 将特征转写为 **伪文字**，无需人工转录。  
  3. 伪文字喂入文本 PLM，完成后续任务（SLU 的意图识别、情感分析等）。  
- **成果**：在 **NMSQA**（spoken QA）上刷新 SOTA；在其他五个 SLU 任务上皆有 **+2%~+5%** 的提升。  

### 3. Prompt‑based Text Entailment NER（Low‑Resource NER）  
- **思路转化**：将 **实体识别** 重写为 **文本蕴含（Text Entailment）** 任务。  
- **实现细节**  
  - 对每个候选实体，构造 “**句子 + 实体类型 Prompt**” 形式的输入。  
  - PLM 直接输出 **蕴含分数**，最高分的实体类型即为预测。  
  - 为降低 n‑gram 枚举的计算成本，使用 **word‑level**（而非 span‑level）候选，显著提升速度。  
- **表现**：在 **CoNLL‑03** 取得竞争性 F1；在 **MIT Movie** 与 **Few‑NERD** 低资源设置下均超越传统 fine‑tune 基线。  

### 4. 校准与解释融合（Calibration Meets Explanation）  
- **背景**：模型校准（Calibration）旨使输出概率与真实准确率匹配，常用 **温度缩放**。  
- **新颖点**：提出 **CME (Calibration with Model Explanations)**，依据 **特征归因分数**（如 Integrated Gradients）判断模型是否“自信”。  
  - 若归因分散，说明模型对任意类别均缺乏强信号，CME 会 **降低置信度**。  
  - 与温度缩放联用，进一步压低 **Expected Calibration Error (ECE)**。  
- **实验**：在 6 大数据集（包括 SST‑2、MNLI）以及跨域设置中，CME 均显著降低 ECE，展示解释信息可用于后处理校准。  

### 5. FewGen：用 PLM 生成增强数据的 Few‑Shot 学习  
- **框架**：先 **微调** 一个自回归 PLM（如 GPT‑2）在少量标注样本上；随后将该模型转为 **合成数据生成器**。  
- **关键技术**  
  - **Weighted Maximum Likelihood**：对每个生成 token 施加 **元学习驱动的权重**，让生成样本更具判别性。  
  - 合成样本与原始少样本一起 **联合微调** 分类 PLM，加入 **正则项** 防止过拟合。  
- **效果**：在 GLUE 7 项任务上，比不使用增强的 few‑shot 方法提升 **5+** 分，优于已有增强方案 **3+** 分。  

### 6. 因果驱动的法律判决预测（Legal Judgment Prediction）  
- **问题定位**：现有 LJP 模型往往依赖 **非因果（spurious）** 信息，导致公平性和跨域鲁棒性受损。  
- **两层解决方案**  
  1. **数据层** – 使用 **Open Information Extraction (OIE)** 抽取三元组，将 **非因果** 成分剔除，形成 **Causal Information Enhanced Sampling (CIESAM)** 数据集。  
  2. **模型层** – 设计 **Causality‑Aware Self‑Attention (CASAM)**，在自注意力计算中加入因果约束，使注意力更倾向于因果关联。  
- **实验**：在 **三大法律数据集**（如 CAIL‑2018、ELI5‑Legal）上均刷新 SOTA，且 CASAM 的因果捕获率显著高于 CIESAM。  

### 7. 检索增强的后缀语言模型（SUREALM）  
- **思路**：在 **因果 LM**（如 GPT‑2）生成时，实时检索 **历史相似句子**，并把它们的 **后缀** 作为“未来”信息注入模型。  
- **实现**：  
  - **Embedding Retriever** 基于 **FAISS** 进行高效相似度搜索。  
  - 通过 **混合注意力** 将检索得到的后缀嵌入到当前隐状态。  
- **评估**：在 **DSTC9** 对话数据上，验证集与测试集的 **Perplexity** 均较基线下降约 **4%**。  

### 8. 会话线程驱动的立场检测（Branch‑BERT）  
- **新任务**：**Conversational Stance Detection (CSD)**——在给定目标（如 “COVID‑19 疫苗”）的前提下，利用**完整讨论链**判断单条帖子立场。  
- **模型**：在 **BERT** 基础上加入 **Branch‑Encoder**，对每个回复的父子关系进行树形编码，融合 **对话上下文**。  
- **结果**：在自建 **CSD** 数据集（覆盖香港六大社交平台）上，F1 超过基线 **10.3%**，显著优于仅使用单条文本的 **SemEval‑2016** 最佳模型。  

### 9. 噪声信道式文本简化（Noisy Channel for ATS）  
- **核心思想**：将简化视为 **逆向生成**：先生成简化句子，再用噪声信道模型估计其生成原句的概率。  
- **重排序**：结合 **语言模型概率**（流畅度）与 **逆向翻译概率**（保真度）对候选简化句进行 **重新打分**。  
- **实验**：在 **Three English simplification datasets**（WikiLarge、TurkCorpus、Newsela）上取得 **当前最佳**（其中一个数据集突破 53.2 BLEU）。  

### 10. 领域适配综述（Survey）  
- **贡献**：提出 **输入增强**（如 Adapter、Prompt）、**模型优化**（如 LoRA、正则化）和 **个性化**（Multi‑Task/Meta‑Learning）三大类 **taxonomy**，系统梳理了 PLM 在 **Domain Adaptation** 上的最新进展。  
- **价值**：为后续各方向（如法律、社交媒体等）提供 **迁移学习** 的技术指路。  

### 11. Deliberation Networks 训练框架  
- **统一视角**：将 **梯度近似** 与 **损失近似**、**联合/分离** 训练、**教师强迫 vs. 自由运行** 等训练细节统一在 **统一框架** 中。  
- **实用建议**：  
  - 对梯度近似更简单；  
  - 并行训练首选 **分离**；  
  - 中间模型 **自由运行** 更稳健；  
  - 连续输出任务可加入 **Guided Attention Loss**。  
- **意义**：帮助研究者快速配置 deliberation architectures，降低实验成本。  

### 12. 法律案例结构化抽取（Document Structure for Summarization）  
- **方法**：构建 **法律文档结构图**（段落‑句子层级），利用 **再加权算法** 强化结构信息在 **图‑基排序** 中的影响。  
- **实验**：在 **Canadian Legal Case Law** 数据上，相比 TextRank、LexRank 等基线提升 **约 3–5%** 的 ROUGE‑1/2。  

### 13. 并行注意力强制（Parallel Attention Forcing）  
- **挑战**：传统 **Attention Forcing** 在离散输出（如 NMT）上存在梯度噪声和训练效率低的问题。  
- **两大突破**  
  1. **Scheduled Attention Forcing**：自适应开启/关闭注意力强制，防止模型在训练后期过度依赖参考注意力。  
  2. **Parallel Attention Forcing**：改写为 **并行** 计算，可直接用于 **Transformer**，显著提升训练速度。  
- **结果**：在 **RNN** 与 **Transformer** 两类 NMT 系统上均实现 BLEU 提升 **0.8–1.2** 分。  

---

## 三、新颖方法汇总（技术要点一览）  

| 方法 | 关键创新 | 适用任务 | 主要优势 |
|------|----------|----------|----------|
| **Hard‑Concrete + L₀ 稀疏 + 对抗损失**（Paper 1） | 稀疏二值掩码的可微逼近 + 对抗引导 | PLM 稀疏化、对抗鲁棒性 | 兼顾规模压缩与安全性 |
| **无监督 ASR 作为桥梁**（Paper 2） | 直接利用未标注语音 → 伪文字 | SLU、跨模态检索 | 极低标注成本、可迁移多任务 |
| **Prompt‑ET（文本蕴含）**（Paper 3） | NER ↔ Text Entailment 重构 | 低资源实体抽取 | 充分利用 PLM 已有蕴含能力 |
| **CME（解释驱动校准）**（Paper 4） | 归因分散度 ⇔ 置信度调节 | 任何分类/回归模型 | 兼容温度缩放，提升外部可靠性 |
| **FewGen（生成式数据增强）**（Paper 5） | 加权最大似然 + 元学习权重 | Few‑Shot 分类 | 合成数据具判别性，显著提升少样本性能 |
| **CIESAM / CASAM（因果过滤 & 因果注意力）**（Paper 6） | OIE + 因果结构建模 | 法律判决预测 | 消除 spurious bias，提高公平性 |
| **SUREALM（检索增强后缀）**（Paper 7） | 实时相似句检索 + 后缀注入 | Autoregressive 语言建模 | 对话/续写场景下更低困惑度 |
| **Branch‑BERT（会话树编码）**（Paper 8） | 对话结构的层次化 BERT 编码 | 目标立场检测 | 利用上下文链提升 F1 超 10% |
| **噪声信道重排序**（Paper 9） | 简化 ↔ 逆向生成概率 + LM 流畅度融合 | Automatic Text Simplification | 控制简化度，提升 BLEU/Rouge |
| **统一 Deliberation 训练框架**（Paper 11） | 梯度/损失近似、并行/分离选择、自由运行中间模型 | Seq2Seq
