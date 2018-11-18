# 2018-11-14 · cs.LG · Part 1/1

> 论文数：30 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2018‑11‑14 机器学习（cs.LG）每日研究动态报告  

## 一、热点方向概览  

| 方向 | 涉及论文 (序号) | 研究焦点 |
|------|----------------|----------|
| **算法公平与审计** | 1 | 开源工具 **Aequitas**，面向机器学习工作流的偏见与公平度量。 |
| **AI 安全 / 强化学习中的异常行为** | 2、14、21 | **Addiction（上瘾）** 在强化学习中的建模；大规模离散动作空间的树形策略梯度；引入自然环境的 RL 基准，以检验泛化能力。 |
| **可伸缩的图/网络表示学习** | 3、13、16、15 | **SepNE** 可分离网络嵌入；图神经网络评估陷阱；流式网络嵌入的局部更新机制；使用 **NVM** 存储大规模推荐系统嵌入。 |
| **多任务/多目标学习** | 6、8、30 | **MT‑CGCNN** 结合晶体图卷积与多任务学习；**CCMTL** 基于凸聚类的超大规模多任务回归；**CheMixNet** 融合 SMILES 与分子指纹的混合网络。 |
| **高效数值优化与矩阵分解** | 4、9、28 | 对称 **NMF** 的非对称重构加速；改进的 **Frank‑Wolfe**（投影免费）在强凸约束下的收敛率；硬件加速器 **Tetris** 的权重“kneading”与 SAC 计算模式。 |
| **深度学习正则化与新结构** | 11、27、28 | **Drop‑Activation** 随机去除激活函数实现隐式参数削减；基于文法的 **CNN** 解码器用于代码生成；**Tetris** 通过权重位级压缩提升推理效率。 |
| **机器学习驱动的科学/工程模拟** | 12、19、23、25、29、30 | **Seq2Seq** 预测多物理系统时序；利用 **LSTM** 与迁移学习预测 **IC** 综合流的 QoR；有机光伏结构‑性能映射的可解释 CNN；深度调制识别与对抗样本；可穿戴数据的无监督表征 **activity2vec**；化学属性预测的多表示学习 **CheMixNet**。 |
| **强化学习与决策理论** | 5、14、21 | 多臂赌博的 **partition identification** 纯探索样本复杂度；树形策略梯度在上千商品的交互推荐；自然环境基准检验 RL 的泛化。 |
| **可解释性、验证与安全** | 20、22、26 | 通过 **DFA** 抽取对循环网络的形式化验证；对“类人”学习方式的局限性分析；延迟标签的电子商务欺诈预测框架（CEI/FEI）。 |
| **数据挖掘与模式发现** | 24、7、10 | 基于 **MDD** 的约束序列模式挖掘；深度网络（CNN‑CRF、Bi‑LSTM 等）对音乐短语的分段；学习‑驱动的 **Line‑Spectra** 超分辨率估计。 |

> **科普提示**：上述方向大多围绕“**怎样让机器学习更快、更准、更公平、更安全**”。其中 **可伸缩** 与 **硬件感知** 通过算法改进或系统设计降低资源消耗；**多任务 / 多表示** 让模型在数据稀缺时仍能共享信息提升精度；**公平审计** 与 **安全验证** 则关注模型对社会与安全的潜在风险。

---

## 二、代表性工作详解（按方向分组）

### 1. 算法公平与审计  
- **Aequitas: A Bias and Fairness Audit Toolkit**【1】  
  - **核心贡献**：提供一个 **开源、易用** 的工具箱，直接嵌入机器学习工作流，支持多子群体的多种偏差与公平度量。  
  - **方法特点**：无需自行实现度量公式，用户只需提供模型预测与敏感特征，即可得到完整审计报告。  
  - **应用场景**：数据科学家、ML 研究者以及政策制定者在部署决策系统前进行公平评估。  

### 2. AI 安全与强化学习  
- **Emergence of Addictive Behaviors in Reinforcement Learning Agents**【2】  
  - 将 **wire‑heading**（自我强化）类行为类比为心理疾病，构造 Snake 游戏的 “drug seed” 环境；通过扩展 Q‑learning 的成瘾模型，给出参数条件并验证成瘾策略的出现。  
- **Tree‑structured Policy Gradient Recommendation (TPGR)**【14】  
  - 为 **上千商品的交互推荐** 引入 **层次聚类树**，将离散动作空间转化为从根到叶的路径搜索，实现高效策略梯度学习。实验表明在真实数据集上兼顾 **性能提升** 与 **计算效率**。  
- **Natural Environment Benchmarks for Reinforcement Learning**【21】  
  - 提出三类更接近真实自然环境的 RL 基准，强调 **训练/测试分离** 评估泛化；旨在推动研究者从“小游戏”转向更具挑战性的任务。  

### 3. 可伸缩的图/网络嵌入  
- **SepNE: Bringing Separability to Network Embedding**【3】  
  - 正式化 **separated matrix factorization**，提出 **SepNE** 能在 **子网络** 上独立学习嵌入，避免对无关节点的冗余计算，显著提升大规模网络的运行时间。  
- **Streaming Network Embedding through Local Actions**【16】  
  - 处理 **动态网络流入**：当新节点/边出现时，仅局部调整受影响节点的嵌入，采用在线近似求解，理论上保证期望误差界。实验显示在分类/聚类任务上几乎不损失精度。  
- **Pitfalls of Graph Neural Network Evaluation**【13】  
  - 通过对四种常用 GNN（GCN、GraphSAGE、GAT、APPNP）在不同数据划分与超参数调优下的系统实验，发现 **评估不一致** 会导致模型排名大幅波动，提示社区需要统一 **训练/验证/测试** 规范。  
- **Bandana: Using Non‑volatile Memory for Storing Deep Learning Models**【15】  
  - 针对大规模推荐系统中的 **嵌入向量** 使用 **NVM** 代替 DRAM，采用 **超图划分** 将常一起被访问的向量放在同一物理块，并通过 **小缓存模拟** 决定 DRAM 缓存大小，使有效读取带宽提升 2‑3 倍，显著降低成本。  

### 4. 多任务 / 多表示学习  
- **MT‑CGCNN**【6】  
  - 将 **Crystal Graph Convolutional Neural Network** 与 **多任务学习** 结合，统一预测 **Formation Energy、Band Gap、Fermi Energy**；在 46 774 种无机晶体上实现最高 **8%** 的误差下降，即使训练样本削减 10% 仍优于单任务 CGCNN。  
- **Convex Clustering Multi‑Task Regression Learning (CCMTL)**【8】  
  - 在 **k‑NN 图** 上加入 **凸聚类** 正则化，提出专用 **优化器**，实现 **线性** 随任务数增长的训练时间；在 23 812 任务的真实零售数据上，仅 30 s 完成训练，显著领先现有多任务基线。  
- **CheMixNet**【30】  
  - 同时输入 **SMILES 序列** 与 **分子指纹**，通过混合 **CNN/RNN** 与全连接层学习两种表示的协同特征；在 6 个化学数据集上超越仅使用单一表示的模型以及 **Chemception、MGC** 等最新方法。  

### 5. 高效数值优化与矩阵分解  
- **Dropping Symmetry for Fast Symmetric Nonnegative Matrix Factorization**【4】  
  - 将对称 NMF **重新表述为非对称 NMF**，借助已有的 **交替优化** 快速算法；理论证明解的等价性并给出 **全局收敛** 与 **次线性速率** 保证。实验验证在合成数据和图像聚类上有效。  
- **Revisiting Projection‑Free Optimization for Strongly Convex Constraint Sets**【9】  
  - 对 **Frank‑Wolfe** 在 **强凸约束** 下的变体进行细致分析，消除线搜索的情况下实现更快收敛；在 **准凸** 与 **局部 Lipschitz** 函数上亦可获得全局最优或 **O(1/t)** 的收敛速率。  
- **Tetris: Re‑architecting Convolutional Neural Network Computation for Machine Learning Accelerators**【28】  
  - 引入 **weight kneading** 消除权重中的零位（约 68.9%），并用 **split‑and‑accumulate (SAC)** 代替传统 MAC；硬件实现后在推理吞吐量提升 **1.5×**、能效提升 **5.33×**。  

### 6. 正则化与新网络结构  
- **Drop‑Activation: Implicit Parameter Reduction and Harmonic Regularization**【11】  
  – 训练时随机将激活函数置为恒等映射，测试时使用 **平均激活** 的确定性函数；理论上视为 **参数削减** 与 **隐式正则化**，实验在 CIFAR‑10/100、SVHN、EMNIST、ImageNet 上均提升分类准确率，并能与 **BatchNorm、AutoAugment** 协同。  
- **A Grammar‑Based Structural CNN Decoder for Code Generation**【27】  
  – 采用 **文法规则** 预测方式的 **结构化 CNN** 解码器，设计 **树形卷积** 与 **前序卷积** 并配合 **注意力池化**；在 HearthStone 代码生成基准上提升 **5%** 的准确率，且在语义解析任务上同样表现稳健。  

### 7. 机器学习促进科学与工程模拟  
- **Predicting the time‑evolution of multi‑physics systems with sequence‑to‑sequence models**【12】  
  – 将 **seq2seq** 用于 1D 扩散、惯性约束聚变等多物理仿真；相比传统状态转移模型，可快速逼近高成本模拟的关键输出。  
- **Performance Estimation of Synthesis Flows cross Technologies using LSTMs and Transfer Learning**【19】  
  – 用 **LSTM** 回归器预测 **QoR（延迟·面积）**，并通过在 14 nm 数据上预训练实现跨 7 nm 技术的 **迁移学习**，仅用 100 条新流数据即可保持 **≥96.3%** 的预测精度。  
- **Interpretable deep learning for guided structure‑property explorations in photovoltaics**【23】  
  – 构建 **CNN** 代理模型映射有机光伏活性层形貌到设备性能；利用该模型进行 **逆向设计**，快速寻找高效形貌。  
- **Adversarial Unsupervised Representation Learning for Activity Time‑Series**【29】  
  – 提出 **activity2vec**：结合共现、上下文以及 **对抗训练** 的三模块，学习日尺度的活动表示；在四种疾病预测任务上使用线性分类器验证，展示对 **主题不变性** 的提升。  
- **Deep Neural Networks based Modrec: Some Results with Inter‑Symbol Interference and Adversarial Examples**【25】  
  – 直接使用 **DNN** 进行调制识别，考察 **双路径信道** 对识别率的影响以及 **对抗扰动** 对模型鲁棒性的削弱。  

### 8. 强化学习与决策理论  
- **Sample complexity of partition identification using multi‑armed bandits**【5】  
  – 将 **纯探索** 视为 **分区识别**问题，给出在 **单参数指数族** 分布下的 **样本复杂度下界** 与相匹配的算法；覆盖 **最佳臂、阈值检测、半空间/凸集** 等子问题，并在金融场景中示例。  
- **Tree‑structured Policy Gradient Recommendation (TPGR)**【14】（同上）  
- **Natural Environment Benchmarks for Reinforcement Learning**【21】（同上）  

### 9. 可解释性、验证与安全  
- **Verification of Recurrent Neural Networks Through Rule Extraction**【20】  
  – 为 **RNN** 设计基于 **DFA** 的鲁棒性验证框架，首先度量字符串距离，然后抽取 DFA 作为 **oracle**；实验显示仅少数 RNN 能在 **Tomita grammar** 上保持对抗鲁棒性。  
- **Human‑like machine learning: limitations and suggestions**【22】  
  – 讨论 **大数据需求** 与 **类人监督学习** 的局限，评述非数据驱动的学习方式并提出若干改进建议。  
- **Predictive Modeling with Delayed Information: a Case Study in E‑commerce Transaction Fraud Control**【26】  
  – 针对 **标签延迟**
