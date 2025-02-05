# 2025-02-04 · cs.CL · Part 1/1

> 论文数：61 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2025‑02‑04  cs.CL（计算语言学）日度研究动态报告  

### Ⅰ. 当日热点方向概览  

| 序号 | 关键研究主题 | 包含的代表论文（标题） |
|------|--------------|------------------------|
| 1 | **大语言模型（LLM）安全、对齐与偏见** | 2 PANDAS；15 ASCenD‑BDS；26 STAIR；41 How Inclusively do LMs Perceive Social and Moral Norms；45 JingFang；47 SCALM；54 Reviving The Classics；56 Open Foundation Models in Healthcare |
| 2 | **推理能力提升（Chain‑of‑Thought、元认知、思维链）** | 1 Conceptual Metaphor Theory；10 Reasoning Bias of Next Token Prediction；17 LongDPO；25 Premise‑Augmented Reasoning Chains；26 STAIR（内省推理）；27 CoAT；34 Satori；36 ACE；55 LLM‑ProS |
| 3 | **长上下文、位置编码与记忆保持** | 3 Semantic Integrity Matters；9 Wavelet‑based Positional Representation；13 Contextual Memory Reweaving；39 GALI；40 Transformers Boost Decision Trees（对长表格的记忆需求） |
| 4 | **推理/生成效率与资源节约** | 6 CITER；12 M2R2；48 Prompt‑based Depth Pruning (PuDDing)；29 Activation‑Informed Merging (AIM)；31 Beyond English (MF测量)；58 Position: Scaling LLM Agents |
| 5 | **多模态、视觉‑语言与跨模态推理** | 24 AStar；32 SAISA；38 Spatio‑temporal Transformer (SLT)；53 CognArtive；59 Spatial Language Grounding |
| 6 | **低资源/跨语言、数据集建设** | 14 AmaSQuAD；18 Topic Modeling in Marathi；19 Multilingual Attribute Extraction；28 FewTopNER；31 Beyond English (MF); 33 Multilingual MT with Open LLMs；42 Multilingual Speech Synthesis；43 Cross‑Lingual Transfer；44 SmolLM2 |
| 7 | **特定任务的 LLM 应用与新框架** | 4 Boundary‑Driven Table‑Filling；5 Token Cleaning；7 Gradient‑Regularized Latent Space Modulation；8 LLM Assist Annotators (Morality Frames)；11 Recipe Generation；22 Conversation AI for Medicare；35 Adaptive Self‑Improvement LLM Agentic System；50 CodeSteer；51 NER4all；52 Robustness of Deductive Reasoning；60 TRUTH DECAY（多轮夸大） |
| 8 | **知识编辑、模型合并与元学习** | 20 MEMAT；29 AIM；30 Generative Psycho‑Lexical Approach；36 Sequential Optimization；57 Reusing Embeddings (Reward Model) |

> **总体趋势**：  
> 1) **安全‑对齐**仍是主流，研究从 jailbreak、偏见检测到多因素价值体系（GPLA）全面展开。  
> 2) **“思考模式”**（CMT、CoAT、Satori、LongDPO）被用来把 **思维过程显式化**，显著提升长链推理和数学/程序题的表现。  
> 3) **长上下文** 的根本瓶颈被重新审视：从位置编码的 **多尺度小波**（Wavelet & GALI）到 **KV‑cache 语义完整性**（ShotKV），再到 **记忆重织**（Reweaving）和 **残差速率混合**（M2R2），形成了完整的技术谱系。  
> 4) **资源受限场景**（模型大小、算力、带宽）驱动了 **协同推理**（CITER、Activation‑Informed Merging）和 **动态深度裁剪**（PuDDing）等“轻量化”方案。  
> 5) **跨语言/低资源** 方向继续扩展：从 Amharic、Marathi、Ojibwe 等语言的 **数据集** 与 **基准**，到 **多语言属性抽取**、**跨语言 MT**，显示出 LLM 正向普惠化迈进。  

---

### Ⅱ. 代表性工作深度解读  

下面按热点方向逐篇列出核心贡献、方法细节、实验设定以及适用场景，确保不遗漏任何一篇论文。

#### 1. LLM 安全、对齐与偏见  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/评估 | 适用场景 |
|------|------|----------|----------|-----------|----------|
| **2** | **PANDAS: Improving Many‑shot Jailbreaking via Positive Affirmation, Negative Demonstration, and Adaptive Sampling** | 首次系统化 **多轮 jailbreak** 的长上下文构造，提出 **Positive Affirmation / Negative Demonstration / Adaptive Sampling** 三段式改进。 | 1）正向肯定提升模型自信度；2）负向示例强化违背安全规则的对比；3）自适应采样根据目标话题挑选最具欺骗性的对话片段。 还新建 **ManyHarm**（数千条有害 Q‑A）数据集。 | 在 Llama‑3.2、Phi‑3、Gemma‑2、Mistral 等模型上，使用 1‑B token 长上下文进行 benchmark，结果显示 PANDAS 在 **成功率、攻击力度** 上显著超越随机采样基线。 | 强化 LLM 安全评估、对抗测试、对齐研发。 |
| **15** | **ASCenD‑BDS: Adaptable, Stochastic and Context‑aware framework for Detection of Bias, Discrimination and Stereotyping** | 提出 **可适配‑随机‑上下文感知** 框架，用 **Category / Sub‑Category / STEM / X‑Factor / Synonym** 五层结构生成 **800+ STEM**，覆盖 10 大类 31 子类，面向 **印度本土** 语义与社会结构。 | 框架不依赖固定数据集，而是基于 **印度 Census 2011** 动态生成偏见检测场景，实现 **跨语言、跨文化** 的可扩展性。 | 在多个 LLM（包括 GPT‑4、Claude‑3）上对 **Civil Comments、WinoGender、BOLD、CrowS Pairs** 等数据进行对比，ASCenD‑BDS 能捕获 **更多细粒度的歧视**。 | 企业/政府审计、跨文化内容审查、LLM 伦理评估。 |
| **26** | **STAIR: Improving Safety Alignment with Introspective Reasoning** | 将 **安全推理** 与 **自省链式思考 (CoT)** 融合，提出 **Safety‑Informed MCTS (SI‑MCTS)** 生成安全‑感知思考路径，随后进行 **step‑level preference optimization**。 | 1）在微调阶段加入 **安全‑感知的 CoT**；2）利用 **过程奖励模型** 引导测试时搜索；3）实现 **安全‑帮助‑性能** 的三重提升。 | 与 Claude‑3.5、ChatGPT‑4o 比较，在 10 大 jailbreak 攻击上 **安全得分提升 15%**、帮助度下降 < 2%。 | 高风险对话系统、金融/医疗问答、AI 助手安全加固。 |
| **41** | **How Inclusively do LMs Perceive Social and Moral Norms?** | 首次用 **Absolute Distance Alignment Metric (ADA‑Met)** 量化 **LM 对不同人口群体道德规范的对齐程度**，使用 11 个 LLM 对 **规则‑of‑thumb (RoT)** 数据进行评估。 | 结果显示 **年轻高收入群体** 与人类标注更接近，揭示 **边缘群体的价值观被低估** 的风险。 | 通过 100 名人类标注者的基线对比，提供 **可重复的包容性评估框架**。 | LLM 价值观校准、伦理审查、社会计算。 |
| **45** | **JingFang: An LLM‑Based Multi‑Agent System for Precise Medical Consultation and Syndrome Differentiation in Traditional Chinese Medicine** | 构建 **多代理协作诊疗框架 (MACCM)**，包括 **Syndrome Differentiation Agent** 与 **Treatment Agent**，并引入 **Dual‑Stage Recovery Scheme (DSRS)** 处理诊疗过程中的信息修复。 | 在 5 种 TCM 经典问诊场景上，相比基线模型 **准确率提升 124%**、辨证精度提升 **21.1%**。 | 采用 **真实中医问诊数据** 与 **专家评审** 验证，代码开源。 | 中医智能问诊、AI 辅助诊疗、传统医学数字化。 |
| **47** | **SCALM: Detecting Bad Practices in Smart Contracts Through LLMs** | 首次针对 **智能合约糟粕实践**（非安全缺陷）建立 **35 类 Bad Practice** 体系，使用 **Step‑Back Prompting + Retrieval‑Augmented Generation** 检测。 | 在 4 大公开合约数据集上超过现有静态分析工具 **15%‑30%** 的召回率。 | 采用 Llama‑2、GPT‑4 系列实验，显示 **LLM 能捕获设计层面的不佳实践**。 | 区块链代码审计、合约质量评估、开发者辅助工具。 |
| **54** | **Reviving The Classics: Active Reward Modeling in Large Language Model Alignment** | 将 **实验设计中的 Fisher 信息** 引入 **奖励模型数据选择**，实现 **主动式奖励建模**（Active Reward Modeling）。 | 对比传统随机抽样，提取信息量最大的对比对，**标注成本降低 40%**，模型表现提升 5‑8%。 | 在 Open‑source LLM（Llama‑2、Mistral）上验证，适用于 **RLHF** 训练阶段。 | 高效 RLHF、对齐成本削减、可解释奖励学习。 |
| **56** | **Open Foundation Models in Healthcare: Challenges, Paradoxes, and Opportunities with GenAI Driven Personalized Prescription** | 对 **开源 LLM** 在 **个性化处方** 场景的可行性进行系统审视，提出 **RAG‑增强** 与 **伦理风险** 两大对策。 | 实验显示 **开源模型 + RAG** 能接近专有模型（GPT‑4）在 **安全性与准确性** 上的表现。 | 包含 **临床医生主观评估**，并提供 **模型·数据清单**。 | 医疗 AI 开源化、精准用药、法规合规研究。 |

#### 2. 推理能力强化与思维链创新  

| 编号 | 论文 | 核心贡献 | 方法要点 | 关键实验 |
|------|------|----------|----------|----------|
| **1** | **Conceptual Metaphor Theory as a Prompting Paradigm for Large Language Models** | 将 **概念隐喻理论 (CMT)** 引入 Prompt 设计，使 LLM 在抽象推理时采用 **隐喻映射层次**。 | 通过 4 种隐喻‑结构化 prompts 引导 LLM，比较 **Llama‑3.2、Phi‑3、Gemma‑2、Mistral** 与 CMT‑增强版本。 | 在 **领域推理、创意洞察、隐喻解释** 三大基准上，CMT‑prompt 提升 **准确率 7‑12%、解释连贯性提升 15%**。 |
| **10** | **Reasoning Bias of Next Token Prediction Training** | 通过对比 **Next Token Prediction (NTP)** 与 **Critical Token Prediction (CTP)** 训练方式，发现 **噪声** 在 NTP 中起到 **正则化** 效果，提升推理泛化。 | 实验显示 NTP 在 **Logical Reasoning、MathQA** 上的 **Loss 曲线更平缓**，对抗扰动更稳。 | 对 **多种推理数据集**
