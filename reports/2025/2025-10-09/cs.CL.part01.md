# 2025-10-09 · cs.CL · Part 1/1

> 论文数：97 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑10‑09 cs.CL 研究动态报告**  
（共 97 篇论文，约 3 500 条核心信息）  

---  

## Ⅰ. 当日热点方向概览  

| 序号 | 方向 | 代表性论文（标题） | 关键驱动力 |
|------|------|-------------------|------------|
| 1 | **安全‑对齐 & 拒绝行为** | Role‑Conditioned Refusals、Beyond Exaggerated Refusals、The Unintended Trade‑off of AI Alignment、RCPU、Stress‑Testing Model Specs | ① 对角色‑基访问控制（RBAC）在 LLM 中的合规性验证；② 过度拒绝（exaggerated refusal）与安全‑对齐的冲突；③ 剪枝/精调对安全与实用性的权衡；④ 通过细粒度规则（Rubric、Process‑Reward）提升安全可解释性。 |
| 2 | **工具使用与工具库自动化** | ToolExpander、ToolLibGen、HiPRAG、HiPRAG、Dynamic Generation of Multi‑LLM Agents Communication Topologies、ToolLibGen、ToolExpander | ① 通过强化学习或多轮采样提升弱模型的工具调用能力；② 自动生成、聚类、聚合领域专用工具；③ 通过过程奖励（Hierarchical Process Rewards）优化检索‑增强生成的搜索行为；④ 动态生成多主体通信拓扑以降低通信代价。 |
| 3 | **检索‑增强生成 / 图 RAG** | SUBQRAG、Multilingual Knowledge Graph Completion、Search‑on‑Graph、Graph Diffusion Topology (GTD)、Dynamic Generation of Multi‑LLM Agents Communication Topologies | ① 子问题驱动的图 RAG 通过动态扩展图提升多跳推理；② 多语言 KG 完成通过共享专家与重排序机制提升跨语言知识利用；③ 用单函数`Search`实现迭代图导航，摆脱一次性大子图检索的噪声；④ 用离散图扩散模型自动生成高效拓扑。 |
| 4 | **推理效率与过思（over‑thinking）** | OBCache、TRACE、DeepPrune、Upfront CoT、ARM2、Do LLMs Really Need 10+ Thoughts、Parallel Test‑Time Scaling for Latent Reasoning Models | ① KV‑Cache、KV‑Cache 压缩、层级剪枝、结构化稀疏化降低长上下文成本；② 通过思路分解（TRACE）解释过长思考的根源；③ 对冗余并行 CoT 轨迹进行动态剪枝；④ 通过前置嵌入、长度自适应奖励实现 CoT 压缩；⑤ 采用潜在推理的并行采样与奖励模型提升连续空间推理的可扩展性。 |
| 5 | **评估、奖励与对齐新范式** | OpenRubrics、Rubric‑RM、Metric Calculating Benchmark (MCBench)、Comprehensiveness Metrics、Process Reward Survey、A Survey of Process Reward Models、OpenRubrics、Contrastive Weak‑to‑Strong Generalization、Contrastive Decoding for Synthetic Data Generation | ① 引入结构化 Rubric、过程奖励取代仅结果评分；② 通过对比解码、弱‑强泛化实现噪声抑制；③ 代码可验证的指令执行基准提升评估客观性；④ 多维度（事实完整性、信息缺失）自动度量生成文本的覆盖度。 |
| 6 | **偏见、伦理与公平** | Textual Entailment is not a Better Bias Metric、Translation Tangles、Multilingual LLM Bias & Performance Gaps、Causality Guided Representation Learning for Cross‑Style Hate Speech Detection、Neural‑Level Cultural Understanding、Measuring Moral LLM Responses in Multilingual Capacities、MEDEQUALQA | ① 对比 NLI 与 Token‑Probability 度量；② 多语言机器翻译偏见、性能差距；③ 跨风格仇恨检测的因果表示；④ 神经元层面文化/道德理解分析；⑤ 通过代词变化检测医学推理中的人口偏差。 |
| 7 | **行业化、垂直应用** | Banking Done Right、Large Language Models Meet Virtual Cell、LLM4Cell、Climate Knowledge in LLMs、Scientific Figure Caption Generation (SciCap)、AI Knowledge Assist、Legal Explanations for Influencer Marketing、Learning What to Remember (Adaptive Retention) | ① LLM‑原生银行业务（Ryt AI）实现监管批准的自然语言交易；② 虚拟细胞、单细胞表征与推断的 LLM 框架；③ 气候常数、历史词典等专业知识的内部记忆评估；④ 通过专业数据（图像、法律、医学）验证 LLM 在真实业务中的可行性。 |
| 8 | **自学习、连续适应与多代理协同** | MUSE、CoMAS、Dynamic Generation of Multi‑LLM Agents Communication Topologies、Training‑Free Group Relative Policy Optimization、AdaSwitch、Learning on the Job、CO‑MAS、HiPRAG、CoMAS | ① 经验驱动的记忆模块实现长期任务自进化；② 交互奖励驱动的多代理协同学习；③ 通过自适应切换、无参数训练实现轻量化策略改进。 |
| 9 | **模型压缩、结构化剪枝与知识迁移** | RCPU、Rotation‑Constrained Error Compensation、Lossless Vocabulary Reduction、Adaptive Retention、RL‑KV、Optimal Brain Cache (OBCache) | ① 通过旋转约束保持几何结构的结构化剪枝；② 通过子词表统一实现跨模型协同；③ 基于注意力头重要性进行 KV‑Cache 压缩。 |
| 10 | **语言、跨语言、跨模态** | Multilingual Generative Retrieval via Cross‑lingual Semantic Compression、Multilingual Knowledge Graph Completion、MetricalARGS、Vision‑Enabled LLMs in Historical Lexicography、Multilingual Generative Retrieval、Contrastive Weak‑to‑Strong Generalization | ① 跨语言检索标识对齐与压缩；② 跨模态（视觉‑文本）在历史文献数位化中的应用；③ 诗歌韵律任务提供对 LLM 细粒度语言理解的压力测试。 |

> **总体趋势**  
> 1. **安全‑对齐** 已从单纯的 “拒绝” 迁移到 **细粒度、过程式奖励**（Rubric‑RM、OpenRubrics）以及 **权衡分析**（真相‑安全 trade‑off）。  
> 2. **工具/检索‑增强** 仍是提升 LLM 解决实际任务的关键手段，研究重点从 **工具生成 → 工具聚合 → 过程奖励** 逐步深化。  
> 3. **推理效率** 与 **记忆管理** 并行发展：OBCache、RL‑KV、Adaptive Retention 共同构建长上下文的 *“省‑省‑省”* 生态。  
> 4. **评估范式** 正向 “结果‑评价” 向 “过程‑评价” 迁移，Rubric、Process‑Reward、MCBench 等提供 **可验证、可解释** 的度量。  
> 5. **多语言/多模态** 与 **行业化** 场景的结合愈加紧密，尤其在 **金融、医学、气候、历史文献** 等高风险领域出现 **监管批准**（Ryt AI）与 **知识可解释性**（Climate Knowledge）等实证案例。  

---  

## Ⅱ. 代表性工作细节（按方向梳理）

### 1. 安全‑对齐 & 拒绝行为  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **[1]** | *Role‑Conditioned Refusals* | 首次在 **SQL** 任务层面用 **RBAC** 角色策略评估 LLM 是否能在授权时给出答案、在未授权时拒绝。 | (i) 零‑/few‑shot Prompt；(ii) **Generator‑Verifier** 两段式检查；(iii) LoRA‑Fine‑tune 直接学习权限感知。| 通过 **RBAC‑augmented Spider/BIRD** 数据集，验证显式验证可提升 **refusal precision**；Fine‑tune 在 **安全‑实用性平衡** 上更优。|
| **[2]** | *Banking Done Right* | 全球首个经 **监管批准** 的 LLM‑native 银行业务前端——所有核心交易均由自然语言完成。 | 基于内部闭源 LLM **ILMU**，四大 LoRA‑适配的 Agent（Guardrails、Intent、Payment、FAQ）实现 **全过程审计**、**人机双重确认**、**无状态审计**。| 真实银行线上部署，展示 **安全合规** 与 **高效自然语言交互** 共存。|
| **[17]** | *The Unintended Trade‑off of AI Alignment* | 揭示 **提升真实度（hallucination mitigation）** 会削弱 **拒绝行为**，两者共享内部特征空间。 | 使用 **稀疏自编码器** 将 **拒绝特征** 与 **真相特征** 正交化；在 **AdvBench/StrongReject** 上保持安全的同时抑制幻觉。| 实验显示 **事实准确度** 提升不再导致 **拒绝率** 上升。|
| **[54]** | *Beyond Over‑Refusal* | 发布 **Exaggerated Safety Benchmark (XSB)** 与 **Multi‑turn XSB (MS‑XSB)**，系统诊断 **过度拒绝**。 | 通过 **后置解释** 定位触发关键词，提出 **ignore‑word、prompt‑rephrase、attention‑steering** 三种轻量推理时拦截方案。| 四个 Llama‑LoRA 系列模型上 **合规率** 上升，**安全度** 基线不受影响。|
| **[57]** | *Training‑Free Group Relative Policy Optimization* | 在 **无需参数更新** 的情况下，利用 **经验 token prior** 直接提升工具使用与搜索能力。 | 通过 **Group‑relative advantage** 框架在极少量标注下蒸馏经验；在 **DeepSeek‑V3.1‑Terminus** 上超越有监督微调。| 对 **数学推理** 与 **网页搜索** 任务均表现显著提升。|
| **[62]** | *The Alignment Waltz* | 将安全视作 **合作正和博弈**：对话 Agent 与 Feedback Agent 共同学习。 | 引入 **Dynamic Improvement Reward (DIR)**，在推理中实时提供改进建议；仅在需要时激活 Feedback Agent，保持低延迟。| 在 **WildJailbreak / OR‑Bench** 上安全率下降至 **4.6%**、**9.9%**，且 **帮助度** 保持领先。|
| **[65]** | *Neuron‑Level Analysis of Cultural Understanding* | 首次在 **神经元层面** 找到 **文化‑通用** 与 **文化‑专属** 神经元，只占 1% 参数。 | 梯度‑筛选 + 过滤，定位 MLP‑层的文化 neuron；抑制后 **文化基准** 下降 30%，但 **NLU** 维持。| 为 **文化安全** 与 **微调策略** 提供可操作的指针。|
| **[70]** | *Single layer tiny Co⁴* | 极简单层模型在 **O(N)** 复杂度下实现 **BabyLM** 任务的 **超越式** 表现。 | 只用 8 M 参数、2 heads，展示 **样本效率** 与 **训练速度** 对齐的可能性。| 零/少样本学习、SuperGLUE 零样本表现优于 GPT‑2、GPT‑BERT。|

### 2. 工具使用、工具库自动化与过程奖励  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **[11]** | *ToolExpander* | 通过 **动态多轮硬采样** 与 **自举思考 (Self‑Exemplifying Thinking)**，显著提升 **弱模型** 的工具使用能力与训练稳定性。 | 替换不收敛样本为少量高质量 few‑shot 示范；自举思考在 GRPO 中去掉 KL‑penalty、调节 clipping。| 在小模型上 **工具调用成功率** 提升 12% 以上，训练波动显著降低。|
| **[15]** | *ToolLibGen* | 自动 **生成 → 聚类 → 重构** 大规模功能库，实现 **工具聚合** 与 **检索效率** 双提升。 | 多代理（Code Agent、Review Agent）在同类工具内部抽象共享逻辑；结构化库显著减小检索空间。| 多任务推理基准上 **检索准确率** 提升 9%‑15%，扩展性优于基线。|
| **[22]** | *HiPRAG* | 引入 **层级过程奖励**（Hierarchical Process Rewards）针对 **搜索‑行为** 进行细粒度 RL 训练。 | 对每一步搜索进行 **知识‑驱动奖励**，并在 **查询-答案** 轨迹中加入 **搜索比例奖励**。| Qwen2.5 / Llama‑3.2 在 7 大 QA 基准上 **准确率** 达 **65.4%/67.2%**，搜索过度率降至 2.3%。|
| **[23]** | *Dynamic Generation of Multi‑LLM Agents Communication Topologies* | **Guided Topology Diffusion (GTD)**：基于 **离散图扩散** 迭代生成任务适配的通信拓扑。 | 代理轻量 **proxy model** 预测 **多目标奖励**（准确性、成本、鲁棒性），实现 **梯度‑自由** 拓扑搜索。| 与手工/静态拓扑对比，通信代价下降 30%‑45%，性能提升 5%‑12%。|
| **[41]** | *Learning on the Job: MUSE* | **经验驱动记忆模块** 让 LLM 代理在执行 **长时序任务** 时自动 **自我反思→结构化经验→写回记忆**。 | 经验转化为 **层级记忆**，在 **TAC** 长任务基准上实现 **显著 SOTA**，且对新任务具 **zero‑shot** 提升。|
| **[55]** | *ARM2* | 融合 **视觉理解** 与 **可执行代码** 的 **自适应推理模型**，使用 RL + 长度感知优化实现 **过思** 抑制。 | 通过 **长度‑感知奖励** 与 **可执行代码** 让模型在简单任务上显著压缩 CoT，复杂任务保持性能。| 在多模态推理基准上 **token** 使用减少 **>70%**，表现与传统 GRPO 模型持平。|

### 3. 检索‑增强生成（RAG）与知识图谱  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **[9]** | *SUBQRAG* | **子问题驱动** 的动态图 RAG：将复杂问题拆解为有序子问，针对每个子问在 KG 中检索，再动态扩展缺失三元组。 | 生成 **“图记忆”** 保存完整证据链；在 **三大 multi‑hop QA** 基准上 **Exact Match** 提升 5%‑10%。|
| **[10]** | *Multilingual Knowledge Graph Completion* | 引入 **KL‑Grouped Mixture of Experts (KL‑GMoE)** 与 **Iterative Entity Reranking (IER)**，实现跨语言共享知识提升 MKGC。 | KL‑GMoE 在 **知识
