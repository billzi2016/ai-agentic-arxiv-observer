# 2018-10-22 · cs.LG · Part 1/1

> 论文数：29 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2018‑10‑22  cs.LG（机器学习）当日研究动态报告**  
（共 29 篇论文，本文严格依据摘要撰写，保留全部英文专有名词与模型/数据集名称）

---

## 一、热点方向概览

| 方向 | 代表性论文（序号） | 关注点 |
|------|-------------------|--------|
| **1. 深度网络的训练与收敛理论** | 1、4、14、20、22、29 | 通过新的线性代数视角、正交约束、向量量化、SGD 收敛分析以及过/欠参数化相变，探讨如何提升收敛速度、稳定性和泛化能力。 |
| **2. 可解释性、可靠性与鲁棒性** | 3、7、13、15、23 | 研究可解释模型的公理化约束、提出可调距离度量（Bregman chord divergence）、引入成本感知的对抗鲁棒性、噪声下对抗在线学习以及标签空间的曲率改造。 |
| **3. 强化学习及多智能体协作** | 5、8、12 | 在策略改进、风险感知以及图卷积的多智能体环境中，提供新的学习框架（条件 CEM、风险约束的策略梯度、动态图卷积）。 |
| **4. 图/集合检索与嵌入技术** | 6、9、12、26 | 通过 **norm‑range partition** 加速 LSH‑MIPS、简单谱图分类基线、图卷积在 RL 中的应用以及对 Isomap/LMDS 的扰动分析。 |
| **5. 自然语言处理与稀疏主题建模** | 2、11 | 利用 **Gaussian sparsemax** 与 **relaxed Wasserstein** 产生稀疏主题分布，及基于 **K‑Means routing** 的胶囊网络在文本分类中的轻量实现。 |
| **6. 真实业务与跨域应用** | 10、17、18、19、21、25、27、28、24 | 包括 censored demand 预测、端到端车辆纵横控制、神经启发的持续学习体系、边缘 CNN 进行自然灾害监测、深度‑PDE 结合的空气污染预测、航空终端轨迹生成、Airbnb 搜索的深度模型实践、医疗记录多层嵌入、以及大规模网页布局的 **bandit** 优化。 |

> **总体趋势**：① **理论驱动**的训练改进（正交正则、向量量化视角）正与 **系统实现**（边缘推理、实时多臂 bandit）同步推进；② **可解释/鲁棒**需求上升，出现从模型层面（API、Bregman chord）到任务层面（成本敏感、噪声对抗）的多维度方案；③ **图结构**在 RL、检索、降维等场景中被进一步统一为 **邻接/图卷积** 的通用接口；④ **少样本 / 稀疏**在 NLP 与元学习（MAML++）中仍是热点，推动 **稀疏激活**（Sparsemax）与 **自适应 meta‑learning** 的改进。

---

## 二、代表性工作详解

### 1. 深度网络训练与收敛
| 论文 | 核心贡献 | 方法亮点 | 实验/结论 |
|------|----------|----------|----------|
| **[1] Learning from the Kernel and the Range Space** | 将 **线性方程组** 的核空间与值域空间操作视为 **最小二乘** 近似，引入一种无需梯度的网络学习方式。 | 直接在 **kernel / range** 空间求解权重，适用于 **全连接深度前馈网络**。 | 在合成数据与典型基准上验证可行性，展示了对数据表征机制的洞察。 |
| **[4] Can We Gain More from Orthogonality Regularizations in Training Deep CNNs?** | 系统提出 **mutual coherence** 与 **restricted isometry property** 为依据的正交正则化，兼容多种 CNN 架构。 | 正交正则化 **plug‑and‑play**，无需改动原有优化流程；在 **ResNet、WideResNet、ResNeXt** 上均提升精度并加速收敛。 | 在 CIFAR‑10/100、SVHN、ImageNet 上均观察到 **一致的性能提升**，代码已开源。 |
| **[14] From Hard to Soft: Understanding Deep Network Nonlinearities via Vector Quantization and Statistical Inference** | 将 **piecewise‑affine/convex** 激活（ReLU、abs、max‑pool）对应 **硬 VQ**，而 sigmoid、tanh、softmax 对应 **软 VQ**；提出 **β‑VQ** 统一两者，解释 **Swish** 等新激活的来源。 | 通过 **Gaussian Mixture Model** 把确定性 MASO 与概率模型桥接，进一步提出 **正交滤波** 以提升性能。 | 实验验证 **正交约束** 能显著提升网络表现；理论上提供了激活函数的 **硬/软** 推断解释。 |
| **[20] Optimality of the final model found via Stochastic Gradient Descent** | 在 **凸目标**（不假设光滑或强凸）下分析 **SGD** 最终模型的高概率近似最优性，并与 **滚动平均**（Zin03）做比较。 | 关注 **最终模型（final iterate）** 而非均值，提供收敛上界，突显 **SGD** 在实际训练中直接使用的理论合理性。 |
| **[22] How to train your MAML** | 针对 **MAML** 的训练不稳定、对网络结构敏感、计算成本高的问题，提出 **MAML++** 系列改进（如更好的内层优化、学习率调度、正则化等）。 | 稳定性提升、收敛速度加快、在 **few‑shot** 基准上显著提升 **泛化**。 |
| **[29] A jamming transition from under- to over‑parametrization affects loss landscape and generalization** | 证明在全连接网络中，针对 **hinge loss** 存在 **尖锐的相变点** 将 **欠参数化** 与 **过参数化** 区分；在过参数化 regime 中，错误的局部极小值几乎不可达。 | 通过实验观察 **三阶段** 泛化误差（下降‑上升‑再次下降），揭示 **过拟合** 只在相变前出现，解释现代深网的 **良好泛化** 现象。 |

### 2. 可解释性、可靠性与鲁棒性
| 论文 | 关键创新 | 适用场景 |
|------|----------|----------|
| **[3] Axiomatic Interpretability for Multiclass Additive Models** | 发现多类 **GAM** 的自然解释会失真，提出 **两条解释公理** 并设计 **Additive Post‑Processing for Interpretability (API)**，在不牺牲精度的前提下保证解释不误导。实验以 **12‑类婴儿死亡率** 数据集验证。 |
| **[7] The Bregman chord divergence** | 在 **Bregman divergence** 基础上引入 **Bregman chord divergence**，仅需 **两个标量参数**，免梯度计算，且在参数空间上可平滑调节，提供一种 **易调** 的距离度量。 |
| **[13] Cost‑Sensitive Robustness against Adversarial Examples** | 将 **成本矩阵** 融入 **Wong & Kolter (2018)** 证据化鲁棒训练框架，得到 **成本感知的鲁棒误差** 更低的模型；在人脸/交通标志等 **MNIST、CIFAR‑10** 上验证。 |
| **[15] Adversarial Online Learning with noise** | 在 **对抗在线学习** 环境中引入 **二项噪声**（常数或可变），给出 **噪声模型下的紧致 regret 上界**，覆盖全信息与 bandit 两类反馈。 |
| **[23] Introducing Curvature to the Label Space** | 将 **度量张量** 注入 **标签空间**，对类间距离进行 **曲率调节**，从几何上纠正“一热编码”导致的 **类等距假设**，提供 **模型无关** 的改进方案。 |

### 3. 强化学习与多智能体协作
| 论文 | 方法要点 | 实验亮点 |
|------|----------|----------|
| **[5] Greedy Actor‑Critic** | 将 **交叉熵方法 (CEM)** 迁移为 **条件 CEM (CCEM)**，在每个状态上对动作分布做 **上层百分位筛选**，以更快聚焦于高价值动作；提供 **理论的策略改进** 证明。 | 在多种基准上，**Greedy AC** 超越 **Soft Actor‑Critic**，且对 **熵正则化** 敏感性更低。 |
| **[8] Risk‑Sensitive Reinforcement Learning via Policy Gradient Search** | 系统综述 **风险敏感 RL** 两类设定（风险约束 vs. 风险目标），重点是 **policy‑gradient + Lagrangian** 方案；覆盖 **方差、CVaR、机会约束、指数效用、累计前景理论** 等风险度量。 | 通过 **policy‑gradient** 框架展示如何在 **风险约束** 与 **风险目标** 两方面实现。 |
| **[12] Graph Convolutional Reinforcement Learning** | 将 **动态图卷积** 与 **关系核 (relation kernel)** 融合，捕获多智能体之间随时间变化的 **邻接关系**；加入 **时序关系正则化** 保证表示一致性。 | 在若干 **合作场景** 中显著超过现有多智能体 RL 方法，证明图卷积对 **协作学习** 的效能。 |

### 4. 图检索、嵌入与降维
| 论文 | 主要技术 | 实验/结论 |
|------|----------|----------|
| **[6] Norm‑Range Partition: A Universal Catalyst for LSH based Maximum Inner Product Search (MIPS)** | 将原始数据按 **2‑范数** 分段，分别构建 **LSH** 索引；通过 **更小的归一化因子** 降低查询复杂度。 | 理论证明在 **所有现有 LSH‑MIPS**（L2‑ALSH、Sign‑ALSH、Simple‑LSH）下提升；实测在真实数据集上 **显著降低 probe 次数**，保持同等 recall。 |
| **[9] A Simple Baseline Algorithm for Graph Classification** | 基于 **图 Laplacian 谱分解** 的快速特征抽取，提供 **“第一参考分数”**。 | 在多个公开图分类基准上取得 **竞争性** 表现，证明 **简单谱特征** 可作为强基线。 |
| **[26] Perturbation Bounds for Procrustes, Classical Scaling, and Trilateration, with Applications to Manifold Learning** | 给出 **经典尺度、三角测量、Procrustes** 的扰动界，进而推导 **Isomap、Landmark‑Isomap、Maximum Variance Unfolding** 的性能界。 | 为 **流形学习** 的鲁棒性提供理论保障，帮助解释在噪声数据上降维效果的退化。 |

### 5. NLP 与稀疏主题 / 文本分类
| 论文 | 新模型 | 贡献 |
|------|--------|------|
| **[2] Sparsemax and Relaxed Wasserstein for Topic Sparsity** | **Gaussian sparsemax**（稀疏后验）+ **Relaxed Wasserstein (RW) divergence** 进行变分推断。 | 能在 **社交短文本** 上捕捉 **文档/主题稀疏性**，训练稳定、预测性能好、主题一致性高；优于传统 **Gaussian softmax + KL** 方法。 |
| **[11] Compositional Coding Capsule Network with K‑Means Routing for Text Classification** | **Compositional weighted coding** 结合 **K‑Means routing** 的 **胶囊网络**，显著压缩 **词嵌入参数量**。 | 在 8 大文本分类数据集上，以 **远低于 SOTA 参数量** 的模型实现 **竞争性准确率**。 |

### 6. 业务与跨域应用
| 论文 | 任务 | 方法 & 关键点 | 实验/效果 |
|------|------|----------------|-----------|
| **[10] Ensemble Method for Censored Demand Prediction** | 需求预测（考虑销售截断） | 采用 **censored quantile regression** 思路：① 零销量分类模型；② 非零销量回归模型；集成 **Least‑Squares、Ridge、Lasso、Random Forest**。 | 对比未考虑截断的模型，**预测误差显著下降**，且提供与经济学模型相当的 **价格敏感度** 估计。 |
| **[17] Coupled Longitudinal and Lateral Control of a Vehicle using Deep Learning** | 车辆纵横耦合控制 | 训练 **MLP** 与 **CNN** 两种网络从 **高保真仿真数据** 预测 **转向角 + 轮胎扭矩**；与传统分离式控制比较。 | 在包含 **直线 & 紧弯** 的测试轨道上，两种网络均能实现 **稳定跟踪**，且优于传统解耦控制。 |
| **[18] A neuro‑inspired architecture for unsupervised continual learning** | 持续学习（无监督） | 基于 **Mountcastle cortical column** 假说，提出 **STAM**（Self‑Taught Associative Memory）模块，层级 **feedforward‑lateral‑feedback** 结构；核心学习机制为 **在线聚类 + 分层预测编码**。 | 论文仅给出结构与神经学联系，后续将提供 **数学形式化与实验验证**。 |
| **[19] Event‑triggered Natural Hazard Monitoring with Convolutional Neural Networks on the Edge** | 边缘自然灾害监测 | 采用 **超低功耗阈值触
