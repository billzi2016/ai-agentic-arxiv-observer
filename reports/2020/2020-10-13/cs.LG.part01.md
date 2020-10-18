# 2020-10-13 · cs.LG · Part 1/1

> 论文数：42 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑10‑13  cs.LG  当日研究动态报告**  
（共 42 篇论文，全部基于题目与摘要内容撰写，未作任何猜测或补充）

---

## Ⅰ. 研究热点概览

| 热点方向 | 关键论文（代表） | 主要关注点 |
|----------|----------------|-----------|
| **1）鲁棒性 ↔ 公平性** | FaiR‑N (4)、To be Robust or to be Fair (5)、On the Fairness of Causal Algorithmic Recourse (21)、Toward Few‑step Adversarial Training from a Frequency Perspective (24)、Higher‑Order Certification for Randomized Smoothing (30) | 通过改进损失、约束或证书机制，同时提升模型对对抗扰动的抵御能力并降低对不同人群的性能差异。 |
| **2）低精度/高效训练与硬件加速** | Revisiting BFloat16 Training (9)、A Very Compact Embedded CNN Processor Design Based on Logarithmic Computing (42)、Gradient Descent Ascent for Minimax Problems on Riemannian Manifolds (1) | 探索仅用 16‑bit或更低位宽进行训练、在特定流形或对数域上实现计算紧凑化，以降低硬件成本与能耗。 |
| **3）隐私保护 / 联邦学习** | S3ML: A Secure Serving System for Machine Learning Inference (10)、Direct Federated Neural Architecture Search (11)、Can Federated Learning Save The Planet? (23)、Local Differential Privacy for Bayesian Optimization (35)、Chasing Your Long Tails: Differentially Private Prediction in Health Care Settings (32) | ①利用 SGX、DP、LDP 等技术保证模型推理/训练过程中的数据隐私；②评估联邦学习的碳排放；③在联邦环境中直接搜索网络结构。 |
| **4）强化学习在真实系统中的落地** | Model‑Based Reinforcement Learning for Type 1 Diabetes Blood Glucose Control (13)、Balancing Constraints and Rewards with Meta‑Gradient D4PG (15)、Deep Reinforcement Learning and Transportation Research: A Comprehensive Review (8)、Measuring Visual Generalization in Continuous Control from Pixels (38) | 通过模型‑基或约束‑感知的 RL 解决医学、交通、机器人等连续控制任务，并对视觉泛化、约束权衡进行系统评估。 |
| **5）少样本 / 跨域学习** | Cross‑Domain Few‑Shot Learning by Representation Fusion (19)、Direct Federated Neural Architecture Search (11)（兼具少样本需求） | 通过层级特征融合、Hebbian 学习或直接在联邦环境中搜索，使模型在极少标注或分布显著变化的情形下仍能快速适应。 |
| **6）医学/健康诊断的机器学习** | Machine learning for the diagnosis of Parkinson’s disease: A systematic review (3)、Fantastic Features and Where to Find Them (27)、Accurate Calibration of Agent‑based Epidemiological Models with Neural Network Surrogates (26)、Credit card fraud detection using machine learning: A survey (17)（虽为金融，但方法同样适用于医学风险检测） | 综述或提出针对帕金森、认知障碍、流行病模型、药物毒性等任务的特征工程、时序建模与机器学习流水线。 |
| **7）模型可解释性 & 结构化预测** | Succinct Explanations With Cascading Decision Trees (29)、Ensemble Distillation for Structured Prediction: Calibrated, Accurate, Fast‑Choose Three (37)、Random Network Distillation as a Diversity Metric for Both Image and Text Generation (36) | 通过裁剪决策路径、蒸馏集成或随机网络蒸馏提升解释性、校准度、以及生成模型的多样性度量。 |
| **8）新型数据聚类 / 表征学习** | Mixed Deep Gaussian Mixture Model: A clustering model for mixed datasets (31)、Motif Learning in Knowledge Graphs Using Trajectories Of Differential Equations (34)、Impact of Representation Learning in Linear Bandits (22) | 提出层次化、ODE‑轨迹、或共享低维表示的方式，提升混合型或高维结构数据的聚类 / 决策效率。 |
| **9）算法理论与优化** | Regret minimization in stochastic non‑convex learning via a proximal‑gradient approach (12)、Information‑Theoretic Bounds on Transfer Generalization Gap Based on Jensen‑Shannon Divergence (41)、Multi‑Armed Bandits with Dependent Arms (40) | 给出非凸在线学习、迁移学习、以及带依赖臂的多臂赌博机的理论上界与新算法。 |

> **总体趋势**：当日论文聚焦在**“安全、公平、效率”三位一体**的机器学习系统上；在硬件层面推动 **低位宽/流形‑加速**；在算法层面深化 **对抗鲁棒、概率证书、元学习** 等理论；在应用层面加速 **医疗诊断、交通控制、能源预测** 的落地。隐私与可持续性（联邦学习碳足迹、差分隐私）亦逐渐成为主流关注点。

---

## Ⅱ. 代表性工作深度解读

### 1. 鲁棒性 ↔ 公平性 综合方案
| 论文 | 主要贡献 | 方法亮点 | 实验与效果 |
|------|----------|----------|------------|
| **FaiR‑N: Fair and Robust Neural Networks for Structured Data (4)** | 同时优化 **召回公平性**（负样本到决策边界的平均距离）与 **对抗鲁棒性**（提升到边界的距离） | 在损失中加入两项正则：①减小不同受保护群体的平均边界距离，②增大所有样本的边界距离；保持与基线模型相当的整体精度。 | 在结构化数据集上验证，得到更公平的 recourse 能力，同时提升对 FGSM/PGD 攻击的鲁棒性。 |
| **To be Robust or to be Fair (5)** | 发现 **对抗训练会放大不同类别之间的鲁棒性差异**（如 CIFAR‑10 中汽车 vs. 猫的鲁棒率相差 50%） | 通过理论分析证明此现象在任何最小化鲁棒误差的对抗训练中都会出现；提出 **Fair‑Robust‑Learning (FRL)** 框架在训练过程中加入公平约束。 | 在 CIFAR‑10、CIFAR‑100 等数据集上实验，FRL 能显著降低不同类别之间的准确率/鲁棒率差距。 |
| **On the Fairness of Causal Algorithmic Recourse (21)** | 将 **因果关系** 引入 **算法救济公平性**，提出 **Group‑level** 与 **Individual‑level** 两种公平准则 | 通过因果图对特征间的下游影响建模，指标兼顾救济成本与潜在的社会后果；并给出修改分类器以满足公平性的具体方法。 | 在 Adult 数据集上实验，展示在保持整体准确度的前提下显著降低了不同族群的救济距离差异。 |
| **Toward Few‑step Adversarial Training from a Frequency Perspective (24)** | 将 PGD 攻击搬到 **频域**，提出 **Spectral PGD (SPGD)**，在前几步就能产生更强的扰动 | 通过对梯度做离散傅里叶变换，保留高、低频信息；理论上等价于去掉梯度符号的 PGD 变体，因而无需显式频域转换。 | 在 CIFAR‑10、ImageNet 上，SPGD‑训练的模型在固定步数下比传统 PGD 获得更高的对抗准确率。 |
| **Higher‑Order Certification for Randomized Smoothing (30)** | 在 **随机平滑** 证书框架中引入 **一阶、二阶导数** 信息，提升 certified 区域体积 | 将认证半径构造成嵌套优化，用 0‑阶（原始）和 1‑阶（梯度）统计量估计；提供高置信度的统计估计器。 | 在 CIFAR‑10、ImageNet 上实现 **ℓ₁、ℓ₂** 认证半径显著提升，尤其在颜色通道受限的 ℓ₂ 场景下效果突出。 |

> **综合观察**：从损失层面（4、5）到约束层面（21）再到攻击/防御技术层面（24、30），研究者正尝试在 **鲁棒性** 与 **公平性** 之间寻找理论上可证明、实验上可落地的平衡点。

### 2. 低位宽训练与硬件紧凑化
| 论文 | 关键发现 | 技术细节 | 实验结论 |
|------|----------|----------|----------|
| **Revisiting BFloat16 Training (9)** | 仅用 **BFloat16** 处理单元即可达到 **接近甚至超越** 32‑bit 训练的精度。 | 两个数值改进：①**随机四舍五入（stochastic rounding）**，防止小梯度被截断；②**Kahan 求和**，降低累计误差。 | 在七个主流任务（包括 ImageNet、语言模型）上，使用上述技巧后验证精度提升 0.1‑0.2%，最高提升 7% 绝对值。 |
| **A Very Compact Embedded CNN Processor Design Based on Logarithmic Computing (42)** | 通过 **统一 [-1,1] 区间的对数量化**，实现 **极低比特宽** 的卷积运算，芯片面积仅 0.15 mm²（Yolov2） | 采用 **对数域乘加**，同一硬件核可复用于多种网络（AlexNet、VGG、ResNet、Yolov2），并通过统一激活/权重范围简化数据路径。 | 在 FPGA/ASIC 实验中保持原始模型的 **高准确率**（<1% 精度下降），功耗与资源占用均显著低于传统定点实现。 |
| **Gradient Descent Ascent for Minimax Problems on Riemannian Manifolds (1)** | 将 **Riemannian 梯度** 与 **min‑max** 结合，提出 **RGDA / RSGDA / Acc‑RSGDA** 三种算法，针对 **Geodesically‑Nonconvex Strongly‑Concave (GNSC)** 问题提供理论样本复杂度。 | - RGDA：确定性 Riemannian GD‑Ascent，样本复杂度 O(κ²ε⁻²)。<br>- RSGDA：随机版，O(κ⁴ε⁻⁴)。<br>- Acc‑RSGDA：基于动量方差约减的加速版，复杂度 $\tilde O(κ⁴ε⁻³)$. | 在 **鲁棒分布式优化** 与 **Stiefel 流形上的 DNN 训练** 上实验，显示收敛更快、稳健性更好。 |

> **趋势**：低位宽并非只能通过硬件混合 16/32 位实现；**数值技巧（随机四舍五入、Kahan 求和）** 与 **流形几何** 的算法设计正在为 **单位位宽硬件** 奠定理论与实践基础。

### 3. 隐私保护与联邦学习的可持续性
| 论文 | 目标 | 关键技术 | 实验/发现 |
|------|------|----------|-----------|
| **S3ML: A Secure Serving System for Machine Learning Inference (10)** | 在 **Intel SGX** 内安全执行推理，保护用户数据不泄露。 | 设计 **安全密钥管理服务**、SGX‑感知的 **负载均衡/弹性伸缩**；基于 **Kubernetes** 实现高可用、低开销。 | 在多种常用模型（ResNet、BERT 等）上测得 **<5%** 的延迟增幅，安全性得到 SGX 证明。 |
| **Direct Federated Neural Architecture Search (11)** | 在 **联邦环境** 直接搜索 **全局/个性化** 网络结构，避免两阶段 NAS 的高成本。 | **硬件无关、轻量级** 的搜索策略，使用 **一次性搜索即部署** 的端到端框架；通过局部梯度聚合实现搜索。 | 与传统 NAS 对比，资源消耗降低 **一个数量级**，且 **精度略有提升**（CIFAR‑10/10% 非 i.i.d. 数据集）。 |
| **Can Federated Learning Save The Planet? (23)** | 第一次系统性量化 **联邦学习** 的 **碳足迹**，并与中心化训练比较。 | 基于 **能源模型**（功率、时间、硬件能效）构建 **碳排放计算公式**；大规模实验覆盖 19 项
