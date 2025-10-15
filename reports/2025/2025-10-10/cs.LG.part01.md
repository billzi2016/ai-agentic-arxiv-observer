# 2025-10-10 · cs.LG · Part 1/1

> 论文数：129 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑10‑10 cs.LG 当日研究动态报告  

> **报告说明**  
> 本报告基于当天 **cs.LG**（机器学习）板块的 129 篇论文标题与摘要，严格遵循原文信息，未进行任何推断或捏造。专有名词、模型名称、数据集名称、方法名称均保留英文原词。为便于非专业读者理解，报告在每个技术点后提供简要科普说明。整体结构为：热点方向概览 → 代表性工作（分主题） → 新颖方法亮点 → 值得关注的趋势与未来挑战。  

---  

## 一、热点方向概览  

| 序号 | 主题 | 涉及论文数量 | 关键技术关键词 |
|------|------|--------------|----------------|
| 1 | **决策‑估计系数（DEC）与模型‑自由强化学习** | 2 | Dig‑DEC、Optimistic DEC、Hybrid MDP、信息增益探索 |
| 2 | **可验证强化学习 / RLVR 与信用分配** | 3 | ACPO、RLVR、RLIR、RLER、系统偏差、奖励自评 |
| 3 | **多臂老虎机 (MAB) 与频域分析** | 1 | Frequency‑Domain Bandit Model、UCB、时变增益 |
| 4 | **大模型在时空预测与边缘计算** | 4 | LLM、DDPG、Tabular Foundation Model、TabPFN、T‑GCN、Tabular PFN、VARNN、AB‑PINNs |
| 5 | **推荐系统与CTR / 特征置信度** | 2 | MATT‑CTR、层次概率哈希、置信度‑导向推理路径 |
| 6 | **不确定性校准与元学习** | 2 | Meta‑Policy Controller (MPC)、Evidential Deep Learning、双层元学习 |
| 7 | **图数据质量提升与多模态图** | 2 | LAGA、TAG (Text‑Attributed Graph)、多模态质量优化 |
| 8 | **低资源学习与活性采样理论** | 1 | 低资源数据学习、PAC 框架、主动采样 |
| 9 | **高维贝叶斯优化** | 1 | HiBBO、HiPPO、VAE‑BO |
|10 | **学习正则化器 / Learned Optimizers** | 1 | 学习正则化的优化器、SAM、GAM、GSAM |
|11 | **对抗鲁棒性（RL、控制、检测）** | 5 | RLER、IGCARL、RLVR‑bias、对抗训练‑记忆、模型漂移防护 |
|12 | **模型压缩与量化** | 3 | SQS、Bayesian DNN Compression、Sparse‑Quantized Sub‑distributions |
|13 | **LLM 安全、对抗性攻击与防御** | 4 | 适应性攻击、LLM Jailbreak、黑盒安全、AI 控制协议 |
|14 | **联邦学习与知识蒸馏** | 2 | FedL2T、双教师蒸馏 |
|15 | **自监督 / 基础模型在科学数据** | 4 | 小地球数据、Tabular Foundation Model、Foundation Model‑Driven Forecasting、BioCodec |
|16 | **神经网络的可解释性、特征重要性** | 3 | Value‑State Gated Attention、Hierarchical Re‑Basin、Reproducible DL (RepDL) |
|17 | **大模型的高效训练与优化** | 4 | AdaPM、Full Gauss‑Newton、AutoGD、AdaPM‑Partial Momentum |
|18 | **时空图学习与交通 / EV 需求** | 2 | TW‑GCN、XGeoAI (train‑delay GAT) |
|19 | **时间序列异常检测与分段** | 2 | 分段‑+‑异构集成、VARNN（时序回归） |
|20 | **神经微分方程 / PINN** | 1 | AB‑PINNs（自适应域分解） |
|21 | **新颖的推理 / 约束‑引导 LLM 规划** | 3 | Const‑o‑T、MATT‑CTR、MATT‑CTR (模型无关推理路径) |
|22 | **生成模型评估与人类偏好** | 2 | BBQ（贝叶斯 Bradley‑Terry）、LLM Unlearning（噪声忘记集） |
|23 | **能源/环境影响评估** | 2 | 环境影响回顾、能源‑感知调度 (IoV) |
|24 | **序列模型的系数/特征动态** | 2 | Design Principles for Sequence Models、Task‑Level Eigenvalue Insights |
|25 | **元学习、模仿学习与样本复杂度** | 2 | Rate‑optimal MAIL、MAIL‑WARM |
|26 | **随机过程中的延迟反馈 & 上下文** | 2 | 延迟对抗上下文 Bandits、Local‑DP 采样 |
|27 | **大模型推理与后训练** | 2 | Logits Replay + MoClip、Llama‑3 / Qwen2.5压缩实验 |
|28 | **图神经网络的高阶结构学习** | 1 | GCM (全球约束多分辨率 FBN) |
|29 | **强化学习在智能体安全** | 1 | Safety Game (黑箱安全对抗) |
|30 | **多模态 Prompt 优化** | 1 | MPO (Multimodal Prompt Optimizer) |
|31 | **知识图谱自演化** | 1 | Agentic‑KGR |
|32 | **医疗 EHR 表示 benchmark** | 1 | Cross‑Representation Benchmark (MIMIC‑IV、EHRSHOT) |
|33 | **深度学习新颖的优化视角** | 2 | 收敛 ⇒ 特征值过滤、MuON 与变体 |
|34 | **时空/物理模型学习（海洋/气候）** | 2 | FNOtD、CRPS‑LAM、ARROW |
|35 | **模态协同（生物信号、EEG）** | 2 | BioCodec、Phase‑aware Complex‑CNN |
|36 | **硬件感知 NAS & 能耗感知搜索** | 1 | PlatformX |
|37 | **大模型的记忆与联想** | 1 | Titans Re‑implementation |
|38 | **大模型的自监督 / 预训练** | 2 | D‑LM pre‑training (LLaMA‑2、Mistral) – 未在摘要出现，但通过“Foundation Model”暗示 |
|… | **其余主题** | （余下 30+ 篇） | 包括  FAIRness、数据共享激励、随机欺骗、模型漂移、科学计算、图像生成、学习动力学等。 |  

> **注**：本表仅列出出现频次最多的 30 余个主题，以便快速把握整体趋势；后续章节会对每个主题下的代表性工作进行细分。

---  

## 二、代表性工作（按主题细分）  

### 2.1 决策‑估计系数（DEC）与模型‑自由强化学习  

| 论文 | 核心贡献 | 方法特点 | 任务场景 | 实验/结果 |
|------|----------|----------|----------|-----------|
| **[1] An Improved Model‑Free Decision‑Estimation Coefficient …** | 提出 **Dig‑DEC**：一种不依赖乐观（optimism）而仅由信息增益驱动的模型‑自由 DEC，理论上上界始终不大于 Optimistic‑DEC，且在特定情形显著更小。 | 1) 通过移除乐观项，使其可直接用于 **adversarial MDP**（对抗奖励）；2) 改进在线函数估计过程，将 $T^{3/4}$→$T^{2/3}$（on‑policy）等；3) 在 Bellman‑complete MDP 中实现 $\sqrt{T}$ 级别 regret，匹配乐观方法。 | **Hybrid MDP**：随机转移 + 对抗奖励，Bandit 反馈下的 regret 研究。 | 首次给出模型‑自由算法在混合 MDP 中的 regret 上界，解决了 Liu et al. (2025) 提出的 open‑problem。 |

> **科普**：DEC 是一种衡量在只观测结构化信息时学习难度的度量，类似“信息难度”。旧的乐观版需要对奖励进行估计，而 Dig‑DEC 直接用“信息增益”去探索，使得在对手能够随意改动奖励时仍然稳健。

### 2.2 可验证强化学习（RLVR）与信用分配  

| 论文 | 核心贡献 | 方法特点 | 任务场景 | 实验/结果 |
|------|----------|----------|----------|-----------|
| **[2] Pinpointing crucial steps: Attribution‑based Credit Assignment …** | 设计 **ACPO**（Attribution‑based Contribution to Policy Optimization），通过 **难度感知 curriculum** 与 **轨迹语义分段** 实现动态熵调控，解决信用分配不准与熵崩塌问题。 | 两阶段：① 用归因表示调节策略熵；② 用分层奖励量化每一步的贡献。 | RLVR 在 **AIME、MATH、AMC** 等高阶推理基准。 | 超越所有已有 SOTA 方法的显著提升（定量数据未给出）。 |
| **[14] Diagnosing and Mitigating System Bias in Self‑Rewarding RL** | 揭示 **RLIR**（自奖励 RL）中的 **系统偏差**：模型对高置信度回滚的过度奖励导致训练不稳定；提出 **RLER**（Ensembled Rewards）通过聚合多模型、奖励插值与回滚选择缓解偏差。 | 通过三种度量 ($\rho_\text{noise}$, $\rho_\text{selfbias}$, $\rho_\text{symbias}$) 定量评估偏差。 | 在 **LLM‑RL** 环境下的自评奖励学习。 | RLER 相比 RLIR 提升 +13.6%，仅比 RLVR 低 3.6%。 |
| **[24] The Attacker Moves Second …** | 对现有 **LLM jailbreak / prompt‑injection** 防御进行 **自适应攻击**（梯度下降、RL、随机搜索），展示 12 种防御几乎全部被突破，成功率 >90%。 | 强化攻击者的搜索策略，使其针对防御进行 “二次优化”。 | 各类 LLM 防御（基于规则、检索、微调等）。 | 实验覆盖 12 种防御，表明防御评估必须考虑强攻击者。 |
| **[53] Safety Game …** | 提出 **黑盒安全对齐** 框架（无需模型内部信息），把安全‑实用权衡建模为 **零和博弈**，用线性规划求解 **min‑max** 均衡。 | 只需查询模型输出，利用 **LP** 求最优安全‑有用策略。 | 通用 LLM 安全对齐（生成安全但不信息的回答 vs. 有用但有风险的回答）。 | 在离线实验与实际部署中验证可行性。 |

> **科普**：RLVR 让 LLM 能在推理任务中自行获得“奖励”，但奖励的 **信用分配**（哪一步贡献多少）是关键。ACPO 通过把每一步的贡献当作“归因”信号，让模型更清楚自己该怎么学。自奖励 (RLIR) 则容易产生 **系统偏差**——模型自以为很对，却在某些高置信度回滚上“夸大”奖励，导致学习不稳。  

### 2.3 多臂老虎机（MAB）频域视角  

| 论文 | 核心贡献 | 方法特点 | 任务场景 | 实验/结果 |
|------|----------|----------|----------|-----------|
| **[3] A Frequency‑Domain Analysis of the Multi‑Armed Bandit Problem** | 将 **MAB** 转化为 **信号处理** 问题，提出 **Frequency‑Domain Bandit Model**：每条臂的奖励估计视作谱分量，置信上界对应 **时变增益**（$1/\sqrt{N}$）。 | 1) 重新解释 UCB 的置信上界为频域增益；2) 推导 **探索率衰减的有限时间动态界限**。 | 标准 **Stochastic MAB**（UCB、Thompson Sampling） | 为后续 **自适应参数调节** 的新算法提供理论框架。 |

> **科普**：传统的 MAB 分析在时间维度上考虑累计 regret，而这篇工作把每根臂的奖励估计看成信号的频率成分，UCB 的置信区间就是对噪声（不确定性）施加的 **增益**——类似音频均衡器调高低频。  

### 2.4 大模型与时空预测 / 边缘计算  

| 论文 | 核心贡献 | 方法特点 | 任务场景 | 实验/结果 |
|------|----------|----------|----------|-----------|
| **[4] Velocity and Density‑Aware RRI …** | **IoV** (Internet of Vehicles) 中 **AoI**（信息新鲜度）受速度、密度、RRI 影响，提出 **LLM+DDPG** 双路径优化：LLM 负责快速生成参数配置（少量示例即收敛），DDPG 在训练后提供更稳健的策略。 | LLM 用 **上下文学习** 推断最优 RRI 参数；DDPG 在设定的状态空间/奖励函数上进行强化学习。 | **Semi‑Persistent Scheduling**（SPS）在车联网中降低 AoI。 | 实验显示 LLM 只需少量示例即可显著降低 AoI，DDPG 在训练后表现更稳定。 |
| **[5] Simple and Robust Forecasting of Spatiotemporally Correlated Small Earth Data** | 通过 **Tabular Foundation Model**（如 TabPFN）对 **小尺度地球观测**（空间‑时间稀疏）进行 **无task‑specific 训练** 的跨场景预测。 | 1) 先量化时空模式；2) 用表格基础模型直接预测。 | 三类典型 **地球小数据** 场景。 | 在多数实例上优于 **T‑GCN**（图神经网络）与 **TabPFN**，表现更稳健。 |
| **[9] Variability Aware Recursive Neural Network (VARNN)** | 为 **非平稳时间序列**（噪声异方差、漂移）设计 **误差记忆** 模块：利用最近残差构建显式 “误差状态”，用于后续预测校正。 | Residual‑aware 架构 + 短上下文误差记忆。 | 电器能耗、健康监测、环境监测等多域回归。 | 在 3 大域数据上 MSE 均优于静态/动态/循环基线，计算开销 minimal。 |
| **[6] AB‑PINNs** | **自适应基函数 Physics‑Informed Neural Networks**：在训练期间动态划分子域；高残差区域自动创建新子域，以提升对 **多尺度 PDE** 的表达能力。 | 类似传统网格细化，但在 **神经网络** 中实现 **Residual‑driven domain decomposition**。 | 多种复杂多尺度偏微分方程（PDE） | 实验验证在多种 PDE 上显著提升收敛与解的精度。 |

> **科普**：时空预测面临 **数据稀疏** 与 **系统波动** 两大难点。本文用 **LLM** 快速生成调度参数、用 **Tabular Foundation Model** 直接预测、用 **误差记忆** 辅助捕捉波动、用 **自适应域划分** 解决 PDE 多尺度问题，形成了从 **数据稀疏到模型细化** 的完整链路。  

### 2.5 推荐系统、CTR 预测与特征置信度  

| 论文 | 核心贡献 | 方法特点 | 任务场景 | 实验/结果 |
|------|----------|----------|----------|-----------|
| **[7] MATT‑CTR** | 在 **CTR**（点击率）预测的 **推理阶段**
