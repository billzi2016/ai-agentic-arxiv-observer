# 2022-07-13 · cs.LG · Part 1/1

> 论文数：47 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑07‑13 cs.LG 研究动态报告**  
（共 47 篇论文，本文按照主题进行归类，先概述热点方向，再对每篇论文的核心贡献、方法特征、实验场景进行详述，最后提炼出本日值得关注的趋势。）

---

## 一、热点方向概览

| 序号 | 方向 | 涉及论文（论文序号） |
|------|------|------------------------|
| 1 | **持续学习（Continual / Lifelong Learning）** | ① D‑CBRS，④ Game of Trojans（对手模型），⑧ CoSCL，⑨ TARC，⑩ Task Agnostic Representation Consolidation |
| 2 | **图神经网络（GNN）及其预训练/应用** | ⑨ GNN Pretraining，⑪ OGB Winning Solution，⑧ GNN Bandits，⑦ Unsupervised CO with GNN，⑥ Graph Property Prediction |
| 3 | **机器学习驱动的组合优化** | ② Neural Topological Ordering，⑦ Unsupervised CO，⑧ Simulation‑guided Beam Search，⑦ Majorization‑minimization NMF，⑭ Multiple Kernel Clustering |
| 4 | **优化器、正则化与理论分析** | ③ Momentum‑Generalization，⑥ Implicit Dropout Regularization，⑫ AdamNODEs，⑬ Automatic Differentiation，⑭ Lipschitz‑BNN，⑮ Robustness of BNN，⑯ Reachability for Neural ODEs |
| 5 | **不平衡学习、算法公平与偏差消除** | ⑤ Online Active Regression，⑦ Efficient Augmentation for Imbalanced DL，⑧ Bridging Fairness & Imbalance，⑨ Understanding Unfairness in Fraud Detection，⑩ Fair Oversampling |
| 6 | **强化学习 / 元强化学习 在真实系统中的落地** | ⑧ Continual Meta‑RL for UAV‑Aided V2X，⑪ Off‑policy CMDP，⑫ Hindsight Learning for Exogenous MDP，⑬ Policy Optimization with Sparse Contrastive Explanations，⑭ Scalable Model‑based Policy Optimization |
| 7 | **神经网络架构搜索、神经 ODE 与可解释性** | ⑭ MRF‑UNets (NAS)，⑮ DeepTime (时间索引模型)，⑯ AdamNODEs，⑰ MorphoActivation，⑱ Reachability Analysis of Neural ODEs |
| 8 | **安全与对抗（Trojan、对抗攻击、量化评估）** | ④ Game of Trojans，⑳ DiverGet (量化测试)，⑳ BNN 对抗鲁棒性，⑳ Fairness in GANs (RepFair‑GAN) |
| 9 | **应用驱动的跨模态/健康/医学 AI** | ⑳ ECG特征工程+DL，⑳ Demographic Biomarkers in Echo，⑳ IoMT 系统综述，⑳ Health Prediction with Temporal Attention Networks，⑳ Free‑Energy Principle for Perception & Action（深度学习视角） |
|10| **大规模超参数调研** | ⑳ High‑Per‑Parameter Hyperparameter Study |

> **整体趋势**：  
> - **持续学习** 与 **记忆管理** 日益受关注，出现了从“单纯存样本”到“考虑类内多样性、任务无关特征凝聚”以及“多子网络协同”多层次的创新。  
> - **图神经网络** 正从单一任务向 **预训练 + 多任务 NAS** 演进，且逐步渗透到 **强化学习、带约束的 Bandit、组合优化** 等更具挑战的场景。  
> - **正则化/优化器的理论解释**（动量、Dropout、Adam‑style ODE）继续深化，以“隐式正则化” 为核心的解释框架正在形成。  
> - **公平/不平衡学习** 与 **安全攻击** 开始交叉，出现了 **子模优化的 Trojan 生成**、**公平过采样** 等兼顾性能与伦理的方案。  
> - **主动学习、在线学习** 与 **元强化学习** 在资源受限的真实系统（UAV、网络交通、云资源）中得到实证验证，显示出 **数据/计算效率** 的强需求。  

下面对每篇论文进行**逐篇解读**，并在相邻方向中先概括共性，再突出差异和亮点。

---

## 二、代表性工作与详细解读

### 1. 持续学习（Continual / Lifelong Learning）

| 论文 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|------------|
| **[1] D‑CBRS** | 首次在 Replay‑based 持续学习中 **显式建模类内多样性**（intra‑class diversity）。 | 在传统 **Class‑Balancing Reservoir Sampling (CBRS)** 基础上，引入 **多样性度量**（如特征距离或聚类中心偏差）来决定哪些样本进入记忆库。 | 在 **CIFAR‑100‑C**, **TinyImageNet‑C** 等高度类内多样的数据集上，对比 **ER**, **GSS**, **CBRS**，显著降低遗忘率。 |
| **[44] CoSCL** | 提出 **小模型并行协作（Cooperation of Small Continual Learners）**，在固定参数预算下提升 **塑性 + 稳定性**。 | 将模型拆分成 **多个窄子网络**（每个子网络学习全部任务的子空间），并通过 **预测一致性正则** 强制子网络协作。理论上把 **任务分布差异、损失平坦度、参数覆盖** 统一到上界。 | 在 **CIFAR‑100‑SC**, **CIFAR‑100‑RS**, **CUB‑200‑2011**, **Tiny‑ImageNet** 四大基准上，提升 **5‑12%**，刷新 SOTA。 |
| **[28] TARC** | 将 **自监督预训练** 与 **任务特定监督** 融合，形成 **Task‑Agnostic Representation Consolidation** 两阶段框架。 | 第一步：利用 **对比学习 / 生成式自监督** 学通用特征；第二步：在每个新任务的监督学习中加入 **任务无关的辅助损失** 防止表征漂移。 | 在 **Split‑CIFAR‑100**, **Split‑MiniImageNet** 等长任务序列上，相比纯记忆或正则化方法提升 **3‑7%**，且 **校准度** 明显改善。 |
| **[4] Game of Trojans**（安全视角的持续学习） | 对 **强适应性攻击者** 进行 **子模最小化** 分析，给出 **最少 Trojan 样本比例** 的理论下界，并提出 **MM‑Trojan** 可在 1‑概率下绕过检测。 | 通过 **子模（submodular）损失结构** 设计 **Submodular Trojan** 算法求解最小注入比例；再用 **两人博弈** 证明攻击者总能赢。 | 在 **MNIST, CIFAR‑10, EuroSAT** 上实验，攻击成功率 > 99%，且在 **Min‑Max Trojan** 训练的模型上检测器（基于激活审计）失效。 |
| **[28]（重复）** | 同上 | 同上 | 同上 |

**共性**：三篇（D‑CBRS、CoSCL、TARC）均围绕 **记忆/表征的长期保持** 展开；不同点在于 **抽样策略**（D‑CBRS），**模型结构**（CoSCL），**训练范式**（TARC）。  
**亮点**：CoSCL 的 **子网络协作正则** 在理论上解释了“多头”对抗灾难性遗忘的机制；D‑CBRS 首次把 **类内多样性** 量化为 **记忆质量指标**，为 Replay 方法提供了更细粒度的控制。

---

### 2. 图神经网络（GNN）与预训练

| 论文 | 核心贡献 | 方法要点 | 数据集/实验 |
|------|----------|----------|-------------|
| **[9] Does GNN Pretraining Help Molecular Representation?** | 系统化 **自监督 GNN 预训练** 的 **效益评估**，指出在 **小分子** 任务上 **提升不显著**。 | 完整 **ablation**：对比 **预训练目标**（属性预测、对比学习、遮盖预测），**特征工程**（原子特征），**数据划分**（随机 / scaffold），**模型规模**（GCN, GIN, GraphSAGE）等。 | 在 **QM9、PCBA、MUV** 等 7 个公开分子下游任务上，统计 **p‑value**，发现 **预训练** 只在 **极度不平衡 / 低特征** 情形下有小幅提升。 |
| **[11] OGB Winning Solution (PAS + F2GNN)** | 在 **Open Graph Benchmark** 三个任务上采用 **NAS + Pooling Architecture Search (PAS)**，并通过 **F2GNN** 解决 **深层 GNN 过平滑**。 | PAS 自动搜索 **聚合+池化** 组合；F2GNN 在每层加入 **特征选择/融合**，使得 **信息流** 不被削弱。 | 在 **ogbg-molhiv**, **ogbg-molpcba**, **ogbg‑ppa** 上分别提升 **3‑7%** 绝对准确率，显著优于 **固定聚合函数** 的基线。 |
| **[41] Graph Neural Network Bandits** | 将 **GNN** 用作 **奖励函数估计器**，并基于 **Graph Neural Tangent Kernel (GNTK)** 推导 **置信上界**，实现 **子线性 regret**。 | 假设奖励在 **Permutation‑Invariant Additive Kernel** 的 RKHS 中，用 **GNTK** 近似；构造 **Phased‑Elimination** 采样策略，使 regret 与 **GNTK 信息增益** 绑定。 | 在 **molecule design** 与 **synthetic graph** 带约束的 Bandit 实验中，比较 **GP‑Bandit**, **Neural‑UCB**，表现更佳且 **不随节点数 N 增长**。 |
| **[7] Unsupervised Learning for CO with Principled Objective Relaxation** | 将 **组合优化** 的 **Relax‑and‑Round** 过程嵌入 **神经网络**，提出 **Entry‑wise Concave Relaxation** 保证 **低优化损失 → 高质量整数解**。 | 网络直接输出 **松弛变量**；利用 **concave objective** 让 **梯度传播** 成为可能；在 **资源分配** 与 **近似计算** 两个实际 CO 场景中优于 **RL、Gumbel‑Softmax**。 | 在 **synthetic graph cut**, **VLSI 资源分配**, **近似计算** 三个任务上，目标值提升 **5‑12%**，收敛速度加速 **2‑3×**。 |
| **[2] Neural Topological Ordering for Computation Graphs** | 通过 **Topoformer**（基于注意力的图神经网络）学习 **有向无环图（DAG）** 的 **拓扑排序**，用于 **编译器内存最小化**。 | Encoder：**Topoformer** 使用 **不同拓扑变换**（层级、逆序）进行消息传递；Decoder：将 **节点嵌入 → 优先级 → 概率分布** 采样排序。 | 在 **synthetic layered graphs (≤2k 节点)**、**真实计算图（TensorFlow, PyTorch）** 上，平均 **运行时间** 为基线的 **1/5**，质量相当或更好。 |

**共性**：四篇均围绕 **图结构信息的高效抽象** 展开；[9] 聚焦 **预训练对下游分子任务的影响**（负向发现），[11] 与 [41] 则把 **NAS / Bandit** 与 **GNN** 结合提升 **任务特化** 性能。  
**亮点**：  
- **PAS+F2GNN** 在 **OGB** 中展示了 **NAS+特征融合** 对抗 **过平滑** 的新思路；  
- **GNTK** 与 **Bandit** 的跨界结合，使得 **大规模图**（节点数上万）仍能获得 **理论保证的子线性 regret**。

---

### 3. 机器学习驱动的组合优化（Combinatorial Optimization）

| 论文 | 核心贡献 | 方法要点 | 实验 |
|------|----------|----------|------|
| **[2] Neural Topological Ordering** | **端到端机器学习** 解决 **DAG 拓扑排序**（编译器内存最小化）问题。 | **Topoformer** 编码器 + 解码器 → **概率分布**；在 **层级图** 上训练。 | 与 **Kahn、Greedy、ILP** 基线对比；在 2k 节点图上 **速度提升 5×**，质量相当。 |
| **[7] Unsupervised Learning for CO** | 提出 **concave relaxed objective** 使 **松弛误差** 与 **整数解质量** 成正比。 | 采用 **神经网络参数化** 的松弛变量 → **直接反向传播**。 | 在 **电路资源分配**、**近似计算** 两个真实 CO 场景上优于 **RL** 与 **Gumbel‑Softmax**。 |
|
