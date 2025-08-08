# 2025-08-04 · cs.IR · Part 1/1

> 论文数：17 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑08‑04 cs.IR 当日研究动态报告**  
（全文基于 17 篇论文摘要，严格忠实原文，未添加未出现的信息）

---

## 一、热点方向概览

| 方向 | 代表性主题 | 主要技术路线 | 关键价值 |
|------|------------|---------------|----------|
| **LLM 与生成模型在推荐系统中的深度融合** | 位置偏置、生成注意力、消费感知、动态遗忘、时空建模、规模化部署、Top‑K 损失、时尚多模态推荐 | 提示工程（RISE）、概率化注意力（VAE / Diffusion）、退出概率建模（Weibull）、忘记曲线 + MoE、Foundation‑Expert 架构、SoftmaxLoss@K、Agentic Mixed‑Modality | 解决 LLM 在推荐中的系统性偏差、提升兴趣表达的非线性与随机性、降低用户流失、支持超大规模实时推荐、提升 Top‑K 训练可微性 |
| **检索增强生成（RAG）与跨模态检索的效率‑准确性提升** | Triplet‑driven RAG、强化推理、LLM‑augmented 数据合成、Hubness 归一化 | 原子三元组库检索、意图/证据分解 + 强化推理、对比学习 + 语义聚类、双库 Sinkhorn 正规化 | 在保持检索质量的前提下显著削减 LLM 调用次数、降低图构建成本、缓解跨模态“中心节点”现象 |
| **数据、评估与知识图谱基础设施** | 层级查询数据集、对话推荐 UX 体系、科研知识图谱、金融表格结构化、行业专项 IR 系统 | 双向生成流水线 + 关联标注、系统化 UX 指标、FAIR‑驱动本体 + 自动抽取、Vision‑Language 微调 + LoRA、混合词法/语义/CRR 匹配 | 为模型训练、离线评估、线上监控提供高质量基准与可解释语义网络，促进科研复现与行业落地 |
| **大模型规模化与训练/推理创新** | Foundation‑Expert Paradigm、可微 Top‑K 损失 | 中央基础模型 + 轻量化专家模型 + 目标感知嵌入、量化技术处理 Top‑K 截断 | 在保持响应时延与算力预算的前提下，释放规模化模型的性能潜能，推动工业级部署 |

---

## 二、代表性工作细分解读

### 2.1 LLM 与生成模型在推荐系统的创新链

| 编号 | 论文标题 | 共同研究点 | 关键贡献与技术细节 | 实验/应用场景 |
|------|----------|------------|-------------------|----------------|
| **[1]** | *Evaluating Position Bias in Large Language Model Recommendations* | LLM 用于推荐时的 **提示顺序敏感性** | - 系统性发现 LLM 推荐对候选项顺序高度敏感<br>- 提出 **Ranking via Iterative SElection (RISE)**：迭代式选择提示，将候选项分批抽取、重新排序，显著降低顺序依赖<br>- 无需微调或后处理 | 多个公开推荐基准（MovieLens、Amazon 等） |
| **[2]** | *Why Generate When You Can Transform? Unleashing Generative Attention for Dynamic Recommendation* | 传统 **Deterministic Attention** 的表达局限 | - 给出 **生成注意力** 的理论证明（表达力 > 传统）<br>- 基于 **Variational Auto‑Encoder (VAE)** 与 **Diffusion Model (DM)** 构建两套 **Generative Attention**，直接生成注意力分布而非 Query‑Key 计算<br>- 在真实序列推荐数据上显著提升 **Accuracy + Diversity** | 公开 SR 数据集（Taobao、Amazon） |
| **[5]** | *From Generation to Consumption: Personalized List Value Estimation for Re-ranking* | 推荐列表的 **用户实际消费行为** 未被捕获 | - 提出 **CAVE** 框架，将列表价值建模为 **子列表价值的加权期望**，权重为用户在各位置的**退出概率**<br>- 退出概率分为兴趣驱动 + 随机因素，随机部分用 **Weibull 分布** 捕捉疲劳等外部因素<br>- 公开 3 套 **Kuaishou** 实际列表级基准 | Kuaishou、两套 Amazon 列表数据 + 在线 A/B 实验 |
| **[10]** | *Dynamic Forgetting and Spatio-Temporal Periodic Interest Modeling for Local-Life Service Recommendation* | **长序列稀疏 + 时空依赖** 的本地生活推荐 | - 引入 **遗忘曲线** 进行 **动态 Mask**，分别抽取近期特征与周期性特征<br>- **Query‑based Mixture‑of‑Experts (MoE)** 在不同 Mask 下激活不同专家，实现时空‑兴趣协同建模<br>- **层次多兴趣网络** 捕获浅层/深层语义交互 | 大规模本地生活平台（每日活跃用户 1e8+），在线提升 **GTV +1.54%** |
| **[13]** | *Realizing Scaling Laws in Recommender Systems: A Foundation‑Expert Paradigm for Hyperscale Model Deployment* | **超大模型** 的训练‑推理成本瓶颈 | - **Foundation‑Expert** 框架：单一跨场景 **Foundation Model (FM)** 学习通用用户表示 → 通过 **Target‑aware Embedding** 将知识转移至轻量 **Expert**（面向具体业务）<br>- 构建 **HyperCast** 基础设施，重构训练、服务、日志等全链路<br>- 已在 **Meta** 部署，日请求数数十亿，指标相较单阶段系统提升 | Meta 推荐体系（新闻、社交、广告等多场景） |
| **[17]** | *Breaking the Top‑K Barrier: Advancing Top‑K Ranking Metrics Optimization in Recommender Systems* | **NDCG@K** 的不可微与 Top‑K 截断难以直接优化 | - 提出 **SoftmaxLoss@K (SL@K)**：使用 **Quantile 技术** 对 Top‑K 截断进行平滑近似，随后对 **NDCG
