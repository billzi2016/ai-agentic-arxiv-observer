# 2023-11-06 · cs.IR · Part 1/1

> 论文数：7 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑11‑06 计算机信息检索（cs.IR）每日研究动态报告  

**类别**：Information Retrieval（cs.IR）  
**篇数**：7 篇（第 1/1 部分）  

---

## 一、热点方向概览  

| 方向 | 关键技术 | 代表性论文 |
|------|----------|------------|
| **序列/会话推荐** | 自适应全局协同图、层次化图神经网络、对比学习、个性化相对位置编码 | APGL4SR、CM‑GNN |
| **检索（第一阶段）** | Mixture‑of‑Experts（MoE）竞争学习、生成式检索、词表索引学习 | CAME、GLEN |
| **协同过滤 & 图学习** | 稀疏图学习、图信号处理、k‑NN 改进 | “Improving Collaborative Filtering Recommendation via Graph Learning” |
| **隐私保护生成数据** | Score‑based Diffusion、合成数据替代/增强 | Multi‑Resolution Diffusion for Privacy‑Sensitive Recommender Systems |
| **负采样自动化（AutoML）** | 负采样与模型/数据匹配、loss‑to‑instance 近似、自动搜索 | Towards Automated Negative Sampling in Implicit Recommendation |

> **整体趋势**：在推荐与检索任务中，**图结构建模**（全局协同图、稀疏图、层次图）仍是提升表示质量的核心；与此同时 **自监督/对比学习** 与 **Mixture‑of‑Experts** 等多专家机制被用来捕获多模态、跨实例的多样化匹配模式；**生成式模型**（尤其是 Diffusion）正向隐私保护与数据增强方向渗透；最后，**AutoML 思想**（负采样自动选择）开始进入隐式推荐的优化路径。

---

## 二、代表性工作详解  

### 1. APGL4SR: Adaptive and Personalized Graph Learning for Sequential Recommendation  
- **核心贡献**  
  - 提出 **自适应全局协同图**（adaptive global graph）在 **自监督** 方式下学习，捕获所有物品之间的协同关系。  
  - 引入 **相对位置编码**（relative positional encoding）实现 **个性化的全局关联**：对每个用户的会话，依据全局图的局部结构生成专属的位置信息。  
  - 采用 **SVD 加速器** 大幅降低全局图的计算复杂度。  
  - 通过 **多任务学习框架**（multi‑task learning）同步优化序列建模、图学习与指标预测，使各模块相互强化。  
- **实验与效果**  
  - 在多个公开序列推荐基准上，APGL4SR 超越所有对照模型（包括最新的 Transformer、GRU、GNN 系列） **显著提升**（具体提升幅度在论文中给出）。  
  - 代码已开源，便于后续复现与二次开发。  

> **科普解读**：传统序列推荐只看用户最近一次点击的顺序，却忽略了全站所有商品之间的“共买”关系。APGL4SR 先让模型自己发现这些全局关系，再把它们“个人化”地注入每个用户的序列中，从而让推荐更精准、计算更高效。  

---

### 2. CAME: Competitively Learning a Mixture‑of‑Experts Model for First‑stage Retrieval  
- **核心贡献**  
  - 构建 **Mixture‑of‑Experts（MoE）检索框架**，底层共享语义编码，上层使用结构各异的 **检索专家**（如 BM25‑style、dense‑retrieval‑style、cross‑encoder‑style 等）。  
  - **竞争学习机制** 两阶段：  
    1. **标准化学习阶段**：所有专家均等接受训练，确保每个专家都有基本的匹配能力。  
    2. **专化学习阶段**：对每个训练样本，专家依据 **表现奖励**（reward）进行竞争，表现好的专家将获得更大更新，逐步形成对特定查询/文档模式的专长。  
- **实验与效果**  
  - 在 **MS‑MARCO、TREC‑DL、BEIR** 等三大检索基准上，CAME 超越所有单一模型与传统集成方法，检索 **Recall@100** 与 **MRR** 皆获得显著提升。  

> **科普解读**：想象有多个“检索老师”，每个人擅长不同的题型（短句匹配、语义匹配等）。CAME 让这些老师先学一遍基础课，再在真实题目里竞争，表现好的老师会得到更多练习，从而形成“专科”优势，整体检索效果更好。  

---

### 3. CM‑GNN: Contrastive Multi‑Level Graph Neural Networks for Session‑based Recommendation  
- **核心贡献**  
  - **三层图神经网络**：  
    - **本地‑GCN（L‑GCN）**：仅在当前会话内部构图，捕获短程转移。  
    - **全局‑GCN（G‑GCN）**：在所有会话的统一图上操作，学习跨会话的配对关系。  
    - **高阶‑GCN（H‑GCN）**：使用 **超图（hypergraph）** 结构捕获多项物品之间的高阶共现。  
  - **注意力融合模块**：将 L‑GCN 与 G‑GCN 输出的物品向量加权融合，形成 **对偶关系（pairwise）** 会话表示。  
  - **对比学习**：将融合得到的会话表示与 H‑GCN 的平均池化表示通过 **Mutual Information Maximization** 对齐，强化高阶信息对会话的贡献。  
- **实验与效果**  
  - 在 **Diginetica、Gowalla、Nowplaying** 等常用会话推荐数据集上，CM‑GNN 在 **HR@10** 与 **MRR@10** 上均领先最先进基线 3%~7%。  

> **科普解读**：会话推荐往往只有几条点击记录，信息很稀。CM‑GNN 不仅看当前会话，还把所有会话拼成“大网络”，甚至用“超边”捕捉三件商品一起出现的模式，再通过对比学习让这些不同层次的知识相互补足，推荐更稳健。  

---

### 4. GLEN: Generative Retrieval via Lexical Index Learning  
- **核心贡献**  
  - **动态词汇标识符学习**（dynamic lexical identifier）：采用两阶段 **索引学习**（index learning）策略，使生成模型在训练时能够学习到与文档内容对应的、易于记忆的词汇标识。  
  - **碰撞‑免费推理**（collision‑free inference）：在预测阶段直接使用 **标识符权重** 排序文档，无需额外检索结构或后处理。  
  - 解决了 **预训练语言模型知识与文档标识符之间的语义鸿沟** 与 **训练‑推理分布差异** 两大瓶颈。  
- **实验与效果**  
  - 在 **NQ‑320k、MS‑MARCO、BEIR** 等多任务检索基准上，GLEN 达到或超过现有最先进生成式检索模型（如 GENRE、PUT） 的表现，尤其在 **zero‑shot** 与 **跨域** 场景中优势明显。  

> **科普解读**：传统检索需要倒排索引或向量索引，而生成式检索直接让模型“写出”文档的编号。GLEN 教模型先学会用一组“专属单词”代表文档，再在查询时直接输出这些单词，省去搭建索引的步骤，既快又省资源。  

---

### 5. Improving Collaborative Filtering Recommendation via Graph Learning  
- **核心贡献**  
  - 将 **图信号处理（Graph Signal Processing, GSP）** 引入 **k‑NN 协同过滤**，学习 **稀疏而高质量的协同图**，在保持或提升推荐精度的前提下大幅降低图的密度。  
  - 通过 **稀疏化约束** 与 **谱平滑**（spectral smoothing） 兼顾 **邻居一致性** 与 **计算效率**，克服传统 k‑NN 对密集图的高计算成本。  
- **实验与效果**  
  - 在多个公开协同过滤数据集（如 **MovieLens、Amazon**）上，使用极稀疏图（稀疏率 < 5%）仍能获得 **与原始密集 k‑NN 相当的 Recall 与 NDCG**，且推理速度提升数倍。  

> **科普解读**：协同过滤像是“找相似朋友”。如果每个人都和几千个人连线，计算会非常慢。作者用信号处理的技巧挑出最关键的“朋友”，让网络既轻量又仍然能精准推荐。  

---

### 6. Multi‑Resolution Diffusion for Privacy‑Sensitive Recommender Systems  
- **核心贡献**  
  - 提出 **Score‑based Diffusion Recommendation Module（SDRM）**：利用扩散模型的 **多分辨率（multi‑resolution）噪声预测** 能力，学习真实用户行为的概率分布。  
  - 通过 **合成数据生成**（synthetic data generation）实现两大功能：  
    1. **隐私保护**：用合成数据完全替代真实日志，避免泄露用户行为。  
    2. **数据增强**：在稀疏场景下补充额外交互，提升模型鲁棒性。  
  - 与 **GAN、VAE、其他扩散模型** 对比，SDRM 在 **Recall@k** 与 **NDCG@k** 上平均提升 **4.30% / 4.65%**。  
- **实验与效果**  
  - 在 **MovieLens‑1M、Amazon‑Books、Last.fm** 等真实推荐数据集上，使用 SDRM 合成的数据训练的推荐模型在原始数据上达到了相近或更好的表现，且满足 **差分隐私**（DP）等隐私约束。  

> **科普解读**：想象把用户的点击记录“画成画”。扩散模型能在噪声中还原出逼真的画作——即合成的用户行为。这样既能让推荐系统继续学习，又不会让真实用户信息泄露。  

---

### 7. Towards Automated Negative Sampling in Implicit Recommendation  
- **核心贡献**  
  - **假设**：负采样策略应当与 **模型容量** 与 **数据统计特性** 匹配，否则会导致性能下降。  
  - **AutoSample 框架**：  
    - **Loss‑to‑Instance Approximation**：将“挑选负采样器”任务转化为 **加权求和学习**，在训练过程中直接学习每种负采样器的贡献权重，实现端到端优化。  
    - **自适应搜索算法**：在负采样器空间进行 **高效遍历**，并结合 **初始化策略**（类似 curriculum learning）加速收敛，显著降低搜索成本。  
  - 在 **四个基准数据集**（如 **Pinterest, Yelp, Amazon, MovieLens**）上，结合 **三种推荐模型**（MF, LightGCN, NGCF）进行实验，AutoSample 在 **HR@10** 与 **NDCG@10** 上均优于手工挑选的最佳负采样器 2%‑5%。  

> **科普解读**：在隐式推荐中，“没有点击”并不一定是负反馈。传统做法随意挑负样本，但不同数据和模型需要不同的挑选方式。AutoSample 像是“自动调味师”，根据菜谱（数据）和厨具（模型）自动挑选最合适的盐巴（负样本），让模型更好吃（效果更佳）。  

---

## 三、新颖方法与技术亮点  

| 论文 | 新颖点 | 与已有工作的区别 |
|------|--------|-------------------|
| **APGL4SR** | **自适应全局协同图 + 个人化相对位置编码**；SVD 加速；多任务统一优化 | 以往序列推荐仅基于序列内部，或使用预定义全局图，缺乏 adaptivity 与 personalization。 |
| **CAME** | **竞争学习的 MoE 两阶段**（标准化→专化） | 传统 MoE 在检索中多为平均或加权融合，未引入竞争奖励机制。 |
| **CM‑GNN** | **三层图（本地/全局/高阶） + 对比学习桥接** | 仅使用单层 Session‑GCN 或全局图，未同时捕捉高阶超边信息并通过对比统一。 |
| **GLEN** | **动态词汇标识符学习 + 碰撞免费推理** | 生成检索往往固定标识符或使用外部词表，导致语义不匹配；GLEN 端到端学习标识，推理无需额外排序。 |
| **Graph‑Learning CF** | **GSP‑驱动稀疏图学习**，显式控制稀疏度 | 传统 k‑NN 只能通过阈值硬剪枝，难以保持谱属性；此法兼顾结构质量与稀疏性。 |
| **SDRM** | **多分辨率 Score‑based Diffusion** 用于合成推荐数据 | 过去合成数据主要使用 GAN/VAE，难以捕捉高维稀疏交互；扩散模型在生成质量与覆盖度上更优。 |
| **AutoSample** | **loss‑to‑instance 转换 + 自适应搜索**，实现负采样器的 AutoML | 负采样通常为固定策略或手工调参，AutoSample 通过学习权重实现动态选择。 |

---

## 四、值得关注的研究趋势  

1. **全局协同信息的自适应学习**  
   - APGL4SR 与图学习 CF 均表明，**从局部用户行为向全局物品协同图迁移**是提升推荐表征的关键。自适应（根据数据动态生成）与稀疏化（提升效率）将是未来图‑基推荐的主流方向。  

2. **多专家竞争机制**  
   - CAME 的竞争学习展示了 **专家模型在检索中的专化进化**。随着检索任务多模态化（文本、图像、语音），基于竞争或强化学习的 MoE 可能进一步细化到 **跨模态专家**。  

3. **对比学习在图结构中的跨层桥接**  
   - CM‑GNN 将 **对比学习** 用于把“局部‑全局‑高阶”三层图表示对齐，说明对比目标可以在 **图神经网络层次间** 产生协同效应。此思路有望推广到 **知识图谱构建、社交网络分析** 等更广场景。  

4. **生成式检索的词表/标识学习**  
   - GLEN 通过 **Lexical Index Learning** 让生成模型输出可直接用于排序的词汇标识，暗示生成式检索即将向 **可解释、低成本推理** 方向发展。  

5. **隐私保护与合成数据的扩散模型**  
   - SDRM 证明 **Score‑based Diffusion** 在保留用户行为分布方面优于 GAN/VAE，且可直接用于 **数据增强**。未来可能出现 **端到端的隐私‑感知推荐
