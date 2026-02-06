# 2026-02-05 · cs.CL · Part 1/1

> 论文数：60 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑05 **cs.CL** 研究动态报告  

**概览**：本日共收录 60 篇稿件，围绕 **多语言评测、模型协作与自我进化、内容安全/版权防护、检索增强与联邦学习、长上下文/高效推理、对齐与偏好学习、评估基准创新、以及面向 LLM‑Agent 的记忆/世界模型** 等九大热点展开。大多数工作聚焦在 **如何在资源受限、跨语言、跨模态或长期交互的真实场景中提升 LLM 的效能、可靠性与安全性**。以下按热点划分，先整体归纳共性趋势，再逐篇阐述核心贡献、方法细节、实验设定与关键发现，并给出面向非专业读者的科普解释。

---

## 1. 多语言与本土化评测  
### 1.1 共享趋势  
* **语言偏倚仍然显著**：多数英文主流模型在非英文任务（尤其是希腊语、阿拉伯语、土耳其语、希伯来语）上出现显著性能下降或错误倾向。  
* **本土化基准缺口**：传统评测大多依赖机器翻译或英语原生数据，难以捕捉目标语言的文化、术语及教育体系特性。  
* **规模‑质量平衡**：随着 **Data Wall**（高质量文本枯竭）出现，研究者转向 **动态数据筛选**（OPUS）与 **多语言全覆盖**（EuroLLM‑22B） 的方向。  

### 1.2 代表性工作与亮点  

| 编号 | 论文 | 任务/数据 | 关键贡献 |
|------|------|-----------|----------|
| **[1]** | **GreekMMLU** | 21 805 条多选题，45 个学科（希腊语） | 首个**原生希腊语**大规模多任务基准，提供公开/私有两套数据集；系统评估 80+ LLM，发现开放模型与针对性希腊语微调模型之间存在 **30%+** 的性能鸿沟，分析模型规模、适配与 prompting 对希腊语能力的影响。 |
| **[16]** | **Cross‑Lingual Empirical Evaluation of LLMs for Arabic Medical Tasks** | 医疗问答（Arabic vs English） | 首次对 **阿拉伯语医学 QA** 进行跨语言对标，揭示语言驱动的 **10‑15%** 性能差距随任务复杂度放大；通过 **Tokenization fragmentation** 分析说明阿拉伯语词形分割导致上下文破碎。 |
| **[31]** | **Modelling the Morphology of Verbal Paradigms… Turkish & Hebrew** | 动词形态建模 | 对比 **字符‑级、子词‑级、形位‑级** 分词对土耳其语（黏着）与希伯来语（非线性）动词的建模效果；发现 **形位感知分词** 在希伯来语上显著提升；为多语言模型的 **词法适配** 提供实证指引。 |
| **[46]** | **Polyglots or Multitudes? Multilingual LLM Answers to Value‑laden MCQs** | 价值导向选择题（8 种欧盟语言） | 通过 **MEVS** 数据集检验多语言 LLM 在价值取向 MCQ 上的一致性，发现即使是 **指令微调的大模型** 也会在某些问题上表现出语言特定的价值偏差。 |
| **[42]** | **EuroLLM‑22B** | 24 种 EU 官方语言 + 11 其他语言 | 从 **零开始** 训练 22 B 参数的多语言模型，提供统一的 **Tokenizer、EuroBlocks** 数据集以及完整的训练/评估代码，证明在 **同等规模下** 可实现跨语言推理与翻译的“均衡”性能。 |
| **[47]** | **Self‑Improving Multilingual Long Reasoning via Translation‑Reasoning Integrated Training (TRIT)** | 多语言数学推理（MMATH） | 将 **翻译任务** 与 **长期推理** 融合为统一的自监督目标，显著提升非英语数学 QA 的 **语言一致性** 与 **答案正确率**（+7%）。 |
| **[32]** | **MedErrBench** | 医疗错误检测/纠正（英、阿、中文） | 首个 **三语医学错误基准**，覆盖 10 种错误类型并配备临床专家标注；实验显示现有通用 LLM 在 **非英文** 场景的错误定位准确率下降 20‑30%。 |

### 1.3 科普解释  
> **为什么“本土化”评测如此重要？**  
> 语言不是简单的文字转写，背后蕴含 **语法、词形变化、教育体系和文化常识**。如果只用英文数据训练模型，再用机器翻译的希腊语或阿拉伯语测评，模型可能在看似“对”的答案上被误导，导致 **对当地用户的误导或安全风险**。因此，像 **GreekMMLU**、**EuroLLM** 这类原生语言基准，为评估模型真正的语言理解能力提供了“金标准”。  

---

## 2. 模型协作、自我进化与高效推理  
### 2.1 共享趋势  
* **多模型协作**（model collaboration）已成为提升单模型推理质量的“外部记忆”。  
* **蒸馏+进化循环**：将协作结果压缩进单模型，再让压缩后的模型回到协作环，形成 **“单‑多‑进化环”**（Single‑Multi Evolution Loop）。  
* **轻量化引导**：在推理阶段仅让大模型 **“点睛”** 少量关键位置（MentorCollab），实现 **成本‑性能 3‑8 倍** 的提升。  

### 2.2 代表性工作  

| 编号 | 论文 | 方法概览 | 主要实验 |
|------|------|----------|----------|
| **[2]** | **Among Us: Measuring and Mitigating Malicious Contributions in Model Collaboration Systems** | 构造四类**恶意模型**（误导、投机、偏见、拒答）并插入四种主流协作框架；提出 **外部监督**（supervisor）过滤机制 | 在 10 个数据集上，恶意模型导致 **≈7%** 性能下降；监督机制恢复 **95%** 受损性能。 |
| **[3]** | **The Single‑Multi Evolution Loop for Self‑Improving Model Collaboration Systems** | **协作→蒸馏→再协作** 的循环；每轮蒸馏提升单模型 8% 以上，循环后协作整体提升 14.9% | 覆盖 7 种协作策略、15 项任务（QA、推理、事实性等）。 |
| **[13]** | **MentorCollab: Selective Large‑to‑Small Inference‑Time Guidance for Efficient Reasoning** | 在推理时 **随机抽样** 检测大模型与小模型的分歧；若分歧显著，使用 **轻量 verifier** 决定是否让小模型 **短段** 借助大模型的答案 | 12/15 任务提升，平均 **+3%**（最高 **+8%**），仅 **18.4%** token 由大模型生成。 |
| **[14]** | **How Do Language Models Acquire Character‑Level Information?** | 系统对比 **不同 tokenization、预训练语料** 下模型对字符信息的自发学习；区分 **merge‑rule、正字法约束** 与 **语义、句法** 两类因子 | 发现字符层信息大多来源于 **分词规则**，而语义关联则独立于分词。 |
| **[15]** | **Mining or Synthesis? Rethinking Exploration Efficiency in Iterative Alignment of Mathematical Reasoning** | 将 **Best‑of‑N** 采样的 “挖掘” 替换为 **生成‑式纠错**（PACE），只需 **N=2‑3** 采样 | 以 **1/5** 计算量匹配甚至超越 **DPO‑R1 (N=16)**，抗标签噪声能力提升显著。 |
| **[19]** | **Late‑to‑Early Training (LET)** | 用 **后期大模型的高层表征** 指导 **早期层** 的学习，实现 **层‑步互惠** 加速收敛 | 1.4 B 模型在 Pile 上 **1.6×** 加速、下游任务 **+5%**；对 7 B 也有相似收益。 |
| **[20]** | **OPUS: Efficient and Principled Data Selection in LLM Pre‑training** | 动态数据筛选 **Optimizer‑induced Projected Utility Selection**，在 **更新空间** 中投影有效梯度，使用 **Ghost+CountSketch** 低开销实现 | 在 **FineWeb**、**FineWeb‑Edu** 上，用 **30B** 令牌代替 **200B**，仍超越工业基线；继续预训练 **Qwen3‑8B‑Base** 时只需 **0.5B** 令牌即可匹配 **3B** 全量效果。 |
| **[22]** | **Once Correct, Still Wrong: Counterfactual Hallucination in Multilingual Vision‑Language Models** | 多语言（英、阿、方言）多文化 **对抗式** 基准 **M²CQA**，衡量模型在已正确回答真实陈述后 **接受错误对照** 的倾向（CFHR） | CFHR 在阿拉伯语（尤其方言）上显著上升；**先推理后解释** 能降低幻觉。 |
| **[24]** | **Structured Context Engineering for File‑Native Agentic Systems** | 大规模实验评估 **YAML/Markdown/JSON/TOON** 等结构化上下文对 **SQL 生成** 的影响 | 前沿模型（Claude/GPT/Gemini）在文件‑检索模式下 **+2.7%**，但开源模型整体下降 **7.7%**；格式本身对整体准确率影响不大，模型能力是主导因素。 |
| **[30]** | **CASTLE: Benchmark for Student‑Tailored Personalized Safety** | 以 **教育心理学** 为框架，构建 15 类安全风险、14 类学生属性的 92 k 双语场景 | 18 种 SOTA LLM 平均安全得分仅 **2.3/5**，显示个性化安全仍是未解难题。 |
| **[36]** | **LongR: Unleashing Long‑Context Reasoning via RL with Dense Utility Rewards** | 引入 **“Think‑and‑Read”** 交叉检索 + **密度奖励**（信息增益），对长文档进行细粒度推理 | 在 **LongBench v2** 上提升 **9%**，对多种 RL 算法均有增益。 |
| **[38]** | **Reinforcement World Model Learning (RWML)** | 为 LLM 代理学习 **行动条件化的世界模型**，通过 **sim‑to‑real 奖励** 对齐模拟与真实状态 | 在 **ALFWorld**、**τ² Bench** 上分别提升 **6.9/5.7** 分，且比纯任务奖励更稳。 |
| **[39]** | **OdysseyArena: Benchmarking LLMs for Long‑Horizon, Active and Inductive Interactions** | 设计 **inductive** 交互任务，要求模型自行发现转移律；提供 **Lite**（120 任务）与 **Challenge**（>200 步）两套评测 | 15+ 前沿模型仍在 **inductive** 场景表现低于 30%，凸显长期主动学习的瓶颈。 |
| **[45]** | **KV‑CoRE: Benchmarking Data‑Dependent Low‑Rank Compressibility of KV‑Caches** | 用 **SVD** 评估 **kv‑cache** 的 **低秩可压缩性**，提供 **Normalized Effective Rank** 作为压缩度量 | 在 5 种英文域、16 种语言上发现 **模型结构** 与 **训练数据覆盖** 对 compressibility 影响显著，为动态缓存压缩提供基准。 |
| **[49]** | **DSB: Dynamic Sliding Block Scheduling for Diffusion LLMs** | 为 **扩散式 LLM** 设计 **动态块大小** 调度与 **DSB Cache**，取代固定块的低效策略 | 在多模型、多基准上提升生成质量并显著加速推理。 |
| **[53]** | **DFlash: Block Diffusion for Flash Speculative Decoding** | 将 **扩散模型** 作为 **draft**（草稿）在 **speculative decoding** 中并行生成块；通过 **上下文特征** 条件化提升草稿质量 | 最高实现 **6×** 无损加速，超过最先进的 EAGLE‑3。 |
| **[54]** | **COVER: Context‑Preserving Verification for Fast Revocable Diffusion Decoding** | 在 **revocable diffusion** 中使用 **leave‑one‑out** 验证并通过 KV‑cache 覆盖保持上下文，抑制 **flip‑flop** 现象 | 大幅降低不必要的修正次数，提升速度且保持质量。 |

### 2.3 科普解释  
> **为何要“让模型相互帮助”？**  
> 单个 LLM 需要 **大量显存** 与 **推理时间** 才能表现出强推理能力。**模型协作**（比如多个模型一起 debate）可以把不同模型的优势互补，但如果每次都调动全部模型，成本极高。**蒸馏** 把协作得到的“答案模式”压缩进一个 **小模型**，再让这个小模型回到协作环中，形成 **自我进化循环**。这让 **推理成本接近单模型**，而 **表现却保持多模型的协同增益**。  

---

## 3. 内容安全、版权与对抗攻击  
### 3.1 共享趋势  
* **开源模型的安全潜力**正逐步被证实（如 Bluesky 内容审查实验），但 **误报/漏报** 与 **偏差** 仍需系统化评估。  
* **版权泄漏检测**从静态判别向 **交互式取证** 转变（Copyright Detective）。  
* **前沿 jailbreak** 通过 **因果前门（Front‑Door）** 结构化干预实现更 **可解释、低成本** 的攻击（CFA²）。  

### 3.2 代表性工作  

| 编号 | 论文 | 任务/场景 | 方法亮点 |
|------|------|-----------|----------|
| **[4]** | **Are Open‑Weight LLMs Ready for Social Media Moderation?** | Bluesky 平台有害内容检测 | 对比 7 种模型（4 付费、3 开源），发现开源模型在 **敏
