# 2021-11-02 · cs.LG · Part 1/1

> 论文数：47 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑11‑02  cs.LG 当日研究动态报告**  
（共 47 篇论文，按研究主题归类，兼顾核心贡献、方法细节、实验场景与应用方向，面向非专业读者的科普式解释）

---

## 一、热点方向概览

| 方向 | 关键技术/理论 | 代表性应用 | 主要挑战 |
|------|---------------|-----------|----------|
| **物理驱动的深度学习 & 随机动力系统** | PINNs、DeepParticle、Koopman 表示、概率推断 | 反应‑扩散前沿、流体大变形、状态空间模型 | 高维/奇异源项、计算成本、泛化到未观测动力学 |
| **强化学习（尤其是模型‑基与离线）** | Koopman Q‑learning、MuZero 通用规划、分布式 MARL、离线概念扩展 | 机械手臂、机器人任务、城市公交调度 | 数据离线分布偏差、探索‑利用冲突、对称性利用 |
| **联邦学习 / 隐私保护** | FedGraph、DPF‑基安全聚合、通信压缩的二阶方法、差分隐私多臂赌博 | 分布式图学习、子模型学习、边缘设备决策 | 隐私泄露、通信瓶颈、异构子模型同步 |
| **生成模型与压缩** | Entropic‑regularized GAN、OSOA、SpikeGAN、WaveSense、Low‑Rank+Sparse Tensor | 图像/语音生成、无损压缩、低功耗关键词检测 | 训练稳定性、模型体积、实时硬件兼容 |
| **可解释性与约束驱动学习** | MultiplexNet、DNF 逻辑约束、设计固有可解释模型、LogLAB 弱监督 | 医疗诊断、日志异常检测、金融风险 | 约束满足率、训练效率、跨领域迁移 |
| **优化理论与结构分析** | 适应性宽度梯度、子二次宽度理论、Fitness Landscape Footprint、LogAvgExp 池化 | 神经网络结构搜索、鲁棒训练、全局池化 | 理论可验证性、与实际实现的落差 |
| **概率推断与贝叶斯学习** | VMP 在 LDA 上的完整推导、DAGSurv、递归贝叶斯网络、变分高斯过程 | 文本主题、存活分析、音乐层次分析 | 推断算法的可扩展性、离散‑连续混合变量处理 |

---

## 二、代表性工作详解

### 1. 物理驱动的深度学习

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|------|----------|----------|-----------|
| **[1] DeepParticle** | 首次将 **Deep Neural Network** 与 **Wasserstein 距离** 相结合，用 **交互粒子方法 (IPM)** 生成的样本学习 **随机动力系统的不变测度**。通过 **mini‑batch interior‑point** 迭代求解离散 Wasser度最优传输矩阵，实现了在 **大 Peclét 数**（对流占优）下的反应‑扩散前沿速度加速计算。 | 将深度网络视作分布映射，无需显式分布形式；通过**分治**降低 Wasserstein 计算成本。 | 在高维混沌流场中实现 10 倍以上的加速，验证了对不变测度的准确估计。 |
| **[6] PINNs for Point Source** | 解决 **Dirac δ** 产生的奇异性：① 将 δ 建模为连续概率密度；② 引入 **下界约束的不确定性加权** 使点源区域与其余区域的损失平衡；③ 使用 **多尺度网络 + 周期激活** 提升收敛速度。对三类典型 PDE（如泊松方程）均显著优于已有 PINNs。 |
| **[13] Likelihood‑Free Inference in State‑Space Models** | 当 **状态转移动力学未知且仿真代价高** 时，提出 **有限仿真预算下的 LFI**：利用 **多输出 Gaussian Process** 估计转移函数，再把预测的状态作为 **proposal** 进行受限仿真。实验表明在 **非平稳用户模型** 上比传统 LFI 提升 30% 以上的预测精度。 |
| **[36] Probabilistic Deep Learning for Large Deformation** | 使用 **U‑Net** 结构的 **卷积神经网络** 学习非线性大变形响应；在 **Variational Bayes** 框架下提供不确定性估计，可实时预测手术部位的位移。相较于纯确定性模型，误差下降约 15%。 |
| **[12] Survey of Neural Dynamical System Modeling** | 系统性梳理 **基于神经网络的动力系统建模** 方法，归纳出 **数据驱动、混合数值‑学习** 两大类，并指出 **数值稳定性、守恒律约束、可解释性** 为三大挑战，为后续研究指明方向。 |

> **科普小结**：这些工作本质上是把“传统的微分方程求解器”换成了能“自己学习”的深度网络，使得在复杂流体、结构变形或未知动力学场景下不必每次都跑昂贵的数值仿真，只要给网络足够的观测数据，它就能快速输出近似解，同时还能给出误差置信区间。

---

### 2. 强化学习与离线学习

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|------|----------|----------|-----------|
| **[2] Koopman Q‑learning** | 通过 **Koopman 线性化** 学习系统的 **对称性**，实现 **离线 RL** 数据增强：在潜在空间里沿对称变换生成新轨迹，等价于对环境相位空间的探索。理论上证明了对称性存在条件，实验证明在 **D4RL、MetaWorld、Robosuite** 上提升 3‑5% 的累计奖励，超过最新 **模型自由 Q‑learning**。 |
| **[17] Procedural Generalization with Self‑Supervised World Models** | 对 **MuZero** 进行三要素拆解：① 计划 (planning)；② 自监督表征学习；③ 程序化数据多样性。结合后者，实现了在 **ProcGen** 环境上 **state‑of‑the‑art** 的程序化泛化与数据效率，然而在 **Meta‑World** 任务转移上效果不佳，提示 **任务级泛化** 仍需专门方法。 |
| **[35] Off‑Policy Correction for DDPG via Batch Prioritized Experience Replay (KLPER)** | 将 **KL divergence** 计入经验回放的批次优先级，选取最接近当前策略的批次进行学习，显著降低离线偏差。与 **TD3、DDPG** 对比，在 **MuJoCo** 连续控制任务上提升 7‑10% 的样本效率和收敛稳定性。 |
| **[45] Robust Dynamic Bus Control (IQNC‑M)** | 将 **分布式 MARL** 与 **Implicit Quantile Network**、**Meta‑Learning** 结合，构建对突发交通、需求激增等不确定事件的 **鲁棒控制**。在真实城市公交仿真中，车辆间隔方差下降 15%，乘客等待时间降低 12%。 |

> **科普小结**：离线 RL 依赖的是“历史日志”而不是实时交互。Koopman Q‑learning 用数学上的“对称”把已有日志“翻倍”；MuZero 通过内部世界模型实现跨关卡的“想象式学习”；而 KLPER 则在经验回放里挑出“最可信”的批次，像老师挑选最有代表性的作业批改。所有这些思路都是在**有限数据**的前提下，尽可能让智能体学会更稳健的决策。

---

### 3. 联邦学习、隐私与通信效率

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|------|----------|----------|-----------|
| **[3] FedGraph** | 首个 **联邦图卷积网络** 框架，解决 **跨客户端特征共享** 隐私泄露问题：提出 **cross‑client convolution** 只交换聚合后的邻接信息；并用 **基于深度强化学习的图采样** 自动平衡速度与精度。实验在 **Cora、PubMed、Reddit、ogbn‑arxiv** 四数据集上，比传统联邦 CNN 更快收敛且准确率提升 3‑5%。 |
| **[8] Practical Light‑weight Secure Aggregation for Federated Submodel Learning** | 针对 **FSL** 的 **Private Submodel Retrieval** 与 **Secure Submodel Aggregation**，利用 **Distributed Point Function (DPF)** 与 **cuckoo hashing** 实现两服务器模型下的 **亚分钟** 完成（权重 ≤ 2¹⁵）。对比现有方案，通信量下降 70%，计算开销下降 60%。 |
| **[33] Basis Matters** | 在 **二阶联邦优化** 中引入 **Basis Learn (BL)**：对局部 Hessian 进行 **基变换** 后再压缩，实现 **通信成本指数级下降**（尤其在稀疏/低秩梯度场景）。提出 **BL1、BL2、BL3** 三种算法，支持 **部分客户端参与**，实验显示在 **EMNIST、FEMNIST** 上 2‑3 倍的通信压缩且收敛速度不受影响。 |
| **[15] Privacy‑Preserving Communication‑Efficient Federated Multi‑Armed Bandits** | 将 **差分隐私 (DP)** 与 **epoch‑wise子臂消除** 结合，在 **master‑worker、去中心化、混合** 三种网络结构下给出 **Regret‑Communication‑Privacy** 三元权衡的理论界。实验证明在 **车辆联网推荐** 场景中，隐私保护代价仅导致 regret 增加 ≤ 5%。 |
| **[38] Towards Fairness‑Aware Federated Learning** | 系统性综述 **FAFL**，提出从 **客户端选择、优化、贡献评估、激励分配** 四个环节构建的 **公平性 taxonomy**，并归纳现有指标（如 **公平性损失、参与度公平度**）。为后续算法提供统一评价框架。 |

> **科普小结**：联邦学习的核心是“数据不出门”。在图数据上，FedGraph 只在服务器之间传递 **聚合后的邻居信息**，相当于各家只说“我朋友的数量”。而在**子模型学习**的场景，DPF 与哈希技术让两个服务器像“秘密分箱”，几乎不泄露任何子模型细节。二阶方法的 Basis Learn 如同把“复杂的梯度地图”转成一张简化的“城市路网”，压缩后仍能准确指路。

---

### 4. 生成模型、压缩与硬件实现

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|------|----------|----------|-----------|
| **[4] Understanding Entropic Regularization in GANs** | 系统分析 **Wasserstein‑Sinkhorn** 与 **Entropy‑regularized** 两类正则化对 **高维高斯目标** 的影响，发现 **entropy 正则化** 推动 **解的稀疏化**，而 **Sinkhorn divergence** 能恢复未正则化解。理论给出样本复杂度 **O(1/ε²)**。 |
| **[9] WaveSense** | 将 **WaveNet** 的膨胀卷积替换为 **脉冲神经网络 (SNN)** 的时间动态；使用 **固定时间常数、前馈结构** 实现极低功耗，适配 **Neuromorphic 处理器**。在 **Google Speech Commands、Keyword Spotting (KS)** 数据集上，误差率仅比最优 CNN 高 0.3%，能耗下降 60%。 |
| **[30] SpikeGAN** | 提出 **SNN‑Generator + ANN‑Discriminator** 的混合 GAN，使用 **贝叶斯学习** 捕获 **多模态时空分布**，并加入 **在线元学习** 适应统计漂移。实验在 **NMNIST、DVS‑CIFAR10** 上取得比纯 SNN 生成模型 **30%** 的 FID 改善。 |
| **[23] OSOA (One‑Shot Online Adaptation) for lossless compression** | 从 **预训练 DGMs**（VAE、Normalizing Flow）出发，仅用 **一次迭代** 的 **动态系统** 对新数据进行 **在线微调**。在 **CIFAR‑10、ImageNet** 子集上压缩率提升 47%（相较于直接保存微调模型），且适配时间仅数秒。 |
| **[24] Low‑Rank+Sparse Tensor Compression** | 将 **低秩张量分解** 与 **稀疏剪枝** 结合，对 **MobileNetV3、EfficientNet、Vision Transformer** 等 SOTA 网络进行双重压缩；实验显示在保持 Top‑1 精度的前提下，模型体积降低 **30‑45%**，超过单一低秩或剪枝方法。 |

> **科普小结**：在资源受限的边缘设备上，传统的卷积网络太耗电。WaveSense 把“卷积”换成了“脉冲”，像大脑的电信号一样只在有信息时才活跃；SpikeGAN 则让生成模型也能在脉冲域里“画画”，并用普通 ANN 来评估其画得好不好。OSOA 的“只训练一次”就像把“通用压缩机”调到刚好匹配当前数据，省去重复训练的麻烦。

---

### 5. 可解释性、约束驱动学习与弱监督

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|------|----------|----------|-----------|
| **[14] MultiplexNet** | 使用 **DNF（析取范式）** 逻辑公式表示专家
