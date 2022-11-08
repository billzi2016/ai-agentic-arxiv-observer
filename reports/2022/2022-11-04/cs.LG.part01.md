# 2022-11-04 · cs.LG · Part 1/1

> 论文数：35 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑11‑04  cs.LG 研究动态报告（第 1/1 部分，共 35 篇）**  

---

## 一、当日热点研究方向概览  

| 方向 | 涉及篇数 | 主要技术关键词 |
|------|----------|----------------|
| **① 计算系统与资源调度** | 1 | 持久内存、异构存储、机器学习驱动的数据放置 |
| **② 强化学习与多智能体协作** | 4 | Model‑based RL、分布式线性 bandit、去中心化联邦 RL、游戏 AI 多样化 |
| **③ 对抗安全与鲁棒性** | 5 | SNN 防御、后门攻击、跨模态稀释、深度度量学习、网络拓扑鲁棒性 |
| **④ 图/几何深度学习** | 5 | 超图/超曲率表示、SE(3) 等变 GNN、超bolic WL、Normalizing Flow、谱正则化 |
| **⑤ 迁移/自监督与高效训练** | 4 | 语音基模型层次特征融合、FPGA 加速 Deep Forest、NLP 训练技巧、光学数据漂移建模 |
| **⑥ 医疗与生物信息** | 4 | HLA 兼容性网络、MONAI 框架、药物对接加速、干旱影响评估 |
| **⑦ 主动学习、弱标注与数据工程** | 2 | Weak‑labeler Active Cover、Latent‑space HLA 网络 |
| **⑧ 理论方法与新算法** | 6 | Impact Learning、Continual Learning 理论、因果结构 GFlowNet、Domain‑invariant 参数学习、谱聚类 TEM、变分模仿学习 |

> **总体趋势**： ① **系统层面的资源调度** 与 **硬件加速** 继续深入；② **强化学习** 正从单体模型向 **多智能体**、**去中心化** 与 **多样化策略** 迁移；③ **对抗安全** 关注从 **深度网络** 扩展到 **SNN**、**跨模态** 与 **网络拓扑**；④ **几何/图表征** 趋向 **超曲率空间** 与 **等变性**；⑤ **自监督、迁移学习** 与 **高效微调** 成为提升算力利用的关键；⑥ **医疗/生物** 方向的 **可解释** 与 **硬件‑软件协同** 仍是热点。

---

## 二、代表性工作细分与核心贡献  

### 1. 计算系统与资源调度  
**[1] Learning to Rank Graph-based Application Objects on Heterogeneous Memories**  
- **问题**：在即将共存的 DRAM 与 Intel Optane PMEM 环境中，如何决定哪些图应用对象放在哪种内存。  
- **方法**：构建自动化 profiling 工具捕获对象特征；基于这些特征训练机器学习模型（特征集经精心挑选），预测对性能影响最大的对象。  
- **实验**：对大型图算法进行评估，使用预测模型进行数据放置，可将执行时间退化降低 **12 %（平均）/30 %（最高）**，显著优于仅使用 LLC‑miss 指标的基线。  
- **意义**：提供了面向异构持久内存的 **数据放置决策框架**，为未来硬件‑软件协同优化奠定了方法论。

### 2. 强化学习与多智能体协作  
**[3] The Benefits of Model-Based Generalization in Reinforcement Learning**  
- **核心**：通过学习显式的环境模型来生成“想象”经验，理论上比仅靠经验回放（ER）更能约束价值函数空间。  
- **贡献**：① 给出 **模型学习 → 价值函数空间收敛** 的定理；② 用神经网络示例验证模型生成数据的优势；③ 在 **组合复杂、可分解结构** 的在线 RL 环境中，实验显示模型‑基方法在样本效率上有显著提升。  

**[11] Decentralized Federated Reinforcement Learning for User‑Centric Dynamic TFDD Control**  
- **任务**：5G+ 的动态上下行频时资源分配（D‑TFDD），需在基站间分布式决策、满足丢包约束。  
- **方案**：将问题建模为 **Dec‑POMDP**；提出 **Federated Wolpertinger DDPG (FWDDPG)**：使用连续动作的 DDPG 产生候选动作，再通过 Wolpertinger 政策映射到离散资源配置。  
- **实验**：在系统仿真中，FWDDPG 超越传统基准，显著提升 **系统总吞吐率**。  

**[31] Diversity‑based Deep Reinforcement Learning Towards Multidimensional Difficulty for Fighting Game AI**  
- **动机**：同一难度等级的玩家常用不同策略，传统 AI 只能单一行为。  
- **创新**：在 DRL 训练中加入 **多样性奖励**，促使同等难度的多个智能体学会 **行为多样**，实验表明在多样性与对抗性能上均优于手工奖励基线。  

**[2] Distributed Linear Bandits under Communication Constraints**  
- **设置**：M 个智能体通过中心服务器协作学习线性 bandit，且上下行均受 **比特率上限** 限制。  
- **理论**：给出 **信息论下界**（实现子线性 regret 所需最小通信位数），并设计匹配下界的 **高效算法**；对稀疏线性 bandit 进一步利用稀疏性提升通信‑regret 权衡。  

### 3. 对抗安全与鲁棒性  
| 论文 | 防御/攻击思路 | 关键技术 |
|------|----------------|----------|
| **[4] Adversarial Defense via Neural Oscillation inspired Gradient Masking** | 在 **SNN** 中引入类生物 **神经振荡**，通过改变梯度形式实现 **梯度遮蔽** | 采用 LIF 替换为振荡神经元，生成 “伪梯度” 误导攻击者；实验显示对单步与迭代攻击均有 ** comparable 防御效果**，且计算代价远低于 DNN 对抗训练。 |
| **[14] Rickrolling the Artist** | 在 **文本编码器** 中植入 **后门**，触发字符触发特定图像生成 | 只微调编码器参数，保持正常生成不变；加入单字符触发后，可让 Stable Diffusion 输出预设属性或恶意描述，注入时间 <2 min。 |
| **[15] Improving Adversarial Robustness … with Deep Metric Learning** | 将对抗正则化视为 **Optimal Transport** 框架，利用 **深度度量学习** 同时对 **敏感** 与 **不变** 攻击进行防御 | 实验表明在两类攻击上均提升鲁棒性，突破仅使用 L_p 限制的传统防御。 |
| **[22] Robustness of Fusion‑based Multimodal Classifiers to Cross‑Modal Content Dilutions** | 生成 **跨模态稀释文本**（保持语义相关但误导分类）评估多模态模型 | 在危机人道与情感检测任务上，融合分类器的准确率下降 **≈23 %**，展示模型对现实噪声的脆弱性。 |
| **[25] An Adversarial Robustness Perspective on the Topology of Neural Networks** | 通过 **输入‑层遍历图** 比较干净与对抗样本的拓扑结构 | 发现对抗样本更依赖 “低度优化” 边，提出利用该图特征检测对抗样本的思路。 |

### 4. 图/几何深度学习  
**[17] Weisfeiler and Leman go Hyperbolic**  
- 设计 **基于 WL 层级距离** 的目标函数，在 **双曲空间** 中学习保持该距离的节点表示。实验在若干节点/图分类基准上取得 **与最新模型竞争的表现**。  

**[18] Geometry‑Complete Perceptron Networks for 3D Molecular Graphs**  
- 提出 **SE(3)‑等变** 的 **GCPNet**，在四个几何任务（蛋白‑配体亲和、结构排序、牛顿多体、手性识别）中均刷新 **SOTA**，且提供完整开源实现。  

**[16] Flows for Flows**  
- 将 **Normalizing Flow** 的基分布本身再用另一个 Flow 参数化，能够在 **任意两分布之间学习映射**，对 **条件 Flow** 与 **最优传输约束** 特别有用。  

**[8] Spectral Regularization**  
- 将 **Hankel 矩阵的迹范数** 作为正则项，引入 **序列模型的语法简约性** 偏置；通过 **无偏随机估计** 处理无限矩阵，实验在 Tomita 文法上验证效益。  

**[33] Clustering above Exponential Families with Tempered Exponential Measures**  
- 提出 **TEM**（Tempered Exponential Measures），一种以 **共分布** 正规化的指数族推广；在聚类框架中保持 **最大熵** 结构并提升 **鲁棒性** 与 **解析形式**。  

### 5. 迁移/自监督与高效训练  
**[27] Resource‑Efficient Transfer Learning From Speech Foundation Model Using Hierarchical Feature Fusion**  
- 通过 **层级特征融合** 只微调少量层的特征而非全模型；配合 **Adapters**，实现 **97 % 参数冻结** 与 **53 % 训练加速**，在 ASR 任务上仍保持原模型性能。  

**[10] An Efficient FPGA‑based Accelerator for Deep Forest**  
- 首次在 **FPGA (Intel Stratix V)** 上实现 **Deep Forest**；设计 **Node Computing Unit** 与 **自适应数据流**，实现 **≈40×** 对比 40 核 CPU 的推理加速。  

**[28] NLP Inspired Training Mechanics For Modeling Transient Dynamics**  
- 将 **Teacher Forcing** 与 **Curriculum Learning**（源自 NLP）引入流体模拟模型（如 FNO、UNet），在涡流预测任务上提升 **≥50 %** 的准确率。  

**[19] Data Models for Dataset Drift Controls in Machine Learning With Optical Images**  
- 将 **光学物理模型** 与机器学习结合，构建 **可微分的图像生成模型**；用于 **漂移合成**、**灵敏度容差** 与 **漂移优化** 三大任务，帮助在真实光学环境下评估与改进模型鲁棒性。  

### 6. 医疗与生物信息  
**[6] A Latent Space Model for HLA Compatibility Networks in Kidney Transplantation**  
- 将 **HLA 兼容性** 表示为 **加权有符号网络**，提出 **潜在空间模型** 估计隐含兼容度；实验显示在 **移植生存时间预测** 上优于传统统计模型。  

**[26] MONAI: An open‑source framework for deep learning in healthcare**  
- 基于 **PyTorch** 的 **MONAI** 框架，专为医学影像提供 **数据管线、模型库、最佳实践**；已被全球科研、临床团队广泛使用。  

**[29] Deep Surrogate Docking**  
- 用 **GNN（FiLMv2）** 训练 **分子‑蛋白对接** 代理模型，替代昂贵的传统对接程序；在实验中实现 **9.5×** 加速且 **召回误差 <3 %**。  

**[34] Quantitative Assessment of Drought Impacts Using XGBoost**  
- 构建 **XGBoost** 框架，将 **SPI** 与 **Drought Impact Reporter** 文本关联，预测德州多类干旱影响；利用 **SHAP** 解释显示模型决策与专业知识吻合。  

### 7. 主动学习、弱标注与数据工程  
**[5] Improved Adaptive Algorithm for Scalable Active Learning with Weak Labeler**  
- 提出 **WL‑AC** 框架，无需假设 **difference classifier realizability**；通过动态评估弱标注质量，实现 **查询复杂度最优**，在 **corrupted‑MNIST** 上显著降低标注数且保持精度。  

### 8. 理论方法与新算法  
**[9] Impact Learning**  
- 新的 **监督学习** 方法，强调 **特征竞争与影响**（基于 “自然增长率 (RNI)”），声称在 **分类与回归** 以及 **竞争数据** 上优于传统算法。  

**[21] A Theoretical Study on Solving Continual Learning**  
- 将 **Class‑Incremental Learning** 分解为 **Within‑task Prediction (WP)** 与 **Task‑id Prediction (TP)**，证明 **TP** 与 **OOD 检测** 等价；据此设计新算法，在 **CIL** 与 **TIL** 均显著领先基线。  

**[24] Deconfounding Imitation Learning with Variational Inference**  
- 通过 **变分推断** 学习专家的 **潜在信息**，随后训练 **潜在条件策略**；在理论上证明在强假设下可恢复正确模仿策略，实验证明在弱假设下仍能显著提升模仿质量。  

**[32] Bayesian learning of Causal Structure and Mechanisms with GFlowNets and Variational Bayes**  
- 结合 **GFlowNet** 与 **Variational Bayes** 同时学习 **DAG 结构** 与 **线性‑高斯机制**；保证采样 **无环**，能够推广至 **非线性因果**。  

**[35] Learning to Learn Domain‑invariant Parameters for Domain Generalization**  
- 提出 **Domain Decoupling & Combination (DDC)** 与 **Domain‑invariance‑guided Backpropagation (DIGB
