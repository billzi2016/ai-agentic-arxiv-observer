# 2020-06-12 · cs.LG · Part 1/1

> 论文数：96 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑06‑12   cs.LG（机器学习）每日研究动态报告**  
*共 96 篇论文（第 1/1 部分）*  

---

## 一、当日热点方向概览

| 方向 | 涉及篇数 | 主要研究议题 |
|------|----------|--------------|
| **图神经网络 / 图结构学习** | 10+ | 图嵌入、图卷积、深度图神经网络的过平滑、图谱学习、图‑QUBO、图‑GAN、图‑自回归等 |
| **优化理论与收敛分析** | 12+ | 非凸‑强凹 Min‑Max、PL 条件、随机梯度下降（SGD）在非光滑凸损失上的稳定性、梯度噪声、动量 RNN、二阶 ODE、分布式 SGD 通信复杂度、梯度‑Langevin 等 |
| **联邦学习 / 分布式学习** | 9+ | 设备参与灵活性、异构模型聚合（Distillation）、安全隐私（DP‑SCD、DP‑SGD、后门、防泄露）、性能下降分析、在线联邦学习（FLeet） |
| **生成对抗网络（GAN）** | 3+ | 训练不稳定性（概率比率裁剪、样本再加权）、联邦 GAN（FedGAN）、变分 GAN 视角 |
| **强化学习与安全/元学习** | 12+ | 目标生成（语言‑条件目标、潜在场导向）、安全约束 (SVM‑RL)、模型‑不确定性 (超模型)、分布外适应 (MIER)、安全‑RL (SAMBA)、双 Q‑学习、Actor‑Critic 结合潜在场、离线元学习 |
| **持续/增量学习 & 遗忘** | 6+ | 训练 regime 对忘记的影响、宽局部最小化 (CPR)、模型‑稀疏化 (Dynamic Pruning)、MomentumRNN、低秩矩阵恢复的初始化质量、序列‑自监督学习 (LSSL) |
| **元学习 / 任务相似性** | 4+ | 任务相似度核回归 (Task‑Similarity Kernel), BI‑MAML, Attentive Feature Reuse, Meta‑RL 归纳 |
| **可解释性 / 公平性 / 可靠性** | 6+ | 可解释交互 (Taylor‑CAM)、证明鲁棒度的度量学习、G‑SHAP、模型‑误差上界、模型‑记忆效应（Lottery Ticket） |
| **生物信息 / 药物发现** | 4+ | RNA 次结构几何嵌入、 Weisfeiler‑Lehman 分子嵌入、药物再定位 (HAMN)、回旋体搜索 (TorsionNet) |
| **其他新颖方法** | 10+ | 自动微分对非光滑函数的正确性、稀疏注意力(alpha‑entmax)在连续域、代数网络 (AlgebraNets)、神经 ODE 二阶、稀疏 RNN 学习 (SnAp)、Power‑消耗与激活函数、模型压缩与动态稀疏化、半监督 VAE 纠缠、准则化的随机控制、GNN‑内部归一化 (NodeNorm) 等 |

> **总评**：本日稿件在**图神经网络**、**优化理论**、**联邦学习**、**强化学习安全**以及**持续学习**四大块上形成显著聚焦，表明社区正围绕 **可扩展性、稳健性、分布式协同以及可解释性** 三大需求展开多维度探索。

---

## 二、代表性工作及核心贡献

以下按照主题对每篇论文进行**核心贡献、方法特点、实验对象/任务、亮点**的逐条说明（保持中文叙述、专有名词不翻译）。

### 1. 图神经网络 / 图结构学习

| # | 论文 | 关键创新 | 方法细节 | 实验/任务 | 亮点 |
|---|------|----------|----------|-----------|------|
|[1] | **Uncovering the Folding Landscape of RNA Secondary Structure with Deep Graph Embeddings** | 首次将 **Geometric Scattering Transform** 与 **半监督变分自编码器** 结合，构建 **Geometric Scattering AutoEncoder (GSAE)**，对 RNA 图进行低维嵌入并实现可生成折叠轨迹。 | 1）先用几何散射层提取丰富的图特征；2）再通过变分自编码器学习保持结构–能量信息的潜在空间。 | RNA 二级结构图（能量、双稳态折叠） | 嵌入同时对结构和能量进行组织，且模型具有生成能力，可采样新折叠路径。 |
|[7] | **Weisfeiler‑Lehman Embedding for Molecular Graph Neural Networks** | 将 **WL 嵌入** 视为一次特征工程，用以取代 GNN 前两层的 ReLU 嵌入 + 隐藏层，显著降低权重范数。 | 构造 WL 标签迭代，将局部原子模式编码为离散标签，再映射为连续向量；直接与多种 GNN 框架组合。 | 多组分子图数据集（化学性质预测） | 在多个 GNN 架构上统一提升表现，验证 WL 嵌入的可迁移性。 |
|[20] | **Towards Deeper Graph Neural Networks with Differentiable Group Normalization** | 提出 **Differentiable Group Normalization (DGN)**，对同一社区内部节点特征做独立归一化，对不同社区的分布进行分离，显著抑制 **over‑smoothing**。 | ① 定义两类 over‑smoothing 度量；② 将节点划分为若干组，分别归一化；③ 通过组间分离提升深层 GNN 表达。 | 6 个真实图数据集（节点分类） | 使 GNN 能够稳健堆叠更多层，突破传统深度上限。 |
|[40] | **Understanding and Resolving Performance Degradation in Graph Convolutional Networks** | 发现 **TRAN (特征变换) 层** 对 GCN 性能下降贡献大于 PROP (邻居聚合)；提出 **NodeNorm**（对每个节点的特征按其标准差归一化）抑制 **variance inflammation**。 | ① 实验比较仅堆叠 PROP 与仅堆叠 TRAN；② 设计 NodeNorm 作为插件；③ 在 6 个基准上验证。 | 同上（节点分类） | 解决 GCN 深层退化的根本原因，为深层 GCN 提供通用插件。 |
|[74] | **Gaussian Processes on Graphs via Spectral Kernel Learning** | 在图谱域学习 **可学习的谱核**（多项式形式），无需 Laplacian 特征分解，且通过最大似然约束保证光谱正性。 | 1）在频域用多项式表示核；2）设计专属 EM‑like 学习算法；3）可解释为图滤波器学习。 | 合成图信号与真实图数据集 | 兼具解释性与高预测精度，拓宽了图上 GP 的应用。 |
|[31] | **Learning Graph Models for Retrosynthesis Prediction** | 将 **化学反应中的图拓扑保持** 作为先验，模型先预测 **graph‑edit 集**（生成 synthons），再通过 **离去基团扩展** 完成完整前体生成。 | 两阶段：① 预测目标 → synthons 的图编辑集合；② 用条件生成网络接入离去基。 | 有机合成的回溯预测（Top‑1 53.7%） | 结构化解耦提高可解释性，且比现有模板‑free 方法更准确。 |
|[70] | **Knowledge Embedding Based Graph Convolutional Network** | 将 **知识图嵌入 (Knowledge Embedding)** 与 **GCN** 融合，实现节点/边的联合更新，统一视角解释多种 GCN 变体。 | 1）在消息传递阶段加入 KG 嵌入的线性变换；2）理论上证明 KE‑GCN 包含若干已知 GCN。 | 知识图对齐、实体分类基准 | 兼顾结构与语义信息，显著提升异构图任务。 |
|[24] | **Markov Random Geometric Graph (MRGG): A Growth Model for Temporal Dynamic Networks** | 提出 **MRGG**，捕捉随时间演化的 **潜在空间马尔可夫运动** 与距离‑依赖连边概率；提供 **非参数估计** 方法（层次聚类）用于 **纬度函数** 与 **包络函数** 的恢复。 | 1）节点在球面上做马尔可夫跳跃；2）连边概率为潜在距离的未知函数；3）层次聚类实现函数估计。 | 合成动态网络、链接预测 | 为实时网络建模与预测提供可解释的生成机制。 |
|[41] | **NAS‑Bench‑NLP: Neural Architecture Search Benchmark for Natural Language Processing** | 首个 **NLP 领域 NAS 基准**，收集 14k 种 RNN 架构并在文本、语义关联等任务上完成 **全局评估**，并提供 **NAS 算法基准**。 | 1）定义 RNN 搜索空间；2）训练全部候选模型；3）公开搜索轨迹与性能。 | 文本数据集（语言建模、语义任务） | 为 NLP NAS 免去高额算力成本，促进可复现研究。 |
|[45] | **Federated and continual learning for classification tasks in a society of devices** | 提出 **LFedCon2** —— 轻量化 **联邦+持续学习框架**，使用传统（非深）学习器在手机等弱设备上本地增量学习，同时在云端聚合提升全局模型。 | ① 允许设备离线/上线；② 采用轻量模型（如 XGBoost、SVM）；③ 对行走识别进行实验。 | 智能手机行走姿态识别 | 展示在资源受限设备上实现联邦+持续学习的可行性。 |

> **趋势解读**：图神经网络已从“单层嵌入”向 **结构化正则化**（NodeNorm、DGN）和 **可解释/可生成**（GSAE、Retrosynthesis）两条主线并进；同时 **图谱学习** 与 **图‑GP** 让图模型更具 **统计解释性**。

---

### 2. 优化理论、收敛分析与算法加速

| # | 论文 | 主要贡献 | 方法亮点 | 实验/任务 | 价值 |
|---|------|----------|----------|-----------|------|
|[2] | **Stochastic Optimization for Performative Prediction** | 首次系统化 **performative prediction**（模型部署影响数据分布）下的 **随机优化**，给出 **greedy‑deploy** 与 **lazy‑deploy** 两种部署策略的收敛率。 | 在 **强凸+平滑** 假设下证明 $O(1/k)$ 收敛，且收敛速率随 **performative 强度** 连续切换。 | 合成数据 + 战略分类仿真 | 理论上揭示 **部署频率** 与 **收敛速度** 的权衡，为实际业务模型提供调度依据。 |
|[3] | **Fast Objective & Duality Gap Convergence for Non‑Convex Strongly‑Concave Min‑Max Problems with PL Condition** | 在 **非凸‑强凹** Mini‑Max 中引入 **Polyak‑Lojasiewicz (PL) 条件**，构建 **stage‑wise Proximal** 框架，得到 **目标 gap 与对偶 gap 双重快速收敛**。 | ① 新 Lyapunov 函数结合原始目标 gap 与正则化对偶 gap；② 可嵌入多种随机更新（SGD、SVRG 等）。 | 深度 AUC 最大化、分布鲁棒优化等实验 | 解决了以往只收敛到「近似站点」的问题，为 **深度对抗学习** 提供更强的理论保障。 |
|[9] | **Stability of Stochastic Gradient Descent on Nonsmooth Convex Losses** | 首次给出 **非光滑凸损失**（Lipschitz）上 SGD 的 **uniform stability** 上下界，导出 **维度无关** 的一般化误差界。 | 1）构造下界展示非光滑时 stability 会下降；2）上界证明多遍 SGD 仍然可用于差分隐私（更优 DP‑SGD 替代）。 | 理论推导 + 对比实验 | 为 **非光滑任务（如 ReLU 网络）** 的 **隐私/泛化分析** 打下基础。 |
|[10] | **How Many Samples is a Good Initial Point Worth in Low‑rank Matrix Recovery?** | 给出 **初始点质量 ↔ 样本复杂度** 的精确阈值：使用 **restricted isometry constant** 量化每个点需要的最小样本数。 | 通过对优化景观的局部分析得到 **线性改进**— 越接近真解，所需样本数下降常数因子。 | 低秩矩阵恢复理论实验 | 为 **初始化策略**（如 Spectral 初始化）提供 **样本成本** 量化依据。 |
|[11] | **MomentumRNN: Integrating Momentum into Recurrent Neural Networks** | 将 **梯度动量** 直接嵌入 RNN 隐状态更新方程，构建 **MomentumLSTM**；证明可 **缓解梯度消失** 并提升收敛速度。 | ① 形式化 RNN ↔ GD 的等价；② 将动量项加入 hidden‑state 递推；③ 支持 Adam、NAG 等高级优化器。 | 多种序列基准（语言模型、时间序列） | 为 **循环网络** 提供一种轻量“动量化”改造路径，兼容最新优化器。 |
|[42] | **Asymptotic Singular Value Distribution of Linear Convolutional Layers** | 建立 **卷积层线性变换的谱密度矩阵** 表示，提供 **改进的奇异值近似** 与 **谱范数上界**，并证明上界可作为 **正则化手段** 改善 ResNet 泛化。 | 相比传统 “循环近似”，只需轻微调节奇异值分布即可提升精度。 | ResNet‑50/101 训练实验 | 为 **CNN 结构设计** 与 **谱正则化** 提供理论工具。 |
|[43] | **Learning Diverse Representations for Fast Adaptation to Distribution Shift** | 通过 **最小化条件总相关 (conditional total correlation)** 的 **多模型多样性目标**，学习一组在 **标签条件下表示分布互不相同** 的模型，随后在少量目标分布数据上快速微调。 | 使用 **变分估计器** 近似信息量，并通过 **对抗训练** 强化多样性。 | 多个迁移任务（图像、文本） | 在 **分布偏移** 场景下，显著提升 **少样本适应** 效率。 |
|[46] | **Move-to-Data: A new Continual Learning approach with Deep CNNs** | 在 CNN 末层加 **快速增
