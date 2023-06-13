# 2023-06-09 · cs.LG · Part 1/1

> 论文数：77 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑06‑09 **cs.LG** 研究动态报告  

> 本报告基于当日 arXiv（第 1/1 部分，共 77 篇）全部标题与摘要，严格遵循原文信息，不做任何捏造。文中专有名词、模型、数据集等均保留原英文形式。为帮助非专业读者，报告在每一小节后附有简要科普解释。  

---

## 一、热点方向概览  

| 方向 | 代表性论文（编号） | 研究动机 | 主要技术手段 |
|------|-------------------|----------|---------------|
| **1. 图神经网络（GNN）与可解释性 / 知识蒸馏** | 1、14、38、45 | ① 将拓扑感知的 GNN 知识可靠地迁移到轻量化 MLP；② 高效生成高保真解释；③ 提升 GNN 表达能力（路径聚合、图动力学先验）。 | 知识可靠性量化 + KRD 蒸馏；Removal‑based Attribution (LARA)；Path Neural Networks (PathNN)；Graph Dynamics Prior (GDP)。 |
| **2. 强化学习 (RL) 与离线 / 安全 / 解释** | 2、10、11、16、24、29、31、33、35、73、76 | ① 利用无监督表示提升样本效率；② 解决行为正则化的分布偏移；③ 通过多样化 replay 提升跨任务泛化；④ 提供可解释、对抗鲁棒的 RL 方案。 | 未来状态因果预测 + 特征去相关化 (SimTPR)；Iteratively Refined Behavior Regularization (IRBR)；Shapley Values for Explaining RL (SVERL)；EWoK 估计最坏转移核；Diffused Value Function (DVF)。 |
| **3. 隐私与差分隐私 (DP) 训练 / 超参数优化** | 4、12、48 | ① 在添加噪声与梯度裁剪的 DP 训练中保持模型性能；② 让超参数搜索也具备 DP 保障；③ 压缩全矩阵预条件子以降低 DP 优化成本。 | DP‑Sharpness‑Aware Training (DPSAT)；DP‑HyPO 自适应私有超参搜索；Error‑Feedback‑Compressed Preconditioners (EFCP)。 |
| **4. 联邦学习 (FL) 与多域 / 初始化** | 5、8、32、33、42 | ① 解决 FL 中的客户端漂移、跨域特征分布不一致；② 在通信受限场景下实现高效在线优化；③ 通过放宽初始化提升一致性。 | Zeroth‑order 在线优化 + 压缩通信；FedInit 阶段放宽初始化；FedWon 去除归一化层 + Scaled Weight Standardization；RTCA 对关键 agents 的鲁棒性测试。 |
| **5. 模型压缩、结构化稀疏与高效推理** | 21、31、49、68、70、71 | ① 在保持或提升精度的前提下降低 FLOPs、延迟、能耗；② 探索压缩对长尾类别的影响。 | $\ell_1/\ell_2$ 延迟代理；Prodigy 参数‑自由学习率估计；长尾效应分析；特征编程（Feature Programming）生成时序特征。 |
| **6. 物理驱动的神经算子、PDE 与仿真** | 7、34、44、45、55 | ① 在频域或流体动力学中嵌入对称性、物理先验；② 构建快速、可扩展的 CFD/湍流预测模型。 | 群等变 Fourier Neural Operator ($G$‑FNO)；C(NN)FD 实时轴向压缩机 CFD 替代；RANS‑PINN 融合 RANS 湍流模型；GDP 通过多步多项式滤波恢复真实交互图。 |
| **7. 因果推断、结构学习与反事实** | 13、19、45、68、71 | ① 在仅有观测数据的情况下进行可靠反事实推断；② 通过有限次干预高效发现因果图。 | 非线性分位回归 + 双层优化 (Counterfactual Inference)；$r$‑适应性因果发现算法；图动力学先验 (GDP)。 |
| **8. 数据高效的合并 / 迁移 / 主动学习** | 3、28、30、57、58 | ① 在不同数据集之间合并模型而不损失性能；② 动态调节主动学习批大小；③ 利用预测加速离散凸优化。 | 数据子集（核心集/凝聚）+ SPLIT‑CIFAR10 合并；自适应批大小的概率数值框架；M‑convex 函数最小化加预测；Intensity Profile Projection 持续时间序列表示。 |
| **9. 其他理论与方法创新** | 9、22、23、24、27、36、39、40、41、47、53、56、59、60、62、63、64、65、66、67、69、72、74、75 | 包括 **岭估计非线性变换**、**两层直方图处理异常/ heavy‑tail**、**稀疏/鲁棒 KPCA**、**解释一致性 via Ensemble**、**多任务时间序列自解释**、**超图学习在脑连接组学**、**高维 SVM 鲁棒化**、**在线学习带集合标签** 等。 |

> **总体趋势**：  
> 1. **跨模态/跨领域的高效学习** 正在成为主流：从图结构到时序信号、从隐私约束到多域同训，研究者不断寻找 **“少数据 + 强先验”** 的组合。  
> 2. **可解释性、可靠性与安全** 被持续强化，尤其在 RL、GNN、联邦学习等高风险应用场景中，提出 **理论保证 + 实证验证** 的双重手段。  
> 3. **学习预测 + 物理对称** 在 PDE、流体仿真、神经算子等领域显著提升了模型的通用性与收敛速度。  
> 4. **差分隐私 + 训练效率** 越来越多地与 **Sharpness‑Aware**, **预条件子压缩** 等技术结合，体现了对 **隐私-性能-计算三者平衡** 的需求。  

---

## 二、代表性工作深度解读  

### 1. **Graph Neural Networks：从知识蒸馏到解释 (论文[1], [14], [38], [45])**  

| 编号 | 关键贡献 | 方法核心 | 实验/数据集 | 亮点 |
|------|----------|----------|--------------|------|
| **[1] Quantifying the Knowledge in GNNs for Reliable Distillation into MLPs** | 首次系统量化 **GNN 中每个节点知识的可靠性**（信息熵对噪声的稳健性），并基于此进行 **可靠蒸馏**。 | - 计算每个节点的 **信息熵不变性**  <br> - 采用 **Knowledge‑inspired Reliable Distillation (KRD)**：为每个节点建模成为“可靠知识点”的概率并抽样供 MLP 学习。 | 7 个公开图数据集（Cora, Pubmed, …）和 3 种 GNN 架构（GCN, GraphSAGE, GAT）。 | KRD 使 MLP 相比普通 MLP 提升 **12.62%**，且在多数情况下 **超过教师 GNN**（+2.16%）。|
| **[14] Efficient GNN Explanation via Learning Removal‑based Attribution (LARA)** | 提出 **移除式归因（removal‑based attribution）** 并学习生成，可在 **前向一次** 生成高保真解释，显著提升解释效率。 | - 通过 **子图抽样** 加速训练； <br> - 解释质量通过 **归因‑保真度** 理论关联。 | 6 个基准图数据集（包括大规模 **ogbn‑arxiv**）。 | 在 **ogbn‑arxiv** 上 **3.5 倍** 更快且保真度更高；源码已公开。 |
| **[38] Path Neural Networks (PathNN)** | 通过 **聚合路径信息**（单最短、全最短、所有简单路径）提升 GNN **表达能力**，突破 1‑WL 局限。 | - 三种路径聚合策略； <br> - 理论证明两种变体 **严格强于 1‑WL**，最强变体可区分 3‑WL 仍混淆的图。 | 多个图分类/回归基准（PROTEINS, ZINC 等）。 | 在多数基准上 **超越** 传统 GNN，展示了 **路径‑层次信息** 的价值。 |
| **[45] A Graph Dynamics Prior for Relational Inference (GDP)** | 引入 **图动力学先验 (Graph Dynamics Prior)**：利用 **多步多项式滤波** 的误差放大特性，引导学习真实交互图。 | - 同时训练 **一阶 GNN** 与 **多步多项式 GNN** 共用拓扑； <br> - 对**采样率不足**表现鲁棒。 | 合成动力系统数据（六种 PDE）| 在 **远低采样率** 下仍能恢复准确的交互图，代码已公开。 |

> **科普**：  
> - **GNN** 可视作在图上“信息传递”的神经网络，**蒸馏** 就是把“强大但慢”的 GNN 知识压缩到“轻量” MLP；**解释** 则是回答“模型是怎么决定节点重要性的”。  
> - **PathNN** 像给每个节点配备“路线图”，不仅看相邻邻居，还考虑从节点出发的多个路径，从而捕捉更细粒度的结构。

---

### 2. **强化学习：表示学习、离线安全与可靠性 (论文[2], [10], [11], [16], [24], [29], [31], [33], [35], [73], [76])**  

| 编号 | 关键贡献 | 方法核心 | 实验/任务 | 亮点 |
|------|----------|----------|-----------|------|
| **[2] On the Importance of Feature Decorrelation for Unsupervised Representation Learning in RL** | 通过 **特征去相关化** 防止无监督 RL 表示的 **崩塌**，提升 Atari‑100k 采样效率。 | - 未来状态因果预测 + **SimTPR**：在潜在空间上对特征做去相关化。 | Atari 100k 基准 | 与 SOTA 方法对比 **显著提升** 采样效率。 |
| **[10] Iteratively Refined Behavior Regularization for Offline RL** | 在离线 RL 中 **迭代细化行为正则化**，提升对离线数据分布的鲁棒性，并理论证明在表格情形下可学到 **in‑sample 最优策略**。 | - 采用 **保守策略迭代** + 循环更新参考策略。 | D4RL 基准（48 任务） | 超越多数离线 RL SOTA，代码改动极少。 |
| **[11] The Role of Diverse Replay for Generalisation in RL** | 实证并数学证明 **Replay Buffer 多样性** 对 **跨任务零样本泛化** 的正向影响。 | - 增加 **转移可达（reachable）** 状态多样性； <br> - 评估可达与不可达任务的泛化差异。 | 多任务 RL 环境（Meta‑World 等） | 首次从 **理论** 与 **实验** 双向阐释 replay 多样性的重要性。 |
| **[16] Self‑Paced Absolute Learning Progress (SPALP)** | 将 **自节奏学习** 与 **绝对学习进度（ALP）** 结合，减少对已学任务的重复计算，提升 Curriculum RL 效率。 | - 基于 **深度自节奏（Self‑Paced）** 正则化； <br> - 在 3 种环境中对比原 ALP。 | Mini‑Grid、Meta‑World、其他 | 在 2/3 环境中 **更快收敛**，保持与 ALP 同等性能。 |
| **[24] Explaining Reinforcement Learning with Shapley Values (SVERL)** | 为 RL 策略提供 **基于 Shapley 值的解释框架**，并指出以往方法的局限。 | - 通过 **博弈论 Shapley** 计算每个状态特征对策略价值的贡献。 | 多个 Atari/离线任务 | 解释与人类直觉一致，提供 **解释可靠性** 的定量评估。 |
| **[29] Bring Your Own (Non‑Robust) Algorithm to Solve Robust MDPs by Estimating The Worst Kernel (EWoK)** | 提出 **EWoK**：在任何已有 RL 算法外层包装 **最坏转移核估计**，实现 **鲁棒 MDP** 求解。 | - 在线估计最坏转移核； <br> - 兼容任何 **非鲁棒** RL 算法。 | 从 CartPole 到 DeepMind Control Suite 高维任务 | 在所有实验中 **显著提升** 鲁棒性，展示了 “插件式” 兼容性。 |
| **[31] Detecting Adversarial Directions in Deep RL to Make Robust Decisions** | 通过 **局部二次近似** 检测策略梯度的 **不鲁棒方向**，实现对抗安全检测。 | - 计算 **策略损失的 Hessian** 近似； <br> - 依据阈值切断潜在攻击。 | ALE（Atari）多种对抗攻击 | 在 **针对特意优化的对抗方向** 场景仍保持有效。 |
| **[33] Time Series Continuous Modeling for Imputation and Forecasting with Implicit Neural Representations** | 使用 **隐式神经表示 (INR)** 对时间序列进行 **连续建模**，自然处理不规则采样、缺失与多传感器对齐。 | - 条件 INR + **元学习** 调节模块； <br> - 同时支持 **插值、外推**。 | 多个真实时序基准 | 在 **插值与预测** 上均达到 SOTA，展示了 **统一框架** 的优势。 |
| **[35] TreeDQN: Sample‑Efficient Off‑policy RL for Combinatorial Optimization** | 将 **Branch‑and‑Bound** 的树结构建模为 MDP，使用 **离线 DQN** 优化几何均值目标，显著降低样本需求。 | - 证明 **Bellman 收敛** 对树 MDP 成立； <br> - 采用 **几何均值回报** 目标函数。 | 合成组合优化任务 + ML4CO 竞赛任务 | 比传统 **on‑policy** 方法快 **10×**，且在实际任务中 **显著领先**。 |
| **[73] Near‑optimal Conservative Exploration under Episode‑wise Constraints** | 在每个学习回合都保持 **保守性能阈值**（不低于基线），提出 **StepMix**（混合策略）与 **EpsMix**。 | -
