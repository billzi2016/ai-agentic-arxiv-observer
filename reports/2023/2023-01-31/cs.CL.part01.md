# 2023-01-31 · cs.CL · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑01‑31 cs.CL 每日研究动态报告**  
（共 23 篇论文，覆盖少样本学习、文本分割、对话评估、推理可解释性、多语言/跨语言技术、检索增强、摘要生成、语言模型鲁棒性等多个前沿方向）

---

## 一、热点方向总览

| 方向 | 关键技术 | 代表论文（序号） |
|------|----------|-------------------|
| **参数‑高效少样本学习** | 可微分的 entailment 重构 + 模板/标签微调 | 1 |
| **句子层级的精准识别** | BOS/EOS 双标签动态规划 | 2 |
| **对话系统评价** | 因果推断模型（CF‑LSTM）<br>特征‑层级两阶段框架 | 3 |
| **可信链式推理（Chain‑of‑Thought）** | 译码 + 确定性求解器分离 | 4 |
| **大模型数理能力** | 以真实算术/统计任务检验 emergent numeracy | 5 |
| **跨语言/多语言迁移** | 语言相似度度量选源语言、XLM‑T 多语言情感/仇恨分析、对话理解跨任务自训练 | 9、12、10 |
| **检索增强的轻量化落地** | “In‑Context RALM” 直接在输入前拼接检索文档 | 19 |
| **多模态 grounding** | 冻结文本 LM，微调线性层实现图文交互 | 16 |
| **大规模文档/表格推理的分解** | 证据/问题分解 + “parsing‑execution‑filling” | 15 |
| **摘要生成与合成能力** | 多文档摘要合成度量、LLM 新闻摘要基准、指令微调的重要性 | 17、18 |
| **模型鲁棒性与干扰** | 不相关上下文导致的“分心”，自洽解码等缓解策略 | 20 |
| **语言结构普遍规律** | 句法图拓扑的通信效率正则性 | 23 |

> **科普说明**：上述方向均围绕“**如何让语言模型在更少的标注、更复杂的任务、更真实的使用环境下表现更好、更可靠**”。从模型本身的结构改进（如瓶颈、可微分模板）到训练/评估方法（因果推断、动态调度、跨任务自训练），再到实际系统落地（检索增强、跨语言迁移、灾害地名抽取），体现了 CL 社区在“效率‑可解释‑鲁棒‑跨域”四大目标上的协同进展。

---

## 二、代表性工作细分

### 1. 参数‑高效少样本学习  
**[1] Differentiable Entailment for Parameter Efficient Few Shot Learning**  
- **核心贡献**：提出仅调优模型 3% 参数的少样本学习框架。  
- **方法特点**：① 将下游任务重新表述为 entailment 任务（参考 Wang 2021），② 通过 Zhang 2021 的 **differentiable template & label token optimisation** 实现模板与标签的可微调。  
- **实验**：在多个少样本基准上，仅调优少量参数即可达到竞争性能，同时支持批量推理，显著提升部署实用性。

### 2. 句子层级的精准识别  
**[2] Sentence Identification with BOS and EOS Label Combinations**  
- **核心贡献**：提出“句子识别”（区分真正句子单元 SUs 与非句子单元 NSUs）任务，弥补传统仅依赖 EOS 的句子切分局限。  
- **方法**：利用 **BOS+EOS** 双标记，通过 **动态规划** 找到最可能的 SUs/NSUs 划分。  
- **数据**：自动将 **Universal Dependencies** 语料转化为跨语言 **sentence identification** 基准。  
- **结果**：在多语言实验中超越仅使用 EOS 的句子分割基线。

### 3. 对话系统自动评价  
**[3] Improving Open‑Domain Dialogue Evaluation with a Causal Inference Model**  
- **核心贡献**：构建 **CF‑LSTM（Counterfactual‑LSTM）**，将因果推断引入对话评分预测。  
- **两阶段框架**：① 提取 **回合层面** 的可解释特征（如矛盾、重复、兴趣下降等），② 通过 **MLP / LSTM / CF‑LSTM** 进行对话层面回归/分类。  
- **实验**：在 **Alexa Prize SocialBot** 对话数据上，CF‑LSTM 在预测用户/专家评分以及分类任务上均取得最佳表现。

### 4. 可信链式思考（Chain‑of‑Thought）  
**[4] Faithful Chain‑of‑Thought Reasoning**  
- **创新点**：将 CoT 拆分为 **Translation**（自然语言 → 符号推理链）与 **Problem Solving**（符号链 → 答案）两阶段，后者使用 **确定性求解器**（如数学求解器或规则引擎），保证解释链的 **faithfulness**。  
- **效能**：在 9/10 基准（数学、规划、Multi‑hop QA、关系推理）上均优于传统 CoT，尤其在 **Math Word Problems** 上提升 6.3%。  
- **大模型表现**：在 **GPT‑4 / Codex** 上实现 95%+ 的准确率，刷新 7 项数据集的 few‑shot SOTA。

### 5. 大模型的数理能力探索  
**[5] Numeracy from Literacy: Data Science as an Emergent Skill from Large Language Models**  
- **研究问题**：检验 LLM（如 ChatGPT、GPT‑3）能否从纯语言学习转化为 **真正的数理推理**。  
- **实验设计**：四套复杂数据集涉及 **描述统计、分组聚合、特征重要性、相关性、线性回归**，并对数据进行 **随机增删行** 防止记忆。  
- **发现**：模型在 **代码生成** 环境下能完成非记忆式的统计分析，显示出 emergent numeracy 的初步雏形。

### 6. 多语言/跨语言技术  
**[9] Automated Sentiment and Hate Speech Analysis of Facebook Data by Employing Multilingual Transformer Models**  
- **任务**：对 604 k 条来自印度“极右翼 Hindutva”页的中文/印地语等多语言贴文进行情感与仇恨标签预测。  
- **模型**：使用开源 **XLM‑T** 多语言 Transformer，对 **5.5 年** 的数据进行批量分析，给出情感/仇恨分布、热点账号与版块。  

**[12] Zero‑shot cross‑lingual transfer language selection using linguistic similarity**  
- **贡献**：通过 **语言相似度度量**（句法、词汇、语义等）自动挑选最适合作为迁移源的语言，实验覆盖 **8 种语言**（3 大语言家族），在 **情感分析、NER、依存句法** 三任务上验证相似度与迁移性能高度相关。  

**[10] Friend‑training: Learning from Models of Different but Related Tasks**  
- **创新**：提出 **cross‑task self‑training** 框架，利用已在 **对话语义角色标注** 与 **对话改写** 两任务上训练好的模型互相生成伪标签并迭代提升。实验表明在两任务上均超过强基线。

### 7. 检索增强与轻量化部署  
**[19] In‑Context Retrieval‑Augmented Language Models**  
- **思路**：不改动 LM 架构，仅在输入前 **prepend** 检索到的文档（使用通用检索器），实现 **In‑Context RALM**。  
- **结果**：在不同模型规模与多种语料上均显著提升语言模型的 perplexity，且通过针对 RALM 场景微调检索/排序器可进一步提升。  

**[16] Grounding Language Models to Images for Multimodal Inputs and Outputs**  
- **方法**：冻结预训练文本 LM，微调 **输入/输出线性层** 以实现图文交互；支持 **任意交错** 的图文输入、并能够 **检索图像** 生成混合输出。  
- **性能**：在 **contextual image retrieval** 与 **multimodal dialogue** 零样本任务上表现优异，展示了对任意预训练 LM 的通用适配能力。

### 8. 表格／大证据分解  
**[15] Large Language Models are Versatile Decomposers: Decompose Evidence and Questions for Table‑based Reasoning**  
- **目标**：解决 **大表格**（海量行列）与 **复杂问句** 带来的信息噪声。  
- **策略**：① 让 LLM **分解证据**：从巨表中抽取子表（相关行列）；② **分解问题**：将复合问题拆解为若干子问句；③ 引入 **parsing‑execution‑filling** 以防止 CoT 中的数值漂移。  
- **成绩**：在 **TabFact、WikiTableQuestion、FetaQA** 三数据集上超越所有强基线，并首次在 TabFact 上 **超越人类** 表现。

### 9. 多文档摘要合成与评价  
**[17] Do Multi‑Document Summarization Models Synthesize?**  
- **研究问题**：多文档摘要模型是否能真正 **综合** 输入（如平均化影评、整合临床试验结论）。  
- **实验**：在 **观点合成** 与 **证据合成** 数据集上评测多种模型（Fine‑tuned Transformer、GPT‑4）。发现模型对 **输入顺序** 极为敏感，却对 **内容比例**（正负评/实验结果比例）响应不足。  
- **改进**：提出 **多样化候选生成 + 聚合度量选择** 的后处理，使模型在合成指标上显著提升，且在不满足聚合度时可自我 **abstain**。

**[18] Benchmarking Large Language Models for News Summarization**  
- **关键发现**：**Instruction‑tuning** 而非模型大小是 LLM 零样本新闻摘要能力的核心驱动。  
- **评测方式**：收集 **高质量人工摘要**（自由职业者），并进行大规模人类评估。结果显示，当前 LLM（10+ 种）在摘要质量上已 **与人类持平**，尽管在风格（如改写程度）上仍有差异。

### 10. 模型可解释性、可组合性诊断  
**[11] Recursive Neural Networks with Bottlenecks Diagnose (Non‑)Compositionality**  
- **方法**：在 **Tree‑LSTM** 中加入信息 **瓶颈**，比较有瓶颈/无瓶颈模型的内部表示差异，以量化 **compositionality**。  
- **实验**：合成算术表达式与自然语言情感分类数据。结果表明，瓶颈对 **非组合** 示例的压缩影响更大，可得到 **Compositionality Ranking**（BCM）。

### 11. 训练策略与曝光偏差缓解  
**[13] Dynamic Scheduled Sampling with Imitation Loss for Neural Text Generation**  
- **问题**：传统 **Scheduled Sampling** 根据训练步数设定采样概率，需手动调参。  
- **创新**：**DySI** 依据 **实时准确率** 动态调度采样，并加入 **imitation loss** 让解码器行为与 teacher‑forced 解码器不可区分。  
- **效果**：在机器翻译等标准生成任务上提升显著，并提升其他生成模型的鲁棒性。

### 12. 数据集与价值观检测  
**[14] The Touché23‑ValueEval Dataset for Identifying Human Values behind Arguments**  
- **数据规模**：9 324 条论证文本，标注 54 种人类价值观。  
- **意义**：相比旧版 **Webis‑ArgValues‑22**，分类任务更难（标签分布更均匀），但 **BERT** 等预训练模型表现提升，说明更大数据有助于学习价值观检索。

### 13. 模型易受无关上下文干扰  
**[20] Large Language Models Can Be Easily Distracted by Irrelevant Context**  
- **构建**：**GSM‑IC** 数据集，在小学数学题中加入无关信息。  
- **发现**：加入干扰后，主流 prompting 技术（few‑shot、Chain‑of‑Thought 等）性能急剧下降。  
- **缓解方案**：**Self‑consistency 解码**、在 prompt 中加入“忽略无关信息”的指令，能够部分恢复准确率。

### 14. 检测新闻中有害议程  
**[21] Towards Detecting Harmful Agendas in News Articles**  
- **任务**：识别新闻稿件背后的 **有害议程**（与“假新闻”不同，侧重意图/潜在危害）。  
- **数据**：**NewsAgendas**——标注了议程标签的新闻文章。  
- **模型**：构建 **可解释** 的议程检测系统，实验表明可解释模型在性能上可与黑盒模型持平，满足审查与透明度的双重需求。

### 15. 电子商务搜索中的机器翻译影响  
**[22] Machine Translation Impact in E‑commerce Multilingual Search**  
- **核心问题**：提升机器翻译质量是否无限制提升跨语言检索效果？  
- **方法**：在真实流量数据上
