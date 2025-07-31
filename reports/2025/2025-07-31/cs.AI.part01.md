# 2025-07-31 · cs.AI · Part 1/1

> 论文数：27 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑07‑31 cs.AI 每日研究动态报告**  
（共 27 篇论文，基于原始摘要撰写，未自行推断）

---

## 一、热点方向概览

| 方向 | 关键议题 | 代表性论文（编号） |
|------|----------|-------------------|
| **1. 大模型在智能工具/代理中的应用与评测** | LLM‑agent 与企业/科研系统深度耦合、上下文工程、示例选择、记忆/策略引导 | 5、6、7、11、13、14、24 |
| **2. 大模型驱动的科学推理与自动化发现** | 生成式指令/因果推理、链式思考、形式化验证（Lean）、模拟推理、数学/因果推理基准 | 3、8、9、10、16、17、18、27 |
| **3. 可解释性、可靠性与形式化方法** | 责任度量、ReLU 选择、超属性安全、SHACL 动态验证、DL 解释、网络验证 | 1、2、10、20、23 |
| **4. AI 安全、伦理与治理** | 完全自主 AI 的风险、权力平衡、协同式 AI 生命周期、流程感知 AI | 4、21、24、26 |
| **5. 基准、评测及方法论创新** | 数据科学任务基准、交互式游戏基准、医学语言基准、MCDA 排名检测 | 5、15、19、22 |
| **6. 语义信任与协作选择** | 超图驱动的协作设备信任评估 | 12 |

下面分别对每个方向的**核心贡献**、**技术亮点**、**实验场景**作细致阐述，并在每篇论文后给出**值得关注的趋势**。

---

## 二、方向 1 – 大模型在智能工具/代理中的应用与评测

### 代表性工作

| 编号 | 题目 | 核心贡献 |
|------|------|-----------|
| **5** | **DSBC：Data Science task Benchmarking with Context engineering** | - 首次基于真实商业应用构建 **8 类 20+ 任务** 的数据科学基准；<br>- 对 **Claude‑4.0‑Sonnet、Gemini‑2.5‑Flash、OpenAI‑o4‑Mini** 在 **Zero‑shot / Multi‑step / SmolAgent** 三种上下文工程方式进行系统评估；<br>- 细致分析 **温度参数、数据泄露、指令歧义** 对模型表现的影响。 |
| **6** | **LLM4Rail: An LLM‑Augmented Railway Service Consulting Platform** | - 提出 **QTAO（Question‑Thought‑Action‑Observation）** 交互框架，实现语言推理 → 行动 → 实时观测闭环；<br>- 构建 **CRFD‑25**（铁路餐饮数据集），覆盖城市、菜系、年龄、辣度等维度；<br>- 通过 **特征相似度后处理** 确保推荐严格匹配数据集。 |
| **7** | **Chatting with your ERP: A Recipe** | - 设计 **双‑agent 架构**（Reasoning Agent + Critique Agent），提升 LLM 生成 **SQL** 的可靠性；<br>- 在工业级 ERP 环境中实现 **自然语言 → 可执行查询** 的全链路。 |
| **11** | **DICE：Dynamic In‑Context Example Selection in LLM Agents via Efficient Knowledge Transfer** | - 从 **因果视角** 将示例知识划分为 **可迁移 / 不可迁移** 两类，理论证明后者会引入 spurious 依赖；<br>- 提出 **逐步示例选择准则** 与 **形式化性能提升保证**，可作 **plug‑in** 融入任何现有 LLM‑agent 框架，且无需额外训练。 |
| **13** | **MemoCue: Empowering LLM‑Based Agents for Human Memory Recall via Strategy‑Guided Querying** | - 引入 **5W Recall Map**（何时、何地、何人、为何、何物）划分记忆查询场景，构建 **15 种召回策略**；<br>- 使用 **层次召回树 + Monte‑Carlo Tree Search** 优化策略选取与响应生成；<br>- 在三大记忆召回数据集上实现 **+17.74%** 的召回激发提升。 |
| **14** | **Personalized Education with Ranking Alignment Recommendation** | - 将 **协同过滤** 融入 RL 探索机制，提出 **Ranking Alignment Recommendation (RAR)**，在有限训练回合内提升 **题目推荐** 效率；<br>- 方法可无缝挂接任何基于 **Markov Decision Process** 的题目推荐系统。 |
| **24** | **Co‑Producing AI: Toward an Augmented, Participatory Lifecycle** | - 提出 **五阶段（co‑framing → co‑design → co‑implementation → co‑deployment → co‑maintenance）** 的协同 AI 生命周期；<br>- 强调 **分布式权威、迭代知识交换** 与 **DEI**（多样性、公平性、包容性）在系统设计中的渗透。 |

### 技术共性与创新点

1. **上下文工程 (Context Engineering)**：5、6、7 中均通过 **Prompt‑engineering**、**多轮思考** 或 **动作‑观测闭环** 增强对外部系统（数据库、铁路服务、ERP）的适配能力。  
2. **示例/策略自适应选择**：11 与 13 将 **示例/策略** 视为可迁移资源，使用因果拆分或搜索树方法实现 **动态、任务感知** 的示例挑选，显著提升鲁棒性。  
3. **评测与基准**：5 与 15（后文单独介绍）展示了 **真实业务/交互** 场景的系统化基准，推动社区从 **合成测评** 向 **落地评估** 迁移。  
4. **人机协同记忆 / 教育**：13、14 通过 **认知心理模型**（记忆线索、排名对齐）与 LLM 结合，体现了 **AI 辅助人类学习** 的新方向。  

### 值得关注的趋势

- **“思考‑行动‑观测”闭环**（QTAO、双‑agent）正成为 LLM 接入外部工具的标准模式。  
- **示例/策略的因果分析** 将成为提升 **few‑shot / zero‑shot** 稳定性的关键技术。  
- **行业特化基准**（如铁路、ERP、数据科学）正在快速累积，预示未来 LLM‑agent 将进入 **垂直行业深度集成** 阶段。

---

## 三、方向 2 – 大模型驱动的科学推理与自动化发现

| 编号 | 题目 | 关键贡献 |
|------|------|----------|
| **3** | **How Far Are AI Scientists from Changing the World?** | - 首次系统性 **survey**，从 **成就、瓶颈、关键组件** 三维度评估 **LLM‑based AI Scientist**；<br>- 阐释了从 **论文生成** 到 **未知现象发现** 的技术路线与未满足需求。 |
| **8** | **Self‑Foveate: Enhancing Diversity and Difficulty of Synthesized Instructions** | - 引入 **“Micro‑Scatter‑Macro” 多层次聚焦**（细粒度‑跨区‑全局），提升指令合成的 **多样性 & 难度**；<br>- 加入 **再合成模块** 提高指令与原文的 **忠实度**，在多语料、多个模型上均实现 **SOTA**。 |
| **9** | **Causal Reasoning in Pieces: Modular In‑Context Learning for Causal Discovery** | - 在 **Corr2Cause** 基准上评估 **OpenAI o‑series、DeepSeek‑R** 等推理型 LLM；<br>- 受 **Tree‑of‑Thoughts / Chain‑of‑Thoughts** 启发，构建 **模块化 in‑context pipeline**，实现 **≈3×** 的性能提升。 |
| **10** | **Sufficient, Necessary and Complete Causal Explanations in Image Classification** | - 定义 **δ‑complete、1‑complete** 的因果解释概念，证明其与 **logic‑based** 解释等价；<br>- 提出 **黑盒** 算法，仅依赖模型输出即可在 **6 s/图** 内完成 **充分/必要/完整** 解释。 |
| **16** | **Seed‑Prover: Deep and Broad Reasoning for Automated Theorem Proving** | - 采用 **Lean** 形式化系统与 **LLM‑guided 长链思考**，实现 **Lemma‑style** 迭代证明；<br>- 在 **IMO、MiniF2F、PutnamBench** 上分别突破 **78.1%、全覆盖、>50%**；<br>- 引入 **Seed‑Geometry** 解决 Lean 缺乏几何支持的问题，在 **IMO 2025** 中正式完成 **5/6** 题目全程形式化证明。 |
| **17** | **CoT‑Self‑Instruct: Building high‑quality synthetic prompts** | - 让 LLM 先 **Chain‑of‑Thought** 推导再生成 **同质量新样本**，并通过 **自动过滤** 选出高质量数据；<br>- 在 **MATH500、AMC23、AIME24、GPQA‑Diamond** 等验证集上显著超越 **s1k**、**OpenMathReasoning**；<br>- 在 **AlpacaEval 2.0、Arena‑Hard** 非推理任务上亦取得 **领先**。 |
| **18** | **General Agentic Planning Through Simulative Reasoning with World Models** | - 提出 **SiRA**（Simulative Reasoning Architecture），使用 **LLM‑based 世界模型** 表示自然语言信念状态；<br>- 与传统 **reactive (System I)** 决策相比，在 **约束导航、信息聚合、通用指令** 三大任务上提升 **最高 124%** 完成率。 |
| **27** | **RL‑PLUS: Countering Capability Boundary Collapse of LLMs in Reinforcement Learning** | - 通过 **Multiple Importance Sampling** 与 **Exploration‑Based Advantage Function** 融合 **外部数据** 与 **内部利用**，显著缓解 **RLVR** 的 **能力边界崩塌**；<br>- 在 **6 大数学推理基准** 与 **6 项 OOD 推理** 上实现 **最高 69.2%** 的相对提升，Pass@k 曲线验证广度提升。 |

### 技术共性

| 维度 | 关键技术 |
|------|----------|
| **指令/示例生成** | Self‑Foveate 的 **层次聚焦**、CoT‑Self‑Instruct 的 **思考‑自生成**，均通过 **LLM‑内部链式思考** 自动产生高质量训练数据。 |
| **因果/解释** | 9、10 将 **因果推理** 与 **链式思考** 结合，提供 **可解释** 的因果发现与图像分类解释路径。 |
| **形式化验证** | 16（Lean）与 10（黑盒因果解释）展示了 **形式化/逻辑** 与 **黑盒深度学习** 的互补，可在 **无模型内部信息** 条件下提供严谨解释。 |
| **模拟推理** | 18 的 **世界模型 + 反事实评估** 与 27 的 **外部数据混合** 均体现了 **从被动模式转向主动规划** 的趋势。 |
| **评估基准** | 3（AI Scientist 综述）指出当前 **“生成论文”** 已进入工业阶段；8、9、16、27 对 **数学、因果、推理** 基准做了系统实验，形成 **闭环评估**。 |

### 趋势洞察

1. **Chain‑of‑Thought 与自我指令生成** 正在成为 **大模型自提升** 的核心手段，尤其在 **数学/因果** 等高精度任务中。  
2. **形式化系统（Lean）+ LLM 长链** 的混合方案已经突破 **IMO** 水平，预示 **自动化科研** 将在 **定理证明** 与 **几何推理** 两大传统瓶颈取得突破。  
3. **模拟推理（world model）** 与 **外部数据混合** 共同推动 LLM 从 **“回答机器”** 向 **“计划机器”** 转变，未来 Agent 可能在复杂现实环境中实现 **跨步长预测与策略制定**。  

---

## 四、方向 3 – 可解释性、可靠性与形式化方法

| 编号 | 题目 | 贡献要点 |
|------|------|----------|
| **1** | **Tractable Responsibility Measures for Ontology‑Mediated Query Answering** | - 研究 **WSMS（Weighted Sum of Minimal Supports）** 责任度量在 **本体‑驱动查询** 中的 **计算复杂度**；<br>- 对 **first‑order‑rewritable** 本体查询实现 **多项式数据复杂度**；<br>- 对 **DL‑Lite** 方言及结构受限的 **Conjunctive Query** 定义 **可解类**。 |
| **2** | **Solution‑aware vs global ReLU selection: partial MILP strikes back for DNN verification** | - 提出 **Solution‑aware Scoring (SAS)** 与 **Global Scoring (GS)** 两种 ReLU 重要性度量；<br>- 在 **Hybrid MILP** 框架中，将 **α,β‑CROWN** 与 **partial MILP** 结合，二者互补；<br>- 实验显示 **二进制变量数降低约 6 倍**，未牺牲 **准确率**，在 **2M 参数 CNN** 上把 **未确定实例比例** 降至 **8–15%**。 |
| **10** | **Sufficient, Necessary and Complete Causal Explanations in Image Classification** | - 对 **因果解释** 定义 **sufficient / necessary / δ‑complete / 1‑complete** 四类；<br>- 提出 **完全黑盒** 算法，无需模型内部信息、梯度或单调性假设；<br>- 在 **ResNet** 上平均 **6 s/图** 完成全部解释。 |
| **20** | **Hyperproperty
