# 2025-01-31 · cs.LG · Part 1/1

> 论文数：126 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑01‑31  cs.LG（机器学习）日度研究动态报告  

**信息来源**：本日 arXiv **cs.LG** 类别共 126 篇最新预印本（标题 + 摘要）。  
**报告原则**：全部基于摘要原文，严禁捏造；专有名词、模型/数据集/算法名称均保留原英文；在保证真实性的前提下尽可能展开解释，以便非专业读者也能把握核心贡献。

---

## Ⅰ. 今日热点方向概览  

| 序号 | 主题 | 代表性关键词（模型/方法/数据集） | 涉及篇数（≈） |
|------|------|-----------------------------------|---------------|
| 1️⃣ | **物理驱动的连续动力系统建模** | Hamiltonian Neural Network、Neural SDE、Physics‑Informed Neural Networks (PINN)、Boltzmann Generators、温度退火、微分方程求解 | 7 |
| 2️⃣ | **模型可解释性与机制解释** | Sparse Autoencoders (SAE)、Transcoders、Mechanistic Interpretability、Unified Attribution、Feature/数据/组件归因、Neural Collapse | 9 |
| 3️⃣ | **强化学习、RLHF 与偏好学习** | Preference‑based RL、Posterior Sampling for Preference Learning (PSPL)、BRiTE、DP‑Policy Gradient、Reward‑aware Preference Optimization (RPO) | 8 |
| 4️⃣ | **大模型鲁棒性、推理计算与安全** | 推理时计算 (Inference‑time compute)、Adversarial Robustness、Worst‑case Robustness、随机平滑 (Randomized Smoothing)、LLM 程序优化、概念擦除 (Concept Erasure) | 9 |
| 5️⃣ | **高效微调 & 参数‑高效技术** | LoRA、Norm‑Bounded LoRA (NB‑LoRA)、Wanda / RIA 剪枝、Pivoting Factorization、Low‑rank ZO (TeZO)、Sparse‑GPT、RAG‑based 程序优化 | 12 |
| 6️⃣ | **联邦学习、隐私 & 差分隐私** | FedAvg（连续时间视角）、FedRTS（Thompson Sampling）、DP‑Policy Gradient、DP‑LLM 规模定律、Bi‑directional Compression (BICompFL) | 6 |
| 7️⃣ | **多任务 / 元学习 & 表示学习** | Meta‑learning 共享线性表示、Neural Collapse、低维度泛化边界、Task‑agnostic EHR 嵌入 (CAAT‑EHR) | 5 |
| 8️⃣ | **图神经网络与图学习** | Oversmoothing、Opinion Dynamics、Random Weights GNN、Behavior‑Inspired Message Passing (BIMP)、Graph‑based Operator Learning (RIGNO) | 5 |
| 9️⃣ | **自监督 / 表征学习新范式** | CDSSL（基于 HSIC）、非线性依赖、自监督线性/非线性、对比学习多标签 (Label Distribution) | 3 |
| 🔟 | **大模型训练与优化的理论/经验法则** | 学习率调度与凸优化界、学习率自动调节 (Learning‑rate Scaling)、Strassen Attention、Transformer 的梯度异质性、Neural‑Ada 统计件 | 5 |
| 📊 | **基准/评价方法与数据集** | CAR‑HACKING、TabFSBench、s‑OTDD、MOCOBO、CELEBI、TTC‑PFA | 7 |
| 🌐 | **跨学科/应用** | 医疗 EHR、CAN‑bus 安全、动态定价、激光材料加工、桥梁损伤检测、金融欺诈、蛋白质设计、树冠高度遥感 | 10 |

> **总体趋势**：① **“连续‑物理+机器学习”** 正在快速融合，提供可解释、保守能量/守恒的长期预测；② **可解释性** 从“稀疏自编码”向“跨组件统一归因”升级；③ **大模型安全** 侧重 **推理时计算** 与 **随机平滑** 两条路径；④ **高效微调** 通过 **低秩/稀疏/结构化** 手段在保持性能的同时大幅压缩算力与内存；⑤ **联邦学习** 正在从 **离散迭代** 向 **连续时间 / 双向压缩** 迁移，以适配资源受限的边缘设备。

---

## Ⅱ. 代表性工作深度拆解  

下面按上表热点方向，先给出共同特征的概括（如方法框架、实验设置），随后逐篇列出核心贡献、创新点与实验亮点。

### 1️⃣ 物理驱动的连续动力系统建模  

| # | 论文标题 | 核心贡献 & 方法 |
|---|----------|----------------|
| **[1]** | **Learning Hamiltonian Dynamics with Bayesian Data Assimilation** | - 提出 **Autoregressive Hamiltonian Neural Network (AHNN)**：在 Hamiltonian NN 基础上加入自回归误差项，以提升长序列预测。<br>- 使用 **Bayesian Data Assimilation** 在线融合实时测量，显著降低预测漂移。<br>- 实验在 **弹簧‑质量系统** 与 **受重力扰动的高椭圆轨道** 上验证，AUC‑ROC ≈ 0.999，展示长期稳健性。 |
| **[11]** | **Neural SDEs as a Unified Approach to Continuous‑Domain Sequence Modeling** | - 将时间序列视为 **连续随机过程**，用 **Neural Stochastic Differential Equation** 同时学习 drift 与 diffusion。<br>- 推导 **模拟‑free 训练**（无需生成路径），显著加速。<br>- 在机器人控制和生成式 AI 两大域均取得 SOTA，证明 **SDE** 可兼容高维、非线性序列。 |
| **[89]** | **Neural Implicit Solution Formula for Efficiently Solving Hamilton‑Jacobi Equations** | - 基于 **特征线 (characteristics)** 推导 **隐式解公式**，无需显式 Legendre 变换。<br>- 用深度网络学习该公式，得到 **mesh‑free** 高维求解器，最高支持 40 维。<br>- 对 **非凸 Hamiltonian** 仍保持高精度。 |
| **[46]** | **Temperature‑Annealed Boltzmann Generators** | - 逆 KL 目标在 **高温** 下训练 **Normalizing Flow**，避免模式坍塌。<br>- 引入 **重加权 (re‑weighting) 退火** 将分布逐步冷却至目标温度。<br>- 在三类分子系统上实现 **3×** 能量评估下降，同时捕获所有亚稳态。 |
| **[58]** | **FedRTS: Federated Robust Pruning via Combinatorial Thompson Sampling** | - 将 **Thompson Sampling** 融入 **动态稀疏剪枝**，在联邦环境中实现 **前瞻性、稳健的稀疏拓扑**。<br>- 在视觉和语言任务上在保持精度的同时降低通信。 |
| **[10]** | **Continuous‑Time Analysis of Federated Averaging** | - 将 **FedAvg** 的离散迭代映射为 **多元随机微分方程 (SDE)**，首次提供理论 **连续时间收敛** 证明。<br>- 给出 **正态近似** 条件，可用于分析泛化。 |
| **[65]** | **A Theoretical Framework for Overfitting in Energy‑Based Modeling** | - 通过 **随机矩阵理论** 分析 **配对能量模型** 的过拟合；提出 **早停准则** 与 **经验收缩**。 |

**共性**：所有工作均把**连续动力学**（微分方程、SDE、Hamiltonian）视为**学习目标的先验结构**，并通过 **神经网络参数化**（或流模型）来近似。大多数通过 **模拟‑free** 或 **高效数值** 方案克服传统求解的计算瓶颈，同时在 **物理守恒**、**长期预测误差** 上做出显著改进。

---

### 2️⃣ 模型可解释性与机制解释  

| # | 论文标题 | 核心贡献 |
|---|----------|----------|
| **[4]** | **Transcoders Beat Sparse Autoencoders for Interpretability** | - 将 **Transcoder**（从层输入到下游组件输出的映射）与 **Sparse Autoencoder (SAE)** 对比，发现 **特征更易解释**。<br>- 提出 **Skip Transcoder**：在结构中加入**仿射跳连**，降低重构误差但不损失解释性。 |
| **[15]** | **Towards Unified Attribution in Explainable AI, Data‑Centric AI, and Mechanistic Interpretability** | - 梳理 **特征归因 / 数据归因 / 组件归因** 三大类方法的共通技术（扰动、梯度、线性近似），提出 **统一视角**，帮助跨领域创新（如模型编辑、监管）。 |
| **[2]** | **Estimating the Probability of Sampling a Trained Neural Network at Random** | - 引入 **Local Volume**：在参数空间中以 **高斯/均匀度量** 估算“与锚点行为相似”网络的体积。<br>- 使用 **梯度信息的 Importance Sampling** 改进已有基准的下界。<br>- 实验证明 **过拟合网络** 的局部体积更小，支持 **“体积假设”**（好的泛化来源于更大体积的简单函数）。 |
| **[53]** | **Neural Collapse Beyond the Unconstrained Features Model** | - 在 **Mean‑Field** 三层网络中证明 **NC1**（类内方差消失）等价于 **极小经验损失 & 小梯度**，即 **梯度流** 推动了 **Neural Collapse**。 |
| **[31]** | **Meta‑learning of Shared Linear Representations beyond Well‑specified Linear Regression** | - 将 **低秩/聚类正则** 扩展至 **任意凸目标**，提供 **核矩阵浓度** 条件下的 **共享表示恢复** 理论。 |
| **[47]** | **Differentially Private Policy Gradient** | - 将 **信任域** 与 **DP 噪声** 结合，避免 DP 对 RL 收敛的破坏。 |
| **[71]** | **Rethinking Early Stopping: Refine, Then Calibrate** | - 将 **校准误差** 与 **区分误差** 进行 **变分分解**，提出 **先精炼后校准** 的两阶段训练策略，提升分类概率的可靠性。 |
| **[73]** | **RIGNO: A Graph‑based framework for robust and accurate operator learning for PDEs on arbitrary domains** | - **图神经网络** 端到端学习 **PDE 解算子**，实现 **域不变性** 与 **跨分辨率泛化**。 |
| **[54]** | **Relating Misfit to Gain in Weak‑to‑Strong Generalization Beyond the Squared Loss** | - 将 **Bregman 散度** 统一到 **弱‑强泛化** 框架，提供 **误差上界** 与 **最小化下界** 的匹配理论。 |

**共性**：  
- **局部体积**、**Neural Collapse** 等理论工作提供 **几何/统计视角** 来解释 **为何深网能泛化**。  
- **Transcoder / Skip Transcoder** 与 **SAE** 为 **特征层面可解释性** 提供新的 **稀疏化/重构** 方案。  
- **统一归因** 论文把 **解释对象** 的差异抽象为 **“对哪类变量做 perturbation”**，从而促进 **跨子社区的技术迁移**。  

---

### 3️⃣ 强化学习、RLHF 与偏好学习  

| # | 论文标题 | 核心贡献 |
|---|----------|----------|
| **[12]** | **Best Policy Learning from Trajectory Preference Feedback** | - 建立 **Posterior Sampling for Preference Learning (PSPL)**，受 **Top‑Two Thompson Sampling** 启发，保持 **后验分布** 同时进行 **纯探索**。<br>- 提供 **贝叶斯简单后悔上界**，首次在 **PbRL**（Preference‑based RL）中给出理论保证。 |
| **[5]** | **Transfer Learning for Nonparametric Contextual Dynamic Pricing** | - 在 **协变量转移 (covariate shift)** 条件下，引入 **TLDP** 算法，利用源域历史数据提升目标域动态定价。<br>- 给出 **最优 regret 上界** 与 **匹配的 minimax 下界**，首次在 **非参数上下文动态定价** 中实现 **最优性证据**。 |
| **[8]** | **BRiTE: Bootstrapping Reinforced Thinking Process to Enhance Language Model Reasoning** | - 通过 **图模型** 把 LLM 推理过程形式化为 **latent thinking process**；使用 **强化学习 + 奖励塑形** 生成高质量推理链。<br>- 证明 **收敛速率 1/T**，实验在数学与代码基准上显著提升。 |
| **[59]** | **Shaping Sparse Rewards in Reinforcement Learning: A Semi‑supervised Approach** | - 结合 **半监督学习** 与 **双熵数据增强**，在 **稀疏奖励** 环境中学习 **奖励函数**，实现 **奖励推断** 的显著提升（最高 2× 峰值分数）。 |
| **[57]** | **A Theoretical Justification for Asymmetric Actor‑Critic Algorithms** | - 对 **非对称（训练时可见额外状态信息）** 的 Actor‑Critic 给出 **有限时间收敛** 证明，说明 **critic** 能消除别名错误。 |
| **[60]** | **Decorrelated Soft Actor‑Critic for Efficient Deep Reinforcement Learning** | - 将 **在线去相关 (decorrelation)** 融入 **SAC**，在 **Atari‑100k** 基准上提升样本效率并把训练时间减少约 **50%**。 |
| **[69]** | **CELEBI: A Compressive‑Expressive Communication Framework for Compositional Representations** | - 在 **自监督通信游戏** 中引入 **Progressive Decoding** 与 **Final‑State Imitation**，实现 **高度可组合的离散语言**。 |
| **[36]** | **True Online TD‑Replan(λ) Achieving Planning through Replaying** | - 把 **经验回放** 与 **True‑online TD(λ)** 结合，实现 **可调密度的回放**，在随机行走与肌电控制任务上超越 Dyna 与传统 TD‑Replan。 |

**共性**：  
- 多篇工作聚焦 **偏好/人类反馈**（RLHF、PbRL）与 **稀疏奖励**，提出 **贝叶斯采样**、**强化学习奖励塑形**、甚至 **半监督** 的新框架，均提供 **理论收敛/后悔
