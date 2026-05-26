# 2026-05-22 · cs.LG · Part 1/1

> 论文数：120 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑22  cs.LG  当日研究动态报告**  
（共 120 篇论文，全文中文，专有名词、模型、数据集、方法名称均保持原文英文）

---

## Ⅰ.  热点方向概览

| 序号 | 方向 | 核心议题 | 代表性工作 |
|------|------|----------|------------|
| 1 | **时序/空间数据的迁移学习与域适应** | 受时间漂移或空间迁移影响的需求预测、共享/稀缺标签学习 | Gen‑ROTDA、CALAD、PaP‑NF、VACE、VAE‑相关改进 |
| 2 | **强化学习（RL）中的安全、稳健与学习增强** | 误差放大、Policy‑dependent 环境、最小化预期风险 | Infra‑Bayesian RL、Pure‑Exploration GPI、Learning‑Everything‑at‑Once、Learning‑with‑Parsimonious Preemption |
| 3 | **大规模图/异构图学习** | 图同构判别、图表示通用性、超大图电网 OPF、图‑GNN‑解释 | HydraGNN、PRiSM、S³GNN、PRiSM、Weisfeiler‑Leman 完备性、GPR‑GAE |
| 4 | **时间序列异常检测、预测与大模型压缩** | 多通道对比学习、噪声注入、稀疏/长上下文、KV 缓存压缩 | CALAD、VACE、VECTOR、Adaptive Mass‑Segmented、FastKernels、RankElastor |
| 5 | **概率/生成模型的高效推断与采样** | Diffusion、Flow‑Matching、普通最优传输、随机嵌入、变分推断 | Diffusion Domain Expansion、Contrastive Distribution Matching、Pruned KV Compression、Precise、TUBE |
| 6 | **LLM/大模型对齐、指令微调、评估与安全** | 噪声嵌入、偏好学习、对齐鲁棒性、评估协议 | SymNoise、COALA、Empirical‑Bayes Conformal Prediction、MetaEvaluator、PromptAudit |
| 7 | **自监督/对比学习与表征增强** | 多视角探针、稀疏标签、跨模态一致性 | MVProbe、SemiPrune、VACE、CALAD、ContrastAD |
| 8 | **算法/理论新框架** | 任意维度通用性、最优采样、最小化方差、非正态谱、分布式优化 | Any‑Dimensional Invariant Universality、Optimal‑Dimension‑Free Sampling、MARS、Non‑normal spectral signatures、COALA、OM‑Path |
| 9 | **可解释性、机制解释、模型剪枝** | 解释路径、通道重要性、模型压缩 | Unpack、Vector、Hinge Regression Trees、Pruned KV Compression、Verified SHAP |
|10 | **多模态/跨域学习与任务自生成** | RDB 自监督、数据集全自动生成、混合任务、知识图谱生成 | RelPrism、KREPE、TaxDistill、BBO‑Pile、CoSPlay |

---

## Ⅱ.  方向细分与论文逐条解读

### 1️⃣ 时序/空间数据的迁移学习与域适应

| 编号 | 题目 | 关键贡献 | 技术亮点 | 实验/应用 |
|------|------|----------|----------|-----------|
| 1 | **Robust OT‑Guided Generative Residual Domain Adaptation for Bike‑Sharing Demand Prediction under Temporal Domain Shift** | 把 2021‑2026 年 Citi Bike 需求预测视为 **时序域适配**，提出 **Gen‑ROTDA**：先对少量目标域标记样本建立锚点，再 **传输需求残差** 而非原始需求；引入 **确定性残差特征生成器** 与 **高代价匹配裁剪**；兼容 **Robust Optimal Transport (ROTDA)**。| ① 用 **小标记子集** 训练 station‑time anchor；② 只迁移残差，降低噪声影响；③ **鲁棒 OT** 通过裁剪高成本匹配提升对异常未标记记录的稳定性。 | 在 2025‑2026 年跨年度预测上 MAE 最低；整体 OT‑family 方法中平均最好；对比 Fine‑tuning、MMD 等基线表现均优。|
| 4 | **CALAD: Channel‑Aware contrastive Learning for multivariate time series Anomaly Detection** | 传统异常检测把所有通道等权处理导致信号稀释；提出 **CALAD**：先用 **Transformer‑based AutoEncoder** 计算每个通道的 **重构误差** 作为 **通道相关性**；基于此在对比学习阶段 **构造通道感知正负样本**，保留异常相关通道的变化，抑制无关通道。| ① **通道‑wise 增强** 的对比采样；② 同时加入 **重构头** 保持对正常结构的记忆；③ 在分布漂移下仍表现稳健。| 在多个真实工业数据集（如 NAB、SWaT）上显著超越 SOTA，尤其在分布漂移场景。|
| 15 | **PaP‑NF: Probabilistic Long‑Term Time Series Forecasting via Prefix‑as‑Prompt Reprogramming and Normalizing Flows** | 首次把 **大型语言模型 (LLM)** 作为 **全局上下文提取器**，通过 **Prefix‑as‑Prompt** 将时间序列映射到 LLM 前缀；随后用 **Normalizing Flow** 解码出 **概率分布**（多模态）。| ① 兼容 **冻结 LLM**，极大降低算力；② 采用 **CRPS** 评价预测分布质量；③ 保持点预测竞争力。| 在多个长期预测基准（如 ETTh、ECL）上 CRPS 明显优于传统 Deterministic 方法，且点预测 MAE 与 SOTA 持平。|
| 38 | **Parametric Prior Mapping Framework for Non‑stationary Probabilistic Time Series Forecasting** | 通过 **Parametric Prior Mapping (PPM)** 将 **参数化先验** 注入生成式模型：先用 **参数估计器** 动态生成先验，再由 **可学习映射** 将其转化为完整预测分布。| ① 兼具 **参数模型的效率** 与 **深度模型的表达力**；② **混合目标** 同时优化点预测与不确定度。| 在非平稳 MTS 数据集（如 electricity、traffic）上优于纯参数模型和纯生成模型，表现出更好的校准度与预测误差。|
| 56 | **VACE: Learning Geometrically Structured Representations for Time Series Anomaly Detection** | 通过 **Velocity‑Aligned Channel Embeddings** 学习 **方向一致、紧凑的正态空间**；训练时仅使用 **正样本**（无负样本、无合成异常），目标是让 **相邻时序轨迹在嵌入空间局部平滑**。| ① **速度一致性** 目标直接控制表示几何结构；② 采用 **Mahalanobis** 与 **方向性得分** 双重过滤；③ 完全 **无负样本**，训练成本低。| 在 TSB‑AD‑M 基准上超过所有基于对比学习的复杂方法，且实现更快的推断。|
| 87 | **LLMs Show No Signs Of Individuated Metacognition**（虽偏向评估，但涉及 LLM 对预测不确定性的信任）| 通过 **tetrachoric factor analysis** 发现 LLM 的 **置信度** 并非个体化的元认知信号，提示需要更细粒度的 **信任评估** 方法。| 为后续 **对齐/评估** 工作提供理论支撑。| 对 20 种前沿 LLM 在 6 大基准的置信度进行系统分析。|

> **共性**：以上工作均聚焦 **在数据分布随时间/空间漂移时的鲁棒学习**。典型思路是：① **利用少量目标域标记** 建立锚点或先验；② **在特征空间进行残差/概率映射** 而非直接迁移原始序列；③ **加入几何或通道感知的约束**，提升异常检测的灵敏度。  
> **差异**：Gen‑ROTDA 侧重 **Optimal Transport**、CALAD 强调 **对比学习的通道感知**、PaP‑NF / PPM 关注 **概率预测**，而 VACE 则从 **几何结构** 入手，提供全新的 **无负样本自监督** 方案。

---

### 2️⃣ 强化学习（RL）安全、稳健与学习增强

| 编号 | 题目 | 核心贡献 | 技术亮点 | 实验/应用 |
|------|------|----------|----------|-----------|
| 5 | **Infra‑Bayesian Reinforcement Learning Agents Outperform Classical RL For Worst‑Case Robustness** | 引入 **Infra‑Bayesianism**：把 **Knightian 不确定性** 当作 **最坏情形** 来评估动作，使用 **imprecise hypotheses 集** + **infra‑Bayesian conditioning**；在 **非可实现** 环境中实现 **最小化最坏期望**。| ① 区分 **普通概率不确定性** 与 **Knightian 不确定性**；② 采用 **maximin** 决策；③ 在 **Newcomb’s problem** 与自定义环境中验证。| 在实验环境中相较经典 RL **最大化最坏 regret** 上表现更好，展示对模型失配的容错能力。|
| 8 | **Pure Exploration for a Good Policy in Reinforcement Learning with Bandit Feedback** | 将 **Best Policy Identification (BPI)** 扩展为 **Good Policy Identification (GPI)**：只需找到 **阈值 μ₀ 以上** 的策略，或在不存在时返回 **None**。提出 **BEE‑GPI** 算法并给出 **正实例/负实例** 的样本复杂度上界。| ① **样本复杂度与状态/动作空间大小无关**（仅受 **H、V\*** 与 **μ₀** 影响）；② 提供 **下界** 证明接近最优。| 在多个马尔可夫决策过程上实验验证，样本复杂度显著低于 BPI 基线。|
| 21 | **Convex Optimization for Alignment and Preference Learning on a Single GPU** | 将 **RLHF** 的 **Direct Preference Optimization (DPO)** 替换为 **COALA**：基于 **凸优化** 重新表述偏好学习，去除参考模型、降低显存与计算需求。| ① 只需 **单 GPU**；② **~17.6%** DPO 计算量；③ **Monotonically increasing reward**，收敛更快。| 在四个偏好数据集（包括 26 621 条 Edu‑Feedback）上，使用 **Llama‑3.1‑8B** 等模型实现 **竞争或更好** 的对齐效果。|
| 24 | **Learning‑Augmented Online Scheduling with Parsimonious Preemption** | 在 **learning‑augmented** 环境下考虑 **preemption 限制**：仅允许每个作业 **O(1)** 次抢占，保持 **O(1)** 竞争比。| ① 把 **预测误差** 与 **抢占次数** 结合，给出 **对数误差** 依赖的上界；② 支持 **unrelated** 与 **malleable** 机器。| 实验验证在真实调度 trace（如 Google‑trace）上实现 **更低的延迟** 与 **抢占开销**。|
| 30 | **Contrastive Distribution Matching for Amortized Sequential Monte Carlo in Discrete Diffusion** | 为离散扩散模型的 **Twisted SMC** 提供 ** amortized** 方案：学习 **parameterized twist function** 通过 **正负样本** 匹配，极大降低推断成本（<5% 额外开销）。| ① 通过 **closed‑form forward kernel** 重写梯度；② 兼容 **Toxic text、DNA、Protein** 等多任务。| 在所有基准上相对 **相同计算预算** 明显优于 SMC 与基线。|
| 33 | **Score‑Based One‑step MeanFlow Policy Optimization** | 将 **MeanFlow** 与 **Score‑Based** 方法结合，利用 **Q‑function** 直接构造 **目标速度场**，实现 **单步采样** 的 RL 策略学习。| ① 解决 **online RL 中缺少目标分布样本** 的难题；② **一次网络前向** 完成策略采样。| 在 MuJoCo 任务上实现 **SOTA** 性能，显著降低训练/推断时长。|
| 34 | **Curriculum reinforcement learning with measurable task representation learning** | 用 **VAE‑style 可测任务表征**（基于 reward+transition）代替传统 **插值式** 任务生成，实现 **自动 curriculum**，适用于 **复杂导航**。| ① **任务相似度** 通过 **latent task embedding** 衡量；② 生成的任务逐步逼近目标任务分布。| 在多种导航任务上超过 **Interpolation‑based** 与 **GAN‑based** 基线。|
| 42 | **Reflex: Reinforcement Learning with Reflection Symmetry Exploitation in State‑Based Continuous Control** | 将 **反射对称 (axial/bilateral)** 引入 **state‑based** RL（PPO、SAC），通过 **对称正则化** 加速学习。| ① 理论证明 **对称保留值函数**；② **symmetry‑aware** 策略学习。| 在 OpenAI Gym 与 DeepMind Control 套件上实现 **更快收敛** 与 **更高样本效率**。|
| 60 | **Goal‑Conditioned Agents that Learn Everything All at Once** | **LEO**：一次前向传播输出 **所有目标** 的价值/动作，实现 **全目标 (All‑goals) 学习**，提升 **250×** 速度。| ① 对每个目标 **并行计算**；② 可将 LEO 当 **教师网络** 进一步提升。| 在 **Craftax** 目标条件任务上显著超越基线；在连续控制中亦保持竞争力。|
| 63 | **Understanding Goal Generalisation in Sequential Reinforcement Learning** | 系统分析 **100+** 训练流水线，提出 **latent policy gradients** 预测 **OOD 行为**。| ① 捕捉 **早期学习的目标持久性**；② 解释 **目标迁移** 与 **行为持久化**。| 实验验证在 250+ OOD 环境中高准确率预测行为。|
| 70 | **Learning Through Noise: Why Subliminal Learning Works and When It Fails** | 解释 **subliminal学习**（通过与任务无关的噪声进行蒸馏）背后的 **兼容输出头** 机制，提供 **理论上限** 与 **失败条件**。| ① 通过 **辅助头 + 类别头** 分离信息；② 给出 **上界** 说明何时不可行。| 在 MNIST 任务上证明即使 **结构完全不同**（MLP→CNN）仍可实现 **teacher‑level** 性能。|

> **共性**：强化学习研究正从 **单一目标优化** 向 **安全/稳健**、**学习增强**、**少标记/无标记** 的 **meta‑learning** 与 **自适应调度** 扩展。关键技术包括 **最坏情形评估**（Infra‑Bayesian）、**对称/残差正则化**、**学习‑augmented 预估**、**单步生成** 与 **全目标并行**。  
> **趋势**：① **对抗/不确定性** 成为评估新标配（如 WMAttack、WMAttack 通过 SCAS 与 RGAR）；② **高效推断**（如 MeanFlow、Contrastive Distribution Matching）得到广泛关注，以降低扩散/采样成本；③ **元学习/任务表征**（如 Curriculum RL、latent policy gradients）成为解释 **跨任务泛化** 的重要工具。

---

### 3️⃣ 大规模图/异构图学习与图神经网络（GNN）创新

| 编号 | 题目 | 关键贡献 | 技术亮点 | 实
