# 2021-11-21 · cs.LG · Part 1/1

> 论文数：15 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑11‑21 cs.LG 研究动态报告  
（共 15 篇论文，全文基于标题‑摘要，未加入任何推测或未出现的信息）

---

## Ⅰ. 当日热点方向概览  

| 方向 | 代表性论文 | 关键技术关键词 |
|------|------------|----------------|
| 公平排序 & 机器学习 → 通过端到端约束优化实现**公平保证** | 1 | SPOFR、Predict‑Optimize、Fair‑Utility trade‑off |
| 深度概率估计 & 不确定性校准 | 2 | 高维概率估计、合成数据、经验概率校准 |
| 对抗鲁棒性 & 训练稳定性 | 3、4 | SVRE、梯度方差降低、局部线性、双重下降、FGSM‑AT |
| 分布式自监督学习 | 5 | 协作对比学习、特征融合、邻域匹配、非 IID |
| 硬件友好软max近似 | 6 | 查找表（LUT）近似、8‑bit、Attention 模型 |
| 网络表示学习全景综述 | 7 | 浅层嵌入、异构嵌入、GNN |
| 约束深度学习的可微投影 | 8 | 可微投影层、KKT 替代、图像分割 |
| 组合优化 + GNN + 强化学习 | 9 | Vulcan、紧凑图嵌入、DDQN |
| 主动遗忘机制 | 10 | P&PF 层、抑制神经元、内部/外部调节 |
| 医学影像不确定性校准 | 11 | 扩散张量、Monte‑Carlo dropout、损失衰减 |
| 增量/累积学习 | 12 | Accretionary Learning、模块化网络、无忘记 |
| 双层学习稀疏正则化 | 13 | BLORC、闭式梯度、对偶变分 |
| 离线强化学习理论壁垒 | 14 | 过覆盖（over‑coverage）、样本复杂度下限 |
| 动态结构分析的自适应 ANN | 15 | 自适应节点/层生成、SGD+BP、时程响应预测 |

> **总体趋势**  
> 1. **公平、可靠与安全**：从排序系统的公平约束 (Paper 1) 到对抗攻击的可迁移性 (Paper 3) 与训练过程的局部线性 (Paper 4)，研究者在寻求既满足性能又兼顾伦理、鲁棒性的学习框架。  
> 2. **不确定性量化**：Deep Probability Estimation (Paper 2) 与 Diffusion Tensor Uncertainty (Paper 11) 均在高维或医学场景下提供概率/不确定性的校准方法，体现机器学习向可解释、可信方向深化。  
> 3. **分布式与自监督**：在数据标注成本高的实际环境中，Paper 5 用协作对比学习克服非 IID，显示 **联邦/协作学习 + 自监督** 组合的升温趋势。  
> 4. **硬件‑算法协同**：Paper 6 通过极小查找表实现软max近似，证明在注意力模型占主流的今天，**硬件友好实现**成为推动大模型落地的关键。  
> 5. **图神经网络 + 强化学习**：Vulcan (Paper 9) 展示了 GNN 与深度强化学习结合求解 NP‑hard 组合优化的可行性，预示**学习式求解器**将在传统算法之外获得更广阔应用。  
> 6. **终身学习与结构可塑性**：主动遗忘 (Paper 10) 与累积学习 (Paper 12) 均在网络结构或训练机制上加入“忘记/增量”机制，体现 **从一次性训练向持续适应** 的转变。  
> 7. **理论壁垒探讨**：离线 RL 的样本复杂度下界 (Paper 14) 为安全关键领域提供了 **不可忽视的基本限制**，提示实践者在离线策略学习时需审慎设计覆盖与表示条件。  

---

## Ⅱ. 代表性工作深度剖析  

### 1. 公平排序系统的端到端学习框架  
**论文**：End-to-end Learning for Fair Ranking Systems  
**核心贡献**  
- 发行 **Smart Predict and Optimize for Fair Ranking (SPOFR)**，将**约束优化子模型**嵌入学习‑排序 pipeline。  
- 通过**预测‑优化一体化**，直接在训练阶段对**公平约束**（如曝光平等）进行硬性保证，而非事后调节。  
- 引入**fairness‑utility trade‑off** 参数，使研究者可在保持排名质量的同时细粒度控制公平度。  
**实验**：在公开排序基准上相较于已有公平学习‑排序方法，显著提升了公平性指标和整体排序性能。  

### 2. 深度概率估计与高维不确定性  
**论文**：Deep Probability Estimation  
**核心贡献**  
- 分析 **高维数据**（雷达图像、组织学切片、车载视频）上神经网络的概率输出，指出多数现有方法只关注**模型不确定性**（epistemic），而忽视**先验随机性**（aleatoric）。  
- 构建 **合成数据集**，提供可计算的真概率基准，用来评估不同校准指标（如 Brier score、ECE）。  
- 提出 **训练目标改进**：在损失函数中加入 **经验概率一致性正则**，促使网络输出与数据统计的经验概率匹配。  
- 在三项真实任务上均取得 **多数评估指标的领先**（如降 5%–10% 的 Brier score），并给出理论解释。  

### 3. 对抗攻击的梯度方差控制 & 训练过程中的局部线性  
#### 3.1 SVRE：降低梯度方差提升攻击迁移性  
**论文**：Stochastic Variance Reduced Ensemble Adversarial Attack for Boosting the Adversarial Transferability  
- 将 **ensemble 攻击** 视作 **随机梯度下降** 过程，指出不同模型梯度的方差会导致局部最优、迁移性下降。  
- 通过 **方差降低技术（SVRE）**，在每次迭代中对梯度进行校正，显著提升在 ImageNet 上的 **黑盒迁移成功率**（相较于均匀加权 ensemble 提升约 12%）。  

#### 3.2 局部线性、双重下降与灾难性过拟合  
**论文**：Local Linearity and Double Descent in Catastrophic Overfitting  
- 复现 **FGSM‑AT** 中的 **灾难性过拟合**（一次 epoch 即丧失鲁棒性），并实验验证 **保持高局部线性** 能**足以防止** 该现象，但 **并非必要**。  
- 引入 **Parseval 正则**（权重正交化）以提升局部线性，同时观察到 **双重下降（double descent）** 曲线在对抗训练过程中的出现，暗示模型容量与鲁棒性之间的复杂交互。  

### 4. 分布式自监督学习：协作对比学习框架  
**论文**：Decentralized Unsupervised Learning of Visual Representations  
- 针对 **非 IID**、每个客户端仅拥有少数类别的实际场景，提出 **Feature Fusion + Neighborhood Matching** 双层机制：  
  - **Feature Fusion**：服务器向每个客户端广播 **远程特征**，作为对比学习的正样本。  
  - **Neighborhood Matching**：客户端本地特征与远程特征进行 **邻域对齐**，促使全局特征空间聚类。  
- 在 **IID** 设置下性能提升 **11%**，在 **非 IID** 时接近中心化训练水平，验证了协作自监督的可行性。  

### 5. 注意力模型中的软max硬件近似  
**论文**：Efficient Softmax Approximation for Deep Neural Networks with Attention Mechanism  
- 通过 **Look‑Up Table (LUT)** 实现 **软max** 的 **8‑bit 近似**，只需约 **700 B** 存储。  
- 依据 **输入归一化** 后分子、分母范围稳定的特性，构造两张小 LUT：一个用于 **指数运算**，另一个用于 **除法归一化**。  
- 在 **DETR、Transformer、BERT** 等注意力模型上进行 **COCO、WMT、GLUE** 四大基准测试，**精度下降 ≤ 1.0%**，并显著降低硬件功耗与时延。  

### 6. 网络表示学习全景综述  
**论文**：Network representation learning: A macro and micro view  
- 系统归纳 **三大类**：  
  1. **浅层嵌入**（DeepWalk、node2vec 等）  
  2. **异构网络嵌入**（MetaPath2vec、HNE 等）  
  3. **基于图神经网络（GNN）** 的模型（GCN、GraphSAGE、GAT）  
- 对比 **理论基础**（随机游走、矩阵分解、消息传递）与 **实际应用**（社交推荐、交通网络、学术图谱），为后续工作提供 **方法选择指南**。  

### 7. 可微投影层用于约束深度学习  
**论文**：Differentiable Projection for Constrained Deep Learning  
- 将 **约束优化（KKT 条件）** 转化为 **可微投影层**，在前向传播中执行 **投影**，在反向传播中直接求导，省去求解 KKT 的高昂计算。  
- 在 **合成回归任务** 与 **PASCAL VOC 图像分割** 上实验，投影层方案在 **收敛速度和最终精度** 上均优于无约束基线与传统投影（求解时间降低 > 90%）。  

### 8. 用 GNN + 深度强化学习求解 Steiner 树问题  
**论文**：Vulcan: Solving the Steiner Tree Problem with Graph Neural Networks and Deep Reinforcement Learning  
- 设计 **紧凑图嵌入**：将 **路径变化信息** 编码为低维向量，显著压缩高维图结构。  
- 嵌入后交给 **双深度 Q 网络 (DDQN)**，在强化学习框架下学习 **构造 Steiner 树的策略**。  
- 在 **真实/合成图数据** 上对比传统启发式、近似算法，Vulcan 在 **解的质量** 与 **计算时间** 上均实现显著提升。  
- 进一步展示了 **通用性**：通过把 SAT、MVC、X3C 等 NP‑hard 问题映射为 Steiner 树，可直接使用同一模型求解。  

### 9. 主动遗忘机制在神经网络中的实现  
**论文**：Learning by Active Forgetting for Neural Networks  
- 引入 **“忘记层 (P&PF)”**，由 **抑制神经元** 组成，具备两套调节策略：  
  - **内部调节 (IRS)**：通过 **侧抑制** 调节抑制神经元自身的衰减率。  
  - **外部调节 (ERS)**：通过 **抑制机制** 调节激活神经元的衰减率。  
- 实验显示该层能够 **自适应结构**（自动决定隐藏层规模）、提升 **泛化**、实现 **长期记忆**，且对 **数据或参数扰动** 有较强鲁棒性。  

### 10. 扩散张量估计的预测不确定性校准  
**论文**：Diffusion Tensor Estimation with Uncertainty Calibration  
- 网络一次性输出 **张量估计 + 不确定性**：  
  - **数据依赖不确定性** 通过 **loss attenuation** 学习。  
  - **模型不确定性** 采用 **Monte‑Carlo dropout**。  
- 提出 **新颖的评估指标** 用于检查不确定性的校准程度。  
- 与 **最小二乘法** 与 **bootstrap** 方法对比，当测量次数少时，深度模型在 **准确度** 与 **不确定性校准** 上均更优，可用于 **偏差检测、域迁移识别、噪声强度评估**。  

### 11. 累积学习（Accretionary Learning）——模块化增长的 DNN  
**论文**：Accretionary Learning with Deep Neural Networks  
- **模块化网络结构**：新出现的类别通过 **新增模块** 接入，不需要整体重新训练。  
- 采用 **知识保持机制**（结构上冻结已有模块），防止 **灾难性遗忘**。  
- 在 **不断扩展的分类任务** 上，保持或提升 **总体精度**，且训练开销随类别增长呈 **线性** 而非指数。  

### 12. 双层学习稀疏正则化（BLORC）  
**论文**：Bilevel learning of l1-regularizers with closed-form gradients (BLORC)  
- 解决 **上层（学习正则化参数）/下层（稀疏重建）** 双层优化中的 **非光滑** 难题。  
- 利用 **下层变分的对偶问题** 获得 **闭式梯度** 表达式，避免数值微分的高成本。  
- 在 **自然图像去噪** 与 **1‑D 信号去噪** 实验中，学习到的 **稀疏算子** 超越手工设计的 L1 正则，且梯度计算速度 **快于自动微分**。  

### 13. 离线强化学习的根本性样本复杂度障碍  
**论文**：Offline Reinforcement Learning: Fundamental Barriers for Value Function Approximation  
- 证明 **仅有覆盖（concentrability）和可实现性（realizability）** 两个标准，仍不足以实现 **样本多项式** 规模的离线 RL。  
- 给出 **“过覆盖（over‑coverage）”** 现象：数据分布过宽导致价值函数估计误差放大，从而需要 **指数级样本**。  
- 对 **线性函数逼近** 的离线 RL，展示 **在线 vs 离线** 的样本复杂度差距可以 **任意大**。  
- 结果提醒离线 RL 必须在 **更强的覆盖条件** 或 **更丰富的函数逼近空间** 上寻找突破口。  

### 14. 动态非线性结构分析的自适应 ANN  
**论文**：Dynamic Analysis of Nonlinear Civil Engineering Structures using Artificial Neural Network with Adaptive Training  
- 构建 **自适应网络**：训练期间监测误差，若误差超过阈值则 **自动添加隐藏层/节点**（基于 **SGD + BP**）。  
- 采用 **tanh** 激活函数，初始网络规模极小，最终网络结构 **由训练过程决定**。  
- 在 **非线性剪切框架** 与
