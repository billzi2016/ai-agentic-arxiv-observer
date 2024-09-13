# 2024-09-09 · cs.HC · Part 1/1

> 论文数：14 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑09‑09 cs.HC（人机交互）日度研究动态报告  

## 一、总体概览——本日热点方向  

| 方向 | 代表性论文（序号） | 关键技术/概念 | 主要应用场景 |
|------|-------------------|--------------|-------------|
| **跨设备包容性与混合现实协作** | 1 | “Device‑inclusivity”“Cross‑device MR” | Mixed‑Reality（MR）协作平台 |
| **AI/LLM 在教育与创意支持中的本地化与互动** | 3、4、8、9 | Social VR、Socratic Chatbot、Structured Conversational AI、Robotic Camera | 虚拟实地考察、批判性思维培养、概念设计、音乐协创 |
| **用户界面个性化的社区化、去中心化** | 5 | “Citizen‑Led UI personalization”“Customization assistance requests” | Web UI 定制、社区互助 |
| **大语言模型在心理健康与信任接受中的影响因素** | 6、7 | LLM‑based psychotherapy、AV explanations、Technology Acceptance Model (TAM)、Automation Acceptance Model (AAM) | 心理咨询系统、自动驾驶车乘客信任 |
| **可视化技术在论证、数据科学与临床决策中的创新** | 2、10、12、13 | 3‑layer graph layout (ILP+heuristic)、Data Visualization + Data Science综合课程、Gen‑AI 生成伴随参考图、可视化抽象临床特征 | 论证框架、大学教学、3D 设计反馈、帕金森/共济失调评估 |
| **AI 助手在高危操作（空间失向）中的辅助** | 14 | “Digital twins”“Reinforcement‑learning assistants” | 飞行员空间失向防护、动态自稳任务 |
| **社会因素对技术采纳的影响** | 6 | 任务差异、群体差异、隐私关注 | LLM 心理治疗工具的接受度 |

从总体上看，**“AI 与人类交互的本地化、可解释性、包容性、以及在教育/健康/创意等高价值场景中的深度融合”** 是本日最突出的大趋势。研究者们不仅在技术层面（如新型可视化布局、LLM 微调、强化学习助手）推出创新，也在伦理、隐私、用户体验等社会层面提出了系统性的探讨与建议。

---

## 二、热点方向详解及代表性工作  

### 1. 跨设备包容性与混合现实协作  
**论文 1 – “Don’t Leave Me Out: Designing for Device Inclusivity in Mixed Reality Collaboration”**  

- **核心贡献**：提出 **“device‑inclusivity”** 设计理念，系统性分析非沉浸式设备（如桌面、移动端）在跨设备 MR 系统中导致的参与感缺失，并给出补偿策略。  
- **方法要点**：聚焦“补偿”非沉浸式设备的劣势，而非单纯提升硬件；强调在 UI、交互层面提供等价的沉浸感与社交存在感。  
- **实验/评估**：文中通过概念概述指出缺乏专属设备会导致被排斥感，呼吁后续通过用户研究验证具体方案。  
- **意义**：为未来 MR 协作平台提供了**包容性设计框架**，有助于降低硬件门槛、提升跨设备团队的归属感。

> **科普解读**：想象你和同事在同一个虚拟办公室里协作，但你只用笔记本电脑而不是全身 MR 头盔。论文告诉我们，系统应当“补偿”你的设备不足，让你仍然感受到“在场”。  

---

### 2. AI/LLM 在教育与创意支持中的本地化、交互与协同  

| 论文 | 任务场景 | 创新方法 | 实验/结果 |
|------|----------|----------|-----------|
| **3 – Educational Virtual Field Trips based on Social VR and 360° Spaces** | 社会化 VR 中的虚拟实地考察（VFT） | 将 **Mozilla Hubs** 作为平台，支持多用户、化身交互；探索协作学习和具身认知的实现路径 | 16 名学生的混合方法（问卷 + 访谈）显示：Social VR 能提升互动与沉浸感，但仍面临**技术配置、网络延迟、交互设计**等挑战 |
| **4 – Enhancing Critical Thinking in Education by means of a Socratic Chatbot** | 促进学生批判性思维的对话式教学 | 通过**微调/Prompt‑tuning** 开源 LLM（Llama2‑7B、13B） 用**Socratic questioning** 数据集，让模型不直接给答案，而是提出结构化的追问 | 在模拟学生‑机器人对话实验中，Socratic‑Chatbot 相比普通 Chatbot 在**反思深度与批判性提升**上有显著优势；模型体积小、可本地运行，兼顾隐私 |
| **8 – A Novel Idea Generation Tool using a Structured Conversational AI (CAI) System** | 初始概念阶段的创意生成（面向新手设计师） | 将 LLM 置于 **Active Ideation** 场景，采用 **Prompt‑engineered 多阶段对话结构** 并通过**结构化对话模板** 引导生成；对比传统手工头脑风暴 | 30 名新手设计师实验显示，在 **流畅度、创新度、种类多样性** 上 CAI 工具表现更好；结构化提示让模型输出更**简明且与后续概念化阶段衔接** |
| **9 – Creativity and Visual Communication from Machine to Musician: Sharing a Score through a Robotic Camera** | 音乐表演中的机器视觉辅助与共创 | 引入 **PTZ robotic camera** 作为“视觉共创伙伴”，捕捉并响应音乐家非语言提示；探索 **“Guided Harmony”** 游戏化交互框架 | 初步案例研究表明机器人能够对演奏者的姿态/表情做出实时摄像机视角调整，促进 **“视觉‑听觉”** 的协同创作；提出了后续量化评估的指标体系 |

**综合趋势**  
- **本地化小模型**（Llama2‑7B/13B）正在被用于教育场景，以保证隐私与离线运行。  
- **结构化对话/提示工程** 成为提升生成式 AI 可控性的关键手段。  
- **Social VR 与机器人视觉** 作为“具身”交互的实现路径，提供了 **多感官协作** 的可能。  

---

### 3. 用户界面个性化的公民驱动模式  

**论文 5 – “Citizen‑Led Personalization of User Interfaces: Investigating How People Customize Interfaces for Themselves and Others”**  

- **研究设计**：两周、9 名参与者使用自研工具，对网站 UI 进行**自我**和**他人**的定制；工具支持发起与回复“定制帮助请求”。  
- **主要发现**：  
  - 用户更享受为他人定制 UI，视其为“挑战”，从帮助他人中获得正向情感。  
  - 对自身定制时，用户往往缺乏**创意引导**，需要外部辅助。  
- **意义**：提出 **社区化 UI 定制** 的概念，为未来 **“人人都是 UI 设计师”** 的生态提供了实验依据；暗示系统应提供**创意提示**和**协作任务**来降低个人定制门槛。

> **科普**：想象你在为朋友的博客挑配颜色、布局，你会更有动力去尝试不同方案，而自己时可能会觉得“该怎么配才好？”系统若能自动给出灵感，就能帮助你更好地打造专属界面。

---

### 4. 大语言模型在心理健康服务中的接受度与信任因素  

| 论文 | 研究对象 | 关键模型 | 主要结论 |
|------|----------|----------|----------|
| **6 – The Influence of Task and Group Disparities over Users' Attitudes Toward Using Large Language Models for Psychotherapy** | 222 名中国大陆使用 LLM 心理治疗工具的用户 | 采用 **Technology Acceptance Model (TAM)** 与 **Automation Acceptance Model (AAM)** 进行回归分析 | **群体差异**（不同精神健康状况）显著影响对 LLM 工具的态度；**任务差异** 中的隐私顾虑对信任和使用意图**无显著影响**，提示设计者可把重点放在**情境适配**而非仅仅隐私防护 |
| **7 – What Did My Car Say? Impact of Autonomous Vehicle Explanation Errors and Driving Context …** | 232 名模拟驾驶乘客 | 通过实验操控 **解释错误**、 **情境危害度**、**驾驶难度** 与 **个人先验信任/专业度** 四因素 | **解释错误**普遍降低乘客的舒适度、依赖度、满意度和对 AV 能力的信任；在高危/高难情境下错误影响更为放大；**先验信任与专业度**对正向评价有提升作用 |  

**共性与趋势**  
- **信任的多维度**（技术解释的准确性、情境适配、用户先验经验）是影响 AI 系统采纳的关键。  
- **隐私关注不一定是主要阻力**（在本文中），提示后续可在**透明度、可解释性**上投入更多资源。  

---

### 5. 可视化技术的跨领域创新  

| 论文 | 可视化对象 | 关键技术 | 实验/评估 |
|------|------------|----------|-----------|
| **2 – Visualizing Extensions of Argumentation Frameworks as Layered Graphs** | 论证框架（AF）及其扩展 | **3‑layer graph layout**；**ILP（整数线性规划）**求最优最小交叉；**快速启发式管线** | 对比 ILP 最优解，启发式在大实例上仍保持 **≤2× 交叉数**，且计算时间显著降低；提供了可交互的可视化原型 |
| **10 – Challenges and Opportunities of Teaching Data Visualization Together with Data Science** | 大学课堂教学设计 | 通过 **课程结构、项目式学习**、**真实大数据** 与 **行业导师** 结合的教学模型 | 通过课后问卷发现 **4 大挑战**（工具多样性、学生水平差异、数据清洗、时间压力）与 **5 大机会**（提前可视化素养、动态课程内容、真实数据、行业合作、协作学习） |
| **12 – MemoVis: A GenAI‑Powered Tool for Creating Companion Reference Images for 3D Design Feedback** | 3D 设计的异步反馈 | **实时视角建议**（基于 Vision‑Language Foundation Model）；**3 种图像修饰器**（预训练 2D 生成模型）将文字评论转化为对应视角的渲染图 | 受试者对 **伴随图像的质量与明确性** 均显著提升；配合 8 名有 3D 经验的评审进行二次评价验证效果 |
| **13 – Hevelius Report: Visualizing Web‑Based Mobility Test Data For Clinical Decision and Learning Support** | 运动障碍（帕金森、共济失调）患者的鼠标测试数据 | 将 **32 项特征抽象为 6 大临床概念**；交互式仪表盘对比健康控制组与患者群体 | 3 名临床医生的访谈表明：该可视化能帮助**快速捕捉细微运动变化**，对临床决策与教学都有潜在价值 |

**整体观察**  
- **AI 生成与可视化深度融合**（MemoVis、Hevelius Report）显著降低了专业技能门槛，使非专家也能快速生成“可视化解释”。  
- **跨学科可视化**（论证框架、数据科学教学）强调 **可交互性、降低认知负荷**，并推出 **启发式算法** 以保证大规模实例的可视化质量。  

---

### 6. AI 助手在高危操作（空间失向）中的性能与人机信任  

**论文 14 – “Combating Spatial Disorientation in a Dynamic Self‑Stabilization Task Using AI Assistants”**  

- **任务**：在 **MARS**（多轴旋转系统）模拟的太空飞行环境中，受试者需自行保持平衡（虚拟倒立摆，VIP）。  
- **技术路径**：  
  1. **数字孪生（Digital Twins）**：基于收集的人体平衡数据，训练模型模拟不同熟练程度的受试者。  
  2. **AI 助手**：使用 **强化学习（RL）** 与 **深度学习**（如 LSTM、Transformer）训练的控制策略，在预测失控前给出 **纠正提示**。  
- **实验**：在 5 种表现最好的助手中选择，邀请 20 名新受试者在 **信息受限**（视觉/前庭信息删减）条件下进行实验。  
- **结果**：  
  - 部分 RL 助手显著降低 **碰撞频率**、提升 **离平衡方向的平均距离**。  
  - 然而，**人类主观信任度** 与 **偏好** 却倾向于 **非 RL**（更“解释性”）的助手。  
- **意义**：展示了 **性能–信任二难**：最优控制的算法并不一定被操作者接受，提示后续需在 **可解释性、交互设计** 上进行补足。

> **科普**：想象在太空舱里失去方向感，系统能预测你即将失去平衡并给出“向左倾斜”提示。实验显示，虽然机器的预测非常准确，但如果提示过于“黑盒”，宇航员会更不信任它——设计时必须让机器“说得通”。  

---

## 三、共性亮点与差异化分析  

| 共性亮点 | 对应论文 | 说明 |
|----------|----------|------|
| **本地化、隐私友好的 LLM 部署** | 4、6 | 使用 **7B/13B** 小模型本地运行，兼顾隐私与可访问性 |
| **结构化或分层的可视化布局** | 2、12、13 | 通过 **层次化图、视角建议**、**概念抽象** 提升信息传达效率 |
| **以用户/社区需求为中心的设计方法** | 1、5、10、14 | 强调“用户感受”或“社区协作”，从需求出发定义功能 |
| **多模态协作（视觉+语言/音频）** | 3、8、9、12 | 将 **VR/机器人摄像头** 与 **语言模型** 或 **生成式图像** 结合，实现沉浸式互动 |
| **信任/可解释性对系统采纳的决定作用** | 6、7、14 | 通过实验验证 **解释错误**、**任务情境**、**算法透明度** 对用户态度的影响 |

|
