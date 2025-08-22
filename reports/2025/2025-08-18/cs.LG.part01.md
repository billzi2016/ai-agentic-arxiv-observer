# 2025-08-18 · cs.LG · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑08‑18 cs.LG（机器学习）每日研究动态报告**  

---  

## 一、当日热点研究方向概览  

| 序号 | 热点方向 | 关键关键词（保持英文原词） |
|------|----------|------------------------------|
| 1 | **LLM‑驱动的自适应系统 & Agentic AI** | OS‑R1、rule‑based Reinforcement Learning、visual analytics for coding agents、SSPO、Bridge、Agentic Science、Learning‑to‑Steer、MDPO |
| 2 | **联邦学习的可扩展性、鲁棒性与资源约束** | FedAvg 宽度效应、Robust FL (Loss‑Based Client Clustering、Byzantine), FedSODA、Fed‑DPRoC、SL‑ACC、FedUNet、HyperFedZero、Argos、FedSODA、Fed‑DPRoC |
| 3 | **物理信息‑神经算子 / 物理约束生成模型** | PI‑DeepONet、Spectral Parameter Operator、Metriplectic coarse‑graining、FlowMol3、Constraint‑Aware Flow Matching、Physics‑Informed Neural Operators、Hybrid surrogate for EVs |
| 4 | **高效注意力与稀疏激活** | FLARE、Maximum Score Routing、Wavy Transformer、SparseMap、X‑MoE、Low‑rank attention routings、Fast Low‑rank Attention Routing Engine |
| 5 | **不确定性估计、能耗与 TinyML** | Energy‑Efficient Wireless LLM Inference、TCUQ、SNAP‑UQ、Adaptive Conformal Prediction for Trajectory Ensembles、TCUQ、TCUQ、TCUQ、TCUQ（同一项）、TCUQ、TCUQ（重复）|
| 6 | **时序预测与多模态大模型** | Sliding Window + VMD + LSTM (金融)、ELM + MIMO（能源）、E3Former（云工作负载）、HRS（混合时序表示）、Time‑Series Foundation Model Ensembles、Hybrid Representation for Time‑Series Forecasting |
| 7 | **因果发现、结构学习与解释性** | Score‑informed Neural Operator (SciNO)、Causal‑Guided Pairwise Transformer、Causality in Domain Generalization、Contrastive Representations for Temporal Reasoning、X‑MoE (MoE routing) |
| 8 | **生成模型与分子/材料设计** | FlowMol3、Contraint‑aware Flow Matching、Counterfactual Probabilistic Diffusion (ODE‑Diff) |
| 9 | **公平性、可解释性、校准** | XAI robustness criteria、Fairness‑Aware Multi‑view Evidential Learning、Perfectly Truthful Calibration Measure、Hierarchical Conformal Classification |
| 10| **异常检测、离群点与安全** | Randomized PCA Forest、One‑Class Intrusion Detection (TGN‑SVDD)、Outlier Detection of Poisson‑Distributed Targets、Semi‑Supervised Anomaly Detection for SOZ Localization |
| 11| **网络/系统层面的新框架与工具** | BUILDA（建筑热仿真数据生成）、Argos（CAV Traffic Sign FL）、J3O（Joint Onloading‑Offloading）、SL‑ACC、Z‑Pruner、Dimension Lower Bounds、Monte‑Carlo Functional Regularisation、Data‑driven Feedback Linearization、Storage‑aware Learning (JPEG) |

> **总体趋势**：  
> 1. **LLM‐agent化** 越来越多地与 **规则化/强化学习** 结合，用于系统调参、代码生成审计、推理压缩等；  
> 2. **联邦学习** 从安全/鲁棒性向 **宽度/异构模型、低通信、边缘部署** 迁移；  
> 3. **物理信息神经算子** 从**交通/能源**延伸到**粒子动力学、化学生成、EV 参数估计**，实现**可解释、守恒**的跨尺度建模；  
> 4. **稀疏/低秩注意力** 与 **混合专家（MoE）路由** 继续突破算子复杂度瓶颈；  
> 5. **TinyML 不确定性** 与 **能耗感知推理** 成为边缘AI的首要需求；  
> 6. **因果结构与解释性** 正在被系统化为 **评估标准、约束生成、评估框架**；  
> 7. **生成模型的约束、稳健性** 与 **从专业专家模型提取先验** 成为新热点。

---  

## 二、代表性工作与核心贡献（按方向细分）

### 1. LLM‑驱动的自适应系统 & Agentic AI  

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **OS‑R1** (Lin et al.) | 首个把 Linux kernel 配置空间抽象为 RL 环境的 **agentic 操作系统内核调优框架**，通过 **rule‑based RL** 与两阶段训练实现 5.6% 性能提升。 | 自定义奖励函数提升 **配置修改准确性** 与 **系统性能感知**；大模型（LLM）在环境中高效探索。 | 在多种真实应用上对比启发式调参基线，展示显著提升。 |
| **Illuminating LLM Coding Agents** (Zhang et al.) | 开发 **可视化分析系统**，帮助机器学习科研者在 **AIDE 框架** 中多层次审视 LLM 编码代理的迭代过程（代码层、过程层、LLM层）。 | 支持 **代码调试/迭代对比**、跨 LLM 行为差异呈现，提升调参与 **prompt engineering** 效率。 | 通过 Kaggle 竞赛案例展示系统对代码迭代的洞察。 |
| **SSPO** (Liu et al.) | 提出 **Self‑traced Step‑wise Preference Optimization**，在推理阶段压缩 LLM 的 chain‑of‑thought 推理，**无需额外模型或手工标注**。 | 通过模型自生成的 **step‑wise 偏好信号** 进行细粒度优化，抑制 **over‑thinking**。 | 在多语言、多任务基准上保持性能的同时显著缩短推理链。 |
| **Bridge** (Wang et al.) | 给出 **统计框架 Bridge**，统一 **人类评分** 与 **LLM 评分**，通过线性变换建模 LLM 偏差并进行校正。 | 提供 **高效拟合算法**，在 BigGen Bench 与 Chatbot Arena 上提升 LLM 与人类评分的一致性。 | 实验展示在准确率、校准度、KL 散度等指标上优于原始 LLM 评分。 |
| **Learning‑to‑Steer (L2S)** (Parekh et al.) | 在 **多模态 LLM** 中实现 **输入依赖的细粒度 steering**，通过对比学习生成 **输入‑特定 steering 向量**。 | 训练一个 **小型 auxiliary module** 预测 steering 向量，显著降低幻觉并提升安全性。 | 在医学、非法行为等安全敏感任务上优于静态 steering 基线。 |
| **MDPO** (Zhou et al.) | 为 **Masked Diffusion Language Models** 设计 **Masked Diffusion Policy Optimization**，用 RL 直接学习 **与推理相同的去噪轨迹**。 | 只需 1/60 的梯度更新即可匹配 SOTA，另推出 **Running Confidence Remasking** 作为推理插件。 | 在 MATH500 与 Countdown 基准上分别提升 9.6% 与 54.2%。 |
| **Agentic Science Survey** (Lee et al.) | 系统性综述 **Agentic Science**——LLM 与多模态系统在 **假设生成、实验设计、分析、迭代** 上的全自动化能力。 | 将 **过程‑自治‑机制** 三大视角统一，提出 **四阶段工作流**。 | 为后续 LLM‑agent 研究提供路线图，指出 **安全、可解释、资源** 等关键挑战。 |

> **解读**：这一方向显示出 LLM 已不再是单纯的文本生成器，而是 **可嵌入强化学习回路、可视化审计、可自我优化** 的“智能体”。尤其是 **二阶段训练、规则化奖励、推理压缩** 等技巧，使得 LLM 能在系统调参、代码审计等高价值场景中实现 **可解释、高效** 的闭环。

---

### 2. 联邦学习：宽度效应、鲁棒性、资源约束  

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **Widening the Network Mitigates the Impact of Data Heterogeneity on FedAvg** (Li et al.) | 证明 **网络宽度→∞** 时，FedAvg 对数据异构性的负面影响消失，局部与全局模型均退化为 **线性模型**。 | 两阶段 GD 分析、无限宽度极限理论证明；对比不同网络深度/宽度、损失函数。 | 实验覆盖多种网络结构、优化器，验证理论。 |
| **Robust Federated Learning under Adversarial Attacks via Loss‑Based Client Clustering** (Zhang et al.) | 只需 **服务器 + 一个 honest 客户端**，通过 **基于损失的聚类** 自动识别并抑制 Byzantine 客户端。 | 兼容 **Flower** 框架；理论给出 **有界最优差距**。 | 在 MNIST/FMNIST/CIFAR‑10 上对比 Mean、Trimmed Mean、Median、Krum 等鲁棒聚合器。 |
| **FedSODA** (Sun et al.) | 为 LLM 引入 **Similarity Group Pruning + Orchestrated Distillation Alignment**，实现 **资源‑高效的联邦微调**（无需全模型存储/传输）。 | 结合 **QLoRA** 与 **轻量 adapter**；通信压缩 70.6%，存储降低 75.6%，任务准确率提升 3.1%。 | 在三个开源 LLM 上的下游任务实验。 |
| **Fed‑DPRoC** (Wang et al.) | 首次在同一框架实现 **差分隐私 + Byzantine 鲁棒性 + 通讯压缩**，核心为 **Robust‑Compatible Compression**（JL 变换与 robust averaging）。 | 理论证明 JL 变换不破坏鲁棒性；实现 **RobAJoL**。 | 在 CIFAR‑10、Fashion‑MNIST、FEMNIST 上对抗攻击、DP 兼容性实验。 |
| **SL‑ACC** (Zhou et al.) | 在 **Split Learning** 中加入 **自适应通道重要性识别 + 分组压缩**，显著降低 smashed 数据传输量。 | 使用 **Shannon entropy** 评估通道贡献；动态分组压缩。 | 多数据集实验表明训练时间显著下降，准确率保持。 |
| **HyperFedZero** (Liu et al.) | 采用 **超网络** 为 **非参与客户端** 动态生成专属模型，使用 **NoisyEmbed** 与 **Balancing Penalty** 防止特征崩塌。 | 只需 **分布感知嵌入**，在 **资源受限** 环境中也能快速适配。 | 在多数据集、多模型上相比基线提升显著，通信/存储开销低。 |
| **FedUNet** (Gao et al.) | 为 **模型异构** 的 FL 场景设计 **轻量 U‑Net 加法模块**，只共享 bottleneck 参数。 | Encoder‑decoder + skip‑connection 捕获低/高层特征，通信仅 0.89 MB。 | VGG 变体实验中取得 93.11%（完整）/92.68%（压缩）准确率。 |
| **Argos** (He et al.) | 在 **CAV** 场景构建 **去中心化 FL** 框架，实现 **交通标志检测**，实验评估 FedProx、FedAdam、FedAvg 等聚合器。 | 通过 **类分割** 与 **轻量检测器** 进行专属本地训练；仿真平台基于 Flower。 | 服务器轮数、局部 epoch、参与度等超参数对准确率、时延的系统性分析。 |

> **解读**：在联邦学习的 **可扩展性** 与 **安全性** 之间，研究者分别从 **网络结构（宽度）**、**聚类鲁棒性**、**模型压缩**、**差分隐私** 三个维度提供了解决思路。尤其是 **HyperFedZero** 与 **FedUNet** 对 **模型异构** 的突破，使联邦学习的适用场景进一步拓宽至 **资源受限终端** 与 **非参与设备**。

---

### 3. 物理信息神经算子（Physics‑informed Neural Operators）  

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **Physics‑in
