# 2023-02-03 · cs.LG · Part 1/1

> 论文数：75 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑02‑03 cs.LG 当日研究动态报告  

**报告概览**  
本报告基于 2023‑02‑03 当天 cs.LG 类别下收录的 75 篇论文（标题+摘要），对当日学术热点、代表性工作、技术创新点以及值得关注的趋势进行了系统梳理。所有阐述严格依据摘要原文，未加入任何未出现的推测或猜想，专有名词、模型名称、数据集名称均保留原英文拼写。报告面向 **科研工作者** 与 **非专业读者**，在保持信息密度的同时提供科普式解释。

---

## 1. 热点方向概览  

| 方向 | 涉及篇数 | 主要研究问题 |
|------|----------|--------------|
| **强化学习 / 在线决策（RL、Bandits、MDP）** | 14 | 学习优化器在 RL 中的可迁移性、延迟反馈的转换框架、GP‑UCB 与 RGP‑UCB 的 regret 分析、偏好式贝叶斯优化、伪范数逼近框架、离线策略校正、两阶段约束 Actor‑Critic、预算调度、分布式约束 RL、策略梯度样本复杂度、预算调度单样本理论等。 |
| **图神经网络（GNN）及其变体** | 7 | 大规模 GNN 的 Lazy Propagation、Ordered GNN 兼顾异质图与防过平滑、层级因果发现与根因定位（REASON）、自监督 RAN 变化检测、垂直联邦 GAN（VT‑GAN）中使用 GNN、图神经网络在冲突组合优化中的争议回复、基于层次结构的因果发现。 |
| **自监督/预训练跨模态学习** | 5 | 声学特征自监督 SPADE、线性相对位置编码的 FourierLearner‑Transformers、Transformer‑自监督 RAN 变化检测、NFT 价格预测的 MERLIN（视觉+文本+GNN）以及自监督音频 disentanglement。 |
| **联邦学习与隐私/安全** | 7 | 垂直联邦学习综述（VFL）、个性化联邦学习对后门攻击的鲁棒性、VT‑GAN 在 VFL 场景下的生成、PyGlove 代码补丁共享、LaMPP 将大语言模型用作感知/行动先验、从鲁棒性到隐私的转换、以及针对 DNS 检测的机器学习加强。 |
| **能效/硬件感知模型** | 4 | Spiking Synaptic Penalty（SNN 能耗正则化）、DynaMIX 动态混合精度模型、PET 检测器时间分辨率提升、Byzantine ML 在数据异构下的最优性。 |
| **物理信息神经网络（PINN）与变分/能量方法** | 5 | LSA‑PINN 的边界连通损失、Deep Complementary Energy Method (DCEM)、Physics‑Informed LSTM (PI‑LSTM) 用于混沌系统、PINN 双目标优化、以及针对固体力学的能量最小化。 |
| **域泛化 / 迁移学习 / 公平性** | 6 | 基于大规模预训练模型的域风险最小化、预测公平性干预框架、层变分分析解释域适配、重新平衡子域对齐、群体公平的非单调子模最大化、以及基于分布鲁棒的预测公平性实现。 |
| **生成模型、扩散与流** | 4 | GFlowNet 局部信用与不完整轨迹、AdaptDiffuser 自演化扩散规划、固定动能神经哈密顿流（NHF）以及用于概率预测的条件可逆神经网络（cINN）。 |
| **优化与超参数搜索** | 4 | Lipschitz‑Bandit 超参数搜索（BLiE）、残差‑记忆（ResMem）显式记忆提升泛化、约束双层优化梯度近似、以及乘子自助探索（MBE）在多臂赌博中的适用性。 |
| **应用驱动的跨学科研究** | 12 | 材料谱属性 Xtal2DoS、蛋白质设计 LM‑Design、NFT 价格预测 MERLIN、UAV 螺旋桨故障检测、司机压力检测特征筛选、强制劳动渔业检测、燃料电池预测、气候变化对关键基础设施的 NLP 分析、蛋白质与抗体设计、以及 DMA / CAE 领域的机器学习。 |

> **总体趋势**：  
> 1. **从理论到系统层面的闭环**——大量工作在强化学习、Bandit、GFlowNet、策略梯度等理论层面给出更紧的样本复杂度或 regret 上界，同时提供完整的工业级实验（如短视频推荐、供应链、PET、汽车自动驾驶等）。  
> 2. **跨模态与自监督** 正成为提升数据稀缺场景（有限故障样本、NFT、RAN）表现的关键手段。  
> 3. **隐私安全+联邦学习** 继续深化，尤其在 **垂直联邦** 场景下，生成式模型（VT‑GAN）和安全分析得到系统化。  
> 4. **能效与硬件感知** 的模型设计（SNN、混合精度、Byzantine 改进）显示出逐步从纯算法向实际部署的转变。  
> 5. **物理信息学习** 通过将变分原理、能量最小化、边界结构化 loss 与深度网络相结合，显著提高了 PDE/固体力学的数值精度。

下面对每一热点方向展开，分别说明代表性工作、技术亮点及实验验证。

---

## 2. 代表性工作与技术细节

### 2.1 强化学习 / 在线决策  

| 编号 | 题目 & 关键技术 | 核心贡献 | 任务场景 / 实验 |
|------|----------------|----------|-----------------|
| **[1]** *Learning to Optimize for Reinforcement Learning* | 提出 **pipeline training** 与新颖 **optimizer 结构**（具备更好归纳偏置） | 解决了 **agent‑gradient 分布非 i.i.d.** 与 **高偏差/方差** 两大障碍，使得从零学习 optimizer 能够在 **Brax** 环境的复杂任务上泛化。 | 仅在 toy RL 任务上元训练，却在未见的 Brax 环境中成功迁移。 |
| **[2]** *A Reduction‑based Framework for Sequential Decision Making with Delayed Feedback* | **多批次（multi‑batched）算法 → 延迟反馈算法** 的泛化框架 | 首次在 **函数近似** 场景下给出 **延迟反馈** 的严格样本复杂度，覆盖 bandits、tabular MDP、Markov Games。 | 通过插入不同多批次算法，展示在延迟环境下的 **匹配或改进** 现有结果。 |
| **[8]** *Randomized Gaussian Process Upper Confidence Bound* | 引入 **Gamma / 两参数指数分布** 对 **β** 参数进行随机化，提出 **IRGP‑UCB** | 在 **贝叶斯 regret** 上得到 **更紧的上界**，且 **无需随迭代增长 β**，避免后期过度探索。 | 系统实验验证了改进的收敛速度和累计 regret。 |
| **[9]** *Preferential Bayesian Optimization with Skew Gaussian Processes* | 分析 **skew GP** 后验的 **Gaussian Approximation** 与 **MCMC** 两条路径 | 通过 **Gibbs 采样** 与 **低方差 MC 估计** 改进 **MCMC** 的计算瓶颈，最终提出兼具 **高效** 与 **低样本复杂度** 的新算法。 | 在对决（duel）式偏好实验中显著提升了预测准确性。 |
| **[15]** *Multiplier Bootstrap‑based Exploration* | **MBE**：利用 **乘子自助** 对任何可加权损失的模型进行探索 | 在 **子‑高斯多臂赌博** 中提供 **实例相关** 与 **实例无关** 的最优 regret 上界。 | 通过合成与真实数据实验展示其通用性与自适应性。 |
| **[16]** *Optimality of Thompson Sampling with Noninformative Priors for Pareto Bandits* | 对 **Pareto**（双参数、重尾）带 **Jeffreys / reference prior** 的 **TS** 进行理论分析 | 证明 **某些概率匹配先验** 可实现 **最优 regret**，而 **Jeffreys/Reference** 需要 **截断** 才能达到下界。 | 通过实验验证截断后仍保持 **渐近最优**。 |
| **[33]** *Reward Gap Minimization (RGM)* | **双层优化**：上层纠正不完美奖励，下层 **悲观 RL** | 通过 **访遍分布匹配** 与 **对偶转化** 实现 **离线** 纠正，无需在线交互。 | 在多种 **不完美奖励** 场景下明显优于基线。 |
| **[36]** *Two‑Stage Constrained Actor‑Critic for Short Video Recommendation* | 将 **约束 MDP** 分解为 **辅助信号的独立策略** + **主策略** | 在 **短视频平台** 中同时优化 **累计观看时长** 与 **关注/分享等约束**，实现 **离线 + 在线** 双重增益。 | 实验显示在真实 Kuaishou 平台上显著提升用户留存。 |
| **[41]** *RLUR – Reinforcing User Retention* | **无限‑时域请求 MDP**，目标为 **最小化多轮会话间隔** | 设计 **RLUR** 解决用户留存长时延、偏差和不确定性问题，兼顾 **离线评估** 与 **线上 A/B**。 | 在 **Kuaishou** 实际部署后，DAU 与留存均大幅提升。 |
| **[42]** *Distributional Constrained Policy Optimization (DCPO)* | 将 **CPO** 与 **分布式 RL** 融合，使用 **离散分布** 表示回报/成本 | 在 **供应链** 多期优化中实现 **更快收敛** 与 **约束满足的可靠性**。 | 实验证实对比传统 CPO，收敛更稳、方差更低。 |
| **[43]** *Stochastic Policy Gradient – N‑PG‑IGT / (N)‑HARPG* | 设计 **Normalized PG** 与 **Hessian‑Aided Recursive PG** 两类算法 | 在 **Fisher‑non‑degenerate** 连续空间下，分别取得 **$\tilde O(\varepsilon^{-2.5})$** 与 **$\tilde O(\varepsilon^{-2})$** 的样本复杂度，且 **单轨**、**低内存**。 | 多任务实验验证收敛速度与实现简易性。 |
| **[66]** *Robust Budget Pacing with a Single Sample* | 只需 **每分布 1 个样本** 即可获得 **$\tilde O(\sqrt{T})$** regret | 大幅提升 **预算调度** 场景（秒拍卖）中样本效率，理论上接近信息上界。 | 与之前的 **$T\log T$** 样本需求相比，实验显示同等或更好性能。 |

**技术亮点**  
- **延迟反馈的 Reduction 框架**（[2]）提供统一视角，打开了 **函数近似** 下的延迟决策研究。  
- **随机化 confidence 参数**（[8]）与 **IRGP‑UCB** 的两参数指数分布，使 **贝叶斯 regret** 更紧且不随迭代增长。  
- **双层离线校正**（[33]）首次用 **奖励差距最小化** 解决不完美奖励问题，无需任何交互。  
- **两阶段约束 Actor‑Critic**（[36]）在实际工业推荐系统中首次实现 **多目标约束** 的有效平衡。  
- **单样本预算调度理论**（[66]）突破了对大量历史数据的依赖，具备直接工业落地潜力。  

---

### 2.2 图神经网络（GNN）  

| 编号 | 题目 & 创新点 | 贡献概述 | 任务 / 实验 |
|------|---------------|----------|-------------|
| **[7]** *LazyGNN* | **懒惰传播**：用 **浅层模型** 捕获长距离依赖，兼容采样加速 | 规避 **邻居爆炸**，实现 **大规模图** 上的 **高效推理** 与 **更好精度**。 | 在大规模基准（如 OGB）上展示 **显著加速 + 预测提升**。 |
| **[12]** *Ordered GNN* | **消息顺序化**：将不同跳数的消息映射到 **神经元块** 中，实现 **层级对齐** | 同时解决 **异质图（heterophily）** 与 **
