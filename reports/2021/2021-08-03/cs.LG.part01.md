# 2021-08-03 · cs.LG · Part 1/1

> 论文数：26 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑08‑03 cs.LG 当日研究动态报告**  
（共 26 篇论文，覆盖强化学习、控制安全、推荐系统、医学预测、生成模型、鲁棒性、图神经网络、表征分析、可解释/多模态系统等多个前沿方向）

---

## Ⅰ. 当日热点研究方向概览

| 方向 | 论文数量 | 关键技术关键词 |
|------|----------|----------------|
| 强化学习与控制（包括模型‑based、策略优化、网络切片等） | 4 | Variational Actor‑Critic、Model‑Based Double‑dropout Planning、Heuristically Assisted Deep RL、Safety Verification (OVERT) |
| 推荐系统 / 交叉特征建模 | 2 | OptInter、CatBoost＋Bayesian Optimisation (Farfetch) |
| 医疗/健康数据建模 | 3 | Process‑Mining ICU mortality (PMPI)、Deep Generative Prior for MRI (CSGM), Categorical EHR Imputation (GAN) |
| 生成模型的空间偏差与多尺度生成 | 2 | Spatially Unbiased GAN (显式位置编码)、Diffusion‑compatible 方法 |
| 对抗鲁棒性与噪声标签 | 3 | AdvRush (NAS for robustness)、PRISM (噪声 DML)、Domain Generalization via Gradient Surgery |
| 图神经网络新结构 | 1 | Adaptive Graph Wavelets via Lifting |
| 表征相似性度量与可解释性 | 2 | Grounding Representation Similarity with Statistical Testing、GalaxAI (遥测可解释分析) |
| 可视化 / 数据降维 | 1 | GTSNE（改进 t‑SNE） |
| 线性卷积网络理论分析 | 1 | Geometry of Linear Convolutional Networks |
| 物理 Reservoir Computing | 1 | 空间度量的 Reservoir 评估 |
| 多模态学习与系统框架 | 3 | Multimodal Language Generalization、SINGA‑Easy、HTTP2vec（异常检测） |
| 其他（特征选择稳健、Few‑Shot 采样、网络结构几何等） | 4 | Ensemble Feature Selector Stability、Uniform Sampling over Episode Difficulty、Fast Estimation of Ensemble Stability、Large‑Scale DP‑BERT |

> **总体趋势**：  
> 1. **安全与可靠性**正从“训练后检测”向“模型结构本身设计”渗透，既有针对 **神经网络控制策略的形式化安全验证**（OVERT），也有 **通过网络结构搜索提升对抗鲁棒性**（AdvRush）以及 **噪声标签下的度量学习鲁棒化**（PRISM）。  
> 2. **跨域、跨模态通用能力**成为关注焦点，体现为 **域泛化（梯度手术）**、**多模态语言推理**、**可解释的遥测分析** 等。  
> 3. **显式空间感知**进入生成模型设计（显式位置编码）和物理 Reservoir 评估，表明研究者在摆脱数据集固有偏置上取得新进展。  
> 4. **系统化、工业落地**的工具化工作（GalaxAI、SINGA‑Easy、HTTP2vec）持续增长，强调 **易用性、可解释性、弹性部署**。

---

## Ⅱ. 代表性工作深度剖析

### 1. 强化学习与控制安全  

| 论文 | 核心贡献 | 方法特点 | 任务/实验场景 | 亮点 |
|------|----------|----------|----------------|------|
| **Variational Actor‑Critic Algorithms** | 提出基于 **变分形式** 同时对 **价值函数** 与 **策略** 进行优化的 Actor‑Critic 框架；理论证明在 Bellman 残差系数足够大时，固定点逼近最优策略。 | 目标函数拆分为 **最大化价值** 与 **最小化 Bellman 残差** 两部分；在基础梯度下降之外，设计 **clipping** 与 **flipping** 两种加速收敛的变体。 | 连续控制任务（未在摘要中明示，但可在常规 RL 基准如 MuJoCo 上评估）。 | 通过变分视角给出收敛性解释，且提供两种实用的收敛加速技巧。 |
| **MBDP: Model‑based Double‑dropout Planning** | 在 **模型‑based RL** 中加入双 dropout 机制，以兼顾 **鲁棒性** 与 **样本效率**。 | - **rollout‑dropout**：在规划 rollout 时随机丢弃动态模型的部分预测，提升对模型误差的容错；<br>- **model‑dropout**：在模型学习阶段使用 dropout，恢复因 rollout‑dropout 引入的样本效率损失。两者通过 **可调 dropout 比例** 实现灵活权衡。 | 典型连续控制基准（如 CartPole、Pendulum 等），理论与实验双重验证。 | 首次在同一框架中将两类 dropout 组合，提供了“可调的鲁棒‑效率平衡杠杆”。 |
| **HA‑DRL (Heuristically Assisted Deep RL)** | 将 **启发式搜索** 与 **深度强化学习** 融合，用于 **网络切片放置**（Network Slice Placement）优化。 | - 基于已有的 **VNE**（Virtual Network Embedding）启发式产生高质量动作建议；<br>- 在 DRL 采样阶段对动作空间进行 **概率加权**，优先探索启发式给出的可靠动作。 | 5G/边缘计算网络切片放置仿真；与纯 DRL、纯启发式相比提升了 **切片接受率**。 | 将传统启发式与学习型策略做“软耦合”，显著加速学习收敛。 |
| **OVERT** | 首个面向 **非线性离散时间闭环系统**（含 ReLU 神经网络控制器）的 **安全验证** 算法。 | - 将系统非线性函数抽象为 **最紧致的分段线性（piecewise‑linear）上界/下界**；<br>- 这些线性块可直接嵌入现有 **ReLU 验证工具**（如 Reluplex、MIP 等）；<br>- 支持 **可达集计算** 与 **可行性查询** 两种安全证明形式。 | 多种经典控制基准（倒立摆、车道保持等），在 **计算时间** 与 **可达集紧致度** 上优于已有方法。 | 将 **形式化方法** 与 **神经网络验证** 融合，提供了可直接用于工业控制系统的安全分析流程。 |

**共性**：均聚焦 **安全/可靠** 需求，从 **模型本身**（变分、双 dropout、结构搜索）或 **后置验证**（OVERT）两个层面提升 RL 系统的可部署性。  

**差异**：  
- **Variational AC** 与 **MBDP** 属于 **算法层面的改进**（目标函数或模型估计），适配通用 RL 环境。  
- **HA‑DRL** 强调 **领域特化**（网络切片），体现了 **启发式+学习** 的混合框架。  
- **OVERT** 则是 **控制系统安全** 的 **形式化验证**，不改变控制策略本身，而是提供 **可证明的安全保障**。

---

### 2. 推荐系统与特征交互  

| 论文 | 核心贡献 | 方法特点 | 实验/数据 | 亮点 |
|------|----------|----------|-----------|------|
| **OptInter** | 提出 **OptInter 框架**，自动为每个特征交互选择最合适的建模方式（naïve / memorized / factorized）。 | - 将 **特征交互建模方式空间** 视作离散搜索空间；<br>- 使用 **强化学习/搜索算法** 自动决定每条交互的 *最优模型*；<br>- 通过 **参数共享** 大幅削减模型规模（相较于全 memorized 方法最多削减 91% 参数）。 | 四大公开 CTR 数据集（e.g., Criteo、Avazu 等），提升 **2.21%** 的 AUC/LogLoss 之上限。 | 首次提供 **统一框架** 将三大交互建模思路统一起来，并实现 **参数高效且可解释** 的特征交互搜索。 |
| **Farfetch Challenge** | 用 **CatBoost** 结合 **贝叶斯优化** 解决时尚电商点击率二分类任务，获得 **MRR 0.5257** 的排行榜冠军成绩。 | - 采用 **梯度提升树**（CatBoost）作为基模型，天然支持类别特征和缺失值处理；<br>- 使用 **贝叶斯优化** 自动调节超参数（学习率、深度、正则化等），显著提升 MRR。 | Farfetch 时尚推荐公开赛数据，验证集 MRR 0.5153 → 0.5240（调优后），测试集 0.5257。 | 在工业推荐任务中展示 **树模型 + 自动调参** 的强大竞争力，强调了 **非深度模型** 在特定场景仍具优势。 |

**共性**：两篇论文均聚焦 **CTR/点击率** 预测，侧重 **特征交互/模型调参** 的自动化。  

**差异**：  
- **OptInter** 关注 **特征交互的建模方式**，通过学习搜索提升深度模型的表达能力；  
- **Farfetch** 则展示 **传统机器学习（GBDT）+自动调参** 在工业任务中的高效性。

---

### 3. 医疗健康数据建模  

| 论文 | 核心贡献 | 方法/模型 | 数据/实验 | 亮点 |
|------|----------|-----------|-----------|------|
| **PMPI** | 将 **过程挖掘（Process Mining）** 与 **ICU 病患死亡率预测** 结合，针对 **Paralytic Ileus (PI)** 患者，取得 **AUC 0.82**。 | – 基于 **事件时间序列**（入院、诊疗、实验室检查等）构造 **时序特征**；<br>– 融合 **人口统计信息** 与 **医学史**。 | ICU PI 患者电子病历（24h 入院后），对比已有文献的 ICU 死亡率模型。 | 首次专注 **PI** 病患，展示 **过程挖掘** 在医学风险预测中的潜力。 |
| **Robust Compressed Sensing MRI with Deep Generative Priors** | 将 **CSGM（Compressed Sensing with Generative Models）** 框架首次成功用于 **临床 MRI**（fastMRI 数据集），并通过 **Langevin 动态采样** 提升重建质量及鲁棒性。 | - 训练 **GAN/VAEs** 作为 **先验**（生成式先验）<br>- 使用 **Langevin MCMC** 进行后验采样 | fastMRI 脑部扫描，实验显示在 **分布外** 条件下仍保持重建质量。 | 证明 **深度生成先验** 能够在真实医学成像中实现 **分布鲁棒** 的逆问题求解。 |
| **Categorical EHR Imputation with GANs** | 针对 **EHR 中的类别特征缺失**，提出 **改进的 GAN** 结构并通过 **特征重新编码** 稳定对抗训练。 | - 先对 **类别特征** 进行 **特殊编码**（如 one‑hot + smoothing）以缓解梯度消失；<br>- 训练 **生成器** 只生成缺失部分；<br>- 与传统插值、基于随机森林的 imputation 对比。 | 两个真实 EHR 数据集（包括药物、诊断代码等），在 **预测任务**（如死亡率）上显著提升。 | 首次系统性解释 **GAN 在类别特征缺失** 场景下的失败原因并提供简单高效的改进方案。 |

**共性**：均关注 **高风险/关键医学场景**（ICU、MRI 成像、EHR 缺失），强调 **模型鲁棒性** 与 **真实分布适应性**。  

**趋势**：生成模型（GAN/VAEs）与 **过程挖掘** 正在向医学领域渗透，且对 **分布外稳健性** 的关注日益增强。

---

### 4. 生成模型的空间偏差与多尺度生成  

| 论文 | 核心贡献 | 方法亮点 | 实验验证 | 影响 |
|------|----------|----------|----------|------|
| **Toward Spatially Unbiased Generative Models** | 发现现有 GAN / Diffusion 生成器在 **空间位置** 上产生显著 **偏置**（仅在训练数据常出现的坐标/尺度生成高质量图像）。 | - 在生成器每层 **显式注入位置编码（positional encoding）**；<br>- 通过 **多尺度位置嵌入** 学习 **平移不变** 的特征；<br>- 方法同样适用于 **Denoising Diffusion Probabilistic Models**。 | 对比 StyleGAN、BigGAN 等在 **不同位置/尺寸** 的生成质量，显示 **更均匀的 FID** 分布。 | 为 **跨尺度、跨比例** 的图像生成提供了基础设施，推动 GAN 在 **内容编辑、GAN inversion** 等任务中的鲁棒性。 |
| **AdvRush** | 在 **神经结构搜索（NAS）** 中加入 **对抗鲁棒性** 作为搜索目标；通过 **Loss Landscape Smoothness** 正则化，引导搜索更平滑的输入‑loss 曲面。 | - 理论上证明 **输入损失的光滑度** 与 **对抗鲁棒性** 成正比；<br>- 在搜索过程中加入 **平滑度正则**（梯度范数约束）。 | 在 CIFAR‑10、CIFAR‑100、SVHN 上，以 **标准训练** 获得 **55.91%**（FGSM）鲁棒准确率；在 **7‑step PGD** 对抗训练后达 **50.04%**（AutoAttack）。 | 开创 **鲁棒性导向 NAS** 的新范式，展示网络结构本身可以提升对抗防御，而非仅靠训练技巧。 |

**共性**：两篇工作都从 **模型结构层面** 入手，解决生成或判别模型在 **空间/对抗维度** 的系统性缺陷。  

**差异**：  
- **Spatially Unbiased** 侧重 **生成模型** 的 **位置/尺度均衡**，提出显式位置编码。  
- **AdvRush** 关注 **分类模型** 的 **对抗鲁棒性**，通过 **NAS + 光滑度正则** 同时寻找高精度且鲁棒的架构。

---

### 5. 鲁棒学习（噪声标签、域泛化、对抗鲁棒）

| 论文 | 贡献 | 方法要点 | 实验 | 亮点 |
|------|------|----------|------|------|
| **PRISM**（Noise‑Resistant Deep Metric Learning） | 首次在 **深度度量学习（DML）** 中系统处理 **噪声标签**，提出 **概率实例过滤**。 | - 为每个类别估计 **von Mises‑Fisher (vMF) 分布**，计算样本属于该类的 **清洁概率**。<br>- 基于 **vMF‑Sim**（考虑均值与方差）筛除噪声样本；<
