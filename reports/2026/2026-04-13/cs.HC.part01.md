# 2026-04-13 · cs.HC · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑04‑13 cs.HC（Human‑Centric Computing）每日研究动态报告**  
（共 19 篇论文，全文基于摘要原文撰写，未进行任何推断或补写）

---

## 一、热点方向概览

| 方向 | 代表性论文 | 关键议题 |
|------|-----------|----------|
| 社区‑与用户‑中心的 AI 设计与社会影响 | [1] BizChat、[4] AI 使用隐蔽意图、[5] AI 披露意图、[10] 新闻偏好差距、[13] EMA 青少年参与、[18] 绿色计算 | 技术落地时的社区支撑、心理安全、制度透明、可持续使用 |
| 交互可控与所有权感知的 AI 辅助写作/创作 | [3] Malleable Prompting、[6] 写作阶段对所有权的影响、[8] Contexty、[15] 放射科可解释性、[16] HeartSway | 用户对生成内容的控制、解释、所有权、体验的诗意化 |
| 多模态/图形设计与创意探索平台 | [2] SocialLDG、[7] Brief2Design、[11] ResearchCube、[17] TalkSketchD | 从语言/图形/多模态输入到创意空间的结构化探索、任务可扩展性 |
| 教育‑学习‑评估的 AI 仿真与支架 | [9] LLM‑Multi‑Agent 协作学习仿真 | 大语言模型驱动的教学实验平台、快速迭代的学习支架评估 |
| 智能驾驶、XR 训练中的多模态感知 | [12] 个性化驾驶员状态建模、[14] XR 去激化训练 | 在真实/沉浸环境中利用生理/行为信号实现情境感知与适配 |
| 人机互补的局限与挑战 | [19] Human‑AI Complementarity | 在多任务复杂场景下，如何让人类与 AI 真正互补 |

> **趋势提示**  
> 1. **心理安全与制度设计**——多篇工作将“fear of negative evaluation”“psychological safety”等心理因素显式建模，提示未来 HCI 研究将更多关注技术使用的情感与制度层面。  
> 2. **多模态交互与可解释性**——从语音、姿态、脑电到心率，再到文本/图形，研究倾向于把不同信号整合进统一交互流程，并在此基础上提供可视化解释或用户可编辑的 “context”。  
> 3. **用户主导的可持续/资源感知**——[18] 把能源碳足迹信息直接反馈给科研用户，表明“绿色计算”正从硬件层面走向用户行为层面。  
> 4. **任务阶段的差异化设计**——写作、设计等创意任务在不同 “阶段”对 AI 辅助的接受度差异显著，提示系统需要阶段感知的交互策略。  
> 5. **人‑AI 互补的瓶颈在路由而非准确率**——[19] 明确指出，提升人‑AI 互补的关键是“如何把出错的样本送给人”，而不是单纯提升人类或 AI 的性能。

---

## 二、代表性工作详解

### 1. 社区‑与用户‑中心的 AI 系统设计与社会影响

| 编号 | 论文题目 | 核心贡献 |
|------|----------|----------|
| **[1]** | *Towards Designing for Resilience: Community‑Centered Deployment of an AI Business Planning Tool in a Small Business Center* | - 在美国匹兹堡的女性创客空间开展四次工作坊，部署 AI 商业策划工具 **BizChat**。<br>- 通过日志（30 位使用者）和深度访谈（10 位）分析 **“adoption‑adaptation‑refusal”** 三种 AI 使用路径，揭示“即时 AI 输出可能削弱计划的意义建构”。<br>- 提出 **productive friction、communal scaffolds、co‑optability** 三大设计启示，用于提升资源受限社区的技术韧性。 |
| **[4]** | *Enabling and Inhibitory Pathways of Students' AI Use Concealment Intention in Higher Education* | - 基于 **CAC（cognition‑affect‑conation）** 框架，结合 **结构方程模型（SEM）** 与 **模糊集合定性比较分析（fsQCA）**，对 1346 名大学生的 AI 隐蔽使用意图进行双重定量分析。<br>- 发现 **“感知污名、风险、政策不确定性 → 害怕负面评价 → 隐蔽”** 为促进因素；**“AI 自我效能、感知公平、社会支持 → 心理安全 → 抑制隐藏”** 为抑制因素。<br>- 强调“害怕负面评价”在多种配置中是核心驱动，提出政策透明与支持性学习环境的实践建议。 |
| **[5]** | *Examining EAP Students' AI Disclosure Intention: A Cognition‑Affect‑Conation Perspective* | - 采用相同 CAC 框架，对 324 名中国 EAP 学生进行 **结构方程模型 + 访谈** 的混合研究。<br>- 量化结果显示 **心理安全正向预测 AI 披露意图，负向预测来自害怕负面评价**；访谈进一步指明教师支持、明确指南提升心理安全，政策模糊与声誉顾虑加剧隐蔽倾向。 |
| **[10]** | *Understanding the Gap Between Stated and Revealed Preferences in News Curation* | - 通过问卷＋访谈结合 **feed curation 实验**，研究年轻成年人在社交媒体上“声明偏好”与“行为偏好”之间的差距。<br>- 发现用户往往在行为上消费低质量、低价值内容，却在自我陈述中倾向高质量、准确多元的信息。<br>- 通过让参与者为假想人物手动策划新闻流，揭示价值取向（准确性、 diversity）与社交/情境因素的权衡，为算法设计提供 **“桥接声明‑行为差距”** 的方向。 |
| **[13]** | *Participation and Power: A Case Study of Using Ecological Momentary Assessment to Engage Adolescents in Academic Research* | - 设计面向青少年的 **EMA 平台**，强调 **青年中心化、游戏化** 功能，支持研究团队的统一后台管理。<br>- 在双胞胎长期研究（心理健康＋睡眠）中，通过访谈发现平台提升参与度，但 **技术不稳定、数据结构刚性** 带来父母隐私顾虑与研究者数据处理难题。<br>- 提炼出 **青年代理、伦理安全、研究需求三位一体** 的交互设计指南。 |
| **[18]** | *Enabling users to work sustainably on shared institute computing resources* | - 通过 **VISPA** 集群的能耗监测、实时德国电网可再生能源占比，提供 **“绿色窗口”调度**、个人能耗/碳足迹查询、每周报告等自助服务。<br>- 采用 **仿真框架** 评估用户行为改变对中长期碳排放的潜在影响，强调 **自愿、文化转变** 而非强制约束的可持续计算路径。 |

**共性与差异**  
- **共性**：全部围绕 **“技术‑社会‑制度三位一体”** 的视角，采用 **混合方法（日志+访谈 / SEM+fsQCA）**，关注 **心理安全、制度透明、社区协作** 对技术采纳的作用。  
- **差异**：[1] 聚焦 **创业与 AI 商业策划的韧性**，强调 **集体 AI 识字**；[4] 与 [5] 均使用 CAC 框架但分别关注 **隐藏** 与 **披露** 两端行为；[10] 从 **用户偏好与行为不一致** 探索算法公平性；[13] 强调 **移动实时数据收集平台的设计权力**；[18] 则把 **能源感知** 引入科研计算的日常使用。

### 2. 交互可控、所有权感知与可解释性

| 编号 | 论文题目 | 核心贡献 |
|------|----------|----------|
| **[3]** | *From Words to Widgets for Controllable LLM Generation* | - 提出 **Malleable Prompting**：把自然语言偏好转化为 **GUI 控件（滑块、下拉框、切换）**，并在生成过程中 **调节 token 概率** 以实现细粒度控制。<br>- 通过用户实验证明，参与者在 **实现目标偏好**（语气、风格、强调）方面比仅使用文字提示更精准，也感受到更高的 **透明度 与 可控性**。 |
| **[6]** | *From Planning to Revision: How AI Writing Support at Different Stages Alters Ownership* | - 在 253 名参与者的短文写作实验中，比较 **规划阶段、草稿阶段、修订阶段** 三种 AI 介入时机对 **写作所有权** 的影响。<br>- 发现 **草稿阶段** 的 AI 贡献（文字与想法）最大，导致所有权下降最显著；**规划阶段** 的 AI 只提供结构性建议，所有权下降最小。<br>- 通过 **AI 贡献量（文本/想法）** 与所有权之间的线性关系，提供设计者在不同写作阶段提供 AI 支持的实证依据。 |
| **[8]** | *Contexty: Capturing and Organizing In‑situ Thoughts for Context‑Aware AI Support* | - 研发 **Contexty**：用户在工作中可 **即时记事（snippet memo）**，系统把这些认知片段形成 **可视化的 AI context**，并允许用户 **编辑、重新组织**。<br>- 实验（10 + 12 人）显示，使用 Contexty 的用户在 **任务感知、思路结构化、作者身份感** 上显著提升，且 **78.1%** 偏好 **基于 snippet 的 AI 回应** 而非纯摘要。 |
| **[15]** | *Exploring Radiologists' Expectations of Explainable Machine Learning Models in Medical Image Analysis* | - 通过结构化问卷收集放射科医生对 **可解释 ML** 的需求、期望任务、部署场景。<br>- 基于医师反馈提出 **可解释性设计指南**（如：解释粒度、交互性、临床验证方法），帮助研究者构建更易被临床采纳的模型。 |
| **[16]** | *HeartSway: Exploring Biodata as Poetic Traces in Public Space* | - 设计 **HeartSway**——在公共 hammock 中实时捕捉心率与微动作，以 **“诗意轨迹”** 的方式在下一个使用者面前重放。<br>- 通过 10 人现场定性研究发现，此类 **匿名生理数据的艺术化呈现** 能激发 **连接感、好奇心、对共享活力的欣赏**，为公共空间的情感交互提供新材料。 |

**共性与差异**  
- **共性**：均关注 **用户对 AI 产出“可控、可解释、可拥有”** 的感知，使用 **实验/访谈 + 量化指标** 来评估用户体验。  
- **差异**：[3] 强调 **交互控件与解码算法** 的技术实现；[6] 从 **AI 介入时机** 的角度揭示所有权变化机制；[8] 提出 **认知片段持续捕获与可编辑上下文**；[15] 从 **专业领域（放射科）** 出发，提供 **可解释性设计准则**；[16] 将 **生理数据艺术化**，探讨 **公共空间的情感共享**，拓展了“可解释”到“可感知、可共情”的维度。

### 3. 多模态/图形设计与创意探索平台

| 编号 | 论文题目 | 核心贡献 |
|------|----------|----------|
| **[2]** | *Teaching Robots to Interpret Social Interactions through Lexically‑guided Dynamic Graph Learning* | - 设计 **SocialLDG**：多任务学习框架，将 **语言模型提供的词汇先验** 融入 **动态图结构学习**，显式建模用户内部潜在状态与可观察行为之间的动态耦合（6 项任务）。<br>- 在两个人机社交交互公开数据集上实现 **SOTA**，并支持 **任务无灾难遗忘的增量学习**，还能解释 **任务亲和度随时间演化**。 |
| **[7]** | *Brief2Design: A Multi‑phased, Compositional Approach to Prompt‑based Graphic Design* | - 基于对 6 位专业设计师的访谈，提出 **需求抽取 → 元素级探索 → 组合重构** 的三阶段工作流。<br>- 系统提供 **prompt‑based** 的对象、背景、文字、排版与构图推荐，支持 **灵活组合** 与 **多样化生成**。<br>- 与对话式基线比较后，虽然 **生成时间更长**，但在 **需求抽取准确度、结构化思考** 上显著提升。 |
| **[11]** | *ResearchCube: Multi‑Dimensional Trade‑off Exploration for Research Ideation* | - 将研究评估维度 **双向（bipolar）** 表示为 **trade‑off 轴**，在 **3D 可交互空间** 中将创意映射为点。<br>- 四种交互（AI 自动生成维度、3D 导航、拖拽点、拖拽合成）让研究者通过 **空间操控** 而非文字提示进行 **多维度权衡**。<br>- 质性研究（11 位研究者）表明：① 双向维度是认知支架，② 空间表示提升 **自主感**，③ 需要 **流畅维度扩展** 与 **透明的合成溯源**。 |
| **[17]** | *When Drawing Is Not Enough: Exploring Spontaneous Speech with Sketch for Intent Alignment in Multimodal LLMs* | - 收集 **TalkSketchD** 数据集：设计师在绘制烤面包机概念草图时同步口述，形成 **时间对齐的 sketch‑speech** 对。<br>- 使用 **多模态 LLM** 将 **草图 + 同步语音转录** 作为输入，相比仅草图，显著提升 **生成图像与设计意图的对齐度**（在形态、功能、体验四维度上），验证 **语音补足视觉信息的价值**。 |

**共性与差异**  
- **共性**：都把 **模糊、开放式的创意需求** 转化为 **结构化、可交互的机器可理解形式**（图、维度、图形、对话图）。<br>- **[2]** 关注 **机器人对社交状态的动态
