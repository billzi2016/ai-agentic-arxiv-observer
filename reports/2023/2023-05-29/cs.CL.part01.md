# 2023-05-29 · cs.CL · Part 1/1

> 论文数：56 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑05‑29  cs.CL（计算语言学）每日研究动态报告  

**全文结构**：  
1️⃣ 热点方向概览 → 2️⃣ 可信度、解释与不确定性 （7 篇） → 3️⃣ Prompt / Few‑shot 与对比学习 （6 篇） → 4️⃣ 大模型效率、量化、内存与安全 （7 篇） → 5️⃣ 多语言、跨模态与语音 （6 篇） → 6️⃣ 对话系统与交互式AI （4 篇） → 7️⃣ 低资源与数据增强 （5 篇） → 8️⃣ 评估方法创新 （3 篇） → 9️⃣ 其它值得关注的趋势  

> **注**：所有信息均严格摘自论文摘要，未自行推断或补充。专有名词、模型名称、数据集等均保留原英文。

---

## 1️⃣ 热点方向概览  

1. **模型可信度 & 不确定性**  
   - 关注 **模型在开放环境中的可靠性**（不确定性估计、OOD 检测、解释的忠实度）。  
   - 典型技术：Evidential Deep Learning、语义角色标注驱动的特征学习、系统化的评估校准、Self‑knowledge 检测。  

2. **Prompt / Few‑shot & 对比学习**  
   - 通过 **离散/连续混合的 Prompt**、**对比学习**、**代码式 Prompt** 等手段提升少量标注情况下的性能，降低人工 Prompt 设计成本。  

3. **大模型效率、量化、内存 & 安全**  
   - 量化感知训练（QAT）、测试时微调、动态层冻结、偏置调控等方法，使 **7B–30B 规模的 LLM** 在资源受限的设备上仍可高效运行。  
   - 同时探讨 **评估偏差、隐私泄露（Membership Inference）** 等安全风险。  

4. **多语言、跨模态 & 语音**  
   - 扩展 LLM 的 **百语言翻译能力**、**口音辨识**、**高效语音识别**（HyperConformer），以及利用 **跨模态表格‑图像对**进行图表理解。  

5. **对话系统与交互式 AI**  
   - 引入 **专家模型** 让对话系统在心理健康、医学场景中具备 **推理策略**；使用 **知识‑加权学习** 改善上下文与外部知识的利用。  

6. **低资源 & 数据增强**  
   - 通过 **合成/增广语料**（字节级 GEC、关键短语生成、hate‑speech 规则）提升在 **资源匮乏语言**或 **小数据集** 上的表现。  

7. **评估方法创新**  
   - 对 **长文本问答、自然语言解释、LLM 评审** 的评价体系进行系统性审视，提出多维度评价框架。  

下面对每一方向的具体工作逐一展开，并给出每篇论文的核心贡献、方法要点、实验任务与结果亮点。

---

## 2️⃣ 可信度、解释与不确定性  （7 篇）

| # | 论文 | 任务 | 关键方法 | 主要发现 |
|---|------|------|----------|----------|
| **[1] E‑NER** | Named Entity Recognition (NER) | 将 **Evidential Deep Learning (EDL)** 引入 NER，并设计 **两种不确定性引导的 loss** 与 **一系列训练策略**，解决实体稀疏、OOV/OOD 实体的难题。实验表明：① 能提供精确的不确定性估计；② 在 OOV/OOD 检测上优于最先进基线；③ 在 OOV 实体上的泛化能力更强。 |
| **[6] Large Language Models are not Fair Evaluators** | LLM‑as‑evaluator（如 GPT‑4） | 发现评估者模型对 **候选答案顺序** 极度敏感，导致排名可被“顺序攻击”。提出 **三阶段校准框架**：① Multiple‑Evidence Calibration，② Balanced Position Calibration，③ Human‑in‑the‑Loop Calibration（依据位置多样性熵决定是否请求人工标注）。校准后评估结果更接近人工判断。 |
| **[13] SRLOOD** | Out‑of‑Distribution (OOD) 检测 | 使用 **Semantic Role Labeling (SRL) 引导的局部特征** 与全局句子特征，结合 **margin‑based contrastive loss**，并通过 **自监督 SRL 角色预测** 加强特征学习。四个 OOD 基准上刷新 SOTA。 |
| **[14] Faithfulness Tests for Natural Language Explanations** | 评估自然语言解释 (NLE) 的 **忠实度** | 提出 **两种对抗测试**：① 在输入中插入导致 **反事实预测** 但不被 NLE 捕获的理由；② 从 NLE 中抽取理由并 **重构输入**，检验是否仍产生相同预测。为未来开发更可信 NLE 提供基础评估工具。 |
| **[23] Do Large Language Models Know What They Don't Know?** | LLM 自知 (self‑knowledge) | 构建 **SelfAware** 数据集（可回答 vs. 不可回答的 5 类问题），并提出 **自动化不确定性检测方法** 评估 LLM 对“不可回答”问题的识别能力。实验覆盖 20 种模型（GPT‑3、InstructGPT、LLaMA 等），证实模型具备一定自知能力，且 **in‑context learning** 与 **指令微调** 能进一步提升。 |
| **[31] Do Language Models Know When They're Hallucinating References?** | 引文幻觉检测 | 将引用幻觉视为 “模型对自身生成内容一致性检查”。通过向模型提出 **直接/间接查询** 检验其对作者、标题等信息的记忆一致性。发现：① 对真实引用模型能保持高一致性；② 对幻觉引用常出现 **不一致的作者列表**，因此模型能够 **自我辨识** 幻觉。 |
| **[45] Information Association for Language Model Updating** | LLM 知识更新（时效性） | 将 **LM‑Logical Discrepancy**（语言模型概率 vs. 逻辑概率不一致）定位为知识更新的根本障碍。提出 **自我提示 + 关联蒸馏** 流水线，仅需 **非结构化更新语料**，在两套评测（2023 新闻、Natural Questions）上将 **事实一致性分** 提升至 **+0.16**，且使用仅 2.3% 训练 token 的 **紧凑 replay buffer** 有效抑制遗忘。 |

**共性与趋势**  
- **不确定性→可信度**：从 **EDL → 自知检测 → OOD 检测**，研究逐步从 **点估计** 转向 **全局自评估**。  
- **评估偏差的系统修正**：不仅针对模型输出（[6]），也针对解释（[14]）和引用（[31]），形成 **“评估即攻击面”** 的新视角。  
- **自监督与对抗测试** 成为提升可信度的关键手段：SRL‑guided 特征、对抗输入编辑、内部一致性查询。  

---

## 3️⃣ Prompt / Few‑shot 与对比学习  （6 篇）

| # | 论文 | 任务 | 方法亮点 |
|---|------|------|----------|
| **[7] ContrastNER** | Few‑shot NER | **离散+连续混合 Prompt** + **对比学习**，学习连续 Prompt 并通过 **对比损失** 预测实体类别。实现 **高资源** 状态下与 SOTA 持平，在 **低资源** 场景显著超越现有方法，且无需繁复的手工 Prompt/Verbalizer。 |
| **[25] LM‑CPPF** | Few‑shot 文本分类（对比学习） | 利用 **大语言模型生成的 paraphrase** 作为数据增强（Prompt‑based few‑shot paraphrasing），结合 **Contrastive Prompt‑based Fine‑tuning**。在多项分类基准上优于 **EDA、Back‑translation、Multi‑template** 等传统增强。 |
| **[50] W‑PROCER** | 医学 Few‑shot NER | 在对比学习中加入 **加权原型损失** 与 **加权网络**，特别解决医学数据中大量 **OUTSIDE (O)** 标记导致的原型噪声问题。实验在三大医学 NER 基准上显著超出强基线。 |
| **[41] Code Prompting** | 代码式 Prompt（符号推理） | 将 **代码** 而非自然语言作为 **中间推理步骤**（Zero‑shot & Few‑shot），在 7 大符号/算术推理基准上均优于传统 **Chain‑of‑Thought (CoT)**。系统性消融表明 **代码可提供更明确的任务抽象**。 |
| **[26] Leveraging Training Data in Few‑Shot Prompting for Numerical Reasoning** | 数学文字题 (MWP) | 两条路径：① **动态程序 Prompt**：用 LLM 采样正确程序作为 CoT 替代；② **程序蒸馏**：将程序标注的训练数据用于微调更小模型。显著提升三大 MWP 数据集的解题准确率。 |
| **[27] Syntax and Semantics Meet in the "Middle"** | 语言模型对 **Agentivity** 敏感性测试 | 通过 **Agentivity**（及物/不及物动词的可选及物性）构造评估集，检验模型在 **词汇层面** 与 **句法上下文** 的交互能力。GPT‑3‑davinci‑003 在所有实验中表现最佳，甚至超过人类统计基线。 |

**共性与趋势**  
- **Prompt 的结构化与自动化**：从手工离散 Prompt → **离散+连续混合**（ContrastNER） → **生成式 Paraphrase 增强**（LM‑CPPF） → **代码作为显式中间语言**（Code Prompting），体现了 **Prompt 逐步走向可解释、可编程** 的方向。  
- **对比学习 + 数据增广** 成为少样本有效手段：尤其在 **医学 NER**（W‑PROCER）与 **通用文本分类**（LM‑CPPF）中验证了对比损失对原型区分的提升。  
- **程序化/符号化思考**（代码 Prompt、程序蒸馏）为 **数值推理** 提供了 **可验证的中间产物**，对比传统 CoT 更具鲁棒性。

---

## 4️⃣ 大模型效率、量化、内存与安全  （7 篇）

| # | 论文 | 目标 | 核心技术 |
|---|------|------|-----------|
| **[4] LLM‑QAT** | 将 **LLM** 量化至 **4‑bit** | **Data‑free 蒸馏**：利用预训练模型的生成文本作为学生的软标签；对 **权重、激活、KV cache** 同时进行量化。对 **LLaMA‑7B/13B/30B** 在 4‑bit 量化下相比无监督方法有显著提升。 |
| **[38] Test‑Time Training on Nearest Neighbors** | **测试时微调** 通过最近邻强化 LLM | 构建 **Pile** 的大规模向量索引；对每个测试输入检索约 **20 条邻居**，仅一次梯度更新即可显著提升 20+ 语言建模任务的性能，尤其缩小 **GPT‑2 与 GPT‑Neo** 的差距。 |
| **[42] SlimFit** | **显存节约的 Fine‑tuning** | 动态分析 **训练动态**，**冻结低贡献层**（最高 95%），结合 **量化+剪枝** 对静态激活进行压缩。实现 **BERT / ViT** 在 **GLUE / SQuAD / ImageNet** 等基准上 **2.2×~3.1×** 显存削减，精度下降 < 0.4%。 |
| **[36] Transformer Language Models Handle Word Frequency in Prediction Head** | 探索 **prediction head bias** 对词频的调节作用 | 实验显示 **bias 参数** 能够自然实现 **logit‑adjustment**（长尾学习）并在自动回归生成时控制 **文本多样性**，提供了调节生成分布的新工具。 |
| **[37] Membership Inference Attacks via Neighbourhood Comparison** | **隐私泄露** 检测 | 提出 **Neighbourhood 攻击**：使用
