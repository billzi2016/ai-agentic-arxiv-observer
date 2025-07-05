# 2025-07-02 · cs.HC · Part 1/1

> 论文数：17 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑07‑02 cs.HC（Human‑Computer Interaction）每日研究动态报告**  
（共 17 篇论文，按照主题聚类、核心贡献、技术特点、应用场景以及对未来的启示展开，力求让非专业读者也能抓住每项工作的本质）

---

## 一、热点方向概览

| 方向 | 关键议题 | 代表性论文 (序号) |
|------|-----------|------------------|
| **AI‑驱动的专业训练与教育** | 通过多模态感知、仿真或大语言模型（LLM）提供客观、可量化的学习反馈，实现高风险/高成本领域的安全、有效训练。 | ① AI Meets Maritime Training, ③ Drone‑Assisted Inspection VR, ⑩ PAL (palliative‑care), ⑪ Healthy Choice, ⑬ LLM in Education |
| **LLM 在可视化、交互与评估中的协助** | LLM 充当“代码合成助手”、对话策略生成器或评估裁判，降低技术门槛、提升可解释性。 | ② LLM‑Assisted Visualization Retargeting, ⑧ Form‑Based Chatbot Design, ⑭ EvalAssist, ⑫ StorySpace（间接） |
| **人机协同与社会价值导向的设计** | 关注老年人、学术社区、跨文化健康、空间与情感设计的共创过程，强调“AI 为人服务”而非取代人类。 | ④ AI Co‑Creation for Elderly Migrants, ⑤ Community Care in Academia, ⑥ Pluriversal Conversational AI, ⑦ Human‑Machine Space Design, ⑨ Spatial TUI, ⑫ StorySpace |
| **文化/情感适配的交互技术** | 研究 LLM、对话系统在不同文化语境下的情感表达与接受度，探索跨文化“情感机器人”。 | ⑥ Pluriversal CAI, ⑭ EvalAssist（风险评估视角）, ⑯ LLM‑Generated Culture‑Specific Tactile Interaction |
| **可解释性、伦理与公平** | 针对算法决策的解释、递增式纠正路径以及公平的支持网络，提供可视化、交互式的帮助工具。 | ⑤ Community Care, ⑭ EvalAssist, ⑯ Affective Touch, ⑰ ReVise (Algorithmic Recourse) |
| **硬件创新与感知交互** | 从眼动电极布局到深度感知的轻量硬件，实现无侵入、低功耗的人体交互。 | ① Eye‑tracking in Maritime Training, ⑮ VergeIO (Depth‑Aware Eye Interaction) |

> **总体趋势**：**“AI + 人类社会/文化”** 正在从“技术展示”向“可衡量的社会价值”快速转型。多模态感知、LLM 与可解释交互界面成为实现这一目标的核心技术。

---

## 二、代表性工作细分

### 1. AI‑驱动的专业训练与教育

| 编号 | 论文标题 | 关键技术 | 场景与实验 | 主要贡献 |
|------|----------|----------|------------|----------|
| ① | **AI Meets Maritime Training: Precision Analytics for Enhanced Safety and Performance** | - 眼动追踪 + 瞳孔扩张分析 <br> - 专属海事语音‑to‑text <br> - 基于声调的压力检测 <br> - 大语言模型（LLM）用于通信正确性校验 | 在高压海事模拟情境中，采集海员的视觉、语言与声学信号。 | - 三大子任务准确率均> 90%（视觉 ≈ 92%，语音 ≈ 91%，压力 ≈ 90%）<br>- 首次实现“客观、实时”三维表现（注意力、语言合规、压力）<br>- 为高危海上操作提供可量化的训练反馈。 |
| ③ | **Analysis of Drone‑Assisted Building Inspection Training in VR vs 2D Monitor Display: an EEG Study** | - EEG 与动态因果建模（Dynamic Causal Modeling）<br>- VR 与 2D 监视器两种显示方式对脑区连通性的比较 | 受试者执行建筑能耗审计任务，记录脑活动并分析信息流动路径。 | - 发现 VR 与 2D 在单向连通模式上相似，验证两种模式均能激活视觉审查相关脑区。<br>- 为 “认知状态监测 + 自适应自动化” 提供神经科学依据。 |
| ⑩ | **PAL: Designing Conversational Agents as Scalable, Cooperative Patient Simulators for Palliative‑Care Training** | - 大语言模型（GPT 系列）驱动的情感化患者对话 <br>- 多模态（文字+语音）交互 <br>- 基于同理心框架的结构化反馈 | 与 17 位美国医学生/临床医生进行混合方法实验，评估可用性与情感真实性。 | - 证实 LLM 能生成具情感层次的护理对话，降低高成本标准化患者的依赖。<br>- 揭示“情感真实度” 与“反馈可适配性” 之间的设计张力。 |
| ⑪ | **A Theory‑driven and AI‑enhanced Simulation Platform for Cultivating Nutrition Literacy** | - 理论驱动的情境学习模型 <br>- AI 辅助的产品选择情境仿真 | 114 名不同背景的大学生完成模拟选购任务，收集使用感受。 | - 高满意度（有用性 & 易用性），表明 AI‑仿真可有效提升公共健康教育的参与度。 |
| ⑬ | **The Revolution Has Arrived: What the Current State of Large Language Models in Education Implies for the Future** | - 综合综述：LLM 在教育技术中的应用、成功案例、失败教训 <br>- 设计挑战（可信度、可解释性、教学适配） | 全面审视 2022‑2025 三年间的 LLM 教育案例，提出未来教育技术的设计原则。 | - 预测 LLM 将成为“默认交互方式”，并为教育技术的伦理、可持续性提供路线图。 |

**共性**：均围绕“客观评估 + 可扩展训练”展开，利用 **多模态感知 + 大语言模型** 实现**实时、可量化**的学习反馈；**差异**在于应用领域（海事、建筑、医学、营养）与评估手段（视觉/语音/EEG）不同。

---

### 2. LLM 在可视化、交互与评估中的协助

| 编号 | 论文标题 | 关键技术 | 评估维度 | 主要发现 |
|------|----------|----------|----------|----------|
| ② | **Challenges & Opportunities with LLM‑Assisted Visualization Retargeting** | - 两种 LLM 工作流：① 完全代码生成；② 结构化程序合成（LLM 提供视觉编码信息） | 多数据集、多图表复杂度下的迁移成功率、错误类型 | - 两种方法均在 **数据未预处理** 时出现显著失败。<br>- 提出“结构化引导” 能降低语法错误，但对数据转化的依赖仍是瓶颈。 |
| ⑧ | **Bridging UI Design and chatbot Interactions: Applying Form‑Based Principles to Conversational Agents** | - 将 GUI 的 “Submit / Reset” 隐喻映射到 LLM Prompt 中的 **Explicit Task Tokens** <br>- 利用 **Chain‑of‑Thought (CoT)** 记录会话状态 | 酒店预订与客户管理两类任务的对话连贯性、用户满意度、任务完成效率 | - 通过“明确的确认/重置指令”，显著提升多轮任务的上下文保持率，降低用户混淆。 |
| ⑭ | **EvalAssist: A Human‑Centered Tool for LLM‑as‑a‑Judge** | - 在线评估准则编辑器 <br>- Prompt‑chaining 与 UNITXT 开源库 <br>- 专门训练的 “风险/危害检测” LLM | 评估流程时间、重复利用性、风险检测准确度 | - 为数百内部用户提供“一键式”评估模板，显著压缩模型/提示比较的工作量。 |
| ⑫ | **StorySpace: Technology supporting reflection, expression, and discourse in classroom narrative** | - 面向高中课堂的交互介面（未明细技术） | 学生对叙事的反思与表达 | - 通过复杂叙事表现激发学生的“情境沉浸感”，对课堂叙事的技术支撑提供案例。 |

**共性**：均尝试 **将 LLM 从“生成文本”扩展到“辅助交互/评估流程”**，强调**结构化提示** 与 **可重复使用的评估准则**。**创新点**在于把传统 GUI/UX 设计原则显式化为 LLM 可理解的任务标签，从而提升对话或代码的可控性。

---

### 3. 人机协同与社会价值导向的设计

| 编号 | 论文标题 | 研究对象 | 交互方式 | 社会价值 |
|------|----------|----------|----------|----------|
| ④ | **Crafting Hanzi as Narrative Bridges: An AI Co‑Creation Workshop for Elderly Migrants** | 老年迁徙者（无数字素养） | 口述 + 手工汉字（小篆） + LLM 提供字形建议 | 赋予老年人 **叙事主体性**，AI 充当**软性助理**而非创作者。 |
| ⑤ | **Designing for Community Care: Reimagining Support for Equity & Well‑being in Academia** | 学术界教师、职员、学生 | 参与式设计工作坊（HCI 方法 + Care Ethics） | 将 **同行支持网络** 从“非正式/不平等”转向 **结构化、可持续、包容** 的系统。 |
| ⑥ | **Towards culturally‑appropriate conversational AI for health in the majority world** | 拉美地区普通民众 & 健康专业人士 | 参与式研讨 + 本土化对话需求调研 | 提出 **“Pluriversal Conversational AI”** 框架，强调 **经济、政治、地理** 等宏观因素在文化对齐中的作用。 |
| ⑦ | **Human‑Machine Collaboration‑Guided Space Design** | 建筑师、空间使用者 | ML 自动化生成 + 人类情感/文化调节 | 案例展示 **办公/住宅** 场景下，机器提供 **效率**、人类提供 **情感审美**，实现“效率+情感”并存的设计流程。 |
| ⑨ | **Spatial tangible user interfaces for cognitive assessment and training** | 认知评估与训练受试者 | **Cognitive Cubes**（空间形态的实体 TUIs） | 证明 **空间 TUIs** 能在 **空间能力** 评估与训练上提供比传统屏幕更直观的交互。 |
| ⑫ | **StorySpace**（已在上表出现） | 高中学生 | 多媒体叙事平台 | 通过技术激发课堂叙事的 **复杂性** 与 **乐趣**，提升学生的 **反思能力**。 |

**共性**：这些工作将 **AI 视作协作伙伴**，关注 **弱势或易被忽视人群**（老年人、学术从业者、发展中国家用户），并通过 **共创、参与式设计** 把技术嵌入具体社会情境。**亮点**在于 **跨学科方法**（HCI、社会学、语言学）与 **真实用户参与** 的深度融合。

---

### 4. 文化/情感适配的交互技术

| 编号 | 论文标题 | 关注点 | 关键实验 | 结论 |
|------|----------|--------|----------|------|
| ⑥ | 同上 | **健康聊天机器人** 的文化适配 | 拉美工作坊、定性访谈 | 文化适配不只是语言层面，还需 **经济、政策、物流** 的整体视角；提出 **Pluriversal** 框架。 |
| ⑯ | **Exploring LLM‑generated Culture‑specific Affective Human‑Robot Tactile Interaction** | **触觉情感表达**（机器人‑人） | 3 种 LLM（GPT‑3.5、GPT‑4、GPT‑4o）产生 12 种情感的触摸描述；90 人跨文化评估 | - 文化匹配时，6/12 情感能被正确解码（社交情感更易识别）。<br>- 人→机器人触摸更被接受；机器人→人时易被视为“侵扰”。<br>- 文化不匹配显著降低解码准确率并增加不适感。 |
| ④ | 同上（AI 协作绘制汉字） | 通过 **AI 辅助的象形文字** 表达迁徙记忆 | 工作坊记录 | AI 在 **提供符号建议** 时不直接生成内容，保持 **叙事主动权** 给老人。 |

**趋势**：LLM 已能生成**跨文化情感表达**（语言、触觉），但 **文化匹配度** 与 **角色期待** 成为决定接受度的关键变量。未来工作需要 **情境感知的多模态适配**（不仅文本，还包括触觉、视觉等）。

---

### 5. 可解释性、伦理与公平

| 编号 | 论文标题 | 技术/方法 | 目标用户 | 关键贡献 |
|------|----------|-----------|----------|----------|
| ⑤ | **Designing for Community Care** | Care‑Ethics + 参与式 HCI | 学术界全体成员 | 设计 **结构化的同辈支持网络**，提升公平与可持续性。 |
| ⑭ | **EvalAssist** | LLM‑as‑judge 框架 + 交互式准则编辑 | ML 研究者、模型评估者 | 将评估过程**模块化、可复用**，并加入 **风险检测**，提升评价的透明度。 |
| ⑯ | **LLM‑generated Culture‑specific Affective Touch** | LLM 触觉描述 + 人类实验 | 机器人使用者（跨文化） | 揭示 **情感触觉** 在跨文化交互中的不对称性，为 **伦理设计** 提供数据支持。 |
| ⑰ | **ReVise: A Human‑AI Interface for Incremental Algorithmic Recourse** | 可视化递增式纠正规划 + 人机交互 | 求职者、贷款申请人等数据主体 | 首次提供 **增量步进** 的解释性工具，帮助用户在 **现实约束** 下制定可执行的改进路径。 |

**共同点**：将 **透明度与用户可控性** 置于技术实现的核心，用 **交互可视化** 或 **参与式共创** 方法降低 *算法黑
