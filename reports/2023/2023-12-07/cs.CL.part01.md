# 2023-12-07 · cs.CL · Part 1/1

> 论文数：33 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑12‑07 cs.CL（计算语言学）每日研究动态报告**  
（共 33 篇论文）

---

## 一、热点方向概览

| 方向 | 关键议题 | 代表性论文（序号） |
|------|----------|-------------------|
| **1️⃣ 大模型提示与推理（In‑Context Learning、Chain‑of‑Thought、因果推理）** | 提升 LLM 在少样本情境下的性能、校准可靠性、选择最合适的示例 | 2、13、27、11、18 |
| **2️⃣ 高效／低成本使用 LLM（批量提示、并行函数调用、注意力波形改进等）** | 降低调用费用、提升推理速度、在实时任务（同步翻译、自动驾驶）中的可用性 | 1、17、19、20、21、28、15 |
| **3️⃣ 安全与鲁棒性** | 对抗攻击、模型校准、输出安全过滤 | 3、6、32 |
| **4️⃣ 多模态与领域特化应用** | 将视觉+文本信息融合进特定任务（误信息、医学、健康教练） | 4、5、9、12 |
| **5️⃣ 语言资源、模型压缩与跨语言技术** | 轻量化模型、低资源语言工具包、跨语言情感传播 | 7、14、16、24、29、30 |
| **6️⃣ 对话系统与任务导向交互** | 客户行为识别、任务结构建模、强化学习中的语言反馈 | 9、26、31 |
| **7️⃣ 认知语言学/理论探索** | 词序交换距离、数学家使用 LLM 的前景 | 8、22 |
| **8️⃣ 其他创新** | 目标驱动会话推荐、LLM 在数学推理中的作用 | 33、23、25 |

> **总体趋势**：  
> - **“让 LLM 更省钱、更快、更安全”** 成为主流研究路线，围绕 **批量提示、并行调用、注意力波形调节** 等技术展开。  
> - **Prompt‑engineering 与 CoT/Skill‑selection** 继续深化，关注 **校准（Calibration）** 与 **因果推理** 的可解释性。  
> - **多模态融合** 与 **低资源语言** 的工具/数据集建设呈现明显增长，表明 LLM 正向真实业务场景渗透。  
> - **安全防护**（对抗 jailbreak、内容过滤）与 **模型鲁棒性**（对抗扰动、校准）同步进展，以应对日益严峻的实际部署风险。  

---

## 二、代表性工作深度解读

### 1️⃣ 大模型提示与推理

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/应用场景 |
|------|-----------|----------|----------|----------------|
| **2** | *A Study on the Calibration of In‑context Learning* | 系统评估 **ICL** 中的 **校准（confidence calibration）**，发现示例数量增加会先导致误校准再改善；低样本时误校准尤为严重。提出 **Scaling‑Binning Calibrator** 能显著降低校准误差。 | 通过大量 NLU 与推理任务实验，揭示 **Fine‑tuning** 与 **Chain‑of‑Thought (CoT)** 提示会削弱校准。 | NLU、推理任务（如 GLUE、SuperGLUE）上的 10+ 语言模型。 |
| **13** | *CLadder: Assessing Causal Reasoning in Language Models* | 首次构建 **因果推理任务** 数据集 **CLadder**（10 K 条自然语言问答），覆盖关联、干预、反事实三类查询。提出 **CausalCoT**（因果链式思考）提示方式。 | 将 **因果图 → 符号问答 → 自然语言** 的全链路翻译，验证 LLM 在正式因果推理上仍显薄弱。 | 多种 LLM（Llama、GPT‑3.5/4）在 CLadder 上的表现，对比传统 Commonsense 推理基准。 |
| **27** | *LaRS: Latent Reasoning Skills for Chain‑of‑Thought Reasoning* | 用 **无监督** 学习得到 “**推理技能（Reasoning Skill）**” 的潜在向量，实现 **ICL 示例自动匹配**，显著提升 CoT 效果且不依赖额外 LLM 调用。 | 通过 **VAE‑style** 潜在空间把 rationales 编码为技能变量，学习 **Reasoning Policy** 决定提问需求的技能。 | 在 GSM‑8K、MathQA 等复杂推理基准上超越 SOTA skill‑based 选例方法，推理时间下降约 50%。 |
| **11** | *Is Bigger and Deeper Always Better? Probing LLaMA Across Scales and Layers* | 对 **LLaMA** 系列模型进行 **多层、多规模** 的 **任务 probing**（推理、计算、事实）分析，发现 **层次结构** 对知识分布影响显著：下层偏语言结构，上层聚合算术/事实知识。 | 设计 **多选题 probing**，横向比较 7B、13B、30B、65B 四种规模模型。 | 通过遍历 8 项任务集合评估模型的 “真实能力”。 |
| **18** | *Chain of Code: Reasoning with a Language Model‑Augmented Code Emulator* | 将 **CoT** 与 **代码执行** 结合，提出 **Chain of Code (CoC)**：模型先输出 **伪代码**，再用 **LM‑emulated interpreter**（“LMulator”）生成执行结果。 | 让模型在不真正运行代码的情况下“模拟”解释器，解决边界情况的不可执行问题。 | 在 BIG‑Bench Hard、数学/逻辑基准上提升 12%（从 72% 到 84%）。 |

> **科普解读**：  
> - **In‑Context Learning** 就是给模型看几例子（示例）后直接让它完成任务，类似老师在课堂上举几个例子。校准指模型给出的答案可信度是否和真实正确率匹配；如果模型说“很确定”但经常错，那就是校准不佳。  
> - **Chain‑of‑Thought** 要求模型在答题时写出思考过程（比如一步步算），而 **Chain of Code** 更进一步，让模型写出“伪代码”，再让模型自己“跑一遍”。这相当于把人类的笔算过程交给机器模拟。  
> - **CausalCoT** 与 **CLadder** 把因果推理（比如“如果把灯泡换成 LED，亮度会怎样？”）做成正式的实验，让模型走出仅“常识”层面。  

---

### 2️⃣ 高效／低成本使用 LLM

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/应用场景 |
|------|-----------|----------|----------|----------------|
| **1** | *Cost‑Effective In‑Context Learning for Entity Resolution: A Design Space Exploration* | 通过 **批量提示（Batch Prompting）** 大幅降低 **实体匹配（Entity Resolution, ER）** 的 LLM 调用费用。提出 **BATCHER** 框架：**示例选择 + 问题批处理**。 | **覆盖式示例选择**（Covering‑based）在保证匹配准确率的同时最小化费用。 | 与 PLM‑fine‑tuned 方法、手工提示方法比较，成本下降 70% 以上，准确率保持竞争。 |
| **17** | *Fortify the Shortest Stave in Attention: Enhancing Context Awareness of LLMs for Effective Tool Use* | 发现 LLM 注意力分配呈 **波形**，信息在“凹槽”处易被忽略，影响工具使用等需要全局上下文的任务。提出 **Attention Buckets**：同一输入并行多次 **旋转位置嵌入**（不同基角），相互补偿注意力凹槽。 | 在 7B 模型上实现 **GPT‑4** 级别的工具使用表现，显著提升 RAG 与工具使用基准。 | 工具调用基准、RAG（检索‑增强生成）任务。 |
| **19** | *A Block Metropolis‑Hastings Sampler for Controllable Energy‑based Text Generation* | 设计 **整句提议（Block）** 的 **Metropolis‑Hastings（MH）** 采样器：一次性递归调用 LLM 生成整段候选，克服单词级提议的效率瓶颈。 | 能在 **能量模型** 框架下自行决定 **生成长度**，实现更精准的受控文本生成。 | 两个控制任务（情感、主题）上比单词级 Gibbs 采样提升 15‑20% 质量。 |
| **20** | *An LLM Compiler for Parallel Function Calling* | 将 **函数调用计划** 编译成 **并行执行图**，实现 **并行函数调用**，解决传统 **ReAct** 逐步调用的高延迟。 | 三段式：**Function Calling Planner → Task Fetching Unit → Executor**，兼容开源与闭源 LLM。 | 在多种函数调用任务上实现 **3.7×** 延迟加速、**6.7×** 成本降低、准确率提升约 **9%**。 |
| **21** | *Efficient Monotonic Multihead Attention* (EMMA) | 提出 **EMMA**：数值稳定、无偏差的 **单调对齐** 机制，专用于 **同步翻译（Simultaneous Translation）**，并加入 **方差削减** 与 **离线模型微调**。 | 在 **Spanish↔English** 同声传译任务上刷新 SOTA。 |
| **28** | *Simul‑LLM: A Framework for Exploring High‑Quality Simultaneous Translation with Large Language Models* | 首个 **开源** 框架专门针对 **LLM‑based SimulMT**，提供 **微调、评估管线**，验证传统 SimulMT 技巧在 LLM 上的可迁移性。 | 支持 **LLM‑Finetune → Simul‑MT** 流程，配套 **数据预处理、度量**。 | 在 IWSLT、MuST‑C 任务上展示 LLM 能实现与专用 NMT 相当的延迟‑质量平衡。 |
| **15** | *LaMPilot: An Open Benchmark Dataset for Autonomous Driving with Language Model Programs* | 将 **LLM** 与 **自动驾驶** 结合：模型生成 **调用已有功能原语的代码** 来执行自然语言指令（如 “超车”。）并提供 **LaMPilot‑Bench** 基准。 | 通过 **LLM‑program**（代码生成）实现 **指令执行**，首次在 AD 场景评估 LLM 程序能力。 | 多种开源 LLM（GPT‑3.5, Llama‑2）在基准上表现出可行的指令遵循能力。 |

> **科普解读**：  
> - **批量提示** 类似一次性向老师一次性提交多道题目，让老师一次性给出批量答案，省去一次次询问的费用。  
> - **注意力波形** 是模型内部决定“看哪一段文字”的机制，出现“凹槽”时会忽略重要信息。**Attention Buckets** 通过多路并行让不同的模型“看”到不同的波峰，从而避免信息丢失。  
> - **并行函数调用** 与 **LLM Compiler** 把 LLM 看成“程序员”，让它一次写好所有需要调用的函数，而不是一步一步等答复，极大降低响应时间。  

---

### 3️⃣ 安全与鲁棒性

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|-----------|----------|----------|-----------|
| **3** | *RoAST: Robustifying Language Models via Adversarial Perturbation with Selective Training* | 同时提升 **对抗鲁棒性**、**模型校准**、**常规鲁棒性**（如噪声）的一站式微调方法。 | 在 **对抗扰动** 期间仅 **选择性更新** 对模型最重要的参数，避免“过度偏移”。 | 对 6 种 LM（BERT、RoBERTa、DeBERTa 等）在 4 类鲁棒性评测上均优于 SOTA 微调。 |
| **6** | *Analyzing the Inherent Response Tendency of LLMs: Real‑World Instructions‑Driven Jailbreak* | 提出 **RADIAL** 自动 jailbreak 方法，利用 LLM 对“肯定回答”的固有倾向，通过 **真实指令拼接**
