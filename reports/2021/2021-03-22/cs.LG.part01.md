# 2021-03-22 · cs.LG · Part 1/1

> 论文数：55 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑03‑22 cs.LG 论文动态报告  

**共 55 篇论文**（约 7 千字摘要），全文已按主题聚类、核心贡献、实验设置以及可能的科研趋势进行梳理。报告全部使用中文撰写，专有名词、模型/数据集名称均保持原文（英文）不翻译，确保信息的完整与可追溯。

---

## Ⅰ 热点方向概览  

| 序号 | 主题 | 代表性论文（标题） | 论文数量 |
|------|------|-------------------|----------|
| 1 | **对抗鲁棒性与检测** | ExAD、Adversarially Optimized Mixup、RA‑BNN、Grey‑box Adversarial Attack for Sentiment Classification、A‑FAN | 5 |
| 2 | **强化学习（RL）及其多智能体扩展** | Smart Scheduling based on DRL、Provably Correct Optimization and Exploration with Non‑linear Policies、Regularized Softmax Deep Multi‑Agent Q‑Learning、Learning to Robustly Negotiate Bi‑Directional Lane Usage、Improving Actor‑Critic RL via Hamiltonian Monte Carlo、Bridging Offline RL and Imitation Learning、Convergence of Finite Memory Q‑Learning for POMDPs、Online Baum‑Welch for Hierarchical Imitation Learning | 8 |
| 3 | **联邦学习与隐私保护** | Server Averaging for Federated Learning、A Federated Learning Framework for Smart Grids、Real‑time End‑to‑End Federated Learning (Automotive) | 3 |
| 4 | **图神经网络 / 图表示学习** | Learning physical properties of anomalous random walks using GNNs、Catastrophic Forgetting in Deep Graph Networks、Weighted Neural Tangent Kernel (推广至图模型的理论）| 2（+1 相关理论）|
| 5 | **可解释/解释性加速** | Hardware Acceleration of Explainable ML using TPUs、Explainability: Relevance based Dynamic Deep Learning for Fault Detection、ExAD（解释图检测）| 3 |
| 6 | **自监督 / 稀疏数据学习** | Learning to Simulate on Sparse Trajectory Data、ImInGAIL、ast2vec (递归神经编码)、Dynamic Weighted Learning for Unsupervised Domain Adaptation、Adversarial Feature Augmentation and Normalization | 5 |
| 7 | **模型压缩与后训练优化** | Evaluating Post‑Training Compression in GANs using LSH、Fast Approximate Spectral Normalization、RA‑BNN、Weighted Neural Tangent Kernel、D3p（差分隐私）| 5 |
| 8 | **时间序列 / 预测模型** | Spatio‑Temporal Neural Network for COVID‑19、An Experimental Review on Deep Learning Architectures for Time Series Forecasting、Machine Learning Emulation of 3D Cloud Radiative Effects | 3 |
| 9 | **数据清洗 / 影响函数** | Data Cleansing for Deep Neural Networks with Storage‑efficient Approximation of Influence Functions、Weighted Neural Tangent Kernel（影响学习率）| 2 |
| 10| **多任务 / 语义属性学习** | Weakly Supervised Recovery of Semantic Attributes、PatentSBERTa、Explainable VQA (soft programs & scene graphs) | 3 |
| 11| **统计学习理论 / 交叉验证** | A Link between Coding Theory and Cross‑Validation、Stability and Deviation Optimal Risk Bounds、The Implications of the No‑Free‑Lunch Theorems for Meta‑induction | 3 |
| 12| **其他**（能源、健康、科研实验自动化等）| Energy Disaggregation using VAEs、Edge Intelligence for IoT‑based Healthcare、Automated & Autonomous Experiment in Microscopy、Crowdsourcing AI Models in an Enterprise、Detecting Racial Bias in Jury Selection 等 | 13 |

> **总体观察**：  
> - **对抗鲁棒性**仍是机器学习安全的核心议题，出现了“解释图检测+集成”(ExAD)、“对抗Mixup”(Adversarially Optimized Mixup)、“二进制网络防位翻转”(RA‑BNN)等多角度方案。  
> - **强化学习**向 **多智能体协作**、**离线学习与模仿学习的桥接**、以及 **安全/约束** 场景快速渗透。  
> - **联邦学习**从基础的全局模型加速（Server Averaging）到在电网、汽车等行业的真实部署，展示了从理论到系统实现的闭环。  
> - **图神经网络**的 **灾难性遗忘** 与 **随机游走属性学习** 折射出图表征在连续学习和物理推断中的新挑战。  
> - **解释性** 的硬件加速（TPU）与 **解释图检测**（ExAD）暗示解释性需求正从“事后分析”转向“实时嵌入”。  

---

## Ⅱ 代表性工作详解  

下面按主题列出每篇论文的 **核心贡献、方法亮点、实验任务/数据集**，并附 **通俗解释**，帮助非专业读者快速把握技术意义。

### 1. 对抗鲁棒性与检测  

| 编号 | 论文 | 核心贡献 | 方法特点 | 实验对象 |
|------|------|----------|----------|-----------|
| **[1] ExAD** | “ExAD: An Ensemble Approach for Explanation‑based Adversarial Detection” | 首次利用 **解释图（explanation map）** 进行对抗样本检测；在 **白盒** 场景下也能显著抑制攻击成功率。 | 对每类训练 **解释检测网络**（基于多种解释技术），若任一检测器判为异常即视为对抗样本。 | 6 种 SOTA 攻击 + 3 张量图像数据集（如 CIFAR‑10/100、ImageNet 子集）。 |
| **[7] Adversarially Optimized Mixup** | 将 **Mixup** 与 **对抗训练** 结合，使用 PGD 在数据点之间寻找最不平滑的区域并优化混合比例。 | 通过 **梯度回传** 直接在 mixup 插值上做对抗搜索；提出 **几何标签分配** 与 **mixup ratio 优化** 两个改进。 | CIFAR‑10 / CIFAR‑100，评估对 AutoAttack 等强攻击的鲁棒性提升。 |
| **[6] Grey‑box Adversarial Attack and Defence for Sentiment Classification** | 同时提供 **攻击模型**（快速生成高质量对抗文本）与 **防御模型**（提升情感分类鲁棒性）。 | 统一框架解决 **可微分、标签保持、输入重建** 三大难点；攻击速度提升一个数量级。 | 基于 IMDb / Yelp 等情感数据集，使用人工评估验证情感保留。 |
| **[51] RA‑BNN** | 通过 **全二进制网络（Binary Neural Network）** 抵御 **位翻转攻击（BFA）**，并通过 **Two‑stage Growing（Early‑Growth）** 恢复干净准确率。 | 二进制化显著降低位翻转攻击的影响；利用 **Gumbel‑Sigmoid** 学习层级通道掩码，按需扩张网络。 | CIFAR‑10（提升 2‑8% 干净准确率、125× 抗 BFA）与 ImageNet（在 5 k 位翻转后仍保留 37% 准确率）。 |
| **[46] A‑FAN** | 在 **特征层** 施加对抗扰动并利用 **BatchNorm** 统计进行 **特征归一化**，提升分类/检测/分割的泛化。 | 对中间特征而非像素做对抗增强；通过 **Adversarial Feature Statistics** 在 BN 中重新注入。 | ResNet / EfficientNet、Faster‑RCNN、Deeplab V3+；在 CIFAR‑10/100、ImageNet、COCO、Pascal VOC、Cityscapes 上均有提升。 |

> **通俗解释**：对抗攻击就像在图像或文本里偷偷加点噪声，让模型误判。过去我们常用“对抗训练”让模型见多识广；本轮工作提出 **解释图**、**特征层对抗** 或 **全二进制化** 三种全新“防护盾”，既能快速检测攻击，又能在不牺牲干净性能的前提下提升模型的“抗压”能力。

### 2. 强化学习与多智能体  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|------|----------|----------|-----------|
| **[3] Smart Scheduling based on DRL for Cellular Networks** | 首次把 **深度强化学习（DRL）** 用于实际**调度**，并提供 **可伸缩神经网络结构** 与 **离线虚拟环境预训练**。 | 可随用户数变化，无需重新训练；离线‑在线混合提升鲁棒性。 | 仿真 + 现场测试，指标：吞吐量、公平性、丢包率。 |
| **[5] Provably Correct Optimization and Exploration with Non‑linear Policies** | 提出 **ENIAC**（Actor‑Critic）框架，容许 **非线性 critic**，在 **eluder dimension** 有界的假设下实现 **多项式次探索次数** 的理论保证。 | 兼顾 **模型错配容错**，提供 **计算优化**（稍弱统计保证）与 **深度RL 实验适配**。 | 合成与真实 RL 基准，显示相较于线性方法的显著优势。 |
| **[24] Regularized Softmax Deep Multi‑Agent Q‑Learning** | 发现 **QMIX** 在多智能体环境下的 **严重过估计**，并提出 **RES**（Regularized Softmax） 进行 **值偏差正则化** 与 **软最大运算近似**。 | 兼容任意 **Q‑learning** 多智能体算法；在 **StarCraft II 微管理** 基准上取得 SOTA。 |
| **[38] Learning to Robustly Negotiate Bi‑Directional Lane Usage** | 引入 **DASAC**（Discrete Asymmetric Soft Actor‑Critic），在 **高冲突双向车道** 场景下实现 **无通信、去中心化** 的协商。 | 通过 **最大熵** 与 **离散动作空间** 设计，使策略在未知对手合作度下仍能 >99% 成功通过。 | 高冲突模拟道路，评估防御安全约束、行为人类化。 |
| **[33] Improving Actor‑Critic RL via Hamiltonian Monte Carlo** | 将 **Hamiltonian Monte Carlo (HMC)** 融入 **Actor‑Critic**，通过 **Hamiltonian Policy** 改进后验近似、提升探索效率。 | 新的 **leapfrog operator** 为 RL 专属；在 **MuJoCo、PyBullet** 连续控制任务上展示更快收敛、降低安全违规。 |
| **[34] Bridging Offline RL and Imitation Learning** | 定义 **弱集中系数** 量化数据集偏离程度，推出 **LCB**（Lower Confidence Bound）算法在 **专家数据** 与 **均匀覆盖数据** 之间自适应。 | 在 **多臂、上下文、MDP** 中证明 $1/N$ 收敛速率（专家数据） vs $1/\sqrt N$（离线 RL） 的平滑过渡。 |
| **[44] Convergence of Finite Memory Q‑Learning for POMDPs** | 对 **部分可观测马尔科夫决策过程（POMDP）** 提供 **有限历史窗口** Q‑learning 的 **收敛证明** 与 **近最优性误差界**。 | 结合 **滤波器稳定性** 与 **显式误差随记忆长度的衰减**，首次给出严格渐近结果。 |
| **[48] Online Baum‑Welch for Hierarchical Imitation Learning** | 在 **options 框架** 下，提出 **在线 EM（Baum‑Welch）** 进行 **层次模仿学习**。 | 与批量版相比，提高离线/在线学习效率，适用于 **离散与连续** 环境。 |

> **通俗解释**：强化学习是让机器通过“试错”学会决策。本轮研究把 **可解释、安全、跨领域** 三大需求嵌入 RL：  
> - **调度** 与 **车道协商** 让 DRL 直接服务于 5G、自动驾驶等实际系统。  
> - **理论层面** 通过 **ELUder 维度**、**有限记忆 Q‑学习**、**LCB** 等提供 **可证明的采样复杂度**，让学者们对“如何在不采样太多的情况下学好策略”有了更清晰的答案。  
> - **算法创新** 如 **HMC**、**Softmax 正则化**、**离线‑模仿桥接**，帮助模型更好估计 **价值函数**、降低 **过估计**，并在 **多智能体** 环境中实现更稳健的合作。

### 3. 联邦学习与隐私  

| 编号 | 论文 | 贡献概述 | 方法亮点 | 场景/实验 |
|------|------|----------|----------|-----------|
| **[9] Server Averaging for Federated Learning** | 在 **FedAvg** 基础上引入 **服务器端多轮模型平均**（周期性聚合历史全局模型），加速收敛并 **减小客户端计算量**（epoch decay）。 | 只需要在服务器端保存少量历史模型，无额外通信开销；在 **MNIST** 实验中显著早达目标精度。 |
| **[22] A Federated Learning Framework for Smart Grids** | 将 **水平** 与 **垂直** 联邦学习相结合，针对 **电网功耗数据** 与 **移动人口数据** 提出 **加密（Paillier）** 方案，实现 **无泄漏、无性能损失** 的协同学习。 | 实际案例展示在 **分布式能源、EV、分布式发电** 场景的可行性。 |
| **[23] Real‑time End‑to‑End Federated Learning: An Automotive Case Study** | 提出 **异步模型聚合** 与 **滑动训练窗口**，在汽车转向角度预测任务上实现 **与中心化训练相同精度**，但 **通信延迟显著下降**。 | 对 **异构边缘硬件** 与 **实时流数据** 的适配性强，展示了工业落地可行性。 |

> **通俗解释**：联邦学习像是 **“大家一起训练模型但不共享原始数据”**，本轮工作从**算法层面的收敛加速**（服务器平均）到**行业级安全落地**（电网、汽车），表明联邦学习已进入 **场景化、系统化** 阶段。

### 4. 图神经网络 & 连续学习  

| 编号 | 论文 | 核心贡献 | 方法/实验 |
|------|------|----------|-----------|
| **[11] Learning physical properties of anomalous random walks using GNNs** | 通过 **图神经网络** 将单分子轨迹表示为 **稀疏图 + 位置特征**，实现 **随机游走模型与异常指数的端到端推断**。 | 在 **AnDi 挑战** 数据上表现优秀，可推广至任意长度轨迹。 |
| **[12] Catastrophic Forgetting in Deep Graph Networks** | 首次系统评估 **持续学习** 方法在 **图分类** 场景中的表现；发现 **Replay** + **结构正则化** 最有效。 | 三个图数据集、结构保留正则化、提供可重复实验框架。 |
| **[4] Weighted Neural Tangent Kernel (WNTK)** | 将 NTK 推广为 **加权** 形式，使其在 **不同学习率、不同优化器** 下仍保持稳定；理论证明 **无限宽度极限** 下的等价性。 | 在数值实验中 WNTK 超越传统 NTK，暗示对 **图网络** 等宽度极限模型的更精准分析可能。 |

> **通俗解释**：图神经网络是处理 **网络结构数据**（如社交网络、分子、轨迹）的利器。这两篇工作说明：  
> - **物理属性推断** 能够直接从 **稀疏图** 中学习，而不必先做繁琐的特征工程。  
> - **持续学习** 在图模型中
