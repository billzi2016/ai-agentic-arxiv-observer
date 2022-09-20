# 2022-09-16 · cs.LG · Part 1/1

> 论文数：50 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑09‑16 cs.LG 当日研究动态报告  

**报告结构**  
1. 当日热点研究方向概览  
2. 代表性工作（按方向分组）——核心贡献、方法细节、实验场景、应用前景  
3. 创新方法与亮点解读  
4. 未来值得关注的趋势  

> 本报告全部基于论文标题与摘要，未进行任何推断或捏造。所有模型、算法、数据集等专有名词均保留英文原文。

---

## 1️⃣ 热点方向概览  

| 序号 | 方向 | 关键关键词（英文） |
|------|------|-------------------|
| ① | **强化学习（RL）与样本效率 / 稳健性** | Temporal‑Difference, Ensemble, Model‑Based RL, Conservative Dual Policy Optimization, DQN, MPC‑based planning, Hierarchical RL, Trustworthy RL, Saliency‑guided Q‑networks |
| ② | **图神经网络（GNN）自监督、对抗鲁棒与隐私** | Graph Contrastive Learning, Graph Diffusion, Model‑inversion attacks, Graph Pooling, Subgraph‑enhanced GNN, Cell Attention Networks |
| ③ | **联邦学习 / 隐私保护的分布式优化** | Federated Coordinate Descent, Privacy‑Preserving EM, Blockchain + FL, Secure aggregation |
| ④ | **公平性、可解释性与决策安全** | FairGBM, Fair credit scoring, Filter bubble mitigation, Explainable subgraph GNN, Node‑embedding robustness, Decision‑tree Rashomon set |
| ⑤ | **自监督学习与信息最大化** | MetaMask, CorInfoMax, Dataset‑inference defense |
| ⑥ | **时间序列与医疗/疫情预测** | Multivariate Time‑Series pre‑train (DBT‑DMAE), Epidemiological deconvolution, COVID‑19 EHR benchmark |
| ⑦ | **图结构学习新理论** | Directed Acyclic Graph learning (DAGMA), Policy abstraction theory |
| ⑧ | **多模态模仿学习与机器人控制** | Masked Imitation Learning, Neuromuscular RL for FES |
| ⑨ | **工业/能源系统的 RL 应用** | P2P power trading (GCN‑Bi‑LSTM‑PPO), HVAC optimization, Automatic Generation Control anomaly detection |
| ⑩ | **其他热点** | Imbalanced drug‑discovery benchmark (ImDrug), AutoML for IoT, Transfer‑learning “top‑tuning”, Thompson sampling with virtual agents, Sparse decision‑tree Rashomon集合等 |

---

## 2️⃣ 代表性工作（按方向分组）  

### 2.1 强化学习（RL）与样本效率 / 稳健性  

| # | 论文 | 核心贡献 & 方法 | 任务/实验 | 主要实验结果 |
|---|------|----------------|-----------|-------------|
| 1 | **MeanQ**：Ensemble of Deep Networks for TD value estimation | 将 **目标值** 取 **ensemble 均值**（MeanQ）；只需 5 条网络即可显著降低估计方差，进而消除 target‑network 的滞后偏差。 | Atari Learning Environment（26 种游戏） | 在 100K 步时 16/26 环境优于 SUNRISE，平均提升 68%；500K 步时 21/26 环境优于 Rainbow DQN，平均提升 49%；约 200K 步即可达到人类水平。 |
| 2 | **Conservative Dual Policy Optimization (CDPO)** | 两阶段更新：**Referential Update**（在参考模型上做 PSRL‑style 优化）+ **Conservative Update**（最大化模型价值的期望，保证随机性范围）。无需抽样过程即可保持 PSRL 同样的 regret。 | 合成 MBRL 环境（未给出具体基准） | 实验证明 CDPO 在探索效率上优于传统 PSRL，并实现单调策略改进与全局最优的双重保证。 |
| 9 | **GCN‑Bi‑LSTM‑PPO**（Cooperative P2P Power Trading） | 将 **GCN** 捕获空间拓扑、 **Bi‑LSTM** 捕获时序，组合 **PPO** 进行策略学习；采用合作博弈框架，考虑 ToU 电价与系统边际价。 | 多纳米网格（DC nanogrid）真实配电网仿真 | 与其他 RL 变体（DQN‑CNN、DRQN‑LSTM、DRQN‑Bi‑LSTM）相比，GCN‑Bi‑LSTM‑PPO 将电费成本降低 36.7%。 |
| 16 | **M²DQN**（Max‑Mean loss for DQN） | 在经验回放中抽取 **多批**；目标是 **最小化这些批次的最大 TD‑error**，相当于在每一步拉平 TD‑error 的上界。可直接替换 DQN 现有 loss（如 Double DQN）。 | OpenAI Gym 多个游戏 | 学习速度和最终收益均显著提升（具体提升幅度在实验中给出）。 |
| 31 | **Trustworthy RL Survey** | 系统性梳理 **鲁棒性 / 安全 / 泛化** 三大可信 RL 维度；提供形式化定义、方法分类、基准数据集以及未来挑战。 | — | 为后续研究提供统一语言与基准平台。 |
| 38 | **Hierarchical RL for Industrial HVAC** | 将动作按 **时间尺度** 划分为多个子‑agent（高层负责长周期调度，低层负责短周期调节），实现 **层次约束** 与 **能耗最小化**。 | 模拟 HVAC 控制环境 | 在保持设备安全约束的前提下，实现比单一 RL 基线更高的能效收益。 |
| 40 | **Value Summation**（MPC‑based MBRL scoring） | 将 **折现值的加和** 作为 MPC 规划的轨迹打分函数，替代单纯使用回报；并在真实与增强数据上同步更新价值网络。 | MuJoCo 以及 Cassie 机器人学走路任务 | 相比现有 MPC‑MBRL 方法，学习效率提升、最终累计奖励均有显著提升。 |
| 49 | **Saliency‑guided Q‑networks (SGQN)** | 引入 **显著图**（saliency map）约束 Q‑network，使网络聚焦于对决策关键的像素；兼容任意价值函数学习框架。 | DeepMind Control Generalization 基准 | 将 Soft Actor‑Critic 的泛化差距大幅压缩，达成新的状态‑of‑the‑art 成绩，且解释性显著提升。 |
| 21 | **Neuromuscular RL for FES** | 使用 **RNN** 将非马尔可夫的肌肉响应转化为马尔可夫状态；在真实人体与仿真中训练 RL 策略控制 **功能性电刺激**（FES）。 | 仿真与真实受试者的四肢运动 | 与传统 PID 控制对比，RL 控制在长时段保持更好性能，并降低电刺激能耗。 |
| 10 | **Sales Channel Optimization (LinkedIn)** | 基于 **观测数据 + 延迟奖励** 构建离散时间仿真平台；对比 **规则**、**XGBoost**、**LinUCB**（MAB）等策略。 | LinkedIn 销售渠道分配（3 种渠道） | LinUCB 在 18‑47% 区间显著提升转化率，且对延迟分布与数据收集方式表现出鲁棒性。 |

**小结**：  
- **Ensemble+Mean**（MeanQ）与 **Conservative Dual**（CDPO）均从 **方差** 与 **保守更新** 两个角度降低估计偏差，实现更高的 sample‑efficiency。  
- **图‑时序混合模型**（GCN‑Bi‑LSTM‑PPO）与 **层次 RL**（HVAC）展示了 RL 在 **能源系统、工业控制** 中的落地潜力。  
- **价值‑加权的 MPC**（Value Summation）与 **显著图约束**（SGQN）为 **模型‑基** 与 **感知‑驱动** RL 的融合提供了新思路。  

---

### 2.2 图神经网络（GNN）自监督、鲁棒性与隐私  

| # | 论文 | 核心贡献 & 方法 | 数据/任务 | 关键实验结论 |
|---|------|----------------|-----------|-------------|
| 5 | **GraphCV**（Cross‑view Reconstruction） | 在 **信息瓶颈** 框架下，引入 **交叉视图重构** 来分离 **预测特征** 与 **非预测特征**；加入 **对抗扰动视图** 增强全局语义稳健。 | 多个图分类基准 | 超越最先进 GCL 方法，在图分类上取得显著提升。 |
| 11 | **Robustness of Graph Neural Diffusion** | 从 **热半群** 稳定性出发，理论阐释 **图神经 PDE** 对拓扑扰动的天然鲁棒性；提出通用 **GNN‑PDE 框架** 并实现新型鲁棒 GNN。 | 多个图对抗基准 | 对比 GCN、GAT 等，PDE‑类模型在随机/对抗攻击下保持更高准确率。 |
| 15 | **GraphMI / RL‑GraphMI**（Model Inversion Attacks） | **白盒**：投影梯度 + 图自编码器 + 随机采样；**黑盒**：基于梯度估计与强化学习的 **RL‑GraphMI**。 | 多种公开 GNN（Node classification、Graph classification） | 在白盒/黑盒均能成功恢复训练图结构，现有防御手段不足。 |
| 19 | **SPGP**（Structure Prototype Guided Pooling） | 将 **结构原型向量** 作为可学习的 **图结构**，节点与原型的相似度决定节点得分；实现 **结构感知的图池化**。 | 图分类基准 | 在准确率与可扩展性上均超过已有图池化方法（DiffPool、SAGPool 等）。 |
| 26 | **Explainability for SGNNs** | 将 **PGExplainer** 扩展到 **子图增强 GNN**，能够对不同子图的贡献进行解释。 | 合成 & 真实图分类数据集 | 解释质量显著提升，帮助人类理解 SGNN 的决策。 |
| 41 | **Cell Attention Networks (CANs)** | 将图提升为 **胞体复形**（cell complex），使用 **上下邻居** 的两套 **masked self‑attention**；并加入 **层次式 edge‑pooling**。 | 多个图任务（节点分类、图分类） | 在复杂结构数据上实现与 SOTA 相当或更优的表现，且参数复杂度较低。 |
| 47 | **Dataset Inference for Self‑Supervised Models** | 利用 **密度估计** 计算编码器输出在 **私人训练集** 与 **测试集** 上的对数似然；若被盗，则训练集似然显著更高。 | 视觉自监督模型（如 SimCLR、MoCo） | 在模型偷窃检测任务上取得高检出率，提出一种不依赖下游任务的防御方式。 |
| 23 | **MetaMask** | 通过 **元学习** 学习 **维度 Mask**，结合 **冗余降低**（redundancy reduction）抑制 **维度冗余** 与 **维度混淆**；理论上提升下游分类风险界。 | 多个对比学习基准（ImageNet、CIFAR） | 达到 SOTA 自监督表征质量，且显著降低维度退化现象。 |
| 29 | **CorInfoMax** | 最大化 **二阶统计互信息（correlative information）**，通过 **欧氏距离 + log‑det** 正则实现信息最大化，防止 **模式崩塌** 与 **维度崩塌**。 | 多类自监督基准 | 与 SimCLR、BYOL 相比取得竞争或更好结果，且实现更简洁。 |
| 36 | **Node Embedding Robustness** | 系统评估 **Skip‑Gram、矩阵分解、深度网络** 等节点嵌入在 **随机/对抗扰动**（边增删、重连）下的鲁棒性；提供可视化与量化分析。 | 多种真实网络（Cora、Pubmed 等） | 发现 **基于度的攻击** 与 **标签异质性** 对嵌入破坏最大，提供针对性防御线索。 |

**小结**：  
- **自监督对比学习** 继续向 **信息瓶颈**（GraphCV）与 **结构原型**（SPGP）方向深化，以降低手工增广依赖。  
- **鲁棒性理论**（图神经 PDE、节点嵌入评估）与 **隐私攻击**（GraphMI）同步出现，表明 **安全、隐私** 正成为 GNN 研究的必讨论维度。  
- **解释性** 与 **可解释子图**（PGExplainer‑SGNN）以及 **高阶复形**（CAN）展示了 **从对称图到更丰富拓扑** 的方法升级趋势。  

---

### 2.3 联邦学习 / 隐私保护的分布式优化  

| # | 论文 | 关键方法 | 场景/实验 | 主要结论 |
|---|------|----------|----------|--------|
| 6 | **Federated Coordinate Descent (FCD)** | 在安全聚合与扰动机制下实现 **坐标下降**（可处理 L1 正则），适用于 **线性、Ridge、Lasso** 回归。 | 多种 UCI 回归数据集（3 种回归） | 在保证隐私的前提下，MAE 与中心化方法几乎持平，计算/通信开销低。 |
| 20 | **Privacy‑Preserving Distributed EM for GMM** | 对 **Gaussian Mixture Model** 的 **EM** 步骤进行 **子空间扰动**，并在 **honest‑but‑curious** 与 **eavesdropping** 两种攻击模型下提供信息论安全分析。 | 合成与真实混合模型数据 | 相比已有方案，取得更高的模型精度与更强的隐私保证。 |
| 50 | **Blockchain + FL for Healthcare 5.0** | 将 **区
