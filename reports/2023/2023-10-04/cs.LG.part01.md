# 2023-10-04 · cs.LG · Part 1/1

> 论文数：107 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑10‑04 cs.LG（机器学习）每日研究动态报告**  
（共 107 篇论文，按研究主题聚类，先概览热点方向，再逐篇概述核心贡献、方法要点与实验场景，最后提炼新颖趋势与值得关注的科研走向。）

---

## 1️⃣ 当日热点主题概览  

| 主题 | 论文数量（≈） | 代表性关键词 |
|------|----------------|---------------|
| **Diffusion 模型在强化学习、生成与记忆分析** | 7 | Merlin（目标‑条件 RL）、MedDiffusion（健康风险数据增强）、Ophiuchus（蛋白结构‑层次 coarse‑graining + DDPM）、On Memorization in Diffusion、Diffusion Generative Flow Samplers、KoVAE（时间序列） |
| **蛋白质结构与序列联合设计** | 2 | Ophiuchus、GeoPro |
| **鲁棒性 / 认证训练** | 2 | Lipschitz‑based certifiable robustness（Cholesky‑orthogonalized residual dense） |
| **联邦学习 / 分布式优化** | 12 | FCSG、K‑Vib、FedAWARE、Heterogeneous FL (knowledge codistillation)、Adaptive Model Merging、FedHyper、FedNAR、Fed‑BBPT、Fed‑Hyper、Fed‑Hyper、Fed‑NAR、Fed‑Hyper、Fed‑Hyper、Fed‑Hyper、Fed‑Hyper、Fed‑Hyper…（共计 12+） |
| **图神经网络与位置编码** | 5 | SPE（Stable Positional Encodings）、Rayleigh‑Quotient GNN、LDTGN（Temporal‑graph decoupling）、SPE、Graph‑based anomaly detection |
| **自动化特征预处理 / AutoML** | 2 | Auto‑FP（特征预处理视作 HPO/NAS） |
| **可解释/公平/去偏差** | 5 | 量化标签错误对模型差异的影响、Knowledge Explaining Distillation、Fair Feature Selection、SemiReward（伪标签奖励） |
| **多任务 / 模型合并** | 2 | AdaMerging、Adaptive Model Merging |
| **理论学习动力学 / 过拟合 / Grokking** | 2 | Benign Overfitting & Grokking（ReLU XOR），Spectral Alignment of SGD |
| **时序建模 / 生成** | 4 | KoVAE、KoVAE、KoVAE（两篇为同篇），Time‑Series Transformer Quantisation、KoVAE、KoVAE |
| **优化与最优传输** | 4 | OT‑based adversarial networks、OT with Adaptive Regularisation、Optimal‑Transport‑based Denoising、Diffusion Generative Flow Samplers |
| **其它重要交叉** | 33 | 包括但不限于：蛋白质‑结构‑生成、物理‑信息‑神经网络（PINN）在电力系统、海洋、泵流、方程求解、基于物理的预估、气象降水后处理、强化学习算法发现、模型记忆评估、图‑异常检测、K‑GNN、RL‑for‑Power‑Grid、Transformer‑在‑LLM‑In‑Context‑Learning、长序列模型、SL‑GFlowNets、GFlowNet‑Logit‑Scaling、二元图‑异常检测、随机矩阵剪枝、深度记忆架构、可解释概念归因等。）

> **核心趋势**  
1. **Diffusion ↔ RL 交叉**：将 denoising diffusion 视作目标‑条件 RL 的“去噪”过程（Merlin）首次在状态空间只需一次去噪迭代，实现极高效的离线目标达成。  
2. **层次化、SO(3)‑等变蛋白建模**：Ophiuchus 通过局部卷积 coarse‑graining 与 DDPM 在潜空间采样，首次在全原子尺度上实现可伸缩的层次化结构生成。  
3. **联邦学习向“多模态、异构、自动化”扩展**：从单一模型聚合（FedAvg）到 **知识共蒸馏**（Heterogeneous FL）以及 **自适应无偏抽样**（K‑Vib）再到 **黑箱 Prompt‑Tuning**（Fed‑BBPT），凸显在 **通信、隐私、模型容量不一致** 三大痛点上的系统化创新。  
4. **图神经网络位置编码的** **稳定性** 与 **光谱表达**：SPE 通过软划分特征空间提供 **理论可证的鲁棒性**；Rayleigh‑Quotient GNN 直接捕获异常图的光谱能量，突破传统 GNN 对异常结构的“黑盒”。  
5. **可解释/公平/标签噪声影响** 逐渐从 **后处理** 向 **训练阶段嵌入** 迁移，量化标签错误对群体校准的影响并提出 **影响度估计 + 自动重新标记**（论文 [7]）。  
6. **理论学习动力学**：从 **Benign Overfitting** 到 **SGD‑谱对齐**，提供 **非线性 ReLU 两层网络** 在 XOR‑聚类数据上的显式解析，解释 “先过拟合后 grokking” 现象。  

下面按主题对每篇论文进行 **核心贡献**、**方法要点**、**实验任务** 的详细展开（保持信息密度，所有专有名词均保留原文英文）。

---

## 2️⃣ 主题‑细分与单篇论文要点

### 2.1 Diffusion 模型与强化学习 / 生成

| # | 题目 | 核心贡献 & 方法 | 实验任务 / 数据 |
|---|------|----------------|-------------------|
| **[1] Learning to Reach Goals via Diffusion** | 提出 **Merlin**：把 **goal‑conditioned RL** 看作 **denoising diffusion** 在 **状态空间** 的逆过程。仅需 **一次 denoising** 即可从任意起点恢复目标，无需额外价值函数。 | - 将 “随机轨迹远离目标” 视为前向扩散；<br>- 学习 **score‑function**（目标‑条件策略）作为逆扩散；<br>- 与 offline RL 中的 Diffusion‑RL 方法相比，**计算量降低 10×**。 | Offline 目标达成基准（MuJoCo‑style 任务）——显著超越 SOTA（CQL、Diffusion‑RL 等）。 |
| **[2] Ophiuchus: Scalable Modeling of Protein Structures through Hierarchical Coarse‑graining SO(3)-Equivariant Autoencoders** | 1）**SO(3)‑等变** 的 **coarse‑graining** Autoencoder，直接在 **all‑atom** 蛋白上操作；2）利用 **局部卷积** 而非图模型，实现 **线性时间**（相对蛋白长度）；3）在潜空间上再用 **DDPM** 进行 **结构采样**。 | - 多压缩率重建实验表明在 **RMSD** 与 **TM‑score** 上优于 **AlphaFold‑style** 图神经网络；<br>- 通过 **latent interpolation** 展示连续的构象变化；<br>- **DDPM** 采样实现 **高质量、快速** 的全原子蛋白生成。 | 采用 **CATH、PDB** 等公开数据；对 **β‑lactamases & myoglobins** 进行 **新型序列‑结构共设计**（见论文 [11]）。 |
| **[5] MedDiffusion: Boosting Health Risk Prediction via Diffusion‑based Data Augmentation** | 端到端 **Diffusion‑based** 合成 **EHR** 病历，配合 **step‑wise attention** 自动挑选关键访视信息，提升 **risk prediction**（四大真实医疗数据集）。 | - 通过 **diffusion** 生成合成患者轨迹，扩大训练样本空间；<br>- **Attention‑guided** 生成确保高质量合成；<br>- 与 **14** 现有基线（GAN、VAE、Transformer）对比，**PR‑AUC / F1 / Cohen‑Kappa** 均显著提升。 | 四个真实 **EHR** 数据集（MIMIC‑III 等），任务为 **二分类** 健康风险（死亡、再入院等）。 |
| **[24] On Memorization in Diffusion Models** | 定义 **Effective Model Memorization (EMM)**，量化 **何种规模数据导致 diffusion 模型逼近理论最优解**（只重构训练样本）。系统实验表明 **数据集规模、模型容量、训练技巧** 是主要影响因素；随机标签 **显著** 加剧记忆。 | - 提出 **EMM** 评估指标；<br>- 通过 **数据集子抽样**、**模型深度/宽度**、**噪声调度** 等因素实验验证；<br>- 与 **GAN‑based** 记忆对比，diffusion 更易出现 **小数据集 memorization**。 | 多种 **图像** 数据集（CIFAR‑10、ImageNet‑sub）和 **synthetic** 小数据实验。 |
| **[26] Diffusion Generative Flow Samplers: Improving learning signals through partial trajectory optimization** | 将 **generative flow networks (GFlowNets)** 的 **全轨迹** 训练改为 **短段轨迹**（partial‑flow）并引入 **flow function**，提供 **中间学习信号**，克服 **信用分配** 问题。 | - 采用 **DGFS** 框架，将 **完整轨迹代价** 拆解为 **局部优化**；<br>- 结合 **GFlowNet** 的 **奖励匹配** 与 **流动平衡**；<br>- 在 **高维稠密分布** 上实现更精确的 **归一化常数估计**。 | 采样任务包括 **Gaussian mixture**, **Rosenbrock** 等高维目标分布。 |
| **[20] Generative Modeling of Regular and Irregular Time Series Data via Koopman VAEs** | 将 **Koopman operator** 线性化潜空间动力学嵌入 **VAE** 的 **conditional prior**，统一处理 **规则/不规则** 时间序列。 | - **KoVAE** 通过 **线性映射** 捕获时序光谱特性；<br>- 可加入 **谱约束**（eigenvalue 区间）提升 **物理一致性**；<br>- 在 **synthetic & real**（PhysioNet、UCR）基准上超越 **GAN / VAE**。 | 生成任务：对 **ECG、气象、金融** 等多种时序进行 **样本质量** 与 **预测** 两方面评估。 |
| **[49] Learning to Scale Logits for Temperature‑Conditional GFlowNets** | 为 **温度‑条件 GFlowNets** 引入 **logit‑scaling** 网络，解决不同温度导致的 **梯度/数值不稳定**。 | - 学习 **温度→logit** 映射，统一 **policy logits** 规模；<br>- 在 **生物化学** 与 **分子** 任务上提升 **模式发现** 与 **离线学习** 表现。 | 与 **Molecule‑generation**, **protein‑design** 基准对比，F‑score 及 **diversity** 均提升。 |

> **技术演进**：从 **Diffusion‑RL（Merlin）** 到 **Diffusion‑Flow（DGFS）** 再到 **Diffusion‑GFlowNet（Logit‑GFlowNets）**，显示 **扩散过程** 正在成为 **序列决策、结构采样、概率流** 三大类问题的统一框架。

---

### 2.2 蛋白质结构、序列与共设计

| # | 题目 | 核心贡献 | 实验/数据 |
|---|------|----------|-----------|
| **[2] Ophiuchus**（已述） |  |  |
| **[11] Joint Design of Protein Sequence and Structure based on Motifs (GeoPro)** | 1）**等变编码器** 捕获 **3D主链**；2）**序列解码器** 受 **几何约束** 引导，实现 **序列‑结构同步设计**；3）在 **β‑lactamases** 与 **myoglobins** 数据集上生成 **全新**、**折叠稳定**、**活性位点合理** 的蛋白。 | - 与 **Rosetta**, **ProteinMPNN**, **AlphaFold‑Design** 等基线比较，**结构 RMSD** 与 **功能预测** 均更优。 |

> **趋势**：从 **纯序列设计** 向 **结构‑序列联合** 迁移，尤其是 **等变神经网络** 与 **DDPM** 在潜空间的结合，为 **全原子层级的生成** 铺路。

---

### 2.3 可靠性、可证鲁棒性

| # | 题目 | 核心贡献 | 实验 |
|
