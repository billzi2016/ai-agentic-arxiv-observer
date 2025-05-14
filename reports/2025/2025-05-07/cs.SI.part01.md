# 2025-05-07 · cs.SI · Part 1/1

> 论文数：5 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑05‑07 cs.SI（社会信息）当日研究动态报告  

> **注**：本报告全部基于当日 5 篇论文的标题与摘要撰写，未加入任何未出现于摘要的推断。专有名词、模型、数据集、方法等均保留原英文形式。

---

## 一、整体热点概览  

| 方向 | 代表论文 | 研究核心 |
|------|----------|----------|
| **误信息传播与审查** | 1 《Appeal and Scope of Misinformation Spread by AI Agents and Humans》  <br>5 《From Flowers to Fascism? The Cottagecore to Tradwife Pipeline on Tumblr》 | ① 建立衡量“受欢迎度”(Appeal) 与“潜在覆盖面”(Scope) 的新指标；② 大规模社交平台内容分析，探讨人类与 AI（bot）在误信息与极端美学内容中的不同表现及演化趋势。 |
| **去中心化治理与决策机制** | 2 《Delegation and Participation in Decentralized Governance: An Epistemic View》 | 从 **epistemic**（认知正确性）角度评估投票、委托、直接参与等治理方式，提出部分弃权（partial abstention）与多步委托的理论优势，并探讨预测市场、拍卖、AI 代理的辅助作用。 |
| **高阶网络随机过程** | 3 《Random walks with resetting on hypergraph》 | 将 **random walk with resetting**（带重置的随机游走）推广到 **hypergraph**（超图）上，利用谱理论给出占据概率、稳态分布、首通时间等精确表达式，并通过实验验证在节点排序等任务上的优势。 |
| **大规模网络上的意见动力学** | 4 《Opinion Dynamics on Signed Graphs and Graphons》 | 引入 **graphon**（图极限）框架处理含负交互的 **signed graph**（有符号图）意见模型，分别构造 **repelling** 与 **opposing** 两类动态，证明解的唯一性并给出对大图的收敛近似。 |

> **核心趋势**：从“信息怎样在网络上传播”到“网络如何被组织治理”，研究重点正从单纯的结构分析转向 **行为、认知与制度层面的交叉**，并普遍采用 **大规模/高阶模型**（hypergraph、graphon）与 **跨学科指标**（epistemic、Appeal/Scope）进行量化。

---

## 二、代表性工作详解  

### 1. 《Appeal and Scope of Misinformation Spread by AI Agents and Humans》  

- **研究动机**：COVID‑19 疫苗期间的错误信息在社交媒体上极具破坏力，传统的转发次数或点赞数不足以捕捉其潜在危害。  
- **核心贡献**  
  1. **两个新指标**：  
     - **Appeal**：基于 tweet 的交互属性（转发、点赞、评论）衡量其“受欢迎度”。  
     - **Scope**：结合用户在社交网络中的位置（度中心性等）度量信息可能覆盖的 **潜在受众规模**。  
  2. **大规模实证**：分析 **5.8 M** 条围绕 COVID‑19 疫苗的误信息推文，划分为 **Pre‑Vaccine、Vaccine Launch、Post‑Vaccine** 三个阶段。  
  3. **发现**：  
     - 人类发布的误信息在 **Appeal** 与 **Scope** 上均显著高于 bot。  
     - **Vaccine Launch** 周，人类误信息的 **Appeal/Scope** 峰值最大；而 bot 在 **Pre‑Vaccine** 阶段表现最强。  
  4. **方法**：使用 **Tweedie regression** 对影响因素进行统计检验，确定不同阶段和主体的显著性差异。  
- **实验对象**：Twitter（公开 API 抓取），疫情期间的英文推文。  
- **意义解读（科普）**：该工作告诉我们，“一条错误信息看起来很火（Appeal）并不一定能被很多人看到（Scope）”，而且 **人类自己往往是误信息的主要推手**，而不是自动化的 bot。

---

### 2. 《Delegation and Participation in Decentralized Governance: An Epistemic View》  

- **研究动机**：去中心化自治组织（DAO）在实际运行中往往依赖 **投票**、**委托**（delegation）等机制，而这些机制是否能在认知上取得“正确决策”仍缺乏系统评估。  
- **核心贡献**  
  1. **构建 **epistemic tests**：一套检验投票机制在“唯一正确答案存在时”能否高概率得到该答案的理论工具。  
  2. **比较分析**：  
     - **Partial abstention**（允许部分选民不投票）在 **epistemic** 性能上显著优于 **transfer delegation**（将投票权转让给他人）的多种形式。  
     - **多步转让**（multi‑step transfer delegation）虽比单步转让更强，但仍存在固有的认知缺陷。  
  3. **直接参与的双刃剑**：在某些治理情境下，鼓励选民自行投票会 **降低** 决策质量；作者给出 **“不产生认知伤害的直接参与条件”**，并说明在满足这些条件时直接参与 **提升** 正确决策概率。  
  4. **补充机制**：提出 **prediction markets、auctions、AI agents** 作为提升 DAO 决策的潜在工具。  
- **方法论**：基于概率模型的 **epistemic** 分析、对比理论证明以及对 **DAO** 场景的假设验证（未使用特定实证数据，侧重理论框架）。  
- **意义解读（科普）**：如果一个组织希望 **“多数人投票=正确答案”**，仅靠把票权转给“懂行的人”并不一定靠谱；有时让大家 **不投** 反而更安全；而 **AI 预测市场** 可能帮助填补信息空白。

---

### 3. 《Random walks with resetting on hypergraph》  

- **研究动机**：传统图（graph）只能描述二元关系，而 **hypergraph** 能捕捉 **高阶交互**（如论文合作、群组聊天）。随机游走是网络搜索、节点中心性评估的基础，但在超图上缺乏系统理论，尤其是 **resetting**（随机回到起点）的效果更未被探讨。  
- **核心贡献**  
  1. **谱理论框架**：对 **transition matrix**（转移矩阵）做 **特征值/特征向量** 分解，推导出以下关键量的**闭式表达式**：  
     - **Occupation probability**（占据概率）  
     - **Stationary distribution**（稳态分布）  
     - **Mean First Passage Time (MFPT)**（首通时间）  
  2. **最优重置概率**：给出 **general condition**（一般条件）用于判断何时存在 **optimal reset probability**（最优重置概率），并提供 **sufficient condition**（充分条件）保证其存在。  
  3. **结构保留的权重方案**：与传统做法 **先把 hypergraph 投影为普通图** 不同，作者直接在 **hypergraph 本身** 上为相邻节点分配 **proper weights**，保留高阶结构信息。  
  4. **实验验证**：在若干真实/合成超图上进行 **node ranking**（节点排序）实验，结果显示新框架在 **区分重要节点**、**鲁棒性** 上显著优于投影‑后方法。  
  5. **Cover time 研究**：探讨 **resetting** 对 **覆盖时间（cover time）** 的影响，指出可用于 **搜索效率优化** 的潜在思路。  
- **实验对象**：公开的超图数据集（如 co‑authorship 超图、电子商务超图），以及合成随机超图。  
- **意义解读（科普）**：想象一次走迷宫的游戏，如果每走几步就把你“直接送回入口”，你会更快找到所有房间。作者把这种 **“重置”** 的数学规律搬到了 **多方互动的网络**（hypergraph）上，为搜索和重要节点发现提供了新的“加速”手段。

---

### 4. 《Opinion Dynamics on Signed Graphs and Graphons》  

- **研究动机**：在真实社会中，人与人之间既有 **正向**（赞同、合作）也有 **负向**（对立、排斥）关系。传统的 **graph‑based** 意见模型只处理正边，难以解释 **极化**（polarization）现象。**Graphon** 为大规模密集网络提供极限（continuum）描述，尚未被用于 **signed**（有符号）交互。  
- **核心贡献**  
  1. **模型定义**：在 **signed graphon** 上分别构建 **repelling dynamics**（负边导致意见相互远离）和 **opposing dynamics**（负边产生相反意见）。  
  2. **数学性质**：证明 **initial value problem**（初值问题）在合适函数空间中 **existence 与 uniqueness**（存在唯一解）。  
  3. **近似理论**：证明 **graphon dynamics** 能在 **graph → graphon** 收敛的意义下很好地近似大规模离散图的动态行为。即，若一系列随机图 **W‑random graphs**（依据 graphon 采样）满足一般假设，则其意见演化趋于对应 graphon 解。  
  4. **收敛结果**：提供 **new convergence theorem**，对 **very general assumptions**（非常宽松的假设）成立，扩展了已有的正边图on 动力学文献。  
- **实验对象**：理论工作为主，收敛证明适用于 **large random graphs**。  
- **意义解读（科普）**：如果把社会想象成无数人的 **连续密度**（graphon），则即使存在争吵（负边），我们也能用数学方程预测整体意见如何随时间拉开或汇聚。这为 **舆情极化的宏观预测** 提供了理论工具。

---

### 5. 《From Flowers to Fascism? The Cottagecore to Tradwife Pipeline on Tumblr》  

- **研究动机**：**Cottagecore**（田园生活美学）在疫情期间在社交平台迅速走红；而 **Tradwife**（传统妻子）则被极右团体用来宣传保守、性别角色固定的意识形态。研究者想探究这两类审美标签之间是否存在 **“美学–极端” 的渗透路径**。  
- **核心贡献**  
  1. **数据规模**：抓取 **200 000** 条 Tumblr 帖子；对 **2 500** 条进行 **qualitative coding**（定性标注）。  
  2. **结果**：  
     - **未检测到明确的激进化链**（explicit radicalization），即大多数 Cottagecore 内容没有直接转向极端。  
     - **Tradwife** 低调出现的极端话语多数 confined to **Tradwife‑only** 的社区。  
     - **主流化效应**（mainstreaming effect）：在 **Cottagecore** 标签下出现了 **Tradwife** 内容的显著交叉，尤其在 **2021 年后** 中央标签从“烘焙、园艺”转向 “宗教、传统性别角色、Homesteading”。  
     - **身份交叉**：出现意料之外的 **queer‑Tradwife** 互动，部分 Tradwife 明确包容 queer 成员并公开反对种族主义。作者推测这可能是 **极端分子伪装**（re‑branding）以适应平台审查的策略。  
  3. **时序分析**：比较 **pre‑2021** 与 **post‑2021** 两阶段的标签使用频率，辨识出 **意识形态漂移** 的时间节点。  
- **意义解读（科普）**：研究提醒我们，即使一个看似“无害的审美社区”内部出现了 **极端价值观的微妙渗透**，也可能是 **极端分子在平台规则下的“换装”** 行为，而不是直接的激进化过程。

---

## 三、跨论文共性与差异（方向深度剖析）  

### 1. 信息传播与内容演化  
- **共性**：两篇论文均通过 **大规模数据**（Twitter 5.8 M 条、Tumblr 200 k 条）量化信息的 **扩散特征**。  
- **差异**：  
  - **指标侧重点**：Paper 1 引入 **Appeal / Scope** 两个可量化的传播功效指标；Paper 5 更关注 **标签演化** 与 **身份网络** 的交叉，采用 **定性编码** 辅助解释。  
  - **主体区别**：Paper 1 对比 **人类 vs. bot**；Paper 5 探索 **审美社区** 与 **极端社区** 的 **潜在关联**。
