# 2022-11-15 · cs.LG · Part 1/1

> 论文数：67 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑11‑15  cs.LG 研究动态报告（共 67 篇）**  
*报告撰写者：arXiv 学术舆情分析师*  

---

## Ⅰ. 总览

- **论文数量**：本日共有 67 篇 cs.LG（机器学习）类预印本。  
- **主题分布**：  
  - **联邦学习 / 多任务协同**（12 篇）  
  - **强化学习与状态构建**（5 篇）  
  - **图神经网络与图结构鲁棒性**（8 篇）  
  - **可解释/医学/健康 AI**（10 篇）  
  - **对抗攻击与安全防御**（5 篇）  
  - **自监督、生成模型与理论分析**（9 篇）  
  - **多标签/统计学习、优化与理论**（6 篇）  
  - **其他（如元学习、神经过程、功率律等）**（12 篇）  

整体来看，**“数据稀缺、隐私保护、模型可解释性”** 仍是驱动研究的核心动因；**联邦学习** 与 **图结构鲁棒性** 的交叉创新尤为活跃；同时 **自监督/对抗安全**、**强化学习的状态表示** 以及 **理论层面的深度学习谱分析**（如 NTK）也出现多篇突破性工作。

下面按照 **热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势** 的层次展开，力求让非专业读者也能把握每篇论文的核心贡献。

---

## Ⅱ. 热点方向与代表性工作

### 1️⃣ 强化学习（RL）中的状态构建与离线学习

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **[1] Agent‑State Construction with Auxiliary Inputs** | 系统化探讨 *auxiliary inputs*（辅助输入）在部分可观测 RL 环境中的作用，提出将不同行为历史、uncertainty 等信息显式加入状态构建。 | 通过示例展示辅助输入能够区分观测别名、实现更平滑的状态插值；与 RNN、TBPTT 互补，提升长期 credit assignment。 | 多种离线/在线 RL 基准（未具体列出）验证性能提升。 |
| **[21] Contextual Transformer for Offline Meta Reinforcement Learning** | 将 *prompt‑tuning* 思路迁移到离线 RL：在离线数据上自监督预训练 Transformer，并用 “context vector sequence” 作为 Prompt 引导策略。 | 两层创新：① 基于离线数据的自监督预训练；② 将任务间上下文当作 Prompt，实现 Meta‑RL 泛化。 | D4RL（单智能体离线 RL）、MuJoCo（Meta‑RL）以及 SMAC（多智能体）三个基准均取得显著提升。 |
| **[33] Offline Reinforcement Learning with Adaptive Behavior Regularization** | 提出 *Adaptive Behavior Regularization (ABR)*，在离线 RL 中动态平衡模仿行为与提升性能的冲突。 | 仅使用样本级正则项，无需额外模型或价值函数约束；根据数据分布自动调节克隆强度。 | D4RL 数据集实验显示 ABR 在多数任务上超过 SOTA 方法。 |
| **[15] An Improved Analysis of (Variance‑Reduced) Policy Gradient and Natural Policy Gradient Methods** | 统一分析 PG 与 NPG 的收敛性，给出方差减少版的 **SRVR‑NPG**，实现全局收敛并提供更紧的样本复杂度。 | 通过观察 Fisher 信息矩阵正定性，将方差减少技术引入 NPG；证明 PG 与 NPG 的相互提升。 | 理论分析为主，实验验证收敛速度提升。 |
| **[21]（已列）** | 同上 | 同上 | 同上 |

> **科普解释**：在 RL 中，环境的观测往往不足以唯一确定“当前到底处于哪个状态”。论文 [1] 通过把额外信息（如不确定性估计）显式加入状态，使得智能体能够更好地区分相似观测。随后 [21] 与 [33] 关注如何在 **离线数据**（即只能从历史记录学习）下训练 RL 策略，分别用 *Prompt* 与 *自适应正则* 的方式帮助智能体在不产生新交互的情况下仍能提升性能。

---

### 2️⃣ 联邦学习（FL）与个性化/跨域协同

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **[3] Quantifying the Impact of Label Noise on Federated Learning** | 首次给出 **标签噪声** 对 FL 的理论上界（误差线性随噪声率）并在 MNIST、CIFAR‑10 上实验验证。 | 通过上界推断噪声会减慢收敛并导致过拟合。 | 评估多种 FL 算法在噪声不同的客户端上的表现。 |
| **[8] Federated Adaptive Prompt Tuning for Multi‑Domain Collaborative Learning (FedAPT)** | 在 FL 场景下对 **CLIP** 等大模型进行 **Prompt‑Tuning**，并通过 **meta‑prompt + adaptive network + keys** 实现每个样本的领域自适应 Prompt。 | 只学习 <10% 参数即可实现多域图像分类；服务器分配唯一 key 给每个客户端，提升个人化 Prompt。 | 两个多域图像数据集（有监督/无监督）实验。 |
| **[14] Personalized Federated Learning with Multi‑branch Architecture (pFedMB)** | 提出 **多分支网络**，每层拆分为多个分支并为每个客户端学习分支权重，实现“相似客户端共享知识”。 | 加权平均聚合每个分支；通信成本低。 | CIFAR‑10 / CIFAR‑100 实验显示优于 SOTA 个性化 FL。 |
| **[22] FedTune: Efficient Federated Fine‑Tuning with Pre‑trained Transformers** | 系统性对比三类 **Fine‑tuning**（输入层、额外模块、Backbone）在 **Vision‑Language**（CLIP）与 **Vision**（ViT）模型上的 FL 表现。 | 发现 **仅调节 backbone bias** 效果最佳；预训练模型显著降低过拟合、提升收敛速度。 | 多个公开 FL 基准。 |
| **[45] Decentralized Federated Learning: Fundamentals…** | 综述 **去中心化 FL（DFL）** 的体系结构、通信、安保、指标，并对现有 DFL 框架进行对比评测。 | 为 DFL 的研究提供完整的概念图谱与未来趋势指引。 | 大量文献调研，未提供新实验。 |
| **[11] Federated Learning for Healthcare Domain – Survey** | 专注 **医疗** 场景的 FL 应用，系统梳理挑战（隐私、异构数据、法规）与已有解决方案。 | 为从事医疗 FL 的研究者提供“一站式”参考。 | 综述性质。 |
| **[30] Differentially Private Sampling from Distributions** | 引入 **私有抽样** 任务：在满足差分隐私的前提下，仅输出 **单个** 样本；给出上、下界，比较与私有学习的关系。 | 对离散、二进制、带偏置的 product 分布分别给出紧界。 | 理论贡献为主。 |
| **[20] Bayesian Federated Neural Matching that Completes Full Information** | 改进 **PFNM**（Probabilistic Federated Neural Matching）在每轮迭代加入 **KL‑penalty**，补足全局信息缺失。 | 在图像分类、语义分割上实验证明效果提升。 | 实验验证。 |
| **[24] Physics‑Informed Machine Learning: A Survey** | 为 **物理感知 ML** 绘制全景图，分类任务、先验表示、融合方法，并提出开放问题。 | 兼顾科学计算与深度学习。 | 综述。 |

> **科普解释**：联邦学习让多台设备在不共享原始数据的前提下共同训练模型。近期的热点是 **“少量可学习参数”**（如 Prompt、bias）以及 **“个性化/多域适配”**。论文 [8] 把 Prompt 视作每个领域的“钥匙”，只学习少量参数即可让大模型在不同数据域上都表现良好；[14] 用多分支网络让客户端自行决定使用哪些子网络，从而在数据分布相近的客户端间实现“软共享”。同时间，**噪声标签**、**差分隐私抽样** 等数据质量与隐私问题也被量化（[3],[30]），提醒实践者在部署 FL 时关注 **数据质量** 与 **隐私预算**。

---

### 3️⃣ 图神经网络（GNN）与图结构鲁棒性/防御

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **[7] Neighborhood Convolutional Network (NCN)** | 将 **decoupled GCN** 的聚合结果作为 **输入**，再用专门的卷积网络做特征学习；引入 **mask training** 降低训练成本。 | 兼顾高效邻域聚合与强表达特征学习；在同质、异质图上全面提升节点分类。 | 多种公开图数据集。 |
| **[18] Adaptive Multi‑Neighborhood Attention based Transformer (MNA‑GT)** | 为 **Graph Transformer** 设计 **多邻域注意力核**，每个核捕获不同跳数的结构信息，并通过注意层学习核重要性。 | 动态适配任意拓扑，比固定 Laplacian / shortest‑path 更通用。 | 多个图基准实验显示显著优势。 |
| **[25] Resisting Graph Adversarial Attack via Cooperative Homophilous Augmentation (CHAGNN)** | 针对 **Graph Injection Attack (GIA)**，通过 **同质性增强**（生成伪标签、削减异质边）迭代提升图的同质性并提升鲁棒性。 | 结合模型‑数据的交互式迭代，提供理论分析保证。 | 多种真实图数据集对比 SOTA 防御。 |
| **[39] ANOMULY: Anomaly Detection in Multiplex Dynamic Networks** | 在 **多层（multiplex）动态网络** 上提出 **层次节点状态 + GRU + 跨层注意** 的异常边检测框架。 | 可同时建模时序演化和多关系交叉；在脑网络、区块链安全等任务中表现 SOTA。 | 9 个真实数据集（包括脑网络）。 |
| **[56] Graph Sequential Neural ODE Process (GSNOP)** | 将 **Neural Process** 与 **Neural ODE** 结合，建模 **稀疏／动态** 链接预测的随机过程。 | 引入函数分布、时间连续性，可与任意 DGNN 组合。 | 在三大动态图数据集上显著提升。 |
| **[41] CardiacGen: Hierarchical Deep Generative Model for Cardiac Signals** | 虽为生理信号生成模型，但采用 **层次化模块 + 多目标正则** 的生成框架，对时序信号的 **可解释合成** 有借鉴意义。 | 可用于数据增强，提升后续分类器。 | 心电图、血压等数据集。 |
| **[19] MORA: Model‑Reweighing Attack for Ensemble Robustness Evaluation** | 通过 **重新加权子模型梯度** 的方式，快速评估并攻击 **ensemble** 防御，揭示现有 SOTA 对抗评估的高估问题。 | 在 CIFAR‑10/100 上将多数 ensemble 的鲁棒性降至 0%。 | 对抗攻击实验。 |
| **[44] REPAIR: Renormalizing Permuted Activations for Interpolation Repair** | 研究 **网络线性插值** 障碍，提出 **REPAIR** 通过重新归一化激活来缓解 “方差坍塌”。 | 与 **Neuron Alignment** 结合后大幅降低 loss barrier（ResNet‑50 在 ImageNet 降 74%）。 | 大规模图像分类实验。 |

> **科普解释**：图神经网络用于处理社交网络、分子结构、交通网络等**非欧几里得**数据。最近的工作聚焦两大难点：① **规模与效率**（NCN 用聚合结果直接喂入卷积，省去全图矩阵运算），② **鲁棒性**（CHAGNN、MORA、REPAIR 关注对抗攻击或模型融合时的脆弱性）。其中 **MNA‑GT** 与 **GSNOP** 为 **Transformer** 与 **Neural ODE** 等前沿技术在图上落地提供了范式。

---

### 4️⃣ 可解释/医学/健康 AI（Interpretability & Healthcare）

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **[2] Extending the Neural Additive Model for Survival Analysis with EHR Data** | 在 **NAM** 基础上加入 **pairwise feature interaction** 网络，推出 **TimeNAM**（非比例风险模型），在胃癌 EHR 数据上匹配/超越黑盒 SOTA。 | 兼顾 **可解释性** 与 **非比例风险**（时间变系数）。 | 标准生存数据集 + SNUHGC 胃癌数据。 |
| **[9] Machine Learning Methods Applied to Cortico‑Cortical Evoked Potentials** | 对 10 种分类器在 **CCEP** 数据上定位 **癫痫发作起始区（SOZ）** 进行比较，验证机器学习在临床定位上的潜力。 | 首次系统性基准评估；为后续临床合作提供基准。 | 多中心 CCEP 数据。 |
| **[10] Pretraining ECG Data with Adversarial Masking** | 使用 **对抗生成的 mask** 作为自监督增强，对 12‑lead ECG 进行预训练；在心律失常与性别分类任务中显著提升稀缺数据情形下的准确率。 | 与随机 mask、3KG 对比，展示在 “数据少” 场景下的强鲁棒性。 | 两个下游 ECG 任务。 |
| **[26] EDEN: Event Detection Network for Breast Cancer Recurrences** | 提出 **时间感知 LSTM** + 专门的 **生存损失**，能够在行政索赔数据中自动标注乳腺癌复发时间。 | 同时处理 **右删失** 与 **访问时间间隔**，显著优于多种 SOTA。 | 大规模美国 BC 行政索赔数据。 |
| **[27] UniHPF:
