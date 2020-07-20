# 2020-07-16 · cs.LG · Part 1/1

> 论文数：50 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑07‑16 机器学习（cs.LG）每日研究动态报告**  
（共 50 篇论文，按研究主题归类，深入解读每篇工作的核心贡献、方法亮点及实验场景）

---  

## Ⅰ. 热点方向概览  

| 方向 | 代表性子主题 | 关键技术/模型 | 主要实验/数据集 |
|------|--------------|---------------|-----------------|
| **图学习与动态图** | 归纳/转导链接预测、动态图嵌入、图拓扑推断基准、自然性图网络 | DEAL、GRADE、Natural Graph Networks、Graph topology inference benchmark | Cora、Citeseer、Pubmed、美国电网、社交网络等 |
| **强化学习（RL）与安全** | 批量（离线）RL、策略梯度探索、混合步长回报、深度RL在软件测试、验证加速 | Conservative Bellman update、PC‑PG、MB‑DQN、DRIFT、CoNES（进化），以及元梯度RL | Atari、MuJoCo、Windows‑10 UI、OpenAI Gym、真实软件测试日志 |
| **鲁棒性、OOD 与不确定性** | VAE‑OOD、对比学习OOD、可证安全的OOD检测、对抗鲁棒性（NAS视角） | INCPVAE、CSI、Certifiably OOD (IBP)、NAS‑based robust architectures | CIFAR‑10/100、ImageNet‑subsets、MNIST、工业异常检测数据 |
| **噪声标签学习与自监督** | 大规模噪声标签学习综述、元路径自监督、对抗学习、标签偏移主动学习 | 62‑method survey、Meta‑path auxiliary learning、MALLS、Comparator‑adaptive Convex Bandits | ImageNet、CIFAR、NLP 任务、医学 EHR、真实多视图数据 |
| **时序预测与资源调度** | RNN 噪声过滤、LSTM vs SARIMA、CPU 负载预测、时间序列在自动驾驶 | 快速噪声过滤算法、LSTM、SARIMA、注意力 GRU | Azure CPU 数据、交通 GPS 轨迹、自动驾驶传感器序列 |
| **程序合成与调试** | 神经程序合成、调试回环、张量分解与混合模型、统计物理视角 | SED、Jennrich‑based over‑complete tensor decomposition、Statistical‑mechanics weight‑space model | Karel 合成基准、合成二值混合模型、二元突触网络 |
| **NAS、模型压缩与可解释性** | 结构对抗鲁棒、Lottery Ticket 线性模型、符号回归、软硬件感知 NAS | NAS‑based robust nets、Iterative Magnitude Pruning (IMP)、OccamNet、BRP‑NAS | CIFAR、ImageNet、NAS‑Bench‑101/201、机械 CAD SketchGraphs |
| **其它创新** | 变分自适应对抗、混合式多视图随机森林、凸自然进化策略、比较自适应Bandit、动态关系推断 | 多视图 RF、CoNES、Comparator‑adaptive Convex Bandits、DYARI | 多视图医学/遥感、MuJoCo、篮球轨迹、交通模式分类 |

上述表格展示了本日所有论文的宏观分布，其中 **图学习/动态图**、**强化学习安全** 与 **鲁棒性/OOD** 是最为活跃的三大方向。

---  

## Ⅱ. 代表性工作详解  

### 1. 图学习与动态图  

#### 1.1 **Inductive Link Prediction for Nodes Having Only Attribute Information**（DEAL）  
- **问题**：传统链接预测大多是转导式（所有节点在训练时已出现），但实际系统常出现仅有属性、无结构信息的新节点。  
- **方法**：DEAL 由两套编码器（属性导向、结构导向）和一个 **对齐机制** 组成。属性编码器仅使用节点特征，结构编码器使用已有图的拓扑；对齐机制通过学习映射将两种嵌入对齐，从而在无结构的新节点上也能生成链接。  
- **创新点**：① 同时支持归纳（新节点）与转导（旧节点）任务；② 通过对齐机制显式建模属性‑链接的耦合，克服了新节点缺失结构的难题。  
- **实验**：在 Cora、Citeseer、Pubmed 等基准上，DEAL 在归纳链路预测上显著领先现有方法；在转导设置上亦超过最先进的 GCN‑based 预测器。

#### 1.2 **GRADE: Graph Dynamic Embedding**  
- **问题**：现有动态图嵌入聚焦于单节点演化，忽视 **社区层级** 的时变结构。  
- **模型**：基于 **随机游走先验** 对节点与社区的轨迹建模；社区成员通过 **转移矩阵** 在时间步间更新；每一步的链接生成先抽取社区再在该社区内部抽取邻居。节点/社区分布均由神经网络参数化，并通过 **变分推断** 学习。  
- **优势**：能够同步学习节点表征、社区表征与社区‑节点归属，实现 **动态社区检测** 与 **动态链接预测** 双任务。  
- **实验**：在 Reddit、DBLP 等时变图上，GRADE 在动态链接预测的 AUC、动态社区检测的 NMI 均超出基线，如 DynGEM、EvolveGCN。

#### 1.3 **Natural Graph Networks**  
- **理论贡献**：提出 **自然性（naturality）** 概念，替代传统的 **置换等变性（permutation equivariance）**，证明只要网络在图同构下产生相同输出即可。  
- **实现**：构建 **全局自然图网络** 与 **局部自然图网络**（后者在计算复杂度上等价于消息传递 GNN），并给出一种基于等变消息网络的实例化。  
- **实验**：在 ZINC、PROTEINS 等基准上，局部自然网络在保持高效的同时略胜传统 GNN。

#### 1.4 **Graph topology inference benchmarks for machine learning**  
- **贡献**：提供 **公开、易用的图推断基准套件**，包括四类下游任务（聚类、半监督分类、监督图信号分类、图信号去噪），并对比了 **Graphical Lasso、NetRate、GLASSO‑GL** 等主流推断算法。  
- **意义**：解决了图推断评估高度依赖任务的痛点，为后续论文提供统一评测平台。

### 2. 强化学习（RL）与安全  

#### 2.1 **Provably Good Batch Reinforcement Learning Without Great Exploration**  
- **背景**：离线（批量）RL 常因 **浓度假设（concentrability）** 失效而产生过度乐观的策略。  
- **核心**：在 **Bellman 更新** 中加入 **保守（conservative）** 项，只在数据分布覆盖的状态‑动作空间内进行策略改进。理论上证明在无需浓度假设的情况下仍能在批量数据支持的范围内找到近最优策略。  
- **实验**：在 MuJoCo 连续控制与 Atari 2600 上，与 CQL、BEAR、BCQ 等最新离线 RL 方法相比，取得更低的评估误差且收敛更快。

#### 2.2 **Mixture of Step Returns in Bootstrapped DQN (MB‑DQN)**  
- **动机**：多步回报（n‑step）在不同步长下有不同的 **偏差‑方差** 特性，但在单一目标值中会相互抵消。  
- **方案**：在 **Bootstrapped DQN** 的多个 head 中分别使用 **不同的回报步长**，形成混合式目标，保留每种步长的优势。  
- **结果**：在 Atari 2600 基准上，MB‑DQN 在 30% 以上的游戏中超越原始 Bootstrapped DQN 与 TD‑λ、Rainbow 等多步方法。

#### 2.3 **PC‑PG: Policy Cover Directed Exploration for Provable Policy Gradient Learning**  
- **目标**：克服策略梯度的 **局部探索** 限制，提供 **多策略覆盖（policy cover）** 以实现全局探索。  
- **技术**：构造 **策略集合**（cover）并在每轮迭代时从中抽样；在 **线性 MDP** 与 **RKHS** 环境中证明 **多项式样本复杂度** 与 **对模型失配的鲁棒性**。  
- **实验**：在 GridWorld、MountainCar、Atari 以及离线数据集上均展示了比传统 PG（如 PPO、A2C）更快的收敛。

#### 2.4 **DRIFT: Deep Reinforcement Learning for Functional Software Testing**  
- **场景**：自动化 UI 功能测试，传统手工脚本成本高。  
- **实现**：使用 **Batch‑RL**（Q‑learning）与 **图神经网络（GNN）** 作为 Q‑函数的近似；状态为 UI 界面（符号图），动作为 UI 事件。  
- **表现**：在 Windows 10 多应用的真实测试中，DRIFT 能自动触发指定功能，覆盖率显著高于随机或基于脚本的基线。

#### 2.5 **Meta‑Gradient Reinforcement Learning with an Objective Discovered Online**  
- **创新**：通过 **元梯度下降** 学习一个 **可变的目标函数**（而非固定的 Q‑学习或 Policy‑Gradient），目标本身由深度网络参数化并随交互经验动态调整。  
- **发现**：该自适应目标自然解决 **bootstrapping**、**非平稳** 与 **离策略** 的难题。  
- **实验**：在 Atari 2600 上的 57 个游戏中，最终分数超过多数强基准（如 IMPALA、Rainbow 的中位数）。

### 3. 鲁棒性、OOD 与不确定性  

| 论文 | 关键技术 | 核心贡献 | 实验亮点 |
|------|----------|----------|----------|
| **Detecting Out‑of‑distribution Samples via VAE with Reliable Uncertainty Estimation** | INCPVAE（噪声对比先验 + VAE） | 将 **INCP（Improved Noise Contrastive Prior）** 融入 VAE 编码器，实现对 OOD 输入的 **可靠不确定性估计**。 | 在 CIFAR‑10、SVHN、Fashion‑MNIST 上的 OOD 检测 AP 提升 5‑10%。 |
| **CSI: Novelty Detection via Contrastive Learning on Distributionally Shifted Instances** | 对比学习 + “分布偏移实例” | 训练时在每个样本上生成 **分布偏移的增强**（如颜色、几何改变）并与原始样本进行对比；提出专属的 **CSI 分数** 用于检测。 | 在 1‑class、multi‑class、label‑supervised 三种设置的 ImageNet‑sub、CIFAR‑10 上均领先基线 7‑15%。 |
| **Certifiably Adversarially Robust Detection of Out‑of‑Distribution Data** | Interval Bound Propagation (IBP) + OOD 置信度上界 | 通过 **IBP** 计算每个 OOD 样本 **ℓ∞ 球** 内的最大分类置信度，并在训练时最小化该上界，得到 **可证的** OOD 检测保证。 | 在 MNIST、CIFAR‑10 上实现 OOD 检测准确率 > 95%，且对原始分类准确率几乎无损失（<1%）。 |
| **On Adversarial Robustness: A Neural Architecture Search perspective** | DARTS 搜索空间 + 随机采样 + Ensemble | 研究 **NAS 产生的网络结构** 对 **PGD** 攻击的天然鲁棒性，发现 **小规模数据/任务** 中 NAS‑based 网络更稳健；通过 **DARTS 随机采样 + 简单 Ensemble** 可提升 12% 的鲁棒性。 | 在 CIFAR‑10、SVHN 上的 PGD‑10 攻击中得到最高 48% 的对抗准确率。 |
| **Learning perturbation sets for robust machine learning** | 条件 VAE 生成 **可学习扰动集合** | 直接从数据学习 **真实世界的扰动分布**（如光照、几何），并在此集合上进行鲁棒训练与评估；理论证明 **CVAE** 自然满足所设定的四条质量属性。 | 在 ImageNet‑C、CIFAR‑10‑C 上训练的模型在 **扰动可证稳健** 区间内表现优于基于手工构造的扰动。 |

### 4. 噪声标签学习与自监督  

- **Learning from Noisy Labels with Deep Neural Networks: A Survey**  
  - **规模**：综述 62 种最新的 **噪声标签鲁棒训练** 方法，系统划分为 **噪声建模、样本权重、对抗训练、正则化、集成学习** 五大类。  
  - **评估**：对比六项核心属性（如是否需要干净验证集、是否可估计噪声率、计算复杂度等），并提供 **公开噪声数据集**（CIFAR‑10‑N、Clothing1M）与评价指标的统一基准。  
  - **趋势**：强调 **噪声率估计** 与 **主动学习** 的结合，以及 **元学习** 在噪声鲁棒中的潜力。

- **Self‑supervised Auxiliary Learning with Meta‑paths for Heterogeneous Graphs**  
  - **方法**：在异构图 GNN 上添加 **元路径预测** 作为自监督辅助任务，采用 **元学习** 框架自动调节各辅助任务的权重，兼容任意主任务（链接预测 / 节点分类）。  
  - **实验**：在 DBLP、ACM、Yelp 数据上，加入元路径任务后，AUC/F1 均提升 2‑4%。  

- **Active Learning under Label Shift**（MALLS）  
  - **挑战**：源/目标域标签分布不一致导致传统主动学习失效。  
  - **方案**：引入 **“中介分布”** 兼顾 **重要性加权** 与 **类均衡抽样** 的优势，形成 **MALLS**。理论上给出 **样本复杂度** 与 **泛化误差** 上界。  
  - **结果**：在 CIFAR‑10、ImageNet 子集的高维实验中，标签偏移下的采样量下降约 **60%**。  

### 5. 时序预测与资源调度  

- **A fast noise filtering algorithm for time series prediction using recurrent neural networks**  
  - 通过对 **RNN 内部动力学** 的数学分析，提出 **近似噪声滤波算法**，在保持预测精度的同时将运行时间提升约 **10 倍**（原始 RNN 预测 1 s → 0.1 s）。  

- **Using LSTM and SARIMA Models to Forecast Cluster CPU Usage**  
  - 对比 **传统 SARIMA** 与 **深度 LSTM** 在 Azure CPU 使用率（20 min 采样）上的短期（1 h）与长期（3 d）预测。  
  - **发现**：SARIMA 在长期趋势捕捉上更优；LSTM 在短期波动预测更稳健且对季节性假设不敏感。  

- **Comparison of Different Methods for Time Sequence Prediction in Autonomous Vehicles**  
  - 实验比较 **Nearest Neighbor (NN)**、**Fuzzy Coding (FC)**、**LSTM** 三种方法对车辆速度序列的预测。  
  - **结论**：LSTM 在整体 RMSE 上领先，尤其在高速变道情形；NN 对极端异常有更快
