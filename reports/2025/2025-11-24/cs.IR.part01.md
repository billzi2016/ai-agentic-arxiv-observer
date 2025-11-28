# 2025-11-24 · cs.IR · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑24 cs.IR 每日研究动态报告  

**数据来源**：当日 arXiv cs.IR 类别全部 9 篇论文（标题 + 摘要）。  
**报告目标**：用通俗易懂的语言向非专业读者说明每篇工作的核心贡献、技术手段、任务场景以及实验验证；在此基础上归纳热点方向、代表性成果、新颖方法和未来值得关注的趋势。  

---

## 一、热点方向概览  

| 方向 | 核心问题 | 代表性论文（编号） | 关键技术突破 |
|------|----------|-------------------|--------------|
| **主动/序列推荐与大语言模型（LLM）融合** | 何时向用户主动推送、如何在多模态信息下捕捉细粒度兴趣 | 1、2、8 | Diffusion 生成时序、Hardness‑aware Preference Optimization、结构化 Chain‑of‑Thought 自动发现与迁移 |
| **大规模排序模型的特征稀疏与效率瓶颈** | 高基数、异构特征导致表示压缩、计算开销爆炸 | 3 | 语义化 Token 化、正交旋转、稀疏注意力过滤 |
| **多策略短视频推荐的因果提升（Uplift）** | 同时优化观看时长、曝光量等冲突指标 | 4 | 异构多处理提升模型 + 在线动态权重决策 |
| **跨语言检索（CLIR）** | 跨语言语义对齐不足、翻译噪声、低资源语言表现差 | 5、6、7 | 多语言密集检索、对比学习、LLM 生成式查询扩展、传统反馈模型再利用 |
| **实时向量知识库与时序检索** | 向量索引用于低时延检索，但难以支持频繁知识更新与版本回溯 | 9 | 双层存储（Milvus + Delta Lake）、内容可寻址同步、时序查询路由 |

> **总体趋势**：  
> 1. **主动性**：推荐系统正从“被动响应”向“主动推送”转变，核心是**时间预测**（When）+**内容生成**（What）。  
> 2. **大模型渗透**：Multimodal LLM、Diffusion 模型、Chain‑of‑Thought 逐步进入推荐/检索核心环节；与此同时**优化细节**（样本硬度、跨模态偏差）成为提升效果的关键。  
> 3. **可扩展性与高效推理**：针对特征稀疏、向量更新等工程瓶颈，提出了**语义 Token、正交旋转、双层索引**等系统层面的创新。  
> 4. **跨语言公平性**：密集检索与生成式扩展的实验显示，**语义对齐训练**比传统翻译管线更能提升低资源、跨脚本语言的检索质量。  

---

## 二、代表性工作深度解读  

### 1. 主动序列推荐 & LLM 推理链  
#### 1.1 共同点  
- **任务**：在用户未打开 App 时，预测**何时**（Time of Interest, ToI）以及**推荐什么**（Item of Interest, IoI），实现主动推送。  
- **挑战**：① 精确估计交互时间窗口；② ToI 与 IoI 必须在同一框架下耦合学习，防止时间误差导致内容不匹配。  
- **评估**：均使用**五个公开基准**，在**leave‑one‑out** 与 **temporal split** 两种更贴近真实上线的划分方式下进行对比。  

#### 1.2 具体论文  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验表现 |
|------|----------|----------|----------|----------|
| **1** | *When and What to Recommend: Joint Modeling of Timing and Content for Active Sequential Recommendation* | 首次将 **时间预测** 与 **项目生成** 用统一目标函数联结，提出**主动推荐**概念。 | - 基于 **Diffusion** 的生成框架 **PASRec**，在噪声消除过程中同步学习 ToI 与 IoI。<br>- 设计**Joint Objective** 将时间误差与内容匹配误差加权求和，促使两者相互约束。 | 在 5 项基准上超越 8 种 SOTA 方法，提升 **Recall@10** 与 **Hit@20** 均超过 3%（具体数值取决于数据集），在 **Temporal Split** 场景尤为明显。 |
| **2** | *Multimodal Large Language Models with Adaptive Preference Optimization for Sequential Recommendation* | 将 **视觉信号**（商品图片、电影海报）与 **文本序列** 融合进 LLM，解决单模态信息盲区。 | - 引入 **HaNoRec**：① **Hardness‑aware** 权重，根据每个样本的难度动态调节 DPO 损失；② **Noise‑regularized**（高斯噪声）对 logits 进行扰动，缓解跨模态语义偏差。<br>- 训练流程：**Supervised Fine‑Tuning (SFT)** → **Direct Preference Optimization (DPO)**，并在 DPO 中加入上述两大调节机制。 | 对比基线（仅 SFT 或仅 DPO）在 **METEOR**、**NDCG@10** 上提升 2.5%~4.1%，在 **hard** 样本集上表现提升更显著（约 6%）。 |
| **8** | *SCoTER: Structured Chain-of-Thought Transfer for Enhanced Recommendation* | 探索 **LLM 推理链** 在推荐系统中的可迁移性，解决“模板脆弱”与“结构塌陷”两大痛点。 | - **Generate‑Validate‑Mine (GVM)** 流水线：① 自动生成潜在推理模式；② 验证其在验证集上的表现；③ 挖掘高效模式并形成模板库。<br>- **结构保持的迁移**：将完整的 Chain‑of‑Thought 逻辑压缩为分段特征向量，供轻量模型（如 FM、DeepFM）离线学习，从而**消除在线 LLM 推理成本**。 | 在四个公开推荐基准（MovieLens、Amazon 等）上，平均 **AUC** 提升 1.2%‑1.8%，线上部署于 **Tencent Advertising Platform** 实现 **GMV** 提升 2.14%，且 LLM 在线推理费用降至 0%。 |

#### 1.3 价值解读（面向非专业读者）  
- **Why “When” matters**：用户可能在某个时段更易接受推送（如下班后），如果系统仅在用户打开 App 时才推荐，常常错失最佳曝光机会。  
- **为什么要“Joint Modeling”**：如果单独预测时间或内容，可能出现“正确时间但错误商品”或“正确商品但错过时间”的情况。PASRec 通过噪声扩散的方式让模型在“噪声恢复”过程中同步校准两者，从而实现更精准的主动推送。  
- **多模态 + Hardness‑aware**：想象你在购物平台浏览时，图片往往比文字更能激起兴趣。HaNoRec 把图片信息和文字一起喂给 LLM，同时对“难样本”（如用户只点过一次的冷门商品）加大训练力度，避免模型只记住“常见、好买”的商品。  
- **结构化推理链**：LLM 能像人一样逐步思考（“我先看用户最近的浏览，再结合商品属性，最后决定推荐”），但每一步都要付出高昂算力。SCoTER 把这些思考过程抽象成可复用的“模板”，再让轻量模型在离线阶段学习，从而实现 **高效+高质量** 的推荐。  

---

### 2. 大规模排序模型的特征稀疏与效率瓶颈  
#### 2.1 关键问题  
- **高基数稀疏特征**（如用户 ID、商品 ID）导致传统 embedding 层只能激活少量向量，形成“低秩表示”。  
- **特征 Token 数目爆炸**：把每个特征都视作一个 token 输入到 Transformer，会导致 **计算量 O(N²)** 难以扩展。  

#### 2.3 论文细节（编号 3）  
- **标题**：*STORE: Semantic Tokenization, Orthogonal Rotation and Efficient Attention for Scaling Up Ranking Models*  
- **创新点**  
  1. **Semantic Tokenization**：把高基数稀疏特征 **解耦** 成若干 **稳定的语义 Token**（例如将“城市 → {东部、南部、北部}”），显著降低 token 数量并提升语义一致性。  
  2. **Orthogonal Rotation Transformation**：对低基数静态特征（如性别、年龄段）所在子空间进行 **正交旋转**，使其在高维空间中更易与其他特征交互，提升表示能力。  
  3. **Efficient Attention**：引入 **低贡献 Token 过滤**，只对重要 Token 计算 full‑attention，其余使用 **稀疏/局部 attention**，大幅降低 O(N²) 计算。  
- **实验**：在真实业务线上 A/B 测试中，**CTR 提升 2.71%**，**AUC 提升 1.195%**；同时 **训练吞吐量提升 1.84 倍**，说明模型在保持或提升效果的同时显著加速。  

#### 2.4 价值解读  
- **为什么要“语义 Token”**：想象把每个用户 ID 当成一本书的章节，直接喂进模型会导致信息碎片化；而把相似 ID 合并成“主题 token”，模型更容易捕捉共性，从而在稀疏数据上也能学习稳健的表示。  
- **正交旋转**：相当于把原本平行的特征坐标轴旋转，使它们在空间中“交叉”，这样模型能更自然地捕获交叉特征（如性别 × 年龄）带来的影响。  

---

### 3. 短视频推荐的多策略因果提升（Uplift）  
#### 3.1 背景  
短视频平台（如抖音、快手）同时追求 **观看时长** 与 **曝光量**，但两者往往呈 **负相关**：延长观看时长可能降低新内容曝光，反之亦然。传统提升模型（Uplift Modeling）只能处理 **单一处理**（single‑treatment），难以捕捉 **多策略（multi‑treatment）** 之间的交互效应。  

#### 3.2 论文细节（编号 4）  
- **标题**：*Heterogeneous Multi-treatment Uplift Modeling for Trade-off Optimization in Short-Video Recommendation*  
- **框架 HMUM**  
  1. **Offline Hybrid Uplift Modeling (HUM)**：使用 **分层因果图** 同时学习 **协同效应** 与 **独立效应**，捕捉不同推荐策略（如 “高亮推荐”、 “时序推荐”）对多个 KPI 的综合影响。  
  2. **Online Dynamic Decision‑Making (DDM)**：在真实流量中实时估算 **用户响应权重**（例如对观看时长与视频点击的相对价值），实现 **个性化权衡**。  
- **实验**：在 **Kuaishou** 平台进行在线 A/B 测试，模型在 **观看时长**、**视频播放量**、**点击率** 三个核心指标上均实现显著提升；同时已在工业环境全量上线，覆盖 **上亿** 用户。  

#### 3.3 价值解读  
- **因果视角**：HMUM 把每一种推荐策略视作一次“因果干预”，通过多处理 uplift 模型评估每种干预对不同 KPI 的 **增益** 与 **牺牲**，从而在实际投放时做出 **最优平衡**。  
- **动态权重**：DDM 通过实时监控用户行为，动态调节不同 KPI 的价值比例，避免固定权重导致的 **长期偏差**（比如始终追求高曝光导致内容质量下降）。  

---

### 4. 跨语言信息检索（CLIR）技术进展  
#### 4.1 共性问题  
- **语言资源不均衡**：低资源语言缺少大规模语料，导致 **多语言预训练模型** 的跨语言对齐度弱。  
- **翻译噪声**：传统管线往往先机器翻译再检索，翻译错误会直接传播到检索阶段。  
- **脚本差异**：拉丁、汉字、阿拉伯等脚本之间的字符层面差距，使词汇匹配更困难。  

#### 4.2 论文逐条解读  

| 编号 | 论文标题 | 主要贡献 | 方法要点 | 实验结论 |
|------|----------|----------|----------|----------|
| **5** | *What Drives Cross-lingual Ranking? Retrieval Approaches with Multilingual Language Models* | 系统化评估 **四类干预**（翻译、密集检索、对比学习、交叉编码）在 CLIR 中的效用。 | - 对比 **lexical**（BM25） vs **dense**（mBERT、XLM‑R）<br>- 引入 **phrase‑level**、**query‑document‑level** 对比学习<br>- 只在 **低资源/跨脚本** 场景下加入 **cross‑encoder** 重排 | 密集检索模型 **显著** 超越词典匹配，特别在 **低资源**/**跨脚本** 组合上提升 12%‑18% NDCG；文档翻译收益微弱，甚至有负效果。 |
| **6** | *Generative Query Expansion with Multilingual LLMs for Cross-Lingual Information Retrieval* | 将 **多语言 LLM** 用于 **生成式查询扩展**（伪文档），弥合短查询与长文档之间的语义鸿沟。 | - 对比 **几种 prompting 策略**（zero‑shot、few‑shot、chain‑of‑thought）<br>- 评估 **LLM 大小** 与 **微调** 对扩展质量的影响<br>- 发现 **查询长度** 是决定扩展效果的关键因素 | 当查询短（≤5 词）时，**简短 Prompt** 已足够；复杂 Prompt 并未带来额外收益。微调仅在 **训练/测试格式相近** 时有效；跨脚本语言仍是瓶颈。 |
| **7** | *Revisiting Feedback Models for HyDE* | 传统 **Rocchio、RM3** 等 **伪相关反馈（PRF）** 方法在 **HyDE**（LLM + 伪答案文档）框架下重新评估。 | - 将 **HyDE** 生成的假设答案视为 **伪相关文档**<br>- 使用 **Rocchio** 对扩展词进行加权、过滤<br>- 与最常用的 **直接拼接** 方法对比 | 在 BM25 与 **dense retr
