# 2020-10-07 · cs.LG · Part 1/1

> 论文数：53 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑10‑07 cs.LG 研究动态报告**  
（共 53 篇论文）  

---

## Ⅰ. 今日热点方向概览  

| 方向 | 涉及篇数 | 关键技术/关键词 | 研究动机（简要） |
|------|----------|----------------|-------------------|
| **隐私与数据相关性** | 1 | Correlated Differential Privacy、特征选择 | 传统差分隐私忽视数据之间的时间/用户关联，导致泄露风险。 |
| **因果结构学习与因果表示** | 3 | DAG‑NF、Jacobian‑based因果、Causal Curiosity、Physical‑system Jacobian、Causal Curiosity | 通过梯度/Jacobian 把网络的输入‑输出关系映射为因果图，或让 RL 通过“实验”主动发现因果因素。 |
| **Bandit 与强化学习（RL）理论及算法** | 5 | Contextual Bandits、Instance‑dependent regret、非平稳RL、PC‑PO、PPO‑RPE、Safety‑Assurance、POMDP‑PA‑POMCPOW | 关注实例依赖的 regret、约束安全、非平稳环境以及自适应探索策略。 |
| **生成模型、流模型与自监督表征** | 5 | Normalizing Flow、Conditional Generation、Autoregressive Flow、Scalable Normalizing Flows、Differentiable Meta Graph Search | 通过 Normalizing Flow、latent‑space 优化提升多模态生成、异构图的自动结构搜索。 |
| **层次/模块化学习（模仿、选项、层次结构）** | 2 | Hierarchical Imitation Learning、Options‑type EM、Hierarchical Relational Inference | 通过 EM 解析层次选项的参数，或在视觉序列中学习对象‑部件层级。 |
| **序列与时间序列表征** | 4 | DAPC、Autoregressive Flow for sequences、Multivariate Temporal Autoencoder、Temporal Message Passing (TeMP) | 用自监督互信息、流模型或图消息传递捕捉长程依赖。 |
| **对抗鲁棒性与异常检测** | 3 | 异构数据对抗、BatchNorm 对鲁棒性、双目标通用对抗扰动 | 探索在表结构、BN 影响下的对抗样本生成与防御。 |
| **工业/医疗应用** | 4 | 预测性维护综述、心电图ARR检测、医学对抗攻击、智能健康活动识别 | 关注深度模型在真实设备、图像、传感器数据中的部署安全。 |
| **理论与工具** | 6 | Tensor Calculus、Low‑Rank Robust Online DML、Invertible Manifold Learning、NTK Overlap for Forgetting、Optimal Gradient Compression、Optimal ReLU‑Network Optimization | 从高效张量求导、低秩度量学习、可逆流、神经核相似度到通信压缩的极限理论。 |
| **综述与元学习** | 2 | Deep Meta‑Learning Survey、Domain Adaptation Review、Predictive Maintenance Survey | 对当前研究趋势进行系统梳理，指出挑战与未来方向。 |

> **总体趋势**：  
> 1. **因果学习** 正在从“被动观察”转向 **主动实验**（Causal Curiosity）与 **梯度/雅可比映射**（DAG‑NF、Physical‑System Jacobian）。  
> 2. **实例依赖的 regret/样本复杂度** 理论得到统一度量（第 3 篇），并被用于 **非平稳 RL** 与 **多智能体** 场景。  
> 3. **隐私保护** 进入 **关联数据** 场景（第 1 篇），体现工业数据安全的实际需求。  
> 4. **通信压缩** 与 **分布式学习** 的底层信息论界限（第 18 篇）为大规模联邦学习奠基。  
> 5. **可解释与安全** 仍是跨模态、对抗、BN 等多方向的核心关注点。

---

## Ⅱ. 代表性工作深度拆解  

### 1. 隐私 / 数据相关性  
**Correlated Differential Privacy: Feature Selection in Machine Learning**  
- **核心贡献**：提出 **Correlation‑Reduction‑Scheme**，先量化训练数据的时序或用户关联，再通过 **差分隐私特征选择** 只保留降低整体相关性的特征。  
- **方法亮点**：五步流程（描述相关性 → 选择低相关特征 → 加噪 → 训练 → 评估），兼顾 **隐私预算** 与 **预测精度**。实验表明在工业业务场景下 **均方误差** 更低、预测更稳。  

### 2. 因果结构学习  
| 论文 | 关键技术 | 主要贡献 |
|------|----------|----------|
| **Gradient‑based Causal Structure Learning with Normalizing Flow** | DAG‑NF（Score‑based Normalizing Flow） | 将 **Jacobian** 视为因果边权，适配任意流模型（MAF、CNF），在 **NOTEARS** 基础上显著压缩搜索空间。 |
| **Physical System for Non Time Sequence Data** | Neural ODE + Jacobian | 用 **Neural ODE** 拟合连续动力系统，再从 **Jacobian** 中读取因果结构，并保持 **acyclicity**。 |
| **Causal Curiosity: RL Agents Discovering Self‑supervised Experiments for Causal Representation Learning** | “causal curiosity” intrinsic reward | RL 代理主动进行 **实验动作**（如提起方块）以产生可区分的轨迹，学习 **二值化因果因子** 表示；相比监督规划节省约 **2.5×** 数据。 |
| **Causal Curiosity**（续） | 通过层次因果探索 → 零样本迁移 | 实验行为可迁移（lift→push），因果表示提升后续任务的 **zero‑shot** 能力。 |

> **非专业解读**：这些工作把“因果关系”看成网络梯度的形状（Jacobian），或让机器人自己去“捣鼓实验”，从而自动识别哪些因素真正决定了环境的变化。

### 3. 实例依赖的 Bandit 与 RL 理论  
**Instance‑Dependent Complexity of Contextual Bandits and Reinforcement Learning**  
- **贡献**：提出 **一套实例依赖复杂度度量**（必要且充分），并基于此设计 **oracle‑efficient** 算法，在“gap”存在时自动加速，最坏情况仍达 **minimax** 速率。  
- **扩展**：将同一框架推广到 **函数逼近的 RL**，得到 **gap‑dependent** 样本复杂度的最优上界。实验验证在高维探索任务上显著提升。  

**Model‑Free Non‑Stationary RL: Near‑Optimal Regret and Applications**  
- **核心**：首次给出 **模型无关的非平稳 RL** 上界，提出 **RestartQ‑UCB**（带 Freedman‑type bonus）以及 **Double‑Restart Q‑UCB**（无需事先知道变化预算 Δ）。  
- **理论价值**：匹配下界 **Ω(...Δ^{1/3}…)**，因此 **近乎最优**。  
- **应用**：多智能体协同、跨品类库存控制等真实场景验证了累计奖励与计算效率的双提升。  

**Projection‑Based Constrained Policy Optimization (PCPO)**  
- **思路**：两步迭代——先局部提升奖励，再通过 **投影** 将策略拉回约束集合（安全/公平等）。  
- **理论**：给出每一步的 **reward 改进下界** 与 **约束违规上界**，并在 **L2** 与 **KL** 两种度量下分析收敛。实验显示 **约束违规** 降低 **3.5×**，奖励提升约 **15%**。  

**PPO‑RPE**（相对 Pearson Divergence）  
- **创新**：把 **PPO** 的 clipping 目标解释为 **相对 Pearson 散度** 最小化，显式给出优化目标并针对 **不对称性** 设计阈值。四个基准任务中表现与原 PPO 相当或更佳。  

**PA‑POMCPOW**（Prioritized Action POMCPOW）  
- **针对**：大离散动作空间的 **POMDP** 在线规划；先用 **奖励+信息增益** 线性评分挑选子集，再加入搜索树，提升在大动作空间问题上的效率。  

**Online Safety Assurance for Deep RL**  
- **问题**：训练/运行环境分布不匹配导致决策失误。提出三种 **不确定性度量**（基于输出分布、梯度、模型内部状态），在发现高不确定性时回退到 **默认启发式**。以视频流自适应调度为例，展示了在环境漂移时保持安全的必要性。  

### 4. 生成模型与流模型的进展  
| 论文 | 方法 | 亮点 |
|------|------|------|
| **Gradient‑based Causal Structure Learning with Normalizing Flow** | DAG‑NF (score‑based Normalizing Flow) | 将因果发现嵌入 **flow** 框架，计算成本大幅降低。 |
| **Conditional Generative Modeling via Learning the Latent Space** | 多模态 conditional generation + latent‑space优化 | 在推理时 **优化 latent** 以捕获多模态输出，收敛更快、效果更稳。 |
| **Improving Sequential Latent Variable Models with Autoregressive Flows** | Autoregressive flow 作为时间变换 | 把时间维度上的相关性剥离，实现更易学习的高层动态。 |
| **Scalable Normalizing Flows for Permutation Invariant Densities** | 采用 **闭式 trace** 的 **Permutation‑Equivariant** 变换 | 解决了集合流模型中 trace 计算瓶颈，提升训练与生成质量。 |
| **DiffMG: Differentiable Meta Graph Search for Heterogeneous GNNs** | NAS‑式 **meta‑graph** 自动搜索 + 任务‑dependent 类型约束 | 在 **异构信息网络** 上通过可微搜索发现更有效的消息传递路径，且搜索成本与单次 GNN 训练相当。 |

### 5. 层次与模块化学习  
**Provable Hierarchical Imitation Learning via EM**  
- 把 **options 框架**（高层子策略）视作 **潜在变量模型**，利用 **EM** 逐步估计。理论上在 **population** 级别证明收敛到真实参数的球体，首次为仅观测 **原始 state‑action 对** 的层次模仿学习提供 **性能保证**。  

**Hierarchical Relational Inference**  
- 采用 **无监督视觉学习**，将对象拆解为 **层次部件**，同时学习部件之间的关系。比强基线在合成与真实视频上表现更好，展示了从 **原始像素** 到 **层次结构** 的抽象能力。  

### 6. 序列、时间序列与时空图  
**Deep Autoencoding Predictive Components (DAPC)**  
- 通过 **最大化预测信息（mutual information）**（在高斯假设下可精确计算）来约束潜在序列，使潜在空间保持 **可预测性**。不需要负采样，配合 **masked reconstruction** 防止退化。验证在 **噪声动力系统**、**语音识别预训练** 上均有提升。  

**Temporal Message Passing (TeMP)**  
- 在 **时序知识图** 上融合 **GNN**、**时间动态模型**、**数据插补** 与 **频率门控**，显著提升 **Hits@10**（+10.7%），并提供对 **时间稀疏性 & 实体分布变化** 的处理技巧。  

**Multivariate Temporal Autoencoder (MvTAe)**  
- 采用 **双分支**（循环 autoencoder → 潜在向量 → 预测分支）结构，针对多维时间序列的 **隐式交互** 进行建模。实验在合成多维数据上展示了能够捕获隐藏输出目标的能力。  

### 7. 对抗鲁棒性、BN 与异常检测  
**Not All Datasets Are Born Equal**  
- 针对 **异构表格数据**（非图像）提出 **通用优化框架**：在 **latent continuous space** 中嵌入 **ℓ₀** 扰动，同时附加 **分布感知约束** 保证合法性。实验表明多领域表格模型同样易受对抗攻击。  

**Batch Normalization Increases Adversarial Vulnerability**  
- 通过 **非鲁棒特征 (NRFs)** 视角解释 BN 带来的 **鲁棒性下降** 与 **转移性提升**：模型先学习 **鲁棒特征** 再倾向 **NRFs**，导致对抗样本更易生成，但 **NRFs** 在迁移攻击中表现更差。提出利用此发现提升 **黑盒攻击转移率** 的简单技巧。  

**Double Targeted Universal Adversarial Perturbations (DT‑UAPs)**  
- 兼顾 **图像实例依赖扰动** 与 **全局通用扰动**，实现 **源类→目标类** 的双向定向攻击，同时对非目标源类影响有限，降低被检测概率。实验覆蓋多数据集并展示潜在 **物理攻击** 能力。  

### 8. 医疗、工业与智能感知应用  
- **Deep learning models for predictive maintenance: a survey**  
  - 系统梳理 **CNN、RNN、Transformer、GNN** 等在 **异常检测、根因分析、剩余寿命估计** 中的使用，指出 **数据稀缺、标签不平衡、解释性** 为主要挑战。  

- **Cardiac Arrhythmia Detection from ECG with Convolutional Recurrent Neural Networks**  
  - 三种 **CNN‑RNN** 组合网络在 **单导联 ECG** 上达到 **86.23%**（CINC 2017）和 **92.02%**（合并三库）精度，可与挑战获奖方案持平。  

- **Adversarial Attacks to Machine Learning‑Based Smart Healthcare Systems**  
  - 通过 **HopSkipJump、FGM、C&W、ZOO** 等五种对抗手段，针对 **医疗设备读数** 与 **活动监测** 发起 **白盒 / 黑盒** 攻击，显著降低诊断与监测准确率，警示智能健康系统的安全隐患。  

- **Automated Human Activity Recognition by Colliding Bodies Optimization‑based Optimal Feature Selection with RNN**  
  - 使用 **Colliding Bodies Optimization (CBO)** 进行特征筛选，再以 **RNN** 完成活动识别，在 UCI HAR 数据集上超越传统方法，展示了 **元启发式 + 深度模型** 的协同效应。  

### 9. 理论工具与性能极限  
| 论文 | 贡献 | 适用场景 |
|------|------|----------|
| **A Simple and Efficient Tensor Calculus for Machine Learning** | 基于 **Einstein notation** 的高效高阶导数算法，提供 **在线工具 MatrixCalculus.org**。 | 自动微分库（TF, PyTorch, JAX）中梯度/Hessian 计算。 |
| **Optimal Gradient Compression for Distributed and Federated Learning** | 给出 **压缩比‑误差** 的信息论下限，提出 **Sparse Dithering**（接近下限）与 **Spherical Compression**（平均情况下达到下限），显著优于现有稀疏/量化方法。 | 大规模 **分布式/联邦学习** 通信瓶颈。 |
| **Low‑Rank Robust Online Distance/Similarity Learning based on the Rescaled Hinge Loss** | 将 **PA** 框架中的 **Hinge loss** 换为 **Rescaled hinge**，并提供 **低秩** 近似与 **one‑pass triplet** 构造，提升对噪声/标签错误的鲁棒性。 | 在线度量学习、深度特征学习。 |
| **Invertible Manifold Learning for Dimension Reduction** | 两阶段 **homeomorphic sparse coordinate + local isometry** + 线性压缩，得到 **
