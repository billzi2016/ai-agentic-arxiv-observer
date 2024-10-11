# 2024-10-10 · cs.CL · Part 1/1

> 论文数：82 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑10‑10 cs.CL（计算语言学）每日研究动态报告  
**报告撰写时间：2024‑10‑10**  
**数据来源：本日 cs.CL 栏目下 82 篇论文的标题与摘要**  

> 本报告严格依据各摘要内容撰写，所有模型、数据集、方法名称均保留原英文形式（不作翻译）。为帮助非专业读者理解，报告中对技术要点进行通俗解释，并尽量覆盖每篇论文的核心贡献、方法特点、实验任务与评估对象。  

---

## 1. 新数据集与任务构建（Dataset & Task Construction）

| 编号 | 论文 | 关键贡献 | 任务场景 |
|------|------|----------|----------|
| **[1]** | *PublicHearingBR* | 首个巴西葡萄牙语长文摘要数据集，包含议会听证会转录、对应新闻稿与结构化摘要（参与者 + 立场）。提供用于 **长文摘要**、**自然语言推理**（NLU）评估的标注。 | 长文摘要、LLM 幻觉检测 |
| **[2]** | *Using LLMs to Discover Legal Factors* | 提出半自动化方法：从法院判决原文中抽取法律**因子**（因素）及其定义，借助 LLM 生成候选因子，少量人工校准后用于案件结果预测。 | 法律因子抽取、案件预测 |
| **[3]** | *Thought2Text* | 首个将 **EEG** 信号直接映射为自然语言的链路：① EEG 编码 → 视觉特征；② 多模态 LLM（LLaMA‑v3、Mistral‑v0.3、Qwen2.5）微调；③ 再用 EEG 嵌入生成文字。 | 脑电‑文字转写、跨模态生成 |
| **[4]** | *News Reporter* | 收集美國電視新聞轉錄的 QA 配对，微调 LLM 形成**新聞問答**模型；加入 RAG（Retrieval‑Augmented Generation）让答案可追溯至原始錄音。 | 媒体问答、可验证新闻生成 |
| **[5]** | *DemoShapley* | 基于 **Shapley value** 评估每条示例在 **in‑context learning (ICL)** 中的贡献；提出 **Beta‑DemoShapley** 加权策略，适应小上下文窗口与低样本情形。 | ICL 示例挑选、偏差与公平性分析 |
| **[6]** | *Upcycling Large Language Models into Mixture of Experts* | 系统研究 **MoE (Mixture‑of‑Experts)** 的上游迁移：提出 **virtual group** 初始化、权重缩放、softmax‑then‑topK routing；在 1 T tokens 上将 **Nemotron‑4 15B** 迁移至 MoE， MMLU 提升 2.3%。 | MoE 架构、模型容量扩展 |
| **[7]** | *MKGL: Mastery of a Three‑Word Language* | 为 LLM 引入 **KG‑Language (KGL)**（实体‑关系‑实体 三词句子），通过词典、示例、实时 KG 检索以及 token‑embedding 增强，实现对 KGL 的流畅生成并在 KG 完成任务上显著降低错误率。 | 知识图谱语言、KG 完成 |
| **[8]** | *OneNet* | 首个 **Zero‑Fine‑Tuning** 的少样本实体链接框架：① 实体压缩器过滤无关实体；② 双视角链接器结合上下文与先验；③ 共识评估器降低幻觉。七大基准上均超过 SOTA。 | 实体链接、少样本学习 |
| **[9]** | *KRAG*（软‑PROLEG） | **KRAG** 框架在 LLM 中注入 **关键知识实体‑关系**（显式知识表示），软‑PROLEG 通过 **推理图** 提供结构化法律推理、论证、解释，提升法律问答的准确性。 | 法律领域 LLM 增强、知识表示 |
| **[10]** | *AI‑Press* | Multi‑agent 新闻生成系统 + RAG，配套 **公众反馈模拟**（基于人口分布生成虚拟读者反馈），显著提升新闻稿的专业性、伦理性及预估读者反响。 | 自动化新闻写作、反馈模拟 |
| **[11]** | *PLaMo‑100B* | 从 0 开始训练 100 B 参数日语模型，使用 **QK Normalization**、**Z‑Loss** 保证训练稳定；后续 SFT 与 DPO 进一步提升日语任务表现，竞争 GPT‑4。 | 日语大模型、从头训练 |
| **[12]** | *When and Where Did it Happen?* | 编码‑解码模型专注于 **场景上下文生成**（时间+地点），使用流行病学论文标注数据；小模型在时间/地点预测上优于通用 LLM 与语义角色标注。 | 信息抽取、时间/地点定位 |
| **[13]** | *How Does Vision‑Language Adaptation Impact the Safety of Vision Language Models?* | 系统分析 **VL‑adaptation** 对安全性的削弱；即使使用安全微调仍出现 **过度拒绝**；提出 **权重合并** 方式在安全与有用性之间取得平衡。 | 多模态模型安全、适配效应 |
| **[14]** | *Detecting Training Data of Large Language Models via Expectation Maximization* | 新的 **EM‑MIA** 会员推断方法，无需已标记非成员样本；创建 **OLMoMIA** 基准评估分布重叠度。实验显示在分布可分时显著领先。 | 隐私攻击、训练数据辨识 |
| **[15]** | *StablePrompt* | 基于 **Adaptive Proximal Policy Optimization (APPO)** 的 RL 提示调优框架，加入 “anchor LLM” 以平衡更新幅度，提升文本分类、问答、生成等任务的稳健性。 | 提示工程、RL 稳定化 |
| **[16]** | *MACPO* | 针对 **弱‑强对齐**（weak‑to‑strong alignment）提出 **多代理对比偏好优化**：弱教师与强学生互相增强正向行为、构造负向行为，实现跨模型提升。 | 对齐、偏好学习 |
| **[17]** | *Smart Audit System Empowered by LLM* | 三大模块：动态风险评估、合规副驾驶、实时共性分析；在全球供应链审计中提升 24% 以上效率。 | 制造业审计、LLM 助理 |
| **[18]** | *MOLE* | 用 LLM 生成 **counterfactual** 内容，围绕多个质量维度构造对照文本；结合 **对比学习 + 监督学习** 训练评估器，在文档质量预测上更贴近人类判断。 | 内容质量评估、对比学习 |
| **[19]** | *AgentBank* | 收集 **50k+** 高质量交互轨迹（16 任务、5 技能维度），用于 LLM **轨迹微调**；得到 **Samoyed** 系列模型，验证规模化轨迹数据可提升通用代理能力。 | 交互轨迹微调、通用代理 |
| **[20]** | *StepTool* | 将工具使用视作 **step‑wise 决策过程**，提出 **step‑grained Reward Shaping** 与 **step‑grained Optimization**（策略梯度），显著提升多步工具调用成功率与召回率。 | 工具学习、RL 细粒度奖励 |
| **[21]** | *GameTraversalBenchmark* | 2‑D 网格游戏轨迹基准，评估 LLM **规划能力**（最少步数、错误率）；GPT‑4‑Turbo 与 o1 的分数揭示当前模型仍难以规划复杂路径。 | 规划评测、游戏遍历 |
| **[22]** | *Dialectical Behavior Therapy Approach to LLM Prompting* | 将 **DBT**（辩证行为疗法）概念搬到 Prompt 设计，构造对话式引导；在 StrategyQA、Aqua、GSM8K 等数据集上小模型（8‑14 B）提升 4–16% 准确率。 | 提示设计、链式思考增强 |
| **[23]** | *Modeling User Preferences with Automatic Metrics* | 收集 **MT‑Pref**（18 k 条翻译偏好）——基于专家评估的自动指标对齐；对 **TOWER** 模型进行偏好微调，在 WMT23、FLORES 上显著提升翻译质量。 | 机器翻译偏好、自动指标 |
| **[24]** | *Rewriting Conversational Utterances with Instructed LLMs* | 调研并实验不同 **prompt** 对话改写策略，将用户查询改写为更检索友好的形式；在 TREC‑CAST 上 MRR 提升 25% 以上。 | 对话检索、查询改写 |
| **[25]** | *Linguistically‑Informed Multilingual Instruction Tuning* | 基于 **语言学特征** 选取多样语言进行指令微调；相比随机语言选取在多语言、多任务基准上均有提升。 | 多语言指令微调、语言选择策略 |
| **[26]** | *Uncovering Overfitting in Large Language Model Editing* | 阐释 **编辑过拟合（Editing Overfit）**：模型对编辑目标概率异常高，导致新知识迁移受阻；提出 **Learn the Inference (LTI)** 多阶段约束模块缓解该现象。 | 知识编辑、过拟合缓解 |
| **[27]** | *Extracting and Combining Abilities For Building Multi‑lingual Ability‑enhanced LLMs* | **MAEC** 方法在不再训练的前提下，通过 **神经元/张量抽取与线性组合** 将单语言能力迁移到多语言上；在 LLaMA‑3 8B 上的数学/科学任务接近 PaLM。 | 多语言能力迁移、权重组合 |
| **[28]** | *Fine‑Tuning Language Models for Ethical Ambiguity* | 在 **Scruples** 数据上对 Llama‑3.1‑8B、Zephyr‑7B‑beta、Mistral‑7B 进行伦理二义性对齐微调；Mistral‑7B‑Instruct‑v0.3 微调后在困难伦理任务上逼近 GPT‑4o。 | 伦理推理、模糊情境对齐 |
| **[29]** | *Why do objects have many names?* | 提出基于视觉空间的 **词信息量** 量化方法，解释英语、中文颜色词汇系统为何在同指对象上保留多词——不同信息量实现“准确度‑信息量”平衡。 | 词汇信息论、语言使用 |
| **[30]** | *NusaMT‑7B* | 针对印尼低资源语言（Balinese、Minangkabau）构建 LLM‑based MT 模型；在 FLORES‑200 上对低资源方向提升至 **+6.69 spBLEU**。 | 低资源机器翻译 |
| **[31]** | *Semantic Self‑Consistency* | 在 **Self‑Consistency** 框架上加入 **语义权重**，利用每条推理路径的内部语义信息进行加权投票，提升复杂推理任务的鲁棒性。 | 推理一致性、语义加权 |
| **[32]** | *Benchmarking Agentic Workflow Generation* | **WorfBench** 与 **WorfEval**：提供多场景、复杂图结构工作流生成基准，使用子序列/子图匹配进行细粒度评估，揭示即使 GPT‑4 在序列规划上仍有约 15% 差距。 | 工作流生成、代理评测 |
| **[33]** | *Unsupervised Data Validation Methods for Efficient Model Training* | 综述低资源语言数据质量问题，系统评估 **数据增强、跨语言迁移、合成数据、数据选择** 等技术，为后续研究提供方向性框架。 | 低资源数据质量、方法综述 |
| **[34]** | *InstructBioMol* | 设计 **any‑to‑any** 对齐的多模态生物分子模型，能够将自然语言指令转化为 **药物分子、酶设计** 等输出；在结合 LLM 与分子/蛋白信息后实现 **10% 亲和力提升**。 | 生物分子设计、指令对齐 |
| **[35]** | *Disease Entity Recognition and Normalization with LLM‑derived Synthetic Mentions* | 微调 LLaMA‑2‑13B‑Chat 生成 **UMLS 标准化疾病提及**，在 DER 与 DEN 任务上尤其在 OOD 数据上显著提升（DEN Top‑1 提高 20–55 分）。 | 医疗实体识别、合成数据 |
| **[36]** | *COMPL‑AI* | 将 **EU AI Act** 转化为可度量技术指标，构建 12 大 LLM 基准评估套件；在鲁棒性、安全性、多样性、公平性等维度发现当前模型普遍不足。 | 法规合规评估、基准框架 |
| **[37]** | *Omni‑MATH* | 4428 题、33 子域、10+ 难度层级的 **奥林匹克数学** 基准；即使 **o1‑mini / o1‑preview** 也只在最高难度上达到 50‑60% 正确率。 | 高难度数学推理 |
| **[38]** | *Human and LLM Biases in Hate Speech Annotations* | 社会人口属性对 **仇恨言论标注** 的偏差进行量化；对比 LLM persona‑based 注释，发现二者偏差来源不同，为公平检测提供新视角。 | 偏见分析、标注数据 |
| **[39]** | *Privacy‑preserved LLM Cascade via CoT‑enhanced Policy Learning* | **P³Defer**：结合 **Chain‑of‑Thought** 与策略学习，实现本地弱 LLM 与服务器强 LLM 的隐私安全级联，兼顾效率与隐私。 | 隐私级联、CoT 强化 |
| **[40]** | *Private Language Models via Truncated Laplacian Mechanism* | 将 **截断拉普拉斯** 扩展至高维词向量，提供更低方差的 **DP 词嵌入**；在高隐私 regime 下对下游任务影响仅有轻微下降。 | 差分隐私、词向量保护 |
| **[41]** | *The Rise of AI‑Generated Content in Wikipedia* | 使用 **GPTZero** 与 **Binoculars** 检测新建维基页面的 AI 生成比例，发现 5% 以上的英文新条目可能由 AI 生成且质量普遍偏低。 | AI 内容检测、知识库质量 |
| **[42]** | *Divide and Translate* | **CLOVER**：先将自然语言解析为 **逻辑依赖结构**，再逐段翻译为 **SAT 可满足性** 公式，辅以两种验证算法确保译后逻辑等价，显著提升复杂逻辑推理基准。 | 神经符号推理、逻辑翻译 |
| **[43]** | *A Target‑Aware Analysis of Data Augmentation for Hate Speech Detection* | 用 **LLM‑生成的合成数据**（约 30 k）对 **Measuring Hate Speech** 数据
