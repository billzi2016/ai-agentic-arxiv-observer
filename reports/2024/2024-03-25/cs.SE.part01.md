# 2024-03-25 · cs.SE · Part 1/1

> 论文数：18 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑03‑25 cs.SE 研究动态报告  
（共 18 篇论文，覆盖 LLM 在软件工程中的新工具、评估方法、系统安全、DevOps 与系统‑of‑systems 等多个热点）

---

## 一、热点方向概览  

| 热点方向 | 关键议题 | 主要代表论文 |
|---|---|---|
| **LLM‑驱动的调试、故障定位与程序修复** | 将大语言模型（LLM）转化为“可交互的调试伙伴”或“自主修复代理”，解决传统调试成本高、定位范围受限的问题。 | ChatDBG、AgentFL、RepairAgent、CID、To Err is Machine |
| **代码推理与执行行为评估** | 评估 LLM 对程序运行过程的理解深度，而不仅是输入/输出的预测。 | REval、Reasoning Runtime Behavior of a Program with LLM、Output Format Biases |
| **模型安全与数据污染** | 防止深度学习模型被逆向/泄露、降低评估数据被训练数据污染的风险。 | CustomDLCoder、Concerned with Data Contamination? |
| **DevOps 与系统‑of‑systems（SoS）实践研究** | 通过大规模社区数据与问卷，揭示工具使用痛点、组织层面的培训需求以及 SoS 软件工程的演进路径。 | A Mixed Method Study of DevOps Challenges、Looking back and forward: A retrospective … |
| **测试代码可读性与大规模数据集** | 系统化梳理影响测试代码可读性的因素，提供规模达 50 万+ 合约的 Solidity 数据集。 | Investigating the Readability of Test Code、DISL |
| **多层次建模、量子软件栈 & Edge‑AI 部署** | 为资源受限的多层系统提供结构化设计模式、揭示量子软件层次耦合、探索 Edge‑AI 的算子/部署组合。 | Design Patterns for Multilevel Modeling and Simulation、Exposing the hidden layers …、On the Impact of Black‑box Deployment Strategies for Edge AI |

> **科普小结**：这些方向共同体现了“LLM 正从“代码生成”向“代码理解、交互与自主执行”进化”；与此同时，模型安全、评估公正性以及传统工程实践（DevOps、SoS）仍是不可回避的核心议题。

---

## 二、代表性工作细分与核心贡献

### 1. LLM + 调试 / 故障定位 / 程序修复  

| 论文 | 研究目标 | 方法亮点 | 实验规模/结果 | 影响力 & 未来趋势 |
|---|---|---|---|---|
| **ChatDBG: Augmenting Debugging with Large Language Models** | 为传统调试器（LLDB、GDB、Pdb）加入对话式智能助理，使程序员可用自然语言询问“为什么 x 为 null”。 | ① 让 LLM **“take the wheel”**：自主管理调试器（查询栈、观察变量）；② 双向交互——程序员给指令，LLM 返回解释或自动生成 fix。 | 在 C/C++ 与 Python（含 Jupyter）多样代码上，单轮查询可得到可执行修复 **67 %**，二轮提升至 **85 %**。下载量已超 **75 k** 次。 | 展示 LLM 可以成为 IDE/调试器的“智能插件”。未来可能进一步集成自动化单元测试、持续集成流水线。 |
| **AgentFL: Scaling LLM‑based Fault Localization to Project‑Level Context** | 解决 LLM 只能处理“局部（method/class）”代码的限制，实现跨项目层面的自动定位。 | 多代理系统：<br>① **Comprehension** 代理负责阅读源码与文档；<br>② **Navigation** 代理使用 **Test Behavior Tracking**、**Document‑Guided Search** 跨文件定位；<br>③ **Confirmation** 代理进行结果验证。<br>采用 **Multi‑Round Dialogue** 与 **Tool‑augmented** 方式。 | 在 Defects4J‑V1.2.0（395 个真实 bug）中 Top‑1 定位 **157**（≈40 %），优于其他 LLM 方法并与学习型定位技术互补。单个 bug 成本 **$0.074**、时长 **97 s**。 | 表明 **多代理 + 工具调用** 的模式是突破 LLM 长上下文瓶颈的可行路线。后续可探索更细粒度的“代码图”与跨仓库协同定位。 |
| **RepairAgent: An Autonomous, LLM‑Based Agent for Program Repair** | 将 LLM 视作自主决策体，能够在 **信息采集 → 生成修复 → 验证** 循环中自由调用工具。 | - **动态 Prompt** 让 LLM 与工具（如編译器、測試框架）交互；<br>- **有限状态机** 约束行为，确保步骤不乱序；<br>- 采用 **工具库**（代码分析、代码片段检索、补丁验证）。 | 在 Defects4J 上成功修复 **164** 个 bug（较基线多 39），平均 **270 k token**（≈$0.14）成本/bug。 | 为 “**LLM + 工具链**” 的自主修复提供了完整实验平台；未来可结合 **自我学习**、**持续反馈** 提升修复质量。 |
| **ChatGPT Incorrectness Detection in Software Reviews (CID)** | 解决开发者对 ChatGPT 回答可信度的焦虑，自动识别不正确答案。 | 基于 **Metamorphic Relationship**：同一问题多次 **文本上差异化** 提问，比较得到的答案；若答案互相冲突，则标记为 **Incorrect**。 | 在库选择基准实验中 **F1=0.74–0.75**，显著高于随机检测。 | 为 LLM 与 SE 工作流的 **安全使用** 打下基础；可与 CI 检查、代码审查工具进一步集成。 |
| **To Err is Machine: Vulnerability Detection Challenges LLM Reasoning** | 探索 LLM 在 **安全漏洞检测** 上的极限。 | 对 7 大 LLM（包括开源与商业）进行 **Balanced Accuracy** 评测，分析 **多步语义推理** 的薄弱环节。 | 最佳模型仅 **54.5 %** Balanced Accuracy；更大模型、更多预训练数据、甚至细粒度 Prompt 都未显著提升。 | 明确指出 **单纯扩容** 不能解决 **代码安全推理**，呼吁 **执行‑导向的预训练** 与 **专用安全语义模型**。 |

**共性**：均把 LLM 视为 **“可调用工具的智能体”**，通过 **多轮对话 + 外部工具**（调试器、编译器、测试框架）实现 **“思考 → 行动 → 反馈”** 的闭环。  
**差异**：  
- **ChatDBG** 聚焦人机协同、交互体验；  
- **AgentFL** 强调 **项目级上下文** 与 **多代理** 协作；  
- **RepairAgent** 注重 **全自动**（无需人工输入）并量化 **成本**；  
- **CID** 则是 **审查型**，帮助开发者判断 LLM 输出的 **真伪**；  
- **To Err is Machine** 反思 LLM 在 **安全推理** 仍显不足。

---

### 2. 代码推理、执行行为与评估偏差  

| 论文 | 关键问题 | 方法/框架 | 主要发现 |
|---|---|---|---|
| **Reasoning Runtime Behavior of a Program with LLM: How Far Are We?** | 现有代码推理基准（HumanEval、ClassEval）只关注输入/输出，忽视 **运行时中间行为** 与 **逻辑一致性**。 | 提出 **REval** 框架：① 重新组织已有基准为 **Runtime Behavior Reasoning** 与 **Incremental Consistency** 两类子任务；② 大规模实验评估 12 余流行 code‑LLM。 | LLM 在 **运行时行为推理** 平均准确率 **44.4 %**，一致性得分 **10.3**（非常低），说明模型在“**程序内部路径**”仍缺乏可靠认知。 |
| **Output Format Biases in the Evaluation of Large Language Models for Code Translation** | LLM 在代码翻译时往往输出 **混合格式**（代码 + 解释/注释），导致 **BLEU/CodeBLEU** 等指标产生偏差。 | 对 11 个开源 LLM（5 种编程语言）进行 **后处理率** 统计；提出 **Prompt + 正则表达式** 的抽取方案，提升 **Code Extraction Success Rate (CSR)** 至 **92.73 %**。 | 发现 **26.4 %–73.7 %** 的输出需后处理；同样的偏差也出现在 5 个闭源模型中。 | 强调 **评测管线** 必须统一 **输出格式**，否则会误判模型能力。 |
| **Concerned with Data Contamination? Assessing Countermeasures in Code Language Model** | 评估数据集可能已经被用于训练 CLM，导致 **数据污染**，进而夸大模型性能。 | 收集 **2 M+** Python 函数（时间戳 2018‑2023），构造 **Contaminated**（模型截断前）与 **Cleansed**（经过最新、文档化、重构等处理）的子集，比较多种 CLM 在两套数据上的表现。 | (1) “新数据”不一定导致性能下降，部分模型在 **Cleansed** 数据上甚至更好；<br>(2) **代码重构** 有时提升性能；<br>(3) **Perplexity** 不能区分两类数据。 | 为 **公平评测** 提供了实证依据，提示社区在发布新基准时应注明 **数据时间窗** 与 **清洗方法**。 |

**共性**：三篇论文都围绕 **评估方法学** 的缺陷展开，呼吁 **更细粒度的指标**（中间执行行为、一致性）和 **更严谨的数据治理**（去污、统一输出抽取）。  

---

### 3. 模型安全、边缘部署与硬件层面的创新  

| 论文 | 目标 | 技术实现 | 实验结果 |
|---|---|---|---|
| **Model‑less Is the Best Model: Generating Pure Code Implementations to Replace On‑Device DL Models** | 通过 **纯代码**（C++）实现 DL 推理，避免模型文件被**提取/逆向**。 | **CustomDLCoder**：① 解析 TFLite 模型 → 计算图；② 生成定制 C++ 代码（无模型文件）。 | 相比 TFLite：<br>- 推理加速 **21.8 % (x86‑64)** / **24.3 % (ARM64)**；<br>- 内存降低 **68.8 % / 36.0 %**；<br>- 防止模型泄漏。 |
| **On the Impact of Black‑box Deployment Strategies for Edge AI on Latency and Model Performance** | 在 **Edge‑AI** 场景下，对 **算子组合**（分区、量化、早退出）与 **部署层级**（Mobile/Edge/Cloud）进行横向对比。 | 对 4 种主流 CV 模型（ResNet、ResNext、FCN、DUC）进行 **9 种组合** 的推理实验。 | - 当 **延迟** 为首要目标时，**Edge‑Quantization + Early‑Exit** 综合优势明显；<br>- 追求 **高精度** 时，仅 **Quantization** 在 Edge 部署最稳；<br>- 对 **小输入**（FCN）可考虑 **网络受限的 Cloud**；<br>- 对 **大输入**（ResNet 等）Edge 仍优于 Cloud/Partition。 | 为 **MLOps** 提供了“**黑盒**”部署策略的经验指南，兼顾 **算子层面** 与 **硬件层** 的权衡。 |

---

### 4. DevOps、系统‑of‑systems 与建模方法  

| 论文 | 研究内容 | 主要发现 |
|---|---|---|
| **A Mixed Method Study of DevOps Challenges** | 基于 **174 K** 条 Stack Overflow 帖子 + 21 位从业者问卷，使用主题模型抽取 DevOps 讨论热点。 | - 归纳 **23** 主题 → 4 大类（Cloud & CI/CD、IaC、容器、QA）。<br>- **Cloud & CI/CD** 占 **48.6 %**；<br>- 最难回答的主题：**Infrastructure Exception Handling**、**Jenkins Distributed Architecture**。<br>- 调查显示 **实战经验、文档、正式培训** 为主要痛点。 |
| **Looking back and forward: A retrospective and future directions on Software Engineering for systems‑of‑systems** | 对 **SESoS** 系列工作坊 (2013‑2023) 的 57 篇论文进行 **系统综述 + 科学计量**，梳理 SoS SE 的演进。 | - 研究主题从 **需求/架构** → **运行时自适应** 趋向多样化；<br>- 地理分布显示 **北美/欧洲** 主导，亚洲贡献逐年上升；<br>- 未来方向包括 **自组织治理、跨域安全、持续演化验证**。 |
| **Design Patterns for Multilevel Modeling and Simulation** | 为 **多层次建模与仿真**（可在不同细粒度间切换）定义 **设计模式**，解决子模型互操作、状态同步等难题。 | - 归纳 **模型表示、兼容组合、数据交换** 三类模式；<br>- 部分模式来源于通用软件工程文献，另有 **特定于多层 M&S** 的创新。 |
| **Exposing the hidden layers and interplay in the quantum software stack** | 通过系统化分析，揭示 **量子软件栈**（硬件驱动层 → 编译层 → 应用层）之间被忽视的耦合关系。 | - 强调 **资源受限**（噪声、低 qubit）下，软件层面的 **瓶颈传播**；<br>- 为后续 **量子系统协同优化** 提供理论视角。 |

---

### 5. 数据集、代码可读性与实证研究  

| 论文 | 贡献 | 规模/要点 |
|---|---|---|
| **DISL: Fueling Research with A Large Dataset of Solidity Smart Contracts** | 收集 **514 506** 份已在 Ethereum 主网 **Verified** 的 Solidity 合约，时间截至 2024‑01‑15。 | - 超越现有数据集（规模、时间新鲜度）<br>- 支持 **ML 训练、静态分析、漏洞检测** 等多种 SE 任务。 |
| **Investigating the Readability of Test
