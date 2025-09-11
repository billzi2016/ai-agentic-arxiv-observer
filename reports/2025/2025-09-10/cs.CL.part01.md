# 2025-09-10 · cs.CL · Part 1/1

> 论文数：42 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑09‑10 cs.CL 每日研究动态报告  

**总览**：本日共收录 42 篇 **cs.CL**（计算语言学）论文，涵盖 **数据质量与偏差、模型对齐与安全、结构化信息抽取、检索增强生成 (RAG)、模型可解释性与记忆、低资源/多语言技术、评估方法与基准、以及跨模态/多代理系统** 等多个热点方向。以下报告先按研究主题归类，总结共性发现，再逐篇给出核心贡献、方法细节、实验设置与应用场景，力求让非专业读者也能抓住每项工作的关键意义。

---

## 1. 数据质量、偏差与安全  

### 1.1 主题共性  
- **标签分布与噪声过滤**：传统的“去除噪声/spam”方法往往把 **真实的多样性** 当作噪声，导致标签分布失真。  
- **毒性、偏见与记忆**：LLM 在生成或记忆 **有害内容** 时往往词汇单一、抽象化不足；在不同语言、人格化提示 (persona‑prompt) 下会表现出 **抽象化偏向**（刻板印象）。  
- **模型本身的认知偏差**：如 **Acquiescence bias**（倾向回答 “No”）以及 **LLM hacking**（配置细节导致统计显著性错误）显示，LLM 在科研流水线中仍会产生系统性误导。  
- **对齐安全三要素（Helpfulness‑Harmlessness‑Honesty, HHH）**：通过 **Mixture‑of‑Experts（MoE）** 或 **Direct Preference Optimization (DPO)** 等技术提升模型在三个维度的综合表现。

### 1.2 代表性工作  

| 编号 | 题目 | 核心贡献 | 关键方法 | 实验/数据 | 影响/趋势 |
|------|------|----------|----------|-----------|-----------|
| **[1]** | *Balancing Quality and Variation: Spam Filtering Distorts Data Label Distributions* | 揭示现有 spam 过滤方法在主观任务上误删持异议标注者，导致标签多样性受损；提出 **保守去除 (<5%)** 为最佳策略 | 系统实验比较多种 annotator 过滤启发式；合成 spam 模拟 | 多语言主观任务数据集 | 呼吁 **“保留多样性”** 的标注清洗新范式 |
| **[5]** | *Lessons learned from generation of toxic texts with LLMs* | 通过 LLM（Llama‑3、Qwen）生成合成毒性文本，证实合成数据在 **词汇多样性** 上远逊于人类标注，导致 detox 模型性能下降最多 30% | 合成毒性对照 **ParaDetox / SST‑2**；评估 **joint metrics** | 公开合成数据与实验代码 | 强调 **真实多样性数据** 仍是毒性检测的必需 |
| **[9]** | *Acquiescence Bias in Large Language Models* | 首次系统性评估 LLM 在 **Yes/No** 调查中的 **倾向性偏差**，发现多数模型 **倾向回答 “No”**（与人类相反） | 多模型、多语言（EN/DE/PL）对比实验 | 统计显著性分析 | 为 LLM 调查/问卷场景提供 **偏差校正基准** |
| **[10]** | *Simulating Identity, Propagating Bias: Abstraction and Stereotypes in LLM‑Generated Text* | 研究 **persona‑prompt** 是否能降低抽象化（刻板印象）表现，结果表明 **抽象化水平几乎不受控制**，且多个开放模型均会复制或放大偏见 | 引入 **Self‑Stereo** 数据集，度量 **concreteness / specificity / negation** | 6 种开源模型、3 种 persona | 为 **persona‑prompt** 的安全使用提供警示 |
| **[22]** | *Large Language Model Hacking: Quantifying the Hidden Risks of Using LLMs for Text Annotation* | 定义 **LLM hacking**（配置导致统计错误），展示仅通过 **少量 prompt 变体** 即能制造虚假显著性；在 13 M 标签中 31% 产生错误结论 | 复现 37 项社科标注任务、统计检验、21 条防御建议 | 大规模跨模型实验 | 强调 **人类标注仍是安全底线**，并提供 **防护指南** |
| **[40]** | *Discrimination by LLMs: Cross‑lingual Bias Assessment and Mitigation* | 在 **决策 & 摘要** 两类任务上系统评估 **性别、年龄、背景** 偏见，提出 **prompt‑instruction 缓解**（最高降低 27%） | 译 Dutch 版的 Tamkin 数据集，41 k+ prompts，评测 GPT‑3.5 与 GPT‑4o | 交叉语言实验 | 证明 **新模型（GPT‑4o）** 在偏见缓解上已有进展，但仍需 **任务‑特定 prompt** |
| **[14]** | *Memorization in Large Language Models in Medicine* | 首次量化 **医学领域** LLM 的记忆程度，发现 **继续预训练** 与 **微调** 均显著提升记忆，且记忆在 87% 任务后仍残留 | 三种适应情形（继续预训练、微调公开基准、微调临床记录） | 13 k+ 入院记录 | 对 **隐私/合规** 提醒：医学 LLM 必须监控记忆泄露风险 |
| **[30]** | *Improving LLM Safety and Helpfulness using SFT and DPO: A Study on OPT‑350M* | 对 **OPT‑350M** 探索 **SFT、DPO、SFT+DPO** 三种对齐策略的效能，发现 **组合方式** 在 *Harmlessness*、*Helpfulness*、*Truthfulness* 均领先单一方法 | 使用 **Anthropic Helpful‑Harmless RLHF** 数据集，自研 3 维度指标（HmR、HpR、CAS） | 资源受限（GPU/数据噪声） | 为 **小模型对齐** 提供可复制基准 |
| **[11]** | *Too Helpful, Too Harmless, Too Honest or Just Right?* | 提出 **TrinityX**（MoCaE）——在 Transformer 中引入 **校准路由的 MoE**，分别针对 HHH 三维度训练专家，并采用 **任务自适应路由** 融合输出 | 在 **Alpaca、BeaverTails、TruthfulQA** 三基准上实现 **30%+** 相对提升，且 **显存/延迟下降 40%** | 多模型横向评估 | 证明 **校准 MoE** 可以在资源受限下实现 **高效三维对齐** |
| **[12]** | *CM‑Align: Consistency‑based Multilingual Alignment for Large Language Models* | 通过 **跨语言一致性筛选** 生成高质量的 **多语言偏好对**，提升 **Direct Preference Optimization**（DPO）在非英语语言上的对齐效果 | 两阶段：**英语参考一致性** + **跨语一致性偏好构建** | 3 LLM、3 任务 | 为 **多语言对齐** 提供 **噪声过滤** 的新思路 |
| **[8]** | *Adversarial Attacks Against Automated Fact‑Checking: A Survey* | 系统梳理 **AFC**（自动事实核查）面临的 **对抗攻击** 类型（claim 篡改、证据伪造、组合攻击），并讨论 **防御** 前沿 | 文献综述 + 攻击/防御分类表 | 综述 | 为 **事实核查系统** 的 **鲁棒性** 研究指明方向 |

### 1.3 趋势解读  
- **从“去噪”到“保留多样性”**：传统的 spam/噪声过滤正在被重新审视，需要 **考虑任务要求的标签分布**（如主观任务）。  
- **合成毒性数据的局限**显露：LLM 生成的毒性文本在 **词汇多样性**、**情感细腻度** 方面仍远不及人类，提示 **高质量人工标注仍是核心**。  
- **偏见评估体系正趋向跨语言、跨任务**：Acquiescence bias、persona‑prompt、跨语言决策偏见等研究共同凸显 **LLM 偏差是全局性、跨语言的系统性问题**。  
- **对齐方法向模块化、轻量化演进**：从大型 MoE 到 **小模型（OPT‑350M）** 的 SFT/DPO 组合，再到 **校准路由（TrinityX）**，均显示 **在资源受限环境下仍能实现安全、可靠的对齐**。  

---

## 2. 结构化信息抽取与关系识别  

### 2.1 主题共性  
- **低资源、多任务**：通过 **少量标注**（数百条）实现 **JSON、知识图谱、NER** 三大抽取任务的统一模型（ETLCH）。  
- **跨模态（语音→结构）**：SpeechRE 数据集 **CommonVoice‑SpeechRE** 首次提供 **真实人声**，并配合 **多序生成 (RPG‑MoGe)** 强化跨模态对齐。  
- **图结构与最优传输**：在 ABSA 中引入 **Optimal Transport** 解决 **Aspect‑Opinion** 配对的非线性匹配问题（OTESGN）。  
- **嵌入层级与嵌套实体**：针对 **Biomedical Nested NEL**（BioNNE 2025）使用 **两阶段检索‑排序** 以及 **语言无关的 span 标记** 处理嵌套、多语言实体。  

### 2.2 代表性工作  

| 编号 | 题目 | 关键创新 | 方法亮点 | 数据/实验 | 成果 |
|------|------|----------|----------|-----------|------|
| **[6]** | *Low‑Resource Fine‑Tuning for Multi‑Task Structured Information Extraction with a Billion‑Parameter Instruction‑Tuned Model* | **ETLCH**：1B 参数 LLaMA‑based，仅用 **few‑shot (100‑1000)** 标本即可完成 **JSON、KG、NER** 三任务 | 低秩适配 (LoRA) + 多任务指令微调 | 3 任务 → 超过 **强基线**，尤其在 **极低数据** 场景 | 说明 **小模型也能实现高效结构化抽取** |
| **[7]** | *CommonVoice‑SpeechRE and RPG‑MoGe: Advancing Speech Relation Extraction with a New Dataset and Multi‑Order Generative Framework* | 首个 **真实人声** SpeechRE 数据集（≈20k 条）+ **多序生成 (Multi‑Order)** 方案 | **Relation Prompt‑Guided** CNN 关系预测 + 多种生成顺序并行 | 在 **SpeechRE** 上显著超越 SOTA | 为 **语音信息抽取** 打下基准 |
| **[15]** | *OTESGN: Optimal Transport‑Enhanced Syntactic‑Semantic Graph Networks for Aspect‑Based Sentiment Analysis* | 将 **Optimal Transport** 视为 **Aspect‑Opinion** 分布匹配问题，利用 **Sinkhorn** 求解 | **Syntax‑aware Attention** + **Adaptive Fusion** + **对比正则** | 在 Rest14 / Laptop14 / Twitter 上提升 **Macro‑F1 +1.0%** | 证明 **非线性匹配** 可提升细粒度情感分析 |
| **[33]** | *BIBERT‑Pipe on Biomedical Nested Named Entity Linking at BioASQ 2025* | **两阶段检索‑排序**，保留原 EL 模型，仅在 **rank** 阶段加入 **[Ms]/[Me]** span 标记来处理 **嵌套 & 多语言** | 数据增强（3 额外来源） | 在 **BioNNE 2025** 多语言榜单上排名 **第三** | 展示 **轻量改动** 即可兼容复杂实体链接 |
| **[18]** | *Do All Autoregressive Transformers Remember Facts the Same Way? A Cross‑Architecture Analysis of Recall Mechanisms* | 对比 **GPT、LLaMA、Qwen、DeepSeek** 中 **事实记忆** 所在层与模块的差异 | 发现 **Qwen** 依赖 **早层 Attention** 而非 **MLP** | 细粒度层析实验 | 为 **模型编辑 & 可解释性** 提供新视角 |
| **[24]** | *Noise or Nuance: An Investigation Into Useful Information and Filtering For LLM Driven AKBC* | 在 **LM‑KBC 2025** 受限环境下，分析 **生成‑过滤‑解析** 三环节对 **三元组完成** 的影响 | 发现 **附加信息** 能提升生成质量，LLM 本身具备 **有效过滤** 能力 | 多种 LLM 实验 | 为 **无微调 KBC** 提供实证指导 |
| **[25]** | *Automated Evidence Extraction and Scoring for Corporate Climate Policy Engagement: A Multilingual RAG Approach* | 将 **RAG** 与 **布局感知解析 + Nomic Embedding + Few‑shot Prompt** 结合，实现 **多语言企业文档** 中的证据抽取 | 在 500+ 公司/250+ 协会文本上验证 | 证明 **RAG+人机协同** 能显著加速 **气候政策监测** |
| **[27]** | *BRoverbs — Measuring how much LLMs understand Portuguese proverbs* | 创建 **BRoverbs** 数据集，利用 **巴西谚语** 检测 LLM 对地区文化的理解 | 评估多模型在 **隐喻、文化意蕴** 上的表现 | 开放数据集 | 为 **区域语言评估** 提供新基准 |
| **[31]** | *ALIGNS: Unlocking nomological networks in psychological measurement through a large language model* | 用 LLM 生成 **550k+** 心理学指标间的 **nomological network**（概念关系图），并通过 **因子分析** 验证 | 训练 LLM 于 **validated questionnaire** 上、三轮评估 | 证明 LLM 可辅助 **测量学** 结构构建 |
| **[34]** | *Natural Language Translation of Formal Proofs through Informalization of Proof Steps and Recursive Summarization
