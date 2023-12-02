# 2023-11-28 · cs.LG · Part 1/1

> 论文数：61 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑11‑28 cs.LG 每日研究动态报告  

**全文概览**  
本报告基于 arXiv 当日 61 篇 cs.LG 论文的标题和摘要，遵循“不捏造、不推断”的原则，系统梳理了本轮研究的热点方向、代表性工作、创新方法以及值得关注的趋势。为帮助非专业读者也能快速把握核心贡献，报告在每篇论文的核心技术、任务场景、实验对象或应用方向上均给出通俗解释，并保留所有专有名词（模型、数据集、方法等）的原文。

---

## 一、热点方向概览  

| 方向 | 涉及篇目 | 关键问题 |
|------|----------|----------|
| 医疗健康与生物信息 | 1、11、47、51、53、52、55、57 | 通过深度模型挖掘医学/生物数据中的隐藏规律（眼动、生长模型、单细胞聚类、存活预测、糖类 NMR、情感 EEG、量子场） |
| 联邦学习与隐私保护 | 5、10、12、13、15、27、28、30、31 | 解决跨设备/跨机构协作中的数据异构、通信效率、模型蒸馏、异构聚类、异步更新、对抗防御等 |
| OOD 检测与模型鲁棒性 | 2、6、9、29、31、38 | 检测分布外样本、对抗训练、证书化鲁棒性、对抗分布平衡 |
| 大模型推理与效率（LLM、量化、能耗） | 4、33、36、45、61 | 2‑bit/混合精度量化、推理加速、能耗评估、链式思考微调 |
| 生成模型与扩散（条件生成、隐私） | 3、12、37、45 | 训练‑免费条件扩散、联邦扩散、层次聚类评估、像素排列加速 |
| 图神经网络与时序图学习 | 8、16、25、31、32 | 电网故障检测、工业级时序图框架、Higher‑Order GNN、网络定位、流体算子学习 |
| 神经算子与科学机器学习 | 7、32、57 | 时间可变输入的深度算子、稀疏流体数据、量子场散射矩阵学习 |
| Transformer 长程建模 | 18、61 | 改进注意力以捕获长程依赖、链式思考微调 |
| 因果推理与反事实 | 17、38 | 反事实预测、因果信息最小化去偏 |
| 强化学习与规划 | 39、42、54 | 离线目标导向规划、时间对称数据增强、数据高效自对弈 |
| 可解释性与安全（XAI、后门等） | 22、43、44、49 | 医疗 EMR 解释一致性、子空间补丁幻觉、模型记忆提取、时间序列图像解释 |
| 优化与采样新方法 | 26、40、46、57 | 连续时间 Sinkhorn、重要抽样深卡尔曼、5G 干扰检测、傅里叶神经微分方程 |
| 多标签/分类新框架 | 14、34、35 | 标签分布学习、加权最近邻、基于标签的缺失数据插补 |
| 数据集与数据中心化 | 19、24、52、58、59 | 空气质量高斯进程、跨模态分子表示、糖类 NMR、社交表示审计、印度小农在线决策 |
| 系统/工具平台 | 16、25、46、50、60 | Temporal‑GNN 工业框架、High‑Order GNN 库、5G 监测、知识驱动 AutoML、实时调参 LiveTune |

---

## 二、代表性工作细读  

### 1. 医疗健康与生物信息  

| 编号 | 题目 | 主要贡献 |
|------|------|----------|
| **1** | **Deep Learning for Time Series Classification of Parkinson's Disease Eye Tracking Data** | 使用 **InceptionTime** 与 **ROCKET** 两个时序分类模型直接对原始约 1.5 s 的眼动固定段进行学习，摆脱手工特征。ROCKET 在原始模型上通过 **模型剪枝** 提升解释性，最终经剪枝后准确率达 **96%**，表明眼动固定数据的低个体差异可成为 PD 生物标记。 |
| **11** | **Personalized Predictions of Glioblastoma Infiltration** | 将 **Physics‑Informed Neural Networks (PINNs)** 与 **反应‑扩散 PDE** 结合，利用单张 3D MRI 估计患者特定的无量纲参数。创新点在于 **预训练‑微调** 两阶段以及 **diffuse domain 方法** 处理复杂脑几何，实现了对真实患者的快速参数推断。 |
| **47** | **Single-Cell Deep Clustering Method Assisted by Exogenous Gene Information** | 引入 **attention‑enhanced graph autoencoder** 捕获细胞间拓扑，同时在外源 **Protein‑Protein Interaction (PPI)** 网络上进行随机游走得到基因拓扑特征，二者融合后显著提升单细胞聚类的临床可解释性。 |
| **51** | **Deployment of a Robust and Explainable Mortality Prediction Model** | 在 COVID‑19 期间部署的 **Bayesian Neural Networks (BNNs)**，通过 **不确定性量化** 与 **智能训练技术** 在数据分布剧变时仍保持稳定预测，且解释性更丰富，展示了面向真实临床环境的 AI 可靠性。 |
| **53** | **A personalized Uncertainty Quantification framework for patient survival models** | 提出基于 **特征空间相似度 ↔ 预测相似度** 的不确定性度量方法，对 **CoxPH、Conditional Survival Forest (CSF)、Neural Multi‑Task Linear Regression (NMTLR)** 等模型在脑转移瘤患者生存预测上进行细粒度不确定性评估。 |
| **52** | **GlycoNMR** | 首个大规模 **糖类 NMR 化学位移** 数据集（2 609 种糖结构、211 543 条位移），并对四种改造后的 **Graph Neural Networks** 进行基准，填补了机器学习在糖科学中的空白。 |
| **55** | **Optimal EEG Electrode Set for Emotion Recognition** | 在 **DEAP** 数据集上系统筛选电极，发现 **12** 个电极即可实现 **95.8%** 的情感分类精度，验证 **前额叶** 为情感识别核心区域，并说明电极数 >10 带来的性能提升有限。 |
| **57** | **Fourier Neural Differential Equations for learning Quantum Field Theories** | 将 **Neural Differential Equations (NDEs)** 与 **Fourier 网络卷积** 融合，提出 **Fourier Neural Differential Equation (FNDE)**，在 **φ⁴、Scalar‑Yukawa、Scalar QED** 散射矩阵学习中比非积分的 **FNO** 更具泛化能力，甚至能逆向抽取相互作用哈密顿量。 |

> **科普解读**：这些工作共同体现了 **“模型+物理/医学先验”** 的趋势——通过把已有的科学方程或医学知识嵌入深度网络，使得模型不只是数据拟合器，而是可以解释、预测并在实际临床或实验环境中直接使用的 **可解释 AI**。

### 2. 联邦学习与隐私保护  

| 编号 | 题目 | 创新点 |
|------|------|--------|
| **5** | **On the Effect of Defections in Federated Learning and How to Prevent Them** | 揭示 **永久性 defect**（客户端在满意时退出）对全局模型鲁棒性的破坏，并提出 **带理论收敛保证的防 defect 优化算法**，实验验证在多轮协作中显著提升泛化。 |
| **10** | **Contrastive encoder pre-training-based clustered federated learning for heterogeneous data** | 使用 **自监督对比学习** 在无标签数据上预训练，然后在 **Clustered FL (CFL)** 中让客户端从预训练模型池中挑选最适模型，显著缓解数据异构导致的聚类失效。 |
| **12** | **Federated Learning with Diffusion Models for Privacy‑Sensitive Vision Tasks** | 首次在 **扩散模型** 上开展 **联邦训练**，在医学等隐私敏感场景验证了 **分布式生成能力** 与 **隐私不泄露** 并行的可行性。 |
| **13** | **Communication Efficiency Optimization of Federated Learning for Computing and Network Convergence of 6G Networks** | 在 **6G CNC**（计算‑网络融合）框架下，根据业务需求、设备算力、网络状况动态调度 **训练与通信**，实验显示能在复杂网络中显著平衡延迟与资源利用。 |
| **15** | **FedAL: Black‑Box Federated Knowledge Distillation Enabled by Adversarial Learning** | 引入 **对抗学习**（服务器作为判别器）对 **异构数据** 客户端的模型输出进行一致化，同时加入 **少忘正则化** 防止本地忘记，实验表明对比其他 Federated KD 方法有更高精度。 |
| **27** | **Asynchronous Wireless Federated Learning with Probabilistic Client Selection** | 将 **概率性客户端选择 + 带宽分配** 融入异步 FL，推导了收敛率近似解析式并给出全局最优解的迭代算法，实验验证在能耗‑收敛权衡上优于传统固定调度。 |
| **28** | **Large Language Models Suffer From Their Own Output: An Analysis of the Self‑Consuming Training Loop** | 通过 **逻辑表达式检验** 揭示 LLM 生成内容被再训练时导致 **多样性下降**（最高 47% 准确率），提出 **新鲜数据** 能延缓但无法根除此趋势，对未来数据治理具有警示意义。 |
| **30** | **FocusLearn: Fully‑Interpretable, High‑Performance Modular Neural Networks for Time Series** | 采用 **RNN + 注意力特征选择 + 模块化深层网络** 的“三段式”结构，使每个特征的贡献可视化，性能在 **回归/分类** 上均超过 **NAM** 与 **XGBoost**。 |

> **科普解读**：这些工作集中在 **“隐私‑效率‑公平”** 三大目标。通过 **对比预训练、对抗一致化、概率调度** 等技术，既提升了跨设备模型的 **收敛速度**，也减轻了 **数据异构** 与 **通信瓶颈**，为 **6G** 与 **跨域医学** 场景奠定基础。

### 3. OOD 检测、鲁棒学习与证书化  

| 编号 | 题目 | 关键贡献 |
|------|------|----------|
| **2** | **Model‑free Test Time Adaptation for Out‑Of‑Distribution Detection** | 提出 **Non‑Parametric Test‑Time Adaptation (N‑TADA)**：在推理时利用在线样本对模型进行 **自适应微调**，并将检测到的 OOD 实例纳入决策，显著降低 **FPR95**（CIFAR‑10 ↓23.23%，ImageNet‑1k ↓38%）。 |
| **6** | **On the Robustness of Decision‑Focused Learning** | 对 10 种 **Decision‑Focused Learning (DFL)** 方法在两类 **对抗攻击** 下进行系统基准，发现 **预测接近最优决策** 的模型更具鲁棒性，提供了 **攻击目标的定位** 与防御思路。 |
| **9** | **On robust overfitting: adversarial training induced distribution matters** | 通过实证证明 **鲁棒过拟合** 与 **对抗训练轨迹产生的分布难度** 相关，进而给出基于 **“局部离散”(local dispersion)** 的上界，帮助解释为何标准 PGD 对抗训练会出现性能退化。 |
| **29** | **1‑Lipschitz Layers Compared: Memory, Speed, and Certifiable Robustness** | 系统评测 **1‑Lipschitz** 网络的 **记忆占用、计算速度、证书化鲁棒性**，提供了 **资源‑精度权衡指南**，对安全关键系统的模型选型具有指导价值。 |
| **31** | **Attentional Graph Neural Network Is All You Need for Robust Massive Network Localization** | 在 **网络定位**（大规模无线网络）任务中使用 **注意力图神经网络 (AGNN)** 替代阈值‑GCN，显著降低 **定位误差 37‑53%**，并通过 **动态注意力** 机制提升对 **NLOS** 噪声的鲁棒性。 |
| **38** | **Debiasing Multimodal Models via Causal Information Minimization** | 将 **因果信息最小化** 视为学习 **混杂变量** 表征的手段，进而在 **VQA、图文检索** 等多模态任务上提升 **OOD** 表现，且不牺牲 **in‑distribution** 精度。 |

> **科普解读**：在真实部署中，模型往往会面临 **未知分布** 与 **对抗扰动**。本组工作展示了 **
