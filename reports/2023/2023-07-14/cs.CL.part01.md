# 2023-07-14 · cs.CL · Part 1/1

> 论文数：26 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑07‑14 cs.CL 每日研究动态报告  

## 一、整体热点概览  

| 研究方向 | 关键趋势 | 代表性论文（编号） |
|----------|----------|-------------------|
| **大语言模型（LLM）在少样本/零样本场景的提示与鲁棒性** | • 通过**Chain‑of‑Thought**、**自噪声去噪（self‑denoising）**、**情感/情绪 Prompt** 等手段提升数据利用率与模型稳定性。<br>• 评估与检索**高质量 in‑context 示例**已成为提升 LLM 推理效果的核心技巧。 | 1、4、5、22、23 |
| **多模态理解与情感/讽刺检测** | • 对**文本+图像**的协同信息建模（如 **multi‑view CLIP**）显著提升讽刺检测、认知负荷测量等任务。<br>• 认知实验表明视觉信息改变语言处理的惊讶度（surprisal）计算方式。 | 2、9 |
| **跨域/跨语言适配与持续学习** | • **关键词掩码**、**词汇转化**、**经验回放（experience replay）**等轻量化预训练/微调策略，可在保持原域性能的同时快速适配新域或低资源语言。 | 3、10、11、20 |
| **统一对话/信息抽取模型** | • 将对话系统不同子任务统一为**单一 foundation model**（如 **UNIT**），并结合 **bidirectional memory‑like依赖**提升实体/关系联合抽取。 | 6、24 |
| **零/少样本任务的结构化生成** | • 利用 **ChatGPT** 等强大 LLM，实现 **Text‑to‑SQL**、**KG‑to‑text** 的零样本生成，展示了“只提示不微调”在结构化语言任务中的潜力。 | 12、13 |
| **公平性、偏见与社会危害检测** | • 跨语言、跨文化的**刻板印象/种族偏见**显著不同；采用 **情感 Prompt**、**解释性 Prompt**可以在 Hate Speech 与信用风险评估等任务中减轻偏见。 | 14、19、21、23 |
| **语言学驱动的基础技术改进** | • **MorphPiece** 结合形态学信息的分词、**HybridBERT** 融合自注意力与池化网络、**Sensi‑BERT** 基于敏感度的参数裁剪，为资源受限场景提供更高效的模型。 | 7、8、25 |
| **文本摘要与检索** | • **对比学习**（composition‑contrastive）与 **ranking‑based** 方法提升句向量质量和多语言摘要质量；在 **Query‑focused Summarization** 中通过对比学习聚焦关键信息。 | 15、16、18 |
| **无监督主题建模在商业洞察** | • 基于 **VAE** 的 **Embedded Dirichlet Process** 系列模型，可在噪声、异构的社交媒体文本中自动抽取主题，为营销分析提供可解释的客观洞察。 | 26 |

> **科普提示**：本文中出现的 **LLM**、**Prompt**、**Fine‑tuning**、**In‑context learning** 等概念，均指当下主流的“大模型”——通过海量文本预训练后，仅需少量示例或少量参数调整，即可完成特定任务的技术。  

---

## 二、关键代表工作详细解读  

### 1. LLM 提示、检索与鲁棒性  

| 编号 | 论文题目 | 核心贡献 | 方法亮点 | 实验/结果 |
|------|----------|----------|----------|-----------|
| **1** | *Controllable Data Augmentation for Few-Shot Text Mining with Chain-of-Thought Attribute Manipulation* | 提出 **CoTAM**：在 LLM 中直接使用链式思维（Chain‑of‑Thought）编辑文本属性（如情感、话题），实现可控少样本数据增广。 | 三步链式流程：①属性分解，②操控提案，③句子重构；不依赖隐向量控制，纯文本层面操作。 | 在文本分类、ABSA、条件生成等任务上，CoTAM‑augmented 数据显著优于其他 LLM‑aug 方法；PCA 可视化显示属性操作形成“人眼可辨”的决策边界。 |
| **4** | *Learning to Retrieve In-Context Examples for Large Language Models* | 构建 **密集检索器**，通过 LLM 反馈训练奖励模型，再用知识蒸馏得到双编码器检索器，实现高质量 in‑context 示例检索。 | 迭代训练 → 奖励模型 → 知识蒸馏；可迁移至未见任务。 | 在 30+ 任务上显著提升几乎所有 LLM（不同规模）的 in‑context 学习效果，检索到的示例更倾向于“模式相似”。 |
| **5** | *Certified Robustness for Large Language Models with Self-Denoising* | 结合 **随机平滑（randomized smoothing）** 与 LLM 的多任务能力，提出 **Self‑Denoising**：让 LLM 本身对噪声输入进行去噪后再预测，从而扩展认证半径。 | 无需额外鲁棒模型，仅用同一 LLM 完成去噪与推理，效率更高。 | 在多个噪声水平下，认证成功率与经验鲁棒性均优于传统平滑方法；代码已公开。 |
| **22** | *Large Language Models Understand and Can be Enhanced by Emotional Stimuli* | 首次系统评估 LLM 对 **情感刺激** 的感知与提升效果，提出 **EmotionPrompt**（原提示+情感词）实现显著性能提升。 | 45 项任务（包括 Flan‑T5‑Large、Vicuna、Llama 2、BLOOM、ChatGPT、GPT‑4）；情感 Prompt 在指令归纳、BIG‑Bench 等任务上分别提升 8% 与 115%。 | 人类实验（106 人）表明在生成任务上，EmotionPrompt 在 **性能、真实性、责任感** 三维均提升约 11%。 |
| **23** | *Fairness of ChatGPT and the Role Of Explainable‑Guided Prompts* | 研究 **ChatGPT** 在信贷风险二分类任务中的公平性，使用 **可解释性引导 Prompt** 与领域知识，显著降低误报率并提升公平性。 | 只用 20 条标注数据（比传统 ML 800 条少 40 倍），仍能达到相近的整体准确率。 | 结果显示 LLM 在 **减少假阳性** 与 **提升公平性** 方面优于常规 ML，虽未超过最优传统模型，但展示了 Prompt‑driven LLM 在高风险业务的潜力。 |

> **趋势解读**：从 1、4、5 到 22、23，研究者正不断把 **提示工程**、**自监督去噪**、**可解释 Prompt** 等技巧融合到 LLM 的训练、推理与安全评估全链路。未来 LLM 的“使用门槛”将进一步降低，而 **安全/公平** 将成为不可回避的核心指标。

---

### 2. 多模态讽刺与认知实验  

| 编号 | 论文题目 | 核心贡献 | 方法亮点 | 实验/结果 |
|------|----------|----------|----------|-----------|
| **2** | *MMSD2.0: Towards a Reliable Multi-modal Sarcasm Detection System* | 纠正原 **MMSD** 基准中“伪线索”和不合理负例，发布 **MMSD2.0**；提出 **multi‑view CLIP** 框架，融合 **文本、图像、文本‑图像交互** 三视角特征。 | 去除数据噪声、重新标注，提高基准可靠性；多视角 CLIP 通过对齐不同模态粒度信息提升检测。 | 在 MMSD2.0 上，multi‑view CLIP 超越所有公开基线，表现提升显著。 |
| **9** | *Are words equally surprising in audio and audio‑visual comprehension?* | 首次结合 **ERP（N400）** 实验与 **语言模型 surprisal**，比较纯音频 vs. 音视频条件下的单词惊讶度。 | 对比 **n‑gram** 与 **Transformer** 语言模型预测的 surprisal 与脑电响应的匹配度。 | 发现音视频情境下 **局部 2‑gram** 模型更能解释 N400，说明视觉信息强化了局部词汇联想；纯音频则更适合全局 Transformer。 |

> **趋势解读**：多模态数据不仅提升模型性能，也改变人类语言加工的认知机制。未来的 **多模态语义理解** 将在 **情感/讽刺检测**、**人机交互** 等领域深度融合。

---

### 3. 跨域/跨语言适配与持续学习  

| 编号 | 论文题目 | 核心贡献 | 方法亮点 | 实验/结果 |
|------|----------|----------|----------|-----------|
| **3** | *Do not Mask Randomly: Effective Domain-adaptive Pre-training by Masking In-domain Keywords* | 在领域自适应预训练阶段， **只掩码领域关键词**（通过 **KeyBERT** 识别），提升 PLM 对新域的迁移能力。 | 关键词掩码 → 更聚焦领域专有信息；预训练时间开销仅 7‑15%（BERT‑Large）。 | 在 6 组实验（3 数据集 × 2 PLM）中，关键词掩码方案均显著超越随机掩码及直接 fine‑tune。 |
| **10** | *Replay to Remember: Continual Layer-Specific Fine-tuning for German Speech Recognition* | 在 **German Senior Voice Commands**（SVC‑de）上使用 **层级冻结 + 经验回放**，实现新域 WER < 5% 并保持原域性能。 | 只冻结关键层、加入少量原域样本进行 **experience replay**，缓解灾难性遗忘。 | 实验显示在保持通用识别的同时，专属领域识别显著提升。 |
| **11** | *Towards dialect‑inclusive recognition in a low‑resource language: are balanced corpora the answer?* | 通过 **12** 种 ASR 系统比较 **方言平衡语料** 与 **方言偏倚语料** 对 **Irish** 三方言（Ulster、Connacht、Munster）的影响。 | 实证发现 **Ulster** 方言始终表现最差，平衡语料并未消除差异。 | 为后续数据采集与模型构建提供明确方向：仅靠平衡语料不足，需要方言‑感知建模。 |
| **20** | *Unsupervised Domain Adaptation using Lexical Transformations and Label Injection for Twitter Data* | 从 **数据层面** 通过 **词汇转化**（如将正式英语转为推特式）缩小源‑目标分布差距；并通过 **标签注入** 生成合成推特，提高 POS 标注效果。 | 只需轻量级规则，无需额外标注；在 POS 任务上从 81.5% → 92.1%（接近监督 94.4%）。 | 进一步利用合成数据实现 **Twitter POS** 的 **SOTA**。 |

> **趋势解读**：随着 **多语言/低资源** 需求激增，**轻量化、数据层面的自适应**（关键词掩码、词汇转化）正取代传统的大规模再预训练。**经验回放** 与 **层级冻结** 的组合展示了在 **ASR** 持续学习中的可行路径。

---

### 4. 统一对话与信息抽取  

| 编号 | 论文题目 | 核心贡献 | 方法亮点 | 实验/结果 |
|------|----------|----------|----------|-----------|
| **6** | *Dialogue Agents 101: A Beginner's Guide to Critical Ingredients for Designing Effective Conversational Systems* | 综合 **对话任务、数据集、评测**，提出 **UNIT**（UNified dIalogue dataseT），收录多任务对话语料，倡导 **统一 foundation model**。 | 系统性梳理任务属性、评测方式；提供统一数据集以降低碎片化成本。 | 通过对比多个任务的基线，展示统一模型在跨任务学习中的潜在收益。 |
| **24** | *Similarity-based Memory Enhanced Joint Entity and Relation Extraction* | 引入 **双向记忆‑依赖**（bidirectional memory‑like dependency）在 **文档级实体‑关系联合抽取** 中，实现四子任务的相互促进。 | 记忆模块在任务之间实现**双向信息流**，避免单向顺序依赖的局限。 | 在 **BioCreative V CDR** 数据集上，取得 **SOTA** 成绩。 |
| **7** | *Improving BERT with Hybrid Pooling Network and Drop Mask* | **HybridBERT** 将 **自注意力** 与 **池化网络** 交叉使用；提出 **DropMask** 减轻 MLM 预训练中的 mask‑over‑use 问题。 | 层级混合编码 → 更高效捕获局部/全局信息；DropMask 改善 fine‑tune 时的 **mask‑mismatch**。 | 训练速度提升 8%，内存占用下降 13%，下游任务精度提升约 1.5%。 |

> **趋势解读**：对话系统正从 **任务碎片化** 向 **多任务统一模型** 迁移；与此同时，**层次混合结构**（HybridBERT）和 **记忆依赖**（Joint Extraction）为 **信息抽取** 提供了更高效的内部表示方式。

---

### 5. 零/少样本结构化生成  

| 编号 | 论文题目 | 核心贡献 | 方法亮点 | 实验/结果 |
|------|----------|----------|----------|-----------|
| **12** | *C3: Zero-shot Text-to-SQL with ChatGPT* | 在 **Spider** 挑战上，使用 **ChatGPT** 进行 **零样本 Text‑to‑SQL**，提出 **CP‑CH‑CO** 三策略（Clear Prompt, Calibration with Hints, Consistent Output）。 | 通过
