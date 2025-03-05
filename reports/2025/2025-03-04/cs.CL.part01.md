# 2025-03-04 · cs.CL · Part 1/1

> 论文数：65 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑03‑04 cs.CL 每日研究动态报告  
（共 65 篇论文，摘要均已严格引用，未加入推断信息）

---

## 一、热点概览

| 研究主题 | 代表性论文 | 主要趋势 |
|----------|------------|----------|
| **模型可靠性、Hallucination 与对齐** | 4 《Explicit Knowledge Boundary Modeling》(EKBM)、11 《DeLTa》、13 《Evolutionary Guided Decoding》、14 《Mask‑DPO》、24 《Rewarding Doubt》、38 《Q‑Filters》、39 《AlignDistil》、41 《Shakespearean Sparks》、43 《SteerConf》 | 通过显式知识边界、日志轨迹、价值函数迭代、细粒度事实对齐等方式，在不改模型结构的前提下提升事实性、推理一致性及校准能力。 |
| **推理/解码新范式** | 45 《UPFT》、29 《Multidimensional Consistency》、58 《Scaling Laws for Many‑Shot ICL》、8 《PromptCoT》、50 《LINGOLY‑TOO》 | “前缀自洽”“多维一致性”“自监督大规模示例生成”等方法把推理过程抽象为可重复、可压缩的子结构，显著降低标注成本并提升模型在数学与逻辑推理基准上的表现。 |
| **LLM Agent 与多任务规划** | 3 《ATLaS》、5 《Recipe2Plan》、30 《MPO》、21 《GA‑Rollback》、31 《Multilingual #StopAsianHate》中的多任务情境分析、32 《MCiteBench》（多模态引用） | 强调 **关键步骤提取**、**时间约束的并行调度**、**元计划优化** 与 **回滚机制**，从“全轨迹模仿”向“关键决策学习”转变，提升跨环境的鲁棒性与效率。 |
| **数据合成、微调与样本选择** | 6 《OmniSQL》、26 《EEMT/LLM‑PEE》、15 《EpicPRM》、12 《Add‑One‑In》、20 《LADM》、28 《LoRA‑Null》、34 《BatchGEMBA》、38 《Q‑Filters》 | 大规模 **合成数据**（Text‑to‑SQL、事件抽取、推理步骤） + **增量/比较式样本挑选**（Add‑One‑In、LADM），配合 **LoRA** 与 **KV‑Cache 压缩**，实现在低成本下的高质量微调。 |
| **安全、对抗与偏见** | 2 《Adversarial Tokenization》、36 《Implicit Bias Survey》、33 《Multilingual Previously Fact‑Checked Claim Detection》、34 《MCiteBench》、41 《Shakespearean Sparks》 | 新型攻击面（分词对抗）与 **隐式偏见测评** 被系统化；跨语言诈谣与多模态引证评估成为关注焦点。 |
| **个性化、差异化建模** | 18 《Difference‑aware User Modeling》、19 《COALITION》、31 《#StopAsianHate》用户分析、44 《FairSense‑AI》 | 通过 **用户间差异抽取**、**双模型互相辩论**、**多模态公平检测**，推动 LLM 向更细粒度的个人化与伦理合规方向发展。 |
| **可解释与知识注入** | 7 《AxBERT》、28 《LoRA‑Null》、42 《How‑LMs‑Track‑State》、45 《UPFT》、55 《SAFE》 | 结合 **关联知识网络**、**激活空间正交化**、**显式状态追踪**，提升模型可解释性并降低灾难性遗忘。 |
| **跨语言、跨模态评估** | 13 《AILS‑NTUA @ SemEval‑2025 Task 3/4》、23 《OkraLong》、32 《Column Type Annotation》、35 《TCM‑to‑WM Metaphor Decoding》、49 《Multilingual RC‑Attachment》、52 《Bangla Zero‑Shot MLC》 | 通过 **翻译‑增强**、**检索‑增强**、**多语言提示** 等手段，探索 LLM 在低资源语言与多模态场景下的表现瓶颈。 |

---

## 二、代表性工作细分

### 1. 模型可靠性与事实对齐  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| 4 | **Explicit Knowledge Boundary Modeling (EKBM)** | 引入“快思-慢想”双系统，先用快速模型输出带置信度的答案，低置信度时交给慢模型进行细化。 | **Hybrid训练管线**使模型自觉识别知识边界；兼顾准确性与计算成本。 | 在对话状态追踪任务上超越仅使用不确定性估计的基线，且保持低计算开销。 |
| 11 | **DeLTa** | 基于 **Logit Trajectory Prediction** 的解码策略，使用层间 logit 线性回归预测下一词概率。 | **无需模型结构改动**，仅在解码阶段调整概率分布。 | 在 TruthfulQA 提升 +4.9%，StrategyQA +8.1%，GSM8K +7.3%。 |
| 13 | **Evolutionary Guided Decoding** | 通过 **Value Exploration** 与 **Iterative Self‑Refinement** 迭代提升价值函数质量，实现更可靠的受控生成。 | 解决传统价值函数只在基策略轨迹上训练的分布差距。 | 在摘要、对话、指令跟随三类任务上显著提升对齐度并降低计算成本。 |
| 14 | **Mask‑DPO** | 在 DPO 基础上加入 **句子级事实掩码**，只在事实正确的句子上进行偏好学习，避免误惩罚。 | 细粒度事实对齐，提升 **Llama3.1‑8B** 在 ANAH 测试集从 49.19% → 77.53%。 | 同时在 Biography 数据集上实现 30.29% → 39.39% 的 FactScore 提升。 |
| 24 | **Rewarding Doubt** | RL‑based 方法直接在生成时学习 **校准置信度**，奖励函数为对数评分规则，惩罚过度或不足的置信度。 | 将 **置信度表达** 融入答案生成，而非后处理。 | 在未见任务上保持良好校准，显示出通用的“疑惑感”学习能力。 |
| 38 | **Q‑Filters** | 依据 **Q‑K 几何关系** 对 KV‑Cache 进行压缩，过滤不重要的键值对，兼容 FlashAttention。 | **训练‑免费**、仅用单一投影即可实现 32×压缩，仍保持 99% 精度。 | 在 needle‑in‑a‑haystack 检索任务和生成任务中均显著降低内存占用与 perplexity 下降。 |
| 39 | **AlignDistil** | 将 DPO 学到的奖励引入 **RLHF‑等价的 token‑level 蒸馏**，并利用 **对比 DPO** 生成更精细的奖励信号。 | **Token‑adaptive logit extrapolation** 防止单词过度/不足优化。 | 在多个基准上收敛更快、性能优于传统 RLHF 与 DPO。 |
| 41 | **Shakespearean Sparks** | 定量测量 **Hallucination 与 Creativity** 在不同层的权衡，提出 **HCL** 评价框架。 | 揭示较大模型在更浅层达到最佳“创意‑幻觉”平衡。 | 实验覆盖多种模型、规模，提供层级‑级别的调参依据。 |
| 43 | **SteerConf** | 通过 **steering prompts** 引导模型生成不同置信度输出，再用 **一致性度量** 对其校准。 | **零微调**、适用于已有 LLM（GPT‑3.5、LLaMA‑3、GPT‑4）。 | 在七个基准上显著提升校准度，证明“置信度引导”可作为轻量化对齐手段。 |

### 2. 推理与解码创新  

| 编号 | 论文 | 关键创新 | 场景/任务 | 成效 |
|------|------|----------|-----------|------|
| 8 | **PromptCoT** | 自动合成 Olympiad 级数学题，基于 **概念 + 推理路径** 的双层生成。 | 数学推理数据稀缺 | 在 GSM8K、MATH‑500、AIME2024 上均优于现有生成方法，且随数据规模提升仍保持优势。 |
| 29 | **Multidimensional Consistency** | 对数学题引入 **多维输入变体**（shot 顺序、表述、语言），通过一致性聚合提升解答准确度。 | GSM8K、MGSM | 小模型因跨维一致性聚合可明显提升；显示出“解答一致性=可信度”。 |
| 45 | **The First Few Tokens Are All You Need (UPFT)** | 只在 **8‑token 前缀** 上进行无监督微调，利用 **Prefix Self‑Consistency**。 | 多种推理基准 | 在不使用标注或大量采样的情况下匹配监督微调效果，训练时间‑75%，采样成本‑99%。 |
| 58 | **Scaling Laws for Many‑Shot ICL** | 将 **自生成标注** 与传统半监督学习框架统一，提出 **IterPSD**（迭代注释 + curriculum pseudo‑labeling）。 | 分类任务的多示例 ICL | 1 000+ 示例时性能最佳；IterPSD 在众多任务上再提升 6.8%。 |
| 50 | **LINGOLY‑TOO** | 对语言学奥林匹克题目进行 **正交文字扰动**，消除记忆/知识捷径，仅保留推理结构。 | 语言学推理基准 | 最高模型在原题 0.59 → 扰动后 0.48，验证了“真正的推理能力”。 |
| 47 | **ExpertGenQA** | 在铁路技术文档上生成 **结构化、层级化的 QA 对**（Topic + Style 分类），并对 **Bloom’s Taxonomy** 进行保持性分析。 | 专业领域 QA 生成 | 生成的 QA 在检索模型上提升 Top‑1 +13.02%，并实现 94.4% 话题覆盖。 |

### 3. LLM Agent、规划与多任务  

| 编号 | 论文 | 研究目标 | 方法要点 | 实验结论 |
|------|------|----------|----------|----------|
| 3 | **ATLaS** | 只在 **关键步骤**（规划、子任务推理）上微调 LLM Agent，降低过拟合风险。 | 通过**关键步骤识别**并在 30% 样本上微调。 | 在多环境实验中，ATLaS 超越全轨迹微调及最新开源 Agent。 |
| 5 | **Recipe2Plan** | 评估 LLM Agent 在 **真实烹饪** 场景中兼顾 **并行执行** 与 **时间约束**。 | 基于 **Recipe2Plan** 基准，要求动作间的时序约束。 | 现有模型在效率‑可行性平衡上表现不足，突显时序感知需求。 |
| 30 | **MPO** | 通过 **Meta Plan Optimization** 为 Agent 提供高层 “元计划” 引导，实现 **计划优化的持续迭代**。 | 元计划在执行后根据反馈自动优化。 | 在两大任务上显著超过基线，且为 **plug‑and‑play** 方案。 |
| 21 | **GA‑Rollback** | 解决 LLM Agent **单向错误传播**（每一步都永远写入轨迹）的根本问题。 | 生成器→助理检查→发现错误即 **回滚**，并提供两套额外策略。 | 在三大基准上显著提升，兼容现有方法。 |
| 31 | **#StopAsianHate 多语言分析** | 关注 **跨语言、跨国界** 的社会运动，提供 **多语言**（60 语言）语料与话题/用户分析。 | 结合 **topic modeling、user modeling、手工标注**。 | 发现 K‑pop 群体在非英语言中延续时间最长，提示社交运动的跨文化传播模式。 |
| 32 | **MCiteBench** | 评估 **多模态 LLM** 在生成 **带引用文本** 时的 grounding 能力。 | 采用学术论文与审稿交互的多模态数据。 | 当前 MLLM 在多模态输入下引用可靠性差，呈现显著 **模态偏倚**。 |
| 33 | **Multilingual Previously Fact‑Checked Claim Detection** | 自动检测跨语言已验事实的声明，缓解重复 Fact‑Check。 | 7 个 LLM 在 20 语言的 **单语 & 跨语** 场景评测。 | 高资源语言表现良好，低资源语言需 **先译英** 以提升效果。 |
| 34 | **BatchGEMBA** | 将 **机器翻译质量评估** 中的 **单例 Prompt** 批量化，并配合 **Prompt Compression**。 | 2‑4× token 降低，压缩后质量基本保持。 | GPT‑4o 在 batch‑4 时保留 90% 基线性能，展示 **高效评估** 可能。 |
| 35 | **TCM‑to‑WM Metaphor Decoding** | 用 **多代理 + Chain‑of‑Thought** 将中医隐喻映射到西医机制。 | 代理：TCM Expert、WM Expert、Coordinator；使用显式 CoT。 | 设计完备，尚未有实验结果，提供跨医学语言的 **框架蓝图**。 |
| 36 | **Implicit Bias Survey** | 系统回顾 LLM 中 **隐式偏见** 的心理学理论、检测方法与度量指标。 | 分类 ‑ IAT、任务生成、决策三类检测；单值/比较值指标。 | 为后续 **偏见缓解** 研究提供结构化参考。 |
| 40 | **Rewarding Doubt**（已列在可靠性） | 同上，补充对 **置信度
