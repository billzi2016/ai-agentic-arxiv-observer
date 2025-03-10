# 2025-03-06 · cs.HC · Part 1/1

> 论文数：16 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑03‑06 cs.HC（Human‑Centric Computing）每日研究动态报告  

**数据来源**：当日 arXiv cs.HC 类别下共 16 篇论文的标题与摘要。  

**报告原则**  
1. 仅依据摘要原文阐述，严禁捏造信息。  
2. 专有名词、模型、数据集、系统名称等保留英文原词（不译）。  
3. 结构化呈现：热点方向 → 代表性工作 → 新颖方法 → 趋势与关注点 → 论文逐篇概览（按主题分组）。  
4. 兼顾科研人员与非专业读者的理解需求，提供科普式解释。  

---

## Ⅰ. 当日热点方向概览

| 方向 | 关键关键词 | 共现论文数 | 研究侧重点 |
|------|-----------|------------|------------|
| **AR/VR 与安全/舒适** | Augmented Reality, Head‑Mounted Display, cybersickness, postural alignment | 3（[1],[6],[13]） | 评估沉浸式硬件对作业安全、用户舒适及健康的影响，探索安全机制或姿势干预的缓解手段。 |
| **生成式交互界面** | Generative UI, task‑driven data model, multimodal interaction, LLM agents | 4（[2],[4],[5],[14]） | 通过自然语言或可视化操作让界面自适应用户任务，降低认知负荷，提升可定制性与可解释性。 |
| **人‑AI 共创与协作模型** | compositional structures, AI‑infused workflow, trust, competence, autonomy | 3（[3],[9],[15]） | 设计能让使用者在控制感与创新空间中共创内容，或研究人对智能体（机器人、自动驾驶车）的信任形成机制。 |
| **AI 在教育/学习中的渗透** | Generative AI adoption, pedagogical agents, STEAM for VI, neurofeedback | 4（[12],[13],[14],[16]） | 调查学生对生成式 AI 的使用行为，或构建针对特殊群体（教师、视障学生、ASD 儿童）的 AI‑增强学习工具。 |
| **AI‑驱动社会决策与安全** | Hackathon creativity, secure software for SMEs, driver perceived‑risk, conversational nudging | 4（[7],[8],[10],[11]） | 利用大模型或深度学习提升创意评估、软件安全可视化、驾驶风险感知或对话式助推效能。 |

> **整体趋势**：在“以人为中心的智能系统”框架下，**生成式 AI 与沉浸式技术的安全/可用性评估**成为跨领域共通议题；同时，**可解释、可交互的 UI 设计**与**信任机制**获得大量关注，显示学术界正努力把强大的生成能力落地到安全、教育、协作等实际情境中。

---

##Ⅱ. 代表性工作及其核心贡献（按主题划分）

### 1. AR/VR 安全与舒适  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **[1] “Analyzing the Impact of Augmented Reality Head‑Mounted Displays on Workers' Safety and Situational Awareness in Hazardous Industrial Settings”** | 首次在真实工业仿真环境中对 **AR‑HMD** 的安全与情境感知影响进行客观、主观双维度评估。 | 采用 **Trimble XR10 (HoloLens 2)**、**RealWear Navigator 520** 与 **Google Pixel 6** 三种设备对比；布置多点传感器捕捉碰撞、跨越油渍等安全行为。 | 60 名参与者；统计显示 XR10 在头部、膝部碰撞次数最高，且感知安全、舒适度、可用性均显著下降。结论：当前 AR‑HMD 在危险工业场景仍缺乏安全防护机制。 |
| **[6] “Just Roll with It: Exploring the Mitigating Effects of Postural Alignment on Vection‑Induced Cybersickness in Virtual Reality Over Time”** | 提出 **姿势前馈（postural alignment）** 作为自然的 **VR 恶心（cybersickness）** 缓解手段，并量化其时效性。 | 二次分析已有实验数据，使用 **Cumulative Link Mixed Model (CLMM)** 评估 **躯干滚转** 与 **虚拟轨迹** 的对齐程度对恶心评分的影响。 | 发现躯干滚转与轨迹不对齐每增加 1°，出现更高恶心评分的几率提升 5%；每额外一分钟沉浸恶心几率提升 11%，但长期暴露出现 75% 的适应性降低。提出“实时姿势反馈”作为未来设计方向。 |
| **[13] “Eggly: Designing Mobile Augmented Reality Neurofeedback Training Games for Children with Autism Spectrum Disorder”** | 将 **移动端 AR** 与 **脑电（EEG）神经反馈** 结合，打造面向 **ASD 儿童** 的游戏化训练系统。 | 采用消费级 **EEG 头带** + 平板，利用 **AR** 进行情境叙事与个性化反馈；十个月的迭代设计并在特教中心进行单次与三周多次实验。 | 5 名儿童参与；量化指标显示注意力与社交互动提升，定性访谈验证了沉浸感与学习动力。提供了 **AR+Neurofeedback** 在临床之外的可扩展路径。 |

> **共性**：三篇工作均围绕 **“沉浸式技术的安全/健康影响”** 进行实证评估，并强调**安全感知机制**或**实时适配**在未来产品化中的必然性。

### 2. 生成式界面与多模态交互  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **[2] “Generative and Malleable User Interfaces with Generative and Evolving Task‑Driven Data Model”** | 引入 **任务驱动数据模型（task‑driven data model）** 作为 UI 生成的底层结构，使最终用户可通过自然语言直接编辑界面。 | AI 解析用户提示，自动生成数据模型 → 映射到 UI 规范 → 生成 UI；后续用户可用自然语言或直接操作修改模型，实现 **“可塑”** UI。 | 技术评估展示模型‑UI映射可行性；用户研究表明非技术用户能够在几分钟内完成复杂界面定制。 |
| **[4] “InterChat: Enhancing Generative Visual Analytics using Multimodal Interactions”** | 用 **多模态（语言+直接操作）** 交互桥接 **LLM** 与可视化生成，提升 **复杂分析任务** 的准确性与效率。 | 设计了 **多 LLM Agent** 体系：意图推断、可视化生成、上下文链接；实现 **Prompt Engineering** + 可视化元素拖拽的协同工作流。 | 两个使用场景、用户实验（n≈30）以及专家访谈显示，任务完成时间平均缩短 28%，分析准确率提升 22%。 |
| **[5] “Organize, Then Vote: Exploring Cognitive Load in Quadratic Survey Interfaces”** | 提出 **“组织‑再投票（organize‑then‑vote）”** 两阶段交互，显著降低 **Quadratic Survey (QS)** 的认知负荷。 | 在界面上先让受访者对选项进行分组/排序（组织），随后进行投票；对比传统文字式 QS，记录时间、编辑距离等指标。 | 2×2 实验（短 6 项 vs 长 24 项），结果显示两阶段界面在长 QS 上 **时间/项** 增长，却 **编辑距离** 明显下降，表明用户对偏好构建更深入。 |
| **[14] “Bridging the AI Adoption Gap: Designing an Interactive Pedagogical Agent for Higher Education Instructors”** | 通过 **人本化设计** 与 **LLM**，打造面向 **高校教师** 的交互式教学助理，聚焦 **信任建立** 与 **使用灵活度**。 | 访谈 5 位教学专家 → 参与式设计 10 位专家 → 故事板 + LLM 生成教学建议的质量评估；强调 **社交透明度** 与 **可调交互深度**。 | 通过专家评审发现，AI‑保守的教师更看重系统可见的同伴使用案例；建议加入教学经验自适应的建议生成机制。 |

> **共性**：四篇论文均把 **生成式 AI** 与 **人机交互** 结合，用 **可解释/可调** 的方式降低用户认知成本、提升可用性；同时，**自然语言** 仍是主要交互入口，但配合 **可视化直接操作** 或 **任务模型** 能显著提升精度。

### 3. 人‑AI 共创、信任与行为模型  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **[3] “Compositional Structures as Substrates for Human‑AI Co‑creation Environment”** | 提出 **“组合结构（compositional structures）”** 作为 **Human‑AI 共创平台** 的底层组织方式，并在视频共创案例中验证其有效性。 | 设计框架：将内容要素组织成层次化结构 → 在结构内部/跨结构注入 AI 生成模块 → 支持 **探索‑计划‑迭代‑控制‑检视** 全流程。 | 视频共创原型用户实验显示，参与者对 AI 生成的可视化控制感更强，能够保持创意方向并实现灵活的协同工作流。 |
| **[9] “The Role of Robot Competence, Autonomy, and Personality on Trust Formation in Human‑Robot Interaction”** | 细化 **机器人信任** 为 **认知（cognitive）** 与 **情感（affective）** 两维，并考察 **能力、自治、人格** 对信任及**任务委派** 的影响。 | 任务导向的 HRI 实验；使用统计模型检验 **competence → trust**（全维度）以及 **personality → affective trust** 的路径；自治层面起调节作用。 | 实验证明：**机器人能力** 是提升 **认知、情感、行为** 信任的关键；**人格** 仅影响情感信任；认知信任对 **任务委派** 有显著正向影响。 |
| **[15] “Enhancing Autonomous Vehicle‑Pedestrian Interaction in Shared Spaces: The Impact of Intended Path‑Projection”** | 开发 **PaveFlow** —— 在地面实时投射 **AV 预期行驶路径** 的外部 HMI（eHMI），为行人提供连续的空间信息而非二元信号。 | VR 实验（N=18）对比 **单车/多车** 场景下的 **PaveFlow** 与基线（无投影）两组；测量感知安全、信任、工作负荷、用户体验。 | 结果显示 **PaveFlow** 显著提升感知安全、信任与体验，且降低认知工作负荷；在多车情境下仍保持优势，说明路径投影提升了 **eHMI 透明度**。 |

> **共性**：这些工作关注 **“AI/机器人行为的可解释性与可预测性”**，通过 **结构化信息**（组合结构、路径投影）或 **属性调节**（能力、人格、自治）提升人类对系统的 **信任感** 与 **行为决策**。

### 4. AI 在教育、创意与安全决策中的应用  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **[7] “How Do Hackathons Foster Creativity? Towards AI Collaborative Evaluation of Creativity at Scale”** | 首次在 **19 万+** Hackathon 项目中量化 **创意**（usefulness & novelty），并探索 **LLM** 辅助的大规模创意评估方法。 | 通过文本特征 + LLM 评分生成 **创意指标**；分析参与者特征、协作模式、赛事设置对创意产出的影响。 | 实证发现：团队多样性、任务难度、导师介入等因素显著提升创意水平；提出对组织者的设计建议。 |
| **[8] “No Silver Bullet: Towards Demonstrating Secure Software Development for Danish SMEs in a B2B Model”** | 通过 **半结构化访谈 + 研讨会**，总结 **SME** 在 B2B 场景中展示安全合规的五类途径：**Certification、Report、Questionnaire、Interactive Session、Social Proof**。 | 案例驱动的需求收集，提出每类方法的优势、局限与组合潜力；识别“单一方案难以满足所有需求”。 | 16 家 SME 访谈 + 6 场工作坊，形成实务指南，呼吁后续研究聚焦 **方法组合效能**。 |
| **[10] “Research on a Driver's Perceived Risk Prediction Model Considering Traffic Scene Interaction”** | 提出 **深度学习感知风险网络**，结合 **驾驶员个体特征** 与 **交通场景交互**，实现 **感知风险** 的精准预测。 | 网络输入：驾驶员属性 + 车体运动；利用 **交互图卷积** 捕获周围参与者的相互影响；加入 **个性化模型** 细化预测。 | 视频标注实验显示相较于最新基线提升 **10%** 精度；验证了交互信息对感知风险的重要性。 |
| **[11] “The Influence of Prior Discourse on Conversational Agent‑Driven Decision‑Making”** | 研究 **对话式 nudging** 中 **先前任务复杂度** 对后续决策偏差的调节作用。 | 2 组实验（简单 vs 复杂前置任务），共 756 名被试；情境复现 **Samuelson** 的默认效应实验。 | 复杂前置任务整体上削弱 nudging 效果，仅在 1 项显著，但趋势验证了“认知负荷对说服力的削弱”。 |
| **[12] “Assessing Student Adoption of Generative Artificial Intelligence across Engineering Education from 2023 to 2024”** | 通过两轮大规模问卷（2023 n=601，2024 n=862），描绘 **工程学生对 GenAI** 的使用动机、伦理担忧、感知利弊及对未来“毁灭”概率的两极分布。 | 统计分析显示采用率显著上升；学生主要用于 **理解概念、提升作业质量、保持技术前沿**；伦理关注集中在 **隐私、学术诚信、社会影响**。 | 结果提示教育机构需在 **规范与创新之间** 建立平衡，特别是针对 **极化的社会观**（好坏并存的观点）。 |
| **[16] “Inclusive STEAM Education: A Framework for Teaching Coding and Robotics to Students with Visual Impairment Using Advanced Computer Vision”** | 构建 **AVR + CLIP + SLAM** 的三层感知链路，使视障学生能够通过 **音频空间提示** 进行 **机器人编程与路径求解**。 | CLIP 将全景摄像画面转化为文字描述 → 生成空间音频；学生语音指令经过 CLIP 细化；机器人摄像头实时 SLAM 反馈。 | 框架在 **maze‑solving** 场景下实现闭环学习，可推广至更广泛的 STEAM 项目，展示 **计算机视觉在特教中的潜力**。 |

> **共性**：这些工作聚焦 **AI 在实际人类决策、创意产出与学习过程中的渗透**，强调 **可解释性、伦理考量以及定制化（个人化、场景化）** 的必要性。

---

##Ⅲ. 新颖方法与技术亮点

| 方法/技术 | 出现论文 | 创新点 | 潜在延
