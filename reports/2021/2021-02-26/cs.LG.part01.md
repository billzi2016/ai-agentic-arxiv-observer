# 2021-02-26 · cs.LG · Part 1/1

> 论文数：31 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑02‑26 cs.LG 当日研究动态报告  

**信息来源**：该日 arXiv 中 cs.LG 类别共 31 篇论文（标题+摘要）。  
**报告原则**：全部基于摘要原文，严禁补充、臆造；专有名词、模型、数据集、方法名称全部保留英文原形；面向非专业读者提供概念性解释，力求信息密度高、结构清晰。

---

## Ⅰ 热点方向概览  

| 方向 | 核心议题 | 代表性论文（编号） |
|------|----------|-------------------|
| **1. 鲁棒与安全学习** | 对模型误设、对抗攻击、数据投毒、分布式安全约束的防御与优化 | 1、9、18、19、24、27、29 |
| **2. 联邦学习与隐私/公平** | 客户端贡献评估、系统异构公平、局部差分隐私、模型不确定性 | 4、10、11、22 |
| **3. 图结构与半监督学习** | 图正则化、图嵌入、SE(3) 等几何等变模型、路网大图分区 | 3、8、28 |
| **4. 可解释性、模型不确定性与知识蒸馏** | 层级解释、交互效应、提示点选择、模型不确定性度量 | 5、14、25、31、22 |
| **5. 高效训练与资源受限环境** | 低精度训练、富集/稀疏参数、训练过程的“边缘稳定性”、丰富训练 regime、自动化超参数调优 | 15、16、27、29、23 |
| **6. 新的深度学习框架/工具** | Swift for TensorFlow、GaNDLF、SE(3)-Transformer 迭代实现 | 2、30、8 |
| **7. 业务/应用驱动** | 金融推荐、原始地震数据处理、特征获取主动选择、迭代学习控制、核函数神经化 | 13、20、21、12、6 |

> **总体趋势**：在 2021 年初，机器学习社区正从“模型精度提升”向“模型鲁棒性、可解释性、资源效率和公平性”四条主线同步推进。尤其是（1）对模型误设或外部攻击的鲁棒化方法出现系统化理论（如安全分布式 RL、Moreau‑Yosida f‑GAN），（2）联邦学习从安全/公平评估扩展到系统异构适配（Ordered Dropout），（3）图结构学习与几何等变模型得到更成熟的实现框架（Iterative SE(3)‑Transformer），（4）对训练过程本身的数学理解（Edge of Stability、Noisy Truncated SGD）日趋深入。

---

## Ⅱ 代表性工作详解  

### 1. 鲁棒与安全学习  

| 论文 | 主要贡献 & 方法 | 任务场景 | 实验对象 |
|------|----------------|----------|----------|
| **[1] Adapting to Misspecification in Contextual Bandits with Offline Regression Oracles** | 提出一族只依赖离线回归 Oracle 的 Contextual Bandit 算法。通过检测模型误设导致的 regret 上升，自动回退到安全策略，从而实现 **渐进退化** 的 regret 上界。相较于需要 **online / constrained** 回归 Oracle 的前作，省去主控算法，支持更广泛的函数逼近类。 | 在线推荐、广告投放等需要 **实时决策** 的情境。 | 通过离线回归 Oracle 的实验验证，展示在模型误设时仍能保持可接受的 regret。 |
| **[9] Safe Distributional Reinforcement Learning** | 将安全约束（期望、CVaR、方差、坏状态概率等）植入 **分布式 RL** 框架。基于 **distributional RL** 的价值分布描述，扩展安全策略优化，使算法在满足安全约束的同时保留分布式 RL 的学习效率。 | 自动驾驶、金融交易等安全关键的连续控制。 | 合成任务 + 真实金融环境，对比多种安全 RL 基准，证明兼顾安全性与收敛速度。 |
| **[18] Towards Robust and Reliable Algorithmic Recourse** (ROAR) | 首次关注 **模型漂移** 对已有反事实解释的破坏，利用 **对抗训练** 产生在模型更新后仍有效的 recourse。提供了理论下界证明现有方法在模型迁移时失效的概率，并给出 **额外成本上界**。 | 信贷、招聘等高风险决策的个人解释需求。 | 多个合成与真实数据集的实验，证明 ROAR 在模型更新后仍保持高成功率且成本可控。 |
| **[19] What Doesn't Kill You Makes You Robust(er): How to Adversarially Train against Data Poisoning** | 将 **Adversarial Training** 从推理阶段的对抗样本迁移到 **训练阶段的数据投毒防御**。在每轮训练中合成投毒样本并注入批次，实现对 **目标攻击、后门攻击** 的全方位防御。相比 DP‑SGD、传统对抗训练，保持更高的测试精度。 | 开放式机器学习平台、云端模型托管。 | 在 CIFAR‑10/100、SVHN 等数据集上，对抗多种投毒手段，展示鲁棒性提升与精度兼得。 |
| **[24] On the Generalization of Stochastic Gradient Descent with Momentum** | 从 **algorithmic stability** 角度分析 **SGD + Heavy‑Ball Momentum** 的泛化能力。发现标准动量在多轮训练下不满足稳定性，提出 **Early Momentum (SGDEM)** 变体并给出显式上界。对强凸损失证明标准动量仍能泛化。 | 任意深度网络的训练过程。 | 理论证明 + 实验验证，展示 SGDEM 在光滑 Lipschitz 损失上实现更好的泛化。 |
| **[27] Gradient Descent on Neural Networks Typically Occurs at the Edge of Stability** | 实证发现 **全批 GD** 在实际训练中经常运行在 **Edge of Stability**：最大 Hessian 特征值略高于阈值 \(2/\eta\)（\(\eta\) 为学习率），损失短期波动、长期递减。该现象挑战了 “学习率小于 2/Lipschitz 常数” 的传统假设。 | 所有使用全批 GD 的深度网络。 | 大量实验（ResNet、Transformer 等），提供代码供社区复现。 |
| **[29] Noisy Truncated SGD: Optimization and Generalization** | 研究 **Truncated SGD**（把小梯度截为 0）以及在此基础上加入 **Gaussian Noise** 的 **Noisy Truncated SGD (NT‑SGD)**。证明 NT‑SGD 在非凸优化中的收敛速率与普通 SGD 相同，并因噪声提升 **uniform stability**，从而获得更紧的泛化误差上界。 | 需要参数稀疏化或对噪声鲁棒的深度学习任务。 | 在 MNIST、Fashion‑MNIST、CIFAR‑10/100 上使用 VGG、ResNet 验证理论，显示 NT‑SGD 同时保持速度、精度、稀疏性。 |
| **[12] A Regret Minimization Approach to Iterative Learning Control** | 为 **迭代学习控制 (ILC)** 引入 **规划 regret**（worst‑case regret）指标，取代传统的随机噪声假设。基于 **非随机控制** 的最新进展，设计算法在模型不匹配/时变环境下最小化 regret。 | 机器人轨迹跟踪、工业自动化中的重复任务。 | 理论证明 + 多个基准实验，展示对模型误差更强的鲁棒性。 |

**共性**：这些工作均围绕 **“在不完美/不安全的环境中仍能保证学习性能”** 进行方法创新，且大多在 **理论保证 + 实验验证** 双轨并进。  
**亮点差异**：   
- 1 侧重 **离线回归 Oracle** 的轻量化实现，适配更广函数空间；  
- 9 将安全约束搬到 **分布式价值分布** 框架；  
- 18、19 把 **对抗训练** 应用于 **模型漂移** 与 **数据投毒** 两个不同的威胁面；  
- 24、27、29 关注 **优化过程本身的数学结构**，提供新型动量/截断/噪声机制并给出**泛化/稳定性** 解析。

---

### 2. 联邦学习、隐私与公平  

| 论文 | 核心方法 | 解决的实际痛点 | 实验与评估 |
|------|----------|----------------|------------|
| **[4] Efficient Client Contribution Evaluation for Horizontal Federated Learning** | 在 **水平 FL** 中，中心服务器利用 **强化学习** 训练一个 **数据价值估计器** 来评估每个客户端的梯度贡献，取代 **Leave‑One‑Out** 的枚举式计算。 | 贡献评估成本随参与方或特征维度指数增长，导致实际系统不可行。 | 在多种数据集上实验，证明在 **真实性** 与 **时间复杂度** 上均优于传统方法。 |
| **[10] FjORD: Fair and Accurate Federated Learning under heterogeneous targets with Ordered Dropout** | 提出 **Ordered Dropout**：通过对 DNN 参数进行 **有序、嵌套的“子模型”剪枝**（等价于 SVD），配合 **自蒸馏**，使每个客户端可加载与其计算/通信能力匹配的子网络。 | **系统异构**（不同设备算力/带宽）导致的公平性与训练效率低下。 | 在 CNN 与 RNN 上的多模态任务实验显示，FjORD 在保持整体精度的同时显著提升了弱设备的贡献度。 |
| **[11] Private and Utility Enhanced Recommendations with Local Differential Privacy and Gaussian Mixture Model** | 将 **Bounded Laplace (BLP)** 噪声机制（满足 \(\epsilon\)-LDP）与 **Gaussian Mixture Model** 结合，用 GMM 估计噪声后进行 **矩阵分解 (MF)** 推荐。提供 **噪声尺度充分条件** 的理论分析。 | LDP 保护用户隐私但导致推荐精度急剧下降。 | 在 Movielens、Libimseti、Jester 三个真实数据集上，显著提升了 LDP 条件下的预测准确率。 |
| **[22] NOMU: Neural Optimization-based Model Uncertainty** | 设计两段式网络：**预测子网** + **不确定性子网**，并使用特制 **loss** 强制满足 **五大不确定性 desiderata**。可在已有 NN 上“外挂”不确定性估计。 | 现有不确定性基准在 **无噪声、少样本** 环境下表现不佳，且缺乏对 Bayesian 理论的完整遵循。 | 在回归基准与 **无噪声贝叶斯优化** 实验中均取得或超越最先进方法的表现。 |

**共性**：四篇均聚焦 **联邦学习生态的公平、隐私与可信度**，通过 **轻量化评估**（[4]）、**模型结构可裁剪**（[10]）、**噪声恢复**（[11]）和 **不确定性量化**（[22]）四个维度提升系统可部署性。  

---

### 3. 图结构与几何等变学习  

| 论文 | 方法概览 | 研究对象 | 关键实验 |
|------|----------|----------|----------|
| **[3] Graph-based Semi-supervised Learning: A Comprehensive Review** | 系统化 **GSSL** 的分类 taxonomy：**graph regularization** 与 **graph embedding** 两大类；提供最新代码、数据集、应用链接。 | 大规模半监督学习任务（图文、社交网络、医学等）。 | 综述性质，无实验；但提供大量资源指引后续研究。 |
| **[8] Iterative SE(3)-Transformers** | 在 **SE(3)-Transformer** 基础上实现 **迭代版**，处理 **3D 图数据**（如蛋白质）时加入 **多轮注意力更新**；分析迭代 vs 单轮的差异。 | 3D 分子结构、点云、刚体运动。 | 提供 toy 问题实验，展示迭代模型在捕捉全局几何信息上的优势；代码开源。 |
| **[28] Partitioned Graph Convolution Using Adversarial and Regression Networks for Road Travel Speed Prediction** | 先用 **图划分** 将大规模路网拆成稠密子图，再对每个子图训练 **对抗正则化卷积网络 + 回归网络**，输出 **速度直方图**（而非单一标量）。 | 丹麦路网（850k 条道路，覆盖率 23.88%）的实时行程时间预测。 | 采用 100 条子图（≈500 条道路/子图）时取得 **71.5% 交叉** 与 **78.5% 相关系数** 的最佳表现；对比 10、20 子图的下降趋势。 |

**共性**：围绕 **大规模、稀疏、不规则图** 的学习挑战；分别从 **理论梳理**（[3]）、**几何等变模型的迭代化**（[8]）以及 **图划分+对抗卷积的工业级应用**（[28]）三条路向展开。
