# 2026-05-07 · cs.AI · Part 1/1

> 论文数：143 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑07 cs.AI 研究动态报告  
**数据来源**：本日 arXiv cs.AI 类别（共 143 篇）全部标题与摘要。  

> 本报告严格依据摘要原文撰写，未对未出现的信息进行任何推断。所有模型、数据集、方法名等专有名词均保留英文原文。  
> 为便于非专业读者理解，报告在每篇论文后均加入简要的科普说明。  

---

## 一、热点方向概览  

| 序号 | 热点方向 | 涉及篇数（≈） | 主要研究动机 |
|------|----------|---------------|--------------|
| 1 | **Agentic / Tool‑augmented LLM 系统** | 20+ | 让 LLM 在推理、检索、工具调用、记忆等环节实现主动、可控的循环。 |
| 2 | **Retrieval‑Augmented Generation (RAG) 与图‑文本融合** | 10+ | 解决单一文本检索导致的“信息孤岛”，通过知识图谱或图结构提升检索质量和多跳推理。 |
| 3 | **大模型安全、可解释与对齐** | 15+ | 从链式推理安全、内部几何分析、对齐评估方法等多维度审视 LLM 的潜在风险。 |
| 4 | **模型压缩、量化与高效推理** | 8+ | 4‑bit、8‑bit、低‑KV‑层可视化等技术，兼顾推理速度、记忆占用与推理质量。 |
| 5 | **知识图谱（KG）在自学习、搜索、推理中的应用** | 7+ | 通过 KG 生成自监督任务、提供中间监督、复用路径信息。 |
| 6 | **新基准与评测体系** | 12+ | SkillRet、AirQualityBench、MolRecBench‑Wild、ICU‑Bench、CrossCult‑KIBench、Agentick 等，为不同子领域提供更真实、细粒度的评估。 |
| 7 | **跨模态/多模态大模型（MLLM）内部表征与安全** | 7+ | 对视觉概念、重建‑隐蔽攻击、知识删除、逻辑一致性等进行因果或对抗性分析。 |
| 8 | **经济学视角的 AI 影响** | 1 | Compute‑Anchored Wage（CAW）理论阐明 AI 代理对认知劳动市场的价格决定机制。 |
| 9 | **垂直领域应用** | 15+ | 城市数字孪生、金融量化交易、膝关节 OA 分级、药物渗透肽、模拟电路设计、空气质量预测、保险/广告自动竞价、医学行动抽取等。 |

下面对每个热点方向展开，逐篇介绍核心贡献、方法特征、任务场景与实验对象。

---

## 二、主题详解与论文概要  

### 1. Agentic / Tool‑augmented LLM 系统  

| 编号 | 论文 | 关键贡献（中文） | 方法特色 | 任务/实验 |
|------|------|----------------|----------|-----------|
| [2] | **AgenticRAG** | 在企业检索体系之上加一层轻量“agentic harness”，让 LLM 能自行 *search – find – open – summarize*，实现**迭代检索**与**文档内部导航**。在 BRIGHT、WixQA、FinanceBench 上分别提升 21.8pp、13% 与 2pp。 | ① 轻量工具层；② 多轮检索+文档内部跳转；③ 通过 Ablation 确认多查询与文档导航是关键。 | 企业知识库问答（开放基准） |
| [9] | **BeliefMem** | 记忆从 **单一确定结论** 改为 **多候选 + 概率**，利用 Noisy‑OR 更新概率；检索时保留全部候选及其概率，防止自我强化错误。 | ① 多候选记忆条目；② 概率更新规则；③ 在 LoCoMo、ALFWorld 上显著超越基线。 | 长上下文推理、部分可观测环境 |
| [12] | **TGS‑RAG** | **Text‑Graph Synergy**：双向机制。<br>① Graph‑to‑Text：全局投票重新排序文本证据；② Text‑to‑Graph：Memory‑based Orphan Entity Bridging 复活被剪枝的图路径。实验显示对多跳推理基准显著提升。 | ① 双向信息流；② 只用一次检索，不增额外存储。 | 多跳问答与事实追溯 |
| [13] | **RGAO** | **Retrieval‑Guided Adaptive Orchestration**：在 Code‑Agent 中先依据检索得到的 **代码复杂度向量** 决定子‑agent 编排拓扑，保证 **预算守恒**（6‑维预算向量）。 | ① 复杂度条件路由；② 资源代数的结构归纳证明。 | 多代理代码生成（代码改动） |
| [14] | **Large Vision‑Language Models Get Lost in Attention** | 通过信息论几何框架量化 Attention 与 FFN 的功能：Attention 只负责子空间重排，FFN 才是 **语义创新**。实验表明用噪声或固定权重替代 Attention 并不降性能，暗示 LVLM **过度依赖 Attention**。 | ① 信息几何度量；② 替换 Attention 权重实验。 | LVLM 性能分析 |
| [15] | **Chain of Risk** | 将安全评估从“最终答案安全”扩展到 **完整推理轨迹**，用 20 条安全准则评估 15 种开源/API LRMs。提出 **Adaptive Multi‑Principle Steering**，在推理中实时将隐藏向量向安全方向投射，从而在保留 97.7% macro‑accuracy 的同时，降低 40.8% unsafe‑count。 | ① 细粒度安全评估框架；② 白盒激活方向 steering。 | 数学/常识/法律/物理等 41K 提示 |
| [16] | **Attractor Geometry of Transformer Memory** | 将 **冲突**（PM 与 WM 不一致）与 **幻觉**（不存在的事实）统一为 **隐藏状态在 attractor basin 中的几何位置**。提出 **几何 margin** 量化远离已记忆 attractor 的程度，显著优于输出熵的检测。 | ① 隐状态几何视角；② 通过 LoRA 注入实验验证。 | 合成记忆任务、实际 LLM 事实查询 |
| [17] | **DataDignity** | 提出 **FakeWiki** 基准，专为评估 LLM **训练数据溯源**（哪篇文献支持答案）设计。对比 7 种检索、SteerFuse（激活‑空间融合）和 **ScoringModel**（对比学习）后，后者把 Recall@10 从 35 提升到 52。 | ① 以“伪‑Wiki”消除词表技巧；② 对齐响应与文档的对比学习。 | 多模型、多查询变形 |
| [18] | **GCCM** | 在图生成的 **diffusion‑based** 预测中加入 **对比一致性（contrastive consistency）**，防止模型通过忽视噪声实现自洽（shortcut）。采用 **负样本对** 与 **特征扰动**，提升稳定性和生成质量。 | ① 负样本对的对比一致性；② 对输入特征扰动。 | 图生成基准 |
| [19] | **SARQC** | 在 **PTQ**（后训练量化）中加入 **saliency‑aware 正则化**，约束量化权重不偏离原始权重，以提升泛化。实验覆盖 dense 与 MoE LLM，显著降低 perplexity 与零‑shot 错误。 | ① 统一的正则化框架；② Saliency‑aware 权重约束。 | 大模型量化（GPT‑类） |
| [20] | **Inference‑Time Budget Control for LLM Search Agents** | 在多跳 QA 中将检索过程视为 **双预算（工具调用 & 生成 token）** 的两阶段决策。提出 **任务‑层 VOI（价值信息）** 评分决定检索、拆解或直接答复时机；搜索后用 **Evidence‑Grounded Finalizer** 再次审校答案。 | ① VOI 预算分配；② 采样后答案二次校正。 | 4 大多跳 QA 基准 |
| [21] | **Knowledge‑Graph Paths as Intermediate Supervision for Self‑Evolving Search Agents** | 在 Search Self‑Play（SSP）框架中使用 **KG 路径** 作为 **问题构造的上下文** 与 **梯度奖励（Waypoint Coverage Reward）** 的中间监督，使 Proposer 生成更具关系性的题目，Solver 获得部分奖励。 | ① KG‑路劲带上下文；② 部分奖励的轨迹对齐。 | 7 QA 基准 |
| [22] | **Resolving the bias‑precision paradox…** | 在 **因果表征学习** 中提出 **sMMD（采样‑MMD）**，用子集合匹配替代全局对抗，保持临床重要变量的异质性。两大 ICU 数据集实验显示误差降低 11.5%，高风险召回提升。 | ① 子集合 MMD 对齐；② 可解释属性归因。 | ICU 重症监护中的个体化治疗预测 |
| [23] | **Conceal, Reconstruct, Jailbreak** | 系统性分析 **意图隐藏式 jailbreak** 在 MLLM 中的 **重建‑隐匿权衡**。提出 **concealment‑aware variant construction**（字符删除变体 + 多模态干扰图）取得最强攻击效果。 | ① 重建‑隐匿理论框架；② 基于字符删除的高效变体生成。 | 对抗 MLLM 安全 |
| [24] | **Decodable but Not Corrected by Fixed Linear Steering** | 在医学 QA 中发现 **Overthinking（OT）** 可线性解码，但 **固定线性 steering** 完全不起效，说明表示混杂。提供 **不确定性检测**（AUROC=0.61） 替代纠正。 | ① 解码‑纠正差距分析；② 通过概率分布评估不确定性。 | 医学 QA 任务 |
| [25] | **More Is Not Always Better** | 在 LLM Agent 系统中做 **全因子 2⁵ 实验**，发现“全组件(All‑In)”往往不佳；最优组件数随任务/模型规模变化。提供 **Shapley/回归** 分析表明 **Tool + Self‑Reflection + Retrieval** 三元协同显著。 | ① 大规模因子实验；② 交叉组件干扰 (CCI) 定量。 | HotpotQA、GSM8K |
| [26] | **SAGE** | 将时间序列异常检测拆成 **四个专门 Analyzer**（点、结构、季节、模式），每个使用对应数值工具与可视化，Evidence‑Grounded Detector 汇总并输出结构化报告。 | ① 多代理专职分析；② 无需真实异常标签的 in‑context 示例。 | 三个时间序列基准 |
| [27] | **SkillRet** | 首个 **大规模技能检索** 基准：17 810 条公开技能、结构化标签、两层 taxonomy。评估显示即用检索器仍远未解决；微调后 NDCG@10 提升 13.1‑16.9 分。 | ① 规模化检索 benchmark；② 任务‑特化微调显著。 | LLM Agent 技能库检索 |
| [28] | **Knee Osteoarthritis Severity Grading** | 将 **ResNet‑18** 与 **TensorFlow‑Lite** 部署在移动端，实现 94.48% 分类准确；辅以 Gemini‑2.0‑flash 生成结构化解释报告。 | ① 边缘设备 AI；② LLM 只作接口，不影响判别。 | 医学影像分级 |
| [29] | **SDFlow** | 将 **VQ‑AR** 生成的 **暴露偏差** 通过 **Similarity‑Driven Flow Matching** 替换为 **非自回归** 统一传输映射，实现并行生成、显著加速。 | ① 低秩潜空间分解；② 类别后验引入离散监督。 | 长序列时间序列生成 |
| [30] | **ReFlect** | 在现有 CoT/Act/自‑检等推理框架外加一层 **错误检测‑恢复 harness**，在 6 大推理任务上实现 7‑29 pp 增益，尤其在小模型上效果更佳。 | ① 确定性包装；② 通过错误检测‑补救提升。 | 多模型推理基准 |
| [31] | **HyperLens** | 发现 **Transformer deeper layers 对层级置信度的放大效应**，提出 **细粒度置信度轨迹** 来量化“认知努力”。实验表明复杂任务置信
