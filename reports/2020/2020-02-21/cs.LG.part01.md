# 2020-02-21 · cs.LG · Part 1/1

> 论文数：47 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑02‑21  cs.LG  当日研究动态报告**  
（共 47 篇论文，按主题聚类并给出每篇核心贡献、方法要点、实验/应用场景以及值得关注的趋势）

---

## Ⅰ. 采样、生成与对抗学习的理论突破  

### 1. 采样技术与无替代抽样  
| 编号 | 核心贡献 | 方法亮点 | 适用任务 |
|------|----------|----------|----------|
| **[1] Incremental Sampling Without Replacement for Sequence Models** | 提出一种 **增量式**（incremental）无替代抽样算法，能够在**指数级输出空间**中高效抽取多样样本；并给出 **无替代抽样的期望估计器**。 | - 适用于“逐步构造”式生成模型（如自回归语言模型、程序合成）<br>- 采样过程可一次抽取一条样本，兼具灵活性与低延迟 | 程序合成、组合优化、任何需要多样化生成的序列模型 |
| **[2] Stein Self‑Repulsive Dynamics** | 将 **Stein 变分梯度** 作为排斥力加入 **Langevin 动力学**，显著降低样本自相关，提高有效样本量。 | - 保证在加入排斥力后仍保持正确的平稳分布（理论证明）<br>- 实验表明在不归一化目标分布上采样效率提升 | 贝叶斯后验采样、无归一化模型（能量模型）等高维概率推断 |

### 2. 生成对抗网络的博弈论视角  
| 编号 | 核心贡献 | 方法亮点 | 适用任务 |
|------|----------|----------|----------|
| **[6] GANs May Have No Nash Equilibria** | 通过理论与数值实验表明 **GAN 零和博弈** 可能根本不存在 **局部 Nash 均衡**；提出 **proximal equilibrium**（在原目标上施加 **proximal operator**），并给出 **proximal training** 作为新的求解框架。 | - 证明 Wasserstein GAN 的最优生成器满足 proximal equilibrium<br>- 与传统 GAN 训练相比，可在数值实验中更易收敛 | 所有 GAN 训练场景，尤其对收敛性有严格要求的任务 |
| **[12] Bidirectional Generative Modeling Using Adversarial Gradient Estimation** | 统一 **f‑divergence** 视角下的 **双向生成模型**（兼容 VAE、BiGAN），提出 **Adversarial Gradient Estimation**：使用判别器直接估计梯度。 | - 不同 f‑divergence 只在梯度尺度上差异，提供通用实现指南<br>- 兼顾生成与编码两端的学习 | 需要同时学习 **Encoder‑Decoder** 的任务，如隐变量推断、半监督学习 |

### 3. 生成模型的鲁棒性探讨  
| 编号 | 核心贡献 | 方法亮点 | 适用任务 |
|------|----------|----------|----------|
| **[14] Black‑Box Certification with Randomized Smoothing** | 将 **随机平滑** 从仅 **Gaussian‑ℓ2** 扩展至 **非高斯** 及 **ℓ1、ℓ∞** 等多种攻击模型；给出 **函数优化** 框架解释平滑分布的 **准确‑鲁棒权衡**。 | - 通过设计新平滑分布实现更紧的认证半径<br>- 在多个基准上取得比已有方法更好的 **certified robustness** | 对抗安全模型、自动驾驶、隐私保护等对 **鲁棒性证书** 有需求的场景 |
| **[27] Robustness from Simple Classifiers** | 发现 **降低输出类别数**（二分类子模型）可显著提升对抗鲁棒性；提出将 **复杂多分类模型** 拆解为 **二元模型聚合** 的策略，与对抗训练等方法兼容。 | - 系统实验验证 **复杂度‑鲁棒性** 逆相关关系<br>- 为 **模型蒸馏/拆分** 提供新思路 | 多类别分类任务的对抗防御、模型压缩 |

---

## Ⅱ. 强化学习与演化策略的新范式  

| 编号 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|----------|
| **[4] Accelerating Reinforcement Learning with a Directional‑Gaussian‑Smoothing Evolution Strategy** | 在 ES 中引入 **Directional Gaussian Smoothing (DGS‑ES)**，实现 **高精度梯度估计** 与 **非局部搜索方向**，显著提升收敛速度与并行效率。 | - 与 Monte‑Carlo 估计相比，梯度误差更小<br>- 通过大尺度奖励变化捕获远离局部极值的搜索 | 多种 RL 基准（MuJoCo、 Atari）中达到与 **PPO、SAC** 相当的奖励 |
| **[5] Safe Imitation Learning via Fast Bayesian Reward Inference from Preferences** | 提出 **Bayesian REX**：先自监督 pre‑train 低维特征，再用 **偏好（preferences）** 进行 **快速贝叶斯奖励推断**，在 **Atari** 上 10 万后验样本仅需 5 分钟。 | - 能在 **无游戏分数** 的情况下学习奖励<br>- 生成 **高置信度策略评估**，用于检测 **reward hacking** | 示范在 Atari 中的模仿学习、风险评估 |
| **[33] Estimating Q(s,s′) with Deep Deterministic Dynamics Gradients** | 引入 **Q(s,s′)** 值函数，直接评估从状态 **s** 迁移到邻近状态 **s′** 的价值；配合 **前向动力学模型** 学习 **最大化 Q(s,s′)** 的转移。 | - 将 **动作** 与 **价值** 解耦，利于 **价值转移** 与 **冗余动作空间** 的学习<br>- 支持 **离线**（off‑policy）从随机轨迹学习 | 在离线 RL、随机策略数据上表现优于传统 Q‑learning |
| **[32] On the Search for Feedback in Reinforcement Learning** | 将 **全局非线性反馈** 的搜索换成 **局部开放回路 + 线性闭环反馈**，即先搜索 **open‑loop 序列** 再由该序列决定 **optimal linear feedback**。 | - 训练更快、收敛更稳<br>- 通过 **局部重新规划** 恢复全局最优性 | 与主流深度 RL（DDPG、SAC）对比，在多个连续控制任务上更快收敛 |

> **趋势**：从 **全局随机搜索** 向 **利用局部结构信息**（如 DGS‑ES、局部反馈、Q(s,s′)）倾斜；贝叶斯奖励推断与偏好学习结合，推动 **安全模仿学习**。

---

## Ⅲ. 自动机器学习（AutoML）与模型压缩  

| 编号 | 核心贡献 | 方法亮点 | 实验结果 |
|------|----------|----------|----------|
| **[7] DSNAS: Direct Neural Architecture Search without Parameter Retraining** | 定义 **端到端 NAS**：一次优化 **架构+参数**，并使用 **低偏 Monte‑Carlo 估计**；搜索得到的子网络 **无需重新训练** 直接部署。 | - 训练 **ImageNet** 只用 **420 GPU‑h**，比传统两阶段方法快 **>34%**<br>- 达到 **74.4%** top‑1 准确率 | 与 DARTS、ENAS 对比，效率显著提升 |
| **[13] Residual Knowledge Distillation** | 在 **KD** 框架中加入 **assistant (A)** 作为 **残差学习器**，帮助 **student (S)** 学习 **T‑A** 之间的残差特征。 | - 在 **CIFAR‑100、ImageNet** 上超越所有已知 KD 方法<br>- 通过 **特征映射层** 计算残差，保持总计算成本不增 | 提升 **3‑4%** top‑1 精度 |
| **[35] Memory‑Based Graph Networks** | 为 GNN 添加 **Memory Layer**，实现 **节点表示学习 + 图粗化**；提出 **MemGNN** 与 **GMN** 两种层次结构。 | - 在 **8/9** 图分类基准上刷新 **SOTA**<br>- 可解释的记忆单元对应化学特征 | 化学分子属性预测表现突出 |
| **[36] Struct‑MMSB** | 将 **HL‑MRF** 结构先验引入 **混合成员随机块模型 (MMSB)**，使用 **加权一阶逻辑规则** 描述 **属性、关系** 之间的依赖。 | - 在 **6** 数据集上 **log‑likelihood 提升 15%**，收敛更快<br>- 可解释的结构先验 | 社交网络、文献引用等多关系网络建模 |
| **[26] Learning to Simulate Complex Physics with Graph Networks** | 提出 **Graph Network‑based Simulators (GNS)**，用 **消息传递** 学习流体、刚体、可变形体的动力学；通过 **噪声扰动** 缓解误差累积。 | - 单步训练千粒子，测试时可推广到 **10×** 粒子数、数千时间步<br>- 对 **消息传递次数** 敏感 | 物理引擎、机器人仿真 |

> **趋势**：**一次性端到端学习**（DSNAS）与 **结构化先验**（Struct‑MMSB）正逐步替代传统两阶段或纯数据驱动的方式；在 **图/物理模拟** 场景中，**记忆层** 与 **Message‑Passing** 成为提升表达力的关键。

---

## Ⅳ. 大规模低秩近似、分布式学习与通信优化  

| 编号 | 核心贡献 | 方法亮点 | 关键实验 |
|------|----------|----------|----------|
| **[3] Improved guarantees and a multiple‑descent curve for Column Subset Selection and the Nyström method** | 利用 **奇异值衰减谱特性** 给出比最坏情况更紧的 **近似误差界**；发现 **multiple‑descent** 曲线（误差随 k 先降后升再降），并通过 RBF‑kernel 实验证明其真实存在。 | - 对 **多项式/指数衰减** 数据提供显著更好的上界<br>- 解释 **Nyström** 在实际核矩阵中的行为 | RBF 参数实验展示曲线形状 |
| **[19] New Bounds For Distributed Mean Estimation and Variance Reduction** | 通过 **格点 (lattice) 量化** 实现 **分布式均值估计**，误差仅依赖 **输入间距** 而非 **向量范数**；给出 **最优通信‑误差下界**。 | - 可选 **立方格** 仅损失 **log d** 因子，实际实现简单<br>- 实验在 **分布式 SGD** 中显著降低通信量 | 与传统 **Quantized SGD** 对比，误差相同却通信更少 |
| **[38] Overlap Local‑SGD** | 在 **Local‑SGD** 中加入 **anchor model**，本地更新后与 **anchor** 对齐而非全局同步，完成 **通信‑计算重叠**。 | - 有效缓解 **straggler** 与 **高延迟**，收敛速度提升<br>- 提供 **非凸** 情形下的收敛证明 | CIFAR‑10 上训练 ResNet‑18，收敛时间缩短约 **30%** |
| **[44] Coded Federated Learning** | 使用 **编码（Parity）数据** 让服务器预先执行 **冗余梯度**，抵消 **边缘设备的拖延或失效**。 | - 收敛速度约 **4×** 提升相较于未编码方案<br>- 客户端仅一次上传 Parity 数据，后续无额外通信 | 联邦学习实验（EMNIST）验证加速效果 |
| **[15] Double Explore‑then‑Commit (DETC)** | 在 **多臂赌博** 中提出 **双阶段探索‑利用** 结构，实现 **非全序列**（批次）算法的 **渐近最优 regret** 与 **常数轮数**。 | - 首个 **batch‑bandit** 同时满足 **regret 最优** 与 **轮次最优** | 与 UCB、传统 ETC 对比，在 10‑1000 轮批次下保持最优 |

> **趋势**：在 **大规模分布式** 场景，**通信效率** 与 **误差独立于范数** 的新量化技术正成为热点；同时 **理论上** 证明 **批次/增量** 方法也能达到 **渐近最优**，为实际系统（如联邦学习）提供可行路径。

---

## Ⅵ. 序列、时序与事件建模的进展  

### 1. 长程依赖与自注意力  
| 编号 | 核心贡献 | 方法亮点 |
|------|----------|----------|
| **[20] Transformer Hawkes Process (THP)** | 将 **Transformer** 的自注意力嵌入 **Hawkes 过程**，捕获短期与长期事件依赖；可加入 **结构化关系**（如多点过程的相互影响）。 |
| **[25] Addressing Some Limitations of Transformers with Feedback Memory** | 引入 **Feedback Transformer**：每一层的 **当前表示** 能访问 **过去层的最高层抽象**，实现“**全局反馈**”。在语言、机器翻译、RL 中证明 **更小、更浅** 的模型即可超越标准 Transformer。 |
| **[24] It's Not What Machines Can Learn, It's
