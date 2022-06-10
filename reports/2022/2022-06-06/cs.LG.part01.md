# 2022-06-06 · cs.LG · Part 1/1

> 论文数：61 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑06‑06 cs.LG 每日研究动态报告  

**全文采用中文撰写，专有名词、模型、数据集、方法名称坚持原文英文，确保信息完整且不出现捏造或推断。**  

---

## 一、当日热点研究方向概览  

| 序号 | 方向 | 代表性论文（标题） |
|------|------|-------------------|
| ① | **交互式决策与强化学习（理论与算法）** | 1. *Asymptotic Instance‑Optimal Algorithms for Interactive Decision Making*  \| 4. *Markovian Interference in Experiments* \| 5. *Adaptive Rollout Length for Model‑Based RL Using Model‑Free Deep RL* \| 6. *Efficient Minimax Optimal Global Optimization of Lipschitz Continuous Multivariate Functions* \| 16. *Learning to Control under Time‑Varying Environment* \| 32. *Provably Efficient Risk‑Sensitive Reinforcement Learning: Iterated CVaR and Worst Path* \| 45. *RORL: Robust Offline Reinforcement Learning via Conservative Smoothing* \| 46. *Collaborative Linear Bandits with Adversarial Agents* |
| ② | **联邦学习、个性化与隐私/公平/鲁棒** | 14. *Virtual Homogeneity Learning* \| 15. *An Optimal Transport Approach to Personalized Federated Learning* \| 18. *Certified Robustness in Federated Learning* \| 22. *Generalized Federated Learning via Sharpness Aware Minimization* \| 21. *Individual Privacy Accounting for Differentially Private SGD* \| 23. *Policy Optimization for Markov Games*（多智能体 RL） |
| ③ | **图神经网络 & 图结构处理** | 7. *Restructuring Graph for Higher Homophily via Adaptive Spectral Clustering* \| 9. *A Simple yet Effective Method for Graph Classification* \| 44. *Mixed Graph Contrastive Network for Semi‑Supervised Node Classification* \| 47. *A Bird’s‑Eye Tutorial of Graph Attention Architectures* \| 35. *Robust and Fast Data‑Driven Power System State Estimator Using Graph Neural Networks* \| 50. *Graph Rationalization with Environment‑based Augmentations* |
| ④ | **自监督学习、跨模态 & 时序数据** | 3. *Beyond Just Vision: A Review on Self‑Supervised Representation Learning on Multimodal and Temporal Data* |
| ⑤ | **超参数调优、迁移学习** | 17. *Transfer Learning based Search Space Design for Hyperparameter Tuning* \| 27. *TransBO: Hyperparameter Optimization via Two‑Phase Transfer Learning* |
| ⑥ | **对抗鲁棒性、快速对抗训练** | 10. *Fast Adversarial Training with Adaptive Step Size* \| 30. *Robust Adversarial Attacks Detection based on Explainable Deep Reinforcement Learning For UAV Guidance and Planning* |
| ⑦ | **可解释 AI、模型监控、可信 AI** | 11. *Towards Responsible AI for Financial Transactions* \| 40. *Improving Model Understanding and Trust with Counterfactual Explanations of Model Confidence* \| 49. *A Human‑Centric Take on Model Monitoring* |
| ⑧ | **工程优化、自动化设计** | 8. *Automated Circuit Sizing with Multi‑objective Optimization based on Differential Evolution and Bayesian Inference* \| 55. *Remember the Past: Distilling Datasets into Addressable Memories for Neural Networks* |
| ⑨ | **其他新颖方法** | 2. *Hashing Learning with Hyper‑Class Representation* \| 13. *Information‑theoretic Inducing Point Placement for High‑throughput Bayesian Optimisation* \| 20. *CROM: Continuous Reduced‑Order Modeling of PDEs Using Implicit Neural Representations* \| 36. *Global Mixup: Eliminating Ambiguity with Clustering* \| 54. *8‑bit Numerical Formats for Deep Neural Networks* \| 57. *Tight basis cycle representatives for persistent homology of large data sets* 等。  

下面分别对每一方向进行细致归纳，并列出各篇论文的核心贡献、方法特点、实验场景及创新点。

---

## 二、交互式决策与强化学习（理论与算法）  

### 1. 共性趋势  
- **从最坏情形（minimax）转向实例依赖/风险感知**：多篇工作（[1]、[4]、[16]、[32]）致力于 **instance‑optimal**、**risk‑sensitive** 或 **time‑varying** 环境下的 regret 最小化，强调在“易实例”上取得更低的 regret，而不是仅关注最难实例的上界。  
- **算法设计与理论分析同步**：几乎所有论文都给出 **上界/下界匹配的理论保证**（如 [1] 的 $\mathcal{C}(f)\ln n$、[6] 的 minimax 平均 regret、[46] 的 $\tilde O(\alpha+1/\sqrt M)\sqrt{dT}$），并在 **经典基准（Bandits、RL、MAB）** 上进行充分实验。  
- **元学习/自适应超参数**：在模型基 RL 中，[5] 把 **rollout 长度** 看作元层决策问题，用 **model‑free deep RL** 动态调节；[45] 用 **conservative smoothing** 同时兼顾保守性与鲁棒性。  

### 2. 代表性论文细节  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|------|----------|----------|-----------|
| **[1]** | *Asymptotic Instance‑Optimal Algorithms for Interactive Decision Making* | 第一个在 **一般交互式决策**（决策数有限）下实现 **渐近实例最优** 的算法；给出复杂度函数 $\mathcal C(f)$，解释为“检测实例 $f$ 与其他实例的最小代价”。 | 通过 **主动数据采集+假设检验** 计算最经济的决策；统一回收多臂强盗、线性强盗等已有上界。 | 在多臂强盗、线性强盗、强化学习等具体问题上演示恢复经典 gap‑dependent bound 并超越[Xu 2021]。 |
| **[4]** | *Markovian Interference in Experiments* | Formalize **Markovian interference**（干预对其他单元产生约束性影响）为 **policy evaluation** 问题；提出 **Differences‑In‑Q (DQ) estimator**，在方差上指数级优于 off‑policy 估计。 | DQ 为 **on‑policy**，偏差为二阶，展示了 **bias‑variance 交易**；三项独立的 RL 理论技巧（价值差分、偏差控制、方差削减）均有新意。 | 城市规模 **叫车平台** 模拟实验验证。 |
| **[5]** | *Adaptive Rollout Length for Model‑Based RL Using Model‑Free Deep RL* | 将 **rollout 长度** 视为 **元‑level 序列决策问题**；使用 **model‑free deep RL** 动态调节以最大化最终策略质量。 | 在每步依据 **模型误差** 与 **剩余交互预算** 进行决策；对比传统固定‑length heuristic，显著提升样本效率。 | 两个公开 RL 环境（如 `CartPole`、`LunarLander`）实验。 |
| **[6]** | *Efficient Minimax Optimal Global Optimization of Lipschitz Continuous Multivariate Functions* | 提出 **平均 regret** 评价标准并给出 **minimax optimal** 复杂度 $O(L\sqrt n T^{-1/n})$；避免了 Piyavskii‑Shubert 的下界构造，提高计算效率。 | 使用 **预定义查询规则** 替代下界代理，提升查询速度。 | 多维 $L$‑Lipschitz 函数优化实验，展示与理论匹配。 |
| **[16]** | *Learning to Control under Time‑Varying Environment* | 首个 **可计算的** 在线控制算法针对 **线性时变 (LTV) 系统**；实现 **$O(T^{2/3})$** 子线性 regret，突破此前非参数 $O(T^{1/2})$ 速率。 | 基于 **乐观置信区间 (OFU)**，并提供 **重启（R‑OFU）** 与 **滑动窗口（SW‑OFU）** 两种适配非平稳性的机制。 | 合成 LTV 系统数值实验。 |
| **[32]** | *Provably Efficient Risk‑Sensitive Reinforcement Learning: Iterated CVaR and Worst Path* | 引入 **Iterated CVaR RL**（每一步最大化 CVaR）并给出 **Regret‑Minimization** 与 **Best‑Policy Identification** 的上/下界。提出 **ICVaR‑RM** 与 **ICVaR‑BPI** 两个算法。 | 关键技术：**CVaR 变化界** 与 **扭曲访问分布** 的 regret 分解；在 **Worst Path RL** 中实现 **常数上下界**。 | 典型风险敏感任务（如自动驾驶‑安全）模拟。 |
| **[45]** | *RORL: Robust Offline Reinforcement Learning via Conservative Smoothing* | 在 **离线 RL** 中加入 **Conservative Smoothing**，在保持保守性的同时提升 **对观测噪声/对抗扰动的鲁棒性**。 | 对 **策略** 与 **价值函数** 在数据集附近加入正则化；理论上得到比线性 MDP 最新工作更紧的 **suboptimality bound**。 | D4RL 基准及对抗观测扰动实验。 |
| **[46]** | *Collaborative Linear Bandits with Adversarial Agents* | 系统分析 **协作线性强盗** 场景中 **部分恶意客户端** 的影响，给出 **$\tilde O(\alpha+1/\sqrt M)\sqrt{dT}$** 的近似最优上界并证明匹配下界。 | 通过 **鲁棒置信区间** 抵御恶意攻击；进一步扩展到 **广义线性** 与 **上下文带时变特征** 的情形。 | 合成线性强盗实验，展示协作收益与对抗容忍度。 |

### 3. 小结  
- **理论驱动**：大多数工作在 **regret**、**sample complexity**、**安全/风险准则** 上提供 **可证明的最优/次优界**。  
- **实践可行**：通过 **元学习**、**自适应窗口**、**对抗鲁棒正则** 等技巧，使算法在真实 RL 环境或大规模实验平台（如城市叫车模拟）中表现出显著优势。  
- **趋势**：**从最坏情形转向实例/风险感知** 成为强化学习理论的主流发展方向；**元层决策**（如自适应 rollout、协作/防御机制）逐渐成为实现高效学习的关键手段。

---

## 三、联邦学习、个性化与隐私/公平/鲁棒  

### 1. 共性趋势  
- **“虚拟同质” 与 **数据分布对齐**：[14] 用 **全局噪声生成的虚拟同质数据集** 来校正客户端特征，首次把 **虚拟数据** 作为消除**数据异质性**的手段。  
- **Optimal Transport 为个性化提供统一框架**：[15] 将 **多边际 OT** 扩展到 **Federated** 场景，实现 **样本对齐 + 预测模型** 的联合学习。  
- **Sharpness Aware 与平滑**： [22] 将 **Sharpness Aware Minimization (SAM)** 引入本地优化，以降低 **全局模型进入尖锐谷** 的风险；[45] 通过 **Conservative Smoothing** 兼顾离线 RL 的鲁棒性。  
- **隐私保护从全局统一到** **个体级别**：[21] 提出 **output‑specific $(\varepsilon,\delta)$‑DP**，量化每条样本的真实隐私消耗；实验显示 **低性能样本** 常伴随 **更弱隐私**。  

### 2. 论文细节  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|------|----------|----------|-----------|
| **[14]** | *Virtual Homogeneity Learning* | 首创 **Virtual Homogeneity Learning (VHL)**：在 FL 中引入 **不含私密信息且可分离的虚拟同质数据集**，直接校正数据异质导致的 client drift。 | 虚拟数据从 **共享噪声** 生成，满足两个条件：无私密信息、可分离；理论上证明 **泛化误差** 与自然分布等价。 | 在 CIFAR‑10、EMNIST 等数据集上展示 **收敛速度提升 2‑3 倍** 与 **更好的一般化**。 |
| **[15]** | *An Optimal Transport Approach to Personalized Federated Learning* | 将 **Optimal Transport (OT)** 引入 **个人化 FL**：学习多边际 OT 映射把各客户端分布 transport 到 **公共分布**，并在此基础上训练预测模型。 | 将 **多边际 OT** 形式化为 **min‑max** 优化，给出 **泛化/优化界**；实现 **分布对齐 + 任务适配**。 | 在 FEMNIST、 Shakespeare 等非 i.i.d. 数据上对比 FedAvg、pFedMe，表现出 **更高的个体准确率**。 |
| **[18]** | *Certified Robustness in Federated Learning* | 将 **随机平滑 (Randomized Smoothing)** 与 **联邦平均** 结合，实现 **可验证的对抗鲁棒性**；系统评估 **全局模型** 与 **个性化模型** 的鲁棒性差异。 | 证明 **FedAvg** 可在 **全局模型** 中获得更高的 **certified robustness**；进一步分析 **个人化** 对鲁棒性的正向提升。 | 在 CIFAR‑10、CIFAR‑100 上的 **$_\ell_2$** 证书实验。 |
| **[21]** | *Individual Privacy Accounting for Differentially Private SGD* | 引入 **output‑specific $(\varepsilon,\delta)$‑DP**，对每条样本的隐私消耗进行 **细粒度计数**；设计高效算法在多个数据集上评估。 | 发现 **训练损失** 与 **隐私消耗** 高度相关，**弱性能类别** 往往拥有 **更大 $\varepsilon$**。 | 在 CIFAR‑10、SVHN、Penn Treebank 上的实验。 |
| **[22]** | *Generalized Federated Learning via Sharpness Aware Minimization* | 将 **
