# 2022-05-26 · cs.LG · Part 1/1

> 论文数：87 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑05‑26   cs.LG（机器学习）每日研究动态报告**  
（共 87 篇论文，按主题划分，力求完整呈现每篇工作的核心贡献、方法特色、实验场景与应用方向，兼顾非专业读者的可理解性）

---

## 1. 鲁棒性与分布迁移（Robustness & Distribution Shift）

| # | 论文 | 核心贡献 & 方法 | 任务 / 场景 | 关键实验 / 结论 |
|---|------|----------------|------------|----------------|
| 1 | **Undersampling is a Minimax Optimal Robustness Intervention in Nonparametric Classification** | 从极小极大理论出发证明：在少数族样本稀缺的非参数二分类任务中，**下抽样（undersampling）** 的平衡数据集在最坏情况下是不可超越的最优策略。针对标签偏移（label shift）和组协变量偏移（group‑covariate shift）给出最优性条件。 | 二分类、标签偏移、组协变量偏移 | 实验在真实标签偏移数据集上展示：神经网络的稳健准确率受少数族样本数量的限制，上抽样后达到理论上限。 |
| 5 | **Contextual Pandora’s Box** | 将经典的 “潘多拉盒子” 费用-价值权衡问题推广到 **在线、带上下文且分布随轮次变化** 的设定。提出 **无后悔（no‑regret）算法**，即使在仅观察到被探索选项的价值（bandit）时亦能接近全知基准。 | 在线决策、随机搜索、带成本的探索 | 关键技术：对上下文的 **实现可实现性（realizability）** 条件进行新定义，使用“保留价值”作为充分统计量。 |
| 20 | **Active Labeling: Streaming Stochastic Gradients** | 形式化 “主动标注”——在仅获取 **部分监督** 的情况下仍能构造 **流式随机梯度**，并在 **鲁棒回归** 场景下证明其误差/样本比例的最优上界。 | 主动学习、少标签回归 | 与传统全监督 SGD 相比，在有限标注预算下保持相同收敛速率。 |
| 41 | **Follow-the-Perturbed-Leader for Adversarial MDPs with Bandit Feedback** | 为 **对抗马尔可夫决策过程（AMDP）** 引入 **FTPL**（扰动领袖）框架，克服 OMD 需解在线镜像下降的计算负担；进一步扩展到 **延迟反馈** 与 **无限时域通信(MDP)** 场景。 | 对抗 RL、带带宽限制的 bandit 反馈 | 给出近最优的 regret 分析并在模拟实验中验证对延迟反馈的鲁棒性。 |
| 42 | **Continual evaluation for lifelong learning: Identifying the stability gap** | 通过 **每一步迭代评估** 揭示大多数 “防忘记” 方法在新任务初期出现 **暂时性退化（stability gap）**，并提供量化该现象的新指标。 | 终身学习、灾难性遗忘 | 实验证明经验回放、约束回放、知识蒸馏等方法均受此影响，任务相似度越低 gap 越明显。 |
| 43 | **SigMaNet: One Laplacian to Rule Them All** | 提出 **Sign‑Magnetic Laplacian**，一种既能处理 **有向图** 又能容纳 **正负权重** 的谱矩阵；基于此构建的 **SigMaNet** 在 21/21 基准上取得最优或次优表现。 | 图卷积网络、通用图结构 | 兼容有向/无向、正/负权重，且 **无超参数**，显著提升了在复杂网络上的表达能力。 |
| 49 | **An Analytic Framework for Robust Training of Artificial Neural Networks** | 用 **复分析（holomorphic）** 与 **调和函数** 的理论工具，对 **对抗样本** 的几何本质进行统一建模，推出一种 **基于复函数的鲁棒学习规则**。 | 对抗训练、理论分析 | 解释了对抗样本的 **可转移性** 与 **梯度平滑性**，为设计更稳健的防御提供了数学依据。 |
| 55 | **Learning ReLU networks to high uniform accuracy is intractable** | 证明在 **均匀误差（∞‑norm）** 之下，要让任意 ReLU 网络达到指定精度所需的训练样本量 **指数级** 随网络深度和输入维度增长。 | 统计学习理论 | 揭示了在安全关键或科学计算等要求 **每一点都准确** 的任务上，单纯依赖经验风险最小化不太可能实现。 |
| 61 | **Efficient Approximation of Gromov‑Wasserstein Distance Using Importance Sparsification** | 通过 **稀疏抽样** 设计 **Spar‑GW**，将 GW 距离的 **O(n⁴)** 计算降至 **O(n^{2+δ})**，并给出一致性与收敛性理论。 | 度量学习、结构数据匹配 | 在点云、图匹配等任务上逼近误差远低于现有近似方法。 |
| 63 | **Predictor‑corrector algorithms for stochastic optimization under gradual distribution shift** | 采用 **连续时间视角**，在分布缓慢变化的随机优化中引入 **预测‑校正（PC）** 步骤，给出误差界并在目标跟踪、概念漂移等实际场景中显著优于常规离散方法。 | 在线学习、概念漂移 | 实验验证在逐渐变化的数据流上收敛速度提升 2‑3 倍。 |
| 64 | **Understanding new tasks through the lens of training data via exponential tilting** | 设定 **指数倾斜（exponential tilt）** 模型，把目标任务数据视为对训练集的 **KL‑最小化重加权**；学习得到的样本权重可用于 **性能评估、微调、模型选择**。 | 迁移学习、样本重加权 | 在 Waterbirds 与 Breeds 两个偏置检测基准上取得更可靠的任务适配效果。 |
| 66 | **Evolution of beliefs in social networks** | 将 **水平传播 + 垂直世代传递** 的信念演化建模为 **马尔可夫链**，分析 **静态、随机、同质性（homophily）** 三类网络的收敛性。 | 社会网络、信念动态 | 证明同质网络可能产生多元稳态，提供对信息泡沫形成的理论解释。 |
| 67 | **Pessimism in the Face of Confounders: Provably Efficient Offline RL in Partially Observable MDPs** | 提出 **P³O**（Proxy‑Pessimistic‑Policy‑Optimization）算法，利用 **近因果推断的悲观置信区间** 解决 **观测-动作共混（confounded）** 的离线 RL 问题；在偏覆盖假设下实现 **n⁻¹ᐟ²** 的次优率。 | 离线 RL、POMDP、因果混淆 | 首个在部分可观测离线设置下具备理论保证的算法。 |
| 70 | **Tensor Program Optimization with Probabilistic Programs** | 用 **MetaSchedule**——一种 **概率编程 DSL**—描述张量程序的搜索空间，支持模块化的 **随机变换**；结合学习驱动的搜索器实现 **48%** 的端到端加速。 | 编译器、张量程序自动调优 | 可无缝接入现有深度学习框架，提升算子调优效率。 |
| 73 | **Towards A Proactive ML Approach for Detecting Backdoor Poison Samples** | 打破传统 **被动检测** 框架，提出 **主动式混淆训练（Confusion Training）**：在已中毒数据上再施加次级攻击，使后门特征更加显著，随后更易被检测。 | 后门防御 | 在 14 种基准攻击、4 个数据集上显著提升检出率，优于 14 种现有防御。 |
| 72 | **Circumventing Backdoor Defenses That Are Based on Latent Separability** | 通过 **对称触发植入** 与 **标签保持一致的毒样本** 破坏“潜在空间可分离”假设，展示后门可在不产生明显潜在分离的情况下仍保持高攻击成功率。 | 后门攻击、鲁棒防御 | 说明仅依赖潜在可分离性的防御并不可靠，呼吁研发更通用的防御手段。 |
| 78 | **RIGID: Robust Linear Regression with Missing Data** | 对 **缺失特征** 构建 **椭圆分布（multivariate normal）** 的条件分布，形成 **最坏情形（min‑max）** 线性回归模型；化为 **凸规划** 并提供可扩展求解器。 | 缺失数据回归 | 在合成、半合成以及真实数据上均显著提升了预测稳健性。 |
| 82 | **Mixed Federated Learning: Joint Decentralized and Centralized Learning** | 引入 **混合联邦学习** 框架，允许服务器端加入 **中心化数据** 或 **全局梯度转移**，并给出 **PARALLEL TRAINING、1‑WAY / 2‑WAY GRADIENT TRANSFER** 三种算法的收敛上界。 | 联邦学习、异构数据 | 在三大任务上实现 **>90%** 的通信/计算削减且逼近理论最优。 |

> **小结**：本日多数工作聚焦 **分布迁移的理论极限**（[1]、[41]、[63]）或 **实际鲁棒算法**（[5]、[20]、[49]）。跨域的 **理论‑实践桥梁**（如 **指数倾斜**、**投影‑纠正**）显著增多，说明社区正从“如何检测偏移”向“如何利用偏移”转变。

---

## 2. 优化与训练方法新突破

| # | 论文 | 方法亮点 | 适用范围 | 关键实验 |
|---|------|--------|----------|----------|
| 2 | **Optimal Neural Network Approximation of Wasserstein Gradient Direction via Convex Optimization** | 把 **Wasserstein 梯度** 的变分问题在 **二层 squared‑ReLU 网络** 中转化为 **半正定规划（SDP）**，得到全局最优近似。 | 贝叶斯采样、科学计算中的 PDE‑约束推断 | 在 COVID‑19 参数估计、PDE‑约束贝叶斯任务中优于基于 Monte‑Carlo 的近似。 |
| 4 | **Trainable Weight Averaging (TWA)** | 在 **候选权重子空间** 中学习 **加权系数**，支持 **训练数据 (TWA‑t)** 与 **验证数据 (TWA‑v)** 两种模式；并提供 **低位压缩** 的分布式投影矩阵实现。 | 大规模图像分类、Fine‑tuning | 在 CIFAR、ImageNet 上训练时间缩短 30‑40%，泛化提升 0.5‑1%；代码已开源。 |
| 6 | **GraphPMU** | 利用 **稀疏 D‑PMU** 位置信息与 **基频 + 谐波** 测量，提出 **无监督图表示学习** 用于 **配网事件聚类**。 | 电力配网异常检测 | 与主流谱聚类、K‑means 对比，准确率提升 15% 以上。 |
| 9 | **Distributed Contextual Linear Bandits with Minimax Optimal Communication Cost** | 首次给出 **Ω(dN)** 的信息论下界，并提出 **DisBE‑LUCB**（中心服务器批量消除）实现 **通信成本 \~O(dN)** 与 **Regret \~O(√{dNT})**。 | 多智能体线上广告、推荐 | 在合成与真实 Contextual Bandit 环境中验证接近下界。 |
| 11 | **Orthogonal Stochastic Configuration Networks (OSCN)** | 通过 **Gram‑Schmidt 正交化** 去除冗余节点，配合 **自适应构造参数** 与 **增量输出权** 更新，实现 **更紧凑、更快** 的随机网络。 | 回归、分类小样本任务 | 在 2 个合成与 5 个真实数据集上误差下降 5‑12%，参数量显著降低。 |
| 12 | **O(N²) Universal Antisymmetry in Fermionic Neural Networks** | 将 **Slater 行列式** 替换为 **配对反对称构造**，将计算复杂度从 **O(N³)** 降至 **O(N²)**，并在 **FermiNet** 框架下保持 **通用逼近性**。 | 量子化学、VMC 求解多电子薛定谔方程 | 在 H₂、LiH 等小分子基准上加速 2‑3 倍，误差不变。 |
| 13 | **Sym‑NCO** | 在 **深度强化学习（DRL）求解组合优化** 时引入 **对称性正则化**（旋转、反射不变性），提升 **TSP、CVRP、PCTSP、OP** 四类问题的泛化和速度。 | 组合优化、路径规划 | 在 PCTSP 上实现 **240×** 加速，精度超过传统局部搜索。 |
| 14 | **SymNMF‑Net** | 将 **对称非负矩阵分解（SymNMF）** 的迭代步骤映射为 **可微分网络块**（反演层 + 线性层 + ReLU），实现 **端到端学习** 并提供 **输出稳定性约束**。 | 聚类、社区检测 | 在真实图像、文本聚类任务中稳居最优，且训练时间下降约 30%。 |
| 15 | **MEMO (Memory‑efficient Expandable Model)** | 在 **Class‑Incremental Learning** 中提出 **浅层/深层特征的差异化记忆策略**，并通过 **可扩展模块** 在固定内存预算下保持高精度。 | 连续学习、增量分类 | 在 ImageNet‑100、CIFAR‑100 上相较于 SOTA 方法提升 2‑4% 并显著削减内存占用。 |
| 16 | **FL‑FDMS (Friend Model Substitution)** | 在 **联邦学习** 中主动发现 **特征相似的“朋友”客户端**，在客户端掉线时
