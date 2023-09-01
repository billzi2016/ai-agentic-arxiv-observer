# 2023-08-28 · cs.LG · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑08‑28 cs.LG 当日研究动态报告  

**数据来源**：本日 arXiv cs.LG 类别共收录 48 篇论文（标题+摘要）。报告全部基于摘要原文撰写，未进行任何捏造或推断。专有名词、模型、数据集、代码链接等均保留英文原形。  

---

## 一、热点方向概览  

| 热点方向 | 涉及篇数 | 主要研究议题 |
|----------|----------|--------------|
| **1. 强化学习 ↔ 自监督 / 元学习的跨界** | 8 篇 | 用强化学习为生成式模型、调度、经济调度等提供新目标；将自监督/元学习与少样本、公平、持续学习结合；算法层面出现 **双层优化**、**元梯度**、**策略多样性** 等新技术。 |
| **2. 大模型轻量化与边缘部署** | 7 篇 | 通过 **Mixture‑of‑Experts (MoE)**、**稀疏/低秩**、**快速前馈(Fast Feedforward)**、**Diffusion** 与 **DP** 等手段，把上百亿参数模型搬到移动/边缘设备或实现更高效的推理。 |
| **3. 隐私、鲁棒性与可解释性** | 9 篇 | 关注 **机器忘记（Machine Unlearning）**、**联邦学习数据泄漏**、**对抗/认证鲁棒性**、**异常检测**、**情绪识别**、**模型偏见** 等安全/伦理议题。 |
| **4. 图与时空建模的创新** | 10 篇 | 异构图异常检测 **HRGCN**、Transformer‑GNN 融合 **TransGNN**、交通预测 **MAGCRN**、大图模型 **Large Graph Models**、图嵌入重建 **RESTORE**、基于 PDE 的 **Mosaic Flow** 等，涵盖 **图结构、时空序列、物理‑信息神经网络** 等多种场景。 |
| **5. 编译器、系统层面优化** | 6 篇 | **XLA** 编译器的 Pass 排序强化学习、**Bandit** 上的 **GWA‑UCB1**、**DAG** 任务调度的深度强化学习、**分布式双坐标上升**、**冲突感知自动机学习 (C3AL)** 等，聚焦 **多阶段优化、分布式计算、容错**。 |
| **6. 其他前沿** | 4 篇 | ① 关注 **注意力核回归** 的预条件化；② **稀疏/低秩** 训练的 **Maestro**；③ **自监督异常检测** 的方法论审视；④ **模型汤 (model soup)** 在 OOD 表现提升等。  

---

## 二、代表性工作深度解析  

### 1. 强化学习 ↔ 自监督 / 元学习的跨界  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|------|----------|----------|-----------|
| **4** | **Bootstrapped Meta Self‑Supervised Learning (BMSSL)** | 首次在统一的 **双层优化** 框架中，将 **元学习** 与 **自监督学习** 结合，实现“少量标注、无监督、经验学习”三大人类学习优势。 | - 将任务重构为可并行的元学习任务；<br>- 采用 **元梯度** 生成 **自举目标**，让模型自身成为教师；<br>- 在理论层面分析了元学习与自监督的等价关系。 | 在若干视觉基准上完成理论与实证验证，明显提升了少样本视觉表征学习效果。 |
| **6** | **Policy Diversity for Cooperative Agents** | 针对多智能体强化学习 (MARL) 中 **政策多样性** 的缺失，提出 **Moment‑Matching Policy Diversity** 方法，实现显著的策略差异化。 | - 用 **最大均值差异 (Maximum Mean Discrepancy, MMD)** 正则化不同团队策略的轨迹分布；<br>- 通过 **动作差异** 的矩匹配实现可调节的多样度。 | 在“团队射击”任务上验证，生成了多种互补合作策略，提升了任务灵活性。 |
| **8** | **Reinforcement Learning for Generative AI: A Survey** | 首次系统性综述 **RL** 在 **生成式 AI**（文本、图像、LLM）中的全景进展，提出统一 **taxonomy**。 | - 将 RL 在生成式模型中的 **奖励设计**（对抗、规则、学习的奖励模型）进行层次化归类；<br>- 特别覆盖大语言模型 (LLM) 方向的最新研究。 | 调研覆盖近 100 篇最新论文，为后续研究提供路线图。 |
| **28** | **Rate‑Optimal Policy Optimization for Linear MDPs** | 在 **线性马尔可夫决策过程** 中首次实现 **\(\widetilde O(\sqrt{K})\)** 的 **最优 regret**，统一 **随机带宽(bandit)反馈** 与 **全信息(对抗)反馈** 两种设置。 | - 采用 **策略优化** 而非值函数迭代；<br>- 在对抗环境下实现 **最优收敛率**，填补此前缺口。 | 通过合成线性 MDP 实验验证理论上界的紧致性。 |
| **29** | **Edge Generation Scheduling for DAG Tasks Using Deep Reinforcement Learning** | 将 **深度强化学习** 与 **图表示神经网络** 结合，实现 **DAG** 任务的 **宽度最小化** 调度（Edge Generation Scheduling, EGS），显著降低所需处理器数。 | - 先提出 **Trivial Schedulability** 检验；<br>- 用 DRL 学习 **边生成策略**，在保证截止期的前提压缩 DAG 宽度。 | 与最优 MILP 与现有启发式调度算法对比，取得更少处理器需求的优势。 |
| **42** | **Statistically Efficient Variance Reduction with Double Policy Estimation for Off‑Policy Evaluation** | 在 **序列建模** 的离线强化学习框架中加入 **双策略估计 (Double Policy Estimation)**，实现 **方差显著降低** 的离线评估。 | - 结合 **Decision Transformer** 的序列模型；<br>- 通过 **双策略** 同时估计行为策略与评估策略的概率密度。 | 在 OpenAI Gym / D4RL 基准上实现了相对 SOTA 的评估性能。 |
| **45** | **Optimal Economic Gas Turbine Dispatch with Deep Reinforcement Learning** | 将 **深度 RL**（DQN、PPO）与 **工业热力学仿真软件** (Siemens Energy) 直接耦合，实现 **燃气轮机经济调度** 的端到端学习。 | - 通过 **动态运行成本**（基于运行时长与循环次数）进行奖励设计；<br>- 对比传统调度方法，DQN 获得最高奖励，PPO 采样效率最高。 | 在阿尔伯塔 (加拿大) 的实际电网案例上进行仿真。 |
| **47** | **Reinforcement Learning for Sampling on Temporal Medical Imaging Sequences** | 使用 **双深度 Q‑learning** 与 **REINFORCE** 学习 **动态 MRI** 的采样策略，使得在固定重建网络下得到更高质量的图像。 | - 将采样模式视为 **马尔可夫决策过程**；<br>- 通过 **RL** 优化时序采样的组合策略。 | 在公开的动态 MRI 数据集上实现了显著的重构误差降低。 |

**共同趋势**：强化学习正从传统的 “策略学习” 向 **多任务、多层次目标** 跨界渗透，结合 **元学习、双层优化、方差控制** 等技术，为 **生成式模型、调度、工业控制、离线评估** 等提供更灵活、更高效的学习框架。

---

### 2. 大模型轻量化与边缘部署  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|------|----------|----------|-----------|
| **13** | **EdgeMoE: Empowering Sparse Large Language Models on Mobile Devices** | 首个针对 **Mixture‑of‑Experts (MoE)** LLM 的 **移动端推理引擎**，实现 **存储/计算双重节省**。 | - 将 **非专家权重** 常驻设备内存，**专家权重** 按需从外部存储加载；<br>- **专家位宽自适应** 与 **专家预加载** 两大技术降低 I/O 延迟；<br>- 只在激活的少数专家上进行计算。 | 在多种 MoE LLM（如 Mixtral‑8×7B）上对比基线，显著降低内存占用并提升推理速度。 |
| **32** | **Fast Feedforward Networks** | 提出 **Log‑time** 前馈结构 **Fast Feedforward (FFF)**，打破层宽度与推理成本的线性关系。 | - 通过 **条件执行** 与 **层级划分** 实现 **最多 220×** 推理加速；<br>- 与 **Mixture‑of‑Experts** 相比，计算更为“无噪声”。 | 在视觉 Transformer 中仅使用 **1%** 的神经元即可保持 **94.2%** 的预测性能。 |
| **35** | **Generating tabular datasets under differential privacy** | 首创 **TableDiffusion**：在 **差分隐私** 约束下使用 **扩散模型** 生成高质量表格数据。 | - 利用 **注意力机制** 学习 **可逆表格表示**；<br>- 通过 **噪声预测** 规避混合型表格的重建困难。 | 在多个真实医疗/金融表格数据集上实现 **SOTA** 合成质量，克服 GAN 的模式崩溃与不稳定。 |
| **46** | **Maestro: Uncovering Low‑Rank Structures via Trainable Decomposition** | 将 **低秩分解** 纳入网络训练过程（LoD），实现 **可训练的低秩层**，无需事后 SVD 剪枝。 | - 通过 **重要性排序采样** 在训练时决定每层的秩；<br>- 在特殊情形下等价于 **SVD/PCA**。 | 在多种 DNN 上实现 **更小 footprint** 且 **延迟‑精度** 可调的模型，适用于极端受限设备。 |
| **48** | **Do the Frankenstein, or how to achieve better out‑of‑distribution performance with manifold mixing model soup** | 提出 **Manifold Mixing Model Soup**：在 **CLIP** 微调后，将多个模型的 **潜在空间流形** 进行最优混合，显著提升 OOD 表现。 | - 通过 **流形对齐** 与 **加权混合** 生成融合模型；<br>- 在 OOD 基
