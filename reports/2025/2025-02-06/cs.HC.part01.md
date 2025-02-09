# 2025-02-06 · cs.HC · Part 1/1

> 论文数：17 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑02‑06 cs.HC（Human‑Centric Computing）每日研究动态报告**  
（基于当日 17 篇论文的标题与摘要，严格遵循原文信息，未作任何推断）

---

## 一、热点概览

| 主题 | 关键趋势 | 代表性论文（编号） |
|------|----------|-------------------|
| **AI‑驱动的交互增强** | 大语言模型（LLM）或生成式 AI 被用于 **代码编辑、邮件回复、诈骗检测、教育机器人、教程助理、情境感知** 等多种日常工作与学习场景，强调 **人‑机协同、可解释性、实时性**。 | 2、7、9、10、11、13 |
| **多模态与可视化创新** | 通过 **图像、音频、视频、触觉** 等多种感官通道提升 **信息呈现、反思、沉浸感**；同时在 **文档可视化** 与 **社交媒体布局** 上引入自动化美学评估。 | 1、5、8、15、16、17 |
| **远程监测与健康支持** | 将 AI‑RPM（Remote Patient Monitoring）与多模态数据融合，用于 **青少年脑震荡后的心理健康早期检测**，并在 **专业医护工作流** 中实现可定制化界面。 | 3 |
| **协同创作与知识共享** | 通过 **弹幕过滤/聚类、数据共享平台、沉浸式学习案例标准化** 等工具，帮助用户在 **科学视频、gig 工作、沉浸式教学** 中更高效地组织与获取集体知识。 | 4、14、12 |
| **新型交互范式探索** | **代码塑形（Code Shaping）**、**前端 Diffusion 多代理系统**、**面部振动定位实验**，展示了 **自由手绘、AI‑辅助代码生成、触觉反馈** 在特定专业与残障场景的可行性。 | 2、6、17 |
| **认知 AI 架构进化** | 在 **记忆治理、推理模块化、长期连续性** 上提出系统化框架，旨在解决 **LLM 持续学习、偏见控制、伦理合规** 等核心瓶颈。 | 13 |

> **总体趋势**：2025 年的 HCI 研究正围绕「**生成式 AI + 多模态**」展开，大量工作探讨 **如何让 AI 成为人类能力的放大器而非替代者**，并通过 **实验验证**（用户研究、现场调研、对比实验）提供可操作的设计指引。

---

## 二、代表性工作细分

### 1. AI‑辅助内容创作与呈现

| 编号 | 论文题目 | 核心贡献 | 方法/系统 | 实验/评估 |
|------|----------|----------|-----------|------------|
| **1** | *How to Make Your Multi‑Image Posts Popular?* | 系统性分析 **九宫格**（9‑grid）在社交媒体上的排版美学，提出 **四种布局方案**（顺序‑美学、中心‑美学等），并提供实证证据说明 **基于美学质量的布局优于其他方案**。 | 采用 **用户偏好调研** + **两类排序序列**（Sequential, Center‑Prioritization） → 生成四套布局；使用 **体验中心评价** 收集用户对同一图组不同布局的偏好。 | 参与者标注多套布局，结果显示 **美学质量导向的布局显著提升吸引力**，为内容创作者提供可操作的排版建议。 |
| **5** | *GistVis: Automatic Generation of Word‑scale Visualizations from Data‑rich Documents* | 首次构建 **自动化“文字级”可视化管线**，从自然语言描述中抽取 **数据洞察** 并生成对应图形。 | 四模块流水线：**Discoverer（LLM 发现数据点） → Annotator（LLM 标注） → Extractor（结构化提取） → Visualizer（规则化图形生成）**；后两段利用可视化设计知识。 | 技术评估：对 Discoverer 进行对比实验；对 Annotator 进行消融实验。用户研究（N=12）表明 **准确率提升 5.6%**，且 **心理负荷 & 认知努力显著下降**（p<0.05）。 |
| **6** | *Frontend Diffusion: Empowering Self‑Representation of Junior Researchers and Designers Through Multi‑agent System* | 将 **文本提示 + 手绘布局** 交给多代理系统，自动生成 **完整前端代码**，帮助初学者实现个人/职业形象的数字化展示。 | 多代理框架：用户绘制草图 + 提供文字描述 → AI 代理协同生成 HTML/CSS/JS，随后返回可编辑的代码。 | 13 名初级研究者/设计师的用户研究显示：**AI 被视为能力增强器**，强调 **双向对齐（human‑AI alignment）** 的重要性。 |
| **2** | *Code Shaping: Iterative Code Editing with Free‑form AI‑Interpreted Sketching* | 引入 **“代码塑形”** 概念：在代码与控制台输出上直接绘制 **自由手绘注释**，AI 解释并执行相应的编辑。 | 三阶段设计研究（18 位程序员）探索 **草图 → AI 解释 → 代码编辑** 的交互链路，提出 **交互设计原则**（如草图语言一致性、编辑回馈机制）。 | 通过现场实验展示两种真实使用场景，阐述 **程序员如何利用草图进行迭代式编辑**。 |
| **7** | *Understanding and Supporting Formal Email Exchange by Answering AI‑Generated Questions* | 将 **邮件回复流程拆解为一组简短问答**，让用户仅回答 LLM 自动生成的问题即可得到完整邮件草稿，降低撰写负担。 | 系统 **ResQ**：LLM 读取来信 → 生成 **针对性问答**；用户回答后系统合成回复。 | 控制实验（12 人）+现场实验（8 人）表明 **回复效率提升、工作负荷降低**，且 **邮件质量保持**；对人际关系与沟通动态的影响亦进行讨论。 |
| **9** | *“It Warned Me Just at the Right Moment”: Exploring LLM‑based Real‑time Detection of Phone Scams* | 将 **LLM** 用于 **通话实时诈骗检测**，通过分析对话文本推断 **欺诈意图**，并即时向用户发出警示。 | 先对电话诈骗进行 **行为建模**，再在对话流中调用 LLM 进行 **意图评估**；通过实验调节 **召回‑及时性** 的权衡。 | 实验评估模型 **精度/召回**，并分析影响因素（如对话长度、语言风格），为后续 **精细调参** 提供方向。 |
| **10** | *Echo‑Teddy: Preliminary Design and Development of Large Language Model‑based Social Robot for Autistic Students* | 将 **LLM** 融入实体社交机器人，面向 **自闭症学生** 提供自然、可适配的社交互动。 | 软硬件结合：Raspberry Pi、定制语音模块、基本电机；核心对话由 **LLM** 驱动，支持 **可定制、伦理审查、年龄适配**。 | 通过 **开发者反思‑行动** 与 **专家访谈** 收集设计原则；原型评估指出 **界面、教育价值、部署可行性** 待提升。 |
| **11** | *VTutor: An Open‑Source SDK for Generative AI‑Powered Animated Pedagogical Agents with Multi‑Media Output* | 首个 **开源 SDK** 将 **LLM** 与 **高保真动画**、**实时嘴形同步**、**WebGL 渲染** 相结合，支撑 **多媒体学习代理（APA）** 的快速构建。 | 架构：LLM 负责 **个性化反馈**，动画引擎负责 **嘴形/表情同步**，WebGL 实现 **网页端无缝呈现**；支持 2D/3D 角色模型。 | 通过案例展示 SDK 可实现 **情感共鸣、情境适配** 的教学代理，鼓励社区共建，提升 **可信 AI 教育** 的技术可及性。 |
| **13** | *Cognitive AI framework 2.0: advances in the simulation of human thought* | 提出 **统一记忆治理框架**（短期、长期记忆 + 记忆审计/选择性持久化），并划分 **逻辑、创意、类比** 推理模块，对 **LLM** 进行 **检索增强生成** 而非内部参数改动。 | 框架核心：**Governed Memory Architecture**，含 **算法相关性校验、选择性持久化、审计追踪**；外部记忆通过 **RA‑G（Retrieval‑augmented Generation）** 与 LLM 交互。 | 论文为概念性阐述，提供 **可扩展性、偏见缓解、伦理合规** 的实现路径，为后续 **连续学习与多模态认知交互** 打下基础。 |

> **共同点**：几乎所有工作都把 **LLM** 视为“思考核心”，但通过 **外部记忆、插件模块、交互层** 来实现 **任务特化** 与 **人机协同**。在 UI/UX 层面，**可视化、可编辑的草图、问答拆解** 成为降低认知负荷的关键手段。

---

### 2. 多模态反思、沉浸式体验与可视化

| 编号 | 论文题目 | 核心贡献 | 方法/系统 | 实验/评估 |
|------|----------|----------|-----------|-----------|
| **8** | *Enhancing Deliberativeness: Evaluating the Impact of Multimodal Reflection Nudges* | 探索 **文本、图片、视频、音频** 四种模态在 **反思 nudges** 中的效用，区分 **直接（persona）** 与 **间接（storytelling）** 两类 nudges。 | 两轮用户研究（N=20 & N=200）：第一轮确定 **偏好模态**（文本‑persona、视频‑storytelling），第二轮测量 **对 deliberation quality** 的影响。 | 结果显示 **不同模态对 deliberation 质量产生显著且互补的影响**，为在线 deliberation 平台的 **包容性 nudging** 提供设计依据。 |
| **15** | *From Brick to Click: Comparing LEGO Building in Virtual Reality and the Physical World* | 对比 **实体、VR、VR+超能力** 三种环境下的 **LEGO 拼装** 体验，聚焦 **创意自由度、任务效率、沉浸感**。 | 22 名参与者完成 **结构化组装** 与 **自由创作** 两类任务；在 VR 中加入 **“超能力”**（如瞬间定位、部件复制）。 | 发现 **VR+超能力** 在 **自由创作** 中最受青睐，实体仍在 **效率** 与 **触觉反馈** 上占优势。提出 **自动化与用户控制平衡** 的设计建议。 |
| **16** | *Ego vs. Exo and Active vs. Passive: Investigating the Individual and Combined Effects of Viewpoint and Navigation on Spatial Immersion and Understanding in Immersive Storytelling* | 探索 **视角（ego vs. exo）** 与 **导航方式（active vs. passive）** 对 **沉浸感、情节理解** 的独立与交叉影响。 | 将四个 **Web‑based 3D 故事** 移植至沉浸平台，进行 **24 人用户实验**，测量偏好、沉浸度、内容理解等指标。 | **egocentric+active** 组合提升 **agency & engagement**；**exocentric+passive** 更有助于 **内容聚焦**；视角对理解有边缘显著性，导航对沉浸感影响显著。 |
| **17** | *Localization of Vibrotactile Stimuli on the Face* | 首次系统化评估 **面部振动马达** 的 **定位准确度**，为面部触觉交互提供基础数据。 | 采用 **离线硬币振动马达阵列** 在面颊进行 **离散刺激**，让参与者指认刺激位置，参照已有 **手部/前臂** 研究方法。 | 结果为后续 **面部 haptic 反馈装置**（如残疾人信息通道）提供 **感知阈值与分辨率** 参数，填补该部位的实验空白。 |

> **趋势解读**：多模态（尤其是 **视觉+音频/视频**）在 **反思与沉浸** 中被证实能够提升 **认知深度** 与 **情感投入**；同时 **触觉（vibrotactile）** 的探索拓展了人机交互的感官维度，预示未来 **全感官 UI** 的研发方向。

---

### 3. AI‑驱动的健康与安全监测

| 编号 | 论文题目 | 核心贡献 | 方法/系统 | 实验/评估 |
|------|----------|----------|-----------|-----------|
| **3** | *More Modality, More AI: Exploring Design Opportunities of AI‑Based Multi‑modal Remote Monitoring Technologies for Early Detection of Mental Health Sequelae in Youth Concussion Patients* | 通过 **三阶段（访谈‑界面设计‑评估）** 研究，提出 **AI‑RPM**（AI‑augmented Remote Patient Monitoring） 结合 **多模态数据**（行为、活动、合规性）帮助 **青少年脑震荡后焦虑/抑郁/自杀倾向** 的早期检测。 | 访谈 6 位专业 concussion 临床医生 → 提炼 **信息收集与决策痛点** → 设计 **定制化 clinician‑facing 界面** 融合 AI‑RPM；后续与同等医生进行 **设计评估**。 | 评估表明 **多模态 AI‑RPM** 能提升医师决策支持，且 **可定制化界面** 被视为关键需求；同时提出 **工作负载管理** 与 **伦理设计** 的注意点。 |
| **9** | *“It Warned Me Just at the Right Moment”: Exploring LLM‑based Real‑time Detection of Phone Scams* | 同上文第 9 条，重点在 **安全监测** 领域。 | 通过 **LLM 语义意图识别** 实时评估通话内容，将 **欺诈风险** 以警示形式即时呈现给用户。 | 实验展示 **精度‑召回平衡** 的调参空间，为 **实时安全防护** 提供技术路径。 |

> **共性**：两篇作品都强调 **AI 在高风险、时间敏感场景**（健康评估、诈骗防护）的 **实时决策** 与 **人机协作**，并通过 **现场/现场实验** 把握 **医生或普通用户的实际工作负荷**。

---

### 4. 知识共享、协同与数据透明

| 编号 | 论文题目 | 核心贡献 | 方法/系统 | 实验/评估 |
|------|----------|----------|-----------|-----------|
| **4** | *CoKnowledge: Supporting Assimilation of Time‑synced Collective Knowledge in Online Science Videos* | 针对 **弹幕（dan
