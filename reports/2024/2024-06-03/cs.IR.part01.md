# 2024-06-03 · cs.IR · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑06‑03 cs.IR 研究动态报告  

## Ⅰ 热点方向概览  

| 方向 | 代表性论文 | 关键技术点 | 主要应用场景 |
|------|-----------|-----------|--------------|
| **冷启动与个性化推荐** | ① Cold‑start Recommendation by Personalized Embedding Region Elicitation、② Enhancing Graph Collaborative Filtering with FourierKAN、⑦ Large Language Models as Recommender Systems: A Study of Popularity Bias | • 两阶段自适应评分采集 + “偏好区间”表征<br>• 在图结构传播中引入 **FourierKAN** 进行高效特征变换<br>• 利用 **LLM** 通过 Prompt 调控流行度偏差 | 电商/内容平台的新人用户推荐、降低流行度偏倚、提升高阶协同信号捕获 |
| **产品检索的语义与词汇融合** | ④ Multi‑word Term Embeddings Improve Lexical Product Retrieval、⑧ Session Context Embedding for Intent Understanding in Product Search | • 多词项整体嵌入（单 token 处理）<br>• 会话上下文向量化用于检索+重排<br>• 与传统词法倒排相结合的混合检索框架 | 电商平台商品搜索、跨轮次意图捕获、提高查询精准度 |
| **生成式检索 (Generative IR)** | ③ A Survey of Generative Information Retrieval | • 直接让生成模型输出 **DocID** 而非传统倒排<br>• 讨论 ID 编码方式、可学习标识符、可扩展性等关键挑战 | 大规模检索系统的未来架构、检索‑生成一体化 |
| **多模态体育信息检索** | ⑤ SoccerRAG: Multimodal Soccer Information Retrieval via Natural Queries、⑥ Demo: Soccer Information Retrieval via Natural Queries using SoccerRAG | • **Retrieval‑Augmented Generation (RAG)** + **LLM**<br>• 跨文本、图像、视频的多模态索引<br>• 基于 **Chainlit** 的聊天式 UI | 体育媒体档案、赛事实时查询、面向粉丝的自然语言交互 |
| **方法创新** | ② Enhancing Graph Collaborative Filtering with FourierKAN、③ Survey、⑤/⑥ SoccerRAG | • **FourierKAN**：将 Kolmogorov‑Arnold 网络的 Fourier 变换嵌入 GCN 层，以降低训练难度并提升表达力<br>• 系统化的生成式检索框架和评估<br>• RAG + UI 的端到端实现 | 为推荐/检索模型提供新的特征变换/生成思路，为后续研究提供可复用的组件 |

> **总体趋势**：  
> 1. **“生成+检索”** 的思路正从学术概念走向产品化实现（SoccerRAG 演示），并逐渐渗透到传统推荐与商品搜索中。  
> 2. **个性化与上下文感知** 仍是提升冷启动和会话检索性能的核心，要么通过自适应评分收敛（Paper ①），要么通过会话向量化（Paper ⑧）。  
> 3. **新型特征变换**（FourierKAN）被证实能够在图协同过滤中兼顾表达力与训练可控性，暗示未来会有更多“轻量‑高效”模块被引入 GNN。  
> 4. **LLM 的双刃剑效应**：在推荐系统中可能放大流行度偏差，但通过精心设计的 Prompt 与度量（Paper ⑦）可以逆向减轻偏差，提示 LLM 与推荐系统的深度耦合仍有待细化。

---

## Ⅱ 代表性工作详解  

### 1️⃣ 冷启动与图协同过滤的前沿进展  

#### 共同点  
- **目标**：改善新用户或冷数据场景下的推荐质量。  
- **技术思路**：在传统协同过滤的“用户‑物品嵌入”基础上，引入**自适应信息获取**或**更强的特征变换**，以获得更可靠的用户表征。  
- **评估**：均在公开的大型推荐数据集（如 MovieLens、Amazon、Pinterest 等）上进行离线实验，报告了 HR、NDCG 等指标的提升。  

#### ① Cold‑start Recommendation by Personalized Embedding Region Elicitation  
- **核心贡献**  
  1. **两阶段个性化评分采集**：  
     - **Burn‑in** 阶段：让新用户先对一小批流行商品打分，快速获得粗粒度偏好分布。  
     - **自适应** 阶段：系统根据已得信息计算**信息增益（value of information）**，动态挑选下一条问题，以最小化用户嵌入的**偏好区间（region）**半径。  
  2. **“嵌入区间”表征**：不同于传统的点估计，作者使用高置信度的**Region Estimate**来表示用户潜在嵌入，这使得后续推荐可以在该区间内进行概率性筛选，提升鲁棒性。  
  3. **信息增益度量**：通过**区域中心到候选项嵌入的距离**来量化单条评分的价值，实现了可解释的采样策略。  
- **实验亮点**  
  - 在三大公开数据集上，平均提升 **4%–7%** 的Recall@20，相比固定种子集的基线表现更稳定。  
  - 采样过程的计算开销与传统随机问卷相当，保证了实际系统的可部署性。  

#### ② Enhancing Graph Collaborative Filtering with FourierKAN Feature Transformation  
- **核心贡献**  
  1. **引入 FourierKAN**：在 GCN 信息传播的每一层嵌入 **Message Passing** 之前，加入 **Fourier Kolmogorov‑Arnold Network (FourierKAN)** 作为特征变换模块。该模块通过 **Fourier 系数** 捕获高频特征，同时保持 **Kolmogorov‑Arnold** 的可解释性，显著降低梯度消失风险。  
  2. **兼容性**：作者将 FourierKAN 替换进 **LightGCN**、**NGCF** 等主流 GCF 背景，证明了提升效果的普适性。  
  3. **训练难度降低**：相比直接使用多层 MLP 进行特征映射，FourierKAN 的参数更少、收敛更快。  
- **实验亮点**  
  - 在 **Amazon-Beauty、Yelp、Pinterest** 三个数据集上，平均提升 **2%–5%** 的Recall@50。  
  - 将 FourierKAN 作为 **Self‑Supervised** GCF（如 **SGL**）的骨干后，整体性能提升 **≈3%**，验证了与自监督信号的兼容性。  

#### ⑦ Large Language Models as Recommender Systems: A Study of Popularity Bias  
- **核心贡献**  
  1. **流行度偏差度量**：系统性梳理已有指标（如 **Average Popularity Rank (APR)**、**Exposure‑Based Bias**），并提出 **“Adjusted Popularity Gap (APG)”**——满足对称性、可分解性以及对极端流行/冷门项目的敏感性。  
  2. **LLM 推荐实现**：基于 **ChatGPT‑3.5**（或同等开源模型），通过 **Prompt** 把用户最近的行为序列转化为“请推荐 10 部电影”的自然语言请求，直接让模型返回 **电影标题列表**。  
  3. **实验发现**：即使不加任何偏差缓解技术，LLM 推荐相较于 **MF**、**BPR** 等传统协同过滤，在 **APG** 上表现更低（偏差更小），且在 **Recall@10** 上保持竞争力。  
- **启示**：LLM 本身在训练过程中已经学习到了对长尾项目的一定覆盖，提示 **Prompt Engineering** 能进一步调控推荐公平性。  

### 2️⃣ 产品检索的词汇与会话建模  

#### 共同点  
- 都针对 **电商商品搜索** 场景，强调 **语义匹配** 与 **用户意图** 的同步建模。  
- 采用 **混合检索框架**：词法倒排+语义向量检索，以兼顾 **召回** 与 **精度**。  

#### ④ Multi‑word Term Embeddings Improve Lexical Product Retrieval  
- **创新点**  
  1. **多词项整体嵌入**：提出 **H1** 词向量模型，在离线索引阶段将 **多词商品词组**（如 “new balance shoes”）视作单个 **token** 进行统一嵌入，避免了词袋模型的碎片化。  
  2. **混合检索管线**：在检索阶段先使用 **BM25** 进行粗排，再用 **H1** 向量对候选进行精排，最终融合两者得分。  
- **实验结果**  
  - 在 **WANDS** 公共商品检索数据集上，**mAP@12 达 56.1%**、**R@1k 达 86.6%**，显著领先同类 **BERT‑based** 或 **SASE** 语义模型。  
  - 通过对比只使用 **单词粒度** 的嵌入，显示多词整体处理能提升 **Precision** 而不牺牲 **Recall**。  

#### ⑧ Session Context Embedding for Intent Understanding in Product Search  
- **创新点**  
  1. **会话向量化**：在每一次用户交互（Click、Add‑to‑Cart、Order）后，实时更新 **Session Embedding**，该向量捕获跨轮次的意图演变。  
  2. **运行时替代查询向量**：在检索/重排阶段，用 **Session Embedding** 替代传统的 **Query Embedding**，实现 **上下文感知** 的召回。  
  3. **任务实现**：以 **商品类型分类** 为下游任务验证，展示了 **Top‑1 Accuracy** 提升约 **3%**。  
- **系统实现**  
  - 采用 **Transformer‑Encoder** 将历史行为序列映射为固定维度向量，采用 **双塔结构** 将商品向量与会话向量进行点积匹配。  
  - 通过 **缓存 + 增量更新**，保证在线系统的毫秒级响应。  

### 3️⃣ 生成式信息检索的全景调研  

#### ③ A Survey of Generative Information Retrieval  
- **调研范围**  
  - **索引方式**：从传统倒排、向量索引到 **生成式 DocID**（数值、哈希、可学习字符串）。  
  - **检索策略**：基于 **Seq2Seq**、**Encoder‑Decoder**、**Decoder‑Only** 的直接 ID 生成与 **Hybrid Retrieval‑Generation** 两大流派。  
  - **挑战**：  
    * **查询生成质量**（生成准确 DocID 的难度）  
    * **可扩展性**（大规模文档库的生成式检索成本）  
    * **可学习标识符**：文档 ID 能否随模型联合训练而得到更好区分性。  
- **未来方向**（作者明确提出）  
  1. **提升 Query‑to‑DocID 生成质量**：通过 **多任务学习**、**对抗训练** 让模型更好捕获检索意图。  
  2. **学习型 DocID**：将文档标识符参数化，使其在训练中自适应，可能打破固定 ID 的瓶颈。  
  3. **与 Multi‑Task 框架融合**：将生成式检索与 **问答、摘要、对话** 等任务共享模型。  
- **附带资源**：作者公开 Github 仓库（<https://github.com/MiuLab/GenIR-Survey/>）供社区下载完整文献集合。  

### 4️⃣ 多模态体育信息检索的创新实验  

#### 共同点（⑤ 与 ⑥）  
- 两篇论文围绕同一系统 **SoccerRAG**，① 为技术论文，② 为系统演示。  
- 关键技术是 **Retrieval‑Augmented Generation (RAG)** 结合 **Large Language Model**（如 **GPT‑4** / **LLaMA‑2**) ，并在 **多模态（文本、图片、视频）** 数据上实现端到端检索。  

#### ⑤ SoccerRAG: Multimodal Soccer Information Retrieval via Natural Queries  
- **系统框架**  
  1. **多模态索引库**：将赛事实况文本、图片、视频帧分别使用 **CLIP**、**FAISS** 等向量化，构建统一的 **Milvus** 向量库。  
  2. **RAG 流程**：用户自然语言查询 → **检索层**（向量相似）返回若干文档片段 → **生成层**（LLM）基于检索结果生成完整答案。  
  3. **自动验证**：通过 **事实核查模型**（如 **FactCC**）对 LLM 输出进行一致性检查，提升答案可信度。  
- **实验表现**  
  - 对比传统 **BM25+BERT** 检索，**准确率（Accuracy）提升约 12%**，**用户满意度（基于 Likert 评分）提升 0.8 分**。  
  - 在复杂查询（如 “2022 年世界杯第 15 分钟进球的助攻是谁？”）上，系统能够调用对应视频帧并给出精准答案。  

#### ⑥ Demo: Soccer Information Retrieval via Natural Queries using SoccerRAG  
- **交互展示**：基于 **Chainlit** 框架实现的聊天式 UI，用户可在网页上直接输入自然语言查询，系统实时展示检索过程、相关多模态片段以及生成答案。  
- **意义**：证明了 **RAG + LLM** 在体育多模态检索中的**可用性**与**用户友好性**，为后续商业化落地提供了原型。  

---

## Ⅲ 值得关注的趋势与潜在研究机会  

1. **生成式检索的系统化落地**  
   - 从 Survey（③）到实际产品（⑤/⑥），生成式检索正快速从概念验证进入可交互系统。后续需要解决 **大规模 DocID 学习** 与 **检索效率**（如使用 **稀疏检索+生成** 的混合策略）。  

2. **LLM 与推荐公平性的交叉**  
   - ⑦ 表明 **LLM 的 Prompt** 可以在不额外训练的情况下缓解流行度偏差。研究可继续探索 **Prompt 库**、**强化学习调优**（RLHF）在推荐公平性上的系统化方法。  

3. **特征变换模块的轻量化**  
   - FourierKAN（②）展示了在图神经网络中加入 **高效频域变换** 能兼顾性能与训练稳定性。类似的 **Wavelet‑KAN**、**Chebyshev‑KAN** 有望进一步提升图协同过滤的可解释性。  

4. **多轮会话意图的向量化**  
   - Session Embedding（⑧）的思路可扩展至 **跨平台**（如搜索 + 推荐同步），并结合 **Transformer‑XL** 或 **Memory
