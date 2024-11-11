# 2024-11-07 · cs.HC · Part 1/1

> 论文数：69 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑11‑07  cs.HC（Human‑Centred Computing）每日研究动态报告  

**文献总量：69 篇**（全部为 2024‑11‑07 公开的 arXiv 预印本）  
**报告撰写原则**  
- 依据摘要原文，严格不增添未出现的信息。  
- 专有名词、模型、数据集、方法名均保留英文原词。  
- 结构分为 **热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势**，每一部分均展开阐述，兼顾学术深度与科普可读性。  

---

## Ⅰ. 当日热点研究方向概览  

| 序号 | 方向 | 涉及论文（标题） |
|------|------|-------------------|
| **1** | **可访问性与公平交互** | ① “Survival of the Notable …”，② “An Equitable Experience? …”，⑤ “Emotion Analysis of Social Media Bangla Text …”，⑥ “Exploring the Danmaku Content Moderation …”，⑩ “CUIfy the XR …”，⑮ “AWARE Narrator …”，⑥６ “Algorithmic Autonomy in Data‑Driven AI” |
| **2** | **多模态 XR / VR 与新型触觉技术** | ③ “Memory Remedy …”，④ “A Comprehensive Review of Multimodal XR …”，⑧ “Dynamic‑Attention‑based EEG State Transition …”，⑩ “CUIfy the XR …”，⑬ “Proposal of a Contact Detection System …”，⑭ “Exploring Vibrotactile Intensity Perception …”，⑮ “Fingernail‑Based Tangential Force Simulation …”，⑯ “MoHeat …”，⑰ “Skill Transfer System …”，⑱ “Presenting the Sense of Effort …”，⑲ “Enhancing Medical Anatomy Education …”，⑳ “Simultaneous Presentation of Thermal and Mechanical …”，②１ “Haptic Information Feedback …”，②２ “Haptic Reproduction of Curved Surface …”，②３ “Location‑Based Output Adaptation …”，②４ “Co‑Located Magnetic Levitation Haptic …”，②５ “STEM: Soft Tactile Electromagnetic Actuator …”，②６ “Bridging Player Intentions …”，②７ “Haptic Color Patterns …”，②８ “Development of fall prevention training device …”，②９ “An emotional expression system with vibrotactile feedback …”，③０ “Development and evaluation of a system to express a sense of telekinesis …”，③１ “Friction tunable electrostatic clutch …”，③２ “Mouse Embedded Soft Vibration Actuator …”，③３ “A Comparison of Violin Bowing Pressure …”，③４ “Emotional VR handshake …”，③５ “Edge shape sensation presented in a non‑contact manner …”，③６ “Silicone‑made Tactile Actuator …”，③７ “Independent perceptual process of microscopic texture …”，③８ “Innovative Weight Simulation …”，③９ “A Vibrotactile Belt for Interpersonal Synchronization of Breath …”，④０ “Magical Experience with Full‑body Action …”，④１ “Hold and Feel! …”，④２ “Relaxed or Tense? …”，④３ “Pneumatically Controlled Tactile Actuating Modules …”，④４ “Effects of Coordinative Arm Swing …”，④５ “v‑Relax …”，④６ “Break Times: Virtual Reality Art Therapy …”，④７ “A Soft Vibrotactile Display Using Sound Speakers …”，④８ “Haptic VR Simulation for Surgery Procedures …”，④９ “Electrostatic Tactile Display without Insulating Layer …”，⑤０ “Scanning Tactile Sensor …”，⑤１ “Presentation of tracing sensation …”，⑤２ “Passive Touch Experience with Virtual Doctor Fish …”，⑤３ “Wearable Haptic Device to Render 360‑degree Torque Feedback …”，⑤４ “TelEdge …”，⑤５ “DynaPain …”，⑤６ “HeatFlicker …”，⑤７ “visionFinGAR …”，⑤８ “A self‑healing tactile sensor …”，⑤９ “Measurement and Interpolation for Data‑Driven Pressure Distribution …”，⑥０ “Investigation of Tactile Texture Simulation on Online Shopping …”，⑥１ “Automatic Authoring of Physical and Perceptual/Affective Motion Effects …”，⑥２ “Soft or Stiff? Stroop Tasks …”，⑥３ “Haptic Dial based on Magnetorheological Fluid …”，⑥４ “Out‑of‑body Localization of Virtual Vibration Sources …”，⑥５ “ARLang …”，⑥６ “ARfy …”，⑥７ “GraV …”，⑥８ “Correcting User Decisions Based on Incorrect Machine Learning Decisions”。|
| **3** | **LLM 与生成式 AI 在交互中的安全、合规与创新** | ③ “Memory Remedy …”，⑨ “I Always Felt that Something Was Wrong …”，⑩ “CUIfy the XR …”，⑬ “Proposal of a Contact Detection System …”，⑮ “AWARE Narrator …”，⑧ “Dynamic‑Attention‑based EEG State Transition …”(使用对比学习提升跨用户迁移)，⑲ “Enhancing Medical Anatomy Education …”(低成本 VR 教学)等。 |
| **4** | **情感/情绪计算** | ⑤ “Emotion Analysis of Social Media Bangla Text …”，⑦ “Automatic Identification of Political Hate Articles …”，⑧ “Dynamic‑Attention‑based EEG State Transition …”，⑧  “Memory Remedy …”(探讨机器人陪伴的情感意义)，⑨ “I Always Felt …”(LLM 合规中的情绪因素)，⑨ ② “An emotional expression system with vibrotactile feedback …”。 |
| **5** | **系统设计与评估框架** | ⑧ “Orbit: A Framework for Designing and Evaluating Multi‑objective Rankers”，⑦ “Automatic Identification of Political Hate Articles …”(多特征融合)，⑨ “Correcting User Decisions …”(人机互动中的决策提升)。 |
| **6** | **伦理、隐私与治理** | ① “Survival of the Notable …”(性别偏见治理)，④ “A Comprehensive Review of Multimodal XR …”(伦理与监管)，⑨ “I Always Felt …”(LLM 合规风险)，⑥  “Algorithmic Autonomy in Data‑Driven AI”。 |

> **总体趋势**：  
> - **可访问性** 与 **公平交互** 正在从“定义缺失”走向“体验为核心”的系统化研究。  
> - **XR/VR 触觉** 研究呈爆炸式增长，出现了 **多模态、非接触、热/声/磁/气压** 组合，以及 **LLM 驱动的自然语言交互**。  
> - **LLM、AIGC** 被大量用于 **交互叙事、虚拟角色、情感表达**，但随之而来的 **合规与隐私风险** 也得到更多关注。  
> - **情感/情绪计算** 越来越多地结合 **生理信号**（EEG、心率）与 **自然语言/视觉**，形成跨模态情感感知。  
> - 对 **系统可解释性、目标中心设计**（Orbit）以及 **人‑机决策协同**（Correcting User Decisions） 的方法论探索在成熟阶段。  

---

## Ⅱ. 代表性工作细节（按热点方向分组）

### 1️⃣ 可访问性与公平交互  

| 论文 | 核心贡献 | 方法/实验 | 任务/应用 |
|------|-----------|-----------|----------|
| **① Survival of the Notable** | 首次以 **竞争风险生存模型**（competing‑risk survival analysis）全程量化 Wikipedia “Articles for Deletion”(AfD) 中的性别差异。 | 对全站编辑周期进行建模，控制讨论规模后发现 **女性传记更快被提议删减**，且 **删除共识耗时更长**；历史人物的 AfD 更倾向于 **把女性条目合并至男性条目**。 | 揭示社区治理中隐性性别偏见，为 Wikipedia 以及其他开放知识平台的治理提供数据驱动的干预依据。 |
| **② An Equitable Experience?** | 通过 **文献计量学(N=28)** 系统审视 VR 可访问性概念的缺失，提出 **体验为必要条件的可访问性定义**。 | 梳理已有 VR 研究的“障碍中心”(barrier‑centric) 与“体验中心”(experience‑centric) 取向，收集参与者对沉浸感/在场感的反馈。 | 为后续 VR 设计评估框架提供概念基石，鼓励研究者将 **体验层面的可访问性** 纳入设计与评估。 |
| **⑤ Emotion Analysis of Social Media Bangla Text** | 首次在 **Bangla 社交媒体文本** 上验证 “女性作者更情绪化” 的语言刻板印象。 | 两套特征提取：① Bag‑of‑Words；② **情感/情绪特征**（情绪词汇、情感强度），随后使用传统分类器进行性别预测。 | 为低资源语言的 **Gender Identification** 提供基准，同时为跨语言性别偏见研究提供对照。 |
| **⑥ Exploring the Danmaku Content Moderation** | 通过 **探针式访谈+共创工作坊** 把 **用户感知** 与 **技术局限** 链接，提出 **弹性、动态、非侵入式** 的 Danmaku 审核需求。 | 21 名活跃用户，发现“一刀切”规则失效、审核需求随视频内容动态变化、需保持观看连贯性。 | 为未来 **弹幕/弹幕式评论** 平台的审核工具提供设计指引，尤其在 **实时、密集文本流** 场景。 |
| **⑩ CUIfy the XR** | 开源 **Unity 包** 支持 **LLM‑驱动 NPC**（speech‑to‑text + text‑to‑speech + streaming）在 XR 中实现低延迟对话。 | 将 **OpenAI、Claude、Gemini** 等主流 LLM 接口封装，提供 **多 NPC 并行、隐私‑aware** 的模块化架构。 | 降低 XR 开发者引入 **自然语言交互** 的技术门槛，促进 **对话式虚拟人物** 的普及。 |
| **⑮ AWARE Narrator** | 将 **智能手机感知数据** 自动转化为 **英文叙事**，并用 **LLM** 对行为进行心理状态推断。 | 采集学生一周的多传感器日志 → 结构化时间线 → 生成自然语言段落 → 通过 **GPT‑4** 等模型关联情绪。 | 为 **数字表型 (digital phenotyping)** 提供可解释、可叙事的中间层，推动行为健康监测的人机交互。 |
| **⑥6 Algorithmic Autonomy in Data‑Driven AI** | 提出 **“算法自主性”** 概念框架，审视 AI 对个人决策自由的侵蚀，呼吁 **责任、透明、权利保护**。 | 综述现有文献，分析 **数据‑驱动 AI** 如何削弱个体自主性，提出未来研究路线。 | 为 **AI 监管、伦理政策** 的学术讨论提供概念基础，兼具科普价值。 |

**共性**：所有工作均围绕 **“公平、可及、透明”** 三大人本价值展开，使用 **定量模型**（生存分析、机器学习）或 **定性访谈** ，并给出 **可操作的设计或治理建议**。  

**亮点差异**：  
- ① 采用 **竞争风险生存模型** 跨越全文编辑周期，技术层次最高。  
- ② 把 **体验** 明确为可访问性的 **必要条件**，在概念层面具有突破。  
- ⑥ 通过 **实时对话式 NPC** 把 LLM 直接嵌入 XR，展示了 **技术实现** 与 **隐私意识** 并重的实践。  
- ⑧ 与 ⑥6 关注 **治理/伦理**，但前者聚焦平台内部偏见，后者提供更宏观的社会层面思考。  

---

### 2️⃣ 多模态 XR / VR 与新型触觉技术  

> **子热点**：① 多媒体沉浸（VR/AR/MR） ② 非接触/热/声/磁 ③ 可穿戴/模块化 ④ 交互式叙事/教育/康复  

#### （1）沉浸式内容与教育应用  

| 论文 | 创新点 | 实验/评价 | 应用场景 |
|------|--------|-----------|----------|
| **③ Memory Remedy** | 使用 **AI‑generated content (AIGC)** 与 **多媒体（音视频+交互）** 构建 **老年人与陪伴机器人** 的交互叙事。 | 通过游戏化故事推进，观众被动体验机器人情感陪伴。 | 探索 **机器人陪伴** 在老人情感健康中的潜在价值。 |
| **④ A Comprehensive Review of Multimodal XR** | 完整的 **scoping review**，梳理 XR 在 **教育、医疗、娱乐、零售、城市规划** 等 10+ 领域的 **多模态感知（触觉、眼动、脑机）**。 | 综合 300+ 论文，提出 **隐私、网络安全、沉迷、误信息** 四大伦理风险。 | 为 **XR 伦理框架** 与 **监管政策** 提供参考基准。 |
| **⑲ Enhancing Medical Anatomy Education through VR** | 桌面‑VR **Virtual Anatomy Lab**，使用 **鼠标/键盘** 进行 **3D 颅骨交互**，降低硬件门槛。 |
