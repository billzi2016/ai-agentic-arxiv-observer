# 2021-02-12 · cs.LG · Part 1/1

> 论文数：64 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑02‑12  cs.LG 研究动态报告**  
（共64篇论文，全部基于标题+摘要撰写，未作任何捏造或推断）

---

## Ⅰ 本日热点方向概览  

| 方向 | 关注要点 | 代表性论文 (编号) |
|------|----------|-------------------|
| **联邦学习 & 分布式优化** | ① 解决“慢设备”(straggler)导致的同步瓶颈 ② 兼顾强凸‑凹对抗、方差约减与加速 ③ 隐私‑安全聚合与离散高斯噪声 | 1、2、12 |
| **图神经网络 & 图嵌入** | ① 物理感知的电力系统参数/状态估计 ② 多模态/多层次图结构（多层双向、超图） ③ 解决异构、稀疏和不平衡问题 ④ 解释性可视化 | 4、7、10、15、21、24、57、58 |
| **大模型压缩、硬件适配 & 精度管理** | ① 运行时可重构的Transformer剪枝 (RT3) ② 动态精度模拟/光学神经网络 ③ 量化/稀疏化的“隐蔽”权衡 ④ 深度模型的谱正则化 | 3、8、9、19 |
| **优化算法与收敛理论** | ① 大批量优化（LARS/LAMB vs 传统） ② 随机重排(Random Reshuffling) 与局部/全局收敛 ③ 二阶Kronecker‑Factored Quasi‑Newton ④ 变分/投影Wasserstein梯度用于高维贝叶斯推断 | 5、6、33、43、46、51 |
| **可解释性、因果推断与公平性** | ① 基于物理的GNN解释 ② 预测性维护可解释模型 ③ 使用Do‑Calculus 进行隐变量因果估计 ④ 诊断深度模型在医疗数据中的偏差 | 4、20、34、52 |
| **自监督 & 对比学习** | ① 负样本高效采样 (语义条件负采样) ② 非对比学习的预测器设计与理论 ③ β‑VAE 归纳偏置的可视化 | 31、59、60 |
| **强化学习安全 & 结构** | ① 通过Meta‑Gradient发现可迁移的Option ② 数据投毒的强化学习攻击 ③ 基于梯度加权的离线RL | 48、27、56 |
| **生成模型、流模型与概率推断** | ① Jacobian determinant 的全局唯一性 ② Riemannian 贝叶斯积分 (Bayesian Quadrature) ③ Scalable Bayesian IRL (AVRIL) | 22、36、17 |
| **其它新兴趋势** | ① 统一视角的图卷积 vs 异构/同质 ② 量化卡 (Quantization Cards) ③ “相同硬币的两面”——超平滑与异质性 ④ 元学习的 PAC‑Bayes 与稳健正则化 | 15、9、11、28 |

---

## Ⅱ 代表性工作详解  

### 1. 联邦学习 (FL) 与分布式对抗优化  
| 论文 | 核心贡献 | 方法特色 | 实验/理论 |
|------|----------|----------|-----------|
| **[1] Hybrid Federated Learning (HFL)** | 在同步‑异步混合框架下显式拉取“慢设备”(straggler)的延迟权重，提出 **Adaptive Delayed‑SGD (AD‑SGD)** 进行近似合并。 | 同步 kernel + 异步 updater；延迟梯度近似；收敛率 $\mathcal{O}(1/(t+\tau))$，适用于凸/非凸问题。 | 通过理论证明与数值实验验证在异构IoT 环境中的效率提升。 |
| **[2] Federated Saddle Point Optimization** | 首个兼顾 **强凸‑凹** 对抗损失的联邦算法；在客户同质时通过多步本地梯度降低通信，在高度异构时退化至 **Minibatch Mirror‑Prox**（对数因素近似）。 | 组合 **SCAFFOLD**（方差约减）+ **Catalyst**（加速框架），实现对异构性的鲁棒加速。 | 收敛证明、对比实验展示在强凸‑凹任务上的通信节省。 |
| **[12] Distributed Discrete Gaussian Mechanism** | 端到端系统实现 **离散高斯噪声 + 安全聚合**，并给出离散高斯求和的隐私分析，研究量化误差对 DP‑FL 的影响。 | 对模型梯度进行 16‑bit 以内离散化；使用模运算与安全聚合；理论上实现与中心化 DP 同等效用。 | 实验显示在真实 FL 任务上可匹配中心 DP 精度，通信开销极小。 |

> **趋势观察**：从纯同步到 **Hybrid‑FL**、从单一梯度到 **方差约减+加速** 的组合，表明联邦学习正向 **“兼容异构、降低通信、保隐私”** 的方向快速演进。

### 2. 图神经网络 (GNN) 与图嵌入  
| 论文 | 核心贡献 | 方法/模型 | 评测 |
|------|----------|----------|------|
| **[4] Power‑GNN** | 将 **电力系统物理模型 (Effective Power Flow)** 融入 **图神经网络**，实现参数与状态的实时、解释性估计。 | 物理‑驱动的 GNN，显式学习线路导纳等物理参数；对未观测变量通过 NN 隐式建模。 | 在千负荷、百发电机的大规模电网上跑出显著误差降低。 |
| **[7] SCOUT** | 基于 **图注意力网络** 的多模态交互建模，预测车辆与弱势道路使用者 (VRU) 的 **社会一致轨迹**。 | 三种注意力机制（标准、双向、混合），使用 Integrated Gradients 解释交互重要性。 | 在 InD、ApolloScape、RounD 数据集上超越最新基线。 |
| **[10] DualHGCN** | 首个 **双超图卷积网络** 将 **多层双向网络** 转化为两组同质超图，实现 **多类型交互 (click/ inquire/ buy)** 的嵌入。 | 采用谱超图卷积 + intra/inter‑message‑passing；对稀疏、节点不平衡具有鲁棒性。 | 四个真实电商数据集的链接预测、节点分类均显著领先。 |
| **[15] Two‑sides of the Same Coin** | 统一解释 **异质性 (heterophily)** 与 **过平滑 (oversmoothing)** 两大 GCN 病症，提出 **节点级度相对度 & 节点异质性** 两个度量。 | 基于这两个度量提出 **结构‑边纠正** 与 **特征‑边纠正** 两种补偿策略，形成 **GGCN**。 | 在常见同质/异质图上均获得比单一方法更稳健的性能。 |
| **[21] Bootstrapped Graph Latents (BGRL)** | 采用 **自监督 Bootstrapping**（无需负样本）学习图表征；使用极简增强，显著降低显存需求。 | 单向预测不同增强的图；无需对比负例；可扩展至数亿节点的大图。 | 在 OGB‑LargeScale Challenge 中获胜，显存节省 2‑10×。 |
| **[24] Online Graph Dictionary Learning** | 首个 **在线** 学习 **图字典** 的框架，利用 **Gromov‑Wasserstein** 作为数据拟合项，实现对 **不同节点数、未配准图** 的在线更新。 | 随机优化 + Gromov‑Wasserstein 上界近似；支持标记图与无标签图。 | 在无监督嵌入、动态图跟踪任务上表现优于传统图卷积基线。 |
| **[57] Unified Lottery Ticket for GNN** | 将 **Lottery Ticket Hypothesis** 拓展至 GNN，提出 **图彩票 (GLT)** ——同时稀疏化 **邻接矩阵** 与 **模型权重**。 | 统一稀疏化框架 (UGS) + 迭代搜索；在 OGB‑LargeScale、Cora 等数据上实现 20‑98% MACs 节省且保持精度。 | 实证显示 GLT 在小图与大图上均可显著加速。 |
| **[58] RL for Data Poisoning on GNN** | 首次把 **强化学习** 用于 **图分类任务的训练时数据投毒**，通过离散动作空间搜索最破坏性的图修改策略。 | RL 代理在图结构空间进行离散操作；针对图分类的特定攻击目标。 | 为图安全研究提供了新的攻击基准。 |

> **趋势观察**：**“物理感知 + 可解释 + 多模态”** 成为图学习的核心；自监督 **Bootstrapping** 与 **Online Dictionary** 代表 **可扩展性** 的新方向；此外 **Lottery Ticket** 体系表明 **稀疏化** 同样适用于 **结构层**（邻接矩阵）。

### 3. 大模型压缩、硬件适配与精度管理  
| 论文 | 核心贡献 | 方法亮点 | 实验结果 |
|------|----------|----------|----------|
| **[3] RT3 (Run‑time Reconfigurable Transformer)** | **Hybrid Block‑structured Pruning**（块结构 + 模式）实现 Transformer 在移动设备上 **实时切换**（≤45 ms）以匹配 DVFS 频率，电池寿命提升 **4×**，精度下降 <1%。 | 第一步 BP（块剪枝），第二步 PP（模式剪枝）通过 **强化学习** 自动搜索多种稀疏模式；软硬件协同。 | 在 Transformer 与 DistilBERT 上均验证。 |
| **[8] Dynamic Precision Analog Computing** | 提出 **动态精度** 通过重复运算 + 结果平均降低模拟噪声对 **模拟/光学 NN** 的影响，实现 **能耗‑精度可调**。 | 兼容预训练模型；免重新训练；针对 shot‑noise、thermal‑noise、weight‑noise 进行噪声建模。 | ResNet‑50 能耗降低 **89%**，BERT 降 **24%**；光学 NN 能耗 2.7 aJ/MAC (ResNet‑50)。 |
| **[9] Confounding Tradeoffs for Neural Network Quantization** | 系统化梳理 **量化** 中常被忽视的 **“混淆权衡”(confounding tradeoffs)**（如量化粒度、硬件加速等），提出 **Quantization Cards** 用于统一报告实验设置。 | 通过对比实验展示这些权衡对 **后训练量化** (uniform & mixed) 精度影响大于量化算法本身。 | 在 CIFAR‑10/100、Tiny‑ImageNet 上验证。 |
| **[19] Depthwise Separable Convolutions for Spectral Normalization** | 为 **depthwise separable convolution** 设计极低开销的 **谱正则化** 方法，显著降低内存/时间需求。 | 直接在 DW‑Conv 上计算上界，无需额外特征矩阵。 | 在 MobileNetV2 等轻量网络上保持训练稳定性。 |

> **趋势观察**：**软硬件协同** 已成为提升 **移动/嵌入式** 推理效率的关键；从 **块/模式剪枝** 到 **动态精度**、**量化卡**，研究者正努力把 **能源‑延迟‑精度三角** 明确量化、可配置化。

### 4. 优化算法、收敛理论与大批量训练  
| 论文 | 贡献要点 | 方法概述 | 关键结论 |
|------|----------|----------|----------|
| **[5] Projected Wasserstein Gradient Descent (pWGD)** | 通过 **低秩投影** 缓解 KDE 在高维贝叶斯推断中的维度灾难，实现 **投影 Wasserstein 梯度流**。 | 将后验‑先验差的低秩子空间投影；分析收敛性。 | 实验证明随维度、样本数、核数均呈线性伸缩。 |
| **[6] Large‑Batch Optimizer Reality Check** | 对比 **LARS / LAMB** 与 **Nesterov / Adam** 在极大批量 (≥ 8K) 下的表现，证明传统优化器可匹配或超越新提出的专用优化器。 | 公平基准实验（相同学习率调度、数据增强等）。 | 为大批量训练设定了更强的 “baseline”。 |
| **[33] MetaGrad** | **多学习率自适应** 方法，使用 **元学习** 权重对不同学习率的经验表现进行加权，实现 **自适应加速**。 | 三种实现：全矩阵、sketch、坐标；理论上对 exp‑concave、强凸等都有更快速率。 | 在在线分类、回归基准上均优于 AdaGrad 与 OGD。 |
| **[43] ProxRR / FedRR** | 通过 **Proximal Random Reshuffling** 解决 **复合目标**（正则化 + 多任务）并在分布式/联邦设置下实现 **FedRR**。 | 每 epoch 只调用一次 proximal 计算；对齐本地局部梯度，降低通信。 | 在需要昂贵 proximal 的任务上比 Local‑SGD 快 ≤ n 倍。 |
| **[46] Kronecker‑Factored Quasi‑Newton for CNN** | 将 **K‑FAC** 扩展至卷积层，利用 **卷积 Hessian 的 Kronecker 结构** 达到一阶方法的内存、二阶方法的收敛优势。 | 记忆需求与一阶相近；每迭代时间显著低于原 K‑FAC。 | 在 MLP 自动编码器、CNN 上跑出 SOTA 收敛速度。 |
| **[51] Variance‑Reduced SGLD** | 将 **方差约减** 引入 **Stochastic Gradient Langevin Dynamics**，提升对非凸目标的局部收敛速度，并证明 **遍历性(ergodicity)**。 | 采用控制变量技术降低噪声方差。 | 实验显示在深度网络训练中能更快到达低能量区域。 |

> **趋势观察**：**大批量、分布式、方差约减 + 加速** 组合成为主流；理论上 **收敛率** 已从 $O(1/\sqrt{t})$ 推向 $O(1/t)$，且 **实现成本**（内存/通信）被显著压缩。

### 5. 可解释
