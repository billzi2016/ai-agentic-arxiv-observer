# 2024-08-26 · cs.CL · Part 1/1

> 论文数：31 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑08‑26 cs.CL 每日研究动态报告  

**报告结构**  
1. 热点方向概览  
2. 代表性工作（按研究主题归类）  
3. 新颖方法与技术细节  
4. 值得关注的趋势与未来展望  
5. 关键术语与模型速查（附录）  

---

## 1. 热点方向概览  

| 方向 | 关键议题 | 主要贡献 |
|------|----------|----------|
| **LLM 在专业垂直领域的落地** | 桥梁设计、核能安全、医学对话、抑郁诊断、低资源语音识别、专利概念生成等 | 构建领域专用 QA 系统、合成噪声对话、基于链式思考提升诊断精度、跨语言微调等 |
| **LLM 评估、鲁棒性与安全** | 对抗攻击可迁移性、数据污染检测、提示不稳定、空间推理基准、主观任务校准等 | 提出 TF‑Attack、LogProber、Prompt‑Instability‑Mitigation、Multi‑Task Spatial Benchmark、Crowd‑Calibrator |
| **提示工程与少样本学习** | Chain‑of‑Thought、In‑Context Learning（ICL）优化、跨提示微调、Parameter‑Efficient Fine‑Tuning（PEFT） | FocusICL、Cross‑Prompt Pre‑Finetuning、ID³ 动态参数解锁、CoT 在 PHQ‑8 评分等 |
| **数据合成与自监督增强** | 伪标签、LLM 生成噪声对话、对比学习子空间、语料自监督等 | 多模型伪标注框架、MEDSAGE 合成 ASR‑噪声、Subspace Contrastive Learning（SCL） |
| **多语言与公平性** | AAVE 与 MAE 识别差距、语言‑针对剪枝校准、不同语言的 NLG 可预测性 | SSL 语音模型在 AAVE 上的偏差、跨语言剪枝实验、Spanish vs English causal/非因果 NLG |
| **效率、部署与边缘计算** | 参数高效微调、激活稀疏、模型压缩、在设备运行 | TEAL 训练‑免费激活稀疏、On‑Device LLM 综述、ID³ 计算节约等 |

> **对非专业读者的科普说明**  
- **LLM**：大规模语言模型，能够理解和生成自然语言。  
- **Fine‑tuning**：在已有模型基础上，用特定任务的数据进行再训练。  
- **PEFT**：只调节模型一小部分参数，以降低计算成本。  
- **Chain‑of‑Thought (CoT)**：让模型在给出答案前先“思考”一步步推理过程。  
- **RAG**：检索增强生成，先检索外部文档，再让模型基于检索结果生成回答。  

---

## 2. 代表性工作（按研究主题归类）

### 2.1 LLM 在专业垂直领域的应用  

| 编号 | 论文标题 | 研究任务 | 方法核心 | 实验/结果要点 |
|------|----------|----------|----------|----------------|
| **[1]** | Question answering system of bridge design specification based on large language model | 从桥梁设计规范文档中抽取答案 | 对 BERT 进行**全量微调**、**参数高效微调**和**从零自建模型**三种方案；使用 TensorFlow/Keras，预测答案在文本中的起止位置 | 全量微调在训练、验证、测试三集合上均达 **100%** 正确率；参数高效微调与自建模型在测试集上表现欠佳，泛化需提升 |
| **[28]** | Evaluating ChatGPT on Nuclear Domain-Specific Data | 核能领域问答 | 对比 **直接使用 ChatGPT** 与 **RAG**（检索增强）两种方式 | RAG 在 **人机双重评估** 中显著提升答案正确性，证明检索增强对高可靠性领域的必要性 |
| **[29]** | Classification of Safety Events at Nuclear Sites using Large Language Models | 将核电站的 Station Condition Records（SCR）划分为安全/非安全 | 采用 LLM 进行 **few‑shot Prompt** 分类；尝试多种 Prompt 变体；加入 **数值评分机制** 提供更细粒度判定 | 实验表明 Prompt 设计对分类决策有明显影响，数值评分可提升灵活性 |
| **[23]** | Improving Clinical Note Generation from Complex Doctor‑Patient Conversation | 根据医生‑患者对话自动生成临床病历 | 构建 **CliniKnote** 数据集（1200 条对话＋完整笔记）<br>提出 **K‑SOAP**（Keyword+SOAP）结构<br>使用 LLM（多模型）进行端到端生成并作基准 | 在 **效率与生成质量** 上均超越传统微调方法，展示大模型在医学文档自动化的潜力 |
| **[19]** | MEDSAGE: Enhancing Robustness of Medical Dialogue Summarization to ASR Errors with LLM‑generated Synthetic Dialogues | 医疗对话摘要在 ASR 错误下的鲁棒性 | 利用 LLM **in‑context learning** 生成 **ASR‑噪声**（模拟错误）<br>将合成噪声数据加入训练 | 加入合成噪声后摘要模型对真实 ASR 错误的容忍度显著提升 |
| **[6]** | Enhancing Depression Diagnosis with Chain‑of‑Thought Prompting | 使用 AI 评估 PHQ‑8 抑郁评分 | 在 LLM 推理前加入 **CoT Prompt**，让模型逐步解释评分依据 | CoT 使得模型预测的 PHQ‑8 分数与真实分数的 **平均误差显著降低** |
| **[5]** | Empowering Low‑Resource Language ASR via Large‑Scale Pseudo Labeling | 通过伪标签提升低资源语言（印地语）ASR | **多模型投票 + 评估器** 过滤的伪标签管线；构建 **IndicYT**（YouTube 多类音频）基准 | 伪标签数据与原数据合并后 **WER 大幅下降**，且对外部领域不产生负面影响 |
| **[30]** | Large Language Model for Patent Concept Generation | 为专利/概念生成提供 LLM 支持 | **PatentGPT**：<br>① 知识注入预训练 (KPT) <br>② 领域监督微调 (SFT) <br>③ 人类反馈强化学习 (RLHF) | 在专利相关基准上显著超越现有最先进模型，展示 LLM 在创新创意的可行性 |

### 2.2 LLM 评估、鲁棒性与安全  

| 编号 | 论文标题 | 关注点 | 方法亮点 | 关键发现 |
|------|----------|--------|----------|-----------|
| **[3]** | TF‑Attack: Transferable and Fast Adversarial Attacks on Large Language Models | 对抗攻击的 **可迁移性** 与 **执行效率** | 使用 **第三方 LLM** 识别句子关键单元，实现 **Importance Level** 并行替换 | 在 6 大基准上 **转移率提升**，速度提升 **最高 20×** |
| **[16]** | LogProber: Disentangling confidence from contamination in LLM responses | **数据泄漏（contamination）** 检测 | 关注 **问题熟悉度** 而非答案，提供 **黑盒检测** 算法 | 与已有方法对比，能在某些泄漏情况下保持检测能力，亦暴露其局限 |
| **[24]** | Surprisingly Fragile: Assessing and Addressing Prompt Instability in Multimodal Foundation Models | **多模态模型**（如 OFASys）对微小提示变化的脆弱性 | 生成 **grounded prompt perturbations**，基于文本/模态相似度过滤后再 **增量训练** | 重训练后对各类扰动均表现更稳，提示不稳定性可通过数据增强显著缓解 |
| **[20]** | Evaluating Large Language Models on Spatial Tasks: A Multi‑Task Benchmarking Study | **空间推理** 能力评估 | 构建 12 种空间任务数据集；零-shot与 **prompt‑tuning** 两阶段测试 | **gpt‑4o** 零 shot 最高 **71.3%**，CoT 提升 **gpt‑4o** 在路径规划任务从 12.4%→87.5% |
| **[15]** | Claim Verification in the Age of Large Language Models: A Survey | **事实/声明核查** 综述 | 梳理 **检索、提示、微调** 三大模块；列举主流 **RAG** 方法与公开数据集 | 明确 LLM‑RAG 成为当前趋势，指出评估框架的标准化需求 |
| **[9]** | Crowd‑Calibrator: Can Annotator Disagreement Inform Calibration in Subjective Tasks? | **主观任务**（如仇恨言论）校准 | 通过 **标注者分歧** 估计模型置信度，决定是否 **放弃** 预测 | 在仇恨言论检测和 NLI 上表现 **媲美或优于** 现有选择性预测基线，展示“人类不确定性”可被模型利用 |
| **[17]** | Probing Causality Manipulation of Large Language Models | LLM 对 **因果关系** 的理解 | 使用 **RAG + ICL** 在因果分类任务上提供不同“shortcut”进行探测 | LLM 能识别实体与直接因果，但缺乏专门的因果认知，仍靠全局语义推断 |
| **[21]** | Explicit Inductive Inference using Large Language Models | **归纳推理** 中的 **attestation bias**（倾向使用真假标签） | 将 **前提→多样化陈述** 转化为多条蕴含查询，再聚合答案 | 在方向性谓词蕴含基准上显著提升性能，减弱标签偏倚影响 |
| **[13]** | Predictability and Causality in Spanish and English Natural Language Generation | **语言差异** 对 NLG 生成策略的影响 | 引入 **因果/非因果上下文条件熵** 指标；对比 **decoder‑only** 与 **双向** Transformer | 西班牙语在非因果上下文更可预测，推荐使用 **双向模型**；英语则更适合 **因果模型** |
| **[12]** | Self‑supervised Speech Representations Still Struggle with African American Vernacular English | **方言公平性** 在 SSL 语音模型中的表现 | 在 **wav2vec 2.0、HuBERT、WavLM、XLS‑R** 四模型上做 **zero‑shot ASR** 比较 AAVE 与 MAE | 所有模型在 AAVE 上的 **WER** 显著更高，说明自监督预训练仍难弥合方言差距 |
| **[18]** | On the Limitations of Language Targeted Pruning: Investigating the Calibration Language Impact in Multilingual LLM Pruning | **多语言模型剪枝** 的语言依赖性 | 系统评估 **目标语言校准** 与 **英语校准** 对 **perplexity、下游任务** 的影响；分析 **掩码、子空间、神经元** 变化 | 目标语言校准能保持 **困惑度**，但对下游任务提升有限，表明剪枝仍丧失 **语言‑无关** 的细粒度知识 |
| **[26]** | Training‑Free Activation Sparsity in Large Language Models | **激活稀疏** 以加速推理 | **TEAL**：对所有层的隐藏状态做 **幅度阈值稀疏**（40‑50%），无需再训练 | 在 Llama‑2/3、Mistral 系列上保持性能，实际 **解码速度提升 1.5‑1.8×**，兼容量化 |

### 2.3 提示工程与少样本学习  

| 编号 | 论文标题 | 目标 | 方法创新 | 实验结论 |
|------|----------|------|----------|----------|
| **[4]** | Focused Large Language Models are Stable Many‑Shot Learners | 解决 **大量示例** 下 ICL 注意力分散问题 | **FocusICL**：① token 级 triviality filtering；② 层级注意力聚焦；③ 基于 **perplexity** 的超参数搜索 | 在多示例设置上 **平均提升 5.2%**，且对 **示例数量** 更稳健 |
| **[2]** | Reducing the Cost: Cross‑Prompt Pre‑Finetuning for Short Answer Scoring | 降低 **短答案评分**（SAS）新 Prompt 的标注成本 | 两阶段：① 在已有 Rubric/答案上训练；② 用 **key‑phrases** 进行 **跨 Prompt 微调** | 在训练数据稀缺时，跨 Prompt 微调显著提升得分准确率，验证了 **任务通用属性** 的重要性 |
| **[22]** | Step‑by‑Step Unmasking for Parameter‑Efficient Fine‑tuning of Large Language Models | 改进 **PEFT** 的参数选择动态性 | **ID³**：实时计算参数重要度、动态 **unmask**，在 **探索‑利用** 之间平衡 | 在 16 项任务上比固定‑mask PEFT **提高性能**，且梯度更新次数减半，算力需求下降 |
| **[11]** | DSTI at LLMs4OL 2024 Task A: Intrinsic versus extrinsic knowledge for type classification | 比较 **内在（模型预训练）** 与 **外部（语义塔）** 知识在本体学习中的作用 | 引入 **semantic towers**（外部结构化知识）与 LLM 微调的 **intrinsic** 知识对比 | 在 **性能‑可解释性** 上存在权衡，外部知识提升语义 grounding，内在知识提升原始准确度 |
| **[31]** | Examining Independence in Ensemble Sentiment Analysis: A Study on the Limits of Large Language Models Using the Condorcet Jury Theorem | 探索 **模型独立性** 对集成投票的影响 | 采用 **Condorcet Jury Theorem** 进行多数投票实验；比较 LLM 与传统 NLP 模型 | 大模型之间缺乏独立性，投票提升有限，暗示单纯增大模型规模不一定提升集体决策 |

### 2.4 数据合成、对比学习与自监督  

| 编号 | 论文标题 | 数据/表示创新 | 方法要点 | 成效 |
|------|----------|---------------|----------|------|
| **[7]** | Contrastive Learning Subspace for Text Clustering | **子空间对比学习
