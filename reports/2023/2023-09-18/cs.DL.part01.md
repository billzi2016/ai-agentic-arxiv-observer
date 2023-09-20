# 2023-09-18 · cs.DL · Part 1/1

> 论文数：3 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2023‑09‑18 cs.DL 研究动态报告  
**主题聚焦：学术元数据（affiliation、citation、funding）的大规模计量分析 & LLM 在文献分析中的新兴应用**  

> 本日共收录 **3 篇** 论文，全部围绕 **Web of Science** 数据库展开，分别探讨 **多重隶属作者行为、文献引用与大语言模型（LLM）的交互、以及中东‑北非（MENA）地区科研经费致谢**。三篇工作既共享计量学数据来源，也体现了 **“AI + 元科学”** 的跨学科融合趋势。以下按照 **热点方向 → 代表性工作 → 方法与数据 → 共性与差异 → 新颖点 → 趋势与展望 → 科普解读** 六大板块展开，力求覆盖每篇论文的核心贡献、技术细节、实验对象及潜在应用。

---

## 一、热点方向概览  

| 热点方向 | 关键问题 | 主流技术 / 数据源 |
|----------|----------|-------------------|
| **多重隶属（Multi‑Affiliated）行为计量** | 研究者在同一时间拥有多重机构身份时的跨国/跨域分布及产出趋势 | 基于 **Web of Science** 2017‑2021 期刊论文的隶属信息，提出 **“within‑country / cross‑country”** 分类框架 |
| **LLM 与 citation 的双向融合** | ① 用 LLM 捕捉文献内引用的细粒度语义（分类、摘要、推荐） ② 将 citation 网络结构注入 LLM 预训练以提升文本表征 | 综述包括 **citation classification、citation‑based summarization、citation recommendation**；讨论 **citation prediction、network‑structure embedding、inter‑document relationship** 的融合方法 |
| **MENA 区科研经费致谢计量** | 揭示地区资助机构的结构、国内外资助比例、与国际合作的关联 | 采用 **混合方法（quantitative + qualitative）**，分析 2008‑2021 年 230 万篇 Web of Science 记录中的 **acknowledgment** 字段；重点比较 **Saudi Arabia、Qatar、Turkey、Iran、Kuwait** 等国家的资助格局 |

> **共性**：三篇均使用**大规模文献元数据**（作者隶属、引用、致谢）进行**宏观计量分析**；**方法上**侧重**规则/统计分类**（论文 1）或**文献计量混合分析**（论文 3），而论文 2 则从 **自然语言处理（NLP）视角** 探索 LLM 与 citation 的交叉创新。  

---

## 二、代表性工作详细解读  

### 1️⃣ 《Multi‑Affiliated Authors Behave Differently across Fields and Host Country Preferences: A Comparison in G7 and BRICS》  

- **研究对象**：2017‑2021 年间 Web of Science 收录的所有论文，抽取出 **拥有多重机构隶属 (multiple affiliations)** 的作者。  
- **核心贡献**  
  1. **隶属分类方案**：基于每篇论文的机构信息，将多重隶属划分为 **“within‑country”（同一国家内部）** 与 **“cross‑country”（跨国）** 两大类。  
  2. **时间趋势**：发现 **2020 年后 International multi‑affiliated 作者主导的出版数量出现下降**；中国的跨国多重隶属在 **2018 年后呈下降趋势**。  
  3. **地区与学科分布**：  
     - **G7 国家**在 **Social Sciences、Clinical & Life Sciences** 领域的多重隶属活跃度最高。  
     - **BRICS（尤其是中国、印度、俄罗斯）**在 **Physical Sciences** 相关领域更为突出。  
  4. **主机国偏好**：跨国作者更倾向于选择 **G7 机构** 作为合作/挂靠对象，尤其在 **Clinical & Life Sciences** 中表现显著。  
- **实验对象/数据**：共计 **数十万条** 多重隶属记录；通过 **Web of Science** 的机构字段进行清洗、标准化，随后进行 **字段层次聚类 + 计数统计**。  
- **可能的应用场景**：为高校/科研机构的 **国际合作政策**、**人才流动监测**、以及 **科研评估体系** 提供依据；亦可帮助基金机构识别跨国合作热点领域。

### 2️⃣ 《When Large Language Models Meet Citation: A Survey》  

- **研究目标**：系统梳理 **LLM 与 citation 分析的相互促进**，包括两大维度：  
  1. **LLM 用于引用相关任务**（**in‑text citation analysis**）。  
  2. **引用网络信息用于提升 LLM 表征**（**citation‑augmented pre‑training**）。  
- **结构概览**  
  1. **Citation Classification**：依据引用所在的语境，将引用划分为 **Background、Method, Result, Comparison 等**；介绍基于 **prompt engineering、few‑shot learning** 的 LLM 分类方法。  
  2. **Citation‑based Summarization**：利用 LLM 生成 **基于引用的文献综述**，对比传统 **extractive summarization** 与 **citation‑driven abstractive** 方法。  
  3. **Citation Recommendation**：从 **citation prediction**、**co‑citation graph**、**reference network** 三个层面，说明如何让 LLM 产生 **高质量的参考文献列表**。  
  4. **LLM 表征增强**：  
     - **Citation Prediction**：把 **是否引用** 作为预训练目标，以实现 **文献间关系感知**。  
     - **Network Structure Embedding**：将 **citation graph** 编码为 **node embeddings**，与 LLM 隐层融合（如 **GraphGPT、SciBERT‑Graph**）。  
     - **Inter‑Document Relationship**：通过 **跨文档注意力** 捕捉引文上下文，实现 **多文档统一表示**。  
- **方法亮点**：  
  - 强调 **“双向增益”**：LLM 能提升引用分析的细粒度理解；引用网络则可为 LLM 引入 **结构化的学术知识**。  
  - 提出 **“Citation‑Infused Pre‑training”** 的概念框架，为后续 **Scientific LLM（如 SciFact, Galactica）** 的设计提供参考。  
- **值得注意的资源**：文中列举了 **Citation‑Network datasets（e.g., CORD‑19, Semantic Scholar Open Research Corpus）**、**LLM APIs（GPT‑3/4, LLaMA）** 以及 **开源工具（Citation‐context extraction scripts）**。  

### 3️⃣ 《Research Funding in the Middle East and North Africa: Analyses of Acknowledgments in Scientific Publications indexed in the Web of Science (2008‑2021)》  

- **研究对象**：2008‑2021 年 **230 万篇** 归属 **MENA** 地区机构的科研论文，其中的 **Funding Acknowledgment** 字段被系统抽取。  
- **核心贡献**  
  1. **资助主体图谱**：用 **计量指标（出现频次、占比）** 绘制 **Saudi Arabia、Qatar** 等国家的 **主要资助机构**（政府、学术、产业）分布；发现 **Saudi Arabia 与 Qatar** 超过 **50%** 的论文披露资助信息。  
  2. **国际合作与资助关联**：多数 MENA 国家 **高度依赖国外资助**，这与其 **国际合作强度** 成正相关。  
  3. **国内 vs 国际出版的资助差异**：  
     - **Turkey、Iran**：资助高度集中于 **1‑2家大型国内基金**（如 **TUBITAK、Iranian National Science Foundation**）。  
     - **Saudi Arabia**：出现 **多元化资助结构**，国内外基金并存。  
     - **Iran、Kuwait**：研究主要 **由国内基金** 支持，国际资助占比低。  
  4. **部门贡献比例**：**政府与学术部门** 为科研提供 **主要经费**，**产业部门** 的参与度 **几乎为零**。  
- **方法论**：  
  - **量化阶段**：使用 **正则表达式 + 机器学习分类** 对致谢文本进行 **Funding Entity Extraction**，并构建 **国家‑资助机构矩阵**。  
  - **质化阶段**：抽取 **代表性国家案例**，进行 **内容分析**（如政策背景、基金名称解释），补充 **计量结果的解释**。  
- **实际意义**：为 **MENA 政策制定者**、**基金管理机构** 提供 **资助结构可视化**，帮助评估 **国际合作驱动的资金流动**，并为 **跨区域科研合作平台** 的建设提供数据支撑。  

---

## 三、方法与数据细节（技术剖析）  

| 论文 | 数据来源 | 处理流程 | 关键技术 | 实验/评估 |
|------|----------|----------|----------|-----------|
| 1️⃣ | Web of Science（2017‑2021） | 1️⃣ 抽取所有作者的 **affiliation strings** → 2️⃣ 标准化机构名称（拼写、语言统一） → 3️⃣ 基于国家代码进行 **within / cross** 区分 → 4️⃣ 按 **field (WoS categories)**、**year**、**G7/BRICS** 分层计数 | 规则匹配 + 国家映射表；统计检验（趋势分析） | 描述性统计、时间序列趋势图、领域分布热图 |
| 2️⃣ | 多种 citation 数据集（CORD‑19、Semantic Scholar ORC、ACL‑Anthology 等） | 1️⃣ 任务划分（分类/摘要/推荐） → 2️⃣ 设计 **prompt / fine‑tune** 流程 → 3️⃣ 引入 **citation graph** 作为额外输入（邻接矩阵、Node2Vec 向量） → 4️⃣ 预训练任务（Citation Prediction） | LLM（GPT‑3/4、LLaMA、T5） + **graph neural networks**（GAT、GCN）+ **prompt engineering** | 对比 **F1 / ROUGE / MAP** 等指标；案例分析展示 LLM 对引用语义的捕获 |
| 3️⃣ | Web of Science（2008‑2021） | 1️⃣ 抽取 **Funding Acknowledgment** 字段 → 2️⃣ 使用 **NER**（BERT‑based）标注基金名称 → 3️⃣ 归一化（机构映射、国家归属） → 4️⃣ 构建 **国家‑资助机构** 矩阵 → 5️⃣ 选取 **代表国** 进行 **内容分析**（手工编码） | 正则 + BERT‑NER；混合计量‑质化分析框架 | 统计比例、网络可视化；案例国的政策解读报告 |

> **共用技术**：三篇均依赖 **Web of Science** 的结构化元数据，且都需要 **实体标准化**（机构、基金、国家）。唯一的差异在于 **论文 2** 引入 **深度语言模型与图结构的融合**，创新点最高。

---

## 四、共性与差异  

### 1. 共性  
- **计量学视角**：聚焦 **科研产出背后的组织/资金/引用网络**，提供宏观层面的洞见。  
- **跨国比较**：① 论文 1 对 **G7 vs BRICS** 进行对比；② 论文 3 对 **国内 vs 国际资助** 进行分层；③ 论文 2 通过 **citation network** 跨文档链接。  
- **数据来源统一**：均使用 **Web of Science**，说明该数据库在计量研究中的“黄金标准”地位。  

### 2. 差异  
| 维度 | 论文 1 | 论文 2 | 论文 3 |
|------|--------|--------|--------|
| 研究对象 | **作者隶属**（多重 affiliation） | **引用文本** 与 **LLM** | **致谢（funding）** |
| 方法论侧重点 | 规则分类 + 计量统计 | LLM + 图神经网络 + 预训练 | 统计抽取 + 质化案例 |
| 关注地区 | **G7 与 BRICS**（全球视角） | 全球文献（无地域限制） | **MENA**（地区聚焦） |
| 主要结论 | 跨国多重隶属在 2020 年后下降；G7 为主要“宿主国”。 | LLM 能提升引用分类、摘要、推荐；引用网络可提升 LLM 表征。 | MENA 资助高度依赖 **政府/学术**，产业参与极低；国内外资助比例随合作强度变化。 |

---

## Five、新颖方法与亮点  

1. **论文 1 – “within‑country / cross‑country” 隶属框架**  
   - 首次提出 **多重隶属的国家层级划分**，为后续 **跨国科研流动** 研究提供统一标签。  

2. **论文 2 – “Citation‑Infused Pre‑training”**  
   - 将 **citation prediction** 设为 LLM 的自监督目标，首次在 **语言模型预训练阶段** 融入 **结构化科学知识**。  
   - 系统归纳 **LLM 在 citation‑related downstream tasks** 的最新进展，形成明确的 **任务树（classification → summarization → recommendation）**。  

3. **论文 3 – “混合计量‑质化” 方法**  
   - 通过 **机器抽取 + 手工编码** 双管齐下，解决了 **致谢文本噪声大、表述多样** 的难题。  
   - 以 **国家‑资助机构矩阵** 形式可视化资金流向，为 **政策评估** 提供可操作的 **仪表盘**。  

---

## Six、值得关注的趋势与未来展望  

| 趋势 | 说明 | 潜在研究方向 |
|------|------|--------------|
| **计量学与大模型的深度融合** | 论文 2 示范了 **citation network → LLM 表征** 的双向增益，预示未来会出现 **“Scientific‑LLM”**（如 SciFact、ChatScience）专门用于文献检索与评审。 | - 研发 **citation‑aware LLM**（加入图注意力层）<br>- 探索 **LLM‑generated citation 推荐系统** 在学术搜索引擎中的实用性 |
| **跨国科研流动的微观波动** | 论文 1 显示 **2020 年后** 国际多重隶属下降，可能与 **COVID‑19、地缘政治** 相关。 | - 深入追踪 **疫情、制裁** 等外部冲击对科研合作网络的影响<br>- 用 **网络动力学模型** 预测未来跨国合作趋势 |
| **地区科研资助结构可视化** | 论文 3 揭露 MENA 区域 **政府/学术资助占比高、产业参与低** 的局面，为 **产业‑学术协同** 提供政策导向。 | - 设计 **跨区域资助协同平台**，鼓励产业基金进入<br>- 将 **资助网络与合作网络** 融合，构建 **“Funding‑Collaboration” 双层图** |
| **领域差异化的多重隶属与资助模式** | 从论文 1 与论文
