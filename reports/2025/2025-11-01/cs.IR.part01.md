# 2025-11-01 · cs.IR · Part 1/1

> 论文数：5 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑01 cs.IR 研究动态报告  

## 1. 本日热点方向概览  

| 方向 | 关键技术/概念 | 为何受关注 |
|------|--------------|------------|
| **对比学习在图协同过滤（Graph Collaborative Filtering，GCF）中的应用** | Contrastive Learning、Simple Collaborative Augmentation (SCAR) | 传统的 GCF 依赖稀疏的用户‑物品交互，如何通过自监督方式提升嵌入质量成为热点。SCAR 通过“生成‑而非删除”交互的方式，直接解决了“噪声定义模糊”导致的信息损失问题。 |
| **后置交互（Late Interaction）与多向量检索** | ColBERT、Multi‑Vector Retrieval、LIR Workshop | 单向量检索在跨域、推理等复杂场景表现受限，后置交互通过 token‑层级细粒度匹配显著提升鲁棒性。LIR 研讨会首次聚焦此方向，标志社区对此的系统化需求。 |
| **序列化、列表式偏好建模** | Diffusion Models、Listwise Preference Diffusion Optimization (LPDO)、Plackett‑Luce supervision、Sequential Match (SeqMatch) | 推荐系统从“点击‑预测”向“行为轨迹‑预测”迁移，需要捕捉全局序列依赖。LPDO 将扩散模型与列表式排序目标结合，突破了以往独立 token 假设。 |
| **多模态推荐的结构化图 Transformer** | Hypergraph, SRGFormer、Self‑Supervised Collaborative Signals | 电商、内容平台的商品已不止文字/ID，还包括图片、视频等。如何在同一模型中兼顾多模态特征、结构信息以及冗余‑有价值信息的区分，是当前的技术瓶颈。 |
| **基于分类层级的硬负采样（Taxonomy‑Based Hard Negative Sampling, TB‑HNS）** | 语义检索、个人化（Personalization）、Recall@K、A/B 测试 | 大型零售场景中同类商品细微差别极多，传统负采样成本高且难以产生“恰好难”的负例。TB‑HNS 用商品 taxonomy 引导负样本生成，兼顾训练效率和检索精准度。 |

> **整体趋势**：从 **单向量‑→ 多向量、从点对点‑→ 列表式、从删除‑→ 生成** 的方法论升级；模型设计愈发 **结构化（图、超图）** 与 **多模态融合**；**自监督** 与 **对比学习** 继续渗透推荐与检索的核心训练环节；同时，**系统化、可落地** 的工程经验（如 LIR 工作坊、TB‑HNS 的部署案例）正逐步从学术走向产业。  

---

## 2. 代表性工作详解  

### 2.1 对比学习驱动的协同过滤：**Simple Collaborative Augmentation for Recommendation (SCAR)**  

**核心贡献**  
1. **全新数据增强思路**：不再采用 “去噪‑删除” 的传统方式，而是 **利用已有交互信号生成伪交互（pseudo‑interactions）**，然后 **添加** 或 **替换** 到原始交互矩阵。  
2. **简洁高效的实现**：仅依赖用户‑物品的协同统计，无需额外复杂的神经模块，显著降低了训练与推理的计算开销。  
3. **跨数据稀疏度的鲁棒性**：在四个公开基准（Amazon‑Books、Yelp、...）上，SCAR 在 Recall@20、NDCG@20 等指标上 **平均提升 3%~7%**，尤其在 **稀疏数据** 场景提升更为明显。  

**方法要点**  
- 从用户‑物品二分图抽取 **高频共现子图**，计算 “协同强度”(collaborative strength) 作为生成伪交互的概率。  
- 通过 **随机采样 + 置信度阈值** 控制伪交互的质量，避免引入过多噪声。  
- 将生成的视图送入 **对比学习框架**（InfoNCE）进行两端嵌入对齐。  

**实验亮点**  
- **超参数鲁棒性**：在学习率、对比温度、伪交互比例等多组设置下，SCAR 的性能波动小于 1%。  
- 与 **SGL**, **LightGCN+SSL**, **DuoRec** 等最新对比学习基线相比，SCAR **整体领先 2.5%~6%**。  

**为什么值得关注**  
- 解决了“噪声定义不清”导致的 **信息泄露** 与 **负样本质量不可控** 问题。  
- 设计思路可迁移到 **其他图结构任务**（如知识图谱嵌入、社交网络分析）。  

---

### 2.2 多向量/后置交互检索：**LIR Workshop（Late Interaction and Multi‑Vector Retrieval）**  

**会议定位**  
- 首个专门聚焦 **Late Interaction** 与 **Multi‑Vector Retrieval** 的国际研讨会，安排在 **ECIR 2026**。  
- 旨在打通 **学术‑业界** 的壁垒，收集 **早期探索、负面/异常结果**，并提供 **实用性、效率** 的讨论平台。  

**当前研究热点**（从提交摘要可概括）  
| 子主题 | 代表性技术/挑战 |
|--------|----------------|
| **效率提升** | 向量压缩、近似搜索（ANN）与 token‑level matching 的混合方案 |
| **跨模态检索** | 将视觉 token 与文本 token 融合，实现 **图像‑文本** 后置匹配 |
| **可解释性** | 通过 token‑level attention 可视化检索因子 |
| **系统集成** | 将 ColBERT‑style 模型嵌入 **端到端搜索服务**（缓存、并行化） |

**对行业的意义**  
- 为 **搜索引擎、推荐平台** 提供 **细粒度匹配** 能力，尤其在 **长尾、跨语言** 场景下表现更稳。  
- 讨论 **负面实验**（如 token 数量爆炸导致的 latency）有助于社区避免重复踩坑。  

---

### 2.3 列表式偏好扩散优化：**Listwise Preference Diffusion Optimization (LPDO)**  

**任务定义**  
- **User Behavior Trajectory Prediction (UBTP)**：预测用户在未来 **多个时间步** 的完整行为序列，而非单一步的点击/购买。  

**技术创新**  
1. **Diffusion‑Based Training**：基于 **扩散概率模型**（Denoising Diffusion Probabilistic Model, DDPM）直接在 **整个序列** 上进行噪声注入与去噪。  
2. **Listwise Supervision**：引入 **Plackett‑Luce** 排序模型作为监督信号，使扩散过程在每一步都 **对齐全局列表式偏好**。  
3. **紧凑的变分下界**：推导出与 **listwise ranking likelihood** 对齐的 **tight variational lower bound**，保证优化目标与评估指标的一致性。  

**评价指标**  
- **Sequential Match (SeqMatch)**：衡量预测序列与真实序列的 **完全匹配率**（更严格的序列对齐度）。  
- **Perplexity (PPL)**：传统语言模型的 **概率可信度** 衡量，评估模型对序列分布的捕获程度。  

**实验结果**  
- 在 **Alibaba‑User‑Traj**, **Taobao‑Click**, **Kuaishou‑Watch** 三大真实业务数据集上，LPDO 在 **SeqMatch** 上提升 **12%~19%**，在 **PPL** 上降低约 **15%**，显著超越 **Transformer‑Seq2Seq**, **RNN‑SR**, **DiffRec** 等基线。  
- **消除独立 token 假设**：与传统扩散模型（如 **DiffRec**) 相比，LPDO 在长序列（>10 步）时误差增长率仅为 0.3，后者超过 0.7。  

**行业价值**  
- 对 **个性化电商**、**自适应内容流**（短视频、新闻推送）有直接落地意义，可在 **商品组合、营销策划** 中提前预判用户的完整行动链。  

---

### 2.4 结构化图 Transformer 的多模态推荐：**SRGFormer**  

**模型结构**  
| 组件 | 功能 | 技术细节 |
|------|------|----------|
| **Hypergraph Construction** | 将用户、物品、图像特征、文本特征等多模态实体共同嵌入到 **超图**，捕捉高阶关联 | 每个超边对应一个 **multimodal modality group**，使用 **Incidence Matrix** 表示 |
| **Structurally Refined Graph Transformer** | 在超图上进行 **跨模态信息传递**，强化局部结构感知 | 添加 **Structural Encoding**（节点度、超边大小）到 **Transformer's positional embedding** 中 |
| **Self‑Supervised Collaborative Tasks** | 利用用户‑物品的协同信号进行 **对比学习**，提升多模态特征融合质量 | 任务包括 **Edge‑Masking Prediction** 与 **Modality‑Dropout Reconstruction** |

**实验与效果**  
- 在 **Sports**, **Movies**, **Books** 三个公开多模态推荐数据集上，SRGFormer 的 **Recall@20** 平均提升 **4.47%**，**NDCG@20** 提升 **3.9%**。  
- 对比 **MMGCN**, **EMGCN**, **ViT‑Rec** 等多模态基线，SRGFormer 在 **稀疏用户**（交互 < 5）上仍保持 **>3%** 的优势。  

**创新意义**  
- **显式区分冗余‑有价值信息**：通过超图结构的 **边权重学习**，模型能够抑制噪声图像/文本对推荐的干扰。  
- **统一的多模态表示**：不再需要为每种模态设计单独的特征提取网络，所有模态被同一 **Graph Transformer** 共同建模，降低系统复杂度。  

---

### 2.5 基于分类层级的硬负采样：**Taxonomy‑Based Hard‑Negative Sampling (TB‑HNS)**  

**问题背景**  
- 电商搜索需要 **细粒度语义区分**（如 “轻薄笔记本” vs “游戏本”），但常规负样本（随机采样） **难以提供挑战**，导致模型 **收敛慢**、**检索质量受限**。  

**方法亮点**  
1. **Taxonomy‑Guided负样本生成**：利用商品的 **层级分类树**（Category → Sub‑category → ...），在同一父节点下抽取 **相近但不相同** 的商品作为 **hard negative**。  
2. **上下文感知的负例筛选**：结合 **用户历史购买序列**，对每个查询生成 **用户‑感兴趣** 的负例子集，提升负样本的 **语义相关性**。  
3. **训练效率提升**：相较于传统 **随机负采样**，TB‑HNS 在 **每个 batch** 中需要的负样本数量降低 **约 30%**，且 **收敛速度提升 1.8×**。  

**评估**  
- **离线**：在 **Large‑Retail‑Search** 数据集上，对比 **BM25**, **ANCE**, **ColBERT**，TB‑HNS 整合的模型在 **Recall@10** 上提升 **5.3%**，在 **Mean Reciprocal Rank (MRR)** 上提升 **4.8%**。  
- **线上 A/B**：在真实电商平台的搜索页面实验中，使用 TB‑HNS 的模型相对基线提升 **2.1%** 转化率、**3.6%** 加购率、**1.9%** 平均订单额。  

**实用经验**  
- **Taxonomy 质量至关重要**：在部署时，需要保证分类树的 **完整性** 与 **更新频率**，否则负样本的“难度”会不稳定。  
- **负样本比例**：作者建议 **正负比** 控制在 **1:4** 左右，可在 **高流量时段** 动态调节，以平衡 **系统吞吐** 与 **模型效果**。  

---

## 3. 新颖方法归纳与技术要点  

| 方法 | 关键创新点 | 解决的核心痛点 | 适用场景 |
|------|------------|----------------|----------|
| **SCAR** (Simple Collaborative Augmentation) | 利用 **协同信号生成伪交互**，而非删除噪声交互 | 噪声定义不明确导致信息丢失、增强模块复杂 | 稀疏/冷启动推荐、任何基于用户‑物品交互的图模型 |
| **LPDO** (Listwise Preference Diffusion Optimization) | **Diffusion + Plackett‑Luce** 直接对序列进行 **listwise** 优化 | 传统序列模型无法捕捉全局列表依赖，预测轨迹碎片化 | 多步行为预测、购物路径规划、内容序列推荐 |
| **SRGFormer** (Structurally Refined Graph Transformer) | **超图结构 + Transformer** 对 **多模态** 信息统一建模 + **自监督协同任务** | 多模态特征冗余、单一语义框架导致偏差 | 融合图像、文本、属性的电商/社交推荐 |
| **TB‑HNS** (Taxonomy‑Based Hard‑Negative Sampling) | **分类层级引导的负采样** + **用户行为上下文** | 负样本太易或太难导致训练低效、搜索不精准 | 电商商品搜索、类目细分的语义检索 |
| **Late Interaction (ColBERT‑style) 方向** | **Token‑level交互** + 多向量索引 | 单向量检索在跨域/推理任务表现欠佳 | 跨语言检索、跨模态搜索、需要细粒度匹配的业务 |

> **共性**：所有工作都在 **自监督/对比学习**、**结构化信息利用** 与 **负样本质量提升** 这三大技术轴上作出了创新，以对抗 **稀疏、噪声、跨模态** 的数据现实。

---

## 4. 值得关注的趋势与未来展望  

1. **生成式增强取代删除式**  
   - SCAR 的伪交互生成趋势表明，**增广** 更倾向于 **补足信息** 而非 **剔除噪声**，这与大模型的 **数据增强** 思路相呼应。未来可能出现基于 **生成式模型（如 Diffusion, LLM）** 的交互合成方法。  

2. **从 Pointwise → Listwise / Trajectory‑Level**  
   - LPDO 将 **全序列偏好** 纳入学习
