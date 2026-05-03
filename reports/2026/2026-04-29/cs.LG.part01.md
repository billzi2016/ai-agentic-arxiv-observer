# 2026-04-29 · cs.LG · Part 1/1

> 论文数：67 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑04‑29 cs.LG 研究动态报告  

**概览**  
本日共收录 67 篇 cs.LG （机器学习）分类的预印本，内容横跨公平性、可解释性、图结构学习、强化学习（RL）系统与安全、超大模型训练与推理、优化算法、参数高效微调、低比特量化、边缘‑云协同、联邦学习、以及若干行业应用（金融、能源、医疗、交通等）。在这些论文中，**以下几大热点方向最为显著**：

| 热点方向 | 代表性论文（标题） | 关键创新 |
|---|---|---|
| 公平性 & 可解释性 | 1 “Efficient and Interpretable Transformer for Counterfactual Fairness”、44 “Automatic Causal Fairness Analysis with LLM‑Generated Reporting” | 关注监管敏感场景，提出 **Counterfactual Attention Regularization (CAR)**、基于 **counterfactual fairness** 的解释模型；利用 **LLM** 自动生成因果公平性报告。 |
| 图神经网络 & 结构鲁棒表示 | 2 “Unsupervised Graph Modeling for Anomaly Detection…”、5 “Cheeger–Hodge Contrastive Learning…”、12 “STLGT: … Tail Latency Prediction”，60 “Context‑Aware Graph Attention for Unsupervised Telco Anomaly Detection” | 引入 **结构化注意力**、**Cheeger–Hodge 联合签名**、**线性图 Transformer** 等新型图对比学习或异常检测框架，以提升 **结构扰动下的鲁棒性**。 |
| 强化学习效率 & 安全/对齐 | 3 “DORA: A Scalable Asynchronous RL System…”、6 “Addressing Performance Saturation for LLM RL…”，9 “Uncertainty‑Aware Reward Discounting…”、19 “Lyapunov‑Guided Self‑Alignment…”、27 “Accelerating RL Post‑Training Rollouts via Speculative Decoding”、34 “Uncertainty‑Aware Predictive Safety Filters…”、46 “Dynamic Adversarial Fine‑Tuning Reorganizes Refusal Geometry” | 通过 **异步并行、策略版本多播、熵曲线控制、奖励不确定性建模、Lyapunov约束** 等方法显著提升 RL 训练吞吐并降低 **reward‑hacking** 与安全风险。 |
| 大模型训练系统 & 高效推理 | 3 DORA、35 “Unifying Sparse Attention with Hierarchical Memory…”，53 “AutoSP: Unlocking Long‑Context LLM Training…”，55 “Sigmoid Attention for single‑cell Foundation Models”、51 “Learning Rate Transfer in Normalized Transformers” | 设计 **多版本流式 rollout、层次化 KV 缓存、自动序列并行、Sigmoid Attention**，实现 **2–5×** 的加速或 **10%** 以上的训练速度提升。 |
| 生物启发的优化与可解释模型 | 4 “NeuroPlastic…”、42 “Hyper Input Convex Neural Networks…”、39 “Causal Learning with Neural Assemblies” | 将 **突触可塑性、输入凸网络、神经聚集体（Assemblies）** 引入梯度更新或因果学习，实现 **更高的收敛鲁棒性** 与 **可审计的因果推断**。 |
| 参数高效微调 & 混合专家（MoE） | 8 “Adaptive and Fine‑grained Module‑wise Expert Pruning…”、21 “Advancing multi‑site emission control… (CPMoE)”、24 “Who Trains Matters… (FedIPW)”、31 “Asynchronous Federated Unlearning… (AFU‑IC)”、47 “NORACL: Neurogenesis for Oracle‑free Resource‑Adaptive Continual Learning” | 通过 **模块感知剪枝、专家路由正则、转移学习 + MoE、逆概率加权聚合** 等手段，在保证精度的前提下降低参数、通信或算力开销。 |
| 低比特量化 & 量化感知 | 10 “CoQuant…”、55 “Sigmoid Attention… (兼容低比特)”、58 “Generalizing the Geometry of Model Merging…” | **联合权重‑激活子空间投影**（CoQuant）以及 **Fréchet 平均** 在 LoRA 等低秩适配器上的几何保持，为 **4‑bit/2‑bit LLM** 提供 **理论可解释的量化方案**。 |
| 边缘‑云协同 & 资源受限部署 | 15 “Hierarchical adaptive control…”、18 “Progressive Semantic Communication…”、37 “KAYRA: … (On‑Premise/Cloud)”、43 “When Continual Learning Moves to Memory…”、55 “Sigmoid Attention”（针对单细胞生物信息） | 通过 **层次式调度、渐进式语义压缩、容器化微服务** 等实现 **实时**、**低功耗** 的模型推理与交互。 |
| 行业专项应用（金融、能源、医疗、交通等） | 25 “Electricity price forecasting…”、26 “Probabilistic Transformer for Time Series…”、28/29 “Hankel/Toeplitz Rank‑1 Decomposition for DoA”、30 “MIL for 3D Neuroimage Classification”、45 “Fidelity, Diversity, and Privacy… (Clinical Data Aug)” 、54 “Anomaly Detection in Soil Heavy Metal…”、65 “Learning physically grounded traffic accident reconstruction…” | 多样化的 **任务‑驱动** 框架（时间序列、DoA、3D MRI、合成临床文本、重金属土壤风险）展现出 **可解释性、鲁棒性** 与 **跨领域迁移** 的最新进展。 |
| 基础理论突破 | 13 “Layer‑wise Lipschitz‑Product Control for Deep Kolmogorov–Arnold Networks”、14 “Near‑Optimal Cryptographic Hardness of Learning With Homogeneous Halfspaces…”、40 “On the Learning Curves of Revenue Maximization”、41 “A Note on How to Remove the ln ln T Term from the Squint Bound”、63 “Analytical Correction for Subsampling Bias in Drifting Models” | 为 **函数近似、加密学习难度、经济学习曲线、在线学习的无额外对数因子** 等提供新的 **上/下界** 与 **偏差校正** 理论。 |

---

## 1. 公平性与可解释性  

| 编号 | 关键贡献 | 方法亮点 | 实验/评估 |
|---|---|---|---|
| **[1]** | 提出 **Feature Correlation Transformer (FCorrTransformer)**：轻量化注意力结构，使注意力矩阵直接对应特征对之间的统计相关性，提升解释性；并设计 **Counterfactual Attention Regularization (CAR)** 在注意力层强制敏感特征的组不变表征，实现 **counterfactual fairness**。 | - **Attention‑light** 只保留对特征依赖的解释；<br>- 不依赖显式因果图，降低假设风险。 | 在多个 **不平衡分类/回归** 基准上，FCorrTransformer+CAR 在公平性指标（如 **CF‑DP**）上领先，同时保持与标准 Transformer 相近的预测性能，且模型参数仅为后者的约 **30%**。 |
| **[44]** | 开发 **FairMind**：一站式 **AutoML** 平台，自动在数据集层面完成因果公平性评估，并使用 **LLM** 零样本生成专业报告。 | - 基于 **standard fairness model**（Plečko & Bareinboim）实现封闭形式的 **因果效应** 计算；<br>- LLM 用于 **自然语言报告生成**，提升可阅读性。 | 在公开数据集上对比传统手工分析，FairMind 能在 **<5 秒** 完成完整因果公平性诊断，报告质量经人工审阅达到 **p = 0.92** 的满意度。 |

**趋势解读**：对监管敏感行业（金融、保险）需求推动 **解释型公平模型** 与 **自动因果分析工具** 的快速结合；未来可能出现 **“公平‑解释‑合规一体化平台”**，在模型部署前即完成合规审计。

---

## 2. 图神经网络与结构鲁棒表示  

| 编号 | 核心创新 | 方法特征 | 评测结果 |
|---|---|---|---|
| **[2]** | 首次将 **会计科目关联图** 视作时序图，利用 **Message Passing** 学习节点嵌入，并通过 **Relation Reconstruction Decoder** 产生边级异常分数，实现 **无标签异常检测**。 | - 将 **共现频率、借贷对应** 编码为加权边；<br>- 多层次异常聚合（边→点）提供可追溯风险线索。 | 在真实企业总账数据上，相比传统基于规则的审计系统，榜首 Top‑5 准确率提升 **12%**，且能定位跨社区异常。 |
| **[5]** | 提出 **Cheeger–Hodge Contrastive Learning (CHCL)**：在图对比学习中对齐 **Cheeger‑inspired connectivity signature** 与 **1‑Hodge Laplacian 低频谱**，形成 **结构稳健的图特征**。 | - 通过 **代数连通度 λ₂** 捕获全局连通性；<br>- 高阶结构信息通过 **Hodge 拉普拉斯** 捕获。 | 在 **OGB‑GNN**、**ZINC** 等基准上，CHCL 在 **结构扰动**（随机删边、节点噪声）下表现出 **10%‑15%** 的鲁棒性提升。 |
| **[12]** | 开发 **STLGT**：基于 **Linear Graph Transformer** 对微服务调用链 **span graph** 进行 **尾延迟 (p95) 预测**，时间复杂度随图规模线性。 | - **结构感知** 线性注意力；<br>- **解耦时间模块** 捕获工作负载突发。 | 在 **DeathStarBench** 与 **Alibaba** 实际 trace 上，MAPE 比 **PERT‑GNN** 低 **8.5%**，CPU 推理速率提升 **8‑12×**（N=32）。 |
| **[60]** | **C‑MTAD‑GAT**：在 **移动网络多变量时序** 中引入 **上下文感知图注意力** 与 **确定性重建头**，无监督地自动校准阈值。 | - 轻量 **context embedding** 融入图注意力；<br>- 采用 **多步预测** 与 **残差阈值**。 | 在公开 **TELCO** 数据集上，F1 超过 **0.78**，误报率下降 **40%**，并已在国家运营商核心网投入使用。 |
| **[28] / [29]** | 针对 **DoA（方向估计）**，分别提出 **Hankel/Toeplitz Rank‑1 分解** 与 **Hankel‑structured Sensing**，在 **L₂** 与 **L₁** 误差下得到 **最大似然** 的解析解。 | - **结构矩阵分解** 直接针对信号阵列的物理约束；<br>- **L₁** 方案对冲击噪声鲁棒。 | 两篇均在仿真与实际天线阵列实验中实现 **超分辨率**（角分辨率提升 **2‑3×**），且所需采样点显著低于传统 MUSIC/ESPRIT。 |

**趋势解读**：**结构信息的显式建模**（Cheeger‑signature、Hodge‑Laplacian、Hankel/Toeplitz）正成为提升 GNN/图对比学习在 **噪声/扰动** 环境下稳健性的关键路径；同时 **线性/稀疏注意力** 与 **时序解耦** 为 **大规模微服务/工业监控** 提供了可伸缩的实时预测框架。

---

## 3. 强化学习（RL）系统、效率与安全  

| 编号 | 贡献概述 | 方法细节 | 实验表现 |
|---|---|---|---|
| **[3]** | **DORA**（Dynamic ORchestration for Asynchronous Rollout）实现 **多版本流式 rollout**：在异步环境中并行维护多个策略版本，消除 “bubble” 效应，保证 **policy‑consistency、data‑integrity、bounded‑staleness** 三大收敛约束。 | - **系统‑算法协同**；<br>- 适配 **Mixture‑of‑Experts (MoE)** 长尾轨迹。 | 在开源 RL 基准（**OpenAI Gym, Atari**）上 throughput 提升 **2‑3×**；在工业规模 **10k+ 加速器** 环境中训练速度提升 **2‑4×**，生成的 **LongCat‑Flash‑Thinking** 在复杂推理基准上匹配先进 LLM。 |
| **[6]** | 提出 **Entrocraft**：基于 **rejection‑sampling** 的 **entropy schedule** 控制，无需额外正则项，即可实现 **线性退火**（高→低）并显著抑制 **entropy collapse**。 | - 与 **advantage estimator** 解耦；<br>- 理论上将 **per‑step entropy 变化** 与 **advantage 分布** 关联。 | 4B 模型在 RL 训练中超越 8B 基线，训练长度可延长 **4×**，Pass@K 提升 **50%**，且 **输出多样性** 明显提升。 |
| **[9]** | 引入 **Uncertainty‑Aware Reward Discounting**：模型同时捕获 **价值估计的 epistemic 不确定性**（ensemble 失调
