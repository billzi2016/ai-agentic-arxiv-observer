# 2022-01-31 · cs.LG · Part 1/1

> 论文数：68 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑01‑31  cs.LG 当日研究动态报告**  
（共 68 篇论文，按研究主题归类并逐篇概括核心贡献、方法特征、实验任务与应用方向）

---

## Ⅰ. 当日热点研究方向概览

| 方向 | 涉及篇数 | 关键关键词 |
|------|----------|------------|
| **对抗鲁棒性 & 攻击防御** | 4 | Fragile/Robust Neurons、Fast Gradient Sign Method、Stability Attack、Sparse Decision‑Based Black‑Box Attack |
| **Bandit 与强化学习（RL）理论** | 7 | Enhanced Bayesian UCB、Rotting Infinitely‑Many‑Armed Bandits、Cooperative Online Learning in MDP、Delayed Bandit Feedback、Meta‑Bandits、Block‑MDP、约束平均奖励 MDP |
| **联邦学习 / 分布式训练** | 5 | FedGSP（Grouped Sequential‑to‑Parallel）、错误通信链路、压缩异步梯度编码、SPDY（速度约束剪枝）、异构联邦学习、通信压缩的去中心化非凸优化 |
| **图神经网络 & 可解释/鲁棒图学习** | 6 | Graph Stochastic Attention (GSAT)、GraphACL、MetricGNN (MGNN)、Equivariant Hadamard Recovery、Weisfeiler‑Leman 无限预着色、Subgraph‑level 资源感知训练 (SUGAR) |
| **模型校准 & 不确定性评估** | 2 | Simple Calibration via Geodesic Kernels、GAN 质量度量的鲁棒化（FID/IS） |
| **理论分析：Hessian、散度、可辨识性、学习理论** | 5 | Power‑Law Hessian Spectrum、Maximum‑Likelihood DRE 统一视角、排名模型可辨识性、Half‑space Logistic 学习、WL‑Test 预着色提升表达力 |
| **高效/轻量化训练技术** | 6 | 项目导向导数编码 (Projective Derivative Codes)、Memory‑Efficient Linear Layer、Supermask 练模型、AdamW 近端解释、LinSyn 线性界合成、异步随机哈密顿下降 (Analog Cross‑point) |
| **数据/隐私/公平/公平性** | 7 | 隐私保留广告机器学习挑战、DP Top‑k 选择、Fairness‑aware Rate Maximization (FaRM)、Equitable Training 数据采样、离线 RL 探索数据 (ExORL)、医疗 RL 异质性 (K‑Hetero MDP) 、Dementia 子类型识别 |
| **自动机器学习 / NAS / 结构搜索** | 2 | NAS‑Bench‑Suite、NAS‑Bench‑101/201 之外的评估 |
| **跨学科/应用** | 5 | 管道泄漏声学检测、风机齿轮振动诊断、极端降水预测、太阳能光伏布局 AI 数据集、物理信息网络 (PINNs) 在橡胶压延中的应用 |

> **趋势要点**  
> 1. **对抗鲁棒性** 进入细粒度分析阶段（从整体网络到单个“脆弱神经元”），并出现“稳定性攻击”这一新威胁模型。  
> 2. **Bandit 与 RL** 研究普遍关注 **近最优 regret** 与 **延迟/非同质信息** 的理论下界与上界，从单臂到无限臂、从马尔可夫决策到合作多智能体均有突破。  
> 3. **联邦学习** 正在从**数据异构**转向 **通信可靠性** 与 **并行度提升**（FedGSP、错误链路模型、压缩异步梯度），并出现 **速度约束剪枝**（SPDY）等硬件感知优化。  
> 4. **图学习** 趋向 **内在可解释性**（GSAT、GraphACL）和 **几何/代数结构**（MetricGNN、Equivariant Hadamard、WL‑预着色），显示对 **图结构本身的数学刻画** 越来越重视。  
> 5. **模型校准** 与 **生成模型评估** 发现 **传统指标易受对抗扰动**，提出基于 **几何核** 与 **鲁棒 Inception** 的新校准/评估方案。  
> 6. **轻量化/资源受限训练** 通过 **编码导数、稀疏超掩码、异步哈密顿降** 等手段，将 **噪声容忍** 与 **硬件友好** 融合，标志着“噪声即特征”理念的成熟。  
> 7. **数据中心主义** 越来越受到关注：从 **隐私‑差分** 到 **公平‑公平性**、从 **离线 RL 探索数据** 到 **公平抽样**，强调 **数据本身的质量与结构** 对模型表现的根本作用。

---

## Ⅱ. 代表性工作与细分热点

### 1. 对抗鲁棒性与攻击防御
| 论文 | 核心贡献 | 方法亮点 | 实验/任务 |
|------|----------|----------|-----------|
| **Adversarial Robustness in Deep Learning: Attacks on Fragile Neurons** | 首次利用**第一卷积层的节点 dropout**识别**脆弱/稳健神经元**，并用**对抗目标算法**关联这些神经元与 FGSM 攻击分布。提出通过**压缩稳健神经元特征、放大脆弱神经元**来提升鲁棒性。 | 通过 **nodal dropout + adversarial targeting** 定量关联神经元与攻击效果。 | 在 **MNIST、CIFAR‑10** 上对 **Fast Gradient Sign Method（FGSM）** 进行评估。 |
| **Can Adversarial Training Be Manipulated By Non‑Robust Features?** | 引入 **stability attack**：攻击者对训练数据施加微小扰动，以强化 **非鲁棒特征**，导致常规 **ε‑budget 对抗训练** 在测试时失效。 | 通过 **统计模型** 证明需 **放大防御预算** 才能抵御此类攻击；提供 **适配性防御** 实验。 | 在多个基准数据集（未指明）验证攻击与防御效果。 |
| **Query Efficient Decision Based Sparse Attacks Against Black‑Box Deep Learning Models** | 提出 **SparseEvo**——基于进化策略的 **ℓ₀‑稀疏决策攻击**，显著降低查询次数。首次对 **Vision Transformers** 进行稀疏决策攻击。 | 演化搜索取代梯度估计，兼顾 **目标/非目标** 两类攻击；与 **Pointwise** 稀疏攻击对比。 | 在 **ImageNet** 及多种 CNN、ViT 上实验，展示查询效率与成功率。 |
| **On the Robustness of Quality Measures for GANs** | 揭示 **IS / FID** 可被 **像素级对抗扰动** 人为操纵，甚至在 **潜在空间** 中攻击生成模型本身。提出使用 **鲁棒 Inception** 替代标准 Inception，以提升 **FID** 的鲁棒性。 | 对 **StyleGANv2** 进行实验，展示度量与模型双向脆弱性。 | 大规模实验验证 **Robust FID** 的有效性。 |

> **趋势**：从宏观网络鲁棒性转向 **神经元粒度** 与 **评价指标本身的稳健性**，并出现 **针对训练数据的攻击**（stability attack）以及 **稀疏决策攻击**，表明对抗防御研究进入 **细粒度、双向（模型 ↔ 指标）** 时代。

### 2. Bandit 与强化学习理论
| 论文 | 主旨 | 主要技术 |
|------|------|----------|
| **Optimal Regret Is Achievable with Bounded Approximate Inference Error** | 在 **贝叶斯上置信界（EBUCB）** 框架下，证明 **Bernoulli 多臂带近似推断** 时，只要 **两种 α‑散度误差** 有常数上界即可获得 **O(log T)** 最优 regret。 | 通过 **α‑散度** 误差界定，首次在 **常数近似误差** 条件下超越 **Ω(T)** 的负面结果。 |
| **Rotting Infinitely Many‑armed Bandits** | 处理 **无限臂且每次拉取会衰减（rotting）** 的情形，给出 **Ω(max{ρ^{1/3}T, √T})** 下界并构造匹配的 **UCB + 阈值** 上界（已知/未知 ρ）。 | 采用 **自适应 UCB** 与 **阈值策略** 解决 **衰减速率未知** 的情形。 |
| **Cooperative Online Learning in Stochastic and Adversarial MDPs** | 引入 **m‑agent 协作在线学习**，区分 **fresh** 与 **non‑fresh** 随机性（后者所有代理共享同一本轮的转移/成本），给出 **几乎匹配的 regret 下界/上界**。 | 首次在 **协作 RL** 中考虑 **非新鲜噪声** 与 **对抗性 MDP**。 |
| **Near‑Optimal Regret for Adversarial MDP with Delayed Bandit Feedback** | 在 **对抗 MDP** 中加入 **任意可变延迟**（带宽延迟），提出首个实现 **O(√{K + D})** regret 的算法（K 为回合数，D 为累计延迟），明显优于之前的 **(K + D)^{2/3}**。 | 采用 **延迟带宽 Bandit** 技术，保持 **无模型** 假设。 |
| **Neural Collaborative Filtering Bandits via Meta Learning** | 将 **协同过滤** 与 **上下文多臂 Bandit** 结合，提出 **Meta‑Ban**：元学习器快速适应不同用户/内容子群，基于 **UCB** 的探索策略。 | 给出 **O(√{T log T})** regret，提升 **√{log T}** 因子。 |
| **BEAR: Fast O(1/T) Rate for Decentralized Nonconvex Optimization with Communication Compression** | 在去中心化非凸优化中加入 **梯度追踪 + 压缩**，实现 **O(1/T)** 收敛率，匹配无压缩基准。 | 通过 **communication‑compressed gradient tracking** 克服 **G/T^{2/3}** 的瓶颈。 |
| **Learning Infinite‑Horizon Average‑Reward MDPs with Constraints** | 设计 **约束平均奖励 MDP** 的 **策略优化 + 奖励 bonus**，对 **可遍历** MDP 达到 **~O(√T)** regret 与 常数约束违背；对 **弱沟通** MDP 通过 **有限视角近似** 亦得到 **~O(√T)**（虽计算成本高）。 | 首次给出 **约束下的平均奖励 MDP** 最优上界。 |

> **总体趋势**：理论层面正在 **统一 bandit 与 RL**（如对抗、延迟、协作、约束），并强调 **近最优 regret** 在 **近似推断、衰减奖励、非新鲜随机性** 等更真实的设定下仍可保持。

### 3. 联邦学习、分布式计算与模型压缩
| 论文 | 关键问题 | 创新点 |
|------|----------|--------|
| **Heterogeneous Federated Learning via Grouped Sequential‑to‑Parallel Training (FedGSP)** | 解决 **数据分布异质** 导致的性能下降。 | 动态 **Sequential‑to‑Parallel (STP)** 训练；**Inter‑Cluster Grouping (ICG)** 将 NP‑hard 分组转化为利用 **centroid 等价定理** 的可求解问题；在 **FEMNIST** 上提升 **3.7%** 准确率并 **90%** 以上压缩通信。 |
| **Federated Learning with Erroneous Communication Links** | 考虑 **分组 Erasure Channel**（每个本地更新以概率 ε 丢失）。 | 证明 **使用历史更新** 的 FL 收敛到同一全局参数；在 **均匀数据分配** 情形下，仅使用 **最新更新** 可能更快收敛。 |
| **Lightweight Projective Derivative Codes for Compressed Asynchronous Gradient Descent** | 对 **梯度编码** 进行 **压缩 + 低权重** 设计，使得 **异步解码** 成为可能。 | 采用 **信息最大化‑最小化互信息** 的编码原则，兼容 **深度网络** 的线性梯度。 |
| **SPDY: Accurate Pruning with Speedup Guarantees** | 传统剪枝只优化 **权重数量**，忽视 **实际推理时间**。 | 两步：① **动态规划** 求解满足给定 **层级速度约束** 的稀疏度；② **局部搜索** 估算 **层敏感度**。实验显示在 **视觉/语言模型** 上实现 **速度保证** 并恢复更高精度。 |
| **Memory‑Efficient Backpropagation through Large Linear Layers** | 大型 **线性层**（如 Transformer）占用大量显存。 | 使用 **随机矩阵乘法** 近似梯度，分析 **方差** 与 **批量噪声** 的关系；在 **RoBERTa** fine‑tune 上验证轻微精度下降换取显存节省。 |
| **Signing the Supermask: Keep, Hide, Invert** | 通过 **Supermask**（保留/删除权重）与 **符号翻转** 实现极致剪枝。 | 在 **Lottery Ticket** 思想下，保持 **权值绝对值不变**、仅改变 **符号或屏蔽**，可实现 **99%** 剪枝率且不降性能。 |
| **AdamW 通过近端方法与 Scale‑Freeness 的解释** | 深入解释 **AdamW** 优于 **Adam‑ℓ2** 的原因。 | 将 AdamW 视作 **近端梯度法** 的近似；证明其 **scale‑free**（对分量尺度不变）属性在多尺度梯度场景下提升性能。 |
| **Differentially Private Top‑k Selection via Canonical Lipschitz Mechanism** | DP **top‑k** 选择的效率与效用提升。 | 把 **指数机制、permute‑and‑flip、report‑noisy‑max** 统一为 **Lipschitz 机制**，配合 **canonical loss** 实现 **O(dk+d log d)** 复杂度，并提升 **Ω(log k)** 效用。 |
| **SnAKe: Bayesian Optimization with Pathwise Exploration** | 在 **输入变化成本** 随批量大小显著上升的场景（微流控化学实验）下进行 **异步 BO**。 | 提出 **Sequential BO via Adaptive Connecting Samples**（SnAKe），通过 **批量预路径** 降低输入成本，保持经典 **regret** 性能且单参数几乎免调。 |

> **总体趋势**：**系统级** 考量从 **
