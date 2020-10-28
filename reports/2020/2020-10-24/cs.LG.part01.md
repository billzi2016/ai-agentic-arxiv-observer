# 2020-10-24 · cs.LG · Part 1/1

> 论文数：34 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑10‑24 cs.LG 研究动态报告**  
（共 34 篇论文，全文基于摘要，未做任何捏造）

---

## 一、热点概览

| 方向 | 关键关键词 | 代表性工作 |
|------|-----------|------------|
| **模型鲁棒性 / 校准** | Ensemble, Calibration, Adversarial Training, Weighted Min‑max Risk | PEP、ATRO、“Are Adversarial Examples Created Equal?” |
| **安全与隐私** | Model Extraction, Differential Privacy, Private Bayesian Optimisation, Submodular DP | Model Extraction Attacks on GNNs、Fed_UCB、Private Outsourced BO、DP Submodular Maximisation |
| **图神经网络 & 不确定性** | GNN, Uncertainty, Information Bottleneck, PDN, Road‑accident GNN | Uncertainty‑aware SSL, Graph Information Bottleneck、PDN、Road Accident GNN |
| **硬件友好 / 高效网络** | Shift‑Add, Stable ResNet, Adam‑Bandit, Efficient training | ShiftAddNet、Stable ResNet、Adam with Bandit Sampling |
| **强化学习 / 多臂老虎机** | Federated Bandit, Non‑stationary MDP, Exploration‑driven MB‑RL | Federated Bandit、OPT‑WLSVI、MOPE2、PPS |
| **元学习与优化理论** | Shapley value, Modeling‑Optimization trade‑off, Gradient‑descent inductive bias, Hierarchical SGD | Collaborative ML with Incentive‑aware Rewards、Modeling & Optimization Trade‑off、Inductive Bias of GD、Demystifying Hierarchical SGD |
| **概率模型 / 生成式学习** | Score Matching, Autoregressive, Bayesian Unlearning, Dataset Gradient Flow | Autoregressive Score Matching、Variational Bayesian Unlearning、Dataset Dynamics via Gradient Flows |
| **应用驱动** | 电力负荷、阿尔茨海默 MRI、视频预测、fMRI 跨站学习、道路安全、知识图谱负采样 | Recurrent Neural Load Forecast、DeepAtrophy、LagNetViP、Shared Space Transfer Learning、NSCaching |

> **总体趋势**：2020 年十月的机器学习研究呈现出**“安全‑效率‑可解释”**三位一体的特征。模型在提升性能的同时，更强调对 **隐私保护、对抗鲁棒、能耗降低** 的系统化考虑；在 **图结构数据** 与 **时序/物理建模** 上出现了新的信息论与物理约束方法；而 **元学习** 与 **分布式学习** 的理论分析进一步深化，为大规模、跨组织协同训练提供了数学保障。

---

## 二、模型鲁棒性与校准

### 1. PEP: Parameter Ensembling by Perturbation  
- **核心贡献**：在已训练好的网络参数上加入 **单一方差的高斯扰动**，形成参数级别的集成；方差通过在验证集上最大化 **log‑likelihood of the ensemble average**（记作 ℒ）来选取。  
- **实验发现**：ℒ 随方差先增后减，出现明显峰值，即 **“PEP 效应”**；在 ImageNet (ResNet/DenseNet/Inception) 上提升 **校准度** 且略微提升 **准确率**；在 MNIST、CIFAR‑10 上还能用 ℒ 的峰值来评估 **过拟合程度**。  
- **意义**：无需额外训练或网络结构改动，即可获得 **更好校准** 与 **轻微精度提升**，为后续的模型可信度评估提供工具。

### 2. ATRO: Adversarial Training with a Rejection Option  
- **核心贡献**：在标准对抗训练目标上加入 **拒绝函数**，使模型在 **置信度不足** 时主动 abstain，降低错误决策风险。  
- **理论与实验**：使用 **最大 hinge 损失** 的代理函数，得到 **线性模型的一般化误差界**；在多种数据集和模型上验证，ATRO 在对抗样本上保持高准确率，同时能够 **自动识别并拒绝** 高风险样本。

### 3. 加权最小最大风险 (Weighted Min‑max Risk)  
- **核心贡献**：针对 **非均匀攻击**（攻击者更关注易受攻击样本）提出 **可学习的权重**，在对抗训练的风险函数中加入 **重要性权重**。  
- **实验结果**：在 CIFAR‑10/100 等基准上，对 **非均匀攻击** 的鲁棒性提升显著，而对 **均匀攻击** 的表现几乎不受影响，证明 **兼容性**。

> **趋势解读**：从单纯提高准确率向 **“可靠‑可解释”** 转变，集合 **校准**、**拒绝机制** 与 **攻击分布感知** 三大方向，构建更适用于安全关键场景的模型。

---

## 三、安全与隐私保护

| 论文 | 攻击/防御目标 | 方法要点 | 关键实验/结果 |
|------|--------------|----------|---------------|
| **Model Extraction Attacks on Graph Neural Networks** | 攻击者复制 **GNN**（包含拓扑与特征） | 7 类威胁模型（基于攻击者拥有的节点属性、邻接信息等）→对应的 **提取算法** | 在三真实数据集上实现 **84‑89%** 的输入输出一致性 |
| **Federated Bandit / Gossip_UCB & Fed_UCB** | 在 **分布式多臂老虎机** 场景下保护本地观测 | Gossip（邻居信息交换）+ UCB；Fed_UCB 通过 **ε‑差分隐私噪声** | Regret 上界 **O(poly(N,M)·log T)**（无隐私）→**O(poly/ε·log^{2.5} T)**（带隐私） |
| **Private Outsourced Bayesian Optimization (PO‑GP‑UCB)** | 数据拥有方（如医院）在外包 BO 时的隐私 | **随机投影** 保持距离，同时隐藏原始特征；在 GP‑UCB 框架上加入投影 | 实验显示 **Regret 与非隐私 GP‑UCB 相近**，可在真实医疗数据上使用 |
| **Differentially Private Online Submodular Maximization** | 在线子模函数最大化的 **ε‑DP** 需求 | 采用 **k 个有序专家** 学习边际增量；对专家间信息泄漏进行新隐私分析 | 全信息情形 regret **O(k²·log|U|·√(T)/ε)**；bandit 情形给出 **O(k³·T^{2/3}/ε)** 上界 |
| **Variational Bayesian Unlearning** | “忘记”被删除的训练样本 | 通过 **KL 最小化** 将 **近似后验** 与 **完整数据后验** 对齐；提出 **两种 VI‑trick** 加速 | 在稀疏 GP 与逻辑回归上验证，能够在不完全重新训练的情况下 **快速消除** 某些数据对模型的影响 |

> **总体观察**：  
> - **图结构模型**（GNN）首次被系统性 **模型提取**，显示出 **图数据隐私**的薄弱环节。  
> - **分布式学习**（联邦、gossip）与 **差分隐私** 结合，提供 **可证明的 regret 上界**，说明 **算法理论与实际安全需求** 正在逐步统一。  
> - **随机投影** 与 **子模块化** 的隐私技术显示出 **与传统加噪方法不同的可扩展性**，适用于高维、在线场景。

---

## 四、图神经网络、信息论与不确定性

### 1. Uncertainty‑aware Semi‑Supervised Learning on Graph Data  
- **方法**：提出 **GKDE**（Graph‑based Kernel Dirichlet Estimation）从已标注节点收集证据，输出 **Dirichlet 分布** 用于节点级不确定性度量；区分 **vacuum**（缺乏证据）与 **dissonance**（冲突证据）两类不确定性。  
- **实验**：在 6 个真实网络上，**mis‑classification detection** 最佳使用 **dissonance**，**OOD detection** 最佳使用 **vacuum**；显著优于现有 GNN 方法。

### 2. Graph Information Bottleneck (GIB)  
- **理论**：将 **信息瓶颈（IB）** 原则扩展到 **图结构** 上，显式约束 **结构信息** 与 **特征信息** 的互信息。实现两种抽样方案（结构正则化）并构建 **GIB‑Cat**、**GIB‑Bern** 两个模型。  
- **实验**：对抗攻击下 **鲁棒性提升** 达 **31%**，超过最先进的图防御模型。

### 3. Pathfinder Discovery Networks (PDN)  
- **创新点**：在 **多层图注意力** 之外，引入 **可学习的边权聚合**（类似注意力，但通过 **多尺度混合层**），解决 **权重衰减**（diminishing weight）问题。  
- **性能**：在学术网络节点分类任务上取得 **竞争性** 或 **更好** 的准确率，且 **运行时与静态图模型相当**。

### 4. Road Accident Proneness Indicator Using GNN  
- **任务**：基于 **时间、天气、地点（TWL）** 14 维特征构建 **安全指数**，利用 **图神经网络** 将每个特征视作节点，捕捉非线性互依。  
- **结果**：与 Logistic Regression、普通前馈网络、LSTM 相比，最高 **准确率 65%**，验证了 **GNN 在时空‑环境特征融合** 中的优势。

> **总体解读**：  
> - **不确定性建模** 与 **信息瓶颈** 正在成为 **提升 GNN 鲁棒性** 的核心工具。  
> - **可解释的注意力/路径发现**（PDN）为 **图结构的可解释性** 提供了新方向。  
> - **实际行业案例**（道路安全）证明 **图模型已进入业务决策层面**。

---

## 五、硬件友好与高效网络

| 论文 | 方法亮点 | 能耗/性能 |
|------|----------|-----------|
| **ShiftAddNet** | 用 **bit‑shift + 加法** 替代卷积乘法；实现 **硬件‑感知的参数化**；提供 **训练与推理** 双向加速 | 在 FPGA 上 **降低 >80% 能耗**，准确率与标准 DNN **持平或更好** |
| **Stable ResNet** | 通过 **梯度稳态约束** 与 **无限深度表达能力** 的理论分析，构造 **Stable ResNet** 结构，防止梯度爆炸并保持表达力 | 适用于 **超深网络**，未给出具体数值实验，但提供 **理论保证** |
| **Adam with Bandit Sampling (Adambs)** | 在 Adam 中加入 **多臂老虎机采样**，依据样本对收敛的贡献动态调整 **mini‑batch 采样分布** | 理论收敛率提升为 **O(√(log n/T))**；实验显示 **更快收敛** |
| **Efficient, Simple and Automated Negative Sampling for Knowledge Graph Embedding (NSCaching)** | 通过 **缓存** 保存高梯度负样本，利用 **AutoML** 自动调度 **采样与更新策略**，等效于 GAN‑based 负采样但 **不增加模型复杂度** | 在多数 KG 嵌入基准上显著提升 **MRR/Hits@10**，并在 **skip‑gram** 上同样有效 |

> **趋势**：从 **乘法到移位加法**，以及 **优化器层面的自适应采样**，体现了 **低功耗、快速收敛** 为主的硬件–算法共同设计思路。  

---

## 六、强化学习、Bandit 与非平稳环境

### 1. Federated Bandit (Gossip_UCB & Fed_UCB)  
- **模型**：分布式 **Multi‑Armed Bandit**，代理仅能与邻居 **gossip** 交流； **Gossip_UCB** 结合 **Gossip** 与 **UCB**； **Fed_UCB** 在此基础加入 **ε‑DP** 噪声。  
- **理论**：Regret 上界 **O(poly(N,M)·log T)**（无隐私）以及 **O(poly(N,M)/ε·log^{2.5} T)**（带隐私），第二特征值 **λ₂** 控制网络收敛速度。

### 2. Efficient Learning in Non‑Stationary Linear MDPs (OPT‑WLSVI)  
- **任务**：在 **线性（低秩）MDP** 中，奖励与转移随时间 **慢速或突变**。  
- **算法**：**OPT‑WLSVI** 使用 **指数加权最小二乘值迭代**（忘记旧数据），实现 **\~O(d^{5/4} H² Δ^{1/4} K^{3/4})** regret。并指正了前人 **非平稳线性 bandit** 分析中的技术缺陷。

### 3. Planning with Exploration: MOPE2  
- **背景**：模型基强化学习的 **“Dynamics Bottleneck”**——更多交互数据不一定提升性能。  
- **核心**：提出 **MOPE2**（Model‑based Progressive Entropy‑based Exploration），在模型学习过程中 **最大化信息熵**，提升对未知动态的探索。  
- **实验**：在多项连续控制基准（如 MuJoCo）上显著 **提升样本效率**，克服了传统 MBRL 的瓶颈。

### 4. Improving Exploration of D‑RL via Planning for Policy Search (PPS)  
- **方法**：在 **离线** 阶段使用 **动力学规划器** 产生多样化轨迹，随后 **离线学习** 策略，避免纯本地梯度搜索的局部最小。  
- **结果**：相较于主流 D‑RL（如 SAC、TD3），在 **under‑actuated系统** 中收敛更快、最终策略更优。

> **综合观察**：**分布式**、**非平稳**、以及 **基于模型的探索** 成为强化学习的主要技术突破点，理论上提供 **更紧的 regret/样本复杂度**，并在实际控制任务中验证了 **显著提升**。

---

## 七、元学习、协作与优化理论

| 论文 | 关键概念 | 主要贡献 |
|------|----------|----------|
| **Collaborative Machine Learning with Incentive‑Aware Model Rewards** | Shapley value、信息增益、模型奖励（可复制） | 将 **Shapley** 与 **信息增益** 用于 **模型级奖励**，并通过 **最优噪声方差** 生成满足 **公平‑稳定** 的奖励模型；实验展现对合作者贡献的精准度量。 |
| **Modeling and Optimization Trade‑off in Meta‑learning** | 元学习的 **建模难度** vs **优化难度**，以 **MAML** 为例 | 给出 **理论框架** 描述两端的权衡，提供 **显式误差界**（非凸与线性回归两
