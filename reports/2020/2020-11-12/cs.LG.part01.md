# 2020-11-12 · cs.LG · Part 1/1

> 论文数：34 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑11‑12 cs.LG 每日研究动态报告  

**全文结构**  
1. 本日热点方向概览  
2. 代表性工作（按研究主题）  
3. 逐篇论文核心贡献与技术要点（34 篇）  
4. 值得关注的趋势与未来方向  

---  

## 1. 本日热点方向概览  

| 主流主题 | 涉及篇数 | 关键技术/关键词 |
|----------|----------|----------------|
| **可解释性、稳健性与公平** | 5 | 对抗训练、后置不确定性、Robust/Stable explanations、Invariant Risk Minimization、人工神经可变性 |
| **对抗/可行动的反事实解释** | 2 | 递归 (recourse)、对抗训练、PAC confidence set |
| **多模态 / 视图缺失学习** | 2 | Cross Partial Multi‑View Networks、集合隐藏交互张量分解 (cHITF) |
| **联邦学习、数据不平衡** | 2 | Fed‑Focal Loss、Heterogeneous Data‑Aware FL |
| **强化学习及其扩展** | 6 | 多智能体 DQN + GNN、层次 RL、跨层优化 + DRL、视频‑强化学习 (RLV)、稳态 RL、通用逆向规划 (MEIP) |
| **稀疏、模型压缩与高效计算** | 3 | 非结构化稀疏卷积、稀疏 SGD + Majority Voting、稀疏 PCA + 证书 |
| **迁移学习 / 细调** | 2 | Bi‑tuning、基于 Normality 的阈值设定 |
| **新型神经元模型** | 1 | Leaky‑Integrate‑Analog‑Fire (LIAF) |
| **应用驱动的深度学习** | 8 | 智能收银 (I‑POST)、阿尔茨海默病影像、道路网络车队管理、柏油路面车辙预测、癌症深度学习基准 CANDLE、性能/功耗建模、符号求解 PDE、目标‑无关学习 |
| **组合优化与学习策略** | 2 | Curriculum learning for neural combinatorial optimization、Robust linear‑threshold influence maximization |
| **异常检测** | 2 | 弱监督 + Digital Twin、基于 Normality 的阈值调整 |

从整体上看，**“模型的可解释性与稳健性”**仍是机器学习社区的核心关注点；与此同时，**多智能体强化学习**、**稀疏/高效模型**、**跨域迁移与联邦学习**继续快速演进。应用层面，**AI 在实体经济（零售、交通、建筑、医疗）中的端到端落地**显得尤为活跃。

---  

## 2. 代表性工作（按研究主题）  

### 2.1 可解释性、稳健性与公平  

| 论文 | 主要创新 | 实验/验证 |
|------|----------|----------|
| **Robust and Stable Black Box Explanations** (4) | 首次将 **对抗训练的 minimax 框架** 用于后置解释，直接在解释模型上加入鲁棒性约束，实现对最坏扰动的高保真解释。实现了线性模型与 decision‑sets 两种解释形式的具体求解。 | 在真实数据集与合成数据集上对比传统 LIME/SHAP，显著提升了在分布漂移下解释的 **准确率** 与 **Stability**，且几乎不牺牲原始解释的 fidelity。 |
| **Artificial Neural Variability for Deep Learning** (11) | 从神经科学的 **“神经可变性”** 启发，提出 **Artificial Neural Variability (ANV)** 机制，并证明它等价于对 **互信息的正则化**；进而设计 **Neural Variable Risk Minimization (NVRM)** 与对应优化器，实现对 **过拟合、标签噪声记忆、灾难性遗忘** 的全方位缓解。 | 在多任务 Continual‑Learning 场景、噪声标签分类实验中，误差下降 2–10% 以上，且忘记率显著降低。 |
| **A Review of Uncertainty Quantification in Deep Learning** (12) | 系统综述 **贝叶斯近似** 与 **集成学习** 两大 UQ 路线，梳理在计算机视觉、医学影像、NLP、强化学习等 10+ 领域的最新进展，并指出现存 **可扩展性、标度化** 的挑战。 | 归纳 100+ 论文，给出可视化的技术矩阵，帮助读者快速定位适用方法。 |
| **Fairness and Robustness in Invariant Learning** (23) | 将 **Invariant Risk Minimization (IRM)** 引入 **毒性评论分类** 的公平性评估，实验表明 IRM 在 OOD（分布外）准确率和 **Demographic Parity** 指标上均超出传统 ERM。 | 在 Jigsaw Toxicity 数据集上多次实验，报告“公平性提升 + 2% OOD 准确率”。 |
| **When Does Uncertainty Matter?** (3) | 通过 **1300+** 问卷数据，实证 **后验预测分布**（而非仅点估计）对人类决策的影响：显著降低了用户对模型预测的异议，尤其在高水平机器学习专业知识的用户中更为明显。 | 用户实验覆盖 **租金预测** 场景，量化了 **决策一致性提升 5–12%**。 |

> **共性**：均围绕“**如何让模型的输出在不确定或对抗环境下仍可信**”。方法上倾向于 **对抗训练、信息论正则化、后验分布可视化**，并在 **真实任务**（金融、社交、医学）中做了细致评价。  

### 2.2 对抗/可行动的反事实解释  

| 论文 | 主要创新 | 实验 |
|------|----------|------|
| **Learning Models for Actionable Recourse** (2) | 将 **对抗训练** 与 **PAC confidence set** 结合，得到一种 **在保证高概率可行动的模型**：在保持原有精度的前提下，理论上保证受影响个体能够找到改变特征获得正向预测的路径。 | 在信用、司法等公开数据集上，与现有 Counterfactual 方法对比，**可行动率提升 15%**，且整体 AUC 下降 <1%。 |
| **Learning causal representations for robust domain adaptation** (17) | 假设 **因果关系跨域不变**，构造 **Causal AutoEncoder (CAE)**：先学习低维潜在表征，再用因果结构学习区分 **因果表征** 与 **任务无关表征**，只使用单源数据即可实现跨域迁移。 | 在 Office‑Home、DomainNet 等 3 大基准上，对比 DANN、CDAN，得到 **平均目标域准确率提升 3–5%**。 |

> **共性**：均强调 **在模型决策背后提供可操作的“改动建议”**，并从 **理论可证明** 的角度出发提升方法可信度。  

### 2.3 多模态 / 视图缺失学习  

| 论文 | 核心方法 | 亮点 |
|------|----------|------|
| **Deep Partial Multi-View Learning** (5) | 提出 **Cross Partial Multi‑View Networks (CPM‑Nets)**，通过 **“退化过程”** 将缺失视图视作信息压缩，并配合 **对抗式缺失视图重建** 与 **非参数分类损失**，实现对缺失视图的稳健表示学习。 | 在公开多视图数据集（e.g., Handwritten, Caltech‑101）上，**分类准确率提升 4–6%**，并在缺失率 30% 以上仍保持竞争力。 |
| **Learning Inter‑Modal Correspondence and Phenotypes from Multi‑Modal EHR** (16) | 开发 **collective Hidden Interaction Tensor Factorization (cHITF)**：在未观测的 **药‑诊对应关系** 上联合学习张量分解，直接从 **MIMIC‑III** 中恢复高质量的 **临床表型** 与 **跨模态对应**。 | 相比基线 **PARAFAC2、CP‑TF**，在 **表型预测 AUPRC 提升 7%**，且对应关系可视化符合临床经验。 |

> **共性**：聚焦 **视图/模态不完整** 的真实场景，强调 **对缺失信息的推断和跨模态一致性**。   

### 2.4 联邦学习、数据不平衡  

| 论文 | 创新点 | 结果 |
|------|--------|------|
| **Fed‑Focal Loss for imbalanced data classification in Federated Learning** (13) | 在 FL 框架中引入 **Focal‑style 加权交叉熵** + **可调采样**，通过 **client‑level 贡献权重** 进一步聚焦稀有类样本。 | 在 MNIST、FEMNIST、VSN、HAR 四个基准上，**不平衡场景下准确率提升 9% 以上**，且可直接迁移到 **FedAvg、FedProx** 等算法。 |
| **Heterogeneous Data‑Aware Federated Learning** (21) | 提出 **双层参数结构**：在服务器端聚合 **通用层**，在每个客户端保留 **任务专属层**，缓解 **非 i.i.d.、类别缺失、模态差异** 的负面影响。 | 在 Femnist 与内部交通分类数据集上，**整体准确率提升 5–8%**，在极端非 i.i.d. 场景下仍保持收敛。 |

> 两篇工作均关注 **FL 环境下的分布不均衡与数据异构**，从 **损失函数设计** 与 **模型结构分层** 两个方向提供解决方案。  

### 2.5 强化学习及其扩展  

| 论文 | 关键技术 | 应用/实验 |
|------|----------|----------|
| **Optimizing Large‑Scale Fleet Management … with Graph Neural Network** (6) | 将 **多智能体 DQN** 与 **图神经网络 (GNN)** 结合，用图表示真实路网结构，提升对空间‑时间需求的感知。 | 在模拟的 **北京/深圳** 打车数据上，**平均接单率提升 12%**，相较于基于格子划分的基线减少 8% 的计算开销。 |
| **Hierarchical reinforcement learning for efficient exploration and transfer** (18) | 构造 **不变状态压缩空间**，在其上定义 **子任务迁移**，实现对稀疏奖励任务的快速探索与跨任务迁移。 | 在 Maze、Key‑Door、Robot‑Manipulation 三类稀疏任务中，学习效率提升 2‑3 倍。 |
| **Cross Layer Optimization and Distributed Reinforcement Learning for Wireless 360° Video Streaming** (19) | 通过 **跨层 (physical‑application) 优化** + **actor‑critic DRL**，在 **tile‑based 360° 视频** 中实现 **QoE‑fairness** 与 **最低速率保障**。 | 在真实 5G‑NR 仿真平台上，与传统基准相比 **QoE 提升 18%**，且 **公平指数提升 22%**。 |
| **Reinforcement Learning with Videos: Combining Offline Observations with Interaction** (26) | 设计 **RLV 框架**：使用 **未标注的人类视频** 作为离线观测，搭配 **视觉域适配网络** 与 **在线交互**，显著降低样本需求。 | 在机器人抓取、导航两项视觉任务上，**样本数下降 45%**，成功率不低于从零学习的基线。 |
| **Steady State Analysis of Episodic Reinforcement Learning** (29) | 证明 **有限时域的episodic MDP** 在任意行为策略下均存在 **唯一稳态分布**，并提出 **Steady‑State Policy Gradient** 定理，利用稳态采样提升策略梯度效率。 | 在 CartPole、Atari 5 个基准上，收敛速度提升 30%~50%。 |
| **Generalized Inverse Planning: Learning Lifted non‑Markovian Utility** (34) | 在 **Inverse Planning** 框架下，提出 **Maximum Entropy Inverse Planning (MEIP)**，能够学习 **非马尔可夫、抽象化 (lifted)** 的任务效用，适用于 **人类示范** 的任务抽象。 | 在折叠任务、块堆叠两项实验中，学得的效用能够在未见环境下直接迁移，成功率提升约 15%。 |

> **共性**：**空间结构化**（GNN、图表示）、**层次/抽象化**（层次RL、非马尔可夫效用）以及 **数据效率**（利用离线视频、稳态分布）是本日强化学习的主线。  

### 2.6 稀疏、模型压缩与高效计算  

| 论文 | 技术要点 | 实验结论 |
|------|----------|----------|
| **When deep learning models on GPU can be accelerated by taking advantage of unstructured sparsity** (14) | 对 **非结构化稀疏卷积** 进行 **direct sparse kernels** 实现，对比 **结构化裁剪** 的加速潜力；同时评估 **低精度 (FP16/INT8)** 对稀疏加速的协同效应。 | 在 VGG‑16、ResNet‑50 的 1×1 层上，稀疏率 ≥90% 时 **GPU 推理速度提升 2.5‑3×**，且精度下降 <0.3%。 |
| **Distributed Sparse SGD with Majority Voting** (24) | 引入 **多数投票** 来统一各工作节点的 **top‑K 稀疏梯度结构**，从而显著降低 **通信开销**（一次压缩可达 4000×）且不损失模型精度。 | 在 CIFAR‑10 上使用 ResNet‑20，训练 200 epoch 后 **准确率 92.3%**（与全梯度 SGD 差距 <0.1%）。 |
| **Sparse PCA: Algorithms, Adversarial Perturbations and Certificates** (28) | 通过 **证书 (certificate)‑驱动的上界** 设计 **鲁棒的 Sparse PCA** 算法（SDP 或低阶 SOS），在 **对抗扰动** 下仍保持稀疏主成分恢复。 | 在合成及真实基准（基因表达、图像）上，实现 **对抗扰动 ≤0.01** 时仍保持 **support
