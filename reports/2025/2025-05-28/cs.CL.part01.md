# 2025-05-28 · cs.CL · Part 1/1

> 论文数：135 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑05‑28 cs.CL（计算语言学）每日研究动态报告  

**总览**  
本日共收录 **135 篇** 计算语言学（cs.CL）方向的预印本，涉及 **多文档摘要、检索增强生成 (RAG)、多模态安全、推理效率、模型编辑、跨语言与公平性、知识图谱、域适配、评测基准、以及一系列系统级创新**。以下报告按照研究热点划分主题板块，对同一方向的工作先给出**共性概述**，随后逐篇**指出核心贡献、技术要点、实验任务与关键结果**，并在每个板块末提出**值得关注的趋势**。所有描述均严格基于摘要内容，未加入任何推断或虚构信息。

---

## 1️⃣ 多文档摘要与内容选择  

| 论文 | 核心贡献 |
|------|----------|
| **[1] Principled Content Selection to Generate Diverse and Personalized Multi‑Document Summaries** | 将多文档摘要拆解为 **三阶段**：① 将文档集合压缩为原子要点；② 使用 **Determinantal Point Processes (DPP)** 进行多样化关键点挑选；③ 通过 LLM 重写为最终摘要。实验在 **DiverseSumm** 基准上跨多种 LLM 提升了 **source coverage**，并通过在 DPP 核心中加入用户意图相关性实现 **个性化** 摘要。 |
| **[2] Evaluating the Retrieval Robustness of Large Language Models** | 构建 **1500 条开放域问答 + Wikipedia 检索文档** 基准，提出 **三种鲁棒性度量**（是否 RAG 总比非‑RAG 更好、文档数量增多是否提升、文档顺序是否影响）。对 **11 种 LLM + 3 种 prompting 策略** 的系统实验显示：所有模型在检索鲁棒性上表现出“**意外的高鲁棒性**”，但仍受 **不完美检索** 的限制。 |
| **[9] RISE: Reasoning Enhancement via Iterative Self‑Exploration in Multi‑hop QA** | 针对 **Multi‑Hop Question Answering (MHQA)**，提出 **RISE** 框架：① 问题拆解；② **retrieve‑then‑read**；③ **self‑critique** 循环。通过自我探索迭代寻找更可靠的推理路径，显著提升了 MHQA 基准的准确率。 |
| **[10] Test‑Time Scaling with Repeated Sampling Improves Multilingual Text Generation** | 将 **重复采样 + 验证器** 的推理‑时缩放策略搬到 **多语言生成**。使用 **perplexity‑based** 与 **reward‑based** 验证器在 **Aya Evaluation Suite / m‑ArenaHard** 上实现 **>35 %** 的质量提升，指出 **任务不同** 必须选用对应的验证器。 |
| **[16] Found in Translation: Measuring Multilingual LLM Consistency as Simple as Translate‑then‑Evaluate** | 提出 **Translate‑then‑Evaluate** 框架，用 **信息一致性** 与 **情感一致性** 两个维度评估 LLM 的 **跨语言一致性**。实验在 **30 种语言** 上发现显著不一致，尤其在某些语言家族和脚本上表现极差。 |

**共性**：这些工作均聚焦在 **如何让 LLM 更好地利用外部信息（文档、检索结果、跨语言上下文）**，通过 **结构化的过程拆分、选择多样化子集、重复采样或自我批评** 等手段提升 **覆盖率、鲁棒性与一致性**。

**趋势**：  
- **显式内容选择（如 DPP）正成为突破 “lost‑in‑the‑middle”** 的关键手段。  
- **自监督的自我评估/自我批评循环**（RISE、重复采样）正在被推广到多语言与多跳推理中。  
- **跨语言一致性** 被提上日程，出现 **Translate‑then‑Evaluate** 这类轻量评估方案，预示后续会有 **统一的多语言质量度量**。

---

## 2️⃣ 检索增强生成 (RAG) 与鲁棒性  

| 论文 | 关键方法 | 实验/任务 |
|------|----------|-----------|
| **[2]**（已在 1 中列） | 检索鲁棒性度量 | 1500 条开放域 QA |
| **[9] RISE**（已在 1 中列） | Self‑exploration 与自我批评 | 多跳 QA  |
| **[12] LaMDAgent** | LLM‑agent 自动化 **后训练流水线**（SFT、Preference Learning、模型融合） | 在多任务上提升 **工具使用准确率 9 %** |
| **[20] VRAG‑RL** | **强化学习** 为视觉感知‑RAG，引入 **视觉感知 token 与动作空间**（裁剪、缩放） | 视觉丰富信息检索任务 |
| **[26] MoRE (Mixture‑of‑Retrieval Experts)** | 动态路由至 **多个检索专家**，基于 **Step‑wise Group Relative Policy Optimization (Step‑GRPO)** 进行细粒度奖励学习 | 开放域 QA（7%+ avg. 提升） |
| **[62] RAG‑Zeval** | 将 **faithfulness 与 correctness 评估** 视为 **规则引导推理**，使用 **RL** 训练紧凑评估模型，一次性输出解释 | 与 10× 参数模型相比实现 **更高人类相关度** |
| **[69] Agent‑UniRAG** | **统一** 单/多跳 RAG，LLM‑agent 按输入复杂度逐步决定 **single‑hop / multi‑hop** 流程 | 多种 RAG 基准，接近闭源模型表现 |
| **[63] MM‑UPT** | **无监督后训练**（两阶段：SFT + RL‑GRPO）实现 **自我生成数据** 的持续提升 | 在 **MathVista / We‑Math** 上提升 **4–6 %** |
| **[64] EvolveSearch** | **迭代自演化** 框架，将 **SFT + RL** 融合，无需外部标注的 **web search** 能力提升 | 七个 MHQA 基准上 **平均 +4.7 %** |
| **[70] Fusion Steering** | **全网络激活注入**（全层/分段）基于 **参考完成 + 模型解释** 计算 **Prompt‑specific delta**，使用 **Optuna** 优化 | 在 **SimpleQA** 中将准确率从 **3.5 % → 25.4 %** |
| **[71] Less, but Better (Layer‑wise MoE)** | **层级专家分配**，依据语言相似度确定每层新专家数量；前置 **分类器** 指导老语言路由 | 在 **单次 / 终身语言扩展** 中使用 **60 %** 更少专家仍领先基线 |
| **[78] Learning Composable Chains‑of‑Thought** | 将 **可组合 CoT** 形式化为 **结构化数据**，通过 **多任务学习 / 模型合并** 实现 **零样本** 组合推理 | 字符串操作与自然语言技能组合实验 |
| **[81] The Climb Carves Wisdom… (Noisy Rewards)** | 研究 **RL‑reward 噪声** 对推理模型的影响，提出 **Reasoning Pattern Reward (RPR)** 只奖励关键推理短语 | 在 **Qwen‑2.5‑7B** 上即使 **40 % 噪声** 仍能收敛至 **≈70 %** 准确率 |
| **[84] REAL (Program Analysis Feedback)** | 将 **程序分析报告 + 单元测试** 作为 **RL 奖励**，实现 **代码质量与功能** 双重提升 | 多数据集、不同模型规模的代码生成实验 |

**共性**：  
- **检索、生成与评估的闭环**（RAG‑Zeval、MoRE、Agent‑UniRAG）正逐步形成，强调 **对检索结果的细粒度控制与解释**。  
- **强化学习** 和 **自监督反馈**（RISE、VRAG‑RL、MM‑UPT、EvolveSearch）被用于 **提升检索质量、推理深度、以及多跳复杂性**。  
- **多专家 / 多模态检索**（MoRE、VRAG‑RL）以及 **层级 MoE**（Less, but Better）展示了 **跨模态、跨语言、跨任务的可扩展检索框架**。

**趋势**：  
1. **“检索+推理+评估” 三位一体**的统一框架将成为 RAG 研究的主流。  
2. **RL‑based 细粒度奖励**（Step‑GRPO、RPR）表明 **对推理过程的显式建模** 能显著抵御噪声与不完美检索。  
3. **可解释的激活控制（Fusion Steering）** 与 **多专家路由** 为 **安全/可控生成** 提供了新方向。

---

## 3️⃣ 多模态模型、安全与对抗评估  

| 论文 | 关键贡献 |
|------|----------|
| **[13] Seeing the Threat** | 对 **Vision‑Language Models (LVLMs)** 的 **对抗攻击表征** 进行系统分析，提出 **两阶段评估框架**（区分非遵守、拒绝、成功攻击）。提供 **规范化安全行为模型**。 |
| **[14] Pearl** | 构建 **阿拉伯语多模态指令数据集**（>309K 示例），并提供 **PEARL‑LITE / PEARL‑X** 子集，展示 **文化对齐** 对 LVLM 性能的显著提升。 |
| **[58] Advancing Multimodal Reasoning via RL with Cold Start** | 首次证明 **RL 前的 SFT 冷启动**（基于结构化 CoT）在 **多模态推理**（MathVista、We‑Math）上优于单独 SFT 或 RL。 |
| **[77] Spatial Knowledge Graph‑Guided Multimodal Synthesis (SKG2DATA)** | 使用 **空间知识图 (SKG)** 引导 **diffusion 生成模型** 与 **MLLM** 共同合成**空间一致**的图像‑文本对，显著提升 MLLM 的空间感知。 |
| **[101] VIGNETTE** | 大规模 **VQA 偏见基准**（30M+ 图像），从 **事实、感知、刻板印象、决策** 四个维度评估 **VLM** 的社会偏见。 |
| **[110] NegVQA** | 通过 **LLM‑生成否定化** 问题构造 **NegVQA**，发现 20+ SOTA VLM 在否定场景下表现显著下降，呈 **U‑形规模效应**。 |
