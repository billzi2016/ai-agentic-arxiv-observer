# 2024-06-17 · cs.LG · Part 1/1

> 论文数：86 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑06‑17 cs.LG 当日研究动态报告  

（本报告严格依据论文摘要撰写，未添加任何未出现的信息；所有模型、数据集、方法名称均保留原英文写法，以方便专业检索。为帮助非专业读者理解，报告在每个技术点后均加入简要科普解释。）

---

## 1. 基础理论与优化动力学  

| # | 论文 | 关键贡献/方法 | 实验/应用 | 科普说明 |
|---|------|--------------|----------|----------|
| 1 | **How Neural Networks Learn the Support is an Implicit Regularization Effect of SGD** | 证明 **mini‑batch SGD** 通过 **二阶隐式正则化**（正比于学习率 η 除以 batch 大小 b）在第一层自动把与目标函数无关的特征权重压至 0，进而实现“特征可解释化”。对比 vanilla GD，后者需要显式正则化才能实现同样的 support 学习。 | 通过理论证明和实验表明更小的 batch 大小能提升特征可解释性且降低对初始化的依赖。 | 隐式正则化指的是优化算法本身对模型产生的约束，而不是人为添加的惩罚项；该工作揭示了 SGD 在特征筛选上的天然优势。 |
| 5 | **Distributed Stochastic Gradient Descent with Staleness: A Stochastic Delay Differential Equation Based Framework** | 将 **异步分布式 SGD** 的计算/通信延迟建模为 **随机时滞微分方程 (SDDE)**，推导出收敛条件、特征根以及 **staleness‑阈值** 对收敛速度的影响。提出基于 SDDE 的调度策略。 | 在非凸任务上通过数值实验验证，展示增加 worker 并不一定加速训练，适度的时滞甚至不影响收敛。 | 该工作把分布式训练的“延迟”视作数学上的时滞，进而可以用解析工具优化调度，而不是仅靠经验规则。 |
| 26 | **Just How Flexible are Neural Networks in Practice?** | 系统性实验揭示：① 常用优化器（SGD）找到的最小点只能容纳显著少于参数数量的样本；② 卷积网络在随机标签下的参数利用率高于 MLP 与 ViT；③ 与直觉相反，**小批量 SGD** 能拟合更多数据；④ ReLU 网络虽然设计用来缓解梯度消失，却导致更高的拟合能力。 | 在大规模随机标签实验以及不同激活函数/结构对比中得到结论。 | 该论文把“过参数化”概念从理论层面搬到实际训练过程，帮助我们理解为何一些网络在真实任务中表现更好。 |
| 31 | **Revisiting Spurious Correlation in Domain Generalization** | 构建针对 **表示学习过程** 的结构因果模型 (SCM)，指出 **控制错误协变量会产生偏差**，并提出 **propensity‑score 加权估计器** 作为 plug‑and‑play 模块，可嵌入任何 OOD 方法以抑制伪相关。 | 在合成数据和多个大规模 OOD 基准上验证有效性。 | 该工作提醒我们，仅在数据生成层面做因果分析不足，需要在特征表示层面重新审视 spurious correlation。 |
| 41 | **Linear Bellman Completeness Suffices for Efficient Online Reinforcement Learning with Few Actions** | 给出 **多项式时间** 的在线 RL 算法，在 **线性 Bellman 完整性**（即价值函数空间在 Bellman 运算下封闭）且动作数常数的情况下实现有效学习。 | 理论证明，填补了此前只知道统计上可行但计算上不可行的空白。 | 这表明在特定线性设置下，RL 可以既快又准，无需全局乐观假设的 NP‑难优化。 |
| 58 | **Computationally Efficient RL under Linear Bellman Completeness for Deterministic Dynamics** | 利用 **随机噪声注入** 在最小二乘回归的 null‑space 中实现 **乐观价值迭代**，在 **确定性环境** 下提供 **计算上多项式** 的 RL 算法。 | 与已有的统计上可行但计算上不可行的方法对比，展示在确定性 MDP 上的优势。 | 将噪声只加到“无信息”方向，使得算法在保持乐观的同时避免误差放大。 |
| 46 | **The Role of Inherent Bellman Error in Offline Reinforcement Learning with Linear Function Approximation** | 证明在 **线性 Bellman 完整性** 为 0 时仍能在单策略覆盖下得到最优策略；若存在固有 Bellman 误差 ε，算法的次优界随 **√ε** 而非 ε 线性增长，并给出对应的下界。 | 为离线 RL 在函数逼近误差下的性能提供了 **最优的误差依赖**。 | 该结果解释了为何在实际离线 RL 中，对模型误差的容忍度往往比线性预测更宽松。 |

**趋势概括**  
- **隐式正则化**、**时滞建模**和**优化动力学**持续成为理论突破的热点，帮助我们从更细粒度解释训练过程的“自组织”。  
- **线性 Bellman 完整性** 与 **Inherent Bellman Error** 正在被系统化为离线/在线 RL 的核心概念，推动从统计可行到计算可行的转变。  

---

## 2. 大模型训练、压缩与联邦学习  

| # | 论文 | 核心技术 | 实验/效果 | 科普说明 |
|---|------|----------|-----------|----------|
| 6 | **Learning Iterative Reasoning through Energy Diffusion (IRED)** | 将推理任务映射为 **能量基优化**，学习 **逐层退火的能量景观** 并在推理时自适应迭代次数。 | 在 Sudoku、矩阵补全、路径规划等连续 / 离散任务上超越现有方法，尤其在更大规模实例上表现显著。 | 能量模型本质上是 “从不满意到满意” 的梯度下降过程，IRED 让网络在推理时根据难度自行决定要跑多少步。 |
| 7 | **Save It All: Enabling Full Parameter Tuning for Federated Large Language Models via Cycle Block Gradient Descent** | 提出 **FedCyBGD**：周期性块级梯度更新 + 轻量压缩，实现在联邦环境下 **全参数** 训练 LLM，显著降低通信/存储开销。 | 在多客户端实验中跑通 70B 规模模型，达到 SOTA 性能，通信量下降 70% 以上。 | 与传统仅同步部分参数（如 LoRA）不同，FedCyBGD 通过块级轮换让每个客户端只负责一小块参数，最终全模型同步。 |
| 16 | **ExCP: Extreme LLM Checkpoint Compression via Weight‑Momentum Joint Shrinking** | 两步压缩：① 计算相邻 checkpoint 残差得到稀疏信息；② **权重‑动量联合收缩** 再结合非均匀量化，实现 **≈70×**（410M 参数模型）存储压缩，几乎无性能损失。 | 在 Pythia‑410M、7B 等模型上验证，所有下游任务表现几乎与原模型等价。 | 解决了大模型训练过程产生的大量 checkpoint（检查点）占用磁盘的问题，对重复实验和恢复训练尤为重要。 |
| 21 | **DistPred: A Distribution‑Free Probabilistic Inference Method for Regression and Forecasting** | 将 **proper scoring rules** 离散化为可微损失，训练一次模型即可 **一次前向** 生成大量样本，实现 **180×** 推理加速。 | 在多组回归/预测基准上取得 SOTA，显著提升效率。 | 传统贝叶斯方法往往需要大量采样或假设分布，这里直接让模型学习输出完整分布，省去后处理。 |
| 43 | **BLoB: Bayesian Low‑Rank Adaptation by Backpropagation for Large Language Models** | 在微调阶段直接 **联合优化均值与协方差**（低秩），实现 **贝叶斯化的微调**，提升 **不确定性估计** 与 **泛化**。 | 在 7B LLM 上对内外分布均有明显提升。 | 过去的贝叶斯化往往是训练后做的，而 BLoB 把它嵌入完整的微调过程。 |
| 55 | **DataComp‑LM: In search of the next generation of training sets for language models** | 构建 **240 TB** Common Crawl 子集、统一 pre‑training recipe 与 53 项下游评测，提供 **DCLM‑Baseline**（7B，64% MMLU 5‑shot）并证明 **模型过滤** 是提升训练集质量的关键。 | 与 MAP‑Neo 相比在 MMLU 上提升 6.6% 但算力省 40%。 | 强调 **数据质量** 与 **过滤策略** 对 LLM 训练效果的决定性作用。 |
| 73 | **The Benefits and Risks of Transductive Approaches for AI Fairness** | 研究 **持出集 (hold‑out set)** 的构成对 **公平性指标** 的影响——不平衡的持出集会放大偏差，平衡持出集可显著缓解。 | 在 CIFAR、CelebA 上实验，展示公平性指标随持出集不同而变化的趋势。 | Transductive 学习把测试数据的一部分用于训练，若这部分不代表整体会导致公平性失真。 |
| 75 | **Constructing Ancestral Recombination Graphs through Reinforcement Learning** | 把 **ARG 构建** 视作 **最短路径 RL** 问题，学习在 **共祖、突变、重组** 三个动作之间的策略。 | 在真实基因数据上生成的 ARG 与启发式最短路径算法相当或更短，并可推断分布。 | 将生物进化模型与强化学习结合，为遗传图谱构建提供全新思路。 |
| 84 | **Efficient Sequential Decision Making with Large Language Models** | 利用 **在线模型选择 (online model selection)** 框架，仅在少量时间步调用 LLM，显著提升 **样本效率** 与 **计算效率**。 | 在 Amazon 大规模数据集上实现 **6×** 性能提升，只占 1.5% 的调用频率。 | 把 LLM 当作“oracle”在关键决策点才使用，降低了昂贵的全局调用成本。 |

**趋势概括**
