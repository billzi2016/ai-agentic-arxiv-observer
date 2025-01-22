# 2025-01-21 · cs.CL · Part 1/1

> 论文数：36 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑01‑21 **cs.CL（计算语言学）日度研究动态报告**  

**文献规模**：36 篇论文（全部标题+摘要已提供）  
**撰写原则**  
- 坚持只依据摘要中的信息，绝不添加未出现的推断。  
- 所有模型、数据集、方法名称均保留原英文（不译）。  
- 结构化呈现：**热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势**，并对每篇论文给出核心贡献、技术要点、实验场景或应用方向的完整阐释。  
- 兼顾专业深度与科普可读性，使非专业读者也能把握主要创新点。  

---

## Ⅰ. 热点方向概览  

| 热点方向 | 涉及论文（编号） | 关键研究问题 |
|----------|-------------------|--------------|
| **个性化新闻标题生成** | 1、8 | 如何在满足用户兴趣的同时保持新闻事实的真实性？ |
| **LLM 推理适应性与认知偏差** | 2、30、31 | 大模型在面对“心理定势”或缺乏外部监督时的推理表现及自我纠错机制。 |
| **社交媒体组织化虚假信息检测** | 3、14、25 | 通过 LLM、混合注意力或隐私保护技术，识别有组织的政治/性侵害宣传。 |
| **跨语言/多语言信息抽取与翻译** | 4、12、27、28 | 资源匮乏语言（葡萄牙语、韩文、阿拉伯语）上的 OpenIE、成语/谚语翻译、概念表征等。 |
| **对抗攻击与鲁棒性评估** | 5、21、29 | 文本对抗攻击（Cross‑Entropy Attacks、DexChar）以及对 LLM 记忆（情节记忆）能力的评估。 |
| **LLM 训练/推理资源提升技术** | 6、19、20、33、36 | 通过聚合微调、影响力平衡选数据、规格化推理、偏好课程、轻量检索模型等提升模型效能。 |
| **医学/临床场景的 LLM 应用** | 7、17、18、34 | 从证据检索、慢速思考、病历自动化到医学面试评分的全链路探索。 |
| **生成式 AI 内容检测** | 9、10 | 基于逆困惑度（inverse perplexity）权重的模型集成，用于辨别机器生成文本。 |
| **数据标注、自动标注、合成数据** | 22、23、24、28、32 | 合成 SFT 数据、动态标签方案、争论式监督、概念学习、可疑选项生成。 |
| **大模型安全/伦理** | 25、31 | 联邦学习+差分隐私的性侵害预警；利用辩论提升弱监督的安全对齐。 |
| **评测基准、工具平台** | 11、13、16、35 | 韩文汉字历史文档平台、嵌入式异常检测基准、参考自由评价综述、GraphRAG 调研。 |
| **其它创新** | 15、36 | 基于图结构的任务式对话数据自动生成、数学前提检索的轻量模型。 |

> **整体趋势**：2025 年的 CL 研究呈现**“LLM+专用技术”深度融合**的格局——在新任务（个性化新闻、医学协助、组织化宣传）上，研究者更倾向于 **不对模型本身大幅度改动**（如不做完整微调），而是通过 **提示工程、检索增强、对比学习、合成数据** 等外围手段实现功能扩展。与此同时，**安全、可解释性、跨语言资源**的需求显著提升，促使出现大量针对特定语言或伦理场景的工具和基准。

---

## Ⅱ. 代表性工作细分

### 1️⃣ 个性化新闻标题生成  
- **Paper 1 – Fact‑Preserved Personalized News Headline Generation (FPG)**  
  - **核心贡献**：在用户兴趣嵌入的基础上，引入**相似度驱动的关键事实注意力**，并通过**对比学习**提升标题事实一致性。  
  - **技术要点**：候选新闻与历史点击新闻的相似度决定对事实的关注强度；相似度还用于学习**fact‑aware global user embedding**。  
  - **实验**：在真实 benchmark **PENS** 上表现优于既有模型，尤其在**个性化‑事实一致性权衡**上领先。  

- **Paper 8 – Panoramic Interests: Stylistic‑Content Aware Personalized Headline Generation (SCAPE)**  
  - **核心贡献**：首次将**用户的“全景兴趣”（风格+内容）**纳入生成过程。  
  - **技术要点**：利用 **LLM‑collaboration** 抽取标题的内容与风格特征；通过 **层次对比学习融合网络** 融合长短期兴趣，实现对风格‑内容的双向调节。  
  - **实验**：同样在 **PENS** 数据集上取得显著提升，证明风格信息对个性化的重要性。  

- **共性与差异**  
  - **共性**：均采用 **强大的 LLM 作为生成核心**，结合用户兴趣建模；均在 **PENS** 实验验证。  
  - **差异**：FPG 注重 **事实一致性**，通过相似度‑注意力机制；SCAPE 强调 **风格‑内容全景**，使用 **层次对比学习** 融合多尺度兴趣。  

### 2️⃣ LLM 推理适应性与自我纠错  
- **Paper 2 – Is your LLM trapped in a Mental Set?**  
  - **核心贡献**：把认知心理学中的 **Mental Set** 概念引入 LLM 评估，揭示模型在熟悉策略上的僵化。  
  - **实验**：比较 **Llama‑3.1‑8B‑Instruct / Llama‑3.1‑70B‑Instruct / GPT‑4o** 在 **MMLU、MATH、GSM8K** 等复杂推理任务中的表现，关注 **适应陌生情境** 的能力。  

- **Paper 30 – Zero‑Shot Verification‑guided Chain of Thoughts**  
  - **核心贡献**：提出 **COT STEP** 零样本提示，实现 **自我验证**（self‑verification）而不依赖微调的验证器。  
  - **技术要点**：零样本 COT 分解+两类零样本验证器，用验证得分指引推理路径，适用于数学与常识任务。  

- **Paper 31 – Debate Helps Weak‑to‑Strong Generalization**  
  - **核心贡献**：使用 **辩论（debate）** 机制让弱模型从强模型中提取可靠信息，进而提升 **弱‑监督对齐**。  
  - **实验**：在 **OpenAI weak‑to‑strong NLP 基准** 上展示辩论‑增强的弱模型与强模型之间的相互提升。  

- **共性**：三篇均关注 **LLM 在非标准、未知或受限监督条件下的推理鲁棒性**，尝试 **自我纠错或外部弱监督** 的新范式。  

### 3️⃣ 社交媒体组织化虚假信息检测  
- **Paper 3 – Network‑informed Prompt Engineering against Organized Astroturf Campaigns**  
  - **核心贡献**：提出 **Balanced Retrieval‑Augmented Generation (Balanced RAG)**，仅使用 LLM、提示工程实现 **极度类别不平衡**（少量正样）情况下的组织化宣传检测。  
  - **优势**：不需模型微调，利用 **用户交互图信息 + 文本信息** 直接输入 LLM；在 X（Twitter）数据上 **Precision/Recall/F1 提升 2‑3 倍**。  

- **Paper 14 – A Hybrid Attention Framework for Fake News Detection with Large Language Models**  
  - **核心贡献**：通过 **混合注意力机制** 融合 **文本统计特征 + 深层语义特征**，并结合 LLM 的上下文理解提升假新闻检测。  
  - **实验**：在 **WELFake** 数据集上 **F1 提升 1.5%**，并提供 **attention heatmap + SHAP** 解释。  

- **Paper 25 – Enhancing Privacy in the Early Detection of Sexual Predators Through Federated Learning and Differential Privacy**  
  - **核心贡献**：在 **在线诱骗（grooming）** 早期检测中引入 **联邦学习 + 差分隐私**，在保护未成年用户隐私的同时保持检测效能。  
  - **实验**：真实数据集显示 **仅轻微效能下降** 即可实现 **隐私‑效用平衡**。  

- **共性与差异**  
  - **共性**：均针对 **社交平台的恶意信息**（政治、假新闻、性侵害）提出 **LLM‑或混合‑技术** 解决方案，且 **注重可解释性或隐私**。  
  - **差异**：3 侧重 **提示工程 + 分类不平衡**，14 强调 **特征混合注意力**，25 关注 **分布式隐私保护**（不直接使用 LLM 进行检测）。  

### 4️⃣ 跨语言信息抽取与翻译  
- **Paper 4 – Challenges in Expanding Portuguese Resources: A View from Open Information Extraction**  
  - **核心贡献**：构建 **高质量葡萄牙语 OpenIE 手工标注语料**，并提供 **结构/上下文标注规则**，填补葡萄牙语 OpenIE 资源空白。  
  - **实验**：在该语料上评估现有 **state‑of‑the‑art OpenIE 系统**，验证其表现差距并提供改进基准。  

- **Paper 12 – Proverbs Run in Pairs: Evaluating Proverb Translation Capability of Large Language Model**  
  - **核心贡献**：搭建 **成语/谚语双语翻译数据集**（四语言对），发现 **LLM 在跨文化隐喻翻译上优于传统 NMT**，但现有自动评价指标（BLEU、CHRF++、COMET）不足以捕捉文化适配度。  

- **Paper 27 – Comparative Approaches to Sentiment Analysis Using Datasets in Major European and Arabic Languages**  
  - **核心贡献**：系统对 **BERT / mBERT / XLM‑R** 在多语言情感分析上的表现进行对比，证实 **XLM‑R** 在形态丰富语言（阿拉伯语等）上具备 **>88%** 的准确率。  

- **共性**：三篇均聚焦 **资源匮乏语言或跨文化任务**，强调 **数据集建设** 与 **模型适配** 的重要性。  

### 5️⃣ 对抗攻击与鲁棒性评估  
- **Paper 5 – Cross‑Entropy Attacks to Language Models via Rare Event Simulation**  
  - **核心贡献**：提出 **Cross‑Entropy Attacks (CEA)**，在 **软标签** 与 **硬标签** 两种设置下使用 **交叉熵优化** 直接搜索最优词替换。  
  - **实验**：在 **文档分类** 与 **机器翻译** 任务上，CEA 在 **攻击成功率、不可察觉性、句子质量** 三方面均优于已有方法。  

- **Paper 21 – Extend Adversarial Policy Against Neural Machine Translation via Unknown Token**  
  - **核心贡献**：在 **RL‑基 adversarial generation** 中加入 **DexChar** 字符扰动策略，以克服固定分词导致的攻击盲点。  
  - **技术要点**：改进 **自监督匹配** 以满足语义约束，提升对字符级攻击的有效性。  

- **Paper 29 – Episodic Memories Generation and Evaluation Benchmark for Large Language Models**  
  - **核心贡献**：构建 **episodic memory benchmark**，评估 LLM 在 **时空记忆**、**多事件关联** 等方面的能力；提供 **开源代码与数据**。  
  - **实验**：即使是 **GPT‑4 / Claude / Llama‑3.1 / o1‑mini** 在复杂记忆任务上仍表现不佳，指出 LLM **缺乏连续情节记忆**。  

- **共性与差异**  
  - **共性**：关注 **模型对抗/记忆鲁棒性**；均通过 **新型优化或评测基准** 揭示模型弱点。  
  - **差异**：5 和 21 侧重 **攻击方法**（优化目标、字符扰动），而 29 为 **评测基准**，提供对记忆缺陷的系统性量化。  

### 6️⃣ LLM 训练/推理资源提升技术  
- **Paper 6 – From Drafts to Answers: Unlocking LLM Potential via Aggregation Fine‑Tuning (AFT)**  
  - **核心贡献**：提出 **Aggregation Fine‑Tuning**：模型在训练时学会 **将多份草稿（proposals）聚合成精炼答案**；推理时采用 **迭代生成‑聚合** 框架。  
  - **实验**：仅用 **64k** 数据微调 **Llama‑3.1‑8B‑Base**，在 **AlpacaEval 2** 上 **LC 胜率 41.3%**，超过 **Llama‑3.1‑405B‑Instruct** 与 **GPT‑4**。  

- **Paper 19 – Improving Influence‑based Instruction Tuning Data Selection for Balanced Learning of Diverse Capabilities**  
  - **核心贡献**：提出 **BIDS**（Balanced and Influential Data Selection）——先对 **影响力分数进行归一化**，再 **迭代挑选对最欠缺任务影响最大的样本**。  
  - **实验**：在 **Llama‑3 / Mistral‑v0.3** 上，仅使用 **15%** 数据即可超越全量训练，显著提升 **任务均衡性**。  

- **Paper 20 – AdaServe: Accelerating Multi‑SLO LLM Serving with SLO‑Customized Speculative Decoding**  
  - **核心贡献**：面向 **多业务 SLO**（时延、吞吐）提出 **speculative decoding** 的 **SLO‑定制树结构**，实现 **4.3×** SLO 违规降低、 **1.9×** goodput 增长。  

- **Paper 33 – Preference Curriculum: LLMs Should Always Be Pretrained on Their Preferred Data**  
  - **核心贡献**：引入 **Perplexity Difference (PD)** 衡量 “弱模型 vs 强模型” 对同一样本的难度差异，以此构建 **偏好课程（Preference Curriculum）**；并使用 **偏好函数** 预测最佳数据顺序。  
  - **实验**：在 **1.3B / 3B** 模型上，以 **1 T** token 训练，MMLU/CMMLU 上 **+8.1%** 平均准确率。  

- **Paper 36 – Learning an Effective Premise Retrieval Model for Efficient Mathematical Formalization**  
  - **核心贡献**：基于 **Mathlib** 构建轻
