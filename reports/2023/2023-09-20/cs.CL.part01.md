# 2023-09-20 · cs.CL · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑09‑20 cs.CL 研究动态报告  

本文对当日 arXiv 中 **cs.CL**（计算语言学）类别的 45 篇论文进行梳理，围绕 **大模型、提示/链式推理、多模态/语音、数据资源与评估、垂直应用** 四大热点展开概括，并对每篇工作给出核心贡献、技术要点、实验设置与主要结果的完整描述。报告面向 **非专业读者**，在保留所有专有名词（模型名、数据集等）原文的前提下，以通俗语言解释其意义。

---

## 1. 热点方向概览

| 方向 | 关键驱动 | 代表性工作 |
|------|----------|------------|
| **① 大语言模型 (LLM) 与提示/链式推理** | 参数规模、零/少样本能力、可调式提示 (prompt) 与多任务学习 | [1]、[3]、[7]、[9]、[13]、[15]、[17]、[35]、[41] |
| **② 多模态 & 语音/视频翻译** | 将视觉、语音、文本统一建模，以实现端到端交互或翻译 | [1]、[5]、[18]、[26]、[28]、[30]、[32]、[33]、[39] |
| **③ 数据集、基准与评估方法** | 语言、跨语言、结构化数据的标注短缺需要新资源；评估从机器翻译到事实性错误全覆盖 | [5]、[8]、[10]、[22]、[27]、[36]、[42] |
| **④ 任务创新（CoT、MTA、自动提示、任务分段）** | 通过结构化思考、适配层或自动化提示提升模型对复杂任务的适应性 | [2]、[4]、[7]、[11]、[12]、[14]、[20]、[24]、[34] |
| **⑤ 鲁棒性、可解释性与安全** | 对抗扰动、模型幻觉、解释生成的可控性 | [15]、[35]、[34]、[40] |
| **⑥ 垂直行业落地** | 医疗、法律、新闻、社交、教育、政治舆情等 | [6]、[23]、[25]、[29]、[41]、[45] |

> **总体趋势**：LLM 已从“单一文本生成”向 **多模态、端到端、可解释** 方向渗透；与此同时，**任务特化的数据集** 与 **评估框架** 成为推动方法创新的关键基石。

---

## 2. 代表性工作细览

### 2.1 大语言模型的统一建模与提示技术

| 编号 | 核心贡献 | 方法要点 | 实验/结果 |
|------|----------|----------|-----------|
| **[1] Towards Joint Modeling of Dialogue Response and Speech Synthesis based on Large Language Model** | 首次探索使用 LLM 同时生成对话文本与其朗读的韵律特征，提出“思考怎么说、思考怎么说话”统一框架。 | ① 将 **prosodic structure (音调、重音)** 预测任务转化为 LLM 的序列标注；② 采用统一编码把 **对话回复** 与 **语言学特征** 共同输入 LLM。 | 在 **prosodic 结构预测** 上实现可比传统前端 TTS 模型的性能；在 **对话+音系联合** 实验中，LLM‑based 方法显著优于传统 cascade pipeline。 |
| **[3] Making Small Language Models Better Multi-task Learners with Mixture-of-Task-Adapters** | 提出 **Mixture‑of‑Task‑Adapters (MTA)**，在 <1B 参数的小模型上实现多任务学习，兼顾任务间共享与专属性。 | - 在 Transformer 每层插入任务专属 Adapter；- 采用 **两阶段训练**：先独立任务适配，后共享协同微调。 | 在 10+ NLP 任务上，MTA‑augmented 小模型的 **平均分提升 3‑5%**，且 FLOPs 仍保持低于 1B‑scale LLM。 |
| **[7] Design of Chain-of-Thought in Math Problem Solving** | 系统对比 **自然语言 CoT** 与 **程序化 CoT**（不同编码方式的代码），并探讨 **Python 与 Wolfram** 两种语言的差异。 | - 四类 CoT：自然语言、self‑describing program、comment‑describing program、non‑describing program。<br> - 采用 **30B 参数模型** 进行实验。 | **Program‑CoT**（尤其 self‑describing）在 GSM8K、MATHQA、SVAMP 上显著超越自然语言 CoT，提升 **BLEU/Accuracy** 超过 10%；Python 程序表现优于 Wolfram。 |
| **[9] UniPCM: Universal Pre-trained Conversation Model with Task‑aware Automatic Prompt** | 利用 **Task‑based Automatic Prompt (TAP)** 自动生成高质量提示，构建覆盖 **122 数据集、15 类对话任务** 的大规模预训练对话模型。 | - TAP 通过任务描述自动生成 prompt，质量媲美 crowdsourcing。<br> - 预训练时混合 122 数据集，实现 **任务无关** 的统一表示。 | 在 9 项任务上刷新 **SOTA**；低资源场景（<1% 数据）仍保持 **+5‑10%** 提升；对 **输入 prompt 的鲁棒性** 大幅提升。 |
| **[15] Are Large Language Models Really Robust to Word‑Level Perturbations?** | 提出基于 **Reward Model 的长对话鲁棒性评估框架 TREvaL**，突破单词/字符层面的粗糙测评。 | - 用 **预训练 reward model** 检测模型对 **开放式长对话** 的合理性；<br> - 对 **微调 (SFT、RLHF)** 前后模型进行对比。 | 实验表明：常见 **同义词替换、拼写错误** 可显著降低 **TREvaL** 得分；惊人发现 **微调后鲁棒性下降**，提示安全调优仍是挑战。 |
| **[17] OpenChat: Advancing Open‑source Language Models with Mixed‑Quality Data** | 引入 **Conditioned‑RLFT (C‑RLFT)**，把混合质量的 SFT 数据分成 **“专家”和“次优”** 两类，视为粗粒度奖励标签，学习条件化策略。 | - C‑RLFT 实际上是 **单阶段监督学习**，不需 RL 采样，训练成本低。 | 在 13B 规模的 **OpenChat‑13B** 上，综合 **AGIEval、MMLU、HELM** 等基准，取得 **所有 13B 开源模型中最高** 成绩；对混合质量数据的有效利用验证了 **数据质量标记** 的价值。 |
| **[35] Chain‑of‑Verification Reduces Hallucination in Large Language Models** | 通过 **四步 CoVe**（草案 → 验证问题规划 → 独立回答 → 最终答案）让模型自我校验，显著抑制幻觉。 | - 验证问题由模型自动生成；<br> - 每一步答案相互独立，防止信息泄漏。 | 在 **Wikidata 列表问答、MultiSpanQA、长文生成** 等任务上，Hallucination **下降 30‑45%**，生成的事实性提升明显。 |
| **[41] Towards Effective Disambiguation for Machine Translation with Large Language Models** | 探索 LLM 在 **歧义句翻译** 上的潜力，并提出 **in‑context learning** 与 **微调** 两种提升路径。 | - 使用 **GPT‑3.5‑Turbo、Claude** 等模型做 **few‑shot**；<br> - 对 **歧义数据集** 进行 **任务特化微调**。 | 在 5 种语言方向上，改进后模型 **匹配或超越 DeepL、NLLB** 的性能（BLEU 提升 1‑3），表明 **LLM 可以通过少量标注** 解决长久的歧义翻译难题。 |

> **共同点**：均围绕 **提示/自动提示、任务适配层、链式推理** 三大技术手段，力图在 **保持模型规模可控** 的前提下提升 **多任务、跨领域、鲁棒性** 能力。

---

### 2.2 多模态、语音与视频翻译创新

| 编号 | 核心贡献 | 方法要点 | 实验/结果 |
|------|----------|----------|-----------|
| **[1]**（同上） | 将 LLM 用于 **对话+语音** 统一建模，首次在 LLM 中直接预测音系特征。 |
| **[5] Localize, Retrieve and Fuse: A Generalized Framework for Free‑Form Question Answering over Tables (TAG‑QA)** | 三阶段 **表格 → 图 → 检索 → 融合** 框架，实现从表格生成 **自由形式、长句答案**。 | - 用 **Graph Neural Network** 找交叉单元格；<br> - 从 **Wikipedia** 检索补充知识；<br> - **T5‑style** 生成器融合两类信息。 | 相比 **TAPAS**、**T5‑end2end**，BLEU‑4 提升 **+16%/+17%**，PARENT F‑score 提升 **+12%/+14%**。 |
| **[18] The Scenario Refiner** | 首次检验 **视觉‑语言模型** 对 **形态学派生词** 的视觉差异捕获能力。 | - 构建 **Morphology‑Contrast** 数据集；<br> - 评测 **ViLT、FLAVA、ALIGN** 等模型对 “runner” vs “running”。 | 发现模型普遍受 **词性偏置** 干扰，显著低于人类判断，提示需在 **细粒度语言‑视觉对齐** 上进一步研究。 |
| **[26] TRAVID: An End‑to‑End Video Translation Framework** | 端到端 **视频‑翻译**：在保证 **口型同步** 的同时完成语音翻译。 | - 使用 **语音克隆** 与 **口型驱动** 两阶段；<br> - 对 **印度语言教育视频** 进行低资源实验。 | 通过 **Lip‑Sync MOS** 与 **BLEU** 双指标，显著优于仅文本翻译的基线，提升 **用户沉浸感**。 |
| **[28] Incremental Blockwise Beam Search for Simultaneous Speech Translation** | 改进 **块式 Beam Search**，加入 **局部一致 (Local Agreement)** 与 **hold‑n** 策略，实现 **质量‑延迟可控** 的增量输出。 | - 兼容 **在线/离线** 训练模型；<br> - 对 **MuST‑C** 进行实验。 | 在 **保持相同延迟** 条件下提升 **BLEU +0.6‑3.6**，或在 **保持相同质量** 条件下降 **0.8‑1.4 s** 延迟。 |
| **[30] Long‑Form End‑to‑End Speech Translation via Latent Alignment Segmentation** | 将 **CTC‑based 端到端** 语音翻译模型直接用于 **句子切分**，无需额外分割模型。 | - 在 **ST‑CTC** 编码器中加入 **无监督切分** 头；<br> - 同时输出 **翻译 + 切分**。 | 在 **8+ 语言对** 上实现 **SOTA** 翻译质量，且 **推理成本不升**。 |
| **[32] KOSMOS‑2.5: A Multimodal Literate Model** | 首个 **1.3B 参数** 能生成 **空间坐标化文本块** 与 **Markdown** 的视觉‑语言模型。 | - 预训练 357.4 M 文档页；<br> - **共享 Decoder‑only**，通过 **task‑prompt** 区分 “block‑generation” 与 “markdown‑generation”。 | 在 **OCREval、MarkdownEval** 两大基准上接近 **GPT‑4o**；在 9 个文本‑丰富 V&L 任务上 1.3B 模型表现相当于 **7B** 同类模型。 |
| **[33] You Only Look at Screens: Multimodal Chain‑of‑Action Agents** | **Auto‑GUI** 直接对 GUI 进行视觉感知与动作决策，摆脱基于文本抽象的 API 依赖。 | - 采用 **视觉 Encoder + LLM Decoder**；<br> - 引入 **Chain‑of‑Action**：利用历史动作 + 未来计划形成“思考链”。 | 在 **AITW** 基准 30k 条指令上，**动作类型准确率 90%**、整体成功率 **74%**，领先现有 GUI 代理。 |
| **[39] SpeechAlign** | 提供 **Speech Gold Alignment** 数据集与两项新度量 **SAER、TW‑SAER**，专用于评估 **语音翻译的对齐质量**。 | - 将 **文本对齐** 转化为 **时间对齐**；<br> - 通过 **ASR‑对齐** 与 **手工校准** 构建基准。 | 基准评测显示现有开源 **speech‑to‑text** 模型对齐错误率 **>20%**，为后续改进指明方向。 |

> **总体结论**：从 **表格问答** 到 **视频‑口型同步**，研究者正在把 **LLM 的语言生成强项** 与 **视觉/语音的时序特征** 融合，形成 **统一、多模态、实时** 的交互系统。

---

### 2.3 数据集、基准与评估创新

| 编号 | 数据资源/评估 | 目标任务 | 关键创新 |
|------|----------------|----------|----------|
| **[5] TAG‑QA** | 大规模 **Table‑QA
