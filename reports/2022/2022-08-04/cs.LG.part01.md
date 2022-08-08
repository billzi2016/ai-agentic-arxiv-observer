# 2022-08-04 · cs.LG · Part 1/1

> 论文数：37 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑08‑04  cs.LG 当日研究动态报告  

**报告结构**  
1. 本日热点研究方向概览  
2. 代表性工作（按主题组织）——核心贡献、方法要点、实验与应用场景  
3. 新颖技术与方法亮点  
4. 值得关注的趋势与未来方向  
5. 结论与研究建议  

> **温馨提示**：以下全部信息严格摘录自论文摘要，未出现的细节一律未作推断。专有名词、模型、数据集名称均保留原文英文。

---  

## 1. 本日热点研究方向概览  

| 大类 | 涉及篇数 | 关键关键词 |
|------|----------|------------|
| **风险感知决策 & 在线学习** | 1、15、21 | Risk‑aware linear bandits、Informative covariance、低旋转 regime 下的两层 ReLU 网络 |
| **强化学习（RL）效率提升 & 多智能体** | 2、3、4、5、8、13、19 | Few‑shot MARL、Backward‑imitation、联邦 RL、双层 UAV 调度、稀疏训练、可解释公平表征、开放世界对比学习 |
| **联邦学习 & 隐私保护** | 4、8、28、30、10 | 自适应聚合、稀疏 on‑device 训练、无标签协同对比学习、差分隐私反事实、全同态加密的 chaotic ELM |
| **图神经网络 & 图自监督** | 24、29、20、19 | 图对比学习、图可靠性预测、去中心化核学习、开放世界对比学习 |
| **模型可解释性 / 公平 / 可靠性** | 6、13、32、31、34 | CFAR 目标检测、可解释公平表征、Optimal‑transport 分布漂移检测、轨迹停留点改进的地图匹配、GAN 过采样 |
| **系统层面优化（调度、超参数、硬件）** | 33、37、23、25、21、35 | 约束感知早停、HPO 景观分析、GPU/Edge 优化、MoE 机制理论、分布式 SGD 自适应 k、Mixture‑of‑Experts 理论 |
| **数据生成与稀缺数据学习** | 7、9、27、12 | 合成海关数据集、非线性 PID‑增强潜在因子、主动学习泵系统、GAN 可视化评估 |

> **总体观察**：本批次论文聚焦 **“在资源受限、数据分布不均或风险敏感的真实场景下提升学习效率、鲁棒性与可解释性”**，涵盖从理论算法（如风险感知 bandits、信息协方差核函数）到系统实现（稀疏 on‑device 训练、双层调度框架）再到应用层面（金融智能路由、UAV 任务调度、智能医疗、芯片可靠性预测）的完整链路。

---  

## 2. 代表性工作（按主题组织）

### 2.1 风险感知与在线决策  

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 实验与应用 |
|------|----------|----------|----------|------------|
| **[1]** | **Risk-Aware Linear Bandits: Theory and Applications in Smart Order Routing** | 首次在 **线性带宽** 环境下引入 **均值‑方差（Mean‑Variance）** 风险度量；给出两种新算法 **RISE**（instance‑independent）和 **RISE++**（instance‑dependent），并证明近最优的 **regret 上界**。 | - 采用 **G‑optimal 设计** 进行风险最小化的探索。<br>- RISE：先探索后提交的两阶段结构。<br>- RISE++：基于风险感知的 **Successive Elimination**，随时间动态剔除劣势臂。 | - 在 **NASDAQ ITCH** 数据集上验证线性价格冲击假设成立。<br>- 与现有风险无关或传统线性 bandits 方法相比，regret 显著降低，尤其在 **Smart Order Routing (SOR)** 的高维动作空间中表现突出。 |

| 编号 | 论文标题 | 关键创新 |
|------|----------|----------|
| **[15]** | **Bayesian Optimization with Informative Covariance** | 提出 **非平稳协方差函数**，直接在核函数中编码先验的搜索区域偏好，解决高维 BO 中仅依赖均值先验的低效问题。实验显示在弱先验条件下仍能显著提升样本效率。 |
| **[21]** | **Feature selection with gradient descent on two‑layer networks in low‑rotation regimes** | 通过 **margin** 分析，在三类“低旋转”情形（近初始化、神经坍塌、权重仅缩放）下给出 **SGD/GF** 的全局收敛与样本复杂度界，拓展了对 **两层 ReLU 网络** 训练动力学的理论认识。 |

### 2.2 强化学习（RL）效率提升与多智能体  

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 实验场景 |
|------|----------|----------|----------|----------|
| **[2]** | **Transferable Multi-Agent Reinforcement Learning with Dynamic Participating Agents** | 解决 **训练期间智能体数量动态变化**（加入/离开）导致的重新训练成本。提出 **few‑shot 网络结构**，仅用极少样本即能为新加入的智能体学习策略，且已有智能体不受影响。 | - 网络采用 **共享编码器 + 可扩展策略/价值头**。<br>- **Few‑shot** 模块基于 **元学习**（MAML‑style）快速适配。 | 在合作、竞争、混合三类 MARL 环境中，模型适配速度 **100 倍** 于传统重新训练基线。 |
| **[3]** | **Backward Imitation and Forward Reinforcement Learning via Bi-directional Model Rollouts** (BIFRL) | 将 **后向模型滚动** 产生的高价值轨迹视作 **专家演示**，进行 **模仿学习**；再利用 **前向滚动** 进行强化学习，实现 “先达高价值状态、再探索”。 | - 训练 **前向 dynamics model** 与 **后向逆模型**。<br>- 引入 **value‑regularized GAN** 用于增强稀有高价值状态。<br>- 采用 **model‑free RL** 算法（如 SAC）在两类轨迹上分别进行模仿与强化。 | 在 **MuJoCo** 连续控制任务上，样本效率优于最新模型‑基方法，且最终表现与基线持平。 |
| **[4]** | **FedDRL: Deep Reinforcement Learning‑based Adaptive Aggregation for Non‑IID Data in Federated Learning** | 针对 **cluster‑skew**（同类客户端数据分布相似）导致的全局模型过拟合，提出 **深度 RL** 决策每个客户端的 **聚合权重**（impact factor）。 | - 采用 **Actor‑Critic** 结构，状态为各客户端本地性能、数据统计；动作为权重分配；奖励为全局验证精度提升。 | 在 **CIFAR‑100**、多种联邦数据集上，相较 **FedAvg**、**FedProx** 提升 **4.05%**（平均）和 **2.17%**。 |
| **[5]** | **DL‑DRL: A double‑level deep reinforcement learning approach for large‑scale task scheduling of multi‑UAV** | 将多 UAV 任务调度划分为 **任务分配**（上层）和 **路径规划**（下层）两层 DRL，利用 **divide‑and‑conquer** 缓解决策空间指数增长。 | - 上层： **Encoder‑Decoder** 结构负责将任务集合映射到 UAV 列表。<br>- 下层： **Attention‑based** 策略网络为每架 UAV 生成巡航路径。<br>- **Interactive Training Strategy (ITS)**：预训练 → 强化训练 → 交叉迭代。 | 与 **OR‑Tools**、其他学习/启发式基线对比，在 **任务完成率** 与 **计算时间** 上均显著优势；同样在 **1,000** 任务规模下保持性能。 |
| **[8]** | **ZeroFL: Efficient On‑Device Training for Federated Learning with Local Sparsity** | 第一次系统性研究 **FL 训练阶段稀疏化** 对 **能耗/时延** 的影响，提出 **ZeroFL** 框架实现 **95%** 参数稀疏且 **2.3%** 提升准确率。 | - 采用 **高度稀疏矩阵运算**（Sparse‑matmul、稀疏梯度累加）。<br>- 结合 **动态稀疏mask** 与 **梯度恢复** 技术。 | 在多个 **FL 基准**（如 FEMNIST、CIFAR‑10）上，训练时间与能耗显著下降，精度略优于改编自 **Sparse‑Training** 的最先进基线。 |
| **[13]** | **Invariant Representations with Stochastically Quantized Neural Networks** | 提出 **随机二值网络** 让每个神经元视为随机变量，从而 **直接计算** 与敏感属性的 **互信息**，并把该互信息做为正则化项，提升 **公平表征**。 | - 使用 **stochastic quantization**（Bernoulli 采样）实现二值化。<br>- 通过 **Monte‑Carlo** 估计层级互信息，无需上界近似。 | 在多个公平学习基准上，所学表征的 **invariance** 超过全精度网络，且在下游任务上保持竞争性能。 |

### 2.3 联邦学习、隐私与分布式训练  

| 编号 | 论文标题 | 关键贡献 | 方法要点 | 实验与效果 |
|------|----------|----------|----------|------------|
| **[4]**（已列）| **FedDRL** | RL‑驱动的自适应聚合权重，解决 **cluster‑skew** 非 i.i.d. 问题 | 同上 | 同上 |
| **[8]**（已列）| **ZeroFL** | 稀疏 on‑device 训练，提高 FL 设备端效率 | 同上 | 同上 |
| **[28]** | **Embedding Alignment for Unsupervised Federated Learning via Smart Data Exchange** | 在 **无标签 FL** 场景下，引入 **D2D 智能数据交换**（push‑pull 机制）实现 **潜在空间对齐**，显著加速全局收敛。 | - 每设备 **push** 一部分保留样本；**pull** 采用 **重要度采样**。<br>- 本地采用 **对比学习**（SimCLR/MoCo）提升特征质量。 | 在极端非 i.i.d. 设置（如 CIFAR‑10/100 按类分割）下，收敛轮数下降 30%+，且无需频繁全局聚合。 |
| **[30]** | **Differentially Private Counterfactuals via Functional Mechanism** | 首次在 **不接触已部署模型** 前提下生成 **差分隐私 Counterfactual**（解释样本）。 | - 使用 **functional mechanism** 对自动编码器的损失加入噪声，得到 **噪声原型**。<br>- 利用 **后处理不变性** 直接从噪声原型生成对比解释。 | 在多种分类任务上，生成的对比解释保留原有可解释性，且对 **提取攻击**、**推断攻击** 的成功率降低显著。 |
| **[10]** | **Privacy‑Preserving Chaotic Extreme Learning Machine with Fully Homomorphic Encryption** | 将 **logistic chaotic映射** 替代传统均匀随机初始化的 **Extreme Learning Machine (ELM)**，并在 **全同态加密 (FHE)** 环境下实现安全训练与推断。 | - 权重、偏置通过 **logistic map** 生成；<br>- 使用 **FHE** 对输入、权重进行同态乘加，实现加密前向。 | 在多数公开数据集上，准确率与普通 ELM 相当或更好，验证了 **加密后不损失性能** 的可行性。 |

### 2.4 图神经网络、图自监督与可靠性预测  

| 编号 | 论文标题 | 贡献亮点 | 方法要点 | 实验结果 |
|------|----------|----------|----------|----------|
| **[24]** | **Analyzing Data‑Centric Properties for Graph Contrastive Learning** | 系统性理论分析 **图对比学习 (GCL)** 中的 **数据中心属性**（任务无关不变性、类可分性、标签可恢复性），指出常用 **Graph Augmentation (GGA)** 往往缺乏任务相关不变性，导致收益有限。 | - 对 **GCL** 的 **泛化误差** 进行上界推导，关联 **augmentation** 与 **信息保留**。<br>- 提出 **合成数据生成流程**，可人为控制任务信息与噪声，进而验证理论。 | 在合成基准上揭示 **自动化增强** 方法仍难以捕获最佳增广；对真实数据集（如 ZINC、ogbn‑arxiv）亦观察到仅略优于未训练基线。 |
| **[29]** | **GNN4REL: Graph Neural Networks for Predicting Circuit Reliability Degradation** | 用 **GNN** 替代传统 **Monte‑Carlo 静态时序分析 (STA)**，在不使用晶体管模型或标准单元库的前提下预测 **工艺变动+老化** 对路径延迟的影响。 | - 训练数据来源于 **FinFET 14 nm** 工艺模型，标注为 **延迟退化百分比**。<br>- GNN 结构捕捉 **电路拓
