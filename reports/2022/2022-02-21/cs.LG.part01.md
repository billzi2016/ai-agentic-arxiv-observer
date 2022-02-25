# 2022-02-21 · cs.LG · Part 1/1

> 论文数：38 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑02‑21 cs.LG 当日研究动态报告  

**全文基于 38 篇论文摘要撰写，严格忠实原文信息，保持所有模型、数据集、方法的英文原名。**  
报告结构如下：

1. 【热点方向概览】本日最受关注的技术主题  
2. 【代表性工作与核心贡献】按热点分组，对每组的关键论文进行总结与比较  
3. 【新颖方法速览】所有首次出现的模型/算法名称以及其技术要点（不重复前文）  
4. 【值得关注的趋势】从本日文献中提炼出的潜在研究走向  
5. 【完整论文清单】逐篇给出核心贡献、任务场景、实验对象或应用方向（方便快速检索）  

---

## 1. 热点方向概览  

| 序号 | 热点方向 | 涉及篇数 | 主要研究问题 |
|------|----------|----------|----------------|
| 🔹 1 | **鲁棒与安全**（对抗训练、隐私、鲁棒误差定义） | 7 篇（[2],[11],[31],[33],[29],[30],[34]）| 如何在保证模型准确性的同时提升对对抗扰动、隐私泄露或数据不平衡的抵抗能力。 |
| 🔹 2 | **图结构学习**（图神经网络、图增广、WL 表达能力） | 4 篇（[12],[15],[1],[28]）| 在大规模图、交通网络等场景下提升表示学习的准确性与可解释性。 |
| 🔹 3 | **强化学习与决策**（多智能体、探索、游戏/关卡生成、软约束） | 6 篇（[4],[13],[22],[23],[17],[8]）| 处理多智能体协作、稀疏奖励探索、以及将人类约束/因果结构融入 RL。 |
| 🔹 4 | **大模型训练与硬件加速**（Transformer 线性化、NVM 加速、GPU 训练、Split‑Learning） | 6 篇（[24],[26],[10],[38],[27],[28]）| 通过算法改进、存储技术或分布式学习降低显存/计算瓶颈。 |
| 🔹 5 | **时序/异常检测**（多变量时间序列、GAN 伪异常、对比学习） | 4 篇（[3],[19],[35],[36]）| 学习复杂的时序依赖或异常分布，以提升工业/制造业的可靠性。 |
| 🔹 6 | **跨域/迁移学习**（微调 OOD、表示迁移、个性化隐私） | 4 篇（[7],[2],[29],[31]）| 在保持源任务性能的前提下，实现高效迁移或个体化隐私保护。 |
| 🔹 7 | **行业应用**（VLSI 设计、交通流预测、放射源定位、风险管理） | 6 篇（[5],[21],[20],[18],[25],[28]）| 将机器学习深度嵌入硬件设计、公共安全和运营决策中。 |

> **总体观察**：本日论文集中，“安全/鲁棒性”与“图/序列建模”是两大技术驱动力；同时，**硬件‑算法协同**（NVM、GPU、分布式）和 **强化学习向真实约束/因果结构迁移** 的趋势尤为明显。

---

## 2. 代表性工作与核心贡献  

### 2.1 鲁棒与安全  

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **[2] Transferring Adversarial Robustness Through Robust Representation Matching** | 提出 **Robust Representation Matching (RRM)**，把已对抗训练好的教师模型的鲁棒特征直接迁移到结构不同的学生模型。 | 采用学生‑教师框架，新增 **鲁棒表征匹配 loss**，显著降低对抗训练时间。 | CIFAR‑10（1.8×加速）与 Restricted‑ImageNet（18×加速） |
| **[11] Robustness and Accuracy Could Be Reconcilable by (Proper) Definition** | 通过重新定义 **robust error** 为 **SCORE**（局部等变误差），消除传统“鲁棒‑准确率必然冲突”。 | 将 KL 换成多种距离度量，可直接最小化 SCORE；实验在 **RobustBench / AutoAttack** 上夺冠。 | 多种对抗基准（CIFAR‑10、ImageNet） |
| **[31] Semi‑Implicit Hybrid Gradient Methods with Application to Adversarial Robustness** | 将 **半隐式混合梯度 (SI‑HG)** 推广到非凸‑非凹的极小极大问题，提升对抗训练收敛速度。 | 收敛速率 **O(1/K)**，优于 DAT 与 YOPO 的 **O(1/√K)**；实现了一个实用的 **SI‑HG‑AT** 变体。 | 多种对抗训练任务，实验显示更快收敛且鲁棒性更好。 |
| **[33] Privacy Leakage of Adversarial Training Models in Federated Learning Systems** | 揭示 **对抗训练模型在联邦学习中更易泄露私有训练样本**，并提供了可在实际 FL 环境中复现的攻击实现。 | 通过重建攻击，从全局对抗模型恢复单个用户的训练图像，即便批量大小很大。 | 联邦学习模拟，攻击成功率显著。 |
| **[29] Individualized PATE: Differentially Private Machine Learning with Individual Privacy Guarantees** | 在 **PATE** 框架上实现 **个体化隐私预算**，不同数据拥有者可自行设定 ε。 | 两种新算法，理论隐私上界更紧；实验在 MNIST、SVHN、Adult 上提升准确率。 | DP‑ML 任务，展示隐私‑效用的改进空间。 |
| **[30] Non‑Volatile Memory Accelerated Posterior Estimation** | 利用 **非易失性存储(NVM)** 直接保存大量后验样本，实现 **后验分布的完全采样**，突破传统高维后验近似的瓶颈。 | 将大容量持久存储用于贝叶斯推断，实现高保真后验估计。 | 对比高斯近似，显示在下游任务上预测更可靠。 |
| **[34] Imbalanced Classification via Explicit Gradient Learning From Augmented Data** | 提出 **显式梯度学习** 的元学习方法，通过自动生成少数类样本并学习它们在梯度中的权重，缓解类别不平衡。 | 端到端 meta‑learning 框架，生成的少数类实例直接影响网络更新。 | 合成与真实不平衡数据集，显著提升少数类召回率。 |

**共性**：所有工作都在“提升安全/隐私/鲁棒性”的同时，**降低计算成本**（RRM、SI‑HG、NVM）或 **提升实际效用**（个体化 DP、显式梯度）。  

**差异化亮点**：  
- **[2]** 与 **[31]** 侧重 **训练过程加速**；  
- **[11]** 重塑理论基础，提出 **SCORE** 重新定义鲁棒误差；  
- **[33]** 则聚焦 **攻击面**，揭露对抗训练的负面效应；  
- **[29]** 与 **[30]** 通过 **硬件/隐私层面创新**，分别解决不同维度的实用难点。

---

### 2.2 图结构学习  

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **[12] Model‑Agnostic Augmentation for Accurate Graph Classification** | 提出两种 **模型无关的图增强** 方法：**NodeSam**（节点划分‑合并） 与 **SubMix**（子图混合），满足五大增广属性。 | NodeSam 通过结构平衡降低语义改变风险；SubMix 用软标签融合多图信息。 | 社交网络与分子图分类，显著超越现有增广基准。 |
| **[15] 1‑WL Expressiveness Is (Almost) All You Need** | 系统性实验表明 **一阶 Weisfeiler‑Leman (1‑WL)** 已足以在多数公开图数据集上实现近 100% 分类上限。 | 通过对比多种 WL‑based网络与更高表达模型，展示 **WL** 的实用足够性。 | 多个标准图分类基准（OGB、TU datasets） |
| **[1] RTGNN: A Novel Approach to Model Stochastic Traffic Dynamics** | 将 **图神经网络** 与 **循环结构** 结合，构建 **Recurrent Traffic Graph Neural Network (RTGNN)**，能够在 **Markov** 假设下预测所有本地区车辆的联合状态并显式建模 “意图”。 | 兼容现有运动规划框架，输出满足规划假设的概率状态分布。 | 真实交通数据集，比较预测精度与 SOTA 同类模型。 |
| **[28] Data‑Driven Traffic Assignment: A Novel Approach for Learning Traffic Flow Patterns Using a Graph Convolutional Neural Network** | 将 **交通流分配** 问题转化为 **GCNN** 预测任务，直接学习 OD‑to‑link 流的映射，无需显式假设均衡行为。 | 采用扩散过程在节点⇢边上传递需求，训练后可即时预测大规模网络流。 | Sioux Falls 与 East Massachusetts 路网，MAE < 2% 误差。 |

**共性**：利用 **图结构** 捕捉 **空间依赖**（交通、分子、社交），并通过 **数据驱动** 替代传统模型假设。  

**差异化亮点**：  
- **[12]** 聚焦 **图数据增强**，提供 **模型无关** 的通用方案。  
- **[15]** 通过实证挑战 “更深更宽更复杂即更好” 的直觉，强调 **算法简洁性**。  
- **[1]** 与 **[28]** 将 **图网络** 应用于 **交通系统**，但 **[1]** 更侧重 **随机意图建模** 与 **规划耦合**，**[28]** 则关注 **流量分配的端到端学习**。

---

### 2.3 强化学习与决策  

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **[4] Double Thompson Sampling in Finite stochastic Games** | 为 **有限折扣 MDP** 提出 **Double Thompson Sampling (DTS)**，实现 **\(\tilde{O}(D\sqrt{SAT})\)** regret，并进一步推出 **\(\tilde{O}(\sqrt{T}/S^{2})\)** 的更紧上界。 | 第一步对转移矩阵进行后验抽样；第二步引入计数后验平衡局部‑全局最优动作。 | 合成随机游戏实验，验证理论界限与实际性能。 |
| **[13] MCMARL: Parameterizing Value Function via Mixture of Categorical Distributions for Multi‑Agent Reinforcement Learning** | 采用 **Mixture of Categorical (MC) 分布** 对 **个体 & 全局 Q** 进行分布式建模，定义 **五种基本分布运算** 以推广 VDN、QMIX 等因子化方法。 | 证明 **DIGM** 原则，保证全局与局部贪婪动作的一致性。 | 随机矩阵游戏、StarCraft II 微观管理，展示分布式价值函数的优势。 |
| **[22] Learning Behavioral Soft Constraints from Demonstrations** | 提出 **Max Entropy Inverse Soft Constraint IRL (MESC‑IRL)**，能够从示范中学习 **硬/软约束**（状态、动作、特征层面），并可跨环境迁移。 | 统一硬约束与软约束的逆强化学习框架，提升对复杂规则的捕获能力。 | 合成与真实任务（含规则冲突）上实现 SOTA 表现。 |
| **[23] Learning Causal Overhypotheses through Exploration in Children and Computational Models** | 构建 **因果结构可控的 RL 环境**，比较儿童与算法的探索策略，发现二者在 **信息增益** 与 **因果发现** 目标上的显著差异。 | 环境提供显式因果图，实验涵盖人类儿童与多种 RL 探索算法。 | 以因果探索为核心，对比行为差异，提出新型探索激励方向。 |
| **[8] CCPT: Automatic Gameplay Testing and Validation with Curiosity‑Conditioned Proximal Trajectories** | 结合 **好奇心奖励** 与 **模仿学习** 的 **Curiosity‑Conditioned Proximal Trajectories (CCPT)**，在专家轨迹邻域内系统探索 3D 游戏关卡，自动发现 bug 与设计缺陷。 | 通过近似专家轨迹的 “好奇心驱动” 探索提升覆盖率。 | 自建 AAA 级 3D 导航环境，显著超过基线的 bug 发现率。 |
| **[17] Path of Destruction: Learning an Iterative Level Generator Using a Small Dataset** | 将 **关卡生成** 视为 **迭代修复** 过程，先对原始关卡进行大量“破坏”生成合成数据，再训练卷积网络学习 **修复动作**，实现从随机起点逐步生成可玩关卡。 | 通过“破坏‑修复”循环，利用极少量原始关卡学习通用生成器。 | 通过 Zelda、Danger Dave、Sokoban 三类 2D 游戏验证，生成独特且可玩关卡。 |

**共性**：大多数工作均围绕 **不确定性建模**（DTS、MC‑MARL）、**人类行为约束**（MESC‑IRL、CCPT、Path of Destruction）以及 **因果/探索机制**（[23]）展开。  

**差异化亮点**：  
- **[4]** 与 **[13]** 在 **理论 regret** 与 **分布式价值函数** 上做出严谨贡献。  
- **[22]** 与 **[23]** 引入 **软约束** 与 **因果探索**，把人类认知特征引入 RL。  
- **[8]**、**[17]** 将 RL 用于 **游戏内容检验/生成**，展现了 RL 在工业创意流程中的实用价值。

---

### 2.4 大模型训练、硬件加速与系统优化  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **[24] Survey on Large Scale Neural Network Training** | 系统综述 **显存压缩、算子融合、通信优化** 等六大类大规模训练技术，提供方法对比表和开源实现指引。 | 分类、比较、实证评估（包括 ZeRO、PipeDream 等），帮助研究者快速定位适用技术。 | 综合文献与公开实验，形成完整技术地图。 |
| **[26] Transformer Quality in Linear Time** | 设计 **gated attention unit** 与 **线性近似**，推出 **FLASH**，在
