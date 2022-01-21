# 2022-01-17 · cs.LG · Part 1/1

> 论文数：37 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑01‑17 cs.LG 研究动态报告  
（共 37 篇论文）

---

## Ⅰ. 本日热点方向概览  

| 方向 | 关键驱动 | 代表性工作 | 主要突破 |
|------|----------|------------|----------|
| **高效训练/推理** | 计算成本、边缘部署、能耗约束 | SunCast [1]、Egeria [4]、Analytic‑DPM [23]、VAQF [31] | 将大模型的前向/反向计算削减 20‑80×；通过层冻结或解析逆方差实现秒级全局预测或实时 FPGA 加速 |
| **公平性、隐私与联邦学习** | 法规要求、数据孤岛、跨组织协同 | EFMVFL [6]、Fair Group‑Shared Flows [12]、Fair Interpretable [13]、Fairness in FL [28] | 无第三方安全垂直联邦学习、基于 Normalizing Flow 的跨群体映射、可解释的纠正向量、空间‑时间模型公平评估 |
| **图/结构化学习** | 图神经网络对结构噪声敏感；需求从显式图向自学习图迁移 | SUBLIME [16]、Graph‑Embedding Alarm Detection [35]、Continuous‑Time Policy Gradient [8]、参数化凸近似器 [9] | 通过自监督对比学习实现无标签图结构学习；图嵌入用于工业报警关联检测；把物理/控制先验嵌入神经控制器 |
| **强化学习与决策优化** | B\&B 组合求解、离线/在线策略、非平稳环境 | 改进的 RL‑branch [3]、Chaining Value Functions [21]、动态 regret [26]、Logarithmic Continual Learning [27] | 融合示教数据与自学习；价值函数链式 off‑policy 稳定收敛；在多臂赌博机中实现近最优 动态 regret |
| **多任务/多模态学习** | 跨任务共享信息、数据稀缺 | MT‑GBM [5]、ExpertNet [14]、NAS Across Sensors [11] | 在 GBDT 中实现共享树结构；通过聚类‑专家分类实现子群体专属模型；跨传感器的搜索空间表现类似，Sentinel‑2 为最佳 |
| **超参数/模型搜索自动化** | 大规模调参成本高 | 大规模 Kernel Ridge Tuning [10]、HPO 工具对比 [18] | 基于 Nyström 的数据依赖正则化实现自动调参；Optuna 在 CASH 场景表现最佳，HyperOpt 在 MLP 任务上领先 |
| **半监督/对比学习** | 少标签数据利用率低 | Contrastive Regularization [7] | 通过对置信伪标签的特征聚类提升一致性正则化效率，显著削减训练迭代次数 |
| **生成模型与模型压缩** | 参数膨胀、部署受限 | Lifelong VAE [17]、Distillation from Heterogeneous Unlabeled Collections [24]、Analytic‑DPM [23] | 维持长期生成质量的 VAE 记忆机制；利用无标签数据实现高效蒸馏；解析逆方差直接加速扩散采样 |
| **应用层面** | 可再生能源、智能制造、游戏推荐等 | SunCast [1]、Near‑Crash Rule Mining [25]、Sequential Item Rec in Dota [37]、Fetal‑US Survey [36]、Emotion‑Prediction Survey [30] | 将机器学习成果落地到能源调度、交通安全、游戏辅助、产科监测和情感识别等真实场景 |

---

## Ⅱ. 代表性工作细分解读  

### 1. **高效训练与推理**  

| 论文 | 核心贡献 | 方法要点 | 任务/实验 |
|------|----------|----------|-----------|
| **SunCast** [1] | 第一次在 **全球尺度**（北美）实现 **3 小时** 短期太阳辐照度预测，单机 CPU（无 GPU）<60 s 完成。RMSE≈120 W/m²。 | 将 **Solar Nowcasting** 表述为 **下一帧预测**，使用 **Convolutional LSTM**（CNN + LSTM）捕捉卫星云图时空演化；模型全开源、无需传统数值天气模型（NWP）。 | 基于 GEO‑卫星云图的 2 个月实测数据，对比 NWP 与其他机器学习基线。 |
| **Egeria** [4] | 通过 **层冻结** 大幅削减 DNN 训练的 **反向传播与通信** 开销。实现 **19‑43 %** 训练加速，精度保持不变。 | 引入 **training plasticity** 指标衡量每层学习进度；利用 **量化参考模型** 在 CPU 异步前向预估层状态；冻结层后 **缓存 / 预取** 前向输出，省去后向计算。 | 在 ResNet、BERT 等视觉 & 语言主流模型上进行对比实验，验证加速与准确率的平衡。 |
| **Analytic‑DPM** [23] | 揭示 **Diffusion Probabilistic Model（DPM）** 逆过程方差和 KL 散度的 **闭式解析**，实现 **20‑80×** 采样加速。 | 通过 **Monte‑Carlo** 估计解析方差，使用 **预训练 Score‑Based 模型**；为防止偏差，引入上下界裁剪。 | 在 CIFAR‑10、ImageNet 等数据集测试，对比 DDPM、DDIM 等基准，显著提升对数似然与视觉质量。 |
| **VAQF** [31] | 首个 **全自动软硬件协同设计** 框架，针对 **低比特 Vision Transformer**（二值权重 + 低精度激活）在 FPGA 上实现 **实时** 推理。 | 根据目标帧率自动推导 **激活量化位宽**，并利用 **Vivado HLS** 生成加速器；支持 **DeiT‑base** 模型。 | 在 Xilinx ZCU102 上实现 24‑30 FPS，分别对应 8‑bit 与 6‑bit激活；硬件资源占用与能效均优于手工调参方案。 |

> **科普说明**：上述方法的共同点是把 *“何时必须计算”* 与 *“何时可以跳过”* 明确量化，从而在不牺牲模型效果的前提下，大幅降低算力需求——这对边缘设备、云成本以及碳排放都有直接益处。

---

### 2. **公平性、隐私与垂直联邦学习**  

| 论文 | 主要贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **EFMVFL** [6] | **无需第三方** 的 **Vertical Federated Learning** 框架，实现 **多方安全**、低通信开销。 | 结合 **Secret Sharing** 与 **Homomorphic Encryption**，支持 **Logistic / Poisson 回归**；可动态扩展至多参与方。 | 与传统 VFL（含第三方）比较，通信量下降 30‑50%，安全性通过理论证明。 |
| **Fair Group‑Shared Flows** [12] | 通过 **两对 Normalizing Flow** 将不同敏感群体的样本 **映射到同一分布**，实现 **跨群体公平**。 | 训练时约束 **信息保持**（不削弱标签预测），模型整体 **可逆**，Jacobian 可求，使得密度转换可解释。 | 在 Adult、COMPAS 等公开数据集上，达到与 SOTA 对齐的公平指标，同时保留预测性能。 |
| **Fair Interpretable Learning via Correction Vectors** [13] | 引入 **纠正向量**（与原特征同维），直接对每个特征的公平影响进行 **线性可解释**。 | 将纠正向量与原特征相加后送入分类器，训练时约束 **公平损失**；整个过程保持端到端可微。 | 在 UCI Adult、German Credit 上实验，展示公平提升且 **不损失准确率**。 |
| **Fairness in Federated Learning for Spatial‑Temporal Applications** [28] | 讨论并 **重新定义** 传统公平度量（如 demographic parity）在 **时空联邦学习** 中的适用性。 | 提出 **空间‑时间公平指标**，并给出在 **交通/气象** 联邦场景中的度量方法。 | 通过模拟实验展示在不同地区/时间段数据不均衡时，新指标能够捕获公平缺陷。 |

> **科普说明**：在传统机器学习中，“公平”往往只在单机数据上评估；而 **联邦学习** 让数据分散在多个组织或设备上，提升了隐私但也带来 **跨组织公平** 的新挑战。上述工作提供了 **加密**、**生成式映射** 以及 **解释性纠正** 三条技术路径。

---

### 3. **图结构学习与控制**  

| 论文 | 关键创新 | 技术细节 | 实验场景 |
|------|----------|----------|----------|
| **SUBLIME** [16] | 首个 **无监督图结构学习** 框架，利用 **自监督对比学习** 把“锚图”与学习到的图对齐。 | 通过 **Contrastive Loss** 最大化锚图与学习图的相似度；采用 **Bootstrapping** 让学习图逐步更新锚图；提供多种 **图学习器**（如 GCN、Diffusion）和 **后处理**。 | 在 Cora、Citeseer、Pubmed 等 8 个基准上，图结构质量（edge F1）显著优于监督 GSL 方法。 |
| **Detection of Correlated Alarms Using Graph Embedding** [35] | 将 **工业报警相关性** 转化为 **图嵌入 + 聚类** 任务，帮助运维辨识冗余报警。 | 使用 **Node2Vec/DeepWalk** 生成报警节点嵌入，随后聚类检测高度相关的报警子图。 | 在 Tennessee‑Eastman 过程模拟数据上验证，成功剔除 28% 冗余报警，提升控制员响应效率。 |
| **Optimisation of Structured Neural Controller Based on Continuous‑Time Policy Gradient** [8] | 将 **控制理论结构**（如 Lyapunov 稳定性）嵌入 **神经网络可调参数**，并通过 **连续时间策略梯度** 求解。 | 采用 **Adjoint Sensitivity** 计算代价函数对网络权重的导数；保证控制器在物理层面仍具 **可解释性 & 稳定性**。 | 在 航天姿态控制 (六自由度) 仿真中实现比纯 NN 控制器更快收敛、误差更小。 |
| **Parameterized Convex Universal Approximators** [9] | 提出 **PMA / PLSE** 两类 **参数化凸逼近网络**，能够以 **条件变量** 为输入生成 **凸函数** 的可微近似。 | 将传统 **max‑affine / log‑sum‑exp** 的固定参数改为 **连续函数**（如小型 NN）映射条件变量；证明 **通用逼近** 定理。 | 在 高维凸优化基准（portfolio, power flow）中，PLSE 在最优值误差上优于传统 MA / LSE。 |

> **科普说明**：传统图神经网络依赖 **已有的图结构**，如果图本身噪声或缺失，模型表现会受限。**SUBLIME** 用对比学习让模型 *自己* “发现” 合理的连边；同理，**控制器结构化优化** 把 **数学稳定性** 与 **深度学习可调性** 结合，使得系统在安全关键领域（如航空）更可靠。

---

### 4. **强化学习、离线学习与持续学习**  

| 论文 | 创新点 | 方法核心 | 评估 |
|------|--------|----------|------|
| **An Improved RL Algorithm for Learning to Branch** [3] | 将 **离线示教数据** 与 **自我交互** 融合，自动调节两者比例的 **Prioritized Storage**；加入 **Double DQN** 作为竞争性 Q‑网络。 | 先用示教数据快速预训练，随后逐步让 agent 自主探索；通过优先级存储平衡示教 vs 自生成样本。 | 在 **MIPLIB**、**Set Cover**、**Maximum Independent Set** 三个公开 MILP 基准上，超越传统启发式（e.g., strong branching）和已有 imitation‑learning 方法。 |
| **Chaining Value Functions for Off‑Policy Learning** [21] | 提出 **价值函数链**：先学习行为策略的 on‑policy 值，再在此基础上 **逐层 bootstrapping** 形成离策略估计，理论上保证收敛。 | 每一步构造 **k‑step expedition** 目标，使得链末端逼近原始 off‑policy TD 解；提供收敛证明。 | 在 **Baird’s counterexample**、随机 MDP 中实验，展示在原始 off‑policy TD 发散时仍能稳健收敛。 |
| **A New Look at Dynamic Regret for Non‑Stationary Stochastic Bandits** [26] | 在 **非平稳多臂赌博** 环境中，无需先验知道最优
