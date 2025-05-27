# 2025-05-26 · cs.CL · Part 1/1

> 论文数：155 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑05‑26  cs.CL（计算语言学）每日研究动态报告**  
（共 155 篇论文，全文基于摘要撰写，未加入任何推断或捏造信息）

---

## 1️⃣ 本日热点概览

| 热点方向 | 关键技术/概念 | 代表性论文（编号） |
|----------|--------------|--------------------|
| 大规模语言模型（LLM）推理与对齐 | **Chain‑of‑Thought、Self‑Reflective Planning、适应性路由、证据触发、元学习视角** | 6, 7, 11, 12, 15, 30, 31, 38, 54, 57, 68, 84, 115, 124 |
| 多模态/音频‑语言模型 | **Speech‑TTS、Audio‑LLM鲁棒性、跨模态检索、视觉‑语言一致性** | 2, 30, 33, 45, 70, 101, 124 |
| 检索增强生成（RAG）与知识图谱融合 | **Hybrid Neural‑Symbolic、Multi‑Agent RAG、知识追踪、结构化检索** | 24, 53, 87, 89, 113, 147 |
| 评估与基准建设 | **GEC 评估库、代码摘要基线、长上下文基准、专题数据集** | 3, 4, 9, 16, 18, 21, 23, 28, 71, 79, 90, 118, 129, 131, 140 |
| Prompt / 对齐 / 安全 / 版权 | **Prompt‑优化闭环、微观对齐、版权保护触发、政策对齐、工具调用对齐** | 20, 52, 55, 56, 80, 85, 95, 122 |
| 小模型、效率与压缩 | **小模型体系、混合并行、KV‑Cache 优化、量化/压缩、结构化稀疏** | 23, 28, 45, 50, 92, 99, 131 |
| 语言/文化多样性 & 低资源 | **跨语言检索、非英语数学、非洲语言、植根文化的微调** | 17, 32, 65, 66, 73, 84, 127, 132 |
| 任务专化（医学、法律、智能家居、司法等） | **Medical RAG、Legal Dialogue、Smart‑Home 指令、法律检索** | 24, 41, 34, 47, 61, 62, 71, 128 |
| 可解释性、因果/结构分析 | **因果蒸馏、解释一致性、语法专化、注意力不确定性** | 19, 25, 44, 48, 83, 82, 103 |
| 生成式对抗/安全 | **Jailbreak、隐写、鲁棒性、攻击评估** | 94, 154, 155 |

> 以上热点相互交叉：比如 **LLM 推理与对齐** 与 **Prompt/安全**、**多模态** 与 **评估基准**、**小模型/压缩** 与 **跨语言/低资源** 均出现频繁共现的技术或数据需求。

---

## 2️⃣ 细分研究方向及论文概览

### 2.1 LLM 推理、规划与自我监督  

| 编号 | 题目 | 贡献要点 | 任务/数据 |
|------|------|----------|------------|
| **6** | Self‑Reflective Planning with Knowledge Graphs | 通过“计划‑检索‑迭代反思”闭环，将 LLM 与 KG 结合，显著提升 QA 可靠性。 | QA（公开数据集） |
| **7** | The Role of Diversity in In‑Context Learning | 首次系统实验多样性对 ICL 效果的影响，提出理论框架解释多样性提升。 | 多任务 ICL（情感、数学、代码） |
| **11** | Route to Reason (RTR) | 动态路由模型与推理策略，根据难度在多模型/策略间切换，降低 60%+ token 使用。 | 7 大模型+4 推理策略 |
| **12** | Surrogate Signals from Format and Length | 用“格式‑长度”两类轻量信号做 RL 奖励，实现 40% AIME2024 准确率（7B）且无需真值。 | 数学解题 |
| **15** | Continuous Self‑Improvement of LLMs by Test‑time Training | VDS‑TTT 框架：使用验证器挑选高置信度伪标签进行 LoRA 微调，实现 32% 相对提升。 | 多任务基准 |
| **38** | Interleaved Reasoning via RL | RL 训练让 LLM 在多步推理中交替思考与作答，降低 37% 推理长度、80%+ TTFT。 | 5 任务数据集 |
| **54** | Efficient Reasoning via Chain of Unconscious Thought (CoUT) | 引入“无意识思考”让模型内部化推理，Token 使用下降 47% 仍保持精度。 | 多推理基准 |
| **57** | What Really Matters in Many‑Shot Attacks? | 发现长上下文攻击主要受上下文长度影响，随长度线性恶化安全性。 | 多场景 jailbreak |
| **84** | Incentivizing Strong Reasoning from Weak Supervision | 用远弱模型示例进行监督，可恢复 94% RL 效果，成本低。 | 推理基准 |
| **115** | ARM (Adaptive Reasoning Model) | 让模型自主在 Direct Answer / Short‑CoT / Code / Long‑CoT 四种格式间切换，降低 30%‑70% token。 | 多任务推理 |
| **123** | Reasoning LLMs are Wandering Solution Explorers | 系统识别 RLLM 的“随意探索”问题，提出新评估指标关注推理结构。 | 推理基准分析 |
| **126** | Enhancing Logical Reasoning via Symbolically‑Guided Monte Carlo | 生成符号化推理轨迹，通过 MC 估计强化 PRM，提升 FOLIO/LogicAsker。 | 逻辑推理 |
| **127** | GraphGen (知识驱动合成数据) | 用知识图谱指导合成 QA，重点长尾和多跳，提升闭书 QA 表现。 | QA（闭书） |
| **130** | PreP‑OCR (文档图像恢复 + OCR) | 两阶段恢复‑纠错流水线，字符错误率降低 63‑70%。 | 文档 OCR |
| **131** | HAMburger (Token Smashing) | 将多个 token 合并进同一 KV，推理速度提升 2×，缓存需求次线性。 | 通用 LLM 推理 |
| **135** | InFact (Informativeness Alignment) | 在事实性任务上加入信息量对齐目标，同时提升事实正确率。 | 事实性生成 |
| **150** | RES‑FAIR (Residual Flow Adjustment) | 通过残差流投影校正 VLM 中的性别/种族偏差，保持生成质量。 | 多模态公平性 |

> **共性**：多数工作采用 **自监督/强化学习 + 结构化信号**（KG、格式、长度、符号轨迹）来提升模型的 **可靠性、效率或可解释性**。  
> **创新点**：① 引入 **“反思‑计划‑迭代”** 框架（6、15、38）；② **推理格式自适应**（11、115）；③ **轻量 surrogate 信号**（12、54）；④ **符号‑蒙特卡罗** 进行细粒度奖励（126）。

---

### 2.2 多模态与音频‑语言模型  

| 编号 | 题目 | 贡献要点 | 应用场景 |
|------|------|----------|----------|
| **2** | GSA‑TTS | 渐进式风格编码器捕获局部语音风格，实现 zero‑shot 语音合成。 | TTS 零样本 |
| **30** | Evaluating Robustness of Large Audio Language Models | 体系化四类音频注入攻击，量化不同模型的防护能力。 | 音频 LLM 安全 |
| **33** | Languages in Whisper‑Style Speech Encoders | 在去除音素干扰后验证跨语言对齐为语义而非音素。 | 多语言语音检索 |
| **45** | Conditional Pointwise Mutual Information (C‑PMI) | 解码阶段联合视觉‑文本互信息，显著降低 LVLM 幻觉。 | LVLM 生成 |
| **70** | ALAS (Latent Alignment Score) | 提供音‑文对齐度量，验证在 SLU 中的层级表现。 | SLU 评估 |
| **101** | Thinking with Visual Abstract (VAT) | 用视觉抽象代替冗长 CoT，提升多模态推理效率 2.2%↑。 | MLLM 推理 |
| **124** | MangaVQA / MangaLMM | 专门的漫画图文理解基准，发布 MangaLMM 模型。 | 漫画 VQA |
| **138** | Gatsby Without the ‘E’ (Lipogram) | 探索 LLM 在强约束写作（去除字母）中的表现。 | 受限文本生成 |

> **共性**：对 **跨模态对齐** 与 **可靠性** 进行系统化评估或改进，重点在 **音频/视觉信息的语义对齐** 与 **噪声/攻击鲁棒性**。  
> **趋势**：从 **单一模态** 向 **多模态协同**（如 45、101）发展，且 **评估工具**（30、70）同步完善。

---

### 2.3 检索增强生成（RAG）与知识图谱融合  

| 编号 | 题目 | 关键创新 | 目标任务 |
|------|------|----------|----------|
| **24** | DoctorRAG | 结合医学知识库与患者案例的混合检索，使用 Multi‑Agent 文本梯度提升诊疗准确性。 | 医疗问答 |
| **53** | NeuSym‑RAG | 用多视图切块和结构化符号检索并行，提升 PDF‑QA。 | PDF 文档问答 |
| **87** | MA‑RAG | 四‑Agent（Planner, Step‑Definer, Extractor, QA）协同 RAG，显著提升多跳 QA。 | 多跳 QA |
| **89** | Survey on LLM + KG for QA | 综述 LLM 与 KG 结合方法，提出结构化分类框架（未新模型）。 | QA 综述 |
| **113** | KnowTrace | 通过自动构建任务相关知识三元组的图结构，防止上下文膨胀。 | 多步 QA |
| **147** | R3‑RAG | 用 RL 学习「推理‑检索」交替过程，奖励包括答案正确性和文档相关性。 | RAG 强化学习 |
| **163**（未列出） – **（若有类似）** | — | — | — |

> **共性**：**多 Agent**、**结构化检索** 与 **强化学习** 成为提升 RAG 效率与准确性的核心手段。  
> **重点**：从 **“一次检索‑一次生成”** 逐步转向 **“交互式、层次化、图结构化检索”**（53、113、147）。

---

### 2.4 评估、基准与工具库  

| 编号 | 题目 | 贡献 | 覆盖任务 |
|------|------|------|----------|
| **3** | gec‑metrics | 统一 GEC 评测库，提供 API、可视化与元评估。 | 语法错误校正 |
| **4** | Simple and Effective Baselines for Code Summarisation Evaluation | 用 LLM 打分代替 n‑gram/嵌入指标，可直接考虑代码上下文。 | 代码摘要 |
| **9** | Rhapsody (Podcast Highlight) | 13K podcast 高光数据集，提供二分类基线，显示 GPT‑4o 仍弱。 | 长音频高光检测 |
| **16** | CulFiT | 多语言文化‑aware 微调框架，发布 GlobalCultureQA。 | 文化敏感 QA |
| **18** | LLM Meets Scene Graph | TSG‑Bench 评测 LLM 对 Scene Graph 的理解/生成，揭示生成困难。 | 场景图生成 |
| **21** | Analyzing Biases in Political Dialogue | BEADS 标注框架对 2024 美总统辩论进行偏见标注，提供对比 ChatGPT 与人工。 | 政治话语分析 |
| **23** | Small Language Models: Architectures, Techniques … | SLM 系统综述，提供体系化分类与评估套件。 | 小模型综述 |
| **28** | FlowHN (Parallel Hybrid Networks) | 在并行 Attention‑SSM 框架中实现 FLOP‑aware 动态 token 分配，提升 4× TPS。 | 语言建模 |
| **71** | MiniLongBench | 对 LongBench 进行信息稀疏剪枝，成本降至 4.5% 仍保持 0.97 相关系数。 | 长上下文基准 |
| **76** | MAS‑LoRA (Mixture of Accent‑Specific LoRAs) | 对 Whisper 多口音 ASR 使用 LoRA 专家混合，提升未知口音性能。 | 多口音 ASR |
| **81** | STeP (Self‑Reflected Trajectories) | 合成自我反思轨迹与部分遮蔽，提高 LLM‑Agent 在 ALFWorld 等任务的表现。 | Agent 训练 |
| **92** | ERC‑SVD | 引入残差控制的 SVD 压缩，仅压缩后层降低误差传播。 | LLM 压缩 |
| **99** | Pangu Light (结构化剪枝 + 重初始化) | 通过 CLAP、SLNP 等权重重初始化技术，实现 2× 吞吐且保持性能。 | LLM 加速 |
| **105** | Adaptive Classifier‑Free Guidance (A‑CFG) | 在每一步基于低置信度 token 动态生成 conditional input，提升生成质量。 | 生成模型 |
| **111** | Efficient Speech Translation (Model Compression) | 采用合成数据、模型正则化与最小贝叶斯风险解码，提升低资源 ST。 | 低资源语音翻译 |
| **117** | Does Quantization Affect Long‑Context? | 系统评估 5 种量化在 >64K 上的效果，4‑bit 下降显著，依模型/任务差异大。 | 长上下文量化 |
| **124** | MangaVQA / MangaLMM | 提供漫画 OCR 与 VQA 基准，并公开对应微调模型。 | 漫画理解 |
| **138** | Gatsby Without the ‘E’ | 探索 LLM 在 **lipogram** 写作约束下的生成能力。 | 受约束文本生成 |
| **154** | Efficient & Stealthy Jailbreak via Adversarial Prompt Distillation | 将 LLM 的 jailbreak 能力蒸馏到 SLM，提升攻击效率与隐蔽性。 | 对抗安全 |
| **155** | Semantic‑Preserving Adversarial Attacks (AGBS) | 通过自适应二分搜索在保持语义的前提下生成高效攻击。 | 对抗安全 |

> 这些工作共同构建了 **评估基准、工具库与压缩/加速技术** 的生态，推动了 **可复现、可比较** 的研究环境。

---

### 2.5 Prompt、对齐、政策与安全  

| 编号 | 题目 | 方法亮点
