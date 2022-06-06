# 2022-06-02 · cs.LG · Part 1/1

> 论文数：57 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑06‑02 cs.LG 研究动态报告  
（共 57 篇论文，约 13 k 字）

> 本报告全部基于论文标题与摘要撰写，未进行任何外部推断。为方便非专业读者，文中对关键概念均作了通俗解释；所有模型、数据集、方法名称保持原英文，未作翻译。  

---

## 1. 隐私保护与安全（Privacy‑aware Learning）

### 1.1 主题概览  

本日的论文在隐私方向形成了三条主线：  
1. **联邦学习（Federated Learning, FL）** 结合差分隐私（Differential Privacy, DP）或新型采样方案，以降低中心化数据泄露的风险。  
2. **离线强化学习（Offline RL）** 在保证策略不泄露训练轨迹的前提下，引入 DP。  
3. **DP 优化的收敛速率**——在纯数学层面提升在隐私预算下的梯度下降效率。  

这些工作共同体现了“**在不牺牲模型性能的前提下，最大化数据安全**”的趋势。

### 1.2 代表性工作  

| 论文 | 核心贡献 | 方法亮点 | 实验/应用场景 |
|------|----------|----------|----------------|
| **[1] Applied Federated Learning** | 在 Meta 规模上验证了 **端侧训练 + 差分隐私** 的生产化架构。 | 通过加密通讯、DP 噪声、以及针对异构设备的系统设计，解决了分布式训练、硬件异构、数据不可见三大难点。 | 大规模实际业务（Meta）中的图像/文本模型，性能下降极小。 |
| **[13] Federated Learning with a Sampling Algorithm under Isoperimetry** | 将 **Langevin 采样** 替代传统的梯度优化，得到 **后验分布采样** 的联邦算法。 | 采用 **Log‑Sobolev 不等式** 进行理论分析，放宽了对目标分布强凸性的要求。 | 对非凸目标的 Bayesian 学习更稳健，通信开销同样受控。 |
| **[34] A Communication‑efficient Algorithm with Linear Convergence for Federated Minimax Learning** | 针对 **GAN** 等 Minimax 任务，提出 **FedGDA‑GT**（基于 Gradient Tracking 的 Federated GDA）。 | 在 **强凸‑强凹** 环境下实现 **线性收敛**，通信次数仅 **O(log 1/ε)**。 | 与 Local SGDA 比，显著提升收敛速度与最终质量。 |
| **[2] Offline Reinforcement Learning with Differential Privacy** | 为离线 RL 设计 **DP‑保证的算法**，并给出 **实例依赖的学习上界**。 | 在 **表格 MDP 与线性 MDP** 上都有理论保证，实验显示在中等规模数据集下 **几乎无效用损失**。 | 金融、医疗等高敏感领域的离线决策。 |
| **[9] Faster Rates of Convergence to Stationary Points in Differentially Private Optimization** | 通过新颖的 **噪声注入机制** 将 **有限样本 DP 优化** 的收敛率从 **O(n⁻¹/2)** 提升至 **O(n⁻²/3)**（有限和随机两种场景）。 | 对 **凸函数** 给出 **样本复杂度下界**，并在 **GLM** 中实现维度无关的改进。 | 适用于需要高精度 DP 梯度的任何机器学习任务。 |
| **[12] Improving the Robustness and Generalization of Deep Neural Network with Confidence Threshold Reduction** | 引入 **Confidence Threshold (CT)** 概念，提出 **CTR**（阈值降低）提升 **鲁棒性 + 泛化**。 | 两套损失：自然训练使用 **Mask‑guided Divergence Loss (MDL)**，对抗训练使用 **STD**（标准差）损失。 | 在 CIFAR‑10/100 等基准上实现 **对抗鲁棒性** 与 **自然精度** 双提升。 |

### 1.3 共同趋势与差异  

- **共同点**：均围绕 **信息不泄露**（DP、采样、加密）展开；在理论层面提供 **隐私预算** 与 **收敛/效用** 的精确界；在系统层面兼顾 **通信效率**。  
- **差异**：  
  - **[1] 与 [13]** 均为 **联邦学习**，但前者偏向 **生产化系统设计**（硬件、软件层面），后者更侧重 **贝叶斯采样**（统计视角）。  
  - **[2]** 与 **[9]** 都是 **DP 优化**，前者聚焦 **强化学习** 场景的策略学习，后者是 **通用的非凸/凸优化** 收敛速率提升。  
  - **[34]** 专注 **Minimax**（GAN）任务的 **通信‑最小化**，而 **[1]、[13]** 关注 **单目标** 联邦学习。  

> **趋势判断**：隐私保护不再是“事后加上噪声”，而是 **从算法、系统到理论全链路设计**，并且已经进入 **大规模产品化** 阶段（Meta 实例）。

---

## 2. 强化学习新进展

### 2.1 主题概览  

强化学习（RL）在本日的稿件中呈现出 **离线学习、非马尔科夫、图结构、以及对抗/安全** 四大方向：

1. **离线 RL**（[2]、[27]、[29]）——侧重 **数据驱动的安全策略** 与 **不确定性评估**。  
2. **非马尔科夫/决策过程的改进**（[23]、[26]、[39]、[40]、[41]）——使用 **MCTS、Transformer、图关系、等变性** 等新架构提升部分可观测环境的表现。  
3. **对抗/鲁棒**（[12]、[55]）——在 **对抗训练** 与 **模型‑基准控制** 中探索鲁棒性。  
4. **理论分析**（[6]、[35]、[38]、[56]）——对 **actor‑critic、模型‑基准 RL、逆向 MDP、对比学习的非线性** 进行收敛与复杂度分析。  

### 2.2 代表性工作  

| 论文 | 核心贡献 | 方法亮点 | 实验/任务 |
|------|----------|----------|----------|
| **[6] Finite‑Time Analysis of Entropy‑Regularized Neural Natural Actor‑Critic** | 给出 **自然 actor‑critic (NAC)** 在 **神经网络近似** 下的 **有限时间样本复杂度** 与 **网络宽度上界**。 | 证明 **熵正则化** 与 **均值/梯度裁剪** 能提供 **充分探索** 与 **偏差‑方差折中**。 | 通过 Atari、MuJoCo 实验验证理论收敛。 |
| **[23] Policy Gradient Algorithms with Monte Carlo Tree Learning for Non‑Markov Decision Processes** | 将 **MCTS** 改写为 **Monte Carlo Tree Learning (MCTL)**，并与 **Policy Gradient** 结合，形成 **在线 RL** 框架。 | 提出 **两时尺度随机逼近** 条件，确保 **渐进收敛**；提出专用 **PG‑MCTL** 算法。 | 在非马尔可夫的游戏环境中取得显著提升。 |
| **[26] Deep Transformer Q‑Networks for Partially Observable Reinforcement Learning** | 用 **Transformer + Self‑Attention** 替代 **RNN**，实现历史信息的高效编码。 | 结构模块化、对比 **多种改进**（如位置编码、层归一化），显著提升 **样本效率** 与 **训练稳定性**。 | 在 **Mini‑Grid**、**Atari** 部分可观测任务上跑出 SOTA。 |
| **[27] When does return‑conditioned supervised learning work for offline RL?** | 对 **RCSL**（Return‑conditioned Supervised Learning）进行 **严谨的可行性分析**，指出其 **假设比 DP‑RL 更强**。 | 给出 **负实例**（MDP、数据集）证明 **RCSL** 失效的情况；提供实验对比 D4RL 基准。 | 结论对离线 RL 方法选型有指导意义。 |
| **[29] Incorporating Explicit Uncertainty Estimates into Deep Offline Reinforcement Learning** | 将 **深度 SPIBB**（基于 **不确定性估计**）扩展至 **大规模状态‑动作空间**。 | 采用最新的 **深度不确定性估计**（如 MC‑Dropout、Ensemble），并通过 **贝叶斯核心集** 压缩。 | 在 **Continual‑Control** 与 **Mujoco** 环境中超越传统 **pessimism** 方法。 |
| **[31] Robustness to Label Noise Depends on the Shape of the Noise Distribution in Feature Space** | 从 **特征空间** 视角建立 **标签噪声鲁棒性理论**，指出 **噪声分布形状** 对分类器影响远大于噪声比例。 | 给出 **“tipping point”** 解析式，区分 **均匀噪声**、**类别依赖噪声** 与 **特征依赖噪声**。 | 在 CIFAR、SVHN 上实验验证理论。 |
| **[40] RACA: Relation‑Aware Credit Assignment for Ad‑Hoc Cooperation in Multi‑Agent Deep RL** | 解决 **CTDE** 框架下 **零样本**（ad‑hoc）合作的 **信用分配** 问题。 | 用 **图‑关系编码器** 与 **注意力抽象** 实现 **可变团队规模** 的零样本泛化。 | 在 **StarCraftII** 微管理任务与自定义 ad‑hoc 场景中显著领先。 |
| **[41] Equivariant Reinforcement Learning for Quadrotor UAV** | 通过 **等变（Equivariance）** 性质把四旋翼动力学的维度降低 1，提升 **采样效率**。 | 与 **TD3**、**SAC** 兼容，验证了 **训练速度** 与 **最终性能** 的双赢。 | 在仿真与真实四旋翼实验中展示。 |
| **[44] Entangled Residual Mappings** | 将残差网络的 **恒等映射** 替换为 **“纠缠”**（稀疏、正交、结构化）矩阵，探究其对 **特征迭代学习** 的影响。 | 系统比较 **CNN**、**Vision Transformer** 与 **RNN** 中不同纠缠映射的表现。 | 实验显示 **稀疏映射** 在视觉任务提升泛化，**正交映射** 在循环网络中提供时序归纳偏置。 |
| **[56] Understanding the Role of Nonlinearity in Training Dynamics of Contrastive Learning** | 理论揭示 **非线性激活** 在 **对比学习** 中导致 **多局部最优**，并解释 **全局调制** 现象。 | 在 **1‑层** 与 **2‑层** 网络中分别给出 **局部模式** 与 **全局模式** 学习规律。 | 与 SimCLR、MoCo 等基准对比验证。 |

### 2.3 共同趋势与差异  

- **趋势**：  
  - **从“最优控制”转向“可解释/安全控制”**：如 **[55]** 将 **模型‑基准建议** 与 **黑盒策略** 结合，保证 **非线性系统的稳定性**。  
  - **利用结构信息**（图、等变、关系编码）来突破 **信息瓶颈**（[21]、[40]、[41]）。  
  - **理论深化**：对 **actor‑critic**、**MCTS**、**DP‑RL** 的收敛性、样本复杂度进入 **精细化** 阶段（[6]、[9]、[56]）。  

- **差异**：  
  - **方法层级**：**[23]、[26]** 属于 **算法层面**（新型网络结构／搜索），**[6]、[9]** 侧重 **理论收敛**，而 **[29]、[55]** 注重 **不确定性/安全性** 的系统实现。  
  - **任务场景**：**[40]、[41]** 针对 **多智能体/航空**；**[23]** 处理 **非马尔科夫**；**[2]、[27]** 关注 **离线/批量** 场景。  

> **趋势判断**：强化学习正从 **单一的最大化回报** 向 **安全、可解释、结构感知** 多维度演进，且伴随 **严格的理论框架**。

---

## 3. 高效模型与压缩（Efficient & Compressed Networks）

### 3.1 主题概览  

本日的压缩相关论文围绕 **量化、硬件友好、激活压缩、梯度压缩** 四个维度展开：

| 方向 | 关键论文 |
|------|-----------|
| **量化感知训练（Quantization‑aware Training, QAT）** | **[3] NIPQ** |
| **新型硬件友好压缩范式** | **[7] DepthShrinker** |
| **激活/梯度压缩（通信压缩）** | **[5] Cyclic Learning Rates for Trade‑off Benchmark**, **[50] AC‑SGD** |
| **网络裁剪/稀疏初始化** | **[46] Lottery Tickets on a Data Diet**, **[44] Entangled Residual Mappings** |
| **离散不变网络（DI‑Nets）** | **[37] Discretization Invariant Networks** |
| **神经 ODE 记忆效率** | **[49] PNODE** |

### 3.2 代表性工作  

| 论文 | 核心贡献 | 方法亮点 | 实验/结果 |
|------|----------|----------|-----------|
| **[3] NIPQ: Noise proxy‑based Integrated Pseudo‑Quantization** | 提出 **NIPQ**，用 **噪声代理** 替代 **Straight‑Through Est
