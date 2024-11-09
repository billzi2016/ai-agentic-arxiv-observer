# 2024-11-04 · cs.LG · Part 1/1

> 论文数：94 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑11‑04  cs.LG（机器学习）日度研究动态报告**  
（共 94 篇论文，约 7 800 字，全文中文，所有专有名词、模型/数据集/方法名称均保留原英文）

---

## 一、热点方向概览

| 序号 | 方向 | 关键关键词 | 代表性工作（论文编号） |
|------|------|------------|------------------------|
| 1 | **图神经网络（GNN）稳健性与可解释性** | contractive GNN、SVD 正则化、High‑Pass GCN、UID、ELU‑GCN、GraphXAIN、图聚类（DPSM、Green‑function 改进） | [1]、[10]、[62]、[65]、[81]、[6]、[7] |
| 2 | **联邦学习（FL）与个性化** | FedReMa、FPPL、FedMoE‑DA、FedGPL、FedPID、FedGNN‑EEG | [12]、[24]、[45]、[33]、[53]、[67] |
| 3 | **强化学习与 RLHF** | SALSA、Reward Machine、N‑gram Induction Heads、In‑Context RL、Dynamic Weight DQN | [8]、[3]、[28]、[85] |
| 4 | **数据隐私、离线学习与模型忘记** | CUDA、AdaProb、Model‑Integrity、DP‑SGD、差分隐私 Power Method、R+R、Random Network Distillation (RND‑DAgger) | [2]、[88]、[41]、[37]、[26]、[21] |
| 5 | **自监督学习（SSL）理论与数据增强** | VICReg、Barlow Twins、Spectral Contrastive Loss、Intrinsic Dimension、信息不平衡 | [5]、[30]、[51] |
| 6 | **时间序列预测与异常检测** | ElasTST、TAMA、HP‑GCN、变长预测、Loss‑at‑Risk | [17]、[78]、[10]、[84] |
| 7 | **蛋白质、结构生物与生物大模型** | MeToken、Bridge‑IF、ProteinTTT、Compute‑Optimal Protein LM、ViTally Consistent | [19]、[46]、[43]、[52]、[87] |
| 8 | **LLM 对齐、可解释性与安全** | SALSA、EXAGREE、R‑CaI、Formal Theorem Proving、Prompt Turing‑Completeness、Feedback Manipulation、Physical‑Safety Benchmark | [8]、[27]、[13]、[14]、[31]、[70]、[71] |
| 9 | **新型模型结构与推理效率** | Quasi‑Weightless Transformer、Activation‑Sparsity、Mamba‑PDE、LayerDAG、Sparse Autoencoder‑Allocation | [11]、[73]、[22]、[72]、[47] |
|10 | **公平、鲁棒与解释冲突** | EXAGREE、VFair、Rawlsian Fairness、Intersectionality、Stakeholder‑Aligned Explanation | [27]、[79]、[86] |
|11 | **其它新颖方法** | Best‑Arm Identification（指数尾停机）、Unimodal Bandits、Causal Discovery (LZ)、Certainty Ratio、Semiparametric Conformal Prediction、Dynamic Weight Adjusting DQN | [9]、[23]、[20]、[29]、[44]、[85] |

> **趋势总结**  
> - **从“模型规模 → 结构/训练效率”**：Quasi‑Weightless Transformer、Activation‑Sparsity、Mamba‑PDE 等工作展示了在保持或提升精度的前提下，大幅削减算力/能耗。  
> - **从“中心化学习 → 多方协同/隐私保护”**：联邦学习系列（FedReMa、FedMoE‑DA、FedGPL）与差分隐私/模型忘记技术并行发展，凸显隐私合规已成主流需求。  
> - **从“经验驱动 → 理论指引”**：对比数据增强的 kernel 分析、VAE 内在维度、Gauss‑Newton 条件数等提供了可解释的设计原则。  
> - **从“单任务 → 多任务/跨模态”**：TableGPT2、TAMA、LayerDAG 等模型把 **表格/时间序列/图结构** 跨模态信息统一到大模型框架，实现了少样本、few‑shot 能力。  
> - **从“对齐 → 可控安全”**：RLHF（SALSA）、EXAGREE、Feedback‑Manipulation 等工作共同聚焦 **人类价值对齐、解释一致性**，并对潜在风险提出检测/缓解手段。

下面对每个热点方向进行**细致梳理**，并逐篇说明论文核心贡献、方法要点、实验对象与评估。

---

## 二、热点方向深度拆解

### 1. 图神经网络（GNN）稳健性、可解释性与聚类

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **[1]** | *A General Recipe for Contractive Graph Neural Networks* | 提出 **SVD 正则化** 使任意 GNN 具备 **收缩（contractive）** 性质，从而降低 Lipschitz 常数，提高模型 **稳定性、泛化与鲁棒性**。 | 推导了更新步收缩的充分条件；在参数约束上加入奇异值上界；对比实验展示对噪声/对抗攻击的提升。 | 多领域图数据（社交网络、推荐系统、蛋白质相互作用） |
| **[10]** | *High‑Pass Graph Convolutional Network for Enhanced Anomaly Detection* | 首次在 **频域** 引入 **高通滤波**（HP‑GCN），捕获异常节点的高频信号；对 **孤立节点** 使用独立的 MLP 编码。 | 结合图分割（connected subgraph vs isolated）并在四大真实图数据集上实现 **96%‑99%** 检测率。 | YelpChi、Amazon、T‑Finance、T‑Social |
| **[62]** | *On the Utilization of Unique Node Identifiers in Graph Neural Networks* | 分析 **唯一节点标识符（UID）** 带来的 **非置换等变性** 问题；提出 **对比损失正则化** 让 UID 保持等变性，提升 **外推与泛化**。 | 在 BREC 基准上实现 SOTA；理论上证明等变正则化的优势。 | 多种图分类/回归基准 |
| **[65]** | *Enhancing the Influence of Labels on Unlabeled Nodes in Graph Convolutional Networks* | 两阶段框架 **ELU‑GCN**：① 通过图学习得到 **ELU‑graph** 改善标签传播；② 引入 **图对比学习** 捕获 ELU‑graph 与原图的互补信息。 | 给出 **泛化上界** 的理论证明；实验显示在稀疏标签场景下显著提升精度。 | Cora、Citeseer、PubMed 等半监督节点分类 |
| **[81]** | *GraphXAIN: Narratives to Explain Graph Neural Networks* | 用 **LLM** 将传统子图/特征重要性解释转化为 **自然语言叙事**；模型‑解释器无关。 | 人类调研显示可理解性、满意度等四项指标大幅提升；与其它解释器组合进一步提升可信度。 | 多真实图数据集（MUTAG、PROTEINS） |
| **[6]** | *Clustering Based on Density Propagation and Subcluster Merging*（DPSM） | 基于 **密度传播** 与 **子簇合并** 的新聚类算法，自动确定簇数且 **无需全对全距离**，适用于 **图空间**。 | 密度传播保证 **声称与完整性**；引入 **CluCut** 度量指导合并终止。 | 合成图、社交网络、图像超像素 |
| **[7]** | *Fast Semi‑supervised Learning on Large Graphs: An Improved Green‑function Method* | 对经典 **Green‑function** 半监督学习进行 **优化视角** 重新解释；在稀疏大图上加入 **高斯消元 + Anchor 图** 加速。 | 在全连接图上等价于原方法；在稀疏图上显著提升 **效率、稳定性**。 | 大规模网络（Reddit、Open Graph Benchmark） |
| **[33]** | *Against Multifaceted Graph Heterogeneity via Asymmetric Federated Prompt Learning*（FedGPL） | 在联邦图学习环境中，引入 **Prompt‑Based 知识迁移**，解决 **图数据异质性+任务异质性** 双重挑战。 | **HiDTA** 实现层级转移聚合；**VPG** 动态生成图结构消除冗余。 | 大规模联邦图基准（OGB‑MAG、Reddit‑Fed） |
| **[55]** | *Do graph neural network states contain graph properties?* | 通过 **诊断分类器** 检验 GNN 表征是否隐含 **图理论属性**（如直径、社团系数），为 **模型内部解释** 提供量化手段。 | 实验遍历多种 GNN 架构（GCN、GAT、GraphSAGE）与数据集，揭示不同层次对属性的编码差异。 | 合成图、真实网络 |
| **[20]** | *Causal Discovery and Classification Using Lempel‑Ziv Complexity* | 使用 **LZ 复杂度** 定义因果度量，并基于此构造 **因果决策树**；在因果生成数据上显著优于 Gini 决策树。 | 同时提供 **距离度量** 用于相似度聚类。 | 合成因果模型、UCI 数据集 |

**共性洞察**  
- **频域与结构信息的结合**（HP‑GCN、DPSM）正成为捕获异常或稀疏结构的关键。  
- **可解释性需求推动跨模态解释**（GraphXAIN）以及 **诊断分类器** （[55]）的模型层级分析。  
- **稳健性提升手段** 多元化：正则化（SVD）、对抗训练、标签过滤（ELU‑GCN）以及 **UID 等变正则化**。  

---

### 2. 联邦学习、个性化与高效协同

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **[12]** | *FedReMa: Improving Personalized Federated Learning via Leveraging the Most Relevant Clients* | 通过 **最大差异分段（MDS）** 挖掘 **类间相似度**，实现 **自适应协同**；特征提取器与分类器分别聚合，以适配其不同角色。 | 引入 **关键协同期（CCP）**，在此期间使用相似度最高的客户端；非 CCP 阶段利用历史最相关客户端进行聚合。 | FEMNIST、CIFAR‑10、真实医疗数据 |
| **[24]** | *FPPL: An Efficient and Non‑IID Robust Federated Continual Learning Framework* | **Prototype‑Augmented Prompt Learning**，在 **无回放** 条件下完成 **联邦增量学习**；利用 **全局原型对比学习** 抑制非 IID 带来的漂移。 | 轻量级 Prompt + 原型融合；服务器侧利用上传原型做分类器去偏置。 | MNIST‑Seq、Rotated CIFAR‑10、TinyImageNet‑FCL |
| **[45]** | *FedMoE‑DA: Federated Mixture of Experts via Domain Aware Fine‑grained Aggregation* | 将 **Mixture‑of‑Experts（MoE）** 引入联邦学习，提出 **Domain‑aware 细粒度聚合** 与 **P2P 同步**，显著降低 **通信开销**。 | 对 **专家子模型** 进行 **领域相似性加权**；利用点对点（P2P）同步最相关专家。 | FEMNIST、Shakespeare、真实金融时间序列 |
| **[33]** | *FedGPL*（已在 GNN 部分介绍） | 在 **图联邦** 环境中实现 **Prompt‑Based 异构任务迁移**。 | HiDTA、VPG 两层次知识蒸馏。 |
| **[53]** | *FedPID: An Aggregation Method for Federated Learning* | 受 **PID 控制** 启发的
