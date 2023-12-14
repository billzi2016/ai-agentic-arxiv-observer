# 2023-12-13 · cs.CL · Part 1/1

> 论文数：22 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑12‑13 cs.CL 每日研究动态报告  

## 一、热点方向概览  

| 方向 | 关键议题 | 代表性论文（编号） |
|------|----------|-------------------|
| **大语言模型（LLM）在特定任务中的零/少样本能力** | 零‑shot NLI、少样本 NER、少样本提示、跨语言纠错等 | 1、8、10、18 |
| **法律文本智能化** | 案件自动摘要、法律判决预测、法律知识问答 | 2、4、9、5（知识对话亦涉及法律） |
| **知识图谱与术语聚类** | 基于解释的对比学习、知识图与文本的比较 | 5、11 |
| **增量学习与模型高效微调** | 重新审视遗忘、参数高效的 Prompt/Distill 方法 | 6、12、17 |
| **安全、伦理与可解释性** | 文本水印、毒性检测、视觉‑语言模型的有害生成、医疗文本去标识化 | 7、17、21、19、22 |
| **多模态与复杂结构解析** | 目标说话人 ASR、表格复杂 QA、结构化推理 | 12、20、22 |
| **数据标注与质量提升** | 主观任务的模型驱动采样、解释驱动的自监督标注 | 13、16、14 |

> **核心共性**：几乎所有工作都围绕 **“如何让已有的大模型在特定场景下更高效、可解释、可控”** 展开。方法上呈现出 **Prompt‑tuning、对比学习、软硬负样本、知识增强** 等多样化手段；评估上强调 **零/少样本、跨语言、跨域、鲁棒性** 等指标。

下面按方向展开，先概括该方向的总体进展，再逐篇阐述每篇论文的贡献与创新点。

---

## 二、方向细分及代表性工作

### 1. 大语言模型的零/少样本任务适配  

#### 1.1 方向共性  
- **零/少样本 prompting** 成为突破标注瓶颈的关键手段。  
- 通过 **任务相关信息的嵌入**（如任务对象、摘要、描述）或 **解释/理由的生成** 来提升模型的“可召回性”。  
- 关注 **模型可信度**（是否能给出合理解释）与 **跨语言迁移**（如阿拉伯语纠错）等实际需求。

| 编号 | 论文标题 | 核心贡献 | 任务/场景 | 方法亮点 |
|------|----------|----------|----------|----------|
| **1** | *Native Language Identification with Large Language Models* | 首次在 NLI 任务上使用 GPT‑4，**零样本**取得 **91.7%** 正确率，创下基准；展示 LLM 能 **不受固定类别限制** 进行预测，并能输出依据（拼写、句法、直译模式） | 预测二语写作者的母语（语言学、法证） | 零‑shot 直接调用 GPT‑4，利用模型自带的语言知识；输出**自解释**文本 |
| **8** | *Robust Few‑Shot Named Entity Recognition with Boundary Discrimination and Correlation Purification* | 在 **少样本 NER** 中首次系统评估 **对抗性文本攻击** 的鲁棒性，提出 **BDCP** 两阶段框架提升抗扰动能力 | 少样本实体抽取（跨域） | 边界判别模块构造区分度高的边界特征；相关性净化最小化噪声信息；构建针对 Few‑NERD 与 Cross‑Dataset 的对抗样本 |
| **10** | *Helping Language Models Learn More: Multi‑dimensional Task Prompt for Few‑shot Tuning* | 设计 **MTPrompt**，在 **任务对象、摘要、描述** 三维信息上自动搜索最优提示，显著提升五个数据集的少样本表现 | 少样本文本任务 | 通过**可解释的结构化提示**捕获更多任务关联信息；自动化提示搜索 |
| **18** | *Beyond English: Evaluating LLMs for Arabic Grammatical Error Correction* | 首次系统评估指令微调 LLM 在 **阿拉伯语 GEC** 上的能力，提出 **synthetic‑data** 生成方案，实现 **73.29% / 73.26%** 的新 SOTA | 语法纠错（阿拉伯语） | 组合 **few‑shot prompting** 与 **合成数据**；对比指令微调 vs 完全微调模型的差距 |
| **16** | *Conceptualizing Suicidal Behavior: Utilizing Explanations of Predicted Outcomes to Analyze Longitudinal Social Media Data* | 将 **Layer Integrated Gradients** 用于 Reddit 文本的 **解释导向标注**，实现不依赖 LLM 推理的自助筛查 | 社交媒体自杀倾向检测 | 通过解释分数为每个 token 打标签，降低对大模型的推理依赖，提升可解释性 |

#### 1.2 亮点与差异  
- **解释生成**：1、16 直接让模型给出**理由**（拼写/语法/情感特征），提升可信度。  
- **鲁棒性**：8 对抗攻击的系统性评估是少数聚焦安全性的工作。  
- **跨语言**：18 表明 LLM 在高形态变化语言（阿拉伯语）仍受限，需要 **合成数据** 进行补齐。  
- **提示多维度**：10 展示了把 **任务结构化信息** 融入 Prompt 的可行性，尤其对小模型效果显著。  

---

### 2. 法律文本智能化  

#### 2.1 方向共性  
- 法律文书往往篇幅长、结构严谨，**自动摘要**、**判决预测**、**知识问答** 成为提升司法效率的关键。  
- 采用 **预训练 Transformer**（如 BERT 系列）以及 **专属微调数据**，在 **可解释性** 与 **多语言/多法系** 适配上展开探索。

| 编号 | 论文标题 | 核心贡献 | 任务/场景 | 方法亮点 |
|------|----------|----------|----------|----------|
| **2** | *A Deep Learning‑Based System for Automatic Case Summarization* | 构建 **法律案例自动摘要系统**，兼容 **监督/无监督** 双模式，可对每段落生成子摘要并给出整体概括 | 长篇法律案件文档摘要 | 前端交互式界面 + 章节级别摘要；演示系统（demo）验证工作流 |
| **4** | *Finetuning an LLM on Contextual Knowledge of Classics for Q&A* | 将 **355M 参数 LLM** 在 **古典学** 领域微调，形成 **统一人格** 与 **专业知识**，展示小模型在专业问答上的潜力 | 古典学问答（教育/研究） | 精细化数据清洗（garbage‑in‑garbage‑out），评估模型在高温度下的**幻觉**问题 |
| **9** | *SLJP: Semantic Extraction based Legal Judgment Prediction* | 通过 **多层语义抽取**（块级、文档级）对印度法律事实描述进行深度建模，利用 **注意力机制** 进行判决预测 | 印度法律判决预测 | 基于 **预训练 Transformer**，采用 **divide‑and‑conquer** 策略；在 ILDC、ILSI 数据集上表现优于基线 |
| **5** | *Graph vs. Sequence: An Empirical Study on Knowledge Forms for Knowledge‑Grounded Dialogue* | 虽聚焦对话生成，但对 **知识图谱 vs. 文本** 两种知识形式的比较，对法律对话系统的知识来源选择提供依据 | 知识驱动对话（含法律） | 大规模实验回答“知识形式选择”“模型与知识的交互”“少样本表现”三大问题；提供统计显著性的结论 |

#### 2.2 亮点与差异  
- **摘要系统**（2）提供 **章节级** 细粒度摘要，符合专业法律审阅需求。  
- **小模型高效微调**（4）展示在 **专业领域**（古典学）可达到较好效果，提醒大模型 **并非唯一** 方案。  
- **语义抽取**（9）强调对 **事实描述的深层语义** 抽取，而非仅靠词向量或浅层特征。  
- **知识形式实验**（5）为法律对话系统在 **知识来源**（知识图 vs 文本）提供实证指导，适用于法律检索/问答系统的设计。

---

### 3. 知识图谱与术语聚类  

| 编号 | 论文标题 | 核心贡献 | 任务/场景 | 方法亮点 |
|------|----------|----------|----------|----------|
| **5** | *Graph vs. Sequence: An Empirical Study on Knowledge‑Grounded Dialogue* | 对比 **手工标注知识图** 与 **网页文本** 在对话生成中的作用，为知识选择提供实证依据 | 知识驱动对话 | 通过多种评价视角（质量、灵活性、few‑shot）系统实验 |
| **11** | *CoRTEx: Contrastive Learning for Representing Terms via Explanations* | 首次利用 **LLM‑生成解释** 与 **对比学习** 同时训练术语与解释的嵌入，显著提升 **生物医学术语聚类** 的准确性 | 大规模生物医学本体构建 | 用 **ChatGPT** 生成解释；引入 **硬负样本** 与 **ChatGPT‑辅助 BIRCH** 聚类，实现 35M 条术语的 O(N) 聚类 |

#### 亮点  
- **解释驱动的对比学习**（11）突破仅靠同义词对齐的局限，使模型能够抓住 **概念语义**，对 **跨本体** 的通用性更好。  
- **知识形式实验**（5）提供了在 **对话系统** 中选取 **结构化图谱** 还是 **非结构化文本** 的决策依据，对后续知识图谱在对话、检索中的集成具有指导意义。

---

### 4. 增量学习与高效微调  

| 编号 | 论文标题 | 核心贡献 | 任务/场景 | 方法亮点 |
|------|----------|----------|----------|----------|
| **6** | *Learn or Recall? Revisiting Incremental Learning with Pre‑trained Language Models* | 在四类文本分类任务上系统评估 20+ IL 方法，揭示 PLM 本身具备 **强抗遗忘能力**；提出极简 **SEQ\*** 方法，参数与训练成本大幅下降 | 类别增量 / 任务增量学习 | 只需极少额外参数；对比 **Catastrophic Forgetting** 的传统假设 |
| **12** | *Extending Whisper with prompt tuning to target‑speaker ASR* | 将 **Prompt‑tuning**（约 1% 参数）用于 **Whisper**，实现 **目标说话人 ASR**，性能媲美全模型微调 | 多说话人重叠语音识别 | 保留 Whisper 原有特性（时间戳、逆文本归一化） |
| **17** | *Efficient Toxic Content Detection by Bootstrapping and Distilling Large Language Models* | 提出 **BD‑LLM**：使用 **Decision‑Tree‑of‑Thought (DToT)** 提示引导 LLM 产生高质量理性解释，再**蒸馏**至小模型，实现 **60×** 参数压缩且跨数据集迁移更好 | 有毒内容检测 | DToT 动态选择细粒度上下文；利用理性解释进行蒸馏，大幅提升小模型性能 |
| **22** | *Assessing GPT‑4V on Structured Reasoning Tasks* | 对 **GPT‑4V** 进行 **结构化推理**（数学、可视化数据、代码）评估，提出 **视觉 Chain‑of‑Thought** 提升多模态推理 | 多模态结构化推理 | 通过视觉 CoT 增强模型对图像+文本的连贯推理能力 |

#### 亮点  
- **SEQ\***（6）挑战了增量学习中 **忘记是主要瓶颈** 的传统认知，提示未来可以更多利用 PLM 本身的记忆特性。  
- **Prompt‑tuning**（12）展示了 **参数高效微调** 在 **大模型**（Whisper）上的可行性，适用于资源受限场景。  
- **蒸馏+解释**（17）把 **大模型的理性过程** 转移到轻量模型，兼顾 **效率** 与 **可解释性**。  
- **视觉 CoT**（22）是对 **Chain‑of‑Thought** 在多模态场景的首次系统化扩展，为后续 **多模态推理** 提供了新思路。

---

### 5. 安全、伦理与可解释性  

| 编号 | 论文标题 | 核心贡献 | 任务/场景 | 方法亮点 |
|------|----------|----------|----------|----------|
| **7** | *A Survey of Text Watermarking in the Era of Large Language Models* | 首次系统综述 **文本水印** 在 LLM 时代的技术、评估、应用与挑战 | 版权保护、模型滥用防护 | 分类四大块：技术概览、测评、场景、挑战 |
| **17** | *Efficient Toxic Content Detection by Bootstrapping and Distilling Large Language Models* | （同上）通过 DToT 生成**理性解释**，提升检测准确性并用于蒸馏 | 有害内容检测 | 解释驱动的 **bootstrapping** 与 **distillation** |
| **21** | *ToViLaG: Your Visual‑Language Generative Model is Also An Evildoer* | 构建 **ToViLaG** 数据集（32K 对抗式文本‑图像）、提出 **WInToRe** 度量，评估 VLGMs 的毒性并提供 **瓶颈模型 detox** 方法 | VLGMs 内容安全 | 新的毒性评估指标兼顾输入/输出；瓶颈式去毒方法保持生成质量 |
| **19** | *Beyond Accuracy: Automated De‑Identification of Large Real‑World Clinical Text Datasets* | 在 **超过 10⁹ 条真实临床笔记** 上实现全自动去标识，兼顾 7 种欧陆语言，误差率显著低于公共云服务和 ChatGPT | 医疗文本隐私保护 | **混合上下文模型** 超越单纯 NER，提供**数据混淆**（surrogate）保持临床一致性 |
| **22** | *Assessing GPT‑4V on Structured Reasoning Tasks* | （同上）多模态结构化推理的错误分析帮助定位 **可解释性** 与 **连贯性** 的薄弱环节 | 多模态推理 | 通过 Visual CoT 进行错误定位 |

#### 亮点  
- **文本水印**（7）指出 LLM 不仅是 **被保护
