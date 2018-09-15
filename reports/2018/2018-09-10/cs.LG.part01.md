# 2018-09-10 · cs.LG · Part 1/1

> 论文数：25 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2018‑09‑10 cs.LG 当日研究动态报告**  
*(共 25 篇论文，全部按照摘要原文信息展开描述，未增添、未推断任何未出现的内容)*  

---

## 1. 当日研究热点概览  

| 序号 | 方向 | 代表性论文（标题） |
|------|------|-------------------|
| **A** | **强化学习在真实系统中的落地** | 5 《Learning Adaptive Display Exposure for Real‑Time Advertising》·8 《Adaptive Behavior Generation for Autonomous Driving using Deep Reinforcement Learning with Compact Semantic States》·16 《Expert‑augmented actor‑critic for ViZDoom and Montezumas Revenge》·20 《VPE: Variational Policy Embedding for Transfer Reinforcement Learning》 |
| **B** | **安全、隐私与对抗鲁棒** | 3 《Certified Adversarial Robustness with Additive Noise》·9 《Privacy‑Preserving Deep Learning via Weight Transmission》·15 《Not Just Privacy: Improving Performance of Private Deep Learning in Mobile Cloud》·17 《Universal Multi‑Party Poisoning Attacks》·14 《Does Your Phone Know Your Touch?》·2 《Efficient Counterfactual Learning from Bandit Feedback》 |
| **C** | **医学影像与多模态深度学习** | 4 《Deep MR Image Super‑Resolution Using Structural Priors》·6 《Shallow vs deep learning architectures for white matter lesion segmentation in the early stages of multiple sclerosis》 |
| **D** | **半监督/正负学习理论** | 1 《Sample Complexity of Nonparametric Semi‑Supervised Learning》·7 《Beyond the Selected Completely At Random Assumption for Learning from Positive and Unlabeled Data》 |
| **E** | **公平性、伦理与可解释性** | 13 《A Moral Framework for Understanding of Fair ML through Economic Models of Equality of Opportunity》 |
| **F** | **新型深度生成/图模型** | 19 《Convolutional Graph Auto‑encoder … for Probabilistic Spatio‑temporal Solar Irradiance Forecasting》·23 《ClusterGAN : Latent Space Clustering in Generative Adversarial Networks》·25 《Learning‑based Efficient Graph Similarity Computation via Multi‑Scale Convolutional Set Matching》·22 《Collapsed Variational Inference for Nonparametric Bayesian Group Factor Analysis》 |
| **G** | **系统/工具层面的支撑** | 10 《Torchbearer: A Model Fitting Library for PyTorch》·12 《SPASS: Scientific Prominence Active Search System with Deep Image Captioning Network》·21 《Deep Learning Towards Mobile Applications》·11 《Probabilistic Binary Neural Networks》·18 《Energy Disaggregation via Deep Temporal Dictionary Learning》 |

从整体上看，**“把强化学习、对抗鲁棒/隐私保护以及理论分析落地到真实业务或物理系统”** 是本次 cs.LG 版块最显著的趋势；与此同时，**医学影像、图结构生成和公平性伦理** 仍保持活跃，且出现了若干 **工具/平台型** 工作，表明社区正从算法创新向工程实现、跨域应用快速转移。

---

## 2. 代表性工作细分（按方向展开）

### 2.1 强化学习在系统控制与迁移中的实践  

| 论文 | 任务场景 | 方法核心 | 实验／验证 |
|------|----------|----------|------------|
| **5** 《Learning Adaptive Display Exposure for Real‑Time Advertising》 | 电商平台广告的 **动态曝光量** 与 **位置** 决策（兼顾用户体验与平台收益） | 将问题建模为 **Constrained Markov Decision Process with per‑state Constraint (psCMDP)**；提出 **两层约束强化学习** 框架，将原始问题拆解为 **state‑level** 与 **global‑level** 两个子任务；设计 **Constrained Hindsight Experience Replay** 进一步提升样本利用率 | 在真实的大规模电商日志上实验，展示在满足请求层和平台层约束的前提下实现 **显著收入提升**；对比传统固定曝光策略表现更好 |
| **8** 《Adaptive Behavior Generation for Autonomous Driving using Deep Reinforcement Learning with Compact Semantic States》 | 自动驾驶中的 **行为决策**（换道、加速、刹车） | 使用 **Compact Semantic State**：将雷达/LiDAR 的目标列表映射为 **关系型语义场景描述**；在此基础上采用 **Deep Reinforcement Learning**（中等层级动作集）并加入 **行为适配函数** 与 **参数化奖励**，实现 **在线行为偏好调节** 而无需重新训练 | 在模拟环境中验证，能够遵守交通规则并在多种交通情景下安全驾驶；展示 **少量专家知识** 即可训练出具备可调行为的智能体 |
| **16** 《Expert‑augmented actor‑critic for ViZDoom and Montezumas Revenge》 | 两个 **稀疏奖励** 的游戏环境（ViZDoom 迷宫、Montezuma’s Revenge） | 在 **Actor‑Critic** 基础上加入 **专家轨迹数据** 进行 **行为先导（behavioral cloning）** 辅助；通过调节超参数实现 **在无额外奖励设计的情况下** 加速学习 | 在 Montezuma’s Revenge 中稳定突破 **27 000 分**，且在部分实验中 **超过专家本身** 的表现；在 ViZDoom 上也显著优于纯强化学习 |
| **20** 《VPE: Variational Policy Embedding for Transfer Reinforcement Learning》 | **跨任务/跨环境** 的策略迁移（模拟摆锤、真实机械臂推物体） | 假设 **Q‑function** 由低维 **潜在变量** 生成；利用 **变分推断** 学习 **生成映射** 与 **潜在后验**；得到 **master policy** 能在新的潜在变量下快速适配 | 在摆锤仿真任务和 **simulation‑to‑real** 推物体任务上实验，证明只在潜在空间搜索即可获得高效迁移，显著降低重新训练成本 |

**共性**：四篇均关注 **约束、可迁移或可调** 的强化学习框架；不同点在于 **问题形式**（约束MDP vs 语义状态 vs 稀疏奖励游戏）及 **技术手段**（双层约束、行为适配、专家增强、变分嵌入）。

### 2.2 对抗鲁棒、隐私保护与安全攻击  

| 论文 | 目标/应用 | 创新点 |
|------|-----------|--------|
| **3** 《Certified Adversarial Robustness with Additive Noise》 | 为 **大规模模型**（ImageNet）提供 **可证明的对抗鲁棒性** | 建立 **随机噪声等价性** 与 **输入扰动范数** 的理论联系；提出 **基于噪声的训练策略**（随机化 + 证书化）提升 **认证边界**；在 MNIST、CIFAR‑10、ImageNet 上均实现 **可扩展** 的证书化防御，竞争力接近最新的可证明防御 |
| **9** 《Privacy‑Preserving Deep Learning via Weight Transmission》 | 多方机器学习 **数据不共享** 场景下的 **深度学习** | 与传统基于梯度共享不同，**直接共享模型权重**；支持 **任意激活函数**，无需近似；通过 **密钥‑分割** 与 **抗共谋** 设计，实现 **仅有一个诚实方** 时仍可保证隐私；实验表明在基准数据集上 **保持 SGD 同等精度**，且优于已有系统 |
| **15** 《Not Just Privacy: Improving Performance of Private Deep Learning in Mobile Cloud》 | **移动端‑云端** 结合的深度学习服务，兼顾 **隐私** 与 **推理性能** | 将模型 **切分** 为移动端前置与云端后端；在移动端加入 **随机噪声+任意数据置空** 形成 **轻量化隐私层**；随后提出 **噪声感知的训练（Noisy Training）** 使云端网络更鲁棒；在三种图像数据集及真实手机 demo 中，证明 **隐私保障** 与 **推理准确率** 均得到提升 |
| **17** 《Universal Multi‑Party Poisoning Attacks》 | **多方学习**（任意交互模式）中的 **数据投毒** | 定义 **(k, p)‑poisoning**：攻击者控制 k 方且每方的投毒数据仍与真实数据 **(1‑p)‑相似**；给出 **通用攻击** 能在任何学习协议上提升 **坏属性** 的发生概率；攻击仅需 **干净标签**，且 **在线**，理论证明提升幅度为 **Ω(p·k/m)**；进一步给出对 **任意 bounded函数** 的期望提升下界 |
| **14** 《Does Your Phone Know Your Touch?》 | 通过 **触摸/滑动** 生物特征进行 **异常检测**（手机安全） | 收集 **电容传感阵列** 记录位置、压力等多维信息；对比 **SVM、Logistic Regression、Gaussian Mixture** 三种模型；实验显示 **Logistic Regression** 在所有手势上 **>95 %** 的真阳性/真阴性率；指出需更长时间、更多样本的 **实地部署** 评估 |
| **2** 《Efficient Counterfactual Learning from Bandit Feedback》 | **离线策略评估/优化**（广告投放） | 在 **Contextual Bandit** 生成的日志上提出 **方差最小化的离线估计量**；理论证明在广义估计族中拥有 **最小方差**；在一家大型广告公司的真实数据上实验，展示 **比现有基准更高的统计置信度**，进而可在现有 bandit 系统上实现 **更好广告设计** |

**共性**：四篇聚焦 **可证明安全/隐私**（3、9、15、17），两篇侧重 **实际生物特征检测** 与 **离线策略评估**（14、2）。技术上出现 **噪声等价**、**权重共享**、**投毒概率模型**、**方差最小化估计** 等新颖视角，表明 2018 年安全与隐私研究正向 **理论可证** 与 **系统落地** 双向推进。

### 2.3 医学影像及跨模态学习  

| 论文 | 任务 | 方法亮点 | 实验结果 |
|------|------|----------|----------|
| **4** 《Deep MR Image Super‑Resolution Using Structural Priors》 | 将 **低分辨率 MR** 提升至 **高分辨率**（用于诊断） | 在卷积网络中显式嵌入 **低秩结构先验**（通过可微分的秩近似）与 **锐度先验**（Laplace 方差 → 固定反馈层）形成 **正则化网络**；克服 **秩不可微** 的难点 | 在两个公开的脑部 MR 数据库上比纯 CNN 基线取得 **更高的 PSNR/SSIM**，尤其在 **训练数据稀缺** 时优势明显 |
| **6** 《Shallow vs deep learning architectures for white matter lesion segmentation in the early stages of multiple sclerosis》 | **早期多发性硬化** 病灶的 **自动分割**（白质病灶） | 同时训练 **浅层特征+机器学习** 与 **深层 CNN**；对比两者在 **病灶级别的假阳性**、**Dice 系数**、**体积误差**；进一步尝试 **两者的简单融合** | 在 32 例训练、73 例测试的真实临床数据上：深层模型 **误报率 30 %** 较低；浅层模型获得 **Dice 63 %**（最高）和 **体积差 19 %**；融合后 **真阳率 69 %、假阳率 26 %**，表现最优 |

**共性**：两篇均聚焦 **医学影像的高质量恢复/分割**，不同点在于 **任务**（超分辨率 vs 病灶分割）以及 **模型设计**（结构先验的深度正则化 vs 浅‑深模型对比与融合），体现了 **深度学习在受限医学数据环境下的实用创新**。

### 2.4 半监督学习与正负学习理论  

| 论文 | 研究问题 | 关键假设 / 结果 |
|------|----------|----------------|
| **1** 《Sample Complexity of Nonparametric Semi‑Supervised Learning》 | 在 **非参数** 情形下，SSL 所需 **标记样本数量** 的下界 | 引入 **混合模型不匹配假设**（无标签学习得到的混合模型与真实类条件分布的差距）；在此假设下证明 **Ω(K log K)** 的标记样本复杂度（K 为类别数），不依赖任何参数化模型；针对 **多类（K>2）** 提出 **排列学习**（解决标签对应关系的置换问题），并给出 **误差受 Wasserstein 距离控制** 的有限样本分析；实现 **基于二分图匹配** 的三种估计方法，实验表明 **MLE** 优于 **多数投票** |
| **7** 《Beyond the Selected Completely At Random Assumption for Learning from Positive and Unlabeled Data》 | **正/未标记（PU）学习** 中的 **选择偏差**（标记正例
