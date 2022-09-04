# 2022-08-30 · cs.LG · Part 1/1

> 论文数：44 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑08‑30 cs.LG 每日研究动态报告  

## 1. 当日热点方向概览  

| 热点方向 | 关键议题 | 代表性论文（编号） |
|---|---|---|
| **优化算法与收敛理论** | Frank‑Wolfe 速度提升、交替最小化（AM）收敛速率、DAG 连续约束、低维投影、数值稳定性 | ①、②2、22、40 |
| **自动机器学习 / 神经架构搜索 (AutoML‑NAS)** | 低成本 NAS、一次性硬件约束搜索、自动化模型集成、硬件感知搜索 | ③、8、32、41 |
| **图神经网络 & 时序图学习** | 分子属性预测、时空图对齐、变量曲率黎曼空间、药物‑药物相互作用 | 4、9、43、44 |
| **因果表示学习 & 域适应** | 潜在因果变量可辨识、潜在协变量迁移、超大模型微调理论、跨域分布度量 | 15、16、11、14 |
| **隐私、可解释性 & 公平性** | 完全贝叶斯优化、可解释的回收（recourse）与“被遗忘权”、差分隐私上下文束、联邦学习异构设备 | 2、14、38、42 |
| **强化学习与分布式学习** | 延迟约束调度、分布式 RL 集成、模型基 RL 与抽象观测、基于 SINDy 的物理模型学习 | 10、25、30、36 |
| **数据稀缺‑生成模型 & 正则化** | 限量数据的生成模型、正则化与非可转移预训练模型、自动弱监督基准 | 13、27、24 |
| **低比特量化 & 硬件加速** | 自适应数值数据类型 (ANT)、硬件友好量化、GPU 集群推理调度 | 20、26、8 |
| **跨领域应用** | 肥胖‑EEG 脑网络、葡萄酒质量预测、动态停车收费、EV 共享车队调度、欺诈检测基准、大规模平面连杆数据集、时间序列预测 (Persistence Init) | 5、6、18、44、31、39、19 |

> **总体趋势**：  
> - **算法层面**：对经典优化器（Frank‑Wolfe、AM）进行二阶或自适应改进，以削弱对样本规模 \(n\) 的线性依赖；在结构约束（DAG、低秩）上引入更高阶的矩阵幂近似。  
> - **AutoML 与 NAS**：从“一次搜索”到“一次训练”再到“一次推理”，强调 **硬件感知** 与 **时延约束**；一体化的模型集成与 GPU‑cluster 调度实现了训练/推理资源的最小化。  
> - **图模型**：从单一图卷积向 **层次信息、变量曲率、子图解释** 演进；医药、网络安全等领域的 **可解释性** 成为重点。  
> - **因果 & 域适应**：通过 **潜在变量调制** 与 **协变量迁移** 为跨域学习提供可辨识的理论保障；针对大模型微调提出 **两阶段扩散过程** 与 **新型域差距度量**。  
> - **隐私与公平**：完全贝叶斯优化、差分隐私上下文、算法回收的 “被遗忘” 效果，以及 **联邦学习中异构设备的动态子模型** 成为实际部署的核心挑战。  
> - **强化学习**：从 **延迟约束** 的 POMDP 设定到 **抽象观测** 的模型基 RL，再到 **物理动力学（SINDy）** 的极少轨迹学习，体现了 RL 在 **高效样本利用** 与 **可解释控制** 两个方向的同步突破。  

---

## 2. 代表性工作详细解读  

### 2.1 优化算法与收敛理论  

| 编号 | 题目 | 关键贡献 |
|------|------|----------|
| **[1]** | *Using Taylor‑Approximated Gradients to Improve the Frank‑Wolfe Method for Empirical Risk Minimization* | - 将 **二阶平滑**（如最小二乘、Logistic loss）用于 **Taylor 系列近似梯度**，在 Frank‑Wolfe 的线性子问题上降低对样本数 \(n\) 的线性依赖。<br>- 同时提出 **自适应步长** 方案并给出收敛保证（凸/非凸均可获得最优速率）。<br>- 在真实二分类任务上实现 **40‑60%** 的训练加速。 |
| **[22]** | *Convergence Rates of Training Deep Neural Networks via Alternating Minimization Methods* | - 为 **交替最小化 (AM)** 在深度网络训练中的 **非单调 j‑步充分下降** 条件提供统一收敛框架。<br>- 利用 **Kurdyka‑Łojasiewicz (KL) 指数** \(\theta\) 给出局部收敛速率（\(R\)-线性、子线性均可推导）。 |
| **[40]** | *Truncated Matrix Power Iteration for Differentiable DAG Learning* | - 通过 **截断矩阵幂迭代** 近似 DAG 约束的几何级数，**放大高阶项系数**（在谱半径 < 1 时数值安全），显著提升结构恢复精度。<br>- 在多个基准上结构 Hamming 距离提升 **3 倍** 以上。 |
| **[2]** (侧面) | *The case for fully Bayesian optimisation in small-sample trials* | - 论证 **ML‑II** 在小样本下易失效，提倡 **完全贝叶斯**（FBO）方法的 **鲁棒性** 与 **实现成本几乎为零**。虽然是 BO 而非传统优化，但对 **小样本极端情形** 的优化策略具有启发意义。 |

**创新点对比**：  
- **[1]** 把 **二阶信息** 直接嵌入一阶 Frank‑Wolfe，兼顾 **计算效率** 与 **收敛最优**；  
- **[22]** 用 **KL 幂指数** 统一了此前分散的 AM 收敛分析，提供 **可调节的局部速率**；  
- **[40]** 则在 **约束连续化** 方面突破了“高阶系数必须小”的传统假设，利用 **谱半径** 把控数值安全。  

---

### 2.2 自动机器学习 & 神经架构搜索  

| 编号 | 题目 | 关键贡献 |
|------|------|----------|
| **[3]** | *Neural Architecture Search for Improving Latency‑Accuracy Trade‑off in Split Computing* | - 提出 **NASC**：在 **Split Computing** 场景下同时搜索网络结构 **和** **切分点**，使用 **一-shot NAS**（无需重复训练）实现 **通信延迟降低 40‑60%**，精度轻度下降。 |
| **[8]** | *A Deep Neural Networks ensemble workflow from hyperparameter search to inference leveraging GPU clusters* | - 将 **asynchronous Hyperband** 用作 **多样化模型池** 生成器，随后基于 **多目标贪心** 选取在 **精度‑推理成本** 上平衡的子集。<br>- 进一步提出 **GPU‑cluster 推理分配优化** 算法，实现训练/推理全链路资源利用率提升。 |
| **[32]** | *You Only Search Once: On Lightweight Differentiable Architecture Search for Resource‑Constrained Embedded Platforms* | - 设计 **LightNAS**：一次性搜索即能满足 **多种硬件约束**（如延迟、能耗），通过 **轻量级硬件感知** 损失函数取代传统的多轮手动调参。 |
| **[41]** | *Nonparametric and Online Change Detection in Multivariate Datastreams using QuantTree*（虽非 NAS，但属于 **一次性模型建构**） | - 引入 **QuantTree‑EWMA**，在 **极少且动态** 的训练样本上即可构建可靠的 **异常检测模型**，并提供 **ARL\(_0\)** 保证，体现了 **一次学习‑长期监控** 的理念。 |

**共性**：  
- **一次性/一次搜索**：NASC、LightNAS、AutoML‑ensemble 均强调 **搜索成本的极度压缩**。  
- **硬件感知**：在 **延迟、能耗、GPU 资源** 上加入约束，使模型在 **嵌入式/云‑GPU** 环境中可直接部署。  

**差异亮点**：  
- **NASC** 关注 **模型‑通信分割点的协同**；  
- **LightNAS** 通过 **硬件约束的显式正则化** 实现一次搜索；  
- **AutoML‑ensemble** 侧重 **构建大规模模型库** 并在 **推理阶段** 再进行 **成本‑精度多目标优化**；  
- **QuantTree‑EWMA** 则把 **非参数统计** 与 **在线更新** 结合，体现“一次建模、持续监控”。  

---

### 2.3 图神经网络、时序图与药物/网络安全应用  

| 编号 | 题目 | 关键贡献 |
|------|------|----------|
| **[4]** | *HiGNN: Hierarchical Informative Graph Neural Networks for Molecular Property Prediction Equipped with Feature‑Wise Attention* | - 引入 **层次化图结构**（分子 + BRICS 片段）并结合 **特征通道注意力**，提升对 **子图重要性** 的感知。<br>- 在多项药物发现基准上取得 **SOTA**；提供 **分子‑片段相似度** 解释机制。 |
| **[9]** | *A Self‑supervised Riemannian GNN with Time Varying Curvature for Temporal Graph Learning* | - 在 **黎曼流形** 上实现 **时间可变曲率**（从正到负再到零）的嵌入，捕获图随时间的几何变化。<br>- 采用 **自监督 reweighting 对比** 与 **Ricci curvature 边自监督学习**，无需标签即可学习。 |
| **[43]** | *Graph Distance Neural Networks for Predicting Multiple Drug Interactions* | - 均衡 **节点距离信息** 与 **边属性**，在 **ogb‑ddi** 上取得 **Hits@20=0.9037**，验证了 **距离感知消息传递** 对 DDI 预测的有效性。 |
| **[44]** | *Improving Operational Efficiency In EV Ridepooling Fleets By Predictive Exploitation of Idle Times* | - 使用 **Graph Convolutional Networks** 预测车辆空闲窗口，结合 **线性指派** 优化车辆‑充电站匹配，实现 **收益提升 5%+、延迟下降 4.68%**，并降低电网峰值负荷 **17.39%**。 |
| **[28]** | *Associative Learning for Network Embedding* | - 将 **Modern Hopfield Networks** 用作 **关联记忆**，通过邻居‑内容关联学习节点向量，兼具 **矩阵分解** 与 **深度学习** 的优势。 |
| **[30]** | *An Analysis of Model‑Based Reinforcement Learning From Abstracted Observations* | - 在 **抽象状态** 上提供 **R‑max** 的理论保证，通过 **马尔可夫抽象** 的 **马尔可夫不等式** 处理采样间的依赖性。 |

**共性**：  
- **结构层次/几何信息**（HiGNN 的分子层次、SelfRGNN 的曲率变换）在 **提升表达能力** 与 **跨时间/跨域解释** 上表现突出。  
- **交叉领域**（药物、交通、网络安全）均使用 **图结构** 进行 **链接/交互预测**，体现 **图神经网络的通用性**。  

**创新点**：  
- **HiGNN** 的 **特征通道注意力** 是首次在分子 GNN 中加入 **特征层级自适应校准**；  
- **SelfRGNN** 提出 **时变曲率函数** 与 **Riemannian 自监督对比**，突破了固定几何空间的限制；  
- **GDNN** 将 **距离特征** 融入 **消息传递**，实现更精细的 **药物‑药物相互作用** 预测。  

---

### 2.4 因果表示学习、域适应与超大模型  

| 编号 | 题目 | 关键贡献 |
|------|------|----------|
| **[15]** | *Identifying Weight‑Variant Latent Causal Models* | - 解析 **传递性、排列、尺度** 三大不可辨识因素；提出 **线性‑高斯+观测变量调制** 条件，实现 **潜在因果变量的局部可辨识**（在参考条件下完全辨识）。<br>- 基于此理论提出 **SuaVE**（结构因果 VAE），直接学习 **因果图** 与 **映射函数**。 |
| **[16]** | *Latent Covariate Shift: Unlocking Partial Identifiability for Multi‑Source Domain Adaptation* | - 引入 **潜在协变量迁移 (LCS)**，在 **内容‑风格分解** 的因果生成模型下，证明 **潜在内容变量** 可实现 **块可辨识**。<br>- 构建基于 **内容变量的条件标签分布** 的 MSDA 方法，显著提升跨域分类性能。 |
| **[11]** | *Super‑model ecosystem: A domain‑adaptation perspective* |
