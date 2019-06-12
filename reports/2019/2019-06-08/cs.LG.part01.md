# 2019-06-08 · cs.LG · Part 1/1

> 论文数：18 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2019‑06‑08 cs.LG 研究动态报告**  
（共 18 篇论文，全文基于摘要撰写，所有专有名词、模型/数据集名称保持原文）

---

## 1. 当日热点方向概览

| 方向 | 论文数量 | 主要技术关键词 |
|------|----------|----------------|
| **模型鲁棒性 / 对抗安全** | 6 (1,4,6,8,12,16) | Bi‑Tempered loss、学习式优化器、黑盒查询、Gabor噪声、特征归因检测、可证明鲁棒的提升树 |
| **概率图模型与因果/混杂校正** | 1 (2) | 部分线性可加 Gaussian 图模型、L₁ 正则化、MaPPLE |
| **时序预测与在线学习** | 2 (3,17) | Total‑Variation 约束、Haar 小波、梯度运输（IGT） |
| **强化学习离线评估** | 1 (5) | 边缘重要抽样（MIS）、非平稳 MDP、Cramér‑Rao 下界 |
| **生成模型（分子、图像、OT）** | 3 (7,9,13) | 两步图卷积解码、半离散 Wasserstein 最小化、卷积双向吸引网络 |
| **硬件/系统层面加速** | 1 (10) | 计算存储（CM）核心、并行棱镜拓扑、CNN流水线 |
| **科学计算 / 物理感知** | 1 (11) | 辐射传输模型（RTM）模拟、光谱成像 |
| **异常检测 / OOD / 公平性** | 3 (14,15,18) | Outlier Exposure + Confidence Control、最大加权损失差异（MWLD）、子模选择（apricot） |
| **其他** | 1 (5) | …（已列入强化学习）|

可以看到 **鲁棒性** 与 **生成模型** 两大主题是当天最活跃的研究热点，分别聚焦于 **“如何让模型在噪声/攻击下仍保持性能”** 与 **“如何更高效、更可解释地生成高质量结构（图、分子、图像）”**。与此同时，**在线学习的方差降低**、**离线强化学习评估的方差控制** 以及 **硬件层面的能效提升** 也出现了突破性进展。

---

## 2. 代表性工作及核心贡献

### 2.1 鲁棒性 / 对抗安全

| 编号 | 题目 | 关键创新点 | 适用任务/实验 |
|------|------|-----------|----------------|
| **[1]** | *Robust Bi-Tempered Logistic Loss Based on Bregman Divergences* | 在 softmax 与 log‑loss 中分别引入**高温**与**低温**参数（两温度），得到 **非凸** 的 Bi‑Tempered loss，基于 **Bregman divergence** 推导；通过调温实现对标签噪声的天然鲁棒。 | 在大规模分类数据集（未列出具体名称）上对比传统 cross‑entropy 与基于 Tsallis divergence 的两温度方法，显示更强的噪声容忍度。 |
| **[4]** | *Using learned optimizers to make models robust to input noise* | 使用 **元学习**（meta‑training）训练一个 **learned optimizer**，使其在训练阶段就产生对 **未知 Gaussian 噪声** 更稳健的分类器；在与 Adam 等传统优化器对比时，噪声尺度变化时鲁棒性提升。 | 评估了多种图像腐蚀（scale、translation、brightness、contrast）以及多组未见噪声；在部分任务上提升约 5‑10% 的准确率。 |
| **[6]** | *Making targeted black-box evasion attacks effective and efficient* | 系统化分析 **查询预算** 与 **攻击效果** 的权衡，提出两种基于 **替代模型（substitute model）** 的攻击策略，使查询次数比传统方法少 **3 个数量级**（≈500 vs ≈20 000）。 | 在 Google Cloud Vision API 上的定向攻击实验验证了查询效率大幅提升，表明实际云服务的安全防护比文献中描述的更脆弱。 |
| **[8]** | *Sensitivity of Deep Convolutional Networks to Gabor Noise* | 发现 **Gabor 程序化噪声** 能像 Universal Adversarial Perturbations 那样形成 **输入无关的攻击**，且不同 DCN 结构（ResNet、VGG 等）对其均表现出明显敏感性。 | 通过可视化噪声模式、对比不同网络的攻击成功率，提供了对 UAP 机理的全新解释方向。 |
| **[12]** | *ML-LOO: Detecting Adversarial Examples with Feature Attribution* | 观察到 **对抗样本** 与 **原始样本** 的 **特征归因**（feature attribution）分布差异显著，提出 **基于 LOO 估计的归因尺度阈值** 检测框架；进一步融合 **多层归因** 以捕捉不同置信度的攻击。 | 在 CIFAR‑10、ImageNet 等多个数据集上，对比现有检测方法（如 KD、特征 squeezing）取得 **更高的真阳率与更低的误报率**，并对跨攻击转移表现出稳健性。 |
| **[16]** | *Provably Robust Boosted Decision Stumps and Trees against Adversarial Attacks* | 首次为 **提升树（XGBoost 等）** 提供 **可证明的 L∞ 对抗鲁棒性**：对 **决策树桩** 给出 **exact min‑max robust loss**，实现 **O(T log T)** 的计算；对完整提升树求解 **上界** 并进行梯度优化。 | 在 MNIST、Fashion‑MNIST、CIFAR‑10 上的对抗鲁棒测试中，误差率分别为 12.5%、23.2%、74.7%（ε∞ 分别为 0.3、0.1、8/255），与最先进的对抗鲁棒卷积网络相当。 |

**共性总结**  
- **对抗/噪声鲁棒** 已从 **损失函数层面**（Bi‑Tempered loss）、**优化器层面**（learned optimizer）延伸到 **检测层面**（ML‑LOO）以及 **模型结构层面**（boosted trees）。  
- 多数工作通过 **理论分析（凸/非凸性、上界/下界）** 与 **大规模实验** 双管齐下，既说明方法的 *可解释性*，又提供 **实际部署价值**（如对云 API 的攻击验证）。  
- **查询效率** 与 **计算可证明性** 是当前研究的两大技术瓶颈，分别在黑盒攻击与树模型鲁棒性中得到突破。

### 2.2 生成模型与结构化数据

| 编号 | 题目 | 创新要点 | 任务/实验 |
|------|------|----------|-----------|
| **[7]** | *A Two-Step Graph Convolutional Decoder for Molecule Generation* | 采用 **两步解码**：① 通过全连接层生成 **分子式（bag‑of‑atoms）**；② 用 **图卷积网络** 在同一潜在向量上构造 **键**。实现 **自动编码器** 框架，提升 **重构率** 至 **90.5%**（原 76.7%），并在 **ZINC 250k** 数据集上改进 **属性优化**（分子距离约束）。 | 评估新颖性、唯一性、有效性、属性提升四项指标，展示在化学分子设计中的实用性。 |
| **[9]** | *A gradual, semi-discrete approach to generative network training via explicit Wasserstein minimization* | 将 **生成网络输入** 视为 **连续分布**（半离散），在 **最优传输（OT）** 框架下直接求 **确定性映射**；交替执行 **(a) 求解 OT 映射** 与 **(b) 对生成器进行回归**，实现 **显式 Wasserstein 距离最小化**。 | 在 **MNIST** 与 **Thin‑8** 数据集上验证收敛性和生成质量，亦对 **Wasserstein 距离的不适用情形** 进行讨论。 |
| **[13]** | *Convolutional Bipartite Attractor Networks* | 将 **古典吸引网络** 与 **现代卷积** 结合，提出 **卷积双向吸引网络**（Convolutional Bipartite），并配套 **新型激活函数、训练损失、连通约束**；实现 **大规模图像补全、超分辨** 等任务。 | 在图像补全与超分辨率基准上与前沿的深度生成模型对比，展示在 **约束满足与噪声清除** 方面的竞争力。 |

**共性总结**  
- 三篇工作均在 **结构化输出**（分子图、离散样本、图像）上采用 **两阶段或交替优化** 的思路，避免一次性直接产生高维离散结构的难题。  
- **图卷积** 与 **optimal transport** 成为提升 **生成质量** 与 **可解释性** 的关键工具。  
- 实验均在 **公开基准（ZINC、MNIST 等）** 上展示 **显著的性能提升**（如重构率、生成多样性），表明这些方法在 **药物发现** 与 **图像生成** 等实际场景具备落地潜力。

### 2.3 在线学习与方差降低

| 编号 | 题目 | 方法要点 | 成果 |
|------|------|----------|------|
| **[3]** | *Online Forecasting of Total-Variation-bounded Sequences* | 设计 **O(n log n)** 的在线算法，利用 **Haar 小波局部结构** 实现对 **总变差（TV）上界 Cₙ** 的自适应预估；理论上达 **\tilde{O}(n^{1/3})** 的累计误差率，并给出匹配的下界。 | 首个在 **多项式时间** 内实现 TV‑序列 **最优** 预测；证明传统 **online gradient descent** 只能达到 **\tilde{Ω}(√n)** 的劣势。 |
| **[17]** | *Reducing the variance in online optimization by transporting past gradients* | 提出 **隐式梯度运输（IGT）**：将过去迭代的梯度 **映射** 到当前点（不显式计算 Hessian），消除梯度“陈旧性”。 IGT 可直接替代 Adam、Heavy‑Ball 中的梯度估计。 | 在多种网络结构与基准任务上实现 **state‑of‑the‑art** 结果；在 **等 Hessian** 情形下证明 **最优渐进收敛率**。 |

**共性**：两篇工作都关注 **如何在有限信息/单遍数据** 环境下 **降低方差** 与 **提升适应性**——前者通过 **信号结构（TV）**，后者通过 **梯度再利用（IGT）**。二者的理论分析均提供了 **匹配的下界/上界**，说明方法的 **最优性**。

### 2.4 强化学习离线评估

| 编号 | 题目 | 创新点 | 结果 |
|------|------|--------|------|
| **[5]** | *Towards Optimal Off-Policy Evaluation for Reinforcement Learning with Marginalized Importance Sampling* | 引入 **边缘重要抽样（MIS）**：递归估计目标策略在每一步的 **状态边缘分布**，从而显著降低传统 **重要抽样** 随时间指数增长的方差。误差上界 **仅随 H（时间步）线性**，匹配 **Cramér‑Rao** 下界（乘以 H）。 | 在 **时变、部分可观测、长视野** 的 RL 环境中实验验证，显示较传统 IS、WIS、DR 等方法 **更低的均方误差**。 |

此工作突破了 **离线 RL** 中 **方差爆炸** 的传统瓶颈，为 **安全策略迭代** 提供了更可靠的评估手段。

### 2.5 硬件/系统层面加速

| 编号 | 题目 | 关键设计 | 实验 |
|------|------|----------|------|
| **[10]** | *5 Parallel Prism: A topology for pipelined implementations of convolutional neural networks using computational memory* | 采用 **计算存储（CM）** 核心实现矩阵‑向量乘的 **O(1)** 本地运算；提出 **Parallel Prism** 图拓扑，以最低的 **每通道带宽需求** 支持 **全流水线** 的 CNN 推理。证明 **CNN 拓扑同构** 与该图的同构映射。 | 将 **ResNet‑32** 映射至 CM 核心阵列，展示理论带宽优势并评估能效与延迟。 |

该论文为 **在存算融合芯片上实现大规模 CNN** 提供了 **可扩展的网络层级拓扑**，对 **边缘 AI** 与 **低功耗推理** 有重要意义。

### 2.6 科学计算与遥感

| 编号 | 题目 | 贡献 | 应用 |
|------|------|------|------|
| **[11]** | *Learning Radiative Transfer Models for Climate Change Applications in Imaging Spectroscopy* | 用 **神经网络** 模拟 **辐射传输模型（RTM）**，实现 **数倍** 的推理加速，克服传统 RTM 在高分辨成像光谱仪上 **计算瓶颈**。 | 为 **珊瑚礁退化、温室气体监测** 等气候变化研究提供快速成像光谱分析手段。 |

### 2.7 异常检测、OOD 与公平性

| 编号 | 题目 | 方法 | 关键发现 |
|------|------|------|----------|
| **[14]** | *Outlier Exposure with Confidence Control for Out-of-Distribution Detection* | 提出 **OECC**：在 **Outlier Exposure** 基础上加入 **置信度控制** 的新损失，使网络在 **不访问 OOD 数据** 的前提下提升 OOD 检测效果；还能与 **Mahalanobis Detector**、**Gramian Matrices** 等后处理方法组合。 | 在 **图像** 与 **文本** 分类任务上均显著提升 OOD 检测准确率。 |
| **[15]** | *Maximum Weighted Loss Discrepancy* | 定义 **最大加权损失差异（MWLD）** 以度量不同子群体之间的 **损失不平等**；证明在 **等权重** 情形下 MWLD **不可估计**，并给出针对特定加权函数的 **有效估计** 方法；进一步展示 **loss variance 正则化** 可在不牺牲整体精度的情况下 **减半 MWLD**。 | 在四个公平性基准数据集上实验，验证 MWLD 与 **组公平**、**人口统计转移鲁棒性** 的关联。 |
| **[18]** | *apricot: Submodular selection for data summarization in Python* | 开源 **apricot** 包实现 **子模（submodular）** 贪心选择（包括 **lazy greedy** 与 **numba 加速**），提供 **facility‑location** 与 **特征基** 两种集合函数；展示在 **大规模数据** 上的 **快速子集抽取** 能保持模型性能。 | 在多种数据集上训练模型，仅使用子集数据即可达到与全数据相近的精度，显著降低训练成本。 |

### 2.8 其他方向

- **[2]** 提出 **Partially Linear Additive Gaussian Graphical Model (
