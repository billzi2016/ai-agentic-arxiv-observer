# 2025-04-30 · cs.IR · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑04‑30 cs.IR 每日研究动态报告**  

---  

## 1. 今日热点概览  

本日 9 篇论文围绕 **推荐系统的增量适应与公平性**、**跨域用户表征**、**检索效率与存储压缩** 以及 **人机交互评价** 四大主题展开，形成了以下几条明显的研究趋势：

| 研究方向 | 关键问题 | 代表性工作 |
|----------|----------|------------|
| **增量多意图顺序推荐** | 随用户交互序列增长，如何持续捕捉并容纳新出现的用户意图，且不遗忘已有意图。 | 《A Framework for Elastic Adaptation of User Multiple Intents in Sequential Recommendation》 |
| **新品公平推荐** | 在动态推荐环境下，新上架商品因为曝光时间短而被系统系统性忽视，导致公平性下降。 | 《Enhancing New-item Fairness in Dynamic Recommender Systems》 |
| **跨域通用用户表征** | 将同一平台不同业务面的用户行为统一建模，以提升多种召回/排序任务的效果。 | 《Learning Universal User Representations Leveraging Cross-domain User Intent at Snapchat》 |
| **检索系统的实时性与存储成本** | 对话检索、RAG 以及稀疏检索在大规模生产环境中面临 **时延** 与 **内存** 双重瓶颈。 | 《Efficient Conversational Search via Topical Locality in Dense Retrieval》 、 《Optimization of embeddings storage for RAG systems using quantization and dimensionality reduction techniques》 、 《Effective Inference‑Free Retrieval for Learned Sparse Representations》 |
| **用户感知与评价** | 关键词提取、广告位注意力等任务的传统 *precision* 指标与真实用户感受之间的鸿沟。 | 《From Precision to Perception: User‑Centred Evaluation of Keyword Extraction Algorithms for Internet‑Scale Contextual Advertising》 、 《AdSight: Scalable and Accurate Quantification of User Attention in Multi‑Slot Sponsored Search》 |
| **弱监督 vs 大语言模型的意图分类** | 在查询意图分类的低资源场景下，弱监督标签与 LLM（如 LLaMA‑3.1）到底谁更可靠？ | 《In a Few Words: Comparing Weak Supervision and LLMs for Short Query Intent Classification》 |

> **科普提示**：  
> - *顺序推荐*（Sequential Recommendation）预测用户下一次点击的商品或内容。  
> - *新品公平*（New‑item Fairness）关注系统是否给刚上线的商品足够曝光机会。  
> - *学习稀疏检索*（Learned Sparse Retrieval, LSR）把文本映射为可解释的“词袋”向量，以便使用倒排索引实现高效搜索。  

下面依次对每篇论文的核心贡献、技术要点以及实验验证进行详细解读。

---

## 2. 代表性工作深度解析  

### 2.1 增量多意图顺序推荐  
**论文**：《A Framework for Elastic Adaptation of User Multiple Intents in Sequential Recommendation》  

**核心贡献**  
1. **问题定位**：提出 *incremental multi‑intent sequential recommendation*——当用户交互序列不断延伸，系统必须捕获 **新出现的意图**，并防止 **旧意图遗忘**。  
2. **系统框架**  
   - **IMA (Incremental learning framework for user Multi‑intent Adaptation)**：在传统微调基础上加入三大模块  
     - **Existing‑intents Retainer**：使用历史意图向量的正则化保持旧意图。  
     - **New‑intents Detector**：基于投影空间的异常检测识别潜在新意图。  
     - **Projection‑based Intents Trimmer**：在内存受限时对意图向量做投影压缩。  
   - **EMA (Elastic Multi‑intent Adaptation)**：在 IMA 之上进一步实现 **弹性删除不活跃意图** 与 **压缩用户意图向量**，满足实际存储上限。  
3. **实验**：在真实电商数据集（如 Amazon、AliExpress）上，与多种增量学习基线、SOTA 顺序推荐模型（SASRec、MIND）对比，EMA 在 **HR@10 / NDCG@10** 上提升 3.2%~5.6%，并实现 **>10×** 的模型规模缩减。  

**技术亮点**  
- 采用 **self‑attention + capsule 网络** 捕获多意图；  
- 引入 **投影空间的稀疏正则化** 兼顾新旧意图的平衡；  
- **弹性压缩** 通过意图激活阈值动态裁剪，保证在固定显存下仍能容纳不确定数目的意图。

---

### 2.2 动态推荐系统中的新品公平  
**论文**：《Enhancing New‑item Fairness in Dynamic Recommender Systems》  

**核心贡献**  
1. **公平性目标**：针对 **动态推荐系统（DRS）** 中持续上线的新商品，设计 **个性化公平** 机制，使不同用户对新商品的可见度满足其偏好。  
2. **FairAgent 框架**  
   - **RL‑based**：将推荐过程视为马尔可夫决策过程（MDP），使用 **Proximal Policy Optimization (PPO)** 进行策略学习。  
   - **知识蒸馏**：从传统协同过滤模型中蒸馏 **协同信号**，保持对老商品的推荐质量。  
   - **三元奖励**  
     1. **New‑item Exploration Reward**（鼓励曝光新商品）。  
     2. **Fairness Reward**（依据用户对新商品曝光的个人偏好进行加权）。  
     3. **Accuracy Reward**（基于用户即时反馈的点击/转化率）。  
3. **实验**：在 **MovieLens‑1M**、**Amazon Reviews** 与 **Koubei** 三大公开数据集上分别与 **DeepFM、BPR‑MF、MMOE** 等基线对比，FairAgent 能将新商品曝光率提升 **23%–38%**，且整体 **Hit‑Rate** 与 **nDCG** 下降幅度低于 **2%**，实现公平与准确的双赢。  

**技术亮点**  
- **RL+蒸馏** 的双层架构首次在推荐公平场景中出现，保证旧商品性能不退化。  
- **个性化公平奖励** 通过用户‑层偏好向量（user‑fairness vector）实现，可直接在生产环境中调参。  

---

### 2.3 跨域通用用户表征（Snapchat 案例）  
**论文**：《Learning Universal User Representations Leveraging Cross‑domain User Intent at Snapchat》  

**核心贡献**  
1. **通用用户建模（UUM）**：在 Snapchat 内部多个业务面板（如 **Stories、Lens、Discover、Notifications**）之间共享 **跨域意图向量**，而非单一面板独立训练。  
2. **模型设计**  
   - **多任务 Transformer**：输入为用户在各业务面的原始点击、停留时长等行为序列；共享 **跨域编码层**，业务专属的 **任务头** 捕获细粒度信号。  
   - **对比学习**：利用 **InfoNCE** 在不同业务之间拉近同一用户的表征，使得跨域特征具备统一语义。  
3. **上线效果**（A/B 测试）  
   - **Long‑form Video Open Rate** ↑ 2.78%  
   - **Long‑form Video View Time** ↑ 19.2%  
   - **Lens Play Time** ↑ 1.76%  
   - **Notification Open Rate** ↑ 0.87%  
   - 以上指标均在 **95% 置信区间** 内显著提升。  

**技术亮点**  
- 将 **UUM** 视为 **辅助特征** 而非替代，使得已有业务模型仍可保持业务专属性。  
- 采用 **层级负采样** 防止跨域稀疏行为导致的梯度噪声。  

---

### 2.4 对话检索的时效提升  
**论文**：《Efficient Conversational Search via Topical Locality in Dense Retrieval》  

**核心贡献**  
1. **Topical Locality 假设**：对话中相邻轮次的查询往往聚焦相同或相近主题。  
2. **方法流程**  
   - **查询嵌入相似度** 计算（利用 **MiniLM‑v2** 产生的 dense 向量），实时 **聚类** 当前对话的查询集合。  
   - 在检索阶段，仅在 **语义相近的文档簇**（Cluster‑wise inverted index）中进行 **向量近似搜索**，大幅削减检索范围。  
3. **实验**：在 **TREC CAsT‑2019 / 2020** 数据集上，对比 **BM25+ColBERT**、**DEAN** 等基线：  
   - **处理速度** 提升 **4.4×**（无损）至 **10.4×**（轻微 0.3% MAP 下降）。  
   - 多轮查询 **Recall@10** 稳定在 **92%** 以上。  

**技术亮点**  
- **动态簇选择**：每轮对话结束后重新计算簇中心，兼顾主题漂移。  
- **向量索引**：使用 **FAISS IVF‑PQ**，在压缩后仍保持高召回。  

---

### 2.5 关键词提取的用户感知评估  
**论文**：《From Precision to Perception: User‑Centred Evaluation of Keyword Extraction Algorithms for Internet‑Scale Contextual Advertising》  

**核心贡献**  
1. **评价缺口**：传统关键词抽取的 **Precision / Recall** 与 **实际广告投放效果** 并不完全关联。  
2. **实验设计**  
   - **三种算法**：**TF‑IDF**、**KeyBERT**、**Llama 2‑7B‑Instruct**（生成式关键词抽取）。  
   - **混合方法**：结合 **量化评分**（自动指标）与 **855 名受访者** 的主观评分，进行 **四轮问卷**（感知相关性、可读性、广告匹配度）。  
3. **关键发现**  
   - **KeyBERT** 在 **用户偏好满意度（Mean Opinion Score）** 上居首，且计算成本仅略高于 TF‑IDF。  
   - **Gold‑standard**（人工标注）关键词获得最高主观评分，但在 **自动指标** 上不一定领先。  
   - 传统 **precision‑focused** 指标与 **用户感知** 存在显著 **负相关（-0.42）**。  

**技术亮点**  
- 提出 **“感知‑效率”二元评估框架**，为广告平台提供 **人机协同** 的关键词选取指南。  

---

### 2.6 RAG 系统向量存储的压缩方案  
**论文**：《Optimization of embeddings storage for RAG systems using quantization and dimensionality reduction techniques》  

**核心贡献**  
1. **存储瓶颈**：RAG 需要保存大规模 **float32** 向量库（往往 TB 级），对成本与响应速度构成制约。  
2. **两条压缩路径**  
   - **量化**：系统性评估 **float16、int8、binary、float8**（IEEE‑754‑2008）四种格式。实验显示 **float8** 在 **4×** 存储压缩下，仅牺牲 **<0.3%** 的检索分数（MTEB 多任务基准）。  
   - **降维**：对比 **PCA、Kernel PCA、UMAP、Random Projection、Autoencoder**。**PCA** 在保持 **召回率** 的前提下，压缩率最高（≈ **2×**）。  
3. **组合方案**：将 **50% 保留率的 PCA** 与 **float8 量化** 结合，实现 **8×** 总压缩，且 **性能下降**（nDCG@10）不超过 **0.5%**，优于单纯 **int8（4×）**。  
4. **可视化方法**：提出 **Performance‑Storage Trade‑off Plot**，帮助工程师在特定硬件约束下快速定位最优配置。  

**技术亮点**  
- **float8** 为新近硬件（如 NVIDIA Hopper）提供的低位浮点格式，在实际 RAG 场景中表现优于传统 **int8**。  
- **PCA+float8** 的组合策略在 **MTEB** 上实现 **SOTA** 压缩/性能平衡。  

---

### 2.7 多槽广告位注意力建模  
**论文**：《AdSight: Scalable and Accurate Quantification of User Attention in Multi‑Slot Sponsored Search》  

**核心贡献**  
1. **注意力预测需求**：SERP（搜索结果页）拥有 **多广告位、多信息块**，传统点击率（CTR）无法捕获 **视觉注意**。  
2. **AdSight 体系**  
   - **数据来源**：用户的 **鼠标轨迹**（移动路径、停留时间），通过前端日志实时采集。  
   - **模型结构**：基于 **Transformer‑Seq2Seq**，Encoder 处理 **轨迹嵌入**（时间序列的 position encoding + speed embedding），Decoder 融入 **slot‑specific 特征**（位置、尺寸、广告类型）。  
   - **两大任务**：① **回归** 预测每个 slot 的 **fixation time & count**；② **分类** 判断该 slot 是否被用户“notice”。  
3. **实验**：在 **Google Search** 与 **Bing** 两套真实 SERP 数据上，分别达成  
   - **回归 MAE** 降低 **27%**；  
   - **分类 F1** 提升 **15%**，超过传统 **Eye‑tracking 估算模型**（需昂贵硬件）30% 以上。  

**技术亮点**  
- **无侵入式**：仅依赖鼠标轨迹，无需额外硬件；  
- **Transformer** 能捕获长程依赖（如用户在页面上多次返回），提升注意力预测的时序一致性。  

---

### 2.8 学习稀疏检索的推理免除（Li‑LSR）  
**论文**：《Effective Inference‑Free Retrieval for Learned Sparse Representations》  

**核心贡献**  
1. **瓶颈定位**：在 **Learned Sparse Retrieval (LSR)** 中，**查询编码**（将查询转成稀疏向量）的时延已成为整体检索的主要瓶颈。  
2. **Li‑LSR 框架**  
   - 在训练阶段直接学习 **
