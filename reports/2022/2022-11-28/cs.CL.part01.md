# 2022-11-28 · cs.CL · Part 1/1

> 论文数：32 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑11‑28 cs.CL（计算语言学）当日研究动态报告  

**概览**  
本日共收录 32 篇论文，涵盖 **提示工程 / 大规模预训练模型微调、生成式扩散模型、少样本/度量学习、跨语言/多语言迁移、情感与观点抽取、多模态实体‑关系抽取、安全与鲁棒性、对话式检索与医学/商业应用、模型可解释/参数高效微调、以及语言生成控制等** 多个热点方向。下面按研究主题进行归类、共性概述，并逐篇给出核心贡献、技术要点、实验场景及可能的行业影响，力求让非专业读者也能抓住每项工作的创新点。

---

## Ⅰ. 提示工程与大模型微调（Prompt‑based Learning & PLM Fine‑tuning）

**共性**  
- 通过 **Prompt**（提示）将下游任务映射到预训练语言模型（PLM）已有的能力上，减少任务专属标注。  
- 两大策略：① **Prompt‑tuning**（在 PLM 上直接学习软提示或离散模板）② **Prompt‑based generation**（利用 PLM 生成中间文本，再送入分类器）。  
- 关注 **跨域/跨语言迁移** 与 **模型稳定性**，探讨提示设计对性能波动的解释力度。

### 1. *Arguments to Key Points Mapping with Prompt‑based Learning*  
- **任务**：把“关键点”(short textual summaries) 与大量**论证/观点**配对。  
- **方法**：  
  1. **Approach 1**：在 PLM（如 BERT）上直接加入手工设计的 Prompt，微调模型进行二分类映射。  
  2. **Approach 2**：让 PLM 先生成 **中间文本**（依据 Prompt），再与原始论证‑关键点对一起送入下游分类器。  
- **实验**：在 **跨域** 与 **同域** 数据上评估，发现 Approach 1 明显优于 Approach 2，后者受 PLM 否定生成（negation）错误影响。  
- **意义**：验证了 **直接 Prompt 微调** 在信息抽取类任务中的有效性，同时提醒生成式 Prompt 可能带来的噪声。

### 2. *BJTU‑WeChat's Systems for the WMT22 Chat Translation Task*  
- **任务**：英‑德对话机器翻译（Chat Translation）。  
- **创新点**：在 **Transformer** 基础上加入 **Speaker‑aware 数据生成**、**Prompt‑based 上下文建模**、**目标去噪微调**、以及 **Boosted self‑COMET ensemble**。  
- **效果**：系统在 **COMET** 评价上取得 0.810（EN→DE） 与 0.946（DE→EN）的最高分，显示 Prompt‑based 上下文建模在对话翻译中的潜在价值。

### 3. *On the Effectiveness of Parameter‑Efficient Fine‑Tuning*  
- **任务**：系统化分析 **参数高效微调**（PEFT）方法的理论与实证表现。  
- **贡献**：提出 **第二阶近似方法（SAM）**，从稀疏正则化视角解释为何只微调少量参数仍可保持或提升性能，并在多个基准上超越现有 PEFT 基线。  
- **价值**：为 **Prompt‑tuning**、 **Adapter**、 **LoRA** 等方法提供统一的理论解释，帮助研究者更有依据地挑选可微调子集。

### 4. *Large Pre‑Trained Models with Extra‑Large Vocabularies*  
- **模型**：**AlephBERT‑Gimmel**（希伯来语 PLM，词表 128K）。  
- **观察**：更大词表显著降低 **词切分（splits）**，在形态分割、词性标注、NER、情感分析等任务上全面刷新 SOTA。  
- **启示**：除了层数与训练数据，**词表规模**也是提升低资源语言 PLM 表现的关键维度，提示在多语言 Prompt 设计时考虑词表匹配度。

**趋势解读**  
- **Prompt‑based 方法** 已从“实验性”走向 **系统层面**（如对话翻译、跨语言迁移），并与 **自监督噪声去除**（如 Diffusion）相结合。  
- **参数稀疏微调** 的理论成熟度提升，为大模型在资源受限环境（边缘设备、跨语言）提供了可行的部署路径。

---

## Ⅱ. 生成式扩散模型在文本生成中的新进展

### 5. *DiffusionBERT: Improving Generative Masked Language Models with Diffusion Models*  
- **核心**：将 **离散扩散模型** 与 **BERT** 结合，训练模型学习 **逆扩散过程**（从噪声恢复原始序列）。  
- **技术亮点**：  
  - **噪声调度**依据每个 token 信息量动态控制噪声强度。  
  - **时间步嵌入**多方式注入 BERT，以提升模型对时序的感知。  
- **实验**：在 **无条件文本生成** 上显著降低 perplexity 与提升 BLEU，超越 D3PM、Diffusion‑LM 等基线。

### 6. *Continuous Diffusion for Categorical Data*（CDCD）  
- **目标**：保持 **扩散模型的连续性**（时间、输入空间）同时处理 **离散/类别数据**（如语言）。  
- **方法**：提出 **CDCD 框架**，在连续时间域对离散 token 进行扩散/去噪，兼容多种语言建模任务。  
- **结果**：在若干语言模型基准上验证了该框架的有效性，表明 **连续扩散** 可在离散领域带来与图像/音频相似的训练优势。

**趋势解读**  
- **扩散模型** 已从视觉跨界到 **自然语言生成**，随着 **噪声调度** 与 **时间编码** 的细化，未来可能成为 **大规模文本生成** 的新主流范式，尤其在 **低资源、控制式生成** 场景中具备优势。

---

## Ⅲ. 少样本学习与度量学习（Few‑Shot & Distance Metric Learning）

### 7. *Distance Metric Learning Loss Functions in Few‑Shot Scenarios of Supervised Language Models Fine‑Tuning*  
- **实验**：在 **SentEval Transfer Tasks** 上对 **RoBERTa‑large** 进行 **few‑shot**（极少标注）微调，分别引入 **SoftTriple**、**ProxyAnchor** 等 DML 损失。  
- **发现**：使用 **SoftTriple** 可提升 2.89%‑13.48% 的准确率；对模型解释性进行 **可解释性技术** 的分析，显示 DML 有助于特征空间更易区分。

### 8. *Revisiting Distance Metric Learning for Few‑Shot Natural Language Classification*  
- **对比**：同样在 **RoBERTa** 上实验，聚焦 **代理（proxy）式 DML**（如 **ProxyAnchor**）与传统 **Categorical Cross‑Entropy (CCE)** 的组合。  
- **结果**： **CCE + ProxyAnchor** 在平均提升 3.27%（最高 10.38%）的同时，保持模型稳定性。  

### 9. *Mutual Exclusivity Training and Primitive Augmentation to Induce Compositionality*  
- **问题**：seq2seq 在 **系统性概括（systematic generalization）** 上表现差。  
- **方案**：  
  1. **Mutual Exclusivity Training**：利用 **unlikelihood loss** 防止模型对已见映射产生新输出。  
  2. **prim2primX 数据增强**：语义层面多样化 **原语（primitive）** 参数，提升组合学习能力。  
- **实验**：在 **SCAN** 与 **COGS** 两大基准上显著提升 LSTM 与 Transformer 的泛化能力，验证 DML 思路在 **结构化生成** 场景的潜力。

**趋势解读**  
- **度量学习** 与 **负采样/不可能损失** 正在成为 **少样本分类** 与 **结构化生成** 的重要补充手段，尤其在 **跨任务迁移** 与 **组合推理** 需求日益增强的背景下。

---

## Ⅳ. 多语言/跨语言迁移与资源构建

### 10. *Summer: WeChat Neural Machine Translation Systems for the WMT22 Biomedical Translation Task*  
- **任务**：中‑英 **生物医学** 翻译（专用术语稀缺）。  
- **技术**：多种 **Transformer 变体**、数据过滤、合成（回译、前译、知识蒸馏）+ **模型融合**。  
- **成绩**：在 **BLEU** 上位列第一，展示了 **领域适配** 与 **多模型集成** 在专业翻译中的实用价值。

### 11. *Frustratingly Easy Label Projection for Cross‑lingual Transfer*  
- **背景**：跨语言任务（NER、QA、事件抽取）需要 **标签投射**。  
- **方法**：提出 **EasyProject** —— 在原句中 **标记‑再‑翻译**（mark‑then‑translate）策略的优化实现，省去传统 **词对齐** 步骤。  
- **实验**：覆盖 **57** 种语言、3 大任务，表现优于基于对齐的复杂方法，主要因为 **span 边界** 保持更精准。

### 12. *Beyond Counting Datasets: A Survey of Multilingual Dataset Construction and Necessary Resources*  
- **贡献**：对 **156** 公开 NLP 数据集进行手工标注，评估 **质量、来源、构建方式**，从宏观上量化 **语言资源不平衡**。  
- **洞见**：仅靠 “数据集数量” 低估了低资源语言的真实缺口；提出 **crowdsourcing** 与 **语言‑熟练度** 评估的改进方案，为后续 **多语言模型** 创设更可靠的基准。

### 13. *Controlled Language Generation for Language Learning Items*  
- **目标**：生成符合 **语言学习** 要求的句子（不同难度、特定语法结构）。  
- **手段**：在 **深度预训练模型** 上加入 **控制标签**（难度、句法模板），通过 **人类评估** 验证语法正确率 ≥ 3.4/4，长度与复杂度均显著提升。  

### 14. *Is it Required? Ranking the Skills Required for a Job‑Title*  
- **任务**：依据 **职位名称** 排序所需技能。  
- **模型**：使用 **LaBSE**（语言‑无关 BERT 句子编码器）在 **弱监督** 环境下学习技能重要性，辅以 **IDF** 加权提升专业技能辨识。  
- **跨语言**：模型在非英语数据上同样表现良好，展示了 **跨语言句向量** 在招聘/职业推荐场景的可扩展性。

**趋势解读**  
- **跨语言迁移** 正在从 **句子级别** 向 **结构化标签投射**、**专业领域翻译** 与 **语言教学** 拓展。  
- **数据质量** 与 **标注一致性** 成为关键瓶颈，社区正通过 **标注规范化** 与 **高质量数据构建指南**（如本报告中的 HERDPhobia、EasyProject）进行补救。

---

## V. 情感、观点与抽取任务的创新方法

### 15. *STAGE: Span Tagging and Greedy Inference Scheme for Aspect Sentiment Triplet Extraction*  
- **任务**：从句子中抽取 **(aspect, opinion, sentiment)** 三元组（AST​​E）。  
- **创新**：  
  - **Span‑level** 标注，而非 **word‑level**，支持 **多词表述** 与 **多角色同词**（同一词可是 aspect 也是 opinion）。  
  - **两阶段**：① **Span 标记**（覆盖所有 candidate spans），② **贪心解码** 选取最长匹配的 aspect/opinion。  
- **结果**：在四大公开数据集上显著领先 SOTA，且框架可迁移至 **pair/triplet** 抽取的其他任务。

### 16. *Sentiment analysis and opinion mining on E‑commerce site*  
- **概要**：提供了 **句子层** 与 **评论层** 两级情感分类的完整流程，阐述了 **特征抽取、模型训练** 与 **结果评估** 的细节，虽缺少创新但为实际电商业务提供了可落地的技术路线图。

### 17. *HERDPhobia: A Dataset for Hate Speech against Fulani in Nigeria*  
- **数据**：首个聚焦尼日利亚 **Fulani**（富兰）族的 **多语言（英语、尼日利亚皮钦语、豪萨语）** 仇恨言论数据集。  
- **基准**：使用 **XML‑T**（跨语言预训练模型）实现 **99.83%** 加权 F1，显示跨语言 Hate‑Speech 检测的可行性。  
- **意义**：为 **低资源语言** 的 **社会安全监控** 提供了宝贵资源。

### 18. *Attack on Unfair ToS Clause Detection*  
- **议题**：检测 **服务条款 (ToS)** 中不公平条款的 NLP 系统的 **鲁棒性**。  
- **发现**：通过 **Universal Adversarial Triggers**（少量通用词组）即可显著削弱检测性能，且对人类阅读者仍保持自然度。  
- **启示**：法律文本自动审查系统在实际部署前必须进行 **对抗性安全评估**。

### 19. *On the Security Vulnerabilities of Text‑to‑SQL Models*  
- **攻击目标**：商业化 **Text‑to‑SQL** 接口。  
- **结果**：在六个商业系统中证明可通过 **后门注入** 生成恶意 SQL，实现 **数据泄露/服务拒绝**。开源模型亦易受 100% 成功率的 **后门攻击**。  
- **意义**：首次揭示 **自然语言接口** 可能成为 **软件安全攻击向量**，呼吁安全审计与防御机制的研发。

### 20. *E2E Segmentation in
