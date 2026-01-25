# 2026-01-21 · cs.HC · Part 1/1

> 论文数：30 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑21 cs.HC（人机交互）每日研究动态报告**  
（共 30 篇论文，全部基于摘要信息撰写，未加入任何推测）

---

## Ⅰ. 当日研究热点概览

| 主题 | 关注的核心问题 | 关键技术 / 方法 | 代表性论文（编号） |
|------|----------------|------------------|-------------------|
| 沉浸式环境的感知与交互 | 如何在复杂视觉场景中提升用户对变化的检测、降低误操作 | 预注意特征、眼动/凝视异常检测、时间卷积网络 (TCN) 自动编码器 | 1、15 |
| 可解释/增强现实的人机协作 | 让机器人、智能助理的能力与限制对用户透明，并支持混合主动/被动指令 | AR 可视化、Vision‑Language Model、CoT 推理、XAI | 3、4、5、6、7 |
| 健康/福祉数字化助理 | 从单纯指标展示转向自我反思、情感支持、实时学习反馈 | 交互式 AI 伴侣、情绪友好 UI、LLM 多模态反馈、心理学流程模型 | 4、7、18、20、23、30 |
| LLM 与可视化/工具调用 | 用自然语言驱动可视化创建、跨语言工具调用、评估度量体系 | NL2VIS、VegaChat、Spec Score / Vision Score、International Tool‑Calling (ITC) 数据集 | 10、19、28 |
| 决策支持与供应链/公共服务 | 把多方利益、游戏博弈、动态网络嵌入到可视化仿真中，提供透明解释 | LLM‑驱动多智能体仿真、CoT + XAI、LocalLLM/BERTopic 在社工案例中的探索 | 2、12、16 |
| 可访问性与多模态交互 | 为聋哑、肢体受限或需要免手操作的用户提供等效或更佳交互路径 | LLM‑增强触摸界面、眼动/头部对齐交互、异常检测 | 11、15、17 |
| 伦理、安全、可信赖的 AI 交互 | 从偏见、隐私、可信度到系统化检查清单，构建“负责任 AI”框架 | 角色‑基准模型、双向同理心、检查清单、Incentive‑Tuning 框架 | 5、14、20、21、22 |
| 研究方法、评估与工具 | 为人机交互研究提供系统化的实验激励、协同分析、文献检索工作流 | Incentive‑Tuning、Reflexis、ARC、WebSeek、XInsight‑Bench | 12、13、22、27、29、30 |

> **简要解读**：本日的论文群围绕「**交互透明度**」和「**人‑AI 共创**」两大核心趋势展开。无论是沉浸式 VR、增强现实、还是基于 LLM 的聊天/可视化系统，作者们均在 **提升用户知觉、降低认知负荷、提供可解释反馈** 方面做了大量探索；与此同时，对 **伦理安全、跨文化可用性** 与 **系统化评估方法** 的关注也在快速增长。

---

## Ⅱ. 方向细分与代表性工作

### 1️⃣ 沉浸式感知与交互（VR、凝视）

| 编号 | 论文标题 | 主要贡献与方法 | 实验对象 / 场景 | 亮点对比 |
|------|----------|----------------|----------------|----------|
| **1** | *Evaluating Preattentive Features for Detecting Changes in Virtual Environments* | 通过实验验证 **pre‑attentive（预注意）特征**（颜色、形状、空间孤立度）对 **VR 变化检测** 的促进作用。 | 30 名参与者在 3D VR 场景中完成 change‑detection 任务。 | 发现 **空间孤立** 能显著提升检测率，提供 **VR 设计指南**（如把关键对象置于感知上孤立的位置）。 |
| **15** | *A Real-Time Error Prevention System for Gaze-Based Interaction in Virtual Reality Based on Anomaly Detection* | 引入 **Temporal Convolutional Network AutoEncoder (TCNAE)** 对凝视轨迹进行 **异常检测**，实时阻断误选。 | 41 名用户在 VR 视觉搜索任务中使用三种凝视交互（dwell、头部‑凝视对齐、点头）。 | 错误率最高下降 95%（dwell），并通过主观评价证明系统不干扰自然交互；对点头交互个体差异提示 **自适应** 的必要性。 |

**共性**：两篇均聚焦 **感知负荷** 与 **错误率**，通过 **低层视觉特征** 或 **时序模型** 提升交互安全。  
**差异**：1 关注 **视觉设计原则**（前端），15 则提供 **后端实时纠错** 手段。二者可组合：先用预注意特征排布关键对象，再利用异常检测捕捉意外凝视。

---

### 2️⃣ 可解释/增强现实的人机协作

| 编号 | 论文标题 | 关键技术 | 场景与用户 | 创新点 |
|------|----------|----------|------------|--------|
| **3** | *Explainable OOHRI: Communicating Robot Capabilities and Limitations as Augmented Reality Affordances* | Vision‑Language Model 编码对象属性 → AR 叠加 **signifiers / radial menus / color coding / explanation tags** | 物理机器人执行 pick‑and‑place 与高层指令 | 实时生成 **对象‑导向解释**，提升用户对机器人限制的 **心智模型**；用户实验显示指令准确率提升。 |
| **4** | *Designing KRIYA: An AI Companion for Wellbeing Self‑Reflection* | 多模态对话框架（Comfort Zone, Detective Mode, What‑If Planning） | 大学生使用虚拟健康数据进行自我反思 | 将 AI 伴侣定位为 **共解释（co‑interpretive）** 而非单向提醒，强调 **透明度、情感支持、好奇心**。 |
| **5** | *Seeing to Think? How Source Transparency Design Shapes Interactive Information Seeking and Evaluation in Conversational AI* | 四种 **source‑presentation UI**（Collapsible, Hover Card, Footer, Aligned Sidebar） | 372 名用户完成信息检索任务 | 通过实验发现 **Hover Card** 支持即时核查，**Sidebar** 在信息过载下提升批判性思维；提供 **设计权衡**（流畅 vs 反思）。 |
| **6** | *DesignBridge: Bridging Designer Expertise and User Preferences through AI‑Enhanced Co‑Design for Fashion* | 多平台交互系统，AI 分析用户偏好 → 设计师可视化整合 | 时装设计师与普通用户共同创作 | 通过三阶段流程（框架‑偏好‑融合）提升 **用户偏好收集效率** 与 **设计师创意保留**。 |
| **7** | *MIND: Empowering Mental Health Clinicians with Multimodal Data Insights through a Narrative Dashboard* | LLM‑驱动 **Narrative Dashboard**，将多模态数据（可穿戴、问卷、临床笔记）转化为 **自然语言叙述 + 图表** | 5 位精神科医生（N=16）进行临床决策 | 实验表明 **隐蔽信息** 更易被捕捉，决策支持显著提升（p<.001）。 |

**共性**：所有工作都在 **“让 AI / 系统行为对人类透明”** 的目标上做了具体实现——通过视觉符号、自然语言叙事或交互式 UI，让用户/专业人员在 **认知负荷可控** 的情况下获得系统能力的清晰认识。  
**差异**：3 侧重 **机器人-AR 融合**；4、7 把 **AI 解释** 与 **情感/临床** 场景结合；5 关注 **对话式检索的源信息呈现**；6 引入 **共创设计工作流**，强调 **专业创意 + 大众偏好** 的平衡。

---

### 3️⃣ 健康/福祉数字化助理与心理支持

| 编号 | 论文标题 | 系统/方法 | 目标用户 | 主要实验发现 |
|------|----------|-----------|----------|---------------|
| **4** | KRIYA | AI 伴侣 + 交互式探究模式 | 大学生（自我健康数据） | 交互让用户从 **“绩效”** 转向 **“解释”**，提升自我同情与信任感。 |
| **7** | MIND | LLM‑Narrative Dashboard | 精神健康临床医生 | 提升“隐藏信息”发现率（显著）并帮助决策（p=.004）。 |
| **18** | *LLM‑based Multimodal Feedback Produces Equivalent Learning and Better Student Perceptions than Educator Feedback* | 实时 AI 多模态反馈（文字 + 相关幻灯片 + 语音） | 大规模线上学习者 | 学习效果与教师反馈等同；学生对 **清晰度、动机、满意度** 评价更高。 |
| **20** | *A Checklist for Trustworthy, Safe, and User‑Friendly Mental Health Chatbots* | 文献综述 + 操作性 **checklist** | 心理健康聊天机器人开发者 | 提供 **安全、伦理、可审计** 的开发/审计框架。 |
| **23** | *Cloning the Self for Mental Well‑Being* | 设计框架（自我克隆聊天机器人） | 心理健康专业人员与普通用户 | 提出 **目标‑人格‑关系** 三维设计；指出 **身份混淆、负向强化** 风险。 |
| **30** | *XInsight: Integrative Stage‑Consistent Psychological Counseling Support Agents for Digital Well‑Being* | 多代理架构（Exploration / Routing / Therapeutic / Consolidation）+ **XInsight‑Bench** 评估 | 在线心理咨询用户 | 与传统多代理系统相比，在 **疗程一致性、跨疗法融合、可解释性** 方面表现更佳。 |

**共性**：所有论文均把 **“AI 不是单向信息提供者，而是协作伙伴”** 作为核心设计原则，利用 **自然语言、可视化、情境化交互** 让用户（患者、学生、医生）形成更完整的心理/学习模型。  
**差异**：4、23 探索 **自我反思/自我克隆** 的新颖交互模式；7、30 则聚焦 **专业临床/咨询** 场景；18 关注 **教育评估** 与 **多模态反馈**；20 通过 **检查清单** 为整个生态提供安全底线。

---

### 4️⃣ LLM 与可视化 / 多语言工具调用

| 编号 | 论文标题 | 关键技术 | 评估对象 | 主要发现 |
|------|----------|----------|----------|----------|
| **10** | *State of the Art of LLM‑Enabled Interaction with Visualization* | 系统性 **PRISMA** 综述，六维分类框架 | 48 篇文献 | 确定 **LLM 在数据查询、变换、生成、解释、导航** 中的角色；指出 **空间推理、上下文 grounding** 是当前瓶颈。 |
| **19** | *VegaChat: A Robust Framework for LLM‑Based Chart Generation and Assessment* | **Spec Score**（规则式）+ **Vision Score**（多模态 LLM）评估 | NLV Corpus 与 ChartLLM 子集 | 生成几乎无无效图；两种评分与人工判断相关度均 >0.6，提供 **跨库评估基准**。 |
| **28** | *Enhancing Tool Calling in LLMs with the International Tool Calling Dataset* | **ITC**：3 571 APIs、17 540 任务、20 类别、40 国 | 多模型（开源/闭源）在跨语言、跨工具情境下的表现 | 跨语言任务显著落后；微调 ITC 可显著提升 **非英语** 与 **跨域** 泛化能力。 |
| **13** | *Facilitating Proactive and Reactive Guidance for Decision Making on the Web: A Design Probe with WebSeek* | 浏览器插件 + 双向 AI（主动建议 + 被动响应） + Canvas 数据画布 | 15 位用户进行网页信息抽取 & 可视化 | 用户渴望 **透明度** 与 **控制**，验证了 **混合主动‑被动** 的交互模式可行。 |
| **27** | *From Toil to Thought: Designing for Strategic Exploration and Responsible AI in Systematic Literature Reviews* | **ARC**：多库集成、迭代可视化、可审计 AI 辅助筛选 | 8 位研究者完成 SLR 任务 | 显著降低 **认知负荷**，提升 **探索性思考** 与 **AI 透明度**。 |

**共性**：这些工作把 **LLM 从“语言生成”升级为“多模态交互与工具桥梁”**，并提供 **评估基准**（VegaChat、ITC）以及 **系统化工作流**（ARC、WebSeek），帮助社区统一 **效果测评** 与 **实验方法**。  
**差异**：10 为宏观综述，提供研究地图；19 聚焦 **可视化生成质量度量**；28 为 **跨语言、跨工具调用** 的基准；13、27 则构建 **实际交互原型** 并验证用户需求。

---

### 5️⃣ 决策支持系统（供应链、公共服务、激励设计）

| 编号 | 论文标题 | 目标系统 | 核心技术 | 实验/案例 |
|------|----------|----------|----------|----------|
| **2** | *SCSimulator: An Exploratory Visual Analytics Framework for Partner Selection in Supply Chains through LLM‑driven Multi‑Agent Simulation* | 供应链合作伙伴选择 | LLM‑驱动 **Multi‑Agent Simulation** + **CoT + XAI** 解释 | 与行业专家 co‑design，用户实验显示系统可提升 **决策透明度** 与 **交互可用性**。 |
| **12** | *Incentive‑Tuning: Understanding and Designing Incentives for Empirical Human‑AI Decision‑Making Studies* | 人机合作实验的激励设计 | 主题性文献综述 → **Incentive‑Tuning 框架** | 提炼激励组成要素、操作建议，帮助研究者提升实验 **行为有效性** 与 **可复现性**。 |
| **16** | *The Promises and Perils of using LLMs for Effective Public Services* | 儿童福利（CW）案件进度监控 | **LocalLLM**
