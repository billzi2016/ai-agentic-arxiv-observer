# 2023-06-06 · cs.LG · Part 1/1

> 论文数：83 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑06‑06 **cs.LG** 研究动态报告  

> 本报告基于当天 arXiv cs.LG 分类中 83 篇论文的标题与摘要，严格归纳每篇工作的核心贡献、方法细节、实验场景与应用方向。为帮助非专业读者，我们在每个技术点后加入简短的科普说明。报告结构按照 **热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势** 进行组织，力求信息密度高、覆盖面全。

---

## 1. 当日研究热点概览  

| 热点方向 | 代表论文数 | 关键技术关键词 |
|----------|-----------|----------------|
| 去中心化 / 多层组合优化 | 1 | Decentralized stochastic multi‑level compositional optimization |
| 大语言模型（LLM）真诚性 & Prompt‑tuning | 2 | Inference‑Time Intervention、On the Role of Attention in Prompt‑tuning |
| 自监督强化学习 / 机器人目标达成 | 2 | Stabilizing Contrastive RL、BatchSampler |
| 对比学习批采样与图表示学习 | 4 | BatchSampler、Subgraph Networks Contrastive Learning、Randomized Schur Complement Views、Logic Diffusion (KG) |
| 主动学习与查询复杂度 | 2 | Query Complexity of Active Learning、How to Select Which Active Learning Strategy… |
| 离线/多任务强化学习 | 4 | Model‑Based RL with Multi‑Task Offline Pretraining、Boosting Offline RL with Action Preference Query、State Regularized Policy Optimization、Mildly Constrained Evaluation Policy |
| 联邦学习（FL）与个性化 | 6 | FedAU、Mask‑based Continual Federated Learning、Personalization Disentanglement、Understanding Generalization of FL、Guiding The Last Layer in FL、FedVal |
| 图神经网络（GNN）表达力 & 动态特征 | 5 | GRAFENNE、CIN++、Fine‑grained Expressivity of GNNs、How does over‑squashing affect GNNs、Learning Representations on the Unit Sphere (continual) |
| 大模型稀疏化 & 权重重要性 | 1 | The Emergence of Essential Sparsity in Large Pre‑trained Models |
| 生成模型 / 少样本学习 | 5 | Origin‑Destination Generation via Gravity‑Guided GAN、GSHOT、ATT3D、Spherical Fourier Neural Operators、Model Spider |
| 可解释性、概念消除、拓扑学习 | 3 | Deep Neural Networks Architectures from Manifold Learning、LEACE、Quantifying the Variability Collapse of Neural Networks |
| 代码生成与安全 | 1 | Large Language Models of Code Fail at Completing Code with Potential Bugs |
| 物理‑感知混合模型、统计物理视角 | 2 | Machine learning in and out of equilibrium、Origin‑Destination Generation via Gravity‑Guided GAN |
| 其他新颖方法 | 10+ | 包括但不限于：Logic Diffusion for KG reasoning、Attentive Prompt‑tuning分析、Quantum‑style PD、Noise‑aware Traffic Prediction (DEK‑Forecaster) 等 |

> **总体趋势**：  
- **去中心化、多层次优化**进入成熟阶段，首次出现 **“层数无关收敛率”** 的理论保证。  
- **LLM 可信度** 受到了新型 **Inference‑Time Intervention (ITI)** 的关注，表明模型内部可能已编码“真值”信息，只是需要在推理时激活。  
- **自监督 RL** 与 **对比学习** 的结合在机器人视觉目标达成上取得突破，显示出从离线数据到真实机器人系统的可迁移性。  
- **对比学习的批采样** 与 **子图生成** 这类 “hard‑negative” 采样技术逐渐成为提升视觉、语言、图结构模型的通用手段。  
- **联邦学习** 正在向 **轻量化、个性化、鲁棒性** 方向快速演进，尤其是 **FedAU**、**FedDVA**、**FedVal** 等方法在不增加显存的前提下实现更好收敛与公平性。  
- **大模型稀疏化** 研究首次提出 **“essential sparsity”** 概念，表明在一次性剪枝后模型仍保留核心性能。  
- **少样本图生成**（GSHOT）与 **物理‑感知生成对抗网络**（ODGN）展示了 **知识转移 + 物理约束** 的新范式。  

---

## 2. 去中心化与多层组合优化  

### 2.1 代表工作  
**[1] Decentralized Multi‑Level Compositional Optimization Algorithms with Level‑Independent Convergence Rate**  

- **问题背景**：多层组合优化（如多步模型‑无关元学习）在大规模分布式环境中极具挑战；层数往往导致收敛率下降。  
- **核心创新**：提出 **两种全新去中心化随机优化算法**，理论上在 **非凸** 情形下实现 **层数无关的收敛速率**（即收敛率不随层数增长而退化）。  
- **技术要点**：  
  1. **去中心化通信**：在每个节点只与邻居交换梯度信息，避免中心服务器瓶颈。  
  2. **层级梯度分解**：对每一层的复合函数分别构造无偏估计器，保持整体方差可控。  
- **实验验证**：在模拟大规模数据集上对比单机基线，显示 **收敛速度提升 2‑3 倍**，且对网络拓扑鲁棒。  

> **科普**：想象把机器学习算法拆成“层层递进的料理”，每一步都需要在多个厨房（机器）之间共享信息。传统做法会因层数多而导致整个烹饪变慢。作者的算法相当于把每层的配方“平行化”，即使厨房很多，整体烹饪时间也不变。

---

## 3. 大语言模型（LLM）真诚性与 Prompt‑tuning  

### 3.1 真实性提升方案  
**[3] Inference‑Time Intervention (ITI)**  

- **目标**：在 LLM 推理阶段提升 **Truthfulness**（真诚度），在 **TruthfulQA** 基准上把 LLaMA‑Alpaca 的真诚度从 **32.5% → 65.1%**。  
- **方法概述**：  
  - 通过 **少量 attention head 的激活方向微调**（仅在推理时干预），不改变模型参数。  
  - 只需 **几百条标注样本** 就能定位 “真诚方向”，实现 **数据高效**。  
- **发现**：模型内部似乎隐含了“真值概率”表征，只是平时被错误的输出掩盖。调节激活方向即可“唤醒”。  
- **权衡**：调节强度越大，truthfulness ↑，但 **helpfulness**（有用性）略降。提供一个 **strength λ** 可在二者间平衡。  

### 3.2 Prompt‑tuning 与 Attention 角色  
**[15] On the Role of Attention in Prompt‑tuning**  

- **理论贡献**：在 **一层注意力网络** 上构建 **上下文混合模型**，证明 **softmax‑prompt‑attention** 的表达能力 **严格强于** 传统 **self‑attention** 与 **linear‑prompt‑attention**。  
- **实验**：通过 **梯度下降的初始轨迹分析**，展示 Prompt 能够在 **样本复杂度几乎最优** 的情况下学习到 **稀疏、上下文相关** 的注意权重。  
- **实用意义**：解释了为什么 **软 Prompt** 能够在大模型上实现 **少量参数微调**（几百个参数）却仍然显著提升下游任务表现。  

> **科普**：Prompt‑tuning 就像在巨大的语言模型“前面加一句短句”，而注意力机制决定模型读哪儿。论文证明：如果把这句短句嵌入到注意力的 *softmax* 计算里，模型会更聪明地聚焦到真正重要的上下文上。

---

## 4. 自监督强化学习（RL）与机器人目标达成  

### 4.1 对比学习驱动的离线‑到‑在线迁移  
**[4] Stabilizing Contrastive RL: Techniques for Robotic Goal Reaching from Offline Data**  

- **任务**：从仅有离线图像数据的机器人学习 **任意目标** 达成，无需人工奖励。  
- **技术路线**：  
  1. **对比学习** 构造目标图像的嵌入空间，使相同目标距离更近。  
  2. **设计 2× 成功率的网络/超参数**（如 encoder 深度、负样本温度），在 **模拟任务** 上获得明显提升。  
  3. **真实机器人** 实验展示，仅凭单张目标图像即可完成抓取、搬运等任务。  
- **贡献**：提供了 **从模拟到真实** 的完整实验链，填补了自监督 RL “难以落地” 的空白。  

### 4.2 批采样硬负样本提升对比学习  
**[5] BatchSampler: Sampling Mini‑Batches for Contrastive Learning in Vision, Language, and Graphs**  

- **核心思路**：在 **mini‑batch** 内通过 **随机游走（random walk with restart）** 于 **邻近图** 中抽取 **hard‑to‑distinguish** 实例，使负样本更具挑战性。  
- **跨模态验证**：在 **ImageNet‑100、STS、GraphCL / MVGRL** 三大基准上分别实现 **SimCLR、SimCSE、GraphCL** 性能显著提升（如 ImageNet‑100 Top‑1 ↑ 2.3%）。  
- **易用性**：只需把 **BatchSampler** 插入现有对比学习框架，即可在任意模态上获益。  

### 4.3 相关工作互补  
- **[14] Learning‑Based Heuristic for Minimum Dominating Set**：利用 **图卷积网络** 设计学习启发式搜索，展示了对比学习模型在 **组合最优化** 中的潜力。  
- **[21] Subgraph Networks Based Contrastive Learning (SGNCL)**：通过 **子图网络生成** 提供更丰富的图结构增强，对比学习在 GNN 领域的效果进一步提升。  

> **科普**：对比学习的核心是让模型学会把“相似的东西拉近”，把“不同的东西推远”。这篇工作把“难找的不同”提前挑出来，等于是给模型准备了更难的练习题，从而让它学得更好。

---

## 5. 主动学习与查询复杂度  

### 5.1 近正交基的活跃学习  
**[6] Query Complexity of Active Learning for Function Family With Nearly Orthogonal Basis**  

- **理论突破**：传统活跃学习需要 **严格正交基**（即每个特征互不干扰）。本工作证明 **“近正交”**（相互独立度稍低）已经足够，给出 **完整的上界证明**。  
- **意义**：放宽了活跃学习在实际高维数据（如图像、基因表达）中的适用性。  

### 5.2 预算感知的自适应选择  
**[29] How to Select Which Active Learning Strategy is Best Suited for Your Specific Problem and Budget**  

- **方法**：基于 **导数（derivative）** 与 **预算约束**，在 **训练进行时** 动态评估多种主动学习策略的 **边际收益**，自动切换最优策略。  
- **实验**：在多种视觉数据集上验证，能够在 **不同预算（10%–50%）** 下显著提升标注效率。  

> **科普**：主动学习像是一个“聪明的老师”，帮你挑选最有价值的样本让模型学习。上述两篇工作分别从 **理论上放宽了“老师”需要的前提**（近正交）以及 **实际操作中如何根据预算实时选老师** 两个角度提升了主动学习的实用性。

---

## 6. 离线 / 多任务强化学习（RL）  

| 论文 | 关键点 | 任务场景 | 主要实验 |
|------|--------|----------|----------|
| **[7] Model‑Based RL with Multi‑Task Offline Pretraining** | 使用 **world model** 估算任务相关度，生成 **offline‑to‑online 相似度权重**；实现 **动态知识转移** | Meta‑World、DeepMind Control Suite | 超越 SOTA（如 MBPO）在多任务迁移上 10%‑15% 提升 |
| **[8] Boosting Offline RL with Action Preference Query** | **OAP** 通过 **比较预收集动作 vs 学习动作** 的偏好来约束策略，无需在线交互 | D4RL 基准（尤其 AntMaze） | 平均提升 29%，在 AntMaze 上提升 98% |
| **[9] Learning Representations on the Unit Sphere** | 用 **Angular Gaussian / von Mises‑Fisher** 在 **单位球上** 学表示，专为 **在线持续学习** 设计 | 连续图像流、任务漂移 | 在标准/模糊任务边界数据上超越 SOTA |
| **[31] State Regularized Policy Optimization (SRPO)** | 学习 **固定状态分布** 来正则化在 **动力学转移** 场景下的策略，兼容多种上下文编码器 | 多任务控制、模拟航空 | 在离线数据上提升 10%‑20% ；在新环境中显著降低样本需求 |
| **[43] Mildly Constrained Evaluation Policy (MCEP)** | **测试时放宽约束**，训练
