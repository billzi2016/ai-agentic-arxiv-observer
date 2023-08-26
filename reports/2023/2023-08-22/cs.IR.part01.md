# 2023-08-22 · cs.IR · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑08‑22 cs.IR 论文动态报告**  
（共 9 篇论文，全部聚焦于推荐系统与信息检索的最新方法、理论与评估）

---

## 1️⃣ 当日热点方向概览  

| 方向 | 关键论文（序号） | 主要驱动因素 |
|------|----------------|-------------|
| **推荐模型的表达能力与理论分析** | ① | 需要统一、细粒度的 “expressiveness” 度量，以解释为何 GNN 能显著提升推荐精度。 |
| **大语言模型 (LLM) 与检索结合的终身学习** | ②、⑧ | LLM 本身擅长语言理解，但在长序列行为捕获与数据漂移下的适应仍不足；检索与记忆机制被引入以实现 “零‑shot / few‑shot” 推荐与持续更新。 |
| **强化学习 (RL) 在交互/连续推荐中的定位** | ③、⑥ | RL 号称能直接最大化累计奖励，却在公开数据集上表现不佳，促使研究者思考离线 RL 与基准评估的可靠性。 |
| **多模态、预训练与对齐技术** | ④、⑦ | 利用图片、文本、属性等多源信息预训练统一表示，提升稀疏/冷启动场景的迁移能力与检索效果。 |
| **公平性与偏差消除** | ⑤ | “Popularity bias” 仍是推荐系统的长期痛点，测试时对嵌入向量归一化提供了简单而强大的缓解手段。 |
| **不变学习与因果干扰抑制** | ⑨ | 在序列推荐中辨识并去除 “spurious” 关联，提高模型对真实兴趣的捕获。 |
| **系统评估与基准建设** | ③、⑥ | 对交互式推荐的评测数据进行严谨审视，提出了加入 “greedy baseline” 与离线 RL 评估的必要性。 |

> **核心共性**：所有工作都在“**如何更好地从稀疏、噪声或随时间演变的数据中学习可靠的用户兴趣**”这一核心难题上展开。技术手段从 **图神经网络、Transformer、对比学习、检索增强、离线 RL、表示正则化** 等多元化路径展开，却始终围绕 **表达能力、适应性、可解释性与公平性** 四大评价维度。

---

## 2️⃣ 代表性工作细分（按方向展开）

### 2.1 推荐模型的表达能力  
**Paper ① – “How Expressive are Graph Neural Networks in Recommendation?”**  

- **核心贡献**  
  1. **三层次表达度量**：从传统的 **graph‑isomorphism**（图级）→**node‑automorphism**（节点级）→**topological‑closeness**（连边级）逐级细化。后者直接度量两节点在图中的结构距离，最贴合推荐任务「预测用户与物品的亲近度」。  
  2. **学习‑无 GNN（Learning‑less GNN）**：基于理论推导的极限模型，在 **topological closeness** 上可达到最优，且可经微调兼顾 **node‑level** 指标。  
  3. **系统实验**：在公开推荐图数据集上（如 Amazon、Yelp）与多种最先进 GNN（NGCF、LightGCN、PinSage 等）对比，证实新度量能够更好解释模型的实际推荐表现。  

- **方法亮点**  
  - 用 **topological closeness** 替代单纯的 **WL‑test** 判别，提供更细致的“结构距离”概念。  
  - 代码公开（https://github.com/HKUDS/GTE），便于后续复现与度量扩展。  

- **对非专业读者的科普**：简言之，作者像是给 GNN 推荐系统配了一个“尺子”，可以量化模型到底能多精细地辨别用户与商品之间的“远近”。这让我们不再只能说 “GNN 好”，还能说 “在这个层面上，它已经达到了极限”。  

---

### 2.2 大语言模型 + 检索的终身学习  
**Paper ② – “ReLLa: Retrieval‑enhanced Large Language Models for Lifelong Sequential Behavior Comprehension in Recommendation”**  

- **核心贡献**  
  1. **提出 “lifelong sequential behavior incomprehension”**：即使 LLM 的上下文窗口足够长，也难以直接从长序列中捕获关键用户行为信号。  
  2. **两大模块**：  
     - **Semantic User Behavior Retrieval (SUBR)**：在测试阶段检索与用户历史最相似的子序列，降低 LLM 必须处理的噪声。  
     - **Retrieval‑enhanced Instruction Tuning (ReiT)**：在少量标注样本（≤10%）的情况下，利用 SUBR 产生的增强样本进行指令微调，使 LLM 在训练阶段也受益于检索。  
  3. **实验**：在三大公开数据集（MovieLens‑1M、Amazon‑Books、Steam）上，少样本的 **ReLLa** 超越了全数据训练的传统点击率模型（DCNv2、DIN、SIM）。  

- **方法亮点**  
  - **检索‑增强**：把检索系统当作“记忆扩充器”，让 LLM 只需关注高质量子序列。  
  - **零‑shot与少‑shot统一框架**，展示了 LLM 在推荐场景的极高数据效率。  

- **对非专业读者的科普**：想象你在阅读一本长篇小说时，先让系统帮你挑出最关键的章节再交给大语言模型解读，这样模型就能用更少的文字抓住故事核心。这正是 ReLLa 的思路。  

---

**Paper ⑧ – “L²R: Lifelong Learning for First‑stage Retrieval with Backward‑Compatible Representations”**  

- **核心贡献**  
  1. **任务正式化**：在文档集合持续增长且新文档缺少标注的真实检索场景下，提出 **lifelong learning** 目标。  
  2. **两大技术**：  
     - **多样化 Support Negatives**：在记忆库中挑选覆盖新旧分布的负例，以提升模型对漂移的适应。  
     - **Ranking Alignment (RA)**：通过约束新旧向量排序保持一致，实现 **向后兼容（backward‑compatible）**——无需每次重新编码全部旧文档，显著降低索引重建成本。  
  3. **基准构建**：从 LoTTE 与 Multi‑CPR 数据集抽取时间切片，模拟真实的分布漂移。实验表明 **L²R** 在保持或提升检索精度的同时，减少了约 **70%** 的索引重构开销。  

- **方法亮点**  
  - **记忆机制** + **兼容表示** 双重设计，兼顾 **适应性** 与 **效率**。  
  - 代码与数据公开（GitHub 链接在论文中），可直接用于工业检索系统的增量升级。  

- **科普**：想象搜索引擎每天都有新网页加入，传统做法是重新给所有网页重新算向量再建索引，成本极高。L²R 让新模型学会“说同样的话”，老向量仍然有效，只有新网页需要重新编码。  

---

### 2.3 强化学习在交互式推荐中的定位与离线化  
**Paper ③ – “Towards Validating Long‑Term User Feedbacks in Interactive Recommendation Systems”**  

- **核心发现**  
  1. **Greedy baseline（单步最大奖励模型）** 在公开评测数据上始终优于多数 RL‑based 方法。  
  2. **提升长期奖励权重** 会导致累计奖励下降——说明数据本身并未体现显著的长期依赖。  
  3. **结论**：公开的评论/评分数据缺少真实的“延迟反馈”（如停留时间、生命周期价值），因此不适合作为评估长远用户价值的基准。  

- **实用建议**  
  - 在使用 RL 评测 IRS 时，务必加入 **greedy baseline** 作为对照。  
  - 需要构建或采集 **包含长时延反馈** 的数据集（如真实在线日志）来真实检验 RL 的优势。  

**Paper ⑥ – “On the Opportunities and Challenges of Offline Reinforcement Learning for Recommender Systems”**（综述）  

- **覆盖内容**  
  - 从 **offline RL** 的基本框架（批量数据学习、行为政策估计）到 **推荐系统** 中的特定难点（稀疏奖励、离线数据偏差、探索‑利用权衡）。  
  - 梳理了现有 **batch‑constrained Q‑learning、BCQ、CQL** 等算法的适配情况。  
  - 强调 **离线 RL** 与大规模 **日志数据** 的天然契合，但也指出 **估计偏差、分布外风险** 为主要挑战。  

- **趋势提示**  
  - 未来工作将围绕 **价值函数正则化、逆向建模（inverse propensity weighting）** 以及 **安全策略更新** 展开，以实现可在真实业务线上直接部署的离线 RL 推荐。  

---

### 2️⃣4️⃣ 多模态与对齐的预训练技术  

**Paper ④ – “MISSRec: Pre‑training and Transferring Multi‑modal Interest‑aware Sequence Representation for Recommendation”**  

- **核心框架**  
  - **用户端**：Transformer 编码器‑解码器架构。编码器捕获 **序列级多模态兴趣**（文字、图片、音频等），解码器为 **兴趣感知的解码**，显式建模 **item‑modality‑interest** 关系。  
  - **候选项端**：**Dynamic Fusion Module** 动态融合多模态特征，使得到的 item 表示能够自适应当前用户的兴趣分布。  
  - **预训练目标**：对比学习（contrastive）在 **跨模态** 与 **序列层次** 上进行，随后在目标业务上 **高效微调**。  

- **实验结果**  
  - 在公开的 **Amazon‑Books**、**MIND**（新闻）等数据集上，迁移后的模型在 **冷启动** 与 **稀疏 ID** 场景下均显著提升（相对提升 5‑12%）。  

- **亮点**：把 **多模态信息** 变成“兴趣标签”，并在预训练阶段就让模型学会在不同模态之间对齐，解决了传统 ID‑only 方法在冷启动时的“盲目”。  

**Paper ⑦ – “Pre‑training with Aspect‑Content Text Mutual Prediction for Multi‑Aspect Dense Retrieval”**  

- **核心思路**  
  - 将 **aspect（属性）** 信息直接作为 **自然语言文本** 输入，而非离散的 **value‑ID**。  
  - 通过 **Mutual Prediction** 目标：让模型能够从 **item 内容** 预测对应的 **aspect 文本**，反之亦然，从而抓住属性之间的语义相似性。  
  - 与传统的 **MLM**（在拼接字符串上做掩码）不同，互预测更有针对性，学习到的 **aspect embedding** 更具区分力。  

- **实验**  
  - 在 **商品搜索** 与 **小程序搜索** 两个真实数据集上，模型在 **Recall@10 / MRR** 上均超过使用 **class‑ID** 方式的基线 3‑6%。  

- **意义**：体现了 **文本化属性** 能够让 PLM 天然捕捉属性之间的语义关联，为多属性检索提供了更清晰的语言桥梁。  

---

### 2️⃣5️⃣ 偏差消除技术  

**Paper ⑤ – “Test Time Embedding Normalization for Popularity Bias Mitigation”**  

- **关键技巧**：在 **推理阶段** 对 **item embedding** 进行 **L2‑norm**（或更通用的归一化），从而削弱向量模长与 **popularity** 的相关性。  
- **配合**：与 **sampled softmax loss** 共同使用，能够在不改动训练过程的前提下显著降低热门物品的过度曝光。  
- **实验发现**：在 **MovieLens‑20M** 与 **Amazon‑Electronics** 上，归一化后 **Gini 系数**（衡量流行度偏差）下降约 **30%**，而 **HR@10** 与 **NDCG@10** 仍保持或略有提升。  
- **分析**：作者进一步指出 **angular similarity**（余弦）比向量模长更能反映用户真实偏好，从而解释了归一化产生的去偏效果。  

- **科普**：可以把向量看成箭头，热门物品的箭头往往更长（更容易被选中），把所有箭头统一长度后，选择主要看方向而非长度，天然抑制了“只看热度”的倾向。  

---

### 2️⃣6️⃣ 稳健/不变学习  

**Paper ⑨ – “Invariant representation learning for sequential recommendation”**  

- **问题定位**：在序列推荐中，**spurious correlations**（如因时间段、外部活动导致的偶然共现）会误导模型，使其学习到的兴趣表示不具备因果稳健性。  
- **方法**：提出 **Irl4Rec**，在训练时引入 **invariant risk minimization (IRM)** 思想：  
  1. **环境划分**：将数据划分为若干 “environment” （如不同时间段、用户群体）。  
  2. **目标函数**：在每个环境上最大化预测性能的同时，最小化 **spurious‑variable 与 adjustment‑variable** 之间的相互信息，迫使模型捕获 **环境不变的兴趣信号**。  

- **实验**：在 **Amazon‑Beauty** 与 **Steam** 数据集上，Irl4Rec 对比 **SASRec、BERT4Rec、GRU4Rec** 的 **HR@5 / NDCG@5** 提升 4‑7%。消融实验显示去除不变学习项后，模型对随机噪声的敏感度显著上升。  

- **解释**：相当于在教模型“只看真正决定用户是否点击的因素”，不被季节促销等偶然因素干扰。  

---

## 3️⃣ 新颖方法亮点汇总（跨论文对比）  

| 方法 | 创新点 | 适用场景 | 关键实验表现 |
|------|--------|----------|---------------|
| **Topological‑Closeness Metric (①)** | 从 **结构距离** 视角重新定义 GNN 表达力 | 推荐图学习、解释模型能力 | 与多种
