# 2024-05-11 · cs.LG · Part 1/1

> 论文数：33 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑05‑11 cs.LG 当日研究动态报告  

**数据来源**：本报告基于 arXiv 当日（2024‑05‑11）cs.LG 类别下全部 33 篇论文的标题与摘要，严格遵循原文信息，不进行任何捏造或超出摘要的推断。  

---

## Ⅰ 整体热点概览  

| 主题 | 涉及篇数 | 代表性关键词 |
|------|----------|--------------|
| **鲁棒学习 / 噪声/偏差数据** | 7（[1],[2],[10],[12],[16],[33],[5]） | noisy label, over‑fitting, de‑singularity, open‑set, federated heterogeneity, binary CNN, granular‑ball |
| **公平性与偏见消除** | 3（[6],[17],[30]） | fairness in RL, graph‑fairness, catastrophic forgetting (公平/可解释性) |
| **图神经网络（GNN）解释/时序建模** | 4（[8],[11],[29],[31]） | human‑centered explanation, dynamic GNN, heterogeneous HIN, LLM‑encoded expert knowledge |
| **时序／序列建模（包括因果、点过程、预测）** | 6（[4],[13],[14],[19],[22],[27]） | non‑stationary causality, Rotary‑Position‑Embedding, signal‑decomposition, Mamba, reservoir‑kernel, diffusion neural operators |
| **神经算子 / 物理驱动学习** | 4（[7],[24],[27],[22]） | Wavelet Neural Operator, flame‑instability, diffusion‑based operator, reservoir motif |
| **元学习 / 任务选择 & 增量学习** | 3（[26],[30],[21]） | data‑efficient task selection, catastrophic forgetting survey, meta‑learning with noisy tasks |
| **隐私、差分隐私与安全** | 3（[18],[23],[32]） | local‑DP, LLM‑assisted chip design, adaptive knowledge distillation |
| **医学/健康预测** | 2（[15],[25]） | cancer survival (ResSurv), significant‑memory‑concern diagnosis |
| **其它创新模型** | 5（[20],[31],[33],[28],[29]） | hypercomplex inductive bias, LLM‑feature encoding, hybrid BCNN‑XGBoost, global minima of ReLU nets, continuous‑time HIN representation |

> **趋势概括**  
> 1. **从“更大、更深”向“更稳、更公平、更可解释”转型**——大量工作聚焦在噪声、偏差、开放集、异构资源等导致的模型不鲁棒问题；同时间，公平性、可解释性得到系统化的综述与新方法。  
> 2. **图/时序模型的统一框架探索**——结合 Hawkes 过程、动态中心性、异构注意力的 GNN 体系（如 SFDyG、CTRL）在实现高效、可伸缩的离线/在线学习。  
> 3. **“物理‑驱动机器学习”进入算子学习阶段**——从 Wavelet Neural Operator 到 Diffusion‑based Neural Operators、从参数化 Fourier Neural Operator 到 Reservoir‑Kernel Motif，展示了利用少量参数捕获 PDE 动态的强大潜力。  
> 4. **大模型（LLM、Diffusion）向专用任务渗透**——LLM 用于芯片设计安全、专家知识量化、特征构造；Diffusion 模型被改造为“概率神经算子”，体现了生成模型的跨域适配能力。  
> 5. **隐私与安全意识的同步提升**——在 LDP 下的自适应随机响应、AI‑辅助硬件设计的安全风险评估、以及自适应知识蒸馏的实例级权重调节，都在实践层面推动了安全可控的 AI 部署。

---

## Ⅱ 主题细分与代表性工作

### 1. 鲁棒学习、噪声与不平衡数据  

| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **[1] Reimplementation of Learning to Reweight Examples for Robust Deep Learning** | 复现 Ren et al. (2018) 的元学习加权框架，并在医学图像（皮肤癌）不平衡数据上验证。 | 采用 **meta‑training + 在线权重近似** 重新实现，展示在 toy‑problem 与真实不平衡图像任务上的有效性。 | 皮肤癌检测实验，验证对噪声标签和样本偏差的容错能力。 |
| **[2] Sharpness‑Aware Minimization for Evolutionary Feature Construction in Regression** | 将 **PAC‑Bayesian** 理论引入 **GP‑based 特征构造**，通过在函数空间最小化 “sharpness” 来抑制过拟合。 | 设计 **Sharpness Reduction Layer** 与 **cross‑validation loss + sharpness** 双目标优化；提供 **ensemble GP** 版本。 | 在 58 个真实回归数据集上超越标准 GP、XGBoost、LightGBM 等九种基线。 |
| **[10] A De‑singularity Subgradient Approach for the Extended Weber Location Problem** | 解决 **1 ≤ q < 2** 区间的奇点导致的迭代停滞（如 Weiszfeld）问题。 | **去奇点子梯度** 方法并给出完整收敛证明，进一步证明在最小点为奇点时 **超线性收敛**。 | 在真实机器学习场景中（未指明任务）展示了对 **q‑th power（1<q<2）** 成本函数的优势。 |
| **[12] Robust Semi‑supervised Learning by Wisely Leveraging Open‑set Data** | 提出 **WiseOpen**：依据 **梯度方差** 选取友好子集进行 Open‑set SSL 训练，避免全体开放集数据的负面干扰。 | 两种轻量变体：**低频更新** 与 **基于 loss 的选择**，降低计算开销。 | 在多种公开数据集上超过当前 SOTA 开放集 SSL 方法。 |
| **[16] Robust Model Aggregation for Heterogeneous Federated Learning: Analysis and Optimizations** | **T‑SFL** 框架：服务器按固定时间间隔聚合 **不同本地迭代次数** 的模型；提出 **Discriminative Model Selection (DMS)** 过滤低贡献客户端。 | 给出全局损失上界并基于该上界优化 **聚合权重**；实验表明 **延迟 ↓ 50%，精度 ↑ 3%**。 | MNIST、CIFAR‑10、Fashion‑MNIST、SVHN 等图像数据。 |
| **[33] ReActXGB: A Hybrid Binary Convolutional Neural Network Architecture** | 将 **XGBoost** 替换 ReActNet‑A 中的全连接层，形成 **二值 CNN + 树模型** 混合结构。 | 兼顾 **二值化加速** 与 **梯度提升树的非线性表达**，显著提升 **FashionMNIST** 上的 top‑1 精度（+1.47%）并降低 FLOPs。 | 实验显示 **模型大小 ↓ 1.02%，FLOPs ↓ 7.14%**。 |
| **[5] Generation of Granular‑Balls for Clustering Based on the Principle of Justifiable Granularity** | 通过 **coverage 与 specificity** 双指标构建 **Granular‑Ball (GB)** 质量函数，并用 **二叉树剪枝 + 异常检测** 生成最优 GB 集。 | 克服传统单指标阈值或贪心生成导致的分布失真；实现 **聚类准确率** 与 **NMI** 双提升。 | 在合成与公开数据集上验证效果。 |

**共性与差异**  
- **共性**：均聚焦 **数据质量（噪声/偏差/开放集）** 对模型泛化的负面影响，提出 **针对性权重或优化机制**（meta‑weight、sharpness、子梯度、梯度方差、时间驱动聚合）来提升鲁棒性。  
- **差异**：方法层面从 **元学习**（[1]）→ **进化/符号回归**（[2]）→ **凸优化子梯度**（[10]）→ **梯度方差抽样**（[12]）→ **时序聚合与模型选择**（[16]）→ **模型结构混合**（[33]）→ **聚类粒度设计**（[5]），体现了鲁棒性的 **算法层级、多模态、结构层面的多样化**。

### 2. 公平性、伦理与可解释性  

| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **[6] Fairness in Reinforcement Learning: A Survey** | 首次系统性梳理 **RL** 中公平性研究全景，覆盖公平出现的环节、定义、实现方法、单/多智能体、应用场景以及 **RLHF**（强化学习对齐）中的空白。 | 对比 **单一步骤公平**、**长期交互公平**；指出 **RLHF** 缺乏公平评价指标。 | 调研并归纳 近年 50+ 相关文献。 |
| **[17] Fair Graph Representation Learning via Sensitive Attribute Disentanglement** | 提出 **FairSAD**：通过 **Sensitive Attribute Disentanglement (SAD)** 将敏感信息解耦为独立子空间，并使用 **通道掩码** 动态抑制其影响。 | 与传统 “消除敏感特征” 不同，保留 **任务相关信息**，提升公平性与效用的双重表现。 | 在多个真实图数据集上显著优于 SOTA 公平 GNN 方法。 |
| **[30] A Methodology‑Oriented Study of Catastrophic Forgetting in Incremental Deep Neural Networks** | 对 **增量学习** 中 **灾难性遗忘** 的三大类方法（示例、记忆、网络）进行 **方法学比较**，提供统一的数学视角。 | 通过统一评估框架帮助研究者对比不同 CF 抑制技术，填补评测碎片化的空白。 | 综述并归纳大量增量学习论文，提供理论与实验指引。 |

**共性**：均围绕 **长期交互系统**（RL、增量学习、GNN）中的 **公平/记忆/解释** 问题展开，一方面指出 **现有技术的局限**（例如 RL 中对公平的定义缺失、GNN 中信息消除导致效用下降），另一方面提出 **结构化解耦或评估框架** 进行系统化改进。  

### 3. 图神经网络（GNN）解释与时序建模  

| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **[8] Design Requirements for Human‑Centered Graph Neural Network Explanations** | 基于两篇近年 GNN 解释工作，抽象出 **人本化设计需求**，并给出 **两个原型** 展示实现路径。 | 关注 **可理解性、交互性**，提出 **解释的可编辑、可比较、可追溯** 需求。 | 通过原型演示说明需求的可行性。 |
| **[11] Input Snapshots Fusion for Scalable Discrete‑Time Dynamic Graph Neural Networks (SFDyG)** | 将 **Hawkes 过程** 与 GNN 融合，将多个离散时间快照 **融合成单一时序图**，实现 **复杂度不随快照数线性增长**。 | **全批/小批训练** 均可，显著降低内存/计算；在 8 个动态图数据集上 **future link prediction** 超越现有方法。 |
| **[29] CTRL: Continuous‑Time Representation Learning on Temporal Heterogeneous Information Network** | 在 **异构时序图** 上统一 **异构注意力、Hawkes 过程、动态中心性** 三者，训练目标是 **子图预测**。 | 通过 **continuous‑time** 建模捕获 **高阶结构演化**；在 3 大基准上显著提升。 |
| **[31] Translating Expert Intuition into Quantifiable Features: Encode Investigator Domain Knowledge via LLM for Enhanced Predictive Analytics** | 利用 **LLM** 将专家经验转化为 **结构化特征**，可直接并入现有预测模型。 | 框架包括 **Prompt 设计 → 特征抽取 → 模型融合**，在若干风险评估任务上提升预测精度。 | 多案例实验表明 **特征层面** 的人类知识可量化并增益模型。 |

**共性**：这四篇工作都关注 **图结构数据的时间演化或解释需求**，分别从 **模型层面（SFDyG、CTRL）**、**解释需求（[8]）** 与 **人类知识融合（[31]）** 三个维度出发，形成 **模型‑解释‑知识闭环**。  

### 4. 时序、序列与因果建模  

| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **[4] Causal Inference from Slowly Varying Nonstationary Processes** | 在 **非平稳时间序列** 中，引入 **时间变化滤波器 + 稳定噪声** 的 **受限 SCM** ，利用 **演化谱** 估计实现因果识别。 | 适用于 **双变量与网络** 场景；通过 **非平滑滤波器** 的合成实验验证。 |
| **[13] RoTHP: Rotary Position Embedding‑based Transformer Hawkes Process** | 将 **Rotary Position Embedding** 引入 **Transformer Hawkes Process**，实现 **相对时间嵌入** 的 **平移不变** 与 **序列预测灵活性**。 | 理论证明 **相对时间嵌入** 保持 Hawkes 强度的不变性；实验表明在时间移动/噪声下鲁棒。 |
| **[14] Revisiting the Efficacy of Signal Decomposition in AI‑based Time Series Prediction** | 揭示 **数据处理中的未来标签泄漏** 问题，指出在严格因果（不泄漏）处理下，**信号分解** 对预测性能提升有限。 | 通过 **对比泄漏/非泄漏** 两种处理方式，提供 **方法论警示**。 |
| **[19] DTMamba : Dual Twin Mamba for Time Series Forecasting** | 将 **Mamba**（基于状态空间模型的长序列建模）用于 **双塔结构** 的时间序列预测，实验显示 **效果佳**（细节未提供）。 |
| **[22] Predictive Modeling in the Reservoir Kernel Motif Space** | 使用
