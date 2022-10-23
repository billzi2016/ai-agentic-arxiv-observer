# 2022-10-19 · cs.IR · Part 1/1

> 论文数：12 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑10‑19 cs.IR 每日研究动态报告**  
（共 12 篇论文，全部依据摘要原文撰写，未加入任何推测信息）

---

## 一、当日热点方向概览  

| 序号 | 研究主题 | 关键词汇（英文原词） |
|------|----------|----------------------|
| 1 | **推荐系统中的因果结构学习** | causal structural model、augmented Lagrangian |
| 2 | **评测结果纠正与数据质量** | NTCIR、qrels、noise bug |
| 3 | **多目标/多任务推荐** | multi‑objective, multi‑task learning, aggregation diversity |
| 4 | **噪声消除与自适应加权** | bi‑level optimization、recommendation denoising |
| 5 | **搜索结果偏见度量** | bias evaluation, stance bias, ideological bias |
| 6 | **层次化多兴趣建模** | hierarchical multi‑interest, coarse‑grained ranking |
| 7 | **捆绑推荐的反事实学习** | counterfactual learning、data augmentation |
| 8 | **显式/隐式相关反馈的神经重排** | few‑shot, parameter‑efficient, kNN re‑ranking |
| 9 | **全页无偏学习排序** | whole‑page ULTR、causal discovery |
|10 | **关键词广告投放的联合选择‑匹配** | stochastic keyword targeting, BB‑KSM |
|11 | **捆绑匹配与生成的多任务学习** | BundleMage、partially shared parameters |
|12 | **聚合层面的多样化矩阵分解** | DivMF、aggregately diversified recommendation |

> **总体趋势**：  
> 1. **因果推断**从传统的领域知识转向 **从反馈数据中直接学习因果结构**（论文 [1]）。  
> 2. **多目标/多任务**与 **公平/偏见消除** 并行发展，显示出推荐系统从“更准”向“更公平、更可控”演进。  
> 3. **噪声与稀疏性**仍是核心瓶颈，出现 **双层优化**、**反事实数据增强**、**权重生成器** 等新颖方案。  
> 4. **全页面视角**的点击偏差建模（论文 [9]）标志着 **ULTR** 从仅考虑位置偏差扩展到 **多特征偏差**。  
> 5. **跨模态/跨任务**的 **多任务学习** 与 **参数共享**（如 [11]）正在成为提升推荐质量和生成能力的主流手段。  

下面按主题对每篇论文进行详细解读。

---

## 二、主题划分与代表性工作  

### 1️⃣ 因果结构学习在推荐系统中的新尝试  

**[1] Causal Structure Learning with Recommendation System**  
- **核心贡献**：首次把推荐系统本身视为 **未知的干预机制**，在此基础上构建 **因果结构模型（causal structural model）**，并提出 **augmented Lagrangian 求解器** 以高效优化。  
- **方法要点**：  
  1. 明确 **RS 干预**（exposure + interaction）对因果图的双向影响。  
  2. 在不知道干预具体形式的情况下，通过 **学习目标** 推导出可辨识的结构方程。  
  3. 使用 **augmented Lagrangian** 将约束（因果结构合法性）软化为罚项，实现梯度优化。  
- **实验**：在模拟数据和真实业务日志上均取得 **显著优于传统因果推断方法** 的表现，敏感性和消融实验验证了干预未知假设的必要性。  

> **非专业解释**：传统推荐系统只能“看到”用户点了什么，却不清楚系统本身是怎样把内容“展示”给用户的。该工作把系统的展示行为当成一种“实验”，在不事先假设展示规则的情况下，用数学模型逆推出真正影响用户决策的因果链条。

---

### 2️⃣ 多目标/多任务推荐与系统层面的多样化  

| 论文 | 研究焦点 | 关键创新 | 实验亮点 |
|------|----------|----------|----------|
| **[3] Multi‑Objective Recommender Systems: Survey and Challenges** | 系统化综述多目标推荐的 **5 大竞争目标**（质量、利益相关者、时长、UI、系统层） | 将不同目标划分为 **individual‑vs‑aggregate**、**short‑vs‑long** 等层次，系统性指出 **开放挑战**（如目标冲突度量、联合优化框架） | 综述，不涉及实验。 |
| **[12] Diversely Regularized Matrix Factorization** | **聚合层面多样化**（aggregately diversified recommendation） | 在 **MF** 的评分矩阵上加入 **覆盖率 (coverage) + 熵 (entropy) 正则**，提出 **unmasking 机制** 与 **mini‑batch 训练**，实现 **准确性 + 多样性** 双提升 | 在真实数据集上取得 **SOTA**（覆盖率提升显著，nDCG 与基线持平或更好）。 |
| **[6] Hierarchical Multi‑Interest Co‑Network (HCN)** | **粗排阶段的兴趣捕获**，解决“兴趣向量冗余”和“长短期行为混合”两大痛点 | 1. **层次多兴趣提取层**：迭代更新兴趣中心，使向量间差异化；2. **Co‑Interest Network**：显式建模 **长‑短期兴趣融合**；3. 在大规模工业数据上部署，GMV 提升 **2.5 %** | 大规模电商实验验证，超越所有公开基线。 |

> **趋势解读**：推荐系统正在从单一 **点击率/准确率** 优化转向 **多目标协同**（如业务收益、用户长期满意度、平台公平性）。在方法层面，**正则化**与 **层次建模** 成为实现多目标平衡的两大技术路径。

---

### 3️⃣ 噪声消除、数据稀疏与反事实学习  

| 论文 | 噪声/稀疏处理手段 | 亮点 |
|------|-------------------|------|
| **[4] Efficient Bi‑Level Optimization for Recommendation Denoising** | 将 **权重学习** 纳入 **双层优化**：外层根据内层梯度调整权重，内层训练推荐模型；使用 **weight generator** 与 **one‑step gradient‑matching loss** 大幅降低计算量。 | 在 3 大基准数据集上 **超越** 所有 **state‑of‑the‑art** 去噪模型；代码已开源。 |
| **[7] Data‑Augmented Counterfactual Learning for Bundle Recommendation** | **Counterfactual data augmentation**：基于 **heuristic sampler** 生成“如果交互历史/捆绑关联改变会怎样”的图视图；引入 **counterfactual loss** 抑制噪声残留。 | 理论证明增强合理性；在两真实数据集上显著提升 bundle 推荐效果（相对提升未给出但文中称“显著”）。 |
| **[11] BundleMage (Multi‑task Learning with Partially Shared Parameters)** | **多任务框架** 同时解决 **bundle matching** 与 **bundle generation**；使用 **adaptive gate** 融合用户‑item 与用户‑bundle 偏好；参数部分共享提升学习效率。 | **匹配 nDCG** 提升 **6.6 %**，**生成 nDCG** 提升 **6.3×**；并给出定性案例。 |

> **非专业说明**：在推荐系统里，**点击**、**浏览** 这些隐式信号本身带有大量噪声（误点、偶然浏览）。论文 [4] 通过“上层-下层”两层的数学游戏，让系统在每一步都“记住”之前给出的权重，从而更精准地削弱噪声；论文 [7] 则在“如果用户历史不一样会怎样”这个假想世界里生成额外训练数据，帮助模型在真实稀疏情形下仍能学到有用的模式。

---

### 4️⃣ 偏见评估、无偏学习与相关反馈的深度融合  

| 论文 | 关注偏差/反馈类型 | 方法 |
|------|-------------------|------|
| **[5] Evaluation Metrics for Measuring Bias in Search Engine Results** | **立场 (stance) 与意识形态 (ideological) 偏见**，基于 **rank & relevance** 的新度量 | 构建 **bias evaluation framework**，在 57 个争议话题（堕胎、医疗大麻、同性婚姻等）上比较两大搜索引擎；发现 **意识形态偏向** 明显而 **立场偏向** 不显著。 |
| **[9] Whole Page Unbiased Learning to Rank (BAL)** | **全页 (SERP) 多特征偏差**（如多媒体吸引力） | 引入 **causal discovery** 自动学习用户行为模型，提出 **Bias‑Agnostic Learning (BAL)**，无需手工设计偏差函数即可校正多源偏差；在真实工业数据上验证有效。 |
| **[8] Incorporating Relevance Feedback for Information‑Seeking Retrieval using Few‑Shot Document Re‑Ranking** | **用户相关反馈**（点击、显式标注）在 **神经重排** 中的直接利用 | 两条路径：① **kNN** 基于用户已标记相关文档的向量相似度重排；② **Cross‑Encoder** 先 **meta‑learn** 预训练，再在每个查询上 **few‑shot fine‑tune**；在四个改造成反馈场景的数据集上 **nDCG@20** 提升 **5.2**。 |

> **解读**：搜索和检索系统的核心是 **用户行为**，但行为本身被展示方式、位置、媒体形式等多重因素扭曲。论文 [9] 把这些 **系统层偏差** 当作 **因果图** 来发现并校正，突破了传统仅纠正位置偏差的局限。与此同时，论文 [8] 展示了 **few‑shot、参数高效** 的方式把用户即时反馈“喂给”神经重排模型，显著提升搜索质量。

---

### 5️⃣ 关键词广告投放的联合决策  

**[10] Keyword Targeting Optimization in Sponsored Search Advertising: Combining Selection and Matching**  
- **问题**：在 **SSA** 中，需要同时决定 **关键词选取** 与 **匹配类型**（broad/phrase/exact），两者相互影响且存在 **数据缺失**（未观测的展示/CTR）。  
- **技术路线**：  
  1. **数据分布估计模型 + MCMC** 推断缺失的 **impression / CTR**。  
  2. 构建 **随机关键词投放模型 (BB‑KSM)**，在 **预算约束** 下最大化期望利润。  
  3. 采用 **分支限界（branch‑and‑bound）** 与 **随机仿真** 求解模型。  
- **实验**：基于真实广告日志的离线实验显示，BB‑KSM 在 **利润** 上 **优于 7 种基线**，且预算提升时收益增长更显著。  

> **通俗解释**：想象广告主要挑选关键词并决定它们的精确度（匹配方式），但过去的表现数据不完整。该工作先用 **贝叶斯推断** 填补缺口，再在 **预算限制** 下把“选词+匹配”整体最优化，效果明显好于先选词后匹配的传统流程。

---

### 6️⃣ 评测结果纠错与数据质量  

**[2] Corrected Evaluation Results of the NTCIR WWW‑2, WWW‑3, and WWW‑4 English Subtasks**  
- **问题**：NTCIR‑14/15/16 三届 **WWW** 任务的官方相关性标注文件（qrels）因 **后端代码错误** 导致 **PRI / RND** 两套池文件的标签错位，导致公开的评测分数不可信。  
- **贡献**：重新生成 **正确的 qrels**，并公布了 **纠正后的评测结果**；同时阐述了错误产生的技术细节（假设 “topic + rank” 唯一确定文档 ID）以及在 **WWW‑4** 任务中被发现的过程。  
- **意义**：为后续使用 NTCIR WWW 数据集的学术工作提供了可靠的基准，避免了因评测噪声导致的误导性比较。  

> **简明说明**：这是一篇“纠错公告”，提醒社区过去的评测结果有误，并提供了正式的、可以信赖的重新计算结果。

---

### 7️⃣ 其他值得注意的技术细节  

| 编号 | 方法/技术细节 | 关键实验/部署信息 |
|------|---------------|-------------------|
| **[4]** | 使用 **weight generator** 省去显式存储权重； **one‑step gradient‑matching loss** 大幅降低双层优化的时间复杂度。 | 三个公开基准数据集均实现 **领先**（具体提升未列明）。 |
| **[6]** | **Hierarchical** 多兴趣提取层采用 **迭代更新**，显著降低兴趣向量间的相似度冗余； **Co‑Interest Network** 用图结构融合长短期行为。 | 在大型电商实线上部署后 **GMV 提升 2.5 %**，验证工业可行性。 |
| **[7]** | **Heuristic sampler** 与 **counterfactual loss** 双管齐下，控制噪声并约束模型在增强图上的学习。 | 两真实数据集实验均显示 **显著提升**（具体数值未披露）。 |
| **[9]** | **Causal discovery** 自动识别点击的因果生成机制，无需手工设定位置/吸引力等偏差函数。 | 在真实业务日志上验证了 **去偏后排序指标** 的提升。 |
| **[12]** | **Unmasking** 机制在正则化时对未被采样的负例进行“解遮”，提升 MF 的学习效率； **mi‑i‑batch** 兼顾准确性与训练速度。 | 在多个公开数据集上实现 **SOTA** 的聚合多样化效果。 |

---

## 三、综合趋势与前瞻  

1. **因果视角的崛起**  
   - 从 **[1]** 的因果结构学习到 **[9]** 的全页因果发现，研究开始把推荐/搜索系统视作 **带干预的因果实验**，而非纯粹的统计预测模型。这一趋势有望提升模型对 **干预效果**（如新算法上线、页面布局变化）的解释能力与鲁棒性。

2. **多目标/多任务统一建模**  
   - **[3]** 的综述
