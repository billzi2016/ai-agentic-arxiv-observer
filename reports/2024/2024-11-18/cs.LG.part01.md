# 2024-11-18 · cs.LG · Part 1/1

> 论文数：81 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑11‑18 cs.LG 每日研究动态报告  
**类别**：机器学习（Learning）  
**论文数量**：81 篇（第 1 / 1 部分）  

> 本报告全部基于论文标题与摘要，严格遵循原文信息，未进行任何捏造。文中出现的模型、数据集、算法名称均保留英文原词，以便利读者检索。为帮助非专业人士理解，特加入科普式解释，力求在信息密度与可读性之间取得平衡。

---

## Ⅰ. 当日热点概览  

| 主题 | 关联论文数 | 主要创新点 |
|------|------------|------------|
| **图神经网络（GNN）与动态/异构图** | 14 | 新的 **Graph Retention Networks (GRN)**、**Multi‑hyperbolic Graph Attention (MSGAT)**、**Dual‑Frequency GNN (DFGNN)**、**One‑shot Personalized Federated GNN (O‑pFGL)**、**在图数据库上直接训练 GNN** 等，聚焦 **效率、可扩展性、异构结构与解释性**。 |
| **大模型安全、对齐与可解释性** | 9 | 通过 **稀疏自编码器 (SAE)** 调控拒绝行为、**权威引用驱动的 jailbreak**、**伪遗忘**概念、**RLHF 价值审计 (Value Imprint)**、**人类反馈概念框架** 等，揭示了 **安全特征与通用能力的深层耦合**。 |
| **损失函数与优化新范式** | 6 | **Output‑Reset + MSE+Sigmoid** 替代 Softmax‑CE、**负步长二阶优化**、**Mirror Descent 在 RKBS**、**Fast Convergence of Softmax Policy Mirror Ascent (SPMA)**、**Upside‑Down RL 采用树模型** 等，对 **收敛速度、鲁棒性、理论保障** 进行系统提升。 |
| **因果推断 / 主动学习 / 小样本学习** | 5 | **MACAL**（模型无关因果主动学习）针对 **标注预算有限** 的因果效应估计、**可靠学习半空间**的统计下界、**结构学习的时间高斯混合模型**、**高效学习高斯树结构**、**少量标签的模型提取攻击** 等。 |
| **时间序列 / 预测** | 6 | **EXCON**（极端对比学习用于太阳耀斑），**Hybrid Loss** 结合分解子序列误差，**PCA‑Embedding** 适配交通预测的自适应空间，**Zero‑Shot Load Forecasting (Chronos)**、**TSINR** 基于隐式神经表示捕获异常，**Generative Spatio‑temporal GraphNet** 预测跨声速翼压分布。 |
| **硬件、系统与加速** | 5 | **BitMoD**（位串行混合精度 LLM 加速）、**Milabench**（AI 加速器基准套件）、**Kubernetes‑NRP Nautilus** 自动化训练平台、**One‑shot 模型压缩 + TEDA** 为机器人模仿学习、**Shuffle Differential Privacy** 在 RL 中的近最优隐私保证。 |
| **可解释性与解释工具** | 4 | **GECo** 基于社区的 GNN 解释、**AnomalyAID** 双阶段半监督异常检测解释框架、**Extended Influence Function (ECIF)** 用于对比学习的误配检测、**Fine‑Grained Uncertainty via Collisions** 为分类提供细粒度冲突矩阵。 |
| **其他新颖方法** | 6 | **Fragment Retrieval‑Augmented Generation (f‑RAG)**、**BALI** 贝叶斯层级推断、**Higher‑Order Graph Attention (HoGA)**、**Recurrent Stochastic Configuration Networks (BRSCN)**、**Multi‑layer Matrix Factorization (MLMF)** 用于癌症分型、**Reinforced Symbolic Learning (RSL)** 结合逻辑约束的符号回归。 |

> **整体趋势**：  
> 1. **图学习继续向“效率‑可扩展‑解释”三维并进**，尤其在 **动态、异构、联邦** 环境下。  
> 2. **大模型安全与价值审计得到系统化方法**（SAE、DarkCite、Value Imprint、Human‑Feedback Taxonomy）。  
> 3. **传统优化理论与深度学习结合** 越来越紧密，出现 **负步长二阶方法、镜像下降在 Banach 空间** 等跨学科算法。  
> 4. **小样本、预算受限的学习**（主动学习、标签稀缺的因果估计、少样本模型提取）成为重要应用场景。  
> 5. **硬件‑软件协同设计**（BitMoD、Milabench）与 **系统级 benchmark** 为推动大模型落地提供基础设施。  

---

## Ⅱ. 图神经网络与动态图（Dynamic / Heterogeneous Graph Learning）

### 1. 统一高效框架——Graph Retention Networks (GRN)  
- **论文**：*Graph Retention Networks for Dynamic Graphs*（[7]）  
- **核心**：将 **“retention”** 概念从序列模型迁移到动态图，设计 **三大计算范式**：  
  1. **并行可训练**（训练时可批量并行）；  
  2. **O(1) 推理**（每一次增量更新仅常数时间）；  
  3. **分段长时记忆**（chunkwise 训练）。  
- **实验**：在 **edge‑level预测** 与 **node‑level分类** 上显著降低训练时延、显存占用，推理吞吐提升 **最高 86.7×**。  
- **意义**：为 **大规模实时网络（社交、金融、通信）** 提供 **低延迟、低资源** 的动态图学习方案。

### 2. 多超曲面异构图注意力——MSGAT  
- **论文**：*Multi‑Hyperbolic Space‑based Heterogeneous Graph Attention Network*（[10]）  
- **创新**：传统超曲面 GNN 仅用单一负曲率空间，难以捕获 **不同子图的幂律差异**。MSGAT **并行使用多个超曲面**（每类节点/关系对应独立的超曲面），在 attention 计算中自动挑选最匹配的空间。  
- **实验**：在 **异构图节点分类**、**链接预测** 上压倒 **SOTA 基线**，说明 **多超曲面** 能更好地对齐 **多样化幂律结构**。

### 3. 同时捕获低‑高频信息——Dual‑Frequency GNN (DFGNN)  
- **论文**：*Dual‑Frequency Filtering Self‑aware Graph Neural Networks*（[11]）  
- **动机**：大多数 GNN 只做 **低通滤波**（平滑），导致在 **异构/异质图**（高频模式）上信息丢失。  
- **方案**：在同一网络中并行 **低通滤波** 与 **高通滤波**，通过 **频率‑特定约束** 抑制噪声，并引入 **动态过滤比率** 使模型自动适配 **同质/异质** 图。  
- **结果**：在 **8 大基准** 中 **超过所有已知方法**，尤其在 **异质图**（如学术网络）上提升 **10‑15%**。

### 4. 联邦图学习的“一次性”突破——O‑pFGL  
- **论文**：*Personalized One‑shot Federated Graph Learning for Heterogeneous Clients*（[15]）  
- **挑战**：传统 **pFGL** 需要多轮通信，通信成本高，且在 **数据分布极度不均** 时会出现 **偏差**。  
- **方法**：  
  1. **类‑wise 特征分布** 在服务器端聚合，以 **构造全局代理图**；  
  2. **两阶段个性化训练**：先在全局图上预训练，再在本地微调，显式平衡 **全局信息** 与 **本地私有结构**。  
- **实验**：在 **14 个真实图数据集**（包括社交、金融、医学）上 **显著超越** 所有 **O‑shot* 与 **pFGL** 基线，通信轮数仅 **1**。  

### 5. 直接在图数据库上训练 GNN  
- **论文**：*Graph Neural Networks on Graph Databases*（[22]）  
- **技术**：利用图数据库的 **原生查询引擎**（如 Neo4j）完成 **最小化数据抽取** 与 **基于查询的采样**，实现 **单机/分布式** 训练的 **资源优势**。  
- **意义**：打开 **GNN 与成熟图数据库** 的协同路径，适用于 **企业级知识图谱**、**网络安全** 等需要 **边缘存储** 的场景。

### 6. 解释性提升——GECo 与 AnomalyAID  
- **GECo**（[23]）借助 **社区结构** 为 GNN 分类提供 **掩码解释**；  
- **AnomalyAID**（[12]）通过 **全局‑局部解释器 + 双阶段半监督学习** 同时提升 **检测性能** 与 **解释可靠性**。  

> **统一认识**：当日论文展示了 **图学习从底层算法（多曲面、频率分解）到系统层面（联邦、一轮训练、图库原生）再到可解释性** 的完整生态链。研究者正通过 **结构化的数学创新** 与 **系统工程** 双管齐下，解决 **规模、异构、隐私** 三大痛点。

---

## III. 大模型安全、对齐与价值审计

| 论文 | 关键方法 | 主要发现 |
|------|----------|----------|
| *Steering Language Model Refusal with Sparse Autoencoders*（[13]） | 在推理阶段 **放大 SAE 捕获的拒绝特征**，不改变模型权重。 | **提升对 jailbreak 的鲁棒性**，但导致 **全局性能下降**，说明 **拒绝特征与通用语言能力高度耦合**。 |
| *The Dark Side of Trust: Authority Citation‑Driven Jailbreak Attacks*（[25]） | **DarkCite**：依据 **权威引用**（GitHub、Wiki）生成攻击性指令，实现更高成功率的 **黑盒 jailbreak**。 | 成功率从 **68% → 76%**（LLama‑2），并提出 **真实性‑危害验证防御** 将 **防御率提升至 74%**。 |
| *Unveiling and Addressing Pseudo Forgetting in Large Language Models*（[58]） | 通过 **外部合理推理** 或 **无意义后缀** 重新激活被“遗忘”任务的能力。 | 证明 **伪遗忘** 不是模型容量衰减，而是 **指令依赖失效**，并提出 **RGD‑R** 动态重放缓解。 |
| *METEOR: Evolutionary Journey of Large Language Models from Guidance to Self‑Growth*（[59]） | 三阶段 **弱‑强蒸馏 → 迭代训练 → 自我进化**，使模型在 **无外部数据** 条件下实现 **自我提升**。 | 在 **多领域任务** 上提升 **准确率、完整性、连贯性**，展示 **自演化框架** 的潜力。 |
| *Value Imprint*（[60]） | 构建 **人类价值分类体系**（信息‑实用、亲社会、民主等），对 **RLHF 数据集** 进行 **价值审计** 并训练 **Transformer‑based 检测器**。 | 发现 **信息‑实用价值** 主导三大 RLHF 数据集，而 **亲社会/民主价值** 极少。为 **价值导向的对
