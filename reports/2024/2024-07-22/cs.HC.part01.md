# 2024-07-22 · cs.HC · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑07‑22 cs.HC（人机交互）研究动态报告  

**总览**  
本日共收录 19 篇 cs.HC 论文，涵盖 **教育与学习、可穿戴/增强现实、老年人数字辅导、可视化与设计辅助、负责任 AI 与人机依赖、智能居家、体育裁判、以及 AI‑驱动业务自动化** 等八大热点方向。大多数工作都围绕 **“AI + 交互技术的深度融合”** 展开，呈现出以下几大趋势：

1. **多模态感知 + 实时反馈** 正在从实验室走向日常生活（如 AR 训练、智能手表、手机显微摄像头）。  
2. **大模型（LLM）渗透至 UI 自动化、心理测评、老年人辅导等任务**，通过自然语言交互降低技术门槛。  
3. **可视化与知识导航正向大众化、交互化转型**，尤其在 AI 事故、知识图谱与设计流程中加入叙事、地图式界面。  
4. **负责 AI/AI 可靠性研究开始量化其在专利、代码库等产出上的转化路径**。  
5. **AI 在传统行业（体育、商业流程）中的应用逐步标准化**，并通过系统评估验证公平性与实用性。

下面按主题对每篇论文的核心贡献、方法与应用场景进行展开，先归纳共性，再分别指出亮点。

---

## 一、AI‑驱动的教育与学习交互  

### 共性  
所有工作都把 **个性化学习** 与 **沉浸式交互** 作为核心目标，采用 **多模态感知**（视觉、语音、姿态）或 **大语言模型** 来实现实时反馈或自动化辅助。  

### 具体论文  

| 编号 | 题目 | 核心贡献 | 关键技术/方法 | 目标用户/场景 |
|------|------|----------|----------------|----------------|
| **[1]** | *Intelligence Preschool Education System based on Multimodal Interaction Systems and AI* | 提出一套面向学前儿童的 **多模态交互教学系统**，旨在提升学习效果并普惠教育资源。 | 融合语音、手势、面部表情等感知通道，实现“技术驱动的个性化”。 | 学前儿童，尤其是教育资源匮乏地区 |
| **[2]** | *avaTTAR: Table Tennis Stroke Training with On-body and Detached Visualization in Augmented Reality* | 设计 **AR+姿态估计+IMU** 的乒乓球训练平台，提供 **第一人称** 与 **第三人称** 双视角实时对比，显著提升动作纠正效率。 | Pose‑estimation（视觉）+ IMU 传感器融合，3D 体姿与拍子姿态重建。 | 业余与专业乒乓球运动员，教练辅助训练 |
| **[3]** | *TOM: A Development Platform For Wearable Intelligent Assistants* | 开源 **可穿戴智能助理平台**，支持 **情境感知**、设备接入、交互记录与分析；提供若干 **可穿戴 AR 助手** 示例。 | 模块化架构 + 多学科协作（AR/MR、HCI、机器人），GitHub 代码库 (https://github.com/TOM-Platform)。 | 日常生活、工作场景的智能提醒、任务引导 |
| **[5]** | *IDA: Breaking Barriers in No‑code UI Automation Through Large Language Models and Human‑Centric Design* | 通过 **LLM** 与 **人本设计**，实现 **零代码 Web UI 自动化**，让非技术业务用户自行创建业务流程脚本。 | “老师‑学生”学习隐喻、示例‑驱动编程、语义化编程模型。实验显示业务用户可在短时间内完成自动化脚本。 | 企业业务流程、重复性网页操作的非技术员工 |
| **[7]** | *Supporting the Digital Autonomy of Elders Through LLM Assistance* | 探索 **LLM** 为老年人提供 **安全的数字上网指导**（防诈骗、病毒防护），实现“数字自主”。 | 基于对话的自然语言引导，针对老年人常见网络风险场景进行需求建模与实验验证。 | 老年人群体，数字鸿沟的缓解 |
| **[13]** | *PsyDI: Towards a Personalized and Progressively In‑depth Chatbot for Psychological Measurements* | 构建 **多轮、个性化的心理测评聊天机器人**（以 MBTI 为例），通过 **多模态信息 + 排名学习** 获得高准确度的心理类型判定。 | 新的评分模型‑学习代理变量排序；LLM 多轮对话；公开代码 (https://github.com/opendilab/PsyDI)。 | 心理学研究、个人心理自评、企业人事测评 |

#### 亮点对比  

- **[2]** 与 **[3]** 均围绕 **可穿戴+AR**，但 **avaTTAR** 侧重 **运动技能训练**（实时姿态对比），而 **TOM** 更偏 **通用助理平台**，提供 **插件化设备接入** 与 **交互日志分析**。  
- **[5]** 与 **[13]** 都是 **LLM + 人机交互** 的实践，但 **IDA** 目标是 **业务流程自动化**（面向网页 UI），而 **PsyDI** 关注 **心理测评的深度对话**（多轮、个性化）。  
- **[7]** 与 **[5]** 相同点在于 **降低技术门槛**，不同点是 **[7]** 关注 **老年人安全**，采用 **对话安全防护** 而非自动化脚本。  

---

## 二、可穿戴感知与多模态上下文感知  

### 共性  
这些工作均利用 **智能穿戴设备的传感器**（加速度、IMU、摄像头）并结合 **机器学习/深度学习**，实现 **环境/行为感知** 与 **实时交互**。  

| 编号 | 题目 | 关键贡献 | 方法细节 |
|------|------|----------|----------|
| **[2]** | avaTTAR | **姿态+IMU** 融合，实现 **3D 动作捕捉** 与 **双视角 AR** 训练。 |
| **[3]** | TOM | 提供 **可扩展的可穿戴助理框架**，支持多设备接入、情境感知与交互记录。 |
| **[8]** | *MicroCam: Leveraging Smartphone Microscope Camera for Context‑Aware Contact Surface Sensing* | 首次将 **手机显微摄像头** 与 **IMU** 结合，捕捉 **接触表面纹理**，通过 **持续学习的神经网络** 区分物体类别与材质。 |
| **[18]** | *Left‑Right Swapping and Upper‑Lower Limb Pairing for Robust Multi‑Wearable Workout Activity Detection* | 针对 **可穿戴方向不一致** 的问题，提出 **左/右交换** 与 **上下肢配对** 两种数据增强策略，提升 1.8%‑2.9% 的 F1 分数。 |

#### 亮点  
- **MicroCam** 将手机本身的 **显微摄像头** 从科研工具转化为 **日常情境感知**（如检测放置在木桌或金属台面），并通过 **continual learning** 保证新表面加入时的鲁棒性。  
- **[18]** 通过 **数据增强（左右交换、上下配对）** 直接提升传统机器学习模型的泛化，展示了 **对可穿戴硬件不确定性的工程化处理**。  
- **avaTTAR** 的 **双视角可视化**（“on‑body” 与 “detached”）为 **运动技能学习** 引入了 **多视角对比** 的新范式，可能迁移到其他体感训练（如瑜伽、舞蹈）。  

---

## 三、可视化、设计辅助手段与知识导航  

### 共性  
这些论文聚焦 **如何让可视化/设计过程更易于人类思考、沟通与协作**，采用 **语言、地图式界面、交互式模拟** 等方式降低设计门槛并提升创意质量。

| 编号 | 题目 | 主要贡献 | 创新点 |
|------|------|----------|--------|
| **[11]** | *“It’s a Good Idea to Put It Into Words”: Writing ‘Rudders’ in the Initial Stages of Visualization Design* | 引入 **“writing rudders”**（写作舵）概念，实验表明 **写问题/结论** 能显著帮助可视化设计师结构化思考。 | 四种书写策略（提问、结论、叙事、标题）对应不同设计阶段；提供轻量化设计辅助方法。 |
| **[14]** | *The Ontoverse: Democratising Access to Knowledge Graph‑based Data Through a Cartographic Interface* | 采用 **地图式交互界面** 将 **知识图谱** 可视化，支持 **自然语言实体抽取** 与 **层级主题建模**，实现跨学科文献的直观导航。 | 跨领域本体对齐、语义相似度计算、地图模拟的 UI 设计。 |
| **[15]** | *IVISIT: An Interactive Visual Simulation Tool for system simulation, visualization, optimization, and parameter management* | 开源 **Python/Numpy+Tkinter+Matplotlib** 的交互式仿真平台，支持 **参数滑块、数据库管理**，适配 NN、CV、ML 系统快速原型。 | 参数持久化（SQLite）+实时可视化反馈，面向教学/研发。 |
| **[16]** | *Building Machines that Learn and Think with People* | 以 **协同认知** 为视角，提出 **思维伙伴**（thought partner）概念及 **贝叶斯协同推理** 框架，强调模型要主动构建人类与世界的模型。 | 设定 **协作模式**、**可信度需求**，提供思考伙伴的设计准则。 |
| **[17]** | *Prompting for products: Investigating design space exploration strategies for text‑to‑image generative models* | 实证分析 **文本‑图像生成模型** 在产品设计中的 prompting 策略，发现 **多目标（multi‑criteria）** 与 **目标导向** 的 Prompt 在不同编辑阶段的表现差异。 | 区分 **global editing（全局）** 与 **local editing（局部）**，提出 Prompt 结构化指南。 |
| **[12]** | *Color and Sentiment: A Study of Emotion‑Based Color Palettes in Marketing* | 调查 **品牌颜色 ↔ 消费者情感** 的关联，利用 **k‑means 聚类** 与 **模糊集情感强度** 建模，给出 **情感‑驱动配色** 建议。 | 大规模品牌 Logo 与 Google Maps 评论情感分析。 |
| **[6]** | *The Atlas of AI Incidents in Mobile Computing: Visualizing the Risks and Benefits of AI Gone Mobile* | 构建 **交互式叙事可视化**，以 54 起 AI 移动计算事故为素材，帮助公众理解 AI 风险。 | 采用 **故事化交互** 与 **层级过滤**，面向非技术受众。 |
| **[19]** | *A Survey of AI Reliance* | 从 **社会技术系统** 视角系统化 **AI 依赖** 研究，提出 **形态学盒子（morphological box）** 分类框架，梳理影响因素与未来议题。 | 综合文献、概念模型，为 AI 可靠性研究提供结构化路线图。 |

#### 亮点对比  

- **写作舵（[11]）** 与 **Prompt 结构（[17]）** 均强调 **语言在创意过程中的定位**，但前者针对 **可视化设计的结构化思考**，后者聚焦 **生成式模型的指令设计**，两者可相互补充：先用写作舵明确设计目标，再用多目标 Prompt 快速产出视觉稿。  
- **Ontoverse（[14]）** 与 **AI Incident Atlas（[6]）** 都是 **面向大众的可视化交互平台**，前者帮助科研人员在 **知识图谱** 中导航，后者帮助普通公众理解 **AI 风险**，展示了 **可视化的不同受众定位**。  
- **IVISIT（[15]）** 与 **TOM（[3]）** 都提供 **开发者平台**，但 **IVISIT** 专注 **系统仿真与参数管理**（科研/教学），而 **TOM** 更偏 **可穿戴助理的跨学科开发**（AR、机器人）。  
- **Building Machines that Learn and Think with People（[16]）** 提出了 **思维伙伴** 的概念，提供 **贝叶斯协同推理** 视角，可为 **LLM 助手（如 IDA、PsyDI、[7]）** 的可信度设计提供理论支撑。  

---

## 四、负责任 AI 与 AI 可靠性研究  

| 编号 | 题目 | 关键发现 | 方法概要 |
|------|------|----------|-----------|
| **[4]** | *The Impact of Responsible AI Research on Innovation and Development* | 通过 **Sentence‑Transformers** 检索 1,747 篇 RAI 论文，发现 **专利转化平均 8 年、代码仓库转化 1 年**；贡献高的工作遍布 **美国、欧洲、亚洲**，且 **跨学科组合** 较为常见。 | 基于 NIST AI RMF 关键字构建语义检索模型，分析 **专利/代码** 两条转化路径。 |
| **[19]** | *A Survey of AI Reliance* | 提出 **社会技术系统** 视角的 **形态学盒子**，系统梳理 **人‑机、组织‑技术、环境‑政策** 三层面的影响因素；指出 **评估标准缺失** 与 **动态信任建模** 为未来关键方向。 | 文献综述 + 框架构建，提供研究议程。 |

#### 共同趋势  

- 两篇工作均表明 **AI 研究的社会影响
