# 2024-04-01 · cs.CL · Part 1/1

> 论文数：62 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑04‑01 cs.CL 每日研究动态报告**  
（共 62 篇论文，按主题归类并逐篇概括核心贡献、方法与实验场景）

---

## 一、热点概览

| 主题 | 代表性论文 | 主要趋势 |
|------|------------|----------|
| **多语言与低资源学习** | Bailong (1)、MLLM Survey (5)、Token‑Efficient Leverage Learning (4)、LTP (41)、Bhinneka Korpus (15)、AAdaM (58) | ① 通过 *QLoRA*、*zip‑tie embedding*、*Leverage Learning* 等参数高效微调，提升传统中文、印尼本地方言等低资源语言的表现；② 大规模调查与数据集建设（MLLM Survey、Bhinneka、AAdaM）为跨语言迁移提供基准；③ 小模型（<1B）跨语言 prompting 通过 *winning‑ticket* 技术实现显著提升。 |
| **模型对齐与 RLHF** | ChatGLM‑RLHF (7)、Prior Constraints Reward Model (11)、PCR (12)、Safe‑and‑Responsible LLM (50)、Balance Safety‑Helpfulness (48) | ① 在实际生产环境中落地 RLHF，解决 **reward variance**、**catastrophic forgetting** 等工程难题；② 引入 **先验约束**（长度比、余弦相似度）或 **软约束**（最小贝叶斯风险）来抑制 reward hacking；③ 将公平/偏见约束作为指令微调目标，实现 **安全‑兼具语言理解** 的平衡。 |
| **评估、基准与工具库** | Bailong‑bench (1)、Evalverse (9)、GraphEval (8)、LLM‑RadJudge (13)、PairEval (16)、LLM Attributor (49)、FABLES (44) | ① 传统人类标注成本高，提出 **LLM‑驱动** 的大规模自动评估（GraphEval、LLM‑RadJudge、PairEval），并提供 **开源库**（Evalverse、LLM‑Attributor）降低门槛；② 新建 **中文/传统中文对话/医学报告** 对齐基准（Bailong‑bench、LLM‑RadJudge、FABLES），推动跨领域评测统一化。 |
| **机器生成文本检测与边界划分** | TM‑TREK (3)、AISPACE (10)、Self‑Demos (2) | ① 将 **混合文本边界检测** 视为 token‑级分类，取得 **SemEval‑24** 第一名；② 通过 **软投票 + 类别平衡 loss** 提升全生成文本辨别；③ **Self‑Demos** 通过查询感知 Demo 生成，显著提升 OOD 场景下的 few‑shot 泛化。 |
| **领域专项应用** | Legal LLM Survey (12)、LLM‑RadJudge (13)、LITE (31)、PSYDIAL (6)、KoCoNovel (27)、ICD Multi‑Agent (62) | ① 法律、放射、环境、医疗编码等专业领域开始系统化 **LLM‑任务管线** 与 **评估框架**；② **多模态/多代理**（LITE、ICD Multi‑Agent）展示 LLM 与结构化知识融合的潜力。 |
| **效率、绿色 AI 与模型结构改进** | Green AI (29)、Stable Code (37)、Position‑Aware PEFT (51)、Regularized BoN (20) | ① 对 **碳足迹** 进行量化（GPU 选择、硬件配置），并提供降低方案；② 小模型 **Stable Code‑3B** 在代码生成上已能媲美 7‑15B 规模模型；③ 通过 **参数高效微调**（PEFT、Leverage Learning）和 **采样正则化**（MBR‑BoN）显著削减算力需求。 |
| **认知偏差与推理能力** | Representativeness Heuristic (55)、Temporal Inductive Bias (54)、Discourse Relation Shift (14)、Metaphor Identification (18) | ① 对 LLM **认知偏差**（代表性启发式、时间偏差）进行系统实验，揭示模型在**隐式推理**上的薄弱环节；② 通过 **标签迁移** 与 **噪声过滤** 改进显式‑隐式关系识别。 |
| **其他方法学综述** | Prompting Survey (23)、Strategic Reasoning Survey (38)、Strategic Reasoning (38) | ① 高层次 **Prompt Engineering** 与 **Strategic Reasoning** 研究正进入系统化阶段，为后续方法提供理论支撑。 |

---

## 二、主题细分与论文逐篇概述

### 1️⃣ 多语言与低资源学习

| 编号 | 论文标题 | 核心贡献 |
|------|----------|----------|
| **[1] Bailout** | **Bailong: Bilingual Transfer Learning based on QLoRA and Zip‑tie Embedding** | 在 **Llama 2 7B** 上二次预训练（传统中文），结合 **QLoRA** 与新提出的 **zip‑tie embedding**（跨语言参数初始化），得到 **Bailong‑7B**；进一步微调得到 **Bailong‑instruct 7B**，在自建 **Bailong‑bench**（中英双语指令对齐）上与更大模型媲美。 |
| **[4] Token‑Efficient Leverage Learning** | 引入 **Leverage Learning** 思路，通过在少量 **10⁴‑10⁶** token 训练数据上进行 **Token‑Efficient Leverage Learning (TELL)**，在低资源任务上比全参数 Supervised Fine‑Tuning（SFT）节约近一阶数量级的标注数据且保持竞争性能。 |
| **[5] Survey on Multilingual LLMs** | 系统梳理 **MLLM** 的语料、对齐、偏差三大维度；提供 **语言不平衡**、**多语言对齐** 与 **偏见** 的最新挑战与研究路线图。 |
| **[15] Bhinneka Korpus** | 构建 **5 种印尼本地方言** 的平行语料库，阐述采集难点；使用 **IBM Model 1** 作基线翻译，展示低资源并行数据的可行性。 |
| **[41] Effectively Prompting Small‑sized LMs via Winning Tickets** | **Lottery Ticket Prompt‑learning (LTP)**：在 <1B 参数模型上先挑选微调中权重变化最大的 **20% 参数**（winning tickets），再与 **soft prompts** 联合优化，实现跨语言低资源任务的显著提升。 |
| **[58] AAdaM (SemEval‑2024 Task 1)** | 对 **非洲/亚洲低资源语言** 的 **语义文本相似度** 任务使用 **机器翻译增强** + **任务自适应预训练**，并在 **adapter** 设定下实现 **零样本跨语言迁移**，在 Subtask A / C 中夺冠。 |
| **[21] Influential Data for Mathematical Reasoning** | 提出 **Quality‑aware Diverse Selection (QaDS)**，在数学推理任务（MATH）上挑选最具影响力的开放数据，形成 **OpenMathMix**，在 7B 基模型上实现 **48.8%** 的新 SOTA。 |
| **[24] AILS‑NTUA (SemEval‑2024 Task 9)** | 将 **Transformer** 系列在 **侧向思维谜题**（lateral thinking puzzles）上进行大规模微调，准确率分别在句子与词汇子任务上达到 **81.7% / 85.4%**，显著超越 ChatGPT 基线。 |
| **[57] Scaling Up Multilingual News Framing** | 通过 **crowdsourcing + 自动翻译** 将新闻框架分析扩展到 **12 种语言**，并在 **Bengali / Portuguese** 上提供首个框架数据集；实验表明 **任务特定微调** 胜过单纯放大模型规模。 |
| **[6] PSYDIAL** | 通过 **人格化 Prompt**（基于 Big‑Five Extraversion）合成 **韩语对话** 数据集 **PSYDIAL**，证明微调后模型在人格表达上相比通用聊天模型有显著提升。 |
| **[27] KoCoNovel** | 首个 **韩语文学小说** 角色共指消解语料库，提供 **4 种标注视角**（全知/读者、单/重叠实体），在 BERT‑基线上显著提升文学共指任务性能。 |

> **趋势解读**：2024 年多语言方向正从**数据层面**（新语料、扩展任务）向**方法层面**（参数高效微调、Prompt‑Lottery‑Ticket）双向突破，尤其关注 **传统中文**、**印尼本地语言**、**韩语** 等少数语言的实用化。

---

### 2️⃣ 模型对齐、奖励模型与安全/公平

| 编号 | 论文标题 | 关键创新 |
|------|----------|----------|
| **[7] ChatGLM‑RLHF** | 完成 **ChatGLM** 的 **RLHF** 流程：① 人类偏好采集，② 奖励模型训练，③ 策略优化。解决 **reward variance**、**模型并行 + 融合梯度**、**灾难性遗忘** 三大工程难题；在中文对齐任务上相对 SFT 提升 **15%** 胜率。 |
| **[11] Prior Constraints‑based Reward Model (PCRM)** | 在奖励模型训练中加入 **长度比** 与 **输出余弦相似度** 作为 **先验约束**，显著抑制 **reward 分数无限放大**，提升与人类偏好的 **rank correlation**，可直接嵌入任何基于排序的 RL 对齐框架（如 DPO）。 |
| **[12] Safe‑and‑Responsible LLM (SR\_LLM)** | 通过 **指令微调** 使用 **安全‑偏差对照数据**，在保持知识完整性的前提下显著降低生成文本偏见；在 **OOD** 测试集上表现优于仅依赖 Prompt 的基线。 |
| **[48] Towards Safety and Helpfulness Balanced Responses** | 探索 **无需额外标注** 的 **训练免费** 与 **细调** 方法，实现对 **安全** 与 **帮助性** 两个属性的可控调节；实验显示可在已学习的模型上实现 **“逆向调控”**（重新打开被抑制的能力）。 |
| **[50] Developing Safe and Responsible Large Language Model** | 与 [12] 类似，强调 **去偏** 与 **知识保持** 的平衡；提出专门的 **安全‑偏差数据集**，并在多种外部评测上验证 **bias reduction** 与 **知识保持** 双赢。 |
| **[51] Position‑Aware Parameter Efficient Fine‑Tuning (PAPEFT)** | 通过 **数据增强** + **Adapter**，统一长序列注意力的分布，显著削弱 **位置偏置**（模型对位置信息的非均匀敏感），提升在检索型任务中的长上下文鲁棒性。 |
| **[55] Representativeness Heuristic in LLMs** | 创建 **ReHeAT** 数据集，衡量 LLM 在 **代表性启发式** 场景下的偏差；实验显示在加入 “提醒使用知识” 的提示后可部分纠正此偏差。 |
| **[54] Unveiling Divergent Inductive Biases of LLMs on Temporal Data** | 对 **GPT‑3.5 / GPT‑4** 在 **时间关系**（AFTER/BEFORE、TRUE/FALSE）** 上的偏好进行系统对比，揭示 **代际偏差**（新模型不一定更好）并提供 **QA / TE** 两种评测模板。 |

> **趋势解读**：对齐技术已经从 **纯 SFT** 向 **RLHF + 先验约束 / MBR 正则化** 迁移，且 **安全‑公平** 的需求促使研究者在 **奖励模型** 中加入 **硬约束**，与此同时 **位置/时序偏置** 等结构性偏差的诊断与消除成为热点。

---

### 3️⃣ 评估框架、基准与自动化工具

| 编号 | 论文标题 | 亮点 |
|------|----------|------|
| **[1] Bailong‑bench** | 针对 **繁体中文 & English** 双语指令对齐建立新基准，包含 **人类偏好** 与 **指令遵循** 两类评测，配套 **Bailong‑instruct 7B** 开源。 |
| **[8] GraphEval** | 利用 **10M+** 规模知识图谱自动生成 **事实性评测
