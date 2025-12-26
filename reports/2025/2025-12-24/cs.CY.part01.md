# 2025-12-24 · cs.CY · Part 1/1

> 论文数：5 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑12‑24  cs.CY（Computers and Society）研究动态报告  

**信息来源**：本报告基于 arXiv 2025‑12‑24 当日 cs.CY 类别下的 5 篇论文标题与摘要。文中所有技术名词、模型、数据集均保持原文英文形式，未作任何推测或补充。

---  

## Ⅰ. 当日热点方向概览  

1. **生成式人工智能（GenAI）在组织中的社会技术整合**  
   - 关注 AI 部署背后被“隐藏”但不可或缺的劳动、组织政治与权力争夺。  
2. **AI 与教育的深度融合**  
   - 两篇论文分别从**“扩大少数族裔女生计算机科学参与”**与**“多轮交互式个性化学习”**两个视角，探讨 AI 支持下的教学设计、学习动机与教学效果。  
3. **Agentic AI 的伦理决策框架**  
   - 对研发自主目标系统的从业者如何在价值冲突中进行伦理推理进行系统化访谈与分析。  
4. **AI 基础设施的环境可持续性**  
   - 通过文献计量与案例研究，量化 AI 服务器对电力、用水、碳排放的增长趋势，并提出技术与选址层面的减排方案。  

这些方向共同体现了 **“AI 不是单纯的技术突破，而是深度嵌入社会、组织、教育与环境系统的复杂因素”**。本报告将围绕上述四大主题展开，先概括共性发现，再逐篇细述每篇论文的核心贡献、方法与实验/调查对象。

---  

## Ⅱ. 代表性工作及核心贡献  

### 1️⃣ 生成式 AI 在高等教育组织中的“隐形劳动”  

| 论文 | 题目 | 关键贡献 | 方法论 | 主要发现 |
|------|------|----------|--------|----------|
| **[1]** | *Making AI Functional with Workarounds: An Insider's Account of Invisible Labour in Organisational Politics* | ① 将 **“workarounds（临时性解决方案）”** 视作组织中 **“invisible labour（不可见劳动）”** 的核心组成；② 通过 **analytic autoethnography（分析自传民族志）** 记录真实项目的技术‑政治冲突；③ 将 **Alter (2014) 的 workarounds 理论** 与信息系统中的 **user innovation** 与 **technology‑in‑practice** 结合，提出 **“shadow systems（影子系统）”** 的概念。 | 1. 研究者本人参与的 GenAI 项目现场观察；2. 结合访谈、日志与文献进行自我批判性分析；3. 采用理论框架解释组织行为。 | - 当高校试图用 **enterprise Large Language Models (LLMs)** 为非技术职员赋能时，技术限制与组织领土意识产生摩擦。<br>- 开发的 workarounds 并非“偏差”，而是 **sociotechnical integration（社会技术整合）** 的必然步骤。<br>- 这些整合在提升系统可用性之余，也导致 **非官方的 shadow system** 产生，进一步掩盖了背后劳动的可见性。 |

> **科普解释**：作者指出，学校里把 ChatGPT 之类的大语言模型装进教学平台时，需要很多“暗中”操作（比如手动编辑答案、设定模板）才能让系统正常运行。这些“暗中工作”其实是让技术真正发挥作用的关键，却往往没有被正式认定为工作任务。

---

### 2️⃣ 通过跨学科项目提升少数族裔女生对计算机科学的认知  

| 论文 | 题目 | 关键贡献 | 项目设计 | 实证方法 |
|------|------|----------|----------|----------|
| **[2]** | *Microtopia: Exploring the Impact of Interdisciplinary Projects on Ethnic Minority Female Pupils' Perceptions of Computer Science* | ① 设计 **Microtopia**——结合 **coding、design thinking、AI、IoT、Robotics** 的跨学科学习框架；② 将 **UN Sustainable Development Goals** 与 **Chinese Five Elements philosophy** 融入问题情境，实现 **problem‑based learning（基于问题的学习）**；③ 通过前后问卷量化学生的 **confidence、enjoyment、motivation** 变化。 | - 学生被划分为 “nations”，每个 “nation” 负责一个行业主题（如医疗、交通、时尚等）。<br>- 课程围绕 **可持续发展** 与 **全球挑战** 进行情境设置，提升计算机科学的社会关联感。 | - 采用 **pre‑/post‑questionnaire** 进行数据收集；<br>- 通过 **统计分析** 检验不同社会经济与族裔因素对 CS 先验认知的影响以及项目对认知的提升力度。 |

> **科普解释**：作者把编程、人工智能等技术放进“拯救地球”“设计未来城市”等真实情境，让来自不同背景的女孩们在玩游戏、做项目的过程中感受到计算机科学的价值，结果显示她们对编程更有信心、学习更有乐趣。

---

### 3️⃣ 多轮交互式智能教育系统 **AgentTutor**  

| 论文 | 题目 | 关键贡献 | 系统架构 | 实验结果 |
|------|------|----------|----------|----------|
| **[3]** | *AgentTutor: Empowering Personalized Learning with Multi‑Turn Interactive Teaching in Intelligent Education Systems* | ① 摒弃传统 **single‑turn QA**，提出 **multi‑turn interactive** 教学模式；② 引入 **LLM‑powered generative multi‑agent system** 与 **learner‑specific personalized learning profile**，实现实时评估与教学策略动态调整；③ 提出 **五大模块**：curriculum decomposition、learner assessment、dynamic strategy、teaching reflection、knowledge & experience memory。 | - **Curriculum Decomposition**：将教材拆解为可交互的知识块。<br>- **Learner Assessment**：在交互过程中实时捕捉学习者认知水平。<br>- **Dynamic Strategy**：依据评估结果即时更换教学策略（示例：解释、提问、示范）。<br>- **Teaching Reflection**：系统自我回顾教学效果。<br>- **Knowledge & Experience Memory**：长期存储教学经验供后续优化。 | - 在多个 **benchmark datasets**（未指明具体名称）上进行对比实验。<br>- 与现有基线相比，**Learner performance** 显著提升；<br>- 在 **multi‑turn interaction** 场景下，系统表现出更强的 **teaching quality** 与竞争力。 |

> **科普解释**：传统的 AI 辅助学习系统只能一次性回答学生问题，像是“照相机快门”。AgentTutor 像老师一样，能在一次对话中来回追问、根据学生的即时反应改教法，让学习更像人与人之间的互动。

---

### 4️⃣ Agentic AI 实践者的伦理推理框架  

| 论文 | 题目 | 关键贡献 | 研究方法 | 归纳的三大框架 |
|------|------|----------|----------|----------------|
| **[4]** | *From Values to Frameworks: A Qualitative Study of Ethical Reasoning in Agentic AI Practitioners* | ① 首次系统化访谈 **Agentic AI**（具自主目标执行能力）从业者，对其 **ethical trade‑offs** 进行理论化梳理；② 发现实践者的决策并非单一价值取向，而是 **三种结构化推理框架**；③ 为企业与监管机构提供 **框架‑层级的治理建议**。 | - 对 **AI practitioners** 进行 **qualitative interviews**（结构化情景困境访谈）。<br>- 通过编码与主题分析提炼出共性推理模式。 | 1. **Customer‑Centric 框架**：以商业利益、合规性、用户自主性为主导；<br>2. **Design‑Centric 框架**：侧重技术安全机制与系统约束；<br>3. **Ethics‑Centric 框架**：把社会公益与道德责任置于合规之上。 |

> **科普解释**：当设计能够自我决定、自动完成任务的 AI 时，工程师们会从“满足客户需求”“技术安全”“社会正义”三个角度权衡，决定系统该怎么做。

---

### 5️⃣ AI 服务器的环境足迹与可持续解决方案  

| 论文 | 题目 | 关键贡献 | 研究手段 | 关键数值与结论 |
|------|------|----------|----------|----------------|
| **[5]** | *The Environmental Impact of AI Servers and Sustainable Solutions* | ① 对 **AI 服务器** 的 **electricity、water、CO₂** 三维环境足迹进行全景量化；② 使用 **literature‑based methodology**、**quantitative projections** 与 **case‑study analysis** 预测 2024‑2030 年的增长趋势；③ 明确 **cooling系统设计** 与 **地理选址** 对减排的关键作用。 | - 汇总全球数据中心电力消耗趋势；<br>- 对 AI 工作负载在整体增长中的比重进行分解；<br>- 通过案例（未公开）验证 **advanced cooling technologies**（如液体冷却、热回收）与 **低碳/水安全地区** 的效能。 | - 全球数据中心电力需求将从 **2024 年约 415 TWh** 增至 **2030 年约 945 TWh**，AI 工作负载是主要推动力。<br>- 仅美国，AI 服务器预计到 2030 年每年增加 **200–300 billion gallons**（约 756–1134 km³）的用水量，产生 **24–44 million metric tons CO₂eq** 排放。<br>- 采用 **先进冷却** 可削减 **50%** 的冷却能耗；在 **低碳、低水风险** 区域部署可将整体足迹削减近 **50%**。<br>- 结论：实现 **“可持续 AI 扩张”** 必须在 **硬件效率、冷却技术、能源结构、部署地点** 四个维度同步改进。 |

> **科普解释**：AI 需要强大的服务器来跑模型，这些服务器像冰箱一样要不断降温。作者算出如果继续以现在的速度增长，到 2030 年光是 AI 用电就要比 2024 年多一倍，还会大量耗水、排 CO₂。换更好的散热技术、把服务器放在能源干净、用水充足的地方，可以把环境负担减半。

---  

## III. 主题深度分析与相互关联  

### 1️⃣ “AI 的不可见劳动” 与 “组织/教育落地”  
- **共性**：两篇关注 **技术部署与实际使用之间的落差**。第 1 篇通过组织内部的工作绕路（workarounds）揭示了技术不成熟时的 **人为补丁**；第 3 篇则在教育场景中通过 **AgentTutor** 引入 **多轮交互、个性化学习档案**，试图在系统层面降低教师与学生之间的“隐形劳动”。  
- **差异**：第 1 篇侧重 **组织政治、权力争夺**，强调 **shadow system** 带来的治理风险；第 3 篇则提供 **技术实现方案**（LLM‑驱动的多代理系统），关注的是 **教学质量提升** 而非制度性摩擦。  
- **亮点**：两者都提醒技术落地并非“一键部署”，需要 **人机协作的持续调适**，这为未来的 **AI 系统设计** 提供了**社会技术视角**的指引。  

### 2️⃣ “教育公平” 与 “AI 伦理”  
- **共性**：第 2 篇展示 **AI 技术（AI、IoT、Robotics）** 在 **激发社会弱势群体兴趣** 的正向案例；第 4 篇则提醒同样的技术在 **agentic**（自驾）情境下可能产生 **伦理冲突**。两者共同提示：**AI 教育工具的价值取向** 必须兼顾 **公平参与** 与 **责任治理**。  
- **差异**：第 2 篇侧重 **项目化学习、动机提升**，使用问卷统计；第 4 篇侧重 **从业者的价值推理**，采用访谈质性分析。  
- **亮点**：第 2 篇将 **UN SDGs** 与 **中国五行哲学** 融合进学习情境，为 **跨文化、跨学科教育** 提供了创新模板；第 4 篇首次将 **实践者的推理框架** 系统化，为 **AI 伦理治理** 提供了 **可操作的分类**（Customer‑Centric、Design‑Centric、Ethics‑Centric）。  

### 3️⃣ “可持续 AI 基础设施” 与 “组织隐形劳动”  
- 第 5 篇的 **环境成本** 报告暗示，组织在 **选择硬件、冷却方案、部署地点** 时的决策本身就是一种 **技术‑政治的工作**，与第 1 篇所揭示的 **组织内部的工作绕路** 形成呼应。两者均提醒：**技术选型的背后是资源分配与利益协商的政治**。  

### 4️⃣ 交叉趋势：**从“技术可行性”到“社会系统可持续性”**  
- **技术层面**：从 **单轮 QA → 多轮交互**（AgentTutor）以及 **多代理生成模型**，展现 LLM 能力的演进。  
- **组织层面**：从 **工作绕路** 视角审视技术落地成本，提醒“shadow system”可能导致 **治理盲点**。  
- **伦理层面**：从 **价值框架** 出发，对 **自主 AI** 的决策过程提供结构化洞见。  
- **环境层面**：对 **AI 基础设施** 的能耗/水耗/碳排放进行量化，提出 **冷却技术、地理选址** 等系统性减排路径。  

---  

## IV. 新颖方法与技术亮点  

| 论文 | 方法/技术创新 | 具体表现 |
|------|----------------|----------|
| **[1]** | **Analytic Autoethnography + Alter’s Workarounds Theory** | 将组织内部的“临时补丁”映射为 **invisible labour**，并提出“shadow system”概念，填补了 GenAI 组织实施研究的质性空白。 |
| **[2]** | **跨学科项目设计（Coding + Design Thinking + AI/IoT/Robotics） + 文化嵌入（UN SDGs + Chinese Five Elements）** | 将技术学习与可持续发展、传统哲学结合，构建了 **情境驱动的 problem‑based learning** 框架。 |
| **[3]** | **LLM‑powered Generative Multi‑Agent System** + **Learner‑Specific Personalized Learning Profile** + **五大教学模块化** | 通过 **多代理协同** 实现教学行为的自适应“评估‑策略‑反思‑记忆”闭环，突破传统单轮 QA 的局限。 |
| **[4]** | **结构化情境访谈 + 归纳式框架分析** | 把从业者的伦理决策抽象为 **三类可操作框架**，为企业内部伦理治理提供了 **分类‑对话** 的工具。 |
| **[5]** | **文献计量 + 量化投影 + 案例分析** | 将 **电力、用水、碳排
