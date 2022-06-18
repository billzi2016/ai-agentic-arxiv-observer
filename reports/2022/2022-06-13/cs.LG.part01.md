# 2022-06-13 · cs.LG · Part 1/1

> 论文数：55 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑06‑13 cs.LG 研究动态报告  
**共计 55 篇论文**（第 1/1 部分），涵盖强化学习、联邦学习、生成模型、理论分析、鲁棒性、因果推断、隐私与效率等多个热点。下面按研究主题进行归类、概括共性，并对每篇论文的核心贡献、方法细节、实验设置与应用场景作细致解读，帮助非专业读者快速把握当天的技术前沿。

---

## Ⅰ. 强化学习（RL）与决策理论
### 共同趋势
- **分布式 / 组合 RL**：将 *distributional RL*、*离线 RL* 与 *多任务表示学习* 结合，以降低样本复杂度并实现跨任务迁移。  
- **理论进展**：对非凸、过参数化情形的收敛性、以及约束 MDP（CMDP）的样本复杂度给出近似最优上/下界。  
- **实际应用**：在边缘算力、充电站布局、路径规划等现实问题中部署 RL，强调计算延迟、能源消耗与安全约束。

### 代表性论文

| 编号 | 题目 | 核心贡献 & 方法 | 实验/任务 |
|------|------|----------------|-----------|
| **1** | **IGN : Implicit Generative Networks** | 将 **IQN**（Implicit Quantile Networks）与 **GAN** 的生成‑判别结构结合，用 **quantile regression** 近似状态‑动作回报的完整分位数分布；实现 *risk‑sensitive* 策略学习。 | 在 **Atari 2600（57 游戏）** 上显著提升分布式 RL 性能。 |
| **9** | **Provable Benefit of Multitask Representation Learning in Reinforcement Learning** | - 提出 **low‑rank MDP** 框架；<br>- 设计算法 **REFUEL**（reward‑free 多任务学习）学习共享表示；<br>- **上下游** 理论表明，多任务学习在任务数足够大时可显著降低样本需求。 | 通过理论证明并在合成低秩 MDP 上验证。 |
| **23** | **Relative Policy‑Transition Optimization for Fast Policy Transfer** | 引入 **相对性差距（relativity gap）** 衡量两个 MDP 的回报差异；提出 **RPO** 与 **RTO** 两套算法，实现 **策略与动力学的同步迁移**（RPTO）。 | 在 **MuJoCo 连续控制** 环境中对比传统迁移方法表现更快收敛。 |
| **48** | **Provably Efficient Offline Reinforcement Learning with Trajectory‑Wise Reward** | - 设计 **PARTED**：将全轨回报通过 **最小二乘** 重分配为每步代理奖励；<br>- 引入 **惩罚项** 保证价值函数**悲观**（pessimistic）。<br>- 在 **一般 MDP** 与 **线性 MDP** 下给出 **\(\tilde O(D_{\text{eff}}H^2/\sqrt N)\)** 的子最优性界。 | 离线 RL 基准（模拟 MDP）实验验证理论收敛率。 |
| **53** | **What Should I Know? Using Meta‑gradient Descent for Predictive Feature Discovery in a Single Stream of Experience** | 在 **Continual RL** 场景下，用 **元梯度** 同时学习（1）要预测的 **General Value Functions (GVFs)**，（2）GVF 的估计器，及（3）基于这些预测的策略。 | 在多种连续控制任务中自动发现能解决部分可观测性的预测特征，性能媲美手工设计的 GVFs。 |
| **38** | **Near‑Optimal Sample Complexity Bounds for Constrained MDPs** | 给出 **CMDP** 在 **放宽可行性** 与 **严格可行性** 两种设定下的 **上/下界**（\(\tilde O(SA/(1‑\gamma)^3\epsilon^2)\) 与加入 Slater 常数的更高阶界），说明在允许小约束违背时 CMDP 与普通 MDP 同样易学。 | 通过构造模型证明确界的紧凑性。 |
| **24** | **Reinforcement Learning‑based Placement of Charging Stations in Urban Road Networks** | 将 **深度 RL**（基于 **DDPG**）用于 **城市充电桩布局** 的非线性整数规划；目标是最大化供给、最小化等待/行驶/充电时间并满足预算。 | 在真实城市交通数据上相较五个基线方案，等待时间降至 **97 %**，效益提升 **497 %**。 |
| **17** | **Biologically Inspired Neural Path Finding** | 受大脑 **可重路由** 能力启发，构建 **神经网络驱动的路径搜索框架**，支持在 **未知图** 上即时找到最优或次优路径，并能在节点增删时保持 **恒定预测时延**。 | 在多种随机图上测试，展示了对结构变化的鲁棒性。 |

---

## Ⅱ. 联邦学习与边缘计算（Federated Learning / Fog‑RAN）
### 共同趋势
- **异构客户端参与**（Partial Participation）与 **大批量本地训练** 的结合，以缓解数据异质性。  
- **元学习 / 迁移学习** 在分布式环境中通过 **Federated DRL**、**Clustered FL** 或 **全局 GP** 实现模型性能提升与隐私保护。  
- **应用聚焦**：计算任务卸载、内容流行度预测、全局贝叶斯回归等真实系统。

### 代表性论文

| 编号 | 题目 | 核心贡献 & 方法 | 实验/任务 |
|------|------|----------------|-----------|
| **4** | **Computation Offloading and Resource Allocation in F‑RANs: A Federated Deep Reinforcement Learning Approach** | 将 **DDPG** 用于每个 **F‑AP** 的计算卸载/资源分配；通过 **Federated Learning** 聚合 DDPG 参数，降低训练复杂度并保护隐私。 | 在动态网络环境仿真中实现比传统策略更低的执行延迟与能耗。 |
| **5** | **Anchor Sampling for Federated Learning with Partial Client Participation** | 提出 **FedAMD**：将参与客户端划分为 **Anchor**（大批量本地梯度）和 **Miner**（小批量近最优更新），通过 **Anchor‑Guided** 方式加速收敛并降低通信。 | 在真实数据集上显示 **\(O(1/\epsilon)\)** 次通信即可收敛，测试精度显著提升。 |
| **7** | **Content Popularity Prediction in Fog‑RANs: A Clustered Federated Learning Based Approach** | 采用 **Clustered FL** 让相似地区的 **F‑AP** 共享模型；使用 **双通道神经网络 (DCNN)** 对本地用户与移动用户的特征进行深层表征，融合 **mobility‑aware** 预测。 | 在模拟环境中相较传统方案提升显著的预测准确率。 |
| **44** | **Federated Bayesian Neural Regression: A Scalable Global Federated Gaussian Process** | 通过 **深核学习 + Random Features** 构造可联合训练的 **全局 GP**（不泄露本地数据），实现 **随机核** 的可扩展性并在 **非 i.i.d.** 客户端上保持高精度。 | 在真实回归数据集上比现有联邦 GP 方法取得显著优势。 |
| **15** | **Private Synthetic Data with Hierarchical Structure** | 将 **差分隐私** 与 **层级查询发布** 结合，提出针对 **组内/个人层级** 数据的 **Synthetic Data** 生成框架；在 **美国社区调查** 与 **Allegheny Family Screening** 两大数据集上验证。 | 生成的合成数据在层级查询上保持高保真度。 |

---

## Ⅲ. 半监督学习、伪标签与不确定性
### 共同趋势
- **伪标签（Pseudo‑Labeling）** 仍是结构无关的半监督方法的核心，但对 **置信度** 的依赖导致错误传播。  
- 通过 **Optimal Transport（Sinkhorn）** 与 **PAC‑Bayes** 扩展，实现对高置信样本的稳健分配。  
- **不确定性度量**（如 **Integral Probability Metrics**）被用于提升集成模型的理论保证。

### 关键论文

| 编号 | 题目 | 方法亮点 |
|------|------|----------|
| **3** | **Confident Sinkhorn Allocation for Pseudo‑Labeling** | 提出 **CSA**：利用 **Sinkhorn** 最优传输把高置信度样本分配给最合适的伪标签；并用 **Integral Probability Metrics** 替代 KL 在 **PAC‑Bayes** bound 中的作用，提升半监督学习的鲁棒性。实验表明在多种数据集上超越当前 SOTA。 |
| **36** | **Contrastive Learning for Unsupervised Domain Adaptation of Time Series** | 首创 **CLUDA** 框架：在 **多变量时间序列** 上通过 **对比学习** 学习 **上下文表示**，再用 **最近邻对比** 捕捉源/目标域差异，实现 UDA 的 **state‑of‑the‑art** 表现。 |
| **41** | **Learning Uncertainty with Artificial Neural Networks for Improved Predictive Process Monitoring** | 将 **贝叶斯神经网络** 的模型不确定性与 **噪声观测不确定性** 通过额外层与改进损失结合，应用于 **业务流程剩余时间 & 结果预测**；实验显示在早期阶段即可提供可靠置信区间。 |
| **55** | **Optimal Clipping and Magnitude‑aware Differentiation for Improved Quantization‑aware Training** | 虽然侧重 QAT，但提出 **OCTAV** 递归算法对每层张量进行 **MSE‑optimal clipping**，并通过 **Magnitude‑aware differentiation** 解决梯度估计偏差，显著提升低位宽模型精度。 |


---

## Ⅳ. 生成模型、能量模型与扩散（Generative Modeling & Energy‑Based Models）
### 共同趋势
- **能量‑基模型（EBM）** 与 **扩散模型** 的耦合被用来克服 **MCMC** 采样退化问题，提升文本/图像生成的 **解释性** 与 **质量**。  
- **光学处理单元（OPU）** 与 **随机傅里叶特征** 被用于 **压缩聚类**，展示硬件加速的潜力。  

### 关键论文

| 编号 | 题目 | 贡献概述 |
|------|------|----------|
| **8** | **Latent Diffusion Energy‑Based Model for Interpretable Text Modeling** | 在 **latent‑space EBMs** 中引入 **diffusion recovery likelihood**，在 **变分学习框架** 下实现 **latent diffusion EBM**；加入 **几何聚类正则化 + 信息瓶颈**，在多项文本任务上取得比强基线更好的可解释性与生成质量。 |
| **34** | **Convergence for score‑based generative modeling with polynomial complexity** | 给出 **SGM**（Score‑based Generative Modeling）在 **多项式时间** 内的 **收敛保证**，首次摆脱指数误差与维度灾难；证明 **退火** 方案在理论上必需，并展示 **预测‑校正**（predictor‑corrector）优于单独使用。 |
| **13** | **Compressive Clustering with an Optical Processing Unit** | 利用 **OPU** 计算 **随机傅里叶特征** 以实现 **压缩聚类**；并提出调参工具帮助选择关键超参数。 |
| **49** | **SmartGD: A GAN‑Based Graph Drawing Framework for Diverse Aesthetic Goals** | 首个 **GAN** 框架 **SmartGD** 能在 **非可微美学指标**（如 **edge crossing**, **stress**, **crossing angle**）上直接进行优化，实现多目标美学的统一学习。 |

---

## Ⅴ. 理论分析与网络结构特性
### 共同趋势
- **表达能力与样本复杂度**：从 **GNN 对带限函数**、**二值权重网络的 NTK**、到 **网络秩递减**，提供对深度网络 **泛化**、**压缩性** 与 **训练稳定性** 的新见解。  
- **可解释性**：通过 **un‑rectifying analysis**、**rank deficiency** 与 **causal结构学习**，为网络内部机理提供数学工具。

### 关键论文

| 编号 | 题目 | 主要理论贡献 |
|------|------|----------------|
| **10** | **Theoretical guarantees for the advantage of GNNs over NNs in generalizing bandlimited functions on Euclidean cubes** | 证明 **GNN** 在 **欧几里得立方体** 上插值 **带限函数** 只需 **\(O_d((\log\varepsilon^{-1})^d)\)** 权重与样本，显著优于等效 **NN**
