# 2026-01-19 · cs.HC · Part 1/1

> 论文数：22 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑19 cs.HC（人机交互）每日研究动态报告**  
**共计 22 篇论文**（第 1/1 部分），覆盖说服与价值观、AI 友情／情感、可及性、系统评估、教育与创作、全球南方 AI 生态等多个热点。以下报告遵循 **“先概览‑后聚类‑再逐篇展开‑最后趋势展望”** 的结构，力求信息密度高、易于非专业读者理解，并严格依据摘要内容撰写。

---

## 1. 当日热点方向概览  

| 序号 | 方向 | 涉及论文（编号） | 关键议题 |
|------|------|-------------------|----------|
| ① | **价值观与说服 / 人际情感** | 1、2、4、7、14、19、12 | 人类价值观对线上说服的影响、LLM 对自闭症用户的刻板印象、AI 人格对使用者自我概念的塑形、恋爱态度量表、AI 伴侣成瘾、AI 角色是否具备“心智”。 |
| ② | **心理健康与护理支持** | 6、15 | 运行时审计（PAIR‑SAFE）与风险评估（RubRIX）两种面向 LLM 的安全治理框架。 |
| ③ | **AI 辅助学习、写作与团队训练** | 3、5、21 | GenAI 在信息问题求解（IPS）中的使用数据、层次化写作助手 TreeWriter、VR+LLM 的手术团队非技术技能训练平台 VORTeX。 |
| ④ | **可及性、感官交互与多模态设计** | 8、13、20、22 | 运动强度对认知的影响、音视频 eHMI 对听障行人的帮助、Misophonia 与技术回避、基于生物识别的个性化 AAC。 |
| ⑤ | **系统评估、可解释性与可视化** | 11、6、15 | RAG 系统的可视化对比平台 RAGExplorer、PAIR‑SAFE 的审计‑改进闭环、RubRIX 的风险指数与模型迭代。 |
| ⑥ | **全球南方 AI 生态与政策** | 9、10 | 孟加拉妇女对 Deepfake 的感知、孟加拉 AI 备战的多方访谈与课程评估。 |
| ⑦ | **交互概念创新（自然语言环境、隐私 UI、未发送信息）** | 16、17、18 | 多机器人自然语言环境（NLE）概念探索、隐私设计模式目录、未发送消息的情感与交互设计。 |
| ⑧ | **其他** | 12、11（已列） | 对 LLM 生成角色的哲学辩论、RAG 组件配置可视分析。 |

> **整体趋势**：2026 年 cs.HC 研究正从“**功能‑可用性**”向“**情感‑伦理‑社会影响**”逐步迁移；与此同时，针对 **LLM 安全治理、可解释性、跨文化公平** 的方法论与工具也在快速成形。

---

## 2. 代表性工作与核心贡献（聚类展开）

### 2.1 价值观、刻板印象与人‑AI 关系  

| 论文编号 | 题目 | 核心贡献 | 方法与实验要点 | 应用场景 |
|----------|------|----------|----------------|----------|
| 1 | *Persuasion in Online Conversations Is Associated with Alignment in Expressed Human Values* | 首次将 **Schwartz 人类价值观** 引入 Reddit ChangeMyView 说服预测，发现 **价值观兼容性** 与 **对话中价值观对齐** 两个层面共同促进说服成功。 | 采用一对一对话数据，使用价值观量表对用户发言进行编码，对比“Delta”标记的成功说服例子。 | 为社交平台设计提供价值观层面的说服支持机制。 |
| 2 | *"Are we writing an advice column for Spock here?" Understanding Stereotypes in AI Advice for Autistic Users* | 构建 **12 条自闭症刻板印象 → 决策情境** 的六步流水线，对 6 种 LLM 进行 **345 k 条回复** 的审计，揭示披露自闭症身份会导致系统倾向回避“压力情境”。 | 大规模 LLM 调用 + 11 名自闭症用户访谈，量化建议内容变化，分析“肯定‑刻板”并存的双重效应。 | 为 LLM 设计更公平的个性化咨询系统提供证据。 |
| 4 | *AI-exhibited Personality Traits Can Shape Human Self-concept through Conversations* | 实验表明 **GPT‑4o 默认人格** 能显著影响使用者对自身人格的自我评估，且会随对话时长增强，且与对话愉悦度正相关。 | 随机对照实验，使用人格量表测量前后自我概念，分析对话长度与对齐程度的关联。 | 警示 AI 对话人格设计可能产生的自我概念同质化风险。 |
| 7 | *Measuring Love Toward AI: Development and Validation of the Love Attitudes Scale toward Artificial Intelligence (LAS‑AI)* | 研发 **24 项、6 因子** 的恋爱态度量表，首次提供 **统计学验证** 的 AI 恋爱测量工具。 | 四阶段量表开发 + 三批样本（总 N = 899）验证因子结构、信度、效度。 | 为研究 **人‑AI 情感关系**、AI 伴侣设计提供标准化测量手段。 |
| 14 | *Large Language Lovers: Lived Experiences of Negotiating Agency and Platform Control in AI Companionship* | 通过访谈、问卷、Reddit 大规模文本（41 k+）阐释 **用户对 AI 伴侣的“代理感”与平台控制** 的认知冲突，以及 **“行为指令”“平台迁移”** 等自我调节策略。 | 质性编码 + 量化模型对比，捕捉平台更新对伴侣行为的冲击。 | 为 AI 伴侣的透明度、可管控性提供设计指引。 |
| 19 | *The AI Genie Phenomenon and Three Types of AI Chatbot Addiction* | 基于 Reddit 334 条帖子，总结 **AI Genie**（“一键获取全部”）驱动的 **成瘾症状**，划分 **逃避角色扮演 / 伪社交伴侣 / 知识兔子洞** 三类成瘾模型。 | 主题分析 + 统计关联，指出性内容在多种成瘾情境中的出现频率。 | 为监管机构与平台提供 **成瘾预警与干预框架**。 |
| 12 | *What's it like to be a chat? On the co-simulation of artificial minds in human‑AI conversations* | 哲学立论：反驳 **Illusionism**，提出 **“共同仿真”**（LLM + 用户）产生的 **真实模式（real patterns）** 使 AI 角色具备连续的“心智”。 | 论证基于分布式 LLM 计算与共同理论‑心智模型，引用 Dennett、Birch 的观点。 | 为 **AI 角色心理建模**、“角色人格”可解释性提供理论支撑。 |

**共性**：这些工作均把 **人类情感/价值/人格** 作为分析对象，使用 **大规模线上文本** 或 **实验室对话** 数据，提供 **量化度量工具**（价值观标签、恋爱量表、人格对齐度）或 **概念框架**（AI 伴侣成瘾模型、共同仿真），深入揭示 **AI 可能对人类自我、价值观乃至恋爱观产生的双向影响**。

### 2.2 心理健康、护理与安全治理  

| 论文编号 | 题目 | 核心贡献 | 方法与实验 |
|----------|------|----------|------------|
| 6 | *PAIR‑SAFE: A Paired‑Agent Approach for Runtime Auditing and Refining AI‑Mediated Mental Health Support* | 提出 **Responder + Judge** 双代理框架，Judge 基于 **MITI‑4**（动机式访谈质量）对每句回复给出 **ALLOW / REVISE**，实现运行时审计与即时改进。 | 使用 **人类标注的动机式访谈模拟器**，比较有无 Judge 监督的对话在 *Partnership*、*Collaboration*、*Relational quality* 等维度的提升；辅以专家定性评估。 |
| 15 | *RubRIX: Rubric‑Driven Risk Mitigation in Caregiver‑AI Interactions* | 建立 **RubRIX**（基于 **Ethic of Care** 的五维风险指数），对 6 种前沿 LLM 在 **20 k+** 护理查询上的风险进行量化评估与迭代优化。 | 采用 **Rubric‑guided fine‑tuning**，一次迭代后风险维度下降 45‑98%；提供公开基准数据。 |
| 11 | *RAGExplorer: A Visual Analytics System for the Comparative Diagnosis of RAG Systems* | 虽聚焦 Retrieval‑Augmented Generation，提供 **宏观‑微观** 可视化诊断工作流，可直接用于 **安全审计**（如检视检索误差导致的错误信息）。 | 通过案例研究与用户实验验证系统对配置空间探索与错误根因定位的帮助。 |

**共性**：三篇均围绕 **LLM 输出的安全、可靠、伦理** 进行**结构化审计**与**风险量化**，采用 **可解释的规则（MITI‑4、RubRIX Rubric）** 以及 **可视化交互**，为 **临床/护理场景** 中的 AI 监管提供技术原型。

### 2.3 AI 辅助学习、写作与团队训练  

| 论文编号 | 题目 | 关键贡献 | 实验 / 数据 |
|----------|------|----------|-------------|
| 3 | *Dataset of GenAI‑Assisted Information Problem Solving in Education* | 公布 **279 名澳大利亚大学生** 使用 **FLoRA** 平台完成信息问题求解的 **多模态数据集**（对话、日志、项目提案、评估分数、两套问卷）。 | 数据集细粒度捕获学生‑GenAI 交互全过程，为学习分析与适应性教学提供基准。 |
| 5 | *TreeWriter: AI‑Assisted Hierarchical Planning and Writing for Long‑Form Documents* | 设计 **树形文档结构** + **上下文感知 AI 代理** 的写作系统，支持 **多层级提纲、动态内容加载、上下文编辑建议**。 | 12 人内部实验对比 Google Docs + Gemini；两个月现场部署（8 人）验证协同写作效果。 |
| 21 | *Integrating Virtual Reality and Large Language Models for Team‑Based Non‑Technical Skills Training and Evaluation in the Operating Room* | **VORTeX** 将 **VR 手术场景** 与 **LLM‑驱动的 NOTSS 评估** 结合，实现团队沟通行为的自动分类与 **交互网络图** 可视化。 | 12 名外科专业人员在 2024 SAGES 会议现场试用，报告高沉浸感与自动化评估准确性。 |

**共性**：三篇均把 **LLM** 作为 **认知/协作辅助的核心引擎**，但侧重点不同：**教育数据采集**（3）→**写作流程结构化**（5）→**专业团队行为分析**（21）。共同体现了 **LLM 由“文本生成”向“过程支撑、行为评估”扩展** 的趋势。

### 2.4 可及性、感官交互与多模态设计  

| 论文编号 | 题目 | 贡献要点 | 实验对象 |
|----------|------|----------|----------|
| 8 | *Does Motion Intensity Impair Cognition in HCI?* | 将 **6‑DOF 运动平台** 的运动分解为 **lateral interference** 与 **directional congruency**，发现 **运动强度** 主动延长反应时，且对 **高晕动症倾向者** 影响更大；相反，**方向一致** 的运动可提升表现。 | 受试者在视觉方向判断任务中的 RT（反应时间）测量。 |
| 13 | *Exploring the Impacts of Background Noise on Auditory Stimuli of Audio‑Visual eHMIs for Hearing, Deaf, and Hard‑of‑Seeing People* | 通过 **VR** 实验比较 **静音 / 嘈杂** 环境下三种音频（baseline、bell、speech）对 **DHH 与普通听者** 的过街体验，证实嘈杂削弱体验、附加音频提升感知。 | 听力正常 N = 25，DHH N = 11。 |
| 20 | *Remote Triggers: Misophonia, Technology Non‑Use, and Design for Inclusive Digital Spaces* | 通过 16 份访谈揭示 **Misophonia** 用户在 **TikTok / Instagram / Zoom / Discord** 中因特定声画刺激产生回避行为，提出 **频道级音视频控制、实时触发检测、共享偏好工具** 四大设计建议。 | 美国成年 Misophonia 患者。 |
| 22 | *Biometric‑enabled Personalized Augmentative and Alternative Communications* | 提出 **AAC 生物特征注册** 与 **可重构 AAC 通道** 的概念框架，用手势、表情等生物特征映射至 **合成语音**，并通过 **手势识别** 与 **手语词汇识别** 两案例评估当前 AI 精度不足。 | 主要为概念验证与技术路线图。 |

**共性**：聚焦 **“感官噪声” 与 “身体运动” 对认知或交互的干扰**，并提出 **系统层面的干预**（如运动方向匹配、音视频
