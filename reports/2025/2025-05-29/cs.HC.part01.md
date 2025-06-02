# 2025-05-29 · cs.HC · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑05‑29 cs.HC（Human‑Computer Interaction）研究动态报告**  
*基于当日 arXiv 收录的 19 篇论文标题与摘要，严格依据原文信息撰写。报告按主题聚类，先概述热点方向，再逐篇解读核心贡献、技术手段、实验场景及潜在应用价值，并结合学术与产业趋势提出后续关注点。*  

---

## Ⅰ 热点方向概览

1. **安全感知与自动驾驶人机交互**  
   - 驾驶员对车载安全监测系统的接受度（[1]）  
   - 公众对自动驾驶技术的信任与教育模型（[8]）  
   - 融合主观风险评估与眼动数据的自然驾驶轨迹数据集（[19]）  

2. **辅助技术与数字可及性**  
   - 针对脑性视觉障碍（CVI）的视觉辅助技术缺口（[3]）  
   - 基于眼动的共享控制机器人臂原型与用户调研（[5]）  
   - 虚拟/增强现实在健康护理中的可访问性方案（[17]、[18]）  

3. **LLM‑驱动的人机协同与教育创新**  
   - 大规模“模拟用户”代理用于 UX 研究（[2]）  
   - AI‑赋能的创业计划写作脚手架（[7]）  
   - 政策研究中的 LLM 经验合成系统（[12]）  
   - 基于日程的压力干预信息生成（[13]）  
   - 通过 LLM 支撑的第二语言群体对话 AR 应用（[14]）  

4. **可视化交互与沉浸式分析**  
   - 跨视图数据关系的交互追踪技术 iTrace（[4]）  
   - 脑数字孪生（Digital Twin Brain）可视分析平台 DTBIA（[11]）  

5. **元认知与批判性思维支持**  
   - 在生成式 AI 搜索中加入元认知提示以提升批判性思考（[16]）  
   - 人类同理心向量驱动的特教抑郁评估框架（[9]）  

6. **人机交互中的几何误差与感知偏差**  
   - 解决 VR 中的调焦‑收敛冲突（VAC）并通过着色器校正（[6]）  
   - 立体 HMD 几何错误对距离感知的影响与实时校准（[10]）  

7. **众包与数字孪生的伦理与效率**  
   - 将数字孪生（个人化 AI）嵌入众包工作流以保持数据真实性（[15]）  

---

## Ⅱ 代表性工作分主题详解  

### 1. 自动驾驶安全与公众感知  

| 论文 | 核心贡献 | 方法/实验 | 场景/应用 |
|------|----------|-----------|-----------|
| **[1] Evaluating Driver Perceptions of Integrated Safety Monitoring Systems for Alcohol Impairment and Distraction** | 首次系统性调查美国驾驶员对 **酒精检测+分心监测** 车载安全系统的感受，揭示舒适度、信任、隐私与采纳意愿之间的权衡。 | 通过对 115 名美国参与者的问卷调研，量化对 **眼动监测**（非侵入式）与 **酒精检测装置**（侵入式）的偏好；并统计隐私、数据本地化、系统可靠性等因素的影响力度。 | 为汽车制造商提供设计指引：倾向于 **本地处理、匿名化** 的轻度介入方案，以提升信任并降低隐私顾虑。 |
| **[8] Self‑driving technologies need the help of the public: A narrative review of the evidence** | 综合文献回顾，构建 **公众信任、风险感知、数据治理、责任机制** 四维模型，阐明宣传教育在自动驾驶技术商业化中的关键作用。 | 采用叙事综述方法，梳理学术与行业报告，提炼出 **误解‑风险‑滥用** 循环；并提出基于 “**正确信息‑恰当时间‑合适形式**” 的可扩展教育框架（PAVE 项目产出）。 | 为政府、产业协会提供 **公共参与** 与 **透明沟通** 的路径建议，帮助防止技术早期失信导致的“错用/不用”。 |
| **[19] RISEE: A Highly Interactive Naturalistic Driving Trajectories Dataset …** | 构建 **RISEE** 数据集：在自然驾驶轨迹基础上加入 **主观风险评分** 与 **眼动行为** 两类人因信息。 | 1) 采用无人机在高速匝道实景拍摄，获取高真实度场景；2) 将精选交互情境搬入仿真平台生成 **第一人称视角（FPV）** 视频；3) 101 位受试者观看并提供 3567 条风险评级、2045 条眼动片段。 | 为自动驾驶决策、规划算法引入 **以人类感知为导向的评估指标**，促进安全关键场景的模型校准。 |

> **共性**：三篇工作均聚焦 **安全感知** 与 **人机信任**，分别从 **技术接受度调查**、**公众教育模型**、**数据资源构建** 三个层面提供支撑。  
> **差异**：[1] 侧重 **车内感知技术的隐私‑信任平衡**；[8] 强调 **宏观社会治理与沟通策略**；[19] 通过 **高质量数据** 为 **算法验证** 奠基。  

---

### 2. 辅助技术与数字可及性  

| 论文 | 核心贡献 | 方法/实验 | 场景/应用 |
|------|----------|-----------|-----------|
| **[3] Vision‑Based Assistive Technologies for People with Cerebral Visual Impairment: A Review and Focus Study** | 揭示视觉辅助技术（VBAT）在 **脑性视觉障碍（CVI）** 患者上的研究空白，并通过 **三项定性实验（共 7 人）** 报告使用挑战与需求。 | 系统性文献检索 + 3 个焦点访谈/任务实验，比较 **CVI 与传统低视力** 的技术需求差异。 | 为 HCI 与 assistive tech 研究者指明 **CVI 专属需求**（如空间认知、注意缺陷）并呼吁针对性设计。 |
| **[5] Eye‑tracking‑Driven Shared Control for Robotic Arms: Wizard of Oz Studies to Assess Design Choices** | 提出 **眼动导向共享控制** 框架，利用 **Wizard‑of‑Oz** 模拟自动化层，以快速评估不同交互设计对身体残障用户的适配性。 | 两阶段研究：① 面向残障用户的需求问卷；② 在实验室中通过实验者代替自动化实现 **共享控制** 场景，收集用户体验与可用性反馈。 | 为残障辅助机器人提供 **眼动作为高层次意图输入** 的设计参考，降低全自动系统的实现门槛。 |
| **[6] Investigating A Geometrical Solution to the Vergence‑Accommodation Conflict for Targeted Movements in Virtual Reality** | 基于 **几何模型** 将 **调焦‑收敛冲突（VAC）** 表现为 **视差角常量偏移**，并在 Unity 着色器中实现实时校正。 | 实验 1：3D 指点任务验证模型对运动欠冲的预测；实验 2：植入校正 shader，比较运动误差提升约 **30 %**。 | 为 HMD 开发者提供 **软件层面的 VAC 补偿** 方案，提升交互精度与沉浸感。 |
| **[10] Perceptual Sensitivity to Stereo Geometry Errors in Head‑Mounted Displays** | 构建 **几何误差框架**，预测 HMD 渲染相机或视点偏移导致的 **距离感知误差**（过估或低估），并在 Quest 3 上配合眼动实时校正。 | 五组实验系统验证几何误差对主观距离的影响；随后通过 **实时视觉反馈** 动态重映射视‑动映射，恢复精准的抓取距离。 | 为 VR/AR 开发者提供 **可量化的几何校准方法**，兼顾硬件误差与用户感知。 |
| **[17] Advancing Digital Accessibility: Integrating AR/VR and Health Tech for Inclusive Healthcare Solutions** | 对 **AR/VR 在医疗保健**（远程会诊、患者教育、康复等）中的 **可访问性** 进行系统综述，指出技术、成本、法规三大瓶颈并给出对策。 | 文献回顾 + 案例分析，重点评估 **听觉、视觉、运动障碍** 患者的交互需求。 | 为医疗设备研发提供 **可访问性设计准则**，推动 AR/VR 在健康领域的公平使用。 |
| **[18] Advancing Digital Accessibility In Digital Pharmacy, Healthcare, And Wearable Devices** | 在 **数字药房、健康监测可穿戴** 场景下，梳理 WCAG、ADA 等标准的合规需求，并提出 **AI 驱动语音、触觉反馈** 的技术路线。 | 综合法规、可用性指南与前沿技术（AI、语音、触觉），提供 **全链路可访问性框架**。 | 为医疗信息系统与可穿戴厂商提供 **合规‑技术融合** 的实现路径。 |

> **共性**：以上工作均围绕 **“技术与残障/可访问性需求匹配”** 进行：从需求调研（[3]、[5]）到几何模型/校准（[6]、[10]），再到宏观行业可及性评估（[17]、[18]）。  
> **创新点**：  
> - 首次把 **眼动信号** 与 **共享控制** 结合进行 *Wizard‑of‑Oz* 评估（[5]）。  
> - 通过 **几何模型+Shader 校正** 在软件层面显著降低 VAC 对运动精度的负面影响（[6]）。  
> - 在 HMD 中引入 **实时视‑动映射校准**，实现对几何误差的感知补偿（[10]）。  

---

### 3. LLM‑驱动的人机协同与教育创新  

| 论文 | 核心贡献 | 方法/实验 | 场景/应用 |
|------|----------|-----------|-----------|
| **[2] Free Lunch for User Experience: Crowdsourcing Agents for Scalable User Studies** | 提出 **Crowdsourcing Simulated User Agents**，利用 **大规模生成式模型的个人画像** 作为可招聘、可筛选的模拟参与者，实现 **上百** 虚拟玩家的游戏原型评估。 | 将 **billion‑scale profile assets** 进行模块化管线化处理，构建 **Agent Crowdsourcing Toolkit**；在游戏原型实验中比较 **10 人真实实验 → 20 人在线实验 → 数百模拟玩家**，发现 **12.8 个模拟用户 ≈ 1 人真实本地用户**。 | 为 UX 研究提供 **低成本、快速、可重复** 的用户研究替代方案，尤其适用于早期概念验证。 |
| **[7] Designing the Future of Entrepreneurship Education: Exploring an AI‑Empowered Scaffold System for Business Plan Development** | 通过 **定性访谈** 揭示创业教育中对 **AI 脚手架系统** 的三大需求：业务计划掌握、学习目标对齐、系统自适应。 | 访谈教师与学生，提炼出 **AI‑赋能脚手架** 的概念框架，强调 **人类导师的持续作用** 与 **AI 的个性化建议**。 | 为高校创业课程提供 **AI 辅助的个性化教学平台** 设计指引。 |
| **[9] Human Empathy as Encoder: AI‑Assisted Depression Assessment in Special Education** | 引入 **Human Empathy as Encoder (HEAE)**，将教师对学生的 **“同理心向量”(Empathy Vector)**（9 维、基于 PHQ‑9）与学生叙事文本共模态融合，用于 **抑郁严重程度** 分类。 | 多模态融合模型（文本 + 同理心向量）经实验优化，实现 **7 级严重度分类 82.74 %** 的准确率；强调透明、负责的情感计算。 | 为特殊教育场景提供 **人‑AI 协作的情感评估工具**，兼顾伦理与可解释性。 |
| **[12] PolicyPulse: LLM‑Synthesis Tool for Policy Researchers** | 开发 **PolicyPulse**，利用 LLM 从在线社区讨论中抽取 **主题‑引用对**，帮助政策研究者快速构建 **经验式论据**。 | 系统对比权威政策报告，邀请 11 位政策学者进行使用评估：发现主题匹配度高、可激发新研究思路，缺点在于 **人口统计信息不足** 与 **数据可信度**。 | 为公共政策研究提供 **AI‑辅助的舆情/经验汇总** 工作流。 |
| **[13] Fitting the Message to the Moment: Designing Calendar‑Aware Stress Messaging with Large Language Models** | 探索 **LLM** 利用 **数字日历** 生成 **情境化、即时的压力管理信息**。 | 1 周原型实验（8 名大学生），通过功能探针生成每日讯息；访谈发现用户偏好 **聚焦高压事件**、**简洁口语化语气**。 | 为校园心理健康支持系统提供 **基于日程感知的 LLM 消息生成** 设计指南。 |
| **[14] ConversAR: Exploring Embodied LLM‑Powered Group Conversations in Augmented Reality for Second Language Learners** | 首次在 **AR** 环境中搭建 **双 LLM (gpt‑4o) 具备视觉感知和实时字幕** 的 **群体对话** 场景，供 **第二语言** 学习者练习。 | 系统评估（10 位参与者）显示 **焦虑降低**、**自主性提升**，相较于传统面对面小组练习更具吸引力。 | 为语言学习平台提供 **多人 AR 对话 + LLM 代理** 的新交互模式。 |
| **[15] Redefining Research Crowdsourcing: Incorporating Human Feedback with LLM‑Powered Digital Twins** | 提出 **数字孪生**（personalized AI）模拟众包工作者行为，以 **保持人类反馈** 的方式提升数据质量和生产力。 | 88 名众包工人实验 + 5 名工人、4 名社科研究者访谈；结果显示 **生产力提升、决策疲劳降低**，但强调 **透明性、伦理与工人主体性**。 | 为社会科学与行为实验提供 **AI‑辅助的众包质量保障** 框架。 |
| **[16] Enhancing Critical Thinking in Generative AI Search with Metacognitive Prompts** | 研究 **元认知提示**（pause‑reflect‑evaluate）在 **GenAI 搜索** 场景下
