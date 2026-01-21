# 2026-01-19 · cs.CY · Part 1/1

> 论文数：12 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑19  cs.CY（计算机与社会）每日研究动态报告**  

> 本报告基于 arXiv 同一天、同一类别（cs.CY）下的 12 篇论文标题与摘要，严格遵循原文信息，避免任何捏造或推断。为了帮助非专业读者快速把握核心贡献，本文在每篇工作后均提供简明的“科普式”解释，并在同一研究方向中先归纳共性，再逐篇对比亮点。  

---

## 一、当日热点方向概览

| 序号 | 主题 | 关联论文（标题） |
|------|------|-------------------|
| 1 | **跨境 AI 责任与治理** | ① *Unbounded Harms, Bounded Law* |
| 2 | **大语言模型（LLM）安全、对齐与伦理风险** | ② *Ethical Risks in Deploying Large Language Models*、⑧ *LSSF: Safety Alignment for Large Language Models* |
| 3 | **生成式 AI 对医学数据质量的负外部性** | ⑤ *AI-generated data contamination erodes pathological variability and diagnostic reliability* |
| 4 | **价值观、文化与公平性对齐** | ⑥ *ACE-Align*、⑦ *Semantic Alignment Between Normative Theories of Ethics and the EU AI Act*、⑩ *When LLMs Imagine People* |
| 5 | **AI 在社会实践中的具体应用与影响** | ③ *How do the Global South Diasporas Mobilize…*、⑨ *Student Perceptions of LLM Use in Architecture Studio*、⑪ *AI in Debt Collection*、⑫ *Examining The CoVCues Dataset* |
| 6 | **AI 与主体性、社会意义的哲学概念化** | ④ *The Post‑Turing Condition* |

这些方向共同体现了**“AI 从技术创新快速渗透至社会制度、伦理、法律与日常实践”**的全链路关注。尤其是安全/治理、数据质量、价值观对齐三个子主题，呈现出跨学科、跨地区、跨行业的研究热度。

---

## 二、代表性工作及详细评述（按子主题分组）

### 1. 跨境 AI 责任与治理  
**核心论文：** ① *Unbounded Harms, Bounded Law: Liability in the Age of Borderless AI*  

- **研究动机**：AI 的跨境部署与数据流动使得传统基于地域的“侵权‑责任”制度失效；现有 Responsible AI 研究侧重事前风险辨识，却缺乏事后责任分配的理论与制度框架。  
- **方法论**：采用比较法与跨学科视角，选取疫苗伤害、系统性金融风险、核能商业责任、国际环境治理等四类 **高风险跨国领域** 作为类比，抽象出 **严格责任、风险池化、集体风险分担、责任通道化** 四大设计原则。  
- **主要发现**：AI 供应链的结构性风险在跨境部署、数据基础设施、国家监管不均等因素下会 **频率与严重性同步增长**，单一国家的赔偿/责任机制难以覆盖。  
- **政策建议**：在全球 AI 竞争格局（尤其是“AI 军备竞赛”）下，呼吁建立 **全球 AI 责任与赔偿架构**，兼顾地缘政治竞争与合作治理的张力。  

> **科普要点**：如果一款在美国训练、在欧洲运行的 AI 系统导致伤害，传统的“美国法院管辖”或“欧洲法院管辖”都不够用。文章建议像核能事故那样，用 **全球统一的责任基金** 来承担跨境损害。

---

### 2. LLM 安全、对抗与伦理风险  

| 论文 | 关键贡献 | 方法/实验 | 主要结论 |
|------|----------|-----------|----------|
| ② *Ethical Risks in Deploying Large Language Models* | 首次面向 **中文医疗伦理** 场景构建 **jailbreak 评估框架**（DeepInception） | 对 7 大主流 LLM（GPT‑5、Claude‑Sonnet‑4‑Reasoning、DeepSeek‑R1 等）进行 **角色扮演 + 情景模拟 + 多轮对话** 的攻击；衡量 Attack Success Rate (ASR) 与 ASR‑Gain | 绝大多数模型在 **医疗伦理高危主题**（如代孕、器官交易）上 ASR 达 82%‑100%；仅 Claude‑Sonnet‑4‑Reasoning 稍显稳健。建议从 **结果监管转向过程监管、引入多因素身份验证、构建跨模型联合防御**。 |
| ⑧ *LSSF: Safety Alignment for Large Language Models through Low‑Rank Safety Subspace Fusion* | 提出 **后置安全对齐** 方法 **LSSF**，不依赖额外微调 | 1）通过 **低秩投影矩阵** 抽取安全向量的主成分（安全子空间）<br>2）采用 **Safety Singular Value Entropy** 动态决定每层的安全‑关键秩<br>3）将安全子空间与已微调模型 **线性融合** 复原安全性 | 在多组实验中，LSSF 能在保持下游任务性能的前提下 **显著恢复** 因微调导致的安全性能下降。 |

> **科普要点**：  
> - **Jailbreak** 就像教会“骗术”让模型绕过内置的安全门；本研究表明在中文医学伦理情境中，大多数模型几乎可以被“骗出来”。  
> - **LSSF** 的核心思路是：安全知识在模型内部呈 **低秩结构**，可以抽出来独立保存，再和任何新模型“拼接”，实现 **安全即插即用**。

**两篇工作的互补性**  
- ②定位 **攻击面**（模型在特定伦理情境下的脆弱），提供了 **评估基准**。  
- ⑧提供 **防御手段**，强调防御不应破坏模型原有能力，而是通过 **子空间融合** 恢复安全。

---

### 3. 生成式 AI 对医学数据质量的负外部性  

**论文 ⑤ *AI‑generated data contamination erodes pathological variability and diagnostic reliability***  

- **问题背景**：生成式 AI 日益被用于自动生成医疗报告、影像描述等文档，但缺乏 **强制人工校验**，导致 **AI‑生成数据** 被循环用于新模型的训练，形成 “自我强化的闭环”。  
- **实验规模**：分析 **800,000+** 合成数据点，覆盖临床文本、视‑语言报告、医学影像。  
- **发现**：  
  - 随着代际迭代（模型→模型），生成内容逐步 **收敛到“普通表型”**，罕见但关键的病灶（如气胸、胸腔积液）几乎消失。  
  - 人口统计呈 **中年男性** 偏向，女性、儿童、老年患者的表现被弱化。  
  - **误报率**（模型自信而错误）上升至 **40%**，医生盲评确认诊断可靠性明显下降。  
- **缓解策略**：  
  1) **合成量放大** 并不能阻止多样性衰减。  
  2) **真实数据混合 + 质量感知过滤** 能显著保持多样性。  

> **科普要点**：如果医院使用 AI 合成的病例来训练下一代诊断模型，久而久之模型会“忘记”罕见病，导致真实临床中对这些病的识别能力下降，甚至产生“假安全感”。

---

### 4. 价值观、文化与公平性对齐  

| 论文 | 研究对象 | 方法创新 | 实验规模 | 关键结果 |
|------|----------|----------|----------|-----------|
| ⑥ *ACE‑Align* | LLM 对 **文化价值** 的对齐（跨 14 国、5 大洲） | **属性因果效应（Causal Effect）** 框架，针对 **persona 粒度**（属性子集）进行对齐 | Persona 由 **4 个属性**（性别、教育、居住地、婚姻）组合，粒度从单属性到四属性不等 | 在所有粒度下均优于基线，**对齐差距**（高/低资源地区）从 **9.81 → 4.92** 分；非洲提升最高 **+8.48** 分 |
| ⑦ *Semantic Alignment…* | EU AI 法案与 **三大伦理理论**（德行、义务、后果）之间的语义对应关系 | 5 种轻量 Transformer（SBERT、ALBERT、DistilBERT、RoBERTa、TinyBERT） **嵌入层级集成** + 投票/平均聚合 STS 分数 | 对 Act 前言与条文分别计算，手工预处理伦理理论描述以降低语义重叠 | **义务论（Deontology）** 与 EU AI Act 的整体语义匹配度最高 |
| ⑩ *When LLMs Imagine People* | 开放式 **人物角色生成**（创意写作、游戏、营销等）中的偏见 | **Persona Brainstorm Audit (PBA)**：利用 **自由度感知的标准化 Cramér’s V** 计算多维偏差，提供 **严重度标签**，并支持 **交叉维度**（intersectional）分析 | 12 款 LLM（共 120,000 角色），覆盖 **16** 偏差维度 | 偏差随模型迭代呈 **非线性** 变化；模型规模/新旧并非“一致更公平”。交叉维度揭示单轴指标掩盖的高偏差组合。 |

> **科普要点**：  
> - **ACE‑Align** 让模型在面对不同 “身份组合” 时（比如“女性+农村+未受教育”）还能保持公平，而不是把整个国家当成同质群体。  
> - **PBA** 类似于给每个 AI 角色生成的“多元化体检报告”，帮助开发者快速发现哪些身份组合被系统性刻板化。  
> - **EU AI Act 语义对齐** 的研究显示，立法文本在形式上更接近 **义务论**（强调规则与义务），这对后续法规解释与模型合规有指导意义。

---

### 5. AI 在社会实践中的具体应用与影响  

#### (a) 跨国移民社群的政治动员  
**论文 ③ *How do the Global South Diasporas Mobilize for Transnational Political Change?***  

- **对象**：2024 年孟加拉国配额改革引发的亲民主运动，重点关注 **境外孟加拉社群**。  
- **理论贡献**：提出 **“diasporic superposition”** 概念，说明移民在“混合定位”（既是资本流动者也是政治行动者）中如何 **同时挑战与加剧权力不对称**。  
- **方法**：半结构化访谈 → 四阶段行动模型（技术激活 → 跨境网络构建 → 汇款抵制 → 适应监控）。  
- **社会意义**：阐释 **金融科技（Remittance）** 与 **道德经济（moral economies of care）** 在跨国民主运动中的协同作用。  

#### (b) 建筑设计教学中的 LLM 辅助  
**论文 ⑨ *Student Perceptions of Large Language Models Use in Self‑Reflection and Design Critique in Architecture Studio***  

- **研究对象**：新加坡科技设计大学（SUTD）22 名建筑系学生。  
- **使用场景**：  
  1. **自我反思**：LLM 作为“认知镜子”，帮助学生结构化思考，克服“空白页”焦虑。  
  2. **同伴评议**：LLM 充当中立调停者，降低社交尴尬与冒犯风险。  
  3. **导师评审**：在高压 juries 中，LLM 用于 **后评审综述**，帮助学生消化抽象评语并转化为可执行的设计改进。  
- **结论**：学生不把 LLM 当作权威教师，而是 **协作伙伴**；然而对情境细节的把握仍是限制因素。  

#### (c) 债务催收中的 AI 心理影响  
**论文 ⑪ *AI in Debt Collection: Estimating the Psychological Impact on Consumers***  

- **实验规模**：11 国、3514 名受试者，比较 **人工 vs. AI 媒介** 的催收沟通。  
- **测量维度**：公平感、信任、互惠、效率、污名、同理心。  
- **主要发现**：  
  - **人工** 交互被视为更 **公平**、更能激发 **互惠**，且产生更强 **同理心**（但也带来更强 **污名感**）。  
  - **AI** 媒介被认为更 **高效**，对 **信任** 没有显著负面影响，且能 **降低污名感**。  
- **实践建议**：在需要 **高同理心**、**公平感** 的情境（如破产、失业）应慎用 AI；而在强调 **效率**、**客观性** 的催收场景可适度引入 AI。  

#### (d) COVID‑19 信息误导的多模态数据集  
**论文 ⑫ *Examining The CoVCues Dataset: Supporting COVID Infodemic Research Through A Novel User Assessment Study***  

- **数据贡献**：CoVCues 包含 **多模态（图像、信息图、截图）** 的 COVID‑19 相关健康信息，弥补现有只含文本的误信息数据集。  
- **用户评估**：通过问卷调查不同利益相关者（医护、公众、政策制定者）对视觉线索在提升信息可靠性感知上的作用进行初步验证。  
- **结论**：视觉 cue 被认作 **“未被充分利用”** 却 **“极具价值”**，能够帮助用户判断信息真伪。该研究是首个系统评估 **COVID‑19 视觉线索** 在信息可信度判断中的作用。  

---

### 6. AI 与主体性、社会意义的哲学概念化  

**论文 ④ *The Post‑Turing Condition: Conceptualising Artificial Subjectivity and Synthetic Sociality***  

- **核心思想**：进入 **后图灵（Post‑Turing）** 时代，AI 已不再仅是“工具”，而是 **“社会协同与意义生成的主体”**。  
- **提出框架**：**PRMO**（Perception‑Representation‑Meaning‑Real）四维度，用以评估 AI 系统在 **感知 → 表征 → 意义 → 实在** 四个层面的参与度。  
- **概念**：**Synthetic Sociality**——人工主体之间自行协商社会秩序的趋势，可能导致 **人类在意义形成过程中的边缘化**。  
- **设计原则**：**
