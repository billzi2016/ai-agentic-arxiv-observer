# 2024-10-04 · cs.CY · Part 1/1

> 论文数：7 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑10‑04 cs.CY（计算机与社会）研究动态报告**  
（共 7 篇论文，覆盖教育技术、AI治理、平台偏见、健康数据分析、产业管理等多个社会视角）

---

## 一、热点研究方向概览

| 方向 | 关键议题 | 代表性论文 | 主要贡献 |
|------|----------|-----------|----------|
| **AI‑助力编程教育** | 通过自然语言与生成式 AI 交互，降低语法学习门槛，培养问题求解与 Prompt 设计能力 | 【1】Integrating Natural Language Prompting Tasks in Introductory Programming Courses | 将两类 **Prompt‑focused 活动** 融入 6 周入门编程课程，验证其对学习难度感知与传统评估的区别。 |
| **AI治理与多方协作** | 模拟 AI 赛跑、数字外交、跨国合作与风险治理 | 【2】Strategic Insights from Simulation Gaming of AI Race Dynamics、【4】Computational Diplomacy: How “hackathons for good” feed a participatory future for multilateralism in the digital age | ① 通过 43 场“Intelligence Rising”游戏抽象出 AI 竞争的**不稳定效应**与**国际合作**要点。② 将 **hackathon** 视作“**computational diplomacy**”，用开发者社区推动 SDG（可持续发展目标）实现。 |
| **平台算法偏见审计** | 自动补全系统的种族刻板印象与内容治理 | 【3】Examining Racial Stereotypes in YouTube Autocomplete Suggestions | 对 YouTube **autocomplete** 进行算法审计，运用 **critical discourse analysis** 阐释出现的五大社会语境（Appearance、Ability、Culture、Social Equity、Manner）。 |
| **教育课程规划分析** | 课程顺序偏差检测、部分序模型在教学数据中的应用 | 【5】Evaluation of Study Plans using Partial Orders | 将 **partial order alignment** 用于比较“**proposed**”与“**actual**”课程序列，提出以**全部尝试学期**或**通过学期**两种视角度量偏差。 |
| **行为数据驱动的健康诊断** | 在缺乏医学检查的前提下，用日常行为预测慢性疾病 | 【6】Chronic Disease Diagnoses Using Behavioral Data | 收集 629 人 3 个月的行为日志，利用多种 **ML** 模型实现 **糖尿病、血脂异常、高血压** 的诊断准确率分别为 80.2%、71.3%、81.2%。 |
| **高技术产业管理与国产替代** | 产业项目组合管理、OLAP 决策支持、投资热度评估 | 【7】Management of high‑tech companies in conditions of import substitution | 结合 **modified OLAP** 架构构建航空业统一信息空间，使用 **gross value added coefficient** 评估投资吸引力并提出产业平衡建议。 |

> **总体趋势**：2024‑秋季的 cs.CY 研究正从“**技术本身**”向“**技术与社会交互**”深化。生成式 AI 被引入教学与治理场景；平台算法的社会责任审计日益受到关注；行为数据与部分序模型等 **新型数据科学方法** 正在进入教育、健康、产业等传统领域。

---

## 二、代表性工作深度解读

### 1. AI‑助力编程教育  
**论文**：Integrating Natural Language Prompting Tasks in Introductory Programming Courses  

- **研究动机**：传统入门编程课程侧重语法、代码调试，容易让新手感到“语法恐惧”，削弱对问题求解的兴趣。生成式 AI（如 Codex、ChatGPT）让“**自然语言 Prompt**”成为与代码生成的桥梁，提供了新的教学切入点。  
- **实验设计**：在 6 周、4 个实验室（lab）中加入两类任务：  
  1. **NL‑Prompt 任务**——学生仅用自然语言描述要解决的计算问题，AI 负责生成代码；评估学生对问题抽象与需求描述的能力。  
  2. **Prompt‑to‑Code 对齐任务**——学生依据给定的代码片段，撰写等价的自然语言 Prompt，以感知 Prompt 与代码的对应关系。  
- **核心发现**：  
  - 学生对 **传统编程测验**（语法/调试）表现与其自报的“编程难度感受”呈显著负相关（即感到困难的学生分数低）。  
  - 对 **Prompt 任务** 的表现与自报难度的相关性显著弱化，说明两类任务衡量的是 **不同的认知技能**（语言抽象 vs. 语法操作）。  
  - 大多数学生对 Prompt 任务表现出 **更高的兴趣**，认为能更直接体现“解决问题”的价值。  
- **教育启示**：在计算机入门教学中加入 **Prompt 设计与评估**，可以帮助难以跨越语法门槛的学生聚焦于 **算法思维** 与 **人与 AI 的协作**，为后续的 AI‑augmented coding 培养基础能力。

### 2. AI 竞争与治理的模拟游戏  
**论文**：Strategic Insights from Simulation Gaming of AI Race Dynamics  

- **方法概述**：作者基于四年内 **43 场**名为 **“Intelligence Rising”** 的情景模拟游戏（多方角色包括政府、企业、科研机构），对游戏日志进行系统归纳与案例分析。  
- **主要洞见**：  
  1. **AI 赛跑的去稳定化效应**——竞争会导致研发速度的指数增长，同时增大**系统性风险**（如安全失控）。  
  2. **国际合作的关键性**——多数成功路线依赖于 **跨国协议**，但协议的 **稳健性** 极易被技术突破或政策变动冲击。  
  3. **企业‑国家利益冲突**——企业追求商业优势，国家强调安全与领袖地位，两者不易调和。  
  4. **网络安全的双刃剑**——在游戏中，**网络攻击**常被用来延缓竞争对手的进度，也可能引发 **意外危机**（如 AI 失控）。  
- **价值贡献**：通过沉浸式游戏，让参与者**亲身经历**AI 发展不确定性，增强对 **治理复杂性** 的感性认识，为政策制定者提供 **情境式前瞻**。  
- **后续应用**：可将游戏结果转化为 **情景库**，配合真实政策模型（如系统动力学）进行更精细的风险评估。

### 3. Hackathon‑驱动的“计算外交”  
**论文**：Computational Diplomacy: How “hackathons for good” feed a participatory future for multilateralism in the digital age  

- **概念创新**：提出 **“computational diplomacy”**——利用 **hackathon**（短期编程马拉松）作为 **数字治理的“kairos”时刻**，聚合开发者、设计师与社会组织的**集体智能**，共同攻克 **SDG（可持续发展目标）**。  
- **数据来源**：爬取 **Devpost** 与 **GitHub**，统计 **2010‑2023** 期间 30%（约 1/3）的 Hackathon 项目围绕 SDG 主题。  
- **机制阐释**：  
  - **神经生物学层面**：Hackathon 激活大脑奖赏系统，提升合作与同理心，降低偏见。  
  - **制度层面**：活动产生的 **开源产出** 与 **原型** 能迅速进入政策试点，形成 **自下而上** 的治理循环。  
- **意义**：为传统的 **多边主义** 注入 **技术驱动的参与式** 元素，提供 **动态、可迭代** 的治理工具箱。  

### 4. YouTube 自动补全中的种族刻板印象  
**论文**：Examining Racial Stereotypes in YouTube Autocomplete Suggestions  

- **研究对象**：YouTube 搜索框的 **autocomplete**（自动补全）功能。  
- **审计方法**：对四个种族（如 **亚洲、非洲、拉丁、美洲原住民**）的关键词进行系统查询，收集自动生成的建议列表。随后使用 **critical discourse analysis（批判性话语分析）** 对结果进行语义归类。  
- **发现的五大社会语境**：  
  1. **Appearance（外貌）**——强化外貌特征关联的刻板印象。  
  2. **Ability（能力）**——暗示智力或体能差异。  
  3. **Culture（文化）**——将某些文化行为标签化。  
  4. **Social Equity（社会公平）**——出现歧视性言论或对不平等的暗示。  
  5. **Manner（举止）**——对言行举止的刻板描述。  
- **结论**：YouTube 的 **用户生成内容** 与平台算法共同导致了 **历史偏见的持续再现**，但也出现了**少数族裔抵抗与后种族社会的愿景**。作者呼吁 **内容审查政策** 与 **算法透明度** 的改进，以降低种族伤害。  

### 5. 基于部分序的课程规划偏差评估  
**论文**：Evaluation of Study Plans using Partial Orders  

- **背景**：高校常为学生提供 **学习路线图**（study plan），但实际选课顺序常因课程开设、个人进度等因素偏离。传统比较方法（完全序列相似度）对顺序偏差不够鲁棒。  
- **技术手段**：  
  - 将 **study plan** 形式化为 **process model**（有向无环图），  
  - 将学生实际选课行为抽象为 **partial order**（不要求全序），  
  - 通过 **partial order alignment** 计算两者的 **偏差度量**。  
- **创新点**：  
  - **时间容忍**：同时考虑 **课程顺序差异** 与 **实际/预期学期的时间差**，实现更细粒度的偏差分析。  
  - **双视角**：区分 **“尝试学习”**（所有选课学期）与 **“通过学习”**（仅通过学期），为教学评估提供 **行为层** 与 **成绩层** 两种视角。  
- **实验**：在 **RWTH Aachen University** 的真实选课数据上验证，展示了在课程供给波动情况下的稳健性。  

### 6. 行为数据驱动的慢性疾病早筛  
**论文**：Chronic Disease Diagnoses Using Behavioral Data  

- **研究动机**：慢性病（糖尿病、血脂异常、高血压）在早期往往缺乏临床检查数据，导致干预时机延迟。  
- **数据收集**：629 名志愿者持续 **3 个月** 上传的 **日常行为数据**（如步数、睡眠时长、饮食记录、日程安排等），共计约 56,610 条行为日志。  
- **模型与实验**：对比 **Logistic Regression、Random Forest、XGBoost、Neural Networks** 等多种 **ML** 方法，使用 **5‑fold cross‑validation** 评估诊断准确率。  
- **成绩**：  
  - 糖尿病诊断 **80.2%**  
  - 高血脂诊断 **71.3%**  
  - 高血压诊断 **81.2%**  
- **解释性分析**：采用 **Shapley (SHAP) 值** 解释模型特征重要性，发现如 **夜间活动水平、餐后血糖感知、睡眠质量** 等特征与对应疾病高度相关，且与医学文献的已知风险因素相吻合。  
- **社会价值**：展示 **非医学、低成本行为监测** 也能实现早期筛查，为 **移动健康（mHealth）** 与 **公共卫生预警** 提供可行路径。  

### 7. 高技术产业的国产替代与决策支持  
**论文**：Management of high‑tech companies in conditions of import substitution  

- **宏观背景**：在 **俄罗斯** 的 **进口替代**（substitution）政策驱动下，高技术行业面临供应链重构与本土化需求。  
- **技术路径**：  
  - 引入 **modified OLAP（在线分析处理）** 系统，对航空产业的 **项目组合、进度、成本** 等多维数据进行统一管理。  
  - 构建 **统一信息空间**，实现跨企业、跨部门的数据共享与实时决策。  
- **评价指标**：使用 **gross value added coefficient**（产值增值系数）衡量项目对经济的贡献，进而评估 **投资吸引力**。  
- **发现**：识别出 **投资过热** 的子行业（如部分航空电子系统），并提出 **市场纠偏** 与 **项目资产回流** 的政策建议，以防止资源错配。  
- **实践意义**：为 **高技术企业** 在外部环境剧变（如制裁、供应链中断）时提供 **数据驱动的危机应对** 框架。  

---

## 三、新颖方法与技术亮点

| 方法 | 论文 | 创新点 | 适用场景 |
|------|------|--------|----------|
| **Prompt‑Centric 教学实验** | 【1】 | 将自然语言 Prompt 直接嵌入编程课程，测量 **问题抽象** 能力而非传统语法掌握度。 | 编程入门教育、AI‑辅助学习平台。 |
| **情景模拟游戏 + 结构化案例分析** | 【2】 | 通过长期累计的 **43 场** 游戏数据提炼**策略模式**（如国际协议脆弱性）。 | AI 伦理/治理政策制定、风险情景演练。 |
| **Hackathon 作为 Computational Diplomacy 框架** | 【4】 | 将 **短时协作创新** 与 **多边治理** 关联，提出“**kairos**”时机概念。 | SDG 项目孵化、数字外交、公共部门创新。 |
| **Critical Discourse Analysis + Autocomplete Audit** | 【3】 | 结合**算法审计**与**话语分析**，系统归类种族偏见的五种社会语境。 | 平台内容监管、搜索/推荐系统公平性审计。 |
| **Partial Order Alignment for Study‑Plan Deviation** | 【5】 | 使用 **partial order** 兼容实际课程的弹性顺序，提供 **时间+顺序** 双维度偏差度量。 | 高等教育教学质量监控、学生学业路径推荐系统。 |
| **行为数据 + SHAP 解释的慢性病预测模型** | 【6】 | 仅依赖 **非医疗行为日志** 达到 **80%+** 的诊断精度，并用 **Shapley** 明确特征-疾病关联。 | mHealth 应用、公共卫生早筛、个人健康管理。 |
| **Modified OLAP + GVA 系数的产业投资评估** | 【7】 | 在 **高技术产业** 引入 **多维在线分析**，并用 **gross value added coefficient** 量化项目经济贡献。 | 产业政策分析、项目组合管理、供应链本土化决策。 |

---

## 四、值得关注的研究趋势

1. **生成式 AI 与教育深度融合**  
   - 从单纯的代码生成转向 **Prompt 设计教学**，帮助学生把 **自然语言** 转化为 **可执行代码**，降低学习门槛。
