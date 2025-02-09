# 2025-02-05 · cs.LG · Part 1/1

> 论文数：109 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑02‑05 cs.LG 当日研究动态报告**  
（共 109 篇论文，全部标题/摘要已收录，以下分析严格依据原文，未作任何杜撰）

---

## 一、整体热点概览

| 主题 | 代表论文（篇号） | 关键技术关键词 |
|------|-------------------|----------------|
| **LLM 计算效率、参数高效微调与对齐** | 3、4、11、27、30、52、69、94、105、107 | 并行层对、样本加权、Prompt‑PCA、Zero‑Init‑Attention、RepLoRA、DiZO、LoCA、Entropy‑Adaptive‑Decoding、QuantSpec |
| **生成式模型（Diffusion / LLM）加速、对齐与审计** | 3、17、19、20、21、72、73、74、84、89 | Consistency‑Distillation、Analytic‑Precond、Fast‑T2T、Direct‑Distributional‑Optimization、分布级审计、Path‑Planning、TD‑M(PC)²、Code‑Simulation、PAC Learner、AI vs Classic CO |
| **强化学习 / 元学习 / 任务自适应** | 2、7、8、15、16、33、34、53、55、57、71、73、79、84、85、89、90 | 个人化预测解释、Task‑Aware‑Virtual‑Training、Wolfpack‑Attack / WALL、组合臂 (Bandit) + Change‑Point、Hypothesis‑Space‑Batch‑Cutting、后动作上下文 BAI、通信‑高效 FL、Multi‑Source‑Free GATA、可穿戴 HAR scaling、Symbolic Regression (Sym‑Q)、RL‑Critic (CTRL)、TD‑MPC 改进、Bilevel‑ZOFO、私有化 SGD、AI vs 经典 CO |
| **图神经网络 / 时空图 / 多模态图学习** | 22、28、29、43、49、62、68、99 | TGB‑Seq、特征流映射、GraphATA、SpaceGNN、RiemannGFM、Temporal‑Graph Benchmark、Schema‑Guided Scene‑Graph (SG²)、软传感器 GNN |
| **时间序列表示学习 & 多模态时序** | 12、18、50、58、61、76、80 | MobiCLR、TopoCL、GTM、MOIRAI、CAPE、MTLinear、(GG) MoE |
| **多模态 / 结构化 / 分子 / 机器人** | 1、5、41、42、68、93、100 | OpenSTARLab、Mol‑LLM、SymmBFN、PICBench、Schema‑Guided Scene‑Graph、Functional 3D Scene、OutfitGAN |
| **隐私、鲁棒性与安全** | 13、21、45、71、85、88、89、104、106、108 | Privacy Tokens、分布级审计、特征退化、线性探针检测、DP‑ShuffleG、模型审计综述、AI vs Classic CO防御、Robust MoE、广告排名 UKDSL、数据清洗自动化 |
| **可解释性、因果/逻辑干预** | 27、28、31、60、82、86、87、90 | Zero‑Init‑Attention 理论、特征流跨层映射、EnKF = Matheron、Self‑Explaining NN、Logical‑Implication‑Steering、GoLU、Dynamic‑Sparse‑Training、SPDE 期望估计 |
| **评测、基准、可靠性** | 2、22、25、70、92、95、96、101、103、105、107 | 统一个人化评估、TGB‑Seq、xai_evals、Platinum Benchmarks、GCLIP、DiffListener、CTR‑Driven PIC、EEG‑MI 连续学习、FAIR‑Earth、Entropy‑Adaptive‑Decoding、QuantSpec |
| **理论/方法论突破** | 31、34、36、38、47、56、64、84、86、94、102、104、110 | EnKF 与 Matheron、E‑3SFC 压缩、Bellman Error Centering、灾难机器学习模型、Value‑Iteration L² 分析、Probit‑Softmax 替代、PRCut、Optimal PAC Learner、GoLU、LoCA、Convolution‑Based Converter、Robust MoE Dual‑Model、统一知识蒸馏+半监督框架 |

> **整体趋势**：在 **资源受限** 与 **安全合规** 双重驱动下，模型 **压缩、并行化、低秩/频域微调** 以及 **一致性蒸馏** 成为核心技术；与此同时 **对齐/解释**、**跨模态结构利用** 与 **隐私审计** 逐步从 “副产品” 走向 **独立研究方向**。在 **强化学习与元学习** 中，**任务感知的虚拟训练**、**对抗攻击防御** 与 **多任务/多源迁移** 越来越受到关注。**时序/图/分子** 等结构化数据的 **多模态统一表示** 正在形成 **“通用图/时序基模型”(GNN/Transformer‑based foundation models)** 的雏形。

---

## 二、模型高效与参数高效微调（热点 ①）

| 论文 | 主要贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **3** *Leveraging the true depth of LLMs* | 通过 **并行评估相邻层对**（layer‑pair parallelism）在 **不再训练** 的前提下提升推理吞吐量。 | 将 **连续层对** 合并为并行子图，保持 1.19× 吞吐提升，仅 1.5% 精度下降；轻量微调可恢复部分精度。 | Llama‑2‑7B 对标基准，展示了大规模 LLM 部署的 **高效推理** 方案。 |
| **4** *Upweighting Easy Samples in Fine‑Tuning Mitigates Forgetting* | 在 **样本空间** 通过 **预训练模型的 loss** 对易样本加权，抑制 **灾难性遗忘**。 | 只需 **loss‑based sample weighting**，与参数/梯度方法正交；线性理论分析表明在子空间停滞学习。 | 在 Gemma‑2‑2B → MetaMathQA 微调实验中，仅 0.8% 失准，保持 5.4% 预训练数据精度。 |
| **11** *SPARC* | **PCA‑驱动 Prompt‑Adaptation**，在 **低维子空间** 中优化提示，仅调 0.04% 参数。结合 **LoRA** 后可在 **SuperGLUE** 中实现 **100%** 知识保留且提升精度。 | 通过 **主成分** 找到高信息子空间，显著降低计算，保持预训练知识。 | 实验证明在 **任务‑增量** 与 **领域‑增量** 环境中表现优秀。 |
| **27** *On Zero‑Initialized Attention* | 对 **Zero‑Init‑Attention**（LLaMA‑Adapter）进行 **理论解释**，证明其等价于 **Mixture‑of‑Experts**；给出 **最优线性/非线性 Prompt 与 Gating** 估计方法。 | 证明 **非线性 Prompt** 更灵活；实验验证在 LLaMA‑Adapter 基准上 **非线性 Prompt** 超越线性。 | 对比多种 LLM 基线，表现更稳健，尤其在 **少量数据** 场景。 |
| **30** *RepLoRA* | 将 LoRA 与 **Mixture‑of‑Experts** 视角结合，提出 **Reparameterized LoRA (RepLoRA)**——在 LoRA 矩阵外加轻量 MLP。 | 证明 **重参数化** 将样本复杂度从指数降至多项式；在 **数据稀缺** 环境下提升 40% 效能。 | 实验覆盖 NLU、CV、生成等任务，显示 **30%** 训练数据可达到原 LoRA 性能。 |
| **52** *Harmony in Divergence* | 通过 **层级发散分析**，提出 **Divergence‑driven Zeroth‑Order (DiZO)** 优化。层级投影使 ZO 更新在 **每层尺度** 上匹配 FO 更新特性。 | 大幅降低迭代次数，GPU 时长下降 48%；在 RoBERTa‑large、OPT‑系列、Llama‑系列上 **超越 FO 微调**。 | 公开代码，兼容常见 PEFT 框架。 |
| **69** *Adapt‑Pruner* | **自适应结构剪枝**（层级 adapt‑prune）+ **增量微调**，在 **LLaMA‑3.1‑8B** 上实现 **1‑7%** 准确率提升；在 **MobileLLM‑125M** 上等效于 **600M** 参数模型，仅 200× 数据量。 | 通过 **层‑级适配比例** 动态决定剪枝率，兼顾 **非线性与结构化稀疏**。 | 对比 LLM‑Pruner、FLAP、SliceGPT，显著优于所有基准。 |
| **94** *LoCA* | 利用 **逆离散余弦变换 (iDCT)** 在频域对 LoRA 进行 **位置感知余弦适配**，动态选择**最有信息的频率**。 | 频域分解的表达能力 **超越** 低秩分解；通过 **有限差分** 估计梯度，保持与 LoRA 相近的计算开销。 | 在多语言、视觉微调任务上实现 **更高参数效率** 与 **相近/更好性能**。 |
| **105** *Entropy Adaptive Decoding* | **基于输出熵** 动态在 **小/大模型** 之间切换，仅在不确定区域使用大模型。 | 在 **MATH** 基准上保留 96.7%（LLaMA‑11B）性能，仅使用 **43%** 的令牌，大幅降低算力。 | 同样在 Qwen 系列上验证 **67%** 推理成本下降。 |
| **107** *QuantSpec* | **自监督 Speculative Decoding**：草稿模型共享架构但使用 **4‑bit 量化 KV 缓存** 与 **权重**，保持 >90% 接受率且 **2.5×** 加速。 | 通过 **层次化 KV 量化** 绕过 KV 缓存瓶颈，兼容长上下文。 | 与 Sparse‑KV 方法对比，显著提升速度与内存利用。 |

**共性**：均聚焦 **在保持模型能力的前提下降低 **算力/显存/微调代价**。差异点在 **加速维度**（并行层、频域、稀疏、低位量化、动态模型切换）以及 **是否需要额外微调**（如 DiZO、RepLoRA 需轻量微调）。

---

## 三、生成式模型加速、对齐与审计（热点 ②）

| 论文 | 关键创新 | 对齐/审计机制 | 实验亮点 |
|------|----------|----------------|----------|
| **3**（已列） | 层对并行 | — | 1.19× 吞吐 |
| **17** *Elucidating the Preconditioning in Consistency Distillation* | **Analytic‑Precond**：基于 **teacher ODE trajectory** 的解析预条件，提升 **2‑3×** 训练速度。 | 通过减小 **consistency gap**，保证学生轨迹更贴近教师。 | 在多数据集上对 **Consistency Trajectory Models** 证明显著加速。 |
| **19** *Fast T2T* | **Optimization Consistency**：直接学习 **噪声层 → 最优解** 的映射；结合 **gradient‑search**的 **T2T** 框架。 | 在 **Traveling Salesman** 与 **MIS** 上单步生成即可超越数百步的 SOTA 扩散模型。 | 速度提升 **10‑30×**，质量仍高于 LKH（受限时间预算）。 |
| **20** *Direct Distributional Optimization* | 将 **Diffusion 对齐** 转化为 **正则化分布优化**，使用 **Dual Averaging** 与 **Doob’s h‑transform** 直接采样。 | 对齐任务（RLHF、DPO、KTO）提供 **可证明收敛** 与 **采样误差界**。 | 在合成 & 图像数据上验证 DPO 目标的有效性。 |
| **21** *Distributional Statistics Restore Training Data Auditability* | 发现 **Distillation** 后仍保留 **分布级记忆**；提出 **Kernel‑based distribution discrepancy** 检测 **未经授权的训练数据**。 | 通过 **统计距离** 判断学生生成分布是否更接近某候选数据集。 | 在多个 **Distillation** 设置下均能检测出少量未授权样本，填补 **模型洗钱** 的审计空白。 |
| **72** *Path Planning for Masked Diffusion Model Sampling* | **P2**：**计划‑去噪** 双阶段采样，允许 **已掩码
