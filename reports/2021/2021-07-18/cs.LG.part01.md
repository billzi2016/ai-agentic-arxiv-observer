# 2021-07-18 · cs.LG · Part 1/1

> 论文数：18 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑07‑18 cs.LG 每日研究动态报告**  

> 本报告基于 arXiv 当日全部 18 篇 cs.LG 论文的标题与摘要撰写，力求完整、准确、易懂。文中所有模型、数据集、算法名称均保留原英文，避免任何捏造或超出摘要范围的推断。  

---

## Ⅰ. 热点方向概览

| 方向 | 涉及论文 | 共同关注点 |
|------|----------|------------|
| **强化学习（RL）及其迁移/探索** | [1]、[11] | 如何在缺乏全局探索假设的环境中获得更低的 regret，或在动力学不同的环境之间实现知识迁移。 |
| **模型校准 & 公平性** | [2]、[3]、[14] | 重新审视概率预测的可信度（校准）或对群体公平进行形式化验证，同时兼顾不确定性量化与隐私。 |
| **联邦学习（Federated Learning, FL）** | [4]、[10]、[18] | 真实医疗/分布式场景中的数据异构、鲁棒聚合以及去中心化的个性化学习。 |
| **自适应优化 & 收敛/泛化** | [5] | 在保留 Adam 速度的同时，提高对损失下降的自适应学习率策略，以兼顾收敛与泛化。 |
| **探索/利用的交互式学习** | [6] | 结合贝叶斯探索的理论优势与非贝叶斯 bootstrap 的灵活性，提出高效的深度上下文 bandit 方法。 |
| **图结构学习（图生成、图神经网络）** | [7]、[8] | 以图神经网络（GNN）实现棋盘游戏的可扩展学习；改进图生成的序列化表示以提升生成质量并显著压缩模型规模。 |
| **时序模型的验证与分析** | [9]、[15]、[16] | 用神经网络（LogNNet、GoTube、步进采样 LSTM）对时间序列熵、连续深度模型的鲁棒性以及视频序列的学习效率进行评估。 |
| **理论学习（PAC、真值推断）** | [13]、[17] | 对传统 PAC 学习框架的局限性提出新的“部分概念”视角；改进基于光谱属性的 MDP 求解理论收敛性。 |
| **其它重要进展** | [12] | 单通道 EEG 睡眠分期的最新深度注意力网络（MSDAN），在难分阶段 N1 上取得显著提升。 |

> **趋势解读**  
> 1. **全局探索与迁移的统一框架**：从“dilated bonuses”到基于高斯过程的 successor features，研究者正尝试在理论上突破对 MDP 动力学和奖励的强假设。  
> 2. **可解释与可验证的机器学习**：校准、群体公平、形式化验证（GoTube、Probabilistic verification）以及真值推断的聚合方法，都体现了对模型可靠性的系统化追求。  
> 3. **联邦学习向真实医疗/去中心化场景逼近**：从异构数据的细粒度权衡（加权平均、BN 共享）到去中心化的邻居选择（PENS），以及对 Byzantine / label‑flipping 攻击的鲁棒聚合，展示了 FL 从理论走向部署的必经之路。  
> 4. **高效、可扩展的深度结构**：图神经网络在 AlphaZero 之外的可伸缩性、轻量化的 GraphGen‑Redux、以及低参数的自适应优化器 DecGD，均表明“更少参数、更快收敛、保持性能”已成为新常态。  

---

## Ⅱ. 代表性工作详述

### 1. 强化学习：全局探索与跨环境迁移  

#### 1.1 《Policy Optimization in Adversarial MDPs: Improved Exploration via Dilated Bonuses》  
- **核心贡献**：在对手（adversarial）损失和仅有 bandit 反馈的情形下，引入 **dilated bonuses**（一种在策略更新时加入的额外奖励）来促使全局探索。  
- **技术要点**：  
  - 对 **episodic MDP** 加入对状态-动作价值的膨胀奖励，使探索不依赖传统的 “exploratory policy”。  
  - 在 **tabular**（有限状态）设定下实现 **\(\widetilde{O}(\sqrt{T})\)** regret，突破之前的 **\(\widetilde{O}(T^{2/3})\)**。  
  - 当状态无限且满足 **线性特征** 假设时，利用 **simulator** 能达到 **\(\widetilde{O}(T^{2/3})\)**。  
  - 在 **无 simulator** 的 **线性 MDP** 中，首次取得 **\(\widetilde{O}(T^{14/15})\)** regret。  
- **实验/评估**：理论界限的对比实验展示了在对手损失、bandit 反馈下的显著改进。  

#### 1.2 《A New Representation of Successor Features for Transfer across Dissimilar Environments》  
- **核心贡献**：提出 **Gaussian‑Process（GP）建模的 successor feature (SF)** 表示，使得 **不同动力学且奖励不同** 的源任务可以视为对目标 SF 的噪声观测，从而实现跨环境迁移。  
- **技术要点**：  
  - 将 SF 视作函数，用 **GP** 进行非参数建模，天然捕获不确定性。  
  - 通过 **噪声模型** 将源环境的 SF 视为对目标环境的观测，得到 **贝叶斯后验** 估计。  
  - 证明收敛性并给出 **误差上界**，在 **different dynamics + different rewards** 的设置下仍保持可控。  
- **实验**：在公开强化学习基准上对比传统 SF 方法，显著提升了跨环境的转移效能。  

> **共性与差异**  
> - **共性**：两篇均聚焦于 **全局探索/迁移**，并通过 **理论上可证明的 regret/误差界** 来支撑。  
> - **差异**：[1] 侧重 **策略层面的探索奖励**，适用于 **对手损失 + bandit** 场景；[11] 侧重 **表示层面的跨动力学迁移**，利用 **GP** 处理噪声观测。  

---

### 2. 模型校准、可靠性与公平  

#### 2.1 《Top‑label calibration and multiclass‑to‑binary reductions》  
- **核心贡献**：定义 **top‑label calibrated**（对模型预测的最高概率进行条件校准），并建立 **M2B（multiclass‑to‑binary）** 框架，把多分类校准问题拆解为若干二分类校准子问题。  
- **技术要点**：  
  - 将 **histogram binning（HB）** 用作二分类校准器，证明 **无分布假设** 下整体多分类校准成立。  
  - 实验证明在 **CIFAR‑10/100** 上，**M2B + HB** 在 **top‑label** 与 **class‑wise** 校准误差上均优于 **temperature scaling** 等常用方法。  
- **意义**：提供一种解释性更强、对决策更安全的校准方案，尤其在风险敏感的业务（如医疗、金融）中更具实用价值。  

#### 2.2 《Probabilistic Verification of Neural Networks Against Group Fairness》  
- **核心贡献**：首次把 **形式化验证（formal verification）** 与 **组公平（group fairness）** 结合，提供 **PAC（Probably Approximate Correct）** 级别的公平性保证。  
- **技术要点**：  
  - 将给定的 **feed‑forward / recurrent neural network** 转换为 **Markov Chain**，保证分析的声学（sound）性。  
  - 通过该 Markov Chain 可以 **验证是否满足独立性公平**，并执行 **敏感性分析**（阐明不公平的根因）。  
  - 基于分析结果，进一步 **优化网络权重** 以提升公平性。  
- **实验**：在多个基准数据集上的模型验证显示方法在 **效率** 与 **效果** 上均优于仅靠测试的公平性评估手段。  

#### 2.3 《Differentially Private Bayesian Neural Networks on Accuracy, Privacy and Reliability》  
- **核心贡献**：研究 **DP（Differential Privacy）** 与 **BNN（Bayesian Neural Network）** 的交叉，提出三种 **DP‑BNN** 变体：  
  - **DP‑SGLD**（噪声梯度采样）  
  - **DP‑BBP**（变更参数的目标）  
  - **DP‑MC Dropout**（结构层面的随机性）  
- **技术要点**：  
  - 证明 **DP‑SGD** 与 **DP‑SGLD** 在隐私计数上等价，说明一些非贝叶斯 DP 训练天然具备不确定性量化能力。  
  - 通过实验展示 **学习率、batch size** 对 **DP‑SGD** 与 **DP‑SGLD** 的影响方向相反，提示调参需针对具体 DP‑BNN 类型进行。  
- **实验发现**：在强隐私（小 ε）下，**DP‑SGLD** 能保持 **高精度** 且提供可靠的不确定性估计，凸显 **DP‑BNN** 在实际隐私敏感任务中的潜力。  

> **共性**：三篇均关注 **模型输出的可信度**（校准、概率公平、可信不确定性），并通过 **理论保证 + 实验验证** 来提升模型在安全关键领域的可用性。  

---

### 3. 联邦学习：异构、鲁棒与去中心化  

#### 3.1 《An Experimental Study of Data Heterogeneity in Federated Learning Methods for Medical Imaging》  
- **核心贡献**：系统评估 **四类数据异构**（数量偏斜、标签分布偏斜、采集方式偏斜）对 **联邦学习**（FL）在医学影像任务中的影响。  
- **技术要点**：  
  - **加权平均**（针对数量偏斜）  
  - **加权损失** 与 **批归一化（BatchNorm）平均**（针对标签分布偏斜）  
  - 通过这些 “调节策略” 显著缓解了 **性能下降**，为真实医院间的 FL 部署提供了实用指南。  

#### 3.2 《RobustFed: A Truth Inference Approach for Robust Federated Learning》  
- **核心贡献**：借鉴 **众包真值推断（truth inference）**，在聚合阶段引入 **工作者可靠度**（即客户端可信度）以对抗 **噪声、拜占庭、标签翻转攻击**。  
- **技术要点**：  
  - 将每个客户端视作 “标注者”，根据其历史更新的 **一致性** 计算权重。  
  - 实验在 **三组真实数据** 和 **多种模型** 上验证，能够在各种攻击场景下保持 **全局模型的收敛与性能**。  

#### 3.3 《Decentralized federated learning of deep neural networks on non‑iid data》  
- **核心贡献**：在 **去中心化（peer‑to‑peer）** 环境下提出 **Performance‑Based Neighbor Selection (PENS)**：客户端通过 **相互评估对方的训练损失** 来发现 **数据分布相似的邻居**，并基于此进行 **局部模型协同**。  
- **技术要点**：  
  - 不需要中心服务器，完全依赖 **邻居间的双向通信**。  
  - 在 **非 i.i.d** 数据上实验显示，PENS 能显著提升 **个人化模型精度**，超过传统的 **全局平均（FedAvg）** 与其他 **去中心化基线**。  

> **共性**：三篇均围绕 **数据异构** 与 **安全/鲁棒** 两大挑战展开，分别从 **算法层面（加权、真值推断）**、**系统层面（去中心化邻居选择）** 以及 **医学成像的实证分析** 提供了完整的解决思路。  

---

### 4. 自适应优化与高效训练  

#### 《A New Adaptive Gradient Method with Gradient Decomposition》（DecGD）  
- **核心创新**：在 **Adam‑type** 的元素级学习率自适应机制上，引入 **梯度分解**：  
  - **Surrogate gradient** × **loss‑based vector**（而非平方梯度）。  
- **直觉**：学习率应随 **损失下降** 而自然衰减，这与传统的 **学习率衰减 schedule** 思路相吻合。  
- **理论**：对 **凸** 与 **非凸** 两类目标都给出了收敛证明。  
- **实验**：在 **常用视觉/语言基准** 上，DecGD 兼具 **Adam 的快速收敛** 与 **SGDM 的良好泛化**，在多数任务中优于两者。  

---

### 5. 交互式学习：深度上下文 Bandit  

#### 《GuideBoot: Guided Bootstrap for Deep Contextual Bandits》  
- **核心思路**：将 **Bootstrap** 与 **预测不确定性** 融合：  
  - 多个模型在 **真实样本 + 噪声伪标签** 上并行训练，噪声幅度依据 **预测不确定度** 加入。  
  - 决策时仅抽取 **一个随机模型**，实现 **在线、轻量** 的 **Thompson Sampling** 近似。  
- **优势**：对复杂、深度奖励模型友好，且可 **流式（online）** 学习。  
- **实验**：在 **synthetic** 与 **大规模广告** 场景中显著超越前沿方法（例如 **Neural‑TS、Bootstrap‑TS**），证明了探索行为的可控性与效率。  

---

### 6. 图结构学习与可伸缩游戏 AI  

#### 6.1 《Train on Small, Play the Large: Scaling Up Board Games with AlphaZero and GNN》  
- **创新点**：把棋盘视作 **图**，在 **AlphaZero** 框架中嵌入 **Graph Neural Network（GNN）**，并加入 **增量学习**（先在小棋盘训练，再迁移到大棋盘）。  
- **实验**：仅需 **3 天** 在小尺寸 Othello 上训练，即可在 **30 天** 训练的大棋盘上击败原 AlphaZero。展示了 **规模可扩展性** 与 **训练效率** 的突破。  

#### 6.2 《GraphGen‑Redux: a Fast and Lightweight Recurrent Model for labeled Graph Generation》  
- **核心改进**：对 **GraphGen** 的 **DFS‑code** 预处理进行 **联合节点‑边标签编码**，从而捕获标签间的强依赖性。  
- **模型特点**：  
  - 参数量减少约 **78%**，训练轮数缩短约 **50%**。  
  - 在 **化学分子** 与 **社交网络** 数据集上均取得 **生成质量显著提升**。  
- **意义**：为图生成任务提供了 **更轻量、更高效** 的基线，适用于资源受限的场景（如移动端分子设计）。  

---

### 7. 时序模型的可解释性与鲁棒性  

#### 7.1 《A Method for Estimating the Entropy of Time Series Using Artificial Neural Networks》  
- **方法**：利用 **LogNNet**（一种 reservoir‑type 网络）把时间序列注入 **reservoir matrix**，将 **分类准确率（MNIST）** 视作序列 **熵（NNetEn）**。  
- **创新**：时间序列本身参与 **信息混合**，更复杂的序列导致 **更高分类准确率** → **更大熵值**。  
- **实验**：在 **混沌、周期、随机
