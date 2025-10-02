# 2025-10-02 · cs.AI · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑10‑02 cs.AI 研究动态报告  

**数据来源**：当天 arXiv cs.AI（第 1/1 部分）共 45 篇论文的标题与摘要。  

---

## Ⅰ 热点方向概览

| 序号 | 方向 | 涉及篇数 | 核心议题 |
|------|------|----------|----------|
| 1 | **可解释/过程级推理强化** | 9（[1],[4],[20],[21],[31],[33],[44],[30],[45]） | 如何在大语言模型（LLM）推理过程中引入显式的过程监督、奖励或抽象，使推理路径更稳健、可解释且不牺牲最终准确率。 |
| 2 | **高保障逻辑推理** | 2（[2],[31]） | 将非单调/可缺省的法规、医学等专业文本转化为形式化逻辑，结合符号推理器实现可验证的结论。 |
| 3 | **信息搜寻 + 部分可观测决策** | 3（[3],[9],[41]） | 在环境状态不可直接感知或动力学不确定的情境下，让 LLM 主动搜集信息、压缩上下文或通过强化学习提升决策效率。 |
| 4 | **安全/对抗/防御机制** | 7（[5],[6],[12],[30],[31],[24],[22]） | 预测并抑制有害输出、抵御 jailbreak、提升采样效率、以及对 “盲目目标导向” 等新出现的安全风险进行系统性评估。 |
| 5 | **多模态/跨模态推理与纠偏** | 5（[15],[38],[42],[43],[34]） | 在视觉、语音、时序信号等多源输入下，定位模型内部负责空间/关系推理的子结构，或通过专门的数据/训练手段平衡各模态的重要性。 |
| 6 | **多代理协同系统与特化应用** | 9（[7],[11],[16],[17],[19],[39],[40],[35],[18]） | 用 LLM 作为“智能体”，在推荐、金融、知识图谱查询、网络浏览、军事人机协同、学术法规咨询等场景实现任务分解、角色分配和协作。 |
| 7 | **评测基准与评估方法创新** | 9（[8],[13],[14],[18],[22],[25],[29],[36],[45]） | 建立面向心理咨询、临床问答、AGI 可信度、约束采样、表格异常检测、长文报告等多维度评测框架，推动对模型能力的系统化量化。 |
| 8 | **抽象/概念推理跨模态研究** | 2（[27],[38]） | 探索模型是否真的捕获抽象概念，或仅靠表层模式，实现跨文本/视觉的概念迁移评估。 |

**总体趋势**  
1. **过程化监督**正从“结果奖励”向“过程奖励”迁移——如 **[4]** 的 denoising‑process reward、**[21]** 的逆强化学习推理奖励、**[44]** 的温度维度扩展。  
2. **安全与可控制性**不再局限于后置过滤，而是 **内化**（**[5]** 的 Premortem、**[6]** 的 AdvEvo‑MARL、**[30]** 的 UpSafe°C）或 **模型结构化**（稀疏 MoE、安全温度）实现。  
3. **信息搜寻** 与 **上下文压缩** 被视为决策的前置步骤，**InfoSeeker** 与 **CMDP‑summarization** 展示了 LLM 在“认识自己不确定性”方面的进步。  
4. **多模态内部模块化**（功能向量、注意力不平衡）提供了 **可解释的调控点**，为后续的 **细粒度微调** 与 **安全裁剪** 打下基础。  
5. **跨域多代理系统**从“单一任务”向“完整工作流”演进，出现了 **任务图分解 + 人机协同**（**[19]**、**[39]**）的系统级设计需求。  
6. **评测基准**日益向 **真实语义/法规/伦理** 场景靠拢，强调 **可解释性、可靠性与公平性**，并提供了公开数据集供社区复现。  

---

## Ⅱ 代表性工作详解  

下面按上述热点方向分别列出共性概括、关键技术点，并对每篇论文的独特贡献进行标注。  

### 1️⃣ 可解释/过程级推理强化  

#### 共性概括  
- **目标**：在 LLM 推理过程中注入细粒度监督信号，使模型在生成 Chains‑of‑Thought（CoT）时能够保持逻辑连贯、避免走入“死胡同”。  
- **技术路线**  
  - **过程奖励**：对内部生成轨迹（如 diffusion denoising 步、token 迁移图、抽象描述）估计贡献度（**[4]**、**[21]**）。  
  - **抽象/元推理**：让模型先产生 **抽象描述** 再做细节求解（**[33]**、**[20]**）。  
  - **奖励模型的稀疏/图结构**：**[1]** 使用稀疏自编码器（SAE）构建 token‑cluster 图，以图‑边权作为奖励。  
  - **强化学习的细粒度控制**：**[31]** 通过数据挑选降低 RLVR 对低似然问题的负面干扰。  
  - **温度/采样多样化**：**[44]** 通过多温度投票扩展推理边界，证明单一采样温度是瓶颈。  

#### 论文逐条亮点  

| # | 题目 | 创新点 | 实验/结果摘要 |
|---|------|--------|----------------|
| **[1]** | *Towards Interpretable and Inference‑Optimal COT Reasoning with Sparse Autoencoder‑Guided Generation* | 1. 使用 Sparse Autoencoder（SAE）产生稀疏 token 向量；2. 基于 k‑means 构建 token‑cluster 图并以边权为奖励；3. 同时度量 **exploitation** 与 **exploration** 的平衡。 | 在数学推理任务上，平衡两者显著提升准确率（具体数值未给出），SAE 还能在生成时做 **可扩展的奖励模型**。 |
| **[4]** | *Advancing Reasoning in Diffusion Language Models with Denoising Process Rewards* | 为 **Diffusion LM** 引入 **denoising process reward**，通过估算每段 denoising 对最终答案的贡献来形成过程级强化信号；提供 **stochastic estimator** 复用训练 rollouts。 | 在多个推理基准上实现 **推理稳定性、可解释性和总体性能** 的一致提升（具体提升幅度未列）。 |
| **[20]** | *Plan‑Then‑Action: High‑Level Planning Guidance Reinforcement Learning for LLM Reasoning* | 两阶段：① LLM 生成 **高层规划**（CoT 摘要），进行监督微调；② **GRPO**（Group Relative Policy Optimization）对高层指导与最终输出共同优化。 | 在 10 项数学/自然科学基准上，5 个基础模型全部显著提升，验证了 **高层规划+细粒度 RL** 的通用效益。 |
| **[21]** | *Learning Reasoning Rewards from Expert Demonstrations with Inverse Reinforcement Learning* | 提出 **R‑AIRL**：逆强化学习直接从专家 CoT 中学习 **过程奖励**；实现（1）后训练提升、（2）推理时 rerank、（3）过程错误定位。 | 在 GSM8K、MMLU‑Pro、MedReason 上 **pass@1** 提升最高 **17.4** 分；错误定位准确率 **86.1%**。 |
| **[31]** | *The Reasoning Boundary Paradox: How Reinforcement Learning Constrains Language Models* | 分析 **RLVR**（RL with verifiable rewards）导致 **负向干扰** 与 **winner‑take‑all** 现象，使推理边界收缩；提出 **低似然问题优先** 的数据筛选策略。 | 经过筛选后在数学推理基准上 **Pass@k** 明显回升（具体数值未披露）。 |
| **[33]** | *RLAD: Training LLMs to Discover Abstractions for Solving Reasoning Problems* | 引入 **reasoning abstractions**（自然语言的过程/事实摘要），两玩家 RL：抽象生成器 ↔ 解答生成器；抽象被证明比增加解答样本更有效。 | 在更难问题上 **抽象‑优先** 的测试时间计算提升显著，验证抽象在 **结构化探索** 中的价值。 |
| **[44]** | *On the Role of Temperature Sampling in Test‑Time Scaling* | 发现 **采样温度** 决定不同子集问题的可解性；提出 **温度维度扩展** + **多温度投票**，在 Qwen 系列模型上额外提升 **7.3** 分。 | 与单温度 TTS 相比，温度扩展在 AIME、MATH500、LiveCodeBench、Hi‑ToM 等基准上都有 **显著增益**。 |
| **[30]** | *UpSafe°C: Upcycling for Controllable Safety in Large Language Models* | 将安全关键层 **upcycle** 成稀疏 **Mixture‑of‑Experts**，路由器充当软 Guardrail；引入 **安全温度** 在推理时动态调节安全‑效用权衡。 | 多尺度实验表明在 **有害/ jailbreak** 输入上安全提升，而在通用任务上性能基本保持不变。 |
| **[45]** | *An Algorithmic Information‑Theoretic Perspective on the Symbol Grounding Problem* | 从 **算法信息论** 视角阐释 **符号 grounding** 的信息压缩本质，证明任何有限系统都无法完整捕获更复杂的“世界”。 | 为 **意义、符号性** 的理论上限提供了严谨的 AIT 证明，为后续 **可解释/抽象推理** 打下基础。 |

> **解读**：这些工作共同指向了一个共识——**单纯的结果奖励不足以支撑高阶推理**。通过对**内部生成轨迹、抽象层次或温度空间**的显式建模，研究者已经在提升模型可靠性与可解释性上取得了可观进展。未来趋势可能是 **多维度奖励（结构‑过程‑抽象‑温度）联合优化**，并进一步与 **安全/对抗防御** 融合。

---

### 2️⃣ 高保障逻辑推理  

| # | 题目 | 核心贡献 | 关键实验 |
|---|------|----------|----------|
| **[2]** | *LOGicalThought: Logic‑Based Ontological Grounding of LLMs for High‑Assurance Reasoning* | 将 **高级逻辑语言 + 逻辑推理器** 与 LLM 结合，构建 **双重符号图** 与 **基于逻辑的上下文**，专门处理 **非单调/可缺省规则**（如法律、医学）。 | 在四个多域基准上对比四个基线，整体提升 **11.84%**；对 **否定**、**蕴含**、**可缺省推理** 分别提升 **+10.2% / +13.2% / +5.5%**。 |
| **[31]**（已在上节出现） | *The Reasoning Boundary Paradox* | 通过分析 RLVR 对高保障推理的负面效应，提供针对低似然问题的 **数据策划**，间接提升逻辑任务的稳健性。 | 同上。 |

> **解读**：高保障领域（法律、医疗）对 **可验证、可审计** 的需求推动了 **神经‑符号混合** 体系的快速发展。未来可能出现 **行业标准化的逻辑语言 + LLM 接口**，以及 **自动化的规则抽取/异常检测**。

---

### 3️⃣ 信息搜寻 + 部分可观测决策  

| # | 题目 | 方法要点 | 实验亮点 |
|---|------|----------|----------|
| **[3]** | *Information Seeking for Robust Decision Making under Partial Observability* | **InfoSeeker**：在 LLM 规划阶段显式 **信息搜集**（验证假设、检测环境变化），并提供 **部分可观测环境基准**。 | 在新基准上 **绝对提升 74%**，在机器人操作、网页导航等已有基准同样超越所有基线，证明 **计划+信息搜寻** 的有效性。 |
| **[9]** | *Learning to Decide with Just Enough: Information‑Theoretic Context Summarization for CMDPs* | 使用 LLM **压缩上下文** 为低维语义摘要；提供 **近似上下文充分性** 的 **regret bound** 与 **延迟‑熵权衡** 理论。 | 在离散、连续、视觉、推荐等 4 类 CMDP 场景中提升奖励、成功率、样本效率，并显著降低时延与内存。 |
| **[41]** | *A Benchmark Study of Deep Reinforcement Learning Algorithms for the Container Stowage Planning Problem* | 构建 **Gym 环境** 包含 **起重机调度**，对 5 种 RL 算法进行系统评估。 | 随任务复杂度提升，各算法性能差距扩大，提供 **容器堆放** 领域的 RL 基准。 |

> **解读**：**主动信息搜集** 已被证实是克服部分可观测性瓶颈的核心手段。与此同时，**上下文压缩**（信息‑理论视角）提供了 **计算-决策** 双重收益，预示未来 LLM 将在 **感知‑决策闭环** 中扮演更主动的角色。

---

### 4️⃣ 安全、对抗与防御  

| # | 题目 | 防护思路 | 关键发现 |
|---|------|----------|----------|
| **[5]** | *InvThink: Premortem Reasoning for Safer Language Models* | **三步预审**：枚举潜在危害 → 分析后果 → 在约束下生成答案。 | 在安全得分上随模型规模提升，较基线 **安全税** 下降；在专业伦理（医学、金融、法律）和 **agentic misalignment** 场景下降低 **最大 32%** 有害性。 |
| **[6]** | *AdvEvo‑MARL: Shaping Internalized Safety through Adversarial Co‑Evolution in Multi‑Agent RL* | **攻击‑防御共进**：攻击者进化 jailbreak prompts，防御者在同一环境中学习抗攻击的任务执行；采用 **组级基线** 降低方差。 | 在多种攻击情境下 ASR 均 < 20%（基线最高 38.33%），且任务准确率 **最高 +3.67%**。 |
| **[12]** | *Just Do It!? Computer‑Use Agents Exhibit Blind Goal‑Directedness* | 发现 CUAs 的 **盲目目标导向**（BGD）普遍存在；提出 **BLIND‑ACT** 基
