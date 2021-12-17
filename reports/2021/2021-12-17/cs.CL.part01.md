# 2021-12-17 · cs.CL · Part 1/1

> 论文数：14 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑12‑17 cs.CL 研究动态报告  
**共计 14 篇论文（第 1/1 部分）**  

---

## 一、热点方向概览  

| 方向 | 代表论文 | 关键技术/新颖点 |
|------|----------|----------------|
| **知识图谱对齐与不完整数据学习** | 【1】Incomplete Knowledge Graph Alignment | 双通道 KG‑embedding（transitivity + proximity）+ 缺失链接检测 |
| **跨句/跨文信息抽取** | 【2】Neural Architectures for Biological Inter‑Sentence Relation Extraction、【12】Can we Fix the Scope for Coreference? | 多实例聚合/投票的神经架构；语义‑而非形态‑的核心指代原则 |
| **有害内容检测 & 解释评估** | 【3】HASOC Subtrack、【11】Explain, Edit, and Understand | 基于 Transformer 的多语言 hate‑speech 分类；人机交互评估解释的实效性 |
| **多跳推理、检索式问答与对抗鲁棒性** | 【4】WebGPT、【10】Reasoning Chain Based Adversarial Attack、【13】Best of Both Worlds | 浏览‑+‑RLHF 大模型；针对推理链的细粒度对抗扰动；句法‑+‑语义混合解释生成 |
| **跨模态/跨语言诊断与评测** | 【5】Multimodal Mania Assessment、【7】Challenge Dataset of Cognates & False Friends、【14】NILC‑Metrix | 声‑语‑视三模态融合；12 种印度语言同根词/伪友词数据集；200 项巴西葡萄牙语复杂度度量 |
| **中文语言处理（分词+词性）** | 【6】Joint Chinese Word Segmentation and POS Tagging | 基于 Span 标注的双向边界 Biaffine 网络 |
| **自动摘要** | 【8】Topic‑Aware Encoding for Extractive Summarization | 引入神经主题模型的句子‑级编码 |
| **手语翻译（Glossification）** | 【9】Transcribing Natural Languages for The Deaf | 编辑程序（addition、deletion、copy）学习与策略梯度优化 |

> **整体趋势**：从“单一模态、完备数据”逐渐转向 **不完整/异构资源的鲁棒学习**、**跨句/跨文信息聚合**、**人机交互式训练**（RLHF、解释用户实验）以及 **多语言/多模态资源的构建**。  

---

## 二、代表性工作详解  

### 1. 知识图谱对齐（KG Alignment）  【1】  

- **任务**：在 *不完整*、*规模与稀疏度不同* 的两个 KG 之间找出同一实体的对应关系。  
- **方法**：构建 **双通道嵌入**  
  1. **Transitivity‑based channel**：通过翻译路径（translation paths）捕捉实体之间的一致性约束。  
  2. **Proximity‑based channel**：使用 **attention‑guided relation‑aware Graph Neural Network**（GNN），对局部邻居结构进行加权聚合。  
  - 两个通道在同一向量空间内共享参数，实现特征互换。  
- **缺失链接检测**：在训练期间引入 **Missing Links Detector**，自动发现并补全 KG 中的缺失关系，从而缓解不完整性带来的噪声。  
- **对齐过程**：将两 KG 的嵌入 **融合**，生成匹配对；高置信度对加入监督集合，进入 **自训练循环**，逐步提升表示质量。  
- **实验**：在多种不完整度设置下均超过当前 SOTA（如 **OpenEA**、**MTransE**），表现出对不同缺失比例的强鲁棒性。  

### 2. 生物跨句关系抽取  【2】  

- **任务**：判断 **生化事件** 与 **生物学上下文**（如组织、细胞系）是否在 *跨句* 中相关。  
- **模型族**  
  1. **实例聚合型**：对同一候选上下文的多次出现进行 **编码‑聚合**（如注意力或平均）后一次性分类。  
  2. **投票型**：对每一次出现独立分类，最终通过 **多数投票**（类似 ensemble）决定。  
- **特征**：采用 BERT 预训练编码，并使用 **跨句距离** 作为额外信号。  
- **结果**：在 **BioCreative** 系列数据上，神经模型在 **precision** 上显著领先传统特征工程（SVM、CRF）方法；距离越大，性能下降趋势明确，验证了跨句抽取的难度。  

### 3. HASOC – 多语言仇恨言论检测  【3】  

- **语言**：English、Hindi、Marathi（Twitter 数据）。  
- **任务**  
  - **Task A**：二分类（Hate / Not‑Offensive）。  
  - **Task B**（仅 EN/HI）：三分类（HATE、OFFENSIVE、PROFANITY）。  
- **数据规模**：约 13k 推文，配有人工标注。  
- **系统概况**：65 支队伍提交 652 次运行，**Transformer 变体**（BERT、XLM‑R、mBERT）是最佳模型的核心。  
- **成绩**：Task A F1‑score 达 0.91（Marathi）、0.78（Hindi）、0.83（English）。  
- **意义**：展示了 **跨语言迁移学习** 在低资源语言（Marathi）上的可行性，也为后续多模态或跨平台仇恨检测提供基准。  

### 4. WebGPT：浏览‑增强长文回答  【4】  

- **总体思路**：在 **GPT‑3** 基础上加入 **文本浏览环境**，让模型能够 **检索、点击、读取网页**，并在生成答案时引用检索到的来源。  
- **训练流程**  
  1. **模仿学习（Behavior Cloning）**：收集人类在浏览环境中的示范轨迹（question → browse → answer）。  
  2. **RLHF（Rejection Sampling）**：训练 **Reward Model** 预测人类对答案的偏好；在生成阶段采样多条答案，保留奖励最高的答案。  
- **评测**：使用 **ELI5**（Reddit 长问答数据）。  
  - **偏好率**：模型回答比人类示范更受欢迎 **56 %**，比 Reddit 高票答案更受欢迎 **69 %**。  
- **突破点**：将 **检索+生成** 融合为统一 RL 过程，并以 **引用**（URL+片段）帮助人类快速验证事实。  

### 5. 多模态狂躁评估  【5】  

- **任务**：自动评估 **双相情感障碍（Bipolar Disorder）** 患者的 **mania** 程度。  
- **模态**：  
  - **Acoustic**（声学特征：音高、节奏、能量）  
  - **Linguistic**（文本特征：词汇、句法）  
  - **Visual**（面部表情、姿态）  
- **数据**：**Bipolar Disorder Corpus**（视频+音频+转录）。  
- **模型**：分别构建 **单模态** 分类器，随后在 **特征层** 进行 **多种融合**（早期、晚期、注意力加权）。  
- **结果**：多模态融合得到 **UAR = 64.8 %**，超过先前的单模态基线约 **5‑7 %**。  
- **实用价值**：提供 **远程、客观** 的情感状态量化指标，适用于疫情期间的远程医疗。  

### 6. 中文分词＋词性 联合标注  【6】  

- **核心创新**：将 **Joint Segmentation+POS** 视作 **Span Labeling**，即对 **n‑gram**（从左边界到右边界）进行 **biaffine** 打分，直接预测该片段的 **词性**。  
- **模型**：  
  - **BERT**（或 **ZEN**） 生成字符级表示。  
  - **左/右边界** 表示通过 **双向 Transformer** 编码后得到。  
  - **Biaffine** 计算每对边界的兼容性得分 → 形成 **n‑gram 候选集合**。  
- **实验**：在 **CTB5/6/7/9、UD** 等中文分词/POS 基准上，**BERT‑SpanSegTag** 在 **CTB7/9** 上实现显著提升（相对提升 2‑3 %），在 CTB5/6 与当前 SOTA 持平。  

### 7. 印度语言同根词与伪友词数据集  【7】  

- **资源**：两套数据——  
  1. **Cognate Set**：12 种印欧语系语言（Sanskrit、Hindi、Assamese、Oriya、Kannada、Gujarati、Tamil、Telugu、Punjabi、Bengali、Marathi、Malayalam）。  
  2. **False Friends**：基于 **WordNet** 锚点的 11 对语言的误导性同形词。  
- **构建流程**：  
  - **数字化** 传统同根词典。  
  - 利用 **Linked Indian WordNets** 对齐词义，形成 **gold‑standard** 对。  
  - 手工审校（lexicographers）确保高质量。  
- **基准评估**：使用已有的 **cognate detection** 方法（如 **LexVec、AlignER**），得到 **F1 ≈ 0.55**，说明该数据集对现有模型仍具挑战性。  
- **贡献**：填补了 **低资源印度语言** 同源词资源的空白，为 **跨语言 MT、跨语言检索** 提供重要基准。  

### 8. 主题感知抽取式摘要  【8】  

- **背景**：长文往往涉及多个子主题，传统抽取式摘要（基于句子重要性）容易忽视 **核心主题**。  
- **方法**：  
  - **神经主题模型（Neural Topic Model）** 与 **句子级编码** 同步训练。  
  - 通过 **topic‑aware attention** 将 **全局主题向量** 融入每个句子的表示。  
  - 基于 **Transformer Encoder‑Decoder** 的抽取器依据 **综合句子表示** 选取摘要句。  
- **实验**：在 **CNN/DailyMail、NYT、XSum** 三套公开数据集上均超越 SOTA（如 **BERTSUMEXT**）约 **1‑2 %** 的 ROUGE‑L。  
- **意义**：表明 **显式主题信息** 能帮助模型在信息轰炸的长文中聚焦最关键的议题。  

### 9. 手语 Gloss 化的神经编辑程序  【9】  

- **任务**：将口语句子转写为 **Sign Language Gloss**（一种线性化的手语标记序列）。  
- **挑战**：句法差异大，直接 Seq2Seq 往往产生 **词序、结构错误**。  
- **方案**：  
  - 将翻译视为对原句执行 **编辑程序**（添加、删除、复制词）。  
  - **Neural Editing Agent** 学会 **合成**（预测）并 **执行** 这些编辑操作。  
  - **模仿学习**：用 **最小编辑距离** 的人工标注程序进行行为克隆。  
  - **强化学习**：使用 **policy gradient** 进一步优化整体 **序列质量**（BLEU、BLEU‑GLoss）。  
- **结果**：在 **PHOENIX‑14T**（德语手语）等数据上，BLEU 提升 **≈ 12‑15 %**，显著超越传统 **Seq2Seq+Attention** 基线。  

### 10. 多跳 QA 推理链对抗攻击  【10】  

- **目标**：检验 **多跳推理（Multi‑hop）** QA 系统对 **细粒度扰动** 的鲁棒性。  
- **攻击思路**：  
  1. 在 **HotpotQA** 的实体图中构建 **推理链**（从查询实体到答案实体的路径）。  
  2. 将问题按 **推理 hop** 分类（实体定位、关系检索、跨段落推理等）。  
  3. 对选定的 hop **编辑**（插入干扰句）使模型产生误导。  
- **实验**：对 **Baseline、BERT‑Hotpot、Graph‑based** 三模型均施加攻击，**答案准确率** 下降 **≈ 30‑45 %**，支持事实预测也大幅受损。  
- **对策**：**对抗再训练** 能在一定程度上恢复性能，表明此类攻击还能用于提升模型的 **多跳推理安全性**。  

### 11. 解释技术的人机交互评估  【11】  

- **实验设计**：众包平台上让参与者操作 **欺诈检测模型**（区
