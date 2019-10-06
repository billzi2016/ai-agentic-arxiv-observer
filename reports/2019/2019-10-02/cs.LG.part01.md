# 2019-10-02 · cs.LG · Part 1/1

> 论文数：35 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2019‑10‑02 cs.LG 研究动态报告  

**共计 35 篇论文**，涵盖 **强化学习安全与效率、图生成与表示、模型加速与压缩、鲁棒性/对抗分析、可解释性/反向工程、基准与数据集、以及若干专项任务** 等多个热点方向。下面按主题聚合、逐篇解读，并对新颖方法与未来趋势作出综述。  

---  

## 1. 热点方向概览  

| 方向 | 代表性论文（编号） | 关键技术关键词 |
|------|-------------------|----------------|
| **强化学习（RL）安全、效率与可持续性** | 1、16、18、20、27、28、32 | 逆向强化学习、量化、约束形式化语言、损伤感知、方差分析、样本效率 |
| **图结构生成与表示学习** | 6、11、24、33 | Graph Recurrent Attention Networks、线性图自编码器、Histogram‑based分类、Variational RNN |
| **模型训练加速与资源压缩** | 7、26、30、31、35 | Selective‑Backprop、局部数据加载、MLPerf、稀疏‑低秩压缩、算子重排 |
| **对抗鲁棒性与攻击分析** | 2、15、21、34 | 语义对抗样本、Few‑Shot 对抗、任务相关对抗模仿、物理攻击（黑线） |
| **可解释性、可视化与网络逆向工程** | 3、8、14、22、25 | ReLU 网络逆向、模型无关解释、ConfusionFlow、延迟复合反馈、几何特征选择 |
| **基准、数据集与评估框架** | 5、12、30、10、19 | 合成 ICU 数据、eICU 多中心基准、MLPerf、Wasserstein 估计、概念漂移 |
| **特定任务的深度学习方法** | 4、13、29、33、34、17、23、28 | 字体风格分解、MIL 原型、情感识别、图‑VRNN、SNN 概率模型、风格一致策略等 |

> **整体趋势**：2020 年前的工作已经出现 **“效率‑安全‑可解释” 三位一体** 的研究思路；在 RL、图生成、模型压缩等子领域逐步引入 **生成式模型、变分推断、量化** 等技术，以降低计算/能耗，同时保证性能和安全。  

---  

## 2. 代表性工作详解  

### 2.1 强化学习（RL）安全、效率与可持续性  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/任务 |
|------|------|----------|----------|----------|
| **1** | **CWAE‑IRL: Formulating a supervised approach to Inverse Reinforcement Learning problem** | 首次将 **Conditional Wasserstein Auto‑encoder (CWAE)** 与 **Variational Inference** 结合，用于无系统动力学知识的逆向强化学习。 | 通过 CVAE 的 **Wasserstein 损失** 逼近连续潜在奖励函数的后验分布；实现 **前向‑后向推断** 的统一框架。 | 在 **ObjectWorld** 与 **Pendulum** 高维基准上恢复奖励函数，展示了对复杂环境的有效学习。 |
| **16** | **QuaRL: Quantization for Fast and Environmentally Sustainable Reinforcement Learning** | 提出 **ActorQ** 量化训练范式：在分布式 RL 中 **8‑bit 量化 Actor**，保持学习收敛的同时显著提升采样速度。 | 端到端 **1.5‑5.41×** 加速；碳排放降低 **1.9‑3.76×**（对比全精度 D4PG、DQN）。 | 验证于 **DeepMind Control Suite** 多任务；代码公开。 |
| **18** | **Never Worse, Mostly Better: Stable Policy Improvement in Deep Reinforcement Learning** | 引入 **EVEREST**：基于置信上界的保守策略更新，防止训练后期性能突发下降。 | 通过历史或参考策略的置信区间约束更新；兼容连续控制与 Atari。 | 在 **MuJoCo** 连续控制与 **Atari** 游戏上显著提升稳定性与终端分数。 |
| **20** | **Formal Language Constraints for Markov Decision Processes** | 将 **形式语言（有限自动机）** 用作约束，对 **Constrained MDP** 中的安全需求提供可编程化表达。 | 将约束状态并入 MDP 状态空间，学习 **稠密代价函数**，加速约束满足的学习。 | 在 **Safety Gym、MuJoCo、Atari** 多环境中实验，展示约束学习的效率提升。 |
| **27** | **Deep Reinforcement Learning for Single‑Shot Diagnosis and Adaptation in Damaged Robots** | 提出 **damage‑aware 控制架构**：先用 LSTM 诊断机械损伤，再使用 **单策略** 适配多种损伤。 | 结合 **Domain Randomization** 在损伤空间进行预训练；一次性诊断即完成适配。 | 在仿真机器人上验证，可在单次受损后快速恢复任务。 |
| **28** | **Analyzing the Variance of Policy Gradient Estimators for the Linear‑Quadratic Regulator** | 对 **REINFORCE** 在 **LQR** 环境下的方差进行理论界定，提供噪声／系统参数对估计方差的显式关系式。 | 推导解析上界，并通过仿真验证其紧致性。 | 仅在 **线性‑二次‑高斯** 环境中实验，帮助设计低方差策略梯度算法。 |
| **32** | **Improving Sample Efficiency in Model‑Free Reinforcement Learning from Images** | 识别 **VAE 重构损失** 在 **off‑policy** 训练中的不稳定根源，提出 **稳健的自编码器** 结构与训练技巧。 | 通过 **SAC‑AE**（Soft Actor‑Critic + AE）实现 **状态‑噪声鲁棒** 的表征学习。 | 在 **MuJoCo** 控制任务上匹配或超越最先进的 **模型‑基** 与 **模型‑自由** 方法。 |

**方向共性与差异**  
- **安全约束**（20、18）侧重 **形式化约束/置信更新**；**效率/可持续**（16、7）则通过 **量化/选择性回传** 减少计算；**损伤适应**（27）把安全和效率结合在单策略中。  
- 所有工作均在 **无额外环境模型或低维已知模型** 前提下，通过 **结构化策略或表征** 提升 RL 的实用性。  

### 2.2 图结构生成与表示学习  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/任务 |
|------|------|----------|----------|----------|
| **6** | **Efficient Graph Generation with Graph Recurrent Attention Networks** | 提出 **GRAN**：块状（block）生成 + **注意力‑GNN** 条件建模，实现 **5K 节点** 大图快速生成。 | **块‑混合 Bernoulli** 输出捕获边缘关联；对 **节点排序** 采用 **canonical family** 边缘求和。 | 在 **Molecule, Protein‑Protein Interaction** 等基准上实现 **时间‑质量双最优**。 |
| **11** | **Keep It Simple: Graph Autoencoders Without Graph Convolutional Networks** | 证明 **线性邻接矩阵** 编码即可在 **Cora / Citeseer / Pubmed** 上匹配 GCN‑based AE/VAE 的表现。 | 将 **AE/VAE** 编码层简化为 **A · X** 线性映射，去除卷积层。 | 对比多种 GCN‑AE，指出常用基准已对 **模型复杂度** 产生偏倚。 |
| **24** | **Graph‑Hist: Graph Classification from Latent Feature Histograms With Application to Bot Detection** | 设计 **Histogram‑based** 跨通道特征聚合，捕获 **大规模稀疏社交图** 的局部分布。 | 先通过 **消息传递网络** 得到节点潜在特征，再在 **1‑D 切片** 上做直方图聚合；用于 **Bot 检测**。 | 在 **Twitter、Reddit** 真实社交图上超越现有 Bot 检测模型。 |
| **33** | **Graph Generation with Variational Recurrent Neural Network** | 引入 **GraphVRNN**：在 **autoregressive** 框架内加入 **变分潜变量**，同步生成结构与节点属性。 | 通过 **RNN 隐状态 + VAE** 捕获 **结构‑属性联合分布**。 | 在 **synthetic graph** 与 **属性预测** 任务上展示生成质量与属性一致性。 |
| **25** | **A Geometric Approach to Online Streaming Feature Selection** | 虽聚焦 **特征选择**，但提出 **Geometric Online Adaptation (GOA)**——对 **流式特征** 进行 **有界几何依赖** 评价，兼容 **流样本** 场景。 | 与传统 **SAOLA** 的无界互信息比较，显著降低比较次数。 | 在 **多种高维数据集** 上验证更好 **精度‑特征数平衡**。 |

**方向共性与差异**  
- **GRAN** 与 **GraphVRNN** 均采用 **块/序列生成**，但前者侧重 **注意力‑GNN** 与 **高效采样**，后者强调 **变分层次** 以生成 **属性**。  
- **Graph‑Hist** 通过 **直方图聚合** 适配 **大规模稀疏图**，与 **传统 GNN** 对密集小图的优势形成互补。  
- **线性图 AE**（11）提供了 **基准警示**：并非所有进步都来自更深的 GCN，简化模型仍可保持竞争力。  

### 2.3 模型训练加速与资源压缩  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/任务 |
|------|------|----------|----------|----------|
| **7** | **Accelerating Deep Learning by Focusing on the Biggest Losers** | **Selective‑Backprop**：只对 **高损失样本** 执行反向传播，显著降低计算量。 | 前向 pass 决定是否进入 BP；可使用 **过时前向输出** 进一步省略前向。 | 在 **CIFAR‑10/100、SVHN** 上 **3.5×** 加速收敛，优于重要性采样。 |
| **26** | **Accelerating Data Loading in Deep Neural Network Training** | 系统层面 **数据加载** 加速方案：CPU‑侧 **局部感知缓存** 与 **分析模型** 预测 I/O 瓶颈。 | **Locality‑aware** 设计降低网络通信；提供 **30×** 数据加载提升（256 节点/1,024 learner）。 | 适用于 **大规模分布式训练**（ImageNet、BERT 等） | 
| **30** | **MLPerf Training Benchmark** | 统一 **ML 训练基准**，解决 **可比性、随机性、硬件多样性** 三大难题。 | 规定 **相同代码、超参数、硬件计数**，提供 **两轮结果** 对比。 | 覆盖 **CNN、Transformer、RL** 多种工作负载；推动硬件厂商性能提升。 |
| **31** | **AntMan: Sparse Low‑Rank Compression to Accelerate RNN inference** | 将 **结构化稀疏** 与 **低秩分解** 结合，用 **知识蒸馏** 训练压缩 RNN。 | **5×** 参数缩减、**100×** 计算削减，精度跌幅 < 1%。 | 针对 **语言模型、机器阅读理解**，在商品硬件上实现 **超线性加速**。 |
| **35** | **Neural networks on microcontrollers: saving memory at inference via operator reordering** | 在 **TensorFlow Lite** 中 **重新排序算子**，降低峰值内存占用，使 **CNN** 能在 **512 KB SRAM** MCUs 上运行。 | 与量化、权重剪枝正交，可叠加使用。 | 在 **tiny‑ML** 场景（声纹、手势）上成功部署。 |
| **16** | **QuaRL**（已在 2.1 中列出） | 量化 RL Actor，提升采样与能耗效率。 | 8‑bit Actor，分布式框架。 | 同上。 |

**共性**：均围绕 **“只算必要的、把算力前置 / 后置”** 的思路，分别从 **样本层面**（7）、**数据 I/O**（26）、**模型结构**（31、35）以及 **硬件/基准层面**（30、16）进行优化。  

### 2.4 对抗鲁棒性与攻击分析  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/任务 |
|------|------|----------|----------|----------|
| **2** | **Analyzing and Improving Neural Networks by Generating Semantic Counterexamples through Differentiable Rendering** | 利用 **可微渲染** 生成 **语义对抗样本**，用于 DNN 性能分析与 **数据增强**。 | 将 **攻击方法** 与 **渲染管线** 结合，生成 **真实感**、**信息丰富** 的变换（旋转、光照等）。 | 在 **分类 & 目标检测** 上验证：增强后提升泛化、鲁棒性，且 **跨模型迁移** 效果
