# 2025-02-14 · cs.LG · Part 1/1

> 论文数：81 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑02‑14 cs.LG 每日研究动态报告**  
（共 81 篇论文，按主题聚类、核心贡献、方法要点与应用场景梳理，兼具科普说明，全部基于摘要原文，无任何捏造）

---

## 1. 关键热点方向概览  

| 序号 | 热点方向 | 涉及论文（标题） | 主要研究动机 |
|------|----------|-------------------|--------------|
| 1 | **公共卫生政策的公平性与控制** | 1. *Learning Fair Policies for Infectious Diseases Mitigation using Path Integral Control* | 在多群体 SIR 模型下，如何设计兼顾公平的疫苗与封锁策略。 |
| 2 | **大模型与经典统计问题的跨界** | 2. *Solving Empirical Bayes via Transformers*；33. *From Markov to Laplace: How Mamba In‑Context Learns Markov Chains*；59. *（How）Can Transformers Predict Pseudo‑Random Numbers?* | 用 Transformer / Mamba 直接学习 Poisson‑EB、马尔可夫链、线性同余随机数等统计/算法任务，展示模型在“估计器”层面的能力。 |
| 3 | **可解释人工智能（XAI）在医疗与决策中的人‑机交互** | 3. *A Survey on Human‑Centered Evaluation of Explainable AI Methods in Clinical Decision Support Systems*；51. *ExplainReduce*；81. *Generalized Attention Flow* | 评估 XAI 的人类实验设计、从大量局部解释抽取全局解释、以及针对 Transformer 的特征归因新方法。 |
| 4 | **深度学习中的鲁棒性、群体公平与结构约束** | 4. *Elastic Representation*；14. *Fused Partial Gromov‑Wasserstein*；38. *Looking around you*；39. *SGS‑GNN*；58. *Balancing the Scales* | 通过正则化、部分 OT、跨序列聚合、图稀疏化或不平衡损失，提升模型对少数群体或结构噪声的稳健性。 |
| 5 | **自动化科学推理、假设验证与跨表学习** | 5. *Automated Hypothesis Validation with Agentic Sequential Falsifications*；30. *Learning Relational Tabular Data without Shared Features*；62. *MixMin* | LLM‑Agent 依据可逆性原理自动设计实验、在无共享特征的表格中对齐实体、以及通过凸优化寻找最佳数据混合。 |
| 6 | **表示学习理论与几何视角** | 6. *Closed‑Form Training Dynamics Reveal Learned Features and Linear Structure in Word2Vec‑like Models*；16. *On Space Folds of ReLU Neural Networks*；32. *Revisiting Generalization Power of a DNN in Terms of Symbolic Interactions*；49. *DeltaProduct*；55. *Dimension‑free Score Matching* | 解析梯度流、空间折叠、交互分布、变换矩阵的表达能力，为深度网络可解释性提供数学框架。 |
| 7 | **强化学习的安全、约束与新范式** | 7. *Nonasymptotic CLT and Error Bounds for Two‑Time‑Scale Stochastic Approximation*；11. *Thompson Sampling for Repeated Newsvendor*；31. *Provably Efficient RL under Episode‑Wise Safety in Constrained MDPs with Linear Function Approximation*；36. *Dynamic Reinforcement Learning for Actors*；68. *Memory, Benchmark & Robots*；73. *Do We Need to Verify Step by Step?* | 两尺度 SA 的非渐近 CLT、TS 在截断反馈中的最优 regret、线性 CMDP 的零违约保证、动态系统视角的 RL、记忆基准套件、以及过程监督与结果监督的理论等。 |
| 8 | **时间序列、连续动力学与图结构建模** | 8. *Comprehensive Review of Neural Differential Equations for Time Series Analysis*；18. *Exploring Neural Granger Causality with xLSTMs*；20. *Filtration‑Based Representation Learning for Temporal Graphs*；70. *Efficient Hierarchical Contrastive Self‑Supervising Learning for Time Series Classification*；71. *HADL Framework for Noise‑Resilient Long‑Term Time Series Forecasting* | NDE（ODE、CDE、SDE）建模连续采样，xLSTM 捕获非线性因果，Temporal Filtration 引入拓扑信息，层次对比学习与 DWT/DCT 降噪提升长时预测。 |
| 9 | **生成模型、扩散与对称性** | 9. *Rao‑Blackwell Gradient Estimators for Equivariant Denoising Diffusion*；43. *Shaping Inductive Bias in Diffusion Models through Frequency‑Based Noise Control*；53. *Diffusion‑based learning framework for Constrained Nonconvex Optimization*；78. *Direct Preference Optimization‑Enhanced Multi‑Guided Diffusion Model for Traffic Scenario Generation*；79. *Sparse Shift Autoencoders for Identifying Concepts from Large Language Model Activations* | 通过 Rao‑Blackwell 化降低梯度方差、频域噪声调控、约束‑扩散求解、DPO 强化多导向采样、以及 SSAE 在 LLM 激活中实现可辨识概念。 |
| 10 | **模型压缩、能效与硬件‑AI 融合** | 21. *A Hybrid Edge Classifier*；41. *Forget the Data and Fine‑Tuning! Just Fold the Network to Compress*；45. *Probabilistic Super‑Resolution for High‑Fidelity Physical System Simulations*（兼顾大模型推理） | TinyML+RRAM‑CMOS 混合硬件、无数据折叠压缩、以及基于概率 SR 的高保真模拟。 |
| 11 | **机器学习在特定行业的落地案例** | 12. *AttenGluco*（血糖预测）; 13. *Robust Anomaly Detection via Tensor Pseudoskeleton Decomposition*（纽约出租车异常）; 15. *Self‑Supervised Learning for Neural Topic Models*; 25. *NeuroXVocal*（AD 语音诊断）; 27. *Accelerometry‑based Energy Expenditure Estimation*; 40. *Control‑flow anomaly detection by process mining*; 63. *Applying Deep Learning to Ads Conversion Prediction*; 75. *Spatiotemporal GNN for Load Forecasting*; 80. *High‑Throughput Computational Screening and Interpretable ML of MOFs for Iodine Capture* | 不同领域（医疗、交通、能源、广告、电力、材料）中的模型创新与实验验证。 |
| 12 | **理论学习、算法框架与新范式** | 22. *A novel approach to data generation in generative model*（CFP 理论）; 34. *Realistic Evaluation of Deep Partial‑Label Learning Algorithms*; 35. *A Powerful Random Forest Featuring Linear Extensions*; 47. *Small Loss Bounds for Online Learning Separated Function Classes*; 48. *Fenchel‑Young Variational Learning*; 56. *Proper Learnability and the Role of Unlabeled Data*; 60. *LiveVal*（时序数据估值）; 61. *Preference learning made easy*; 64. *KernelBench*; 66. *From Deep Additive Kernel Learning to Last‑Layer Bayesian Neural Networks*; 67. *Learning to be Smooth: An End‑to‑End Differentiable Particle Smoother*; 69. *Accelerating Unbiased LLM Evaluation via Synthetic Feedback*; 70. *Efficient Hierarchical Contrastive Self‑Supervising Learning*; 72. *An Innovative Next Activity Prediction*; 74. *Towards Self‑Supervised Covariance Estimation*; 76. *Ten Challenging Problems in Federated Foundation Models*; 77. *Recent Advances of NeuroDiffEq*; 82. *Generalized Attention Flow* | 包括新几何生成理论、部分标记学习评估、随机森林结构创新、在线学习小损失界、Fenchel‑Young 变分框架、无标签学习可判性、实时数据价值评估、胜率视角的偏好学习、GPU Kernel 代码生成基准、深度加性核到贝叶斯网络的转换、可微粒子平滑、LLM 合成评价、层次对比自监督、业务流程 next‑activity 预测、协方差自监督估计、联邦基础模型挑战、NeuroDiffEq 求解库、GAF 解释方法等。  

> **总体趋势**：① **跨学科融合**（统计‑AI、物理‑AI、医学‑AI）日益加深；② **可解释性与公平性**已从“后处理”转向“算法内置”；③ **大模型的理论解析**（Transformer、Mamba、Diffusion）得到快速突破；④ **高效推理、压缩与边缘部署**依托硬件‑AI 同构或无数据压缩；⑤ **系统级评估基准**（LLM 代码生成、记忆 RL、Partial‑Label）正在构建统一评测生态。

---

## 2. 代表性工作详细解读  

### 2.1 公平‑控制的疾病防控（论文 1）  
- **任务**：在 stochastic multi‑group SIR 模型下，学习 **疫苗接种** 与 **封锁** 的时序政策。  
- **方法**：采用 **Path Integral Control**（一种基于控制理论的采样‑优化算法）求解连续‑时间的随机动态规划，直接在 **公平度量**（如群体间死亡率差、经济损失差）上加入约束或正则化。  
- **实验**：在真实疫情案例中，比较传统的基于期望收益的最优控制，展示出公平指标显著提升且整体收益不显著下降，为政策制定者提供了“公平‑效率权衡”工具。  

### 2.2 Empirical Bayes 与 Transformer（论文 2）  
- **核心**：把 **Poisson‑EB** 视作 **in‑context learning**（ICL）任务。先在大量合成 `(X,θ)` 对上 **预训练 Transformer**，并让模型在推理时自适应 **未知先验 π**。  
- **理论贡献**：证明 **宽度足够的 Transformer** 在维度 →∞ 时可达到 **零 regret**（相当于已知先验的 oracle）。  
- **实证**：仅 100k 参数的轻量模型在 **NHL、MLB** 实际计数数据以及 **BookCorpusOpen** 文本计数上，跑 **NPMLE** 的速度快 5‑10 倍，同时验证损失更低。  

### 2.3 XAI 在临床决策支持系统（论文 3）  
- **调研规模**：使用 PRISMA 方法筛选 31 篇人‑中心评估（HCE），共计 31 项实验。  
- **发现**：  
  1. **后置模型无关** 方法（如 **SHAP、Grad‑CAM**）占比 > 80%。  
  2. **临床医生样本数** 极少，均 < 25 人。  
  3. 解释提升 **信任、诊断自信**，但 **认知负荷** 增大，且解释与医学推理常不对齐。  
- **建议**：提出 **利益相关者中心评估框架**，融合社会技术因素与 HCI 设计，以实现真正可部署的 XAI‑CDSS。  

### 2.4 Elastic Representation（论文 4）  
- **问题**：深度网络易受 **spurious correlation**（虚假特征‑标签关联）影响，导致少数群体表现差。  
- **方法**：在最后一层表示上加入 **核范数 (Nuclear‑norm)** 与 **Frobenius‑norm** 双重正则（类似 Elastic Net），形成 **Elastic Representation (ElRep)**。  
- **性质**：理论上证明 **对分布内预测的负面影响最小**，在保持整体精度的同时提升 **群体鲁棒性**。  

### 2.5 Popper：自动化假设验证框架（论文 5）  
- **核心思想**：遵循 **Popper 的可证伪原则**，LLM‑Agent 负责 **设计并执行实验**，检验假设的可测量含义。  
- **技术**：提出 **序列化检验框架**，在每一步保证 **Ⅰ类错误（Type‑I）** 控制，利用已有数据或**新实验** 收集证据。  
- **实验**：在 **生物、经济、社会学** 六个领域进行验证，速度比人工 **10 倍**，且在复杂生物假设上表现与人类科学家相当。  

### 2.6 Word2Vec 理论闭式解（论文 6）  
- **模型**：对 **Word2Vec** 损失做 **四次泰勒展开**，得到 **四次多项式**。  
- **结果**：解析 **梯度流** 与 **最终词向量**，发现模型按 **线性子空间** 逐层学习，每个子空间对应 **主题概念**，有效解释 **类比推理** 的线性结构。  

### 2.7 两时间尺度随机近似的非渐近 CLT（论文 7）  
- **背景**：线性 **Two‑Time‑Scale SA** 在机器学习（如 Actor‑Critic）中常用，但已有的收敛率远低于 **$1/\sqrt{n}$**。  
- **贡献**：给出 **Wasserstein‑1** 距离下的 **非渐近中心极限定理
