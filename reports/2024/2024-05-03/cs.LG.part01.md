# 2024-05-03 · cs.LG · Part 1/1

> 论文数：52 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑05‑03 cs.LG 每日研究动态报告  

**档案概览**：本日共 52 篇论文，涉及大模型推理、鲁棒性、强化学习理论、联邦/分布式学习、图神经网络、时序/生成建模、硬件友好模型以及若干具体应用。  
以下按照 **研究热点 → 代表性工作 → 细分创新点 → 趋势解读** 的层次展开，力求覆盖每篇论文的核心贡献，同时兼顾非专业读者的可读性。

---

## 1. 热点方向一：大模型推理与异构加速  
### 1.1 代表性工作  
- **[1] Efficient Heterogeneous Large Language Model Decoding with Model‑Attention Disaggregation**  
  - **核心贡献**：提出 **Model‑Attention Disaggregation**，将注意力算子迁移到廉价、内存友好的设备上，其余算子仍使用高端加速器，实现解码阶段的显著吞吐提升（16.1%–90.1%）。  
  - **技术亮点**：通过对 Transformer 各算子资源需求的细粒度分析，构建了异构集群（CPU/FPGA+GPU），并实现了 **Lamina** 推理系统，证明带宽需求在普通网络条件下可接受。  
  - **实验**：在多种 LLM（7B–30B）上对比现有分布式解码方案，显示在相同成本下吞吐量提升最高近 9 倍。  

- **[5] Deep Learning Inference on Heterogeneous Mobile Processors: Potentials and Pitfalls**  
  - **核心贡献**：系统性实测 **CPU、GPU、NPU** 三类移动处理单元在运行主流 DL 模型（CNN、Transformer、RNN）时的负载平衡与通信开销。  
  - **关键发现**：在真实移动场景（负载波动、功耗限制）下，单一的静态分配策略往往导致某一单元成为瓶颈；提出 **跨层调度 + 动态功耗感知** 的改进框架，可提升 12%–23% 的推理实时性。  

- **[30] Structural Pruning of Pre‑trained Language Models via Neural Architecture Search**  
  - **核心贡献**：将 **Neural Architecture Search (NAS)** 与结构化剪枝相结合，搜索出子网络在 **模型大小 / 推理延迟** 与 **任务性能** 之间的 Pareto 前沿。  
  - **创新点**：使用两阶段 **weight‑sharing** NAS，显著降低搜索成本；剪枝不再使用固定阈值，而是通过 **多目标进化** 自动平衡压缩率与精度。  

### 1.2 趋势解读  
1. **算子级异构化** 正在从 “模型拆分” 迈向 “算子拆分”，注意力算子因其高内存访问特性最适合放到专用的 **memory‑optimized** 设备。  
2. **移动端异构推理** 已进入实测阶段，研究者开始关注 **功耗‑感知调度** 与 **跨处理器通信开销**，这将推动系统级 API（如 Android NNAPI）向更细粒度的资源描述演进。  
3. **搜索驱动的压缩** 已突破手工剪枝的局限，未来可能出现 **自动化压缩‑部署流水线**：从大模型训练 → NAS‑驱动结构搜索 → 异构部署（CPU/GPU/FPGA），形成“一键部署”闭环。

---

## 2. 热点方向二：鲁棒机器学习与对抗防御  
### 2.1 代表性工作  

| 编号 | 论文标题 | 关键创新 |
|------|----------|----------|
| **[2] Uniformly Stable Algorithms for Adversarial Training and Beyond** | 提出 **Moreau envelope‑A (ME‑𝓐)**，将对抗损失的 **弱凹/非光滑** 性分解为内外两层最小化，使算法在 **均匀稳定性** 上得到理论保证，进而显著缓解 **robust overfitting**。 |
| **[3] A Novel Approach to Guard from Adversarial Attacks using Stable Diffusion** | 采用 **Stable Diffusion** 作为自适应防御生成器，**不在训练中加入对抗样本**，而是让模型在推理时持续学习“威胁分布”，实现更广泛的攻击覆盖。 |
| **[8] Quantifying Distribution Shifts and Uncertainties for Enhanced Model Robustness** | 使用 **Van der Waals 合成数据** 以及 **KL、JS、Mahalanobis** 距离量化分布偏移，提出 “**插值‑与‑外推**” 双模态不确定性评估，对鲁棒性评估提供了可操作的阈值。 |
| **[21] An Information‑theoretic Perspective on Conformal Prediction** | 将 **Conformal Prediction** 与 **信息论** 关联，给出 **条件熵上界** 的三种不等式，进而设计 **信息‑感知的 CP 训练目标** 与 **侧信息融合**，在联邦和中心化场景均可降低预测集合大小。 |
| **[45] Generalizing Orthogonalization for Models with Non‑Linearities** | 在 **ReLU 等非线性激活** 上推广 **正交化/去偏** 方法，使其能够在 **卷积网络、嵌入层** 中去除敏感属性信息，提升模型在公平性/隐私场景下的安全性。 |

### 2.2 趋势解读  

1. **从对抗样本到对抗分布**：传统防御通过在训练中加入扰动样本（PGD、FGSM），而 **[3]** 通过生成式扩散模型直接学习“威胁空间”，标志着防御思路从“硬编码扰动”转向“概率分布建模”。  
2. **统一稳定性视角**：**[2]** 将算法的泛化能力与 **均匀稳定性** 直接挂钩，为对抗训练提供了第一个 **无额外计算开销** 的理论保证，预示后续工作将更多围绕 **算法层面的凸化/平滑化** 进行。  
3. **信息论与不确定性融合**：**[21]** 与 **[8]** 的工作表明，**统计距离**（Mahalanobis、KL）和 **信息不确定性** 正在被用于构造更细粒度的鲁棒性评估指标，帮助模型在 **分布漂移** 环境下实现自适应。  

---

## 3. 热点方向三：强化学习（RL）理论与算法创新  
### 3.1 代表性工作  

| 编号 | 论文标题 | 核心贡献 |
|------|----------|----------|
| **[4] Closing the Gap: Achieving Global Convergence (Last Iterate) of Actor‑Critic under Markovian Sampling with Neural Network Parametrization** | 首次在 **MMCLG**（多层网络、马尔可夫采样、连续空间、最后迭代、全局最优）五大实用条件下提供 **$\tilde O(\epsilon^{-3})$** 的全局收敛样本复杂度，基于 **弱梯度支配** 与 **critic 误差新分析**。 |
| **[12] Zero‑Sum Positional Differential Games as a Framework for Robust Reinforcement Learning: Deep Q‑Learning Approach** | 引入 **位置微分游戏 (positional differential games)** 视角，证明 **Isaacs 条件** 下单一 **Q‑函数** 同时近似 **min‑max** 与 **max‑min** 贝尔曼方程，推出 **Isaacs Deep Q‑Network**，在多种 RRL 环境中优于现有基线。 |
| **[28] Learning Optimal Deterministic Policies with Stochastic Policy Gradients** | 研究 **随机策略梯度** 学习后仅部署 **确定性策略** 的理论收敛性，给出 **梯度支配** 假设下的全局收敛证明，并对 **探索噪声水平** 与 **样本复杂度** 的权衡提供定量分析。 |
| **[47] Proximal Curriculum with Task Correlations for Deep Reinforcement Learning** | 将 **最近发展区 (Zone of Proximal Development)** 融入 **多任务 RL curriculum**，通过 **任务相关性** 进行目标分布驱动的任务采样，显著加速在复杂目标任务分布上的学习。 |
| **[25] Imitation Learning in Discounted Linear MDPs without exploration assumptions** | 在 **线性 MDP** 中提出 **ILARL**，去除传统 **探索假设**，将采样复杂度从 **$O(\epsilon^{-5})$** 改进至 **$O(\epsilon^{-4})$**（无限 horizons）并在有限 horizon 达到 **$O(\epsilon^{-2})$**。 |

### 3.2 趋势解读  

1. **理论完整性向实用需求靠拢**：**[4]** 通过 **MMCLG** 条件把之前理论与实际实现的鸿沟拉近，表明 RL 社区正努力让 **全局收敛** 与 **实际采样** 同时成立。  
2. **对抗/鲁棒视角的游戏论建模**：**[12]** 的微分游戏框架为 **Robust RL** 提供了数学上更严谨的根基，预计将催生更多 **Isaacs‑条件下的算法**（如鲁棒 MPC 与深度 Q‑网络的结合）。  
3. **从随机到确定的策略落地**：**[28]** 解释了现有实践（先学随机策略再部署确定性）背后的理论依据，帮助研究者在 **安全关键系统**（自动驾驶、工业控制）中更有信心使用策略梯度类方法。  

---

## 4. 热点方向四：联邦学习、协同学习与分布式推理  
### 4.1 代表性工作  

| 编号 | 论文标题 | 亮点 |
|------|----------|------|
| **[10] Cooperation and Federation in Distributed Radar Point Cloud Processing** | 在 **毫米波 MIMO 雷达** 网络中，引入 **联邦后验 (federated posterior)** 机制，仅交换 **贝叶斯参数** 而非原始点云，通信带宽降低 20‑25 倍，目标估计误差仍可降低约 20%。 |
| **[13] Federated Learning for Tabular Data using TabNet: A Vehicular Use‑Case** | 首次在 **TabNet** 上实现 **FL**，在车辆障碍物分类任务中取得 **93.6%** 的测试精度，展示了 **TabNet‑FL** 的可行性。 |
| **[16] Histogram‑Based Federated XGBoost using Minimal Variance Sampling** | 将 **最小方差抽样 (MVS)** 融入 **分桶 XGBoost**，在 10+ 联邦标签数据集上实现 **准确率/回归误差** 双提升，部分情况下 **超过中心化 XGBoost**。 |
| **[17] A Federated Learning Benchmark on Tabular Data** | 构建 **10 个公共表格数据集** 的 **水平 FL** 基准，系统性比较 **树模型 vs DNN**，结果统一显示 **联邦 XGBoost** 在所有划分方案下均优于 DNN。 |
| **[18] A Mutual Information Perspective on Federated Contrastive Learning** | 将 **SimCLR** 与 **多视角互信息** 结合，提出 **用户验证损失** 与 **全局互信息下界** 的等价关系；同时给出 **半监督** 扩展，验证在非 i.i.d. 环境下全局目标的双刃剑效应。 |
| **[36] Holistic Evaluation Metrics: Use Case Sensitive Evaluation Metrics for Federated Learning** | 设计 **HEM** 指标体系，针对 **IoT、智能设备、机构** 三大使用场景分别加权 **准确率、收敛速度、计算/通信效率、公平性、个性化**，实现了“场景感知”模型选型。 |
| **[37] A Survey on Contribution Evaluation in Vertical Federated Learning** | 系统梳理 **VFL** 中的 **贡献评估** 方法（基于 Shapley、信息增益、隐私泄漏度等），并提供 **GitHub** 资源库，指明未来 **可解释性 & 隐私保护** 的研究方向。 |
| **[40] Robustness of Decentralised Learning to Nodes and
