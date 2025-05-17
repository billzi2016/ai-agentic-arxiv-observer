# 2025-05-15 · cs.CY · Part 1/1

> 论文数：14 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑05‑15 cs.CY（计算机与社会）每日研究动态报告**  
（共 14 篇论文，全文依据摘要撰写，未做任何外推或臆造）

---

## 一、整体概览  

本日的 cs.CY 章节呈现出 **四大热点方向**：

| 方向 | 关键议题 | 代表性论文（编号） |
|------|----------|-------------------|
| **1. AI 公平、伦理与治理** | 人本‑技术交互的法律责任、种族/性别公平、语言偏倚、开放‑闭源模型治理 | 1、5、10、12、14 |
| **2. 垂直行业 AI 与基础设施** | 农业机器人网络支撑、教育知识图谱、流程挖掘决策、医疗数据平台、社会数字孪生 | 2、3、4、9、13 |
| **3. LLM 定制化、信任与商业化** | 大模型即服务（LLM‑aaS）的界面/品牌定制、公开‑闭源价值取舍、影响力检测模型 | 6、12、14（兼具） |
| **4. AI 经济与技术前沿画像** | AI 能力实现率与市值偏离、全景技术映射数据集 | 7、8 |
| **5. 协同与学习工具** | 大学内部协作平台的使用效果评估 | 11 |

下面依次对每个方向进行**深入解读**，并在**新颖方法**与**未来趋势**两节进行横向归纳。

---

## 二、热点方向详细解读  

### 1. AI 公平、伦理与治理  

| 论文 | 研究核心 | 方法与实验 | 关键结论 |
|------|----------|------------|----------|
| **[1]** *Which Demographic Features Are Relevant for Individual Fairness Evaluation of U.S. Recidivism Risk Assessment Tools?* | 探索在 **individual fairness（个体公平）** 评估中，哪些人口属性应被纳入相似性函数。 | 通过 **人类受试者实验**（human‑subjects experiment）让被试判断相似度；统计分析得出对公平评估重要的特征。 | **年龄（age）** 与 **性别（sex）** 被认定为应被考虑的因素；**种族（race）** 则应在相似性评估中被 **忽略**。该结论对立法层面“个体公平”概念的落地提供了实证依据。 |
| **[5]** *Formalising Human-in-the-Loop: Computational Reductions, Failure Modes, and Legal‑Moral Responsibility* | 用 **可计算性理论**（oracle machines、many‑one 与 Turing reduction）形式化 **Human‑in‑the‑Loop（HITL）** 体系，揭示其法律与安全隐患。 | 将 HITL 划分为三类：① **全函数监控**（trivial monitoring），② **单点人工决策**（many‑one reduction），③ **深度交互**（Turing reduction）。随后构建 **失败模式 taxonomy**，对比 UK/EU 法律漏洞。 | 法律责任与技术可解释性之间存在 **不可调和的权衡**；现行法规仅覆盖“浅层”HITL，忽视交互式模型导致的 **责任空白**；提出应在法律层面区分不同 HITL 形式，避免“人 scapegoating”。 |
| **[10]** *Inclusivity of AI Speech in Healthcare: A Decade Look Back* | 回顾过去十年 AI 语音技术在医疗场景的 **包容性**（语言、口音、人口属性）现状。 | 文献综述与数据统计，识别公开数据集与研究工作对 **高资源语言、标准口音** 的偏向。 | 现有系统在 **低资源语言、边缘口音** 上表现显著下降，潜在加剧医疗不平等。呼吁 **更具代表性的数据集设计、偏差缓解研究以及政策框架**。 |
| **[12]** *Toward a Public and Secure Generative AI: A Comparative Analysis of Open and Closed LLMs* | 系统比较 **开源** 与 **闭源** 生成式 AI（Gen AI）在 **透明性、可治理性与安全性** 方面的优劣。 | 综合 **文献综述 + 批判性分析 + 对比分析**，提出 **Open‑Public‑Safe** 框架，核心维度为 **openness、public governance、security**。 | 开源模型在 **审计、偏差纠正、灵活性** 上占优势；闭源模型在 **技术支持、部署便利** 上更强。强调 **多方治理、环境可持续性** 与 **监管制度** 对构建可信 AI 的关键性。 |
| **[14]** *ChestyBot: Detecting and Disrupting Chinese Communist Party Influence Stratagems* | 针对外部信息操作（尤其是 **中共**）的 **实时检测** 与 **早期干预**。 | 构建 **pragmatics‑based language model**，对未标记的恶意影响推文进行二分类；在实验数据上达到 **98.34%** 的检测准确率。 | 提出 **“检测→干预”** 的全链路框架，能够在信息操作形成初期介入，降低对民主制度的危害。 |

#### 1.1 共性与创新点  
- **共性**：均聚焦 **技术‑社会交叉**，使用 **实验/模型/法律分析** 三种方法交叉验证，强调 *“算法并非中立”* 的社会价值取向。  
- **创新**：  
  - 论文 5 通过 **可计算性理论** 为 HITL 打下理论基座，是首个将 **oracle‑reduction** 与 **法律责任** 联系的工作。  
  - 论文 1 用 **人类主观判断** 直接为公平指标提供 **属性权重**，填补了政策层面的实证空白。  
  - 论文 14 用 **语用学特征** 替代传统 lexical‑based 检测，显著提升了 **跨语言、跨文化** 的检测鲁棒性。  

---

### 2. 垂直行业 AI 与基础设施  

| 论文 | 应用场景 | 方法亮点 | 实验与结果 |
|------|----------|----------|------------|
| **[2]** *To what extent can current French mobile network support agricultural robots?* | 法国移动网络承载 **大规模农业机器人** 的可行性评估。 | 提出 **能源‑碳足迹评估模型**，同时计算 **比特率↔网络覆盖↔可管理耕地面积** 的非线性关系。 | 在 **法国全境** 与 **5 种机器人场景** 下模拟：比特率提升导致 **碳排放呈指数增长**，可管理面积 **快速下降**，传统线性外推严重低估影响。 |
| **[3]** *Top‑Down vs. Bottom‑Up Approaches for Automatic Educational Knowledge Graph Construction in CourseMapper* | 自动化 **教育知识图谱（EduKG）** 构建，用于 MOOC 个性化学习。 | 对比 **Top‑down（知识本体先行）** 与 **Bottom‑up（文本抽取驱动）** 两种流水线；引入 **Human‑in‑the‑Loop** 让课程管理员手动校正。 | 通过 **Simple Random Sampling** 的专家评估，Bottom‑up 在 **概念召回率 & 关系准确率** 上显著优于 Top‑down。Human‑in‑the‑Loop 进一步提升 **可解释性** 与 **发布前质量**。 |
| **[4]** *Lost in Models? Structuring Managerial Decision Support in Process Mining with Multi‑criteria Decision Making* | 解决 **过程挖掘** 产生的 **模型过载** 问题。 | 将 **Analytic Hierarchy Process (AHP)** 引入模型筛选，综合 **定量指标（fitness、precision）** 与 **定性因素（文化适配度）**。 | 在 **物流企业** 的案例中，AHP 选出的模型在 **运营效率** 与 **管理层满意度** 两方面均优于单纯依据技术指标挑选的模型。 |
| **[9]** *LizAI XT – Artificial Intelligence‑Powered Platform for Healthcare Data Management* | 大规模 **临床数据结构化、语义检索** 与 **跨疾病洞察**。 | 基于 **4× NVIDIA A30（24 GB）GPU** 集群，采用 **多模态嵌入 + 语义搜索**，实现 **>95%** 的整体结构化准确率。 | 在 **16 000 例患者、115 000 份文件、800+ 变量** 的评测中，癌症达 **99.1%**、COPD **98.89%**、哮喘 **98.12%**。查询时延 **<1 s**，且数据完全 **客户端可控**，符合 GDPR、HIPAA 等合规要求。 |
| **[13]** *Towards an LLM‑powered Social Digital Twinning Platform* | 构建 **社会数字孪生（Social Digital Twin）** 以模拟公共政策的“假设情景”。 | 三层架构：① **多维真实数据 + 合成居民人口**；② **LLM‑驱动的基于代理（Agent‑Based）仿真引擎**；③ **自然语言交互 UI**。 | 通过 **挪威 Kragerø 青年辍学** 案例展示，用户仅用自然语言即可 **创建、运行、评估** 对策，并实时观测模拟结果。 |

#### 2.1 共性与创新点  
- **共性**：皆在 **“AI 与实体基础设施/行业流程的深度耦合”** 上展开，围绕 **可量化评估、透明度、可操作性** 进行方法论创新。  
- **创新**：  
  - 论文 2 首次量化 **机器人比特率增长带来的碳足迹非线性**，提供了 **政策规划** 与 **网络运营商** 的决策依据。  
  - 论文 3 将 **Bottom‑up 文本抽取** 与 **Human‑in‑the‑Loop** 结合，形成可在 **大规模 MOOC** 中快速迭代的 **闭环构建流程**。  
  - 论文 4 把 **管理层主观价值** 纳入 **AHP**，实现 **技术‑业务双向对齐**，在过程挖掘领域开创了 **多准则模型治理** 的新视角。  
  - 论文 9 在 **医疗大模型** 的 **安全合规**、**端到端实时查询** 与 **跨疾病统一结构** 方面实现了 **产业级可落地**。  
  -
