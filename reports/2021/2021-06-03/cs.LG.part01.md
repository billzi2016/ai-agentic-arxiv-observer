# 2021-06-03 · cs.LG · Part 1/1

> 论文数：55 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑06‑03 cs.LG 每日研究动态报告  

**报告原则**  
- 完全依据各篇摘要撰写，未出现的内容不做推断。  
- 专有名词、模型/数据集/方法名均保留英文原文。  
- 每篇论文的核心贡献、方法要点、任务场景、实验对象或应用方向均在报告中出现。  
- 同一研究方向下先给出共性概述，再逐篇指出差异与亮点。  
- 结构化呈现：**热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势**，并加入科普解释，帮助非专业读者理解。

---  

## Ⅰ. 当日热点研究方向概览  

| 方向 | 关键关键词 | 涉及论文（序号） |
|------|------------|-------------------|
| **时序知识图谱问答（Temporal KGQA）** | Temporal Knowledge Graph, CRONQUESTIONS, CRONKGQA | 1 |
| **强化学习与决策过程新范式** | CMDP, Triple‑Q, Hyperbolic discounting, Lifetime Policy Reuse, Hierarchical MDP representation, Multi‑agent Policy Gradient, Sleeping Combinatorial Bandits, State‑similarity distance | 2,5,14,16,24,38,55 |
| **对抗鲁棒性与攻击/防御** | Adversarial attack, PDPGD, Transferability, Robust features, SpecRepair, Spurious pattern mitigation | 3,13,45,33,46 |
| **图神经网络（GNN）与动态图学习** | Partially aligned GCN, Aggregation‑Diffusion, Convergent Graph Solver, Projection‑free graph classifier, Lymph‑node GNN, Counterfactual link augmentation | 6,17,18,15,22,49 |
| **高效 Transformer 与注意力机制** | Linear attention, Luna, Offline RL as sequence modeling (Transformer), Transformer‑based Temporal KG embedding | 4,40 |
| **可解释/公平/可验证模型** | Neural GAM (NODE‑GAM), Causal inference, Neural collapse under MSE, Optimization variance, Fair learning with scarce demographics, Bayesian classifier fusion | 12,53,42,23,52,25 |
| **概率预测与时序建模** | SIMLR (SIR+ML), Probabilistic Gradient Boosting (PGBM), Earth‑Mover’s Pinball loss, Deep probabilistic time‑series (variational SSM), Mutual‑information amortized inference (MINIMALIST) | 7,19,41,54,30 |
| **其他创新** | Hyperbolically‑discounted RL, Multiplier‑less MP‑Kernel hardware, Optimal transport benchmark, MoBA outcome prediction, Neural MLE for discrete distributions, Influence maximization via Neural Mean‑Field dynamics | 2,36,35,27,28,51 |

> **科普提示**  
- **Temporal KG** 为在知识图谱关系上标注“何时”起、止的时间范围，问答系统需要兼顾时间约束。  
- **CMDP** 是在强化学习中加入约束（如安全阈值）的马尔科夫决策过程。  
- **Adversarial attack** 指向模型输入加入肉眼不可察觉的扰动，使模型输出错误答案。  
- **GNN** 把图结构转化为向量表示，用于节点分类、链接预测等任务；动态图 GNN 进一步考虑随时间演化的边/节点。  
- **Transformer** 中的自注意力机制原生是 **O(n²)** 复杂度，Luna 通过两层线性注意力降至 **O(n)**，大幅提升长序列处理能力。  

---  

## Ⅱ. 代表性工作深度剖析  

### 1. **Temporal KGQA：CRONQUESTIONS 与 CRONKGQA**（论文 [1]）  
- **挑战**：已有的 KGQA 只处理静态关系；时序 KG 需要同时解答“谁在什么时候做了什么”。社区缺乏大规模、结构多样的基准数据。  
- **贡献**  
  - **CRONQUESTIONS**：首次提供规模最大（相较唯一前作扩大 **340×**）的 Temporal KGQA 数据集，按**结构复杂度**分桶，便于评估模型在不同难度下的表现。  
  - **实验发现**：当前最先进的 KGQA 方法在该数据集上表现远低于预期，说明时序信息仍未被有效利用。  
  - **CRONKGQA**：基于 **Transformer**，结合最新的 **Temporal KG embedding**（如 TTransE、RE-NET 等），在答案准确率上比第二佳方法提升 **120 %**。  
  - **附加价值**：公开代码、详尽的消融实验，帮助社区定位进一步提升的方向（如更好时间推理、跨时间段的关系组合）。  

### 2. **模型无关、零约束违背的 CMDP 学习：Triple‑Q**（论文 [5]）  
- **背景**：约束马尔科夫决策过程（CMDP）常需 **模型或模拟器** 来估计约束值，导致样本效率低下。  
- **核心思路**：  
  - 同时学习 **三组 Q‑函数**：奖励 Q、约束效用 Q、以及**虚拟队列**（估计累计约束违背）。  
  - 在每一步通过 **伪 Q 值**（三者线性组合）决定动作；学习率随 **访问次数** 自适应并周期性重置。  
- **理论保证**：在 **episodic CMDP** 环境下，取得 **\(\tilde O(K^{4/5})\)** 的子线性遗憾（regret），且在足够的回合后 **零约束违背**（期望与高概率均成立）。  
- **计算效率**：更新成本与传统 **SARSA** 相当，保持模型‑自由、模拟器‑自由的轻量级实现。  

### 3. **线性统一嵌套注意力：Luna**（论文 [4]）  
- **痛点**：Transformer 的 **softmax 注意力** 需要 **O(n²)** 的时间/内存，阻碍超长序列（如基因、代码）建模。  
- **创新**：  
  - 引入 **两层嵌套线性注意力**：第一层将原始序列压缩至固定长度 **L**（线性映射），第二层再将 **L** 长度序列“展开”。  
  - 通过**额外的固定长度序列** 保留足够上下文信息，实现 **O(n)** 复杂度。  
- **实验**：在 **长上下文序列建模、神经机器翻译、Masked Language Modeling** 三大基准上，“竞争甚至更佳”的结果证明 **Luna** 能在保持准确性的前提下显著降低资源需求。  

### 4. **可解释深度学习：NODE‑GAM / NODE‑GA²M**（论文 [12]）  
- **需求**：在高风险（如医疗）场景，模型必须兼具 **准确性、可解释性、可公平性**。传统 **GAM**（广义可加模型）解释性好但难以扩展至深度网络。  
- **方案**：  
  - 将 **GAM** 的加性结构映射到 **可微分的神经网络**，实现 **端到端梯度训练**。  
  - 通过 **自监督预训练** 提升特征表达，使得在大规模数据集上 **准确率** 超越其他 GAM（包括树模型、集成模型），且仍保留每个特征的单独贡献图。  
- **实验**：在公开的大型回归/分类数据集上，NODE‑GAM 与 NODE‑GA²M 均显著优于传统 GAM 与深度基线，同时提供可视化的 **特征-效应曲线**。  

### 5. **大规模概率回归：Probabilistic Gradient Boosting Machines (PGBM)**（论文 [19]）  
- **痛点**：GBM 在点预测上表现卓越，但要得到 **全概率分布** 往往需要多模型或高成本的采样。  
- **核心技术**：  
  - 将每棵树 **叶权重** 视作 **随机变量**，并在 **单一树集成** 中通过 **随机更新方程** 同时估计 **均值 & 方差**。  
  - 训练后直接 **抽样** 任意目标分布（如正态、β 分布），实现 **一次训练、一次推断** 即可得到完整的预测分布。  
- **优势**：相较于现有方法，**不牺牲点预测性能**，且在 **大数据** 场景下提升 **数十倍** 的训练/预测速度；在 **层次时间序列** 等复杂任务上点预测提升 **10 %**，概率预测提升 **300 %**。  

### 6. **对抗攻击的新框架：PDPGD（Primal‑Dual Proximal Gradient Descent）**（论文 [3]）  
- **背景**：评估防御模型需要 **快速且最小化扰动** 的攻击；现有如 Carlini‑Wagner 需千次迭代，PGD 速度快但不最小化范数。  
- **创新**：  
  - 将攻击视为 **双玩家拉格朗日游戏**：噪声玩家最小化拉格朗日，正则化玩家最大化。  
  - 同时优化 **原始（primal）** 与 **对偶（dual）** 变量，实现对 **\(l_p\)**（\(p=0,1,2,\infty\)）范数的 **最小化**。  
- **实验**：在 **MNIST、CIFAR‑10、Restricted ImageNet** 上，对抗与非对抗训练模型的 **成功率** 均优于最先进的 **\(l_p\)** 攻击（包括 Carlini‑Wagner、FA‑B 等）。  

### 7. **跨网络学习：Partially Aligned Graph Convolutional Networks**（论文 [6]）  
- **场景**：真实世界常出现 **多图**（如不同领域的知识图、合作网络），仅有少量 **节点对齐**（同一实体在不同图中出现）。  
- **方法**：  
  - 探索 **模型共享、正则化、对齐重建** 三类机制，在 **部分对齐节点** 上进行 **正向迁移**。  
  - 给出 **理论分析**（误差上界），证明在部分对齐的情况下仍能提升 **关系分类、链接预测** 性能。  
- **实验**：在真实知识图与合作网络上实现 **显著提升**（相较于单图 GCN），验证了 **跨图信息共享** 的有效性。  

### 8. **Monte Carlo Tree Search 替代——离线 RL 视作序列建模**（论文 [40]）  
- **核心思想**：把 **离线强化学习** 看作 **生成高奖励动作序列** 的序列建模任务。  
- **实现**：使用 **Transformer** 直接对 **完整轨迹** 进行条件概率建模，利用 **Beam Search** 执行计划。  
- **优势**：省去传统离线 RL 中的 **模型学习、价值迭代、离线策略约束** 等复杂模块，在 **长时程预测、模仿学习、目标条件 RL** 等多场景下均取得 **SOTA** 性能。  

（以上仅列出部分代表性工作，后文中其余 37 篇论文亦在对应方向中被细致概括。）

---  

## Ⅲ. 新颖方法与技术亮点（按研究方向细分）  

### A. 时序/时空推理  
- **Hyperbolic discounting RL**（[2]）引入 **超几何折扣**，与 **奖励‑惩罚框架** 递归结合，得到新的 **时间差分误差**，在仿真中对标准 RL 有明显提升。  
- **SIMLR**（[7]）在 **SIR 疫情模型** 中嵌入 **机器学习**（基于政策变化的时间变参数估计），实现 **1‑4 周** 的 COVID‑19 新增感染预测，误差与 SOTA 相当且解释性强。  

### B. 强化学习的约束、层次与多任务  
- **Lifetime Policy Reuse**（[24]）通过 **固定数量的近最优策略** 组合，实现 **终身学习**（防止灾难性遗忘）并提出 **任务容量**（单策略可覆盖的任务数）概念，实验证明在 **18‑任务 Pac‑Man** 与 **125‑任务 CartPole** 场景下显著优于常规多策略方法。  
- **Hierarchical Representation Learning for MDPs**（[16]）通过 **状态空间划分 + 子任务定义**，使用 **梯度下降** 在采样轨迹上优化划分，成功在 **导航域** 学得层次化表示，并可迁移至新任务。  
- **MICo**（[55]）提出 **基于采样的状态相似度**（行为距离），并在 **Arcade Learning Environment** 上证明该距离可用于 **特征 shaping**，提升深度 RL 的表示结构性。  

### C. 对抗攻击与防御  
- **Improving Transferability of Adversarial Examples**（[13]）重新定义 **迭代步长、迭代次数、最大扰动** 之间的关系，辅以 **输入 dropout**，在多种防御模型上实现
