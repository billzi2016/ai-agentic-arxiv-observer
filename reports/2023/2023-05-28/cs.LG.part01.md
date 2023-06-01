# 2023-05-28 · cs.LG · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2023‑05‑28 **cs.LG** 研究动态报告  
（共 45 篇论文，全文基于摘要撰写，未出现的内容一律不作推测）

---

### 一、热点方向概览  

| 方向 | 关键问题 | 代表性工作 | 主要创新点 |
|------|----------|-----------|------------|
| 多智能体轨迹预测 & 自动驾驶安全 | 交互式行为的多模态预测、测试用例生成的信用分配 | **NashFormer**、**Potential‑based Credit Assignment** | 引入博弈逆强化学习、局部纳什均衡；基于潜在奖励形塑的信用分配 |
| 大语言模型（LLM）对齐、隐私与高效部署 | 奖励模型“collapse”、隐私计算成本、模型压缩 | **Reward Collapse**, **LLMs Can Understand Encrypted Prompt**, **DPFormer**, **LoRAPrune** | 提出 prompt‑aware 奖励、加密 Prompt 的近似算子、DP‑Transformer 与结构化裁剪兼容方案 |
| 强化学习的策略迁移、鲁棒性与多目标优化 | 跨域动态不匹配、长期/短期行为共享、分布式鲁棒性 | **SMEC**, **VGDF**, **QTD**, **Distributionally Robust Q‑learning**, **GRD**, **SDMGrad** | 基于局部价值的短视行为聚合、价值一致性过滤、分位数 TD、KL‑鲁棒 Q‑学习、因果奖励重分配、方向导向多目标梯度 |
| 优化理论与训练技巧 | 动量 SGD 的收敛、初始化退化、硬件噪声、时间分布漂移 | **SGDM with momentum averaging**, **On the impact of activation and normalization**, **Batchnorm for IMC**, **HyperTime**, **RS2** | 细致的有限样本收敛率、层归一化+激活的 Gram 矩阵等价性、批归一化在线调参、最坏‑case 超参数搜索、重复随机子集采样 |
| 数据效率、蒸馏与稀疏化 | 大模型训练成本、长尾数据、差分隐私、模型存储 | **DPFormer**, **PALS**, **GoldFromOres**, **RS2**, **ERE**, **DP‑aware Selective Classification** | 幽灵梯度裁剪、动态稀疏度自适应、基于经验损失的蒸馏数据筛选、低秩残差编码 |
| 生成模型新范式 | 稀疏计数数据、跨模态生成、几何数据 | **Learning to Jump**, **MoleculeSDE**, **Geometric Algebra Transformer**, **Cognitively Inspired Cross‑Modal Diffusion** | 计数稀疏化“跳跃”过程、SE(3)‑对称 SDE、Clifford 代数化 Transformer、通道级图像条件的多模态扩散 |
| 图神经网络与大规模图分析 | 异质/异构图、图聚类、结构化注意力 | **Self‑attention Dual Embedding for Graphs with Heterophily**, **Dink‑Net**, **GATr** | 负注意力、非对称自注意力、端到端大图聚类、Clifford 代数等变性 |
| 可解释机器学习 & 可视化 | 标签噪声、表示解耦、模型可视化 | **BadLabel**, **Disentanglement via Latent Quantization**, **XAI for Additive Manufacturing**, **Visual Knowledge Discovery (GLC, Hyperblocks)** | 攻击式噪声、离散潜空间 + 强正则、SHAP 解释、交互式坐标系可视化 |
| 医疗/生命科学应用 | 因果发现、药物预训练、零‑shot分子学习 | **Understanding Breast Cancer Survival**, **MoleculeSDE**, **GIMLET** | 将因果图与生物 LLM 结合、SE(3)‑对称预训练、指令驱动的图‑文统一模型 |

---

### 二、代表性工作深度解读  

#### 1. 多智能体轨迹预测与自动驾驶安全  

| 序号 | 论文 | 核心贡献 | 方法要点 | 任务/实验 |
|------|------|----------|----------|-----------|
| **[1] NashFormer** | 将 **博弈逆强化学习** 融入轨迹预测，利用**局部纳什均衡**作为辅助损失，使模型在不预设动作分类的前提下捕获更多交互结果。实验在 Waymo Open Motion Dataset 的交互子集上提升 **33%** 的交互覆盖率。 |
| **[11] Potential‑based Credit Assignment** | 为 **协作式强化学习** 生成交通场景测试用例，提出**基于潜在函数的奖励形塑**（受反事实分析启发），解决多智能体的信用分配难题。仿真评估表明该方法在局部/全局奖励对比中表现更优。 |

> **科普**：传统轨迹预测只看“单车”或把所有可能的路径硬划分类别，而 **NashFormer** 通过把每辆车的行为看成参与“游戏”，让模型学会在多个车辆相互影响的情况下产生更丰富的预测；而 **Credit Assignment** 则是让强化学习“懂得谁该为事故负责”，从而自动生成更具挑战性的测试场景。

#### 2. 大语言模型对齐、隐私与高效部署  

| 序号 | 论文 | 核心贡献 | 方法要点 | 实验/评价 |
|------|------|----------|----------|-----------|
| **[2] Reward Collapse** | 发现 **基于排名的奖励函数** 在训练后期会导致所有 Prompt 得到 **相同的奖励分布**（奖励坍缩），并给出理论解释：排名目标缺少 Prompt 信息。提出 **Prompt‑aware 优化**，在插值区间内保证奖励随 Prompt 变化。实验显示显著降低坍缩现象。 |
| **[19] LLMs Can Understand Encrypted Prompt** | 用 **隐私计算友好的近似算子** 替代 Transformer 中的重计算/通信密集层，实验比最强基线 **Iron** 获得 **5×** 计算加速和 **80%** 通信降耗，准确率保持不变。 |
| **[18] Training Private Models That Know What They Don't Know** | 评估 **选择性分类器**（可拒绝）在 **差分隐私（DP）** 环境下的有效性，发现多数已有方法会泄露隐私。提出仅使用 **DP 训练产出的 checkpoint** 的新方案，兼顾隐私与拒绝率。 |
| **[5] DPFormer** | 解决 **DP‑Transformer** 的两大瓶颈：*每样本梯度裁剪的高计算成本* 与 *注意力分散*。创新 **Phantom Clipping**（降低裁剪开销）和 **Re‑Attention Mechan机制**（抑制注意力漂移），在长尾数据上保持高效且准确。 |
| **[23] LoRAPrune** | 首次在 **LoRA** 与 **结构化裁剪** 之间建立兼容桥梁：使用 LoRA 参数与梯度估算重要性，仅删去冗余 **通道/头**，在 50% 压缩下比 LLM‑Pruner 下降 **4.81/3.46** perplexity 并节省 52.6% 内存。 |

> **科普**：LLM 的强大能力来自“对齐”，即让模型输出符合人类偏好。**Reward Collapse** 暴露了传统对齐方式的盲点（所有问题都得到同样分），而 **Prompt‑aware** 方法则让奖励随不同提问而变化。另有两篇工作关注 **隐私**：**Encrypted Prompt** 用密码学友好的近似把模型部署在服务器‑客户端模式，**DP‑selective** 探索在 DP 训练下模型如何可靠地说“我不知道”。**DPFormer**、**LoRAPrune** 则从 **效率** 角度出发，分别通过梯度裁剪和结构化裁剪让大模型更易训练、部署。

#### 3. 强化学习的策略迁移、跨域适应与多目标优化  

| 序号 | 论文 | 核心贡献 | 方法要点 | 实验 |
|------|------|----------|----------|------|
| **[3] SMEC** | 提出 **选择性短视行为控制 (SMEC)**，通过 **混合价值函数** 评估旧策略短期行为与新任务长程价值的加权聚合，实现策略共享。实验覆盖操作臂和行走任务，显著优于现有重用方法。 |
| **[4] VGDF** | 将 **跨域数据筛选** 从“动力学差异”转向 **价值一致性**：只保留在两域上价值目标相近的转移。对 kinematic 与 morphology 转移的多环境实验表明性能领先。 |
| **[15] QTD** | 研究 **分位数 TD (Quantile TD) 学习** 在仅关注均值的情形下仍能超越传统 **TD**；理论证明即使不需要分布信息，也能因**更低的方差**获得更好收敛。 |
| **[33] Distributionally Robust Q‑learning** | 给出 **KL‑ambiguity** 设定下的 **方差削减** Q‑学习及其 **样本复杂度** 上界 $\tilde O(|S||A|(1-\gamma)^{-4}\epsilon^{-2})$，首次实现与模糊度大小无关的复杂度。 |
| **[38] GRD (Generative Return Decomposition)** | 用 **因果生成模型** 对奖励进行 **可解释的重分配**，先识别不可观测的 Markov 奖励再利用因果结构训练策略。实验显示对延迟奖励任务的显著提升并提供可视化解释。 |
| **[26] SDMGrad / SDMGrad‑OS** | 提出 **方向导向多目标梯度** 正则化，统一 GD 与 MGDA、CAGrad 的优势，支持大规模目标采样；收敛至 **Pareto** 或线性组合点并在多任务 RL/SL 中表现更好。 |

> **科普**：在强化学习中，**策略重用** 就是把以前学到的“技巧”搬到新任务中。**SMEC** 只取旧策略的“短视”片段并与新任务的长期规划混合；**VGDF** 则在模拟器和真实机器人之间挑选“价值相近”的经验数据。**QTD** 与 **分布式 Q‑学习** 则从理论层面说明学习整个回报分布（而非均值）本身就能带来更稳健的均值估计。**GRD** 把奖励的因果来源拆开，让人能看见“到底是哪一步导致了最终得分”。**SDMGrad** 则在多目标学习中提供一种统一、可证的梯度组合方式。

#### 4. 优化理论、初始化与硬件噪声  

| 序号 | 论文 | 关键结论 | 方法/分析 |
|------|------|----------|------------|
| **[6] SGDM 加动量平均** | 在强凸条件下 **大批量 SGDM** 收敛速度快于 SGD，且容许更大学习率；对 **Polyak‑averaging** 版本证明 **渐近正态性**，可用于不确定性量化。 |
| **[20] Activation & Normalization** | 通过 **Hermite 展开** 证明 **层归一化 + 非线性激活** 可使多层感知机的 Gram 矩阵指数收敛到单位矩阵，防止深层初始化的 **秩塌陷**。 |
| **[31] Batchnorm for IMC** | 在 **模拟内存计算（IMC）** 的模拟器噪声下，仅微调 **BatchNorm 参数** 就能显著补偿硬件非线性、寄生电阻、读噪声等，并几乎无需重新训练权重。 |
| **[34] HyperTime** | 通过 **lexicographic** 目标（
