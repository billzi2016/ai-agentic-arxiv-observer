# 2025-10-06 · cs.LG · Part 1/1

> 论文数：109 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑10‑06  cs.LG 当日研究动态报告  

**总览**  
本日 cs.LG 版块共收录 **109 篇** 论文，覆盖 **信息论、强化学习、联邦学习、图神经网络、扩散模型、模型安全与对齐、可解释性、隐私保护、机器学习理论等** 多个前沿方向。整体来看，以下几类议题形成明显热点：

| 热点方向 | 现象与趋势 |
|---|---|
| **扩散模型的跨模态与跨任务扩展** | 包括 **PID‑Gaussian Flows、Wavelet‑NSRL、Latent‑Diffusion 推理、图信号扩散、Diffusion LLM 并行解码、Diffusion Regressor、Diffusion MCG Refiner** 等，展示扩散模型已从“生成图像”向 “信息分解、概率回归、图信号、时间序列、化学构象、文本推理” 等多模态任务渗透。 |
| **强化学习新范式** | **Performative RL（政策影响环境）**、**非平稳 RL（Wavelet‑NSRL）**、**测试时课程（TTC‑RL）**、**关注特定状态变量的技能发现（Focused Skill Discovery）**、**自洽的策略梯度提升（Action Gradient）** 等，凸显从传统单一 MDP 向 **动态环境、元学习、目标多样化** 的迁移。 |
| **图/几何学习深化** | 采用 **分数热核、Riemannian Diffusion、Sheaf Hypergraph、DeepJSCC 语义等化、Busemann 函数、Directional Sheaf Hypergraph、Graph‑Based Tabular DL** 等手段，探索 **非欧几里得结构、局部/全局信息融合、特征交互解释**。 |
| **可解释/安全/对齐的大语言模型** | **ACE、Tail‑Safe、Inoculation Prompting、Alignment Tipping Process、ARLAS、MADPO、DiPO、DiGPO、Margin‑Adaptive DPO** 等方法从 **上下文工程、风险敏感 RL、对齐滑坡、对抗 RL** 等角度提升 LLM 的可控性与可审计性。 |
| **联邦学习与隐私保护的鲁棒性** | **拜占庭客户端估计、DP‑HYPE、DP‑Adam‑AC、DP‑Sgd 噪声相关、分布式 ROC/PR、Power‑Transform‑Federated** 等，系统性地分析 **鲁棒聚合、差分隐私、通信效率、评价指标**。 |
| **训练/推理效率的结构性改进** | **Forking‑Sequences、Closed‑Form 最后一层、KVLinC、Adaptive Memory Momentum、Zero‑Order Frank‑Wolfe、Boomerang Distillation、MT‑DAO、Egalitarian Gradient Descent** 等，为 **大模型训练、推理加速、显存/算力瓶颈** 提供新思路。 |
| **不确定性量化与风险度量** | **HybridFlow、RegMix、EVaR‑BAI、Distortion‑Risk‑Optimization、Stochastic Approximation for DRM、Busemann‑Sliced‑Wasserstein、Credal Set Fixed‑Points** 等，围绕 **贝叶斯、分布鲁棒、风险价值、可信区间** 进行理论与实证推进。 |

下面按 **方向** 逐一展开，**先给出该方向的共性要点，再对每篇论文的核心贡献、方法与实验进行简要但完整的描述**。所有专有名词、模型、数据集均保持原文英文。

---

## 1️⃣ 部分信息分解 (Partial Information Decomposition, PID) 与信息论工具  

| 编号 | 论文标题 | 核心贡献 |
|---|---|---|
| **[1]** | *Partial Information Decomposition via Normalizing Flows in Latent Gaussian Distributions* | 提出 **Gaussian PID (GPID)**：当所有二元分布为多元高斯时，可将 PID 的优化问题转化为 **闭式高效求解**。通过 **梯度式算法** 与 **信息保持的 Normalizing Flow 编码** 把任意分布映射至配对高斯，解决了 **非高斯模态** 的 PID 估计难题。实验在合成数据和大规模多模态基准上，显著提升 **准确性** 与 **计算效率**（数十倍加速）。 |

**共性要点**：该工作把 **信息论的 PID 框架** 与 **流模型** 结合，提供 **端到端可微** 的信息分解工具，为后续多模态解释、特征选择奠定基础。

---

## 2️⃣ 动态环境下的强化学习  

| 编号 | 论文标题 | 方法亮点 |
|---|---|---|
| **[2]** | *Achieve Performatively Optimal Policy for Performative Reinforcement Learning* | 引入 **零阶 Frank‑Wolfe (0‑FW)**，在 **performative RL** 中直接逼近 **performatively optimal (PO)** 策略，而非仅稳态 (PS) 策略。首次给出 **多项式时间收敛** 的理论保证，并通过 **梯度支配性** 与 **值函数梯度有界化** 证明收敛。实验表明 0‑FW 超越所有已知基线。 |
| **[8]** | *Wavelet Predictive Representations for Non‑Stationary Reinforcement Learning* | 通过 **离散小波变换** 将任务表示映射到 **多尺度频域**，并设计 **Wavelet Temporal‑Difference (TD) 更新**，理论证明收敛性，并在 **高度非平稳 MDP 序列**（天气、交通）上显著提升样本效率。 |
| **[41]** | *Learning on the Job: Test‑Time Curricula for Targeted Reinforcement Learning* | 提出 **Test‑Time Curriculum (TTC‑RL)**：在推理阶段自动挑选 **最相关的历史经验** 形成 curricula，随后在线继续 RL 训练。对 **数学 AIME25** 与 **代码生成 CodeElo** 两大基准，实现 **1.8–2.1×** 的 pass@1 提升。 |
| **[53]** | *Focused Skill Discovery: Learning to Control Specific State Variables while Minimizing Side Effects* | 在 **skill discovery** 框架中加入 **状态变量聚焦约束**，通过 **遮蔽 / 目标变量正则化** 强制 skill 只影响指定维度，实验显示 **coverage 提升 3×，副作用显著降低**。 |
| **[86]** | *Adjusting the Output of Decision Transformer with Action Gradient* | 为 **Decision Transformer (DT)** 引入 **Action Gradient (AG)**：利用 **Q‑value 对动作的梯度** 直接调优 DT 的输出，兼容 **PG** 与 **token‑prediction** 两种信号，实验在多项离线 RL 基准上取得 **state‑of‑the‑art** 表现。 |

**共性要点**：这些工作共同探索 **环境因策略而变化**（performative、non‑stationary）或 **任务动态**（test‑time curricula、skill focus）时的 **样本效率、收敛性与安全性**。方法上融合 **零阶优化、频域表征、在线 curricula、梯度约束** 等新工具。

---

## 3️⃣ 联邦学习的鲁棒性、隐私与评估  

| 编号 | 论文标题 | 关键创新 |
|---|---|---|
| **[3]** | *Trade‑off in Estimating the Number of Byzantine Clients in Federated Learning* | 通过 **最坏情形误差界** 分析 **估计 Byzantine 客户数 `\hat{f}`** 对聚合器误差的影响，揭示 **低估导致任意坏表现**，而 **高估导致误差随 `\hat{f}/(n-f-\hat{f})` 单调上升**，提出 **根本性折中原则**。 |
| **[54]** | *DP‑HYPE: Distributed Differentially Private Hyperparameter Search* | 基于 **分布式投票** 与 **局部超参数评估** 实现 **客户端级别 DP** 超参数搜索，证明 **隐私预算不随超参数数量增长**，并在 **Flower 框架** 中实现，可在 **iid 与非 iid** 多场景下保持高效性。 |
| **[63]** | *Federated Computation of ROC and PR Curves* | 采用 **分布式差分隐私的分位数估计** 近似 **全局 ROC/PR 曲线**，给出 **面积误差 (AE) 上限**，在真实数据上实现 **低通信开销** 与 **强隐私**。 |
| **[100]** | *Correlating Cross‑Iteration Noise for DP‑SGD using Model Curvature* | 用 **模型曲率 (来自公共无标签数据)** 估计 **跨迭代噪声相关矩阵**，提升 **DP‑SGD** 的 **噪声抵消** 能力，实验在 CIFAR‑10/100、ImageNet 子集上显著提高精度。 |
| **[65]** | *Power Transform Revisited: Numerically Stable, and Federated* | 诊断 **Power Transform** 在高维数值运算中的不稳定根源，提出 **稳态实现与数值校正**；进一步扩展至 **联邦环境**，解决 **分布差异** 与 **通信噪声**。 |
| **[57]** | *Federated Self‑Supervised Learning for Automatic Modulation Classification under Non‑IID and Class‑Imbalanced Data* | 采用 **因果时延 CNN + Triplet‑Loss** 进行 **自监督特征学习**，再用 **每客户端 SVM** 微调；在 **非 IID、类不平衡 & 真实 over‑the‑air 数据** 上取得 **显著增益**。 |

**共性要点**：这些工作聚焦 **联邦学习的安全性、鲁棒性与评估**，从 **拜占庭鲁棒性理论界限**、**差分隐私高效搜索**、**分布式评价指标** 到 **噪声相关的隐私优化**，形成完整的 **理论‑实践闭环**。

---

## 4️⃣ 图结构学习、几何建模与图神经网络的进阶  

| 编号 | 论文标题 | 主要贡献 |
|---|---|---|
| **[4]** | *Fractional Heat Kernel for Semi‑Supervised Graph Learning with Small Training Sample Size* | 将 **分数阶热核** 引入 **标签传播 / 自训练**，通过 **Chebyshev 多项式逼近** 实现大图可计算；在 **少标签** 场景下显著提升 **GCN / GAT** 的 **全局扩散** 能力。 |
| **[10]** | *Toward a Unified Geometry Understanding: Riemannian Diffusion Framework for Graph Generation and Prediction* | 设计 **GeoMancer**：在 **Riemannian 流形** 上进行 **图扩散**，通过 **gyrokernel** 替代 **指数映射**，并实现 **流形约束的生成/预测**，实验在多种化学、社交图上优于 Euclidean 基线。 |
| **[12]** | *The Role of Feature Interactions in Graph‑based Tabular Deep Learning* | 用 **合成真值图** 系统评估 GTDL 中 **注意力 / GNN 边恢复** 能力，发现 **现有模型几乎随机恢复边**；进一步证明 **强制真图结构** 能提升 **预测精度**，提出 **交互‑优先建模** 的新指向。 |
| **[34]** | *Directional Sheaf Hypergraph Networks* | 将 **Cellular Sheaf** 理论推广至 **有向超图**，构造 **Complex‑valued Directed Sheaf Laplacian**，统一已有 **无向/有向图 Laplacian**；在 7 个真实数据集上提升 **2–20%** 正确率。 |
| **[29]** | *Semantic Channel Equalization Strategies for Deep Joint Source‑Channel Coding* | 研究 **DeepJSCC** 在 **多厂商异构 encoder‑decoder** 场景的 **语义噪声**，提出 **线性映射 / 轻量 NN / Parseval‑frame 零样本对齐** 三类 **语义均衡器**，在 AWGN 与衰落信道上实现 **30%** 重建提升。 |
| **[69]** | *Graph‑Aware
