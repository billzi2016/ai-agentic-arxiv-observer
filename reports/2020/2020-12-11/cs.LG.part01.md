# 2020-12-11 · cs.LG · Part 1/1

> 论文数：46 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑12‑11  cs.LG  研究动态报告**  
（共 46 篇论文，全文基于摘要，未作任何捏造）

---

## 1. 本日热点方向概览

| 序号 | 方向 | 论文数量 | 关键关键词 |
|------|------|----------|------------|
| ① | **弱标注与交互式标注** | 1 | Interactive Weak Supervision, Heuristics, User Feedback |
| ② | **图/网络结构的鲁棒性与安全** | 5 | GCN/GCN‑Robustness, Robust NAS, Adversarial Detection, Robust Architecture Search, Adaptive Histogram‑Based XGBoost (联邦) |
| ③ | **图表示学习的新范式** | 2 | Pair‑view Embedding, Influence‑Mechanism GCN |
| ④ | **元学习 / 子模优化** | 2 | Adaptive Submodular Meta‑Learning, Adaptive Bandit Optimization (Hölder) |
| ⑤ | **高维/函数空间的深度学习** | 3 | Hilbert‑valued Function Approximation, Deep Matrix Completion (线性+非线性), Slowness‑Regularized Auto‑Encoder |
| ⑥ | **科学机器学习（理论驱动）** | 5 | Theory‑guided Hard Constraint Projection, Group‑Sparse Physical Model Learning, Physics‑Consistent Rigid‑Body Dynamics, Euler‑Particle Transport (generative), Double‑Descent in System Identification |
| ⑦ | **数据价值、隐私与公平** | 3 | Data Appraisal without Sharing, TARA (Fairness & Domain Generalization), Universal User Representation (SUMN) |
| ⑧ | **大规模生成式模型与能量模型** | 2 | Adversarial Training for Energy‑Based Models, Generative Learning with Euler Particle Transport |
| ⑨ | **自监督/对比学习在时序/传感数据** | 4 | Convolutional LSTM for Wildfire, ICU Mortality Prediction, Wearable Step‑Counting LSTM, Slowness‑regularized VAE |
| ⑩ | **强化学习与探索** | 2 | Opportunistic Actor‑Critic (OPAC), Adaptive Bandit (Hölder) |
| ⑪ | **硬件加速与高效实现** | 3 | Photonic Co‑processor for Direct Feedback Alignment, Hard‑ODT (FPGA decision tree), Parallelized RDOQ via DL |
| ⑫ | **新数据集与基准** | 2 | EarthNet2021 (high‑res Earth surface forecasting), OpenHoldem (NLTH benchmark) |
| ⑬ | **其他应用** | 9 | V2X emergency slices, Stock trend forecasting (ADD), Acoustic leak detection, Peptide hemolysis prediction, Drug‑design ensemble, TabTransformer for tabular data, ALReLU activation, 1‑D/2‑D anomaly detection comparison, Federated XGBoost (PAX) |

> **总体趋势**：  
> 1. **鲁棒性与安全**依旧是核心，既有针对 GCN、NAS、整体模型的对抗防御，也有针对自监督特征的异常检测。  
> 2. **理论驱动的科学机器学习**快速增长——硬约束投影、组稀疏回归、双下降现象等在传统控制/物理建模中得到系统化。  
> 3. **交互式弱监督**尝试缓解标注瓶颈，开启了人‑机协同生成启发式标签的新路径。  
> 4. **多模态/高维函数学习**（Hilbert‑valued、矩阵完成、慢速表征）展示了深度网络在“高维输入+高维输出”场景的可行性。  
> 5. **硬件友好实现**（光子协处理、FPGA 决策树、DL‑RDOQ）表明在算力受限或大规模训练环境下，算法与硬件协同设计正在成为热点。  

---

## 2. 代表性工作及核心贡献

### 2.1 交互式弱标注（Weak Supervision）

**[1] Interactive Weak Supervision: Learning Useful Heuristics for Data Labeling**  
- **问题**：弱监督依赖用户手工设计噪声启发式（heuristics），成本高且主观。  
- **创新**：首次提出**交互式**框架：系统主动**生成候选启发式**，用户仅提供**二元反馈**（接受/拒绝），系统据此更新启发式集合。  
- **实验**：少量反馈回合即可在**无真标签**的情况下训练出竞争性模型；用户研究显示真实用户能有效给出反馈，模拟或真实 oracle 的测试表现高度一致。  
- **意义**：将弱监督从“一次性人工编写”转向**迭代式人机协作**，为大规模标注提供了更省力的路径。

### 2.2 矩阵完成与深度网络

**[2] Deep Learning Approach for Matrix Completion Using Manifold Learning**  
- **关键点**：传统矩阵完成要么捕获线性（低秩）要么非线性（深度）关系，单一假设限制性能。  
- **方法**：双支路网络 **（行‑branch、列‑branch）** 同时学习行/列的潜在表示；**多任务学习**将**主任务（缺失值恢复）**与**辅助任务（流形学习）**耦合，辅助任务通过约束网络权重充当正则化器。  
- **结果**：在合成及真实数据集上均超越最先进的矩阵完成方法，尤其在高噪声、稀疏观测下表现稳健。

### 2.3 元学习与子模优化

**[3] Adaptive Submodular Meta‑Learning**  
- **场景**：每个任务是一个**自适应子模函数**，需要在未知状态的物品集合中做选择。  
- **方案**：两阶段 **贪心+随机贪心** 策略，先在历史任务上预计算**初始解集**，新任务到来时仅**增量选择**，显著降低测试时计算。  
- **理论**：在**单调**情形得到 **1/2** 近似保证；**非单调**情形得到 **1/32** 近似。  
- **贡献**：将 **子模优化** 与 **元学习** 融合，为大规模任务自适应选择提供了可分析的算法框架。

**[4] Smooth Bandit Optimization: Generalization to Hölder Space**  
- **目标**：在 **α>1** 的 Hölder 连续奖励函数上实现低 regret（高阶平滑度）。  
- **技术**：两层结构——在每个离散“箱”中使用 **错配的线性/多项式 bandit**（即把高阶平滑度转化为线性模型的局部近似），并在更高层进行 **模型选择**，实现对未知 α 的自适应。  
- **结果**：得到 **\tilde{O}(T^{(d+α)/(d+2α)})** 的上界，匹配已知下界；对 α≤1 也保持最优适配。  

### 2.4 图神经网络的鲁棒性与新视角

| 论文 | 主要贡献 | 亮点 |
|------|----------|------|
| **[8] I‑GCN** | 引入 **Introverted / Extroverted Influence** 机制，将节点影响力分解为自保与外部影响，两者分别加权后用于信息传播。 | 在 **非目标攻击** 与 **高扰动率** 环境下显著提升节点分类准确率。 |
| **[9] Pair‑view Unsupervised Graph Representation Learning** | 把 **“pair (edge)”** 作为嵌入主体，设计 **多自监督自编码器** 同时重建 **pair‑feature** 与其 **上下文**；通过 **translator** 将 pair‑embedding 映射回 node‑embedding，兼容链路/节点任务。 | 在 **链路预测** 与 **多标签节点分类** 上超过所有基准，且实现 **存储/计算更省**。 |

### 2.5 神经架构搜索（NAS）与鲁棒性

| 论文 | 重点 |
|------|------|
| **[10] DSRNA** | **差分搜索**（Differentiable Search）直接最大化 **鲁棒性指标**（Certified lower bound、Jacobian‑norm 上界），得到在 **CIFAR‑10/ ImageNet / MNIST** 上均更鲁棒且准确的网络。 |
| **[11] AdvantageNAS** | 将 **credit assignment** 引入 **one‑shot / sparse‑propagation NAS**，在梯度估计阶段对每条 **架构路径** 打分，显著减少搜索迭代次数；理论证实 **期望损失单调下降**。 |
| **[13] Theory‑guided Hard Constraint Projection (HCP)** | 将 **物理约束（PDE、守恒律）** 通过离散化转化为 **硬投影**，在每一步训练后强制满足约束；相较于软约束方式（PINN、TGNN）**更少数据、更高精度**。 |

### 2.6 大规模生成式模型与最优传输

| 论文 | 方法 |
|------|------|
| **[6] Generative Learning With Euler Particle Transport** | 将 **Monge‑Ampère** 最优传输方程离散化为 **Euler 步** 的 **McKean‑Vlasov** SDE，得到一系列 **残差映射**（易训练、数值稳定）。密度比/差估计基于 **Bregman 散度 + 梯度惩罚**，在低维流形上克服维度灾难。 |
| **[38] Learning Energy‑Based Models With Adversarial Training** | 通过 **对抗训练** 学习 **binary classifier** 形式的能量函数，等价于 **MCMC 最大似然** 的近似；在 **图像生成**、**图像翻译**、**OOD 对抗鲁棒** 方面均取得竞争性表现，且训练更稳定。 |

### 2.7 科学机器学习：理论驱动的模型学习

| 论文 | 目标 | 方法 |
|------|------|------|
| **[5] Deep Neural Networks are Effective for Hilbert‑valued Functions** | 学习 **无限维 Hilbert 空间的函数**（如参数 PDE 解） | 1）对 **全纯函数** 引入 **隐藏各向异性** 的理论误差界；2）实验证明 **DNN** 在 **参数 PDE** 上可与最先进数值方法相媲美。 |
| **[12] Exploiting Behavioral Consistence for Universal User Representation** | **通用用户向量**，一次训练多任务使用 | 自监督目标 **保留用户行为信息**，并通过 **多跳聚合层** 捕获长程行为依赖。实验显示在多种下游任务（偏好预测、画像）上优于监督基线。 |
| **[19] Structured learning of rigid‑body dynamics**（综述） | 将 **刚体力学** 与 **数据驱动回归** 结合 | 归纳 **能量、阻尼、微分算子** 等潜在函数的不同组合，提供 **统一视图** 并讨论 **自动微分** 在结构模型中的作用。 |
| **[32] Learning physically consistent mathematical models … group sparsity** | 从噪声数据中恢复遵循**守恒律、对称性**的微分方程 | 采用 **组稀疏硬阈值 (gIHT)** + **稳定选择**，在系统生物学案例中实现 **可解释、物理一致** 的模型。 |
| **[25] Beyond Occam's Razor in System Identification: Double‑Descent** | 研究 **动态系统辨识** 中的 **双下降** 现象 | 实验证明在 **过参数化**（可插值） regime 仍可观察到 **第二次误差下降**，首次在系统辨识领域给出实验验证。 |

### 2.8 数据价值、隐私与公平

| 论文 | 关键思路 |
|------|----------|
| **[34] Data Appraisal Without Data Sharing** | 使用 **多方安全计算** 与 **前向影响函数** 近似评估单条数据对模型 loss 的一阶下降，做到 **不泄露数据** 的价值估计。 |
| **[30] TARA (Training and Representation Alteration)** | 双管齐下：① **对抗独立性** 使表示与受保护特征解耦；② **生成式增强** 用 **域适应 + 潜空间操作** 消除数据偏斜。实验在 **EyePACS** 与 **CelebA** 上实现 **几乎消除公平差距**。 |
| **[9] Pair‑view**（同上） | 虽非公平专题，但其 **translator** 能将 **pair‑embedding** 注入 **node‑embedding**，在不同任务间共享信息，间接提升 **跨任务公平性**（不需重新训练）。 |

### 2.9 硬件友好实现

| 论文 | 硬件/系统 | 亮点 |
|------|-----------|------|
| **[27] Photonic Co‑Processor for Direct Feedback Alignment** | 光子加速器，实现 **随机投影**（Trillion 参数） | 用 **Direct Feedback Alignment** 替代反向传播，显著降低通信开销；首次展示 **光子‑级别** 训练全连接与 GCN。 |
| **[21] Hard‑ODT** | FPGA 实现的 **Hoeffding 树** 在线学习 | 基于 **quantile‑based** 分裂选择，兼顾 **低存储** 与 **低延迟**；系统级流水线、资源共享，实现 **实时功耗监测** 示例。 |
| **[28] Parallelized RDOQ Using Deep Learning** | 将 **RDOQ**（视频编码）离线学习为 **CNN / AR 网络**，随后在 **HEVC HM** 中作为 **后处理** 替代传统迭代算法 | 仅 1.64% BD‑rate 提升，却保留 **硬件友好算子**，可直接在现有 NN 加速器上部署。 |

### 2.10 大规模基准与数据集

| 论文 | 数据集/基准 | 任务 |
|------|-------------|------|
| **[18] EarthNet2021** | 20 m Sentinel‑2 影像 + 1.28 km 天气预报 | **高分辨率地表视频预测**（条件视频生成），提供 **EarthNetScore** 评价指标及四轨道挑战。 |
| **[14] OpenHoldem** | NLTH（No‑limit Texas Hold’em） | **统一评估协议**、四套强基线、在线 API，降低新研究者进入门槛，促进 **对手建模** 与 **人机交互学习** 研究。 |

### 2.11 交叉领域应用（医疗、交通、金融等）

| 方向 | 代表论文 | 关键创新 |
|------|----------|----------|
| **V2X 紧急切片** | **[15] π‑ROAD** | 基于 **深度学习** 检测道路非常规事件，实时触发 **Emergency Network Slice**，在 400 km 实际网络上 **减轻 30%** 业务冲击。
