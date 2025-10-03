# 2025-09-26 · cs.SE · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑09‑26 cs.SE 每日研究动态报告  

> **数据来源**：本日 19 篇 cs.SE 类别（软件工程）论文的标题与摘要。  
> **报告原则**：全部基于摘要原文，未自行添油加醋；专有名词、模型、数据集、方法名称均保留英文原文；面向非专业读者，提供必要的概念解释和背景说明。

---

## 一、热点方向概览  

| 序号 | 研究热点 | 涉及论文（编号） | 关键关键词 |
|------|----------|-------------------|------------|
| 1️⃣ | **LLM 驱动的自动化开发/辅助** | 1, 3, 5, 6, 7, 8, 9, 13, 14, 15, 16, 18, 19 | 自动生成教程、代码编辑、二进制反编译、游戏测试、库幻觉、绿色 Prompt、自动 bug 重现、指针分析、形式化验证、解释性克隆、链式草稿、HPC 代码调优 |
| 2️⃣ | **安全与可信** | 5, 8, 14, 15 | SecureVibeBench、库幻觉、CAF 检测、Vericoding |
| 3️⃣ | **性能调优 & 系统配置** | 4, 10, 19 | Surrogate model、GPU‑加速 Loopy Belief Propagation、HPC 多代理调优 |
| 4️⃣ | **数据集与基准** | 3, 5, 8, 11, 13, 15, 17 | AgentPack、SecureVibeBench、LibHalluBench、Reality‑Gap 多模态评估、TreeMind、Vericoding Benchmark、MULocBench |
| 5️⃣ | **可解释性 & 教学方法** | 12, 16 | 上下文特定调试教学、LLM‑后置解释器 |
| 6️⃣ | **软件工程的绿色 AI** | 9 | 语言复杂度对能耗的影响 |
| 7️⃣ | **多模态／多层抽象分析** | 2, 11 | 多层抽象软件分析框架、ADS 多模态仿真 |

可以看到，**LLM 与“代理”（agent）技术的全线渗透**是本日最显著的趋势——从自动生成文档、写代码、调试、测试到性能调优，几乎每个子领域都出现了基于大模型的系统或数据集。同时，**安全、可解释性与可持续性**被明确列为关键挑战，研究者分别通过专门基准、风险分析和能源评估来量化并推动改进。

下面按照上述热点进行细分，逐篇展开核心贡献、技术特点、实验场景以及对行业的潜在影响。

---

## 二、关键研究进展（按热点方向）

### 1️⃣ LLM 驱动的自动化开发与辅助

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 任务/实验对象 | 主要实验结果 |
|------|-----------|----------|----------|----------------|--------------|
| **1** | **From Task to Tutorial: An Automated GUI Framework for Excel Tutorial Document and Video Creation** | 第一次实现从自然语言任务描述全自动生成 Excel 教程（文档 + 视频）。 | - **Execution Agent**：把任务翻译成 Excel 操作计划并执行；<br>- 自动抽取中间产物（截图、操作序列）用于后处理；<br>- 采用 LLM 进行任务解释和操作规划。 | 1 559 条真实任务描述；生成的教程面向普通用户。 | 任务执行成功率提升 **8.5 %**（相对 SOTA 基线），教程可读性和教学效果接近或超过专家水平；人工成本下降至 **1/20**。 |
| **3** | **AgentPack: A Dataset of Code Changes, Co‑Authored by Agents and Humans** | 首个规模达 **1.8 M** 的人机共同编辑代码数据集，专注于 LLM 代码 agents（Claude Code、OpenAI Codex、Cursor Agent）。 | - 自动化爬取、过滤、标注流水线；<br>- 统计 agents 的采用趋势；<br>- 对比人‑only commit 数据集的噪声水平。 | 公共 GitHub 项目（截至 2025‑10‑初）。 | 用 AgentPack 微调的模型在代码编辑任务上 **超越** 仅使用人类 commit 的模型，证明“agent‑human 合著”数据的价值。 |
| **5** | **SecureVibeBench: Benchmarking Secure Vibe Coding of AI Agents via Reconstructing Vulnerability‑Introducing Scenarios** | 提供真实的安全代码生成基准，聚焦 **C/C++** 中 **多文件** 编辑场景，并对每个漏洞的产生位置进行精确标注。 | - 任务来源于 **OSS‑Fuzz** 项目中的真实漏洞；<br>- 同时评估功能正确性和安全性（静态+动态 oracle）。 | 105 个安全编码任务（41 个 OSS‑Fuzz 项目）。 | 5 种主流代码 agents（如 OpenHands）最好的仅达 **23.8 %** 正确且安全，凸显安全生成的巨大发展空间。 |
| **6** | **SK2Decompile: LLM‑based Two‑Phase Binary Decompilation from Skeleton to Skin** | 将二进制反编译拆分为 **结构恢复** + **标识符命名** 两阶段，使模型可分别优化语义结构和可读性。 | - 结构恢复模型生成抽象 IR（占位符代替所有标识符）；<br>- 强化学习奖励结构化、符合编译器语义的 IR；<br>- 标识符命名模型通过语义相似度奖励产生真实名称。 | HumanEval、GitHub2025 基准（分别衡量可执行率 R2I）。 | 相比 GPT‑5‑mini，**可重执行率**提升 **21.6 %**；相对 Idioms，**R2I**提升 **29.4 %**。 |
| **7** | **Leveraging LLM Agents for Automated Video Game Testing** | 首个在 **MMORPG**（大型多人在线角色扮演游戏）上部署的 LLM‑驱动测试框架 **TITAN**。 | - 高维游戏状态感知与抽象；<br>- 动作优化/优先级排序；<br>- 长时程推理 + 记忆回溯；<br>- 基于 LLM 的 oracle 检测功能/逻辑缺陷。 | 两款商业 MMORPG（PC 与移动）；8 条真实 QA 流水线已上线。 | 任务完成率 **95 %**，BUG 检测显著优于传统自动化方法；发现 **4** 个此前未被捕获的缺陷。 |
| **8** | **Library Hallucinations in LLM‑Generated Code: A Risk Analysis Grounded in Developer Queries** | 系统性量化 **库幻觉**（生成不存在的库或成员）在真实开发提示下的触发概率。 | - 7 大 LLM（包括商用与开源）在不同“自然语言”变体下的实验；<br>- 设计 **LibHalluBench** 供后续评估。 | 通过真实开发者的常见误拼、伪造库名、时间戳等 prompt 进行压测。 | 1‑字符拼写错误导致 **最高 26 %** 幻觉；完全伪造的库名被接受率 **最高 99 %**；基于时间的 prompt 触发率 **最高 85 %**。 |
| **9** | **Green Prompt Engineering: Investigating the Energy Impact of Prompt Design in Software Engineering** | 首次将 **语言可读性**（而非长度）纳入绿色 AI 能耗评估维度。 | - 通过改变 prompt 的句法复杂度（可读性）在 Small Language Models 上测能耗；<br>- 对 **需求分类** 任务进行 F1 与能耗双指标对比。 | 开源小模型（如 LLaMA‑7B）在需求分类基准上。 | 简化 prompt 可在 **不显著降低 F1**（< 2 %）的前提下降 **约 12 %** 能耗，提供了可操作的绿色 Prompt 设计指南。 |
| **13** | **TreeMind: Automatically Reproducing Android Bug Reports via LLM‑empowered Monte Carlo Tree Search** | 将 **LLM** 与 **Monte Carlo Tree Search (MCTS)** 融合，针对缺失信息的 Android 崩溃报告进行自动化复现。 | - 两个 LLM‑agent：**Expander**（生成 top‑k 动作）与 **Simulator**（预测动作成功概率并利用环境反馈）；<br>- MCTS 负责全局目标驱动的搜索与回溯。 | 93 条真实 Android Bug 报告（3 大基准数据集）。 | 成功率显著高于 4 种 SOTA 基线（ReBL、ReActDroid、AdbGPT、ReproBot）。 |
| **14** | **Boosting Pointer Analysis With LLM‑Enhanced Allocation Function Detection** | 引入 **LLM** 辅助检测 **自定义分配函数 (CAF)**，显著提升指针分析的精度。 | - 首先用 **value‑flow** 检测包装器；<br>- 对更复杂、可能有副作用的函数交由 LLM 推理，确保仅保留 **无副作用** 的 CAF；<br>- 将检测到的 CAF 当作标准堆分配建模。 | 17 个真实 C 项目（共 700+ CAF）。 | 与基线指针分析比较：**建模堆对象提升 38×**，**别名集合大小缩小 41.5 %**，运行时开销仅 **1.4×**；发现 29 条新内存 bug（含 6 条工业级）。 |
| **15** | **A benchmark for vericoding: formally verified program synthesis** | 首个规模最大的 **形式化验证代码生成**（vericoding）基准，区分 **vibe coding**（自然语言 → 代码） 与 **vericoding**（形式化规范 → 代码）两种任务。 | - 12 504 条形式化规范（Dafny、Verus/Rust、Lean）；<br>- 包含 6 174 条新问题；<br>- 对多种 off‑the‑shelf LLM 进行基准评测。 | 通过形式化规范自动生成可验证代码。 | 成功率：Dafny **82 %**，Verus/Rust **44 %**，Lean **27 %**；加入自然语言描述对性能提升不明显；过去一年 Dafny 验证成功率从 **68 %→96 %**。 |
| **16** | **Towards Human‑interpretable Explanation in Code Clone Detection using LLM‑based Post Hoc Explainer** | 采用 **ChatGPT‑4** 作为后置解释器，对 **GraphCodeBERT** 的克隆检测结果给出可读解释。 | - 零样本 (in‑context) 解释；<br>- 温度调至 0 可提升解释准确率；<br>- 解释准确率最高 **98 %**，可用解释占比 **95 %**。 | 代码克隆检测（语义克隆）任务。 | 证明 LLM 能在不暴露模型内部细节的前提下提供高质量解释，为可解释软件工程奠定基础。 |
| **18** | **Reinforcement Learning‑Guided Chain‑of‑Draft for Token‑Efficient Code Generation** | 在 **Chain‑of‑Draft (CoD)** 基础上，引入 **RL（Contextual Bandit）** 来挑选最优草稿，兼顾 **准确性** 与 **费用**（Token）效率。 | - 多策略（多样化）草稿生成；<br>- RL 通过代码复杂度、推理结构、策略元信息等特征打分；<br>- 只对最终选中的草稿收费，实现 **>50 %** 成本削减。 | 多个代码生成基准（MBPP、BigCodeBench、SWE‑bench Verified、Defects4J）。 | 与标准 Prompt、CoT、CoD 基线相比，整体准确率提升且 **Token 用量下降**，展现可持续的商业部署潜力。 |
| **19** | **VibeCodeHPC: An Agent‑Based Iterative Prompting Auto‑Tuner for HPC Code Generation Using LLMs** | 将 **Vibe Coding** 与 **多代理协同** 引入高性能计算（HPC）领域，实现 **无人工干预的代码性能调优**。 | - 四种角色：Project Manager、System Engineer、Programmer、Continuous Deliverer；<br>- 自动化配置、跨节点部署、运行时监控；<br>- 通过迭代 Prompt 完成 **CPU→GPU** 优化（矩阵乘、Jacobi 求解）。 | 超算环境（GPU‑配备节点）上的典型数值算子。 | 多代理配置明显优于单代理；实现了全自动的 **性能提升**，为 LLM 在 HPC 开发的落地提供了完整流水线。 |

> **通俗说明**：这些工作共同体现了“一站式”或“闭环”LLM 系统的崛起——从 **需求/任务输入** → **分析/规划** → **代码/文档生成** → **验证/调优** → **解释/报告**，几乎全部步骤已被自动化或在研究中得到验证。

---

### 2️⃣ 安全与可信

| 编号 | 论文标题 | 安全/可信贡献 | 关键技术 | 实验证明 |
|------|-----------|--------------|----------|----------|
| 5 | **SecureVibeBench** | 首个专门测评 LLM 代码 agents **安全性**（功能 + 漏洞）的大规模基准。 | 多文件、真实漏洞点、静态+动态 oracle。 | 5 个 agents 最高仅 23.8 % 兼具功能与安全。 |
| 8 | **Library Hallucinations** | 揭露 LLM 在 **库引用** 上的幻觉风险，提供 **LibHalluBench** 用于精细评估。 | 多语言模型、误拼、伪造库、时间戳 Prompt。 | 幻觉率最高 99 %（伪库名），提示需防护。 |
| 14 | **Boosting Pointer Analysis With LLM‑Enhanced Allocation Function Detection** | 通过 LLM 检测 **无副作用的自定义分配函数**，提升指针分析精度并发现新 bug。 | value‑flow + LLM 推理（侧重副作用判别）。 | 41.5 % 别名集缩小；发现 29 条新缺陷。 |
| 15 | **Vericoding Benchmark** | 区分 **形式化验证** 与普通代码生成，提供验证成功率量化，强调 **可验证性**（trusted code）。 | 大规模形式化规范（Dafny/Verus/Lean）。 | Dafny 82 % 验证成功，表明验证生成已可行。 |
| 13 | **TreeMind** | 通过 LLM+MCTS 复现 Android Bug，间接验证 **bug 再现的可靠性**，对安全漏洞定位有帮助。 | 两种 LLM‑agent（Expander & Simulator）+ MCTS。 | 93 条 bug 中成功
