# 2020-10-30 · cs.LG · Part 1/1

> 论文数：31 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑10‑30 cs.LG 研究动态报告  
（共 31 篇论文）

---

## 一、总体概览与热点方向  

| 方向 | 涉及论文 | 关键技术 | 主要应用场景 |
|------|----------|----------|---------------|
| **少样本/一次学习的认知模型** | 1 | Complementary Learning Systems (CLS)‑式神经网络、无监督学习、噪声/遮挡鲁棒 | 记忆具体实例与类别概括（类比人类海马体） |
| **强化学习驱动的组合优化** | 2 | Policy Optimization with Multiple Optima (POMO)、对称性利用、低方差基线 | TSP、CVRP、0‑1 Knapsack 等 NP‑hard 任务 |
| **图神经网络 (GNN) 与图结构学习** | 7、9、10、14、16、17、23 | 主动学习+对比学习、Labeling Trick、Multiview Variational Graph Autoencoders、社区结构影响、Optimal‑Transport 公平、校准驱动的模型拆分、图式缺失数据处理 | 节点标注、链路预测、跨视图表示、半监督分类、图‑公平、边缘推断、特征缺失补全 |
| **自动机器学习·资源感知 & 大规模训练** | 19、25、26 | Aging‑Evolution + 异步贝叶斯优化 (AgEBO‑Tabular)、超大批量 TPU 训练 (EfficientNet)、MOBOGA（约束贝叶斯+遗传） | 大规模表格数据、图像分类、资源受限的模型搜索 |
| **公平性与因果干预** | 16、21、22 | Optimal‑Transport 公平、因果公平约束、样本复杂度分析 | 边预测公平、治疗分配公平、OOD 质量评估 |
| **多目标/零膨胀回归与生态/健康建模** | 4、6、27 | 多元 probit + multivariate log‑normal、Surrogate Bayesian 模型、测量理论嵌入 | 物种丰度、血压治疗规划、精神疾病个体化用药 |
| **生成模型与分布式表示** | 3、5、11、20 | BERT‑驱动的语义标签、变分自编码 + Gaussian Mixture、Discriminative Normalization Flow、Monte Carlo Tree Search (MCTS) 生成分子 | 表格列标签、层次聚类、深层 LDA、药物分子优化 |
| **特征选择、矩阵分解、信息论** | 12、13、29 | 低秩张量 + 子模函数、β‑NMF 受约束更新、整数规划设计 ECOC | 高阶互信息特征子集、受约束 NMF、鲁棒多类编码 |
| **对抗攻击与模型抽取** | 18 | 黑盒模型抽取 → 白盒攻击 | 机器阅读理解 QA 系统 |
| **理论与基础** | 30 | 核学习、谱图理论、微分几何交叉 | 为流形学习提供严谨数学基石 |
| **工业 AI 与系统落地** | 31 | 全链路验证、Petuum Optimum 框架 | 工业控制系统中 AI 的部署、测试、挑战 |

以上热点在本日投稿中出现频次最高的前四位均与 **图结构学习**、**自动化/资源感知的模型搜索**、**公平/因果约束** 以及 **一次/少样本学习** 相关，表明 2020 年底机器学习研究正向以下几个趋势聚拢：

1. **跨模态、跨视图的图表示学习**——利用未标记数据、自监督、社区信息等提升 GNN 效能。  
2. **大规模训练与 AutoML 的资源感知**——在硬件（TPU）与算力约束下探索高效超参数/结构搜索。  
3. **机器学习公平性的算法层面理论化**——将 Optimal‑Transport、因果推断、IRM/ERM 样本复杂度等方法系统化。  
4. **认知科学启发的少样本学习模型**——以 Complementary Learning Systems 为框架，实现实例记忆与类别概括并存。

下面对每个方向展开详细说明，逐篇呈现核心贡献、技术亮点、实验对象及潜在影响。

---

## 二、热点方向细分报告

### 1. 少样本 / 一次学习的认知模型  
**代表性工作**：  
- **[1] Unsupervised One-shot Learning of Both Specific Instances and Generalised Classes with a Hippocampal Architecture**  

**核心贡献**  
- 将 **Complementary Learning Systems (CLS)** 的神经实现用于 **Omniglot** 的扩展基准，既要求 **类别概括**（原有的 20‑way classification），又要求 **实例识别**（一次曝光后辨认同一具体字符）。  
- 引入 **噪声与遮挡** 的数据腐蚀，以更贴近真实环境中对单一实例的记忆需求。  
- 采用 **无监督学习**（不依赖标签的自组织），在 **分类** 任务上匹配已有的 **监督** ANN 水平，同时在 **实例识别** 任务上显著优于最近邻基线。  

**技术要点**  
- **双系统网络**：快速学习的“海马体”子网负责一次曝光的记忆，慢速学习的“新皮层”子网负责一般化。  
- **无监督目标**：通过重建和对比损失使网络在未见标签的情况下形成有用表征。  

**实验与影响**  
- 在 **Omniglot** 上实现 **0.14%** 的最优差距（对比传统监督模型），并在 **噪声/遮挡实例识别** 场景中取得 **显著提升**。该工作为**认知启发的机器学习**提供了可验证的实验平台，开启了对 **单次曝光记忆** 与 **类别概括共存** 的研究新航道。

---

### 2. 强化学习驱动的组合优化（Combinatorial Optimization）  
**代表性工作**：  
- **[2] POMO: Policy Optimization with Multiple Optima for Reinforcement Learning**  

**核心贡献**  
- 提出 **POMO**：在 **REINFORCE** 框架上加入 **多最优解强制**（Multiple Optima）机制，使采样过程覆盖所有对称解。  
- 引入 **低方差基线**（low‑variance baseline），提升 RL 训练的 **收敛速度** 与 **稳定性**，并在 **局部极小值** 陷阱上更具鲁棒性。  
- 研发 **基于数据增强的推理**（augmentation‑based inference）以进一步提升解的质量。  

**实验结果**  
- 在 **TSP‑100** 上实现 **0.14%** 的最优差距，且推理时间比传统学习启发式方法 **提升 10 倍以上**。  
- 同时在 **CVRP** 与 **0‑1 Knapsack** 上均取得 **显著领先**（对标最近的学习启发式）  

**技术要点**  
- **对称性利用**：对每个解的 **起点** 进行轮换，形成等价的搜索子空间。  
- **多解强制**：在一次采样中生成多个轨迹，强迫策略覆盖解空间的所有极值。  

**影响**  
- 为 **无专家知识** 的 NP‑hard 求解提供了 **可扩展的学习框架**，对物流、资源调度等实际工程问题具有直接落地潜力。

---

### 3. 图神经网络与图结构学习  

本方向涵盖 **主动学习、表示学习、社区影响、公平、缺失数据、边预测、模型拆分等** 多个子议题，形成了当前 GNN 研究的 **多维生态**。

#### 3.1 主动学习 + 对比学习  
- **[7] When Contrastive Learning Meets Active Learning**  
  - 将 **Contrastive Learning (CL)** 与 **Graph Active Learning (GAL)** 结合，提出 **minimax selection** 方案：在社区同质子图中挑选 **中心节点** 以最大化信息增益。  
  - 实验在 **5** 个公开图数据集上，显著超越所有现有 **GAL** 基线。  

#### 3.2 多节点表示的理论框架  
- **[9] Labeling Trick: A Theory of Using Graph Neural Networks for Multi-Node Representation Learning**  
  - 证明仅聚合单节点表征 **无法捕获节点集合间的依赖**。  
  - 统一 **SEAL、Distance Encoding、ID‑GNN** 等采用的 **节点标记** 为 **Labeling Trick** 的最一般形式，并给出 **表达能力上限** 的理论证明。  
  - 在 **Link Prediction** 实验中验证了理论分析的实际效用。  

#### 3.3 多视图图自编码与 CCA  
- **[10] Multiview Variational Graph Autoencoders for Canonical Correlation Analysis**  
  - 首个 **非线性**、**图几何约束** 的 **多视图 CCA** 模型，使用 **图卷积自编码器** 捕获多视图间的相关结构。  
  - 在 **分类、聚类、推荐** 三类任务上均达到 **与最先进方法相当** 的水平。  

#### 3.4 社区结构对 GNN 半监督学习的影响  
- **[14] On the Impact of Communities on Semi-supervised Classification Using Graph Neural Networks**  
  - 通过 **6** 个数据集的系统消融实验，发现 **社区结构** 对 GNN 性能起到 **关键决定性**：若标签与社区高度相关，破坏社区会导致 **显著性能下降**；若关联弱，则 **特征‑Only** 基线即可匹敌 GNN。  
  - 给出 **模型选择指南**：根据社区‑标签相关性决定是否使用 GNN。  

#### 3.5 图边预测的公平性  
- **[16] All of the Fairness for Edge Prediction with Optimal Transport**  
  - 形式化 **Fair Edge Prediction**（相较于分类更少研究），提出 **基于 Optimal‑Transport 的邻接矩阵修复** 方法，兼顾 **群体公平** 与 **个体公平**，可在任意图嵌入后使用。  
  - 实验表明该方法能在 **准确率** 与 **公平度** 之间提供 **可调节的折中**。  

#### 3.6 校准驱动的模型拆分与边缘推断  
- **[17] Calibration‑Aided Edge Inference Offloading via Adaptive Model Partitioning of Deep Neural Networks**  
  - 指出 **早停 DNN** 在移动端用于 **是否 offload** 时的 **误校准** 会导致 **显著的准确率下降**。  
  - 在 **模型分区** 前加入 **温度校准**（Calibration）技术，使得 **准确性预测** 更可靠，从而显著提升 **边缘‐云协同推断** 的整体性能。  

#### 3.7 缺失数据的图表示学习  
- **[23] Handling Missing Data with Graph Representation Learning**  
  - 将 **观测样本** 与 **特征** 建模为 **二分图**，将 **特征缺失** 视为 **边缺失**，采用 **GNN** 同时完成 **边层级的特征填充** 与 **节点层级的标签预测**。  
  - 在 **9** 个基准数据集上实现 **MAE 下降 20%（填补）**、**10%（预测）** 的改进。  

**综合趋势**  
- **自监督 / 对比学习** 与 **主动选择** 正在融合，以更高效利用大量未标记节点。  
- **理论层面**（Labeling Trick、社区影响）提供了 **可解释的设计准则**，帮助避免盲目堆叠 GNN 层数。  
- **公平性** 正从分类扩展到 **图结构的边预测**，并借助 **Optimal‑Transport** 达成可调的公平/效能折中。  
- **边缘计算** 场景下 **模型校准** 成为提升 **云‑端划分** 决策的关键手段。  

---

### 4. 自动机器学习、资源感知与大规模训练  

#### 4.1 AutoML 与数据并行训练  
- **[19] AgEBO‑Tabular**  
  - 结合 **Aging Evolution (AgE)** 与 **异步贝叶斯优化**，在 **NAS** 与 **HPO** 同时进行，自动调节 **并行进程数、学习率、批大小**。  
  - 在 **大规模表格基准** 上跑出比传统 **AutoML 集成模型** **快 100 倍**（推理速度）且 **精度相当**。  

#### 4.2 超大批量训练 EfficientNets  
- **[25] Training EfficientNets at Supercomputer Scale**  
  - 在 **TPU‑v3 Pods (2048 核心)** 上将 **batch size** 扩展至 **65536**，采用 **大批量优化器、学习率调度、分布式 BN**。  
  - 成功在 **1 小时 4 分钟** 达到 **ImageNet Top‑1 83%**（原需 23 小时），验证了 **大规模同步训练** 对 **EfficientNets** 的可行性。  

#### 4.3 资源约束的通用 AutoML 平台  
- **[26] Resource‑Aware AutoML (RA‑AutoML)**  
  - 基于自研 **MOBOGA**（约束贝叶斯 + 遗传）实现 **多目标**（精度+资源） **Pareto‑optimal** 搜索，支持 **硬件/模型大小** 等硬约束。  
  - 在 **CIFAR‑10** 上获得 **与最先进网络相当的准确率**，且模型体积显著受控。  

**趋势解读**  
- **数据并行** 与 **自动调参** 正在
