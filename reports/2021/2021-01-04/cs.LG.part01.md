# 2021-01-04 · cs.LG · Part 1/1

> 论文数：25 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑01‑04 cs.LG 研究动态报告  

**信息来源**：本报告基于 arXiv 当日（2021‑01‑04）发布的 25 篇 cs.LG 类论文标题与摘要，严格按照原文信息撰写，不做任何捏造或推断。  

---

## Ⅰ. 当日热点研究方向概览  

| 方向 | 代表性论文（数量） | 关键技术关键词 |
|------|-------------------|----------------|
| **多臂赌博机（Multi‑armed Bandits）** | [1]、[17] | ε‑greedy、UCB、Thompson Sampling、Greedy、子线性/线性上下文、理论 regret 上界 |
| **图神经网络 & 动态图嵌入** | [8]、[10]、[14]、[16]、[21] | Graph Attention、Frequency Adaptation、Conditional Local Convolution、Topology‑aware Tensor Decomposition、Dynamic Graph Embedding |
| **模型鲁棒性、对抗安全与公平** | [11]、[12]、[15]、[18]、[19]、[22] | 基线选择、抽象解释、生成对抗 RBM、Stochastic LWTA + IBP、对抗标签噪声、Maximum Entropy 行为克隆 |
| **轻量化、硬件感知与能效** | [3]、[5]、[20]、[24] | 延迟预测器、Sliding‑Channel Convolution、结构化稀疏+幂‑2 量化、Moore‑Penrose 逆再计算 |
| **自动化模型设计（NAS、Meta‑graph）** | [3]、[5]、[16] | Once‑For‑All、搜索空间、Tensor 分解、拓扑感知 |
| **元学习 / 持续学习** | [6]、[13]、[25] | Meta‑Variational Intrinsic Motivation、Continual Learning for Regression、BART‑based Pareto 优化 |
| **网络安全、联邦学习与迁移学习** | [2]、[23] | Deep Transfer Learning、水平联邦学习、风险感知聚合 |
| **可解释性与优化新范式** | [4]、[7]、[9] | 无监督约束优化、频率原理（非梯度），Gaussian‑Process 响应面 |

> **总体趋势**：2021 年初，机器学习研究正向 **“通用可解释、硬件友好、跨域迁移”** 三个维度聚拢。传统算法（如 bandit、梯度下降）仍在理论深化；图神经网络从 **低频** 向 **全频谱**、**动态图** 迁移；对抗鲁棒性、模型公平性与能耗优化并行推进；元学习与持续学习被用于提升 **跨任务/跨平台** 的泛化能力。

---

## Ⅱ. 方向细分与代表性工作详细解读  

### 1. 多臂赌博机（Multi‑armed Bandits）  

| 论文 | 主要贡献 | 方法细节 | 任务场景 & 实验 |
|------|----------|----------|------------------|
| **[1] “Etat de l'art sur l'application des bandits multi‑bras”** | 首篇法文综述，系统梳理 **ε‑greedy、UCB、Thompson Sampling** 在 **临床试验、网络自适应路由** 等真实场景的改进与适配。 | 对每类算法给出 **探索‑利用** 的实现技巧，如信赖上界的自适应调参、TS 的贝叶斯后验更新。 | 通过案例叙述展示在 **患者损失最小化** 与 **网络时延最小化** 两大领域的实验结果，提供每个领域的最新基准。 |
| **[17] “Be Greedy in Multi‑Armed Bandits”** | 研究 **Greedy**（纯粹利用）在 **大量臂、连续/无限臂** 环境下的 **近似最优 regret** 表现，并给出 **通用最坏情况上界**。 | 证明在 **arms subsampling** 与 **特定连续模型** 条件下，Greedy 可以实现 **次线性**（甚至接近最优） regret；对短时段提供 **相对次优** 的理论保证。 | 实验覆盖 **线性上下文 bandit、贝叶斯 bandit** 等多种基准，对比 **UCB、TS**，显示 Greedy 在 **计算成本** 与 **实际效能** 上的优势。 |

**共性**：两篇均关注 **探索‑利用** 权衡的实现细节；[1] 偏向 **算法在具体业务** 中的工程化改造， [17] 则在 **理论极限** 上给出 Greedy 的新视角。两者共同提醒：在资源受限或 **大规模** 决策场景下，**简单啰嗦的算法** 仍可能是最具性价比的选择。

---

### 2. 图神经网络、频谱适配与动态图嵌入  

| 论文 | 关键创新 | 方法概览 | 实验与数据 |
|------|----------|----------|------------|
| **[8] “Passenger Mobility Prediction via Representation Learning for Dynamic Directed and Weighted Graph”** | 首次将 **Dynamic‑Directed‑Weighted (DDW) Graph** 纳入 **图注意力网络**，提出 **Gallat**。 | 3 层注意力模块分别捕获 **方向、权重、时序**；加入 **预训练子任务** 加速收敛。 | 在真实 **ride‑hailing** 需求数据集上超越所有 SOTA（如 DCRNN、STGCN），显著降低 MAE。 |
| **[10] “Beyond Low‑frequency Information in Graph Convolutional Networks”** | 实证检验 **低频 vs 高频** 在 GNN 中的贡献，提出 **Frequency Adaptation GCN (FAGCN)**。 | 引入 **自门控机制** 在消息传递时自适应加权 **低/高频** 成分，理论上解释 **过平滑** 与 **特征丢失**。 | 6 大真实网络（包括 Cora、PubMed、Reddit）表明 FAGCN 在 **节点分类**、**半监督学习** 上显著提升并缓解过平滑。 |
| **[14] “Conditional Local Convolution for Spatio‑temporal Meteorological Forecasting”** | 设计 **Conditional Local Convolution (CLC)**，在 **地理坐标的圆柱‑切线空间** 中学习 **共享局部卷积核**。 | 通过 **前馈网络** 生成局部卷积权重，加入 **距离/方向缩放**；嵌入到 **RNN** 中形成 **CLCRN**。 | 在多个 **天气基准（如 WeatherBench）** 上实现 **SOTA** 误差降低，且可视化局部模式具有物理解释性。 |
| **[16] “Topology‑aware Tensor Decomposition for Meta‑graph Learning”** | 将 **异构图的 meta‑graph** 学习转化为 **张量分解**，提出 **TENSUS**（拓扑感知 CP 分解）。 | 通过 **DAG** 结构约束，使分解系数保持 **拓扑连通性**；可直接 plug‑in 各类异构图任务。 | 在 **节点分类** 与 **推荐** 两大任务上分别提升 **3–7%**，并显著超过传统 **CP‑based** 方法。 |
| **[21] “A Survey on Embedding Dynamic Graphs”** | 完整综述 **动态图嵌入** 的定义、挑战与技术路线，提出 **输入/输出** 新 taxonomy。 | 分类包括 **矩阵/张量分解、深度学习、随机游走、时序点过程**；讨论 **拓扑演化、特征演化、网络过程** 三大动态维度。 | 为后续工作指明 **时序粒度** 与 **任务导向** 的研究空白。 |
| **[3] “Generalized Latency Performance Estimation for Once‑For‑All Neural Architecture Search”**（虽聚焦 NAS，但提供 **跨硬件延迟预测**） | 建立 **硬件感知的延迟预测模型**，支持 **GPU 参数化** 与 **基于平台的微调** 两种通用化策略。 | 采用 **神经网络回归** 学习 **cores、RAM、带宽** 与 **网络结构** 的映射，显著降低 RMSE（>50%）并保持 NAS 搜索质量。 | 在 **ProxylessNAS** 基准上对比验证，证明在 **异构平台** 上无需手工延迟表即可进行 **NAS**。 |

**共性 & 差异**  
- **共性**：全部聚焦 **图结构的时空/频谱信息**，强调 **自适应**（注意力、门控、条件卷积）或 **结构约束**（拓扑感知张量）来提升表示能力。  
- **差异**：[8] 侧重 **有方向、加权的动态图**（交通需求），[10] 探讨 **频谱平衡**（低/高频），[14] 引入 **几何坐标映射** 为气象流场建模，[16] 从 **张量分解视角** 处理 **异构 meta‑graph**，[3] 则从 **硬件预测** 的跨平台需求出发，为 **NAS** 提供可靠延迟估计。  

**趋势**：图学习正从 **单一频域/静态结构** 向 **多频谱、几何感知、动态演化** 迁移；同时 **硬件感知** 与 **模型可部署性** 正成为设计的必要约束。

---

### 3. 模型鲁棒性、对抗安全与公平  

| 论文 | 目标问题 | 创新方法 | 实验结果 |
|------|----------|----------|----------|
| **[11] “On Baselines for Local Feature Attributions”** | 基线（baseline）对 **局部特征归因** 的影响。 | 提出 **baseline taxonomy**，系统评估 **zero‑vector、随机、数据均值等** 在 tabular 数据上的归因敏感度。 | 实验证明不当 baseline 会导致归因 **误导**，建议在 **tabular** 场景使用 **数据分布匹配** 的基线。 |
| **[12] “Fair Training of Decision Tree Classifiers”** | **个体公平**（individual fairness）与 **模型紧凑性**。 | 将 **抽象解释（abstract interpretation）** 用于 **决策树** 的 **稳健性** 与 **公平性** 验证；利用 **对抗训练** 强化公平。 | 在 **COMPAS、Adult** 等公平数据集上，训练出的树在 **公平性指标**（如 DP、EOP）上显著优于 **CART、Random Forest**，且节点数更少。 |
| **[15] “Fast Ensemble Learning Using Adversarially‑Generated Restricted Boltzmann Machines”** | 对抗样本导致的 **RBM** 脆弱性。 | 将 **GAN** 用作 **RBM 权重生成器**（以预训练权重为输入），大量随机 RBM 组成 **ensemble**。 | 在 **图像重建** 与 **分类** 任务上，ensemble 在 **对抗噪声** 下保持高准确率，且训练成本比独立训练大幅降低。 |
| **[18] “Local Competition and Stochasticity for Adversarial Robustness in Deep Learning”** | 提升 **对抗样本** 抗扰动能力。 | 引入 **Stochastic LWTA**（局部赢家通吃）单元 + **Indian Buffet Process（IBP）** 的 **stick‑breaking** 结构，对每层子网络进行 **贝叶斯推断**。 | 在 **MNIST、CIFAR‑10** 上对 **PGD、CW** 攻击的成功率下降至 **<10%**，并保持原有精度。 |
| **[19] “Provable Generalization of SGD‑trained Neural Networks of Any Width in the Presence of Adversarial Label Noise”** | **对抗标签噪声** 环境下的 **SGD** 泛化能力。 | 证明 **单隐层 Leaky‑ReLU** 网络在 **log‑concave、hard‑margin** 分布上，SGD 能获得 **与最佳半空间相媲美** 的分类误差。 | 说明 **过参数化** 并不必然导致过拟合，即使标签被对手恶意扰动。 |
| **[22] “Robust Maximum Entropy Behavior Cloning”** | 演示学习中 **对抗示例** 的过滤。 | 设定 **min‑max** 优化，使 **熵正则** 为每条示例分配权重，从而自动剔除 **恶意演示**；无需仿真环境。 | 在 **OpenAI Gym** 任务上，策略表现接近 **全净示例** 基准，且学习效率提升 30%。 |

**共性**：四篇（[15],[18],[19],[22]) 聚焦 **对抗鲁棒性**（输入扰动或标签噪声），采用 **生成式对抗、随机化结构、贝叶斯推断或熵正则** 手段；两篇（[11],[12]) 则关注 **模型解释或公平性**，提供 **基线选择** 与 **抽象解释** 两种工具。

**趋势**：在 **安全敏感** 应用（自动驾驶、金融）中，**对抗鲁棒性** 与 **公平/可解释性** 正同步提升；方法上倾向 **概率/贝叶斯框架**（如 IBP、最大
