# 2026-02-02 · cs.CL · Part 1/1

> 论文数：102 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑02  cs.CL（计算语言学）每日研究动态报告  

**全文基于当天公开的 102 篇论文标题与摘要撰写，** 严格遵循原文信息，不进行任何未经验证的推断。为帮助非专业读者快速把握进展，本文在保持学术严谨的同时，附加了简洁的科普解释。报告结构如下：

1. **热点方向总览** – 当日最活跃的研究主题及其驱动因素。  
2. **代表性工作深度解析** – 按主题对多篇相关论文进行归类、共性概括，再逐篇指出创新点与实验亮点。  
3. **新颖方法与技术亮点** – 重点技术（如 Steering Vector Fields、Attention‑Based Embeddings、Test‑Time Scaling 等）的原理与优势。  
4. **值得关注的趋势与未来挑战** – 从数据、评测、跨语言、可解释性等角度提出展望。  

---

## 1. 热点方向总览

| 主题 | 关联论文数量 | 核心问题 | 近期突破 |
|------|--------------|----------|----------|
| **LLM 对齐、奖励建模与安全防护** | 12 | 如何在不泄露训练数据、且对抗 jailbreak 的情况下让模型输出符合人类价值观？ | Rubric‑ARM 提出**可变评分量表（Rubric）生成**；**Certified Semantic Smoothing (CSS)** 给出**统计证明的鲁棒性**；**SEA‑Guard** 构建**地区文化安全数据**；**Provable Defense Framework** 通过**噪声增强对齐**实现**可证明的鲁棒性**。 |
| **长上下文 / 测试时伸缩（Test‑Time Scaling）** | 14 | LLM 在超过上下文窗口的任务（深度研究、长文生成）中出现信息压缩与计算瓶颈。 | **FS‑Researcher** 将文件系统当作持久外部记忆；**COMI** 用 **MIG** 实现 32× 压缩仍保持 25 分 Exact Match 提升；**RAM**（Read As Human）模仿人类**精读+略读**；**Focus‑dLLM** 通过**置信度引导的注意稀疏**达到 29× 加速；**OOMB** 通过**激活块重算 + KV‑Cache 分页**把 4M‑token 训练压缩到单卡。 |
| **代理（Agentic）系统与工具使用** | 13 | 如何让 LLM 能自主检索、规划、并在开放环境中安全执行？ | **DeepControl** 引入信息效用度量实现**自适应检索**；**ARTIS** 用**模拟交互**实现风险感知的测试时扩展；**D‑CORE** 鼓励**任务分解**后再组合推理；**RE‑TRAC** 通过**跨轨迹状态压缩**提升深度搜索；**MemSkill** 把记忆操作抽象为可学习的 **skill**；**xMemory** 采用**去耦‑聚合**的记忆层级结构；**WideSeek** 通过 **多代理并行**实现**宽搜索**。 |
| **评测基准与自动评估** | 10 | 需要更真实、更细粒度的指标来衡量模型在复杂任务、跨语言、长期记忆等方面的表现。 | **Wiki Live Challenge** 用 **Good Articles** 设立严格的 **39 项写作质量** 评估；**A2Eval** 让评测本身自动生成、压缩 85%；**ES‑MemEval** 引入 **情感支持长期记忆** 多维评估；**GuideWeb** 评测 **网页内置帮助** 生成质量；**StoryScore** 为 **科学故事生成** 设计多维度指标；**GapEval** 测量 **理解 ↔ 生成** 的对齐缺口；**Metalinguistic Knowledge (WALS)** 用 192 项语言特征评估跨语言元语言认知。 |
| **嵌入、表征与几何解释** | 9 | 探索 LLM 内部向量如何编码语义、推理与知识，提升检索、控制与解释能力。 | **Attention‑Value Embeddings** 证明 **注意值向量** 超越 hidden‑states；**Steering Vector Fields (SVF)** 让 **控制向量** 随激活位置自适应；**Mechanistic Indicators** 用 **Normalized Branching Factor / KL** 预测 steering 成功率；**Functional Subspace** 揭示 **子空间代数** 在 in‑context learning 中的作用；**Mixture‑of‑Experts with Intermediate CTC** 为 **口音 ASR** 引入**专家路由**；**MFA‑based Region Decomposition** 将概念视作 **高斯区域** 而非单一方向；**Sentence Curve LM** 把句子看成 **样条曲线** 进行生成。 |
| **多语言、低资源与文化适配** | 12 | 让 LLM 更好地服务非英语、方言或特定文化语境。 | **MedAraBench** 建立阿拉伯医学 QA 基准；**Dicta‑LM 3.0** 发布 **希伯来语 65k‑token** 模型；**OpenSeal** 证明 **纯平行语料** 能高效扩展东南亚语言；**SEA‑Guard** 形成 **东南亚多语言安全模型**；**dziribot** 专注 **阿尔及利亚阿拉伯方言 (Darja)**；**AmharicStoryQA**、**Sinhala Physical Common‑Sense**、**Arabic Story QA** 进一步覆盖 **低资源语言**。 |
| **生成质量、压缩与水印** | 4 | 在保持流畅度的同时对生成文本进行可追溯、可辨识的标记。 | **WorldCup** 通过 **层级竞争机制 + 熵调节** 实现 **多比特水印**；**Zero2Text** 展示 **跨域向量逆向攻击** 的威胁；**StoryScore** 兼顾 **创意与事实** 的评估；**AR‑MAP** 把 **自回归 LLM** 作为 **扩散 LLM** 的**隐式教师**，提升对齐而不增加方差。 |
| **实用系统与工程** | 5 | 关注训练/推理效率、硬件利用率以及软件生态。 | **BBPE16** 用 **UTF‑16** 改善多语言 ASR Token 计数；**Focus‑dLLM** 通过 **置信度引导的稀疏注意** 加速 Diffusion‑LLM；**OOMB** 通过 **激活块重算+KV分页** 让 4M‑token 训练在单卡可行；**InfMem** 用 **系统2‑式记忆控制** 提升长文 QA 效率；**Make Every Draft Count** 将 **草稿模型隐藏状态** 复用，实现 3.3× 加速。 |

---

## 2. 代表性工作深度解析（按主题归类）

### 2.1 LLM 对齐、奖励建模与安全防护  

| 论文 | 核心贡献 | 方法亮点 | 实验重点 |
|------|----------|----------|-----------|
| **Rubric‑ARM**（Alternating Reinforcement Learning for Rubric‑Based Reward Modeling） | 首次把 **rubric（评估量表）生成** 视作可学习的 **latent action**，实现多维质量评估。 | - **交替优化**（alternating schedule）缓解 simultaneous update 的非平稳性；<br>- 理论上证明该调度降低梯度方差。 | 在多项基准（包括开放式写作与指令跟随）上取得 **SOTA**，显著提升 **离线/在线 RL** 的策略对齐。 |
| **Provable Defense Framework for LLM Jailbreaks via Noise‑Augmented Alignment** | 提出 **Certified Semantic Smoothing (CSS)** 以及 **Noise‑Augmented Alignment Tuning (NAAT)**，实现 **统计可证明的鲁棒性**。 | - 将输入划分为 **不可变结构 Prompt** 和 **可变 Payload**；<br>- 使用 **超几何分布** 给出 **ℓ₀** 级别的安全证书。 | 在 **Llama‑3** 上将 **梯度攻击成功率** 从 84.2% 降至 1.2%，同时保持 94.1% 的普通实用性。 |
| **SEA‑Guard**（Culturally Grounded Multilingual Safeguard for Southeast Asia） | 首个 **针对东南亚文化** 的多语言安全模型。 | - **Agentic 数据生成框架** 大规模合成地区特有安全数据；<br>- 训练 **SEA‑Guard** 系列模型，实现跨语言、跨文化的安全检测。 | 在多项基准与地区变体上均超越现有安全模型，兼顾 **区域敏感内容检测** 与 **通用安全**。 |
| **CSS + NAAT**（同上）| 同上 | 同上 | 同上 |
| **Other safety‑related works**（如 **Provable Defense**, **Noise‑Augmented Alignment**, **SEA‑Guard**）| 共同推动 LLM 从 **经验性防御** 向 **可证明安全** 迁移。 |

> **科普说明**：传统安全防御往往只能在已知攻击上“打补丁”。CSS 通过对模型输出的 **统计平滑** 把整个输入空间包裹在一个“安全气泡”里；NAAT 则把模型本身当作 **噪声去噪器**，让它在噪声扰动后仍能恢复正确的语义，从而实现 **数学意义上的安全证书**。  

### 2.2 长上下文、上下文压缩与 Test‑Time Scaling  

| 论文 | 核心贡献 | 方法亮点 | 实验表现 |
|------|----------|----------|----------|
| **FS‑Researcher** | 引入 **文件系统（File‑system）** 作为持久外部记忆，实现 **深度研究** 跨越上下文窗口。 | 两代理：**Context Builder**（爬网、结构化笔记）+ **Report Writer**（逐段写报告）。文件系统是 **共享协调介质**，支持跨会话迭代。 | 在 **DeepResearch Bench** 与 **DeepConsult** 上取得 **SOTA** 报告质量；报告质量随 **Context Builder** 计算预算呈正相关。 |
| **COMI**（Coarse‑to‑fine Context Compression via Marginal Information Gain） | 在极端压缩（32×）下仍保持高质量，提出 **MIG** 衡量“相关性‑冗余”。 | 两阶段：**Coarse‑Grained Group Reallocation** + **Fine‑Grained Token Merging**；预测 **信息增益** 进而动态分配压缩比例。 | 在 **NaturalQuestions** 等 QA 基准上实现 **≈25 分 EM** 提升，显著优于已有压缩方法。 |
| **RAM**（Read As Human） | 模仿 **精读‑略读** 行为，将段落划分为 **Close‑reading** 与 **Skimming** 两类。 | - **并行查询‑编码**；<br>- **对比学习** 用正负 query‑segment 对提升分界判定。 | 在 多项 QA 与摘要数据集上超出基线，且在 **16K‑32K** 输入上实现 **12×** 推理加速。 |
| **Focus‑dLLM** | 为 **Diffusion LLM** 设计 **训练‑free 稀疏注意**，基于 **置信度** 预测未解码位置。 | - **Past Confidence‑Guided Indicator**；<br>- **Sink‑aware pruning** 在跨层共享 sink 位点。 | 在 32K 上实现 **29×** 无损加速，保持生成质量。 |
| **OOMB**（Out of the Memory Barrier） | 通过 **Chunk‑Recurrent** + **激活块重算** 将激活内存维持 **O(1)**，只随 **KV‑Cache** 增长。 | - **分页 KV‑Cache 管理**；<br>- **异步 CPU Offloading**；<br>- **页级稀疏注意** 降低计算/通信。 | 训练 **Qwen2.5‑7B** 时每增加 **10K** token 仅消耗 **10 MB** GPU 内存，实现 **4M token** 单卡训练。 |
| **Other works**（如 **BBPE16**、**Latent Exploration Decoding (LED)**、**Dynamic Decoupled Conditional Advantage (DDCA)**）| 分别在 **多语言 ASR Token 化**、**后训练推理探索**、**RL‑length惩罚** 方面提供补充。 |

> **科普说明**：普通 LLM 的上下文窗口一般在 4–8 k token 左右，面对需要数十万 token 的科研报告或全书时会“记不住”。FS‑Researcher 把 **硬盘/文件系统** 当作“外部记忆”，让模型在每一次检索后把结构化笔记写入磁盘，再在写报告时随时读取；而 COMI、RAM、Focus‑dLLM 则尝试 **压缩** 信息，使得长文本可以在 **有限显存** 中保持关键语义，类似于人类在阅读时对重要段落进行标记、对其余内容速记。  

### 2.3 代理体系、工具使用与风险感知  

| 论文 | 任务场景 | 创新点 | 关键实验 |
|------|----------|--------|----------|
| **DeepControl** | **搜索‑增强推理**（多步检索 + 推理） | 引入 **信息效用 (Information Utility)**，实现 **检索继续/停止** 与 **粒度控制** 的自适应调度。 | 在七个基准上平均提升 **9.4%（Qwen2.5‑7B）** 与 **8.6%（Qwen2.5‑3B）**；对比 **RL‑based** 方法表现更稳健。 |
| **ARTIS**（Agentic Risk‑Aware Test‑Time Scaling） | **动作决策**（真实环境交互） | **模拟交互** + **风险感知工具模拟器**，在真实执行前进行 **多轮仿真**；针对 **罕见高危失败** 进行目标数据生成。 | 在多步 Agentic 基准上显著提升可靠性，风险感知模拟器是提升的必要条件。 |
| **D‑CORE**（Decomposing tasks & Composing reasoning） | **复杂工具使用**（代码、数据库、计算） | 两阶段 **任务分解 → 组合**：先自蒸馏学习分解，再通过 **多样性‑RL** 恢复全局推理。 | 在 **BFCLv3** 上 8B 模型比同等规模最强模型高 **5.7%**，14B 模型在 **79.3%** 正确率上超越 70B 基准。 |
| **RE‑TRAC**（Recursive Trajectory Compression） | **深度研究 Agent**（ReAct 框架） | 通过 **跨轨迹状态压缩** 把每轮搜索结果抽象成结构化状态，供后续轨迹条件化使用。 | 在 **BrowseComp** 上比 ReAct 提升 **15–20%**，并实现 **token 使用下降** 与 **工具调用次数下降**。 |
| **MemSkill** | **Agent 记忆** | 把记忆操作抽象为 **可学习的 Skill**（抽取、合并、
