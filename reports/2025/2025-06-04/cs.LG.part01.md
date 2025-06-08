# 2025-06-04 · cs.LG · Part 1/1

> 论文数：100 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑04 cs.LG 每日研究动态报告  
（共 100 篇论文，全文基于摘要，未加入任何作者未提及的信息）

---

## 一、热点方向概览

| 方向 | 代表性工作（摘要关键词） | 主要创新点 | 关注的任务/应用 |
|------|--------------------------|------------|----------------|
| **1. 联邦学习、隐私与公平** | CORE [2]、GCFL [11]、FedFACT [19]、Optimal‑Transport 对齐 [48]、HtFLlib [40]、Adapt‑before‑CL [41] | 一步‑RL 采样、梯度校正、可控公平校准、OT 预处理、统一评测库、先适配再持续学习 | 硬件加速器设计、跨机构模型协同、金融/医疗公平、数据不平衡 |
| **2. 优化器与预调** | Shampoo 剖析 [9]、参数‑自由 Sign‑SGD [16]、KOALA++ [85]、OrthoGrad [93]、JAGUAR Sign‑SGD/ Muon [84]、Purifying Shampoo [9]、Parameter‑Free Sign‑SGD [16] | 去除启发式、无步长调参、显式协方差、梯度正交化、零阶动量、显式 Hessian 近似 | 大模型预训练、神经网络收敛速度、内存/算力受限的边缘训练 |
| **3. 生成模型与流匹配** | Flow‑Matching 解析 [15]、Physics‑Constrained Flow Matching [56]、RETRO SYNFLOW [87]、PCFM [56]、CrossQ [18]、Scaling CrossQ [18] | 证明噪声与泛化无关、硬约束采样、离散流桥、权重归一化、UTD‑ratio 扩展 | 高质量图像/分子生成、逆问题求解、强化学习样本效率 |
| **4. 图神经网络、跨域 & OOD** | Out‑of‑Distribution Graph Merging [12]、Graph Resource Allocation [23]、Wild‑GAD（外部图数据） [59]、Graphon 学习 [62]、GNN‑Lottery Ticket [35] | Mixture‑domain 生成、联合功率‑功率分配、外部图数据挑选、基于矩估计的图on、可解释稀疏子网 | 通信网络优化、跨域知识迁移、图异常检测、稠密图估计 |
| **5. 大模型在科学、推理与极少数据** | LaC （Criticality） [14]、Learning‑at‑Criticality [14]、Learning‑Monotonic Probabilities [5]、DrSR [65]、OpenThoughts 数据生成 [58]、Chemistry Reasoning [100]、Training‑free PANN [66] | 在信息稀缺下利用相变临界、生成式约束、双向推理、符号回归、公开推理数据、Mol‑LLM、无训练 Neuromorphic | 量子场论、符号回归、化学合成、地球观测、物理约束推理 |
| **6. 强化学习可扩展性** | Horizon‑Reduction [55]、SHARSA [55]、PPO‑Fisher‑Rao [17]、FR‑PPO [17]、CrossQ‑Weight‑Norm [18]、Scaling‑CrossQ [18]、Horizon‑Reduction [55]、Lyapunov‑DRL [69]、iS‑QL [81] | 通过缩短有效时间窗、几何约束、权重归一化、Lyapunov‑+‑RL 复合、共享目标网络 | 机器人控制、离线RL 大数据集、策略收敛理论 |
| **7. 约束学习与可行性保证** | C‑MICL [4]、Conformal Mixed‑Integer [4]、CARL [45]、CAROTS [42]、Constraint‑aware RL [2]、Physics‑Constrained Flow Matching [56] | 采用 Conformal 预测、混合整数、因果结构学习、约束‑感知 RL | 生产调度、时序异常检测、NAS 预测、时序异常检测 |
| **8. 结构化/非深度学习方法的复兴** | 非参数路径生成 [3]、短距离消除 [6]、非参数三样本检验 [3]、非参数模型‑Copula [3]、非参数统计路径评估 [3]、半参数混合整数约束 [4]、三阶段 Top‑K [53]、非参数模型‑Copula [3] | 通过非参数变换、空间抽样、短距离剔除、显式统计检验实现可解释、可控 | 视频游戏路径生成、半导体测试抽样、Top‑K 加速 |
| **9. 活动学习、超参数与数据价值** | Active‑Learning 超参数大规模实验 [24]、Gaussian‑Process 数据价值 [46]、Sliced Mutual Information 剖析 [47]、Conditional Kernel 测试 [31]、Canonical  Data Valuation [46] | 4.6 M 超参数组合、GP 估计价值函数、SMI 局限、核条件检验、分解数据价值 | 边缘标注成本、主动学习可信度、数据重要性度量 |
| **10. 多模态/表格推理** | Turbo (表格+结构) [49]、Multimodal Tabular Reasoning [49]、OpenThoughts [58]、ReVisual‑R1 [63]、Guided Speculative Inference [51] | 跨模态桥接、结构化信息作为 privileged、分层提示、奖励‑驱动推理 | 表格问答、数学/代码推理、视觉‑语言联合推理 |
| **11. 持续学习、结构与记忆** | Dual‑Arch [39]、Replay 可能导致遗忘 [80]、Rethink 稳定‑可塑性 [39]、Replay‑Increasing‑Forgetting [80]、Self‑Composing Policies [97]、Continual‑RL 线性模型析 [80] | 双网络结构、记忆‑冲突分析、可解释恢复、模块化增容 | 多任务学习、机器人长期适应、知识保留 |
| **12. 业务/工业应用** | FPGA 与 Wafer 测试采样 [6]、点数奖励公平设计 [33]、能源需求预测 [71]、矿山车队容量预测 [72]、材料设计对比 Taguchi‑ML [32]、电路错误波形分类 [8]、CAD·VCDiag [8]、航天遥感 FPGA‑ML [37]、混合‑LLM 框架 AUTOCT [70] | 采样‑空间均匀化、短距离消除、短时序预测、机器学习‑物理耦合、自动特征生成 | 半导体制造、能源系统、遥感、临床试验预测、金融交易奖励 |

---

## 二、代表性工作深度解读（按方向展开）

### 1. 联邦学习、约束与公平

| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **CORE** (2) | 提出 **Constraint‑Aware One‑Step RL**（CORE），在设计空间探索（DSE）中一次性采样并直接优化约束满意度，无需价值函数。 | 使用 **scaling‑graph‑based decoder** 生成结构化分布；**奖励形塑** 对无效设计进行惩罚；**批内比较的 surrogate 目标** 替代 critic。 | 在神经网络加速器硬件‑映射协同设计上显著提升样本效率，优于已有多步 RL 与启发式方法。 |
| **GCFL** (11) | 将 **梯度校正** 引入差分隐私联邦学习：在服务器端投影噪声梯度，使其更接近原始梯度方向。 | **投影机制** 自动抵消 DP 噪声；同事 **梯度对齐** 促进跨客户端收敛。 | 在多个公开基准上在相同隐私预算下实现 SOTA 准确率。 |
| **FedFACT** (19) | **Provable** 的 **Group‑Fairness 校准框架**，兼顾 **Global** 与 **Local** 公平，给出 **Bayes‑optimal** 分类器的闭式解。 | 将公平约束转化为 **成本敏感学习**（in‑processing）和 **双层优化**（post‑processing）问题；提供 **收敛 & 泛化** 理论。 | 在多数据异构场景下实现更优的 **Accuracy‑Fairness** 权衡，优于现有 FL 公平基线。 |
| **Optimal‑Transport 对齐** (48) | 在 FL 前端使用 **Wasserstein barycenter** 对每个客户端的特征通道进行对齐，显著降低数据分布差异。 | 只需 **一次预处理**，不影响后续训练；在 **CIFAR‑10** 上几轮通信即可提升泛化。 |
| **HtFLlib** (40) | 首个 **异构联邦学习库 & Benchmark**，整合 12 类数据集、40 种模型、10 种方法，提供统一评测指标。 | 代码化 **模型/数据异构** 场景，支撑医疗、传感器等真实行业。 | 为后续 HtFL 方法的快速对比提供标准平台。 |
| **Adapt‑before‑CL (ACL)** (41) | 在每一次 CL 任务前 **适配 PTM**：保持类原型距离、拉开与无关类距离，兼顾 **稳定性** 与 **可塑性**。 | 插件式 **适配阶段**，理论证明对抗 **灾难性遗忘**。 | 在多任务 CL 基准上显著提升准确率，兼容多数 CL 方法。 |

> **趋势**：从“只在训练阶段考虑约束/公平”向 **前置约束/公平校准** （如 CORE、ACL）以及 **全流程可验证**（C‑MICL、HTFLlib）迁移，逐步在实际工业/金融场景落地。

---

### 2. 新型优化器与训练技巧

| 论文 | 关键创新 | 为什么重要 |
|------|----------|-------------|
| **Shampoo 剖析** (9) | 将 **学习率 grafting** 与 **特征值更新** 分离，提出 **自适应特征值校正** 与 **QR‑终止准则**，可去除 grafting。 | 减少超参数调节，理论上解释 Shampoo 的 **矩阵近似误差** 与收敛。 |
| **Parameter‑Free Sign‑SGD** (16) | 消除手动步长，使用 **自适应步幅估计**；加入 **动量** 与 **仅存符号** 的内存优化。 | 在 LLaMA、Swin fine‑tuning中匹配 AdamW，提升 **1.5×** 训练速度。 |
| **KOALA++** (85) | 递归更新 **梯度协方差乘积**，捕获 **结构化不确定性**，保留 **一阶** 计算成本。 | 在图像、语言任务上达到或超越 **二阶** 方法的性能。 |
| **OrthoGrad** (93) | 在更新时 **正交化** 梯度与权重向量，抑制 **过度自信**（confidence inflation）。 | 在少标签 CIFAR‑10 上提升 **预测熵、校准质量**，且对现有优化器兼容。 |
| **JAGUAR SignSGD / Muon** (84) | **零阶（ZO）** 动量 SignSGD 与 **矩阵结构** 的 Muon 版本，提供 **理论收敛保证** 与 **O(1) 评估**。 | 在 LLM LoRA 微调中显著降低显存，保持收敛速度。 |
| **Purifying Shampoo** (9) | 通过 **特征值直接校正** 替代 grafting；提出 **自适应 QR‑终止** 判断特征基更新频率。 | 让 Shampoo 失去繁杂启发式，成为更**可解释**的 Kronecker‑factor 优化器。 |

> **趋势**：**去除经验启发式**（如学习率 grafting、手动步长），转向 **自适应、无超参数** 的算法；同时 **显存/算力友好**（Zero‑order、梯度正交化）正在成为大模型微调的主流技术。

---

### 3. 生成模型、流匹配与约束采样

| 论文 | 贡献要点 | 结果亮点 |
|------|----------|----------|
| **On the Closed‑Form of Flow Matching** (15) | 对比 **随机 vs. 闭式** 流匹配损失，实证两者在高维上几乎等价；闭式形式甚至略有提升。 | 在标准图像数据集上验证，说明 **噪声** 并非流匹配泛化的关键因素。 |
| **Physics‑Constrained Flow Matching (PCFM)** (56) | 在 **预训练流模型** 采样过程中加入 **硬约束**（如守恒律），通过 **物理纠正** 保持生成的状态满足约束。 | 在冲击波 PDE、非线性方程等任务上，满足约束的同时取得 **更高的样本质量**。 |
| **RETRO SYNFLOW** (87) | 将 **离散流匹配** 用于 **单步逆合成**，并加入 **合成中心识别** 与 **Feynman‑Kac 引导** 以提升多样性。 | **Top‑1 60%**（SOTA 提升 20%），**Top‑5 round‑trip** 提升
