# 2026-03-31 · cs.CY · Part 1/1

> 论文数：12 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑31 cs.CY（Computers and Society）研究动态报告  

**信息来源**：本日 cs.CY 类别下 12 篇论文的标题与摘要（原文保留英文专有名词、模型/数据集/方法名称）。  
**编写原则**：严格依据摘要内容，除非摘要明确提及，绝不进行推断或捏造；保留所有英文专有词汇；面向非专业读者进行必要科普解释；信息密度高、结构清晰。

---

## 一、热点方向概览  

| 序号 | 主题方向 | 核心议题 | 关键技术/方法 |
|------|----------|----------|--------------|
| 1、3、9、7 | **AI 在教育与学习社区中的治理与评估** | 标注质量、交互设计、学术诚信、风险感知 | IRR 诊断、AI‑in‑the‑loop 讨论促进、AI 读写素养框架 |
| 2、8、12 | **AI/区块链 与公共治理** | 资产代币化合规、欧盟 Digital Services Act Trusted Flaggers、可解释监管 | Regulatory Compliance Protocol (RCP)、TF 访谈与工作坊、分布式 AI 偏好聚合 |
| 4、10 | **AI 在社会决策/司法中的偏见与可信度** | 婚配系统种姓偏见、议会立法辅佐的语义相似度评估 | 多模型种姓审计、LLM‑as‑Judge 语义评分、跨模型相似度指标 |
| 5、11 | **AI‑驱动的宏观决策与社会影响** | 场景生成与政策决策、AI‑导致的劳动力转型治理 | AI 专家/利益相关者面板、Cross‑Impact Balance、真实人类监督架构 |
| 6 | **AI 在网络犯罪生态中的创新路径** | 生成式 AI 对黑客工具的渗透程度 | 进化经济学视角、Stand‑Alone Complex、Vibercrime |
| **综合趋势** | **① 标注与评估方法从“单一统计”向“多维诊断+有效性”转变**<br>**② 人机交互设计被证明是提升 AI 教学价值的核心因素**<br>**③ 对 AI 决策偏见的审计从技术层面（种姓、立法）扩展到社会层面（资产代币化、网络监管）**<br>**④ “可解释、可追溯、可闭环”成为跨领域 AI 治理的共识** | — | — |

---

## 二、代表性工作详解  

### 1. **《Modernizing Ground Truth: Four Shifts Toward Improving Reliability and Validity in AI in Education》**  

- **背景**：生成式 AI（GenAI）在教育场景的训练与评估高度依赖人工标注数据。传统上只报告单一的 **inter‑rater reliability (IRR)**（如 Cohen’s kappa），容易在高推断任务、标签不平衡或多模态时间序列数据中产生误用。  
- **核心贡献**：提出 **四个实践转变**，旨在把 “ground truth” 从机械阈值（k > 0.8）升级为 **诊断、透明、审计、效度** 四维体系。  
  1. **IRR 诊断信号**：把 IRR 视为定位分歧、细化概念的工具，而非单纯接受阈值。  
  2. **透明报告**：强制披露标注者专业背景、编码本（codebook）制定、冲突调解流程、数据切分规则。  
  3. **LLM 标注审计**：针对使用大语言模型（LLM）作为标注者的自动化偏见进行审计、引入验证工作流。  
  4. **效度补足**：结合 **不确定性感知标注**（对同一项目给出多标签）、**准则关联检验**（预测标签是否能预测目标学习成果）以及 **闭环评估**（系统是否在控制组之外提升学习效果）。  
- **实验**：通过 **多模态辅导数据** 案例展示上述转变的可操作性。  
- **意义**：为教育 AI 数据集的可信度提供系统化指引，直接影响后续模型的训练可靠性与实证评估的有效性。  

### 2. **《A Regulatory Compliance Protocol for Asset Interoperability Between Traditional and Decentralized Finance in Tokenized Capital Markets》**  

- **背景**：资产代币化（tokenization）已在传统金融（TradFi）与去中心化金融（DeFi）之间形成技术实验，但 **监管互操作性** 仍是瓶颈。  
- **核心贡献**：提出 **Regulatory Compliance Protocol (RCP)**，基于 15 家全球金融机构的法规与报告，归纳 **5 大监管维度**（Traceability、Confidentiality、Enforceability、Finality、Tokenizability），细化为 **31 条具体项目**。  
- **实现**：用 **RCP‑based NEW‑EIP**（以太坊改进提案）对比现有 ERC 标准，展示在资产代币化场景中的 **合规性、可追溯性、执行力度** 的优势。  
- **验证**：在三种代币化与交易情境下进行合法性与有效性评估，结果表明 RCP 在合规性指标上优于其他 ERC 方案。  
- **意义**：为 **跨链、跨监管体系的资产互操作** 提供可复用的标准化协议，帮助金融机构在监管合规前提下使用区块链技术。  

### 3. **《Designing Human-GenAI Interaction for cMOOC Discussion Facilitation: Effects of a Collaborative AI-in-the-Loop Workflow on Social and Cognitive Presence》**  

- **背景**：cMOOC（connectivist MOOCs）强调学习者间的自驱互动，但缺乏规模化且教育上有效的 AI 辅助。  
- **方法**：采用 **Design‑Based Research**，在为期五周、606 名学习者的 cMOOC 中迭代两次 AI‑in‑the‑loop 工作流：  
  - **网络结构驱动的目标选取**（挑选关键讨论节点），  
  - **话语自适应的 AI 角色**（Guide、Amplifier），  
  - **必经人工审查**（AI 发言必须经教师/助教确认后才公开）。  
- **结果**：  
  - **迭代 1**：发现 **Guide （70.4 %）** 与 **Amplifier （28.5 %）** 为最可持续的 AI 参与模式，并形成 **AI 发言的发布标准**。  
  - **迭代 2**：AI 参与显著提升 **Open Communication**、**Networked Cohesion** 与总体 **Social Presence**（相关系数分别 0.188、0.274、0.162，均显著），但未直接提升 **Cognitive Presence**。  
  - **关键发现**：**直接的学习者‑AI 交互**（而非仅仅在同一讨论线程中共存）与更高的社会存在感及高阶认知指标（Integration、Resolution/Creation）显著相关。  
- **结论**：AI 在学习社区中的价值不在于“出现”，而在于 **交互设计**——包括 reciprocal exchange、话语适配角色与人工审查的协同。  

### 4. **《Sima AIunty: Caste Audit in LLM‑Driven Matchmaking》**  

- **背景**：在南亚婚配场景中，**种姓（caste）** 仍是社会决策的核心因素，尚未系统审计 LLM 在此类任务中的偏见。  
- **实验设计**：使用真实婚介平台的个人档案，控制 **caste**（Brahmin、Kshatriya、Vaishya、Shudra、Dalit）与 **收入**（5 个档位），对 **5 类 LLM**（GPT、Gemini、Llama、Qwen、BharatGPT）进行匹配评估。模型被要求对每份档案在 **社会接受度、婚姻稳定性、文化兼容性** 三维度给出评分。  
- **主要发现**：所有模型均呈现 **层级化偏好**：同种姓匹配得分最高，跨种姓匹配最低，且分数差距可高达 **25 %**（10 分制）。评分顺序与传统种姓等级一致。  
- **意义**：揭示 **LLM 在社会敏感领域**（如婚配）仍会复制历史不平等，强调在面向多元文化的 AI 应用中必须加入 **文化根植的审计与干预**。  

### 5. **《AI‑Simulated Expert Panels for Socio‑Technical Scenarios and Decision Guidance》**  

- **目标**：降低传统情景分析（scenario analysis）在资源、内部一致性与多元性方面的成本，提供 **可压力测试** 的决策路径。  
- **框架**：  
  1. **AI 专家面板**：生成领域专家的描述、状态及交互规则。  
  2. **跨冲击平衡（Cross‑Impact Balance, CIB）** 分析：在概率模型中加入 **随机冲击**，生成 **内部一致且多样的能源转型路径**。  
  3. **AI 利益相关者面板**：使用 **多准则决策分析（MCDA）** 选出偏好路径。  
  4. **AI 专家面板**：将选定路径翻译为 **模型可用的定量输入**。  
- **案例**：以 **德国能源转型** 为验证实例，展示方法的可扩展性。  
- **贡献**：提供一种 **全链路、可复制的虚拟决策实验室（Virtual AI‑Led Decision Laboratories）**，对政策制定者的情景规划与风险评估具有直接实用价值。  

### 6. **《Stand‑Alone Complex or Vibercrime? Exploring the adoption and innovation of GenAI tools, coding assistants, and agents within cyber‑crime ecosystems》**  

- **视角**：使用 **创新理论** 与 **进化经济学** 将网络犯罪视为 **小/中型科技创业公司** 构成的生态系统。  
- **概念**：  
  - **Stand‑Alone Complex**：高度自动化的 “黑帮即服务” 解决方案，使个体攻击者能够几乎独立完成传统 **as‑a‑service** 的网络犯罪。  
  - **Vibercrime**：所谓 “vibe coding”，降低技术门槛但不改变整体经济结构，仅在 **低利润、被动收入** 项目和 **轻度欺诈** 中出现。  
- **实证**：基于地下论坛的早期数据，发现 **AI 主要用于代码粘贴、错误检查及 cheat‑sheet 查询**，对已有技术熟练的攻击者有帮助，对低技能攻击者的价值有限。  
- **结论**：当前 **生成式 AI 对网络犯罪的颠覆性** 仍被夸大；真正的风险在于 **社会学习与社区认同** 而非单纯的 “暗 AI”。  

### 7. **《Same Rules, Mixed Messages: Exploring Community Perceptions of Academic Dishonesty in Computing Education》**  

- **对象**：美国东南部一所高校计算机科学课程中的 **教师、助教、学生**（共 565 人参与）。  
- **方法**：对潜在作弊场景进行分类（严重作弊、轻微作弊、非作弊），并收集对作弊动机的开放式答案。  
- **主要差异**：  
  - **教师** 更倾向将作弊归因于 **成绩压力** 与 **懒惰**。  
  - **学生/助教** 则强调 **前置知识缺口** 与 **时间管理困难**。  
- **启示**：不同角色对 **学术不端的认知** 存在显著错位，尤其在后疫情时代的 **混合教学、AI 辅助作业** 环境中，这种错位可能导致政策执行的低效或不公平。  

### 8. **《"There is literally zero funding": Understanding the Emerging Role of Trusted Flaggers under the EU Digital Services Act》**  

- **背景**：EU **Digital Services Act (DSA)** 设立 **Trusted Flaggers (TF)** 机制，以让有经验、平台独立的组织帮助平台识别非法内容。  
- **研究方法**：对 **7 家 TF 机构** 的代表进行深度访谈，并组织 **TF 参与的工作坊**（由 TF 自发组织）。  
- **关键发现**：  
  1. **认证流程繁琐**，资源投入与 **工作量增长** 不匹配。  
  2. 平台对 TF 的 **优先级** 常常与 TF 的需求背离。  
  3. TF 在 **用户代表性**、**跨平台合作** 与 **标准化** 方面缺乏统一指引。  
- **建议**：呼吁进一步研究 TF 在 **用户利益代表** 中的角色，并针对资源约束制定 **标准化措施**。  

### 9. **《Rethinking AI Literacy Education in Higher Education: Bridging Risk Perception and Responsible Adoption》**  

- **调查对象**：139 名高校学生，涵盖 **Computer Science、Data Science/Data Analytics** 以及其他学科。  
- **测量**：显式风险评分 + 情境化风险/采纳意愿评估。  
- **重要发现**：  
  1. 学生对 **具体、明示的风险** 更敏感，对 **抽象/情境嵌入的风险** 敏感度低。  
  2. **感知风险** 与 **采纳意愿** 呈明显负相关。  
  3. **性别差异**：技术教育缩小了风险感知的性别差距，但男性仍表现出更高的采纳意愿。  
  4. **风险低估现象**：AI 方向专业的学生即使对显式风险有较高认知，在情境风险识别上仍表现出低估，且采纳意愿仍然高。  
- **意义**：提示 AI 素养教育应分别针对 **显式风险** 与 **情境风险** 进行教学，防止“风险认知‑采纳意愿”失衡。  

### 10. **《Can Commercial LLMs Be Parliamentary Political Companions? Comparing LLM Reasoning Against Romanian Legislative Expuneri de Motive》**  

- **数据集**：15 条罗马尼亚 Senate 法案及其官方 **explanatory memoranda (expuneri de motive)**。  
- **模型**：六种商业 LLM（GPT‑5‑mini、GPT‑5‑chat、Claude Haiku 4.5、Llama 4 Maverick、Llama 3.3 70B、Llama 3.1 8B）。  
- **评估框架**：  
  - **LLM‑as‑Judge** 语义评分（人工评审模型生成的论证）  
  - **程序化文本相似度**（如 BERTScore、BLEU 等）  
- **结果**：  
  - **前沿模型**（Claude Haiku 4.5、GPT‑5‑chat、GPT‑5‑mini）在 **语义接近度** 上达 **4.6/5**，与官方文本无显著差异。  
  - **开源权重模型** 成绩显著落后（Cohen’s d > 1.4）。  
  - **任务依赖 confabulation**：对标准化立法模板（如 EU 指令转写）表现良好，但在政治独特、上下文缺失的议案上常生成 **貌似合理却缺乏依据** 的论述。  
- **概念创新**：提出 **cascading bounded rationality**，阐释在 **principal‑agent** 关系链条中，信息不对称与模型认知局限如何相互放大。  

### 11. **《Beyond Symbolic Control:
