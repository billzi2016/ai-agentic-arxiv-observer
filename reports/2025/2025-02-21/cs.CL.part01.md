# 2025-02-21 · cs.CL · Part 1/1

> 论文数：78 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑02‑21 cs.CL 研究动态报告  

> **报告撰写原则**  
> - 完全依据论文摘要，杜绝任何未出现的推断。  
> - 专有名词、模型、数据集、方法名称均保留英文原形。  
> - 结构化呈现：热点方向 → 代表性工作 → 方法亮点 → 趋势洞察。  
> - 每篇论文均给出核心贡献、技术要点、任务场景及实验对象（若摘要中有给出）。  

---

## 一、热点方向概览  

| 方向 | 主要关注点 | 关键技术/数据集 | 代表性论文（编号） |
|------|------------|-----------------|--------------------|
| **1️⃣ 社会感知与多模态推理** | 多模态模型在社交交互中的细粒度推理、外部知识融合 | SOCIAL GENOME 基准、SpeechLM、Retrieval‑Augmented Speech Recognition、MLLM 安全卸载 | 1, 13, 17, 65 |
| **2️⃣ 链式思考（CoT）与推理能力的规模/微调分析** | 参数规模阈值、示例组织、推理链的效率与可解释性 | 1.6 B 阈值、Chain‑of‑Rank、Stepwise Informativeness、Curriculum ICL、CoG | 2‑4, 22, 27, 44, 69 |
| **3️⃣ 检索增强生成（RAG）在特定领域的落地** | 通过外部文档提升答案准确性、降低模型内部记忆冲突 | Domain‑specific RAG、ParamMute、RAG‑for‑speech、MMRAG、CVE‑LLM、Pub‑Guard‑LLM | 4, 17, 40, 72, 70, 33 |
| **4️⃣ 可解释性、偏见与安全** | 推理过程可解释、社会偏见检测、对抗/越狱防御 | Attention Maps、Explanations via SAEs、ADBP、SafeInt、Bias Detection in MLMs、Do LLMs make mistakes like students? | 2, 26, 42, 46, 47, 5 |
| **5️⃣ 新基准与数据集建设** | 为细分任务提供大规模、细粒度标注的资源 | SOCIAL GENOME、HiFi‑KPI、MultiSynFact、KoNET、MHQA、C2EC、mStyleDistance、Detecting Future‑related Contexts、Extreme Speech (Indian) | 1, 28, 31, 32, 30, 18, 9, 21, 8 |
| **6️⃣ 高效推理与模型压缩** | 通过硬件协同、稀疏/量化、KV‑Cache 复用等降低算力/显存需求 | LightMamba、TETRIS、Round Attention、KVLink、Probe Pruning、Sparse Random Parameter Adaptation、R³Mem、LightThinker、AttentionEngine | 15, 11, 20, 76, 52, 74, 73, 44, 25 |
| **7️⃣ 多语言与跨语言对齐** | 探索 LLM 在非英语语言上的表现差异、对齐机制 | mStyleDistance、Do Multilingual LLMs Think In English?、Steering into New Embedding Spaces、LaTIM、Multilingual Fact‑Checking | 9, 48, 54, 50, 31 |
| **8️⃣ 应用深化：医学、代码、创意写作等** | 将 LLM 技术迁移到医疗问答、代码检索、小说生成、抑郁症模拟等 | MHQA、MMRAG、CSTRL、MutaGReP、WriterAgent、Eeyore、AutoMedPrompt | 30, 72, 78, 63, 51, 77, 71 |

---

## 二、方向细分与代表性工作  

### 1️⃣ 社会感知与多模态推理  

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 任务/实验场景 |
|------|----------|----------|----------|----------------|
| **1** | **Social Genome: Grounded Social Reasoning Abilities of Multimodal Models** | 首个细粒度“社会推理”基准，提供 272 条视频 + 1 486 条人类标注推理轨迹（总计 5 777 步），明确视觉、语言、声学线索与外部知识的关联。 | 1）构建 **SOCIAL GENOME**；2）提出针对推理轨迹的 **语义与结构指标**；3）对现有多模态模型进行基准评测，发现显著性能缺口。 | 多模态模型（视觉‑语言‑语音）在社交情境下的解释性推理能力评估。 |
| **13** | **ESPnet‑SpeechLM: An Open Speech Language Model Toolkit** | 开源工具箱把 **SpeechLM** 统一为 “序列建模” 框架，支持从数据预处理到预训练再到任务评估的全链路。 | 可配置的 **task template + 参数化模块**，提供 1.7 B 参数模型在多模态（文本+语音）上预训练示例。 | 支持 **语音‑语言** 联合建模，便于后续在 **RAG‑for‑speech**（论文 17）等任务中快速原型。 |
| **17** | **Retrieval‑Augmented Speech Recognition Approach for Domain Challenges** | 将 **RAG** 思想迁移到 **ASR**：在推理阶段以检索得到的领域文档帮助 LLM 解码，实现 **CSJ** 数据集上 SOTA，且不依赖大量领域标注数据。 | 1）LLM 通过 **prompt‑driven** 使用外部文本信息；2）不在训练阶段加入领域数据，仅在推理时检索。 | 解决 **domain‑mismatch** 的语音识别场景（医疗、法律等保密领域）。 |
| **65** | **Modality‑Aware Neuron Pruning for Unlearning in Multimodal Large Language Models** | 针对 **MLLM** 的隐私泄露风险，提出 **MANU**：先对不同模态（视觉、文本）中对“忘记数据”贡献最大的神经元进行重要性评估，再进行选择性剪枝。 | 两阶段：① **重要神经元选择**（跨模态相关度）；② **有选择的剪枝**，保持整体效能。 | 多模态模型在 **隐私卸载**（unlearning）场景下实现 **安全且高效** 的知识删除。 |

**共性**：均围绕 **多模态信息的外部知识融合** 与 **可解释/安全推理**。  
**差异**：1 提供基准并量化推理质量；13 提供全套开发工具链；17 将检索增强概念搬到 **ASR**；65 聚焦 **知识卸载**（unlearning）而非推理提升。  

### 2️⃣ 链式思考（CoT）与推理能力的规模/微调分析  

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 实验对象 |
|------|----------|----------|----------|----------|
| **2** | **Unveiling Reasoning Thresholds in Language Models** | 发现 **≈1.6 B** 参数是 CoT 推理成功的临界点；对 **GPT‑2、SmolLM2、OpenELM、TinyLlama、Stable‑LM、Gemma 2** 做系统评测。 | 1）在 **commonsense** 与 **deductive** 任务上比较不同规模模型；2）Fine‑tune 少量示例可显著提升 sub‑threshold 模型；3）Attention‑map 分析揭示成功 CoT 与 **后续 token‑level attention** 的关联。 | 推理任务（多选题、证明、反证） |
| **3** | **CoT‑ICL Lab: A Synthetic Framework for Studying Chain‑of‑Thought Learning from In‑Context Demonstrations** | **CoT‑ICL Lab**：可 synthetically 控制 **因果结构** 与 **token 处理函数** 的复杂度，系统评估 **ICL‑CoT** 在不同模型深度/规模下的表现。 | 1）生成 **synthetic tokenized datasets**；2）发现 **模型深度** 对 **有限示例** 的 CoT 利用更关键；3）多样性受限的 token 处理函数有助于学习因果结构。 | Decoder‑only Transformer（最高 700 M 参数） |
| **4** | **Chain‑of‑Rank: Enhancing Large Language Models for Domain‑Specific RAG in Edge Device** | 将传统 **CoT** 替换为 **CoR**（Rank‑based），仅对外部文档进行 **可靠性排序**，大幅降低计算成本，适用于 **edge device** 小模型。 | 1）**Ranking** 替代 **step‑by‑step reasoning**；2）在多项 **RAG** 基准上取得 SOTA。 | 小规模 LLM（edge）+ domain‑specific RAG |
| **22** | **Stepwise Informativeness Search for Efficient and Effective LLM Reasoning** | 在推理时通过 **树搜索 + 两种选择启发式**（grounding‑guided、novelty‑guided）主动引用 “被低利用” 的前置步骤，降低冗余并提升准确率。 | 1）**自‑grounding**：强制模型在生成新步骤前先显式引用旧步骤；2）**信息性搜索** 在 **推理树** 中挑选最具信息量的分支。 | 四个公认推理数据集 |
| **27** | **Problem‑Solving Logic Guided Curriculum ICL for LLMs Complex Reasoning** | 基于 **BREAK** 数据集构建 **Problem‑Solving Logic Instruction Set**，先挑选逻辑对应的示例，再按照 **从易到难** 的课程顺序排列 ICL 示例。 | 1）利用 **逻辑难度**（步骤数量）进行排序；2）示例选择 **基于逻辑分析** 而非表面特征。 | 多个推理基准（显著提升 ICL 效率） |
| **44** | **LightThinker: Thinking Step‑by‑Step Compression** | 通过在推理过程中 **压缩** 中间思考步骤为 **gist tokens**，并在生成时 **丢弃** 原始链，显著降低上下文窗口占用。 | 1）训练模型学习 **何时何地压缩**；2）**Dependency (Dep) Metric** 衡量压缩程度对历史依赖的影响。 | 四个推理数据集 + 两个模型 |
| **69** | **Improving Consistency in Large Language Models through Chain of Guidance** | 引入 **Chain‑of‑Guidance (CoG)**，多步提示引导模型生成 **语义一致** 的答案；利用 **synthetic consistency pairs** 进行微调。 | 1）**多轮引导** 生成；2）微调后 **一致性提升两倍**，并在未见数据上保持泛化。 | 闭卷 QA（question‑answer）任务 |

**共性**：全部聚焦 **如何让小模型或有限示例更好地利用 CoT**；从 **规模阈值**（2）到 **结构约束**（3）再到 **示例排序**（27）以及 **推理压缩**（44）等多角度提升效率与准确度。  
**差异**：  
- 2 基于 **实证阈值** 与 **Attention 解释**；  
- 3 提供 **synthetic** 实验平台，实现可控因果分析；  
- 4 提出 **ranking‑instead‑reasoning** 方案，专为 **边缘设备** 而设；  
- 22 加入 **信息性搜索** 与 **自‑grounding**，强调 **信息利用率**；  
- 27 把 **curriculum learning** 融入 ICL 示例选取；  
- 44 强调 **内存压缩**，兼顾 **推理速度**；  
- 69 关注 **答案一致性**，通过 **CoG** 提升用户信任。  

### 3️⃣ 检索增强生成（RAG）在特定领域的落地  

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 应用/实验 |
|------|----------|----------|----------|-----------|
| **4** | **Chain‑of‑Rank** | 将 **CoT** 替换为 **文档可靠性排序**，显著降低计算开销，适配 **edge device**。 | 稳定排序 + 简化推理 | 多领域 RAG 基准（SOTA） |
| **17** | **Retrieval‑Augmented Speech Recognition** | 首次把 **RAG** 思想真正搬到 **ASR** 推理阶段，使用 **LLM‑based decoder** 按提示消费检索文档。 | 仅在推理时加入外部文本 | CSJ 数据集（SOTA） |
| **40** | **ParamMute** | 发现 **内部 FFN** 激活是 **不忠实** 生成的根源，提出 **FFN‑Suppression** 抑制这些网络单元，让模型更依赖检索到的证据。 | 1）定位 “unfaithful” FFNs；2）在推理时 **mute** 这些层；3）新基准 **CoFaithfulQA** 用于评估。 | 多项 RAG 任务、ConFiQA |
| **72** | **MMRAG** | 四种检索模式（Random、Top、Diversity、Class）在 **Biomedical** ICL 中系统比较，展示 **Top + Diversity** 可把 F1 提升 26%（DDI 任务）。 | 多模检索 + LLM 生成 | NER/RE/TC 三大任务，Llama2‑7B / Llama3‑8B |
| **70** | **CVE‑LLM** | 用 LLM 学习 **ontology‑augmented** 漏洞评估，支持 **无再训练** 的跨产品漏洞推理。 | 将 **Cybersecurity ontology**
