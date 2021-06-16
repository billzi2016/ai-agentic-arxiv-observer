# 2021-06-12 · cs.LG · Part 1/1

> 论文数：36 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑06‑12 cs.LG 每日研究动态报告**  
（共计 36 篇论文，按研究主题归类并逐篇阐释核心贡献，兼顾非专业读者的理解需求）

---

## 一、总体热点概览

| 主题 | 代表性论文（序号） | 关键技术关键词 |
|------|-------------------|----------------|
| **跨域适应 & 迁移学习** | 1、5、17、20、21 | 零样本多域适应、对抗鲁棒迁移、跨主体 EEG、Learngene、增量在线学习 |
| **图神经网络（GNN）及高阶结构** | 3、4、11、34 | 图注入攻击、可学习超图拉普拉斯、局部图参数、弱标注图元学习 |
| **模型鲁棒性 & 对抗防御** | 3、5、8、18 | 图注入攻击、协同对抗迁移、Fisher‑Rao 正则、线性化网络的局限 |
| **可扩展高维统计模型** | 10、12、30、35 | Simplex‑GP、组合臂带腐败、固定置信度最佳臂、随机洗牌 vs SGD |
| **优化器与训练技巧** | 13、14、35 | Adam→SGD 递减缩放、动量SGD→普通SGD 递进、条件数对随机洗牌的影响 |
| **联邦学习 & 隐私** | 22、28 | 客户端调度/资源分配、非 IID 数据综述 |
| **神经架构搜索（NAS）** | 23 | 零成本操作评分（Zero‑Cost‑PT） |
| **生成模型 & 少样本学习** | 25 | Diffusion‑Decoding + 对比学习（D2C） |
| **强化学习 & 离线 RL** | 7、19、31、32 | 长期平均约束 CMDP、分支 MDP、基于后继表示的 MIS、极简离线 RL |
| **其 他应用与实验** | 2、6、9、16、24、26、33、36 | 球面等价网络、半监督主动回归、轻量 EEG CNN、DDS 入侵检测、概念误差量化、机械工具表面预测、太阳辐照短期预测、多目标故障检测 |

> **总体趋势**：  
> 1. **跨域/跨任务适应**正从理论有限样本分析（如零样本多域适应）走向实际应用（EEG、工业故障、开放世界学习）。  
> 2. **图学习**不再仅关注节点嵌入，而是引入 **高阶结构、局部图参数**，并系统研究 **安全性**（注入攻击）与 **鲁棒性**（弱标注元学习）。  
> 3. **信息几何与正则化**（Fisher‑Rao）在提升对抗鲁棒性方面显现新思路。  
> 4. **大规模核方法**通过 **Simplex‑GP** 实现维度指数加速，展现了对高维数据的算法突破。  
> 5. **优化器调度**（Adam→SGD、Momentum→SGD）和 **随机洗牌** 的几何分析，帮助社区更好地理解收敛与一般化之间的权衡。  
> 6. **联邦学习**仍然受限于 **Non‑IID** 数据分布，调查性综述为后续方法提供了清晰的研究空白。  
> 7. **NAS**正向 **零成本搜索** 迁移，显著压缩搜索时间。  

下面逐篇展开核心贡献与实验验证。

---

## 二、代表性工作细分（按主题组织）

### 1. 跨域适应 & 迁移学习

| 序号 | 题目 | 关键思路 | 方法亮点 | 实验场景 |
|------|------|----------|----------|----------|
| **1** | Provable Adaptation across Multiway Domains via Representation Learning | **零样本多域适应**：将所有可能的域视作多维数组，仅观测其中小子集 | - **域不变潜在表示层** + **域特定线性预测层**（低秩张量结构）<br>- **显式样本复杂度界**，首次给出**有限样本**零样本适应的理论保证 | Two‑way MNIST（手写数字）与 Four‑way fiber sensing（光纤传感） |
| **5** | CARTL: Cooperative Adversarially‑Robust Transfer Learning | 发现 **迁移学习提升准确率却削弱对抗鲁棒性** 的现象 | - **特征距离最小化** 预训练<br>- **非扩张微调**（Non‑expansive fine‑tuning）<br>- **冻结 BN** 可进一步提升鲁棒性 | 多个视觉基准（CIFAR‑10/100），对比基线在保持同等精度下提升约 28% 的鲁棒性 |
| **17** | Cross‑Subject Domain Adaptation for Classifying Working Memory Load with Multi‑Frame EEG Images | 跨受试者 EEG **工作记忆负荷** 分类 | - 将 EEG 时序转化为 **多帧图像**（空间‑频谱‑时间）<br>- **Subject‑Shared** 模块学习共享特征<br>- **MMD** 作为域对齐惩罚<br>- **空间注意力** 聚焦目标受试者的显著区域 | 13 位受试者的公开 WM‑EEG 数据集，显著超出现有 SOTA |
| **20** | Learngene: From Open‑World to Your Learning Task | 受 **生物进化** 启发的 **集体‑个人** 学习范式 | - **可扩展网络** 在序列任务上预训练形成 **learngene**（学习初始化基因）<br>- 基于 **梯度信息** 自动发现关键基因<br>- 仅用 **少量样本** 训练轻量个人模型 | 多个图像与文本任务的实验显示在少样本情境下实现快速收敛 |
| **21** | Knowledge Consolidation based Class Incremental Online Learning with Limited Data | **增量在线学习** + **极少样本** + **无记忆** 条件 | - **元学习** 框架实现“一次观看即学习”<br>- **知识巩固**（knowledge consolidation） 防止灾难性遗忘<br>- 通过 **任务间共享表示** 抑制过拟合 | 多个增量分类基准（CIFAR‑100、Mini‑ImageNet）表现显著优于已有方法 |

> **通俗解释**：这些工作共同在 “**少数据、跨环境**” 场景下寻找 **可迁移的知识表达**。从严格的理论样本复杂度（论文 1）到实际的 EEG、工业检测、开放世界少样本学习（论文 17、20），展示了从 **数学保证 → 实际系统** 的完整链路。

### 2. 图神经网络、超图与高阶结构

| 序号 | 题目 | 主要创新 | 实验验证 |
|------|------|----------|----------|
| **3** | TDGIA: Effective Injection Attacks on Graph Neural Networks | 首次系统化 **图注入攻击 (GIA)**：不改动原图，只 **注入 adversarial 节点** | - **拓扑缺陷边选择** + **平滑特征优化** <br>- 在 KDD‑CUP 2020 攻击排行榜中，损失下降 **超2倍** 于最强基线 | 大规模真实图（Cora、PubMed、Reddit）对数十种防御 GNN 的攻击实验 |
| **4** | Learnable Hypergraph Laplacian for Hypergraph Learning (HERALD) | 让 **超图结构** 能够 **端到端学习**，突破仅用预定义超边的限制 | - **自注意力** 捕获非局部顶点对 <br>- **可插拔模块** 改进任何 HGCNN | 多个超图节点/图分类数据集（Cora‑HG, ModelNet40‑HG）提升 2‑5% |
| **11** | Graph Neural Networks with Local Graph Parameters | 通过 **局部图参数**（如节点度、三角数等）增强 GNN 表达力，保持 **O(n)** 内存 | - 给任意 GNN 添加 **预计算局部特征**，无需高阶 $k$‑元组 | 在 ZINC、OGB‑MolPCBA 等大规模图基准上显著提升 |
| **34** | Robust Graph Meta‑learning for Weakly‑supervised Few‑shot Node Classification (Meta‑GHN) | 解决 **弱标注**（噪声标签）环境下的 **few‑shot** 节点分类 | - **元学习** 框架 + **episodic hallucination** 生成干净特征 <br>- 通过 **Meta‑GHN** 进行 **图幻觉** | 在 Cora、Citeseer、ogbn‑arxiv 等数据集上超越传统元图学习方法 3‑6% |

> **通俗解释**：这些工作让 **图模型** 更加 **灵活** 与 **安全**。一方面通过 **注入攻击** 揭示了 GNN 的薄弱环节（论文 3），另一方面通过 **可学习结构**（超图拉普拉斯、局部参数）提升了对复杂关联的捕捉能力（论文 4、11），并进一步在 **噪声标注** 环境下实现稳健的少样本学习（论文 34）。

### 3. 对抗鲁棒性与信息几何

| 序号 | 题目 | 关键贡献 |
|------|------|----------|
| **3**（同上） | TDGIA | 展示注入节点即可显著削弱防御 GNN |
| **5**（同上） | CARTL | 通过 **非扩张微调** 与 **冻结 BN** 兼顾迁移学习与对抗鲁棒 |
| **8** | Adversarial Robustness via Fisher‑Rao Regularization (FIRE) | - 引入 **Fisher‑Rao 距离** 作为正则化项，直接度量 **自然 vs 对抗** 输出的几何差异<br>- 给出二分类、 多分类 **FRD** 的显式表达式，揭示其与 **KL、L2** 正则的联系<br>- 在 **线性‑Gaussian** 模型中证明可到达 **Pareto 前沿**，在 CIFAR‑10、SVHN 等数据集上 **提升 1%** 干净/鲁棒精度且 **训练时间下降 20%** |
| **18** | What can linearized neural networks actually say about generalization? | 系统实验比较 **真实深网** 与 **NTK 线性化** 在不同任务、数据规模、网络结构下的表现差异，指出 **网络在训练过程中的核演化** 是导致过拟合的关键因素，挑战 “深度网络一定优于其核近似” 的常规认知 |

> **通俗解释**：信息几何提供了一种 **“软硬兼施”** 的防御思路（FIRE），而实验表明 **并非所有深度网络都能超越其线性核近似**（论文 18），提醒研究者在追求鲁棒性时应关注 **模型的几何变化** 与 **训练动态**。

### 4. 可扩展高维统计模型与带约束的强化学习

| 序号 | 题目 | 创新点 | 适用场景 |
|------|------|--------|----------|
| **10** | SKIing on Simplices: Kernel Interpolation on the Permutohedral Lattice for Scalable Gaussian Processes | - 将 **SKI** 与 **permutohedral lattice** 结合，实现 **稀疏单纯形网格** 替代密集矩形格<br>- 在维度上实现 **指数级加速**（高维 >10）<br>- 提供 **CUDA** 实现，GPU 加速 | 大规模高维 **GP 回归/分类**（如图像、文本向量） |
| **7** | Markov Decision Processes with Long‑Term Average Constraints | - 对 **约束 MDP**（长期平均奖励+多约束成本）提出 **CMDP‑PSRL**（后验抽样）<br>- 在 **ergodic** MDP 上证明 **$\tilde O(\sqrt{T})$** 的累计奖励与约束违背 regret<br>- 首次在 **长期平均约束** 环境下获得 **$\sqrt{T}$** 级别上界 | 资源受限控制、网络调度等需同时满足成本约束的 RL 场景 |
| **19** | Model‑free Reinforcement Learning for Branching Markov Decision Processes | 将 **模型自由 RL**（如 Q‑学习）推广至 **分支 MDP**（每步可能产生多个子实体）<br>- 通过 **Monte Carlo** 采样实现 **策略评估**，无需显式模型 | 生物群体、复制系统等自然/工程分支过程 |
| **31** | A Deep Reinforcement Learning Approach to Marginalized Importance Sampling with the Successor Representation | 观察到 **MIS** 的密度比可由 **后继表示 (SR)** 直接得到，利用深度 RL 训练 SR 而避免复杂优化 | 高维 **Off‑policy 评估**（Atari、MuJoCo） |
| **32** | A Minimalist Approach to Offline Reinforcement Learning | 仅在 **在线 RL** 基础上加入 **行为克隆** 项与 *数据归一化*，即可匹配最先进离线 RL；训练时 **去除额外网络/生成模型**，runtime 减半 | **离线 RL** 场景（机器人、推荐系统） |

> **通俗解释**：**高维核方法**（Simplex‑GP）通过 “稀疏单纯形” 把本来 **指数级** 的计算量降到 **线性**，极大拓宽了 **Gaussian Process** 在实际工程中的可用范围。与此同时，**约束 RL** 与 **分支 MDP** 的理论进展提供了 **安全/可解释** 的决策框架，结合 **后继表示** 与 **行为克隆** 的简化离线 RL，则把复杂度降到几行代码即可实现。

### 5. 优化器调度与训练技术

| 序号 | 题目 | 主要思路 | 理论/实验 |
|------|------|----------|----------|
| **13** | A decreasing scaling transition scheme from Adam to SGD (DSTAdam) | 设计 **递减缩放** 参数，使 Adam 的学习率逐步过渡到 SGD 的 *恒定* 步长；在 **在线凸** 环境下提供
