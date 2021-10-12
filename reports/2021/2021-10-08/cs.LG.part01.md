# 2021-10-08 · cs.LG · Part 1/1

> 论文数：59 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑10‑08 cs.LG 研究动态报告  

**总览**  
本日共收录 59 篇 arXiv 论文，涉及 **大模型训练效率、优化理论、图神经网络（GNN）稳健性、无监督/自监督表征学习、元学习与强化学习、模型可解释性与公平性、以及若干行业应用**。以下按主题划分，先给出热点方向的整体概括，再对每篇论文的核心贡献、方法特性、实验场景进行逐一说明。

---

## 1️⃣ 大模型训练与资源效率  

| 论文 | 关键贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **[1] Speeding up Deep Model Training by Sharing Weights and Then Unsharing** | 提出 **权重共享–解除共享（share‑then‑unshare）** 训练方案，用于堆叠式 Transformer（如 BERT）。理论上证明共享阶段学习公共子空间，解除共享后可继续微调到更优解。 | - 在所有 Transformer 层共享同一组参数直至中期；<br>- 通过梯度分析给出简化模型的收敛保证。 | 在 BERT‑Base/‑Large 上对比标准 Adam 训练，显著降低迭代次数且提升最终 GLUE 分数。 |
| **[4] M6‑10T: A Sharing‑Delinking Paradigm for Efficient Multi‑Trillion Parameter Pretraining** | 通过 **Pseudo‑to‑Real** 策略实现 **10 万亿参数** 预训练，仅 512 GPU、10 天完成，是当前规模的 10 倍。 | - **伪参数**（低精度/低维）先行训练，后期映射到真实参数；<br>- **Granular CPU offloading** 动态把参数切片搬到 CPU，保持 GPU 利用率。 | 在 GPT‑style 语言模型上展示与 GPT‑3/ Switch‑Transformer 相当的 perplexity，同时显著降低能耗（碳足迹）。 |
| **[30] Dataset Condensation with Distribution Matching** | 通过 **分布匹配** 在特征空间直接合成 **超小数据集**（如 10‑50 张）来代替原始大规模训练集。 | - 在多个随机投影的特征空间匹配原始数据的分布；<br>- 省去二阶梯度的双层优化，训练合成样本仅需几分钟。 | 在 CIFAR‑10、ImageNet‑Subset 以及 NAS‑Bench‑301 上，使用合成数据训练的模型在精度上不逊于全数据训练，且在 **NAS** 与 **连续学习** 场景中显著提升效率。 |

**趋势**：共享参数、伪参数与数据压缩成为 **极大模型** 训练的三大方向；理论分析（共享‑解除）正逐步与系统层面的 **CPU‑GPU 异构调度** 融合，指向“**更大更快更绿**”的训练范式。

---

## 2️⃣ 优化理论、隐式正则化与训练稳定性  

| 论文 | 关键贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **[5] Does Momentum Change the Implicit Regularization on Separable Data?** | 证明 **带动量的梯度下降（GDM）** 在线性可分、指数尾损失下仍收敛到 **L₂ 最大间隔**（与普通 GD 相同），即动量不改变隐式正则化。 | - 构造 **新的势函数** 处理动量累积误差；<br>- 扩展至 **SGDM** 与 **Adam**（确定性）同样收敛。 | 合成可分数据、MNIST 二分类实验验证理论预测的收敛路径与最终间隔。 |
| **[49] A Loss Curvature Perspective on Training Instability in Deep Learning** | 通过 **Hessian 曲率** 视角系统分析 **初始化、归一化、学习率预热、梯度裁剪** 等技巧对训练稳定性的影响。 | - 发现 **平坦区域**（低曲率）是高学习率的前提；<br>- 给出 **条件数** 与 **学习率预热** 的等价性解释。 | 在 ResNet、Transformer 系列模型上验证：加入预热或 BN/LayerNorm 能显著降低最高特征值，提升收敛速度。 |

**趋势**：对 **隐式正则化** 与 **曲率调控** 的理论研究日趋细致，已能够为实际的 **优化器设计** 与 **学习率调度** 提供数学依据。

---

## 3️⃣ 图神经网络（GNN）新方法、稳健性与结构学习  

### 3.1 稳定预测与分布迁移  

| 论文 | 关键贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **[2] Stable Prediction on Graphs with Agnostic Distribution Shift** | 首次系统化 **图学习中的不可知分布漂移**（标签/属性漂移）问题，提出 **局部/全局稳健框架**。 | - **局部稳健**：在信息传播时对每个节点的邻居权重重新加权；<br>- **全局稳健正则**：最小化不同环境（日期 / 促销活动）下的训练损失。 | 在 Cora、PubMed、以及 5 天的电商推荐日志上，较 SOTA GCN、GAT 等提升 3‑7% 的准确率。 |
| **[18] Topology‑Imbalance Learning for Semi‑Supervised Node Classification** | 揭示 **拓扑不平衡**（标注节点结构角色差异）对半监督节点分类的隐蔽危害，提出 **Totoro 指标** 与 **ReNode 重加权** 方法。 | - 基于 **标签传播** 的 **影响冲突检测**；<br>- 根据节点在类边界的相对位置自适应调节标注权重。 | 在 Cora、Citeseer、PubMed 上，ReNode 在不同 GNN（GCN、GAT、GraphSAGE）后均提升 2‑5% 的 F1。 |
| **[14] Learning Sparse Graphs with a Core‑periphery Structure** | 直接从 **节点属性** 推断 **稀疏核心‑外围图**，同时学习 **核心分数**。 | - 生成式模型将节点属性映射到 **潜在图结构**，核心节点倾向于密连、外围稀疏；<br>- 端到端 EM‑式推断。 | 在金融、社交网络等 5 类真实数据上，恢复的核心‑外围结构与已有的度中心性、k‑core 结果高度吻合。 |

### 3.2 结构分析与核视角  

| 论文 | 关键贡献 | 方法亮点 |
|------|----------|----------|
| **[17] New Insights into Graph Convolutional Networks using Neural Tangent Kernels** | 通过 **NTK** 解析 GCN‑infinite‑width 极限，解释 **深层 GCN 性能下降** 与 **跳连 (skip‑connection) 改善** 的原因。 |
| **[27] TopoDetect** | 开源 Python 包，可检测 **图嵌入** 是否保留 **度、三角形计数、聚类系数** 等拓扑特征，并可视化。 |
| **[51] Neural Link Prediction with Walk Pooling** | 新的 **WalkPool** 池化层，将 **随机游走转移概率** 与 **注意力加权特征** 结合，显著提升链路预测，特别是对 **环/闭合结构** 敏感的异质图。 |

### 3.3 大规模 / 分布式 GNN  

| 论文 | 关键贡献 | 方法亮点 |
|------|----------|----------|
| **[28] RelaySum for Decentralized Deep Learning on Heterogeneous Data** | 引入 **RelaySum**（基于生成树的均匀信息传播）取代传统 **Gossip**，在 **数据异构** 条件下实现 **通信延迟有限、收敛不受异构影响**。 |
| **[20] 3D Infomax improves GNNs for Molecular Property Prediction** | 仅使用 **2D 分子图** 通过 **自监督** 让 GNN 学到 **隐式 3D 信息**（互信息最大化），在 8 项 QM9 任务上 MAE 平均下降 22%。 |

**趋势**：从 **分布漂移**、**拓扑不平衡** 到 **大规模去中心化**，GNN 的 **稳健性与结构可解释性** 正在成为研究热点；NTK 与信息论工具被用于理论解释，工具化（TopoDetect、RelaySum）加速实际部署。

---

## 4️⃣ 自监督、表示学习与模型压缩  

| 方向 | 代表性论文 | 核心思路 |
|------|-----------|----------|
| **时空模式与模式坍塌** | **[3] ModeRNN** | 引入 **spatiotemporal slots** + 可学习权重，防止 **时空模式坍塌**，对复杂视频序列实现更稳健的预测。 |
| **物理一致的循环网络** | **[6] Kinematically consistent RNN** | 在 LSTM 上加入 **几何约束正则**（特征几何体的 “bulk modulus”），显著降低 $L_1$ / $L_\infty$ 误差。 |
| **元学习的任务自适应损失** | **[7] MeTAL** | 将 **任务自适应的辅助损失** 融入 MAML，提升 Few‑Shot 分类/回归的灵活性。 |
| **核回归与宽网络的守恒律** | **[8] Eigenlearning Framework** | 通过 **保守律** 推导 **KRR** 测试风险闭式解，解释 “deep bootstrap” 与 **对抗鲁棒性**。 |
| **多尺度时空交通预测** | **[15] ST‑GDN** | **层次化图扩散网络** + **多尺度注意力** 捕获局部/全局空间依赖，显著优于 ST‑GCN、DCRNN。 |
| **极端压缩的可适配子空间** | **[35] LCS** | 训练 **可压缩子空间**，在推理时可随资源动态切换稀疏率/量化位宽，无需再训练。 |
| **注入式流的通用逼近** | **[33] Universal Joint Approximation ...** | 证明 **injective flows** 在维度 $m≥3n+1$ 时可以普遍逼近任意嵌入流，提供 **拓扑安全的生成模型**。 |
| **自监督表征的特征子集 (SubTab)** | **[46] SubTab** | 将表格特征划分为 **多个子集**，通过子集间自编码重建学习跨视图表示，取得 **MNIST‑tabular 98.31%** 的 SOTA。 |
| **随机特征的混合 (HRF)** | **[48] Hybrid Random Features** | 将 **Bochner 定理** 拓展至 **softmax / Gaussian** 核，提供 **无偏且误差更小** 的随机特征，可直接用于 **线性注意力 Transformer**。 |
| **NAS 的随机权重评估** | **[56] Accelerating Multi‑Objective NAS** | **Random‑Weight Evaluation (RWE)** 只训练最后一层，实现 NAS 评价由数小时降到 **秒级**，在 CIFAR‑10 / ImageNet 上保持 SOTA 性能。 |

**趋势**：  
- **物理先验 + 自监督**（ModeRNN、Kinematically consistent RNN、3D‑Infomax）正被用于提升时空/几何任务的泛化。  
- **子空间/稀疏化** 与 **随机特征** 让模型在 **资源受限** 环境下仍能保持高效与精度。  
- **理论工具（守恒律、NTK、注入流）** 为 **大规模自监督** 与 **生成模型** 提供可解释的性能上界。

---

## 5️⃣ 元学习、强化学习与决策算法  

| 论文 | 关键贡献 | 方法特色 |
|------|----------|----------|
| **[21] Deep Upper Confidence Bound for Contextual Bandit Ranking** | 将 **深度网络** 与 **UCB** 结合，学习非线性奖励函数，实现 **Top‑K** 多臂排名；提供 **理论 regret 上界**。 |
| **[22] Revisiting Design Choices in Offline Model‑Based RL** | 系统比较 **模型不确定性启发式**（多模型、随机 rollout 长度）与 **贝叶斯优化** 超参数调优，显著提升离线 MB‑RL 的性能。 |
| **[23] Adaptive Sampling for Heterogeneous Rank Aggregation** | 基于 **主动消除** 的采样策略，在 **用户准确度异质** 环境下以更少的比较次数恢复真实排序。 |
| **[24] Showing Your Offline RL Work: Online Evaluation Budget Matters** | 强调 **在线评估预算** 对离线 RL 排名的决定性影响，提出 **Expected Validation Performance** 估计方法，证明 **Behavioral Cloning** 在极小预算下往往更优。 |
| **[31] When Can We Learn General‑Sum Markov Games with Many Players Sample‑Efficiently?** | 首次对 **多玩家一般和 Markov 游戏** 给出 **CCE、CE、Nash** 的多项 **多项式样本复杂度** 上界，利用 **加权 swap regret** 与 **潜在函数**。 |
| **[45] Training Transition Policies via Distribution Matching** | 在 **层级强化学习** 中训练 **Transition Policy**，使用 **Adversarial IRL**
