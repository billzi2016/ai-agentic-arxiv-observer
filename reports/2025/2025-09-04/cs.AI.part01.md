# 2025-09-04 · cs.AI · Part 1/1

> 论文数：33 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑09‑04 cs.AI 研究动态报告  
**数据来源**：当日 arXiv cs.AI 类别共 33 篇论文（标题 + 摘要）。  
**撰写原则**：严格依据摘要内容，忠实呈现每篇工作的核心贡献、方法与实验；不进行任何推断或虚构。  

---

## 一、热点概览  

| 方向 | 涉及论文（序号） | 关键趋势 |
|------|------------------|----------|
| **生成式 AI 与业务流程重塑** | 1、10、17 | 将生成式大模型或新搜索策略直接嵌入供应链、航空航线、连续控制参数的规划系统，强调“认知式、连续决策”与“延迟扩展”。 |
| **多代理/元认知协作** | 2、8、11、12、23、25、27、31 | 从 **Meta‑Policy Deliberation**、**FaMA**、**WorMI** 到 **Meta‑Policy Reflexion**、**EvoEmo**、**MBTI‑in‑Thoughts**，呈现“让 LLM 不再是被动执行者”，而是拥有自我审视、情感调节、结构化记忆的 **agentic** 系统。 |
| **医学、健康与政策决策** | 3、4、9、20、28、32 | 通过 LLM 对 **同义词标准化**、**可解释诊断**、**政策情景模拟**、**烹饪过程本体**、**健康仿真解释**、**ICD‑10 编码**等任务进行端到端自动化，重点在 **可解释性、零标注、与专业知识库的安全联动**。 |
| **AI 可靠性、评估与对齐** | 6、21、29、33、31 | 引入 **确定性知识图谱监控**、**Markov Logic 网络渐进理论**、**以人为本的评价标准**、**RLHF 中的反馈失配理论**、以及 **Prompt‑Engineering 的适应性景观**，共同构成对大模型可信度、可测度、对齐难度的系统性洞察。 |
| **开放式探索与自动化算法设计** | 7、13、26、30 | **Expedition & Expansion** 通过 VLM 生成语义目标突破局部新颖搜索；**AutoPBO** 使用 LLM 自动调优组合优化求解器；**ArcMemo** 搭建“概念级记忆”，实现推理过程的持续学习；**SasAgent** 将多代理与专业工具链结合，自动完成小角散射数据分析。 |
| **理论创新与方法论深化** | 14、16、22、24、31 | **CoT‑Space** 将链式思考视作连续语义空间的 RL 优化；**Intermediate Languages** 揭示形式语言选型对 **Neurosymbolic** 推理的决定性影响；**AlphaZero 稳健性**、**游戏叙事质量评估**、以及 **Prompt‑Landscape 的自相关分析** 为后续方法提供统一的理论框架。 |
| **社会与伦理视角** | 3、19、22 | 在 **无家可归政策**、**人类生物优势**、**AI 生成游戏叙事** 的研究中，凸显技术落地必须伴随 **价值观、伦理、以及人类中心的评估**。 |

---

## 二、热点方向详解与代表性工作  

### 1. 生成式 AI 与业务流程重塑  

| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **[1] Rethinking Supply Chain Planning: A Generative Paradigm** | 将供应链计划从“静态优化”升级为 **交互式认知过程**，提出 **Generative AI‑powered agentic 框架**，实现人机意图的统一与自适应执行。 | 通过 LLM 作为 **智能认知接口**，把非结构化业务上下文映射为结构化分析工作流；系统内部实现语义理解 + 决策编排。 | 在京东（JD.com）大型电商平台部署，验证 **计划准确率提升约 22%**、**库存可用率提升 2%**。 |
| **[10] Handling Infinite Domain Parameters in Planning Through Best-First Search with Delayed Partial Expansions** | 将 **连续控制参数** 视为搜索空间的“真正决策点”，提出 **Best‑First + Delayed Partial Expansion** 算法，实现对无限决策域的系统搜索。 | 采用 **延迟部分展开**：仅在必要时展开子状态，显著降低扩展成本；并给出在特定条件下的 **极限完备性** 证明。 | 与现有基于约束的控制参数处理方法对比，展示在多个基准规划问题上 **竞争性**（甚至更优）的求解效率。 |
| **[17] Hybrid Reinforcement Learning and Search for Flight Trajectory Planning** | 将 **RL 生成的近似最优航线** 与传统 **搜索‑based 路径规划器** 结合，实现紧急航线快速重规划。 | RL 负责基于位置与大气数据提供 **初始轨迹猜测**，搜索阶段使用此猜测约束解空间，从而 **降低搜索规模**。 | 在 Airbus 飞行性能模型上实验，燃油消耗与未约束求解相差 ≤ 1%，计算时间提升 **最高 50%**。 |

> **趋势解读**  
> - 生成式模型不再是“文字生成”，而是 **业务认知层的决策引擎**（如供应链、航线规划）。  
> - 与传统搜索/约束方法的 **混合‑协同**（RL + 搜索、延迟展开）正在成为解决 **连续、无限决策空间** 的主流思路。  

---

### 2. 多代理/元认知协作与情感/心理驱动  

| 论文 | 核心贡献 | 方法亮点 | 实验结果 |
|------|----------|----------|----------|
| **[2] Learning to Deliberate: Meta‑policy Collaboration for Agentic LLMs with Multi‑agent Reinforcement Learning** | 建立 **Meta‑Policy Deliberation Framework (MPDF)**：让每个 LLM 在 **Persist / Refine / Concede** 三类元认知动作上学会自适应协商。 | 开发 **SoftRankPO**：基于奖励排名的平滑优势函数，有效抑制奖励方差，提升策略梯度的稳定性。 | 在 5 项数学与通用推理基准上，MPDF+SoftRankPO **提升 4‑5%**（绝对）准确率，领先 6 种最先进的多代理推理算法。 |
| **[8] FaMA: LLM‑Empowered Agentic Assistant for Consumer‑to‑Consumer Marketplace** | 将 LLM 打造成 **Facebook Marketplace** 的对话式入口，取代繁琐的 GUI 操作，实现买卖双方的 **任务自动化**。 | 通过自然语言解析指令，后台调用工具完成 **上架、续约、群发消息、对话搜索** 等高阻力任务。 | 实验显示 **任务成功率 98%**，交互时间 **提升至 2 倍** 以上的效率。 |
| **[11] World Model Implanting for Test‑time Adaptation of Embodied Agents** | 提出 **World Model Implanting (WorMI)**：在推理时将 **LLM** 与 **预训练的领域特定世界模型** 进行 **可插拔式组合**，实现零样本、少样本跨域适应。 | 采用 **prototype‑based world model 检索** 与 **world‑wise compound attention** 将检索到的模型内部表征与 LLM 对齐。 | 在 **VirtualHome** 与 **ALFWorld** 基准上，WorMI 在 **零样本/少样本** 场景显著优于多种 LLM‑only 方法。 |
| **[12] Meta‑Policy Reflexion: Reusable Reflective Memory and Rule Admissibility for Resource‑Efficient LLM Agent** | 将 LLM 在单轮交互中产生的 **反思** 提炼为 **Meta‑Policy Memory (MPM)**，并在推理时通过 **软记忆引导解码** 与 **硬规则可接受性检查** 双重机制复用。 | 结构化的 **谓词‑式记忆** 使得跨任务的纠错知识得以保存，无需模型权重更新。 | 在 **AlfWorld** 环境中，对比 Reflexion 基线实现 **执行准确率与鲁棒性显著提升**。 |
| **[23] EvoEmo: Towards Evolved Emotional Policies for Adversarial LLM Agents in Multi‑Turn Price Negotiation** | 首次系统化地 **将情感状态建模为 MDP** 并通过 **进化式 RL** 优化 LLM 在价格谈判中的情感表达策略。 | 使用 **人口遗传算法** 演化出高收益的情感策略；提供 **基准情感策略** 与 **无情感基线** 两个对照。 | 在多场景谈判实验中，EvoEmo **提升成功率、效率和买方节省**，显示情感适配对谈判效果的显著贡献。 |
| **[25] Psychologically Enhanced AI Agents** | 基于 **MBTI**（Myers‑Briggs）设计 **MBTI‑in‑Thoughts** 框架，通过 **Prompt‑engineering** 将 LLM 预设为不同人格类型，实现 **情感‑认知维度的行为调控**。 | 通过 **16Personalities** 测试自动验证人格一致性；实验表明 **叙事生成** 与 **游戏博弈** 场景中行为差异显著且可解释。 | 框架可迁移至 **Big Five、HEXACO、Enneagram** 等其他心理模型，展示心理学与 LLM 行为设计的可互操作性。 |
| **[27] Maestro: Joint Graph & Config Optimization for Reliable AI Agents** | 将 **LLM 代理的模块图结构** 与 **节点配置** 同时搜索优化，首次在 **图‑配置联合空间** 里实现 **质量提升 + 样本效率**。 | 利用 **反射文本反馈** 指导搜索；在 **IFBench** 与 **HotpotQA** 上分别提升 **12% / 4.9% / 4.86%**，并在仅调 Prompt 的情况下仍保持 **≈9.6%** 的提升。 | 与传统仅调 Prompt 的优化器（如 MIPROv2、GEPA）相比，所需的 Rollout 数量显著更少。 |

> **趋势解读**  
> - **元认知行动（Persist/Refine/Concede）** 与 **情感调节** 正在被系统化为可学习的 **策略空间**，从“固定协议”向“自适应协商”转变。  
> - **可插拔的世界模型**、**结构化记忆** 与 **人格化 Prompt** 为 LLM 代理提供 **跨任务、跨域、跨情境** 的持续性能力。  
> - 这些进展共同指向 **“Agentic AI”**：即 **主动、可解释、可记忆、具情感与心理模型的自治体**。  

---

### 3. 医学、健康与公共政策的 LLM 应用  

| 论文 | 任务与目标 | 方法要点 | 关键实验/发现 |
|------|------------|----------|----------------|
| **[3] What Would an LLM Do? Evaluating Large Language Models for Policymaking to Alleviate Homelessness** | 建立 **同质政策推荐基准**，评估不同 LLM 在 **无家可归** 缓解政策上的建议与专家一致性。 | ① 构建四座城市的 **决策情境**；② 基于 **Capability Approach** 设计政策选项；③ 将政策输入 **Agent‑Based Model** 进行仿真评估。 | 结果显示 LLM 推荐存在显著差异；但在 **负责任的安全阈值、情境校准** 与 **本地专家配合** 时，可提供有价值的政策洞察。 |
| **[4] An Agentic Model Context Protocol Framework for Medical Concept Standardization** | 自动化 **OMOP CDM** 中的医学概念映射，降低人工标注成本并提升准确性。 | 基于 **Model Context Protocol (MCP)**，让 LLM **零训练** 调用外部词典与工具，实现 **防幻觉、可解释的映射**。 | 系统实现 **实时词汇查找** 与 **结构化推理输出**，在探索与生产环境均表现出显著的 **效率与准确率提升**（具体数值未披露）。 |
| **[9] Toward Clinically Explainable AI for Medical Diagnosis: A Foundation Model with Human‑Compatible Reasoning
