# 2021-03-29 · cs.LG · Part 1/1

> 论文数：39 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑03‑29 cs.LG 每日研究动态报告  

**数据来源**：本日 arXiv cs.LG 类别共 39 篇论文（标题+摘要）。报告严格依据摘要内容撰写，未做任何捏造或推断。所有模型、数据集、方法的英文名称均原样保留。

---

## 1. 当日热点方向概览  

| 方向 | 论文数量 | 代表性主题 |
|------|----------|------------|
| 多代理/多智能体强化学习（Multi‑agent RL） | 5 | 事件触发通信、奖励 shaping、业务资源分配、游戏测试、模型鲁棒性 |
| 对抗鲁棒性与安全（Adversarial robustness / OOD） | 5 | Lagrangian 对抗训练、FGSM 过拟合抑制、模型失配、OOD 检测、CPT‑驱动 RL |
| 图神经网络与结构化数据 | 5 | 随机连线 GNN、专家混合、邻域混合模型、集合生成（SetVAE）等 |
| 训练技巧、正则化、模型压缩 | 7 | Weight‑decay 机制剖析、固定分类器、Deep Compression、AutoML 操作搜索、RigL 可复现性 |
| 变分推断 / 贝叶斯方法 | 3 | 变分拒绝粒子滤波、Bayesian Attention Networks、Bayesian‑NN 近似 |
| 持续学习 / 增量学习 | 2 | 记忆表示的类增量学习、Distilled Replay |
| 生成模型与代理模型 | 3 | 游戏类 Surrogate、SetVAE、PLAN‑B 动作预测 |
| 基准/评测 & 统计学习理论 | 3 | Procgen Sample‑Efficiency 基准、OOD 检测评测、Hilbert Coreset 风险上界 |
| 其他（任务相关性学习、联邦学习等） | 5 | Taskonomy‑Driven 联邦学习、XD‑Operations、Score‑oriented loss、Parity learning in Shuffle 模型、Regular Polytope Networks |

可以看到 **多代理强化学习** 与 **对抗/安全鲁棒性** 仍是社区的两大热点；与此同时，**图神经网络的容量提升**（随机连线、混合专家）以及**训练/正则化机制的系统化剖析**（FixNorm、Regular Polytope）也获得了大量关注。  

以下章节对每个热点方向进行系统归纳与论文细分，随后提供 **代表性工作** 的深度解读以及 **趋势预测**。

---

## 2. 多代理强化学习（Multi‑agent RL）  

### 2.1 研究共性  

- **目标**：在多智能体协同任务中同时优化 **控制效果** 与 **通信开销**，或在稀疏奖励环境中提升学习效率。  
- **技术手段**：  
  - **事件触发（event‑triggered）** 机制用于决定何时更新通信信息（[1]）。  
  - **奖励 shaping** 通过潜在函数差值提供额外信号（[30]）。  
  - **模型鲁棒性** 通过历史轨迹 + POMDP 处理模型失配（[8]）。  
  - **业务场景**：资源调度的业务流程建模（[39]）。  
  - **自动化测试**：将 DRL 作为游戏测试的自学习探索器（[27]）。

- **评估方式**：多数论文使用 **数值仿真**（transport、gym、业务流程模拟）或 **公开 RL 基准**（Procgen、OpenAI Gym）评估 **任务成功率**、**通信/计算成本** 与 **鲁棒性**。

### 2.2 单篇论文要点  

| 论文 | 关键贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **[1] Deep reinforcement learning of event‑triggered communication and control for multi‑agent cooperative transport** | 将 **事件触发控制** 与 **深度确定性策略梯度（MADDPG）** 融合，实现通信时间的自适应决定。 | 1）反馈控制器输出通信输入；2）触发机制决定何时重新采样。 3）端到端训练。 | 在 **多机器人搬运** 仿真中实现 **性能‑通信** 的平衡。 |
| **[30] Shaping Advice in Deep Multi‑Agent Reinforcement Learning** | 提出 **Shaping Advice (SAM)**：用潜在函数差值产生的 **奖励 shaping**，仅在训练开始时指定一次，无需专家微调。 | 理论证明 **不影响原始策略收敛**；实验在 **Multi‑agent Particle World** 三个稀疏奖励任务上显著提升收敛速度与最终回报。 | 对比了 **稀疏奖励 alone** 与 **state‑of‑the‑art reward redistribution**。 |
| **[8] Robust Reinforcement Learning under model misspecification** | 采用 **历史轨迹 + POMDP** 统一建模训练/部署环境不匹配；增设 **对抗攻击生成器** 作为鲁棒训练的辅助。 | 1）利用 **部分可观测马尔可夫决策过程** 捕获模型误差；2）提出 **高效对抗攻击** 方法。 | 在 **四个 OpenAI Gym 环境** 中验证了鲁棒性提升。 |
| **[39] Deep Reinforcement Learning for Resource Allocation in Business Processes** | 为 **多业务流程** 设计 **资源共享** 的状态表示；使用 **Double DQN** 学习资源分配策略。 | 1）首次在业务流程层面构建 **多进程奖励**；2）配套 **仿真引擎** 生成大规模交互数据。 | 与两种业界常用调度策略对比，显著降低成本、提升效率。 |
| **[27] Augmenting Automated Game Testing with Deep Reinforcement Learning** | 将 **DRL** 融入 **游戏自动化测试**，通过自定义奖励探索 **未覆盖路径、隐藏漏洞**。 | 1）DRL 代理可自行 **探索/利用**；2）无需手工脚本，仅依赖 **奖励信号**。 | 在 **FPS** 与 **平台游戏** 上提升了测试覆盖率、发现新 bug。 |

### 2.3 趋势预测  

- **事件触发通信** 将成为多机器人系统降低带宽需求的核心技术，后续可能结合 **网络信息论** 设计更细粒度的触发准则。  
- **奖励 shaping 的一次性设定** 表明未来会出现 **可解释、可复用的 shaping 框架**，帮助非专家快速部署多代理系统。  
- **模型失配鲁棒性** 与 **对抗攻击生成** 的结合预示着 **安全强化学习** 将在工业部署前成为必备评估模块。  

---

## 3. 对抗鲁棒性与安全（Adversarial Robustness / OOD）  

### 3.1 研究共性  

- **核心问题**：提升模型在 **未见攻击**、**分布外（OOD）样本** 或 **梯度失配** 情形下的鲁棒性。  
- **方法脉络**：  
  - **损失函数改造**（Lagrangian AT、Score‑oriented loss）。  
  - **梯度抑制**（ZeroGrad）。  
  - **检测器/监督器**（OOD 检测实验）。  
  - **人类偏好建模**（CPT‑based RL）。  

### 3.2 单篇论文要点  

| 论文 | 关键贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **[9] Lagrangian Objective Function Leads to Improved Unforeseen Attack Generalization in Adversarial Training** | 在 **AT** 中加入 **拉格朗日形式**：最小化扰动 $ℓ_p$ 范数、最大化分类损失。 | 1）显式优化 **攻击一般化**；2）对比显示 **CIFAR‑10** 上 **+5.9%**、**ImageNet‑100** 上 **+3.2%** 未见攻击的稳健准确率；3）攻击生成更快。 | 与多种 SOTA AT 方法对比。 |
| **[12] ZeroGrad : Mitigating and Explaining Catastrophic Overfitting in FGSM Adversarial Training** | 通过 **零化小梯度元素** 防止 **FGSM** 训练的 **灾难性过拟合**。 | 简单、计算成本低；理论上指出 **输入梯度幅值** 与过拟合的因果关系。 | 在多数据集上实现与 **PGD‑AT** 相媲美的鲁棒性能。 |
| **[17] Performance Analysis of Out‑of‑Distribution Detection on Various Trained Neural Networks** | 对 **两类 OOD 监督器** 在 **不同 DNN 训练质量** 下的检测效果进行系统评估。 | 1）分析 **监督器随训练轮数的表现变化**；2）发现 **训练质量提升 → OOD 检测提升**。 | 使用 **CIFAR‑10/100、ImageNet** 等常见网络。 |
| **[38] Reinforcement Learning Beyond Expectation** | 引入 **Cumulative Prospect Theory (CPT)** 价值函数，使 RL 代理的行为更贴合人类对 **收益/损失非对称感知**。 | 1）定义 **CPT‑value**；2）提供 **动态规划** 与 **Monte‑Carlo** 两种求解算法；3）在 **避障** 任务上展示更符合人类偏好。 | 与传统期望优化基线对比，行为更“人性化”。 |
| **[14] Score‑oriented loss (SOL) functions** | 在 **二分类** 中直接把 **混淆矩阵概率分布** 作为 **损失函数**，实现 **先验最大化目标评分**。 | 通过 **概率化混淆矩阵** 直接驱动 **skill score**（如 F1、MCC）提升。 | 在 **两个天气预报实验** 中验证。 |

### 3.3 趋势预测  

- **攻击一般化** 与 **梯度抑制** 两条路线将继续并行发展，未来可能出现 **统一的鲁棒性正则**，兼顾既能阻止 FGSM 过拟合又能提升针对未知攻击的泛化。  
- **人类决策模型（CPT）** 的引入表明 **安全 RL** 不再仅关注期望收益，而是将 **风险感知、损失厌恶** 机制内嵌到学习目标中。  
- **OOD 检测** 与 **训练质量** 的强关联提示，提升 **数据增强、正则化** 将间接提升安全性，未来或出现 **“一站式鲁棒训练平台”**。  

---

## 4. 图神经网络与结构化数据的容量提升  

### 4.1 研究共性  

- **核心难题**：深层 GNN 随层数增加往往出现 **过平滑（oversmoothing）**、**表达力受限**。  
- **创新思路**：  
  - **随机连线（Randomly‑wired）** 代替传统层叠，以 **路径集合** 形成多尺度感受野（[15]）。  
  - **专家混合（Mixture of Experts）** 按 **标签分布** 自动划分子数据子集，分别训练专用 GNN（[19]）。  
  - **邻域混合模型（Neighbor Mixture Model, NMM）** 用 **线性时间** 采样与边缘贝叶斯推断捕捉邻居标签相关性（[34]）。  
  - **集合生成（SetVAE）** 采用 **层次变分自编码** 与 **注意力分区** 处理 **点云** 等 **集合结构**（[18]）。  

### 4.2 单篇论文要点  

| 论文 | 关键贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **[15] RAN‑GNNs: breaking the capacity limits of graph neural networks** | 证明 **随机连线**（随机图拓扑）比堆叠更多层更能提升 **网络容量**。 | 1）随机有向图视作 **路径集合**；2）每条路径可调宽窄；3）兼容多种 **图卷积**（GCN、GAT 等）。 | 在 **四大图基准**（OGB、TU datasets）上超越深层 GNN，且显著提升 **鲁棒性**。 |
| **[19] Graph Classification by Mixture of Diverse Experts** | 引入 **GraphDIVE**：使用 **门控网络** 将不平衡图数据划分至多个 **专家 GNN**。 | 1）把 **类不平衡** 转化为 **子任务划分**；2）每个专家只需学习 **局部分布**；3）采用 **max‑flow/min‑cut** 训练加速。 | 在 **真实不平衡图分类** 数据集上显著提升 **宏观 F1**。 |
| **[34] Modeling Graph Node Correlations with Neighbor Mixture Models** | 设计 **NMM**：在局部邻域内混合 **标签分布**，实现 **线性时间** 采样与 **边缘概率** 评估。 | 1）对比 **Markov Random Field**，计算更高效；2）使用 **G
