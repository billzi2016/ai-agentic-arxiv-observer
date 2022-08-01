# 2022-07-28 · cs.LG · Part 1/1

> 论文数：34 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑07‑28 cs.LG（机器学习）每日研究动态报告**  
（共 34 篇论文，报告基于全部摘要，严格不添加未出现的信息）

---

## Ⅰ. 当日研究热点概览

| 热点方向 | 主要研究主题 | 代表性工作（本文） |
|----------|--------------|-------------------|
| **生物序列与公共卫生** | 病毒宿主预测、病毒进化分析 | 1. *Dive into Machine Learning Algorithms for Influenza Virus Host Prediction* |
| **一次（单遍）学习 / 流式学习** | 在数据流场景下仅一次遍历完成模型训练，兼顾记忆保持 | 2. *ORFit: One‑Pass Learning via Bridging Orthogonal Gradient Descent and Recursive Least‑Squares* |
| **不平衡半监督学习** | 结合伪标签与类别不平衡的偏差自适应 | 3. *Imbalanced Semi‑supervised Learning with Bias Adaptive Classifier* |
| **大规模域泛化** | 处理上百个源域，降低跨域 spurious correlation | 4. *Diversity Boosted Learning for Domain Generalization with Large Number of Domains* |
| **数据高效训练（Coreset）** | 通过二阶信息构造小规模、保质的训练子集 | 5. *Adaptive Second Order Coresets for Data‑efficient Machine Learning* |
| **联邦学习（FL）与边缘计算** | 海底物联网、部分客户端参与的方差控制 | 6. *Federated Learning for IoUT*；11. *FedVARP* |
| **时间序列分割** | 完全无超参数、自动检测变化点 | 7. *ClaSP – Parameter‑free Time Series Segmentation* |
| **复杂事件处理（CEP）+ 强化学习** | 自动挖掘多变量 CEP 规则，降低人工标注 | 8. *Unsupervised Frequent Pattern Mining for CEP* |
| **学习理论硬件** | 基于格问题的半容错学习、Massart 噪声下的半监督学习 | 9. *Hardness of Agnostically Learning Halfspaces…*；20. *Cryptographic Hardness of Learning Halfspaces with Massart Noise* |
| **图神经网络（GNN）在工业/推荐/交通等** | 体育结果预测、个性化路由、用户表征 | 10. *Graph Neural Networks to Predict Sports Outcomes*；21. *Learning Personalized Representations using Graph Convolutional Network* |
| **模型压缩感知训练** | 训练阶段即考虑剪枝/量化的稳健性 | 16. *CrAM: A Compression‑Aware Minimizer* |
| **强化学习与马尔可夫博弈** | 多智能体协同学习、递归 regret 最小化 | 17. *Regret Minimization and Convergence to Equilibria in General‑sum Markov Games* |
| **公平性、多属性公平** | 在高维敏感属性下实现等价误差 | 24. *Multiple Attribute Fairness: Application to Fraud Detection* |
| **解释性与拓扑分析** | 用拓扑数据分析 (TDA) 可视化深度模型预测结构 | 25. *Topological structure of complex predictions* |
| **多模态生成与合成数据** | 时序合成、跨域视频逆强化学习 | 31. *Sequential Models in the Synthetic Data Vault*；22. *Graph Inverse Reinforcement Learning from Diverse Videos* |
| **动力系统与 Reservoir Computing** | 学习共存吸引子、预测多尺度动力学 | 12. *Learning unseen coexisting attractors* |
| **医学/交通安全预测** | 行人与车辆冲突风险、用 GRU 预测电价 | 15. *A Probabilistic Framework for Estimating the Risk of Pedestrian‑Vehicle Conflicts*；19. *Electricity Price Forecasting Model based on Gated Recurrent Units* |
| **对抗学习与算法鲁棒性** | 通过压缩感知、二阶核、正则化等提升模型鲁棒性 | 16. *CrAM*；5. *AdaCore* |
| **其他** | 机器人游戏控制（NEAT+RL）、推荐系统属性影响、深度学习与假设检验等 | 14, 18, 23 等 |

> **总体趋势**：① **一次学习/流式学习** 正在突破传统多遍迭代的训练模型，适配边缘设备与隐私约束；② **数据高效/二阶 Coreset** 与 **压缩感知优化** 并行发展，目标是“少数据/少参数”。③ **跨域/多域** 方法通过 **DPP**、**双层抽样** 等手段在大规模域集合上仍能保持泛化。④ **图神经网络** 正从传统推荐扩展到体育、网络路由等任务，强调 **置换不变性** 与 **交互权重可学习**。⑤ **公平性** 与 **可解释性**（拓扑可视化、假设检验）受到关注，体现了机器学习向安全、透明、合规方向的延伸。  

---

## Ⅱ. 代表性工作深度解析

### 1. ORFit（一次学习）  
- **核心贡献**：提出 **Orthogonal Recursive Fitting (ORFit)**，在每次收到新样本时，参数更新方向与过去梯度正交，从而“完美拟合新样本且不破坏旧样本预测”。  
- **技术亮点**：等价于 **递归最小二乘（RLS）**，但计算和存储复杂度从 **O(p²)**（p 为参数维度）降为 **O(p)**；通过 **增量主成分分析 (IPCA)** 进一步压缩记忆，使得更新在 **主成分子空间** 中进行，理论上是 **minimax‑optimal** 的忘记最小化方案。  
- **实验**：在线性和深度（高度过参数化）模型上均表现出与多遍 SGD 收敛点相同的效果。  
- **意义**：为 **隐私保护、边缘计算、在线学习** 场景提供了可行的“一次遍历”训练方法。

### 2. Adaptive Second‑Order Coreset (AdaCore)  
- **核心贡献**：利用 **二阶曲率（Hessian）** 的指数移动平均估计，以 **加权子集（coreset）** 近似 **全梯度预调**，实现 **数据高效训练**。  
- **理论保证**：对多种一阶、二阶优化器提供 **收敛误差上界**，确保子集训练的模型误差与全数据训练相差可控。  
- **实验**：在 **Logistic Regression、全连接网络** 上比随机子集快 **2.9×（相较全量）**、比随机子集快 **4.5×**，且模型精度基本保持。  
- **意义**：为 **大规模数据** 的 **快速预训练**、**资源受限训练**（如移动端）提供了可靠的子集采样框架。

### 3. Diversity‑Boosted Domain Generalization (DOMI)  
- **核心贡献**：在 **大规模域（>100）** 的情形下，使用 **Determinantal Point Processes (DPP)** 选取 **信息量最大** 的域子集，对 **两层抽样（Two‑level Sampling）** 进行优化，降低 **\(O(n^2)\)** 的配对计算成本。  
- **创新点**：同时缓解 **域侧** 与 **对象侧** 的 **spurious correlation**（伪相关），提升 **Rotated MNIST、Fashion MNIST、iWildCam** 上的 DG 表现。  
- **意义**：展示了 **多域数据** 下 **高效抽样 + 多样性** 可以显著提升模型对 **分布漂移** 的鲁棒性。

### 4. CrAM（压缩感知优化器）  
- **核心贡献**：在 **训练阶段** 融入压缩（剪枝/量化）信息，使得 **局部损失行为** 对压缩操作 **平稳**；模型可在 **一次性剪枝** 到 **70‑80% 稀疏度** 时几乎不损失精度，90% 稀疏度时仍仅失 **≈1%**。  
- **实验**：在 **ImageNet ResNet**、**BERT** 上验证；同时兼容 **半结构化 2:4 剪枝**（GPU 原生支持）。  
- **意义**：提供了 **训练即压缩** 的新思路，适用于 **部署前的快速模型瘦身**。

### 5. ClaSC（无超参数时间序列分割）  
- **核心贡献**：通过在每个候选切分点训练 **二分类时间序列分类器**，选取分割点使得分类器对两段子序列的区分度最高。  
- **参数自学习**：提出两套 **自适应算法** 自动推断 **segment homogeneity** 与 **change‑point数量**，实现 **“零超参数”**。  
- **实验**：在 **107 条 benchmark** 数据集上超过所有现有方法的 **准确率**，且运行速度快、可扩展。  
- **意义**：对 **工业监控、医疗信号、金融时序** 等需要自动变点检测的领域提供了“一站式”解决方案。

### 6. FedVARP & ClusterFedVARP（联邦学习方差降低）  
- **核心贡献**：在 **服务器端** 维持每个客户端最近一次的梯度更新——即使该客户端本轮未参与——用于 **替代** 缺失的更新，从而 **消除因部分客户端参与产生的方差**。  
- **ClusterFedVARP**：通过 **基于聚类的压缩** 将服务器记忆需求降低至 **O(k)**（k 为聚类数），性能几乎等同 FedVARP。  
- **实验**：在异构数据、非 i.i.d. 环境下显著提升收敛速度和最终准确率，超过 **FedAvg、SCAFFOLD** 等基准。  
- **意义**：解决了 **真实联邦场景**（客户端上线率低、网络不稳定）中常见的 **收敛误差**。

### 7. 5‑grams‑Transformer for Influenza Host Prediction  
- **核心贡献**：仅使用 **血凝素（HA）蛋白序列**，将其转化为 **位置特异性打分矩阵（PSSM）** 与 **词嵌入（word embedding）**，并在 **Transformer** 架构上使用 **5‑gram** 片段进行特征学习。  
- **实验结果**：在高层分类（病毒属）上 **AUCPR 99.54%**, **F1 98.01%**, **MCC 96.60%**；低层分类（亚型）上仍保持 **AUCPR 94.74%** 等高指标。  
- **意义**：展示了 **深度序列模型 + 位置特征** 在 **快速公共卫生监测** 中的强大潜力。

---

## Ⅲ. 新颖方法逐篇概览（按论文序号）

| 编号 | 方法名称 | 关键技术 / 关键创新点 | 适用任务 / 场景 |
|------|----------|----------------------|-----------------|
| 1 | 5‑grams‑Transformer | 5‑gram 片段 + Transformer + PSSM/Word‑Embedding | 病毒宿主预测（HA 序列） |
| 2 | ORFit (Orthogonal Recursive Fitting) | 正交梯度 + 类 RLS、IPCA 主成分 | 流式一次学习、在线更新 |
| 3 | Bias Adaptive Classifier | “Bias attractor” 轻量残差网络 + 双层学习 | 不平衡半监督学习（伪标签） |
| 4 | DOMI (Diversity‑boosted O‑two‑level Sampling) | DPP 采样 + 双层抽样 | 多域泛化（>100 域） |
| 5 | AdaCore | 二阶 Hessian 指数移动平均 + 加权 Coreset | 数据高效训练、加速 Convex/Non‑convex 优化 |
| 6 | FL for IoUT | 综述性工作，梳理 FL 在 **Underwater IoT** 中的挑战 | 海底传感、隐私保护 |
| 7 | ClaSC | 基于二分类器的变化点判别 + 自动参数学习 | 时间序列分段（无超参数） |
| 8 | REDEEMER | 强化学习 + 主动学习 + 新的 Policy Gradient 适用于高维 CEP | 自动发现复杂事件模式 |
| 9 | Hardness of Agnostic Halfspace Learning | 基于 **Worst‑case Lattice**（GapSVP/SIVP） 的下界 | 学习理论、半容错学习 |
|10 | GNN for Sports Outcome | **Sport‑agnostic 图表示** + GNN，保持 **置换不变性** | 美式足球、电竞赛果预测 |
|11| FedVARP / ClusterFedVARP | 服务器端维护每客户端最近更新 + 聚类压缩 | 联邦学习部分客户端参与 |
|12| Next‑generation Reservoir Computing | 移除多数元参数，利用 **随机特征映射**；对 **共存吸引子** 学习 | 动力系统预测、吸引子几何 |
|13| Best‑Response Diversity (BRDiv) | 依据 **回报兼容性** 衡量多样性，生成训练队友 | 自适应协作（Ad‑hoc Teamwork） |
|14| NEAT + RL on Flappy Bird | NEAT（进化拓扑）+ Deep Q‑Network 对比 | 强化学习/进化算法基准 |
|15| 基于 GP + Random Forest 的行人‑车辆冲突风险估计 | **高斯过程回归** 预测轨迹 + **随机森林** 预测驾驶员动作 | 交叉路口安全实时评估 |
|16| CrAM | **Compression‑Aware 目标函数**，在训练时考虑剪枝/量化的梯度扰动 | 模型压缩前的单步优化 |
|17| General‑sum Markov Game Regret Minimizer | 权重化 regret 最小化 + 路径长度控制 → 子线性 swap regret | 多智能体协同学习 |
|18| 用户属性在 Context‑aware 推荐中的影响 | 实验揭示属性有时降低 **多样性/覆盖率**，并量化信息泄露 | 推荐系统可解释性&隐私 |
|19| 基于 GRU 的电价预测 | 加入 **自适应噪声消除** + **稀疏自编码器（SAE）** 提取特征 | 能源市场需求响应 |
|20| 学习带 Massart 噪声的半空间的密码学硬度 | 归约到 **Learning‑with‑Errors (LWE)**，得到 **Ω(η)** 错误下界 | 统计学习理论、噪声模型 |
|21| PDRFE (Personalized Dynamic Routing Feature Encoder) | 构建 **异构边属性图**（用户‑技能），用 GCN 学习 | Alexa 客服路由、缺陷预测 |
|22| GraphIRL | 视频抽象
