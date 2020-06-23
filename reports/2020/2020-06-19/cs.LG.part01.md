# 2020-06-19 · cs.LG · Part 1/1

> 论文数：47 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑06‑19 cs.LG 研究动态报告  
**共 47 篇论文**（第 1 / 1 部分）  
报告遵循以下结构：  

1. **本日热点方向概览**  
2. **代表性工作深度拆解（按主题分组）**  
3. **新颖方法与技术亮点**  
4. **值得关注的趋势与未来走向**  
5. **对非专业读者的科普解释**  

> 所有解释均严格基于摘要内容，未自行推断。专有名词、模型、数据集名称均保持原文英文。

---

## 1️⃣ 本日热点方向概览  

| 主题 | 涉及论文（编号） | 关键关键词 |
|------|-------------------|------------|
| **模型压缩与稀疏化** | 1 | 权重重要性、Hessian、线性模型、神经网络、Magnitude‑based pruning |
| **公平聚类** | 2、17 | Probabilistic fair clustering、Group‑representative clustering、颜色/属性均衡 |
| **差分隐私 & 归一化层** | 3、16、28 | DP‑SGD、BatchNorm、RobustNorm、Term‑wise DP‑SGD |
| **联邦学习 & 分布式通信** | 7、19 | FedFMC、Error Feedback 替代方案、压缩通信 |
| **持续学习 & 正则化** | 11、29 | 正则化‑基持续学习、梯度路径等价、隐式正则化 |
| **半监督学习与标签选择** | 4、15、25 | Importance labeling、Self‑training、Poisson learning |
| **贝叶斯优化 & 矩阵运算加速** | 9、32 | 缺失输入的 BO、快速矩阵平方根 |
| **强化学习创新** | 21、31、33、42、44、46、47 | 液体火箭发动机控制、Operator 视角、Reward‑free RL、Forward‑Invariant Safe RL、Band‑limited SAC、Deep Implicit Coordination Graph、Infinite GP Mixture |
| **对抗鲁棒性** | 10、14、20、24、30 | 预测时 BN、Multi‑view 攻击、序列分类攻击、通用鲁棒性框架、Diffusion Probabilistic Models（高质量生成） |
| **图神经网络与图结构学习** | 22、35、46 | Node proximity pooling、符号模型提取、隐式协同图 |
| **自监督 / 少样本学习** | 37、38 | ProtoTransfer、Class Normalization (ZSL) |
| **自动化模型搜索** | 36 | AutoOD (NAS for Outlier Detection) |
| **时间序列与表征学习** | 13、34、40 | TSER 基准、ESN 交叉验证、相位空间重建 NN |
| **数据集 / 基准发布** | 13、39 | TSER 档案、Sum‑of‑norms 认证 |
| **理论与框架** | 5、8、24、31、43、45 | 数据依赖 PAC‑Bayes、Contextual Bandit Model‑Selection、通用鲁棒性框架、Operator view、ODEtoODE、Online Kernel GAN |
| **可解释 AI 与人机协同** | 26 | XAI 对决策准确性的影响 |
| **其他新颖应用** | 6、12、18、27、41 | 床上姿势监测、NROWAN‑DQN、随机化树 GBDT、MXGNet 图形推理、Correntropy 回归 |

可以看到，**“模型可靠性/隐私/公平性”**、**“强化学习与安全控制”**、**“半监督/主动学习”** 与 **“大规模分布式训练”** 是本日最为密集的研究热点。

---

## 2️⃣ 代表性工作深度拆解  

### 2.1 模型压缩与权重重要性（论文 [1]）

- **核心贡献**：在 **线性模型** 中证明权重重要性等价于 **协方差缩放**，并把它与传统的 **Hessian‑based pruning** 关联；在 **神经网络** 中发现 **权重幅度** 与重要性可能出现 **反向关系**，即重要权重在训练后可能变得更小，导致 **基于幅度的剪枝** 失效。  
- **方法亮点**：推导 **渐近公式**，能够精确比较不同剪枝策略的性能；强调 **恰当的初始化** 对 magnitude‑based 剪枝至关重要。  
- **实验**：展示在浅层网络上，当重要权重变小后，传统剪枝会产生 **灾难性失败**，而基于 **Hessian结构的隐式正则化** 能更可靠地识别关键权重。

### 2.2 公平聚类（论文 [2] 与 [17]）

| 论文 | 关键点 |
|------|--------|
| **[2] Probabilistic Fair Clustering** | 将 **组成员资格的概率分配**（而非确定性标签）引入公平聚类；提供 **近似比率保证** 的算法；实验验证在组信息不确定时仍能保持公平性并揭示细微的偏差问题。 |
| **[17] Fair clustering via equitable group representations** | 提出 **group‑representative clustering**：聚类中心需要 **等价代表各族群**（而不是仅保持种群比例）。构建 **demographic‑parity / equal‑opportunity** 类比的公平指标；给出 **k‑median** 的近似算法并在真实数据上实证。 |

- **共性**：均超越传统的 **balance‑based**（比例）公平，关注 **代表性**（center‑level）。  
- **差异**：[2] 侧重 **概率组标签** 与 **算法近似比**，[17] 强调 **中心的等价表示** 与 **公平性理论的类比**（与分类公平的对应关系）。

### 2.3 差分隐私与归一化层（论文 [3]、[16]、[28]）

- **[3]** 研究 **Batch Normalization (BN)** 在 **DP‑SGD** 训练中的影响。提出 **无需额外隐私损失的 BN 集成方案**，实现更深网络的 **utility‑privacy 权衡**。  
- **[16] Towards an Adversarially Robust Normalization Approach**：观察到对抗样本会 **改变 BN 输入分布**，导致 **训练时统计量失效**。通过在 **推理时使用实际批次统计** 消除脆弱性；进一步设计 **RobustNorm**（不依赖大批次），在对抗环境下保留 BN 的优势。  
- **[28] Differentially Private Variational Autoencoders with Term‑wise Gradient Aggregation**：在 **VAE** 中加入多种 **散度正则项** 会放大梯度敏感度，导致噪声过大。提出 **term‑wise DP‑SGD**，对不同损失项分别加噪，使整体 **敏感度保持 O(1)**，显著提升私密 VAE 的训练质量。

> **技术互补**：三篇工作共同指出 **归一化层** 与 **梯度噪声** 在私密/对抗训练中是关键瓶颈，提出了 **统计量替换** 与 **分项噪声控制** 两大方向。

### 2.4 联邦学习与通信效率（论文 [7]、[19]）

- **[7] FedFMC**：在 **非 i.i.d.** 环境下，引入 **Fork‑Merge‑Consolidate** 机制：设备先 **分叉** 更新不同全局模型，再 **合并**、**整合** 为单一模型。实验表明在不增加 **全局共享子集** 或 **通信开销** 的前提下，显著提升非 i.i.d. 场景的收敛速度与精度。  
- **[19] A Better Alternative to Error Feedback**：针对 **压缩通信**（如 Top‑K）提出 **将任意收缩压缩器转化为不偏压缩器的构造**，从而能够直接使用已有 **无偏压缩算法**。相比传统 **Error Feedback (EF)**，内存占用更低、通信复杂度更好且假设更弱。还扩展到 **部分参与的联邦学习**。

### 2.5 持续学习正则化视角（论文 [11]、[29]）

- **[11]** 把 **正则化‑基持续学习** 看作 **二阶泰勒近似**（Hessian）对每个任务的损失；统一框架能衍生 **Elastic Weight Consolidation (EWC)**、**Kronecker‑factored Laplace** 等方法。理论上分析 **收敛性** 与 **有限样本泛化**，强调 **Hessian 近似精度** 对防止灾难性遗忘至关重要。  
- **[29] Gradient descent follows the regularization path for general losses**：证明对 **任意严格递减凸损失**，梯度下降的路径与 **正则化路径**（在同一方向上）一致；指出 **指数尾损失**（如 logistic）自带 **最大间隔** 正则化，而 **多项式尾损失** 可能收敛到 **低间隔** 解。为 **隐式正则化** 提供更一般的理论解释。

### 2.6 半监督学习与主动标签（论文 [4]、[15]、[25]）

| 论文 | 方法 | 关键实验 |
|------|------|----------|
| **[4] Gradient Descent in RKHS with Importance Labeling** | 在 **RKHS** 中基于 **重要性采样** 选择最有信息的未标样本进行 **Least Squares** 回归；证明在 **噪声小** 场景下比均匀采样拥有更快的收敛率。 | 合成与真实数据的实验验证理论收敛率。 |
| **[15] Statistical and Algorithmic Insights for Semi‑supervised Learning with Self‑training** | 对 **线性分类器** 的 **自训练** 给出 **非渐近、有限样本** 分析；展示 **拒绝低置信度样本** 能提升鲁棒性；强调 **正则化 / 类间间距** 对成功至关重要。 | 在 **Gaussian mixture** 上的理论实验；对更一般分布的风险分析。 |
| **[25] Poisson Learning** | 用 **Poisson 方程** 替代传统 **Laplacian** 半监督学习，尤其在 **极低标签率**（如 1%）时更稳健；进一步提出 **Poisson‑MBO**（基于图割的增强）提升准确度。 | 在 **MNIST、FashionMNIST、CIFAR‑10** 上的低标签实验，表现优于最新方法。 |

### 2.7 贝叶斯优化与矩阵运算加速（论文 [9]、[32]）

- **[9] Bayesian Optimization with Missing Inputs**：对缺失输入进行 **概率分布推断** 并抽样填补，随后构造 **基于 UCB 的 acquisition**，显式考虑 **填补不确定性**。在合成与真实工业任务上均展示出比直接删除缺失数据更好的收敛速度。  
- **[32] Fast Matrix Square Roots**：将 **Krylov 子空间** 与 **有理近似** 结合，提供 **O(N²)** 复杂度的 **矩阵平方根/逆平方根** 乘向量算法；仅需 <100 次 MVM 即可获得 4 位小数精度。进一步推广到 **变分高斯过程、贝叶斯优化、Gibbs 采样** 中的大规模矩阵运算。

### 2.8 强化学习前沿（共 8 篇）

| 编号 | 题目 | 创新点 |
|------|------|--------|
| 21 | **A Reinforcement Learning Approach for Transient Control of Liquid Rocket Engines** | 用 **深度 RL** 替代传统 **开环启动序列**；策略能自适应参数变化，计算开销极低，可与 **PID**、**MPC** 对比。 |
| 31 | **An operator view of policy gradient methods** | 将 **策略改进** 与 **投影** 抽象为两个算子，统一解释 **REINFORCE**, **PPO**；由此导出 **全局下界**，桥接 **策略** 与 **价值** 方法。 |
| 33 | **On Reward‑Free Reinforcement Learning with Linear Function Approximation** | 提出 **线性 MDP** 的 **Reward‑Free** 探索算法，样本复杂度仅与 **特征维度** 与 **规划时长** 多项式相关；同时给出仅 **
