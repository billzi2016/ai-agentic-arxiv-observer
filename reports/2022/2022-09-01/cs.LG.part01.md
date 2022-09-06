# 2022-09-01 · cs.LG · Part 1/1

> 论文数：40 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑09‑01  cs.LG 当日研究动态报告**  
（共 40 篇论文，全文基于摘要撰写，未加入任何推断或未出现的信息）

---

## 1. 报告概览  

本日报告围绕 **四大热点方向** 展开：

| 热点方向 | 关键技术关键词 | 代表性论文（编号） |
|---|---|---|
| **联邦学习 & 隐私‑效用权衡** | 联邦学习、标签分布偏斜、在线数据选择、隐私‑效用‑效率三难、单循环梯度估计 | 2、4、6、12 |
| **物理‑驱动 / 可解释模型** | 隐式微分方程、Physics‑Guided NN、时空微分方程网络、热应力预测 | 1、5、38 |
| **图结构与子图表征** | 异构图、子图信息最大化、图核信息量、动态图生成、稀疏注意力硬件加速 | 8、13、17、26、33、25 |
| **强化学习、持续学习与多模态融合** | 连续强化学习、上下文聚类、经验回放、Transformer 世界模型、渐进融合、协作噪声 | 11、21、22、23、24、39、9、31 |

其余论文分布在 **电池健康估计、元学习、损失函数几何、机器学习安全与公平、化学空间探索、模型选择** 等方向。下面按 **热点方向** 逐一展开，随后给出 **新颖方法** 与 **值得关注的趋势**。

---

## 2. 热点方向详解  

### 2.1 联邦学习 & 隐私‑效用‑效率三难  

| 编号 | 题目 | 核心贡献 | 方法特点 | 实验/应用 |
|------|------|----------|----------|------------|
| **[2]** | *Federated Learning with Label Distribution Skew via Logits Calibration* | 发现传统 softmax‑cross‑entropy 在标签分布偏斜（Label Distribution Skew，LDS）下会导致局部模型对少数类严重过拟合或遗漏；提出 **FedLC** 通过 **logits 校准**（依据每类出现概率加入成对标签间距）实现细粒度交叉熵。 | 理论分析给出梯度偏差界，实验证实在多种联邦数据集上显著提升全局模型精度；可与其他 FL 方法无缝集成。 |
| **[4]** | *To Store or Not? Online Data Selection for Federated Learning with Limited Storage* | 首次系统研究 **设备存储限制** 对 FL 收敛的影响；提出 **ODE**（Online Data sElection）框架，用 **数据价值度量**（具理论收敛保证）指导设备只保留 “有价值” 样本。 | 在工业数据集及三公开数据集上实现 **2.5× 训练加速** 与 **6% 精度提升**；对流式数据、边缘存储场景具实用价值。 |
| **[6]** | *Trading Off Privacy, Utility and Efficiency in Federated Learning* | 从统一框架出发，给出 **No‑Free‑Lunch (NFL) 定理**：在特定情境下不可能 simultaneously 达到最佳隐私、效用、效率。 | 对 **随机化、同态加密、秘密共享、压缩** 四类主流保护机制给出下界分析，为参数选取提供理论指南。 |
| **[12]** | *Versatile Single-Loop Method for Gradient Estimator: First and Second Order Optimality, and its Application to Federated Learning* | 提出 **SLEDGE**（Single‑Loop Gradient Estimator），单循环、无需周期性全梯度刷新，却实现 **近乎最优的梯度复杂度**；兼具 **一阶&二阶** 最优性及在 PL 区域的指数收敛。 | 将 SLEDGE 嵌入 FL 中，在本地预算足够、客户端 **Hessian 异构度低** 时，所需通信轮数明显少于 FedAvg、SCAFFOLD、Mime。 |

**共性与差异**  

- **共性**：均聚焦 **联邦学习的系统瓶颈**（标签偏斜、存储、隐私‑效用‑效率、梯度估计），并通过 **理论分析 + 实验验证** 给出可直接落地的改进方案。  
- **差异**：  
  - [2] 侧重 **标签层面的统计偏斜**，通过 **logits 校准** 直接在损失函数层面缓解。  
  - [4] 关注 **数据层面的存储限制**，提出 **online 价值评估** 与 **协同选择** 的框架。  
  - [6] 站在 **信息论/优化理论** 视角，给出 **trade‑off 下界**，强调不可同时最优的本质。  
  - [12] 关注 **优化算法层面**，提出 **单循环** 的 **梯度估计器**，兼顾 **一阶/二阶** 最优性并直接用于 FL。  

### 2.2 物理‑驱动与可解释深度模型  

| 编号 | 题目 | 核心贡献 | 方法特点 | 实验/应用 |
|------|------|----------|----------|------------|
| **[1]** | *Continuous-time Particle Filtering for Latent Stochastic Differential Equations* | 将 **粒子滤波** 推广到 **连续时间**，形成 **continuous latent particle filters**，可替代变分后验在 **latent neural SDE** 中的推断。 | 在多种 **latent neural SDE** 基础模型上实现更好 **似然估计** 与 **序列预测**。 |
| **[5]** | *STDEN: Towards Physics-Guided Neural Networks for Traffic Flow Prediction* | 将 **潜在势能场** 假设引入交通流，构建 **Spatio‑Temporal Differential Equation Network (STDEN)**，实现 **物理可解释** 与 **深度性能** 双赢。 | 在北京三实测交通数据集上显著超越 SOTA；案例分析显示模型捕捉到城市交通的物理机理。 |
| **[38]** | *Physics-informed MTA‑UNet: Prediction of Thermal Stress and Thermal Deformation of Satellites* | 将 **多任务注意力 UNet** 与 **物理信息 (PDE residuals)** 融合，使用 **不确定性‑加权** 进行多任务损失平衡。 | 在卫星母板热应力与形变预测上优于单任务学习，尤其在小样本情形下误差更低。 |

**共性与差异**  

- **共性**：三篇均把 **物理规律作为模型约束**，使得神经网络拥有 **可解释性** 与 **更强的泛化**。  
- **差异**：  
  - [1] 关注 **时序推断**（连续‑时间粒子滤波），适用于 **随机微分方程** 场景。  
  - [5] 以 **潜在势能场** 为核心，专注 **交通流** 的时空演化。  
  - [38] 将 **多任务学习** 与 **PDE 约束** 结合，用于 **卫星热‑结构** 预测，重点在 **注意力机制** 与 **不确定性权重**。  

### 2.3 图结构、子图表征与大规模生成  

| 编号 | 题目 | 核心贡献 | 方法特点 | 实验/应用 |
|------|------|----------|----------|------------|
| **[8]** | *Large-Scale Auto-Regressive Modeling Of Street Networks* | 首个 **transformer‑decoder** 采用滑动窗口方式预测 **索引场**，再经解码器生成 **城市场景级道路图**（>400 km²）。 | 索引通过 **字典‑上下文向量** 表示，兼容 **general 2‑D 嵌入图**。 | 在 OpenStreetMap 上跨城市、跨国家训练，质量优于现有方法。 |
| **[13]** | *Sample Efficient Learning of Factored Embeddings of Tensor Fields* | 通过 **划分式 Tucker 分解** 与 **自适应 Thompson 采样** 学习 **张量场的紧凑 sketch**，实现 **样本高效** 的 **全秩+低秩** 编码。 | 只需对张量切片进行 **子抽样**，后续查询均在 **紧凑空间** 完成。 |
| **[17]** | *Models and Benchmarks for Representation Learning of Partially Observed Subgraphs* | 提出 **Partial Subgraph InfoMax (PSI)** 框架，将 DGI、InfoGraph、MVGRL、GraphCL 等 InfoMax 方式统一到 **子图‑全局互信息** 最大化。 | 进一步设计 **k‑hop PSI** 两阶段模型，实现 **局部‑全局** 表征的重建。 |
| **[26]** | *Heterogeneous Graph Tree Networks* | 设计 **HetGTCN** 与 **HetGTAN** 两种 **树形卷积/注意力网络**，摒弃 **meta‑path**，直接在 **节点‑边类型** 上引入 **树形结构**，支持 **深层** 传播。 |
| **[33]** | *Self-supervised Representation Learning on Electronic Health Records with Graph Kernel Infomax* | 采用 **Graph Kernel Infomax**，在 **EHR 图** 上进行 **核子空间增强**（不改变图结构）生成两种流形视图，进行 **对比学习**。 |
| **[25]** | *Sparse Attention Acceleration with Synergistic In-Memory Pruning and On-Chip Recomputation* | **SPRINT** 利用 **ReRAM 交叉阵列** 实现 **模拟注意力得分** 并在硬件层做 **模拟阈值剪枝**，随后在数字层 **重新计算** 关键得分，将 **二次复杂度** 线性化。 | 对多种 Transformer 基准实现 **7.5× 加速** 与 **19.6× 能耗降低**，精度下降 <0.4%。 |

**共性**：均针对 **图结构的高效学习或生成**，从 **大规模生成**（[8]）到 **稀疏注意力硬件加速**（[25]），再到 **子图/部分观测** 表征（[17]）以及 **异构图深层**（[26]），体现了 **图神经网络** 在 **可扩展性、数据稀疏性、硬件协同** 三方面的突破。  

### 2.4 强化学习、持续学习与多模态融合  

| 编号 | 题目 | 核心贡献 | 方法特点 | 实验/应用 |
|------|------|----------|----------|------------|
| **[11]** | *Dynamics-Adaptive Continual Reinforcement Learning via Progressive Contextualization* | 提出 **DaCoRL**：使用 **贝叶斯无限高斯混合聚类** 将动态任务划分为 **contexts**，并配合 **可扩展多头网络** 与 **知识蒸馏** 防止遗忘。 | 在机器人导航与 MuJoCo 任务上实现 **更高稳定性、整体性能、泛化**。 |
| **[21]** | *Holomorphic Equilibrium Propagation Computes Exact Gradients Through Finite Size Oscillations* | 将 **Equilibrium Propagation (EP)** 扩展至 **holomorphic 网络**，证明 **有限幅教学信号** 仍可产生 **准确梯度**（通过第一傅里叶系数）。 | 首次在 ImageNet‑32 上实现与 BP 等效的表现，证明 EP 可用于 **大规模** 问题。 |
| **[22]** | *Actor Prioritized Experience Replay* | 分析 **PER** 在 **actor‑critic** 中的失效根源（大 TD‑error 会导致策略梯度偏差），提出 **Actor‑Prioritized Replay**，兼顾 **actor** 与 **critic** 的稳定性。 | 实验显示在连续控制基准上显著优于传统 PER，达到 **SOTA**。 |
| **[23]** | *Transformers are Sample-Efficient World Models* | 构建 **IRIS**：由 **离散自编码器 + 自动回归 Transformer** 组成的 **world model**，仅用 **2 小时** Atari 100k 交互即达 **human‑normalized 1.046**，在 10/26 游戏上超人。 |
| **[24]** | *Incremental Online Learning Algorithms Comparison for Gesture and Visual Smart Sensors* | 对四种 **TinyML** 持续学习算法在 **手势识别** 与 **图像分类** 上进行对比，验证 **在 MCU 端** 仍能保持 **几乎不降** 的精度。 |
| **[39]** | *Intrinsic fluctuations of reinforcement learning promote cooperation* | 通过 **迭代囚徒困境** 实验，说明 **学习过程中的噪声**（内在随机波动）可将合作率提升至 **80%**，并讨论 **探索率/学习率** 与合作的权衡。 |
| **[9]** | *Progressive Fusion for Multimodal Integration* | 引入 **Progressive Fusion**：在 **late‑fusion** 结构中加入 **backward connections**，使 **后期融合表征** 能回传至 **早期层**，提升多模态特征表达。 | 在情感情绪、媒体分析、时序多模态预测等任务上分别取得 **5% MSE 降低** 与 **40% 稳健性提升**。 |

**共性**：这些工作均致力于 **提升学习效率、稳健性或可解释性**，对应不同的 **RL** 与 **多模态** 场景：  
- **持续 RL**（[11]）通过 **上下文聚类** 实现动态任务适配。  
- **等价梯度**（[21]）为 **神经生物学与硬件实现** 带来可行路径。  
- **经验回放改进**（[22]）解决 **actor‑critic** 中的 **TD‑error** 问题。  
- **World Model**（[23]）展示 **Transformer** 在 **模型‑基** RL 中的 **样本效率**。  
- **噪声促合作**（[39]）提供 **强化学习噪声** 的正面解释。  
- **多模态渐进融合**（[9]）突破 **early/late 融合** 的信息损失。  

### 2.5 机器学习理论、损失函数几何与公平安全  

| 编号 | 题目 | 核心贡献 | 方法特点 | 实验/应用 |
|------|------|----------|----------|------------|
| **[7]** | *The Geometry and Calculus of Losses* | 从 **凸集合** 视角系统化 **损失函数** 的构造；提出 **loss‑calculus**（利用凸集的 $M$‑sum 与极化），并给出 **loss ↔ (anti)‑norm** 的新关系。 |
| **[20]** | *Complexity of Representations in Deep Learning* | 通过 **数据复杂度** 度量，分析 **深层表示** 如何在训练过程中逐层 **提升/降低** 类别可分离性。 |
| **[27]** | *ID and OOD Performance Are Sometimes Inversely Correlated on Real-world Datasets* | 实证与理论证明 **ID 与 OOD 性能** 可以出现 **负相关**，提出 **在 OOD 目标上需牺
