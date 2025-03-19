# 2025-03-14 · cs.LG · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑03‑14 cs.LG 每日研究动态报告**  
（共 73 篇论文，全部基于标题与摘要的内容撰写；所有专有名词、模型、数据集均保留原英文）

---

## 一、总体概览

本日的 cs.LG 论文呈现出 **五大热点**：

| 热点方向 | 代表性主题 | 主要技术趋势 |
|----------|------------|---------------|
| **联邦学习 (FL) 与分布式优化** | 加速收敛、通信压缩、异构客户端、知识蒸馏 | Anderson 加速、层级更新回收、On‑device KD、Koopman‑Reservoir、LoRA‑FedAvg 替代 |
| **元学习 / 几何优化** | Riemannian 流形、Stiefel 约束、二阶加速 | Stiefel‑MAML、FedOSAA（类二阶收敛的 AA 步）、Riemannian NTK、Diff‑L2O |
| **生成模型、逆问题与最优传输** | Diffusion‑P&P、树切片 Wasserstein、物理‑感知 NTK | InverseBench、Db‑TSW、Spherical‑Tree‑Sliced Wasserstein、FlowKac（Fokker‑Planck） |
| **大模型安全、隐私、可解释性** | 稀疏自编码器、概念消除、特征层级解释、因果图相似度 | PrivacyScalpel、Don't Forget It!、Unifying Perplexing BP Attributions、Measuring Similarity in Causal Graphs |
| **时序/多模态学习与跨域图学习** | 多模态缺失、合成数据、跨域图、时间序列自监督 | OPTIMUS、Dual‑Domain Fusion、Cross‑domain Graph Learning Survey、Tensor Convolutional Network、Temporal Fourier Transformer、SOTA GNN 组合等 |

下面按照 **热点方向** 深入展开，先给出共性概括，再逐篇列出核心贡献、方法特点、实验场景和亮点。

---

## 二、热点方向详述

### 1️⃣ 联邦学习（Federated Learning）与分布式优化

| 编号 | 论文标题 | 关键贡献 / 方法 | 任务与数据 | 亮点与实验结果 |
|------|----------|----------------|-----------|----------------|
| **[1] FedOSAA** | **FedOSAA: Improving Federated Learning with One‑Step Anderson Acceleration** | 在本地 SGD（FedSVRG / SCAFFOLD）后加入 **一次 Anderson 加速 (AA)** 步，利用历史点的曲率信息逼近 Newton‑GMRES 方向，实现 **一阶方法的二阶收敛速度**。 | 平滑、强凸损失函数；对标 GIANT（二阶）以及原始 FedSVRG / SCAFFOLD。 | 证明局部线性收敛；实验显示通信轮数大幅下降，计算/通信效率接近二阶方法。 |
| **[18] FedLUAR** | **Layer‑wise Update Aggregation with Recycling for Communication‑Efficient Federated Learning** | 提出 **层级更新回收**：基于梯度影响度量挑选少数层的更新在服务器端 **复用** 而非丢弃；使用 **Layer‑wise Update Aggregation** 进行聚合。 | 多语言文本分类 (AG News) 等标准 FL 任务。 | 与 FedAvg 同等精度下，通信量降至 **17%**；保持几乎相同的测试准确率。 |
| **[20] On‑device KD for Heterogeneous FL** | **Enabling Weak Client Participation via On‑device Knowledge Distillation in Heterogeneous Federated Learning** | 采用 **小型辅助模型** 在本地完成有标签学习；**强资源客户端** 使用 **未标记本地数据** 对 **大模型** 进行 *on‑device* 知识蒸馏；避免中心化未标记数据。 | 多客户端异构算力、非 IID 数据；对比 SOTA KD‑FL（logit‑ensemble） | 在所有实验中显著提升全局精度，充分利用弱客户端闲置算力。 |
| **[28] FedKO** | **Federated Koopman‑Reservoir Learning for Large‑Scale Multivariate Time‑Series Anomaly Detection** | 将 **Koopman 线性算子** 与 **Reservoir Computing** 融合，形成 **全局共享的 Reservoir‑Koopman 模型**；采用 **双层优化**（客户端本地 Reservoir‑Koopman 参数 + 服务器全局聚合）。 | 多源 MVTS 异构数据集（健康监测、智能城市等）。 | 对比 SOTA 检测器，提升检测率；通信量最多 **8×** 下降，内存使用 **2×** 降低。 |
| **[68] FedALT** | **Federated Fine‑Tuning through Adaptive Local Training with Rest‑of‑World LoRA** | 采用 **LoRA** 参数化的 **Rest‑of‑World (RoW) LoRA** 与 **本地 LoRA** 双分支；**自适应 Mixer**（MoE 思路）在每轮训练中动态加权输入‑特定权重。 | 大语言模型（LLM）微调任务，跨客户端文本数据。 | 在 NLP 基准上显著优于现有个性化 FL‑LoRA 方法，且保持相同计算开销。 |
| **[63] Decentralized FL (DFL) 性能分析** | **Performance Analysis of Decentralized Federated Learning Deployments** | 给出 **不同拓扑结构**（线性、环、星、网格）下的 **收敛率** 推导；分析 **非 IID** 程度对收敛速度的影响；覆盖 **经典模型、深度网络、LLM**。 | 大规模移动/可穿戴设备模拟实验。 | 验证 **IID** 时全局最优；**非 IID** 程度越高收敛越慢；为 DFL 部署提供实践指南。 |
| **[70] StFT (Long‑term Dynamics)** | **Spatio‑temporal Fourier Transformer**（虽非 FL，但涉及 **分层时间尺度** 与 **自回归**，在大规模模拟中也需要 **分布式训练**） | 将 **频域块** 与 **时空块** 双路径结合，每层捕获不同尺度；**生成式残差校正** 提供不确定性估计。 | 流体、等离子体、气象 PDE 采样。 | 在长时预测上超越 SOTA，展示高效的 **分层并行** 计算模式，暗示未来可向 FL 场景迁移。 |

**共性趋势**  
- **收敛加速**：从 **Anderson 加速**（[1]）到 **层级回收**（[18]），再到 **二层 LoRA**（[68]），均把 **二阶信息** 或 **历史更新** 融入一阶框架，以压缩通信轮数。  
- **异构资源利用**：[20]、[28]、[68] 明确区分 **强、弱客户端**，通过 **知识蒸馏**、**Koopman‑Reservoir**、**RoW LoRA** 把不同算力转化为全局效益。  
- **去中心化与拓扑感知**：[63] 对 **Top‑ology** 进行理论解析，为后续 **P2P‑FL** 、 **区块链 FL** 提供基准。  

---

### 2️⃣ 元学习、几何优化与优化加速技术

| 编号 | 论文标题 | 关键贡献 / 方法 | 实验任务与数据 | 亮点 |
|------|----------|----------------|----------------|------|
| **[3] Stiefel‑MAML** | **Riemannian Geometric‑based Meta Learning** | 将 **MAML** 参数空间升至 **Stiefel 流形**（正交约束），采用 **Riemannian 梯度 + Retraction**；创新 **Stiefel‑kernel loss**。 | Omniglot、Mini‑ImageNet、FC‑100、CUB（few‑shot 分类）。 | 在所有基准上 **稳健提升**（5% 左右），证明 **正交约束** 能提升元学习的表达能力。 |
| **[6] NTK with Differential‑Operator Loss** | **Neural Tangent Kernel of Neural Networks with Loss Informed by Differential Operators** | 对 **物理感知损失**（含微分算子）推导 **NTK** 理论，分析 **谱偏差** 与 **特征衰减**；证明微分算子 **并不加速** 特征衰减。 | 合成 PDE 数据；少量实验验证。 | 为 **Physics‑Informed NN** 提供 **NTK** 视角，提醒在设计物理约束时需关注 **谱结构**。 |
| **[19] Asynchronous SAM** | **Asynchronous Sharpness‑Aware Minimization For Fast and Accurate Deep Learning** | 将 **SAM** 的 **模型扰动** 与 **梯度更新** 异步化；通过 **系统感知 batch 大小** 隐藏扰动时间。 | Vision Transformer 微调 (CIFAR‑100) 等。 | 计算开销几乎等同 **SGD**，但保留 SAM 的 **泛化提升**；适用于 **异构 CPU/GPU** 资源。 |
| **[22] Residual Policy Gradient (RPG)** | **Residual Policy Gradient: A Reward View of KL‑regularized Objective** | 将 **Residual Q‑Learning** 的残差思想迁移到 **Policy Gradient**；重新解释 **KL‑正则化** 为 **奖励层面的平衡**。 | MuJoCo 连续控制基准。 | 证明 KL‑正则化等价于 **最大熵** 策略；实验显示 **Soft PG + RPG** 超越传统 RL 方案。 |
| **[46] Diff‑L2O** | **Make Optimization Once and for All with Fine‑grained Guidance** | **Learning‑to‑Optimize** 框架，不再仅在 **局部梯度** 上学习，而是 **采样全局解空间**；提出 **泛化上界** 与 **样本多样性** 关联。 | 只需 **分钟级训练** 即可匹配 **小时级** 手工 L2O 方法。 | 表明 **多样本引导** 能显著提升 L2O 的通用性，提供理论保证。 |
| **[69] Diagonal Linear Networks + Stochastic SAM** | **Training Diagonal Linear Networks with Stochastic Sharpness‑Aware Minimization** | 在 **对角线网络** 中引入 **小幅高斯噪声** （等价于随机 SAM），分析 **梯度期望** 与 **Hessian 迹** 的关系。 | 线性回归 (synthetic) | 揭示噪声驱动的 **Sharpness 最小化** 实际等价于 **权重平衡 + 阈值收缩**，提供对 **SAM** 的新解释。 |
| **[13] KV‑Cache Compression Trade‑off** | **Time and Memory Trade‑off of KV‑Cache Compression in Tensor Transformer Decoding** | 通过 **通信复杂度下界** 推导 **tensor attention** 的 KV‑cache 空间下限；提出 **两类 tensor‑attention cache** 及其 **时‑空权衡**。 | Transformer 解码阶段 (理论分析)。 | 为 **长文本解码** 提供 **硬件感知** 设计指引。 |

**共同趋势**  
- **几何结构**（Stiefel、Riemannian）正在被引入 **元学习** 与 **FL**，帮助模型在 **参数空间** 中保持有益的约束（正交、流形）。  
- **Sharpness‑Aware** 方法继续向 **异步、噪声、分布式** 方向演进，降低额外计算成本的同时保持 **泛化**。  
- **理论驱动**（NTK、通信复杂度、收敛上界）与 **实证验证** 严格对应，为新算法提供可解释的性能保证。  

---

### 3️⃣ 生成模型、逆问题与最优传输（OT）

| 编号 | 论文标题 | 方法核心 | 评估任务/数据 | 主要发现 |
|------|----------|---------|--------------|----------|
| **[7] InverseBench** | **Benchmarking Plug‑and‑Play Diffusion Priors for Inverse Problems in Physical Sciences** | 构建 **5 大科学逆问题**（光学层析、医学成像、黑洞成像、地震、流体动力学），统一评测 **14 种 PnP‑Diffusion** 算法。 | 提供公开代码/预训练模型。 | 表明多数 PnP‑Diffusion 在 **自然图** 上表现优秀，但在 **科学逆问题** 上仍有显著差距，激励专用物理感知模型的研发。 |
| **[9] Db‑TSW** | **Distance‑Based Tree‑Sliced Wasserstein Distance** | 将 **Splitting map** 从仅位置信息拓展至 **完整距离信息**，实现 **欧氏不变** 的 **Tree‑Sliced Wasserstein**；配合 **GPU‑friendly 树采样**。 | 多类图像、点云、时间序列等实验。 | 在准确率上显著超越 **Sliced Wasserstein** 与 **TSW‑SL**，且保持 **O(N log N)** 计算复杂度。 |
| **[27] STSW** | **Spherical Tree‑Sliced Wasserstein Distance** | 为 **球面测度** 设计 **球形树** 与 **球面 Radon 变换**；保持 **正交不变**，提供闭式 OT 解。 | 球面上分布的点云、光照分布等。 | 通过 **自洽的理论分析** 与 **多任务实验**（自监督、梯度流）展示在球面数据上的优势。 |
| **[42] FlowKac** | **Efficient Neural Fokker‑Planck Solver via Temporal Normalizing Flows & Feynman‑Kac** | 将 **Fokker‑Planck** 转化为 **Feynman‑Kac** 期望；采用 **自适应随机采样** + **时序 Normalizing Flow** 捕捉高维概率密度。 | 多种高维 SDE（金融、物理）基准。 | 与传统网格/Monte‑Carlo 方法相比，**计算复杂度显著降低**，且误差随维度增长缓慢。 |
| **[51] Fine‑Grained Error Analysis of Diffusion** | **From Score Matching to Diffusion: A Fine‑Grained Error Analysis in the Gaussian Setting** | 将 **Wasserstein 采样误差** 分解为 **Score Matching**、**离散化**、**噪声幅度** 四大因素；给出 **核型范数** 表达式。 | 高斯分布实验。 | 为 **Diffusion** 与 **Score‑Based** 生成提供 **误差上界**，指导参数 (步长、噪声) 选取。 |
| **[10] Funsearch (LLM‑driven GA)** | **Generative Modeling for Mathematical Discovery** | 将 **LLM + 遗传算法** 组合生成组合数学 / 数论实例；实现 **零硬件/低门槛** 的科研工具。 | 极限组合问题、数论实例（3 个基准） | 在 3 项任务上均显示 **可学习通用原理**，为 **AI 辅助数学** 提供可复制的工作流。 |
| **[30] Permutation Equivariant Nets for Symmetric Tensors** | **Permutation Equivariant Neural Networks for Symmetric Tensors** | 给出 **
