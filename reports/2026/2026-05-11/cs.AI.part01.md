# 2026-05-11 · cs.AI · Part 1/1

> 论文数：111 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑11 cs.AI 当日研究动态报告**  
（共 111 篇论文，全文基于摘要原文撰写，未进行任何推断或捏造）

---

## Ⅰ. 热点主题概览

| 主题 | 论文数量 (≈) | 代表性工作 | 关键趋势 |
|------|-------------|-----------|----------|
| **LLM 代理体系结构、自治与自进化** | 22 | EnactToM、M2A、MAGE、RADAR、EXPO、HAGE、STAR、MAGE、Evolving‑RL、Ego‑Memory 系列等 | ① 将 **功能性 Theory of Mind**、**跨模态记忆** 与 **通信拓扑** 形式化为可学习的结构；② 通过 **参数空间合并**（M2A）或 **图‑驱动记忆**（HAGE）实现不同推理模式的协同；③ 引入 **主动探索‑奖励**（EXPO、TimeClaw）或 **自‑演化**（MAGE、Evolving‑RL）来持续提升模型而不对底层权重进行再训练。 |
| **评估基准与诊断工具** | 20 | EnactToM Benchmark、Metacognitive Probe、Fairness‑of‑Explanations、Active Testing、FormalRewardBench、EditRisk‑Bench、SciIntegrity‑Bench、IndustryBench、Agent‑ValueBench、Agent‑First Tool API、Agent‑ValueBench、Agent‑ValueBench 等 | ① 关注 **“模型知道自己不知道”**（Meta‑probe）和 **解释公平性**（conditional invariance）；② 通过 **可验证奖励**、**主动抽样**、**证据式评分**提升评估效率；③ 引入 **安全/诚信/工业合规** 维度的专用基准，标志评测从“准确率”向 **可审计、风险感知** 转变。 |
| **多模态感知与视觉–语言推理** | 16 | KnotBench、Diagrammatic Knot Reasoning、Separate‑First‑Fuse‑Later (SFFL)、Vision‑Language‑Action (VLA) 系列（LoopVLA、PaperFit、E‑TCAV、SLASH、Don’t‑Look‑at‑Numbers）等 | ① **视觉‑语言‑动作** 系统在长视野、精细几何控制上仍显不足；② **跨模态链式思考** 与 **模态隔离** 被证明能显著降低幻觉；③ 对 **结构化注意力**（SLASH）和 **概念激活**（E‑TCAV）进行细粒度分析，发现模型内部已有潜在图结构重建能力。 |
| **强化学习、规划与时间抽象** | 12 | When‑to‑Re‑Commit、Temporal‑Abstraction Commitment (commitment depth)、STAR、TimeClaw、Verifiable Process Rewards、RADAR、TR​ACE、TMAS、PIVOT、TMAS、STAR 等 | ① 将 **commitment depth**（执行开放循环步数）设为状态‑条件可学习变量，可在 **滑动拼图 / Sokoban** 中取得显著优势；② **稠密过程奖励**（VPR）与 **探索‑优先的 KL 调度**（EXPO）帮助 LLM 在长程推理中克服信用分配稀疏的问题；③ 多代理协作的 **路由矩阵**（STAR）与 **冗余感知扩散**（RADAR）提升复杂工具链的鲁棒性。 |
| **可解释性、公平性与安全** | 14 | Fairness‑of‑Explanations、Conditional Invariance Framework、GuardAD、PRISM、EditRisk‑Bench、GuardAD、Negative‑Impact of Knowledge Editing、Positive Alignment、FormalRewardBench、E‑TCAV、SLASH、TF‑Gated Neural‑Safety 等 | ① **解释公平** 被系统化为 “conditional invariance”，并提出 **七维 taxonomy**；② **安全防护** 通过 **Markovian Safety Logic**（GuardAD）或 **实时泄漏检测**（PRISM）实现细粒度的危险预警；③ **正向对齐**（Positive Alignment）提出了 **人类与生态繁荣** 为核心的价值观框架。 |
| **领域专项模型与算法** | 15 | Yield Curve Forecasting (ML vs Econometrics)、L3‑PPI、LLM4Branch、LLM‑for‑Branching‑MILP、Cross‑Family Universality (Anchor‑Projection)、M2A（数学+Agentic 推理）、MOL‑Optimization (SMER‑Opt)、E‐TCAV、CORTEG、BenchCAD、IndustryBench、CL‑E‑TCAV 等 | ① 传统金融 **收益率曲线** 仍由 **ARIMA** 主导，深度学习仅在特定时段有优势；② 通过 **生物学 L3 规则** 对 **蛋白‑蛋白相互作用** 进行图‑提示；③ **LLM‑驱动的分支策略** 在 **MILP** 与 **整数规划** 中首次达到 **CPU‑SOTA**；④ **跨模态模型**（CORTEG）实现 **头皮‑EEG → ECoG** 的快速迁移。 |
| **系统实现、部署与效率** | 12 | Agent‑X、Dynamic Tiered AgentRunner、Edge‑Agent Benchmarking、Agent‑First Tool API、LLM4Branch、HAGE、RADAR、Shepherd、Clock‑aware Token Routing (TRACE)、TMAS、Bootstrapped Multi‑Agent Synergy (TMAS)、EVOCHAMBER 等 | ① **前缀缓存 + LLM‑Free 采样**（Agent‑X）显著降低边缘推理延迟；② **风险自适应层级**（Dynamic Tiered AgentRunner）为企业级治理提供资源‑风险匹配；③ **元‑执行轨迹**（Shepherd）把 **agent‑run** 当作 **第一类对象**，支持高效分叉、回滚与审计；④ **多代理协同**（TMAS、EVOCHAMBER）在测试时利用 **经验/指导库** 实现 **2‑3×** 推理加速。 |

---

## Ⅱ. 同类工作深度对比

### 1. 功能性 Theory of Mind 与跨模态协作  

| 编号 | 论文 | 关键贡献 | 实验设置 | 结果亮点 |
|------|------|----------|----------|----------|
| **[1] EnactToM** | 首个 **功能性 ToM** 基准，300 条 3D 家庭多代理任务，部分可观测、私有信息、受限通信。<br>任务正式验证 **可解性** 与 **认知深度**；难度随模型提升自动生成。 | 在 **hard split** 上 7 个最前沿模型的 **functional task completion** 为 **0 %**，而 **literal belief** 正确率平均 **45 %**。<br>错误主要来自 **信息隐匿、约束误读、消息误分配**（93 %）。 | 任务在 **3D 环境** 中运行，评估模型对他人隐含信念的操作能力。 | 为后续 **agent‑to‑agent 心智模型**、**通信协议学习**提供明确痛点。 |
| **[21] MAGE** | 将 **自演化知识图** 结构化为四子图（经验、教师纠错、成功轨迹、任务过滤），冻结执行模型。 | 在 9 大基准上整体性能显著优于纯提示基准，**成功记忆** 与 **纠错记忆** 在不同任务上分别贡献最大。 | 通过 **bandit 搜索** 与 **统一奖励流** 同步更新图结构。 | 证明 **外部记忆图** 能在不改动底层 LLM 的情况下实现持续提升。 |
| **[10] RADAR** | 将多代理 **通信拓扑** 视为 **离散图扩散** 过程，依据 **有效图大小** 逐步生成，抑制冗余。 | 在 6 项基准上比固定拓扑或一次性生成的系统 **更高准确率、更低 token 消耗、鲁棒性更好**。 | 基于 **条件离散图扩散模型** 实现 **查询‑自适应** 拓扑生成。 | 从 **“一次生成” → “渐进生成”** 的范式转变，开启 **细粒度结构探索**。 |
| **[43] How Mobile World Model Guides GUI Agents?** | 对比 **文本‑diff、全文本、图像‑diff、可渲染代码** 四种 world‑model 表示在移动 UI 任务中的效果。 | **渲染代码** 在分布内表现最佳，**文本** 在 OOD 更稳；world‑model 可产生 **可转移的交互经验** 供训练使用。 | 在 **MobileWorldBench / Code2WorldBench** 上训练，评估 **AITZ、AndroidControl、AndroidWorld** 下的 downstream 效果。 | 为 **agent‑world‑model** 的 **先验感知** 与 **训练监督** 提供实证依据。 |

> **趋势**：从 **固定通信 / 认知模型** 向 **可演化、图驱动、状态‑条件** 的 **功能性 ToM** 迁移；记忆、推理与通信三者被统一到 **图结构** 中，以支持 **跨任务、自适应** 的长期协作。

### 2. 元认知、校准与自我评估  

| 编号 | 论文 | 核心创新 | 评价维度 | 关键发现 |
|------|------|----------|----------|----------|
| **[3] Metacognitive Probe** | 设立 **5‑维度**（置信校准、认识警惕、知识边界、校准范围、推理链验证）评估 LLM 元认知行为。 | 在 **Gemini 2.5 Flash** 中同一模型 **T1‑CC=88** 与 **T4‑CR=41** 相差 **47 点**，显示 **任务内校准** 与 **跨任务难度预测** 的显著分离。 | 基于 **置信‑正确率对应** 的行为度量。 | 传统 **MMLU、GPQA** 只检查 **答案对错**，忽略 **模型自知** 的重要性。 |
| **[22] Active Testing via Approximate Neyman Allocation** | 为 **生成任务** 设计的 **主动抽样** 方法：利用 **语义熵** 进行分层，再做 **Neyman** 近似分配。 | 在多语言、多模型组合上相较 **均匀抽样** MSE 降低 **28 %**，预算节省 **22.9 %**。 | 采用 **估计误差** 与 **抽样效率** 两大指标。 | 为 **高成本生成评估** 提供实用的 **抽样策略**。 |
| **[29] TRACE** | 只在 **关键 span**（人工标注的关键片段）上进行 **前向/逆向 KL** 蒸馏，避免全局 KL 导致的 **梯度稀释** 与 **泄露**。 | 在四个数学基准上比 **GRPO** 提升 **2.76 %**，且在 **GPQA‑Diamond** 上保持 OOD 稳定性。 | 通过 **关键片段 Mask** 与 **KL 衰减** 实现精细对齐。 | 强调 **“只蒸馏关键推理。”** 为以后 **自‑监督对齐** 提供思路。 |
| **[31] HDRI** | 将 **假设‑驱动** 研究流程结构化：8 阶段、6 原则，核心为 **gap‑driven 补研机制**。 | 实验在 5 项案例上 **事实密度 +22.4 %**，**主题匹配 90 %**，证明 **假设** 可成为 **研究组织工具**。 | 通过 **事实密度、主题匹配** 等指标评估。 | 扩展 **LLM‑科研** 从 “检索‑生成” 到 “假设‑迭代” 的完整闭环。 |

> **趋势**：对 **LLM 元认知** 的度量与校准已从 **单一正确率** 转向 **多维行为诊断**；**主动抽样** 与 **关键片段对齐** 成为降低评测成本、提升鲁棒性的关键技术。

### 3. 多模态/视觉‑语言‑动作 推理与评测  

| 编号 | 论文 | 任务/数据 | 方法要点 | 性能亮点 |
|------|------|------------|----------|----------|
| **[8] The Gordian Knot for VLMs** | **KnotBench**：858 k 图像 → 14 项结节任务（等价、移动预测、识别、跨模态定位）。 | 对 **Claude Opus、GPT‑5** 进行 **思考模式**（chain‑of‑thought）实验。 | 大多数任务在 **1.5× 随机基准** 以下，说明 VLM 只能感知图形，缺乏 **几何操作模拟** 能力。 |
| **[9] Separate First, Fuse Later (SFFL)** | 音频‑视觉 QA，提出 **模态‑专属 Chain‑of‑Thought** 与 **模态偏好标签** 做 RL 奖励。 | 在 **AVQA** 与 **跨模态幻觉** 基准上分别提升 **5.16 %、11.17 %**。 |
| **[13] LoopVLA** | VLA 任务中 **足够表示判定 (sufficiency)**，通过 **循环 refine‑predict** 与 **自监督分布对齐** 学习停止时机。 | 在 **LIBERO、VLA‑Arena** 上 **参数削减 45 %、吞吐提升 1.7×**，且成功率持平或更好。 |
| **[96] Don't Look at the Numbers** | 研究 **视觉锚点偏差** 对 VLM 质量判断的影响
