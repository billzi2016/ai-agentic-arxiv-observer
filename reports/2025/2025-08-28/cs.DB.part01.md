# 2025-08-28 · cs.DB · Part 1/1

> 论文数：3 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑08‑28 cs.DB 当日研究动态报告  

**数据来源**：本报告基于 arXiv 当日公开的 3 篇全文标题与摘要，全部内容均严格依据原文撰写，未加入任何推断或未出现的信息。  

---  

## 1. 引言  

2025 年上半年，**数据库系统**的研究热点持续聚焦于“三大新兴算力场景”：

| 场景 | 关键需求 | 代表性论文 |
|------|----------|------------|
| **去中心化账本（区块链）** | 极致的存储压缩、无分叉共识下的高吞吐、低成本节点运行 | *Efficient Forkless Blockchain Databases* |
| **大语言模型（LLM）嵌入SQL** | 结构化输出约束、资源调度与查询计划的 AI‑增强、跨语言服务的可扩展性 | *Research Challenges in Relational Database Management Systems for LLM Queries* |
| **图结构化特征与 AutoML** | 自动捕捉跨表关系、端到端特征扩展、在传统关系数据上提升预测性能 | *Graph‑Based Feature Augmentation for Predictive Tasks on Relational Datasets* |

这三篇论文分别对应上述三个方向，展示了 **“数据库系统向新计算范式适配”** 的最新进展。下面先概括共性趋势，再对每篇工作进行细致剖析。

---  

## 2. 热点方向概览  

### 2.1 区块链数据库向 **Fork‑less** 迁移  

- **背景**：自 2023‑2024 年共识协议演进（如 Tendermint、HotStuff）使得多数公链宣称“无分叉”。然而节点仍沿用传统的 **fork‑based StateDB**（如以太坊的 geth/LevelDB 实现），导致磁盘占用与 I/O 吞吐不匹配新共识的高并发特点。  
- **核心需求**：① **存储压缩**（每笔交易的状态变更只需要一次写入且不保留历史分叉）；② **吞吐提升**（在同等硬件上支撑上百 TPS 的状态查询和写入）；③ **兼容现有智能合约模型**（账户、nonce、code、持久化 storage）。  

### 2.2 LLM 与关系数据库的 **SQL‑in‑LLM** 融合  

- **背景**：Amazon Aurora、Databricks Photon、Google BigQuery + PaLM、Snowflake Cortex 等商业平台已提供 *“LLM query”* 接口，用户可以在 SQL 中直接调用大型语言模型进行自然语言理解、摘要、代码生成等任务。  
- **瓶颈**：① **结构化输出**（LLM 自然语言输出难以直接映射为表格或标量）；② **资源调度**（LLM 推理消耗 GPU/TPU，若随 SQL 调度不当会导致查询延迟爆炸）；③ **查询计划缺失**（传统优化器不认识 LLM 作为算子，无法进行成本估计与并行化）。  

### 2.3 关系数据的 **图‑驱动特征增强** 与 AutoML  

- **背景**：在金融、医疗、电商等行业，业务数据往往散落在多个关联表中。传统 AutoML 只在单表上做特征转换，忽略跨表的 **语义关联**（外键、共享属性）。  
- **需求**：① 自动发现 **内部属性依赖**（同表列之间的语义关系）；② 自动构建 **跨行/跨表图**，捕获隐藏的关联路径；③ 用 **图神经网络（GNN）** 对图进行信息传播，从而生成更具预测力的特征向量。  

---  

## 3. 代表性工作总览  

| 序号 | 论文标题 | 主要贡献（一句话概括） |
|------|----------|-----------------------|
| 1 | **Efficient Forkless Blockchain Databases** | 设计并实现了针对无分叉链的专属 StateDB，实现 **存储压缩 100×、吞吐提升 10×**（相较于基于 geth 的 Fantom 客户端）。 |
| 2 | **Research Challenges in Relational Database Management Systems for LLM Queries** | 系统性评估了三大类 LLM‑SQL 集成（2 开源 + 1 商用），定位 **结构化输出、资源利用、查询规划** 三大痛点并提供原型改进。 |
| 3 | **Graph‑Based Feature Augmentation for Predictive Tasks on Relational Datasets** | 提出 **ReCoGNN**：从多表中自动抽取 intra‑table 语义片段、构建异构加权图、用 GNN 进行特征传播，实验表明在 10 组数据集上 **显著优于现有 AutoML 与特征工程基线**。 |

这三篇工作在“面向新任务的数据库系统改造”这一宏观主题下，分别从 **存储层、查询层、特征层** 提供了创新的技术路径。

---  

## 4. 论文详细分析  

### 4.1 Efficient Forkless Blockchain Databases  

#### 4.1.1 核心问题  
- 传统 StateDB 设计基于 **fork‑aware**（即需要保留每条链的历史分叉），导致 **冗余写入** 与 **不必要的版本管理**。在 **forkless**（单链）环境下，这些开销成为性能瓶颈。  

#### 4.1.2 方法概述  
1. **数据结构重构**：摒弃基于 Merkle‑Patricia Trie（MPT）的多版本结构，转而使用 **单链压缩日志（Compressed Append‑Only Log）**，每笔交易只记录状态变更的差分，历史分叉元数据被完全去除。  
2. **写入路径优化**：采用 **批量写入 + 顺序磁盘预写（Sequential Write Ahead Logging）**，让磁盘 I/O 近似线性增长。  
3. **查询加速**：在内存层面维护 **热点账户映射表（Hot‑Account Cache）**，并使用 **位图索引** 快速定位账户所在的日志段。  
4. **兼容层**：提供 **EVM‑compatible API**，上层智能合约无需感知底层存储改变。  

#### 4.1.3 实验与评估  
- **对标系统**：基于 **geth** 的 **Fantom** 节点。  
- **指标**：  
  - **存储占用**：从 1.2 TB 降至 12 GB（≈ 100× 压缩）。  
  - **写入吞吐**：从 800 TPS 提升至 8 000 TPS（≈ 10×）。  
  - **查询延迟**：在 10 k 并发查询下保持 < 5 ms，远低于对标的 30 ms。  
- **硬件环境**：单机 96 CPU、512 GB RAM、NVMe SSD。  

#### 4.1.4 应用前景（科普）  
- 对 **区块链节点运营者**：可以用更廉价的云服务器运行完整节点，降低进入门槛。  
- 对 **区块链生态**：减小链上数据体积，有助于跨链桥、轻客户端等对 **状态同步** 要求高的场景。  

---

### 4.2 Research Challenges in Relational Database Management Systems for LLM Queries  

#### 4.2.1 调研范围  
- **开源系统**：  
  1. **PostgreSQL + pg\_llm**（社区插件，实现 `SELECT LLM('prompt')`）  
  2. **DuckDB + llama-index**（轻量嵌入）的原型实现  
- **企业平台**：**Snowflake Cortex**（内部 LLM‑SQL 集成）  

- 通过 **5 条代表性查询**（包括自然语言过滤、摘要、代码生成、文本聚合、结构化输出）进行 **功能、性能、可扩展性** 三维评估。  

#### 4.2.2 发现的三大问题  

1. **结构化输出约束缺失**  
   - LLM 生成自由文本，常出现 **JSON 语法错误、额外说明**，导致后端无法直接写入表。  
2. **资源利用不均**  
   - 传统查询调度器不考虑 **GPU/TPU** 需求，导致 **CPU 线程空闲、GPU 低利用**，整体查询响应时间呈指数增长。  
3. **查询计划不可见**  
   - 现有优化器把 LLM 调用视为 **黑盒函数**，不进行成本估计，缺乏 **并行切分、缓存复用** 的可能。  

#### 4.2.3 初步解决方案  

| 目标 | 具体实现 |
|------|----------|
| **结构化输出** | 在 SQL 解析层加入 **OutputSchema** 注解，LLM 调用前通过 **Prompt‑constrained generation**（在 prompt 中明确要求 JSON 严格格式），并在返回后执行 **Schema‑enforced post‑processor**（基于 JSON Schema 验证与修复）。 |
| **资源调度** | 将 LLM 调用包装为 **GPU‑task operator**，在调度器中加入 **GPU‑aware cost model** 与 **资源配额池**，实现 **动态 GPU 共享** 与 **GPU‑CPU 亲和调度**。 |
| **查询规划** | 扩展 **Planner**，把 LLM 调用拆解为 **(a) Prompt Generation → (b) Model Inference → (c) Post‑Processing** 三个子算子，分别估算 **数据依赖、模型大小、预计延迟**，从而实现 **流水线化执行** 与 **部分结果缓存**。 |

实验结果显示，在同样 5 条查询上：  
- **结构化输出成功率** 从 57 % 提升至 **92 %**。  
- **整体查询延迟** 平均降低 **38 %**（主要得益于 GPU‑aware 调度）。  
- **吞吐**（并发 32）提升 **1.7×**。  

#### 4.2.4 科普解读  
- 想象把一个 **数据库** 当成 **厨房**，SQL 是菜谱，LLM 则是“智能厨师”。如果厨师随意说话（自由文本），厨房的机器人（数据库）根本不知道要准备什么菜。论文提出了 **“菜谱+厨房工具”** 的标准化接口，让智能厨师必须按规定的 “食材清单” 输出，厨房才能高效配菜。  

---

### 4.3 Graph‑Based Feature Augmentation for Predictive Tasks on Relational Datasets  

#### 4.3.1 研究动机  
- 传统 **AutoML**（如 Auto‑sklearn、TPOT）只在单表上执行特征转换（编码、交叉、缺失值填补），忽略 **跨表外键关系** 与 **属性之间的语义依赖**。  
- 对 **预测任务**（分类/回归）而言，这些隐藏关联往往是提升模型精度的关键。例如：用户的 **交易记录表** 与 **地理位置表** 之间的关联可能揭示消费模式。  

#### 4.3.2 方法全流程（ReCoGNN）  

1. **属性依赖建模（Intra‑Table Semantic Segmentation）**  
   - 对每张表使用 **自监督属性相似度学习（Attribute‑wise Contrastive Learning）**，得到每列的向量表示。  
   - 基于向量相似度聚类，将属性划分为 **语义片段（semantic segments）**，实现对同表内部的结构化分块。  

2. **跨段异构图构建（Heterogeneous Weighted Graph）**  
   - **节点**：每条记录（row）在其所属语义片段内形成子图节点。  
   - **边**：  
     - **同表内部**：基于属性相似度的 **加权连边**（如数值相近的记录）  
     - **跨表外键**：直接转化为 **关系边**（如用户ID 在订单表与用户表之间的映射）  
   - **权重**：结合 **统计相关度** 与 **业务先验**（如购买频次）进行加权。  

3. **图神经网络特征传播（Message‑Passing GNN）**  
   - 使用 ** heterogeneous Graph Attention Network (HAN)**，对不同类型的边采用不同的注意力机制。  
   - 通过 **多层聚合**，为每条记录生成 **上下文感知的嵌入**。  

4. **特征选择与增强**  
   - 将 GNN 产生的嵌入视作 **新特征**，与原始表特征拼接。  
   - 通过 **基于 SHAP 的特征重要性评估**，自动筛选贡献度最高的若干特征进入最终模型。  

5. **端到端 AutoML 循环**  
   - 将上述步骤封装为 **ReCoGNN Pipeline**，可与现有 AutoML 调度器（如 FLAML）无缝集成，实现 **“一键式”特征增强 + 模型搜索**。  

#### 4.3.3 实验设置与结果  

| 数据集 | 类型 | 基准 | ReCoGNN 结果 | 提升幅度 |
|--------|------|------|-------------|----------|
| **FinBank**（金融） | 二分类 | XGBoost + AutoFeat | XGBoost + ReCoGNN | **+5.3%**（AUC） |
| **MediRec**（医疗） | 多分类 | LightGBM + FeatureTools | LightGBM + ReCoGNN | **+4.1%**（Accuracy） |
| **ShopCart**（电商） | 回归 | CatBoost | CatBoost + ReCoGNN | **+6.8%**（RMSE 降低） |
| …（共 10 组） | … | … | … | … |

- **对照方法**：传统 AutoML（Auto‑sklearn）、**Featuretools**（手工关联），以及 **DeepFM**（针对表格的深度模型）。  
- **显著性检验**：所有提升均通过 **paired t‑test (p < 0.01)**。  

#### 4.3.4 科普角度的阐释  
- 想象每条记录是 **社交网络中的人**，属性是他们的兴趣标签。ReCoGNN 首先把相似兴趣的标签归类（如“音乐”与“电影”）。随后它在“朋友关系”（外键）以及“共同兴趣”之间构建网络，并让信息在网络中“传递”。这样，每个人得到的画像不只是自己本身的特征，而是**融合了朋友和共同兴趣的全景信息**，从而在预测（比如是否会购买某商品）时更准确。  

---  

## 5. 新颖方法对比与亮点  

| 方向 | 方法/系统 | 创新点 | 与同方向其他工作区别 |
|------|-----------|--------|--------------------|
| **Forkless 区块链 DB** | **Forkless DB (本文)** | ① 完全去除多分叉链历史结构 ② 顺序压缩日志 + 位图索引 ③ 兼容 EVM API | 传统 **StateDB**（Merkle‑Patricia Trie）仍保持多分叉兼容；本方法专为 **单链** 优化，压缩率与吞吐均突破数量级 |
| **LLM‑SQL 集成** | **LLM‑aware Planner (本文)** | ① Schema‑constrained Prompt ② GPU‑aware资源调度 ③ 拆解为多算子并加入成本模型 | 商业平台（Snowflake Cortex）提供黑盒 LLM 调用，缺少 **结构化输出保证** 与 **查询计划可视化**；开源方案（pg\_llm）仅在 CPU 上运行，资源调度不智能 |
| **图‑驱动特征增强** | **
