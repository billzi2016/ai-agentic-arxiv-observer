# 2023-03-10 · cs.LG · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑03‑10 cs.LG 每日研究动态报告**  
（共 48 篇论文，约 10 万字摘要）  

---  

## 一、全局热点概览  

| 热点方向 | 涉及篇数 | 关键技术/关键词 | 主要驱动力 |
|---|---|---|---|
| **因果发现与图结构算法** | 4（[1],[28],[37],[38]） | d‑分离稀疏性、PC/UniformSGS、稀疏图 Transformer、Permutation‑equivariant 层、近邻图搜索理论 | 大规模图模型的可解释性与可扩展性 |
| **高效递归/时序模型** | 4（[2],[22],[30],[33]） | RTRL＋稀疏激活、全 MLP 时间序列 Mixer、QD‑RL 融合、Grokking 与 Double‑Descent 统一 | 使长序列学习在资源受限环境下可行 |
| **生成式扩散模型及其安全** | 5（[3],[9],[10],[19],[46]） | Diffusion 合成 EHR、Krylov‑加速逆问题、Trojan 攻击、连续 Gromov‑Wasserstein、神经 PDE（Functional Conv） | 生成质量、计算加速、稳健性、跨模态映射 |
| **强化学习 / 控制** | 4（[4],[8],[27],[30]） | 多代理 BO‑ES、非平稳 CMDP、InfoGating、QD‑RL 统一框架 | 样本效率、约束满足、鲁棒控制 |
| **公平性、鲁棒性与分布稳健** | 4（[5],[14],[25],[27]） | 社会感知卷积、Probabilistic Group DRO、Bayesian‑Decision‑Theory 长尾分类、信息门控 | 消除系统性偏差、提升小众/弱势群体表现 |
| **不确定性估计与贝叶斯方法** | 5（[12],[13],[20],[32],[45]） | Deterministic Uncertainty Methods（DUMs）、SPD‑Sliced‑Wasserstein、DP‑MH、局部线性协方差传播 | 提高模型可信度、隐私‑效率三角 |
| **联邦学习 & 隐私** | 9（[29],[34],[35],[40],[41],[42],[44],[32],[45]） | 数字孪生 KD、Partial‑Label FL、全去中心化 P2P、IRT 私密谱估计、Complement Sparsification、Zone‑FL、Adversarial Contrastive KD、DP‑MH、局部线性不确定性 | 异构数据、通信压缩、法规合规 |
| **多模态、时序与事件建模** | 4（[17],[24],[31],[47]） | Latent Modality Structure、点过程深度模型、Evo‑Learning 设计空间、泳池能源基准 | 捕获跨域语义、系统级建模 |
| **科学与工业应用** | 7（[6],[11],[15],[18],[36],[43],[46]） | 神经先验、NFL 选秀、化工异常检测、COVID‑DBN+NN、TransformerCVN、GNSS vs UWB、神经 PDE | 将机器学习嵌入高价值领域 |
| **理论分析 / 优化** | 5（[7],[23],[31],[33],[38]） | RL‑RLCT、随机化 Bandit 通用框架、Multi‑Objective 进化/学习、Grokking‑Double‑Descent 统一、近邻图近似理论 | 为新算法提供可靠上界与收敛保证 |

> **总体趋势**：  
> 1. **稀疏化与结构约束**（图结构、活动/参数稀疏、稀疏注意力）成为降低计算/内存成本的主流思路。  
> 2. **生成式扩散模型**不再局限于图像，而被快速迁移到医疗、逆问题、时空映射等高价值场景，同时安全性（Trojan）和理论可解释性（GWOT）受到关注。  
> 3. **联邦学习**正从“中心服务器 + 同构模型”向“异构模型 + 隐私‑效率并重”的方向演进，数字孪生、去中心化 P2P、层次化 Zone‑FL 等新范式层出不穷。  
> 4. **公平性与鲁棒性**的研究已渗透到交通需求、长尾分类、信息门控等任务，关注点从“提升整体精度”转向“缩小群体差距”。  
> 5. **理论驱动**的工作（RLCT、Bandit 通用分析、近邻图搜索）为新算法提供了更坚实的数学支撑。  

---  

## 二、主题化深度剖析  

### 1️⃣ 因果发现与图结构算法  

| 论文 | 关键贡献 | 方法细节 | 实验/评估 |
|---|---|---|---|
| **[1] On the Unlikelihood of D‑Separation** | ① 证明在大规模随机 DAG 上 d‑分离极少出现（概率指数衰减），② 对 PC 与 UniformSGS 的**平均情况**复杂度给出上界。 | - 设随机 DAG 生成模型：有向边 (vₐ→v_b) 以 i.i.d. 概率 p₁ (a<b) 出现。<br>- 计算子集 V\{x,y} d‑分离 x 与 y 的条件概率上界。<br>- UniformSGS 为 SGS 的均匀采样变体。 | 通过理论分析与数值模拟展示：<br>• 当图密度不随 |V| → ∞ 收敛至 0 时，PC 与 SGS 在平均情形下均失效。 |
| **[28] Exphormer: Sparse Transformers for Graphs** | 提出 **Expander‑Graph + 虚拟全局节点** 的稀疏注意力机制，使图 Transformer 复杂度 **线性**，并在多个基准上刷新 SOTA。 | - 两类稀疏模式：① 虚拟全局节点（所有节点均可直接访问），② 基于 **expander graph** 的稀疏子图。<br>- 在 GraphGPS 框架中挂载，保持全局信息流通。 | 在 OGB‑MolPCBA、PCQM4Mv2、ZINC 等 7+ 数据集上实现 SOTA；对 10⁶+ 节点的大图亦能稳定训练。 |
| **[37] Fast computation of permutation equivariant layers with the partition algebra** | 为 **Permutation‑Equivariant Linear层** 构造 **低秩张量基**（类 diagram basis），显著降低前向/反向乘法代价。 | - 利用 **partition algebra** 的表示论，将基向量写为 Kronecker 积形式。<br>- 提出基于低秩张量的 **快速乘法算法**，理论上乘法复杂度从 O(n³) 降至 O(n²)。 | 在 DeepSets 与 Transformer 的注意力子层上实验，对比基于 orbit basis 的实现，速度提升约 2‑3 倍，误差保持不变。 |
| **[38] A Theoretical Analysis Of Nearest Neighbor Search On Approximate Near Neighbor Graph** | 首次给出 **近似近邻图（ANN‑Graph）** 上 **贪心搜索** 的理论收敛/近似保证（低维稠密向量情形）。 | - 引入 **Approximation Factor α** 对构建图的误差进行量化。<br>- 利用几何学工具（Voronoi 区、ε‑net）推导 **搜索路径长度** 与 **成功概率** 的上界。 | 在合成高维数据和实际 SIFT/Deep1B 上的实验表明，理论上界与经验误差吻合；为工业级 ANN 库提供理论依据。 |

**共性**：三篇均围绕 **稀疏结构**（稀疏注意力、稀疏线性层、稀疏图）来实现 **可伸缩** 与 **理论可解释**。  
**差异亮点**：  
- [1] 侧重 **因果图的统计稀疏性** 与 **PC/SGS** 的平均复杂度；  
- [28] 则提供 **稀疏 Transformer** 的 **模型层面** 方案，直接用于 **图神经网络**；  
- [37]/[38] 关注 **线性代数层面** 与 **近邻搜索** 的 **计算复杂度**，为**底层实现**提供加速手段。  

**值得关注的趋势**：稀疏化已经从 “只在模型层面” 向 “数学层面的结构化稀疏” 渗透（如 partition algebra），未来可能出现 **统一的稀疏代数框架**，兼容图、集合、序列等多模态结构。

---

### 2️⃣ 高效递归 & 时序模型  

| 论文 | 核心创新 | 目标任务 / 数据 | 主要实验 |
|---|---|---|---|
| **[2] Efficient Real Time Recurrent Learning through combined activity and parameter sparsity** | 证明 **高稀疏激活** 能将 **RTRL** 的计算量从 O(N⁴) 大幅削减，且 **不使用近似**（保留 exact gradients）。| 目标：在线学习（实时）RNN； 评价指标：内存占用、 FLOPs、预测误差。| 在字符语言建模和小规模时间序列上实现 **≈ 30×** 计算加速，误差几乎不变。|
| **[22] TSMixer: An All-MLP Architecture for Time Series Forecasting** | 通过 **时间‑特征混合层**（Time‑Mixer + Feature‑Mixer）实现 **纯 MLP** 时间序列预测；对比 LSTM/Transformer，保持或超越 SOTA。| 多变量时间序列（Electricity、Traffic、M5 零售），重点在 **跨特征信息融合** 与 **长预测步长**。| 在 M5 上获得 **2.4%** 更低的 RMSSE；在学术基准上与 N‑BEATS、Informer 持平。|
| **[30] Understanding the Synergies between Quality‑Diversity and Deep Reinforcement Learning** | 将 **QD** 与 **actor‑critic** RL 融合，提出 **Generalized Actor‑Critic QD‑RL** 框架；实现 **PGA‑ME (SAC)** 与 **PGA‑ME (DroQ)**。| 环境：Humanoid（高维连续控制），任务：在 QD‑RL 中提升探索多样性。| 新算法在 Humanoid 上首次突破 **90%** 成功率，超越仅使用 TD3 的 QD‑RL。|
| **[33] Unifying Grokking and Double Descent** | 提出 **Pattern‑Learning‑Speed** 视角，将 **grokking**（训练中出现长时间“看不见的学习”) 与 **double‑descent** 统一解释；首次给出 **模型层面的 grokking** 实验。| 合成函数拟合、Transformer‑based 分类；分析 **模型容量 vs. 训练步数** 的双向曲线。| 在 CIFAR‑10 与随机函数数据上复现 **grokking** 现象，并展示 **模型宽度** 对其出现的调控作用。|

**共性**：**降低时序模型的计算/记忆开销**（稀疏 RTRL、全 MLP）以及 **提升样本效率**（QD‑RL、Grokking 统一解释）是主线。  
**差异亮点**：  
- [2] 通过 **活动稀疏** 直接在 **梯度计算层面** 减负；  
- [22] 采用 **混合 MLP** 结构，摆脱循环/注意力的“序列依赖”。  
- [30] 将 **进化多样性** 与 **深度 RL** 融合，拓宽 **探索空间**；  
- [33] 侧重 **学习动力学理论**，为解释上述效能提供了 **数学框架**。  

**趋势**：**稀疏激活 + 结构化 MLP** 可能成为 **RTRL 与 Transformer** 的共通加速方向；**QD 与 RL 的深度融合** 预计将在 **机器人/仿真** 中继续发力。

---  

### 3️⃣ 生成式扩散模型与安全  

| 论文 | 主要贡献 | 方法细节 | 实验场景 |
|---|---|---|---|
| **[3] EHRDiff** | 将 **扩散模型** 首次用于 **电子健康记录 (EHR) 合成**，在 **隐私保护** 与 **数据真实性** 上达到 SOTA。| - 采用 **VE/VP** 参数化的 **DDPM**；<br>- 引入 **时间特征嵌入** 与 **离散病历序列编码**；<br>- 通过 **隐私泄露
