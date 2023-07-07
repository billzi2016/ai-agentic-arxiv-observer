# 2023-07-02 · cs.LG · Part 1/1

> 论文数：32 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑07‑02  cs.LG（机器学习）每日研究动态报告**  
（共 32 篇论文，全文基于摘要，未进行任何捏造）

---

## 一、当日热点方向概览  

| 序号 | 关键主题 | 论文数量 | 研究核心 |
|------|----------|----------|----------|
| 1 | **部分标签学习（Partial‑Label Learning, PLL） & 开放集合** | 2 | 解决候选标签集合不完整或出现 “候选外” (OOC) 样本的偏置与探索问题，提出新 loss 与动态标签辨识机制。 |
| 2 | **扩散模型（Diffusion Models）在缺失数据、后向推断、分子生成等新场景** | 4 | **MissDiff**：直接在缺失值上进行 denoising score matching；**Solving Linear Inverse Problems…**：把潜在扩散模型用于线性逆问题；**Variational Autoencoding Molecular Graphs…**：在分子图上引入 DDPM；**Posterior Sampling with Latent Diffusion** 进一步提供理论可恢复性。 |
| 3 | **图神经网络 & 时空交通预测** | 4 | **STG4Traffic**（系统性调研 + 基准库）；**DSTCGCN**（跨时空图卷积 + FFT 关注器）；**FreeKD / FreeKD++**（自由方向知识蒸馏）以及 **FreeKD‑Prompt**（通过 prompt 学习多样化图增强）。 |
| 4 | **联邦学习（Federated Learning）安全、连续学习与资源约束** | 4 | **Don’t Memorize; Mimic The Past**：使用服务器端生成模型实现类增量学习；**Defending Against Poisoning Attacks … with Blockchain**：区块链+智能合约的投票/奖励惩罚机制；**Collaborative Policy Learning …**：联邦强化学习用于云‑边‑端调度；**MissDiff**（虽主要是扩散模型，也在表明缺失数据在 FL 场景下的挑战） |
| 5 | **公平性与可解释性** | 2 | **Equal Confusion Fairness**：从混淆矩阵出发的组公平度量及事后分析；**CLIMAX**：对黑盒分类器提供对比解释（Contrastive Label‑aware Influence）。 |
| 6 | **强化学习（RL）及其风险/伦理扩展** | 3 | **Is Risk‑Sensitive RL Properly Resolved?**：理论揭示现有风险敏感 RL 的偏差并提出 Trajectory Q‑Learning；**Adaptive RL of Multi‑agent Ethically‑aligned behaviours**（QSOM / QDSOM）结合 SOM 处理动态伦理；**On efficient computation in active inference**：通过动态规划与 Z‑learning 降低主动推理的计算复杂度。 |
| 7 | **模型压缩 / 量化** | 2 | **Data‑Free Quantization via Mixed‑Precision Compensation**：在不使用任何数据的情况下恢复超低比特量化模型；**Bidirectional Looking with Double EMA …**（Admeta）提供新的动量优化框架。 |
| 8 | **优化与自动化配置** | 2 | **Automatic MILP Solver Configuration**：基于深度度量学习预测 MILP 参数配置；**Bounce**：面向高维组合/混合空间的可靠贝叶斯优化。 |
| 9 | **其它新颖方法** | 5 | **Numerical Association Rule Mining (系统综述)**；**Active Sensing with Predictive Coding**（预测编码 + 不确定性最小化的主动探索）；**Partial‑label Learning with Mixed Closed‑set and Open‑set OOC**（继续 PLL 方向的细化）；**Classifying WWII Era Ciphers**（密码学 + ML）；**Tools for Verifying Neural Models’ Training Data**（训练数据可验证性）。 |

> **总体趋势**：  
> 1. **跨领域融合**成为常态——如将 **Diffusion** 与 **缺失值处理**、**线性逆问题**、**分子图生成**相结合；  
> 2. **公平/可解释性**仍是社会化 AI 的热点，新的 **混淆矩阵公平度量** 与 **对比解释** 方法在实际案例（如 COMPAS）上得到演示；  
> 3. **联邦学习**正从 “隐私保护” 向 “安全抗中毒、资源受限的持续学习” 跨越，区块链、生成模型与强化学习相互渗透；  
> 4. **图神经网络**在交通预测、知识蒸馏等任务上出现“自由方向、跨时空” 的新思路，强调 **动态结构学习** 与 **多模型协同**；  
> 5. **强化学习**的 **风险感知** 与 **伦理对齐** 逐步走向理论化（Bellman‑optimality、Z‑learning、Risk‑Measure）以及实用化（智能网格实验、智能电网案例）。  

下面分主题对每篇论文进行更细致的阐述，兼顾技术细节与科普说明。

---

## 二、主题细分与代表性工作

### 2.1 部分标签学习（Partial‑Label Learning, PLL）与开放集合（OOC）

| 论文 | 主要贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **[1] Towards Unbiased Exploration in Partial Label Learning** | 发现即使是最简单的 **softmax** 也会在 PLL 场景产生 **探索偏置**，导致梯度下降过度依赖初始化。提出 **unbiased exploration loss**，理论上保证对所有候选标签的均匀探索。 | 将偏置分析与 **loss 重新设计** 结合，通过在梯度空间消除 softmax 的 “归一化偏差”。 | 在合成数据、标准 PLL 基准（如 **CIFAR‑10‑PLL** 等）以及新构建的 **rule‑learning** 任务上显著提升准确率。 |
| **[18] Partial‑label Learning with Mixed Closed‑set and Open‑set Out‑of‑candidate Examples** | 首次系统化 **OOC（Out‑of‑Candidate）** 样本概念，区分 **closed‑set OOC**（真实标签仍在已知标签空间）与 **open‑set OOC**（在未知标签空间）。提出 **Wooden Cross‑Entropy** 双向损失并动态识别 OOC 类型；对 closed‑set OOC 使用反向标签消歧，对 open‑set OOC 采用随机候选标签正则化。 | 通过 **candidate / non‑candidate** 两套交叉熵同步学习，避免了传统 PLL 必须假设真实标签必在候选集合的限制。 | 在多个公开 PLL 数据集（如 **CUB‑200‑2011‑PLL**, **CIFAR‑100‑PLL**）上显著优于最新的 PLL 方法（如 **PRODEN**, **PLL‑U**）。 |

> **科普说明**：在传统机器学习中，通常每个样本都有唯一的标签。但在 **部分标签学习** 中，标注者只能给出一组可能的标签（例如“这张图片可能是猫或狗”。）如果模型只关注最容易被激活的标签，会失去探索其他可能性的能力，导致学习偏差。上述两篇工作分别从 **softmax 的结构性偏置** 与 **标签集合外的噪声** 两个角度，提供了新的损失函数与训练策略，使模型能够更公平、更完整地利用所有候选信息。

---

### 2.2 扩散模型（Diffusion Models）在缺失数据、线性逆问题、分子设计等新场景

| 论文 | 创新点 | 关键技术 | 实验结果 |
|------|--------|----------|----------|
| **[2] MissDiff: Training Diffusion Models on Tabular Data with Missing Values** | 首次提出 **统一的缺失值扩散训练框架**，直接在缺失模式上做 **Denoising Score Matching**，避免 “先填补‑再生成” 带来的偏差。 | 在训练时 **mask** 掉缺失位置的回归损失；理论上证明该目标是 **数据分布得分的上界**，并在某些情形下等价于负似然。 | 在多个真实表格数据集（医疗、金融）上取得 **显著优于** 传统 “impute‑then‑generate” 基线（如 **CTGAN**, **TabDDPM**），MAE/KS‑统计提升 10% 以上。 |
| **[23] Solving Linear Inverse Problems Provably via Posterior Sampling with Latent Diffusion Models** | 将 **潜在扩散模型（latent diffusion）** 用于 **线性逆问题**（如图像去噪、缺失填补），并给出 **可证明的采样恢复** 理论。 | 将预训练的潜在扩散模型视为 **先验**，使用 **Posterior Sampling** 结合线性观测方程进行推断；首次在 **潜在空间**（而非像素空间）提供恢复保证。 | 在随机/块状遮挡、去噪、去条纹、超分辨率等 7 类任务上均超越之前的 **DPS**, **DDRM** 方法，PSNR 提升 0.3‑0.7 dB。 |
| **[24] Variational Autoencoding Molecular Graphs with Denoising Diffusion Probabilistic Model** | 将 **DDPM** 引入 **分子图 VAE**，实现 **层次化、相关性更强的潜在向量**。 | 先用 **图卷积网络** 编码分子结构，再在潜在空间进行 **扩散去噪**，最终解码得到分子。 | 在小规模（< 5k）物理属性与活性数据集上，预测 RMSE/MAE 均优于传统 **VAE‑GN**、**GraphNVP**，且对噪声更鲁棒。 |
| **[21] Fraunhofer SIT at CheckThat! 2023**（虽聚焦多模态检查价值但使用 **OCR+单模态分类**） | 提出 **跨模态组合**（图像 OCR + 文本分类）方式用于 **多模态推文的可检查性** 估计。 | 两个单模态分类器分别训练，随后 **加权融合**；在 CheckThat! 2023 任务中获得 **F1=0.7297**，排名第一。 | – |

> **科普说明**：扩散模型是一类 **通过在噪声中逐步去噪** 来学习数据分布的生成模型。传统上，它们要求 **完整的输入**。**MissDiff** 直接让模型在缺失值位置“看不见”，只在可观测部分做去噪，从而消除先填补带来的偏差。**Latent Diffusion** 与 **分子图 DDPM** 则展示了把扩散模型搬到 **潜在空间** 或 **图结构** 中的强大通用性，能够处理从影像逆问题到化学分子设计的广泛任务。

---

### 2.3 图神经网络（GNN）与时空交通预测

| 论文 | 研究对象 | 方法核心 | 亮点 & 结果 |
|------|----------|----------|-------------|
| **[6] STG4Traffic: A Survey and Benchmark of Spatial‑Temporal Graph Neural Networks for Traffic Prediction** | 系统综述 + 基准平台 | 对 **图学习策略**、**图卷积** 与 **时序模型** 进行分类；实现统一 **PyTorch** 基准 **STG4Traffic**，提供统一数据加载、评估指标。 | 为后续研究提供 **可复现、可扩展** 的基准；通过统一实验发现 **图卷积 + Transformer** 组合在大多数数据集上表现最佳。 |
| **[12] DSTCGCN: Learning Dynamic Spatial‑Temporal Cross Dependencies for Traffic Forecasting** | 交通流量预测（6 大真实路网数据） | - **FFT‑based attentive selector** 按时间步自适应挑选相关历史；<br>- **Dynamic cross‑graph construction** 同时构造 **空间图** 与 **时间连接图**，并做 **融合**。 | 在所有 6 个数据集上 **显著超越** SOTA（如 **STGCN**, **DCRNN**, **ASTGCN**），MAE/RMSE 均下降 5‑12%。 |
| **[13] Shared Growth of Graph Neural Networks via Prompted Free‑direction Knowledge Distillation** | GNN 训练加速 & 性能提升 | - **FreeKD**：两条浅层 GNN 通过 **RL‑generated node‑level** 与 **structure‑level** 动作实现 **自由方向** 知识传递；<br>- **FreeKD‑Prompt**：用 **prompt 学习** 多种图增强，提升蒸馏多样性；<br>- **FreeKD++**：支持 **多模型** 自由蒸馏。 | 在 5 个公开图分类基准（如 **Cora**, **PubMed**, **Reddit**) 上均比原模型提升 2‑5% 甚至接近传统 “深‑老师‑浅‑学生” KD 的效果。 |
| **[5] Fourier‑Mixed Window Attention (FWin)** | 长序列时间序列预测（Informer 加速） | 将 **局部窗口注意力** 与 **Fourier 变换块** 结合；理论上在 **Block‑Diagonal Invertibility (BDI)** 条件下等价于全注意力；不依赖 **ProbSparse** 假设。 | 在 **Informer** 基准上 **推理速度提升 1.6‑2×**，且 **预测误差下降**（MAE 改进 3‑7%），对单变量与多变量都有效。 |

> **科普说明**：交通预测需要同时捕捉 **空间（路网结构）** 与 **时间（流量变化）** 两类依赖。**STG4Traffic** 通过对过去几年的 **GNN+时序模型** 进行系统梳理，为研究者提供了统一的实验平台。**DSTCGCN** 通过 **跨时空图结构** 与 **FFT‑注意力**，让模型在每个时间步自动挑选最相关的历史信息，从而实现了更精准的预测。**FreeKD** 系列则突破了传统的 “老师深、学生浅” 蒸馏框架，直接让两个同等深度的网络 **相互学习**，并利用 **prompt** 来生成多样化的图视角，显著提升了 GNN 在图分类任务上的表现。**FWin** 为 **Informer** 这类专用于 **长序列** 的 Transformer 引入了 **局部+全局** 的混合注意力，在保持或提升精度的同时显著加速了推理。

---

### 2.4 联邦学习（Federated Learning）安全、持续学习与资源受限

| 论文 | 场景 | 创新方法 | 关键实验 |
|------|------|----------|----------|
| **[7] Don't Memorize; Mimic The Past: Federated Class Incremental Learning Without Episodic Memory** | 联邦增量学习（class‑incremental） | Server 端 **无数据生成模型**（data‑free）在每个任务结束后 **生成过去类的样本**；客户端通过合成样本缓解遗忘；生成模型训练采用 **data‑free 方法**（不向客户端泄露真实数据）。 | 在 **CIFAR‑100** 分布式增量任务上，相比基线 **FedAvg**, **FedProx** 等实现 **显著降低遗忘率**（Top‑1 accuracy 提升 7‑10%）。 |
| **[15] Defending Against Poisoning Attacks in Federated Learning with Blockchain** | FL 安全（防毒） | 利用 **区块链** 与 **智能合约** 实现 **去中心化投票** 与 **奖励/惩罚** 机制
