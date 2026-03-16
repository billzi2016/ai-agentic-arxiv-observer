# 2026-03-12 · cs.LG · Part 1/1

> 论文数：97 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑12 cs.LG 研究动态报告  
**类别**：机器学习（cs.LG） **篇目**：97 篇 **来源**：arXiv（第 1 页 / 共 97 篇）

---

## Ⅰ. 本日热点方向概览  

| 编号 | 主题 | 关键技术/模型 | 主要任务/应用 | 代表性论文 |
|------|------|----------------|----------------|-----------|
| 1 | **连续强化学习 / 稳定 RL** | 模型‑基 ARROW、DreamerV3、记忆‑高效 replay、Hybrid‑Energy‑Aware Reward Shaping、Entropy‑Preserving RL、Cross‑Domain RL、Minimax DDPG、RL Curriculum (Thermodynamics) 、Maximum‑Entropy Exploration (EVE) | Atari / Procgen / 机器人控制 / 车道规划 / 多任务 RL | 【1】ARROW、【19】H‑EARS、【25】Entropy‑Preserving RL、【55】Q‑Avatar、【57】MMDDPG、【72】Thermo‑RL Curriculum、【73】EVE |
| 2 | **几何‑驱动表征学习** | Finsler 流形学习、Partial RoPE、RevIN、Neuromodulated Constrained AutoEncoder (NcAE)、可辨识性理论、Separable Neural Architecture (SNA)、MDL‑驱动几何优化、Voronoi‑PC、拓扑 DeepONet、单位矩阵乘积态（MPS） | 高维嵌入、时间序列、图结构、生成模型、密集表示 | 【2】Finsler‑Manifold、【21】Partial RoPE、【35】RevIN、【24】NcAE、【45】统计/结构可辨识、【66】SNA、【70】MDL‑Drive、【44】Voronoi‑PC、【46】Topological DeepONet、【50】Unitary MPS |
| 3 | **图神经网络 & 时序点过程** | NEXTPP、Effective‑Resistance Rewiring (ERR)、GraphRAG & KEPo、Mixed‑Synthetic Nearest Neighbors (MSNN) | 事件序列预测、长程依赖、知识检索安全、因果矩阵补全 | 【6】NEXTPP、【43】ERR、【12】KEPo、【42】MSNN |
| 4 | **大模型（LLM）体系结构与系统** | KV‑Cache 压缩（LongFlow）、Partial RoPE、LoRA‑Seq FT、LLM‑驱动推荐（FlexRec、AutoScout、AutoKernelBench、MoKA）、LLM 代码生成（MobileKernelBench） | 生成式推理、对话/推荐、代码生成、模型部署 | 【14】LongFlow、【21】Partial RoPE、【23】Seq‑FT+LoRA、【36】FlexRec、【20】AutoScout、【40】MobileKernelBench、【56】LLM‑NAS |
| 5 | **因果推断 & 反因果学习** | 多任务反因果学习 (MTAC)、因果自动编码 (CAETC)、多处理因果平衡 (CausalEGM)、PFN 频率一致性、Gaussian Generative Model (pFedGM) | 城市事件重建、时间序列因果、跨域治疗效应、联邦推荐 | 【16】MTAC、【17】CAETC、【37】CausalEGM、【51】PFN‑Consistency、【22】pFedGM |
| 6 | **无监督组合优化** | UniHetCO（统一异构图表示） | 最大 Clique/Independent Set、约束二次规划 | 【5】UniHetCO |
| 7 | **生成模型的记忆‑泛化分析** | Model‑Collapse 理论、Diffusion Memorization, Rectified Flow, Sinkhorn‑Drifting, Curriculum Sampling for Flow‑Matching | 大语言模型、扩散模型、Flow‑Matching 生成 | 【30】Model‑Collapse, 【90】Diffusion Memory, 【91】Rectified Flow, 【77】Sinkhorn‑Drifting, 【87】Curriculum Sampling |
| 8 | **跨模态与科学 AI** | 多模态融合 (ConvNeXt + PointNet++)、4D 分子轨迹‑LLM (Chem4DLLM)、Phytolith AI (Sorometry) | 计量古生态、化学动力学、考古图像分析 | 【9】Sorometry、【39】Chem4DLLM |
| 9 | **隐私‑安全 & 攻击防御** | Knowledge‑Evolution Poison (KEPo)、SpectralGuard (SSM 防御)、Calibrated分类 (Platt/Isotonic) 、Zero‑shot表格注释 (ZTab) | 生成式模型安全、对抗攻击、表格语义标注 | 【12】KEPo、【79】SpectralGuard、【27】Calibration‑Multiplicity、【4】ZTab |
| 10| **联邦学习 & 分布式系统** | FedRecGEL（Sharpness‑Aware Minimal），pFedGM、AutoScout、AutoKernelBench、LongFlow | 隐私保护推荐、系统配置搜索 | 【13】FedRecGEL、【22】pFedGM、【20】AutoScout |
| 11| **自监督 / 表征学习新范式** | 稳定神经统计依赖估计（autoencoder）、对称群发现、可分离网络、离子流形、信息论正则化 | 自动编码器特征分析、可辨识性、对称性学习 | 【3】Neural Dependence Estimator、【31】Symmetry Group Discovery、【66】SNA、【45】Near‑Identifiability |
| 12| **应用领域深度学习** | 网络‑时序预测（GAT、LLM）、交通‑网格预测（NeST‑S6）、结构动力学元模型（Flowcean、MPNN‑LSTM） | 网络流量、交通、结构安全、工业软传感 | 【8】Network‑Temporal GAT/LLM、【76】NeST‑S6、【48】MPNN‑LSTM、【49】Flowcean |
| 13| **机器学习理论** | On‑Average 稳定性（PSGD）、Best‑of‑Both‑Worlds FTPL、Sharpness‑Aware Min, **等** | 统计学习理论、对抗优化、在线学习 | 【47】On‑Average Stability、【29】FTPL‑Best‑of‑Both‑Worlds、【35】RevIN‑analysis |
| 14| **其他创新** | Protein‑Edit‑Flow (EvoFlows)、化学反应网络学习、神经‑LoRA、GPrune‑LLM、Budget‑Sensitive Discovery Score、等 | 蛋白质工程、化学反应、参数压缩、科学发现评价 | 【26】EvoFlows、【53】CRN‑vs‑SNN、【78】NeuroLoRA、【89】GPrune‑LLM、【75】BSDS |

> **注**：本报告严格依据摘要原文，不做任何未出现信息的推断或夸大。

---

## Ⅱ. 代表性工作深度剖析  

### 1. 连续强化学习（Continual RL）

| 论文 | 关键贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **ARROW** (【1】) | 首次将 **模型‑基** 连续 RL 与 **分布匹配 replay** 相结合；采用双缓冲（短期+长期）实现任务多样性保持；在 **Atari**（无共享结构）与 **Procgen CoinRun**（共享结构）两大基准上显著降低遗忘度。 | 基于 **DreamerV3** 的世界模型 + **distribution‑matching replay**，与常规 FIFO 缓冲区别在于长期缓冲的智能抽样。 | 与同等规模的 model‑free / model‑based baselines 对比，忘记率降低 30%+，前向迁移保持可比。 |
| **Simple Recipe Works** (【23】) | 大规模 **Vision‑Language‑Action**（VLA）模型在 **连续 RL** 场景下，仅使用 **Seq‑FT + LoRA**（低秩适配）即可实现 **几乎无遗忘**，并保持强 zero‑shot 能力。 | 通过 **LoRA** 让大模型适配性强、参数更新小；与多种复杂 CRL 方法对比，表现更稳健。 | 在 3 种 VLA 模型（如 **Flamingo‑VLA**）和 5 个终身 RL 基准上，以 **NLP‑RL** 任务指标（成功率、累计奖励）领先或持平。 |
| **Hybrid Energy‑Aware Reward Shaping (H‑EARS)** (【19】) | 将 **潜在‑基奖励塑形** 与 **能量约束正则化** 结合，实现 **线性 O(n)** 复杂度的 **能量感知** 调整；提供 **收敛加速** 与 **安全性**（Lyapunov）理论保证。 | 通过 **功能分解** 将任务潜能与能量潜能独立优化；支持 **车辆控制**等安全关键领域。 | 在 **车辆仿真**、**机器人控制** 多任务基准中收敛速度提升 2‑3×，能耗下降 15%。 |
| **Entropy‑Preserving RL** (【25】) | 发现多数 **policy‑gradient** 方法在训练过程会自发降低 **熵**（探索度），并提出 **REPO** 系列与 **ADAPO** 两种显式 **熵控制** 机制，使策略保持多样性。 | 对比 **REINFORCE、PPO、A2C** 的熵衰减曲线；提供 **数值精度** 对熵的影响分析。 | 在 **MuJoCo**、**Atari** 任务上，采用 REPO/ADAPO 的模型在 **最终累计奖励** 上提升 3‑7%，且对后续迁移学习更稳。 |
| **Cross‑Domain RL (Q‑Avatar)** (【55】) | 引入 **跨域 Bellman 一致性** 评估源任务可迁移性，并通过 **自适应权重** 融合源‑目标 Q‑函数；理论证明收敛且避免负迁移。 | 不需要显式映射空间，利用 **Bellman residual** 作为度量；实现 **无超参数** 的权重融合。 | 在 **Locomotion**、**机器人臂** 多源任务中，Q‑Avatar 相比直接 fine‑tune 提升 12%‑18% 成功率。 |
| **Minimax DDPG (MMDDPG)** (【57】) | 将 **对手扰动策略** 纳入 **DDPG**，并使用 **分数阶目标** 平衡任务收益与扰动力度，显著提升对 **外部扰动** 与 **模型不确定性** 的鲁棒性。 | 通过 **fractional objective** 防止对手产生过激扰动；提供 **收敛性证明**。 | 在 **MuJoCo** 6 任务中，对比基线 DDPG，抗噪收益提升 25%‑30%。 |
| **Thermodynamics of RL Curriculum (MEW)** (【72】) | 将 **非平衡热力学** 引入 RL curriculum 设计，证明 **最小余功（Minimum Excess Work）** 对应 **任务流形上的测地线**；据此推出 **温度 annealing** 的最优调度。 | 用 **几何学** 表述 curriculum，提供 **MEW** 算法。 | 在 **Soft‑Robot** 与 **Atari** 上的 curriculum 实验表明训练效率提升 1.4‑1.8×。 |
| **Maximum‑Entropy Exploration without Rollouts (EVE)** (【73】) | 提出基于 **特征矩阵的特征向量** 直接求解 **稳态分布的最大熵**，避免频繁 **on‑policy** 采样；使用 **谱解** 与 **后验政策迭代** 完成收敛。 | 只需 **矩阵特征** 计算，适用于 **确定性网格世界**；理论证明单调递增熵。 | 在 **4×4** 与 **8×8** 网格探索任务中，EVE 达到与基线 **RND/ICM** 相同的覆盖率，且计算开销降低 70%。 |

> **趋势**：连续 RL 正在从 **model‑free replay** 向 **model‑based world‑model**、**生物启发** 与 **几何约束** 方向迁移；**熵/能量** 约束、**跨域一致性** 以及 **热力学路径规划** 成为提升 **鲁棒性** 与 **样本效率** 的新热点。

### 2. 几何‑驱动的表征学习  

| 论文 | 贡献要点 | 方法/理论 | 适用任务 |
|------|----------|-----------|----------|
| **Finsler Manifold Learning** (【2】) | 将 **非对称 Finsler 几何** 引入流形学习，构建 **不对称距离** 与 **Finsler‑t‑SNE / UMAP**；在合成 & 真实数据上揭示 **密度层次结构**。 | 从 **Riemann → Finsler** 的几何推广；实现 **非对称嵌入器**。 | 高维可视化、聚类、异常检测。 |
| **Partial RoPE** (【21】) | 系统性评估 **RoPE 维度子集** 的影响，发现 **10% 维度** 足以保持收敛；提供 **NoPE、QK‑Norm** 对比。 | 通过 **记忆缓存** 大幅削减 KV‑cache 大小（最高
