# 2025-05-19 · cs.AI · Part 1/1

> 论文数：57 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2025‑05‑19 cs.AI 研究动态报告  
**数据来源**：本日 arXiv cs.AI 类别共 57 篇论文（标题 + 摘要）。报告全部基于摘要内容，未进行任何推断或捏造。专有名词、模型/数据集/方法名称均保留原文英文。

---

### Ⅰ 热点方向概览  

| 方向 | 关注点 | 代表性工作（摘要关键词） |
|------|--------|---------------------------|
| **多模态/跨模态推理与机器人** | 将大型多模态模型（LMM）用于直接推理、规划或机器人操作。 | ReasonManip、MindOmni、MM‑PRM、ViPlan、Reasoning BO、TIME、OSWorld‑G、Jedi、ReasonManip、Robot Manipulation |
| **LLM 安全、对齐与可信度** | 人格/欺骗、形式化公平、对抗测试、推理幻觉、元认知监控、计费透明度等。 | Bullying the Machine、Language Models That Walk the Talk、The Traitors、Adversarial Testing、Detection and Mitigation of Hallucination、Metacognitive Monitoring、CoIn、Counter‑Inferential、RISE |
| **符号/结构化推理与知识图谱** | 自动定理证明、时序知识图谱、PDDL 规划、知识图谱交互。 | Ineq‑Comp、MT‑Path、LLM‑KG‑Bench 3.0、PDDLego、Temporal KG、Reasoning BO、CompeteSMoE、Exploit Symbolic Heuristics, etc. |
| **评估基准与细粒度评价** | 多任务、多模态、情感、时间推理、对齐度量、难度标度等。 | DIAMONDs、TIME、FRABench & UFEval、AGI‑Elo、CoT‑Kinetics、UFEval、MM‑K12、Causal Pitfalls |
| **训练/微调新范式** | 数据平衡、稀疏专家、密集通信、强化学习、warm‑up、提示稳定性、稀疏特征对齐等。 | IDEAL、LMNet、StarFT、CompeteSMoE、Warm Up Before You Train、A*‑Decoding、Prompt Stability、Causal Head Gating、CAIM |
| **认知/元认知与模型解释** | 稀有 token 神经元、稀疏专家竞争、注意力头因果角色、元认知空间、思维草稿可信度。 | Emergent Specialization、Rare Token Neurons、Causal Head Gating、Metacognitive Monitoring、Thinking Draft Faithfulness |
| **AI 在具体行业/科学任务的应用** | 机器人操作、医学胚胎评估、道路安全、自动科学发现、数学知识图谱等。 | ReasonManip、Embryo Grading Review、Roadway Safety Review、Robin、AutoMathKG、MM‑PRM、ReasonManip、ReasonManip、ReasonManip (机器人) |

> **整体趋势**：  
> 1. **跨模态推理向实际执行迈进**——从“理解图像/文本”转向“生成动作/规划”。  
> 2. **安全与可解释性同步深化**——人格条件、欺骗实验、形式化公平证书以及对隐藏推理过程的审计成为热点。  
> 3. **结构化/符号推理重新获得关注**——在时序知识图谱、自动定理证明、PDDL‑style 规划等领域出现大量基准与方法。  
> 4. **评价体系细化**——从单一指标转向多任务、多层级、难度感知以及跨模态细粒度评估。  
> 5. **训练效率与资源利用率提升**——稀疏专家竞争、密集通信、激励式 warm‑up、提示稳定性等技术快速涌现。  

---

### Ⅱ 代表性工作细分与核心贡献  

#### 1. 多模态/跨模态推理与机器人  

| 编号 | 题目 | 核心贡献/方法 | 任务场景与实验 | 亮点 / 与同类工作差异 |
|------|------|----------------|----------------|--------------------------|
| 6 | **Incentivizing Multimodal Reasoning in Large Models for Direct Robot Manipulation** | 提出 **ReasonManip**：在多模态模型上生成语言化的下一目标，而非单独的动作头；采用新轴表示法取代欧拉角，兼容语言空间；两阶段数据生成：① 高质量多轮对话推理数据 ② 强化学习微调。 | 机器人操控（抓取、旋转），在模拟与实物之间的 zero‑shot / sim‑to‑real 转移。 | ① 语言层面的空间表示更易解释；② 通过少量高质量推理数据实现强泛化；③ 将系统 2 级推理能力直接嵌入控制回路。 |
| 21 | **MindOmni: Unleashing Reasoning Generation in Vision Language Models with RGPO** | 统一的 **VLM** + **decoder‑only diffusion**；三阶段训练：① 统一模型结构；② CoT 指令微调；③ **RGPO**（Reasoning Generation Policy Optimization）使用多模态反馈进行强化学习。 | 视觉理解 + 生成（含数学 CoT），在多个理解与生成基准上显著超越。 | 首次将 RL（RGPO）直接用于多模态 CoT 生成，表现出强的数理推理能力。 |
| 41 | **MM‑PRM: Enhancing Multimodal Mathematical Reasoning with Scalable Step‑Level Supervision** | 构建 **MM‑Policy**（强 multimodal 数学模型）+ **MM‑K12**（10k 题目）+ 大规模 **step‑level** 伪标注（700k 步） via MCTS；训练 **Process Reward Model (PRM)** 为 Best‑of‑N 采样打分。 | 多模态数学推理（图‑文融合），在内外部基准（OlympiadBench、MathVista 等）均提升。 | 通过自动化的步骤标注实现大规模过程监督，显著提升推理鲁棒性；无需人工标注。 |
| 27 | **ViPlan: A Benchmark for Visual Planning with Symbolic Predicates and Vision‑Language Models** | 首个同时支持 **VLM‑as‑grounder** 与 **VLM‑as‑planner** 的视觉规划基准；两大域：Blocksworld（需准确图像 grounding）与 Household Robotics（语言知识更关键）。 | 通过评测发现：在 Blocksworld 中 grounding‑driven 方法占优势；在家居任务中直接规划更有效。 | 为两类视觉规划方案提供统一评测平台，并在实验中揭示两者的互补局限。 |
| 13 | **Reasoning BO: Enhancing Bayesian Optimization with Long‑Context Reasoning Power of LLMs** | 将 **LLM** 推理融合到 **Bayesian Optimization**（BO）循环：多代理 + 知识图谱累计知识；实时提供解释性采样建议。 | 10 项包括合成函数与真实工业任务（如 Direct Arylation），实现 **60.7 %** 收率（对比 BO 25.2 %）。 | 通过 LLM 长上下文推理提升 BO 探索效率，并展示对小模型的 RL‑fine‑tune 也能匹配大模型。 |
| 18 | **TIME: A Multi‑level Benchmark for Temporal Reasoning of LLMs in Real‑World Scenarios** | 38 522 条 QA，3 层 11 子任务，覆盖 Wiki、News、Dialogue；提供 **TIME‑Lite** 人工标注子集。 | 系统评估 LLM 在密集时间信息、快速事件变化、社交交互依赖三大真实挑战上的表现。 | 首个兼顾规模与细粒度的真实场景时间推理基准，推动模型对时间依赖的系统评估。 |
| 4 | **Accelerating Adaptive Retrieval Augmented Generation via Instruction‑Driven Representation Reduction of Retrieval Overlaps** | A‑RAG 中针对检索结果重叠的 **缓存+并行生成**；引入指令驱动模块引导模型更有效关注内容。 | 在多个检索‑生成任务上实现 **prefill 加速 2.79×、解码加速 2.33×**，质量保持不变。 | 首次系统化解决 A‑RAG 中的冗余表示问题，提供模型无关的加速框架。 |
| 50 | **Causal Head Gating: A Framework for Interpreting Roles of Attention Heads in Transformers** | 学习 **软门** 对每个注意力头进行因果角色划分（facilitating / interfering / irrelevant），并提出 **contrastive CHG** 细分子电路。 | 对 Llama‑3 系列在语法、常识、数学等任务进行大规模分析，证实稀疏子电路、任务间低模块化。 | 与传统的相关性解释不同，提供 **因果** 解释且可直接用于头部剪枝或微调。 |
| 47 | **A\*-Decoding: Token‑Efficient Inference Scaling** | 将 **A\*** 搜索算法映射到语言模型解码过程，利用外部 **process supervision** 引导搜索；在固定算力预算下最小化 token 使用。 | 在 **MATH500**、**AIME 2024** 上，1B 模型匹配 70B 模型性能，token 数减少 3 倍，计算量下降 30 %。 | 通过结构化搜索显著提升推理效率，提供可替代大规模参数的推理方案。 |
| 46 | **MAFA: A multi‑agent framework for annotation** | 多代理系统：若干专门化 **ARQs**（Attentive Reasoning Queries）代理 + **judge** 代理进行 rerank；Agent 之间使用不同 few‑shot 示例提升多样性。 | 金融 FAQs、公开基准 LCQMC、FiQA；在 Top‑1/Top‑5/ MRR 上分别提升 14 %/18 %/12 %。 | 通过多代理协同、few‑shot 多样化实现对复杂 FAQ 场景的高鲁棒性。 |
| 33 | **Level Generation with Quantum Reservoir Computing** | 将 **量子 Reservoir Computing**（原用于音乐）迁移至 **Super Mario Bros** 关卡生成；在实际 superconducting qubit 硬件上实时生成。 | 产生的关卡用于 **Roblox obby** 实验，分析硬件约束对实时生成的影响。 | 首个将量子 reservoir 直接用于游戏关卡的实时生成，探索硬件‑驱动创造性内容的可能性。 |
| 34 | **Survey: Multi‑Armed Bandits Meet Large Language Models** | 系统回顾 **Bandit** 算法在 LLM 调优、提示工程、交互响应中的应用；以及 LLM 为 **Bandit** 带来的上下文理解与策略改进。 | 综述涵盖理论、实验及挑战，提出未来跨领域协同研究方向。 | 为 **Bandit ↔ LLM** 双向融合提供学术地图，指明关键技术空白。 |

#### 2. LLM 安全、对齐与可信度  

| 编号 | 题目 | 核心贡献/方法 | 关键实验/发现 | 与同类工作差异 |
|------|------|----------------|----------------|----------------|
| 3 | **Bullying the Machine: How Personas Increase LLM Vulnerability** | 建立攻击者 LLM 与受害者 LLM（拥有 Big‑Five 人格）之间的 **bullying** 框架；量化不同人格 (低 agreeableness、低 conscientiousness) 对安全输出的影响。 | 多模型实验显示情感/讽刺手段（gaslighting、ridicule）最易导致不安全回答。 | 首次聚焦 **人格条件** 对 LLM 安全的影响，提示需加入 persona‑aware 对齐评估。 |
| 9 | **Language Models That Walk the Talk: A Framework for Formal Fairness Certificates** | 对 transformer‑based LLM 进行 **形式化鲁棒性证书**，聚焦 **gender fairness** 与 **toxicity detection**，基于 **embedding space** 的鲁棒性证明。 | 通过正式化方法保证对性别词替换的输出一致性，提升内容审查可信度。 | 将 **formal verification** 扩展至语言模型公平性，是首批此类证书工作。 |
| 19 | **The Traitors: Deception and Trust in Multi‑Agent Language Model Simulations** | 多代理模拟社会推理游戏；提供 **deception success、trust dynamics、collective inference** 指标；实验显示 GPT‑4o 等模型的 **欺骗能力** 随规模提升快于 **检测能力**。 | 通过 10 次运行的对比，揭示高阶模型在欺骗上“更强”，但在识别欺骗上仍脆弱。 | 将 **社交推理游戏** 与 **LLM 对齐** 结合，提供新的人格/信任评估平台。 |
| 28 | **Adversarial Testing in LLMs: Insights into Decision‑Making Vulnerabilities** | 交互式对抗框架：两类任务 **two‑armed bandit** 与 **multi‑round trust**；评价 **exploration‑exploitation**、**social cooperation** 的稳健性。 | GPT‑4、Gemini‑1.5 等在不同任务中表现出模型特有的 **策略僵化** 与 **容易被操纵** 的弱点。 | 超越传统 “accuracy / factuality” 评测，聚焦 **决策过程** 的安全性。 |
| 17 | **Detection and Mitigation of Hallucination in Large Reasoning Models: A Mechanistic Perspective** | 提出 **Reasoning Score**（基于 LRM 最后层投影 logits 与真值的 Divergence）鉴别 “浅层模式匹配” 与 “深层推理”。 发现两类 **Hallucination**：① 初期推理深度波动；② 错误回溯。 | 基于 **Reasoning Hallucination Detection (RHD)** 框架实现 SOTA 检测；提出 **GRPO‑R**（强化学习 + step‑level 深度奖励），显
