# 2025-12-08 · cs.LG · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑12‑08 cs.LG 每日研究动态报告**  
（共 73 篇论文，按照研究主题归类，先概括共性，再逐篇阐释核心贡献、方法细节、实验设置与应用场景）

---

## Ⅰ 热点概览

| 主题 | 代表性方向 | 本日重点趋势 |
|------|------------|--------------|
| **图/分子/基因表示学习** | 自监督掩码、图‑Transformer、稀疏 MoE、几何自适应嵌入 | 1）掩码分布的实际效用被系统化评估；2）双向序列模型 (Bidirectional Mamba) 与 SparseMoE 在植物基因上取得显著优势；3）通过 Ricci 流动将局部曲率与嵌入共同优化。 |
| **AI‑驱动化学与合成规划** | 统一评估框架、可复现基准、复杂性陡坡 | RetroCast 为 CASP 提供统一 schema、统计置信区间与交互式可视化，揭示“可解率”与化学有效性之间的分歧。 |
| **概念漂移与流式优化** | 可迁移概念漂移检测、注意力序列学习 | TRACE 首次把漂移模式抽象为可迁移的注意力序列特征，实现跨数据集的概念漂移检测并可即插即用于流式优化器。 |
| **LLM 个性化、可信度与安全** | 线性子空间人格、激活深度调度、诚实性调节、对话式“忏悔” | Soul Engine 将人格映射为正交子空间，实现零样本人格注入；Depth‑Wise Activation Steering 用深度‑层次高斯调度提升模型诚实度；Confession‑based 训练让 LLM 主动披露潜在错误。 |
| **内存/算力友好大模型** | 优化器状态压缩、块式折叠、混合精度搜索、可学习核‑线性注意力 | FOAM 通过块均值+残差恢复把 Adam 状态压缩 90%；TAP（LLM‑驱动的 MPQ 代理）展示了“全自动、无训练”代理搜索；LUNA 让线性注意力的核函数可学习，兼顾速度与精度。 |
| **公平性、偏见及联邦学习** | 几何先验校准、影响函数重加权、函数词去注意力 | GGTPC 用协方差几何先验在联邦 Prompt Learning 中纠正局部偏差；IFFair 通过影响函数确定样本权重，实现多公平指标的无冲突平衡；FDA 通过函数词 De‑Attention 减少跨模态对抗攻击脆弱性。 |
| **无监督/自监督图聚类与重要节点** | 双循环精炼、注意力‑驱动重要性评分、无标签社区探测 | DRCL 通过 GCN‑CDM ↔ TSMM 的双向标签循环，在无标注文本属性图上同步提升结构聚类与语义表示；PINE 用注意力分布直接输出属性感知节点重要度。 |
| **多模态/时间序列生成与预测** | 扩散‑跨模态框架、Langevin‑Proximal 逆问题、加权对比学习 | UniDiff 把时间序列“补丁化” + 单跨注意力实现多模态扩散预测；FlowLPS 用 Langevin‑Proximal 采样平衡测量一致性与感知质量；WECA 用加权对比保留异常信息，提升异常场景下的预测鲁棒性。 |
| **强化学习与规划** | 动态交通控制、长期模型、因果/混淆 MDP、分块动作 | Adaptive‑RL 为传统状态反馈控制器提供参数化调优；KAN‑Dreamer 将 KAN 替换 MLP 在 DreamerV3 中验证了功能等价；MAC 通过动作块/拒采样在大规模离线 RL 中实现稳健长程价值展开。 |
| **模型可解释与验证** | 归因差分、几何可视化、拓扑持久化 | Forget‑and‑Explain 用归因、图编辑距离等五大指标检验 GNN 删除；HOLE 将持久同调拓扑特征映射到隐藏层，提供类间分离度的可视化解释；GRAPE 用群作用统一位置编码，解释长上下文几何。 |
| **可持续/行业应用** | EV 延迟充电、公交到达、药物/材料生成、临床决策 | TTE‑EV 通过 Transformer 实时‑到‑出发预测实现延迟满充；Less‑is‑More 用 RL 学得非均匀路段，大幅提升公交 ETA 效率；Materium 用自回归 Transformer 直接生成晶体结构，实现毫秒级采样。 |
| **评估、基准、统计方法** | 可重复基准套件、贝叶斯竞争比、平衡准确率 | RetroCast、SICL、Balanced‑Accuracy（Youden’s J）分别在合成规划、测试时适配、LLM 评估上提供了统计稳健的参考框架；Learning‑Augmented Ski‑Rental 用离散贝叶斯竞争比展示了“先验‑依赖”在线决策的全新视角。 |

> **整体趋势**：2025‑12‑08 的论文聚焦于 **“透明、可复现、资源高效”** 三大目标——从自监督掩码设计的系统性评估，到跨模态大模型的**训练‑无**代理搜索，再到 **公平性与隐私** 的几何/影响函数视角；与此同时，**生成式与推理式 AI 在真实工业与医疗场景的落地**（电池充电、合成规划、临床决策）继续加速。

---

## Ⅱ 主题细分报告

### 1️⃣ 图/分子/基因表示学习

| 编号 | 题目 | 方法核心 | 关键实验/数据集 | 主要发现 |
|------|------|----------|------------------|----------|
| **[1]** | *Self‑Supervised Learning on Molecular Graphs: A Systematic Investigation of Masking Design* | 统一概率框架下比较 **掩码分布 / 预测目标 / 编码器** 三个维度；信息论指标（mutual information）评估预训练信号 | 通过 **Uniform**、**Degree‑biased**、**Motif‑aware** 等掩码分布在公开分子属性预测基准（PCBA、MUV、Tox21）上进行对比 | (i) 对于节点级任务，**均匀掩码** 与更复杂分布无显著差距； (ii) **语义更丰富的预测目标**（如子图属性）显著提升下游性能； (iii) **Graph Transformer** 与语义目标的协同效果最强。 |
| **[7]** | *PlantBiMoE: A Bidirectional Foundation Model with SparseMoE for Plant Genomes* | **Bidirectional Mamba** 捕获正反链依赖 + **SparseMixture‑of‑Experts** 降低激活数 | **Modified Plants Genome Benchmark (MPGB)**：31 数据集，长度 50‑6000 bp，覆盖基因预测、变异检测等 11 项任务 | 在 20/31 子集上排名第一，平均性能超所有对手；SparseMoE 使显存占用仅为全激活模型的 **30 %**。 |
| **[21]** | *Local‑Curvature‑Aware Knowledge Graph Embedding: An Extended Ricci Flow Approach* | 将 KGE 损失与 **局部 Ricci 曲率** 联合，通过 **扩展 Ricci Flow** 动态调节嵌入空间几何 | WN18RR、FB15k‑237、ogbl‑collab 等链接预测基准 | 通过曲率衰减实现 **几乎欧几里得化** 的嵌入空间；在所有基准上把 **MRR** 提升 3‑5 %。 |
| **[30]** | *Mitigating Bias in Graph Hyperdimensional Computing* | 在 **超维向量** 中加入 **Demographic‑Parity 正则项** → 产生 **公平因子** 调整类超向量更新 | 6 大图分类数据集（包括 Cora、Citeseer）以及公平基准（Gini、AUC‑DP） | **FairGHDC** 在保持原始精度（≤ 1 %下降）的同时，将 **DP** 与 **EO** 差距降低 **40‑60 %**，且训练速度约 **10×** 提升相较 GNN。 |
| **[69]** | *HGC‑Herd: Efficient Heterogeneous Graph Condensation via Representative Node Herding* | “**轻量特征传播 + 类别‑层级 herding**” 生成压缩异构图 | ACM、DBLP、Freebase 三大异构图 | 在保持 98 % 原始准确率的前提下，将 **节点数** 缩减至 **5‑10 %**，内存/运行时降低 **8‑12×**。 |
| **[16]** | *PINE: Pipeline for Important Node Exploration in Attributed Networks* | **注意力‑驱动图模型** 直接输出节点重要性分数，无需监督标签 | 多种同质/异质属性网络（社交、 citation） | 在 **Top‑K** 重要节点召回率上优于 PageRank、GAT‑Supervised 约 **12‑18 %**。 |

**共性分析**  
- **属性感知** 已成为图嵌入的必备要素（PINE、RicciKGE、FairGHDC），传统结构‑仅模型已难以竞争。  
- **稀疏/专家化**（SparseMoE、Sparse‑HDC）在保持或提升精度的同时显著削减显存，预示大规模基因/材料模型将继续向 **稀疏专家网络** 迁移。  
- **几何自适应**（Ricci Flow、GGTPC）正在成为跨任务、跨数据源的统一调节手段。  

---

### 2️⃣ AI‑驱动化学合成与分子生成

| 编号 | 题目 | 贡献 | 数据/基准 | 关键结论 |
|------|------|------|-----------|----------|
| **[2]** | *Procrustean Bed for AI‑Driven Retrosynthesis: A Unified Framework for Reproducible Evaluation* | **RetroCast**：统一 schema、分层抽样 + bootstrap CI；提供 **SynthArena** 交互式路由检视 | 新建 **Standardized CASP Benchmarks**（共 5k 目标） | *Solvability* 与 **化学有效性**、**真实实验再现率** 之间出现 **“复杂性悬崖”**（搜索‑基方法在长链合成上急剧衰退）。 |
| **[34]** | *Materium: An Autoregressive Approach for Material Generation* | 将 3D 晶体分解为 **token 序列**（元素‑氧化态‑坐标‑格子），使用 **自回归 Transformer** 直接生成完整晶体 | 公开材料库（Materials Project）+ 条件（密度、带隙、磁性） | 训练仅 **数小时**（单 GPU），采样速度比扩散模型快 **> 100×**，且在 **条件命中率** 上超过 Diffusion‑based 基准 10‑15 %。 |

**热点**：**“训练‑无”生成模型（Materium）** 与 **统一评估平台（RetroCast）** 并行发展，说明化学 AI 正从 **模型突破** 进入 **评估、部署** 的标准化阶段。

---

### 3️⃣ 概念漂移与流式优化

| 编号 | 题目 | 方法要点 | 适用场景 | 主要实验 |
|------|------|----------|-----------|----------|
| **[3]** | *TRACE: A Generalizable Drift Detector for Streaming Data‑Driven Optimization* | **Tokenization → 统计特征 → Attention‑based Sequence Learner**；支持 **跨数据集迁移** | 在线广告、工业 IoT、金融时序 | 在 7 大公开 SDDO 基准（包含概念漂移、噪声）上 **F1** 提升 **12‑18 %**，且可以即插即用于 **Ada‑Opt**。 |

**趋势**：漂移检测不再是单纯的统计阈值，而是 **可学习的序列模式**，兼顾 **跨任务迁移
