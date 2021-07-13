# 2021-07-09 · cs.LG · Part 1/1

> 论文数：54 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑07‑09 cs.LG 每日研究动态报告  
**共计 54 篇论文**（第 1/1 部分）  

> 本报告全部基于论文摘要，未加入任何推断。所有模型、数据集、方法等专有名词均保持英文原名。报告分为 **热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势** 四个层次，兼顾学术深度与科普可读性，力求对每篇文献的核心贡献、技术特点、实验场景及潜在应用进行完整呈现。

---

## 1. 热点方向概览

| 方向 | 代表性论文 | 关键技术关键词 |
|------|-----------|----------------|
| **鲁棒‑高效学习** | Toward​s Robust Active Feature Acquisition, REX: Revisiting Budgeted Training, On the Variance of the Fisher Information for Deep Learning | 大规模特征获取、学习率调度、Fisher 信息方差 |
| **隐私‑联邦学习** | Personalized Federated Learning over non‑IID Data for Indoor Localization、Lithography Hotspot Detection via Heterogeneous Federated Learning、Federated Learning with Dynamic Transformer for Text‑to‑Speech、Hybrid Automatic Differentiation for DP | 非 IID、异构联邦、DP 敏感度分析 |
| **结构化模型学习 & 因果推断** | Greedy structure learning from data that contain systematic missing values、Multi‑accurate Proxies for Downstream Fairness、Understanding surrogate explanations、Hölder Bounds for Sensitivity Analysis in Causal Reasoning | 系统缺失、代理公平、解释复杂度、因果偏差界 |
| **模型压缩与加速** | Structured Model Pruning of Convolutional Networks on TPUs、Model compression as constrained optimization, with application to neural nets. Part V、Multi‑headed Neural Ensemble Search、Attend2Pack (BPP) | 结构化剪枝、组合压缩、搜索式集成、RL 组合优化 |
| **安全强化学习** | Safe Exploration by Solving Early Terminated MDP、ARC: Adversarially Robust Control Policies、Adversarial Mixture Density Networks、Policy Gradient Methods for Distortion Risk Measures | 早停 MDP、对抗鲁棒、风险感知 |
| **不确定性估计与校准** | Measuring and Improving Model‑Moderator Collaboration using Uncertainty Estimation、Differentially private training of neural networks with Langevin dynamics for calibrated predictive uncertainty、L2M: Practical posterior Laplace approximation、InfoVAEGAN | 不确定性协作、DP‑校准、Laplace 近似、信息最大化 |
| **跨域/迁移学习** | Exploring Dropout Discriminator for Domain Adaptation、ADAST: Attentive Cross‑domain EEG‑based Sleep Staging Framework、Group‑Node Attention for Community Evolution Prediction、Universal Multilayer Network Exploration by Random Walk with Restart | dropout‑ensemble 判别器、跨域注意力、图神经网络 |
| **理论分析 & 数学基础** | Convergence analysis for gradient flows in the training of artificial neural networks with ReLU activation、The Effects of Invertibility on the Representational Complexity of Encoders in VAEs、On the Variance of the Fisher Information for Deep Learning、Accuracy on the Line (OD‑ID 相关性) | 梯度流收敛、可逆性与编码复杂度、Fisher 方差、OD‑ID 相关性模型 |
| **应用驱动** | Autoencoder‑driven Spiral Representation Learning for Gravitational Wave Surrogate Modelling、VR Stress Assessment using Multimodal Fusion、NVCell (标准单元布局RL)、Transformer‑Based Behavioral Representation Learning for Mobile Sensing、Counterfactual Generating Methods Benchmark | 引力波、VR‑生理、EDA‑布局、行为感知、可解释性对抗 |

> **整体趋势**：2021 年 7 月的 cs.LG 文章呈现出 **“隐私 / 联邦学习 + 鲁棒/安全 RL + 高效模型压缩 + 不确定性与可解释性”** 四大交叉叙事。研究者不仅在算法层面突破传统瓶颈（如 OOD、非 IID、计算预算），也在理论层面对深度学习的本质（Fisher、可逆性、梯度流）展开更精细的剖析。

---

## 2. 代表性工作详解

### 2.1 鲁棒与高效学习

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **[1]** | **Towards Robust Active Feature Acquisition** | ① 解决 AFA 在 **大特征空间** 上的可扩展性；② 引入 **OOD 检测器**，提升对部分观测数据的鲁棒性。 | - 层次化 acquisition policy（feature‑tree）<br>- 与 **OOD detection** 联合使用（针对 partially observed data） | 在多个基准数据集上相较于强基线显著提升，验证了 **规模化** 与 **安全** 两方面的有效性。 |
| **[5]** | **REX: Revisiting Budgeted Training with an Improved Schedule** | 提出 **Reflected Exponential (REX) 学习率调度**，兼顾 **低预算** 与 **高预算** 两种情形，无额外超参数。 | - 将学习率调度视为 **profile + sampling rate** 两步设计<br>- 在 SGD 与 Adam 上均实现 **跨 7 种实验设置** 的提升 | 在 CIFAR‑10、ImageNet、小模型等多场景下，REX 超越 Linear、Step、Cosine、OneCycle 等常用调度。 |
| **[7]** | **On the Variance of the Fisher Information for Deep Learning** | 系统分析 **Fisher 信息矩阵 (FIM)** 两种常用估计器的 **方差**，给出闭式表达式并讨论其上界。 | - 证明两种等价表示的 **unbiased & consistent** 性质<br>- 通过网络结构（层数、宽度）解释方差大小 | 为 **二阶优化**、**几何学习理论** 提供理论基础，指明何种网络结构更适合可靠的 FIM 估计。 |
| **[4]** | **Structured Model Pruning of Convolutional Networks on TPUs** | 在 **TPU** 上实现 **结构化剪枝**，显著提升存储与推理速度，尤其在 **CIFAR‑10** 上几乎无精度损失。 | - 开发 TensorFlow 2 **in‑place pruning library**（无需 mask 层）<br>- 对 VGG‑16、CIFAR‑10、ImageNet 进行系统 trade‑off 测量 | 实验证明在小数据集上 **压缩比** 与 **加速** 兼得。 |

> **趋势解读**：  
> - **规模化特征获取** 与 **OOD 防护** 正在同步发展，凸显实际系统对 **不完整/分布漂移** 场景的需求。  
> - 学习率调度不再是“经验手工”，而被系统化为 **profile‑sampling** 的组合优化，REX 代表了 **预算无感** 的调度新范式。  
> - 对 **Fisher 信息方差** 的定量分析，为以后轻量化二阶优化（如 K‑FAC）提供了 **可信度评估基准**。

### 2.2 隐私‑联邦学习与差分隐私

| 编号 | 题目 | 关键技术 | 主要创新点 | 实验/评估 |
|------|------|----------|------------|-----------|
| **[3]** | **Personalized Federated Learning over non‑IID Data for Indoor Localization** | 使用 **Bayesian 融合** 将多用户个性化模型 **最优融合**。 | - 针对 **非 IID** 的室内定位数据<br>- 采用最新 FL 框架训练 **个性化模型**，再通过 Bayesian 规则合并 | 在真实室内定位数据集上，比传统 FL 效率更高、精度更好。 |
| **[16]** | **Lithography Hotspot Detection via Heterogeneous Federated Learning with Local Adaptation** | **异构 FL**：全局子模型 + 本地子模型 **双层适配**，解决 **非 IID 与数据隐私**。 | - **局部适配**（local adaptation）帮助克服设计厂商间 **分布差异**<br>- 兼顾 **通信异构性** 与 **收敛速度** | 在多家设计公司数据上，显著提升 hotspot 检测的 **召回率 / F1**，且收敛更快。 |
| **[54]** | **Federated Learning with Dynamic Transformer for Text to Speech** | 引入 **Dynamic Transformer**（可自适应层数/宽度）以降低 FL 中 **通信/计算负担**。 | - 动态结构让 **客户端** 只需传输 **关键子网络**，提升收敛与稳健性<br>- 在 LJSpeech 上接近 **中心化 Transformer‑TTS** | 实验显示 **通信时间** 大幅下降，收敛更快，跨客户端表现一致。 |
| **[10]** | **Sensitivity analysis in differentially private machine learning using hybrid automatic differentiation** | **Hybrid AD**：融合 **正向/逆向** AD，得到 **闭式敏感度表达式** 用于 DP 预算管理。 | - 自动化 **敏感度跟踪**，适用于任意可微计算图<br>- 通过 **统计查询** 与 **DP‑NN 训练** 实验验证 | 在统计查询与 DP‑NN 训练两类任务上展示了 **精确隐私预算** 估计的可行性。 |
| **[11]** | **Differentially private training of neural networks with Langevin dynamics for calibrated predictive uncertainty** | 将 **Langevin 动力学** 与 **DP‑SGD** 结合，得到 **贝叶斯 DP‑NN**，显著提升 **不确定性校准**。 | - 通过微调 DP‑SGD，使其近似 **Stochastic Gradient Langevin Dynamics**<br>- 在 **MNIST** 与 **Pediatric Pneumonia** 上把 **Expected Calibration Error** 降低 5 倍、2 倍 | 解决了 DP‑NN **过度自信** 的安全隐患，为医疗等高风险领域提供更可靠的 DP 解决方案。 |

> **趋势解读**：  
> - **异构/个性化 FL** 正在突破传统 “同构全局模型” 的局限，尤其在 **非 IID** 场景（室内定位、光刻热点）表现突出。  
> - **动态模型结构**（Dynamic Transformer）与 **Hybrid AD** 为 **通信/计算成本** 与 **隐私预算** 双重优化提供了新思路。  
> - 将 **贝叶斯采样** 与 **差分隐私** 融合，已成为 **校准不确定性** 的关键技术。

### 2.3 结构化模型学习、因果推断与公平

| 编号 | 题目 | 主要问题 | 方法概述 | 亮点与实验 |
|------|------|----------|----------|------------|
| **[2]** | **Greedy structure learning from data that contain systematic missing values** | 传统 BN 学习假设 **Missing‑at‑Random**，难以处理系统性缺失。 | - 三种 **贪心搜索** 变体，使用 **pairwise deletion + inverse probability weighting** | 在 **Synthetic / Real** 数据上超越 **Structural EM**（准确率 & 效率均更佳），对 **MAR 与 MNAR** 均有效。 |
| **[22]** | **Multiaccurate Proxies for Downstream Fairness** | 敏感属性 **不可得** 时如何实现 **demographic fairness**。 | - 通过 **upstream learner** 学习 **proxy**，并在 **downstream** 强制 **multi‑accuracy** | 理论证明 **multi‑accuracy** 足以实现公平；实验表明即使 **proxy 预测差**，仍能满足公平约束。 |
| **[12]** | **Understanding surrogate explanations: the interplay between complexity, fidelity and coverage** | 解析 **surrogate**（全局/局部）解释的 **复杂度‑忠实度‑覆盖度** 三者关系。 | - 从 **global → local** 视角阐释 **Pareto 前沿**，并提出 **交互式局部解释** 框架 | 实验展示 **局部 surrogate** 更易取得高忠实度，且可通过交互提升用户体验。 |
| **[43]** | **Hölder Bounds for Sensitivity Analysis in Causal Reasoning** | 在 **未观测混淆** 情形下估计 **因果效应** 的误差界。 | - 利用 **Hölder 不等式** 推导 **confounding bias** 的 **tight bound** | 对 **synthetic** 与 **半合成** 数据进行验证，提供了 **可校准的因果区间**。 |

> **趋势解读**：  
> - 对 **系统性缺失 / 未观测混淆** 的处理正从 **假设** 转向 **概率加权 / 多准确度** 的 **数据驱动** 方法。  
> - 在 **公平** 与 **可解释性** 之间出现了 **理论‑实践桥梁**（如 multi‑accuracy、复杂度‑忠实度分析），提示研究者在 **社会化 AI** 中需要同步关注 **算法性能** 与 **伦理约束**。

### 2.4 模型压缩、加速与高效搜索

| 编号 | 题目 | 目标 | 关键技术 | 实验结果 |
|------|------|------|----------|----------|
| **[4]** | Structured Model Pruning of Convolutional Networks on TPUs | 在 **TPU** 上实现 **结构化剪枝**，提升内存/速度。 | - **TensorFlow2 in‑place pruning library**（无需 mask）<br>- 对 VGG‑16 在 CIFAR‑10、ImageNet 进行 **accuracy‑efficiency trade‑off** 测量 | 在 CIFAR‑10 上实现 **显著的内存/速度提升**，精度几乎无损。 |
| **[18]** | Model compression as constrained optimization, with application to neural nets. Part V: combining compressions | 研究 **不同压缩手段**（量化、低秩、剪枝） **组合** 的最优方式。 | - 将压缩视为 **加权约束优化**（权重 = 各压缩子模型之和）<br>- **交替学习** 各子模型参数 | 在 ResNet、AlexNet、VGG 上展示 **1‑bit 权重 + 少量浮点** 可保持误差不增，说明 **压缩互补性**。 |
| **[17]** | Multi‑headed Neural Ensemble Search | 将 **NAS** 与 **Ensemble** 结合，降低 **搜索成本**。 | - **多头** 结构：共享 backbone + 多预测头<br>- 基于 **one‑shot NAS** 直接
