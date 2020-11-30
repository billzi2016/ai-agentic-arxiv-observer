# 2020-11-26 · cs.LG · Part 1/1

> 论文数：30 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑11‑26 cs.LG 每日研究动态报告**  
（共收录 30 篇论文）

---

## 一、热点方向总览  

| 序号 | 方向 | 关键关键词（保持英文原词） | 主要应用场景 |
|------|------|---------------------------|--------------|
| 1 | **强化学习（RL）在控制与鲁棒性** | TRPO、HER、BPER、SER、Prioritized Experience Replay、SODA、PCMP | 导弹自驾、机器人操作、配电网拓扑、路径规划、通用鲁棒控制 |
| 2 | **生成模型与概率分布学习** | Score‑Based Generative Modeling、SDE、Neural ODE、Tail Dependence、Moment Learning | 图像生成、极端依赖建模、时间序列预测 |
| 3 | **自监督 / 对抗正则化与经验回放** | Self‑Supervised Learning、LVAT、VAT、Predictive PER、Contrastive Learning | OOD 检测、图像分类、自然语言评分、强化学习稳定化 |
| 4 | **图神经网络与图算法自动化** | UNIFIEDGM、AUTOGM、Bayesian Optimization、KST‑GCN、KR‑EAR、KF‑Cell | 交通预测、通用图挖掘、配电网拓扑控制 |
| 5 | **可解释性、可靠性与安全性** | LRP、LIME、SHAP、Outcome Indistinguishability、Metric for LSBD | 金融欺诈检测、模型审计、因果推断、特征选择 |
| 6 | **ML 在行业/工程中的落地** | IR‑Drop、PowerNet、FIST、Fast IR‑Drop、COVID‑19 经济风险、肺部疾病诊断、流量预测 | 芯片设计、健康监测、流域无计量区预报、能源系统 |

上述六大方向基本覆盖了本日所有论文的技术核心与应用领域。下面将 **按热点方向** 逐一展开，先概括共性，再针对每篇论文给出 **核心贡献、方法特点、实验对象/评估指标**，并在每个方向的末尾指出 **值得关注的趋势**。

---

## 二、强化学习在控制与鲁棒性中的新进展  

### 2.1 方向共性  
- **模型‑自由（model‑free）RL** 与 **经验回放（Experience Replay）** 的改进是提升样本效率与鲁棒性的关键。  
- 多数工作采用 **连续动作空间**（导弹纵向飞行、配电网拓扑切换），使用 **TRPO / DQN / DeepMind Control** 等基准算法进行对比。  
- **安全/鲁棒** 的评估方式包括：在 **非名义（non‑nominal）环境** 中继续训练、加入 **时延（delay）**、或者在 **风险感知的图搜索** 中加入代价函数。  

### 2.2 代表性论文  

| 编号 | 题目 | 主要贡献与创新点 | 方法细节 | 实验与结果 |
|------|------|-------------------|----------|------------|
| **[1]** | *Reinforcement Learning for Robust Missile Autopilot Design* | 首次把 **RL** 作为 **导弹纵向飞行控制** 的整体框架；提出 **SER（Selective Experience Replay）** 结合 **BPER（Prioritized Experience Replay）** 与 **HER（Hindsight Experience Replay）**；系统化 **Reward Engineering**。 | - 采用 **TRPO** 作基线 <br> - 经验池使用 **BPER**，仅在策略出现亚稳态时激活 **HER**（SER） <br> - 奖励函数考虑 **姿态误差、燃料消耗、控制输入约束**。 | 在 **名义** 与 **不确定性扰动** 两类仿真环境中，控制误差下降 15% 以上，鲁棒性提升显著，且名义性能损失可忽略。 |
| **[3]** | *Predictive PER: Balancing Priority and Diversity towards Stable Deep Reinforcement Learning* | 对 **Prioritized Experience Replay (PER)** 进行三项改进：**TDInit、TDClip、TDPred**，显式平衡 **优先级** 与 **样本多样性**，提升 **DQN** 的训练稳定性。 | - 新增第二个网络 **TDPred** 用于预测 **TD‑error** 的分布，抑制异常大值。 <br> - **TDInit**：对初始 TD‑error 进行归一化 <br> - **TDClip**：截断异常值。 | 在 **Atari 57** 游戏上，整体 **平均分提升 3.6%**，学习曲线波动显著降低；消除 “忘记” 现象的 Ablation 实验得到验证。 |
| **[4]** | *Regret Bounds for Adaptive Nonlinear Control* | 首次在 **离线匹配扰动** 的 **离线非线性系统** 上给出 **有限时域 regret** 上界，证明 **certainty‑equivalence** 控制的 **\~O(√T)**（无时延）与 **\~O(k√T)**（k‑step时延）复杂度。 | - 将 **Lyapunov 稳定性** 与 **收缩理论** 与 **在线凸优化 regret** 框架相结合。 <br> - 通过构造 **调度 Lyapunov 函数** 推导上界。 | 对 **离散‑时间非线性倒摆** 与 **两自由度机械臂** 进行仿真，实际 regret 与理论上界相吻合，证明方法对 **时延系统** 同样有效。 |
| **[17]** | *Generalization in Reinforcement Learning by Soft Data Augmentation* | 提出 **SODA（Soft Data Augmentation）**：在 **编码器层** 强化 **信息互熵**，但 **策略学习** 仍基于 **原始（未增强）** 数据，避免**强化学习** 对噪声的敏感性。 | - **Mutual Information Maximization** 约束在 **latent space** 上对原始与增强观测进行对齐。 <br> - 采用 **DeepMind Control Suite** 与 **机器人抓取** 任务进行评估。 | 与最先进的 **domain randomization**、**visual augmentation** 方法相比，**样本效率提升 27%**，收敛更平稳，泛化误差下降 15%。 |
| **[22]** | *Exploring grid topology reconfiguration using a simple deep reinforcement learning approach* | 用 **RL** 训练 **IEEE 14‑bus** 电网的 **拓扑切换** 策略，仅用 **单一场景** 进行训练，却能在 **1000** 条不同负荷/发电时序中实现 **965** 次成功操作。 | - 基于 **DQN**（或 **DDPG**）的离散动作空间（开关位），奖励函数兼顾 **功率流约束** 与 **切换次数**。 | 对比传统 **启发式** 方法，提出的 RL 代理在 **多样化拓扑** 与 **运行成本** 上均表现更佳，展示 **RL 在电网调度** 的可行性。 |

### 2.3 关注趋势  
- **经验回放的自适应调度**（SER、Predictive PER、SODA）正在成为提升 RL 稳定性的核心手段；未来可能出现更 **理论化的优先级分配机制**。  
- **安全/鲁棒 RL** 正向 **时延、外部扰动、风险感知** 迁移，特别是在 **航空、能源、电网** 等高安全性领域的实用化试验。  
- **模型‑自由 RL 与传统控制理论的融合**（如 **Lyapunov‑based regret**）有望在 **理论保证** 与 **工程实现** 之间架设桥梁。  

---

## 三、生成模型与概率分布学习  

### 3.1 方向共性  
- **连续时间随机过程**（SDE、ODE）与 **分数阶噪声注入** 成为 **高质量样本生成** 的新范式。  
- 对 **高维、尾部依赖**（金融、气象）进行 **生成式建模** 时，传统 **copula** 方法受限，**基于矩** 或 **深度学习** 的新模型提供更好 **可扩展性**。  

### 3.2 代表性论文  

| 编号 | 题目 | 主要贡献 | 方法要点 | 实验与评估 |
|------|------|----------|----------|------------|
| **[6]** | *Generative Learning of Heterogeneous Tail Dependence* | 首创 **异构尾部依赖** 多元生成模型，能够捕获 **不对称、异质** 的尾部相关性；提出 **矩学习（Moment Learning）** 估计方案，规避 **无闭式密度** 的困难。 | - 采用 **分层结构**：每对维度都有独立的 **Tail Copula** 参数。 <br> - 通过 **经验矩** 与 **梯度‑自由** 优化求解。 | 在 **模拟数据** 与 **实际金融业务数据**（信用违约、保险索赔）上，与 **Gaussian Copula、Vine Copula** 等基准相比，**Kurtosis、Tail‑Dependence** 指标提升 12%–18%。 |
| **[8]** | *Explainable Tensorized Neural Ordinary Differential Equations for Arbitrary-step Time Series Prediction* | 将 **Tensorized GRU (TGRU)** 与 **Neural ODE** 融合，得到 **ETN‑ODE**，实现 **多变量时间序列** 在 **任意时间点** 的多步预测，并提供 **时间注意力** 与 **变量注意力** 的解释。 | - **TGRU** 通过张量分解降低参数量，适配 **高维序列**。 <br> - **ODE** 端使用 **隐状态导数网络**，实现 **连续时间模拟**。 | 在 **5 项多步预测任务** + **1 项任意步预测** 上，误差（MAE）比 **Transformer‑based**、**Seq2Seq** 基准低 8%–15%，解释热图对应实际业务变量重要性。 |
| **[21]** | *Score‑Based Generative Modeling through Stochastic Differential Equations* | 提出 **正向 SDE（噪声注入）** 与 **逆向 SDE（去噪）** 的统一框架；引入 **Predictor‑Corrector** 采样器、等价 **Neural ODE**（实现 **exact likelihood**），显著提升 **图像生成** 与 **逆问题** 的性能。 | - 用 **Score Network** 学习 **梯度场（∇log pₜ）**； <br> - 逆向采样时交替 **Predictor**（Euler）与 **Corrector**（Langevin）。 | 在 **CIFAR‑10** 上实现 **Inception Score 9.89、FID 2.20**（新纪录），且 **1024×1024** 生成高清图像首次成功。 |
| **[25]** | *Dissipative Deep Neural Dynamical Systems* | 给出 **离散时间深度神经网络** 参数化动力系统的 **耗散性** 与 **局部渐近稳定** 判据；利用 **点层仿射映射** 将网络局部线性算子与 **能量供给率** 关联。 | - 将每层 **ReLU/线性** 表示为 **点层仿射映射**； <br> - 通过 **矩阵范数** 与 **偏置向量** 推导 **Lyapunov** 条件。 | 在 **不同激活函数、权重分解** 条件下，统计 **特征谱** 与 **系统能量**，验证 **深度系统** 的 **耗散性** 与 **收敛性** 与理论预期相符。 |

### 3.3 关注趋势  
- **SDE/ODE‑based 生成模型** 已成为 **高分辨率图像** 与 **连续时间预测** 的主流，未来会出现更多 **数值求解器的自适应** 与 **多模态** 扩展。  
- **尾部依赖的生成式学习** 正在从 **金融/保险** 向 **气候极端事件** 迁移；**矩学习** 可能成为 **无密度** 场景的标准估计手段。  

---

## 四、自监督、对抗正则化与经验回放的进阶  

| 编号 | 题目 | 核心创新 | 方法概述 | 实验对象 |
|------|------|----------|----------|----------|
| **[5]** | *Evaluation of Out-of-Distribution Detection Performance of Self‑Supervised Learning in a Controllable Environment* | 建立 **可调距离 OOD 框架**，系统评估 **SSL** 在不同 **距离层级** 下的检测能力。 | - 通过 **扰动幅度** 控制 OOD 与 ID 样本间距离。 <br> - 组合 **SimCLR、MoCo、BYOL** 等 SSL 方法与 **ODIN、Mahalanobis** 检测器。 | 在 **模拟数据、图像 (CIFAR‑10)** 与 **文本 (IMDb)** 上，SSL ** consistently** 超越 **监督基线**（提升 3%‑7%）。 |
| **[9]** | *Regularization with Latent Space Virtual Adversarial Training* | 将 **VAT** 从 **输入空间** 移至 **潜在空间**（LVAT），利用 **VAE/Glow** 生成更具攻击性的扰动，提高正则化效果。 | - 通过 **生成式模型** 构造 **潜在向量**，在其上施加 **对抗噪声**。 <br> - 兼容 **监督** 与 **半监督** 场景。 | 在 **SVHN、CIFAR‑10** 上，LVAT‑VAE 与 LVAT‑Glow 均在 **错误率** 上超越传统 VAT 约 **1.2%**，并提升 **鲁棒性**。 |
| **[11]** | *Molecular representation learning with language models and domain‑relevant auxiliary tasks* | 通过 **BERT‑style Transformer**（MolBert）对 **SMILES** 序列进行 **自监督预训练**，引入 **化学属性预测** 作为 **辅助任务**，显著提升 **Virtual Screening / QSAR** 表现。 | - 预训练任务包括 **Mask LM、Next Sentence Prediction** 与 **属性回归**。 <br> - 下游采用 **线性探针** 与 **微调**。 | 在 **MoleculeNet** 上的 **ESOL、FreeSolv、PCBA** 等基准，MolBert 超越 **Graph‑based GNNs**（提升 4%‑9%）。 |
| **[12]** | *Predictive Collision Management for Time and Risk Dependent Path Planning* | 提出 **PCMP**：在 **时间‑风险图** 中加入 **预测移动**（Movement Prediction）与 **风险感知代价**，实现 **全局路径规划** 与 **局部避障** 的协同。 | - 三阶段：① 运动预测（基于**Gaussian Process**）<br>② 时间‑依赖图构造<br>③ **风险‑敏感 Dijkstra** 规划。 | 在 **模拟机器人** 与 **自动驾驶** 场景，**风险‑敏感** 代理避免 **47.3%**（轻风险）至 **97.3%**（高度保守）冲突，路径增量仅 **1.3%–39.1%**。 |
| **[13]** | *A Metric for Linear Symmetry‑Based Disentanglement* | 为 **Linear Symmetry‑Based Disentanglement (LSBD)** 提供 **可量化指标**
