# 2020-07-13 · cs.LG · Part 1/1

> 论文数：46 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑07‑13  cs.LG（机器学习）每日研究动态报告  

**全文结构**  
1. **热点方向总览**  
2. **主题划分与代表性工作**（每个主题先给出共性概括，再逐篇列出核心贡献、技术要点、实验场景）  
3. **跨主题新颖方法与值得关注的趋势**  
4. **面向非专业读者的科普解读**  

---

## 1. 当日热点方向总览  

| 主题 | 涉及篇数 | 关键技术关键词 |
|------|----------|----------------|
| **通信/分布式学习 & 联邦学习** | 1, 14, 17, 31 | ADPSGD、Secure Aggregation、分布式 GCN、Random Check‑In |
| **生成模型、条件采样与模型融合** | 2, 5, 6, 15, 24, 40 | PL‑MCMC、KL‑融合、α‑Divergence、重建瓶颈、人工数据集、图生成 |
| **强化学习与规划** | 4, 25, 38, 41, 45 | 隐式分布式 Critic、样本收集策略、动量策略梯度、经验回放、黑盒攻击 |
| **图神经网络、关系学习、可解释图结构** | 17, 18, 29, 30, 36, 40 | 分布式 GCN、Lifted Relational NN、Relational Graph、Lifting压缩、多阶网络 |
| **蛋白质/生物序列大模型** | 10, 16 | ProtTrans、Intrinsic‑Extrinsic Convolution、Transformer‑XL、XLNet |
| **模型压缩、低秩/张量表示** | 8, 30, 32, 28 | 神经元死亡概率、结构化卷积压缩、T‑Basis、低秩鲁棒性 |
| **可解释性、鲁棒性、对抗防御** | 19, 23, 28, 45 | TrustNet、解释热图防御、低秩证书、硬标签攻击 |
| **理论分析、优化视角** | 11, 42, 44, 43, 33 | AMITE 多项式展开、正则化线性自编码、隐式偏差、Optimal‑Transport 表征、黑箱线性控制 |
| **自监督 / 其它新任务基准** | 9, 20, 39, 41, 21, 37, 12, 13, 46 | DinerDash Gym、Whitening、GeoStat、缺失奖励 Bandit、学生协作评估、医疗索赔预测、Tokamak 破裂预测、少样本域适应 |

> **总体趋势**：  
> - **通信效率仍是分布式/联邦学习的核心瓶颈**，多篇工作通过**自适应同步**（ADPSGD）或**随机检查‑In**等协议显著降低通信量。  
> - **生成模型的可解释与可控性**受关注：从**条件采样**（PL‑MCMC）到**模型融合**（KL‑fusion）再到**人工数据集**的系统性分析，显示生成模型仍未在真实复杂场景中取得稳健表现。  
> - **大规模生物序列语言模型**取得重大突破，利用 **超算**（Summit）在蛋白质预测任务上媲美/超越传统进化信息。  
> - **强化学习**呈现两条平行路线：一是 **分布式/样本高效**（如 A · Sample‑Collection、AD‑Policy‑Gradient），二是 **鲁棒性与安全**（黑盒攻击防御、低秩证书）。  
> - **图与关系学习**的**可解释结构**（Lifted Relational NN、Relational Graph）与 **压缩**（Lifting、T‑Basis）同步发展，为大规模图数据提供了算力友好的新工具。  

---

## 2. 主题划分与代表性工作  

### 2.1 通信与分布式学习（以及联邦学习中的隐私/质量推断）

| 编号 | 题目 | 核心贡献 & 方法 | 任务/实验 | 亮点 |
|------|------|----------------|----------|------|
| **1** | Adaptive Periodic Averaging: A Practical Approach to Reducing Communication in Distributed Learning | 提出 **ADPSGD**：在训练早期频繁同步、后期逐渐拉长同步周期，基于 **模型参数方差** 动态调节 averaging period。 | 多个 ImageNet‑类 **图像分类** 基准（CIFAR‑10/100 等） | 与 **CPSGD** 对比，通信量减半、在 100 Gbps 环境下加速 1.14‑1.27×，在 10 Gbps 环境下更显著 (1.46‑1.95×)。 |
| **14** | Quality Inference in Federated Learning with Secure Aggregation | 在 **安全聚合** (Secure Aggregation) 仍可推断单客户端数据质量；通过图像识别实验恢复参与者排序。 | 联邦学习 **图像分类** 任务 | 用于检测 **恶意行为**、稳定训练、衡量贡献；凸显安全聚合的潜在信息泄露。 |
| **17** | Distributed Training of Graph Convolutional Networks | 设计 **分布式梯度下降** 框架，使 GCN 的 **推理、反向传播、优化** 全部在多节点上并行；提供 **通信拓扑优化** 以匹配数据图结构。 | 多种图数据集的 **节点分类** / **链路预测** 实验 | 首次把 **GCN** 与 **分布式优化** 统一，理论上证明收敛到 stationary point。 |
| **31** | Privacy Amplification via Random Check-Ins | 在 **联邦学习** 场景下，每个客户端独立随机决定是否参与本轮训练，形成 **Random Check‑In** 协议；不依赖中心服务器的全局抽样或洗牌。 | DP‑SGD 任务；对比传统 **subsampling / shuffling** 的隐私/效用 | 首个适用于 **去中心化** 环境的 **隐私放大** 技术，提升 10 倍用户规模下的隐私-效用权衡。 |

**共性**：均围绕 **通信/信息流** 的优化或安全性进行改进，目标是在 **保持或提升模型精度** 的前提下降低**网络带宽**需求或**泄露风险**。  

**差异**：  
- 1 侧重 **同步频率的自适应调度**（算法层面），  
- 14 与 31 则关注 **隐私与质量推断**（系统层面），  
- 17 更专注 **图结构特有的分布式训练**（把网络拓扑映射为通信拓扑）。  

---

### 2.2 条件采样、生成模型与模型融合  

| 编号 | 题目 | 关键技术 | 实验/应用 | 贡献 |
|------|------|----------|----------|------|
| **2** | Projected Latent Markov Chain Monte Carlo: Conditional Sampling of Normalizing Flows | **PL‑MCMC**：在 normalizing flow 的潜在空间上做 **Metropolis‑Hastings**，实现 **精确条件采样**。 | 用于 **缺失数据** 的 MC‑EM 训练；在多数据集上验证 | 第一次提供 **理论保证** 的 **条件采样** 方法，推动 **生成模型** 在不完整数据上的实际应用。 |
| **5** | Model Fusion with Kullback–Leibler Divergence | 在 **Mean‑field** 假设下，把不同数据集的后验 **基于 KL‑散度** 进行 **assign‑and‑average** 融合。 | 动作捕捉、主题建模、联邦学习的 **贝叶斯神经网络** 实验 | 采用 **非参数** 方式高效融合，代码实现简洁，实验结果与最先进方法持平。 |
| **6** | Bridging Maximum Likelihood and Adversarial Learning via α‑Divergence | 引入 **α‑Bridge**，通过 **α‑散度** 在 **Maximum Likelihood** 与 **GAN** 之间平滑切换。 | 通过理论分析揭示与近期 **对抗学习正则化** 方法的关系 | 为 **生成模型** 的 **双重优势**（模式覆盖 + 真实感）提供统一视角。 |
| **15** | Reconstruction Bottlenecks in Object‑Centric Generative Models | 分析 **GENESIS**（VAE‑based）中 **重建瓶颈** 对 **场景分解** 的影响。 | 对 **真实世界图像** 进行重建与分割质量评估 | 证实 **瓶颈宽度** 决定了物体分解的上限，为设计更强 object‑centric 模型提供指引。 |
| **24** | Lessons Learned from the Training of GANs on Artificial Datasets | 在 **无限抽样、结构化流形** 的人工数据集上训练 GAN，研究 **混合生成器** 的效果。 | 人工数据 + CIFAR‑10 实验，对比 **Inception Score / FID** | 发现 **生成器混合** 能自动发现模式，且在真实数据上显著提升生成质量。 |
| **40** | A Systematic Survey on Deep Generative Models for Graph Generation | 综述 **深度生成模型** 在 **图生成** 领域的最新进展，提供 **taxonomy、评估指标、应用**。 | 文献调研 | 为图生成的研究者提供结构化的知识图谱，指出 **未来五大方向**。 |

**共性**：围绕 **生成模型** 的 **采样、融合、训练稳定性** 进行改进，均提供 **理论或实验层面的新视角**。  

**差异**：  
- 2 为 **条件采样** 提供 MCMC 框架；  
- 5、6、15、24 则聚焦 **模型本身的训练目标或结构**（融合、散度桥接、瓶颈、混合）；  
- 40 为 **宏观综述**，帮助社区把握全局。  

---

### 2.3 强化学习与规划  

| 编号 | 题目 | 方法亮点 | 应用场景 | 关键实验/结果 |
|------|------|----------|----------|----------------|
| **4** | Implicit Distributional Reinforcement Learning | **IDAC**：双深度生成网络 (DGNs) 建模 **隐式分布** 的 Critic；**SIA**（半隐式 Actor）混合参数与可重参数化分布。 | 连续动作空间的 **OpenAI Gym** 环境 | 在多数基准上 **超越** 现有最强算法；提供 **Python** 代码。 |
| **25** | A Provably Efficient Sample Collection Strategy for Reinforcement Learning | 将 **探索** 与 **目标采样需求** 解耦：① 目标‑specific 采样预算；② **通用的 Sample‑Collection** 探索策略（基于 **Stochastic Shortest Path**）。 | 任意 **可通信 MDP**（S states, A actions, D diameter） | 在时间复杂度上取得 **\tilde O(B D + D^{3/2} S^2 A)**；可配合多种目标（模型估计、稀疏奖励等）。 |
| **38** | Momentum‑Based Policy Gradient Methods | 两种 **动量‑加速** 的策略梯度：基于 **重要性采样** 的 IS‑MBPG 与 **Hessian‑辅助** 的 HA‑MBPG；均在 **单轨迹** 环境下实现 **O(ε⁻³)** 的最优样本复杂度。 | 四个 **RL** 基准任务 | 在实验中表现出 **更快收敛**，且不需要大批量采样。 |
| **41** | Revisiting Fundamentals of Experience Replay | 系统评估 **Replay Capacity** 与 **Replay Ratio** 对 **Q‑learning** 的影响；发现 **更大容量** 对部分算法显著提升，而 **n‑step returns**（未校正）意外有益。 | 多种 **Deep RL** 算法（DQN、Rainbow 等） | 为 **经验回放** 的设计提供实证指南。 |
| **45** | Simple and Efficient Hard Label Black‑box Adversarial Attacks in Low Query Budget Regimes | 基于 **Bayesian Optimization** 在 **低维子空间** 搜索，对 **硬标签**（仅输出类别）进行攻击；显著降低查询次数。 | MNIST、CIFAR‑10、ImageNet（ℓ∞ 与 ℓ₂ 约束） | 成功率提升 2‑10×，查询数降低 10‑20×。 |

**共性**：聚焦 **样本利用率** 与 **训练效率**（IDAC、Sample‑Collection、动量梯度），并对 **经验回放** 与 **黑盒攻击** 的底层机制进行深入剖析。  

**差异**：  
- 4 引入 **隐式分布** 的 **actor‑critic** 结构，强调 **分布式价值估计**；  
- 25 侧重 **规划层面** 的 **样本采集**（非 RL 算法本身），提供 **通用采样子例程**；  
- 38、41、45 则分别从 **优化算法**、**记忆机制**、**安全攻击** 三个不同视角提升 **RL** 的 **效率或安全**。  

---

### 2.4 图神经网络、关系学习与结构化模型压缩  

| 编号 | 题目 | 主要贡献 | 数据/任务 | 特色 |
|------|------|----------|-----------|------|
| **17** | Distributed Training of Graph Convolutional Networks | **
