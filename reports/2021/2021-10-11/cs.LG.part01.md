# 2021-10-11 · cs.LG · Part 1/1

> 论文数：64 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑10‑11 cs.LG 研究动态报告  
**共计 64 篇论文（第 1/1 部分）**  

> **报告撰写原则**  
> - 仅依据摘要内容，严禁杜撰或推断信息。  
> - 所有模型、数据集、方法名均保持原英文形式。  
> - 结构化呈现：热点方向 → 代表性工作 → 关键技术细节 → 价值与趋势。  
> - 每篇论文均给出核心贡献、技术要点、实验场景与评测结果，力求信息密度高，使非专业读者也能把握要点。  

---

## 1. 热点方向概览

| 方向 | 核心关注 | 代表性论文（编号） |
|------|----------|-------------------|
| **强化学习 (RL) 与表征学习** | 通过时序一致、子空间或元学习提升样本效率、泛化与稳健性 | 1、14、15、20、22、29、44 |
| **对比学习 & 自监督** | 非对比、监督对比、在不平衡/长期序列数据上的鲁棒性 | 2、4、13 |
| **隐私保护 & 差分隐私** | 离散化机制、SGLD 隐私、DP 量化、连续学习中的 DP | 8、16、25、42 |
| **联邦学习 & 去中心化** | Simulated‑Annealing 对齐、注意力驱动节点选择、渐进式/局部变量训练 | 23、30、35、53 |
| **图学习 & 图神经网络** | 动态/时变图学习、图嵌入、池化理论、时序传感器图建模 | 11、12、26、31、32、39、52 |
| **双层/梯度‑优化 & 新型凸/非凸方法** | BVFSM、全局可证的深层 ReLU 凸化、稀疏网络、分层损失 | 7、48、46、47、59 |
| **可解释性 & 模型分析** | 神经切线核、相位塌陷、特征归因、软最大瓶颈 | 3、28、33、40、41 |
| **科学计算 & 物理感知** | GNN+波函数求 PES、DINNs 预测传染病、红外太阳能预测、细胞复合体信号处理 | 18、45、55、54 |
| **其他新颖方法** | 预测性维护调查、异常检测、元学习、强化学习在广告、游戏、交通等 | 5、9、10、17、21、24、27、34、36、37、38、43、44、49、50、51、56、60、61、62、63、64 |

下面按上述方向展开细致解读，每篇论文均在对应子章节中列出。

---

## 2. 强化学习与表征学习

### 2.1 代表性工作概览  

| 编号 | 标题 | 核心贡献 |
|------|------|----------|
| **1** | *Learning Temporally‑Consistent Representations for Data‑Efficient Reinforcement Learning* | 提出 **k‑Step Latent (KSL)**：通过 **action‑conditioned 递归预测** 的自监督任务，使状态编码在时间上保持一致；学习到的低维表示显著提升 PlaNet 基准的样本效率与最终性能，且在 **DrQ、RAD、CURL、SAC‑AE** 等对手上表现更好。 |
| **14** | *Bid Optimization using Maximum Entropy Reinforcement Learning* | 在实时竞价 (RTB) 场景中，将 **Soft Actor‑Critic (SAC)** 的 **最大熵** 目标用于生成 **adjustment factor**（对线性基准价的可变倍率），降低对每一次曝光的直接优化难度；在公开数据集上实现显著点击率/成本优势。 |
| **15** | *Recurrent Model‑Free RL Can Be a Strong Baseline for Many POMDPs* | 系统性实验表明，仅通过 **RNN+模型无关 RL**（如 PPO、SAC）并配合 **细致的网络/超参调节**，即可在 **21** 环境（覆盖 6 类专用 POMDP 方法）中 **18/21** 超越专用算法，提供可复用的强基线实现。 |
| **20** | *REIN‑2: Giving Birth to Prepared Reinforcement Learning Agents Using Reinforcement Learning Agents* | 引入 **元‑RL** 框架：**meta‑learner** 在“单环境 → 多环境”变换后学习产生 **inner‑learners**；把标准交互转化为 meta‑agent 能处理的单一环境；在 OpenAI Gym（包括 MountainCar hard）上显著提升样本效率。 |
| **22** | *Learning a subspace of policies for online adaptation in Reinforcement Learning* | 训练 **policy subspace**（参数空间的线性/非线性子空间），该子空间内含无限政策，能够在 **未知测试环境** 中通过 **在线投影** 快速适应；与 **多样性‑基** 方法相比，无需额外判别器，调参简单，实验覆盖多种基准。 |
| **29** | *Learning from Ambiguous Demonstrations with Self‑Explanation Guided Reinforcement Learning* | 将 **自解释 (Self‑Explanation)** 机制加入 **RL‑from‑Demonstration**：模型先对成功轨迹生成高层关系解释，再把解释作为 **额外奖励/约束** 引导 RL；实验表明对 **模糊示例** 的学习更稳定、性能提升。 |
| **44** | *Neural Algorithmic Reasoners are Implicit Planners* | 提出 **eXecuted Latent Value Iteration Networks (XLVINs)**：在 **高维潜在空间** 中完成 **价值迭代**，摆脱在每个状态上显式运行标量 VI 的瓶颈；在 8 种低数据任务（经典控制、导航、Atari）上显著提升数据效率。 |

### 2.2 技术要点与趋势  

1. **时序一致的表征**（KSL）展示了 **自监督预测** 在强化学习中的新路径：通过学习 **动作条件的隐藏状态演化**，实现更强的 **奖励关联性** 与 **噪声鲁棒性**。  
2. **最大熵 RL** 与 **元‑RL** 的结合（14、20）表明，**调度/元学习层面的策略空间** 同样可以通过 **概率正则化** 获得更稳健的探索与快速适配。  
3. **RNN 作为强基线**（15）打破了 “模型无关 RL 在 POMDP 中不如专用方法” 的传统观念，强调 **网络结构与超参搜索** 仍是提升性能的关键。  
4. **子空间政策学习**（22）和 **自解释引导**（29）提供 **在线适配** 与 **示例不确定性** 的两条互补路径：前者侧重 **参数空间的可搜索性**，后者侧重 **行为层面的解释约束**。  
5. **XLVIN**（44）将 **算法推理** 与 **深度特征学习** 融合在潜在空间，解决了 **显式规划的计算瓶颈**，预示 **隐式规划+自监督特征** 将成为小数据强化学习的主流方向。

---

## 3. 对比学习与自监督

| 编号 | 标题 | 关键贡献 |
|------|------|----------|
| **2** | *SCEHR: Supervised Contrastive Learning for Clinical Risk Prediction using Electronic Health Records* | 将 **Supervised Contrastive Loss** 与 **Cross‑Entropy** 结合形成 **$\mathcal{L}_{Contrastive\,CE} + \lambda \mathcal{L}_{Supervised\;Contrastive}$**，统一 **二分类（死亡率）** 与 **多标签（表型）** 预测；在高度不平衡的 EHR 数据上显著提升基线与 SOTA。 |
| **4** | *Towards Demystifying Representation Learning with Non‑contrastive Self‑supervision* | 在 **线性网络** 上理论证明 **非对比学习**（如 BYOL、SimSiam）可学习 **理想投影矩阵** 并降低下游任务的样本复杂度；提出 **DirectCopy**（去除特征值分解）实现 **更轻量且同等或更优** 的性能（STL‑10、CIFAR‑10/100、ImageNet）。 |
| **13** | *Self‑supervised Learning is More Robust to Dataset Imbalance* | 系统实验揭示 **SSL** 在 **长尾/不平衡** 数据上比监督学习更稳健；提出 **再加权正则化** 进一步缩小 **平衡 vs. 不平衡** 预训练之间的性能差距。 |

### 3.1 发展趋势  

- **监督对比**（2）展示了 **标签信息** 与 **对比结构** 的协同效应，在医药风险预测等高风险领域可直接替换传统 **交叉熵**。  
- **非对比自监督理论**（4）提供了 **权重衰减** 的解释，指出其充当 **方差阈值**，并通过 **DirectCopy** 证明简化算法仍能保持甚至提升表现。  
- **不平衡鲁棒性**（13）提醒社区：在 **大规模无标签数据** 中，**SSL** 本身已经具备一定的 **类平衡自适应** 能力，进一步的 **再加权正则化** 可以把剩余差距几乎抹平。  

---

## 4. 隐私保护与差分隐私

| 编号 | 标题 | 创新点 |
|------|------|--------|
| **8** | *The Skellam Mechanism for Differentially Private Federated Learning* | 引入 **多维 Skellam 机制**（两个独立 Poisson 差值），在 **联邦学习** 中实现 **离散 DP**；在 **通信受限** 与 **安全聚合** 场景下保持与 **Gaussian 机制** 相同的隐私‑效用折衷，且在实现上仅需 **Poisson 采样**。 |
| **16** | *Can Stochastic Gradient Langevin Dynamics Provide Differential Privacy for Deep Learning?* | 证明 **SGLD** 在 **收敛前**（即中间迭代）可能产生 **无限隐私损失**，即使最终采样符合 DP；对使用 SGLD 作为 DP 采样的研究敲响警钟。 |
| **25** | *Continual Learning with Differential Privacy* | 定义 **continual‑adjacent databases**，在 **A‑GEM** 框架中加入 **moments accountant** 与 **数据抽样策略**，实现 **跨任务 DP 保障**；实验显示在保持隐私的同时仍保留竞争性效用。 |
| **42** | *Differentially Private Approximate Quantiles* | 提出 **ApproximateQuantiles (AQ)** 递归算法，提供 **上界误差** 与 **两位数加速**（相较于前代实现快 100 倍），适用于 **DP 分位数** 计算的工业场景。 |

### 4.1 关键趋势  

- **离散 DP 机制**（8）正在成为 **联邦学习** 的实用替代，因为 **Poisson** 采样在所有主流框架中天然支持。  
- 对 **SGLD** 隐私误解的纠正（16）提醒研究者在 **收敛前** 需要额外的 **噪声注入或裁剪**。  
- **跨任务 DP**（25）把 **差分隐私** 与 **连续学习** 跨任务的 **敏感度分析** 结合，是 **隐私‑终身学习** 的第一步。  
- **DP 量化**（42）提供了 **高效且易实现** 的工具，适配在 **数据分析平台** 中的 **直方图、分位数** 查询。  

---

## 5. 联邦学习与去中心化学习

| 编号 | 标题 | 核心贡献 |
|------|------|----------|
| **23** | *Gradual Federated Learning with Simulated Annealing* | 使用 **Simulated Annealing** 让各设备在 **全局模型不成熟** 时更倾向于保留 **本地模型**（高接受概率），从而在 **非 IID**、**样本不均衡** 环境下提升收敛速度和最终精度。 |
| **30** | *Homogeneous Learning: Self‑Attention Decentralized Deep Learning* | 首次引入 **自注意力 + RL
