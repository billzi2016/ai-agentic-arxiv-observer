# 2025-06-30 · cs.HC · Part 1/1

> 论文数：18 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑30 cs.HC（人机交互）研究动态报告  

**本报告基于 arXiv 当日全部 18 篇论文的标题与摘要，严格忠实原文信息，未进行任何推测或捏造。**  
报告按照主题聚类，对每一方向的共性进行概括，然后逐篇说明具体贡献、技术特点、实验对象及潜在应用。文中保留所有专有名词、模型、数据集及方法的英文原文。

---

## 1. 热点方向概览  

| 方向 | 代表性论文 (篇号) | 关键议题 | 为什么成为热点 |
|------|------------------|----------|----------------|
| **可访问性与盲/低视力 (BLV) 辅助技术** | 1、16 | ① 通过 **可刷新触觉显示 (RTD)** 与语音/对话系统实现数据探索；② 利用 **Generative AI** 为 BLV 用户提供视觉隐私管理。| 随着生成式模型的成熟与触觉硬件的商业化，如何把 AI 与硬件结合为视障人群“看见”数据、保护隐私成为交叉学科的前沿。 |
| **AI‑驱动的教育与评估** | 6、7、12、17 | ① LLM 辅助的用户场景写作；② AI 对测评目标 (Bloom 层级) 的冲击；③ 情感自适应的公民教育故事；④ TikTok 儿童模式的安全审计。| AI 在课堂作业、自动化评估、情感学习、以及平台监管方面的渗透，引发对教学公平、隐私与监管的系统性讨论。 |
| **人机协同的认知/脑机接口** | 3、18 | ① **MuseCogNet** 融合自监督/监督学习提升便携式 EEG 认知负荷解码；② 非侵入式 **EEG‑Based Auditory BCI** 实现 CLIS 患者的“是/否”交流。| 移动 EEG 与低成本硬件的普及，使得在真实生活环境中进行认知监测或极端残疾交流的可行性快速提升。 |
| **AI‑增强决策自主性与伦理** | 9、8、5、15 | ① 维持 **domain‑specific autonomy** 的设计框架；② 邮件‑LLM 架构实现无需技术背景的行政自动化；③ 交互式 **Chain‑of‑Thought** 可视化与用户干预；④ 社交机器人 **Mora** 在情绪调节中的伦理与接受度。| AI 助手正从“工具”向“伙伴”转变，如何在提升效能的同时保护人类自主权、确保透明与伦理成为研究焦点。 |
| **沉浸式 XR 与可视化** | 4、13、11 | ① XR 在太空训练、医学教育、心理学实验中的全流程支持；② 在视觉拥挤的 AR 场景中进行标签布局；③ 将 **service design** 融入 **Healthcare Digital Twins** 的可视化/分析。| XR 技术的硬件成本下降与渲染能力提升，使其在高风险、数据密集的行业中被视为安全、可重复的实验平台。 |
| **移动出行与生理舒适** | 2 | 通过显示 **future driving path** 降低自动驾驶个人移动工具 (APMV) 乘客的晕动症。| 自动驾驶在室内/混合交通中的落地需要解决乘客舒适与安全感，路径提示是低成本、易实现的干预手段。 |

---

## 2. 代表性工作与核心贡献  

### 2.1 可访问性 & 盲/低视力技术  

| 论文 | 核心贡献 | 方法亮点 | 实验/应用场景 |
|------|----------|----------|---------------|
| **[1] Accessible Data Access and Analysis by People who are Blind or Have Low Vision** | ① 共同设计 **refreshable tactile displays (RTDs)** 与 **conversational agents**；② 通过**触觉图形 + 语音**双模态向 BLV 用户传递数据；③ 系统具备主动的数据分析辅助功能。 | - 融合**multimodal interfaces**（触觉+语音）与**dialogue systems**；- 对 **自然语言理解/生成** 的需求推动对弱视人群的语言交互模型改进。 | 目标用户为政府、健康及个人数据的 BLV 使用者；项目旨在提升就业与信息获取平等。 |
| **[16] "Before, I Asked My Mom, Now I Ask ChatGPT": Visual Privacy Management with Generative AI for Blind and Low-Vision People** | ① 通过 **interview study (21 participants)** 揭示 BLV 人群使用 **Generative AI** 时的**视觉隐私**需求；② 提出 **六大情境**（自我呈现、室内/室外隐私、社交分享、职业内容等）中的风险评估模型；③ 给出 **本地化处理、零保留、敏感内容遮蔽、隐私指示、触觉镜像交互** 等五大设计建议。 | - 将 **privacy‑by‑design** 原则与 **multimodal tactile interaction** 结合；- 强调 **on‑device processing** 以避免数据泄露。 | 直接面向 BLV 用户的日常视觉内容获取（例如通过 AI 描述图片），兼顾 **privacy** 与 **accessibility**。 |

**趋势解读**  
- **触觉与语言的深度融合**：从硬件（RTD）到软件（对话系统）形成闭环，体现“感官替代 + 智能助理”。  
- **隐私即服务**：在 AI 能力提升的同时，用户对信息泄露的担忧被明确列为设计需求，推动 **on‑device AI** 与 **隐私标记** 的研究。  

---

### 2.2 AI 在教育、评估与情感学习  

| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **[6] If You Had to Pitch Your Ideal Software — Evaluating Large Language Models to Support User Scenario Writing for UX Experts and Laypersons** | ① 通过 LLM 辅助写作，让 **非专业 UX** 用户产生结构化、清晰的 **user scenario**；② 对比 **UX 专家** 与 **新手** 两组在有无 LLM 帮助下的表现。 | - LLM 充当 **写作助理**，提供 **结构化建议** 与 **受众导向** 文本。 | 60 名参与者（30 专家、30 新手）在实验室完成写作任务，评估指标包括 **结构性、清晰度、受众适配度**。 |
| **[7] The Impact of AI on Educational Assessment: A Framework for Constructive Alignment** | ① 提出基于 **Constructive Alignment (CA)** 与 **Bloom’s taxonomy** 的理论框架，解释 AI 对不同认知层级（记忆、理解、分析…）的影响；② 针对 **AI 使用许可** 的形成性/总结性评估提供 **结构化指南**；③ 强调教师对 AI 能力的认知偏差会导致 **评估策略差异**。 | - 将 **AI 影响** 融入教育评价的 **层次模型**，并提出 **校级/系级政策** 建议。 | 通过文献回顾与教师访谈，归纳 **教师对 AI 许可** 的态度分布。 |
| **[12] Designing an Adaptive Storytelling Platform to Promote Civic Education in Politically Polarized Learning Environments** | ① 开发 **AI‑DCS**（AI‑mediated Digital Civic Storytelling）平台，利用 **GPT‑4** 实时调节叙事语调；② 通过 **面部情绪识别** 与 **注意力追踪** 获取用户情感/注意状态，进而进行 **情感自适应** 故事呈现；③ 通过 **设计性研究 (DBR)** 验证平台在 **转化视角、降低情感极化** 上的潜力。 | - 结合 **affective computing**（情感计算）与 **large‑language‑model driven narrative generation**；- 引入 **transportation**、**identification**、**interaction** 三大叙事机制。 | 在中学/高校课堂进行原型迭代实验，收集情绪、注意力以及观点变化的定量/定性数据。 |
| **[17] When Kids Mode Isn't For Kids: Investigating TikTok's "Under 13 Experience"** | ① 提出 **系统审计方法**，包括数据抓取、视频内容标注与 **COPPA** 合规性评估；② 发现 **83%** 的 Kids Mode “为你推荐” 视频并非儿童导向，且存在不当内容；③ 归纳平台缺失 **家长控制** 与 **无障碍设置**。 | - 将 **平台审计** 与 **儿童隐私法规**（COPPA）相结合；- 建立 **内容分类模型** 评估儿童导向度。 | 对美国 TikTok Kids Mode 进行一次性抽样审计，分析 **视频标签**、**内容偏差** 与 **安全特性**。 |

**趋势解读**  
- **LLM 成为创意与教学辅助工具**：从 **需求分析**（user scenario）到 **情感化故事生成**，LLM 已逐步渗透教学设计与课堂互动。  
- **AI 对评估公平性的系统性审视**：教育评估框架正被 **AI 能力** 与 **学习目标层级** 重新对齐，促使高校制定 **AI 使用政策**。  
- **平台监管的技术化**：针对 **儿童内容** 的审计方法示范了学术界对 **监管科技**（RegTech）的介入。  

---

### 2.3 认知/脑机接口的可移动化  

| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **[3] Neuro‑Informed Joint Learning Enhances Cognitive Workload Decoding in Portable BCIs** | ① 提出 **MuseCogNet**：在 **Muse** 头带上实现 **自监督重建损失（average pooling）** 与 **监督交叉熵** 的联合学习框架；② 在公开 Muse 数据集上 **显著超越** 现有基准。 | - **自监督重建** 捕获 EEG 的神经生理模式；- **联合学习** 类比 **自下而上 + 自上而下注意力**。 | 使用公开的 **Muse EEG 数据集**（多任务认知负荷实验），对比 SOTA 方法的 **解码准确率**。 |
| **[18] EEG‑Based Auditory BCI for Communication in a Completely Locked‑In Patient Using Volitional Frequency Band Modulation** | ① 首次在 **CLIS**（完全锁定）患者身上展示 **非侵入性 EEG Auditory BCI** 能实现 “是/否” 自主回答；② 患者通过 **alpha / beta** 频段功率的意图调制，配合 **实时听觉反馈** 完成任务；③ 多次在线会话中，患者在 **特定任务**（assistive 问题）上表现 **显著高于随机**，最终一次达到 **满分**。 | - **频段调制**（volitional modulation）作为指令通道；- **听觉反馈** 形成闭环控制。 | 在同一 CLIS 患者身上进行 **数轮线上会话**，分别测试 **常识问答** 与 **助残需求** 两类问题的准确率。 |

**趋势解读**  
- **自监督学习为便携 BCI 提升鲁棒性**：利用大量未标注的 EEG 数据捕获通用神经模式，缓解 **信号漂移** 与 **噪声** 问题。  
- **从实验室走向临床**：即使在极端残疾（CLIS）状态，仍可通过 **低频调制** 与 **听觉闭环** 实现基本沟通，预示着 **非侵入式 BCI** 的临床可行性。  

---

### 2.4 AI‑增强决策自主性与伦理  

| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **[9] Autonomy by Design: Preserving Human Autonomy in AI Decision‑Support** | ① 阐释 **domain‑specific autonomy**（技能域内的自主性）两大要素：**skilled competence** 与 **authentic value‑formation**；② 通过 **医疗、金融、教育** 案例分析 AI 如何侵蚀上述要素；③ 提出 **设计模式**：角色规范、**defeater mechanisms**（失败指示器）、**reflective practice 支持**。 | - 将 **socio‑technical design** 与 **价值‑形成理论** 结合形成 **autonomy‑preserving framework**。 | 文献综述 + 案例研究，提供 **可操作的设计指南**。 |
| **[8] Email as the Interface to Generative AI Models: Seamless Administrative Automation** | ① 构建 **email‑LLM** 框架：邮件正文 → **prompt**，附件 → **OCR + context**；② 自动完成复杂表单填写，平均 **8 s** 完成时间；③ 人类监督下的 **工时降低 3‑4 倍**，**成本下降 64%**。 | - 把 **LLM** 嵌入 **已有企业通信渠道**（邮件），无需改变工作流；- 结合 **OCR** 与 **智能表单映射**。 | 在企业内部实验，评估 **表单填写成功率（16/29）** 与 **成本效益**。 |
| **[5] Interactive Reasoning: Visualizing and Controlling Chain‑of‑Thought Reasoning in Large Language Models** | ① 将 **CoT**（链式思考）以 **层级主题树** 的方式可视化，并提供 **用户编辑**（删、增、改）功能；② 在 **Hippo** 决策辅助原型中进行 **用户研究（16 人）**，结果显示用户能够快速识别错误并引导模型生成更符合需求的答案。 | - **Human‑in‑the‑loop** 交互设计，赋予用户 **实时审查、干预** LLM 推理过程的能力。 | 实验评估 **错误识别速率、生成质量提升**。 |
| **[15] User Concerns Regarding Social Robots for Mood Regulation: A Case Study on the "Sunday Blues"** | ① 通过 **speculative robot (Mora)** 与 **co‑constructing stories** 方法，收集 **15 位参与者** 对社交机器人在日常情绪调节（如周日情绪低落）的期待与担忧；② 归纳出 **同理心、干预有效性、伦理边界** 三大设计维度。 | - 采用 **情境化原型（视频） + 叙事共创** 探索用户感知。 | 质性分析得到 **设计考量列表**，为后续 HRI 研究提供指引。 |

**趋势解读**  
- **“AI 透明化、可干预化”** 正在从模型内部（CoT 可视化）向用户交互层面延伸，以维护 **domain‑specific autonomy**。  
- **工作流嵌入式 AI**（邮件）显示出 **低门槛、成本效益** 的企业落地路径，预示着 **生成式 AI** 将成为 **日常办公工具** 的后端驱动。  
- **情感机器人** 的伦理与接受度调查表明，技术研发必须同步进行 **用户价值观审查** 与 **隐私保护**。  

---

### 2.5 沉浸式 XR、可视化与数字双胞胎  

| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **[4] Immersive Technologies in Training and Healthcare: From Space Missions to Psychophysiological Research** | ① 综述 VR/AR/XR 在 **临床心理、太空训练、医学教育** 中的
