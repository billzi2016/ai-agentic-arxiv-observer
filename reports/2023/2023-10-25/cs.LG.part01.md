# 2023-10-25 · cs.LG · Part 1/1

> 论文数：83 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑10‑25 cs.LG 每日研究动态报告**  
（共 83 篇论文，按照研究主题聚类，逐篇概述核心贡献、方法要点、实验与应用场景，并给出整体趋势与值得关注的方向）

---

## Ⅰ 热点方向概览

| 方向 | 代表性关键词 | 代表性工作（论文序号） |
|------|--------------|------------------------|
| **① 强化学习与策略优化** | Constrained Actor‑Critic、Model‑Predictive‑Control、TD‑MPC、Over‑the‑air Federated Policy Gradient、分布式多目标 RL、数字孪生辅助 UAV 训练、风险随机化的分布式 RL | 16、39、44、45、61、6、27、35 |
| **② 图神经网络（GNN）与动态图解释** | 动态 GNN、异构图、异质标签传播、图结构不确定性、因果图表征 | 2、18、19、21、37、36、55 |
| **③ 可解释性与模型解释稳健性** | 实例线性化、神经元解释鲁棒性、Self‑Attributing Neural Network、模型水印、因果解释、代码摘要解释 | 5、12、9、23、31、8 |
| **④ 域不变学习与 OOD 泛化** | Bayesian Domain‑Invariant Learning、Variant Parameters for Invariant Learning、Posterior Generalization、DomainBed | 3、20、41 |
| **⑤ 自监督与跨模态学习** | MAE、Meta‑MAE、模态无关 SSL、Mask‑Reconstruction、Transformer Hawkes、Score‑Matching Pseudolikelihood | 10、14、13、22 |
| **⑥ 生成模型、概率建模与不确定性量化** | SMASH、SMURF‑THP、Free‑Form Flows、Probabilistic Integral Circuits、Stochastic Latent Transformer、Diffusion Denoised Smoothing | 7、14、42、72、54、56 |
| **⑦ 大模型训练、压缩与工具化** | RedCoast、QMoE、Meta‑MAE、TD‑MPC2、LLM 对齐、Prompt Optimization、模型水印 | 15、58、65、61、53、23 |
| **⑧ 数据治理、合成数据与安全** | Crowd‑Certain、Synthetic Test Data、AI Hazard Management、隐私‑RL、模型提取防御、标签噪声恢复 | 4、33、52、69、13、37 |
| **⑨ 物理系统建模与神经微分方程** | Universal Differential Equations、Neural ODE Processes、Time‑stepping NN、Stochastic Partial Differential Equations | 24、28、45、54、57、60 |
| **⑩ 基准、工具与测评** | RDBench、EventDetector‑TS、Cluster‑by‑1D‑Proj、DECWA、FlatMatch、FAIR‑评估 | 30、26、55、36、22、33 |

> **总体趋势**：  
> 1. **跨模态/模态无关自监督** 正在从视觉/语言单一模态扩展到图、时空点过程和物理模拟等，Meta‑MAE、MetaMAE‑2 等工作展示了元学习与MAE 结合的强大潜力。  
> 2. **可解释性与稳健性** 不再局限于事后特征归因，而是深入到模型内部结构（如实例线性化、神经元解释鲁棒性）以及系统层面的防护（模型水印、提取防御）。  
> 3. **大模型训练的系统化** 由 RedCoast、QMoE、TD‑MPC2 等提供“一键并行”或“低比特压缩”，显著降低了硬件门槛。  
> 4. **不确定性量化** 与 **分布式 RL** 的结合（如 SMASH、SMURF‑THP、Over‑the‑air Federated Policy Gradient）表明，工业级部署正把 **可信** 与 **高效通信** 视为同等重要。  
> 5. **数据治理** 通过合成测试、AI‑Hazard Management、隐私‑RL 等手段，形成从 **收集 → 训练 → 部署 → 监控** 的全链路安全闭环。

---

## Ⅱ 代表性工作与创新方法（按方向展开）

### 1️⃣ 强化学习与策略优化  

| # | 题目 | 核心贡献 | 方法亮点 | 实验/应用 |
|---|------|----------|----------|-----------|
| **16** | **Finite‑Time Analysis of Three‑Timescale Constrained Actor‑Critic and Constrained Natural Actor‑Critic Algorithms** | 首次在 **非 i.i.d.**（马尔科夫）环境下给出约束 MDP 的 **非渐近收敛率**（\(\tilde{O}(\epsilon^{-2.5})\)）。 | 三层时间尺度：actor、critic、拉格朗日乘子同步更新；兼容函数逼近。 | 在 **Safety‑Gym** 三个环境中验证首个理论样本复杂度与实际收敛一致。 |
| **39** | **Over‑the‑air Federated Policy Gradient** | 将 **模拟空中聚合** 与 **策略梯度** 结合，提出一次性模拟广播‑聚合框架。 | 噪声/信道失真分析 → 递推误差上界；给出通信/采样复杂度公式。 | 仿真展示在噪声信道下仍能收敛到 \(\epsilon\)‑stationary 点。 |
| **44** | **Model predictive control‑based value estimation for efficient reinforcement learning** | 用 **数据驱动 MPC** 为 RL 估算 **多步价值**，显著提升样本利用率。 | 基于 **学习的环境模型** 的多步预测 → 价值估计；结合经验回放缓冲区。 | 在经典控制基准及 **UAV 障碍规避** 任务上实现更快收敛、降低记忆需求。 |
| **61** | **TD‑MPC2: Scalable, Robust World Models for Continuous Control** | 在 **TD‑MPC** 基础上推进 **模型规模**（317 M 参数）与 **稳健性**，一次性超参即在 104 项任务上达到 SOTA。 | **隐式世界模型**（无解码器）+ **局部轨迹优化**；统一的 **单一超参** 设置。 | 在 **Atari、DeepMind‑Control** 等四大领域实验验证。 |
| **6** | **Imperfect Digital Twin Assisted Low Cost Reinforcement Training for Multi‑UAV Networks** | 引入 **不完美数字孪生**（DT）并混合真实/虚拟 UAV，显著削减能耗与硬件成本。 | 两级 NN（无监督 + RL）协同决定 **虚拟 UAV 数量** 与 **DT 构建成本** 的权衡。 | 仿真显示在保持训练性能的前提下，成本下降超过 70%。 |
| **27** | **Hyperparameter Optimization for Multi‑Objective Reinforcement Learning** | 首次系统化 **MORL** 超参搜索问题，提出 **两阶段** 方法（问题形式化 + 经验验证）。 | 基于 **Pareto 前沿** 的搜索空间划分；在 **MO‑MountainCar** 等环境上展示显著提升。 | 给出开启 MORL 超参自动调优的基准。 |
| **35** | **Pitfall of Optimism: Distributional Reinforcement Learning by Randomizing Risk Criterion** | 通过 **随机化风险准则** 替代单向乐观探索，避免 **探索偏差**。 | 构造 **扰动的分布式 Bellman 操作**；证明弱收敛性与最优性。 | 在 **Atari 55** 游戏中优于基准分布式 RL。 |
| **45** | **Achieving Constraints in Neural Networks: A Stochastic Augmented Lagrangian Approach** | 将 **约束正则化** 统一为 **随机增广拉格朗日** 框架，兼容 **硬约束**（可解释性）和 **软约束**（普通正则化）。 | 采用 **随机梯度** 估计拉格朗日乘子，动态调整罚项。 | 在 **MNIST、CIFAR‑10/100** 上提升准确率 + 约束满足度。 |
| **41** | **Performative Prediction: Past and Future** | 系统综述 **performative prediction**（模型影响数据分布）并提出 **自然均衡** 与 **学习‑引导** 双重视角。 | 将 **分布漂移** 看作 **模型-数据交互**，提出 **performative power** 度量。 | 为后续 **平台 steering** 与 **监管** 提供理论工具。 |

> **趋势点评**：  
> - **约束 RL**（16、45）与 **分布式协同**（39）正向 **安全/可控** 方向迈进。  
> - **数字孪生** 与 **模型预测控制**（6、44）说明 RL 正在与工业仿真深度融合，降低真实环境采样成本。  
> - **风险随机化**（35）和 **分布式价值估计**（44）显示 **不确定性管理** 成为提升 RL 稳健性的关键技术。

---

### 2️⃣ 图学习、动态图与异常检测  

| # | 题目 | 核心贡献 | 方法亮点 | 实验/应用 |
|---|------|----------|----------|-----------|
| **2** | **A Causal Disentangled Multi‑Granularity Graph Classification Method** | 引入 **因果解耦** 的 **多粒度** 表征（CDM‑GNN），区分 **关键子结构** 与 **偏差部分**，实现可解释的图分类。 | 通过 **因果图** 与 **粒度划分** 对子结构进行分离；提供 **可解释性可视化**。 | 在 **MUTAG、PTC、IMDM‑M** 上超越 GCN、GAT、ASAPool 等 6 种基准。 |
| **18** | **DyExplainer: Explainable Dynamic Graph Neural Networks** | 第一次系统化 **动态图 GNN** 解释框架，采用 **稀疏注意力 + 对比学习** 保证 **结构一致性** 与 **时间连续性**。 | 动态 GNN 主干 + **缓冲区实时更新**；对**结构‑时间**双维度进行解释。 | 在 **link prediction** 任务上提升解释可信度并提升预测精度。 |
| **19** | **GADY: Unsupervised Anomaly Detection on Dynamic Graphs** | 首创 **连续动态图模型** + **GAN‑生成负样本** 进行 **无监督异常检测**。 | 消息传递 + 位置特征 → 边嵌入；生成器专门学习 **多样化负交互**。 | 在三大真实动态图数据集上显著超越最先进方法。 |
| **21** | **Graph Neural Networks with a Distribution of Parametrized Graphs** | 将 **潜在图分布** 引入 GNN，采用 **EM‑MCMC** 进行 **多图采样** 与 **参数估计**。 | 通过 **PAC‑Bayes** 理论约束生成的图分布；提升 **节点分类** 与 **化学回归**。 |
| **37** | **Resurrecting Label Propagation for Graphs with Heterophily and Label Noise** | 解决 **异质图 + 标签噪声** 场景，提出 **R²LP**：重建图 → 拉普拉斯平滑 → 迭代高置信标签。 | 图结构 **重构** 提升同质性；使用 **自举标签传播** 。 | 在 10 种异质/噪声图上击败 10 种基线。 |
| **36** | **DECWA : Density‑Based Clustering using Wasserstein Distance** | 将 **Wasserstein 距离** 用于 **子簇密度对齐**，实现对低密度、相似密度和高维数据的聚类。 | 先算 **距离 pdf** 再基于 **W
