# 2020-05-21 · cs.LG · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2020‑05‑21 cs.LG 每日研究动态报告  
（共 21 篇论文）

---

### 一、热点方向概览  

| 方向 | 代表性关键词 / 方法 | 研究动机 | 主要贡献（概括） |
|------|-------------------|----------|-------------------|
| **表示学习与嵌入** | Product2Vec、Autoencoder、Bernoulli VAE、Pairwise Supervised Hashing | 在海量商品、文本或多模态数据中，需要低维向量捕获“相似‑互补‑可替代”关系，以支撑决策、检索或压缩。 | ① 通过改造 **Word2Vec** 向量实现商品互补/替代度量并直接嵌入随机效用模型；② 系统综述 autoencoder 在可视化、去噪、语义哈希等任务中的结构与目标设计；③ 提出 **Bernoulli VAE+Self‑Control Gradient Estimator** 的配对损失，实现离散二进制哈希码的低方差优化。 |
| **模型压缩 / 计算/存储高效化** | CPOT、TASO、Feature‑Statistics‑Guided Pruning、Channel Pruning via Optimal Transport、Filter Pruning | 深度网络在边缘、嵌入式或云‑雾协同环境的内存、功耗、时延受限。 | ① **CPOT** 用 **Wasserstein barycenter** 捕获通道分布的冗余信息；② **TASO** 通过 **ILP** 同时优化执行时间与工作空间，给出多点 Pareto 前沿；③ 两类新颖过滤器选择策略（DFS、SFS）依据信息多样性与相似性，实现 90%+ 参数削减且几乎无精度损失；④ 将 **random‑k** 与 **top‑k** 稀疏通信结合的 **rTop‑k** 在分布式 SGD 中显著降低通信量。 |
| **迁移学习 / 跨域知识传递** | 动态模型迁移、CHEER、条件深度混合网络 | 真实机器人/医疗/边缘设备往往受数据采集成本、传感器通道数限制。 | ① 在软体机器手的 **Lyapunov 指数上界** 指导下，提出两种避免微调退化的迁移策略，实验表明在真实手之间实现显著性能提升；② **CHEER** 将在富特征环境下训练的模型压缩为可迁移表示，注入“贫数据”模型，宏‑F1 提升 5.6%–46.8%；③ **Conditionally Deep Hybrid NN** 将 Edge 侧的量化/早退出层与 Cloud 侧的全精度层动态联动，Edge 侧 50%–65% 推断即可完成，能耗降低 4.8×–5.5×。 |
| **鲁棒学习 / 偏差校正** | 概念漂移、离线 CMAB、Counterfactual LTR、知识蒸馏统计视角、自然梯度局部性 | 线上系统常面对分布变化、探索风险、标签偏差或模型不确定性。 | ① 基于 **Statistical Physics** 建立 **LVQ / shallow NN** 在概念漂移下的学习动力学模型，揭示 ReLU 与 Sigmoid 对漂移的敏感性差异；② **Off‑policy CMAB** 在真实 4G LTE 数据上离线学习 **RET**（天线倾角）更新策略，安全提升 KPI；③ **CounterSample** 通过重新抽样降低 **IPS** 权重方差，使 **Counterfactual LTR** 的 SGD 收敛速度显著加快；④ 从 **Bayes 类概率估计** 出发，解释 **Knowledge Distillation** 的 bias‑variance 权衡并与极端多分类检索相连；⑤ 通过 Fisher 信息局部性揭示 **Natural Gradient** 在深度贝叶斯网络中的简化路径。 |
| **公平 / 可靠性** | Kaggle 模型公平性评估、无约束公平分类 | 机器学习在社会关键决策中的偏见风险日益受关注。 | ① 评测 40 份 Kaggle 领先模型的 7 项公平度量，发现部分优化技术会引入不公平；② 提出 **Unconstrained Optimization** 框架，仅通过后处理的无约束优化即可实现多种公平约束（Equalized Odds、Statistical Parity 等），并给出 Bayes‑一致性与精度‑公平权衡的不可实现界。 |
| **理论分析与极限** | 维度诅咒的均值场视角、General Value Function Approximation、自然梯度局部性、rTop‑k 统计模型 | 为新算法提供可解释的性能界限。 | ① 在均值场尺度下证明两层网络在高维时收敛速率受 **$t^{-4/(d-2)}$** 限制，展示维度诅咒；② 通过 **Bounded Eluder Dimension** 推导通用价值函数近似的 **$\widetilde O(\text{poly}(dH)\sqrt T)$** regret，上界覆盖线性情形且模型自由；③ 通过 **Lyapunov 上界** 解释迁移模型的混沌行为；④ **rTop‑k** 的统计估计模型直接导出最优稀疏通信方案。 |

---

### 二、代表性工作详细点评

#### 1. 表示学习与嵌入  
- **Studying Product Competition Using Representation Learning**  
  - 采用 **Word2Vec** 思路把购物篮视为“句子”，为每个商品学习低维向量。  
  - 两大创新：① **Complementarity / Exchangeability** 两个度量，用于判别互补或替代关系；② 将向量嵌入 **随机效用（random‑utility）选择模型**，在向量中去除价格影响，从而直接估计 **price elasticity**。  
  - 实验表明在规模数百万商品的电商平台上，比现有需求预测模型更快且精度更高。  

- **An analysis on the use of autoencoders for representation learning**  
  - 综述从 **PCA → Isomap → LLE → Autoencoder** 的特征转换脉络，系统展示 7 大任务（可视化、去噪、哈希、异常检测、生成等）如何仅用 autoencoder 实现。  
  - 通过对结构（稀疏、卷积、变分）与目标函数的对比，指出 **可解释性** 与 **信息多样性** 是当前挑战。  

- **Pairwise Supervised Hashing with Bernoulli Variational Auto-Encoder and Self‑Control Gradient Estimator**  
  - 将 **Bernoulli VAE** 与配对监督相结合，设计 **within‑class 相似 / between‑class 不相似** 的损失。  
  - 关键技术是 **Self‑Control Gradient Estimator**：对两组相关二进制码的非可导损失进行低方差、无偏梯度估计。  
  - 在大规模文档检索实验中显著超越已有语义哈希基准。  

#### 2. 模型压缩与高效推理  
- **CPOT: Channel Pruning via Optimal Transport**  
  - 使用 **Wasserstein barycenter** 计算同层通道的分布均值，判定冗余信息后进行剪枝。  
  - 在 **ResNet‑20/32/56/110** 以及 **StarGAN**（图‑图翻译）上均取得比前沿方法更高的 FLOPs/参数削减率，同时保持或提升分类/生成质量。  

- **TASO: Time and Space Optimization for Memory‑Constrained DNN Inference**  
  - 将每层卷积实现抽象为 **primitive operation**，利用 **整数线性规划（ILP）** 同时最小化 **执行时间** 与 **工作空间**。  
  - 在 **ARM Cortex‑A15** 上对 **GoogleNet、AlexNet、VGG、ResNet、SqueezeNet** 实现 8× 加速、2.2× 内存压缩，仅牺牲 15% 推理时间相对于仅时延优化的解。  
  - 提供完整的 **Pareto 前沿** 曲线，帮助系统工程师在任意资源预算下快速选型。  

- **Feature Statistics Guided Efficient Filter Pruning**  
  - 引入 **DFS（Diversity‑aware Selection）** 与 **SFS（Similarity‑aware Selection）** 两种选择机制。  
  - DFS 发现信息冗余低的通道，SFS 剔除相互高度相似的通道，二者组合实现 **最高 91.6% 参数削减、83.7% FLOPs 减少**，且几乎无精度下降。  

- **rTop‑k: A Statistical Estimation Approach to Distributed SGD**  
  - 依据对 **随机梯度稀疏分布**（稀疏度 + 偏斜度）的统计建模，推导最优的 **通信方案**：先 **random‑k** 抽取随机子集，再 **top‑k** 按绝对值选取最大梯度。  
  - 在 **CIFAR‑10、ImageNet、Penn Treebank** 上，综合稀疏化始终优于单独使用 random‑k 或 top‑k，显著降低网络带宽需求。  

#### 3. 迁移学习与跨域知识传递  
- **Learning to Transfer Dynamic Models of Underactuated Soft Robotic Hands**  
  - 通过理论分析给出 **Lyapunov 指数上界**，表明在少量数据上训练的模型可能出现发散/混沌。  
  - 基于此提出两种 **稳健迁移** 方法（未细述），在真实软体手之间的动态模型迁移实验中胜过传统微调。  

- **CHEER: Rich Model Helps Poor Model via Knowledge Infusion**  
  - 将在 **rich‑data（多通道）** 环境下训练的强模型压缩为可转移的 **表征向量**，再注入 **poor‑data** 环境的模型。  
  - 在多套生理监护数据上，宏‑F1 提升 **5.6%‑46.8%**，证明跨域知识注入的实用价值。  

- **Conditionally Deep Hybrid Neural Networks Across Edge and Cloud**  
  - Edge 侧使用 **二值/4‑bit 量化层 + 早退出**，若置信度高则直接输出；否则激活 Cloud 上的全精度深层。  
  - 在 **CIFAR‑10** 上 65% 推断在 Edge 完成，能耗降低 **5.5×**；在 **CIFAR‑100** 上 52% Edge 推断，能耗降低 **4.8×**，精度几乎持平。  

#### 4. 鲁棒学习、偏差校正与公平  
- **Supervised Learning in the Presence of Concept Drift: A modelling framework**  
  - 采用 **统计物理** 方法分析 **LVQ** 与 **浅层 NN** 在 **输入分布漂移**、**目标规则漂移** 两种情形下的学习轨迹。  
  - 结果显示：LVQ 本身对漂移有一定容忍；**权重衰减**（显式遗忘）并未在所考察漂移下带来收益；ReLU 与 Sigmoid 对漂移的敏感度差异显著。  

- **Off‑policy Learning for Remote Electrical Tilt Optimization**  
  - 将天线倾角优化问题抽象为 **Contextual Multi‑Armed Bandit（CMAB）**，采用 **off‑policy** 方式离线学习。  
  - 在真实 4G LTE 网络日志上，学习到的策略在 KPI（覆盖率、吞吐等）上持续优于原有规则基准，且避免了在线实验的风险。  

- **Accelerated Convergence for Counterfactual Learning to Rank**  
  - 传统 **IPS** 加权梯度方差大导致 SGD 收敛慢。  
  - **CounterSample** 通过对每个实例进行 **再抽样**（样本重构），在理论上证明收敛速率更佳；实验验证在不同优化器、批次、位置偏差设置下均显著提升收敛速度。  

- **Why distillation helps: a statistical perspective**  
  - 将 **teacher** 视作 **Bayes 类概率
