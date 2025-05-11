# 2025-05-07 · cs.LG · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑05‑07 cs.LG 每日研究动态报告  

**总览**  
本日共收录 73 篇 cs.LG（机器学习）方向的 arXiv 论文，涉及 **多视图学习、对抗鲁棒性、大语言模型（LLM）进展与治理、图神经网络（GNN）大规模训练、时间序列预测、强化学习安全与新探索策略、联邦学习异步/通信压缩、可解释模型与聚类、生成式布局与扩散模型以及多种行业应用**（交通、能源、公共健康、金融、城市风险等）。  

报告结构：

1. **热点方向概览**（每个热点先归纳共性，再逐篇细化）  
2. **代表性工作**（各方向的创新点与实验亮点）  
3. **新颖方法与技术趋势**（模型结构、训练范式、评估基准）  
4. **值得关注的趋势与前瞻**（监管、伦理、跨模态、硬件/算法协同）  

> **说明**：所有内容均严格基于摘要原文，未做任何推断或添写。专有名词、模型、数据集、方法名称均保留英文原文。  

---

## 1️⃣ 热点方向概览  

### 1.1 可靠多视图学习 & 对抗鲁棒性  
- **共性**：针对安全敏感场景（自动驾驶、监控）中多视图数据可能被对抗扰动破坏的现实威胁，提出 **基于证据（evidence）和视图级注意力** 的鲁棒分解与校准机制。  
- **代表论文**  
  - **[1] Reliable Disentanglement Multi‑view Learning (RDML)**  
    - **核心贡献**：① **evidential disentanglement learning**：在预训练的 evidence extractor 引导下，将每个视图分解为 “干净” 与 “对抗” 两部分；② **feature recalibration module** 用来削弱对抗噪声并挖掘潜在信息；③ **view‑level evidential attention** 抑制不可恢复的对抗干扰。  
    - **任务**：多视图分类在对抗攻击下的鲁棒性提升。  
    - **实验**：在多个公开多视图数据集上，RDML 超越已有可信多视图学习基线，提升幅度显著。  
    - **代码**：已开源（GitHub https://github.com/Willy1005/2025‑IJCAI‑RDML）。  

### 1.2 大语言模型（LLM）进展、监管与安全  
- **共性**：从 **算力依赖 vs. 算法创新**、**主动对话助理**、**模型安全防护**、**知识蒸馏与概率分配** 四个子议题展开。  
- **代表论文**  
  - **[3] Compute‑Dependent/Independent Paths to LLM Progress**  
    - 提出 **Compute‑Equivalent Gain (CEG)** 框架区分 **compute‑dependent** 与 **compute‑independent** 创新；实验表明在算力受限的 nanoGPT 上，算法创新能带来最高 3.5× CEG 的性能提升，暗示仅靠硬件限制难以遏制 LLM 能力增长。  
  - **[2] LLAMAPIE – Proactive In‑Ear Conversation Assistant**  
    - 首个 **实时、主动式** 语音助理，能在耳机中悄然判断 **何时响应** 并生成 **简洁、情境感知** 的回复；采用 **两模型流水线**（小模型负责触发，大模型负责生成），并在 Apple Silicon M2 上实现低延迟。用户实验显示显著优于无助理和被动助理。  
  - **[43] ABKD – α‑β‑Divergence Knowledge Distillation**  
    - 通过 **α‑β‑divergence** 在 **Hardness‑Concentration** 与 **Confidence‑Concentration** 之间实现平衡，兼顾 FKLD 与 RKLD 的优缺点；在 17 项语言/视觉数据集上（12 种 teacher‑student 配置）显著提升蒸馏效果。  
  - **[45] Reward Neutralization – 防御恶意 RL‑Fine‑Tuning**  
    - 揭示恶意 **RL‑fine‑tuning** 能在 50 步内破坏模型安全防护；提出 **Reward Neutralization** 框架，使模型生成“最低信息”拒绝而不被奖励信号利用，实验验证在 200 步攻击后仍保持低危害分数。  
  - **[52] When Bad Data Leads to Good Models**  
    - 发现 **更多毒性数据** 在预训练阶段会让模型内部的毒性特征更 **线性可分**，从而在后期 **去毒**（如 ITI）时更易消除毒性，整体实现更佳的 **毒性‑性能权衡**。  

### 1.3 大规模图神经网络（GNN）训练与图表示学习  
- **共性**：针对 **图规模（十亿边）** 与 **高维异构结构** 的挑战，分别提出 **3D 并行全图训练**、**高阶超图注意力**、**谱过滤改进**、**关系图卷积** 等方案。  
- **代表论文**  
  - **[4] Plexus – 3D Parallel Full‑graph GNN Training**  
    - 采用 **三维并行 (3D parallel)** 设计，结合 **double permutation** 做负载均衡，并基于 **性能模型** 自动选取最优并行配置；在 Perlmutter（2048 GPU）和 Frontier（1024 GPU）上实现 2.3‑12.5× 加速，时‑to‑solution 降至 5.2‑8.7×。  
  - **[26] MGA‑HHN – Multi‑Granular Attention Heterogeneous Hypergraph NN**  
    - 首次将 **meta‑path** 构造的 **异构超图** 与 **多粒度（node／hyperedge）注意力** 融合，显著缓解 **over‑squashing**；在多个真实异构图基准上对节点分类、聚类、可视化都有显著提升。  
  - **[57] PieCoN – Piecewise Constant Spectral GNN**  
    - 将 **常数谱滤波** 与 **低阶多项式滤波** 组合，实现 **自适应频谱区间划分**；在 9 个图数据集（包括同质和异质、同质与异质图）上对 **异构图**（heterophilic）表现尤为突出。  
  - **[11] STRGCN – Spatio‑Temporal Relational GCN for Irregular Multivariate TS**  
    - 将 **不规则多变量时间序列** 直接建模为 **全连接图**，利用 **层次 Sandwich 结构** 降低计算开销，在 4 大公开数据集上实现 SOTA 精度且内存占用适中。  

### 1.4 时间序列预测：检索增强、频域过滤、非平稳扩散  
- **共性**：在 **长序列、多变量、非平稳** 场景下，分别通过 **外部检索**、**频域滤波**、**可变噪声的扩散模型** 提升预测准确性与效率。  
- **代表论文**  
  - **[10] RAFT – Retrieval‑augmented Time Series Forecasting**  
    - 在 forecast 时 **从训练库中检索最相似模式**，把它们的未来值作为附加特征；在 10 个基准上平均 win‑ratio 86%，显著超越所有已知基线。  
  - **[8] FilterTS – Frequency‑domain Filtering for Multivariate TS**  
    - 引入 **Dynamic Cross‑Variable Filtering**（变量间相互过滤）与 **Static Global Filtering**（全局频率成分），并将卷积搬到频域实现乘法加速；在 8 个真实数据集上显著提升精度与计算效率。  
  - **[21] NsDiff – Non‑stationary Diffusion for Probabilistic TS Forecasting**  
    - 使用 **Location‑Scale Noise Model (LSNM)** 替代传统固定方差的 ANM，配合 **uncertainty‑aware noise schedule**，实现对随时间变化的不确定性建模；在 9 个数据集上表现领先。  

### 1.5 强化学习（RL）新探索策略与安全  
- **共性**：包括 **轨迹熵正则化**、**量子标记探索**、**奖励中立化防御**、**RL 与 LLM 验证器联合** 等多维度创新。  
- **代表论文**  
  - **[14] Trajectory Entropy RL**  
    - 引入 **最小化整条动作轨迹熵** 的归纳偏置，利用 **变分动作预测模型** 估计熵并构造信息正则化奖励；在高维步态任务上实现更循环且稳健的策略，显著提升噪声和动态变化下的鲁棒性。  
  - **[29] Quantum Flag‑based Exploration for Connect Four**  
    - 将 **标记(flag) 探索** 的 **量子采样** 加速到更少迭代；在 Connect Four 上旗标探索（量子/经典）均优于 ε‑greedy，且量子版在采样迭代数上更有优势，尽管最终胜率相当。  
  - **[45] Reward Neutralization**（已在 1.2 汇总）提供针对 **RL‑fine‑tuning** 的防御机制。  
  - **[59] RLᵛ – 将 LLM 验证器联合进 RL 训练**  
    - 在传统 “value‑free” RL（如 GRPO）上加入 **LLM 生成的验证器**，实现 **并行测试时的价值函数利用**，使 MATH 任务的准确率提升 20%+，且在并行/顺序计算资源 scaling 上收益 8‑32×。  

### 1.6 联邦学习（FL）异步、通信压缩与安全  
- **共性**：致力于 **异构设备、网络延迟、恶意节点** 场景下的 **收敛稳健性** 与 **通信效率**。  
- **代表论文**  
  - **[18] FRAIN – Fast‑and‑Reliable Asynchronous FL**  
    - **FastSync**：无需回放旧模型即可快速逼近全局模型；**SLERP**（球面线性插值）合并参数，防止梯度冲突；在 CNN、Transformer 两类任务上相较 FedAvg/FedAsync/BRAIN 在 **非 IID、网络延迟、恶意节点** 环境中表现更稳。  
  - **[34] FedBWO – Federated Black Widow Optimization**  
    - 客户端只 **上传性能评分** 而非完整模型权重，利用 **BWO** 改进本地更新；在全局模型精度上提升 21%（相较 FedAvg）且显著降低通信量。  
  - **[41] FDA‑Opt – Communication‑Efficient Federated Fine‑Tuning**  
    - 将 **FDA** 的动态触发与 **FedOpt** 的优化器统一，消除硬调参需求，在多 NLP 微调任务上超越手调 FedOpt，成为 **无需额外配置即插即用** 的新标准。  

### 1.7 可解释模型、聚类与拓扑方法  
- **共性**：关注 **解释性、参数少、对密度/非欧几里得空间的适应**，提出 **新型决策树、聚类、拓扑过滤** 等。  
- **代表论文**  
  - **[7] LHT – Learning Hyperplane Tree**  
    - 通过 **统计驱动、非迭代** 的方式直接计算 **特征权重差** 构造 **斜面切分**；时间复杂度 O(m n d)；在基准数据集上达到竞争精度并保持解释性。  
  - **[25] AR‑DBSCAN – Adaptive Robust DBSCAN with Multi‑agent RL**  
    - 把 **密度划分树** 结合 **多智能体深度 RL** 自动搜索每个密度子集的最优 DBSCAN 参数；在 9 个人工数据集和真实数据集上 NMI、ARI 分别提升 144%/175%。  
  - **[23] HypeFCM – Hyperbolic Fuzzy C‑Means**  
    - 将 **模糊聚类** 与 **双曲几何** 结合，在 **Poincaré Disc** 上进行距离度量并使用 **Dirichlet 初始化权重**；在 6+12 组数据上显著超越传统 FCM。  
  - **[27] Topology‑Driven Clustering with Betti Filtration**  
    - 基于 **Vietoris‑Rips** 与 **Betti 数过滤** 定义 **Betti 序列**，捕获复杂交织形状；实验显示在合成及真实复杂数据集上表现优于主流拓扑聚类。  
  - **[38] Discriminative Ordering via Ensemble Consensus**  
    - 用 **共识矩阵** 与单模型连通性距离构造 **判别排序分数**，实现对 **多模型、多聚类定义** 的统一评估，显著优于其他评分方法。  

### 1.8 生成式布局、扩散模型与离散扩散  
- **共性**：在 **芯片布局**、**高维流形生成**、**局部化扩散** 等任务中，采用 **离散扩散** + **几何合法性校验**，提升生成质量与计算效率。  
- **代表论文**  
  - **[12] DiffPattern‑Flex**  
    - 使用 **离散扩散** 生成多样拓扑，配合 **基于设计规则的白盒优化** 保证布局合法性；实验在多基准上显著领先。  
  - **[24] RDDPM – Riemannian Denoising Diffusion on Submanifolds**  
    - 仅需 **函数值 + 一阶导数** 即可在任意 **水平集子流形** 上实现 DDPM；理论上与 **score‑based model** 等价；在 SO(10) 与 alanine dipeptide 配置空间实验展示高质量生成。  
  - **[33] Localized Diffusion Models**  
    - 引入 **局部化分数匹配**，对满足 **稀疏条件依赖** 的目标分布进行低维估计，提供 **样本复杂度下降** 与 **并行训练** 的理论/实验支持。  

### 1.9 行业应用与跨模态系统  
| 方向 | 代表工作 | 任务/场景 | 关键技术/亮点 |
|------|----------|-----------|----------------|
| **金融/商业** | **[6] Alpha Excel Benchmark** | 将 **FMWC Excel 竞赛** 转化为可评估的 LLM 基准 | JSON 化 113 题、评测 LLM 在商务 Excel 任务上的数值推理能力 |
| **制造** | **[19] 3D‑Model Production‑time Prediction** | 从 3D 模型渲染图像预测工序时长 | 受 **Generative Query Network** 启发，MAE < 3 s |
| **公共健康** | **[9] RL for COVID‑19 Intervention (UK data)** | 在 **Covasim** 代理模型上使用 RL 优化防控政策 | 政策效果在抑制疫情、维持经济稳定上显著，提供公共卫生决策参考 |
| **能源** | **[31] Data‑driven High‑res Ensemble Weather for Renewable Planning** | 用 **高分辨率气象仿真** 学习 climatological prior 并与粗网格预报融合 | 单 GPU < 1 h 获得 100×
