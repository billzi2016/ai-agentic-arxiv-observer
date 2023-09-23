# 2023-09-19 · cs.HC · Part 1/1

> 论文数：18 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑09‑19 cs.HC（人机交互）当日研究动态报告  

**数据来源**：本报告基于 arXiv 2023‑09‑19 当日 cs.HC 类别下的全部 18 篇论文的标题与摘要撰写，全文严格忠实于摘要内容，未进行任何未在摘要中出现的推断或补全。所有专有名词、模型、数据集、方法名称均保留其原始英文形式。

---

## 一、热点方向概览  

| 方向 | 涉及论文（编号） | 关键关键词 |
|------|----------------|-----------|
| **1. 大语言模型 (LLM) 在交互系统中的跨域应用** | 2、3、5、6、11、12、14、18 | LLM、ChatGPT、GPT‑3.5、Prompt、Agent、AI‑assistant |
| **2. 自动驾驶车辆的接受度、退出行为与交互设计** | 2、7、8、9、10 | Autonomous Vehicle、Disengagement、Resistance、AV Acceptance、Pyramid of Needs |
| **3. 包容性与可及性设计** | 13、16、17 | Diversity、Inclusive Datasets、VALID Avatar Library、Assistive Mobile App |
| **4. 计算化设计与视觉检索工具** | 1、4 | Topological Optimization、Steiner Tree、Zero‑shot UI Representation、App‑to‑App Retrieval |
| **5. 新型交互技术的错误调解与用户体验** | 15 | XR、Hand‑Based Input、Error Mediation |
| **6. 人机协同的模型评估与验证方法** | 12、14、18 | Thematic Analysis、AI‑SCI、Verification Workflow |

上述六大方向在本日的论文中呈现出**交叉融合**的趋势——尤其是 LLM 作为“智能代理”渗透到教育、可视化、临床、软件开发等多种交互情境；而自动驾驶、可及性、以及计算化设计则聚焦在**安全、信任、包容**这三个核心人机交互价值上。

---

## 二、代表性工作细分解读  

### 1. 大语言模型 (LLM) 跨域交互平台  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 任务场景 & 实验对象 |
|------|----------|----------|----------|-------------------|
| **2** | *Drive as You Speak: Enabling Human‑Like Interaction with Large Language Models in Autonomous Vehicles* | 首次系统性提出把 LLM 融入自动驾驶车辆决策链路的框架，实现语言驱动的个性化交互与连续学习。 | 将 LLM 的自然语言理解、工具使用（tool‑use）与推理能力统一到车辆的感知‑计划‑控制模块；设计“语言‑推理‑执行”闭环。 | 目标为提升自动驾驶中的乘客体验与透明决策，尚未提供具体实验数据，仅为概念性框架。 |
| **3** | *Natural Language Dataset Generation Framework for Visualizations Powered by Large Language Models* | VL2NL 框架能够仅凭 Vega‑Lite 规范自动生成高质量的自然语言描述（captions & questions），大幅降低 NL‑Interface 数据构建成本。 | ① 引入“guided discovery” prompting，令 LLM 自主探索图表语义；② 基于评分的 paraphrasing 进行四维语言多样性扩增。 | 在收集的 1 981 条真实 Vega‑Lite 规范上测试，L1/L2 caption 生成准确率分别达 89.4 % 与 76.0 %。 |
| **5** | *Learning from Teaching Assistants to Program with Subgoals* | 通过实验验证生成式 AI（ChatGPT）可以在“子目标 + 子解”教学模式下替代人类助教，帮助新手程序员更快完成编程任务。 | 采用 20 名学习者的 **between‑subject** 设计，对比 AI 助教与人类助教在任务完成时间与分数上的表现。 | 结果显示 AI 助教在速度上显著优势，学习者对 AI 的满意度、帮助程度与人类相当。 |
| **6** | *Writer‑Defined AI Personas for On‑Demand Feedback Generation* | 提出“写作者自定义 AI 角色”概念，使写作者可即时获得针对特定读者群的反馈，探索 AI 在文本创作中的社交化使用。 | 基于 GPT‑3.5 的原型系统；两轮用户调研（N=5 与 N=11）评估使用体验与反馈质量。 | 受访作者普遍认可该概念，虽反馈常出现冗长、缺乏具体性，但能激发文本与角色的迭代。 |
| **11** | *“With Great Power Comes Great Responsibility!”: Student and Instructor Perspectives on the influence of LLMs on Undergraduate Engineering Education* | 在印度多所工科高校展开规模化调查（1306 份问卷、112 次学生访谈、27 次教师访谈），系统刻画 LLM（主要是 ChatGPT）在教学中的使用现状、收益与隐忧。 | 数据驱动的 **混合方法**（定量 + 定性），提供了教育工作者与学习者的细粒度感知。 | 调研发现学生主要用于代码/概念查询，教师关注学术诚信与教学设计的变革需求。 |
| **12** | *Redefining Qualitative Analysis in the AI Era: Utilizing ChatGPT for Efficient Thematic Analysis* | 为 ChatGPT 在主题分析中的使用制定 **Prompt 设计框架**，并通过 17 位受访者与 13 位质性研究者的合作验证框架有效性。 | 通过提升透明度、提供明确的 Prompt 指导、强化用户对 LLM 能力的认知，实现从负面到正面的态度转变。 | 研究强调伦理风险与新手研究者对 AI 期待的潜在偏差。 |
| **14** | *Large Language Models as Agents in the Clinic* | 将 LLM 视作 **Clinical Agent**，提出 “Artificial‑intelligence Structured Clinical Examinations (AI‑SCI)” 评价框架，类比自动驾驶车的真实道路测试。 | 采用高保真模拟（simulation）与多模型交互场景，对 LLM 在真实临床工作流中的表现进行评估。 | 为后续 LLM 在诊疗决策中的安全部署提供评估基准。 |
| **18** | *How Do Analysts Understand and Verify AI‑Assisted Data Analyses?* | 设计了一套包含自然语言解释、代码、可视化及交互式数据表的 **Design Probe**，在 22 名分析师中观察其验证 AI 生成分析的工作流。 | 通过质性访谈归纳分析师的 **verification strategies**，并据此给出设计建议。 | 揭示分析师对 AI 生成代码的信任构建过程及对工具背景的依赖。 |

**共性**：这些工作均把 **LLM 视作交互式智能体**，强调 *自然语言 ↔ 程序代码 ↔ 任务执行* 的闭环；多数采用 **用户实验**（问卷、访谈、对比试验）来评估可用性、满意度或信任。  

**差异与亮点**：

- **场景差异**：从 **教育**（5、11）到 **可视化**（3）再到 **临床**（14）及 **数据分析**（18），显示 LLM 的跨域渗透能力。  
- **技术创新**：VL2NL（3）在 **prompt‑guided 语义发现**与 **多维度paraphrase** 上提出新方法；AI‑SCI（14）则首次借鉴 **自动驾驶的 on‑road testing** 思路，为临床 LLM 评估提供可操作框架。  
- **人机协同深度**：Writer‑Defined Personas（6）展示了 **“写作者‑AI 角色”** 的双向定制，而 ChatGPT 主题分析（12）侧重 **Prompt 设计与伦理**，两者从产生反馈的主动性到使用者心理接受度形成互补。  

> **趋势判断**：LLM 正从 “文本生成工具” 向 “任务执行代理” 迁移，未来研究将更多聚焦 **agent‑centric 评估框架**、**可解释交互** 与 **安全保障机制**。

---

### 2. 自动驾驶车辆的接受度、退出行为与交互设计  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 任务场景 & 实验对象 |
|------|----------|----------|----------|-------------------|
| **2**（同上） | LLM 与自动驾驶的交互框架 | 为自动驾驶引入语言层的交互与学习机制。 |
| **7** | *Why do drivers and automation disengage the automation?* | 基于对 103 名 Tesla Autopilot/FSD Beta 用户的访谈，构建 **三元脱离模型 (triadic model)**，将人、自动化系统、外部社会因素等价视作代理。 | 归纳法得到 **human‑initiated** 与 **system‑initiated** 两大脱离类别；加入 **情感因素**（frustration、distrust）以及 **乘客/路人影响**。 | 为自动驾驶安全评估提供新的人机行为视角。 |
| **8** | *Understanding and addressing the resistance towards autonomous vehicles* | 对旧金山 公众在 CPUC 公开评论的文本进行 **定性 + 定量** 分析，提出 **阻力产生框架**。 | 识别 **感知威胁**（安全、行为不可预测、沟通缺失）与 **系统特性**（设计、法规）为阻力根源。 | 为政策制定与技术改进提供针对性建议。 |
| **9** | *Instrument for the assessment of road user automated vehicle acceptance* | 构建 **AV Acceptance Pyramid**，将用户需求层级化（安全/信任 → 效率 → 舒适/愉悦 → 社会影响 → 身心健康）。 | 基于 **Technology Acceptance Model (TAM)** 设计问卷，可统一评估 **内部（乘客）与外部（行人）** 用户。 | 为后续大规模 AV 接受度调研提供标准化工具。 |
| **10** | *Defining, measuring, and modeling passenger's in‑vehicle experience* | 综合已有的 **主观/客观** 评估手段，提出 **乘客体验 → AV 接受度** 的概念模型，强调 **意向 → 实际使用 → 福祉** 的因果链。 | 梳理数据收集方式（问卷、传感器、行为日志）并将其映射到模型变量。 | 为设计更具乘客导向的 AV 内舱交互提供理论依据。 |

**共性**：这几篇论文都把 **“用户需求/感知”** 放在 AV 研发的核心位置，采用 **问卷/访谈 + 结构化模型** 的方法论。  

**差异**：

- **研究对象**：7 关注 **已使用 Tesla 自动驾驶** 的驾驶员；8、9、10 更倾向于 **潜在用户或外部道路使用者**；2 则从 **技术层面** 探索语言交互。  
- **模型视角**：7 采用 **三元等价代理模型**，突出系统自我监控；9 引入 **金字塔层级**，提供 **需求层次** 的量化测量；10 提出 **因果链模型**，强调 **体验 → 意图 → 使用**。  
- **方法创新**：8 的 **概念框架** 直接将 **“感知威胁”** 与 **系统特性** 绑定，为政策层面提供可操作的阻力预测因素。

> **趋势判断**：近期研究正从 **“技术可行性”** 向 **“社会接受度”** 双向递进，尤其注重 **情感因素** 与 **外部社会情境** 对自动驾驶使用的调节作用。未来评估工具（如 9 中的 Pyramid）可能成为行业标准。

---

### 3. 包容性、可及性与多样性设计  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 任务场景 & 实验对象 |
|------|----------|----------|----------|-------------------|
| **13** | *Towards affective computing that works for everyone* | 系统性审视情感计算数据集中 **种族、性别、年龄、心理健康** 的代表性缺失，提供 **改进抽样与文档化** 的建议。 | 通过文献计量分析对 现有数据集进行 **多维度多样性评估**（race、sex/gender、age、health）。 | 为情感识别模型的公平性提供数据层面的改进方向。 |
| **16** | *VALID: A perceptually validated Virtual Avatar Library for Inclusion and Diversity* | 发布 **210 头像** 的 3D 多元化库，提供 **感知层面的种族、性别标签**，并通过 **132 人、33 国** 的在线实验进行统计验证。 | 采用 **感知验证**（participants label avatars）来确保每个头像的种族/性别感知一致性。 | 为 XR、VR、社交计算中的 **多元化用户研究** 提供标准化素材。 |
| **17** | *Field evaluation of a mobile app for assisting blind and visually impaired travelers to find bus stops* | 实地对 **All_Aboard** 导航 App 进行盲人用户实验，证明 **视觉标识检测 + 音频距离反馈** 在真实城市环境中优于传统 GPS 导航。 | 使用 **神经网络实时检测公交站牌**，并将距离信息转为 **音频编码**（distance‑coded audio）。 | 24 名法律盲（平均 51 岁）在波士顿市区与郊区完成 20 条路线；成功率 91 %（对比 Google Maps 52 %）。 |

**共性**：三篇工作均围绕 **“提升技术对弱势/多元群体的可访问性”**，采用 **实证评估**（实验、感知标注）验证改进的有效性。

**差异**：

- **技术层面**：13 着眼 **数据集本身** 的多样性；16 从 **内容创作**（Avatar）提供可直接使用的多元
