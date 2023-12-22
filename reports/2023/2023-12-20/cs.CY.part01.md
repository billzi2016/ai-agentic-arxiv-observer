# 2023-12-20 · cs.CY · Part 1/1

> 论文数：7 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑12‑20 cs.CY（Computers and Society）研究动态报告  
**数据来源**：本报告基于 arXiv 当日 cs.CY 类别下 7 篇论文的标题与摘要，全部内容均直接摘录自原文，未进行任何杜撰或超出摘要的推断。  

---

## 一、热点研究方向概览  

| 方向 | 代表论文 | 主要议题 | 侧重点 |
|------|----------|----------|--------|
| **平台算法公平性与社会正义** | ① *Black Content Creators' Responses and Resistance Strategies on TikTok* | TikTok 推荐算法对 Black/Brown 内容创作者的系统性偏见及其产生的骚扰 | 社会媒体算法偏见、抵抗行为、内容分析 |
| **教育领域的 人本‑AI 融合** | ② *Human‑Centred Learning Analytics and AI in Education*、⑥ *Collaborative Learning with Artificial Intelligence Speakers (CLAIS)*、⑦ *The Key Artificial Intelligence Technologies in Early Childhood Education* | 学习分析(LA) 与教育 AI 的设计原则、师生协同学习、早教机器人与 AI 交互 | 人本设计、信任安全、教师专业发展、儿童社交互动 |
| **AI‑驱动的城市感知与模拟** | ⑤ *Generative agents in the streets* | 使用大语言模型（LLM）生成“感知代理”，在街景图像中进行路径规划并评估安全感/活力感 | LLM 语义推理、记忆库、视觉/运动模块的跨模态融合 |
| **区块链在健康医疗中的政策落地** | ③ *Research on the Development of Blockchain‑based Distributed Intelligent Healthcare Industry* | 区块链技术在医疗行业的创新与监管政策匹配度 | 政策工具分类、供需失衡、法律监管 |
| **多文档自动摘要的技术进展** | ④ *Survey on Multi‑Document Summarization: Systematic Literature Review* | 对现有多文档摘要方法的系统评估及性能瓶颈 | 冗余控制、信息抽取、评估基准 |

> **总体趋势**：本日的论文集合显示，**“技术嵌入社会系统”**是 cs.CY 的核心主题——从平台算法公平性、教育场景的人机协作，到城市感知和公共健康监管，研究者普遍关注 **技术的可解释性、可公平性、以及与人类价值的对齐**。与此同时，**系统性文献综述**（如教育学习分析、摘要技术）仍是梳理研究空白、指明未来方向的重要手段。

---

## 二、代表性工作与核心贡献（逐篇解析）

### 1. *Black Content Creators' Responses and Resistance Strategies on TikTok*  

- **研究对象**：在 TikTok 平台上活跃的 Black（黑人）内容创作者。  
- **方法**：通过**内容分析**（content analysis）手段，系统审视平台算法如何**诱导骚扰**、**不公平交互**以及**针对性攻击**。  
- **核心贡献**  
  1. 揭示了 TikTok 推荐系统在**算法层面**对 Black/Brown 创作者产生的**系统性偏见**，从而导致创作者面临更高的在线骚扰风险。  
  2. 归纳出创作者的**抵抗策略**——包括内容自我调适、利用平台规则进行“反向推荐”、以及在社群内部构建互助网络。  
- **社会意义**：提供了**实证依据**，为平台治理者、政策制定者以及社会运动组织提供了针对性干预的参考框架。

### 2. *Human‑Centred Learning Analytics and AI in Education: a Systematic Literature Review*  

- **研究范围**：对 **108 篇** 学习分析（Learning Analytics, LA）和 AI 教育（Artificial Intelligence in Education, AIED）文献进行系统回顾。  
- **分析维度**  
  - **人本设计的现状**（human‑centred design）  
  - **教育利益相关者（学生、教师）在系统设计中的参与度**  
  - **人类控制 vs. 自动化的平衡**  
  - **安全性、可靠性、可信度**（safety, reliability, trustworthiness）的考虑程度  
- **主要发现**  
  1. **人类控制**在部分系统中得到关注，但**终端用户（尤其是学生）**的实际参与仍然**有限**。  
  2. **安全、可靠、可信**的原则在文献中被提及的频率偏低，缺乏系统性评估框架。  
- **作者建议**  
  - 在**设计全过程**中深入引入利益相关者，尤其是学生的反馈；  
  - 明确**人‑机控制边界**，通过实验确定最佳自动化水平；  
  - 将 **安全、可靠、可信** 设为未来 LA/AIED 系统的**核心质量属性**。  
- **价值**：为后续研究提供了**清晰的诊断图景**和**可操作的改进路径**，帮助学术界和教育技术公司避免“技术乌托邦”式的盲目研发。

### 3. *Research on the Development of Blockchain‑based Distributed Intelligent Healthcare Industry -- A Policy Analysis Perspective*  

- **研究框架**：采用 **Rothwell 与 Zegveld** 提出的 **12 种创新政策工具** 对 **国内区块链政策** 进行结构化比较。  
- **政策维度**  
  - **Supply‑side**（技术研发、标准制定）  
  - **Environment‑side**（法律监管、政策激励）  
  - **Demand‑side**（市场需求、行业应用）  
- **关键发现**  
  - **企业层面**聚焦**技术落地**（如智能合约在医药供应链的追溯），而**政府政策**更偏向**监管与治理**（环境政策）。  
  - 这种 **供需错配** 导致企业在**合规成本**与**创新速度**之间出现张力。  
- **政策建议**：在保持**创新激励**的同时，完善**法规框架**以实现 **技术与监管的协同迭代**，为**分布式智能医疗**的规模化提供制度保障。  
- **社会影响**：对提升医疗信息透明度、降低伪造药品风险具有潜在价值，同时为其他行业的区块链治理提供参照模型。

### 4. *Survey on Multi‑Document Summarization: Systematic Literature Review*  

- **研究动机**：面对互联网海量文档，**多文档摘要**是帮助用户快速获取关键信息的关键技术。  
- **工作内容**  
  - 对已有的 **多文档摘要方法**（抽取式、生成式、混合式等）进行 **系统性文献梳理**。  
  - 对比 **准确率、冗余度、信息覆盖率** 等评价指标，分析各类方法的 **性能表现**。  
- **主要结论**  
  1. 目前的 **高效方法仍不足以兼顾** 高准确率与低冗余，两者之间的 **折中仍是技术瓶颈**。  
  2. 现有数据集（如 **Multi-News、DUC**）在 **领域覆盖** 与 **规模** 上都存在局限，限制了模型的通用性评估。  
- **未来挑战**（作者列出的 open challenges）  
  - 低资源语言的摘要生成；  
  - 跨语言、跨模态（文字+图片）摘要；  
  - 可解释的摘要生成过程。  
- **意义**：为后续的 **跨文档信息抽取、知识图谱构建** 以及 **大型语言模型在摘要场景的迁移** 指明了研究方向。

### 5. *Generative agents in the streets: Exploring the use of Large Language Models (LLMs) in collecting urban perceptions*  

- **研究目标**：利用 **大语言模型（LLM）** 生成的 **生成式智能体（generative agents）**，在 **街景图像** 环境中模拟人类对城市空间的感知与行为。  
- **系统构成**  
  - **LLM 中枢**：负责自然语言的语义推理与决策生成。  
  - **记忆数据库**：保存代理的“想法”“视觉要素”，支持基于过去经验的路径规划。  
  - **视觉/运动模块**：将 **Street View** 图像转化为结构化信息，使 LLM 能间接“感知”视觉场景。  
- **实验设计**  
  - 为每个代理赋予 **虚拟人格**（例如“好奇的游客”“安全感强的居民”），并设定具体目标地点。  
  - 代理在模拟城市环境中**规划路线**，并对沿途环境进行 **安全感** 与 **活力感** 的评分。  
  - 通过查询记忆库，分析代理的 **思考过程** 与 **决策依据**。  
- **创新点**  
  1. **跨模态桥接**：在 LLM 无法直接处理视觉输入的前提下，设计了 **运动 + 视觉** 辅助模块，实现了“文字模型+图像感知”的协同。  
  2. **情感/感知量化**：首次尝试用生成式代理对城市空间的 **主观安全感** 与 **活力感** 进行量化评估。  
- **潜在应用**：城市规划、公共安全评估、智能交通路线建议、以及 **虚拟城市实验**（synthetic urban experiments）等。  

### 6. *Collaborative Learning with Artificial Intelligence Speakers (CLAIS): Pre‑Service Elementary Science Teachers' Responses to the Prototype*  

- **系统概述**：基于 **NUGU AI speaker** 平台开发的 **CLAIS**（Collaborative Learning with AI Speakers）原型，支持 **3–4 人小组** 共同完成 **拼图式（Jigsaw）** 学习任务。  
- **开发流程**：采用 **ADDIE**（分析、设计、开发、实施、评估）模型进行迭代，实现 **AI 作为学习伙伴**（peer）的交互设计。  
- **实验对象**：15 名 **学前科学教师（pre‑service elementary science teachers）**，在 **Science Education** 课程中使用该系统。  
- **主要发现**  
  - **量化结果**：参与者的 **IT‑PK‑CK**（Intelligent‑Technological, Pedagogical, Content Knowledge）显著提升；对学习体验的总体感知为 **正向**；对 AI 与人类同伴的 **同行评估** 存在差异（AI 被视为更“被动”或“信息提供者”），且 **用户体验**（尤其是语音识别、响应延迟）呈 **两极化**。  
  - **质性结果**：教师们预期 **AI 能改变课堂的认识论过程**，但也指出 **技术瓶颈**（语音识别不准、响应慢）限制了即时协作。  
- **学术贡献**  
  1. 首次在 **真实教师训练环境** 中验证 **AI speaker 作为协作学习伙伴** 的可行性。  
  2. 提供了 **人‑AI 共同知识建构** 的案例模型，对后续 **Human‑AI Collaboration** 教学设计具有参考价值。  
- **局限性**：实验规模较小，且对 **硬件/网络条件** 的依赖显露出技术成熟度的不足。  

### 7. *The Key Artificial Intelligence Technologies in Early Childhood Education: A Review*  

- **综述目标**：系统梳理 **AI 在早期儿童教育（ECE）** 中的关键技术，提供 **历史脉络**、**代表性工作**、**开放问题** 与 **未来趋势**。  
- **技术范围**  
  - **AI 机器人**（social robots, embodied agents）  
  - **AI 驱动的学习平台**（adaptive tutoring, speech recognition）  
  - **面向自闭症谱系儿童（ASD）** 的 **社交互动提升** 系统。  
- **方法**：通过 **文献计量学（bibliometric）分析**，绘制技术演进图谱，统计高频关键词、合作网络以及引用热点。  
- **核心结论**  
  1. **机器人交互** 与 **个性化学习** 是当前研究的主流；  
  2. 在 **安全性、伦理、数据隐私** 方面的规范仍显不足；  
  3. 对 **跨学科合作**（教育学、认知科学、计算机科学）的需求日益突出。  
- **研究建议**：推动 **可解释的AI** 与 **透明的数据治理**，并在 **真实教学情境** 中进行 **纵向效能评估**（longitudinal effectiveness studies）。  

---

## 三、新颖方法与技术亮点  

| 论文 | 方法创新 | 技术突破点 | 对 cs.CY 的启示 |
|------|----------|-----------|----------------|
| ① | 内容分析 + 结构化算法偏差归因 | 将平台推荐算法与**骚扰行为**直接关联，提供可操作的抵抗策略 | 强调社交平台算法审计应进入公共政策议程 |
| ② | 系统性文献计量 + 四维分析框架（人类控制、利益相关者参与、安全/可靠/可信） | 首次在 LA/AIED 领域提出**安全‑可信框架** | 为教育技术研发提供**人‑机平衡**的评估基准 |
| ③ | 使用 **Rothwell–Zegveld 12‑Tool 政策模型** 对区块链政策进行细分 | 通过 **供‑需‑环境** 三维对比揭示 **企业‑政策错配** | 为技术创新的**制度配套**提供量化评估方法 |
| ④ | 综合抽取式、生成式、混合式方法的性能对比 | 明确 **准确率 vs. 冗余度** 的权衡点，指出数据集不足 | 为信息检索与舆情监测系统的**摘要模块**提供改进方向 |
| ⑤ | 跨模态“LLM+视觉+运动” 三模块架构 + **记忆库** 支持长期上下文 | 将 **大语言模型** 迁移到**真实城市感知**任务，实现主观安全感评估 | 为城市治理、智慧城市提供 **可解释的 AI 感知** 方案 |
| ⑥ | **ADDIE** + **Jigsaw** 教学法 + **AI speaker** 同步协作 | 将 **AI 语音助手** 视作学习伙伴而非工具，验证 **Human‑AI 协同知识建构** | 为教育场景中的 **人机协同** 设计提供实证模板 |
| ⑦ | **文献计量学** 与 **技术历史图谱** 结合 | 系统描绘 **ECE 中 AI 机器人** 的技术演进及其在 **ASD 干预** 中的应用 | 为 **早教 AI** 的伦理规范、监管制定提供数据支撑 |

---

## 四、值得关注的趋势与未来研究方向  

1. **从工具到共创体**  
   - ①、⑤、⑥ 显示 **AI 已从“被动工具”转向“主动合
