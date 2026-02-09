# 2026-02-08 · cs.CL · Part 1/1

> 论文数：29 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑08 cs.CL 每日研究动态报告**  
（共 29 篇论文，按研究主题归类、共性概括后逐篇剖析，兼顾非专业读者的可理解性）

---

## 一、热点方向总览

| 方向 | 涉及论文 | 关键议题 |
|------|----------|----------|
| **1️⃣ 搜索‑集成推理与智能体规划** | 1, 4, 7, 19, 3, 16, 23 | 如何让 LLM 在“思考‑搜索‑行动”循环中更加高效、可靠；元规划/结构自适应；多‑策略提示的作用。 |
| **2️⃣ 内部表征、可解释性与数值认知** | 3, 5, 6, 10, 15, 19, 26 | 结构化概念子空间、层贡献的游戏论模型、数值大小隐含向量、指令向量、KV‑Cache 压缩、历史对话的几何陷阱。 |
| **3️⃣ 安全、偏见与跨语言鲁棒** | 11, 12, 14, 20, 13, 22, 25 | 多语言安全分类器、翻译导致的复合危害、评价模型的隐性捷径、推荐系统的性别/种族偏见、临床语音标记的跨语种可解释诊断。 |
| **4️⃣ 计算效率、压缩与系统优化** | 2, 5, 9, 15, 28, 23, 24, 27 | 注意力引导的上下文压缩、层剪枝的合作博弈、稀疏基准估计、KV‑Cache 残差压缩、熵驱动解码、结构化生成的草稿‑约束两步法、TOON 序列化、Cold‑Start 推荐的内容增强。 |
| **5️⃣ 评估方法、校准与基准建设** | 8, 9, 14, 17, 18, 21, 24, 25 | 多答案置信度校准、稀疏基准评估、评审模型的隐藏捷径、机器生成文本检测的马尔可夫校准、扩散模型幻觉检测、对话摘要层级错误标注、TOON 与 JSON 的生成对比、主题驱动的 ENA 自动化。 |

> **科普提示**：  
> - **搜索‑集成推理**（Search‑Integrated Reasoning）是指模型在回答复杂问题时，先自行决定需要检索哪些信息，再把检索到的证据与内部推理结合，类似“人类在搜索资料后再写答案”。  
> - **KV‑Cache** 是 Transformer 推理时保存过去 token 的键值对，便于快速自注意力计算；其大小随上下文线性增长，是长文本推理的主要瓶颈。  
> - **结构化表征**（structured subspace / Instruction Vectors）指模型在隐藏层形成的可解释的概念空间或指令向量，研究它们有助于揭开“模型是如何思考的”谜团。

---

## 二、方向 1️⃣：搜索‑集成推理与智能体规划

### 共同点
- **循环式框架**：多数工作遵循 *Plan‑Act‑Observe*（或 ReAct）循环，在每一步产生 **中间思考**（thought）和 **检索动作**（search action）。  
- **对中间步骤的监督**：传统方法仅依据最终答案提供监督，导致 **“黑盒”** 的内部行为难以纠正。  
- **多策略/多路径**：单一思考路径往往不够鲁棒，近期趋势是 **生成多种思路再合成**（如 DIP、TodoEvolve）。

### 关键论文解读

| 编号 | 题目 | 创新点 | 实验/效果 |
|------|------|-------|-----------|
| **1** | **SRR‑Judge: Step‑Level Rating and Refinement for Enhancing Search‑Integrated Reasoning in Search Agents** | - 提出 **SRR‑Judge**：基于 **step‑level**（每一步）评分与细化的评估框架。<br>- 将其嵌入 **ReAct‑style rate‑and‑refine** 流程，提供细粒度反馈。<br>- **迭代拒绝采样**（rejection sampling）微调，以 SRR‑annotated 轨迹对策略进行对齐。 | - 在深搜索基准上 **pass@1** 提升 **10%**（绝对值）以上。<br>- 相比更大的模型 **DeepSeek‑V3.1**，SRR‑Judge 的步级评估更可靠，评分与最终正确性强相关。 |
| **4** | **Thinking Makes LLM Agents Introverted** | - 首次系统性探讨 **强制思考（mandatory thinking）** 在真实用户交互中的副作用。<br>- 通过 **响应长度、信息披露** 两个维度量化 “introversion”。 | - 在 7 种模型、3 类基准、两种思考触发方式的实验中，强制思考导致 **性能下降**（0.6‑2.0%）并显著压缩回复信息量。<br>- **显式提示信息披露** 能显著恢复或提升表现，强调 “透明度” 作为优化新杠杆。 |
| **7** | **TodoEvolve: Learning to Architect Agent Planning Systems** | - 引入 **PlanFactory**：统一的 **模块化规划空间**（拓扑、初始化、适应、导航）。<br>- 采用 **Impedance‑Guided Preference Optimization (IGPO)** 多目标强化学习，使生成的规划系统在 **性能、稳定性、token 效率** 上均衡。 | - 在 5 大智能体基准上，TodoEvolve 超越手工设计的规划模块，且 **API 成本** 与 **运行时开销** 均保持低位。 |
| **19** | **Emergent Search and Backtracking in Latent Reasoning Models** | - 研究 **Latent Reasoning Transformers (LRTs)**：不通过文字显式链式思考，而在 **隐藏激活空间** 完成搜索与回溯。<br>- 通过解码激活轨迹发现 **三阶段搜索**（探索 → 初步承诺 → 收敛/回溯）。 | - **回溯** 出现在 32% 实例，带来 **34%** 的准确率提升。<br>- 当干扰项替换为不可信 distractor 时，探索阶段缩短 **54%**，验证搜索过程的 **自适应性**。 |
| **3** | **Emergent Structured Representations Support Flexible In‑Context Inference in Large Language Models** | - 通过 **因果中介分析（causal mediation）** 证明 LLM 中部‑后期层出现 **概念子空间**，且该子空间对最终预测具有因果贡献。<br>- 揭示 **注意力头** 在早中层负责 **构建/细化** 子空间，后期层利用它进行输出。 | - 子空间的结构在不同上下文间保持 **稳定**，说明模型能够 **动态构造** 与 **复用** 结构化表征来完成推理。 |
| **16** | **Diverge to Induce Prompting (DIP)** | - 先让模型 **生成多样化的高层理性（rationale）**，再逐步展开为 **细粒度草稿计划**，最后 **归纳** 成单一最终计划。<br>- 不依赖大量采样，仅通过 **多理性诱导** 完成。 | - 在零样本推理基准上，DIP 超越单一策略 Prompt，证明 **多策略合成** 对零样本推理的有效提升。 |
| **23** | **Draft‑Conditioned Constrained Decoding (DCCD)** | - 两步解码：先生成 **无约束草稿**，再在草稿的指导下执行 **结构约束解码**（mask‑renorm）。<br>- 通过 **KL‑投影** 视角说明草稿提升了 **可行概率质量**，减小约束导致的 “投影税”。 | - 在 **GSM8K** 等结构化推理任务上，结构化准确率提升 **+24 pp**（如 15.2% → 39.0%），小模型配合 DCCD 可匹配大模型的约束解码表现。 |

### 小结与趋势
- **步级监督**（SRR‑Judge）与 **多理性诱导**（DIP）正成为提升搜索‑集成推理的主流手段，未来可能出现 **统一的步级评估标注平台**。  
- **用户透明度**（思考导致的 introversion）提醒我们在面向用户的智能体中必须显式控制信息披露。  
- **元规划空间**（PlanFactory）与 **自动架构搜索**（TodoEvolve）预示 **“规划即服务”**（Planning‑as‑a‑Service）将成为智能体生态的新层。

---

## 二、方向 2️⃣：内部表征、可解释性与数值认知

### 共同点
- 通过 **探针（probe）**、**因果中介**、**博弈论** 等方法，**量化** 隐层对特定任务的贡献。  
- 关注 **层间依赖**（Pruning as a Cooperative Game） 与 **隐藏空间的几何结构**（History‑Echoes）等，使剪枝、调优更具理论依据。

### 关键论文解读

| 编号 | 题目 | 方法亮点 | 主要发现 |
|------|------|----------|-----------|
| **5** | **Pruning as a Cooperative Game: Surrogate‑Assisted Layer Contribution Estimation for Large Language Models** | - 将 **层剪枝** 建模为 **合作博弈**，层为玩家、整体性能为效用。<br>- 引入 **轻量代理网络** 预测任意层组合的性能，以近似 **Shapley 值**。<br>- 使用 **分层蒙特卡洛掩码采样** 降低估值成本。 | - 在 **困惑度** 与 **零样本准确率** 两项指标上，方法显著优于传统基于梯度或重要度的剪枝。 |
| **6** | **LLMs Know More About Numbers than They Can Say** | - 对多个开源小模型的 **隐藏层** 进行线性探测，发现 **对数大小（log‑magnitude）** 已经被编码。<br>- **分类探针** 能以 >90% 准确率判断两个数的大小关系。<br>- 直接问答时模型仅 50‑70% 正确，说明 **内部表征未被有效调度**。<br>- 在 **微调** 时加入 **探针 log‑loss**，后验回答率提升 **3.22%**。 | - 隐层拥有潜在的 **数值感知能力**，但缺乏 **对外部指令的调用路径**，暗示需要 **显式调度机制**。 |
| **10** | **Patches of Nonlinearity: Instruction Vectors in Large Language Models** | - 通过 **因果中介** 发现 **Instruction Vectors (IVs)** 在模型中相对局部化。<br>- IV 兼具 **线性可分** 与 **非线性因果交互**，挑战了仅靠 **线性补丁（patching）** 的可解释性假设。<br>- 提出一种 **无需线性假设** 的信息局部化方法，验证 **IV** 在后期层作为 **电路选择器**（circuit selector）。 | - 指令信息在 **早层任务表征** 与 **后层路径选择** 之间形成 **二阶段处理**，为指令调优提供新视角。 |
| **15** | **DeltaKV: Residual‑Based KV Cache Compression via Long‑Range Similarity** | - 观察 **KV 表示** 中 **长程相似度** 与 **共享残差**，提出 **残差压缩**：对每个 token 保存相对于最近相似 token 的残差。<br>- 搭配 **Sparse‑vLLM** 推理引擎，专为稀疏 KV 布局优化。 | - KV 缓存压缩至原始 **29%**，在 **LongBench/SCBench/AIME** 上几乎无损；结合 Sparse‑vLLM，吞吐量提升 **2×**。 |
| **19**（已在方向 1 中出现） | **Emergent Search and Backtracking in Latent Reasoning Models** | - 隐空间搜索的 **探索‑承诺‑回溯** 三阶段，证明 **后验回溯** 能显著提升准确率。 | - 提示 LRT 能在 **激活空间** 中自行执行 **搜索+纠错**，为未来 **无语言解释的推理** 提供范式。 |
| **26** | **Old Habits Die Hard: How Conversational History Geometrically Traps LLMs** | - 引入 **History‑Echoes**：从 **马尔可夫链** 与 **隐藏向量几何一致性** 两个视角量化对话历史的持久影响。<br>- 通过 **三类模型** 与 **六类数据集** 的实验，发现 **历史误导** 会在潜在空间形成 **几何陷阱**，导致后续输出受限。 | - 证明 **对话历史** 的负面效应可用 **几何距离** 直接监测，为
