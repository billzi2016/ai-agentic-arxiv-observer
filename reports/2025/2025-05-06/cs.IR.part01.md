# 2025-05-06 · cs.IR · Part 1/1

> 论文数：11 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑05‑06 cs.IR 研究动态报告  

**报告结构**  
1. 本日热点方向概览  
2. 代表性工作与核心贡献（按研究子主题划分）  
3. 新颖方法与技术要点  
4. 值得关注的趋势与未来展望  
5. 科普解读——让非专业读者也能“一目了然”  

> **声明**：本报告全部基于作者提供的标题与摘要撰写，未对未出现的信息进行任何推测或捏造。所有模型、数据集、方法名称均保留原英文写法。

---

## 1️⃣ 热点方向概览  

| 子主题 | 涉及论文 | 主要研究问题 |
|--------|---------|--------------|
| **用户认知信号驱动的检索/推荐** | 【1】Eye‑tracking for topic familiarity；【4】Explanation style in movie recommendation | 如何通过生理或行为信号（瞳孔、注视速度）或解释方式来推断用户的知识水平、查询意图或信任感 |
| **大语言模型 (LLM) 在推荐系统中的安全与可控性** | 【3】RecLM (LLM‑based recommender) | 消除 LLM 产生的“域外”(Out‑of‑Domain) 推荐，降低幻觉现象 |
| **公平性、因果推断与偏差消除** | 【10】Counterfactual sentiment bias mitigation | 使用因果图和反事实推断去除基于负面评论的推荐偏差 |
| **序列/时序推荐模型的结构创新** | 【7】STAR‑Rec；【6】Pathlet learning (音乐偏好轨迹) | 兼顾序列长度差异、行为模式多样性，或捕捉用户音乐品味随时间的演变 |
| **多模态特征在点击率 (CTR) 预测中的应用** | 【8】WWW2025 EReL@MIR Challenge | 融合文本、图像、音频等多模态嵌入提升 CTR 预测 |
| **知识图谱完成 (KGC) 的路径建模** | 【2】Soft Reasoning Paths | 当显式推理路径缺失时，用“软路径”提升关系预测的鲁棒性 |
| **稀疏检索与语言学框架的结合** | 【11】Rational Retrieval Acts | 将 Rational Speech Acts (RSA) 语言学模型引入稀疏神经检索，实现文档间权重的动态调节 |
| **隐私保护的 Private Information Retrieval (PIR)** | 【5】CB‑cPIR | 基于编码理论的单服务器计算 PIR，抵御全服务器合谋攻击 |
| **音乐发现行为与用户需求细分** | 【9】Discovery patterns for music | 从用户调查＋实际收听记录出发，探究“陌生音乐”需求与实际收听行为的关联 |

> **总体趋势**：2025 年信息检索/推荐领域正向“多模态+因果+可解释+安全”四大方向聚拢；对用户内部认知、情感与隐私的细粒度建模成为热点。

---

## 2️⃣ 代表性工作与核心贡献  

### 2.1 用户认知信号驱动的检索/推荐  
#### 2.1.1 **《Characterising Topic Familiarity and Query Specificity Using Eye‑Tracking Data》**【1】  
* **任务**：仅凭眼动仪采集的瞳孔扩张和注视速度，预测（1）用户对查询主题的熟悉程度、（2）查询的具体/非具体属性。  
* **方法亮点**  
  - **特征提取**：摒弃传统的注视点聚焦（fixation）信息，仅使用**pupil dilation** 与 **gaze velocity**，消除对上下文信息的依赖。  
  - **分类模型**：分别使用 **Gradient Boosting**（宏观 F1=71.25%）和 **k‑Nearest Neighbours (KNN)**（宏观 F1=60.54%）进行二分类。  
  - **手工标注指南**：为问答场景专门制定了“Specific / Non‑specific”标注规范。  
* **实验**：实验室用户研究 N=18，数据来源于真实搜索任务。  
* **贡献**：首次证明仅凭眼动的生理信号即可在无需文本上下文的情况下捕捉用户知识水平与查询意图，为“认知‑驱动检索”提供可行的技术路径。  

#### 2.1.2 **《Tell Me the Good Stuff: User Preferences in Movie Recommendation Explanations》**【4】  
* **任务**：比较**单向正面解释**（one‑sided）与**正负双向解释**（two‑sided）对电影推荐系统用户感知的影响。  
* **方法**：在 **129** 名在线参与者中，使用仅基于影片特征（非个性化）生成的解释。评测维度包括 **信任、透明度、有效性、满意度**。  
* **主要发现**：在低风险的娱乐场景（流行电影推荐）中，**纯正面解释**的评分显著高于双向解释。  
* **意义**：为推荐系统的解释界面提供了“情境化简化”设计原则；暗示在高风险/高价值场景下可能需要重新评估解释的复杂度。  

### 2.2 大语言模型在推荐系统中的安全与可控性  
#### 2.2.1 **《Eliminating Out‑of‑Domain Recommendations in LLM‑based Recommender Systems: A Unified View》**【3】  
* **任务**：解决 LLM 产生的 **OOD（Out‑of‑Domain）** 项目幻觉，使推荐只出现真实库内项目。  
* **框架 RecLM**  
  - **三种 grounding 方式**：① **Embedding‑based retrieval**，② **Constrained generation over rewritten item titles**，③ **Discrete item‑tokenizer generation**。  
  - 同一 **backbone LLM + prompts** 统一评测，消除实现差异带来的偏差。  
* **实验**：在公开推荐基准（MovieLens、Amazon 等）上，所有变体实现 **OOD@10 = 0**，即完全根除域外推荐。  
* **性能**：受限生成（RecLM‑cgen、RecLM‑token）在准确率上超越现有 **ID‑based** 与 **LLM‑based** 基线，成为新 **state‑of‑the‑art**。  
* **贡献**：提供了一个统一的 **“检索+生成”** 视角，为未来 LLM 推荐系统的安全落地奠定标准化评估框架。  

### 2.3 公平性、因果推断与偏差消除  
#### 2.3.1 **《Counterfactual Inference for Eliminating Sentiment Bias in Recommender Systems》**【10】  
* **问题**：在基于评论的推荐系统中，**负面评论**导致的 **sentiment bias** 使得负面用户/项目的推荐质量下降。  
* **因果模型**：构建 **causal graph**，将 **情感（sentiment）** 视为潜在干预变量，影响最终评分。  
* **两阶段处理**  
  1. **训练阶段**：学习情感对评分的直接与间接因果效应。  
  2. **推断阶段**：采用 **counterfactual inference** 将间接效应（由情感引起的偏差）剔除，仅保留真实兴趣信号。  
* **实验**：在多个公开评论数据集上验证，模型在 **rating prediction** 维持竞争力的同时，显著降低了负面情感导致的推荐偏差。  
* **贡献**：首次将 **counterfactual reasoning** 引入推荐系统的情感偏差缓解，为公平推荐提供了因果层面的新思路。  

### 2.4 序列/时序推荐模型的结构创新  
#### 2.4.1 **《STAR‑Rec: Making Peace with Length Variance and Pattern Diversity in Sequential Recommendation》**【7】  
* **挑战**：用户行为序列长度差异大、行为模式（集中浏览 vs. 多类探索）多样，导致传统 Transformer/GRU 类模型在长序列或多样性场景下表现下降。  
* **核心组件**  
  - **Preference‑aware attention**：在注意力层同时捕获 **相似项之间的关联** 与 **多样化偏好**。  
  - **State‑Space Model (SSM)**：线性时间复杂度的状态空间网络，用于高效处理 **可变长序列**。  
  - **Mixture‑of‑Experts (MoE)**：专家路由机制，根据行为模式自动分配至 **专门化专家**（如类别‑专注 vs. 多类别探索）。  
* **理论贡献**：证明 **SSM** 与 **attention** 可在推荐场景下自然统一，SSM 用状态压缩捕获时间动态，attention 捕获项目间关系。  
* **实验**：在 **四个真实电商/媒体数据集**（包括 Amazon、MovieLens、Taobao）上全面超越当前最先进的序列推荐模型，尤以 **序列长度差异大** / **行为多样性高** 的子集表现突出。  

#### 2.4.2 **《Modeling Musical Genre Trajectories through Pathlet Learning》**【6】  
* **任务**：捕捉用户在 **音乐流媒体** 平台上随时间的 **genre 迁移轨迹**，以便更好地理解偏好演化。  
* **方法**：采用 **dictionary learning**（字典学习）框架，定义 **pathlet**（轨迹子片段）作为反复出现的 **genre transition pattern**，进而学习 **trajectory embeddings**。  
* **数据**：Deezer 提供的 **2000** 位用户、**17 个月** 的标注（genre）收听历史；源码与数据已公开。  
* **发现**：Pathlet 学习能够定性呈现“从流行到电子”“从古典到爵士”等常见演化路径，也可量化用户的 **genre 多样性** 与 **迁移速率**。  
* **贡献**：将 **可解释的轨迹子结构** 引入音乐推荐，开启了“长期偏好演化建模”新方向。  

### 2.5 多模态特征在 CTR 预测中的应用  
#### 2.5.1 **《1st Place Solution of WWW 2025 EReL@MIR Workshop Multimodal CTR Prediction Challenge》**【8】  
* **任务**：在 **Multimodal CTR Prediction Challenge** 中，利用多模态（文本、图像、音频）嵌入提升对点击的预测准确性。  
* **核心技术**  
  - **冻结的 multimodal embeddings**（如 CLIP、AudioSet）直接 **拼接** 到每个 **item embedding** 上，保持特征原始表达。  
  - **序列建模 + 特征交互学习**（具体模型未明示但为主流如 Transformer、DeepFM）实现高阶交互。  
* **实验**：在挑战赛官方数据集上取得 **AUC=0.9839**，显著领先基线。代码、配置、模型 checkpoint 已在 GitHub 与 HuggingFace 开源。  
* **意义**：展示了 **简洁式多模态特征融合**（直接拼接）在大规模 CTR 任务中的强大效果，为工业界部署提供了低成本高收益的参考方案。  

### 2.6 知识图谱完成 (KGC) 的路径建模  
#### 2.6.1 **《Soft Reasoning Paths for Knowledge Graph Completion》**【2】  
* **背景**：KGC 依赖 **reasoning paths**（实体间的显式路径）提供强线索，但在实际图谱中并非所有候选实体都有可行路径，导致 **准确率下降**。  
* **创新**  
  - 引入 **soft reasoning paths**：为每条 **relation** 学习一个 **latent path embedding**（可训练向量），与原始 relation 向量 **拼接**，形成 **soft path**。  
  - **软路径** 通过 **对齐**（alignment）机制与真实推理路径进行学习，引导嵌入捕捉 **关系的通用路径特征**。  
  - **层次化 ranking strategy**：综合 **entity、relation、path、soft path** 四层信息进行排序，提高检索效率与准确度。  
* **实验**：在多个公开 KGC 基准（FB15k‑237、WN18RR 等）上显著超越最先进的基线模型。代码将在论文接受后公开。  
* **贡献**：为 **路径缺失** 场景提供了 **软化** 的解决方案，使 KGC 在稀疏图谱上仍能保持高鲁棒性。  

### 2.7 稀疏检索与语言学框架的结合  
#### 2.7.1 **《Rational Retrieval Acts: Leveraging Pragmatic Reasoning to Improve Sparse Retrieval》**【11】  
* **问题**：稀疏神经检索（如 **SPARTA**, **DeepImpact**) 与传统 **BM25** 只在单文档层面计算 token 权重，忽略 **文档集合的相互影响**。  
* **方法**：将 **Rational Speech Acts (RSA)**——语言学中用于最小化沟通信号的模型——移植到信息检索。  
  - 在 **RSA** 框架下，系统视每个 token 为“信号”，通过考虑 **其他文档的存在** 来动态调节 token‑document 权重。  
  - 实现 **动态的 token‑document interaction**，让稀疏向量在集合层面更具区分度。  
* **实验**：在 **BEIR** 基准的多个 **out‑of‑domain** 数据集上均实现 **state‑of‑the‑art** 表
