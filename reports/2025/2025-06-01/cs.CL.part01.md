# 2025-06-01 · cs.CL · Part 1/1

> 论文数：58 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑01 cs.CL 研究动态报告  
**共 58 篇论文（第 1/1 部分）**  

> 报告遵循 **“只说论文里出现的内容”** 的原则，所有模型、数据集、方法均保留原英文名称。以下结构分为 **热点方向 → 代表性工作 → 具体技术亮点 → 未来趋势**，并在每篇论文后给出核心贡献、任务场景、实验对象及公开资源，力求让非专业读者也能把握当日学术前沿。

---

## Ⅰ. 当日热点方向概览  

| 热点 | 涉及篇数 | 关键问题 |
|------|----------|----------|
| **跨语言隐私与安全** | 2 (1, 29) | 语言跨界的 PII 泄漏、企业敏感信息访问控制 |
| **超长上下文读懂与高效分块** | 2 (2, 54) | 动态切块、压缩‑KV 缓存、在 256k‑token 甚至 1M‑token 场景下保持准确性 |
| **LLM 评估新范式** | 9 (3, 6, 21, 30, 39, 42, 48, 55, 57) | “Judge‑as‑LLM”、鲁棒性/安全分级、少量问题快速评估、隐藏知识量化 |
| **结构化推理 & 知识图谱增强** | 6 (4, 12, 14, 24, 32, 40) | KG‑约束路径、生成式补全、对比式检索、代码‑语言概念共享 |
| **知识编辑 & 可编辑性** | 4 (10, 13, 20, 43) | 跨模型统一编辑、复杂问答、选择性忘记、可拒答检测 |
| **多模态/创意推理** | 5 (7, 8, 18, 22, 23) | 双过程视觉推理、Minecraft 创意猜测、因果推理、可供性 & 社交智能 |
| **低资源语言 & 文化适应** | 7 (5, 9, 17, 34, 49, 51, 56) | 研究文化写作、梵文格律诗、马拉地情感、日记写作目的、低资源语言概念形成、层次化稀疏自编码器、无语音训练的 Speech‑LLM |
| **语音 & 跨模态模型** | 5 (15, 31, 33, 44, 46) | EEG‑to‑text、双声道对话、荷兰语特化 Wav2Vec2、概念跨模态分析、芬兰瑞典口音检测 |
| **内部可解释性 & 表征几何** | 7 (16, 25, 36, 37, 38, 41, 52) | 信息瓶颈、向量组合性、局部维度、神经拓扑、身体情感、在线压缩 token、歧义检测 |
| **安全、伦理与偏见** | 6 (30, 46, 58, 47, 50, 53) | 极端内容分级、误读率、规范关键词偏见、惊讶度逆标度、对抗歧义、Mamba‑草稿加速 |

> **交叉点**：很多工作同时涉及多个热点（例如 **KG‑TRACES** 兼顾可解释推理与 KG，**RARE** 同时提供鲁棒性评估与时间敏感检索），显示当下研究正向“多维度、端到端”转型。

---

## Ⅱ. 代表性工作细分

下面按热点划分，先概括该方向的共性进展，再逐篇说明每篇论文的独特亮点。

### 1️⃣ 跨语言隐私泄露与企业敏感信息防护  

| 论文 | 核心贡献 | 方法要点 | 评估 & 结果 | 开源 |
|------|----------|----------|--------------|------|
| **[1] Understanding and Mitigating Cross‑lingual Privacy Leakage via Language‑specific and Universal Privacy Neurons** | 首次系统发现 **跨语言** PII 泄漏：训练数据仅中文/英文，查询其他语言仍可泄露。 | 通过层级信息流分析发现 **中层共享语义**、**后层语言‑特化**。定义 **privacy‑universal neurons**（跨语言）和 **language‑specific privacy neurons**（仅针对特定语言），在推理时 **deactivate** 这些神经元。 | 跨语言泄漏风险下降 **23.3%–31.6%**（不同语言对比）。 | 未提供代码链接（论文中未说明）。 |
| **[29] ACCESS DENIED INC: The First Benchmark Environment for Sensitivity Awareness** | 提出 **Sensitivity Awareness (SA)** 概念，制定企业级 **访问权规则** 检查框架。 | 构建 **ACCESS DENIED INC** 评价环境，给模型不同授权级别的查询，衡量 **误放/误拒** 率。 | 实验显示模型在 **未授权请求** 上表现差异显著，且在满足合法请求时仍有性能下降。 | 代码/数据公开（链接未提供）。 |

**共性趋势**：从 **隐蔽泄漏**（语言层面）到 **显式访问控制**（企业策略）两条路径并行，表明 LLM 安全研究正从“技术层面”向“治理层面”扩展。

---

### 2️⃣ 超长上下文阅读与高效分块  

| 论文 | 核心贡献 | 方法要点 | 评估 & 结果 | 开源 |
|------|----------|----------|--------------|------|
| **[2] Dynamic Chunking and Selection for Reading Comprehension of Ultra‑Long Context in Large Language Models** | 提出 **动态语义切块 + 问题感知挑选**，解决固定长度切分导致的语义割裂。 | 1) 计算相邻句子 **语义相似度** → 低相似度处自适应分块；2) 训练 **question‑aware classifier** 选出对答关键块。 | 在单/多跳 QA 基准（长度最高 256k tokens）上 ** consistently outperforms** 强基线；对不同输入长度保持鲁棒。 | 代码: https://github.com/ECNU-Text-Computing/DCS |
| **[54] Compress, Gather, and Recompute: REFORMing Long‑Context Processing in Transformers** | **两阶段压缩‑检索** 方案：**增量压缩 KV‑Cache + 关键 token 重新计算**。 | 1) 分块 processing + KV‑cache **压缩**；2) 相似度匹配挑选 **重要 token**，仅对其 **re‑compute**。 | 在 **RULER、BABILong**（1M tokens）上分别提升 **52% / 34%** 性能，推理时间下降 **30%**，显存削减 **5%**。 | 未提供代码链接。 |

**共性趋势**：**自适应切块**+**增量压缩** 成为处理数百千至百万 token 商业化的关键方案，未来可能与 **稀疏注意力**、**可扩展 KV‑Cache** 进一步融合。

---

### 3️⃣ LLM 评估新范式  

| 论文 | 评估对象 | 新颖点 | 关键发现 |
|------|----------|--------|----------|
| **[3] Improving Automatic Evaluation of LLMs in Biomedical Relation Extraction via LLMs‑as‑the‑Judge** | 生物医学关系抽取 | 让 **LLM 充当评审**，并提出 **结构化输出格式** 与 **领域适配** 技术。 | 传统 LLM‑judge 低于 **50%**，结构化输出提升 **≈15%**，跨数据集迁移进一步提升。 |
| **[6] RARE: Retrieval‑Aware Robustness Evaluation for Retrieval‑Augmented Generation Systems** | RAG 系统 | **RARE‑Get**（KG‑驱动关系自动构造）+ **RARE‑Met**（检索条件化鲁棒性度量）。 | 在 **金融/经济/政策** 动态语料上发现 RAG 对 **文档扰动** 极为脆弱，**多跳** 查询鲁棒性最差。 |
| **[21] Improve MLLM Benchmark Efficiency through Interview** | 多模态 LLM | **MITV**：仅用少量**难度标记问题**进行“面试”，快速估计整体表现。 | 在多个 MLLM 基准上，以 **<5%** 的问题数获得与完整评测相近的分数。 |
| **[30] XGUARD: A Graded Benchmark for Evaluating Safety Failures of LLMs on Extremist Content** | 极端/暴力内容安全 | 5 级 **危险度** 标签 + **Attack Severity Curve**（ASC）可视化。 | 对 6 大 LLM 揭示 **安全梯度差异**，轻量防御往往牺牲 **表达自由**。 |
| **[39] SealQA** | 搜索增强 LLM | 3 版数据集（普通、Hard、Long）聚焦 **噪声/冲突检索** 与 **长文档 needle‑in‑haystack**。 | 主流 LLM 在最难版 **Seal‑0** 仍近 **0%** 正确率，提升算力并不能显著改善。 |
| **[42] Un‑considering Contextual Information: Assessing LLMs' Understanding of Indexical Elements** | 指示词 (I、you、here、tomorrow) | 首个 **English Indexical Dataset**（1600 题）+ 多模型评测。 | 对 **I** 较好，对 **you/here/tomorrow** 明显失误，语法线索的正负影响显著。 |
| **[48] LAQuer: Localized Attribution Queries in Content‑grounded Generation** | 内容生成溯源 | 将 **span‑level** 归属问题转为 **LLM‑prompt** 与 **内部表征** 两种解法。 | 在 **多文档摘要** 与 **长篇 QA** 中显著 **压缩归属文本长度**，提升可读性。 |
| **[55] Evaluating the Unseen Capabilities: How Many Theorems Do LLMs Know?** | LLM 隐形知识 | **KnowSum** 统计框架：基于出现频次推断 **未观察的知识量**。 | 发现 **大量** 知识未被常规评测捕获，模型排名因此大幅变化。 |
| **[57] Unified Game Moderation** | 游戏聊天毒性 | **软提示**+**LLM‑辅助标签迁移**，在 7 种新语言上实现 **32.96%–58.88%** macro‑F1。 | 统一模型显著降低维护成本。 |

**共性趋势**：  
- **LLM‑as‑Judge** 与 **结构化输出** 正在缓解传统指标的“语言表面匹配”不足。  
- **鲁棒性/安全分级**（RARE、XGUARD、SealQA）转向 **细粒度、情境化** 的评估。  
- **少量问题高效评估**（MITV）和 **隐形知识估计**（KnowSum）表明研究者希望 **降低评测成本**、**捕捉未知能力**。

---

### 4️⃣ 知识图谱、结构化推理与代码‑语言共生  

| 论文 | 任务 | 关键技术 | 实验亮点 |
|------|------|-----------|----------|
| **[4] KG‑TRACES** | 复杂推理（WebQSP、CWQ） | **KG‑约束轨迹推理 + 归因监督**：三重监督（符号路径、三元路径、归因式推理）。 | Hits@1 提升 **+1.6% (WebQSP)** 与 **+4.8% (CWQ)**，医学领域亦可迁移。 |
| **[12] HERGC** | 多模态 KG 完成 (MMKG) | **异构专家检索 + 生成式 LLM 判别**，可选 **in‑context** 或 **轻量微调**。 | 三大 MMKG 基准显著领先现有方法。 |
| **[14] CoRE** | 表格/结构化数据推理（Text‑to‑SQL、TableQA） | **经验记忆** + **对比 ICL**；利用 **MCTS‑生成的经验** 扩充训练。 | 平均提升 **3.44% (Text‑to‑SQL)** 与 **4.24% (TableQA)**，挑战任务提升 **最高 17.2%**。 |
| **[24] Pi‑SQL** | Text‑to‑SQL | 先生成 **Python 辅助程序**（细粒度指南），再依据 Python 生成 **SQL**。 | 有效提升 **执行准确率**，有效分数提升 **4.55**，相对基线提升 **3.20**。 |
| **[32] LEMONADE** | 多语言冲突事件抽取 | 引入 **抽象事件抽取（AEE）** 与 **抽象实体链接（AEL）**；提供 **ZEST** 检索式零样本系统。 | 零样本 F1 **58.3%**（整体），实体链接 F1 **45.7%**，仍低于监督上限，映射多语言挑战。 |
| **[40] How Programming Concepts and Neurons Are Shared in Code Language Models** | 代码语言模型内部概念 | **Few‑shot 翻译** 加 **中层激活解码**，发现 **语言‑特化神经元** 聚集在 **顶部层**，底层更通用。 | 揭示 **跨语言/代码共享概念** 的层次结构，为代码 LLM 可解释性提供依据。 |

**共性趋势**：  
- **显式路径/轨迹监督**（KG‑TRACES）与 **经验记忆对比学习**（CoRE）正成为提升 **可解释性** 与 **结构化常识** 的主流手段。  
- **跨模态/跨语言的统一检索 + 生成**（HERGC、Pi‑SQL）展示了 **“检索‑生成”** 框架的可扩展性。  

---

### 5️⃣ 知识编辑、可编辑性与拒答能力  

| 论文 | 目标 | 方法核心 | 关键实验 |
|------|------|-----------|----------|
| **[10] One for All: Update Parameterized Knowledge Across Multiple Models** | 同时编辑多模型
