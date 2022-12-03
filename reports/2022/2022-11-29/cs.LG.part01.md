# 2022-11-29 · cs.LG · Part 1/1

> 论文数：61 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑11‑29 cs.LG 每日研究动态报告  
（共 61 篇论文，全文基于摘要信息撰写，未作任何捏造或推断）

---

## 一、当日热点方向概览  

| 热点方向 | 涉及篇数 | 关键关键词（保留原文） |
|----------|----------|------------------------|
| **1. 大模型、稀疏训练与可扩展表示** | 4 篇 | Self‑Supervised Multimodal Representation Learning、Mixture‑of‑Experts、block‑sparse、Infinite‑width linear NN |
| **2. 强化学习与规划新范式** | 7 篇 | Neural Algorithmic Planning、Continuous Neural Algorithmic Planners、World Models、Posterior Sampling RL、AMP（Approximating Martingale Process）、DQN/Actor‑Critic 在工程优化中的应用 |
| **3. 鲁棒性 / 噪声标签 / 隐私 / 公平** | 9 篇 | Noisy‑label Permutation Layer、Differentially Private Federated Learning、Fairness Antidote Data、Concept‑based Model Robustness、Adversarial Training、Quantization‑aware Interval Bound Propagation、Out‑of‑Distribution vs. Out‑of‑Model‑Scope |
| **4. 图神经网络（GNN）理论与应用** | 9 篇 | Link Prediction Dataset Shift、GNN Interaction (Separation Rank)、GNN for IC Design、Node Classification with Mutual‑Information Objective、Graph‑enhanced Contextual Matrix Profile、Multi‑agent Q‑learning (ACE) |
| **5. 时序预测与多模态气候/金融** | 6 篇 | Subseasonal Climate Forecasting、Extreme‑Adaptive Time‑Series (NEC+)、Dimensionality‑Varying Diffusion、CTS Forecasting (SEARCH)、Transfer Entropy Bottleneck、Graph‑based Text Representation for Stock Technical Analysis |
| **6. 自动化设计 / 超参数调优** | 6 篇 | Hyper‑parameter Tuning for Ising Machines、FastConvergence for TPE、Joint Neural Architecture & Hyper‑parameter Search (SEARCH)、Airfoil Shape Optimization (DQN)、PID Autotuning (A2C)、Pedestrian‑Bridge Design (CVAE) |
| **7. 玻璃天花板的理论突破** | 5 篇 | Implicit Regularization in SGD、SVRG 与 TD‑SVRG、PAC‑Bayes Bandits、Infinite‑width Linear Nets、Revenue Function for Comparison‑Based Hierarchical Clustering |
| **8. 因果推断与实验设计** | 2 篇 | Bayesian Experimental Design for Symbolic Discovery、Conditional Instruments with Deep Generative Models |
| 其余 14 篇分散在 **模型校准、元学习、代码生成评估、医疗时间序列、动力系统对称性发现** 等细分子方向。

> **总体趋势**：  
> - **大模型的稀疏化与多模态自监督** 正在快速聚焦于硬件友好实现（MegaBlocks、Mixture‑of‑Experts、Infinite‑width 分析）。  
> - **强化学习正从“模型自由”转向“模型辅助”**（算法化规划、World‑Model 记忆、方差约减、连续控制的高维任务），并与 **工程优化**（航空翼形、PID 控制）深度结合。  
> - **鲁棒性与公平的“后处理”方法**（Permutation Layer、Antidote Data、概念层防御、量化鲁棒验证）正成为提升安全关键系统的主流思路。  
> - **GNN 理论从“表达能力”向“可解释交互”延伸**（分离秩、Walk‑Index 稀疏化），并在 **IC 设计、链接预测、时序异常检测** 中落地。  
> - **自动化设计与超参数搜索** 趋向 **任务‑agnostic、端到端**，并利用 **元学习 / 超图结构** 代替手工调参。

下面对每一热点方向进行更细致的归纳，随后列出每篇论文的核心贡献和实验场景。

---

## 二、热点方向详细解读与代表性工作

### 1️⃣ 大模型、稀疏训练与可扩展表示  

| 论文编号 | 题目 | 关键贡献 |
|----------|------|----------|
| **[1]** | Survey on Self‑Supervised Multimodal Representation Learning and Foundation Models | 系统梳理了过去几年 **多模态自监督** 表示学习的里程碑，从单模态（语言、视觉、音频）到 **跨模态** 模型的演进，说明大型互联网数据是实现低标注成本的关键。 |
| **[3]** | MegaBlocks: Efficient Sparse Training with Mixture‑of‑Experts | 将 MoE 的 **动态路由** 重新表述为 **块稀疏（block‑sparse）** 操作，开发专用 GPU kernel，使 token 不被丢弃且实现 **最高 40%** 训练加速（相较于 Tutel）以及 **2.4×** 对标 Megatron‑LM。 |
| **[57]** | Infinite‑width limit of deep linear neural networks | 通过数学证明，说明当神经元数趋于无穷时，训练动力学收敛到 **确定性线性网络** 的 GD 动力学，并给出收敛速率（指数）及 **ℓ₂‑norm 最小化** 的极限。 |
| **[22]** | Dimensionality‑Varying Diffusion Process | 通过 **信号分解** 将图像分解为正交分量，在噪声增强阶段逐步削减不重要分量，实现 **训练/推理期间维度自适应**，大幅降低计算成本并在 **1024×1024 FFHQ** 上把 FID 从 52.40 降至 10.46。 |
| **[23]** | Data‑efficient Modeling of Optical Matrix Multipliers Using Transfer Learning | 在光学矩阵乘法的 **实验数据** 极度稀缺的情形下，采用 **迁移学习** 只使用不到 10% 的测量数据即可匹配或超越传统解析模型，对 **Mach‑Zehnder 干涉仪网格** 建模具有实际价值。 |

**共性**：都在 **“大模型 + 稀疏/高效”** 之间寻找突破，既关注 **理论极限**（无限宽）也关注 **硬件实现**（block‑sparse kernel、维度自适应 diffusion）。  

**创新点**  
- **MegaBlocks**：首次把 MoE 的不确定路由映射为块稀疏矩阵，从而在 GPU 上直接利用高效稀疏算子，省去 token‑padding。  
- **Dimensionality‑Varying Diffusion**：首次在 **diffusion 生成模型** 中引入 **可变维度** 的前向噪声过程，利用正交分解实现高分辨率图像的低成本生成。  
- **Infinite‑width Linear Nets**：提供了严格的 **收敛定理**，对深度学习理论的可解释性提供了新的视角。  

**值得关注的趋势**：  
- **稀疏化与块结构** 将成为未来超大模型的标准实现（如 Megatron‑LM 与 MoE 的融合）。  
- **维度自适应的生成模型** 可能在 **高分辨率** 视觉合成、医用影像等计算瓶颈场景得到快速部署。  

---

### 2️⃣ 强化学习（RL）与规划新范式  

| 论文编号 | 题目 | 主要技术 / 场景 |
|----------|------|----------------|
| **[2]** | Continuous Neural Algorithmic Planners (CNAP) | 扩展 **XLVIN**（离散值迭代图网络）到 **连续动作空间**，通过离散化 + 选择性扩展策略，在 **MuJoCo** 连续控制的低数据 regime 中超越模型自由基线。 |
| **[16]** | Posterior Sampling for Continuing Environments | 将 **Posterior Sampling RL (PSRL)** 适配 **持续交互**（不终止的 MDP），提供 **$\tilde O(\tau S\sqrt{AT})$** 的贝叶斯 regret 上界，首次严谨分析 **随机重采样** 的探索行为。 |
| **[17]** | The Effectiveness of World Models for Continual Reinforcement Learning | 将 **World Model**（Dreamer）与 **选择性经验回放** 结合，形成 **Continual‑Dreamer**，在 **Minigrid / Minihack** 上实现 **样本效率** 与 **忘却抑制** 双赢。 |
| **[18]** | Offline Reinforcement Learning with Closed‑Form Policy Improvement Operators | 通过 **一阶泰勒** 与 **Gaussian‑Mixture 行为模型** 设计 **闭式策略改进**（CFPI），在 **D4RL** 基准上实现 **state‑of‑the‑art** 性能。 |
| **[10]** | Approximating Martingale Process for Variance Reduction in Deep RL with Large State Space | 将 **AMP** 迁入大规模、状态转移不确定的 **叫车系统**（Uber）中，结合 **PPO** 减少梯度方差，提高学习稳定性。 |
| **[60]** | Airfoil Shape Optimization using Deep Q‑Network | 将 **DQN** 用于 **Bezier** 控制点的形状搜索，奖励函数基于 **XFoil** 计算的阻力/升力系数，展现 RL 在 **流体力学设计** 中的可行性。 |
| **[61]** | Autotuning PID control using Actor‑Critic Deep RL | 在 **ROS** 仿真机器人臂上使用 **A2C** 自动调参 **PID**，实验显示对 **苹果采摘** 场景的 **位置依赖** 能够自适应。 |

**共性**：从 **模型自由** 向 **模型辅助** 迁移，强调 **算法化推理（value‑iteration 嵌入）**、**不确定性建模（后验采样、行为分布）**、以及 **离线/持续学习** 的实践场景。  

**创新点**  
- **CNAP**：首次将 **图神经网络模拟价值迭代** 的思想推广至 **连续** 行动空间，解决了高维控制的离散化瓶颈。  
- **Posterior Sampling for Continuing Environments**：提出 **“以 $1-\gamma$ 的概率重新抽样”** 的持续版 PSRL，并给出 **贝叶斯 regret** 上界，填补了长期交互 RL 的理论空白。  
- **Continual‑Dreamer**：把 **World Model 的 replay buffer** 直接用于 **continual** 场景，并系统评估 **经验选择策略** 对忘却与迁移的影响。  
- **AMP 在叫车系统**：把 **Martingale** 方差约减技术拓展到 **大状态空间、部分可观测** 的真实业务系统，展示了 **RL + 运营系统** 的跨界融合。  

**趋势**：  
- **算法化推理 + 神经网络** 的混合（Neural Algorithmic Reasoning）将在连续控制和机器人学中快速落地。  
- **离线 RL** 与 **行为模型多样化**（Gaussian‑Mixture）正成为安全关键行业（如金融、物流）的首选框架。  
- **RL 对传统工程优化**（空气动力学、PID 控制）的渗透度提升，促使更广泛的 **仿真‑现实闭环** 研究。

---

### 3️⃣ 噪声标签、隐私、算法公平与模型鲁棒性  

| 论文编号 | 题目 | 方法要点 |
|----------|------|----------|
| **[4]** | Disentangling the Mechanisms Behind Implicit Regularization in SGD | 实证比较 **梯度范数、Fisher 信息、Jacobian 正则化** 在小批量 VS 大批量 SGD 中的效果，指出 **显式梯度范数惩罚** 能恢复小批量的泛化，且在 CIFAR10 与 CIFAR100 上表现差异显著。 |
| **[11]** | On Robust Learning from Noisy Labels: A Permutation Layer Approach (PermLL) | 引入 **实例依赖的 permutations**（凸组合的置换矩阵）对 **预测** 或 **标签** 进行校正，两个变体相互对应，实验证明在 **真实/合成噪声** 数据上达到 SOTA。 |
| **[13]** | Adap DP‑FL: Differentially Private Federated Learning with Adaptive Noise | 通过 **自适应梯度裁剪**（按客户端/轮次）和 **逐渐衰减噪声**，显著提升 **DP‑FL** 在异构数据上的收敛速度和最终精度。 |
| **[14]** | Learning Antidote Data to Individual Unfairness | 生成 **在数据分布上接近真实** 的 **antidote samples**，在 **预处理** 或 **DRO** 框架中使用，几乎不牺牲预测性能即可改善 **individual fairness**。 |
| **[26]** | Understanding and Enhancing Robustness of Concept‑based Models | 设计 **恶意攻击**（对概念层的对抗扰动），并提出 **概念层对抗训练** 来恢复鲁棒性，实验覆盖 **synthetic + 两个真实** 数据集。 |
| **[33]** | Out‑Of‑Distribution Detection Is Not All You Need | 提出 **out‑of‑model‑scope** 评估范式，指出 OOD 检测并不能保证不错误预测，实验显示 **误删错误样本** 更关键。 |
| **[34]** | Quantization‑aware Interval Bound Propagation for Training Certifiably Robust Quantized Neural Networks |
