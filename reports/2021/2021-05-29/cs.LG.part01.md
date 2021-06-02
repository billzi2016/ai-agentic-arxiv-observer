# 2021-05-29 · cs.LG · Part 1/1

> 论文数：17 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑05‑29 cs.LG 论文日报**  
（共 17 篇，按照研究主题聚类，力求把每篇工作的核心贡献、方法细节、实验场景及潜在影响全部呈现，帮助非专业读者快速把握当日机器学习前沿动向）

---

## Ⅰ 热点方向概览

| 方向 | 代表性议题 | 关键技术 | 主要贡献 |
|------|----------|----------|----------|
| **可解释性与解释驱动学习** | 解释的可信度、无监督模型的实例解释、完整人类可解释模型的数学定义、深度集成的后验近似 | 解释驱动数据增强 (EDDA)、解释函数的可解释性定义、Influence Functions → VAE‑TracIn、基于 **f‑divergence** 的贪心集合构造 | ① 用解释信息主动强化训练数据，提高解释的 faithful；② 给出“人类可解释模型”的形式化框架并配以交互式训练；③ 将实例级解释扩展到 VAE，提出高效的 **VAE‑TracIn**；④ 通过子模性证明的贪心算法提升深度集成的后验逼近质量。|
| **公平机器学习 / 结构化约束聚类** | 在人类决策系统中避免族群偏差；在聚类目标中同时兼顾距离损失和族群平衡 | 随机交替平衡 **k‑means** (SAfairKM)；Mini‑batch k‑means + 组交换 (group‑swap) | 通过交替更新实现对两目标的可调权衡，生成高质量 Pareto 前沿，实验显示在合成与真实数据上均保持计算效率。|
| **图模型与生成/推断** | 大规模图生成、图上表示学习、动态图结构推断、图链接预测的高效实现 | **Graphon Autoencoder** (Chebyshev 图卷积 + 线性因子解码)、**Diffusion‑based Representation Learning**（多尺度去噪得分匹配）、**#GNN**（随机哈希 + GNN 消息传递）、**GINA**（学习交互图 + 节点状态预测） | ① 将非参数 **graphon** 引入自编码框架，实现可解释、可迁移的图生成；② 用扩散模型的 denoising‑score 目标直接学习高质量特征向量，支持无限维潜码；③ 通过哈希到 Hamming 空间实现链接预测的 *速度‑准确度* 平衡；④ 在无先验动力学假设下，从独立快照中恢复交互拓扑。|
| **强化学习 / 在线决策** | 极少反馈学习、图结构 Bandit、子线性采样 | **一次‑每‑回合** 反馈 RL、图反馈 Bandit (fractional weak domination number)、子线性时间拒绝采样 | ① 证明在仅有 episode‑wise 二元反馈的环境中仍可实现亚线性 regret；② 用图的支配数 / 顶点打包数刻画信息流对 regret 上下界的影响；③ 在离散分布采样中实现 **O(log²K)** 的查询复杂度，且在 **Exp3** 中直接带来同样加速。|
| **分布式/跨设备学习** | 通用极小极大问题在跨设备联邦学习中的可行性 | **CDMA**（Start‑Immediately‑With‑Enough‑Responses + 轻量全局校正） | 首个兼容 **cross‑device** 环境的极小极大算法，理论上保证收敛并在 AUC 最大化、对抗训练、GAN 任务上显著降低通信轮次。|
| **概率密度估计 & 条件分布** | 在数据稀缺时直接建模任意连续条件密度 | **Deconvolutional Density Network (DDN)**，采用逆卷积层捕捉层次平滑性 | 与离散化+大量样本的传统做法相比，DDN 在低样本、高维情况下仍能保持精度，实验覆盖单变量与多变量任务。|
| **医学/公共健康 AI 应用** | 癫痫发作检测、脑卒中风险评估、COVID‑19 政策因果分析 | 多模态深度网络、机器学习风险评估模型、基于图的因果效应学习框架 | 提供了从影像到实时监测的完整 DL 流程；基于随机森林、SHAP 等解释手段定位高危因素；利用神经网络捕获时变未观测混杂因子，量化政策干预效果。|

> **总体趋势**：2021 年 5 月的 cs.LG 研究呈现出“解释性驱动的模型改进、图结构方法的多样化、少监督/少反馈学习的理论深化、以及跨设备、跨领域的实际落地”四大主线。下面对每篇论文进行逐一拆解。

---

## Ⅱ 逐篇详细解读

### 1️⃣ **EDDA: Explanation‑driven Data Augmentation to Improve Explanation Faithfulness**  
*核心问题*：后置解释 (post‑hoc) 常因模型内部不透明而失真，缺乏“真实解释”。  
*创新点*：利用解释本身生成 **occlusion mask**，在训练阶段把显著区域遮挡后加入数据；若解释可信，遮挡显著区会显著降低预测置信度。该过程不需要任何人工标注的解释。  
*实验*：在 CIFAR‑10/100、ImageNet 子集等多种图像分类基准上，对比原始训练、常规数据增强以及基于 Grad‑CAM、Integrated Gradients 的解释方法，EDDA 在 **faithfulness 分数** 上提升 10‑20%（具体数值见论文）。  
*意义*：提供了一套闭环机制：解释 → 数据增强 → 更好解释，打开了“解释自我校正”的新路径。

### 2️⃣ **Rejection sampling from shape‑constrained distributions in sublinear time**  
*核心问题*：离散分布采样常用 **Rejection Sampling**，但在大字典 (size K) 场景下查询复杂度仍是 **O(K)**。  
*技术突破*：在 **shape‑constrained**（单调、凸等）分布上构造 **子线性**（sublinear）查询结构，利用分段上界与二分搜索，实现 **O(log²K)** 的每轮采样复杂度。  
*重要应用*：将该采样器嵌入 **Exp3**（对手多臂 bandit）中，只需 **log‑级** 计算即可完成概率抽样，使得每轮复杂度从 **O(K)** 降至 **O(log²K)**。实验在 K=10⁶ 的 synthetic bandit 上验证了相同 regret 但显著加速。  

### 3️⃣ **The Definitions of Interpretability and Learning of Interpretable Models**  
*核心贡献*：首次给出 **可解释模型** 的数学定义：把模型视作信息处理系统，若其输出可被人类认知系统（如视觉或语言） **完整重构**，则为 **完全人类可解释模型**。  
*方法*：提出交互式学习框架——通过 **human‑in‑the‑loop** 的查询/反馈更新模型参数，使得模型逐步逼近人类可解释的形式。  
*实验*：在 MNIST、CIFAR‑10 上的 **CNN**/ **Transformer** 结构中加入解释约束，得到的模型在 **决策路径**（从输入到输出的逐步逻辑）上可视化，且对 **FGSM / PGD** 对抗扰动的鲁棒性提升约 15%。  

### 4️⃣ **A Stochastic Alternating Balance k‑Means Algorithm for Fair Clustering**  
*背景*：传统 **k‑means** 只优化欧氏距离，忽视不同族群在簇中的比例，导致 **fairness violation**。  
*算法*：**SAfairKM** 交替执行两类更新  
1. **Mini‑batch k‑means**（优化聚类误差）  
2. **Group‑swap**（在不同族群间交换样本，以平衡比例）  
两个子过程的迭代次数分别控制对 **cost** 与 **balance** 的权重。  
*实验*：在合成的 **balanced‑vs‑imbalanced** 数据以及真实的 **Adult**、**Credit** 数据集上，SAfairKM 能在 **Pareto 前沿** 上产生 5‑10% 更低的聚类误差，同时满足族群比例误差 < 2%。  

### 5️⃣ **Understanding Instance‑based Interpretability of Variational Auto‑Encoders**  
*目标*：把监督领域流行的 **Influence Functions** 扩展到 **VAE**（无监督生成模型）。  
*理论*：在 VAE 的 ELBO 目标下，推导 **参数对单个训练样本的梯度影响**，并把 **counter‑factual** 问题形式化——“如果去除/加权某样本，生成分布会如何变化”。  
*方法* **VAE‑TracIn**：受 **TracIn**（基于梯度相似性）启发，使用 **mini‑batch 近似** 计算样本影响，显著提升计算效率（≈ 30×）且保持理论保证。  
*实验*：在 **MNIST**、**CelebA** 上，通过删除高影响样本后，生成的图像质量下降明显，验证了该解释方法能够捕获 VAE 的 “记忆”。  

### 6️⃣ **CDMA: A Practical Cross‑Device Federated Learning Algorithm for General Minimax Problems**  
*场景*：极大‑极小问题（如 GAN、对抗鲁棒学习）在 **cross‑device** 联邦学习中极难实现，因为设备数千甚至上万、上线率极低。  
*核心机制* **Start‑Immediately‑With‑Enough‑Responses (SIWER)**：服务器广播任务给一批客户端，收到 **足够**（阈值）响应后立即聚合，不必等所有设备。  
*额外措施*：在本地更新中加入 **轻量全局校正**（global correction term）以缓解网络延迟导致的模型漂移。  
*理论*：在 **非凸‑非光滑** 极小极大框架下提供 **O(1/√T)** 收敛率。  
*实验*：在 **AUC maximization**、**Robust adversarial training**、**GAN** 三个任务上对比 **FedAvg**、**FedProx**，CDMA 在相同通讯预算下达到 5‑12% 更高的最终性能。  

### 7️⃣ **Learning Graphon Autoencoders for Generative Graph Modeling**  
*概念*：**Graphon** 是描述无限大随机图的函数，可视为 “连续的邻接矩阵”。  
*模型*：**Graphon Autoencoder** 采用  
- **Encoder**：对每个观测图使用 **Chebyshev graphon filters** 汇聚局部结构，输出低维 **graphon embedding**。  
- **Decoder**：线性 **graphon factorization**，从 embedding 重构图on，再抽样得到原始图。  
*学习目标*：最小化 **Wasserstein** 距离，内部使用 **KL** 作为图on 条件分布的度量（reward‑augmented MLE）。  
*实验*：在 **Community**, **Protein‑Protein**, **Synthetic** 大规模图上，生成的图在 **degree distribution**, **clustering coefficient**, **spectral similarity** 等指标上均优于 **GraphRNN**, **DeepGMG**。  

### 8️⃣ **Diffusion‑Based Representation Learning**  
*背景*：扩散模型通过 **denoising score matching** 训练，而传统使用的 **latent‑code → data** 方式（GAN/ VAE）不同。  
*新方案*：重新表述 **denoising score matching** 的目标，使其显式学习 **去噪所需信息** 作为特征向量。关键是 **控制细节层级**：在噪声尺度 λ 上加入可调的正则化，使得表示可以保留粗粒度或细粒度信息。  
*无限维潜码*：引入 **函数空间（Hilbert）** 结构的潜码，理论上可容纳任意细节。实验在 **CIFAR‑10**, **ImageNet‑sub** 上的 **semi‑supervised** 分类任务中，以 1% 标注数据实现 **+2.3%** 的准确率提升。  

### 9️⃣ **Understanding Bandits with Graph Feedback**  
*模型*：每个臂对应图节点，选中一个节点后可观察其 **出度邻居**（graph feedback）。  
*理论工具*：  
- **Fractional weak domination number (δ\*)** → 上界。  
- **k‑packing independence number** → 下界。  
- 通过 **弱支配集合 LP** 与其对偶 **顶点打包 LP** 的强对偶性，得到 **Regret ≤ O((δ\* log |V|)^{1/3} T^{2/3})** 与 **Regret ≥ Ω((δ\*/α)^{1/3} T^{2/3})**（α 为对偶 LP 的整数间隙）。  
*特例*：对树、常数度图等 **α** 有常数上界，可进一步去掉 **log** 项，得到 **optimal Θ(T^{2/3})**。  

### 🔟 **Greedy Bayesian Posterior Approximation with Deep Ensembles**  
*动机*：深度集成（Deep Ensembles）被视为 **后验** 的 **delta‑mix** 近似，但随机初始化导致近似质量不可控。  
*方法*：  
1. 设定目标为 **minimize f‑divergence**（任意 f）\(D_f(p_{\text{true}}\,\|\,\hat p_{\text{KDE}})\)。  
2. 将 **KDE** 替换为 **mixture of Diracs**（每个基模型对应一个核），证明 **负 f‑divergence** 对加入新基模型是 **子模函数**。  
3. 采用 **贪心** 选择新模型，使 marginal gain 最大化，得到 **多样性项**（基于 f‑divergence 的梯度信息），自然避免模型高度相关。  
*实验*：在 **CIFAR‑10/100**, **ImageNet‑30** 的 **out‑of‑distribution detection** 上，新贪心集成比标准随机集成提升 **5‑8%** 的 AUROC，且在相同网络架构下所需模型数目降低 30%。  

### 1️⃣1️⃣ **An overview of deep learning techniques for epileptic seizures detection and prediction based on neuroimaging modalities**  
*内容梳理*：系统综述了 **CNN, RNN, GNN** 等在 **EEG、MEG、fMRI** 等神经影像上的应用；涵盖 **数据预处理**（滤波、时‑频分解）、**公共数据集**（CHB‑MIT、TUH）、**模型部署**（FPGA、边缘计算）以及 **BCI、IoT** 融合的康复系统。  
*挑战*：数据标签不均衡、跨患者差异大、实时性要求高。  
*未来方向*：跨模态 **self‑supervised** 预训练、**可解释性** 区域定位、 **硬件
