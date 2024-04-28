# 2024-04-27 · cs.CL · Part 1/1

> 论文数：28 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑04‑27 cs.CL 研究动态报告  
（共 28 篇论文）

## 1. 研究热点概览  

| 主题 | 涉及篇目 | 关键趋势 |
|------|----------|----------|
| **大语言模型（LLM）专属语料与跨语言持续预训练** | 1、5、6、7、9、10、12、14、20、22、27 | 构建高质量、规模更大的单语言语料（如日语、波兰语），并在已有英文 LLM 基础上通过 **continual pre‑training**、词表扩展或元学习提升目标语言的理解与生成能力。 |
| **模型规模、训练动态与词表优化** | 4、8、16、19 | 通过 **Temporal Scaling Law** 揭示训练过程中的损失演化；提出 **Scaffold‑BPE** 改进 BPE 频率失衡；利用 **Prompt‑Contrastive Learning**（PromptCL）提升短事件文本表征；探讨模块化/注意力桥在机器翻译中的通用性。 |
| **关系抽取（RE）与提示学习** | 6、7、9、15、23 | 大模型在 **in‑context learning（ICL）** 与 **meta‑learning（Micre）** 环境下显著缓解传统 RE 的长对话信息稀疏、示例检索困难等瓶颈；通过检索‑生成（Recall‑Retrieve‑Reason）进一步提升 ICL 效果。 |
| **医学/多模态生成与评估** | 2、3、11、13、17、18、25、28 | 用 LLM/MLLM 实现 **放射科报告生成、医疗影像‑文本预训练、跨模态情感识别**；引入自研评估指标（MRScore）或工具调用（Distill‑Retrieve‑Read）来降低幻觉并提升检索证据质量。 |
| **情感、情绪与多模态对话** | 13、14、21 | 采用 **State‑Space Models（Broad‑Mamba）** 与 **图谱频谱（GS‑MCC）** 解决长距离依赖与高低频信息不均；将 **语音情感**（arousal）作为外部信号注入 NMT，提高翻译自然度。 |
| **少样本学习与语言资源建设** | 10、12、15、23、24、26、27 | 构建波兰、乌克兰、德语等低资源语言基准；对 **few‑shot**、**zero‑shot**、**quality estimation**（kNN‑QE）进行系统评估，发现 **LLM‑ICL** 常优于传统微调。 |
| **工业与社会应用案例** | 22、27 | 在旅游行业客户需求分析、门诊分诊等实际业务场景中，对比开源与商用 LLM 的成本、可解释性与一致性表现。 |

> **总体趋势**：  
> 1️⃣ **语料质量** 成为提升特定语言 LLM 效能的首要手段；2️⃣ **检索增强** 与 **元学习** 被广泛用于弥补少数据领域的知识缺口；3️⃣ **评估方法** 正向自动化、LLM‑驱动（如 MRScore、kNN‑QE）迁移；4️⃣ **多模态** 与 **情感信息** 正在进入医学报告、机器翻译等传统单模任务；5️⃣ **可解释/安全**（毒性、阴谋论检测、文化偏见）仍是跨语言 NLP 必须面对的社会责任议题。

---

## 2. 大语言模型专属语料与跨语言持续预训练  

### 2.1 代表性工作  

| 论文 | 主要贡献 | 实验与效果 |
|------|----------|-----------|
| **[1] Building a Large Japanese Web Corpus for Large Language Models** | 从 **Common Crawl** 中抽取、清洗 21 次快照，得到 **312.1 B** 字（≈ 173 M 页），是当前公开日语语料的 **5–12 倍**。 | 在 Llama 2、Mistral、Mixtral 系列模型上继续预训练后，日语基准提升 **6.6–8.1 分**，其中 Llama 2‑13B 的提升最大。 |
| **[5] Continual Pre‑Training for Cross‑Lingual LLM Adaptation: Enhancing Japanese Language Capabilities** | 将 Llama 2 的词表扩展至全日文字符，构建 **Swallow**；在同一日语语料上 **continual pre‑training**，数据量至 **100 B token**。 | 日语任务（尤其 **QA**）性能随数据量单调提升，整体优于从零训练的日英双语模型；词表扩展对除 **summarization** 之外的任务无负面影响；加入平行语料提升翻译能力。 |
| **[10] Evaluation of Few‑Shot Learning for Classification Tasks in the Polish Language** | 搭建 **7 项波兰语分类任务** 的 few‑shot 基准；对 **GPT‑3.5/GPT‑4**、开源 **Mistral‑7B、Llama‑2‑13B** 等进行 **ICL** 与微调比较。 | ICL 表现最优，GPT‑4 达到 **最高**；但与全量微调的 **HerBERT‑large** 仍差 **14%**；在 **Polish‑continual‑pre‑trained**（Bielik‑7B、Trurl‑13B）模型上观察到显著提升。 |
| **[12] Toxicity Classification in Ukrainian** | 首次构建乌克兰语 **毒性识别** 数据集（翻译‑过滤‑众包三步），并评估 **跨语言迁移**（LLM Prompt、微调）效果。 | 实验展示 **Prompt‑based LLM** 与 **微调** 在缺少本地标注时均可作为可靠基线。 |

### 2.2 趋势与启示  

1. **规模化本地语料**：日本语料突破 300 B 字，为日语 LLM 提供了前所未有的训练材料；同理，波兰、乌克兰等语言正通过翻译＋众包弥补标注匮乏。  
2. **跨语言持续预训练**：在强大的英文基模型上直接扩词表、继续预训练，可在 **低成本** 下获得 **高质量** 的目标语言能力，尤其在 QA、问答、翻译等需要细粒度语言理解的任务上表现突出。  
3. **词表扩展的细微影响**：词表增大对多数任务无负面，唯一例外为 **summarization**（可能因词表膨胀导致生成偏好变化）。  
4. **少样本学习的上限**：即使最强的 LLM（GPT‑4）在 few‑shot 下仍难追赶专门微调的本地模型，提示工程与持续预训练仍是接近全量性能的可行路径。

---

## 3. 模型规模、训练动态与词表优化  

| 论文 | 核心创新 | 重要发现 |
|------|----------|----------|
| **[4] Temporal Scaling Law for Large Language Models** | 提出 **Temporal Scaling Law**：把测试损失拆解为每个 **token position** 的细粒度损失，建立 **动态双曲线** 预测训练步数对应的损失变化。 | 能在 **训练过程** 中直接预测最优超参（如数据混合比例），并揭示不同位置的学习速率差异，为调参提供“实时仪表”。 |
| **[8] Scaffold‑BPE** | 通过 **动态 Scaffold Token Removal**，在原始 BPE 合并过程中剔除低频 “脚手架” 词元，消除频率不平衡。 | 在 **语言模型** 与 **机器翻译** 两大基准上均实现 **一致提升**（BLEU / perplexity），且实现成本极低。 |
| **[16] PromptCL** | 将 **Prompt** 与 **Contrastive Learning** 结合：利用模板扩展短事件文本，使其更符合 PLM 的预训练分布；并加入 **SPO** 词序与 **EventMLM** 任务。 | 在 **事件抽取** 与 **时间序列** 关联任务上超越现有 SOTA，证实 **Prompt‑driven对齐** 能显著降低任务与预训练间的分布差异。 |
| **[19] I Have an Attention Bridge to Sell You** | 系统评估 **modular translation**（注意力桥）在不同预算下的性能，比较 **非模块化** 与 **模块化** 两大类。 | 发现 **非模块化** 在同等计算预算下往往 **不劣于**（甚至优于）模块化方案，提示模块化的 “小模型‑大模型” 期待仍需更多研究。 |

### 3.1 趋势解读  

- **训练过程可预测性**：Temporal Scaling Law 给出了 **微调/继续训练** 的理论依据，帮助研究者在大模型训练初期就评估是否值得继续投入算力。  
- **词表与分词的细节优化**：Scaffold‑BPE 证明即使是 **“微调”** 层面的分词改进，也能带来显著的下游提升，提示未来的中文/日文等高频子词组合仍有优化空间。  
- **Prompt 与对比学习的结合**：PromptCL 的成功说明 **任务特定的 Prompt** 能在对比学习阶段帮助模型捕获细粒度结构（如事件 SPO），为 **少样本事件理解** 提供新思路。  

---

## 4. 关系抽取（RE）与提示学习的元方法  

| 论文 | 方法概述 | 关键实验 |
|------|----------|----------|
| **[6] Empirical Analysis of Dialogue Relation Extraction with Large Language Models** | 对比 **专用 DRE 模型** 与 **LLM**（包括 proprietary 与 open‑source）在全对话 / 部分对话、few‑shot 与 full‑shot 场景的表现。 | LLM 随模型规模提升显著缓解 **长对话稀疏信息** 与 **partial‑dialogue** 性能下降；在 **inverse relations** 上提升有限，但在 **普通 relations** 上有大幅提升。 |
| **[7] Micre** | **Meta‑in‑context learning**：对 LLM 进行 **元训练**，在多种 RE 数据集上学习“在上下文中学习” 的能力；推理时无需参数更新或任务模板，仅靠少量示例。 | 在 **12 个公开 RE 数据集** 上的 **zero‑/few‑shot** 评测，Micre 与 **监督微调**、传统 ICL 基线相比，尤其在 **大模型**（>30B）上表现更好。 |
| **[9] Recall, Retrieve and Reason** | 引入 **检索‑生成** 框架：先 **distill** 本体知识生成 **实体对**，再从检索库取出最相关示例作为 **ICL demo**，并进行 **instruction tuning**。 | 在多种 LLM（包括 GPT‑3.5、Llama‑2）与 RE 数据集上，对 **sentence‑level RE** 达到 **SOTA** 或竞争水平，显著提升 **示例检索质量** 对 ICL 的贡献。 |
| **[15] From Languages to Geographies** | 虽不直接涉及 RE，却通过 **地理元数据** 揭示 **hate‑speech 数据集** 中的 **文化偏见**，对跨语言 RE 任务的公平性提供警示。 | 在 **English、Arabic、Spanish** 的 HS 数据集上发现 **geo‑cultural** 过度聚焦于少数国家，提示 RE 数据标注需考虑地理多样性。 |
| **[23] Detection of Conspiracy Theories Beyond Keyword Bias in German-Language Telegram** | 对比 **监督微调 BERT‑style** 与 **prompt‑based LLM（Llama‑2、GPT‑3.5/4）** 在 **德语阴谋论检测** 上的 zero‑/few‑shot 能力。 | GPT‑4 的 **zero‑shot** F1≈0.8 与微调模型相当，且在 **时间迁移**（新数据）上保持 **≈0.7**，证明 **prompt‑based LLM** 在低资源、无关键词过滤的场景中具备实用性。 |

### 4.1 综合洞察  

1. **规模 vs. 任务特化**：随着模型参数增大，LLM 在 DRE 中自动捕获长对话信息的能力显著提升，甚至可以 **取代专门的结构化模型**。  
2. **元学习提升 ICL**：Micre 的 **meta‑training** 通过在多 RE 数据集上“学习学习”，使模型在 **全新 RE 任务** 上只需少量示例即可快速适配。  
3. **检索增强的 ICL**：Recall‑Retrieve‑Reason 通过 **知识蒸馏 + 语义检索** 提供更高质量的示例，证明 **“好示例=好表现”** 在 RE 中仍是瓶颈。  
4. **公平性与偏见**：从 **文化/地理偏差** 出发的研究提醒，RE 与 hate‑speech 数据的收集必须注意 **语言与地域的多样性**，否则模型会复制已有的偏见。  

---

## 5. 医学与多模态生成：从放射报告到情绪识别  

### 5.1 报告生成与评估  

| 论文 | 任务 | 创新点 | 实验结果 |
|------|------|--------|----------|
| **[2] MRScore** | 自动评估 **放射报告生成** | 用 **GPT** 生成多质量报告，配对 **accept/reject** 训练 LLM 预测 **reward**（MRScore），并通过放射科医师验证 | 与 **BLEU/ROUGE** 等传统指标相比，MRScore 与人工评审的 **相关系数更高**，在模型挑选上表现更优。 |
| **[18] SERPENT‑VLM** | **放射报告生成（R2Gen）** | 引入 **自我精炼（self‑refining）** 损失：对比图像全局表示与已生成文本的上下文表示，配合 Causal LM 目标 | 在 **IU X‑ray** 与 **ROCO** 上刷新 SOTA，且对 **噪声图像** 具鲁棒性。 |
| **[25] MediFact at MEDIQA‑CORR 2024** | 临床笔记 **单词错误纠正** | 结合 **抽取式 + 生成式 QA** 双模型 Ensemble，加入 **领域特征工程** 与 **专家规则** | 在 MEDIQA‑CORR 赛题中取得最高分，突显 **人机协同** 在医学文本纠错中的必要性。 |
| **[28] MediFact at MEDIQA‑M3G 2024** | **皮肤科多语言多模态 QA** | 采用 **VGG16‑CNN‑SVM** 提取视觉特征，结合
