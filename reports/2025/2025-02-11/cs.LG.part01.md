# 2025-02-11 · cs.LG · Part 1/1

> 论文数：117 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑02‑11 cs.LG 每日研究动态报告**  
（共 117 篇论文，按主题归类并详尽阐述核心贡献、技术要点、实验任务与关键实验结果）

---

## 一、热点主题摘要

| 主题 | 代表性论文 | 主要创新点 |
|------|------------|------------|
| **1️⃣ 多臂强化学习 / 在线学习** | 【1】Small steps no more、【11】Fixed‑Confidence Best Arm Identification、【54】A Near‑optimal, Scalable and Parallelizable Framework for Stochastic Bandits、【105】Heterogeneous Multi‑agent Multi‑armed Bandits | ① 证明 stochastic gradient bandit 在任意固定学习率下几乎必然收敛到全局最优策略；② 引入随时间衰减方差的最佳臂辨识模型并给出两种新采样策略的理论与实验优势；③ 消除对手攻击下的 $K$ 维度因子，实现 $O(C\log T)$ 级别的鲁棒 regret；④ 将 “群体‑稀疏” 结构与随机块模型结合，解决多智能体协同探索的异质奖励问题。 |
| **2️⃣ 大语言模型（LLM）训练/推理/安全** | 【4】Rethinking Fine‑Tuning when Scaling Test‑Time Compute、【16】LLM Unlearning via Neural Activation Redirection（LUNAR）、【17】Memory‑Efficient Randomized Subspace Optimization、【79】HRP: High‑Rank Preheating for LoRA、【86】Curvature Tuning、【87】SHARP、【94】TransMLA、【112】Overparameterization in Continual Learning、【115】FlexControl | ① 发现交叉熵训练会导致模型在 Pass@N 搜索中 **过度自信**，提出 **限制置信度的改进损失** 以提升数学推理；② LUNAR 通过 **激活重定向** 实现高效、可控的知识擦除，仅需单个下投影矩阵，实现 20× 参数更新速度提升；③ Randomized Subspace 方法在每步随机子空间内优化，显著压缩激活和 Adam 状态的显存；④ HRP 通过高秩预热捕获 LoRA 目标方向的主奇异向量，理论上证明期望微调性能提升；⑤ Curvature Tuning 在激活函数中注入单一曲率超参数，实现 **训练‑自由的模型调节**，在鲁棒性上得到 1000% 以上提升；⑥ SHARP 通过相邻层参数共享并用低秩恢复层恢复性能，使 Llama2‑7B 推理存储降低 42%，速度提升 42%；⑦ TransMLA 将 GQA‑式 KV‑缓存压缩 93% 并兼容 DeepSeek 优化；⑧ 体系化分析表明 **过参数化本身可抑制灾难遗忘**（不需要专门的 CL 技术）。 |
| **3️⃣ 基于 **Diffusion** 与 **Flow** 的生成模型** | 【9】Vision NN Pruning via Screening、【34】Neural Flow Samplers with Shortcut Models、【43】CapyMOA（流式学习库）、【57】Diffusion‑LAM、【64】Single‑Step Consistent Diffusion Samplers、【65】Generative Modeling with Bayesian Sample Inference、【68】Time2Lang、【89】Classifier‑Free Guidance 高维分析、【106】DiffRatio、【107】Greed is Good（统一指导框架） | ① 通过 **F‑统计量筛选** 实现分类任务的 10× 参数削减；② 引入 **velocity‑driven SMC + control variates** 的流采样器，显著降低分区估计方差；③ Diffusion‑LAM 用 **条件扩散 + 边界条件** 进行区域天气预报，展示了对局部气象数据的高质量概率预测；④ 单步一致采样器通过 **蒸馏 + 自洽损失** 仅用 <1% 的网络评估即生成高保真样本；⑤ 将 **贝叶斯流密度比** 视角统一于扩散与 BFN，并在 ImageNet 上取得 SOTA 采样质量；⑥ Time2Lang 直接把 **时序预训练模型（TFM）** 的向量映射到 LLM 表示，省去文本化阶段，保持近恒定推理时延；⑦ 高维分析证明在无限维度下 **CFG** 不会改变目标分布，从而支持 **非线性 CFG** 的鲁棒性提升；⑧ DiffRatio 用 **密度比梯度** 替代双教师得分差，实现单步扩散的显著质量提升并提供自然的验证器。 |
| **4️⃣ 多模态融合与表征学习** | 【5】PedCA‑FT（EHR 融合 Transformer）、【7】Tab2Visual、【21】NAROCE（复杂事件检测）、【31】OpenGrok（SNS 处理）、【32】Learnable Residual‑Based Latent Denoising、【41】MoENAS（公平鲁棒 Edge‑DNN）、【45】Logarithmic Regret for KL‑Regularized RL、【52】Unified Graph Networks（UGN）、【59】HGTUL、【69】Resilient Contrastive Pre‑training、【73】Causal Additive Models、【84】Optimistic Interior‑Point Testing、【92】BalanceKV（流式 Attention 近似） | ① PedCA‑FT 用双 Transformer（表格 + 文本）捕捉儿科危重监护中高维风险因子交互，在 CHOA‑CICU 数据集上 5 项指标全优；② Tab2Visual 将异构表格映射为图像并利用 **图像增强 + 迁移学习** 在数据稀缺的医疗表格分类任务中显著领先传统方法；③ NAROCE 将 **规则学习 + 适配器** 分离复杂事件（CE）规则推理与原始传感器映射，降低标注成本并在城市/医疗场景中实现 2× 数据效率提升；④ OpenGrok 通过 **对比预训练模型的实例关系变化** 检测数据所有权，p‑值显著低于 0.05，覆盖 SimCLR、BYOL、MoCo 等 5 大框架；⑤ MoENAS 在 edge‑DNN 设计中加入 **公平/鲁棒度多目标** 优化，显著压缩不同肤色间的 14% 准确率差距；⑥ HGTUL 引入 **超图注意力网络** 捕获轨迹的高阶共现关系，并用 **数据平衡模块** 解决用户类别不平衡；⑦ Resilient Contrastive Pre‑training 通过 **因果干预** 抑制概念漂移对特征表示的偏置；⑧ BalanceKV 在 **流式注意力** 中利用 Banaszczyk 向量平衡理论实现低内存、低误差的 K‑V 近似。 |
| **5️⃣ 解释性、可解释AI 与因果推断** | 【3】Feature Importance Depends on Data Properties、【22】Variational Learning Induces Adaptive Label Smoothing、【27】Supervised Contrastive Block Disentanglement、【40】SAWA（Sample Weight Averaging）、【45】Logarithmic Regret for KL‑Regularized RL、【70】Distributed Value Decomposition Networks、【73】Causal Additive Models、【74】Causal Imitation Learning、【80】Arctic Melt Attribution、【90】Heat Demand Forecasting with Attention、【103】Graph‑LED（流体动力）、【111】Initialization Matters (FL) | ① 系统实验表明 **局部解释器**（如 SHAP、LIME）在不同数据属性（噪声、相关性）下会产生极大偏差，提供了方法选择指南；② 变分学习自然产生 **自适应标签平滑**，改善了噪声标签与分布迁移的鲁棒性；③ SCBD 使用 **监督对比学习** 同时学习 **兴趣** 与 **噪声** 两个嵌入，显著提升跨域（Camelyon‑17，单细胞）泛化；④ SAWA 通过 **样本权重平均** 降低再加权 OOD 学习的方差，提高了协变量转移下的稳健预测；⑤ Causal Additive Models 给出 **未观测因果/背门路径** 下的可辨识条件并提供完整搜索算法；⑥ 通过因果工具变量重构的 **Causal Imitation Learning** 在有隐藏混杂的专家示范数据中取得显著优势；⑦ 对 **北极融雪** 进行多模型特征归因，揭示气候变量与物理模型之间的因果贡献；⑧ Graph‑LED 将 **GNN + 注意力时序** 用于复杂流体的有效动力学学习，验证了跨尺度物理建模的可解释性。 |
| **6️⃣ 优化器、训练加速与资源管理** | 【6】MatrixKAN、【12】SAFE‑NET（PINN 特征工程）、【18】Simplifying Adversarially Robust PAC Learning、【48】Improving Adaptive Moment Optim via Preconditioner Diagonalization、【56】Training Deep Models with Norm‑Constrained LMOs、【58】Instance‑dependent Early Stopping、【61】Transformers Learn Sparse XOR, 【66】SEMU（SVD‑based Unlearning）、【71】Consistency Training with Physical Constraints、【83】Optimizing LLM via Structured Fisher Approximation、【85】DarwinLM（进化结构化剪枝） | ① MatrixKAN 用 **矩阵化 B‑样条** 并行化，实现对高阶 B‑样条的 40× 加速；② SAFE‑NET 只用单层、Fourier 特征 + 简化优化器，即可在 PINN 任务上 **30% 更快收敛** 且误差降低 10⁻³ 级别；③ 通过 **预条件对角化** 改进 Adam，在 LLaMA 上实现 **2×** 收敛加速；④ LMO‑基优化框架 **Scion** 只保留单套权重/梯度，兼容 half‑precision，显著提升 nanoGPT 训练速度；⑤ Instance‑dependent Early Stopping 通过 **二阶损失波动** 判定已掌握实例，削减 10‑50% 的反向传播计算；⑥ SAM（Sparse Attention）+ Mamba‑SSM 在 MAAT 中实现对长序列异常的高效捕获；⑦ DarwinLM 通过 **进化搜索 + 多阶段轻量微调** 达到 SOTA 结构化剪枝，训练数据需求仅 1/5。 |
| **7️⃣ 联邦学习、分布式与去中心化** | 【44】FedAPA、【82】PFedDST、【100】RESIST、【109】Privacy‑Preserving FL with DP Accountant、【111】Initialization Matters (FL)、【124】(未列出) 等 | ① FedAPA 在服务器端 **梯度驱动的聚合权重** 自适应更新，已在 10+基准上超过 10 种 PFL 方法；② PFedDST 通过 **通信分数（损失+相似度+频次）** 实现去中心化对等选择，显著提升收敛速度；③ RESIST 采用 **多步共识梯度 + 鲁棒统计筛选** 抵御中间人攻击，实现强收敛保证；④ 隐私框架结合 **固定显存 DP** 方法，在 BERT‑LLM 微调中仅牺牲 1‑2% 精度即可满足 $\epsilon=6\sim10$ 的隐私预算。 |
| **8️⃣ 图神经网络与图学习** | 【52】Unified Graph Networks、【99】GRM（生成风险最小化），【84】Optimistic KL‑regularized RL（与图结构关联），【105】Heterogeneous Multi‑agent Multi‑armed Bandits on SBM（图结构） | ① UGN 用 **GCN + Conv2D** 把图结构映射到统一特征空间，统一 6 大图任务，与 SOTA 基准在 10/12 数据集上显著领先；② GRM 通过 **生成式子图** 替代手工抽取 invariant subgraph，实现 OOD 图分类的统计优势；③ 通过 **非退化的内部点方法**（Optimistic interior point）实现 KL‑正则化上下文带宽的快速累积，兼具理论与实践。 |
| **9️⃣ 其他新兴方向** | **自监督对抗生成**（【69】RCP）、**海量预训练模型自检**（【63】ACD）、**复杂事件检测**（【21】NAROCE）、**医学/健康时序融合**（【68】Time2Lang、【90】Heat Demand），以及**超大规模模型的硬件友好设计**（【62】LASP‑2、【92】BalanceKV、【94】TransMLA）等。 |

---

## 二、细分领域核心论文概述

下面按主题逐篇罗列每篇论文的**核心贡献、技术特点、实验任务与主要结果**。为方便阅读，已按主题顺序排列，每篇均保留原始专有名词、模型与数据集名称。

### 1. 多臂强化学习 / 在线学习

| 编号 | 题目 | 核心贡献 | 方法要点 | 实验/数据 | 关键结果 |
|------|------|----------|----------|-----------|----------|
| **[1]** | *Small steps no more: Global convergence of stochastic gradient bandits for arbitrary learning rates* | 首次证明 **任意常数学习率** 的 stochastic gradient bandit **几乎必然收敛到全局最优策略**。 | 通过 **动作采样率** 与 **累计进度‑噪声关系** 的新分析，摆脱平滑性/噪声控制假设。 | 标准 Bandit 环境（Bernoulli、Gaussian）以及 **非光滑、噪声失控** 场景。 | 收敛速度与学习率无关，实验验证即使在极端噪声下也能保持 99% 以上的最优选择率。 |
| **[11]** | *Fixed‑Confidence Best Arm Identification with Decreasing Variance* | 针对 **随时间方差递减** 的高斯臂奖励，提出两种 **最小
