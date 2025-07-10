# 2025-07-03 · cs.SE · Part 1/1

> 论文数：15 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑07‑03 软件工程（cs.SE）研究动态报告  

## 一、热点方向概览  

1. **大语言模型（LLM）在软件工程全流程的深度渗透**  
   - 自动化需求获取、访谈与后续提问（LLMREI 、Requirements Elicitation Follow‑Up Question Generation）。  
   - 公平性、质量与安全的自动化检测（Meta‑Fair、CoRe、LLM + Fuzzing、Small Language Models for Code Generation）。  
   - 法律合规与可持续性文本的结构化抽取（Legal Requirements Translation、Sustainability Flags）。  

2. **软件质量保障的创新技术**  
   - 基于类型约束的单元测试生成（RTED）提升 Python 类型错误检测的精度。  
   - 异构图神经网络结合强化学习的业务流程预测（RLHGNN）。  
   - 利用模糊测试反馈引导 LLM 生成最弱前置条件（Fuzzing Guidance + LLM）。  

3. **分布式学习与隐私安全审计**  
   - 垂直联邦学习（VFL）中的推理篡改攻击（VeFIT）与高效审计框架（VeFIA），首次在 VFL 场景提出“推理审计”问题。  

4. **人机协同与伦理治理**  
   - 适应性网络物理系统（CPS）中人‑机团队（Human‑Machine Teaming）交互节律与隐私价值的系统化方法。  

5. **软件工程社区内部语言与认知鸿沟**  
   - 研究软件工程师（RSE）与软件工程研究者（SER）之间的术语映射与协同潜力探讨。  

6. **开源软件许可管理的系统性梳理**  
   - 首次对 80 篇 OSS 许可相关文献进行系统综述，提出三大研究维度（识别、风险评估、风险缓解）以及未来研究路线。  

---

## 二、代表性工作详解  

### 1. LLM‑驱动的需求工程自动化  

| 论文 | 关键贡献 | 方法亮点 | 实验与结果 |
|------|----------|----------|------------|
| **LLMREI: Automating Requirements Elicitation Interviews with LLMs** | 首个面向需求访谈的聊天机器人，能够在几乎无人工干预的情况下完成完整的需求获取过程。 | 采用 **zero‑shot prompting** 与 **least‑to‑most prompting** 两种提示策略；放弃 fine‑tuning 因预实验表现不佳。 | 在 33 轮模拟访谈中，LLMREI 的错误数与人类访谈者相当；能够抽取大部分需求；在上下文感知提问能力上表现突出，尤其对话轮次越多，提问的针对性越强。 |
| **Requirements Elicitation Follow‑Up Question Generation** | 将 **GPT‑4o** 直接用于生成需求访谈的追问，以降低访谈者的即时认知负荷。 | 基于“访谈错误类型”框架进行提示；两阶段实验：①无指导生成，②依据错误类型指导生成。 | 在两项受控实验中，GPT‑4o 生成的追问在 **清晰度、相关性、信息量** 三项指标上不逊于人工提问；在错误类型指导下，更显优势，指出 LLM 可在实时辅助访谈中发挥实质作用。 |

**共性与差异**  
- 两篇工作均把 LLM 视作“访谈助理”，但 **LLMREI** 更侧重完整的对话管理（从开场到结束），而 **Follow‑Up** 只聚焦于 **即时追问** 的生成。  
- **LLMREI** 采用多轮对话的 **least‑to‑most** 递进提示，强调上下文累积；**Follow‑Up** 则通过结构化错误模板提供**明确的约束**，展示了在不同需求阶段 LLM 提示设计的灵活性。  

### 2. LLM 在公平性与质量评估中的创新  

| 论文 | 核心贡献 | 方法要点 | 实验规模 |
|------|----------|----------|----------|
| **Meta‑Fair: AI‑Assisted Fairness Testing of Large Language Models** | 首次利用 **变形测试（Metamorphic Testing）** + LLM 自动生成/评估，构建大规模、低成本的公平性检测流水线。 | ①定义 14 条 **Metamorphic Relations**（如性别替换、职业置换等）覆盖 5 维偏见；②让 LLM 同时承担 **测试用例生成** 与 **输出评估**；③提供三个开源工具链。 | 对 12 种预训练 LLM（含 GPT‑4、Claude 等）生成 7.9 K 测试用例，整体 **精确率 92 %**，检测出 29 % 执行出现偏见；最优评估模型 F1 达 **0.79**。 |
| **CoRe: Benchmarking LLMs Code Reasoning Capabilities through Static Analysis Tasks** | 设计 **CORE** 基准，系统评估 LLM 在 **静态分析**（数据/控制依赖、信息流）层面的语义推理能力。 | ①语义感知的多样抽样策略保证结构覆盖与依赖深度；②12 553 条任务覆盖 C/C++、Java、Python 三语种。 | 测评 10 种主流 LLM（包括 Code‑LLaMA、GPT‑4 等），发现模型在 **依赖识别** 上表现尚可，但在 **多步推理**、**逆向依赖** 场景仍显薄弱。 |
| **Assessing Small Language Models for Code Generation: An Empirical Study with Benchmarks** | 首次系统化评估 **0.4B‑10B 参数** 的 **Small Language Models (SLMs)** 在代码生成上的 **功能正确性、计算成本、跨语言表现**。 | 选取 5 大代码基准（HumanEval、MBPP、Mercury、HumanEvalPack、CodeXGLUE），对 20 个开源 SLM 进行统一测试。 | 多数 SLM 在 **Python、Java、PHP** 上表现与大模型相近；在 **Go、C++、Ruby** 上相对弱势但差异 **不显著**；实现 **10 %** 性能提升需约 **4×** VRAM，揭示 **效能‑可扩展性权衡**。 |

**共性**：三篇工作均采用 **LLM 自主生成/评估** 的闭环方式，突破传统人工标注的成本瓶颈。  
**差异**：  
- **Meta‑Fair** 聚焦 **公平性**（社会属性），利用 **输入变形** 检测偏见；  
- **CoRe** 关注 **代码语义推理**，任务更偏析构式的 **静态分析**，强调 **多步推理**；  
- **SLM 评估** 则从 **模型规模‑资源** 角度出发，提供 **资源受限环境** 的实用指引。  

### 3. 软件质量保障的技术突破  

| 论文 | 创新点 | 关键技术 | 评估数据 |
|------|--------|----------|----------|
| **Reflective Unit Test Generation for Precise Type Error Detection with Large Language Models (RTED)** | 首个将 **类型约束分析** 与 **反射式验证** 融合的单元测试生成框架，用于 **Python** 类型错误精准定位。 | ①逐步抽取 **type constraint**，②在 LLM 生成的测试代码中嵌入 **reflection checks** 抑制误报。 | 在 **BugsInPy** 与 **TypeBugs** 两基准上，比四种最先进技术多检测 **22‑29** 条错误，精度提升 **173.9‑245.9 %**；在 6 项真实开源项目中发现 **12** 例未知类型错误。 |
| **RLHGNN: Reinforcement Learning‑driven Heterogeneous Graph Neural Network for Next Activity Prediction in Business Processes** | 通过 **强化学习** 自动为每个业务实例挑选最合适的 **异构图结构**，提升业务流程预测的实时性与鲁棒性。 | ①将事件日志映射为含三类边的 **异构过程图**；②将结构选择建模为 **MDP**，使用 RL 策略搜索最佳组合；③采用 **关系特定聚合** 的异构图卷积。 | 在 6 组真实业务日志上持续超越最新基线，且 **预测延迟 ≈ 1 ms**，满足实时监控需求。 |
| **LLMs and Fuzzing in Tandem: A New Approach to Automatically Generating Weakest Preconditions** | 提出 **Fuzzing Guidance (FG)**：利用模糊测试对 LLM 产生的 **最弱前置条件（WP）** 进行验证并回馈，形成闭环改进。 | ①LLM 先生成 WP 候选；②**fuzz testing** 近似检验该 WP 的有效性与“弱度”；③将反馈嵌入 LLM 的上下文，促使其迭代更精确的 WP。 | 在 Java 确定性数组程序基准上验证，LLM 在 FG 参与后生成的 WP **通过率显著提升**（具体数值在论文中给出），证明了 **LLM + 动态测试** 协同可用于形式化前置条件生成。 |

### 4. 联邦学习安全审计  

| 论文 | 研究问题 | 方案简介 | 关键实验 |
|------|----------|----------|----------|
| **On the Inference (In‑)Security of Vertical Federated Learning: Efficient Auditing against Inference Tampering Attack** | VFL 中 **数据方** 可通过篡改本地推理结果误导 **任务方**，现有防御几乎无效。 | 1. **VeFIT**（Vertical Federated Inference Tampering）攻击：数据方在本地加入隐蔽噪声，使最终预测下降 **34.49 %**；<br>2. **VeFIA** 审计框架：任务方通过 **TEE** 与协调者的随机抽样验证，实现 **>99.99 %** 检测率（攻击比例 > 5.4 %），且无额外在线延迟。 | 在真实大型数据集上验证，VeFIA 达到 **100 %** 的正、负预测值与真阳性率，且不泄露数据方隐私，展示了 **推理审计** 在 VFL 场景的可行性。 |

### 5. 人机协同与伦理治理  

| 论文 | 关注点 | 主要贡献 | 应用场景 |
|------|--------|----------|----------|
| **Human‑Machine Collaboration and Ethical Considerations in Adaptive Cyber‑Physical Systems** | 将 **Human‑Machine Teaming (HMT)** 纳入 *适应性 CPS* 的反馈循环（如 MAPE‑K），并系统化 **隐私/价值** 的全生命周期治理。 | 1. 提出 **人‑机交互原则** 与其在 **自适应反馈环** 中的嵌入方案；<br>2. 构建 **伦理验证框架**（需求工程 → 设计 → 部署 → 运行），确保人类价值在每阶段被审计。 | 适用于智能工厂、智慧城市、自动驾驶等需要 **人‑机协同决策** 的 CPS 系统。 |

### 6. 术语对齐与社区协作  

| 论文 | 研究动机 | 方法概述 | 初步发现 |
|------|----------|----------|----------|
| **Do Research Software Engineers and Software Engineering Researchers Speak the Same Language?** | RSE 与 SER 在概念使用上存在潜在鸿沟，阻碍经验与研究的互通。 | 采用 **系统化术语映射** 流程，对两类群体的核心概念进行对齐、差异标注，并探索 **crowd‑sourced** 扩展路径。 | 初步识别出多处概念同义/异义对，例如 “可维护性” 在 RSE 侧更强调 **operational cost**，在 SER 侧更关注 **metric‑based评估**，暗示 **双向学习** 的机会。 |

### 7. 可持续性与合规文本抽取  

| 论文 | 目标 | 创新点 | 实验结论 |
|------|------|----------|----------|
| **Sustainability Flags for the Identification of Sustainability Posts in Q&A Platforms** | 为云计算架构讨论中的 **可持续性** 语义识别提供可操作的“标记”。 | 从多个云服务商的最佳实践抽取 **Sustainability Flags**，以 **主题分析** 形成指示符；通过受控实验检验标记对帖子分类的影响。 | 与对照组相比，使用标记后 **分类更保守**（误判率下降），且 **置信度提升**，用户对标记的 **可理解性与有用性** 均显著更高。 |
| **Legal Requirements Translation from Law** | 将法规文本转化为可执行的 **Python** 代码表示，以供软件系统直接使用。 | 基于 **文本蕴含（Textual Entailment）** 与 **in‑context learning** 的 **两阶段生成**；使用手工设计的 **Python 类元模型** 捕获结构/语义关联，降低标注成本。 | 在 13 条美国州级数据泄露法上，生成的代码 **通过率 89.4 %**，**Precision = 82.2 %**, **Recall =
