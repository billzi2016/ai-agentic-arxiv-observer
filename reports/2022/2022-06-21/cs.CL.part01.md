# 2022-06-21 · cs.CL · Part 1/1

> 论文数：17 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑06‑21 cs.CL 研究动态报告  
（共 17 篇论文，约 5 000 字，面向学术与非专业读者）

---

## Ⅰ. 语音自监督与弱监督学习的最新进展  

### 1. 共同点与研究动机  
- **自监督预训练**是提升 **ASR（Automatic Speech Recognition）** 与 **SLU（Spoken Language Understanding）** 系统性能的核心手段。  
- 传统的 **masked prediction** 方法需要 **无监督生成的离散码本（codebook）**，该码本往往噪声大、难以解释，导致下游任务的收益受限。  
- 同时，**标签稀缺**仍是语音领域的主要瓶颈，尤其在低资源语言或新兴任务（情感、停顿检测等）上，缺少可靠的标注数据。

### 2. 代表性工作  

| 论文 | 方法核心 | 与传统做法的区别 | 实验与成果 |
|------|----------|----------------|------------|
| **[1] Supervision‑Guided Codebooks for Masked Prediction in Speech Pre‑training** | 两种 **监督引导的码本生成**：① **PBERT**——利用混合 ASR 系统得到音素对齐；② **CTC‑Clustering**——在端到端 CTC 模型的隐藏特征上做聚类 | 码本来源于 **少量标注语音**（仅与下游微调用同等量级），而非纯无监督；显式利用 **语音学信息（音素）** 或 **CTC 特征** 进行离散化 | 在多个公开 ASR 基准上 **相对 WER 降低最高 17.0%**；在非 ASR 任务（如说话人识别）同样表现出色，说明码本的 **可迁移性**。 |
| **[9] Low Resource Pipeline for Spoken Language Understanding via Weak Supervision** | 将 **Prompt‑based 方法** 作为 **弱标签生成器**，对未标注语音文本产生 **噪声标签**（情感、停顿、情绪等），再用这些标签训练 SLU 模型 | 传统弱监督依赖 **人工语义规则** 或 **任务特定的预训练模型**，成本高、覆盖面窄；此方案通过 **task‑agnostic prompts**，实现“一键式”标签获取，且可通过少量任务上下文对 prompt 进行微调 | 在3个公开 SLU 数据集上 **Zero‑/Few‑shot** 条件下 Macro‑F1 超过基线 **4 %+**；相较于规则式弱监督提升 **5 %+**，展示 **Prompt** 在跨任务标签生成中的通用性。 |

### 3. 关键技术细节  
- **PBERT**：先用 **Hybrid ASR（Hybrid + Neural）** 产生 **音素时间对齐**，再将对齐映射为离散符号，构建码本；在 Masked Prediction 任务中，此码本充当“教师”信号。  
- **CTC‑Clustering**：在 **CTC（Connectionist Temporal Classification）** 输出的隐藏向量上执行 **K‑means**（或层次聚类），得到离散标签；聚类数目可通过验证集自动调优。  
- **Prompt‑Based Weak Supervision**：利用 **GPT‑2/OPT** 等大模型的 **fill‑mask** 或 **text‑generation** 接口，向未标注语料投喂 **任务描述(prompt)**，自动产生 **pseudo‑labels**；随后使用 **噪声鲁棒学习**（如 Co‑Teaching）进行模型微调。

### 4. 影响与趋势  
- **标注成本下降**：仅需 **%级别** 的真实标注即可生成高质量码本或伪标签，极大降低了低资源语言的入门门槛。  
- **跨任务迁移**：Prompt‑based 方案证明 **语言模型内部的世界知识** 能够被调动来生成多种语音任务的标签，打开了 **“一模型多任务”** 的新道路。  
- **可解释性提升**：监督导向码本在音素层面具有明确的语音学解释，帮助研究者更好地分析自监督表征的内部结构。

---

## Ⅱ. 低资源语言与多语言文本处理的创新方案  

### 1. 研究背景  
- 大多数 NLP 进展依赖 **大规模标注语料**（如 English GLUE），但 **低资源语言**（印度语系、亚马逊雨林语言等）仍缺少高质量树库、标注或者预训练模型。  
- 多语言文本分类（尤其是 **Indic** 语系）面临 **字符集多样、词形变化丰富** 的挑战。  
- **数据增强** 被视为快速提升低资源任务的捷径，但现有方法往往 **缺乏任务特定知识**。

### 2. 代表性工作  

| 论文 | 任务 | 创新点 | 实验亮点 |
|------|------|--------|----------|
| **[2] KnowDA: All‑in‑One Knowledge Mixture Model for Data Augmentation in Low‑Resource NLP** | 数据增强（FewGLUE、CoNLL‑03、WikiAnn） | **Knowledge‑Mixture Training (KoMT)**：将 100+ NLP 任务统一为 **text‑to‑text** 格式进行 **噪声恢复（denoising）** 训练，使模型在少量目标任务样本上即可快速掌握 **任务特定合成规律**。 | 合成数据帮助 **BERT / ALBERT / DeBERTa** 在 FewGLUE 上提升 **10–15%**，在 CoNLL‑03 与 WikiAnn 上提升 **约 8% F1**；对 **未见任务** 仍能有效生成质量较高的增强样本。 |
| **[3] muBoost: An Effective Method for Solving Indic Multilingual Text Classification Problem** | 多语言（13 种 Indic）滥用评论检测 | **muBoost**：将 **CatBoost**（梯度提升树）与 **MURIL**（Multilingual Representations for Indian Languages）进行 **集成**，并通过 **模型级别的投票/加权** 获得最佳 F1。 | 在 **Moj 平台** 官方评测中得到 **mean F1 = 89.29**，相较于单一 MURIL 基线提升 **~2%**，展示 **传统机器学习+预训练模型混合** 的有效性。 |
| **[4] Building an Endangered Language Resource in the Classroom: Universal Dependencies for Kakataibo** | 构建 **Universal Dependencies**（UD）树库（Kakataibo） | **课堂协作式标注**：在本科课程中引入 **学生-教师协同标注** 与 **交叉验证** 工作流，快速产出 **1.2k 句子** 的 UD 树库；并用 **Shipibo‑Konibo**（同族语言）进行 **迁移学习**。 | 在 **POS** 与 **依存句法** 两项任务上，迁移学习（使用 Shipibo‑Konibo 预训练）提升 **约 4–5%** 的准确率；展示 **低成本、教学驱动的语言资源构建** 可行性。 |

### 3. 方法细节解读  

- **KoMT（KnowDA）**：  
  1. **任务统一化**：所有输入输出均转化为 `source_text → target_text`；例如 NER 任务将 `sentence` 变为 `entity1;type1|entity2;type2`。  
  2. **多粒度去噪**：在不同层级随机遮盖 **tokens、spans、whole sentences**，模型学习恢复完整文本。  
  3. **任务适配**：在少量目标任务实例上 fine‑tune，模型即能捕捉到 **任务特有的生成模式**（如实体位置、标签分布）。  

- **muBoost**：  
  1. **特征层面**：用 **MURIL** 提取每条评论的 **句向量**（768 维），作为基学习器的特征。  
  2. **CatBoost**：对向量进行 **梯度提升树** 学习，擅长处理稀疏、高维特征。  
  3. **集成策略**：通过 **加权平均**（权重基于验证集表现），融合两者的预测分数，提升稳健性。  

- **课堂构建 UD**：  
  1. **标注指导**：教师提供 **语言学规则与示例**，学生在 **Google Colab** 上进行标注并实时提交。  
  2. **质量控制**：采用 **双人标注 + 第三方仲裁**，并使用 **UDPipe** 验证句法一致性。  
  3. **迁移实验**：在 **Shipibo‑Konibo** 上预训练的 BERT‑based 解析器 fine‑tune 于 Kakataibo，验证 **跨语言迁移** 效果。  

### 4. 趋势与挑战  

- **“一模型多任务”** 数据增强（KnowDA）正在逐步取代 **规则‑或单任务微调** 的传统方式。  
- **混合模型**（如 muBoost）展示了 **传统机器学习在特定语言环境** 的竞争力，提示我们不必盲目追求“大模型”。  
- **课堂/众包驱动的资源构建** 为低资源语言的 **可持续发展** 提供了新范式，但仍面临 **标注一致性** 与 **跨语言迁移有效性** 的技术瓶颈。

---

## Ⅲ. 大模型效率、部署与检索技术的突破  

### 1. 研究动向概览  
- **模型压缩**（剪枝、量化）和 **硬件加速** 已成为在 **边缘设备**（移动端、FPGA、IoT）部署 Transformer 的关键。  
- **无监督检索学习** 旨在摆脱对大规模标注问答数据的依赖，在 **Open‑Domain QA** 场景中取得竞争力。  

### 2. 关键论文  

| 论文 | 任务 | 创新技术 | 效果 |
|------|------|----------|------|
| **[6] An Automatic and Efficient BERT Pruning for Edge AI Systems** | BERT‑BASE 在 GLUE 系列任务的 **压缩** 与 **加速** | **AE‑BERT**：自动搜索 “子网络”(sub‑net) 结构的 **评估函数**，在固定 **整体剪枝率** 下挑选 **高精度子网**；采用 **一次性评测** 替代耗时的多轮微调。 | 在 **QNLI**、**RTE** 上实现 **75% / 42.8%** 更高的剪枝率且精度提升；在 **MRPC** 以 0.5 剪枝率取得 **+4.6** 分；在 **Xilinx Alveo U200** FPGA 上推理速度 **1.83×** 超过高端 Xeon CPU。 |
| **[10] Questions Are All You Need to Train a Dense Passage Retriever** | **Dense Passage Retrieval**（无监督） | **ART**（Autoencoding Retrieval with Text）：用 **问题→检索文档→重构问题** 的循环自动编码训练目标；不需要 **硬负例** 或 **标注问答对**。 | 在 **NQ、TriviaQA、WebQuestions** 等检索基准上仅用 **预训练语言模型** 初始化即可达到 **SOTA**，完整消除 **标注依赖**。 |
| **[8] PlanBench: An Extensible Benchmark for Evaluating Large Language Models on Planning and Reasoning about Change** | LLM **规划** 与 **变更推理** 能力评估 | 迁自 **International Planning Competition**，构建多域 **规划任务**（路径规划、资源调度等），配合 **可扩展的题库生成器**；评测包括 **计划生成、计划验证、计划修订** 等维度。 | 实验显示 **GPT‑3、ChatGPT、Claude** 等 SOTA LLM 在 **关键规划能力**（如 “最短路径”“资源约束”）仍明显落后于传统规划系统。 |
| **[11] BenchCLAMP: A Benchmark for Evaluating Language Models on Syntactic and Semantic Parsing** | **受约束的语义／句法解析** | 提供 **上下文无关文法 (CFG)** 定义的 **7+2** 数据集，支持 **prompt‑based** 与 **fine‑tuning** 两种评估方式；提供 **低/中/高资源** 划分。 | **Encoder‑Decoder** 模型（如 T5、BART）在 **约束解码** 下可匹配或超越 SOTA；展示 **约束生成** 对解析任务的重要性。 |

### 3. 方法细节  

- **AE‑BERT**：  
  1. **搜索空间**：对每一层的 **attention heads** 与 **FFN hidden units** 设定可剪枝的二进制 mask。  
  2. **评估函数**：在 **少量校验子集**（如 5 %）上快速评估 **子网精度‑推理时间** 的加权分数，使用 **贝叶斯优化** 找到最优 mask。  
  3. **一次性裁剪**：找到 mask 后直接 **裁剪** 生成子模型，无需再次微调。  

- **ART**：  
  1. **检索**：给定问题 q，使用 **文档 encoder** 检索 top‑k 文档 D。  
  2. **重构**：将 D 拼接后通过 **question decoder** 重建 q，使用 **交叉熵** 作为训练损失。  
  3. **负例**：无需显式负例；检索过程本身提供 **噪声文档**，形成自然的对比学习。  

- **PlanBench**：  
  1. **任务来源**：采用 **PDDL**（Planning Domain Definition Language）编码的标准规划问题，转换为自然语言描述。  
  2. **评测维度**：**Plan Generation**（输出完整行动序列），**Plan Verification**（判断序列是否合法），**Plan Adaptation**（对新约束的调整）。  

- **BenchCLAMP**：  
  1. 为每个数据集提供 **CFG**，在解码时强制模型只输出 **合法语法树**。  
  2. 通过 **constrained beam search** 实现高效约束生成，防止无效输出导致评测偏差。  

### 4. 趋势解读  

- **自动化压缩**
