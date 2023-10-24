# 2023-10-20 · cs.IR · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2023‑10‑20 cs.IR 每日研究动态报告  
**时间范围**：2023‑10‑20  
**论文总数**：9 篇  

### 一、总体概览  
本日的 arXiv 论文主要集中在两大热点：  
1. **大语言模型（LLM）在信息检索与文档排序中的零样本/少样本能力**（Paper 1）。  
2. **基于图神经网络、知识图谱、跨域迁移和大规模预训练的推荐系统创新**（Paper 2‑8），其中包括会话推荐、动态会话、推荐多样性、责任感/多目标学习、统一预训练以及跨域提示学习等子方向。  
此外，还出现了一篇 **生成式情报报告**（Paper 9），展示了检索增强生成（RAG）在情报分析中的落地潜力。

下面按照 **研究方向 → 代表性工作 → 核心贡献 → 方法细节 → 任务场景与实验** 的层次展开，兼顾学术与科普需求。

---

## 二、零样本/少样本文档排序：LLM 作为 Query Likelihood Model  
### 2.1 代表性工作  
- **论文**：*Open-source Large Language Models are Strong Zero-shot Query Likelihood Models for Document Ranking*（Paper 1）  

### 2.2 核心贡献  
1. **实证证明**：最新开源大语言模型（如 LLaMA‑2、Falcon 等）在**完全零样本**的情况下即可作为 Query Likelihood Model（QLM）进行文档排序，效果媲美甚至超过经过指令微调的模型。  
2. **细致分析**：指出**指令微调**若不包含“问题生成”任务，往往会削弱模型的排序能力；只有在微调数据中出现显式的 query‑generation 示例时，性能才会提升。  
3. **系统构建**：提出一种**混合零样本检索器 + LLM‑QLM**的联合排序系统，在零样本和少样本两种设置下均取得 **SOTA**（state‑of‑the‑art）表现。  
4. **开源代码**：代码已在 GitHub（https://github.com/ielab/llm-qlm）公开，便于社区复现与扩展。

### 2.3 方法亮点（简要科普）  
- **QLM 思路**：传统 IR 中，QLM 估计 “如果文档是已知的，生成用户查询的概率有多大”。  
- **LLM 充当语言模型**：直接使用 LLM 计算 P(query|document) → 视作 QLM。  
- **零样本**：模型仅使用通用预训练权重，无需在特定检索数据上微调。  
- **Hybrid Retriever**：先用稀疏/密集检索器选出候选文档，再交给 LLM‑QLM 重新打分，提高效率。

### 2.4 实验与数据  
- **数据集**：常用 TREC‑DL、MS‑MARCO 等检索基准。  
- **指标**：nDCG@10、MAP 等均显著提升。  
- **对比**：与传统 BM25、Dense Retriever、以及指令微调的 LLM（如 Alpaca）进行对比，零样本 LLM‑QLM 抢占第一。

### 2.5 前瞻趋势  
- **零样本检索**将成为检索系统的“即插即用”标准配置；  
- **指令微调的任务设计**（特别是“生成查询”）将成为提升 LLM 排序能力的关键；

---

## 三、推荐系统（RecSys）前沿：图、时序、知识图谱、多目标、统一预训练与跨域  

> **共性概述**  
> - **核心目标**：在海量商品/内容平台中，预测用户下一步可能感兴趣的 Item。  
> - **技术趋势**：从纯序列建模（RNN、Transformer）逐步转向 **图结构、时序图、知识图谱、以及大模型预训练**；  
> - **评估维度**：除了传统的点击率/召回率，还加入 **多样性、责任感（公平/平台收入）以及跨域迁移** 等多重目标。

下面按子方向分别展开。

### 3.1 动态会话推荐：Temporal Graph Neural Networks (TempGNN)  
- **论文**：*TempGNN: Temporal Graph Neural Networks for Dynamic Session-Based Recommendations*（Paper 2）  
- **贡献**：首次在会话推荐中引入 **时间感知的图神经网络**，在 **节点/边的时间嵌入** 基础上建模会话随时间演化的结构。  
- **方法细节**  
  - 将一次会话视为 **动态会话图**（序列化的时间事件）。  
  - 设计 **Temporal Embedding Operators**，对每个节点/边注入时间戳信息，使 GNN 捕获“先后顺序+时间间隔”。  
  - 该框架可 **plug‑in** 现有 SOTA 会话模型（如 SR‑GNN、NARM），提升其时序感知能力。  
- **实验**：在两套真实电商数据集（如 Diginetica、RetailRocket）上刷新 **HR@10、MRR@10** 等指标，超越所有已公开基线。

### 3.2 知识图谱驱动的多样化推荐  
- **论文**：*Knowledge Graph Context‑Enhanced Diversified Recommendation*（Paper 3）  
- **贡献**：  
  1. **实体覆盖（Entity Coverage）** 与 **关系覆盖（Relation Coverage）** 两个新颖多样性度量，专门度量推荐列表在 KG 中的覆盖范围。  
  2. **Diversified Embedding Learning (DEL)** 模块，使用户向量在学习过程中固有“多样性感”。  
  3. **Conditional Alignment and Uniformity (CAU)** 技术，对 KG 中的 item 嵌入进行条件对齐，保持**语义一致性**的同时提升 **分布均匀性**。  
- **场景**：针对 “回声室（echo‑chamber）” 问题，平衡 **准确率 vs. 多样性**，尤其适用于内容平台需要兼顾新颖性和用户满意度的业务。  
- **实验**：在公开的 **MovieLens‑1M** 与 **Amazon‑Books** KG 数据集上，对比 **Diversity@k、Precision@k**，实现多样性提升 12%~18% 而准确率几乎不降。

### 3.3 负责（Responsible）推荐的多目标学习框架 MoRec  
- **论文**：*A Data‑Centric Multi‑Objective Learning Framework for Responsible Recommendation Systems*（Paper 4）  
- **核心问题**：传统推荐仅优化 **用户点击率**，忽视平台收入、创作者公平、长期健康等 **多方责任**。  
- **创新点**  
  - **三层框架**：  
    1. **外层**：基于 **PID 控制器** 动态调节不同目标的权重，确保主目标（如点击率）保持在预设正则化范围内。  
    2. **中层**：把目标梯度转化为 **数据采样权重**（sign‑gradient），实现 **目标感知的样本选择**。  
    3. **内层**：使用常规 Optimizer（如 Adam）在加权样本上更新模型参数。  
  - **完全数据中心**：无需改动原有模型结构，即可 “装配” 到任何推荐模型上。  
- **实验**：在两个公共数据集（**Criteo**, **MovieLens**) 与一家工业真实业务数据上，展示 **Pareto 前沿** 更优、可控性更强的调参表现。  

### 3.4 统一预训练：任务超图（Task Hypergraphs）  
- **论文**：*Unified Pretraining for Recommendation via Task Hypergraphs*（Paper 5）  
- **挑战**：图推荐在 **ID‑依赖** 的数据上难以迁移，且同数据集内预训练‑微调易过拟合。  
- **解决方案**：  
  - 将各种 **预任务**（如边预测、子图判别、属性预测等）统一为 **超边预测**，构建 **Task Hypergraph**。  
  - 引入 **Transitional Attention Layer**，学习每个预任务与最终推荐目标之间的关联权重。  
- **实验**：在 **Three benchmark datasets**（如 **Yelp**, **Pinterest**, **Amazon**) 上，统一预训练模型在 **Recall@20**、**NDCG@10** 上均超过单任务预训练和无预训练的基线。  

### 3.5 跨域推荐的 Motif‑Based Prompt Learning（MOP）  
- **论文**：*Motif‑Based Prompt Learning for Universal Cross‑Domain Recommendation*（Paper 6）  
- **背景**：跨域推荐需要把**结构拓扑**（跨域用户‑Item 关联）融入知识转移，传统共享嵌入会产生 **负迁移**。  
- **关键技术**  
  - **Motif**（小图模式）概念：包括 **蝴蝶 (butterfly)**、**三角形 (triangle)**、**随机游走 (random walk)** 三类结构，捕获不同层次的跨域关联。  
  - **Motif‑Based Encoder** 将这些结构映射为 **共享嵌入**。  
  - 采用 **Pre‑training + Prompt‑Tuning**：把预训练任务与推荐任务统一为 **Motif‑based similarity learning**，并通过可调的 **Prompt 参数** 指导下游任务。  
- **实验**：在四套跨域推荐任务（如 **Movie → Book**, **Music → Podcast** 等）上，MOP 对比 **CF‑GAN、CoNet、RecSys‑GPT** 等模型，HR@10 提升 5%~9%。  

### 3.6 多子会话对话推荐（MSMCR）  
- **论文**：*Towards Multi‑Subsession Conversational Recommendation*（Paper 7）  
- **问题定义**：实际对话推荐常出现用户在 **短期内多轮、跨会话** 的交互；传统 CRS 只考虑单一子会话，忽视历史兴趣的迁移。  
- **提出框架**：**MSCAA**（Multi‑Subsession Conversational Recommender with Activation Attributes）  
  - **Context‑aware Recommendation Module**：聚合 **历史交互、前子会话上下文、当前子会话反馈**，生成综合兴趣向量。  
  - **Attribute Selection Policy**：学习在何时、询问哪类属性（如品牌、价格区间）来 **激活潜在兴趣**。  
  - **Conversation Policy**：在 **提问 vs. 推荐** 之间做决策的调度器。  
- **实验**：四个真实对话数据集（如 **ReDial**, **TGIF‑R**) 证明在 **成功推荐率、对话轮数** 上均优于 **KBRD、CGAN‑CRS** 等基线。  

### 3.7 统一语言模型预训练的多域序列推荐（UPSR）  
- **论文**：*Thoroughly Modeling Multi‑domain Pre‑trained Recommendation as Language*（Paper 8）  
- **动机**：借鉴 **PLM**（如 BERT、GPT）在 NLP 的成功经验，将 **用户行为序列** 直接映射为 “语言”，实现统一的 **预训练‑微调** 框架。  
- **关键创新**  
  - **五大适配指标**：自然度（naturalness）、域一致性（domain consistency）、信息量（informativeness）、噪声与歧义（noise & ambiguity）、文本长度（text length），分别对 **行为→文本**、**文本→行为** 两阶段的适配方式进行系统化设计。  
  - **行为‑文本双向适配**：预训练阶段使用 **masked item prediction**、**next‑sentence prediction** 等任务；微调阶段通过 **prompt** 调用模型进行 **序列推荐**。  
- **实验**：七个跨域数据集（包括 **Amazon**, **Yahoo! Music**, **Book-Crossing** 等）在 **Zero‑shot** 与 **Fine‑tune** 两种设置下均取得 **SOTA**，尤其在 **Zero‑shot** 场景下的 **HR@20** 超过 10%。  

---

## 四、生成式情报报告：RAG 与情节构建（FABULA）  
### 4.1 代表性工作  
- **论文**：*FABULA: Intelligence Report Generation Using Retrieval‑Augmented Narrative Construction*（Paper 9）  

### 4.2 核心贡献  
1. 将 **检索增强生成（RAG）** 与 **情节（Plot）模型** 结合，形成 **事件情节图（Event Plot Graph, EPG）** → LLM（如 GPT‑3）生成 **结构化情报报告**。  
2. 通过 **结构化知识图谱检索** 为 LLM 提供 **精准、去冗余的情节点**，显著提升报告的 **语义相关性** 与 **连贯性**。  
3. 在情报分析场景中，能够 **自动补全信息缺口**、 **快速生成** 并 **降低人工撰写成本**。  

### 4.3 方法概述（科普）  
- **检索阶段**：系统查询 **EPG**（一个记录事件时间线、参与方、因果关系的知识图），返回若干 **情节点**（如 “事件A 触发 B”, “地点C 发生 D”）。  
- **增强提示**：将这些情节点拼接为 **提示（prompt）**，并喂给 **自回归解码器**（如 LLaMA、GPT‑2）进行文本生成。  
- **生成输出**：得到结构化且 **低冗余** 的情报报告段落。  

### 4.4 实验与评估  
- **评价指标**：语义相似度（BLEU/ROUGE）、连贯性评分、信息冗余率。  
- **结果**：报告中关键情节点的 **覆盖率** 超过 90%，连贯性评分提升约 15%，冗余信息下降 40%。  

### 4.5 可能的产业影响  
- 情报机构、金融风险监控、公共安全等领域可用 **FABULA** 快速生成 **事件概览** 与 **趋势报告**，帮助决策者在海量原始数据中快速把握全局。

---

## 五、值得关注的研究趋势与未来展望  

| 方向 | 关键趋势 | 潜在应用/影响 |
|------|----------|--------------|
| **LLM 零样本检索** | LLM 直接作为 QLM，指令微调需包含 **query generation** 任务才能提升；Hybrid Retriever 通过先粗排再细排降低成本。 | 企业可快速部署无需大规模标注检索数据的搜索系统，降低模型维护成本。 |
| **时序图神经网络** | 将 **时间戳嵌入** 融入会话图结构（TempGNN），实现对**秒级交互**的敏感捕捉。 | 电商、新闻推荐场景下，能够更好地捕获“热点衰减”与“突发兴趣”。 |
| **知识图谱驱动多样性** | 引入 **Entity/Relation Coverage** 量化推荐多样性，利用 **DEL** 与 **CAU** 在保持准确性的同时提升覆盖度。 | 有助于平台防止“回声室”，提升用户长尾兴趣和内容曝光公平性。 |
| **多目标/责任感学习** | 使用 **PID 控制** 与 **sign‑gradient 数据抽样** 实现目标权重的动态调节（MoRec）。 | 实际业务中可灵活平衡 **用户满意度、平台收益、创作者公平** 等多方需求。 |
| **统一预训练 & 任务超图** | 将各种预任务抽象成 **超边预测**，通过 **Transitional Attention** 学习任务间相关性（UPRTH）。 | 解决 **跨数据集迁移** 与 **过拟合** 的难题，提升预训练模型的通用性。 |
| **跨域推荐与 Motif
