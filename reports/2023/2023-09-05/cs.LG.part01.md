# 2023-09-05 · cs.LG · Part 1/1

> 论文数：65 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑09‑05 cs.LG（机器学习）每日研究动态报告  

**数据来源**：本日 cs.LG 版块共 65 篇论文（标题 + 摘要），报告全部基于摘要内容撰写，未进行任何推断或杜撰。  

---  

## 1. 当日热点方向概览  

| 方向 | 关键关键词 | 代表性论文数量 |
|------|------------|----------------|
| 医疗健康数据挖掘与临床决策 | 电子健康记录、治疗路径推断、风险评分、医学影像自监督 | 7 |
| 物理约束与强化学习 (Physics‑informed RL) | 物理先验、连续时间 MDP、分布鲁棒 RL、离线 RL | 6 |
| 优化器、训练动力学与自监督理论 | AdaPlus、Asymmetric Momentum、Loss‑Controlled Momentum、EP 改进、SSL 动力学、核‑SSL、梯度‑噪声 | 9 |
| 图神经网络及动态/时序图学习 | 动态图、结构学习、噪声过滤、超图、上链注意、图自对比 | 9 |
| 生成模型、扩散模型与逆向设计 | Diffusion‑Inverse‑Design、Noise‑Scaled Diffusion、概率扩散在单纯形、DDM‑逆设计、cWGAN 火灾建模 | 6 |
| 硬件感知模型压缩、边缘 AI 与 FPGA 加速 | 混合精度量化、On‑Chip 硬件感知量化、Early‑Exiting Predictive‑Coding、PolyLUT、TensorBank、Edge AI | 7 |
| 公平性、偏差传播、可持续 AI | 联邦学习偏差传播、环境可持续 AI、算法公平、偏差评估 | 4 |
| 因果推断与时序因果结构恢复 | 多元 Hawkes、Granger 因果、线性动力系统因果、子群因果、VAR‑FFT 方法 | 5 |
| 大语言模型数据处理与高效微调 | Data‑Juicer、Delta‑LoRA、CM3Leon、LLM 数据食谱 | 4 |
| 异常检测 / 新颖性检测 | 系统调用语言模型、VAE OOD、聚类‑估计、主动阈值、异常检测自监督 | 5 |
| 其它理论/系统性分析 | 在线排名最小化 regret、Grokking 解释、均值‑方差理论、Tensorization、分布式变分推断等 | 9 |

> **总览**：本日论文呈现出“跨业务场景的机器学习方法深化 + 环境/公平/可解释性考量”两大趋势。一方面，围绕 **医疗、强化学习、图学习、生成模型** 的任务驱动创新层出不穷；另一方面，**优化器、训练动力学、硬件‑感知压缩、可持续 AI** 的底层技术也得到大量关注，显示学术界正从“who‑does‑what”向“how‑to‑do‑it‑efficiently‑and‑responsibly”转型。

---  

## 2. 代表性工作（按主题细分）

### 2.1 医疗健康数据挖掘与临床决策  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|------|----------|----------|------------|
| 1 | **Inferring Actual Treatment Pathways from Patient Records** | 首个基于 **神经网络** 的治疗路径推断框架 **Defrag**；自监督学习目标使网络能够捕获医疗事件序列的语义与时序信息。 | 在 **行政健康记录 (AHR)** 上学习路径碎片；提供 **路径推断测试/验证框架**；公开代码。 | 在公共健康记录中发现乳腺癌、肺癌、黑色素瘤的最佳实践路径；合成数据实验显示对比非 NN 方法显著提升。 |
| 17 | **Data‑Juicer: A One‑Stop Data Processing System for Large Language Models** | 构建 **可视化、自动评估的统一数据处理平台**，支持 50+ 操作符、跨模态数据食谱的快速迭代。 | 采用 **Tensor Lakehouse** 思路，自动化评估 pipeline 效果，显著提升 LLM 在 16 项基准上的 **7.45%** 平均分提升。 | 对多种 LLM 进行微调实验，展示数据食谱对模型性能的直接贡献。 |
| 32 | **Sample Size in Natural Language Processing within Healthcare Research** | 系统评估 **文本分类任务** 所需样本规模，给出 **>1000** 样本即可达到可接受指标的经验法则。 | 对 MIMIC‑III 数据集使用 **KNN、SVM、BERT** 多模型进行仿真，比较不同疾病标签（高频 vs 低频）下的表现。 | 为后续医疗 NLP 项目提供样本量规划参考。 |
| 46 | **Developing A Fair Individualized Polysocial Risk Score (iPsRS)** | 提出 **个体化多社交风险评分 (iPsRS)**，融合医疗记录与社会决定因素，实现对 2 型糖尿病患者住院风险的 **公平** 预测。 | 使用 **解释型 AI (XAI)** 与 **公平性优化**（跨种族/族裔）; C‑statistic=0.72，前 5% 高风险组住院率≈13 倍于底部 10%。 | 真实医院 EHR（10,192 例）实验、跨族群公平性评估。 |
| 56 | **Unveiling Intractable Epileptogenic Brain Networks…** | 构建 **全自动癫痫发作预测框架**，比传统机器学习（Logistic、KNN）显著提升。 | 对 EEG 进行 **带通‑ICA** 去噪；比较 **RNN、LSTM、CNN** 三种深度模型，LSTM 在准确率上领先。 | 多指标（精度、特异度、F1）评估，针对儿科患者的临床可行性验证。 |
| 59 | **Screening of Pneumonia and Urinary Tract Infection at Triage using TriNet** | 设计 **TriNet** 轻量级三层 LSTM 系统，实现急诊分诊阶段的非侵入式 **高精度筛查**。 | 采用 10‑分钟更新的交通流量数据→ **LSTM** 进行 30 min 预测；实现 **PPV 0.86 (肺炎)**，**0.93 (UTI)**。 | 2020‑19 年真实急诊数据实验，显著优于临床基准。 |
| 33 | **Encoding Seasonal Climate Predictions for Demand Forecasting with Modular Neural Network** | 首次将 **季节气候预测的不确定性** 编码进 **模块化神经网络**，提升供应链需求预测的鲁棒性。 | 通过 **不确定性编码 + 模块化 NN** 学习潜在表征；误差下降 **13‑17%**。 | 多个真实业务数据集实验，对比传统需求预测方法。 |
| 24 | **Exploiting Spatial‑temporal Data for Sleep Stage Classification via Hypergraph Learning** | 引入 **超图** 同时建模多模态空间‑时间关联，实现 **睡眠阶段分类** 的最先进性能。 | 将 **空间超边** 与 **时间超边** 分离学习；使用 **type‑specific 超图学习**。 | 在公开睡眠数据集上超越现有 CNN/GNN 基准。 |

> **趋势**：  
> 1. **医疗数据的时序/图结构化**（Defrag、iLoRE、RDGSL、Hypergraph）正成为模型创新的主力。  
> 2. **可解释性/公平性**（iPsRS、Bias Propagation）与 **数据‑驱动的质量提升**（Data‑Juicer）同步推进。  

### 2.2 物理约束与强化学习  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|------|----------|----------|------------|
| 2 | **A Survey on Physics Informed Reinforcement Learning** | 首次提出 **RL‑pipeline 为骨架** 的 **物理‑informed RL** 分类体系；系统梳理 **物理先验**（观测/归纳/学习）与 RL 各阶段的融合方式。 | 新 taxonomy 能帮助快速定位已工作与空白点。 | 综合文献回顾，列出 30+ 代表性工作并提出 3 大挑战。 |
| 3 | **Regret Analysis of Policy Gradient Algorithm for Infinite Horizon Average Reward MDP** | 首次给出 **一般参数化策略梯度** 在 **平均奖励** 场景下的 **$\tilde O(T^{3/4})$ regret** 上界。 | 通过全局收敛性证明，摆脱线性 MDP 假设。 | 理论分析，实验验证收敛速率。 |
| 31 | **Distributionally Robust Model‑based Reinforcement Learning with Large State Spaces** | 将 **高斯过程** 与 **最大方差减少** 结合，用 **KL / χ² / TV** 不确定集实现 **分布鲁棒** MBRL。 | 样本复杂度 **与状态数无关**，适用于非线性动力学。 | 在模拟器上验证对分布位移的鲁棒性，显著降低样本需求。 |
| 27 | **Model‑based Offline Policy Optimization with Adversarial Network (MOAN)** | 在 **离线 RL** 中加入 **对抗网络** 进行 **模型不确定度** 量化，提升生成样本的多样性与可信度。 | 对抗学习提供 **理论保证的 uncertainty estimator**。 | 对比 SOTA 离线 RL 基准，取得显著提升。 |
| 45 | **Efficient RL via Disentangled Environment and Agent Representations** | 引入 **结构化环境‑代理表征**，利用视觉掩码做 **辅助 loss**，在 18 种视觉仿真环境中领先。 | 只需少量额外标签（agent mask）。 | 多机器人任务实验（5 种机器人）展示更快学习。 |
| 30 | **Improving equilibrium propagation without weight symmetry through Jacobian homeostasis** | 对 **Equilibrium Propagation**（生物可实现学习）进行 **Jacobian 同质化** 正则化，消除权重非对称带来的偏差。 | 在 **ImageNet‑32** 上实现可比 BP 的性能。 | 数值实验与理论分析相结合。 |

> **趋势**：  
> - **物理先验** 正从“概念层面”向 **实际 RL 算法实现与理论分析** 迁移。  
> - **离线/分布鲁棒 RL** 越来越关注 **模型不确定性** 与 **对抗式校正**。  

### 2.3 优化器、训练动力学与自监督理论  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验 |
|------|------|----------|----------|------|
| 5 | **AdaPlus** | 将 **Nesterov 动量 + 精确步长** 融入 **AdamW**，无需新增超参数。 | 在 **图像分类**、**语言建模**、**GAN 训练** 三大任务上均接近或超越 SGD+Momentum 与 SOTA 自适应优化器。 | 公开代码（GitHub）。 |
| 25 | **Asymmetric Momentum** | 提出 **Loss‑Controlled Asymmetric Momentum (LCAM)**，依据 **loss‑phase** 动态切换 momentum；对稀疏/非稀疏梯度均有加速效果。 | 通过 **权重耦合/牵引** 解释梯度行为；在 **WRN + CIFAR‑10/100** 上，以约 **1/2** 训练 epoch 达到等效或更好精度。 |
| 11 | **Representation Learning Dynamics of Self‑Supervised Models** | 证明 **对比/非对比 SSL** 在无约束下会出现 **dimension collapse**；提出 **正交约束** 并在 **Grassmannian** 上推导 **宽度无关的动态方程**。 | 理论显示 **SSL 与 NTK** 大相径庭；实验验证动态分析对实际收敛行为的解释能力。 |
| 16 | **Non‑Parametric Representation Learning with Kernels** | 引入 **kernel‑SSL** 与 **kernel‑autoencoder**；给出 **新 representer theorem**，推导 **泛化误差界**。 | 在小样本 regime 与 **NN‑SSL** 对比，展示可竞争性能。 |
| 19 | **Probabilistic Self‑supervised Learning via Scoring Rules Minimization (ProSMIN)** | 使用 **proper scoring rules** 设计新 loss；两网络通过 **知识蒸馏** 学习分布式表示，理论证明 **严格 propriety**。 | 在 **ImageNet‑C/O** 等 OOD 测试上显著提升准确率与校准度。 |
| 20 | **No‑Regret Caching with Noisy Request Estimates** | 提出 **Noisy‑FPL**（Follow‑the‑Perturbed‑Leader）适用于 **噪声请求估计**；在特定噪声模型下仍可获得 **sublinear regret**。 | 合成与真实 trace 实验表明在噪声条件下优于经典缓存策略。 |
| 41 | **Explaining grokking through circuit efficiency** | 提出 **效率视角** 解释 **grokking**（训练后突现的泛化），并预测 **ungrokking** 与 **semi‑grokking** 两种新现象。 | 通过实验验证四项新预测。 |
| 43 | **On the Minimax Regret in Online Ranking with Top‑k Feedback** | 完全刻画 **Top‑k 反馈** 在线排序的 **minimax regret**；给出对应 **Precision@k** 的高效算法。 | 理论贡献
