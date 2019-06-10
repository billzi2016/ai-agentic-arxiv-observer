# 2019-06-06 · cs.LG · Part 1/1

> 论文数：49 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2019‑06‑06 cs.LG 每日研究动态报告**  
（共 49 篇论文，按研究主题划分，力求完整、客观、易懂）

---

## Ⅰ 本日热点方向概览  

| 主题 | 代表性论文（序号） | 研究动机 / 核心问题 |
|------|-------------------|--------------------|
| **因果发现与结构学习** | 1、【ASP‑based Discovery of Semi‑Markovian Causal Models under Weaker Assumptions】 | 在保留 **Faithfulness**（或其削弱版）假设的前提下，使用 **Answer Set Programming**（ASP）寻找允许隐藏变量的半马尔可夫因果图。 |
| **稀疏/低秩优化与非凸方法** | 5、6、7、30 | ① 用 **Dual Momentum** 改进 ADMM 在 **RPCA / LRR** 中的收敛；② 通过 **ℓ⁴‑norm 最大化** 在 **正交群** 上一次性学习完整字典；③ **Primal‑Dual Block Frank‑Wolfe** 将迭代代价与解的稀疏/低秩结构绑定；④ 对 **分布学习** 的损失函数进行公理化分析。 |
| **连续学习 / 灾难性遗忘** | 3、17、24、25 | ① **UCB** 用 **贝叶斯神经网络** 的权重不确定性自行调节学习率，实现“记住什么、忘记什么”；② 局部化灾难性遗忘的参数贡献分析；③ 证明 **显式正则化** 对防止 SGD 陷入坏全局最小值至关重要；④ 探讨 **Label‑Smoothing** 对校准与蒸馏的双重影响。 |
| **强化学习探索与可解释性** | 10、13、28、39、41、48 | ① **Clustered Reinforcement Learning**（CRL）用聚类产生 **novelty + quality** 奖励；② 基于软 **Attention** 的解释性 RL；③ 交互式 **Agent Design Interface** 通过示范迭代生成任务；④ **DeepMDP** 将状态嵌入学习作为辅助任务提升 Atari 表现；⑤ 在 **Soft‑Actor‑Critic** 中加入 **Normalizing Flow** 策略提升探索；⑥ 重新审视 **Policy Gradient** 的目标以更好保留 **Bellman** 原则。 |
| **稀疏感知与轻量化活动识别** | 2、9、45、46 | ① **SparseSense** 直接在 **高度稀疏的被动传感器流** 上端到端学习 HAR；② **三轴原始加速度图像+CNN** 用于旋转机械故障诊断；③ 双 LSTM 预测 **周围车辆** 长程轨迹；④ 多分类器下的 **鲁棒对抗攻击** 强调随机化策略。 |
| **公平/可解释表示学习** | 19、20、27、31、40 | ① **Class‑Conditional Compression** 与 **Naïve Bayes** 的桥接；② **Flexibly Fair Representation Learning** 通过 **disentanglement** 同时实现多属性子群公平；③ **公平近邻**（fair NN）通过改造 LSH 达到近似均匀抽样；④ 综述 **机器学习+可视化** 在临床决策支持中的现状；⑤ 把 **Transformer** 看成 **多粒子 ODE 求解器** 并提出 **Macaron Net**。 |
| **对抗攻击与鲁棒性** | 8、23、46、24 | ① 用行为实验指出 **像素 p‑norm** 与人类感知不匹配；② **Patch Gaussian** 将噪声局部化，以兼顾干净准确率与鲁棒性；③ 多模型对抗框架通过 **零和博弈** 与 **Multiplicative Weights** 寻找混合策略；④ 证明未正则化的 SGD 易被随机标签预训练拖入坏全局极小点。 |
| **变分推断 / 生成模型** | 4、33、34、35 | ① **Amortized Conjugate Posterior** 将 **传统共轭推断** 与 **神经 amortization** 结合用于 **Noisy‑OR**；② **VAE** 基础与扩展的系统综述；③ **Deep SAD** 通过信息论视角实现 **半监督异常检测**；④ 在 **G‑Manifold** 上的 **跨不可约表示** 同步学习提升几何任务。 |
| **行业应用（工业、能源、安防、医疗）** | 9、11、12、21、22、29、32、36、41、44、45、47、49 | 包括 **旋转机械故障诊断、包装线异常检测、指纹活体攻击、冷冻电镜图像分析、能源负荷预测、钻井事故预警、BERT 语义几何可视化、集合特征池 FSPool、车辆轨迹预测、无监督分类器参数估计、可视化 Excel 版反向传播** 等。 |

> **总体趋势**：  
> 1. **理论与效率并重**——非凸低秩优化、Frank‑Wolfe、ℓ⁴ 字典学习等在提供 **收敛/复杂度保证** 的同时追求 **实际速度**。  
> 2. **从“数据丰富”向“稀疏/弱标注”转变**——SparseSense、半监督异常检测、弱标签学习、少量能源数据的迁移学习均展示了 **端到端学习在稀疏/弱监督情形下的可行性**。  
> 3. **公平、解释、可交互**正成为表示学习的新评价维度——多篇工作围绕 **disentanglement、fairness、attention 可视化、交互式任务示范** 等展开。  
> 4. **对抗鲁棒性研究日趋细化**——不仅关注像素范数，还探索 **感知层面的度量、局部噪声增强、跨模型混合攻击**。  
> 5. **元学习与自适应机制**得到进一步理论化（自适应任务相似度、Gradient‑Based Meta‑Learning）并在 **few‑shot、联邦学习** 中表现突出。  

---

## Ⅱ 代表性工作细分（按主题逐篇概述）

### 1️⃣ 因果发现与结构学习  
- **[1] ASP‑based Discovery of Semi‑Markovian Causal Models under Weaker Assumptions**  
  - 传统因果发现依赖 **Faithfulness** 假设，且多数工作仅考虑无潜变量的 **Markovian** 图。本文把 **Faithfulness** 弱化为 **restricted faithfulness**（允许部分条件独立性被隐藏变量遮蔽），并将 **Answer Set Programming** 用于 **半马尔可夫因果模型**（latent 变量可达）。实验表明：① 弱化后仍保留足够的因果辨识能力；② 约束求解在弱化条件下显著加速。  

### 2️⃣ 稀疏/低秩优化与非凸方法  
- **[5] Nonconvex Approach for Sparse and Low‑Rank Constrained Models with Dual Momentum**  
  - 在 **图像补全、去噪、谱聚类** 等任务中，引入 **Dual Momentum**（在 ADMM 的对偶变量上加入前后迭代差的加权项）以摆脱局部极小的陷阱，并提升收敛速度。理论上给出 **收敛性证明**。实验显示对比最新 RPCA / LRR 方法误差更低。  
- **[6] Complete Dictionary Learning via ℓ⁴‑Norm Maximization over the Orthogonal Group**  
  - 传统字典学习（KSVD）缺乏全局最优保证，且 **ℓ¹‑min** 方法只能逐列恢复。本文提出 **最大化 ℓ⁴‑norm** 的新目标，直接在 **正交群 O(d)** 上求解完整字典。通过 **Matching‑Stretch‑Projection (MSP)** 算法实现 **局部立方收敛**，每次迭代仅需一次 SVD，实验在合成与真实图像上均显著快于 KSVD、ℓ¹‑方法。  
- **[7] Primal‑Dual Block Frank‑Wolfe**  
  - 对 **Elastic Net、正则化 SVM、相位恢复** 等稀疏/低秩问题，提出 **块化** 的 **Primal‑Dual Frank‑Wolfe**，每步只需处理当前活跃块，迭代复杂度随 **解的稀疏/低秩度** 而非维数线性增长，且保持 **线性收敛**。实验在多类分类任务上跑出最速收敛曲线。  
- **[30] Toward a Characterization of Loss Functions for Distribution Learning**  
  - 对 **大离散域分布学习** 的损失函数进行 **公理化**（可区分性、对称性、信息守恒等），证明 **无损失函数** 能同时满足全部公理，除非限制候选分布为 **校准分布**（不比真实分布携带更多信息）。在该子类上，**log‑loss** 与大量其他损失均满足，开启了超越 log‑loss 的新研究方向。  

### 3️⃣ 连续学习与灾难性遗忘  
- **[3] Uncertainty‑guided Continual Learning with Bayesian Neural Networks**  
  - 通过 **贝叶斯神经网络（BNN）** 的后验方差来度量参数不确定性，动态调节每层学习率（高不确定性 → 大学习率，低不确定性 → 小学习率），实现 **记住重要参数、忘记可变参数**。额外提出 **基于不确定性的权重剪枝 + 二进制掩码**，在不牺牲精度的情况下显著压缩模型。  
- **[17] Localizing Catastrophic Forgetting in Neural Networks**  
  - 提出 **参数贡献度指标**（基于梯度信息）定位哪些权重导致 **灾难性遗忘**，并在三类连续学习情境（任务分离、共享特征、数据流）中量化。为后续 **有针对性正则化** 提供了分析工具。  
- **[24] Bad Global Minima Exist and SGD Can Reach Them**  
  - 通过 **先用随机标签预训练再切换到真实标签** 的实验，演示 **未加显式正则化的 SGD** 极易陷入 **高复杂度、低泛化** 的全局极小点。加入 L2、Dropout 等正则化后该现象消失，强调显式正则化在 **过参数化模型** 中的不可或缺性。  
- **[25] When Does Label Smoothing Help?**  
  - 系统实验表明 **Label‑Smoothing** 同时提升 **泛化、校准**，但会削弱 **知识蒸馏**（教师模型若使用平滑标签，则学生学习不到类间细粒度相似度）。通过 **penultimate‑layer 表征聚类** 可视化揭示其机制：同类聚得更紧，但类间距离被压缩。  

### 4️⃣ 强化学习（探索、解释、辅助模型）  
- **[10] Clustered Reinforcement Learning**  
  - 用 **状态聚类** 把已访问的状态划分为若干 **邻域簇**，为每个簇分配 **novelty + quality** 奖励。（novelty：簇内未访问状态比例；quality：该簇过去累计奖励）从而在 **连续控制** 与 **Atari** 上超越常规探索方法。  
- **[13] Towards Interpretable Reinforcement Learning Using Attention Augmented Agents**  
  - 引入 **软注意力瓶颈**（top‑down注意力）让 agent 只能读取 **精选的环境视图**，注意力权重直接可视化，揭示 **“where vs. what”** 两类策略。实验在 Atari 中保持 **SOTA** 竞争水平的同时实现解释性。  
- **[28] An Extensible Interactive Interface for Agent Design**  
  - 提供 **Demo‑Driven 任务设定** 接口：用户在多层次 **policy** 之间切换生成交互式示范，系统自动收敛到新的复杂策略。以 **Lunar Lander** 为例，该方式比传统 **比较学习** 更快收敛。  
- **[39] DeepMDP: Learning Continuous Latent Space Models for Representation Learning**  
  - 把 RL 的 **状态嵌入学习** 形式化为 **DeepMDP**：最小化 **奖励误差** 与 **下一状态分布误差** 两个可微分损失。理论上可证明学习的潜在空间满足 **bisimulation** 条件；实验显示在 Atari 辅助任务中显著提升基线。  
- **[41] Improving Exploration in Soft‑Actor‑Critic with Normalizing Flows Policies**  
  - 将 **Normalizing Flow**（可逆映射）嵌入 **SAC** 的策略网络，以克服 **单一因子高斯** 的表达局限。结合若干 **数值稳定技巧**，在连续网格世界与高维控制任务上实现更快收敛、更强稀疏奖励探索能力。  
- **[48] Classical Policy Gradient: Preserving Bellman's Principle of Optimality**  
  - 为 **有限时域 MDP** 提出新的 **目标函数**，保留 **Bellman 最优性** 的递归结构，并给出对应的 **梯度公式**，为后续 **策略梯度改进** 提供理论基石。  

### 5️⃣ 稀
