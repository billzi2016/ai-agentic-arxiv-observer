# 2019-05-28 · cs.LG · Part 1/1

> 论文数：85 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**arXiv cs.LG 2019‑05‑28 研究动态报告**  
（共 85 篇论文，全部基于摘要撰写，未增添任何未出现的信息）

---

## Ⅰ 热点方向概览

| 序号 | 主题 | 主要研究问题 | 典型代表论文 |
|------|------|--------------|--------------|
| 1 | **分布式与二阶优化** | 逆矩阵求和导致的 **inversion bias**、二阶信息的高效利用、在大规模分布式环境下保持收敛一致性。 | 1‑《Distributed estimation of the inverse Hessian by determinantal averaging》、21‑《Gram‑Gauss‑Newton Method: Learning Overparameterized Neural Networks for Regression Problems》 |
| 2 | **持续学习（Continual / Lifelong Learning）** | 防止 **catastrophic forgetting**、在单模型上实现任务分段、基于不确定性或贝叶斯正则的自适应记忆。 | 2‑《Single‑Net Continual Learning with Progressive Segmented Training (PST)》、15‑《Uncertainty‑regularized Continual Learning (UCL)》、33‑《Conditions on Features for Temporal Difference‑Like Methods to Converge》 |
| 3 | **对抗鲁棒性与安全** | 通过训练技巧、正则化或防御机制提升模型对 **adversarial perturbations** 的抵抗；探讨攻击者的计算硬度、隐私泄漏和差分隐私的公平性。 | 27‑《Improving the Robustness of Deep Neural Networks via Adversarial Training with Triplet Loss》、58‑《ME‑Net: Towards Effective Adversarial Robustness with Matrix Estimation》、64‑《Fault Sneaking Attack: a Stealthy Framework for Misleading Deep Neural Networks》、70‑《Differential Privacy Has Disparate Impact on Model Accuracy》 |
| 4 | **图神经网络 & 知识图谱对齐** | 图结构的层次池化、跨语言实体匹配、组合图匹配与注意力、利用图神经网络求解 NP‑hard 组合优化。 | 5‑《Towards Interpretable Sparse Graph Representation Learning with Laplacian Pooling》、14‑《Cross‑lingual Knowledge Graph Alignment via Graph Matching Neural Network》、17‑《Solving NP‑Hard Problems on Graphs with Extended AlphaGo Zero》 |
| 5 | **强化学习的探索 & 回报函数** | 元学习自动搜索 **return function**、基于反事实的探索度量、协同探索奖励、ROI 最大化的在线决策框架。 | 6‑《Learning Efficient and Effective Exploration Policies with Counterfactual Meta Policy》、9‑《Beyond Exponentially Discounted Sum: Automatic Learning of Return Function》、78‑《Coordinated Exploration via Intrinsic Rewards for Multi‑Agent Reinforcement Learning》 |
| 6 | **半监督学习 & 少标注学习** | 理论上何时 **unlabeled data** 能提升学习速率，半监督方法的综述与新进展。 | 8‑《A Review of Semi Supervised Learning Theories and Recent Advances》、45‑《When can unlabeled data improve the learning rate?》 |
| 7 | **模型压缩、硬件感知 & 资源受限部署** | 自动化结构裁剪、神经网络在 MCU / 移动端的适配、NAS + 剪枝、卷积层去相关化、稀疏架构搜索。 | 20‑《CompactNet: Platform‑Aware Automatic Optimization for Convolutional Neural Networks》、73‑《SpArSe: Sparse Architecture Search for CNNs on Resource‑Constrained Microcontrollers》、56‑《EfficientNet: Rethinking Model Scaling for Convolutional Neural Networks》 |
| 8 | **可解释性、可不确定性评估** | 解释模型决策的概念抽取、回归任务的 **uncertainty calibration**、对解释方法的可证可靠性、对齐层次结构的可视化。 | 44‑《EDUCE: Explaining model Decisions through Unsupervised Concepts Extraction》、19‑《Evaluating and Calibrating Uncertainty Prediction in Regression Tasks》、71‑《Certifiably Robust Interpretation in Deep Learning》 |
| 9 | **理论分析 & 算法复杂度** | SGD 学习函数复杂度的演化、特征条件对 TD‑类方法的收敛性、利用计算硬度实现对抗鲁棒、二阶收敛与 NTK 视角。 | 13‑《SGD on Neural Networks Learns Functions of Increasing Complexity》、25‑《Conditions on Features for Temporal Difference‑Like Methods to Converge》、3‑《Adversarially Robust Learning Could Leverage Computational Hardness》 |
| 10| **其它新颖方法** | 多教师蒸馏、自动特征选择、稀疏图表示、可微分排序、Kirszbraun 延拓等。 | 4‑《Amalgamating Filtered Knowledge: Learning Task‑customized Student from Multi‑task Teachers》、10‑《Efficient Wrapper Feature Selection using Autoencoder and Model Based Elimination》、47‑《Differentiable Ranks and Sorting using Optimal Transport》 |

> **总体趋势**： 2019‑05‑28 的 cs.LG 版面呈现出 **跨模型（从底层优化到高层推理）** 与 **跨应用（从硬件到安全）** 的强烈融合。理论与系统实现并重，尤其是 **“计算硬度 ↔ 对抗鲁棒性”**、**“元学习 ↔ 回报函数/探索策略”**、以及 **“硬件感知自动压缩 ↔ 可解释性”** 成为本日的关键交叉点。

---

## Ⅱ 代表性工作深度解读

### 1. 逆矩阵分布式估计 —— *Determinantal Averaging*（论文 1）

- **核心贡献**：针对分布式 Newton 方法中出现的 **inversion bias**（局部 Hessian 逆的平均不等于全局 Hessian 逆），提出 **determinantal averaging**。该方法将每个本地 Newton 步的权重设为本地 Hessian **行列式** 的比例，再进行加权平均，从而在分区数趋于无穷时 **渐近一致**（即恢复真实 Newton 步）。  
- **技术亮点**：  
  - 证明了 **determinant 与 adjugate 的期望等式** 与 **矩阵随机变量的矩**，为方法提供严格的数学基础。  
  - 适用于任何线性变换的矩阵逆（如逆协方差的 trace），可直接用于 **不确定性量化**。  
- **实验**：未在摘要中列出具体实验，但理论分析已覆盖分布式 Newton 的收敛性。

### 2. 单网络持续学习 —— *Progressive Segmented Training (PST)*（论文 2）

- **核心贡献**：在 **单模型**（single‑head）上实现 **continual learning**，通过 **模型分段**（重要参数冻结 + 次要参数保留）利用网络的冗余容量防止灾难性遗忘。  
- **方法细节**：  
  - 参数划分为 **重要组**（冻结）与 **次要组**（保留以备后续任务使用），不采用额外正则化。  
  - 引入 **固定容量记忆**（少量历史样本）帮助新任务学习。  
- **实验**：在 CIFAR‑10 / CIFAR‑100 上的 **single‑head** 评估取得 **state‑of‑the‑art** 精度，且分段训练显著提升计算效率。

### 3. 对抗鲁棒性 ↔ 计算硬度（论文 3）

- **核心思想**：将 **密码学的计算硬度** 引入对抗鲁棒学习的理论框架。证明在某些学习任务上，若攻击者受 **多项式时间** 限制，则只能在 **破坏标准密码假设** 的前提下成功生成对抗样本；而 **信息论最强**（无计算限制）的攻击者则可以轻易找到小扰动。  
- **理论意义**：首次展示 **“计算可行性”** 能够区别 **信息论鲁棒性** 与 **计算鲁棒性**，并进一步证明若存在此类任务，则 **NP** 的平均‑case 难度必然成立。  
- **潜在影响**：为 **基于硬度的对抗防御**（类似密码学）提供了初步可行性。

### 4. 拉普拉斯池化图网络（LaPool）—— (论文 5)

- **核心贡献**：提出 **LaPool (Laplacian Pooling)**，一种 **层次式、可解释的图池化** 方法，兼顾 **节点特征** 与 **图结构**（拉普拉斯矩阵），解决了 GNN 在分子属性预测中难以捕获子结构重要性的缺陷。  
- **实验**：在 **分子图** 预测任务上超过最近 GNN 基准，同时在非分子图任务上保持竞争力；加入 **对抗自编码器** 后还能生成合法新分子。  
- **解释性**：池化过程直接对应图的 **拉普拉斯特征**，帮助科研人员定位关键分子子结构。

### 5. 元学习的 **Return Function**（论文 9）

- **核心问题**：经典 RL 使用 **指数折扣** 的回报函数，但不同的回报形式可能极大影响学习速度。  
- **方法**：设定 **通用数学形式** 的回报函数，利用 **元学习**（在多个任务上共同优化）自动搜索最优回报。  
- **实验**：在专门设计的 **迷宫环境** 与若干 **Atari** 游戏上验证，学习的回报函数显著提升收敛速度，表明 **“回报函数也是可学习的超参数”**。

### 6. 软正则化的 **UCL**（论文 15）

- **核心贡献**：在 **贝叶斯在线学习** 框架下，引入 **node‑wise uncertainty** 代替每个权重的独立正则化系数，大幅降低存储开销；再通过 **两项正则**（冻结过去任务重要参数 + 控制新任务学习参数）实现 **可逆忘记**（graceful forgetting）。  
- **实验**：在 CIFAR‑10/100、CartPole 等 **监督学习** 与 **终身强化学习** 基准上均优于最新方法。

### 7. 图匹配用于跨语言 KG 对齐（论文 14）

- **创新点**：将每个实体的 **topic entity graph**（局部子图）视为匹配单元，使用 **图‑attention** 进行 **实体‑实体 匹配**，并在 **图层级** 上聚合局部匹配得到全局对齐向量。  
- **结果**：在公开跨语言 KG 数据集上比前沿方法提升显著，验证 **局部结构信息** 对跨语言实体对齐的重要性。

### 8. 硬件感知自动压缩 —— *CompactNet*（论文 20）

- **核心思路**：在 **平台模拟器** 引导下，**逐层剪枝** 预训练 CNN（如 MobileNetV2），直至达到指定 **speed‑up** 目标；剪枝过程基于 **冗余滤波器** 检测，保持甚至提升分类精度。  
- **实验平台**：华为 Mate10 手机的 **ARM CPU** 与 **Cambricon‑1A NPU**，实现 **最高 1.8×** 的核计算加速。  

### 9. 可微分排序 & OT（论文 47）

- **方法**：将 **排序** 表述为 **一维 optimal transport**（OT）问题，对目标分布加 **熵正则** 并用少量 **Sinkhorn** 迭代求解，得到 **可微分的排序、CDF、分位数**（称为 **S‑sort / S‑CDF / S‑quantile**）。  
- **应用**：在 **量化回归、top‑k 准确率** 等场景实现 **梯度可传递** 的排序操作，性能超越近期 **NeuralSort**。

---

## Ⅲ 新颖方法亮点（按技术维度归类）

| 技术维度 | 亮点方法 | 关键创新 | 适用场景 |
|----------|----------|----------|----------|
| **逆矩阵加权** | Determinantal Averaging（1） | 用 **行列式权重** 消除分布式逆偏差 | 分布式 Newton、协方差不确定量化 |
| **二阶加速** | Gram‑Gauss‑Newton (GGN)（21） | 将 **NTK** 与 **二阶信息** 融合，批量版仍保证 **二次收敛** | 大规模回归、深层宽网络 |
| **模型分段** | PST（2） | **任务分段 + 记忆**，单网络实现多任务 | 在线学习、机器人系统 |
| **不确定性正则** | UCL（15） | **节点不确定性** 替代 per‑weight 正则；两种额外正则实现 **稳定+塑性** | 监督、终身 RL |
| **对抗防御** | AT²L（27）| 将 **Triplet Loss** 融入 **adversarial training**，使对抗样本成为 **anchor** | 图像分类、鲁棒性提升 |
| **矩阵估计防御**| ME‑Net（58）| 随机丢弃像素 + **矩阵估计** 重构，破坏对抗噪声结构 | 多数据集的图像分类防御 |
| **图池化** | LaPool（5）| 基于 **Laplacian** 的可解释层次池化，兼顾结构与特征 | 分子属性预测、药物设计 |
| **跨语言 KG 对齐** | Graph‑Matching NN（14）| 引入 **topic entity graph** + **图注意力** | 多语言知识图谱融合 |
| **元学习回报** | Auto‑Learn Return (9) | 通过 **元学习** 搜索最优回报函数形式 | RL 中加速策略学习 |
| **计数学习** | Counterfactual Meta‑Policy (6) | 用 **反事实度量** 评估探索价值，元学习得到探索策略 | 高维控制 (MuJoCo) |
| **可微分排序** | Differentiable Ranks (47) | 将排序映射为 OT，加入 **熵正则** → **S‑sort** | 排名、量化回归、k‑NN |
| **特征选择** | AMBER（10） | **Autoencoder**
