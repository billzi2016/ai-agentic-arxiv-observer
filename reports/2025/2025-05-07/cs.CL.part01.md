# 2025-05-07 · cs.CL · Part 1/1

> 论文数：28 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑05‑07 cs.CL 研究动态报告**  
（共 28 篇论文，围绕大语言模型（LLMs）在方法创新、系统安全、行业落地与评测基准等多条主线展开）

---

## 1. 热点方向概览  

| 方向 | 关键议题 | 代表性论文（编号） |
|------|----------|-------------------|
| **个性化与工具调用** | 让 LLM 在使用外部工具时遵守用户偏好与个人档案 | 1、7 |
| **LLM 与医疗/健康的深度结合** | 生成式医学文档、药物不良反应汇总、开放医学模型 | 2、8、9、17 |
| **安全、可信与可控** | 内容安全漏洞、幻觉（hallucination）检测、政治/广告偏见、伦理人设审计 | 4、5、10、18、21、25、26、27 |
| **检索增强生成（RAG）与自适应检索** | 在需要时才检索、减少算力、提升事实准确性 | 7、16、19、20 |
| **代码生成与长上下文** | 大规模代码库（数百万行）中的函数生成 | 11 |
| **模型训练与部署的系统效率** | Mixture‑of‑Experts（MoE）在 Ascend NPU 上的训练、机器消除（unlearning）、低成本搜索激励 | 12、14、16 |
| **低资源语言与跨语言公平** | 数据匮乏下的生成式模型、语言平等 | 15 |
| **行业/领域专属 LLM** | 法律问答、建筑法规、国有企业业务、广告投放 | 3、19、23、18 |
| **新型评测基准与数据集** | 长上下文代码、图像生成安全、药物不良事件汇总、诗歌情感、楔形文字识别等 | 5、8、11、13、22、24 |
| **合成数据与模拟** | 用 LLM/扩散模型生成跌倒传感数据、合成法律/广告问答 | 3、17、28 |

> **总体趋势**：2025 年的研究正从“LLM 能做什么”向“LLM 怎样更安全、更加符合个人/行业需求、以及如何在算力、数据受限的环境下高效训练”迁移。安全与公平的评测基准大量涌现；同时，针对特定垂直行业（医疗、法律、建筑、国有企业）的完整全链路方案（数据、模型、评估）正在快速形成。

---

## 2. 代表性工作详解  

### 2.1 个性化工具调用与自适应检索  
| 编号 | 核心贡献 | 方法亮点 | 场景/实验 |
|------|----------|----------|-----------|
| **1** “Advancing and Benchmarking Personalized Tool Invocation for LLMs” | 首次正式提出 *Personalized Tool Invocation*（个性化工具调用）概念，拆解为 **Tool Preference** 与 **Profile‑dependent Query** 两大任务。 | - **PTool**：一种自动生成个性化工具调用数据的合成框架。<br>- **PTBench**：首个公开基准，评测模型在偏好选择和缺失参数推断上的表现。<br>- 在多个开源模型上进行微调，展示出显著提升。 | 通过用户偏好实验（在功能相似的搜索/翻译工具间做选择）以及缺失参数推断实验（根据用户画像填补缺失的日期、地点等），验证框架有效。 |
| **7** “LLM‑Independent Adaptive RAG: Let the Question Speak for Itself” | 提出 **LLM‑independent** 的轻量自适应检索方法，摆脱对大模型不确定性估计的依赖。 | - 采集 **27 种外部特征**（如查询长度、关键词覆盖率等），归为 7 大类，进行特征组合搜索。<br>- 完全基于特征阈值决定是否检索，避免额外推理开销。 | 在 6 大公开 QA 数据集上对比传统基于 LLM 不确定性的自适应检索，保持同等准确率的同时 **提升 30%–50%** 推理效率。 |

> **共性**：两篇工作均关注 **“何时调用外部资源”** 的决策问题，只是方向不同——1 侧重 **工具调用的个性化**，7 侧重 **检索的算力自适应**。共同点在于都通过 **特征化/合成数据** 来降低对 LLM 本身的强依赖，体现了“让 LLM 更像可配置的功能插件”的趋势。

### 2.2 医疗/健康生成与药物安全  
| 编号 | 核心贡献 | 方法亮点 | 场景/实验 |
|------|----------|----------|-----------|
| **2** “Natural Language Generation in Healthcare: A Review” | 系统性综述 **113 篇** NLG 医疗文献，按 **数据模态、模型结构、临床应用、评估方式** 四维度归类。 | - 首次使用 PRISMA 流程确保文献检索的完整性与可重复性。<br>- 评估现有模型在 **临床文档自动生成、决策支持、患者教育** 等方面的优势/局限。 | 为后续医疗 NLG 研究提供 **路线图** 与 **评估标准**，指出数据隐私、跨模态对齐是关键挑战。 |
| **8** “GASCADE: Grouped Summarization of Adverse Drug Event for Enhanced Cancer Pharmacovigilance” | 定义 **癌症药物不良事件** 的 **分组摘要** 任务，并发布 **MCADRS** 数据集。 | - 结合 LLM 信息抽取 + **T5** 编码‑解码摘要模型。<br>- 引入 **Direct Preference Optimization (DPO)** 对合成摘要进行对齐，提升人类评估分数。 | 在真实药物不良报告上实现 **BLEU、ROUGE** 超越基线，且人评显示摘要更易读、信息更完整。 |
| **9** “The Aloe Family Recipe for Open and Specialized Healthcare LLMs” | 提供 **开源医药 LLM** 的完整训练/对齐/评测流水线（**Aloe Beta**），并发布 **风险评估报告**。 | - 在 **Llama 3.1**、**Qwen 2.5** 上加入 **synthetic Chain‑of‑Thought** 数据增广。<br>- 使用 **Direct Preference Optimization** 强化安全对齐，针对 jailbreak 攻击进行压测。<br>- 四维度评测：闭式、开放式、Safety、Human。 | 在 **MIMIC‑IV**、**PubMedQA** 等医疗基准上取得与私有模型相媲美的成绩，同时在 **毒性/偏见** 测试中显著下降。 |
| **17** “AI‑Generated Fall Data: Assessing LLMs and Diffusion Model for Wearable Fall Detection” | 探索 **LLM 生成的合成跌倒运动数据** 能否提升基于加速度计的跌倒检测模型。 | - 对比 **text‑to‑motion**（SATO、ParCo）与 **text‑to‑text**（GPT‑4o、Gemini）两类生成方式。<br>- 与 **扩散模型** 生成的信号进行分布对齐分析。 | 在 4 种真实跌倒数据集上加入合成数据后，对 **20 Hz** 低采样率数据提升 **6%–12%** 检测率；在 **200 Hz** 高频率则出现不稳定。指出 **传感器位置、频率** 是关键因素。

> **共性与趋势**：医疗领域正从 **“LLM 能生成医学文本”**（2）迈向 **“LLM 与其他生成模型协同，为安全监管提供结构化摘要与合成传感信号”**（8、9、17）。尤其是 **安全对齐（DPO）**、**多模态合成** 成为提升临床可用性的关键技术。

### 2.3 安全、可信与伦理审计  

| 编号 | 关注点 | 方法/数据 | 关键发现 |
|------|--------|------------|----------|
| **4** “Enhancing Granular Sentiment Classification with Chain‑of‑Thought Prompting” | 在 **细粒度情感**（如 App Store 评论）上使用 **CoT** 提升推理透明度。 | - 对 2000 条 Amazon App Review 进行 **CoT** 与普通 prompting 对比。 | CoT 将 **准确率** 从 **84%** 提升至 **93%**，说明显式推理链对情感细分具有显著帮助。 |
| **5** “Unmasking the Canvas” | 构建 **图像生成安全** 动态基准 **UTCB**，评估 LLM 对 **图像 jailbreak** 的脆弱性。 | - 多语言（Zulu、Gaelic）、Base64 混淆等 **Prompt Engineering** 手法。<br>- 使用 **Groq‑hosted LLaMA‑3** 生成并分层标注（Bronze/Silver/Gold）。 | 发现即使 **短自然语言** 也能触发 **伪造文件、人物形象** 等违规图像，强调图像安全评估必须 **多语言、多模糊** 组合。 |
| **10** “Large Means Left: Political Bias in Large Language Models Increases with Their Number of Parameters” | 量化 **德国议会选举**（Wahl‑O‑Mat）情境下的 **政治倾向**。 | - 比较多款公开 LLM（从 1B 到数百B 参数）在左倾党派对齐得分。<br>- 分析 **提示词措辞**、模型来源、发布时间对偏向的影响。 | 参数规模越大，左倾倾向越显著；不同语言提示也会改变偏向方向，提醒研发者 **“规模 + 数据”** 双重导致政治偏见。 |
| **21** “REVEAL: Multi‑turn Evaluation of Image‑Input Harms for Vision LLM” | 为 **Vision‑LLM**（如 GPT‑4o、Llama‑3.2）构建 **多回合** 安全评估框架。 | - 自动爬取图像、生成 **多轮对话**（crescend‑attack）。<br>- 采用 **Safety‑Usability Index (SUI)** 统一评估。 | 多回合交互导致 **缺陷率** 明显上升；Llama‑3.2 的 **MT defect** 达 **16.55%**，而 GPT‑4o 在 SUI 上表现最平衡。 |
| **25** “Osiris” | 基于 **7B** 开源模型的 **幻觉检测** 系统，使用 **扰动多跳 QA** 数据集。 | - 监督微调后在 **RAGTruth** 基准上召回率 **胜过 GPT‑4o**，且参数仅为其 1/30。 | 证明 **小模型 + 高质量标注** 能在幻觉检测上与封闭大模型竞争，降低部署成本。 |
| **26** “Benchmarking LLM Faithfulness in RAG with Evolving Leaderboards” | 更新 **Hallucination Leaderboard**，提出 **FaithJudge**（LLM‑as‑judge）框架。 | - 汇聚多样化人工标注的幻觉案例，训练 **判断模型**。<br>- 在 **Summarization / QA / Data‑to‑Text** 三类 RAG 任务上重新评测。 | FaithJudge 能显著降低误判率，使排行榜更具信度，为后续安全对齐提供 **可重复基准**。 |
| **27** “A Tale of Two Identities” | 对 **合成身份**（persona）进行伦理审计，关注 **种族** 表现。 | - 选取 **GPT‑4o、Gemini‑1.5‑Pro、Deepseek‑2.5** 生成 1512 个人设。<br>- 采用 **词汇分析 + 创意参数化框架** 检测 **算法他者化 (algorithmic othering)**。 | LLM 更倾向于 **突出种族标记、使用文化代码**，导致 **刻板印象、表层正面叙事**；提出 **Narrative‑aware 评估指标** 与社区验证流程。 |
| **18** “Personalized Risks and Regulatory Strategies of LLMs in Digital Advertising” | 将 **BERT** 与 **隐私保护** 结合，构建面向广告的 LLM 推荐系统。 | - 通过 **本地模型训练 + 数据加密** 控制用户数据泄露。<br>- 实验显示 **点击率 / 转化率** 提升的同时，隐私风险下降。 | 表明 **技术层面的分块训练** 与 **加密** 可在 **提升商业效果** 的同时满足 **合规需求**。 |
| **24** “Flower Across Time and Media” | 用 **BERT‑based 情感分析** 探索 **唐‑宋诗歌** 中花卉意象的情感变化，并与当代视觉艺术对应。 | - 对 **牡丹、梅花** 进行句子级情感打分，比较两代诗歌的情感倾向。<br>- 将文本情感趋势与 **纹样、陶瓷** 的视觉呈现进行对照。 | 发现 **唐代** 牡丹情感偏 **喜悦/豪放**，**宋代** 则更趋 **柔和/哀婉**，并在实物艺术中得到呼应，展示了 **计算人文** 的跨媒介洞察力。 |

> **综合观察**：安全与公平的评测在2025 年已形成 **多维度、细粒度、跨模态** 的生态（从单纯文本幻觉到多回合图像对话），且 **开源工具链（Osiris、FaithJudge）** 与 **动态基准** 正在快速迭代，推动社区共建更可信的 LLM 应用。

### 2.4 检索增强生成（RAG）与奖励‑驱动推理  

| 编号 | 关键贡献 | 方法细节 | 实验结果 |
|------|----------|----------|----------|
| **16** “ZeroSearch” | 用 **模拟检索** 替代真实搜索引擎，以 RL 激励 LLM 学会 “何时搜索”。 | - 先将 LLM 微调为 **检索模块** 能生成噪声/有用文档。<br>- RL Curriculum 逐步 **降级文档质量**，迫使模型提升内部推理。 | 7B 检索模块已能匹配真实搜索表现，14B 超越真实搜索；兼容多种 RL 算法，显著降低 API 成本。 |
| **19** “Fine‑Tuning LLMs and Evaluating Retrieval Methods for Improved QA on Building Codes” | 在 **加拿大国家建筑法规（NBCC）** 上对 **检索器** 与 **LLM 微调** 进行系统评估。 | - 对比 **BM25、Elasticsearch、Dense Retrieval** 等 5 种检索器。<br>- 在 NBCC QA 数据集上对 **GPT‑Neo、Llama‑2** 等模型进行 domain‑fine‑tune。 | **Elasticsearch** 稳居最佳检索器；微调后 LLM 在 **上下文匹配准确率** 提升约 **12%**，整体 RAG 系统显著降低误答率。 |
| **20** “Reward‑SQL” | 将 **过程奖励模型（PRM）** 融
