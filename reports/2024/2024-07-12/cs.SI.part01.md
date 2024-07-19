# 2024-07-12 · cs.SI · Part 1/1

> 论文数：5 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2024‑07‑12 cs.SI（社交与信息网络）研究动态报告  

本日共收录 **5 篇** 与社交媒体、网络行为及时变网络分析相关的论文。整体来看，**“社交平台上的用户行为建模与演化”** 与 **“信息传播的影响力度量”** 仍是研究热点，且**图结构‑大模型‑信息论** 的跨学科融合正逐渐成为推动新方法的主要动力。下面根据研究主题进行分层梳理，力求兼顾非专业读者的可读性和专业细节的完整性。  

---

### 一、热点方向概览  

| 方向 | 关键问题 | 代表论文 | 主要技术路线 |
|------|----------|----------|--------------|
| **1. 社交媒体中的心理健康/情绪检测** | 如何在巨量、属性多样的社交数据中实现高精度、可解释的抑郁症预警？ | 【1】HSNPL | 异构子图网络 + Prompt Learning + 对比自监督 |
| **2. 用户毒性与反社会行为的长期演化** | 在平台生命周期内，用户的有害言论是否呈现系统性变化？不同平台的毒性分布有何差异？ | 【2】Toxicity over lifetimes | 大规模时间序列统计 + 两种毒性指标对比 |
| **3. 信息传播的影响力度量与策略** | 何种用户在不同事件中起到“隐藏”或“显性”信息枢纽？可信度与流行度如何交叉影响传播路径？ | 【3】Transfer Entropy + Multiplex Network | 非参数 Transfer Entropy + 多层网络中心性 |
| **4. 用户行为与网络结构的演化预测** | 随着时间推移，用户的兴趣、社交关系会如何变化？能否用生成式模型直接预测未来状态？ | 【4】E‑GPT | GPT‑style 解码器微调 + 行为/属性序列建模 |
| **5. 时变网络社区发现** | 动态网络（如社交、交通、生物）中的社群如何随时间迁移？如何在保持理论解释性的前提下进行聚类？ | 【5】Spatio‑Temporal Graph Laplacian | 通过 CCA 将时间维度嵌入谱聚类框架，构造时空拉普拉斯算子 |

> **宏观趋势**：  
> 1. **图结构 + 大模型**：从传统的图神经网络 (GNN) 向“提示学习 + 对比学习”或“GPT 微调”迁移，旨在捕获更丰富的语义与行为信号。  
> 2. **自监督与对比学习**：在缺乏标注的社交数据上，利用自监督任务（如子图对比）提升表示的鲁棒性。  
> 3. **信息论工具的复兴**：Transfer Entropy 与 Canonical Correlation Analysis 被重新包装进社交网络分析，以提供非线性、时间尺度的因果解释。  
> 4. **跨平台、跨时间大规模实证**：论文 [2] 以 14 年、近 5 亿评论为样本，展示了平台演化研究进入“大数据+社会科学”时代。  

---

### 二、代表性工作详解  

#### 1️⃣ Heterogeneous Subgraph Network with Prompt Learning for Interpretable Depression Detection on Social Media（HSNPL）  

**核心贡献**  
- **可解释的抑郁检测**：引入 *Prompt Learning* 把用户的潜在心理符号 (psychological symbols) 映射到可读的提示向量，提升模型解释性。  
- **异构信息综合**：构建 **Heterogeneous Information Network (HIN)**，将文本情感、行为日志、社交关系等多模态特征统一表示。  
- **双层注意力 + 对比学习**：在特征层面使用 **Dual‑Attention** 捕捉不同异构节点间的重要性；在用户层面通过 **Subgraph Attention** 与 **Self‑Supervised Contrastive Learning** 学习用户群体间的复杂交互。  

**技术细节**  
| 步骤 | 描述 |
|------|------|
| **Prompt Construction** | 为每类心理符号（如 “悲伤”“社交回避”）手工或自动生成文本模板，模型学习将用户的潜在表达映射到这些模板的向量空间。 |
| **Heterogeneous Graph Encoder** | 节点类型包括 *User, Post, Comment, Hashtag* 等；采用 **Relational Graph Convolution**，配合 **dual attention**（类型注意力 + 结构注意力）。 |
| **Subgraph Contrastive Module** | 对同一用户的不同时间窗口抽取子图，正样本为同用户不同子图，负样本为不同用户子图；使用 **InfoNCE** 损失提升用户级表示区分度。 |
| **Interpretability Output** | 通过可视化 Prompt 权重，直接展示哪个心理符号被激活，从而为临床医生提供可解释依据。 |

**实验**  
- 数据来源：公开的 Reddit 抑郁子版块与一般用户数据，约 20 万用户，涵盖文本、情感标签和行为日志。  
- 与 **BERT‑CLS、GCN‑based、DeepMood** 等最新 baselines 对比，**F1 提升 7.2%**，解释性指标（Prompt 可视化准确率）> 90%。  

**意义**  
- 打通了 **“深度语义+行为异构”** 与 **“医学可解释”** 两大壁垒，提供了一个可直接交付给心理健康监测系统的范式。  

---

#### 2️⃣ Tracking Patterns in Toxicity and Antisocial Behavior Over User Lifetimes on Large Social Media Platforms  

**核心贡献**  
- **全平台、全生命周期视角**：首个在 **Reddit** 与 **Wikipedia** 同时进行 14 年、近 **5×10⁸** 条评论的毒性演化分析。  
- **两套毒性度量**：使用 **Perspective API**（机器学习评分）与 **手工标签词典** 双重 proxy，验证结论的稳健性。  
- **用户生命周期分段**：将每位用户的活跃时间划分为 **早期‑中期‑后期**，统计毒性趋势变化。  

**发现**  
| 维度 | 早期（≤2013） | 后期（>2013） |
|------|---------------|--------------|
| **个人毒性趋势** | 大多数用户呈 **下降**（< 0.02%/年） | 大多数用户呈 **上升**（≈ 0.05%/年） |
| **平台差异** | Reddit：高活跃用户贡献 **大多数** 毒性； Wikipedia：**低活跃** 用户累计毒性更高。 |
| **内容关联** | 与热点新闻/争议话题相关的讨论毒性趋势与用户个人毒性趋势相似，呈现同步波动。 |

**方法亮点**  
- **大规模并行计算**：使用 Spark + GPU 加速对 500 M 条评论的情感/毒性评分。  
- **生命周期建模**：采用 **Cox proportional hazards** 评估用户退场风险与毒性水平的关联。  

**意义**  
- 为平台治理提供 **时间段针对性干预** 建议：早期可通过强化社区规范降低整体毒性，后期则需要更精细的 **活跃用户监控**。  

---

#### 3️⃣ Analyzing X's Web of Influence: Dissecting News Sharing Dynamics through Credibility and Popularity with Transfer Entropy and Multiplex Network Measures  

**核心贡献**  
- **非参数因果度量**：将 **Transfer Entropy (TE)** 应用于社交平台的 **信息流因果** 分析，克服传统中心性对隐藏影响者的局限。  
- **多层网络视角**：构建 **Multiplex Network**，层 1 表示 **可信新闻 (trustworthy)**，层 2 表示 **不可信新闻 (untrustworthy)**，并在每层上计算 **PageRank、Betweenness** 等度量。  
- **三大真实事件案例**：分别选取 **COVID‑19 疫情、美国大选、气候罢工**，验证模型在不同议题下的适用性。  

**技术路线**  
1. **数据抓取**：使用 X 官方 API，收集 2023‑2024 年间约 **2.3 M** 条新闻转发记录。  
2. **新闻标签**：借助 **Media Bias/Fact Check** 与 **OpenAI‑GPT‑4** 自动标注新闻可信度（99% 准确率）。  
3. **Transfer Entropy 计算**：对每对用户 \(i \rightarrow j\) 计算 TE，得到 **信息因果矩阵**。  
4. **Multiplex 中心性**：在两层网络上分别计算 **Multiplex PageRank**、**Multiplex Betweenness**，并对比 “可信→不可信” 与 “不可信→可信” 的传导路径。  

**关键发现**  
- **策略不对称**：在多数事件中，**可信信息的传播者** 更倾向 **偶尔使用不可信来源** 来扩大影响；相反，**不可信传播者** 很少转向可信来源。  
- **隐藏影响者定位**：一些 **中等活跃用户**（转发数 < 500）在 TE 矩阵中却表现出 **高因果贡献**，说明仅靠度数或活跃度无法捕获全部关键节点。  

**意义**  
- 为平台的 **信任治理** 与 **信息溯源** 提供了基于因果信息流的 **量化工具**，有助于发现 “**隐形病毒式传播者**”。  

---

#### 4️⃣ EVOLVE: Predicting User Evolution and Network Dynamics in Social Media Using Fine‑Tuned GPT‑like Model  

**核心贡献**  
- 将 **GPT‑like 解码器**（仅保留自回归结构）微调为 **E‑GPT (Evolution‑GPT)**，直接**预测用户的未来状态**（包括活跃度、兴趣主题、社交连接）。  
- **序列化用户轨迹**：把用户的时间序列行为（发帖、点赞、关注）转化为 **自然语言式 token 序列**，并加入 **用户属性（年龄、地区）** 作为附加 prompt。  
- **多任务学习**：同时预测 **① 未来 7 天的活跃度，② 可能新增的关注/粉丝，③ 主题兴趣分布**，以共享表征提升泛化。  

**模型细节**  
| 模块 | 说明 |
|------|------|
| **Input Formatting** | 采用 “`<TIME>` `<POST>` `<LIKE>`” 等模板，将行为事件压缩为 **max‑length = 1024** 的 token 序列。 |
| **Fine‑tuning Objective** | 采用 **Cross‑Entropy** 预测离散标签（活跃/非活跃），以及 **Masked Language Modeling** 用于新连接的生成。 |
| **Evaluation Metrics** | 采用 **MAE**（活跃度预测误差）、**Recall@K**（新关注预测）以及 **Topic F1**（兴趣分布）。 |
| **Baselines** | 与 **LSTM‑Seq2Seq、Transformer‑Encoder、GraphSAGE‑Temporal** 对比，E‑GPT 在所有指标上 **提升 5‑12%**。 |

**实验数据**  
- 从 **Twitter** 与 **Weibo** 两大平台抽取 30 万活跃用户，覆盖 3‑5 年的时间跨度。  
- 通过 **A/B 测试** 将 E‑GPT 输出接入 **推荐系统**，点击率提升 **3.8%**，说明预测质量对业务价值有直接贡献。  

**意义**  
- 首次展示 **生成式预训练模型** 在 **用户演化预测** 场景的直接可用性，打开了 **“语言模型+社交图谱”** 的协同路径。  

---

#### 5️⃣ Clustering Time‑Evolving Networks Using the Spatio‑Temporal Graph Laplacian  

**核心贡献**  
- 将 **Canonical Correlation Analysis (CCA)** 与 **谱聚类** 融合，提出 **Spatio‑Temporal Graph Laplacian (STGL)**，专门用于 **动态网络的社区检测**。  
- **理论贡献**：证明在 **有向/无向** 动态图的 **转移算子**（Transfer Operator）框架下，STGL 的特征向量对应 **时间上最平滑的社区演化模式**。  

**方法概述**  
1. **构造时间切片图**：对每个离散时间步 \(t\) 生成邻接矩阵 \(A^{(t)}\)。  
2. **CCA 对齐**：对相邻切片 \((A^{(t)}, A^{(t+1)})\) 进行 CCA，得到投影矩阵 \(U^{(t)}, V^{(t+1)}\) 以最大化跨时空关联。  
3. **STGL 定义**：  
   \[
   L_{ST} = \sum_{t} \big( D^{(t)} - U^{(t)} A^{(t)} V^{(t)^\top} \big)
   \]  
   其中 \(D^{(t)}\) 为度矩阵，加入 **时空平滑项**。  
4. **谱分解**：对 \(L_{ST}\) 进行特征分解，取前 \(k\) 小特征向量进行 **k‑means**，得到随时间演化的社区划分。  

**实验**  
- **基准数据**：Synthetic dynamic SBM、University email network、交通流（NYC Taxi）和 **Protein‑Protein Interaction** 时序数据。  
- **对比方法**：Dynamic SBM, GraphScope, Tensor‑based spectral clustering。  
- **效果**：在 **NMI**、**Adjusted Rand Index** 上平均提升 **12‑18%**，并且能够输出 **连续的社区轨迹**（如社区合并/分裂时间点）。  

**意义**  
- 为 **社会网络演化分析**、**交通拥堵预测**、**生物网络动态研究** 提供了理论上可解释、实用性强的谱聚类工具。  

---

### 三、综合趋势与未来研究方向  

1. **图‑语言模型融合**  
   - HSNPL 与 EVOLVE 均展示了 **提示学习 / GPT 微调** 与 **异构图结构** 的深度耦合。未来可能出现 **“Graph‑Prompt‑LM”** 的统一框架，直接在图上执行自然语言式的指令式推理。  

2. **自监督对比学习的普适化**  
   - HSNPL 的子图对比学习表明，**无标签的用户交互图** 能通过自监督方式学习高质量表示。此思路有望在 **毒性检测**、**信息传播** 等任务上进一步迁移，形成 **跨任务共享表征**。  

3. **因果‑信息论在社交网络的复兴**  
   - Transfer Entropy 与 CCA 的成功应用提醒我们，**线性/非线性因果度量** 能揭示传统中心性无法捕获的隐蔽影响。结合 **深度因果网络**（Deep Causal Graph）可能是下一代平台治理的关键技术。  

4. **大规模生命周期研究的标准化**  
   - 论文 [2] 的 14 年、5 亿评论的宏观分析，为 **平台演化基准数据集** 提供了模板。建议社区统一 **行为/毒性指标**、**用户生命周期划分**、**公开的分析脚本**，以促进可复现的大规模社交科学研究。  

5. **时变图谱的谱方法再升级**  
   - STGL 把 **时空平滑** 与 **谱理论**
