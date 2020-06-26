# 2020-06-22 · cs.LG · Part 1/1

> 论文数：77 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑06‑22  cs.LG  当日研究动态报告**  
（共 77 篇论文，按照主题进行系统归纳。以下内容全部基于摘要原文，未进行任何捏造或推断，专有名词、模型、数据集、方法均保留英文原形）

---

## 一、热点方向概览

| 序号 | 方向 | 核心议题 | 代表性论文 |
|------|------|----------|------------|
| 1 | **弱监督 / 半监督学习** | 正例‑未标记（PU）学习、自蒸馏、元学习的半监督、跨客户端一致性 | Self‑PU、Self‑Knowledge Distillation (PS‑KD)、Federated Semi‑Supervised Learning (FedMatch)、AMIGo、Learning with AMIGo |
| 2 | **模型压缩与高效推理** | 权值冗余利用、快速结构剪枝、对数剪枝、离散流压缩、无结构剪枝的损失建模 | Exploiting Weight Redundancy in CNNs、Rapid Structural Pruning (STAMP)、Logarithmic Pruning is All You Need、IDF++、Revisiting Loss Modelling for Unstructured Pruning |
| 3 | **强化学习（RL）理论与安全** | 自博弈近最优、约束组合优化、风险敏感、生态/安全RL、因果RL、POMDP 采样效率 | Near‑Optimal Reinforcement Learning with Self‑Play、Constrained Combinatorial Optimization with RL、Risk‑Sensitive Reinforcement Learning、Ecological Reinforcement Learning、Provably Efficient Causal RL、Sample‑Efficient Reinforcement Learning of Undercomplete POMDPs |
| 4 | **图神经网络（GNN）及其生态** | GNN 框架库、节点嵌入、超图、层次信息传播、图‑强化学习、逆景观遗传学 | Spektral、SANNE、HNHN、Hierarchical Inter‑Message Passing for Molecular Graphs、Graph Neural Networks and Reinforcement Learning for Behavior Generation、Graph Learning for Inverse Landscape Genetics |
| 5 | **理论学习与优化下界** | 超多项式下界、PAC‑Bayes 可微目标、α‑loss 曲面、深度‑宽度交互、带约束的多臂赌博 | Superpolynomial Lower Bounds for Learning One‑Layer Neural Networks、Differentiable PAC‑Bayes Objectives、On the α‑loss Landscape in the Logistic Model、The Depth‑to‑Width Interplay in Self‑Attention、Bandit algorithms: Letting go of logarithmic regret for statistical robustness |
| 6 | **可解释性、稳健性与安全** | 对抗多攻击鲁棒、数据投毒基准、LIME 采样鲁棒、感知感知对抗训练 | Learning to Generate Noise for Multi‑Attack Robustness、Just How Toxic is Data Poisoning?、Improving LIME Robustness with Smarter Locality Sampling、Perceptual Adversarial Training (PAT) |
| 7 | **自动超参数/任务搜索** | 多任务贝叶斯优化、阶段树去冗余、元学习的任务适应 | MUMBO、Hippo、Set‑based Task‑Adaptive Meta‑Pruning (STAMP) |
| 8 | **医学与生物信息学应用** | Alzheimer 病脑图像分类、Parkinson 步态分期、蛋白折叠识别、复杂数深度学习 | Self‑PU（ADNI 数据）、Machine learning discrimination of Parkinson’s Disease stages、A Trainable Optimal Transport Embedding (OTK)、C‑SURE (Complex‑valued DL) |
| 9 | **持续学习与元学习** | RNN 持续学习、元学习算法选择、支持恢复元学习 | Continual Learning in Recurrent Neural Networks、Siamese Meta‑Learning and Algorithm Selection、Meta Learning for Support Recovery in High‑dimensional Precision Matrix Estimation |
|10| **可重复性与数据治理** | 机器学习流水线可追溯、FAIR 数据、差分隐私生成模型 | Machine Learning Pipelines: Provenance, Reproducibility and FAIR Data Principles、P3GM（差分隐私生成模型） |

下面对每个热点方向进行 **详细展开**，包括共性概括、代表性工作深度剖析以及各工作之间的差异亮点。

---

## 二、深度解析

### 1. 弱监督 / 半监督学习

#### 1.1 共同挑战
- 真实场景常常只能获得少量标记（正例）或根本没有标签，需要 **从未标记数据中挖掘潜在监督信息**。  
- 传统 PU / 半监督方法往往依赖 **重要性重加权** 或 **伪标签**，但对模型自身的学习能力利用不足。

#### 1.2 代表性工作

| 论文 | 创新要点 | 实验/数据集 |
|------|----------|--------------|
| **Self‑PU** | 将 **自训练 (self‑training)** 与 PU 学习深度融合；三大“self”模块：① 自步进训练（自适应发现可信正/负样本）② 实例感知自校准损失③ 自蒸馏教师‑学生正则化；在 MNIST、CIFAR‑10 PU 基准以及 ADNI Alzheimer 脑影像上取得 SOTA。 | MNIST、CIFAR‑10 PU 基准；ADNI（阿尔茨海默症）数据库 |
| **Self‑Knowledge Distillation (PS‑KD)** | **渐进式软化硬标签**：目标 = λ·真实标签 + (1‑λ)·历史预测；可视为模型自我成为老师；对难例自动放大梯度，提升校准与排序性能；适用于图像分类、目标检测、机器翻译。 | 多任务实验（ImageNet、COCO、WMT） |
| **FedMatch**（Federated Semi‑Supervised Learning） | 在 **联邦学习** 场景下提出 **跨客户端一致性损失** 与 **参数分离**（标签‑无标签子网），支撑两种标签分布（客户端本地 / 服务器集中）。实验表明显著优于本地半监督与 naïve 联邦+半监督 组合。 | 多种联邦数据划分实验 |
| **AMIGo**（Adversarially Motivated Intrinsic Goals） | 元学习框架：teacher 生成 **对抗性内在目标**，student 在无外部奖励的环境中学习通用技能；“构造性对抗”目标确保目标既具挑战性又可实现，形成自然 curriculum。 | 多个程序化生成任务（Procgen）对比多种内在动机方法、SOTA RL 方法 |
| **Learning with AMIGo**（同上） | 强调 **goal‑conditioned 学习** 与 **teacher‑student 交互**，在稀疏奖励环境中实现 **任务无关** 的技能学习。 | 同上 |

#### 1.3 区别与亮点
- **Self‑PU** 强调 **模型自我监督信号**（自蒸馏）与 **自步进样本扩展**，并在医学影像等真实 PU 场景验证；  
- **PS‑KD** 更侧重 **软化标签** 与 **硬例挖掘**，可直接嵌入任何监督任务；  
- **FedMatch** 把 **半监督** 与 **联邦** 结合，创新的 **跨客户端一致性 loss** 与 **参数分离** 解决了标签分布不均的实际挑战；  
- **AMIGo** 引入 **教师‑学生对抗式目标生成**，实现了 **从无奖励到有奖励** 的渐进学习，强调 **任务独立的内在动机**。

> **趋势**：弱监督方法正从单一伪标签向 **自我蒸馏、跨域一致性、元学习目标生成** 多元化方向演进，且逐步进入 **医学、联邦** 等高价值应用。

---

### 2. 模型压缩与高效推理

#### 2.1 共同问题
- **计算/存储瓶颈**：CNN、Transformer 等模型在边缘设备或大规模云训练中代价高。  
- 主流手段 **剪枝（pruning）** 与 **量化（quantization）** 已成熟，但仍有 **冗余结构未被利用**。

#### 2.2 关键贡献

| 论文 | 方法要点 | 实验结果 |
|------|----------|----------|
| **Exploiting Weight Redundancy in CNNs** | 观察 **重复模式**（重复数值模式）在剪枝/量化后显著增加，提出基于 **Huffman 编码**、**块稀疏矩阵** 的压缩方案，额外实现 **1.4×‑3.1×** 的压缩比。 | 多个经典 CNN（ResNet、VGG） |
| **Rapid Structural Pruning (STAMP)** | **任务自适应的元剪枝**：在大规模预训练模型上，用 **元学习** 生成针对目标数据集的剪枝掩码；仅需少量梯度步即可恢复性能，训练速度提升 **数十倍**。 | CIFAR‑10、ImageNet 子集，压缩率显著提升 |
| **Logarithmic Pruning is All You Need** | 在 **Lottery Ticket Hypothesis** 框架下，证明 **对数规模的神经元/权重** 足以逼近目标子网络，削弱了原先的 **多项式假设**，提供更紧的理论上界。 | 理论证明 + 小规模实验 |
| **IDF++** | 对 **整数离散流（Integer Discrete Flow）** 进行理论与架构改进，证实 **离散流的表达能力** 不逊于连续流；通过 **结构改动** 实现 **更少层数** 仍保持或提升压缩率。 | 多种离散流模型对比 |
| **Revisiting Loss Modelling for Unstructured Pruning** | 对 **一阶/二阶泰勒展开** 的剪枝损失建模进行系统对比，强调 **局部性** 与 **微调后性能不一定正相关**，为剪枝准则提供新视角。 | 多网络实验验证 |

#### 2.3 差异与前沿
- **重复模式压缩**（Weight Redundancy）从 **信息论角度**（Huffman）入手，是对 **权值分布结构** 的全新利用；  
- **STAMP** 通过 **元学习** 让剪枝过程 **任务感知**，解决了传统剪枝“一刀切”的局限；  
- **Logarithmic Pruning** 给出 **更强的理论保证**，暗示 **极度过参数化** 仍可以在 **log‑scale** 下实现可训练子网络；  
- **IDF++** 打破了离散流“不可表达” 的误解，提供 **更轻量的离散流实现**；  
- **Loss Modeling** 指出 **剪枝后微调** 的不确定性，提醒研究者不应仅关注 **剪枝前的损失估计**。

> **趋势**：模型压缩正从 **静态剪枝/量化** 向 **结构化冗余挖掘、元学习自适应剪枝、信息论编码** 方向转型，且理论与实践的结合更加紧密。

---

### 3. 强化学习（RL）理论、算法与安全

#### 3.1 研究热点
- **自博弈 (self‑play)** 在零和游戏中的样本复杂度提升；  
- **约束组合优化** 通过 **CMDP** 表达；  
- **风险感知** 与 **安全学习** 的理论界限；  
- **因果推断** 与 **观测数据** 的结合提高样本效率；  
- **生态环境特性**（非重置、稀疏奖励）对学习的影响。

#### 3.2 代表性论文

| 论文 | 主要贡献 | 理论/实验 |
|------|----------|-----------|
| **Near‑Optimal Reinforcement Learning with Self‑Play** | 为 **两人零和马尔可夫博弈** 提出 **乐观版 Nash Q‑learning**（样本复杂度 $\tilde O(SAB)$） 与 **Nash V‑learning**（$\tilde O(S(A+B))$），匹配信息‑理论下界（除回合长度外）。 | 复杂度证明 + 实验对比 |
| **Constrained Combinatorial Optimization with Reinforcement Learning** | 将 **约束组合问题** 视为 **完全可观测的 CMDP**，使用 **惩罚信号** 代替约束检查，并采用 **memory‑less 网络** 超越传统序列‑to‑seq。 | Job Shop、Resource Allocation 实验，优于启发式/元启发式/CP |
| **Risk‑Sensitive Reinforcement Learning** | 在 **指数效用** 风险模型下设计 **RSVI** 与 **RSQ** 两种 **风险感知乐观** 算法，给出 **$\tilde O(\lambda(|\beta|H^2)\sqrt{H^3S^2AT})$** 的上界，并证明 **风险系数 $\beta$ 与回合长度 $H$ 的指数依赖** 为不可避免的下界。
