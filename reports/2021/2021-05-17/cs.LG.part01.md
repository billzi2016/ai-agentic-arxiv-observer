# 2021-05-17 · cs.LG · Part 1/1

> 论文数：39 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑05‑17 cs.LG 当日研究动态报告  

**总览**  
本日共收录 39 篇 cs.LG（机器学习）方向的 arXiv 预印本，涵盖 **可解释性、表示学习、图/知识图谱、强化学习与控制、医学/工业应用、以及若干新颖方法论** 等多个热点。以下报告按照主题进行归类，先概括该方向的共性趋势，再逐篇列出核心贡献、技术要点、实验场景和创新亮点，力求让非专业读者也能把握每项工作的实质意义。

---

## Ⅰ 可解释性与因果推断（Explainability & Causality）

| 序号 | 论文标题 | 核心贡献 | 方法特点 | 实验/应用 |
|------|-----------|----------|----------|-----------|
| 14 | *How to Explain Neural Networks: an Approximation Perspective* | 将解释模型视为 **函数近似**，提出使用 **MLP 作为通用解释器** 来解释任何黑箱模型。 | 基于逼近理论，先在全连接网络上验证，再推广到任意模型；解释器本身可训练。 | 在多个公开数据集上展示解释质量与已有可解释方法相当或更佳。 |
| 23 | *Understanding and Improvement of Adversarial Training for Network Embedding from an Optimization Perspective* | 从 **优化视角** 理论阐释了 **AdvTNE**（对网络嵌入的对抗训练）为何有效，并提出 **新激活函数** 进一步提升。 | 分析网络的幂律分布与对抗扰动对目标函数的影响；提出改进激活函数。 | 在四个真实网络上进行节点分类、链路预测实验，取得显著提升。 |
| 25 | *Adversarial Training for Gradient Descent: Analysis Through its Continuous‑time Approximation* | 将对抗训练的 **min‑max** 过程转化为 **连续时间梯度流**，提供解析层面的稳健性证明。 | 通过微分方程近似比较普通 SGD 与对抗 SGD；给出理论上对抗训练的鲁棒性解释。 | 数值实验验证理论结论，涵盖图像分类等标准任务。 |
| 27 | *Algorithm‑Agnostic Explainability for Unsupervised Clustering* | 首次把 **模型无关解释技术** 移植到 **聚类**，提出 **G2PC**（全局置换占比）与 **L2PC**（局部置换占比）两种重要性度量。 | 只需对特征进行置换扰动即可评估其对聚类结果的贡献，适用于任意聚类算法。 | 在合成数据、功能磁共振（fMRI）精神分裂症数据以及 5 种主流聚类算法上验证，解释结果与已知文献相符。 |
| 13 | *Be Causal: De‑biasing Social Network Confounding in Recommendation* | 将 **因果推断** 引入推荐系统，提出 **DENC**（De‑bias Network Confounding）框架，以 **曝光模型** 控制社交网络的混杂因素。 | 两阶段：① 曝光模型捕获社交网络混杂，② 通过平衡表示学习去除偏差。 | 在三个真实推荐数据集上实现对评分预测的显著提升。 |
| 19 | *Choice Set Confounding in Discrete Choice* | 发现 **选择集分配本身** 可能导致离散选择模型的偏倚（choice set confounding），并用 **因果逆概率加权** 与 **结构化回归** 方法校正。 | 将因果推断工具（IPW、回归控制）移植到离散选择学习；在缺乏足够协变量时利用选择集的结构信息。 | 在酒店预订、通勤出行等实际数据上证明校正后更符合理性效用最大化假设。 |

**趋势解读**  
- **因果视角** 正在渗透到推荐、离散选择等传统机器学习子领域，强调 **数据生成机制** 而非仅仅“经验风险”。  
- **模型无关解释** 从监督学习扩展到 **聚类**、**嵌入**，说明解释性需求已从“谁做决定”转向“特征如何影响结构”。  
- 对抗训练的 **理论化** 越来越深入，利用 **连续时间动力学** 为鲁棒性提供数学保障，为未来更普适的防御机制奠基。

---

## Ⅱ 表示学习、特征解耦与时序模型（Representation & Disentanglement）

| 序号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|-----------|----------|----------|-----------|
| 1 | *Disentangled Variational Information Bottleneck for Multiview Representation Learning* | 在 **信息瓶颈** 框架下，提出 **DVIB** 将多视图特征分解为 **共享** 与 **私有** 两类潜在表示。 | 通过互信息的上、下界构造变分目标；显式约束共享/私有信息的互信息量。 | 在两个视图的图像数据上验证标签保持情况，并在图像腐蚀分类任务上取得竞争性能。 |
| 33 | *Learning Disentangled Representations for Time Series* | 为时序数据设计 **DTS**，实现 **层次化、语义化** 的解耦表示（单因素 + 语义段）。 | 引入 **多层次解耦**、互信息最大化 + 强化 total‑correlation 与维度‑wise KL，缓解 KL‑vanish。 | 在多个真实时序基准上提升下游任务效果并提升解释性。 |
| 9 | *Activation function design for deep networks: linearity and effective initialisation* | 通过理论分析指出 **激活函数的线性区间** 大小决定 **输入相关性收敛** 与 **梯度爆炸/消失** 的避免。 | 给出 **线性区间 ≥ √(σ_b²)** 的设计准则，并验证多种激活函数（ReLU、LeakyReLU、ELU 等）的改进。 | 实验显示在 CIFAR‑10、ImageNet 上训练速度加快、精度提升，甚至可以在更大偏置方差下稳定训练。 |
| 10 | *Universal Regular Conditional Distributions* | 提出 **Probabilistic Transformer (PT)**，利用 **注意力** 的概率扩展，实现从 **欧氏特征** 到 **1‑Wasserstein 分布** 的端到端映射，能 **普适逼近** 任意正则条件分布。 | 三阶段：① 线性化输入 → ② 深度前馈网络 → ③ 注意力‑概率层映射至分布空间；给出两种避免维度灾难的构造。 | 在合成函数逼近实验中证明 PT 可在紧致集上均匀收敛。 |
| 34 | *Deep Multistage Multi‑Task Learning for Quality Prediction of Multistage Manufacturing Systems* | 针对 **多阶段制造**，构建 **多任务学习** 网络一次性预测所有质量指标，显式建模阶段间/内部关联。 | 端到端学习 + 变量选择机制，提高模型可解释性。 | 在真实制造案例中超越众多基准，显示出对跨阶段耦合的捕捉能力。 |
| 32 | *Parallel and Flexible Sampling from Autoregressive Models via Langevin Dynamics* | 将 **自回归模型** 的采样从顺序改为 **全局 Langevin 动力学**，实现并行化并支持条件采样。 | 在全局对数似然上构造马尔可夫链；可用作 **贝叶斯先验**，实现音频分离、超分辨率、图像修复等。 | 与传统采样对比，在视觉/音频任务上保持竞争甚至更好。 |

**趋势解读**  
- **解耦表示** 已从视觉多视图扩展到 **时序**、**多任务制造**、**分布预测** 等更复杂场景。  
- 通过 **信息瓶颈**、**互信息正则**、**注意力‑概率** 等手段，使模型不仅 **预测强**，亦 **解释性强**。  
- **激活函数的线性设计** 与 **分布输出的 Transformer** 体现了从 **前向传播** 到 **输出空间** 的全链路系统化设计趋势。

---

## III 图、知识图谱与动态图建模

| 序号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|-----------|----------|----------|-----------|
| 2 | *Differentially Private Federated Knowledge Graphs Embedding* | 首次提出 **FKGE** 框架，实现 **去中心化、异步、点对点** 的知识图谱嵌入，同时满足 **差分隐私** 要求。 | 通过 **对抗生成** 将跨域实体/关系映射至相近嵌入空间；采用 **隐私保护神经网络结构** 防止原始数据泄露。 | 在 11 个公开 KG 上的三元组分类、链接预测任务中分别提升 17.85% 与 7.90%。 |
| 18 | *TCL: Transformer‑based Dynamic Graph Modelling via Contrastive Learning* | 为 **连续时间动态图** 设计 **图‑Transformer** + **两流编码器**，并引入 **对比学习** 最大化未来交互节点的互信息。 | 1) 拓展普通 Transformer 以感知拓扑；2) 双流分别抽取时间邻域；3) 用 **Co‑attention** 跨节点建模；4) 通过 **MI 最大化** 增强鲁棒性。 | 在四个动态图基准（如 Wikipedia、Reddit 等）上实现交互预测的显著提升。 |
| 24 | *Sample‑Efficient Reinforcement Learning Is Feasible for Linearly Realizable MDPs with Limited Revisiting* | 探索 **线性 Q\*** 设定下的 **有限回访采样协议**，提出新算法在不依赖生成模型的前提下实现 **多项式样本复杂度**。 | 结合 **大幅度子最优差距** 与 **受控回访**（只偶尔返回旧状态）来突破在线 RL 的样本瓶颈。 | 在合成线性 MDP 上验证样本量随特征维度、时间跨度的多项式增长，未随状态空间规模膨胀。 |
| 5 | *Continual Learning with Echo State Networks* | 将 **持续学习** 引入 **ESN（Echo State Network）**，保持递归核心固定，仅训练读出层，并评估 **灾难性遗忘**。 | 首次评估 ESN 在 CL 场景下的遗忘程度；提出可直接套用的 CL 策略（如 EWC、SI）在 ESN 上有效。 | 实验显示 ESN 在序列流数据上保持记忆并兼容多种 CL 方法，适合 **流式** 场景。 |
| 31 | *Uncertainty Weighted Actor‑Critic for Offline Reinforcement Learning* | 解决 **离线 RL** 中 OOD（分布外）状态‑动作导致的价值估计偏差，提出 **UWAC**：使用 **dropout‑based 不确定性估计** 对 OOD 样本进行 **加权**。 | 简单 dropout + 权重因子即可显著提升离线策略的稳健性。 | 在 D4RL 基准、含稀疏人类示例的数据集上取得超越 SOTA（CQL、TD3‑BC）的性能。 |

**趋势解读**  
- **联邦/隐私** 与 **动态图** 正在并行发展，说明 **大规模、跨域图** 需要 **去中心化、可扩展且安全** 的学习框架。  
- **Transformer** 已不止用于序列文本，正被 **拓展至图结构**（TCL）并结合 **对比学习**，实现时空信息的统一捕获。  
- **持续学习** 在 **固定递归池**（ESN）上的研究表明，**保持网络本体不变** 可以显著降低灾难性遗忘，为资源受限的在线系统提供新思路。

---

## IV 强化学习、控制与决策（RL & Control）

| 序号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|-----------|----------|----------|-----------|
| 6 | *Efficient Stochastic Optimal Control through Approximate Bayesian Input Inference* | 将 **随机最优控制** 视作 **输入估计** 问题，利用 **近似贝叶斯推断**（变分推断）求解。 | 在高斯假设下推导变分上/下界；实现 **输入后验** 的高效计算。 | 在非线性模拟任务（pendulum、cart‑pole 变体）上超越经典控制基准（LQR、MPC）。 |
| 21 | *Controlling an Inverted Pendulum with Policy Gradient Methods – A Tutorial* | 系统化实现 **DDPG** 与 **PPO** 两种 **策略梯度** 方法于倒立摆任务，提供完整代码与实现细节。 | 详细解释 actor‑critic 结构、超参数调优；对 OpenAI‑Gym、TensorFlow‑2.x、Keras 的使用做全程演示。 | 代码公开，可直接复现；帮助新手快速上手深度强化学习。 |
| 20 | *Learn to Intervene: An Adaptive Learning Policy for Restless Bandits in Application to Preventive Healthcare* | 将 **预防性健康干预** 建模为 **Restless Multi‑Armed Bandit（RMAB）**，提出 **基于 Whittle 指数的 Q‑Learning**，在未知转移概率下实现近似最优。 | 结合 **Whittle 指数** 与 **深度 Q‑学习**；针对医疗干预（孕妇电话提醒）进行实验。 | 在公开 RMAB 基准以及真实孕妇健康数据上均显著提升干预成功率。 |
| 28 | *Multiclass Classification using dilute bandit feedback* | 提出 **稀释（diluted）Bandit 反馈**：模型每轮输出一个候选标签集合，环境仅返回 “在集合中否”。 | 通过 **探索‑利用** 策略构造候选集合，得到 **O(T^{1-1/(m+2)})** 错误上界（m 为集合大小）。 | 在合成数据上演示误差界的紧致性；为带有部分反馈的多分类场景提供理论支撑。 |
| 31 | *Uncertainty Weighted Actor‑Critic for Offline Reinforcement Learning* | 如上所述，针对离线 RL 提供 **不确定性加权** 的 actor‑critic 框架。 | 通过
