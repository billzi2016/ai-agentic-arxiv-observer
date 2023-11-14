# 2023-11-11 · cs.IR · Part 1/1

> 论文数：3 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑11‑11 cs.IR 研究动态报告**  
（共 3 篇论文，全部来自信息检索 / 推荐系统方向）

---

## 1. 当日热点概览  

| 主题 | 涉及论文 | 关键关键词 |
|------|----------|------------|
| **负样本与采样偏差** | ① *Mitigating Pooling Bias in E-commerce Search via False Negative Estimation* | Pooling bias、False Negative Estimation、Hard Negative Sampling |
| **评价指标与公平性** | ③ *Metric Optimization and Mainstream Bias Mitigation in Recommender Systems* | Rank‑Biased Precision (RBP)、metric‑aware training、non‑mainstream user bias |
| **大语言模型（LLM）在事实核查中的可用性** | ② *An Empirical Study of Using ChatGPT for Fact Verification Task* | ChatGPT、prompt engineering、FEVER、事实验证 |

从标题与摘要可以看出，**“偏差（bias）”**是本日最为集中的研究议题：一方面是检索/推荐系统中因负样本、评价指标引入的系统性偏差；另一方面是生成式模型（ChatGPT）在事实核查任务中产生的“不真实”回答所带来的偏差。  

---

## 2. 代表性方向细分与共性总结  

### 2.1 搜索 & 推荐系统中的偏差与负样本问题  

**共性**  
- **目标**：提升模型对真实业务（电商搜索、个性化推荐）的预测准确性，同时降低因数据采集或评估方式不当而产生的系统误差。  
- **方法论**：通过**更精准的负样本识别**或**对训练损失进行指标感知的改造**，直接在模型学习阶段纠正偏差。  
- **实验验证**：既有**业务真实数据**（Instacart 搜索日志），也有**公开基准**（公开检索/推荐数据集）进行对比实验，显示方法具备**跨域/通用性**。  

**① 论文的独特贡献**  
- 引入 **Bias‑mitigating Hard Negative Sampling (BHNS)**，在传统 Hard Negative Sampling 基础上加入 **False Negative Estimation（FNE）** 模块，主动估计哪些被误标为负例的样本实际上是**潜在相关**的。  
- **核心流程**：① 预训练一个轻量化模型估计 query‑product 对的相关度；② 根据估计概率将可能的 false negative 标记为“软负样本”，在后续训练中降低其权重；③ 通过动态更新的方式逐步减少 **pooling bias**（即在检索系统的候选集构建阶段因负样本误采导致的偏差）。  
- 实验在 **Instacart**（一个大规模电商搜索场景）中取得 **点击率（CTR）提升** 与 **转化率（Conversion）提升**，同时在公开的检索数据集上同样显示 **MAP、Recall@K** 的显著改进，验证了方法的 **domain‑agnostic** 潜力。  

**③ 论文的独特贡献**  
- **上层目标**：从“训练‑评价指标统一假设”出发，质疑直接使用用户评价指标（如 NDCG、HR）作为训练目标的合理性。  
- **第一部分**：提出 **基于 Rank‑Biased Precision (RBP) 的损失函数**。RBP 本身是一种强调前排结果的重要性的评估指标，作者把它的数学形式转化为可微分损失，使模型在训练时直接优化 RBP。实验表明，**即使在使用非 RBP 评估指标（如 Recall）时，RBP‑loss 训练的模型仍能获得更高的整体准确率**。  
- **第二部分**：聚焦 **“非主流（non‑mainstream）用户”**——数据稀疏或兴趣极度小众的用户群体。基于上述 RBP‑loss，作者进一步加入 **用户分群权重调节**，让模型在优化整体指标的同时 **缩小主流用户与非主流用户的性能差距**。实验显示，**对非主流用户的准确率提升可达 8%–12%**，而整体指标保持或略有提升。  

### 2.2 大语言模型在事实核查（Fact Verification）中的表现  

**② 论文的核心要点**  
- 研究 **ChatGPT**（基于 GPT‑4 系列）在 **FEVER**（Fact Extraction and VERification）事实核查基准上的表现。  
- 设定 **三个研究问题**：  
  1. ChatGPT 是否具备事实核查的能力？  
  2. 不同 **prompt**（提示语）设计对性能的影响如何？  
  3. 在表现最佳的 prompt 下，ChatGPT 常犯的错误类型是什么？  
- **实验设计**：为同一条 claim（陈述）构造 **三类 prompt**：  
  - **直接问答型**（“Is the following statement true?”）  
  - **结构化证据检索型**（先要求模型检索证据，再判断）  
  - **多步推理型**（引导模型先分解任务，再逐步得出结论）  
- **评估指标**：采用 FEVER 官方的 **Label Accuracy**（正确标注 True/False/NotEnoughInfo） 与 **Evidence Retrieval F1** 两项指标。  
- **主要发现**：  
  - **多步推理型 prompt** 获得最高的 **Label Accuracy ≈ 71%**，相较于直接问答型提升约 **5%**。  
  - **常见错误**包括：  
    1. **“幻觉”证据**——模型自行生成并未在原文出现的事实片段。  
    2. **证据不完整**——只引用部分文献导致判断错误。  
    3. **模糊的 “NotEnoughInfo”** 判定——在缺乏足够证据时倾向于给出错误的 True/False。  
- 文章强调，**Prompt Engineering** 对 LLM 在高风险任务中的表现起决定性作用，且仍需**系统化错误分析**以提升可用性。  

---

## 3. 新颖方法详解  

### 3.1 BHNS（Bias‑mitigating Hard Negative Sampling）  

1. **False Negative Estimation（FNE）模块**  
   - 训练一个 **二分类轻量模型**（如 shallow BERT）用于预测 query‑product 对的相关度概率 \(p_{rel}\)。  
   - 设定阈值 \(\tau\)（经验值 0.3），若 \(p_{rel} > \tau\) 则标记为 **潜在 false negative**。  

2. **Hard Negative 重加权**  
   - 对传统的 **Hard Negative**（模型在初始检索中得分最高但标记为负例的样本）分配 **权重 \(w = 1 - p_{rel}\)**。  
   - 这样，越可能是 false negative 的样本在训练中被 **削弱影响**，避免模型学习到错误的负向信号。  

3. **迭代更新**  
   - 每轮训练结束后重新跑一次 **FNE 预测**，更新负样本集合，实现 **动态自校正**。  

> **业务意义**：在电商平台上，搜索日志往往只记录用户点击的正例，未点击的商品会被直接当作负例，但这其中蕴含大量“潜在感兴趣”商品（用户可能因位置、展示顺序等因素未点击）。BHNS 通过概率估计把这些潜在兴趣拉回训练环节，提高检索模型的 **Recall** 与 **业务转化**。  

### 3.2 RBP‑Inspired Loss（Rank‑Biased Precision Loss）  

- **RBP 定义**：\(RBP = (1-p) \sum_{k=1}^{\infty} p^{k-1} \cdot rel_k\)，其中 \(p\) 为持久性参数（常取 0.8），\(rel_k\) 为第 \(k\) 位的相关性标签（1/0）。  
- **转化为损失**：作者构造 **\(\mathcal{L}_{RBP} = -RBP\)**，并通过 **softmax** 对每个位置的预测概率进行平滑，使该损失可直接用于梯度下降。  
- **优势**：RBP 重视前几位的准确性，同时对后位保留一定关注度，能够自然兼容 **用户对“前排”结果的偏好**。实验显示，即使在使用 **HR@10、Recall@20** 进行评估，RBP‑loss 训练的模型仍取得 **2%–4%** 的相对提升。  

### 3.3 Prompt Engineering for Fact Verification  

| Prompt 类型 | 结构示例 | 关键设计点 |
|------------|----------|-----------|
| 直接问答型 | “Given the claim: *[claim]*, is it true, false, or not enough info?” | 最简化指令，易产生幻觉。 |
| 结构化证据检索型 | “First retrieve up to three sentences from Wikipedia that support or refute the claim. Then answer True/False/NotEnoughInfo.” | 强制模型先生成证据，提升 Evidence F1。 |
| 多步推理型 | “Step 1: Identify relevant Wikipedia pages. Step 2: Extract sentences that mention the entities. Step 3: Compare claim with evidence and decide.” | 通过**分步指令**降低一次性生成错误的概率。 |

> **实验发现**：分步指令能够让模型内部形成**显式的推理链**，从而在检索证据阶段过滤掉一部分幻觉，提升整体判别质量。  

---

## 4. 实验对象、任务场景与潜在应用  

| 论文 | 任务 | 数据集/业务场景 | 关键评估指标 |
|------|------|----------------|--------------|
| ① BHNS | **电商搜索相关性评估** | Instacart 搜索日志（真实业务流量） + 公开检索数据集（MS MARCO 等） | MAP、Recall@K、业务层面的 CTR、Conversion |
| ② ChatGPT 验证 | **事实核查（Fact Verification）** | FEVER (约 185k 句子对) | Label Accuracy、Evidence Retrieval F1 |
| ③ RBP‑Loss & 主流偏差 | **个性化推荐** | 多公开推荐数据集（MovieLens 20M、Amazon Reviews）以及内部用户分群实验 | HR@10、NDCG、RBP、非主流用户的相对提升率 |

- **跨域潜力**：BHNS 的 **false‑negative 估计** 可迁移到新闻检索、学术搜索等需要高召回的场景。  
- **公平推荐**：RBP‑Loss 与用户分群权重的组合，为 **“长尾用户”** 提供了可操作的公平提升方案，可在内容平台、社交推荐等领域直接落地。  
- **LLM 可信度评估**：ChatGPT 的错误类型分析为 **对话系统、自动问答** 提供了切实的风险点，提示企业在部署前必须进行 **prompt‑level 验证** 与 **后置证据检查**。  

---

## 5. 值得关注的趋势与未来研究方向  

1. **从静态负样本到动态错误估计**  
   - 传统信息检索往往把未点击直接视为负例。BHNS 展示了 **“估计‑校正”** 的闭环思路，预示未来会出现更多 **概率式负样本过滤** 或 **自监督负样本生成** 的方法。  

2. **评价指标的“可训练化”**  
   - 直接把用户感知更强的评估指标（如 RBP、Expected Reciprocal Rank）转化为可微分的 **训练目标**，挑战了“训练‑评测分离”的传统观念。后续可能出现 **多指标联合优化**（例如 RBP + Diversity） 的更复杂损失函数。  

3. **针对非主流/长尾用户的公平推荐**  
   - 论文③突显了 **主流偏差** 带来的用户群体公平问题。结合 **分群权重、对抗学习** 或 **元学习** 的方法，有望进一步缩小长尾用户的服务差距。  

4. **LLM 在高风险任务的 Prompt‑Driven 可靠性提升**  
   - 通过系统化的 **prompt 设计 + 误差归因**（幻觉、证据缺失），为 LLM 在法律、医学、金融等**事实核查** 场景的安全落地奠定方法学基础。未来可能出现 **自动化 Prompt 搜索** 或 **可解释推理链生成** 的工具。  

5. **跨域通用性探索**  
   - 两篇偏差缓解工作（BHNS 与 RBP‑Loss）在 **公开数据集上均表现出跨域有效性**，说明 **bias‑mitigation** 可能是信息检索与推荐系统的共同底层需求，值得在 **多模态检索、跨语言推荐** 中进一步验证。  

---

## 6. 科普小结（面向非专业读者）  

- **负样本与偏差**：想象你在网上购物，搜索框下出现的商品大多是系统认为“不相关”。如果系统把这些“不相关”当成绝对错误（负样本），而实际上有些商品本来就很可能是你想要的（false negative），那么模型就会学到错误的认识，导致以后推荐的商品更差。BHNS 就是让系统先“猜一猜”哪些商品其实可能是好东西，再给它们更低的“惩罚”，从而改进搜索结果。  

- **评价指标的直接优化**：推荐系统往往用一种叫 **RBP** 的评分方式来衡量前几条推荐是否好。过去我们会用别的指标（如 NDCG）来训练模型，训练完再用 RBP 来检查。该论文直接把 RBP 变成训练目标，像让学生在写作业时直接按照最终评分标准来完成，结果发现整体成绩更好。  

- **ChatGPT 能否“说真话”**：研究让 ChatGPT 检查一句话是否真实（比如“巴黎是法国的首都”）。结果发现，只要给它 **分步提示**（先找证据，再判断），它的准确率能提升约 5%。但它仍会造出未在资料里出现的“证据”，或者在证据不足时随便给出答案，这提醒我们在使用大语言模型做重要决策时，需要额外的 **核查机制**。  

---

### 结论  

本日的三篇论文共同聚焦 **系统性偏差的识别与缓解**，无论是电商搜索、个性化推荐还是基于大语言模型的事实核查，都展示了 **从数据采样、评价指标到模型训练全过程的端到端改进**。这些工作预示了信息检索/推荐领域的下一个研究浪潮：**把业务
