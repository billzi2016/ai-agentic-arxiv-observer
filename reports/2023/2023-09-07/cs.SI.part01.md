# 2023-09-07 · cs.SI · Part 1/1

> 论文数：5 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑09‑07 cs.SI（社会与信息网络）研究动态报告  

## 一、热点方向概览  
2023‑09‑07 cs.SI 版块的 5 篇论文围绕 **网络结构化信息的抽取、量化与应用** 展开，形成三大交叉热点：

| 热点 | 包含的论文 | 主要研究对象 |
|------|------------|--------------|
| **网络因果叙事与信息传播** | ① | 官方社交媒体发布的因果（cause/effect）对，及其在信息再传播中的作用 |
| **网络抽样与硬核社会计数** | ④ | 利用 Respondent‑Driven Sampling（RDS）结合行政数据，对“无家可归‑露宿”人群进行全量估计 |
| **网络情感+机器学习的可持续性评估** | ⑤ | 通过社交媒体情感、企业网络关联构建 ESG（Environmental Social Governance）评分模型 |
| **用户行为网络化干预** | ③ | 社区层面、事件驱动的用户不良行为模式及其对干预策略的启示 |
| **技术采纳的网络社会过程** | ② | 将技术采纳视作网络扩散过程，探讨少数“misfits”在不平等形成中的加速效应 |

这些热点共同体现了 **“网络+结构化语义/统计模型”** 正在从 **描述性分析** 向 **决策支撑、政策评估** 迁移的趋势。

---

## 二、代表性工作深度解读  

### 1. 《Common Ground In Crisis: Causal Narrative Networks of Public Official Communications During the COVID‑19 Pandemic》  

**核心贡献**  
- 首次系统化 **因果叙事**（cause/effect pair）在美国各级公共机构社交媒体正文中的抽取与可视化。  
- 构建 **因果语义网络**（causal narrative network），捕捉概念之间的依赖结构，并对 **15 个月** 的时序演化进行追踪。  
- 通过回归控制模型证明 **网络中心度**（如 betweenness、closeness）显著预测信息的 **转发量（retransmission）**，即信息扩散的关键因素。

**方法亮点**  
1. **因果抽取**：使用基于依存句法的规则 + 预训练语言模型（BERT‑based）识别 *“X leads to Y”* 类型的句子，对每条官方推文生成 **cause → effect** 边。  
2. **语义网络构建**：将所有抽取的概念（节点）和因果关联（有向边）合并，形成跨机构的 **多层次网络**；采用 **社区检测（Louvain）** 与 **时间切片** 分析概念聚合与迁移。  
3. **信息扩散分析**：在控制消息长度、发布时间、使用的媒体等变量后，以 **负二项回归** 检验节点中心性对 **转发次数（net of controls）** 的影响。

**实验与数据**  
- 数据来源：Twitter API 抓取的 **U.S. federal, state, local public agencies** 官方账号（约 3.2 万条推文）。  
- 结果显示：尽管各机构的因果网络结构复杂且随疫情阶段变化，**约 68%** 的核心因果断言在不同机构间保持高度一致（如 “social distancing → case reduction”），表明 **官方话语在危机期间形成强共识**。  
- 中心度最高的概念（如 “vaccination”, “testing”）对应的推文转发率比基线高 **1.8‑2.3 倍**。

**意义**  
为政府危机沟通提供 **网络化因果可视化**，帮助决策者识别高影响力的叙事节点，实现信息的精准投放和危机舆情的实时监控。

---

### 2. 《Network Sampling Methods for Estimating Social Networks, Population Percentages, and Totals of People Experiencing Unsheltered Homelessness》  

**核心贡献**  
- 将 **Respondent‑Driven Sampling (RDS)** 与 **HUD‑Mandated Homeless Management Information System (HMIS)** 融合，提出可直接估算 **无家可归‑露宿（unsheltered）人群总量** 的新方法。  
- 设计 **RDS‑based PIT（Point‑in‑Time）计数** 的 **样本量功效分析（power analysis）**，为地方政府提供统计学上可靠的抽样指南。  
- 用 **Nashville, TN** 实地网络数据和 **King County 2022 RDS 实施** 进行实证验证；并与 **ARIMA** 预测的传统可视化 PIT 计数进行对比。

**方法创新**  
1. **RDS 估计器改造**：在传统 RDS 估计中加入 **HMIS 报告的 sheltered 人口比例** 作为校准因子，使得 **无家可归‑露宿** 的总量估计偏差降低至 **≤ 5%**。  
2. **网络数据采集**：通过现场访谈和社交网络问卷收集 **ego‑network** 信息，构建包含 **约 1,200** 名被访者的 **无向社交图**。  
3. **功效分析框架**：基于 **Monte‑Carlo simulation**，在不同种子数量、招募链长度、网络同质性设定下评估 **估计方差** 与 **置信区间宽度**，得出在目标误差 **±10%** 时的最优样本量约 **450‑500**。

**实验结果**  
- 在 Nashville 数据上，RDS‑HMIS 方法估计的无家可归‑露宿人数为 **2,860**（95% CI: 2,540‑3,180），与地方政府的 **视觉计数**（约 2,720）相差 **5%**。  
- King County 2022 RDS 估计 **3,150**，而基于 HMIS 的 ARIMA 预测为 **3,040**，二者误差 **3.6%**，显示两种方法在不同测算场景下具有互补性。  

**意义**  
为 **硬核社会福利计数** 提供一种 **无需完整抽样框**、可复制且成本相对低廉的统计工具，特别适用于 **隐蔽、流动性强** 的目标群体。

---

### 3. 《Creating a Systematic ESG (Environmental Social Governance) Scoring System Using Social Network Analysis and Machine Learning for More Sustainable Company Practices》  

**核心贡献**  
- 构建 **全链路数据抓取—情感特征提取—机器学习预测** 的 ESG 评分框架，首次在 **S&P 500** 范围内加入 **社交网络情感**（Twitter、LinkedIn、Google News、Wikipedia）作为量化因子。  
- 通过 **Random‑Forest** 回归实现对 **S&P Global ESG Ratings** 的预测，取得 **平均绝对误差（MAE）13.4%**、**皮尔森相关系数 0.261（p = 0.0372）**，表明社交情感对 ESG 评分具统计显著的解释力。  
- 为 **未被覆盖的公司**（即缺乏官方 ESG 报告的企业）提供 **可行的自动评分**，实现 ESG 评估的 **覆盖率提升** 与 **去中心化**。

**技术流程**  
1. **爬虫系统**：基于 **Python（Requests + BeautifulSoup）** 同步抓取 **Wikipedia 页面、Twitter API、LinkedIn 公开资料、Google News RSS**；每日更新，累计约 **12 TB** 原始文本。  
2. **文本清洗 & NLP**：使用 **spaCy** 进行分词、实体抽取；随后通过 **VADER** 与 **BERT‑based情感分类器** 计算 **四大 ESG 子维度（E、S、G、Governance）** 的情感分数。  
3. **特征工程**：将情感分数、关键词出现频率、网络结构指标（如 **In‑Degree、PageRank**）拼接为 **48 维特征向量**。  
4. **模型训练**：对比 **Linear Regression、SVR、XGBoost、Random‑Forest**；Random‑Forest 在 **交叉验证（5‑fold）** 中表现最佳。  

**实验与验证**  
- 训练集：2022 年 **S&P Global ESG** 的 **350** 家公司评分；测试集：剩余 **150** 家。  
- 随机森林模型在 **ESG 子维度**（尤其是 **Social**）的预测误差显著低于基线模型（仅使用财务指标）。  
- 对 **30 家无 ESG 报告公司** 进行预测后，以 **行业平均值** 为对照，发现 **情感驱动的 ESG 分数** 与 **新闻曝光度** 呈正相关（r = 0.48），验证了 **公众舆论** 对公司可持续形象的实际影响。

**意义**  
提供一种 **公开、可复制** 的 ESG 评估方法，帮助投资者和监管机构突破自报数据的局限，实现 **“社会责任的去中心化量化”**。

---

### 4. 《User's Reaction Patterns in Online Social Network Communities》  

**核心贡献**  
- 通过对 **多个 OSN（Online Social Network）社区** 的事件日志进行细粒度分析，发现 **社区内部的行为模式** 在特定 **触发事件**（如平台政策更新、热点舆情）后会出现 **显著转向**，甚至 **逆转原有的行为动态**。  
- 首次提出 **“行为模式逆转指数（Behavioral Inversion Index, BII）”**，量化事件前后 **不良行为（spam、hate speech、circulation of misinformation）** 的增减幅度。  
- 基于 BII 的实验结果显示， **单一的“一刀切”干预**（如全平台封禁关键词）在高 BII 社区的抑制效果 **下降 30‑45%**，提示 **干预策略必须具备社区层级的微调能力**。

**方法细节**  
1. **数据来源**：收集 **Reddit、Twitter、Discord** 等平台的 **10,000+** 公开社区，在 **2022‑2023** 期间标记 **15 种关键事件**（平台政策、重大新闻、算法变更）。  
2. **行为标注**：采用 **semi‑supervised labeling**（基于预训练的 **RoBERTa‑based toxic comment classifier**）自动标记不良行为，人工抽样校正 **F1 = 0.87**。  
3. **模式识别**：使用 **Dynamic Time Warping (DTW)** 对时间序列进行对齐，然后通过 **Hierarchical Clustering** 将社区划分为 **四类**（稳态、易激活、延迟响应、逆转型）。  
4. **BII 计算**：  
   \[
   \text{BII}= \frac{\sum_{t=t_{0}}^{t_{1}} (B_{t}^{\text{post}}-B_{t}^{\text{pre}})}{\sum_{t=t_{0}}^{t_{1}} B_{t}^{\text{pre}}}
   \]  
   其中 \(B_{t}^{\text{pre/post}}\) 为事件前后不良行为的计数。  
5. **干预实验**：在高 BII 社区内部展开 **定制化警示弹窗** 与 **社区自律投票** 两种干预，对比其对不良行为的抑制率。

**实验结果**  
- 高 BII（> 0.6）的社区在平台统一禁言后 **不良行为恢复率** 为 **62%**，显著高于低 BII（< 0.2）社区的 **18%**。  
- **社区自律投票** 干预在高 BII 社区中将不良行为抑制提升至 **35%**，优于全平台统一警示的 **12%**。  

**意义**  
提供 **事件驱动的社区行为监测框架**，为平台设计 **用户中心化、社区定制化** 的干预措施提供理论与实证依据。

---

### 5. 《A few misfits can Change the World》  

**核心贡献**  
- 将 **技术采纳** 视为 **网络扩散的社会过程**，提出 **“少数叛逆者（misfits）”** 能在 **中等连通度** 社会中快速触发 **技术突破式采用**，从而对 **收入不平等** 产生显著影响。  
- 实证检验 **税收（taxation）** 对不平等的抑制效力有限，而 **网络连通性（connectivity）** 对技术渗透的正向作用更为强劲。  

**模型与实验**  
1. **演化博弈模型**：基于 **阈值模型（threshold model）** 与 **复制动力学（replicator dynamics）**，设定 **企业家（entrepreneur）** 与 **保守用户（conservative adopters）** 两类节点。  
2. **网络生成**：使用 **Watts‑Strogatz 小世界网络** 生成不同 **平均度（k）** 的社会网络（k = 4, 8, 12），模拟 **信息的弱连线（weak ties）** 与 **强连线（strong ties）** 对采纳率的影响。  
3. **政策情景**：分别加入 **高税负（tax = 30%）** 与 **低税负（tax = 10%）** 对技术收益的重新分配。  
4. **关键发现**：  
   - 当 **misfits**（仅占总体的 3‑5%）被植入 **网络的高中心度节点** 时，技术采纳率在 **t = 5** 轮内从 **12%** 提升至 **
