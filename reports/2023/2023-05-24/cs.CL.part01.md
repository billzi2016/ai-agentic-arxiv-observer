# 2023-05-24 · cs.CL · Part 1/1

> 论文数：237 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑05‑24 cs.CL 研究动态报告  
**来源：arXiv（共 237 篇论文）**  

> 本报告严格依据各篇摘要撰写，所有专有名词、模型名称、数据集名称均保持原文不变。旨在为非专业读者提供一份结构清晰、信息密度高的当日研究概览，并从热点方向、代表性工作、创新方法、未来趋势四个层面进行系统梳理。

---

## 1️⃣ 引言  

过去一年，**大语言模型（Large Language Models, LLM）** 已成为自然语言处理（NLP）最核心的技术平台。与此同时，围绕 **Prompt / In‑Context Learning (ICL)**、**多模态融合**、**可信度与安全**、**低资源跨语言适配** 以及 **结构化信息抽取** 等子领域的研究呈现爆炸式增长。本日的 237 篇投稿再次体现了以下几大趋势：

| 方向 | 关键挑战 | 近期突破（本日论文） |
|------|----------|-----------------------|
| LLM 评估与校准 | 评价指标可靠性、概率归一化、零样本能力预测 | 《Increasing Probability Mass on Answer Choices…》 (4), 《Self‑Checker》 (15), 《Evaluating What You Can’t Evaluate》 (25) |
| Prompt / ICL 优化 | 示例选择、示例生成、自动化 Prompt 设计 | 《In‑Context Demonstration Selection with Cross Entropy Difference》 (50), 《Coverage‑based Example Selection for In‑Context Learning》 (105), 《Universal Self‑Adaptive Prompting》 (111) |
| 多模态/跨模态学习 | 文本‑图像‑语音对齐、结构化视觉信息抽取 | 《GRILL》 (31)、《CMOT》 (20)、《UniChart》 (60)、《CREAM》 (178) |
| 事实性、可信度、防御 | 幻觉抑制、事实校正、后门检测 | 《Context‑aware Decoding》 (54)、《PURR》 (106)、《DPoE》 (107)、《LLMDet》 (142) |
| 结构化信息抽取与实体对齐 | 表格‑文本混合 QA、事件抽取、实体链接 | 《TACR》 (33)、《OpenPI2.0》 (8)、《AMELI》 (49)、《LAGER》 (81) |
| 偏见与公平性 | 性别、地缘政治、评价指标中的隐形偏见 | 《Voices of Her》 (5)、《This Land is {Your, My} Land》 (9)、《Gender Biases in Automatic Evaluation Metrics for Image Captioning》 (43) |
| 低资源/跨语言适配 | 多语言少样本学习、跨语言迁移、语言模型压缩 | 《Meta‑Tuning LLMs to Leverage Lexical Knowledge…》 (3)、《Mixture‑of‑Experts Meets Instruction Tuning》 (40)、《Just CHOP: Embarrassingly Simple LLM Compression》 (89)、《BUFFET》 (88) |
| 可解释与可控生成 | 解释性向量、风格/情感控制、Chain‑of‑Thought 纠错 | 《SenteCon》 (51)、《Answer‑Based Claim Decomposition for Fine‑grained Self‑Evaluation》 (55)、《GRACE》 (114) |
| 数据集与基准建设 | 任务‑级细粒度标注、长文/多文评估、知识编辑 | 《OpenPI2.0》 (8)、《BorderLines》 (9)、《MQuAKE》 (74)、《GlobalBench》 (44) |

---

## 2️⃣ 热点方向概览  

### 2.1 LLM 评估、校准与能力预测  
- **概率归一化与 Surface Form Competition（SFC）**：《Increasing Probability Mass on Answer Choices…》 (4) 提出数学形式化 SFC，并证实“在 Prompt 中显式加入答案选项”并不总能提升性能。  
- **参考‑自由评估**：《Evaluate What You Can’t Evaluate》 (25) 构造对抗数据集，证明 LLM 参考‑自由评估在闭式任务上仍会误判。  
- **能力可预测性**：《Estimating Large Language Model Capabilities without Labeled Test Data》 (75) 用元模型预测 ICL 准确率，显著超过多种基线。  
- **模型内部因果结构**：《Testing Causal Models of Word Meaning in GPT‑3 and‑4》 (19) 对比 GPT‑3 与 GPT‑4 在 HIPE 词义因果图上的表现，发现 GPT‑4 已显露因果结构。  

### 2.2 Prompt 与 In‑Context Learning（ICL）新范式  
| 论文 | 创新点 |
|------|--------|
| (4) | 通过在 Prompt 中显式列出答案选项并使用单例示例，直接削减 SFC。 |
| (50) | **Cross‑Entropy Difference (CED)** 方法利用微调后的小模型来评估每条示例对目标的困惑度，显著提升示例选择质量。 |
| (105) | **Set‑level BSR**（BERTScore‑Recall）直接衡量示例集合对测试实例的覆盖度，提升组合示例的有效性。 |
| (93) | 统一视角下解释所有概率‑基 Prompt 选择方法为 **最大化 Mutual Information (MI)**，并推出 **Calibration by Marginalization (CBM)**，进一步提升选例效果。 |
| (111) | **Universal Self‑Adaptive Prompting (USP)**：仅用少量无标签数据和模型自身生成的“伪演示”即完成零‑样本 Prompt 自动化。 |
| (154) | **Self‑ICL**：模型自生成伪输入‑伪标签，再作为示例进行 ICL，避免外部演示库依赖。 |

### 2.3 多模态/跨模态学习  

| 方向 | 代表论文 | 核心贡献 |
|------|----------|----------|
| **视觉‑语言对齐与对象定位** | 《GRILL: Grounded Vision‑language Pre‑training via Aligning Text and Image Regions》 (31) | 通过文本‑区域对齐学习统一表征，实现零/少样本的视觉问答、图像描述、定位。 |
| **跨模态 Mixup** | 《CMOT: Cross‑modal Mixup via Optimal Transport for Speech Translation》 (20) | 用 Optimal Transport 对齐语音‑文本序列，实现 token‑级 Mixup，显著提升 MuST‑C 8 语言的 BLEU。 |
| **图文/视频多模态融合** | 《Denoising Bottleneck with Mutual Information Maximization for Video Multimodal Fusion》 (24) | 细粒度噪声过滤 + MI 最大化，提升多模态情感分析与摘要的表现。 |
| **结构化图表理解** | 《UniChart》 (60) | 首次在大规模图表语料上预训练，设计低层视觉/数据抽取和高层推理两类任务，刷新图表 QA/摘要基准。 |
| **图像‑文本检索的提示强化** | 《Allies: Prompting Large Language Model with Beam Search》 (62) | 通过迭代生成关联查询提升开放域问答检索范围。 |
| **视觉‑语言阅读模型** | 《CREAM: Contrastive Reading Model and Frozen Large Language Models》 (178) | 结合对比特征对齐，提高 LLM 在图文混排文档（合同、报告）中的阅读与推理能力。 |

### 2.4 事实性、可信度与安全防御  

| 关键议题 | 代表工作 |
|----------|----------|
| **幻觉抑制** | 《Context‑aware Decoding (CAD)》 (54) 利用对比输出分布强化上下文约束，显著提升摘要事实性。 |
| **事实校正** | 《SciFix》 (41) 通过 LLM‑生成的标注数据进行监督微调，取得 SciFact 系列数据上 **84 %** 的纠错准确率，远超纯检索‑驱动方法。 |
| **自检式事实检查** | 《Self‑Checker》 (15) 通过 Plug‑and‑Play LLM 模块在几乎零-shot 场景下完成事实核查。 |
| **引用生成** | 《ALCE: Automatic LLMs' Citation Evaluation》 (17) 建立全链路检索‑生成评估基准，显示当前模型在 50 % 的案例中缺失完整引用。 |
| **后门防御** | 《DPoE: Denoised Product‑of‑Experts》 (107) 采用浅层 shortcut 捕获+深层防御的两阶段结构，有效抵御多类后门触发。 |
| **检出模型来源** | 《LLMDet》 (142) 通过记录不同模型的 n‑gram 概率分布，实现对 GPT‑2、OPT、LLaMA 等模型的快速来源判别。 |

### 2.5 结构化信息抽取、实体对齐与 IE  

| 子方向 | 代表论文 | 亮点 |
|--------|----------|------|
| **语义角色标注（SRL）跨标签学习** | 《Learning Semantic Role Labeling from Compatible Label Sequences》 (7) 通过统一序列建模 VerbNet 与 PropBank，利用 Semlink 约束提升 3.5 %/0.8 % F1。 |
| **实体状态追踪** | 《OpenPI2.0》 (8) 完整规范实体‑属性并加入显著性标注，评测显示当前 SOTA LM 远未胜任。 |
| **混合 QA（表格+文本）** | 《TACR》 (33) 引入表‑问对齐的细粒度单元选择，使 HybridQA 中的单元检索准确率>90%。 |
| **跨语言实体链接** | 《AMELI》 (49) 将属性信息融合进多模态实体链接，显著提升对 34 690 条实体的匹配。 |
| **文档图像实体识别** | 《LAGER》 (81) 引入拓扑邻接图（k‑NN 边）实现对几何变换不变的实体识别，少样本下显著超过基线。 |
| **事件抽取‑实体链接联合 EM** | 《Iteratively Improving Biomedical Entity Linking and Event Extraction via Hard EM》 (21) 交替更新两任务的潜变量，提升两项任务的 F1 超过 3 %。 |
| **信息抽取指令微调** | 《PIVOINE: Instruction Tuning for Open‑world Information Extraction》 (101) 在大规模指令数据上微调 BLOOM，显著超越闭域 IE 系统。 |

### 2.6 偏见、伦理与公平性  

| 研究 | 主要发现 |
|------|-----------|
| 《Voices of Her》 (5) 分析 AI 领域 78 K 研究者的性别差异，发现女性在同龄段引用率不逊于男性，但在合作网络中呈现强同质性。 |
| 《This Land is {Your, My} Land》 (9) 提出 **BorderLines** 数据集（49 语言、251 争议领土），揭示多语言 LLM 在地缘政治问答上表现高度不一致。 |
| 《Gender Biases in Automatic Evaluation Metrics for Image Captioning》 (43) 发现 CLIPScore、GPTScore 等模型评估指标在性别刻板上有显著偏差，提出简易去偏方法。 |
| 《A Causal View of Entity Bias in (Large) Language Models》 (36) 通过结构化因果模型干预实体，实现对 RE 与 MRC 任务的 5–9 % 性能提升。 |
| 《Centering the Margins…」 (53) 用异常检测发现模型对“边缘”人群的有害预测错误率最高，提示传统人口子集评估的局限。 |

### 2.7 低资源与跨语言适配  

| 方法 | 亮点 |
|------|------|
| **Meta‑Tuning** (3) 通过风格词典进行元训练，零‑shot即能适配 76 种未见风格。 |
| **Mixture‑of‑Experts + Instruction Tuning** (40) 在相同 FLOPs 下，FLAN‑MOE‑32B 超越 62 B 密集模型，暗示稀疏专家更适合指令微调。 |
| **Just CHOP** (
