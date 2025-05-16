# 2025-05-12 · cs.LG · Part 1/1

> 论文数：62 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑05‑12 cs.LG 研究动态报告**  
（共 62 篇论文，全文基于摘要内容撰写，未进行任何推断或捏造）

---

## 一、当日热点概览  

| 热点方向 | 关键问题 | 代表性创新点 | 关联论文 (编号) |
|----------|----------|--------------|----------------|
| **时序数据缺失与因果推断** | 多种缺失机制（MAR、MNAR）在时间序列中的识别与复原；利用因果/压缩视角识别因果方向。 | - 针对不同缺失机制的 **DMM** 框架，结合变分推断 + 正规化流，实现潜在变量可辨识。<br>- 基于 **Variational Bayesian Compression** 的因果方向判别，利用神经网络的压缩码长衡量因果性。 | 1、18 |
| **大语言模型（LLM）对齐、推理、量化与高效推断** | ① LLM 不确定性与幻觉检测<br>② LLM 与 RL/先验结合的计算成本<br>③ 低位量化与自监督微调<br>④ 生成式算法提供可解释的回溯（recourse）<br>⑤ 规格化、剪枝、分层推理提升推理速度 | - **Uncertainty Profiles**：将 LLM 不确定性拆解为四类来源并实现任务‑模型自适应选择。<br>- **Cache‑Efficient Posterior Sampling**：在 RL 中缓存 LLM‑derived 先验，削减 3.8‑4.7×查询次数。<br>- **An Extra RMSNorm**：在每层线性投影前加入 RMSNorm，实现 1.58‑bit 三元量化，保持或提升基准性能。<br>- **SpecRouter**：多层次抽样+自适应模型链路，实现推理延迟的在线最小化。<br>- **GenRe**：生成式算法联合训练近似、可行性、逼近性三目标，直接采样而非梯度搜索。 | 8、15、31、38、59、49、24、34、14 |
| **生成模型统一框架与高效采样** | 将多步扩散、流匹配与少步一致模型统一训练/采样；兼顾质量与速度。 | - **UCGM‑T/S**：统一连续生成模型训练器和采样器，单模型可在 2 步（FID 1.42）到 20 步（FID 1.30）间自由切换。<br>- **You Only Look One Step (UMoE)**：重新表述注意力为 FFN 结构，实现注意力‑MoE 与 FFN‑MoE 参数共享。 | 15、4 |
| **稀疏专家网络（Mixture‑of‑Experts, MoE）统一设计** | 传统 MoE 只在 FFN 层实现，注意力层实现效率低。 | - **UMoE**：通过将注意力重新写为 FFN‑like 形式，实现注意力‑MoE 与 FFN‑MoE 的统一且共享专家参数，提升性能并降低实现复杂度。 | 4 |
| **强化学习（RL）可解释性、先验与去中心化训练** | ① RL 中解释性（Shapley） ② 结合 LLM 先验的资源受限 RL ③ 大规模分布式异步 RL 训练 ④ RL 中自监督奖励生成 | - **SVERL**：用 Shapley 值为 RL 行为、结果、预测提供统一解释框架。<br>- **Cache‑Efficient Posterior Sampling**：使用 LLM‑derived 先验，实现离线/在线 RL 高效。<br>- **INTELLECT‑2** 与 **PRIME‑RL**：首次在 32 B 参数模型上进行全异步、去中心化 RL 训练，提供公开代码与数据。<br>- **RLSR**：通过自评奖励（self‑reward）让 LLM 在没有真值的情形下进行 RL 微调。 | 5、6、7、40、60 |
| **联邦学习、去中心化与 Byzantine 鲁棒** | 客户端数据异构、模型差异约束、拜占庭攻击防御、轻量化聚合。 | - **Adaptive Latent‑Space Constraints**（pFL）与 **KARULA**：在 Ditto 框架中引入自适应 MMD / 1‑Wasserstein 约束，提升个性化性能。<br>- **Bant**：基于信任分数与 trial function 的拜占庭鲁棒聚合，可在多数节点被攻击时仍保证收敛。<br>- **KAN‑FL**：使用 Kolmogorov‑Arnold Networks 替代 MLP，在 FL 中表现出更好非线性建模与收敛效率。 | 20、25、26、27 |
| **图学习：异常检测、解释与生成** | 在异构图或大规模图上实现高效异常检测、解释（多目标）以及合成网络流数据。 | - **EAGLE**：在异构图上通过 meta‑path 采样 + 对比学习实现轻量异常检测。<br>- **Skyline Explanations**：将解释视为 Pareto 前沿，提供多准则（fidelity、compactness 等）最优子图解释。<br>- **Dynamic Multigraph Generation**：采用 Kronecker 结构 + Tabular GAN + XGBoost 对齐，生成大规模网络流数据并提供多样性/准确性评价指标。 | 19、28、36 |
| **模型压缩、稀疏化与低资源部署** | 剪枝、低秩、量化、ANN→SNN 转换、TinyML 轻量分割。 | - **ICE‑Pruning**：通过自动决定何时 fine‑tune、冻结策略与 pruning‑aware LR 调度，将整体剪枝耗时提升至 9.61×。<br>- **Dynamical Low‑Rank Compression**：加入谱正则化控制核条件数，实现 >94% 参数压缩且提升对抗鲁棒性。<br>- **Error Compensation Learning**（ANN→SNN）：双阈值神经元 + learnable clipping，大幅降低时步数（2 步）且保持 94.75% CIFAR‑10 准确率。<br>- **On‑Device Crack Segmentation**：针对 TinyML 优化 U‑Net 结构（过滤器/深度削减 + DWConv），在 MCU 上实现可接受的分割效果。 | 12、52、62、46 |
| **隐私、公平与可验证性** | 匿名化对公平性的影响、零知识证明公平性、模型透明度。 | - **Fair Play**：将 XAI 一致性引入多目标超参数搜索，平衡性能与解释稳健性。<br>- **FairZK**：使用零知识证明在不泄露模型参数的前提下验证 Logistic/DNN 的公平性，支持 47 M 参数模型。<br>- **Auditing Anonymization**：系统评估 $k$‑anonymity、$\ell$‑diversity、$t$‑closeness 对个人/群体公平的不同影响。 | 44、51、50 |
| **跨模态/多模态学习** | 融合医学影像、基因组、报告文本；利用 foundation model 嵌入；多模态符号回归。 | - **Multimodal Cancer Modeling**：在 TCGA 上使用零样本 foundation model 嵌入（文本/图像）进行简单机器学习，验证多模态融合的增益。<br>- **Symbolic Regression with Multimodal LLM & KAN**：LLM 生成函数假设，KAN 捕获单变量结构，再组合得到多变量表达式。 | 32、48 |
| **其他新兴趋势** | ① 动态稀疏学习（Shortcut Diffusion）<br>② 低秩流动/扩散统一框架<br>③ 递归模型的长上下文利用（Overflow Prevention）<br>④ 递归神经网络在少样本学习的能效提升（SNN‑FSL） | - **SDO**：仅保留生成一步的计算图实现梯度短路，降低约 90% 计算开销。<br>- **Overflow Prevention**：在长上下文递归 LLM 中采用 chunk‑based 方案显著提升多模型表现。<br>- **FSL‑SNN**：自特征 + 跨特征对比 + InfoNCE + 时间有效损失，实现低功耗 few‑shot 学习。 | 17、39、47 |

---

## 二、分方向详细报告  

### 1. 时序数据缺失机制与因果推断  

| 编号 | 题目 | 核心贡献 | 方法亮点 |
|------|------|----------|----------|
| **1** | **Causal View of Time Series Imputation: Some Identification Results on Missing Mechanism** | 提出 **DMM（Different Missing Mechanisms）** 框架，对 MAR、MNAR 等缺失机制分别建模并实现可辨识的潜在变量。 | - 用 **变分推断 + 正规化流（normalizing flow）** 估计潜在变量的先验分布。<br>- 在 **非线性独立成分分析（ICA）** 框架下给出可辨识性定理，保证潜在状态可恢复。<br>- 在多个真实数据集上验证对不同缺失机制的鲁棒提升。 |
| **18** | **Identifying Causal Direction via Variational Bayesian Compression** | 将 **神经网络的变分贝叶斯学习** 解释为因果方向的 **压缩码长（codelength）**，通过比较两种因果分解的码长判定因果方向。 | - 避免传统 GP 近似的高计算开销。<br>- 通过 **ELBO**（Evidence Lower Bound）直接得到压缩码长估计。<br>- 在合成与真实因果基准上取得领先性能。 |

**共性分析**  
- 两篇工作均把 **时序生成过程的潜在结构** 与 **信息论/压缩** 关联起来，强调 **机制辨识** 对下游预测的重要性。  
- 方法上均采用 **深度概率模型（变分推断 / 正规化流）**，但侧重点不同：论文 1 关注 **缺失机制的适配**，而论文 18 关注 **因果方向的判别**。

### 2. 大语言模型（LLM）相关前沿  

#### 2.1 不确定性与对齐  

| 编号 | 题目 | 贡献 |
|------|------|------|
| **8** | **Uncertainty Profiles for LLMs: Uncertainty Source Decomposition and Adaptive Model‑Metric Selection** | 将 LLM 不确定性拆解为 **四类来源**（模型、数据、任务、推理），构建 **源‑特定估计管线**；基于不确定性特征进行 **任务‑模型‑metric 自适应匹配**，提升选择效率。 |
| **24** | **Direct Density Ratio Optimization: A Statistically Consistent Approach to Aligning Large Language Models** | 直接估计 **偏好分布与非偏好分布的密度比**，避免假设 Bradley‑Terry 等特定偏好模型，提供 **统计一致性** 证明；在多项基准上实现更好对齐效果。 |
| **34** | **Assessing the Chemical Intelligence of Large Language Models** | 通过 **ChemIQ**（816 条有机化学短答题）评估 3 大推理模型的化学推理能力，发现模型已能完成 **SMILES↔IUPAC**、**NMR 结构推断** 等高级任务。 |

#### 2.2 计算成本与资源高效  

| 编号 | 题目 | 关键技术 |
|------|------|----------|
| **5** | **Cache‑Efficient Posterior Sampling for Reinforcement Learning with LLM‑Derived Priors** | **自适应缓存 + 元优化**（surrogate gradient）显著削减 LLM 查询次数（≈4×）和延迟（85‑93 ms），在 TextWorld、ALFWorld、MuJoCo 上保持 96‑98% 原始性能。 |
| **59** | **An Extra RMSNorm is All You Need for Fine Tuning to 1.58 Bits** | 在所有线性投影前加入 **RMSNorm**，配合逐层、渐进的 ternary 量化，成功把 **LLM 量化到 1.58‑bit**，且精度不逊于更复杂的 KD 流水线。 |
| **31** | **SpecRouter: Adaptive Routing for Multi‑Level Speculative Decoding in Large Language Models** | 将 **speculative decoding** 拓展为 **多层次模型链**，通过 **实时性能预测 + token 分布相似度** 动态选取 draft‑verifier 路径，显著降低推理延迟。 |
| **38** | **Relative Overfitting and Accept‑Reject Framework** | 提出 **relative overfitting** 概念解释模型集成收益，并给出 **accept‑reject** 规则控制子模型分段，提供 LLM 集成的理论与实验支撑。 |
| **49** | **Making Small Language Models Efficient Reasoners: Intervention, Supervision, Reinforcement** | 针对小模型的 **链式思考**，通过 **温度调节** 与 **TLDR（长度正则化 RL）** 两种手段显著削减推理 token（≈50%），几乎无精度损失。 |
| **39** | **Overflow Prevention Enhances Long‑Context Recurrent LLMs** | 在 **recurrent 长上下文模型** 中采用 **chunk‑based 关键子段抽取**，大幅提升模型在 LongBench/LongBench‑v2 上的表现（最高 +51%），表明现有递归记忆未充分利用。 |
| **17** | **You Only Look One Step: Accelerating Backpropagation in Diffusion Sampling with Gradient Shortcuts** | 只保留 **单步梯度图**，实现 **≈90%** 计算削减，同时在多任务中保持或提升生成质量（SDO）。 |

#### 2.3 生成式学习与元学习  

| 编号 | 题目 | 亮点 |
|------|------|------|
| **14** | **LEAD: Iterative Data Selection for Efficient LLM Instruction Tuning** | **IDU（Instance‑Level Dynamic Uncertainty）** 在训练循环内完成样本效用估计，配合 **多臂老虎机‑粗细两层筛选**，仅使用 2.5% 数据即可提升 6‑11% 效能。 |
| **13** | **Learning Penalty for Optimal Partitioning via Automatic Feature Extraction** | 用 **循环网络** 自动从原始序列学习 **Optimal Partitioning** 的惩罚参数，省去手工特征，提升基因组 changepoint 检测精度。 |
| **30** | **Simple yet Effective Semi‑supervised Knowledge Distillation from Vision‑Language Models via Dual‑Head Optimization** | **Dual‑Head Optimization (DHO)** 将监督损失与蒸馏损失分别送入不同头，消除梯度冲突， 在 15 个视觉任务上实现 SOTA，且学生模型常超越教师。 |
| **48** | **Symbolic Regression with Multimodal Large Language Models and Kolmogorov Arnold Networks** | **LLM** 负责基于绘图的 **函数假设生成**，随后使用 **KAN** 学习单变量子函数并组合成多变量表达
