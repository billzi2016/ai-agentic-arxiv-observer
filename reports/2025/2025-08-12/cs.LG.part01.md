# 2025-08-12 · cs.LG · Part 1/1

> 论文数：69 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑08‑12 cs.LG 研究动态报告  
（共 69 篇论文，全文基于摘要，无任何捏造）

---

## 一、热点概览  

| 方向 | 核心问题 | 代表性方法 | 主要创新点 |
|------|----------|------------|------------|
| **异构分布式训练 & 联邦学习** | 计算资源、通信、隐私的异构性 | **Biased Local SGD**、**SHEFL**、**Aug‑Lagrangian FL**、**Oblivionis** | 通过有意的采样/聚合偏置、资源感知的模型分配、增强的拉格朗日优化、统一的学习‑忘记双目标框架，实现在 heterogeneous 环境下的显著加速与合规性。 |
| **模型压缩、稀疏化与低秩训练** | 计算/存储成本 VS 预测精度 | **Dynamic Rank Adjustment**、**Synaptic Pruning**、**Lottery‑Ticket GA**、**Classifier Language Models**（稀疏微调） | 动态交替全秩‑低秩、基于权值幅度的生物学启发剪枝、利用遗传算法直接搜索强彩票子网、仅调节极少数参数的 token‑驱动稀疏微调，均在保持或提升精度的同时大幅削减 FLOPs 或参数量。 |
| **时序/交通预测与不确定性量化** | 多变量、非平稳、缺失观测 | **M3‑Net**、**UQGNN**、**WaveTS‑B/M**、**APRNet**、**GenCast**、**Synaptic Pruning**（在时间序列模型中） | 图‑free MLP‑Mixer + MoE、空间‑时间扩散图卷积+交互时间卷积的联合嵌入、Wavelet + MoE 的混合专家、幅相解耦的 APRNet、利用外部信号与物理约束的无观测区预测，均显著提升了预测准确度并提供可靠的不确定性评估。 |
| **图神经网络（GNN）与结构分析** | 过度压缩、可解释性、鲁棒性 | **UQGNN**、**GRAVITY**、**Over‑Squashing / Rewiring**、**Exact GNN Verification (GNNev)**、**Chi‑Geometry** | 引入多视角交互图卷积、基于“引力”动力学的自适应邻域、系统化的 over‑squashing 度量与因果评估、增量约束求解实现属性/结构扰动的精确验证、专用数据生成库用于手性预测基准。 |
| **大语言模型（LLM）生成式/对齐 & 可解释性** | 任务适配、推理可解释、个人化对齐 | **MiGrATe**、**M²LLM**、**GF‑Reasoner**、**SARM**、**PersRM‑R1**、**Label Smoothing as IB** | 在线 test‑time 训练的混合‑policy GRPO、跨视角分子表征、CoT + 形式语言的几何求解、稀疏自编码器增强的 reward model、基于少量个人示例的个性化 reward、标签平滑的信息瓶颈解释。 |
| **强化学习、决策优化与安全** | 组合优化、样本效率、对抗鲁棒 | **COGS**（生成式 TSP 采样）、**MiGrATe**（黑盒优化）、**PEARL**（RL‑驱动健康干预）、**Constrained Black‑Box Attacks**、**Dataset Distillation for RL** | 使用生成模型覆盖 TSP 分布、无需外部数据的在线 TTT、基于行为科学的 RL‑JITAI、仅观测扰动的多智能体对抗、单批次监督学习压缩 RL 环境。 |
| **应用驱动的生成式/优化系统** | 设计空间探索、金融/能源/制造安全 | **Flow Battery Manifold GAN**、**RicciFlowRec**、**Blockchain + QI‑GNN**、**Expert‑Guided Diffusion Planner**、**TechOps** | 系统化的训练数据构造 + Bayesian 优化实现可解释流电池设计、离散 Ricci 曲率驱动的金融根因推荐、量子灵感 GNN+集成模型用于 AML、专家轨迹引导的跳步扩散出价、全链路 AI Act 文档模板。 |
| **学习理论、评估与元学习** | 评估严谨性、元‑搜索、主动测试 | **Position: Causal ML Needs Synthetic Experiments**、**Meta‑learning for Link Prediction**、**Scaling Active Testing for LLMs**、**UNLI/ASPIRE**、**Robust Fine‑tuning Benchmark** | 系统化 synthetic 实验原则、基于网络结构的 meta‑learner 自动选取链接预测算法、利用小型 surrogate‑in‑context 模型实现大规模 LLM 评估、统一条件似然推断模型、十四种架构/预训练/优化组合的鲁棒微调全景实验。 |

> **总体趋势**：  
> 1. **异构资源的协同利用**（Local SGD、SHEFL、Aug‑Lagrangian FL）正从“统一加速”转向“自适应偏置+资源感知”。  
> 2. **不确定性量化与可靠性**在时空预测、生成式优化与对齐任务中成为标准配置（UQGNN、SARM、GP‑MOBO、UNLI）。  
> 3. **模型稀疏化与结构搜索**从单一剪枝演进为**动态秩、遗传彩票、激活学习**等多维度手段，兼顾解释性。  
> 4. **可解释性与对齐**趋向**结构化特征空间**（SAE、Sparse Autoencoder、Attention‑XAI）和**人机交互**（CoT + 形式语言、PersRM）。  
> 5. **数据稀缺与自监督**的解决方案（Semi‑supervised GNN、MCLPD、GEPD、DiFac）通过 **多视角、跨模态、任务‑特定因子** 提升鲁棒性。  
> 6. **安全与对抗**从 **攻击模型的单阶段** 扩展到 **跨阶段、跨任务、黑盒约束**（CSAT、Constrained Black‑Box Attacks、Over‑Squashing 因果分析）。  

下面对每一方向展开，逐篇阐述贡献、方法关键点、实验场景与主要结果。

---

## 二、异构分布式训练 & 联邦学习  

| # | 论文 | 任务/场景 | 方法要点 | 实验与结论 |
|---|------|-----------|----------|-------------|
| 1 | **Biased Local SGD for Efficient Deep Learning on Heterogeneous Systems** | 多 GPU + CPU 异构平台的同步 SGD 加速 | 在本地 SGD 中 **有意引入数据采样与模型聚合的偏置**，使慢速 CPU 能“跟上”快速 GPU；偏置大小可控。 | 在 CIFAR‑10 上用 ResNet20，2 CPU + 8 GPU 训练比同步 SGD 快 32×，精度几乎不变（或更好）。 |
| 4 | **Resource‑Aware Aggregation and Sparsification in Heterogeneous Ensemble Federated Learning (SHEFL)** | 客户端算力差异的联邦学习，需 ensemble 提升性能 | 按客户端资源分配 **不同数量的全局模型**；提出 **偏差消除的聚合方案** 与 **动态稀疏化比例**，降低深度 ensemble 训练成本。 | 在多种异构客户端设置下，相比传统 FL，SHEFL 显著提升准确率与训练稳定性。 |
| 5 | **Distributed optimization: designed for federated learning** | 任意通信拓扑（中心化/去中心化）的 FL | 基于 **augmented Lagrangian** 的一系列分布式优化算法；引入 **proximal + 二次近似** 统一了 SGD、Proximal、梯度下降等方法的收敛分析。 | 大规模统计异构客户端实验显示收敛速度与最终精度均优于现有 FL 方法。 |
| 20 | **Oblivionis: A Lightweight Learning and Unlearning Framework for Federated Large Language Models** | 联邦微调的 LLM，需满足 GDPR “被遗忘权” | 将 **学习 & 忘记** 视为 **双目标优化**；实现 6 种 FL 算法 + 5 种忘记算法的统一评估；提供 **高效的客户端数据删除** 机制。 | 在多个 LLM 微调任务上，Oblivionis 在忘记效果与模型效用之间取得更佳平衡，且计算/通信开销低于本地训练基线。 |
| 31 | **Low‑Regret and Low‑Complexity Learning for Hierarchical Inference** | 边缘设备本地 ML + 服务器高精度模型的两层推断 | 建模 **本地模型置信度 ↔ 正确率** 为单调递增函数；基于 **UCB** 推导两种策略 **HI‑LCB**、**HI‑LCB‑lite**（后者 O(1) 计算）。 | 在真实数据集上实现 **O(log T)** 级别的最优 regret，显著优于原有 HIL 方法的 O(T^{2/3})。 |
| 36 | **Scaling Up Active Testing to Large Language Models** | 对大模型进行高效、低成本的评估 | 用 **in‑context learning** 构建轻量 surrogate，**无需在每轮主动测试中更新**；可仅用 surrogate 做采样决策，甚至不调用目标模型。 | 在多项 LLM 基准上，主动测试比随机采样显著降低评估误差；提出的 bootstrap 误差估计有效指示测试质量。 |
| 49 | **Decentralized Weather Forecasting via Distributed Machine Learning and Blockchain‑Based Model Validation** | 气象预测的去中心化训练 & 结果可信验证 | 将 **FL** 与 **Ethereum 区块链** 结合，利用 **IPFS** 存储模型、**声誉投票** 评估更新可信度。 | 实验表明相比传统集中式预测，精度提升且系统抗单点故障与篡改能力增强。 |
| 58 | **Edge‑Selector Model Applied for Local Search Neighborhood for Solving Vehicle Routing Problems** | VRP 求解的局部搜索加速 | **边缘选择器**（Tabular binary classifier + GNN）预测哪些边 **禁止** 移动，从而约束局部搜索；支持 CVRP 与 CVRP‑TW。 | 在 30k 客户节点的基准上，显著提升求解质量与速度，统计检验表明改进显著。 |

**趋势解读**  
- **从统一同步到偏置调度**：Local SGD 的“故意偏置”展示了对异构资源的细粒度调度思路。  
- **资源感知的模型分配**（SHEFL）和 **稀疏化聚合** 成为降低通信/计算的关键手段。  
- **合规与可删**（Oblivionis）正逐步进入联邦 LLM 研发的主流需求。  
- **去中心化可信**（区块链）与 **轻量评估**（Active Testing）为大模型部署提供了可扩展的安全/合规方案。

---

## 三、模型压缩、稀疏化与低秩训练  

| # | 论文 | 目标 | 关键技术 |
|---|------|------|----------|
| 6 | **Dynamic Rank Adjustment for Accurate and Efficient Neural Network Training** | 解决固定低秩导致的 **rank 衰减** | 交替 **全秩 epoch ↔ 低秩 epoch**，在训练过程中动态调升 SVD rank；框架可直接套用到各种网络。 |
| 21 | **Towards Scalable Lottery Ticket Networks using Genetic Algorithms** | 在随机初始化的超宽网络中直接寻找 **强彩票子网**（无需梯度） | 使用 **遗传算法** 进化子网结构；对二分类与多分类任务均取得更高稀疏度与更好精度。 |
| 22 | **Hi‑fi functional priors by learning activations** | 在 Bayesian NN 中实现 **函数空间先验** | 通过可学习的 **Pade / 分段线性** 激活函数，实现对复杂目标函数分布的匹配；单层宽隐层 BNN 也能承载高阶先验。 |
| 24 | **Stationarity Exploration for Multivariate Time Series Forecasting** | 提升多变量时序模型对 **Stationary** 成分的捕获能力 | **Amplitude‑Phase Reconstruct Net (APRNet)** 通过 **Kolmogorov‑Arnold‑Network‑based Local Correlation (KLC)** 建模幅相耦合；实验表现优于 SOTA。 |
| 51 | **Synaptic Pruning: A Biological Inspiration for Deep Learning Regularization** | 用更符合生物的 **突触剪枝** 替代 dropout | 基于权值绝对值的 **重要度评估** + **立方增长的稀疏度调度**；在时间序列预测（RNN/LSTM/Transformer）上显著降低 MAE，金融数据上最高 52% 改进。 |
| 7 | **Classifier Language Models: Unifying Sparse Finetuning and Adaptive Tokenization** | 小模型在 **专业分类** 场景下保持高效与精度 | **Token‑driven稀疏微调**：仅微调与任务关键 token 相关的少量参数，避免 LoRA 等额外参数；在 5 个语义分类任务上比 end‑to‑end、LoRA、prefix
