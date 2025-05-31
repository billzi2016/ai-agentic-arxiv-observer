# 2025-05-30 · cs.CL · Part 1/1

> 论文数：123 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑05‑30 cs.CL 每日研究动态报告**  
（基于当天收录的 123 篇论文标题与摘要，全部依据原文撰写，未作虚构或推断）

---

## 一、热点方向概览

| 序号 | 研究热点 | 关键子议题 | 代表性论文（标题） |
|------|-----------|------------|-------------------|
| 1 | **LLM 推理与工具化的强化学习** | • 代码/医学/社交推理的 RL‑VR（可验证奖励）<br>• 细粒度步骤审计和自我纠错<br>• 多模态/多任务统一奖励 | “Training LLMs for EHR‑Based Reasoning Tasks via Reinforcement Learning”; “Mixed‑R1: Unified Reward Perspective For Reasoning Capability in Multimodal Large Language Models”; “Proactive Guidance of Multi‑Turn Conversation in Industrial Search”; “Reasoning Models Hallucinate More: Factuality‑Aware Reinforcement Learning for Large Reasoning Models”; “TimeHC‑RL: Temporal‑aware Hierarchical Cognitive Reinforcement Learning for Enhancing LLMs' Social Intelligence” |
| 2 | **检索增强生成（RAG）及其鲁棒性** | • 线索‑锚定推理（ClueAnchor）<br>• 多模态证据顺序偏差（Position Sensitivity）<br>• 证据噪声与知识保留 | “ClueAnchor: Clue‑Anchored Knowledge Reasoning Exploration and Optimization for Retrieval‑Augmented Generation”; “Who is in the Spotlight: The Hidden Bias Undermining Multimodal Retrieval‑Augmented Generation”; “Mamba Knockout for Unraveling Factual Information Flow” |
| 3 | **可解释性、审计与安全** | • 半结构化推理审计（SSRMs）<br>• 模型去学习与子空间投影<br>• 数据泄漏检测与清洗基准<br>• 偏见、种族盲点、危害评分 | “Semi‑structured LLM Reasoners Can Be Rigorously Audited”; “Model Unlearning via Sparse Autoencoder Subspace Guided Projections”; “Simulating Training Data Leakage in Multiple‑Choice Benchmarks for LLM Evaluation”; “Aligned but Blind: Alignment Increases Implicit Bias by Reducing Awareness of Race”; “TRIDENT: Enhancing Large Language Model Safety with Tri‑Dimensional Diversified Red‑Teaming Data Synthesis” |
| 4 | **低资源适配 & 跨语言/跨模态迁移** | • LoRA 合并 + 参数剪枝<br>• 多语言安全与安全评估缺口<br>• 代码‑混合 MT 与多语言情感基准<br>• 语言‑思维（L2T）提示 | “Adaptive LoRA Merge with Parameter Pruning for Low‑Resource Generation”; “The State of Multilingual LLM Safety Research: From Measuring the Language Gap to Mitigating It”; “VietMix: A Naturally‑Occurring Parallel Corpus and Augmentation Framework for Vietnamese‑English Code‑Mixed Machine Translation”; “When Language Shapes Thought: Cross‑Lingual Transfer of Factual Knowledge in Question Answering”; “Multilingual Gloss‑free Sign Language Translation: Towards Building a Sign Language Foundation Model” |
| 5 | **新基准与评测框架** | • 编码测试集（HardTests）<br>• 科学知识更新（ScienceMeter）<br>• 深层认知任务（DeepQuestion）<br>• 多模态情感评测（MMAFFBen）<br>• 法律文本质量评估（LegalEval‑Q） | “HardTests: Synthesizing High‑Quality Test Cases for LLM Coding”; “ScienceMeter: Tracking Scientific Knowledge Updates in Language Models”; “DeepQuestion: Systematic Generation of Real‑World Challenges for Evaluating LLMs Performance”; “MMAFFBen: A Multilingual and Multimodal Affective Analysis Benchmark for Evaluating LLMs and VLMs”; “LegalEval‑Q: A New Benchmark for The Quality Evaluation of LLM‑Generated Legal Text” |
| 6 | **推理过程的结构化与压缩** | • KV‑Cache 冗余压缩（R‑KV）<br>• 自规约推理（CLaSp、A*‑Thought）<br>• 早停与关键‑Token 可靠性模型 | “R‑KV: Redundancy‑aware KV Cache Compression for Reasoning Models”; “CLaSp: In‑Context Layer Skip for Self‑Speculative Decoding”; “A*‑Thought: Efficient Reasoning via Bidirectional Compression for Low‑Resource Settings”; “Beyond Exponential Decay: Rethinking Error Accumulation in Large Language Models” |
| 7 | **人类标注与偏好数据的新方法** | • 直觉模糊集合用于偏好标注<br>• 角色‑扮演多视角情感预测<br>• 任务‑间演示迁移（CrossICL） | “Intuitionistic Fuzzy Sets for Large Language Model Data Annotation: A Novel Approach to Side‑by‑Side Preference Labeling”; “Context‑Aware Sentiment Forecasting via LLM‑based Multi‑Perspective Role‑Playing Agents”; “CrossICL: Cross‑Task In‑Context Learning via Unsupervised Demonstration Transfer” |
| 8 | **模型规模与参数效用的重新思考** | • “优势参数”扩张（APEX）<br>• 低‑算力蒸馏（LinearPatch）<br>• Dropout 在单轮预训练中的作用 | “Advantageous Parameter Expansion Training Makes Better Large Language Models”; “A Simple Linear Patch Revives Layer‑Pruned Large Language Models”; “Drop Dropout on Single‑Epoch Language Model Pretraining” |

---

## 二、代表性工作详解（按主题归类）

### 1. LLM 推理与强化学习（RLVR）

| 论文 | 核心贡献 | 方法亮点 | 任务/场景 |
|------|----------|----------|-----------|
| **Training LLMs for EHR‑Based Reasoning Tasks via Reinforcement Learning** | 提出 *EHRMIND* 两阶段方案：SFT 暖身注入缺失医学知识 → RLVR 强化结果正确性。 | ① 轻量级 SFT 稳定后续 RL；② 可解释的结构化输出。 | 医学计算（MEDCALC）、患者‑试验匹配、疾病诊断（EHRSHOT）。 |
| **Mixed‑R1: Unified Reward Perspective For Reasoning Capability in Multimodal Large Language Models** | 统一四类奖励（匹配、图表、IoU、开放式）并构建 45K 高质量后训练数据。 | ① Mixed‑Reward 通过 BMAS（双向最大‑平均相似度）评估长文本；② 兼容 Qwen2.5‑VL、Intern‑VL 等多模态模型。 | 多模态推理（数学、图表、视觉定位、长文生成）。 |
| **Proactive Guidance of Multi‑Turn Conversation in Industrial Search** | 两阶段框架：G‑SFT（目标自适应监督微调）+ C‑RL（点击‑导向 RL）实现 86% 离线准确率、25% CTR 提升。 | ① 目标适配代理捕捉用户意图转变；② 生成‑排序范式利用点击对进行偏好学习。 | 百度搜索 AI 助手的多轮搜索对话系统。 |
| **Reasoning Models Hallucinate More: Factuality‑Aware Reinforcement Learning for Large Reasoning Models** | 分析 RL‑fine‑tuning 导致幻觉上升的原因；提出 *FSPO* 在每一步加入事实校验。 | 基于证据的 token‑level advantage 调整，显著降低幻觉并提升准确度。 | 数学推理、幻觉评测（Qwen2.5、Llama 系列）。 |
| **TimeHC‑RL: Temporal‑aware Hierarchical Cognitive Reinforcement Learning** | 引入系统 1/2（直觉‑深思）与时间维度的层级 RL，提升社交智能。 | 与 5 其它后训练范式及 2 种测试时干预进行系统性对比。 | 社交推理、礼仪/伦理对话等社交情境。 |
| **Reflect, Retry, Reward: Self‑Improving LLMs via Reinforcement Learning** | 通过“失败‑自省‑再尝试”生成自省文本并对成功的自省阶段奖励，实现 34% 以上的数学/函数调用提升。 | 小模型（1.5‑7B）在相同算力下超越大模型 10 倍以上。 | 代码/数学等可验证任务，接受二元成功信号。 |

**趋势**：从单一任务的 RLVR 向 **多任务统一奖励**、**可解释/可审计的 RL 过程** 迁移；同时关注 **幻觉抑制** 与 **社交情境** 的认知模型（System‑1/2）。  

---

### 2. 检索增强生成（RAG）与证据鲁棒性

| 论文 | 核心贡献 | 方法亮点 | 评测/数据 |
|------|----------|----------|-----------|
| **ClueAnchor** | 抽取检索文档中的关键线索，生成多条推理路径并通过奖励优化选择最佳路径。 | ① 关键线索抽取 (Clue Extraction)；② 多路径探索 + Preference‑Based Reward。 | 超越现有 RAG 基线，提升推理完整性与抗噪声能力。 |
| **Who is in the Spotlight** | 首次系统化测量多模态 RAG 中 **证据顺序偏差**，提出 Position Sensitivity Index (PSI_p)。 | ① 在文本、图像、混合三种模态下对证据位置进行控制实验；② 可视化层级注意力分布。 | 证据位置呈 U‑形影响，位置偏差随检索范围对数增长。 |
| **Mamba Knockout** | 将 Transformer 的 Attention‑Knockout 方法迁移至 Mamba‑SSM，解释事实信息流动。 | ① 通过 “Knockout” 定位信息传递节点；② 对比 Mamba 与 Transformer 的信息模式。 | 揭示 Mamba 在主题词信息出现层次上的共性与差异。 |
| **R‑KV** | 针对 chain‑of‑thought 推理产生的长 KV 缓存，提出冗余感知压缩，仅用 10% 缓存保留近 100% 性能。 | ① 识别冗余 token；② 10% 缓存实现 90% 内存节省、6.6× 吞吐提升。 | 两大数学推理数据集实验。 |
| **CLaSp** | 在 **自规约推理**（Speculative Decoding）中使用层跳策略，无需额外草稿模型。 | ① 动态规划挑选跳层；② 验证阶段后可动态调整。 | 在 LLaMA3 系列实现 1.3‑1.7× 加速且保持文本分布。 |
| **A*‑Thought** | 将推理链视为搜索树，使用 A* 与双向重要性估计压缩 CoT。 | ① 成本函数结合信息密度；② 约 50% token 减少、性能提升 2.39×（QwQ‑32B）。 | 多个高级数学任务验证。 |

**趋势**：从 **“如何提升检索质量”** 到 **“如何让模型在噪声/顺序变化中保持鲁棒”**，并辅以 **缓存压缩、层跳、搜索压缩** 等高效推理技术，显著降低算力需求。

---

### 3. 可解释性、审计与安全

| 论文 | 关键发现/方法 | 应用场景 |
|------|----------------|----------|
| **Semi‑structured LLM Reasoners Can Be Rigorously Audited** | 让模型输出 Python‑风格的半结构化推理轨迹，可用 DSL、LLM 生成审计或概率典型性审计定位错误。 | 12 项基准、2 类模型族的准确性保持。 |
| **Model Unlearning via Sparse Autoencoder Subspace Guided Projections** | 使用 SAE 提取特征子空间，引导“删除”特定知识；在 WMDP‑Cyber 集上降低有害知识 3.22% 并提升对抗鲁棒性。 | 隐私/安全需求的知识删除。 |
| **Simulating Training Data Leakage in Multiple‑Choice Benchmarks for LLM Evaluation** | 对比 n‑gram、置换与半‑半问题三种检测技术，确认 n‑gram 在实例级检测上 F1 最高；清洗 MMLU、HellaSwag，重新评估 LLM。 | 数据泄漏检测与基准清理。 |
| **Aligned but Blind** | 对齐后模型在早层对种族概念的激活显著减弱，导致隐式偏见增加；提出在早层强制种族概念激活的干预。 | 解决对齐导致的隐形种族偏见。 |
| **TRIDENT** | 通过 3 维度（词汇多样性、恶意意图、越狱手段）自动生成安全对齐数据集，Fine‑tune Llama 3.1‑8B 在 Harm Score 与攻击成功率上均有显著下降。 | 大模型安全数据构建与评估。 |
| **Intuitionistic Fuzzy Sets for Large Language Model Data Annotation** | 引入 IFS 记录偏好的“隶属、非隶属、犹豫”三维信息，提升标注一致性 12.3% win‑rate，标注时间 15.7% 缩短。 | 人类偏好数据质量提升，服务 RLHF、DPO。 |
| **Rationales Are Not Silver Bullets** | 系统实验发现理性注释并非总提升性能；在任务难度高时可提升可靠性；性能‑可靠性提升呈线性关系。 | 为理性注释使用提供实证规范。 |
| **Tag‑Evol** | 使用知识标签注入指令进化，实现比 Evol‑Instruct 更高效且多样的硬样本生成。 | 指令微调数据合成。 |
| **CrossICL** | 跨任务演示迁移的两阶段对齐策略，利用 875 项 Super‑NI 任务和 GPT‑4o 等 6 类模型验证跨任务 Demonstration 的有效性。 | 减少人为演示负担的 ICL。 |
| **HardTests** | 构建 47k 竞赛编程题目与高质量合成测试集，精度提升 11.3%·召回提升 17.5%，对模型训练也有正向作用。 | LLM 代码生成评
