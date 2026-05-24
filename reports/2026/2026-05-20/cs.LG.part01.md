# 2026-05-20 · cs.LG · Part 1/1

> 论文数：169 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑20 cs.LG 研究动态报告**  
（共 169 篇论文，本文按照研究主题分块归纳，先概述该方向的共性趋势，再逐篇列出核心贡献、技术要点、实验设置与实际意义，力求信息完整、语言通俗，所有专有名词、模型、数据集均保持原文不译）

---

## 一、气候、物理与科学模拟——数据驱动的“数字孪生”

| # | 论文 | 关键贡献与创新 | 任务/数据 | 主要实验 |
|---|------|----------------|----------|----------|
| 1 | **Deep Learning Surrogates for Emulating Stochastic Climate Tipping Dynamics** | 将 **Temporal Fusion Transformer (TFT)** 进行结构与目标函数改造，训练出可微分的气候系统代理模型，在 465 倍加速下仍能预测大西洋与太平洋的 “tipping point”。 | 21 条非平稳海洋输运时间序列 + 静态参数、初始条件 | 在跨千步的模拟中，代理模型的预测时点误差与原始数值模拟几乎等价，且对参数/初始条件保持可导性。 |
| 31 | **Learning to Think in Physics: Breaking Shortcut Learning in Scientific Diffusion via Representation Alignment** | 为物理扩散模型加入 **1×1 投影头**，在中间层直接监督 PDE 残差（REPA‑P），无需额外标注且 inference 零开销。 | 四类 PDE（Darcy, 拓扑优化, 静电, 湍流） | 训练收敛速度提升 2×，物理残差降低 66%，跨域鲁棒性提升至 49%。 |
| 53 | **Modeling Temporal scRNA‑seq Data with Latent Gaussian Process and Optimal Transport** | 用 **异方差高斯过程** + **OT 对齐** 捕捉细胞时间轨迹，显式建模细胞异质性与分支。 | 多个单细胞 RNA‑seq 数据集（snapshot） | 在插值、外推基准上实现 SOTA，首次给出扰动轨迹的梯度推断方法。 |
| 65 | **Efficient Learning of Deep State Space Models via Importance Smoothing** | **Parallel Variational Monte Carlo (PVMC)** 跨 GPU 并行化 SMC + VAE 训练，提升 10× 速率。 | 多类时间序列生成/预测任务 | 在 10 个基准上取得 SOTA 或更好性能，显著降低显存占用。 |
| 94 | **Data‑Efficient Neural Operator Training via Physics‑Based Active Learning** | 通过 **PDE 残差** 作为 acquisition 函数主动挑选训练样本，显著降低对高成本 CFD 数据的依赖。 | 1‑D Burgers、2‑D Navier‑Stokes | 在同等样本数下超过随机采样，逼近最优样本分布。 |
| 96 | **On the Regularity and Generalization of One‑Step Wasserstein‑guided Generative Models for PDE‑Induced Measures** | 证明 PDE‑诱导分布的 **optimal transport map** 满足 Hölder 连续性，为 **DeepParticle** 等单步生成模型提供理论保障。 | 多种线性椭圆、扩散、Fokker‑Planck 方程 | 经验上证明单步模型在高维 PDE 数据上误差随网络容量呈 **O(N⁻¹ᐟᵈ)** 下降。 |
| 117 | **Discovering Entity‑Conditioned Lag Heterogeneity: A Lag‑Gated Neural Audit Framework for Panel Time Series** | 引入 **AC‑GATE**（Adaptive‑Conditioning Encoder + Scale‑Invariant Lag Gate）在面板数据中自动学习不同实体的时滞结构。 | 全球宏观面板数据（经济、气候等） | 在合成数据恢复真实时滞，在真实国家面板中发现有意义的时延差异。 |
| 129 | **Calibration, Uncertainty Communication, and Deployment Readiness in CKD Risk Prediction** | 通过 **ECE、分层置信区间** 检验模型在 **UCI CKD** 与 **MIMIC‑IV** 两套不同分布数据上的校准与可靠性。 | CKD 二分类 | 在外部 MIMIC‑IV 数据上，所有模型的校准误差激增，提示需在部署前进行跨域校准评估。 |
| 146 | **Quantitative coronary calcification analysis for prediction of myocardial ischemia using non‑contrast CT calcium scoring** | 将 **XGBoost + SHAP** 与 **Calcium‑omics**（74 维特征）结合，构建预测心肌缺血的机器学习模型。 | 1 375 例 CT‑CS + PET‑MPI | 加入钙‑omics 后模型的 F1 提升 5%+，显著优于仅使用 Agatston 分数的基线。 |
| 149 | **Machine learning prediction of obstructive coronary artery disease using opportunistic coronary calcium and epicardial fat assessments from CT calcium scoring scans** | 采用 **CatBoost + SHAP** 挖掘 **Calcium‑omics 与 Fat‑omics**（共 402 维）特征，预测阻塞性 CAD。 | 1 324 例 SCOT‑HEART 试验 | 以 14 个特征（2 脂肪、12 钙）实现 98.9% 精度与 79% 敏感度，验证了非对比 CT 在 CAD 预筛查中的价值。 |
| 151 | **Position: The Time for Sampling Is Now! Charting a New Course for Bayesian Deep Learning** | 论证 **Sampling‑based Inference (SAI)** 已在计算成本上与梯度优化持平，主张把 SAI 作为 BNN 主流推理方式，并提出 **探索‑蒸馏** 两大挑战。 | 各类 BNN 任务（回归、分类） | 对比多种采样方法（SGLD、HMC）展示与 Adam‑style 优化相当的训练时间与更好的不确定性量化。 |
| 155 | **MMD‑Balls as Credal Sets: A PAC‑Bayesian Framework for Epistemic Uncertainty in Test‑Time Adaptation** | 将 **Maximum Mean Discrepancy (MMD)** 球构造成 **Credal Set**，为 TTA 提供基于 **PAC‑Bayes** 的风险上界。 | 多源领域适配任务 | 在 DomainNet、Office‑Home 上证明 MMD‑Ball 约束能显著降低目标误差的上界。 |
| 160 | **Reviving Error Correction in Modern Deep Time‑Series Forecasting** | 提出 **Universal Error Corrector with Seasonal‑Trend Decomposition (UEC‑STD)**，可在任意深度预测模型上后接，无需重新训练。 | 4 种前端模型 + 10 大规模时间序列数据 | 在 4 种基线上统一提升 1%‑4% 的 MSE，显著抑制自回归累积误差。 |
| 169 | **AirCast‑SR: A Foundation Model for Kilometer‑Scale Atmospheric Super‑Resolution via Latent Consistency Diffusion** | **EarthMind‑SR**（3D‑U‑Net + Latent Consistency Model）把 **GraphCast**（0.25°）下采样气象场上采至 1 km，保持光谱功率、零偏差，可零样本迁移至印度、德国。 | 全球气象预测（8 变量）+ AORC 观测 | 在 CONUS 3 场季节案例上 1 km 预报误差接近原始高分辨率数值模型，显著降低计算成本。 |

**共性趋势**  
1. **物理约束嵌入**：通过残差监督、OT 对齐或物理‑驱动的主动学习，将 PDE/科学规律显式注入模型训练；  
2. **可解释与可微分**：大多数工作保持 **对参数/初始条件的可微分性**，便于后续优化或不确定性分析；  
3. **跨尺度 / 零样本迁移**：从 **全球粗尺度模型** 到 **区域细尺度**（AirCast‑SR）或从 **模拟→真实**（ShapeBench）实现跨域推广；  
4. **误差纠正、后处理**：针对自回归误差累积的 **UEC‑STD**、针对模型不确定性的 **MMD‑Ball**、以及针对采样误差的 **SAI** 等补救手段日益成熟。

---

## 二、表示学习、可解释性与安全对齐

| # | 论文 | 核心创新 | 任务/数据 | 实验亮点 |
|---|------|----------|-----------|----------|
| 2 | **TriForces: Augmenting Atomistic GNNs for Transferable Representations** | **三流 (composition, structure, composition)** 框架 + 自监督保持跨域可转移表征；在 **MatBench、QM9** 上免 DFT 标签即提升能量/力 MAE。 | 原子尺度势能预测 | 仅 20 K 样本即可把能量 MAE 降 57%，并得到高质量相似结构检索。 |
| 5 | **Mechanistic Interpretability for Learning Assurance of a Vision‑Based Landing System** | 使用 **K‑SVD 稀疏字典** 将 Vision‑Transformer 每个 patch 的 embedding 分解为 **content / style 原子**，并基于此实现 **OOMS**（out‑of‑model‑scope）检测。 | LARDv2 跑道关键点回归 | content 原子占回归权重 99% 以上，首次提供符合 EASA 学习‑保证指南的表征层证据。 |
| 7 | **Matryoshka Concept Bottleneck Models** | 将 **概念层级** 嵌入 CBM，形成 **对数 (O(log K))** 的干预成本，理论保证单调性能提升。 | 多个概念‑分类基准 | 在 CUB、AwA2 上匹配独立训练的 CBM，且在概念预算变化时表现更稳。 |
| 8 | **SURF: Steering the Scalarization Weight to Uniformly Traverse the Pareto Front** | 基于 **scalarization path 的速度** 推导 **CDF 逆映射**，实现 PF 均匀覆盖；在 **bi‑objective bandits** 与 **LLM 对齐** 任务上验证。 | 多目标优化基准 | 与传统加权方法相比，PF 覆盖方差下降约 60%。 |
| 9 | **Dynamic Shapley Computation** | 将 Shapley 视为 **Player‑by‑Task 矩阵**，提出 **D‑Shap** 能在 **毫秒** 级别增量更新 Shapley 值。 | 各类监督模型 | 对 CIFAR‑10、ImageNet 等数据集的玩家/任务更新分别加速 10³‑10⁴ 倍，估值质量接近一次性计算。 |
| 10 | **The General Theory of Localization Methods** | 提出 **Localization Method**（localization kernel + local mean）作为统一视角，重新阐释 **self‑attention、LLE、MeanShift、Hopfield、DAE、Transformer** 等。 | 理论综述 + 迁移实验 | 展示通过层级局部模型可重构 Transformer，提供新架构设计的理论工具箱。 |
| 11 | **Same Target, Different Basins: Hard vs. Soft Labels for Annotator Distributions** | 对 **hard‑label 多遍**（multipass） 与 **随机抽样 (SLS)** 进行系统比较；在 **CIFAR‑10H** 上证明硬标签在少标注时优于软标签。 | 图像分类 + 多标注数据 | 在标注稀少情形提升 2‑4% 准确度，且产出更平坦的 loss basin，利于 OOD 检测。 |
| 12 | **AVSD: Adaptive‑View Self‑Distillation by Balancing Consensus and Teacher‑Specific Privileged Signals** | 多视角自蒸馏框架 **AVSD**，分离 **跨视图共识** 与 **视图‑特有残差**，自动加权。 | 数学竞赛（AIME、HMMT） & 代码生成 | 在 Qwen3‑8B/4B 上提升 3.1%/2.2% (Avg@8)；在 Codeforces 上提升 2.4%。 |
| 14 | **REFLECTOR: Internalizing Step‑wise Reflection against Indirect Jailbreak** | 两阶段：**SFT** 生成反思数据 → **RL** 学习自我反思；在复杂间接 jailbreak 场景上 **DSR > 90%**。 | 多种 LLM jailbreak 基准 | 兼顾任务性能（+5.85% GSM8K）和安全性，计算开销几乎不增。 |
| 15 | **LT2: Linear‑Time Looped Transformers** | 将 **Looped Transformer** 与 **线性/稀疏注意力** 结合，形成 **LT2‑linear / LT2‑sparse / LT2‑hybrid**；在记忆/状态跟踪、语言建模上均有显著提升。 | 语言建模 (1B 规模) | 通过 1 B token 训练的 **Ouro‑hybrid‑1.4B** 质量匹配业界 4 B 模型，推理成本仅为线性。 |
| 16 | **Modular Multimodal Classification Without Fine‑Tuning: A Simple Compositional Approach** | **CoMET**：冻结多模态 encoder → **PCA** 降维 → **Tabular Foundation Model** (TFM) 分类；提出 **PALPooling** 进一步提升表示质量。 | 多模态基准 (视觉+文本+表格) | 在 500 k+ 样本、2 k 类任务上无需微调即获得 SOTA，展示“组合即模型”理念。 |
| 17 | **Compositional Transduction with Latent Analogies for Offline Goal‑Conditioned RL** | 引入 **analogy representation**，实现跨上下文的 **analogy‑transduction**，显著提升 **OGBench**（离线 GCRL）上的目标达成率。 |
| 18 | **Distributed Direct Preference Optimization** | 给出 **DPO** 在 **联邦/去中心化** 环境下的 **收敛率、时间复杂度** 分析；提出 **client‑drift** 与 **graph‑spectral** 控制策略。 | 偏好对齐基准 | 实验证明在非 IID 用户偏好下仍保持稳健收敛。 |
| 19 | **Decision‑Path Patterns as Tree Reliability Signals** | 利用 **随机森林的决策路径** 作为每条样本的可靠性信号，对不可靠路径加权，实现 **≈+1%** 准确率提升（36 个二分类基准）。 |
| 20 | **Robust Recommendation from Noisy Implicit Feedback: A GMM‑Weighted Bayes‑label Transition Matrix Framework** | 使用 **GMM** 为每条交互生成可靠度分数，校正 **BLTM**，显著降低估计方差。 | 多种推荐数据集 | 与传统重采样或仅 BLTM 方法相比，提升 5‑10% 的 AUC/Recall 并保持全样本利用率。 |
| 21 | **AGPO: Adaptive Group Policy Optimization with Dual Statistical Feedback** | **自适应 clipping** 与 **双向温度采样** 通过 **reward dispersion / skewness**、**entropy**、**KL drift** 动态调节。 | 数学/STEM 任务 (GSM8K, MATH) | 在 Qwen2.5‑14B/ Llama‑3‑8B / Gemma‑2‑9B 上均超越 PPO/GRPO，提升 5‑10% 效果。 |
| 22 | **Memory‑Efficient Partitioned DNN Inference on Resource‑Constrained Android Crowds** | **CROWDio** 通过 **JIT 分区加载 + 4‑tier
