# 2023-06-06 · cs.IR · Part 1/1

> 论文数：6 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑06‑06 cs.IR 每日研究动态报告  
（共 6 篇论文，覆盖 Prompt‑Tuning、短视频时长预测、在线广告预排序、CTR 预测偏差校正、图谱协同过滤以及无用户 ID 推荐等前沿方向）

---

## 一、热点研究方向概览  

| 方向 | 核心关注点 | 代表性技术关键词 |
|------|-----------|-------------------|
| **模型偏差与公平性** | *对象偏差*（Prompt‑Tuning）、*样本选择偏差*（广告 CTR）、*偏差放大*（预测偏差的系统级放大） | MeCoD、Rec4Ad、COPR、Back‑door adjustment |
| **不确定性与可靠性建模** | 对预测值的置信区间或方差进行显式建模，避免单点估计导致的系统风险 | TPM‑tree、方差作为目标函数、ΔNDCG 加权 |
| **图结构与谱方法在推荐中的深化应用** | 利用高阶交互、频谱分解提升稀疏/冷启动场景的推荐质量 | Jacobi polynomial、JGCF、异构超图、CoHHGN+ |
| **跨业务数据共享与“免费午餐”** | 将同平台不同业务（如推荐、广告）产生的自然对齐数据用于互相提升，降低采集成本 | Rec4Ad 中的 recommendation‑sample 利用 |
| **工业落地与大规模验证** | 在真实流量（300 M DAU、淘宝等）中进行在线 A/B 实验，检验模型的商业价值 | TPM（快手）、COPR 与 Rec4Ad（淘宝） |

> **科普提示**：  
> - **Prompt‑Tuning** 是在大模型（如 GPT、BERT）上通过学习一小段“提示词”来引导模型输出特定信息的技术。  
> - **CTR（Click‑Through Rate）** 表示广告被点击的概率，是广告投放的核心评价指标。  
> - **Watch‑Time** 是用户观看视频的时长，对视频平台的内容推荐与流量分配至关重要。  
> - **Sample Selection Bias（样本选择偏差）** 指训练数据分布与实际推理时的分布不一致，常导致模型在线上表现下降。  

---

## 二、代表性工作与核心贡献  

### 1. Prompt‑Tuning 与事实知识抽取  
**论文**：*Towards Alleviating the Object Bias in Prompt Tuning‑based Factual Knowledge Extraction*  
**核心问题**：在利用 Prompt‑Tuning 从预训练语言模型（PLM）中抽取事实时，优化得到的离散或连续 Prompt 往往对特定 **object**（如人名、地名）产生偏倚，导致抽取准确率下降。  
**创新方法 – MeCoD**  
1. **Prompt Encoder**：统一处理离散与连续 Prompt，产生可学习的向量表示。  
2. **Object Equalization**：在 Prompt 表示层加入对象等化约束，使不同对象的梯度贡献保持平衡。  
3. **Biased Object Obstruction**：针对已检测到的偏倚对象，引入阻断机制抑制其在优化过程中的过度影响。  
**实验验证**：在多个公开的事实抽取基准（如 LAMA、Wikidata‑subset）上，MeCoD 相比原始 Prompt‑Tuning 方法显著降低对象偏差（Bias‑Score ↓ 约 30%）并提升抽取准确率（Accuracy ↑ 2‑4%）。  

### 2. 短视频观看时长预测（Watch‑Time）  
**论文**：*Tree based Progressive Regression Model for Watch‑Time Prediction in Short‑video Recommendation*  
**任务背景**：短视频平台需要预测用户观看的时长，以优化推荐排序和提升用户粘性。传统回归模型忽视了以下三点：① 时长是 **ordinal**（有序）而非纯连续；② 观看行为具备 **conditional dependence**（先看半段再看完整）；③ 预测不确定性与系统偏差放大未被建模。  
**提出的 TPM（Tree‑based Progressive Regression Model）**  
- **序数化**：将观看时长划分为若干 ordinal 等级，并把预测任务拆解为 **一系列条件依赖的分类子任务**。  
- **树结构**：子任务在二叉/多叉树中组织，根节点对应最粗粒度的时长区间，叶节点对应精细区间；从根到叶的路径即为 **逐步细化的预测过程**。  
- **不确定性建模**：在损失函数中加入预测方差项（Variance‑Penalty），使模型在高不确定情形下倾向于保守预测。  
- **偏差放大抑制**：利用 **Back‑door adjustment** 技术在树的每层引入对潜在混淆变量的校正，避免训练数据偏差在推理时被放大。  
**实验与落地**：  
- 在公开的 **MIND**、**Kuaishou** 视频日志数据上离线指标（MAE、NDCG）均优于最新的 **DeepFM**、**Transformer‑based** 基线 10% 以上。  
- 在快手实际产品中（日活 3​×10⁸），上线后 **视频消费时长提升 ~3%**，整体活跃度提升 1.8%。  

### 3. 在线广告的预排序一致性提升  
**论文**：*COPR: Consistency‑Oriented Pre‑Ranking for Online Advertising*  
**系统痛点**：广告系统采用 **cascading architecture**（预排序 → 排序），预排序模型因容量受限和 **score alignment** 误差，往往与最终排序模型产生 **不一致**，导致 CTR 与 RPM（Revenue per Mille）下降。  
**COPR 关键模块**  
1. **Chunk‑Based Sampling**：将候选广告划分为若干 **chunk**，在每个 chunk 内抽样训练样本，保持局部分布多样性。  
2. **Plug‑and‑Play Rank Alignment**：在预排序的输出上直接加入 **ECPM**（Effective CPM）对齐层，显式最小化预排序与排序模型的 **rank 差距**。  
3. **ΔNDCG‑Based Weighting**：依据 **ΔNDCG**（排序增益的变化）对跨 chunk 样本进行加权，使对整体排序影响大的样本在训练中占更大比重。  
**绩效提升**：在 **淘宝展示广告** 系统的线上 A/B 测试中，COPR 达到 **CTR 提升 12.3%**、**RPM 提升 5.6%**，且模型推理时延保持在毫秒级。  

### 4. 使用推荐数据抵消广告 CTR 的样本选择偏差  
**论文**：*Rec4Ad: A Free Lunch to Mitigate Sample Selection Bias for Ads CTR Prediction in Taobao*  
**背景**：广告曝光（impression）由广告投放系统筛选，导致训练分布与真实推理分布不一致（SSB）。传统 **重加权（re‑weighting）** 方法方差大，且模型校准差；收集统一随机曝光数据成本高。  
**Rec4Ad 思路**  
- **Free Lunch**：平台同时展示 **organic 推荐**（非付费）与 **sponsored ads**，两者的 **用户决策逻辑** 相同，只是选择机制不同。利用推荐的曝光样本作为 **无偏样本**。  
- **数据增强**：将推荐曝光与广告曝光拼接，形成混合训练集。  
- **对齐 & 去相关（Alignment & Decorrelation）模块**：学习 **disentangled representation**，使广告特征与推荐特征在共享潜在空间中对齐，同时去除两者的共性噪声。  
**实验结果**：在 **Taobao** 广告系统中，Rec4Ad 在线部署后 **CTR 提升 6.6%**、**RPM 提升 2.9%**，且模型校准误差显著下降（Calibration Error ↓ 15%），仅依赖平台现有推荐日志，无额外采集成本。  

### 5. 基于 Jacobi 多项式的图谱协同过滤（GC‑CF）  
**论文**：*On Manipulating Signals of User‑Item Graph: A Jacobi Polynomial‑based Graph Collaborative Filtering*  
**研究动机**：GCN 等图神经网络在协同过滤中被视为 **低通滤波**（抑制高频噪声），但缺乏对 **不同频谱信号**（高频、低频）贡献的细粒度分析，导致在极度稀疏或冷启动场景下效果受限。  
**JGCF 方法要点**  
- **谱视角**：把用户‑物品二分图的拉普拉斯算子分解为频谱基，使用 **Jacobi 多项式** 生成一组可调的 **图滤波核**（从低通到高通可控）。  
- **频率分解策略**：通过 **frequency decomposition** 将特征投射到不同频段，并针对每段分别加权，以保留对冷启动用户有价值的高频信号。  
- **高效实现**：采用 **递归多项式展开**，避免显式特征矩阵乘法，计算复杂度保持在 **O(|E|)**（E 为边数）。  
**实验表现**：在四个公开数据集（包括 **Alibaba‑iFashion**）上，JGCF 在 Recall@20、NDCG@10 上最高提升 **27.06%**（相对），对 **稀疏度 ≤ 0.01** 的子集表现尤为突出，验证其在冷启动场景的潜力。  

### 6. 无用户 ID 的伪会话推荐（Pseudo‑SBR）  
**论文**：*Pseudo Session‑Based Recommendation with Hierarchical Embedding and Session Attributes*  
**挑战**：受隐私法规限制，电商平台往往无法为每笔交易分配永久 **User ID**，传统基于用户画像的推荐失效。  
**核心创新**  
- **Pseudo‑Session 定义**：将同一用户在一定时间窗口内的购买序列视为 **伪会话**，并结合 **商品属性**（价格、类目层级、用户性别/地区）形成丰富的会话特征。  
- **CoHHGN+（Co‑guided Heterogeneous Hypergraph + Global‑graph Network Plus）**  
  - **异构超图**：节点包括商品、属性、会话等；超边捕捉多元关联（如同一类目下的商品共现）。  
  - **Co‑guidance**：通过 **双向注意力** 在超图与全局图之间进行信息交互，确保局部会话信号与全局商品流行趋势相互强化。  
  - **层次嵌入**：分别学习 **层级属性嵌入**（price、category）与 **会话嵌入**，在预测阶段进行拼接。  
**实验结果**：在真实电商日志（未提供用户 ID）上，与 **SR‑GNN**、**SKNN** 等最先进的无 ID 推荐方法相比，CoHHGN+ 在 **HR@10**、**NDCG@10** 上提升 **5‑8%**，证明即使缺失用户标识，仍能通过会话属性和图结构实现高质量推荐。  

---

## 三、创新方法深度剖析  

| 方法 | 关键技术点 | 为什么有效？ |
|------|-----------|-------------|
| **MeCoD** | 1️⃣ Prompt Encoder 统一离散/连续 Prompt<br>2️⃣ Object Equalization 引入对象平衡正则<br>3️⃣ Biased Object Obstruction 阻断偏倚梯度 | 通过**显式约束**让每个对象对 loss 的贡献相近，防止模型“记住”某类对象的统计偏差，从而提升抽取的客观性。 |
| **TPM** | ① Ordinal‑rank 分层分类<br>② 树形条件依赖组织<br>③ 方差惩罚（Uncertainty）<br>④ Back‑door adjustment | **树形结构**天然捕获“先看前半段再看全段”的顺序依赖；**方差惩罚**让模型在高不确定区域输出保守值；**后门校正**降低训练数据偏差传递到预测端的放大效应。 |
| **COPR** | Chunk‑based sampling → 多样化负样本<br>Rank alignment 层 → 端到端 ECPM 对齐<br>ΔNDCG weighting → 关注排序收益大的样本 | **Chunk‑sampling**防止预排序模型只学到局部热点；**Rank alignment**直接最小化两层模型的 **rank 差距** 而非原始分数；**ΔNDCG** 通过排序增益加权，提升关键广告的曝光质量。 |
| **Rec4Ad** | 推荐‑广告双系统自然对齐<br>数据增强 + 对齐/去相关模块 → 学习 **disentangled** 表征 | 利用 **已有的推荐流量** 替代昂贵的随机曝光，既解决了 **样本选择偏差**，又在 **特征空间** 中通过对齐/去相关保持两类样本的共享信息与专属性。 |
| **JGCF** | Jacobi 多项式基的 **可调频谱滤波**<br>频率分解 + 加权聚合 | 与传统 GCN 只做低通不同，**Jacobi 多项式** 使得滤波器形状可
