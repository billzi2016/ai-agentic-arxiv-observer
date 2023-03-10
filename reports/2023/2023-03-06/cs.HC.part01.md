# 2023-03-06 · cs.HC · Part 1/1

> 论文数：11 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023 年 3 月 6 日  cs.HC（人类‑计算机交互）研究动态报告**  
（共 11 篇论文，全文基于作者提供的摘要撰写，未增添任何未经文献支持的内容）

---

## 一、当日研究热点概览  

| 主题 | 涉及篇数 | 关键关键词 |
|------|----------|------------|
| **人机交互‑生成式AI** | 3 篇（[3]、[7]、[5]）| diegetic / non‑diegetic prompting、AI Ghostwriter Effect、摄像机器人、交互式提示 |
| **可视化助力信息理解** | 3 篇（[5]、[6]、[9]）| 交互式摄像机器人、Argumentation Graph (AG)、gaze‑moderated embedded visualization |
| **AI 伦理与平台治理** | 3 篇（[1]、[8]、[11]）| dark patterns、data probes、human intervention、平台经济 |
| **行业化 AI 应用** | 2 篇（[4]、[10]）| e‑textiles、neuromorphic computing、AI‑CDSS |
| **机器学习研发方法** | 1 篇（[2]）| model sketching、概念草图、zero‑shot concept instantiation |

整体来看，**“以用户/利益相关者为中心的交互设计”**继续成为核心驱动力；与此同时，**可视化技术**被广泛用于降低信息获取门槛；**AI 伦理风险**（尤其是在沉浸式环境和平台劳动关系中）得到首次系统性探讨；**行业落地**的技术路线（从神经形态计算到临床决策支持）正从概念走向原型验证。

---

## 二、代表性工作及其核心贡献

### 2.1 人机交互‑生成式AI 与作者身份认知  

| 编号 | 论文 | 主要贡献 | 研究方法 | 关键结论 |
|------|------|----------|----------|----------|
| **[3]** | *Choice Over Control: How Users Write with Large Language Models using Diegetic and Non‑Diegetic Prompting* | 提出 **diegetic / non‑diegetic prompting** 的概念框架，将提示划分为“叙事内部”与“叙事外部”。 | 在 Prolific 上招募 129 名参与者，使用 GPT‑3 实现三种交互界面（单/多建议 + 是否提供非叙事提示），记录写作行为与主观偏好。 | 1）用户在有多条建议时更倾向**选择**而非**控制**；2）非叙事提示主要用于获取灵感、主题或事实，撰写成本较高；3）用户常将 diegetic 内容（草稿）与非叙事提示混合使用，以时间顺序引导模型。该工作为 **人‑AI 共同创作** 提供了细致的交互设计参考。 |
| **[7]** | *The AI Ghostwriter Effect: When Users Do Not Perceive Ownership of AI‑Generated Text But Self‑Declare as Authors* | 揭示 **AI Ghostwriter Effect**：使用 AI 生成文本的用户在认知上不认为自己是“所有者”，但在公开场合仍会署名为作者。 | 两阶段实验（30 + 96 名受试者），考察不同“个人化”程度与用户对文本的所有权感受，并比较 AI 与人类“幽灵作者”。 | 1）所有权感受随 **用户对文本的影响程度** 上升而提升；2）即使感知不到所有权，受试者仍倾向不声明 AI 作者；3）对人类幽灵作者的所有权‑作者一致性更高。该发现对 **作者身份框架**、学术出版及版权制度提出挑战。 |
| **[5]** | *Stargazer: An Interactive Camera Robot for Capturing How‑To Videos Based on Subtle Instructor Cues* | 研发 **Stargazer**——能够通过 **手势、语音等微妙指令** 自动跟踪并构图的摄像机器人。 | 通过六位不同技能的讲师进行实地使用实验，记录系统对指令的响应速度、拍摄质量以及使用者的主观满意度。 | 1）讲师可以在不离开教学流程的前提下完成摄像机的**动态调度**；2）系统实现了**实时区域兴趣点检测**与多角度切换；3）参与者成功生成了风格多样、画面连贯的教学视频。案例展示了 **协同机器人** 在内容创作中的可行性。 |

> **科普解释**：  
> - **diegetic prompt** 相当于在写故事时先写好一段“我已经写的文字”，模型再以此为背景继续写；**non‑diegetic prompt** 则像是对模型说“请写关于…”。  
> - **AI Ghostwriter Effect** 表明，人们在使用 AI 辅助写作时，会产生一种“隐形作者”心理——他们自认不是文字的真正拥有者，却仍把作品归于自己名下。  
> - **Stargazer** 的“微妙指令”指的是无需专门按键的自然交互（手势、口头），让教师可以“一边教一边控制摄像机”。  

### 2.2 可视化技术助力信息解释与沉浸式观看  

| 编号 | 论文 | 主要贡献 | 研究方法 | 关键结论 |
|------|------|----------|----------|----------|
| **[6]** | *On the Visualisation of Argumentation Graphs to Support Text Interpretation* | 首次系统评估 **Argumentation Graphs (AGs)** 与传统文本在支持**批判性解读**方面的差异。 | 25 名受试者完成阅读任务，交叉使用文本版与图形版；通过 UEQ（用户体验问卷）和 NASA‑TLX（工作负荷）测量主观感受与认知负荷。 | 1）AG 在 **UEQ 维度**（吸引力、刺激性等）上显著优于文本；2）工作负荷整体降低，尤其在 **精神需求** 上；3）在“对论题不熟悉”时，受试者更倾向使用 **argumentation scheme + critical questions (CQs)**，显示 AG 能帮助 **结构化推理**。 |
| **[9]** | *iBall: Augmenting Basketball Videos with Gaze‑moderated Embedded Visualizations* | 提出 **gaze‑moderated embedded visualization** 的交互模型，实现“随视线变化而自适应”的信息叠加。 | 先对 **casual** 与 **die‑hard** 球迷的观看行为做形成性访谈，再基于计算机视觉管线将统计信息嵌入视频；随后对 16 位 casual fans 进行可用性实验，收集 8 位 die‑hard fans 反馈。 | 1）系统能够在用户视线聚焦的位置即时弹出 **比赛关键统计**，帮助缺乏篮球知识的观众“看懂”比赛；2）受试者报告 **沉浸感提升**、**信息过载减轻**；3）die‑hard fans 对细节信息的深度探索表现出更高的交互需求。 |
| **[5]**（同上） | 同上 | **Stargazer** 通过 **实时摄像机路径规划** 与 **视觉构图优化**，在教学视频中提供 **动态视角切换**，提升内容的可视化表现力。 | 同上 | 同上 | 

> **科普解释**：  
> - **Argumentation Graph** 把文章的论点、论据、反驳等逐层节点化，用户可以像浏览思维导图一样快速定位争议点。  
> - **gaze‑moderated visualization** 意味着系统“读取”用户的眼动（或视线预测），在用户注视的画面上弹出对应的解释或统计数据，避免一次性展示所有信息导致的视觉噪声。  

### 2.3 AI 伦理、平台治理与人类介入  

| 编号 | 论文 | 主要贡献 | 研究方法 | 关键结论 |
|------|------|----------|----------|----------|
| **[1]** | *The Dark Side of Augmented Reality: Exploring Manipulative Designs in AR* | 首次系统性探讨 **AR 环境中的 dark patterns**（操纵式交互设计），并演示 **haptic grabbing** 等新颖手段的诱导效果。 | 采用情景构建法制作 **VR mockup**（模拟 AR 场景）进行用户实验，评估不同暗模式对用户行为的影响。 | 1）暗模式在沉浸式（AR/VR）环境中仍具 **强影响力**；2）**haptic grabbing**（通过触觉抓取注意力）能够显著改变用户的移动轨迹；3）提出 **技术防御**（如权限提示、交互透明度）以减轻风险。 |
| **[8]** | *Stakeholder‑Centered AI Design: Co‑Designing Worker Tools with Gig Workers through Data Probes* | 通过 **data probes**（交互式数据可视化）让 **gig workers** 直接参与 AI 工具的共创过程，聚焦 **福利、位置约束** 与 **算法公平性**。 | 在多轮共创工作坊中使用 **workers’ personal data + city‑level data** 生成交互原型，收集参与者对工具需求与AI 设计的洞见。 | 1）工作者把 **个人福祉权衡** 与 **平台约束** 视为设计的核心因素；2）超出数据探针范围的因素（如情感压力）也会显著影响决策；3）出现了 **算法管理不公平** 的案例，呼吁在设计阶段纳入 **透明度与可解释性**。 |
| **[11]** | *Understanding Human Intervention in the Platform Economy: A case study of an indie food delivery service* | 揭示 **“indie” 食品配送平台 Nosh** 的技术与组织结构，重点是 **人类干预** 在补足系统碎片化时的关键作用。 | 对 28 位包括餐饮业者、骑手、消费者、平台管理员在内的利益相关者进行深度访谈，使用 **infrastructure studies** 框架分析系统组成。 | 1）平台的 **技术碎片化**（多系统拼接）需要 **人际调节** 才能保持服务顺畅；2）加入平台的用户可获得 **更高的自主性、金融安全感和本地支持**；3）**人类干预** 被视为提升用户 “被尊重感” 的核心机制。 |

> **科普解释**：  
> - **暗模式（dark pattern）** 是指故意让用户在不知情的情况下做出对平台有利、对用户不利的选择的 UI 设计手法。  
> - **Data probes** 类似于交互式仪表盘，用户在玩“数据乐高块”的过程中能发现自己工作中的痛点和平台的潜在偏差。  
> - **Human intervention** 在这里指平台运营中不可或缺的**人工调度、冲突解决、系统对接**等工作，这些工作弥补了技术系统的不足。  

### 2.4 行业化 AI 技术的前沿探索  

| 编号 | 论文 | 主要贡献 | 研究方法 | 关键结论 |
|------|------|----------|----------|----------|
| **[4]** | *Emerging AI Technologies Inspiring the Next Generation of E‑textiles* | 系统梳理 **neuromorphic computing** 与 **spiking neural networks (SNNs)** 在 **e‑textiles**（智能纺织）中的潜在应用，强调 **类脑硬件** 与 **纳米技术** 的融合路线。 | 文献综述 + 对比现有 **nanotech + AI** 项目，提出 **architectural vision**（如在纤维中嵌入突触式存储/计算单元）。 | 1）神经形态硬件可在纤维层面实现 **低功耗、并行感知**；2）SNN 与传统 CNN 在**时序信息处理**上更匹配，可用于实时生理信号监测；3）提出若干 **跨学科合作** 的研究议题（材料科学、微电子、AI 算法）。 |
| **[10]** | *Applying Artificial Intelligence to Clinical Decision Support in Mental Health: What Have We Learned?* | 通过案例 **Aifred Health**，总结 **AI‑CDSS** 在 **重度抑郁症** 治疗决策中的开发、验证与部署经验。 | 结合系统开发日志、临床试验数据与医患访谈，形成 **十条实践指南**（从问题定位到跨场景验证）。 | 1）AI 方案必须与 **临床工作流程** 紧密耦合，否则会产生阻力；2）要在 **模型可解释性、数据质量、用户信任** 上投入资源；3）多中心验证是提升推广度的关键。该工作为 **AI 医疗产品** 的落地提供了可操作的蓝本。 |

> **科普解释**：  
> - **Neuromorphic computing** 采用仿生的“神经元-突触”结构来进行信息处理，能在纤维内部实现 **边缘计算**，如实时监测人体温度、心率而不需要外置芯片。  
> - **AI‑CDSS**（Clinical Decision Support System）是一种辅助医生判断的智能系统，它在抑郁症治疗中提供“药物选择‑剂量‑疗效预测”。  

### 2.5 机器学习研发方法创新  

| 编号 | 论文 | 主要贡献 | 研究方法 | 关键结论 |
|------|------|----------|----------|----------|
| **[2]** | *Model Sketching: Centering Concepts in Early‑Stage Machine Learning Model Design* | 提出 **model sketching**——一种以 **concept sketch**（概念草图）代替模型细节的 **早期设计框架**，帮助从 **高层概念**（如 profanity、sarcasm）出发快速原型化模型决策逻辑。 | 与 17 名机器学习从业者进行实验，让其使用 **zero‑shot concept instantiation**（零样本概念实例化）构建模型草图，并比较其对 **实现细节** 与 **问题定义** 的关注度。 | 1）参与者从 **实现层面**
