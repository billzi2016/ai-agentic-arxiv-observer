# 2021-08-02 · cs.LG · Part 1/1

> 论文数：28 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑08‑02 **cs.LG** 当日研究动态报告  

> 本报告基于当日 28 篇论文的标题与摘要撰写，严格遵循原文信息，避免任何捏造。所有专有名词、模型、数据集、方法名称均保留原英文写法，便于读者检索。报告结构分为 **热点方向概览 → 代表性工作详述 → 新颖方法亮点 → 值得关注的研究趋势**，每一部分均力求信息密度高、易于科普。

---

## 1️⃣ 热点方向概览  

| 方向 | 涉及篇数 | 关键关键词 |
|------|----------|------------|
| **多目标优化 / 多任务学习** | 1 | Exact Pareto Optimal (EPO) Search, Chebyshev scalarization, 多任务深度学习 |
| **自适应激活函数与新型网络结构** | 4 | Bucketed PCA‑NN, Piecewise Linear Unit (PiLU), 深度 Stable 神经网络, Batch Normalization Preconditioning (BNP) |
| **元学习、少样本适应 & 迁移学习** | 4 | MAML, Bayesian Active Meta‑Learning, Few‑shot domain adaptation, 多任务元学习 |
| **联邦学习安全、隐私 & 分布式训练** | 3 | GAN‑based attack on FL, Federated Intrusion Detection, Gradient sparsification (hard‑threshold) |
| **图神经网络 (GNN) 与图学习** | 4 | 深度 GNN 评估, Shift‑Robust GNN, Graph AutoEncoder for cold‑start ranking, 多视图特征分类 |
| **时间序列生成与模拟校准** | 2 | PSA‑GAN, 多智能体模拟器校准（GAN + self‑attention） |
| **模型压缩、硬件感知量化** | 1 | MOHAQ (Multi‑Objective Hardware‑Aware Quantization) |
| **量子‑经典混合学习** | 1 | Hybrid Quantum‑Classical Neural Network for incident detection |
| **评估框架、工具库** | 3 | CARLA (Counterfactual & Recourse Library), Sequoia (Continual Learning), DGMLP (Deep Graph MLP) |
| **其他应用方向** | 4 | 低成本 PM2.5 传感器校准、最大化/满意化多臂老虎机、深度 Stable NN 的大宽度极限、线性化 Assignment Flow 参数学习、两阶段聚类方法、信息泄露攻击、Adversarial DRL in IoV |

> **总体趋势**：2021 年 8 月的 cs.LG 论文呈现出 **“从模型理论到系统实现、从安全隐私到硬件感知”的完整链条**。在算法层面，自适应激活函数、梯度稀疏化、正则化的优化器设计获得显著关注；在系统层面，元学习、联邦学习、持续学习框架等 **可复现、可评估的库** 成为加速社区进步的关键基石。

---

## 2️⃣ 代表性工作详述（按方向逐篇展开）

### 2.1 多目标优化 & 多任务学习  
**[1] Exact Pareto Optimal Search for Multi‑Task Learning and Multi‑Criteria Decision‑Making**  
- **核心贡献**：提出 **EPO Search**，一种基于 Chebyshev scalarization 的新型多目标优化算法，能够**保证收敛到 Exact Pareto Optimal (EPO) 解**且在初始化位于 Pareto 前沿时能够 **线性速率** 追踪整条前沿。  
- **方法特点**：理论上证明线性收敛；实证上展示对 **深度多任务网络** 的可扩展性（线性随变量数增长）。  
- **任务与实验**：在 **个性化医学、电子商务、气象水文** 三类真实数据集上训练深层 MTL 网络，分别与传统 CS‑based 方法对比，表现出更快收敛与更稳健的解。  
- **衍生算法**：基于 EPO Search 开发 **PESA‑EPO**（后验多准则决策的前沿近似）和 **GP‑EPO**（交互式偏好获取），在基准数据集上优于竞争方案。

### 2.2 自适应激活函数与新型网络结构  
| 论文 | 新颖点 | 实验/数据 |
|------|--------|----------|
| **[2] Bucketed PCA Neural Networks with Neurons Mirroring Signals** | 将 **PCA** 逐“桶” (bucket) 进行局部降维，保留 **神经网络的层次结构**；神经元的权重 **直接映射输入信号**，易解释。 | 在 **MNIST** 上实现 96%/98% 的准确率，表明大部分 DNN 的优势可以由此基准解释。 |
| **[6] Piecewise Linear Units Improve Deep Neural Networks** | 提出可学习的 **Piecewise Linear Unit (PiLU)**，为每个维度单独学习分段线性函数；在 **CIFAR‑10/100** 上分别降低分类错误 **18.53% / 13.13%**。 | 与同等架构的 ReLU 对比，仅略增神经元数便获得大幅提升。 |
| **[27] Deep Stable neural networks: large‑width asymptotics and convergence rates** | 将 **Stable 分布** 取代 Gaussian 作为权重分布，证明 **joint‑growth** 与 **sequential‑growth** 两种宽度扩张下的 **收敛速率**，首次给出 **Stable 随机过程** 的极限理论。 | 理论分析；未提供特定数据集实验，但为宽网络的概率视角提供基石。 |
| **[22] Batch Normalization Preconditioning for Neural Network Training** | 用 **梯度预条件 (BNP)** 取代显式的 BN 层，直接在参数梯度上做归一化，克服了 **小批量 / 在线学习** 场景下 BN 的局限。 | 对 **卷积网络** 与 **全连接网络** 在多个基准上验证收敛加速，给出 **Hessian 条件数** 相关收敛理论。 |

> **共性**：四篇工作都围绕“**提升可解释性、降低对手工超参数依赖、加速收敛**”展开，分别从 **特征降维、可学习激活、概率极限、梯度预处理** 四个角度提供了解决方案。

### 2.3 元学习、少样本适应 & 迁移学习  
| 论文 | 场景 | 方法亮点 | 数据/实验 |
|------|------|----------|-----------|
| **[4] Few-shot calibration of low-cost air pollution (PM2.5) sensors using meta‑learning** | 低成本 PM2.5 传感器 **快速校准**，仅需极少的参考监测共部署数据。 | 采用 **Model‑Agnostic Meta‑Learning (MAML)** 进行 **跨传感器迁移**，在 5‑10% 的共部署数据下实现显著校准提升。 | 与传统基线、其他迁移学习方法对比，MAML 表现最佳。 |
| **[10] Bayesian Active Meta‑Learning for Few Pilot Demodulation and Equalization** | 通信系统 **少量导频**（pilots）下的 **调制解调** 与 **均衡**。 | 将 **贝叶斯 meta‑learning** 与 **主动学习** 结合，能够 **自适应选择最有信息的信道条件** 进行数据采集；使用 **ensemble** 提供可靠的软判决。 | 在仿真信道上，显著降低所需帧数（约 30%）即可实现高质量适应。 |
| **[12] Few‑Shot Domain Adaptation For End‑to‑End Communication** | 端到端通信系统的 **信道分布漂移**（如真实 mmWave FPGA 测试床）。 | **保持 encoder/decoder 固定**，仅对 **Gaussian Mixture MDN** 的参数做 **仿射变换** 进行少量标记样本的快速适配；提出 **正则化、参数高效** 的适配框架。 | 在多种合成漂移和真实 mmWave 场景下，仅少量目标样本即可恢复原始误码率。 |
| **[13] A Survey of Human‑in‑the‑loop for Machine Learning** | 系统性综述 **人机协同** 的三大范式（数据处理、交互式训练、独立系统）。 | 分类细致、列举 NLP、CV 等领域主流方案，指出 **数据标注成本、交互效率、系统可解释性** 为关键挑战。 | 为后续人机协同研究提供路线图。 |

> **共性**：均围绕 **“数据稀缺”** 场景，通过 **元学习**（MAML、贝叶斯 meta‑learning）或 **少量标记的域适配** 来 **快速迁移** 至新环境，展示了 **跨任务/跨域知识复用** 的潜力。

### 2.4 联邦学习安全、隐私 & 分布式训练  
| 论文 | 威胁/挑战 | 方法 | 数据/实验 |
|------|----------|------|----------|
| **[7] Information Stealing in Federated Learning Systems Based on Generative Adversarial Networks** | **GAN‑based 恶意客户端** 通过共享的局部模型参数重建原始私有数据。 | 攻击者训练 **GAN** 使生成样本的 **欧氏距离** 与真实数据最小化；针对 **CIFAR‑10、MNIST、Fashion‑MNIST** 三个数据集进行验证。 | 成功在全局模型参数的帮助下还原原始数据，证明 FL 的潜在泄露风险。 |
| **[16] Evaluating Federated Learning for Intrusion Detection in Internet of Things: Review and Challenges** | 将 **FL** 应用于 **IoT 入侵检测**，评估 **数据分布不均**（按 IP、攻击类型划分）对检测性能的影响。 | 使用 **IBMFL 框架**，比较 **FedAvg** 与 **FedProx** 等聚合函数在 **ToN_IoT** 数据集的三种划分上的效果。 | 发现数据分布不均会显著降低检测准确率，提出 **模型异构、通信效率** 等未来挑战。 |
| **[14] Rethinking gradient sparsification as total error minimization** | **梯度压缩**（Top‑k）虽在单次迭代上最优，但整体训练误差累计仍高。 | 提出 **hard‑threshold sparsifier**（基于固定阈值）并在 **误差累计（total error）** 下进行 **通信预算优化**，给出 **凸/非凸收敛分析**。 | 在多种 DNN 与逻辑回归任务上实验，显示硬阈值稀疏化在相同通信预算下比 Top‑k 更高效。 |

> **共性**：围绕 **联邦学习的安全与通信效率** 两大痛点展开，一篇展示攻击面（GAN 重建），另一篇提供 **系统评估** 与 **梯度压缩新视角**，共同推动 **更安全、更高效的分布式学习**。

### 2.5 图神经网络（GNN）与图学习  
| 论文 | 关注点 | 关键方法 | 实验 |
|------|--------|----------|------|
| **[15] Evaluating Deep Graph Neural Networks** | 系统评估 **深层 GNN** 的 **性能衰减根源**（过平滑、梯度消失等）。 | 提出 **DGMLP**（Deep Graph Multi‑Layer Perceptron），在 **传播深度** 与 **变换深度** 上可灵活配置。 | 在多个节点分类基准上取得 **SOTA**，展示 **高准确率、可伸缩性**。 |
| **[21] Shift‑Robust GNNs: Overcoming the Limitations of Localized Graph Training Data** | 训练标签偏置（非 IID）导致的 **分布偏移**。 | **SR‑GNN** 引入 **分布转移校正** 层，使模型对 **biased training nodes** 更鲁棒。 | 在 **ogb‑arxiv**、其他 GNN 基准上提升 **2% 绝对**、削弱约 **40%** 的负面效应。 |
| **[20] Cold Start Similar Artists Ranking with Gravity‑Inspired Graph Autoencoders** | **冷启动** 场景下的 **相似艺术家推荐**（音乐流媒体）。 | 将 **有向属性图** 建模，使用 **Graph AutoEncoder** 学习嵌入并采用 **gravity‑inspired** 排序机制。 | 在真实全球流媒体平台数据上显著提升冷启动艺术家的相似度排序。 |
| **[19] A Framework for Multi‑View Classification of Features** | **高维特征的维数灾难**，通过 **特征子集划分** 构建 **多视图**。 | 计算 **features collaboration criterion** → 构建 **协作图** → 用 **社区检测** 划分视图 → 基于 **AdaBoost** 融合 **基分类器**。 | 在真实与合成数据集上提升分类精度，验证了多视图集成的有效性。 |

> **共性**：这四篇均聚焦 **图结构信息的高效利用与鲁棒性**。从 **评估平台（DGMLP）**、**偏置标签修正（SR‑GNN）**、**业务场景应用（Cold Start Artists）** 到 **特征视图划分（Multi‑View）**，形成了 **从理论评估到实际部署** 的完整链条。

### 2.6 时间序列生成与 multi‑agent 模拟校准  
| 论文 | 场景 | 方法亮点 | 实验 |
|------|------|----------|------|
| **[17] PSA‑GAN: Progressive Self Attention GANs for Synthetic Time Series** | 生成 **长序列高质量时间序列**（用于预测）。 | 结合 **Progressive Growing** 与 **Self‑Attention**；提出 **Context‑FID** 评价指标。 | 在两个下游 **forecasting** 任务上，使用
