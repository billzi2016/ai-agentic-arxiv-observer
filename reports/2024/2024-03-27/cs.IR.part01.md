# 2024-03-27 · cs.IR · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑03‑27 cs.IR 研究动态报告（第 1 部分，19 篇论文）**  
*信息检索（IR）与推荐系统*  

---

## 一、热点方向概览

| 方向 | 代表性论文（编号） | 关注点 |
|------|-------------------|--------|
| **两塔（Two‑Tower）推荐模型的训练策略** | ①、⑩、⑁ | 梯度更新、参数高效、消息传递机制 |
| **Cold‑Start / OOV（Out‑of‑Vocabulary）处理** | ③、⑤、⑥、⑇、⑁1 | 用户/物品特征利用、情境感知、常识图谱、LLM 发现隐式关系 |
| **跨模态 & 边缘场景推荐** | ④、⑫、⑬、⑭、⑧、⑉ | NFT、行为驱动电商、可持续旅游、对话可推荐性、法律案例检索、诱饵效应 |
| **大模型（Transformer / Mamba / LLM）在 IR / 推荐中的应用** | ②、⑥、⑇、⑁8、⑁9、⑁6、⑁0、⑁5、⑁4 | 替代 Attention、常识增强、潜在关系抽取、生成式推荐、规模律 |
| **评估方法与系统鲁棒性** | ⑨、⑁6、⑁7、⑁16、⑁17、⑁19 | DEJA‑VU 指标、法律检索评估、消息传递理论阐释、可伸缩性分析 |
| **参数/存储效率** | ①、⑩、⑁0、⑁9 | 单次反向传播、轻量嵌入、测试时聚合、去除冗余梯度 |

> **科研趋势**：在推荐系统中，“**从纯粹的协同过滤向多模态、情境感知、常识与大模型融合**”的趋势愈发明显；在信息检索中，**模型规模律的系统化研究**与**偏见/鲁棒性评估**正得到更多关注。

---

## 二、代表性工作与核心贡献（按技术路线分组）

### 1. 两塔（Two‑Tower）推荐模型与梯度更新创新

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验与效果 |
|------|----------|----------|----------|-------------|
| **①** | *One Backpropagation in Two Tower Recommendation Models* | 首次挑战两塔模型“用户‑物品对称训练”的隐式假设，提出 **单次反向传播**（只对物品塔反向，用户塔采用 **移动聚合更新**）。 | 1）保持物品塔梯度完整；2）用户塔通过 epoch‑级聚合避免梯度计算；3）其它三大模块采用最直接实现，凸显改进点。 | 在四个公开数据集上实现 **推荐性能提升 + 计算开销显著下降**，超过所有已公开 SOTA。 |
| **⑩** | *Lightweight Embeddings for Graph Collaborative Filtering* | 针对 GNN‑based CF 的 **参数冗余**，提出 **元嵌入 + 可学习分配矩阵**（Assignment Matrix）方案。 | 通过 **语义相似约束** 与矩阵伪逆求闭式解，实现 **元嵌入与分配交替更新**；稀疏化保证存储几乎无增量。 | 在三大基准数据集上实现 **最小模型体积‑性能折中**，相较 SOTA 提升 1%–4% 召回率，同时显著压缩参数。 |
| **⑁** | *RankMamba: Benchmarking Mamba's Document Ranking Performance in the Era of Transformers* | 将 **Mamba（基于状态空间模型）** 引入文档排序任务，首次系统评测其在 **查询‑文档交互** 场景下的表现。 | 1）保持查询‑文档序列输入；2）对比 **Flash Attention** 与 **Multi‑query Attention** 的高效 Transformer。 | **性能竞争**（与同等训练配置的 Transformer 相当），但 **训练吞吐率低于 Flash‑Attention 实现**；代码已开源。|

### 2. OOV（Cold‑Start）与特征驱动的推荐改进

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验与效果 |
|------|----------|----------|----------|-------------|
| **③** | *Improving Out-of-Vocabulary Handling in Recommendation Systems* | 系统化 **9 种 OOV 嵌入** 方法，基于 **特征相似性 + LSH**（局部敏感哈希），提供 **即插即用** 的插件化方案。 | 方法不破坏原有 **transductive** 性能，且在 **inductive** 场景显著提升。 | 在 5 种模型 × 4 数据集（含百百万日活社交平台生产数据）上，最佳方法 **比行业基线提升 3.74%**；代码公开。 |
| **⑤** | *A Situation-aware Enhancer for Personalized Recommendation* | 把 **情境（时间、地点、环境）** 视为 **先决条件**，提出 **SARE**（可插拔情境增强模块）。 | - **Personalized Situation Fusion (PSF)**：学习用户对情境的感知；<br>- **User‑Conditioned Preference Encoder (UCPE)**：情境对偏好的影响建模。 | 在 2 大真实数据集上覆盖 7 种推荐骨干，整体 **提升显著**，超越已有情境感知基线。 |
| **⑥** | *Common Sense Enhanced Knowledge‑based Recommendation with Large Language Model* | 将 **常识**（通过 LLM 获得）注入 **元数据知识图**，提出 **CSRec** 框架。 | 采用 **互信息最大化** 的 **知识融合**，弥补属性/共买关系的局限；兼容任意 KG‑based 推荐模型。 | 在公开数据集上显著提升基线 KG‑推荐性能。 |
| **⑇** | *Sequential Recommendation with Latent Relations based on Large Language Model* | 用 **LLM** 自动发现 **潜在关系（Latent Relations）**，并通过 **离散状态 VAE (DVAE)** 编码。 | 1）LLM 生成 **语言知识表示**；2）自监督 **关系发现任务** 与推荐任务联合训练。 | 在多数据集上验证，加入潜在关系后 **显著提升** 现有关系感知序列推荐模型的效果；分析证实潜在关系的可靠性。 |
| **⑁8** | *DELTA: Pre‑train a Discriminative Encoder for Legal Case Retrieval via Structural Word Alignment* | 为法律案例检索设计 **结构化词对齐** 的 **Discriminative Encoder**，聚焦 **关键事实** 而非整体语义相似。 | - **浅层解码器** 创建信息瓶颈提升表示；<br>- **深层解码器** 实现结构翻译，实现关键事实定位。 | 在公开法律检索基准上 **超越 SOTA**，展示对长文本、噪声信息的鲁棒性。 |
| **⑁9** | *Decoy Effect In Search Interaction: Understanding User Behavior and Measuring System Vulnerability* | 首次系统化 **Decoy（诱饵）效应** 在搜索交互中的影响，提出 **DEJA‑VU** 指标衡量系统对该认知偏差的脆弱度。 | 通过多数据集日志分析，发现 **任务难度**、**用户知识水平** 对诱饵效应的调节作用。 | DEJA‑VU 在不同检索任务上表现差异，为 **偏见感知评价** 提供新工具。 |

### 3. 跨模态、场景化与可持续推荐

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验与效果 |
|------|----------|----------|----------|-------------|
| **④** | *A Recommender System for NFT Collectibles with Item Feature* | 首个 **NFT** 推荐系统，引入 **图结构 + 多模态特征**（图像、文本、价格）。 | 基于 **图神经网络** 生成 **节点嵌入**，融合 **侧信息**（image/text/price）。 | 使用全部侧信息后 **显著超越** 各类基线，证明多模态在 NFT 场景的重要性。 |
| **⑫** | *A Novel Behavior‑Based Recommendation System for E‑commerce* | 利用 **浏览、点击等自然行为** 替代传统评分，提出 **基于商品类目聚类的无监督聚类**。 | - 主动用户 **聚类 → 邻域确定 → 计算产品声誉 → 推荐**；<br>- 通过类目聚类提升行为模式捕获。 | 在阿里巴巴行为数据集上 **显著优于** 传统基准，验证行为驱动推荐的有效性。 |
| **⑬** | *Modeling Sustainable City Trips: Integrating CO₂e Emissions, Popularity, and Seasonality into Tourism Recommender Systems* | 将 **碳排放、目的地热度、季节性需求** 融入 **城市旅游推荐**，构建 **综合可持续性指标**。 | - 使用 **TripAdvisor、Google Trends** 计算热度；<br>- 采用 **TourMIS、Airbnb** 数据建季节需求指数。<br>- 通过用户调研获得指标权重。 | 实验展示系统能够在 **可持续性与用户偏好之间** 做出平衡，为 **绿色旅游** 提供技术支撑。 |
| **⑭** | *To Recommend or Not: Recommendability Identification in Conversations with Pre‑trained Language Models* | 引入 **“Recommendability”** 概念，即 **是否应在当前对话中提供推荐**，并构建对应 **数据集**。 | - 评估 **zero‑shot PLM**、**Fine‑tune**、**Soft‑prompt** 三种路径；<br>- 结果显示仅使用 PLM 零样本表现不足，微调或软提示可达传统分类水平。 | 首次系统化 **对话式推荐的前置判定**，为未来 **对话系统中防打扰** 提供方案。 |
| **⑧** | *Content‑Based Collaborative Generation for Recommender Systems* | 提出 **ColaRec**：基于 **Seq2Seq** 生成 **推荐项唯一标识符（GID）**，实现内容与协同信号统一。 | - 将 **预训练 CF 模型的 GID** 作为目标序列；<br>- **内容聚合** 形成用户表示；<br>- **对齐任务 + 对比损失** 保证语义一致。 | 在四大基准上 **显著优于** 传统生成式推荐，验证 “生成‑标识符” 思路可行。 |
| **⑭** | *IDGenRec: LLM‑RecSys Alignment with Textual ID Learning* | 解决 **生成式推荐中 ID 表示** 过长、难以对齐的问题，提出 **文本化 ID（Textual ID）** 生成器 **IDGen**。 | - 通过 **LLM + 文本 ID 生成器** 同时训练；<br>- 实现 **跨平台、平台无关** 的 ID 表示；<br>- 零样本 **foundation model** 在 6 个未见数据集上表现与有监督模型相当。 | 实验显示 **Zero‑shot** 能力显著，预示 **通用生成式推荐模型** 的可行路径。 |
| **⑭** | *To Recommend or Not*（已列） | 见上表。 |

### 4. 大模型、注意力替代与规模律

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验与效果 |
|------|----------|----------|----------|-------------|
| **②** | *RankMamba*（已列） | 评估 **Mamba** 在文档排序中的竞争力。 | 通过 **相同训练配方** 对比；指出 **训练吞吐** 仍是瓶颈。 | 结果表明 **Mamba 可达 Transformer 水平**，但需要更高效实现。 |
| **⑁6** | *Scaling Laws For Dense Retrieval* | 首次在 **稠密检索** 任务上系统化 **模型规模律**，提出 **对比对数似然** 作为评估指标。 | 大规模实验覆盖 **模型参数**、**标注数据量** 两维，验证 **幂律**；研究 **数据增强** 与 **标注质量** 对规模律的调制。 | 为 **资源分配**（模型 vs 数据）提供理论依据，帮助制定成本‑效益最优策略。 |
| **⑁9** | *How Does Message Passing Improve Collaborative Filtering?* | 从 **前向信息传递** 与 **反向梯度传播** 两方面解释 **消息传递** 提升 CF 效果的根本原因。 | - 实证显示 **前向邻居特征** 主导提升；<br>- **低度节点** 获益更大。<br>- 提出 **Test‑time Aggregation (TAG‑CF)**：仅在推理时一次消息传递，无额外训练开销。 | 在 6 大数据集上 **提升 31.7%‑39.2%**（冷启动用户/全部用户），展示 **推理阶段图增强** 的巨大潜力。 |

### 5. 评估方法、系统鲁棒性与法律检索

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验与效果 |
|------|----------|----------|----------|-------------|
| **⑉** | *Decoy Effect In Search Interaction*（已列） | 引入 **DEJA‑VU** 指标，量化搜索系统对诱饵影响的脆弱度。 | 通过点击率、浏览时长、感知有用性等多维度行为日志分析。 | 发现 **任务易度** 与 **用户知识** 对诱饵效应的调节作用，为 **偏见感知评测** 提供新视角。 |
| **⑁7** | *High Recall, Small Data: The Challenges of Within‑System Evaluation in a Live Legal Search System* | 通过 **线上日志 + 用户实验** 阐述 **法律 IR** 中常规评估（test‑collection、A/B）面临的 **数据稀缺、评估偏差**。 | 探讨 **成本‑基准评估** 等非常规方法的潜在价值。 | 为 **法律检索系统** 的持续评估提供实践经验与研究方向。 |
| **⑁8** | *DELTA*（已列） | 引入 **结构化词对齐** 与 **信息瓶颈解码器**，提升法律案例检索的 **判别能力**。 | 通过 **关键事实对齐** 强化嵌入空间。 | 在公开基准上 **显著超越** 现有方法，验证了“**从语义到事实**”的检索思路。 |
| **⑁6** | *Scaling Laws For Dense Retrieval*（已列） | 系统化 **模型规模‑数据规模** 的幂律关系，为稠密检索的 **资源规划** 提供定量依据。 | 采用 **对比对数似然** 评估，兼顾 **数据增强** 效果。 | 实验表明 **幂律** 可靠，且可以依据 **预算** 预测最佳模型/数据配置。 |

---

## 三、创新方法深度解析（适合非专业读者的科普说明）

1. **单次反向传播（One Backpropagation）**  
   - 传统两塔模型在每次训练中
