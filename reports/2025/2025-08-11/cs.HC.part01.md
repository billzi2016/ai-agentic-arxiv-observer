# 2025-08-11 · cs.HC · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑08‑11 cs.HC（Human‑Computer Interaction）当日研究动态报告  

**总览**  
本日共收录 23 篇 cs.HC 类论文，围绕 **可访问性 / 包容性、隐私感知与人‑AI 交互、可视化与信息披露、脑‑机接口与康复、以及 LLM／多模态在沉浸式环境中的创新** 四大热点展开。以下按主题分块进行系统梳理，先概述共性趋势，再逐篇解读核心贡献、技术手段、实验对象与应用场景，并提供面向非专业读者的科普说明。

---

## Ⅰ. 可访问性与包容性技术（7 篇）

### 1. 主题共性  
- **目标人群**：细致关注**残障或特殊需求用户**（细运动障碍、聋哑、视觉障碍、ADHD 成人等）。  
- **技术手段**：语音/文本转写、实时视觉辅助、可定制交互流程、以及基于 **LLM** 的自然语言理解。  
- **评估重点**：降低认知/操作负担、提升信息获取效率、验证实际使用情境下的可用性。  

### 2. 代表性工作与亮点  

| 编号 | 论文标题 | 关键创新 | 实验/评估 | 适用场景 |
|------|----------|----------|-----------|----------|
| **[2]** | *Phoenix: A Novel Context‑Aware Voice‑Powered Math Equation Workspace and Editor* | 将 **大型语言模型 (LLM)** 与 **上下文引擎** 结合，实现自然语言驱动的数学编辑；专为**细运动障碍 (FMD)** 用户设计，避免键盘/手写输入。 | 通过对比传统语音输入方式的用户研究，突出认知负荷的降低（摘要未给出具体指标，但强调“自然语言交互”。） | 课堂、科研、残障人士的数学学习与笔记。 |
| **[4]** | *Are UX evaluation methods truly accessible* | 系统性审视面向 **Deaf** 用户的 UX 评估方法，指出传统工具因依赖听觉与语言认知而产生的障碍。 | 基于文献综述 + 实际案例的 **批判性审查**，提出改进建议。 | UX 研究、产品评估、可访问性标准制定。 |
| **[13]** | *EchoAid: Enhancing Livestream Shopping Accessibility for the DHH Community* | 融合 **高级语音转文字、RSVP（快速序列视觉呈现）** 与 **LLM**，在移动端实现对直播购物信息的实时、低认知负荷呈现。 | 先行访谈 (8 名 DHH)→迭代原型 (3 名)→大规模工作坊评估 (38 名)。结果显示**信息提取率提升、认知超负荷降低**。 | 直播电商平台、辅助技术供应商。 |
| **[22]** | *StreetReaderAI: Making Street View Accessible Using Context‑Aware Multimodal AI* | 首个面向盲人的 **街景浏览** 系统，结合 **多模态 AI**（图像+语音）与可访问导航控件，使用户能够“听”见 360° 街景并进行远程路线规划。 | 与盲人团队共同迭代设计 → 11 名盲人用户评估，验证对 POI 调查与路线规划的帮助。 | GIS、地图服务、盲人出行辅助。 |
| **[11]** | *Challenges in Mixed Reality in Assisting Adults with ADHD Symptoms* | 从**成人 ADHD**的症状出发，对 **Mixed Reality (MR)** 支持的治疗/日常辅助手段进行概念性梳理，指出 **原型缺乏** 与 **持续干预不足** 两大挑战。 | 立场论文，未提供实验数据，仅阐述研究空白。 | MR 开发者、临床干预研究者。 |
| **[23]** | *VR Fire safety training application* | 基于 **VR** 与运动控制器的火灾应急训练系统，强调 **情境压力** 与 **自适应难度**（依据用户技术水平）。 | 具备进度追踪与技能评估的功能说明，未报告正式用户实验。 | 安全培训、企业与教育机构。 |
| **[19]** | *Empowering Children to Create AI‑Enabled Augmented Reality Experiences* | **Capybara** 采用 **文本‑to‑3D 生成模型**、自动装配及体态追踪，让儿童在**AR** 中以 **视觉编程** 方式创建并编排虚拟角色。 | 20 名美、阿根廷儿童的使用研究，展示了 **创作自由度** 与 **跨域交互**。 | STEAM 教育、儿童创意平台。 |

### 3. 趋势解读  
- **语音/文本双向桥接**：Phoenix 与 EchoAid 利用 **LLM** 将自然语言转为结构化编辑或实时文字，显著降低残障用户的操作门槛。  
- **多模态感知融合**：StreetReaderAI 将视觉信息（街景）与语音输出结合，提供“看不见也能感知”的无障碍体验。  
- **以用户社区共创为核心**：Deaf UX 评估、EchoAid、Capybara 等项目均在真实用户（或多元文化）即场参与下迭代，凸显**以共创驱动的可访问性设计**趋势。  
- **安全/健康情境的沉浸式训练**：VR 消防、Mixed‑Reality ADHD 支持、VR 交互选择（Adaptique）表明沉浸技术正从娱乐转向**专业化、情境化的行为干预**。

---

## Ⅱ. 隐私感知、AI 解释与人‑AI 协同决策（6 篇）

### 1. 主题共性  
- **核心问题**：当 AI 能够 **自动推断、记忆或推荐** 时，用户对 **隐私、控制权以及 AI 解释的可信度** 的认知差异极大。  
- **研究方法**：半结构化访谈、用户实验、情境模拟，重点捕捉**心理模型**、**行为倾向** 与 **错误风险**。  

### 2. 代表性工作与亮点  

| 编号 | 论文标题 | 研究焦点 | 主要发现 |
|------|----------|----------|----------|
| **[3]** | *On the Limits of Selective AI Prediction: A Case Study in Clinical Decision Making* | **选择性预测**（AI 主动 abstain）在临床诊断中的影响。 | 当模型错误展示时，临床准确率下降 (56% → 66%)；加入选择性预测后恢复至 64%。但**AI 退出会导致漏诊/漏疗率上升**（分别 +18%、+35%）。 |
| **[5]** | *Through Their Eyes: User Perceptions on Sensitive Attribute Inference of Social Media Videos by Visual Language Models* | VLM 对社交视频的 **敏感属性推断**（位置、人口统计、经济指标）以及用户的隐私担忧。 | 受访者认为推断“**异常准确**”，担心**未经授权的识别、监控与误判**；虽有自我防护措施，但对 AI 的防护能力普遍持怀疑态度。 |
| **[6]** | *Understanding Users' Privacy Perceptions Towards LLM's RAG‑based Memory* | LLM **检索增强生成（RAG）记忆** 的用户心理模型与隐私期待。 | 用户对记忆机制了解不完整；期待**细粒度的记忆管理**（审查、编辑、删除、分类）以及透明的使用说明。 |
| **[7]** | *Towards Aligning Personalized Conversational Recommendation Agents with Users' Privacy Preferences* | 将 **Contextual Integrity** 与 **Privacy Calculus** 融合，提出 **AI 主动对齐** 隐私偏好的框架。 | 通过**隐式/显式反馈**学习用户偏好，利用 **Pareto 优化** 在隐私与效用之间找平衡，列出 5 大实现挑战。 |
| **[16]** | *Can AI Explanations Make You Change Your Mind?* | 解释在 **可解释决策支持系统** 中的实际使用程度。 | 在线实验显示多数参与者 **不深入阅读解释**，导致解释对决策改变的影响受限；探讨了影响解释关注度的因素。 |
| **[17]** | *Bringing Everyone to the Table: An Experimental Study of LLM‑Facilitated Group Decision Making* | LLM（GPT‑4o）作为 **群体决策的促进者**，比较与人类主持人的效果。 | LLM 促进下 **信息共享最小值提升**，但整体决策质量（隐藏画像任务）未显著改善；提供 **GRAIL** 平台源码。 |

### 3. 趋势解读  
- **选择性展示并非万能**：临床实验（[3]）表明，即使 AI 选择不提供不可靠预测，也会产生 **“安全感下降导致的失误”**，提醒设计者在“**何时隐瞒**”与“**如何提示**”之间做更细致的权衡。  
- **隐私期望的细粒度化**：用户对 LLM 记忆（[6]）及推荐系统（[7]）均要求**可审计、可编辑、可删除**的记忆控制界面，呼吁把 **隐私管理接口** 融入交互流而非事后设置。  
- **解释的可读性危机**：实验（[16]）指出解释若不具备**可读性与即时价值**，用户会直接忽视；这对 XAI 研究提出了“**解释必须是“可操作的对话”**的设计需求。  
- **LLM 在协作中的辅助角色**：LLM 促进与人类促进在信息共享上表现相似，但对 **克服隐藏画像效应** 的帮助有限，提示未来工作应聚焦**如何引导深层信息揭露**而非仅提升信息量。  

---

## Ⅲ. 可视化、信息披露与认知框架（4 篇）

### 1. 主题共性  
- **信息呈现的结构化创新**（Conversational DNA、FuzzyVis、Disclosure Taxonomy）  
- **从认知/伦理视角审视**数据或对话的“**可见/不可见**”层面。  

### 2. 代表性工作  

| 编号 | 论文标题 | 创新点 | 目标/实验 |
|------|----------|--------|-----------|
| **[1]** | *Conversational DNA: A New Visual Language for Understanding Dialogue Structure in Human and AI* | 用 **生物学隐喻**（链、螺旋、颜色梯度）打造对话结构的可视化语言；展示 **情感流、复杂度、主题连贯性** 等多维信息。 | 对 **治疗对话** 与 **历史人‑AI 对话** 进行探索性可视化，发现传统统计无法捕获的模式。 |
| **[15]** | *Fuzzy Ontology Embeddings and Visual Query Building for Ontology Exploration* | **FuzzyVis** 将 **模糊本体嵌入** 与 **交互式可视化查询** 结合，让非专业用户通过拖拽逻辑运算符构建概念并进行近似检索。 | 在生物医药、法律等大型本体上进行案例研究，验证对“**细微信息需求**”的支持。 |
| **[18]** | *Designing for Disclosure in Data Visualizations* | 对 425 例可视化技术进行 **内容分析**，提出 **Disclosure Tactics（信息披露手段）** 分类体系，帮助设计者量化“显/隐”信息的设计权衡。 | 通过两到三个设计情境示例展示该 taxonomy 在 **伦理、个人化、工具研发** 中的应用价值。 |
| **[14]** (虽属车载对话，但与可视化关联不大) – 仍归入 **LLM 驱动的自然交互**，与本节主题略有交叉。 |

### 3. 趋势解读  
- **从“结构化呈现”到“隐私/伦理披露”**：Conversational DNA 强调 **多维度视觉映射**，而 Disclosure Taxonomy 则提醒设计者在可视化中 **主动声明信息隐藏策略**，两者共同推动 **可视化的透明度与解释力**。  
- **模糊语义检索的崛起**：FuzzyVis 将 **模糊逻辑 + 语义嵌入** 融合，为非专家提供 **“近似查询”** 能力，预示未来知识图谱交互会更倾向 **宽容误差、支持探索**。  

---

## Ⅳ. 脑‑机接口、神经康复与自适应交互（4 篇）

### 1. 主题共性  
- **提升真实场景下的实时解码**（EEGForceMap、CognitiveArm），聚焦 **信号来源定位、特征工程、模型压缩**，兼顾 **边缘计算资源受限** 与 **高准确率**。  
- **自适应交互模型**（Adaptique）在 **VR 环境** 中根据用户姿态与任务特性动态切换交互技术，以优化 **速度、准确度、舒适度、熟悉度** 四大目标。  

### 2. 代表性工作  

| 编号 | 论文标题 | 方法核心 | 关键结果 |
|------|----------|----------|----------|
| **[8]** | *Improving Continuous Grasp Force Decoding from EEG with Time‑Frequency Regressors and Premotor‑Parietal Network Integration* | 提出 **EEGForceMap**：从 **前运动‑顶叶网络** 抽取时频特征，配合线性/非线性/深度回归模型。 | 在 WAY‑EEG‑GAL 数据集上，R² 提升 **61.7%（主体特定）** 与 **55.7%（主体通用）**，显著超越
