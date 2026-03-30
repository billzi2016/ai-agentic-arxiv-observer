# 2026-03-28 · cs.CY · Part 1/1

> 论文数：5 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑28  cs.CY（Computers and Society）当日研究动态报告**  
（共 5 篇论文，全部来自 arXiv cs.CY 类别）

---

## 一、总体概览与热点方向

| 方向 | 论文数量 | 关键议题 |
|------|----------|----------|
| **AI 与社会治理** | 2 | ① LLM‑驱动的人格化社会模拟（《Persona‑Based Simulation of Human Opinion at Population Scale》） ② 法律制度与 “Agentic AI” 定义的脱节（《Mind The Gap: How The Technical Mechanism Of Agentic AI Outpace Global Legal Frameworks》） |
| **AI 在政治传播中的伦理与效应** | 1 | AI‑介导的政治外展（《The Hidden Costs of AI‑Mediated Political Outreach: Persuasion and AI Penalties in the US and UK》） |
| **AI 教育资源与评测** | 1 | 罗马尼亚数学试卷长时序数据集（《RoMathExam: A Longitudinal Dataset of Romanian Math Exams (1895‑2025) with a Seven‑Decade Core (1957‑2025)》） |
| **算法、制度与文化生态** | 1 | 音乐市场多样性与算法/制度交互（《The Shrinking Sweet Spot: How Algorithms, Institutions, and Social Priors Shape Musical Ecosystems》） |

可以看到，本期 **cs.CY** 的研究聚焦在 **“AI 技术如何在不同社会层面（公共舆论、法律监管、政治沟通、教育评估、文化消费）产生深层次、结构性影响”** 四个维度。大多数工作不仅提供 **数据、模型或实验**，更试图 **搭建理论框架** 来解释 **技术‑社会交互的机制**，并提出 **政策或设计层面的建议**。

---

## 二、代表性工作详解

### 1. 人格化大规模社会模拟——SPIRIT 框架  
**论文**：《Persona‑Based Simulation of Human Opinion at Population Scale》  

#### 研究动机  
传统社会科学模型往往只 **预测** 个体的某一次回答或行为（基于人口统计或统计相关），难以 **模拟同一人物在不同情境下的持续、连贯的态度变化**。如果能够在计算模型中捕捉“个人的内部心理结构”，则可以在政策实验、舆情干预等情境下进行 **虚拟的“人类”实验**。

#### 方法核心  
- **Semi‑structured Persona Inference and Reasoning for Individualized Trajectories (SPIRIT)**：  
  - **输入**：公开的社交媒体帖子（Twitter、Reddit 等）以及可公开获取的调查元数据。  
  - **两阶段推理**：  
    1. **结构化属性抽取**：使用心理学量表（如 Big‑Five）将文本映射为人格特质、价值观、世界观等结构化向量。  
    2. **叙事文本整合**：利用 LLM（本文主要基于 GPT‑4‑Turbo）生成或归纳能够反映人物生活经历的叙事段落，形成 **半结构化 persona 描述**。  
- **Persona‑conditioned LLM Agent**：把上述 persona 作为系统提示（system prompt）喂入 LLM，使其在回答调查问题或对社会事件作出反应时表现出 **“该人物”** 的独特思维路径。  

#### 实验与评估  
- **数据来源**：美国 Ipsos KnowledgePanel（一个具备全国代表性的概率抽样面板，包含自报告的议题立场、人格测量等）。  
- **对比基线**：① 仅使用人口统计（年龄、性别、地区）构建的 “demographic persona”，② 无 persona（纯 LLM 预测）。  
- **关键指标**：  
  - **自报告匹配率**：在 25 项议题上，SPIRIT‑conditioned 模拟的回答与真实受访者的自报告相符率提升约 **12%**（相较于 demographic baseline）。  
  - **异质性再现**：模拟群体内部的方差（如意见分歧、极端态度）更接近真实样本。  
- **案例展示**：针对“气候变化政策”与“疫苗接种”两个话题，SPIRIT 能够呈现同一 persona 在不同时间点（“疫情前” vs “疫情后”）的态度漂移，体现了 **时间敏感的意见轨迹**。

#### 社会价值  
- **虚拟受访者面板**：可在无需再度招募实地受访者的情况下，快速评估 **政策干预、危机沟通** 的预期效果。  
- **伦理提醒**：作者在讨论中指出，使用真实社交媒体数据生成 persona 可能触及 **隐私与伪造人格** 的伦理风险，需要配套的监管框架。

---

### 2. 法律框架与“Agentic AI”概念的定义鸿沟  
**论文**：《Mind The Gap: How The Technical Mechanism Of Agentic AI Outpace Global Legal Frameworks》  

#### 研究动机  
随着 **Agentic AI**（具备自主决策、工具使用能力的模型）在工业界快速落地，监管机构（EU AI Act、OECD、NIST、UK ICO 等）已开始立法。但 **技术文献** 与 **法律文本** 在对“何为 agentic”上的定义存在明显偏差，导致监管可能“抓不到重点”。

#### 调研范式  
- **文献与规范收集**：系统梳理了 **11 份监管文件** 与 **6 种主流开发者架构**（包括 OpenAI “function‑calling”、Google Gemini 的 “tool use”、Meta Llama‑2‑Agent 等）。  
- **对比维度**：  
  1. **能力 vs 架构**：法律多把 **“能够生成有目的性输出”** 误认为“具备代理结构”。  
  2. **认知属性**：将 **概率性 token 预测** 误读为 **“认知推理”**。  
  3. **自主性度量**：把 **自主度** 视作连续尺度，而非 **从单次推理转向“循环‑调用‑反馈”** 的结构性跃迁。  

#### 提出的技术定义（共识）  
> **Agentic AI**：一种机器学习系统，其核心运行模式为 **“循环式推理 + 外部工具（API、工具库）调用 + 结果反馈”**，并通过 **系统级 prompt / policy** 控制其行动边界。

#### 监管缺口的具体表现  
- **制度层面**：现行法规聚焦于 **模型输出、训练数据、风险评估**，却未覆盖 **system prompts、API 权限、沙箱/编排代码**——这些才是实现 **“循环‑调用‑反馈”** 的关键技术要素。  
- **治理后果**：因定义模糊，监管往往只能在 **“使用阶段”**（如对 API 调用频率设限）进行事后处罚，而难以在 **“设计阶段”** 防止 **agentic 功能的滥用**（例如自动化网络钓鱼、伪造新闻等）。

#### 建议与前瞻  
- **技术‑法律协同立法**：在法律文本中嵌入 **“循环‑工具‑反馈”** 的技术特征描述。  
- **标准化系统 Prompt**：制定 **Prompt‑Transparency** 标准，要求开发者公开 agentic 系统的 **“决策回路”** 配置。  
- **监测基础设施**：构建 **Agentic Activity Auditing (AAA)** 框架，用于记录和审计模型的 tool‑call 日志。

---

### 3. AI‑介导政治外展的双重惩罚  
**论文**：《The Hidden Costs of AI‑Mediated Political Outreach: Persuasion and AI Penalties in the US and UK》  

#### 研究空白  
大多数 AI‑政治沟通研究关注 **“说服效果”**（即受众态度是否改变），忽视 **受众对“沟通手段本身”的价值判断**。本研究首次系统检验 **“说服性”** 与 **“AI 介入”** 两个维度对公众评价的独立影响。

#### 实验设计  
- **规模**：美国、英国各 **1,800** 名受访者（共 3,600），事先做好人口配比（年龄、教育、政治倾向）。  
- **2×2 因子**：  
  - **意图**：信息性 (informational) vs 说服性 (persuasive)  
  - **沟通主体**：真人（human） vs AI‑mediated（如 ChatGPT‑assisted 邮件）  
- **评估维度**（5 项）：接受度、自治感威胁、感知益处、组织信任、道德正当性。  

#### 关键发现  
| 维度 | “说服性”惩罚 | “AI”惩罚 |
|------|------------|----------|
| 接受度 | 说服性信息显著降低（效应 d ≈ -0.41） | AI 介入同样导致接受度下降（d ≈ -0.38） |
| 个人自治感 | 受众感知更受威胁（d ≈ -0.47） | AI 介入导致类似的威胁感知（d ≈ -0.44） |
| 组织信任 | 说服性外展降低对组织的信任（d ≈ -0.36） | AI 介入进一步削弱信任（d ≈ -0.39） |
| 益处感知 | 两者均显著降低（分别 -0.33 / -0.31） | — |
| 正当性 | 受众对 AI‑mediated 信息的正当性评分更低（d ≈ -0.42） | — |

- **交互效应**：两种惩罚在多数指标上呈**叠加**（即同时为说服性+AI 时评价最差），但未出现显著的乘法放大效应，说明两者是 **相对独立的负面机制**。

#### 社会意义  
- **民主治理警示**：即使 AI‑mediated 信息不导致显著的态度改变，其 **负面感知** 可能抑制公众对政治组织的信任，从而削弱公共参与。  
- **政策建议**：监管应关注 **“沟通正当性”**（如对 AI 生成内容进行标签、透明度披露），同时在 **说服性信息**（如针对选民的精准投放）上设置 **伦理边界**。

---

### 4. 罗马尼亚数学试卷长期数据集（RoMathExam）  
**论文**：《RoMathExam: A Longitudinal Dataset of Romanian Math Exams (1895‑2025) with a Seven‑Decade Core (1957‑2025)》  

#### 背景需求  
在 **低资源语言**（如罗马尼亚语）环境下，几乎没有 **大规模、时间跨度宽阔** 的教育评测数据，限制了 **难度建模、课程演化分析** 以及 **LLM 在教育场景的评估**。

#### 数据集构建  
- **时间跨度**：1895‑2025（超过 130 年），核心稳态期 1957‑2025（近 70 年）共 **600+** 完整试卷，**10,592** 题目。  
- **来源**：国家教育部公开档案、历史教材、线上考试平台。  
- **结构化**：统一 **JSON** schema，字段包括 `year`, `track (M1‑M4)`, `question_text`, `solution_text`, `topic_tags`, `embedding`（使用 **Sentence‑Transformers multilingual‑ro‑base** 预训练模型生成的 dense 向量）。  
- **元数据**：每道题目附带 ** provenance trace**（扫描来源、OCR 置信度、人工校对记录），保证可追溯性。  

#### 解决缺乏历史心理测量的问题  
- **Solution Complexity Metric**：基于 **问题文本的语义深度、运算符数量、解答步骤长度** 计算的数值，作为 **难度的内部代理**。  
- **验证**：在三种前沿推理模型（**GPT‑5‑mini**, **DeepSeek‑R1**, **Qwen3‑235B‑Thinking**）上进行 **生成答案**，将模型错误率与该指标关联。**跨模型相关系数 r > 0.72**，说明该指标能捕捉到 **“内在数学深度”**，而非随机噪声。  

#### 研究示例与发现  
- **“体制转变”**：通过对比 1950‑1970 与 1990‑2025 两段数据，发现 **题型比例从几何/解析几何向代数‑函数为主的转变**，对应罗马尼亚教育政策的 “代数化” 进程。  
- **LLM 基准**：使用上述数据集对三大模型进行 **zero‑shot** 评估，报告了 **平均正确率 58%（GPT‑5‑mini） / 62%（DeepSeek‑R1） / 64%（Qwen3‑235B‑Thinking）**，并提供 **错误类型标签**（计算错误、概念误解、步骤缺失），为后续 “数学解释型 LLM” 训练提供标注方案。  

#### 对低资源教育 AI 的推动意义  
- 为 **罗马尼亚及相邻语言社区**（如摩尔多瓦）提供 **标准化评测基准**，推动 **多语言数学教育模型** 的研发。  
- 数据集的 **topic‑tag 与 embedding 检索** 能够支撑 **个性化学习路径推荐**、**教材编排自动化** 等应用。

---

### 5. 算法、制度与社会先验对音乐生态的共同塑造  
**论文**：《The Shrinking Sweet Spot: How Algorithms, Institutions, and Social Priors Shape Musical Ecosystems》  

#### 研究目标  
解释为何 **某些国家的音乐市场** 保持多样性（如意大利的“Sanremo”），而 **其他市场** 则出现 **高度公式化、明星垄断**（如某些亚洲流行市场）。传统经济模型（superstar、rational‑addiction、Bayesian learning）只能解释其中一两个因素，缺失 **技术平台与制度交互** 的视角。

#### 理论框架  
- **Active Inference**（主动推断）来自认知科学：个体通过 **“感知‑行动循环”** 来最小化 **自由能（surprisal）**。  
- 将 **听众偏好** 建模为 **随每一次音乐接触更新的后验分布**，其中 **舒适度（familiarity）** 与 **新颖度奖励（novelty reward）** 在每一步产生张力。  
- **三大调节因素**：  
  1. **Algorithmic Curation**：平台推荐系统的 **exploration‑exploitation 参数**（如 Spotify 的 “Discover Weekly” vs “Top‑Charts”）  
  2. **Institutional Gatekeeping**：如国家级音乐节、版权法、广播配额制度  
  3. **Social Priors**：听众的 **文化资本**、社会网络中的 **同辈影响**  

#### 代理模型与仿真预测（Agent‑Based Simulation）  
- **四大预测**：  
  1. **算法阈值效应**：一旦 curation 强度跨越 **≈0.68 的非线性阈值**，消费多样性急剧下降（Shannon entropy 下降 30%+）。  
  2. **制度效应**：强制度（高版权配额、强制多元播放）降低 **winner‑take‑all** 强度，提升新艺术家进入概率。  
  3. **文化资本缓冲**：高教育/收入的听众对 **算法压制** 更具抵抗力，保持更高的探索率。  
  4. **供给侧崩塌**：在 **高策划‑高同质** 系统（如某些 K‑pop 市场），音乐作品的属性分布趋向 **单峰**，导致产业链的 “多元化” 供应下降。  

#### 实证检验（四国案例）  
| 国家 | 关键制度/平台特征 | 观察到的生态特征 |
|------|------------------|-------------------|
| 意大利 | “Sanremo” 国家级音乐节、广播配额 30% 本土作品 | **高多样性**（genre Shannon entropy
