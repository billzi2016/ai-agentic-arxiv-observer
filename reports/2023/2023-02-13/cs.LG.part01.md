# 2023-02-13 · cs.LG · Part 1/1

> 论文数：68 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑02‑13  cs.LG（机器学习）每日研究动态报告**  
（共 68 篇论文）  

---  

## 1. 本日热点方向概览  

| 方向 | 关键关键词 | 受关注度（本日出现篇数） |
|------|------------|------------------------|
| **非凸随机优化与迭代算法** | $(L_{0},L_{1})$‑smooth、STORM、Lion、长卷积、近似最优样本复杂度 | 5 |
| **联邦学习与鲁棒/自适应优化** | Byzantine、GAS、FedDA、FedBiOAcc、PerAda、客户端过滤、重启双均值 | 7 |
| **安全/约束强化学习** | step‑wise violation、SUCBVI、SRF‑UCRL、自动噪声过滤、分层策略学习 | 4 |
| **图神经网络、图结构学习** | TIGER、图摘要、图拉普拉斯估计、动态图嵌入、图自编码器、跨模态图 RL | 6 |
| **长序列建模 / Transformer 变体** | 长序列、稀疏注意力、FlashButterfly、Long‑Convolution、分布式多头注意力 | 5 |
| **公平、偏差与因果学习** | 机器公平、因果战略分类、采样偏差检测、FairCVtest、不可判定性 | 5 |
| **可解释性、校准与不确定性** | 预测阈值、SHAP、Dropout 位置、Calibration‑PCS、Density‑Softmax、Probabilistic Circuits | 6 |
| **多模态对比学习与提示工程** | CLIP、MMCL、Prompt Weighting、text‑image zero‑shot、Unpaired 数据 | 3 |
| **模型压缩、部署与加速** | Stitchable Networks、TAG、Octree CFD、Domain‑Decomposition CNN‑DNN、低维代理模型 | 5 |
| **元学习、数据蒸馏、无监督表示** | Dataset Distillation、GFlowNet‑EM、自监督时间序列、无标签示例、主动学习 | 5 |
| **其它跨学科及应用** |  心电图身份识别、帕金森疾病筛查、医学 CFD、图像编辑防御、加密推断、AI 招聘公平 | 7 |

> **总体印象**：本日报告显示，**算法层面的改进**（更低的样本/通信复杂度、更高的并行性）与 **系统层面的部署/安全**（联邦学习、强化学习安全约束、模型防御）并行发展；与此同时，**公平、可解释性和不确定性** 仍旧是跨任务的热点，且多数工作已经给出 **理论保证 + 大规模实验** 双重支撑。

---  

## 2. 代表性工作分类与核心贡献  

下面按主题对每篇论文进行概括，确保覆盖 **核心贡献、方法特点、实验场景**，并为非专业读者提供简要科普说明。  

### 2.1 非凸随机优化与新型迭代算法  

| 编号 | 论文标题 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|----------|-----------|
| **[1]** | *Near‑Optimal Non‑Convex Stochastic Optimization under Generalized Smoothness* | 首次在 $(L_{0},L_{1})$‑smooth条件下提供 **高概率** $O(\log(1/(\delta\epsilon))\epsilon^{-3})$ 采样复杂度，且只需 **常数批大小**。 | 复用 **STORM** 的简化变体，针对仿射噪声做了细致分析；同时恢复了期望收敛的 $O(\epsilon^{-3})$ 上界。 | 证明层面：收敛率；实验：对比批大小需求，展示在流式数据中的优势。 |
| **[5]** | *Universal Online Optimization in Dynamic Environments via Uniclass Prediction* | 提出 **统一框架** 将动态在线优化**转化为单类预测**（uniclass prediction），摆脱传统 “专家+元算法” 架构。 | 只需用户自行指定单类损失函数，即可控制 **动态 regret**；首次在一般凸函数上实现 **最优动态 regret**。 | 理论证明+合成动态数据集实验，显著优于现有通用算法。 |
| **[34]** | *Near‑Optimal Cryptographic Hardness of Agnostically Learning Halfspaces and ReLU Regression under Gaussian Marginals* | 在 **学习困难性** 方向给出 **近最优的计算下界**（基于 LWE 难题），说明在高斯边缘下的半空间学习与 ReLU 回归是 **密码学上不可高效求解** 的。 | 通过精细的降维与证明技巧，统一半空间与 ReLU 两类任务的硬度。 | 理论贡献，未提供实验。 |
| **[57]** | *Symbolic Discovery of Optimization Algorithms*（Lion） | 自动化搜索得到 **Lion**（Evolved Sign Momentum）优化器：仅保存动量、使用 sign‑操作，显著 **内存友好** 且 **计算成本低**。 | 基于 **程序搜索 + 简化策略**，在无限稀疏空间中发现高效更新规则。 | 在 ImageNet、JFT、Vision‑Language 对比学习、Diffusion 等多任务上验证，提升准确率或降低计算成本。 |
| **[53]** | *Simple Hardware‑Efficient Long Convolutions for Sequence Modeling* | 通过 **平滑卷积核** 与 **FlashButterfly** 加速实现，证实 **长卷积** 能匹配或超越 **State‑Space Models**（SSM）在长序列上的表现。 | 关键技巧：对卷积核进行“压扁”（squash） → 平滑；利用 **Butterfly 分解** 降低 GPU I/O。 | 在 LRA、WikiText103、图像分类等任务上超越 SSM，速度提升 2.2×‑7.2×。 |

> **科普**：非凸优化是大多数深度学习训练的理论基石。传统收敛分析往往需要大批量梯度才能保证效率，而**[1]** 通过改进的 STORM 让批量保持常数，适用于流式或资源受限的场景。**Lion**（[57]）则展示了**符号搜索**能发现比手工调参更简洁、更高效的优化器。  

### 2.2 联邦学习、分布式训练与鲁棒聚合  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|----------|-----------|
| **[6]** | *Byzantine‑Robust Learning on Heterogeneous Data via Gradient Splitting* | 阐明 **非 IID** 环境下现有 Byzantine 防御失效的根本原因（维度灾难 + 梯度异质性），并提出 **GAS**（Gradient Splitting） 使任何现有 robust AGR 能适配非 IID 数据。 | 将梯度切分为子空间，分别使用稳健聚合；提供收敛分析。 | 多真实数据集（CIFAR‑10、EMNIST 等）实验验证。 |
| **[7]** | *FedDA: Faster Framework of Local Adaptive Gradient Methods via Restarted Dual Averaging* | 为 **本地自适应梯度**（如 Adam）提供统一框架 **FedDA**，实现 **$\tilde O(\epsilon^{-1.5})$** 的梯度复杂度和 **$\tilde O(\epsilon^{-1})$** 的通信复杂度。 | 采用 **重启双均值**（restarted dual averaging）+ 多种梯度估计/学习率公式的可插拔设计。 | 在 FEMNIST、Shakespeare、Cifar‑10 等 FL 任务上与 FedAvg、FedProx 对比。 |
| **[49]** | *FilFL: Client Filtering for Optimized Client Participation in Federated Learning* | 引入 **客户端过滤**：每轮依据 **组合目标函数** 选出最有价值子集，而非逐个挑选。 | 贪心过滤算法；理论收敛在 **非 IID** 环境下仍然保持。 | 在视觉、语言任务上提升收敛速度、最高 10% 测试精度。 |
| **[60]** | *Communication‑Efficient Federated Bilevel Optimization with Local and Global Lower Level Problems* | 首次针对 **联邦双层优化**（如联邦元学习、联邦数据清洗）设计 **FedBiOAcc**，实现 **通信复杂度 $O(\epsilon^{-1})$**、**样本复杂度 $O(\epsilon^{-1.5})$**。 | 通过 **动量方差缩减** 与 **分布式超梯度估计** 加速；支持 **本地/全局下层** 两种结构。 | 在联邦数据清洗、联邦表征学习任务上显著优于基线。 |
| **[52]** | *PerAda: Parameter‑Efficient Federated Learning Personalization with Generalization Guarantees* | 提出 **adapter‑based** 个性化框架，仅更新 **12.6%** 参数，兼顾 **通信/计算** 与 **分布外鲁棒性**。 | 通过 **全局 adapter** 的知识蒸馏约束本地 adapter，提供 **泛化界** 与 **非凸收敛** 证明。 | 在 CheXpert（医学）与 CIFAR‑10‑C（OOD）上分别提升 4.85% / 5.23%。 |
| **[11]** | *Expediting Distributed DNN Training with Device Topology‑Aware Graph Deployment*（TAG） | 将 **DNN 计算图** 与 **设备拓扑图** 共同输入 **GNN**，联合搜索出 **最优分布式训练策略**，并配合 **无损梯度压缩**。 | 兼容 **未见模型/拓扑**，实现最高 4.56× 加速。 | 多主流网络（ResNet、BERT）与多种集群拓扑实验。 |
| **[45]** | *Stitchable Neural Networks*（SN‑Net） | 在 **模型族**（如 Swin、DeiT）内部 **拼接** 多尺度预训练模型，形成 **弹性推理网络**，可在运行时随资源动态切换。 | 只需少量微调即可在 **锚模型** 之间平滑插值；一次训练可覆盖上百个子模型。 | ImageNet、Swin 挑战赛上显示几乎不损失性能的弹性。 |

> **科普**：联邦学习的核心难点是 **通信开销** 与 **数据异质性**。**GAS**（[6]）通过切分梯度让鲁棒聚合不受非 IID 干扰；**FedDA**（[7]）与 **PerAda**（[52]）则在 **自适应学习率** 与 **参数高效个性化** 方面突破了传统 FedAvg 的“全局统一”。**TAG** 与 **SN‑Net** 展示了 **硬件感知调度** 与 **弹性模型组合** 在大规模训练和部署中的实际价值。  

### 2.3 安全/约束强化学习  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|----------|------|
| **[4]** | *Provably Safe Reinforcement Learning with Step‑wise Violation Constraints* | 引入 **逐步违规约束**（step‑wise violation），不假设必有安全动作；提出 **SUCBVI**，实现 **$\tilde O(\sqrt{ST})$** 违规上界与 **$\tilde O(\sqrt{H^{3}SAT})$** regret。 | 进一步发展 **安全奖励‑自由探索**（SRF‑UCRL），在 **$(\varepsilon,\delta)$‑PAC** 框架下提供样本复杂度上界。 | 合成 MDP、机器人控制、自动驾驶模拟。 |
| **[40]** | *Automatic Noise Filtering with Dynamic Sparse Training in Deep Reinforcement Learning* | 针对 **极噪环境**（99% 特征为噪声）提出 **ANF**：在深度 RL 中使用 **动态稀疏输入层** 过滤噪声。 | 与 **SAC、TD3** 结合，稀疏比例最高 95%，显著提升样本效率。 | 程序化噪声环境、特征置换迁移实验。 |
| **[21]** | *Unlabeled Imperfect Demonstrations in Adversarial Imitation Learning* | 将 **不完美专家示例** 视为 **未标记正例**，采用 **正‑未标记（PU）对抗模仿学习**，在训练过程中自适应挑选匹配的示例。 | 理论证明 **自步调** 能在不完全专家数据上学到最优策略。 | MuJoCo 与 RoboSuite 任务展示显著提升。 |
| **[59]** | *Guiding Pretraining in Reinforcement Learning with Large Language Models*（ELLM） | 使用 **LLM** 生成潜在人类有意义的目标，以 **奖励** 方式指引探索，克服稀疏奖励难题。 | 通过 **prompt‑to‑goal** 机制，在 **Crafter** 与 **Housekeep** 环境中提升覆盖率与下游表现。 | 代码公开，实验对比标准探索基线。 |

> **科普**：在安全关键的 RL 系统（如机器人、自动驾驶）里，**每一步的安全违规** 必须显式控制。**SUCBVI** 在理论上给出对违规次数的置信上界，而 **ANF** 则在感知层
