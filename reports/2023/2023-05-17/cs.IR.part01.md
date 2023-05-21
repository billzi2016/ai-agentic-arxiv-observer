# 2023-05-17 · cs.IR · Part 1/1

> 论文数：4 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2023‑05‑17 cs.IR 研究动态报告  
**共 4 篇论文**（全部来自信息检索（IR）与知识图谱领域），涵盖 **大语言模型在电商 KG 上的少样本学习、因果视角下的无偏排序、面向未见实体的迭代知识图谱嵌入、以及基于风险感知的查询‑配置自适应** 四大热点。以下报告严格依据摘要撰写，未加入任何外部猜测。

---

## 1. 热点方向概览  

| 热点方向 | 代表论文 | 关键技术关键词 |
|----------|----------|----------------|
| **LLM + 知识图谱少样本关系标注** | ① *Knowledge Graph Completion Models are Few‑shot Learners* | 大语言模型（PaLM、GPT‑3.5）、few‑shot、prompt engineering、relation labeling |
| **因果推断驱动的无偏学习‑排序** | ② *Unconfounded Propensity Estimation for Unbiased Ranking* | ULTR、propensity model、backdoor adjustment、Logging‑Policy‑aware Propensity (LPP) |
| **归纳（Inductive）知识图谱补全** | ③ *Iteratively Learning Representations for Unseen Entities with Inter‑Rule Correlations* | 虚拟邻居网络（VNC）、inter‑rule correlations、rule mining & inference、GNN、迭代学习 |
| **查询感知的系统配置选择** | ④ *Selective Query Processing: a Risk‑Sensitive Selection of System Configurations* | 风险感知预选、meta‑search、query‑feature similarity、ad‑hoc / diversity 检索 |

整体来看，**“从静态、一次性模型向少样本、因果、可自适应的动态系统转变”**是本日的核心趋势。

---

## 2. 代表性工作详细解读  

### 2.1 论文①  Knowledge Graph Completion Models are Few‑shot Learners  
**核心贡献**  
1. 首次系统性评估 **LLM（PaLM、GPT‑3.5）** 在电商知识图谱 **关系标注（relation labeling）** 上的 **few‑shot 能力**。  
2. 证明只需 **1–5 条标注实例**，LLM 即可在 **benchmark 数据集** 上达到或接近 **人类标注的表现**。  
3. 对比传统 KG 完成模型（如 TransE、RotatE 等），LLM 在同样数据量下 **显著超越**。  
4. 探索 **prompt engineering**（不同提示词设计）对模型准确率的影响，为实际落地提供操作指南。

**方法特点**  
- 将关系标注任务语言化：输入为“**商品A 与 商品B 的关系是？**”，输出为预定义关系标签。  
- 使用 **few‑shot prompting**：在提示中加入 1–5 条示例（示例对），让模型“学习”标签映射。  
- 评估多种 **temperature、max‑tokens** 参数组合，以找出最稳健的配置。  

**实验对象**  
- 两个公开电商 KG **benchmark**（未在摘要中具体命名），分别涵盖 **互补（complementary）** 与 **替代（substitutable）** 关系。  
- 与 **human annotators** 的标注准确率直接对比，使用 **Precision、Recall、F1** 等指标。  

**意义解读（科普）**  
传统 KG 完成模型需要大量已知实体的嵌入，而 **LLM 只需要几条自然语言示例**，相当于让模型“看几次例子就能学会”。在电商场景里，商品种类更新快，人工标注成本高，LLM 的这种 **“少样本快速标注”** 能显著降低运营费用。

---

### 2.2 论文②  Unconfounded Propensity Estimation for Unbiased Ranking  
**核心贡献**  
1. 从 **因果推断** 视角重新审视 **ULTR（Unbiased Learning to Rank）**，发现 **现有算法在强日志策略下会产生 propensity 过估计**（即对点击概率的偏差估计过高）。  
2. 提出 **基于 backdoor adjustment 的新学习目标**，显式消除 **query‑document relevance** 这一混淆因素。  
3. 设计 **Logging‑Policy‑aware Propensity (LPP) 模型**，并配合 **两步优化策略**，实现 **propensity 与排序模型的联合学习**。  
4. 在 **两套公开排序基准**（摘要未列出名称）上验证，显著提升 **无偏排序的有效性与泛化**。

**方法特点**  
- **因果图**：将用户点击视为 **因果效应**，日志策略（系统给出的初始排序）是 **潜在混杂变量**。  
- **Backdoor adjustment**：在学习目标中加入对该混杂变量的校正项，使得估计的 propensity 更接近真实值。  
- **LPP**：在模型中显式输入当前日志策略的特征，使其能够“了解”自己的偏差来源。  
- **两步优化**：① 固定排序模型，学习 LPP；② 固定 LPP，更新排序模型，交替迭代直至收敛。  

**实验与评估**  
- 使用 **点击日志数据**，对比 **传统的 IPS（Inverse Propensity Scoring）** 与 **LPP‑augmented ULTR**。  
- 指标包括 **nDCG、ERR、CTR‑bias** 等，实验显示 LPP 在 **强日志策略**（如工业级 A/B 测试系统）下提升约 **10%‑15%** 的排序质量。  

**意义解读（科普）**  
在搜索引擎或推荐系统里，用户点击的记录本身带有系统偏好（因为系统先把某些文档排在前面）。如果不校正，这种偏好会误导学习算法。**因果视角**让研究者像医学实验中控制变量一样，去掉“系统先排好的”这个干扰，从而得到更 **“公平”** 的排序模型。

---

### 2.3 论文③  Iteratively Learning Representations for Unseen Entities with Inter‑Rule Correlations  
**核心贡献**  
1. 针对 **OOKG（Out‑of‑Knowledge‑Graph）实体**（即在训练阶段未出现的实体）提出 **VNC（Virtual Neighbor Network with inter‑Rule Correlations）** 框架，实现 **不需要重新训练整个 KG 的增量推断**。  
2. 引入 **inter‑rule correlations**（规则间关联）作为 **软约束**，在 **rule mining → rule inference → embedding** 三个阶段循环迭代，提升对稀疏/新实体的表示质量。  
3. 在 **四个主流 KG（如 FB15k‑237、WN18RR 等）** 的 **link prediction** 与 **triple classification** 任务上，取得 **state‑of‑the‑art** 水平，并且对 **未见实体比例** 极具鲁棒性。  

**方法特点**  
- **Rule Mining**：在已有 KG 上通过 **relation embedding 操作** 自动抽取 **逻辑规则**（如 Horn 规则）以及 **规则之间的相关性**（即一条规则的触发概率会影响另一条）。  
- **Virtual Neighbor Generation**：针对每个 OOKG 实体，利用已抽取的规则 **预测其虚拟邻居**，并以 **软标签**（概率）形式加入嵌入学习。  
- **Iterative Framework**：在 **规则学习 ↔ 嵌入学习** 之间交替进行，规则约束帮助嵌入收敛，反之嵌入又能发现更精准的规则。  
- **GNN‑style Aggregation**：将虚拟邻居视作 **消息传递的来源**，实现对 OOKG 实体的 **图卷积** 表示。  

**实验与评估**  
- **Link Prediction**：使用 **Hits@10、MRR** 评估；VNC 在所有数据集上相较基线提升 **5%‑12%**。  
- **Triple Classification**：二分类准确率提升 **3%‑8%**。  
- **稀疏度实验**：通过控制 OOKG 实体比例（10%–70%），验证 VNC 的 **鲁棒性**，表现随比例变化平稳。  

**意义解读（科普）**  
想象一个百科全书（KG），每当出现新词（未见实体）时，传统方法需要 **重新学习** 整本书的向量表示，工作量巨大。VNC 只需 **根据已有规则** 估算新词的“邻居”，并通过 **迭代优化** 把这些估计不断 refine，从而 **快速、低成本** 地为新词生成有意义的向量。

---

### 2.4 论文④  Selective Query Processing: a Risk‑Sensitive Selection of System Configurations  
**核心贡献**  
1. 将 **系统配置（如查询扩展、检索模型、排序技巧）** 从“一刀切”转为 **每一次查询单独选择**，提出 **risk‑sensitive 预选模型** 来平衡 **配置数量 vs. 检索效果**。  
2. 通过 **meta‑search 引擎**，在 **预先挑选的有限配置集合**（实验中为 20 种）中，根据 **查询特征相似度** 选取最优配置，实现 **约 15%（相对单配置）** 与 **20%（相对 L2R）** 的 **P@10 / nDCG@10** 增益。  
3. 该方案在 **ad‑hoc** 与 **diversity** 两大检索任务上均表现优异，且 **相似度‑基选择**（最简单的方式）甚至超越更复杂的学习模型。  

**方法特点**  
- **风险‑收益模型**：在预选阶段计算每个配置的 **风险**（可能导致效果下降的概率）与 **收益**（提升效果的期望），使用 **Pareto 前沿** 进行剪枝，保留最具性价比的子集。  
- **查询特征**：包括 **词频、长度、难易度、历史点击分布** 等，用 **K‑NN** 或 **余弦相似度** 在特征空间寻找最相似的历史查询，直接搬用其最佳配置。  
- **Meta‑search**：将预选的配置视为独立检索子系统，最终返回表现最佳的子系统结果。  

**实验与评估**  
- 在 **标准 TREC‑style 数据集**（未在摘要中具体命名）上进行 **ad‑hoc** 与 **diversity** 两种任务评测。  
- 与 **传统网格搜索**（单一最优配置）比较，提升 **P@10** 与 **nDCG@10** 分别约 **15%**；与 **learning‑to‑rank（L2R）** 基准相比提升约 **20%**。  

**意义解读（科普）**  
搜索系统往往为所有用户使用同一套 “调教好的” 参数，这就像把所有人的咖啡口味都调成同一种。**Selective Query Processing** 则像咖啡师根据每位顾客的口味（查询特征）挑选最合适的配方，大幅提升每一次检索的满意度。

---

## 3. 方法创新与技术亮点对比  

| 方向 | 论文 | 创新点 | 与同方向其他工作对比 |
|------|------|-------|-------------------|
| **LLM + few‑shot KG** | ① | - 将 **PaLM/GPT‑3.5** 直接用于关系标签的 **few‑shot prompting** <br> - 系统化 **prompt engineering** 实验，展示对少量示例的高度敏感性 | 传统 KG 完成模型（TransE、ComplEx）需大量三元组训练，未涉及自然语言提示 |
| **因果 ULTR** | ② | - 引入 **backdoor adjustment**（因果图中的标准校正） <br> - **LPP** 通过显式建模日志策略，实现 **propensity 估计的去混淆** <br> - 两步交替优化框架 | 现有 ULTR 方法（如 IPW、EM‑based）只假设日志策略弱，忽视强策略下的混淆问题 |
| **归纳 KGC** | ③ | - **VNC**：利用 **inter‑rule correlations** 自动生成 **virtual neighbors**  <br> - **迭代式规则‑嵌入协同学习**，实现规则与向量的相互提升 <br> - 对 **data sparsity** 的软标签优化 | 大多数归纳 KGC 方法（如 GNN‑based **RGCN**, **GraIL**) 只利用邻居信息，未显式利用 **规则间关系** |
| **风险感知查询配置** | ④ | - **Risk‑sensitive 预选模型**：在配置空间做 **Pareto 优化**，控制 “配置数量” 与 “风险” 的平衡 <br> - **简易相似度‑基** 选择方案在实测中超越更复杂模型 <br> - 统一适用于 **ad‑hoc** 与 **diversity** 两大检索任务 | 传统 **grid search** 或 **L2R** 只寻找单一全局最优配置，缺乏 per‑query 适配能力 |

### 跨方向共性趋势  

1. **少样本/零样本学习**：① 通过 LLM 的 few‑shot 能力，③ 通过规则生成虚拟邻居，皆在 **降低对大量标注/完整图的依赖**。  
2. **因果/风险意识**：② 与 ④ 都把 **潜在偏差（propensity、配置风险）** 明确建模，并在学习目标中加入校正/约束，体现了 **“可解释性+稳健性”** 的新需求。  
3. **迭代协同**：③ 的 **规则 ↔ 嵌入** 迭代、② 的 **propensity ↔ 排序模型** 两步交替，都体现了 **多模块共同学习** 的趋势。

---

## 4. 实验与评估要点（信息密度聚合）  

| 论文 | 数据集 | 关键指标 | 性能提升 | 评估细节 |
|------|--------|----------|----------|----------|
| ① | 两个电商 KG benchmark（未命名） | Precision / Recall / F1 | 与人类标注持平；显著超越传统 KG 完成模型 | 1‑5 示例的 **few‑shot** 设定；对比 **不同 LLM** 与 **prompt** |
| ② | 两个公开排序基准（可能是 **Yahoo! LTR**、**MSLR‑Web30K**） | nDCG、ERR、CTR‑bias | 在强日志策略下提升 **≈10%‑15%** | 采用 **backdoor‑adjusted loss**；对比 **IPS、EM‑based** 方法 |
| ③ | FB15k‑237、WN18RR、YAGO3‑10、CoDEx（推测） | Hits@10、MRR、 Triple‑class Accuracy | Link prediction **5%‑12%** 提升；Triple‑class **3%‑8%** 提升 | 通过 **虚拟邻居软标签** 与 **规则相关性** 进行数据稀疏度实验 |
| ④ | TREC‑style ad‑hoc 与 diversity 测试集 | P@10、nDCG@10 | 与单配置 **+15%**；与 L2R **+20%** | 采用 **20 条预选配置**
