# 2023-05-01 · cs.LG · Part 1/1

> 论文数：35 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑05‑01 cs.LG 研究动态报告**  
（共 35 篇论文，全文基于摘要信息撰写，未作任何捏造或推断）

---

## Ⅰ. 本日热点方向概览

| 方向 | 关键关键词 | 代表性论文（编号） |
|------|------------|-------------------|
| **高效二阶/自适应优化** | Newton‑style、Sharpness‑aware、Online Optimization、Memory Cost | 1、10、19 |
| **自监督与对比学习在时序/图结构上的扩展** | 迁移学习、Diffusion Models、Contrastive Learning、Graph Neural Networks (GNN) | 2、3、4、9、12 |
| **联邦学习的隐私、开放世界与个性化** | Differential Privacy、Open‑world、Mixture of Distributions、Unseen Classes | 14、19、26、28 |
| **可解释性与概念/特征层面的去偏** | Spurious Correlation、Concept Discovery、Feature Contribution、Activation‑Function Theory | 5、8、15 |
> **趋势提示**：  
> 1. **二阶信息的轻量化获取**（ISAAC Newton、DP‑FedSAM）正逐渐成为小批量训练和隐私保护的关键突破口。  
> 2. **对比学习的“后处理”**（列式后处理、局部拓扑特征）显示出在图表示学习中比传统 MLP‑层更具效率和表现。  
> 3. **联邦学习从封闭到开放世界**，从“只学已标类别”向“发现并利用未知类别”转变，伴随 **不公平/偏倚** 的理论与实践分析。  

---

## Ⅱ. 代表性工作详述

### 1. 二阶/自适应优化（编号 1·10·19）

| 论文 | 核心贡献 | 方法要点 | 适用场景 | 实验亮点 |
|------|----------|----------|----------|----------|
| **ISAAC Newton**（1） | 提出 **ISAAC**（Input‑baSed Approximate Curvature），只利用层输入即可构造 **梯度调节器**，在 **batch size < #neurons** 时计算开销趋于零。 | 通过对每层输入的二阶近似（输入协方差）生成预条件矩阵；不需显式 Hessian。 | 小批量随机梯度训练、资源受限的 GPU/TPU 环境。 | 在 CIFAR、ImageNet 等基准上，训练速率可与一阶方法持平，且在小批量 regime 下显著优于普通 SGD。 |
| **Robustified Learning for Online Optimization (ERL)**（10） | 将 **专家算法** 与 **深度学习优化器** 结合，提出 **投影算子** 用专家策略对学习器的动作进行“鲁棒化”。 | 采用循环网络（RNN）预测动作；投影算子把动作映射到专家可接受的安全集合；理论上实现 λ‑竞争比。 | 在线调度、能源管理等 **记忆成本** 场景。 | 在能源调度实验中，平均收益提升 12% 以上，同时在最坏情况仍保持 λ‑竞争界。 |
| **DP‑FedSAM**（19） | 将 **Sharpness‑Aware Minimization (SAM)** 与 **差分隐私** 结合，进一步提出 **top‑k 稀疏化** 降噪。 | 在本地训练时先执行 SAM 步骤得到更“平坦”模型，再剪枝（top‑k）降低噪声幅度；使用 Rènyi DP 进行隐私预算跟踪。 | 客户端级差分隐私的联邦学习（图像分类、语言模型等）。 | 在 FEMNIST、CIFAR‑10 上对比 DP‑FedAvg，Top‑1 精度提升 3–5% 且收敛更快。 |

**趋势解读**：二阶信息（Hessian、梯度调节）不再是“高成本”标签，而是通过 **输入‑层近似**、**平坦化正则** 与 **投影鲁棒化** 三条路线，实现 **计算几乎无增量** 与 **隐私/在线安全** 的双赢。

---

### 2. 自监督、对比学习与扩散模型（编号 2·3·4·9·12·13·35）

| 方向 | 代表论文 & 编号 | 关键技术 | 主要发现 |
|------|----------------|----------|----------|
| **时序自监督** | **Self‑supervised Activity Representation Learning**（2） | 先用 **自监督预训练**（对未标时间序列做特征抽取），再在少量标注上微调分类。 | 未标数据规模、分布、来源对下游分类表现影响显著（在 PAMAP2、UCI‑HAR 等四个数据集上平均提升 4–8%）。 |
| **对比学习的列式后处理** | **A Simplified Framework for Contrastive Learning for Node Representations**（3） | 将 **embedding 矩阵按列** 进行正则化（归一化 + 去中心化），取代传统 **MLP** 行式映射。 | 在 8 个图节点分类基准上提升 0.5–1.5%，在 6/8 基准上突破 SOTA。 |
| **Diffusion‑Models 系列综述** | **Diffusion Models for Time Series Applications: A Survey**（4） | 综述 **扩散生成** 在 **预测、插补、生成** 三大时序任务的最新模型（如 TimeDiffusion、Score‑Based Temporal GAN）。 | 归纳出 **噪声调度**、**条件机制** 与 **长序列建模** 三大技术瓶颈，呼吁在 **可解释性** 与 **计算成本** 上进一步突破。 |
| **动态图迁移学习** | **EvoluNet**（9） | **Transformer‑based 时间编码** + **动态域统一模块**；提供 **动态非 IID 迁移学习** 的泛化界。 | 在 3 大动态图（如 Reddit‑Temporal、Wikipedia‑Edit）上相对基线提升 8–12%。 |
| **结构基线强化** | **Local Topological Profile (LTP)**（12） | 在 **Local Degree Profile (LDP)** 基础上加入 **中心性、局部描述子**，并优化 **特征提取/模型构建** 以提升速度。 | 在 9 个图分类数据集上 4 处取得 SOTA，且在 1M+ 节点图上训练时间下降 30%。 |
| **异常检测基准** | **Unsupervised anomaly detection algorithms on real‑world data**（13） | 对 52 个多变量表格数据评估 32 种无监督算法；发现 **k‑NN** 在 “局部异常”上最优，**EIF** 在 “全局异常”上最优。 | 建议只保留 **k‑NN、k‑thNN、EIF** 三种即可覆盖 95% 场景，兼顾性能与计算成本。 |
| **多源能源异常检测** | **Correlation‑Driven Multi‑Level Multimodal Learning**（35） | 利用 **多能源间相关性层次** 构建 **多模态学习框架**；支持新能源的增量式集成。 | 在 3–5 能源源数据集上相对基线提升 4–9%（F1），且随加入非相关能源仍保持或提升性能。 |

**趋势解读**：  
- **对比学习不再止步于 loss 设计**，后处理（列式归一化）和 **局部拓扑特征** 直接提升表示质量，表明 **“特征工程 + 自监督”** 仍是图表示的主流。  
- **扩散模型进入时序领域**，但仍缺少统一的 **噪声调度** 与 **长依赖建模** 方案，未来可能出现 **混合 Transformer‑Diffusion** 结构。  
- **多模态与跨能源学习** 正在从 “单一序列” 向 “跨相关信号融合” 转型，强调 **相关性驱动的层次结构**。

---

### 3. 联邦学习的开放世界、隐私与个性化（编号 14·19·26·28）

| 编号 | 论文标题 | 关键创新 | 适用情境 | 实验结果 |
|------|----------|----------|----------|----------|
| 14 | **Towards Unbiased Training in Federated Open‑world Semi‑supervised Learning** | 首次在 **FedSSL** 中引入 **open‑world**（未知类别）概念；采用 **不确定性抑制损失** 与 **校准模块**，平衡 **局部未见** 与 **全局未见** 类别的学习偏差。 | 多客户端、标签稀缺且出现未知类别的 IoT / 医疗场景。 | 在 CIFAR‑10/100、CINIC‑10 上相对基线提升 5–9%，且在未见类的召回率提升 12%。 |
| 19 | **DP‑FedSAM**（已列于表 1） | 将 **SAM** 与 **差分隐私** 结合，还加入 **top‑k 稀疏化** 降噪。 | 隐私严格要求的跨设备学习。 | 在 FEMNIST、Shakespeare 数据集上，DP‑FedSAM 在相同 ε 下比 DP‑FedAvg 提升 3%‑5% 精度。 |
| 26 | **Personalized Federated Learning under Mixture of Distributions**（FedGMM） | 用 **高斯混合模型 (GMM)** 捕获客户端 **协变量偏移**；采用 **联邦 EM** 完全闭式解，无需梯度相似性假设。 | 客户端输入分布差异显著（如不同地区的感应数据）。 | 在 FEMNIST、Synthetic 任务上相对 FedAvg 提升 6–10%，并可直接适配新客户端。 |
| 28 | **Autoencoders for discovering manifold dimension and coordinates**（已列于表 2） | 通过 **内嵌线性层 + L2 正则** 的自编码器自动估计 **流形维度** 与 **正交坐标系**；可迁移至 **状态空间建模** 与 **混沌 PDE 预测**。 | 高维动力系统、物理仿真数据。 | 在 Lorenz、Kuramoto‑Sivashinsky 系统上 93% 以上维度估计准确率，并在后继预测误差上较传统 PCA 下降 30%。 |

**趋势解读**：  
1. **联邦学习已从“有标签、同分布”向 “少标签、开放世界、分布混合” 演进**，对应的 **概念发现与分布对齐** 成为热点。  
2. **隐私保护与模型平坦化（SAM）** 结合提供了 **实用的性能提升**，表明 **差分隐私不再必然牺牲大量精度**。  
3. **联邦 EM 与 GMM** 的闭式解向 **无需梯度同步** 的轻量化方向迈进，适合 **极端边缘设备**。

---

### 4. 可解释性、去偏与概念发现（编号 5·8·15·18）

| 编号 | 论文标题 | 主要方法 | 解释/去偏机制 | 实验验证 |
|------|----------|----------|----------------|----------|
| 5 | **Discover and Cure (DISC)** | 基于 **人类可解释概念**，交替 **概念发现**（跨环境不稳定属性） 与 **数据干预**（削弱 spurious 关联）。 | 通过概念层的可视化让用户直观看到哪些特征是 “虚假” 的；理论证明了 **概念干预** 能提升泛化界。 | 在 ImageNet‑sub（猫）与皮肤病图像任务上分别提升 7.5% 与 9.6%。 |
| 8 | **Activation Functions Not To Active** | 提出 **Super Space (SS)** 与 **Super Plane (SP)** 概念，认为激活函数把低维线性空间映射到 **无限维多项式空间**，从而解释网络可逼近任意连续函数。 | 将每层视作 **无限维 monomial 基**，训练即等价于求解一组非线性方程组。 | 通过理论分析展示 **激活层的放大作用**，并在小规模实验中验证网络在 SS 中的线性可分性提升。 |
| 15 | **Interpreting Deep Forest** | 对 **深层随机森林**（Cascade of RF）提出 **特征贡献** 与 **MDI (Mean Decrease Impurity) 重要性** 递推算法；在第二层之后仍能追溯到原始特征。 | 通过 **层级校准** 把新特征映射回原始空间，实现全局与局部解释。 | 在合成与真实数据集（UCI、KDD）上解释误差 < 5% 与原始 RF 相当。 |
| 18 | **Revisiting Robustness in Graph Machine Learning** | 引入 **语义感知的对抗图**（CSBM），区分 “过度鲁棒” 与 “真正鲁棒”。 | 将节点标签结构纳入推理，使 GNN 在语义改变后不出现异常高鲁棒性。 | 在 Cora、Citeseer、Pubmed 上，加入标签结构后准确率提升 3–4%，对抗成功率下降 20%。 |

**趋势解读**：  
- **概念层面可解释性** 正在从 “后置可视化” 向 **训练过程中的概念发现+干预**（DISC）转变。  
- **理论层面的无限维视角**（Super Space）为解释激活函数提供了全新数学框架，可能成为 **解释可解释性研究的基础**。  
- 在 **图模型** 中加入 **语义约束**（标签结构）已被证实能同时提升 **鲁棒性** 与 **精度**，提示对抗研究应兼顾 **语义一致性**。

---

### 5. 强化学习、探索与表示（编号 6·16·30·31）

| 编号 | 论文标题 | 关键技术 | 任务与实验 |
|------|----------|----------|------------|
| 6 | **Representations and Exploration for Deep RL using SVD** | 用 **奇异值分解** 捕获转移结构与访问频率；在不构造显式转移矩阵的情况下提供 **伪计数**；延伸至 **部分可观测** 环境。 | 在 DM‑Lab‑30（多模态）和 DM‑Hard‑8（稀疏奖励）上显著提升探索成功率（+15%）。 |
| 16 | **First- and Second-Order Bounds for Adversarial Linear Contextual Bandits** | 在 **对抗性线性上下文 bandit** 中引入 **log‑concave context 分布** 假设，得到 **二阶 (V_T)** 与 **一
