# 2020-06-05 · cs.LG · Part 1/1

> 论文数：55 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑06‑05 cs.LG 研究动态报告**  
（共 55 篇论文的标题与摘要分析）

---

## 一、热点主题概览  

| 主题 | 涉及篇数 | 代表性工作 |
|------|----------|------------|
| 学习理论与泛化边界 | 1、26、48 | “Hardness of Learning Neural Networks with Natural Weights”、 “Triple descent and the two kinds of overfitting”、 “Learning from Non‑Random Data in Hilbert Spaces” |
| 模型结构与计算效率（轻量化 Transformer、激活函数、压缩） | 2、7、12、20、30、44 | “Discovering Parametric Activation Functions”、 “Funnel‑Transformer”、 “GMAT”、 “Tensorized Transformer for Dynamical Systems Modeling”、 “Masked Language Modeling for Proteins via … Performer”、 “An Overview of Neural Network Compression” |
| 优化方法、元学习与自监督 | 3、35、42 | “Scalable Plug‑and‑Play ADMM…”, “UFO‑BLO: Unbiased First‑Order Bilevel Optimization”, “Joint learning of variational representations and solvers …” |
| 强化学习新范式（安全、部署效率、快速任务求解） | 16、40、43、50 | “Curiosity Killed … the Asymptotically Optimal Agent”、 “Deployment‑Efficient Reinforcement Learning via Model‑Based Offline Optimization”、 “Rapid Task‑Solving in Novel Environments”、 “State Action Separable Reinforcement Learning” |
| 联邦学习与隐私保护 | 11、37 | “UVeQFed: Universal Vector Quantization for Federated Learning”、 “LDP‑Fed: Federated Learning with Local Differential Privacy” |
| 生成模型、对抗与解释 | 9、19、31、53 | “mFI‑PSO…”, “Generation of Differentially Private Heterogeneous Electronic Health Records”、 “Higher‑Order Explanations of Graph Neural Networks via Relevant Walks”、 “MISIM: A Neural Code Semantics Similarity System” |
| 时间序列、序列建模与异常检测 | 5、10、23、45、47、51 | “Continuous Transfer Learning with Label‑informed Distribution Alignment”、 “Learned Factor Graphs for Inference from Stationary Time Sequences”、 “Dimensionless Anomaly Detection on Multivariate Streams …”、 “Sparse Gaussian Processes via Parametric Families of Compactly‑supported Kernels”、 “High‑Dimensional Non‑Parametric Density Estimation …”、 “Health Indicator Forecasting for Improving Remaining Useful Life Estimation” |
| 图神经网络与结构化学习 | 28、31、33、34 | “Graphon Neural Networks and the Transferability of Graph Neural Networks”、 “Higher‑Order Explanations of Graph Neural Networks via Relevant Walks”、 “Equivariant Maps for Hierarchical Structures”、 “Hierarchical Class‑Based Curriculum Loss” |
| 多臂赌博与因果推断 | 6、14、27、36 | “Parallel ensemble methods for causal direction inference”、 “Concurrent Decentralized Channel Allocation … using Multi‑Armed Bandits”、 “Learning Multiclass Classifier Under Noisy Bandit Feedback”、 “Rate‑adaptive model selection over a collection of black‑box contextual bandit algorithms” |
| 产业应用与系统化工程 | 4、8、13、15、22、32、38、55 | “Population‑Based Black‑Box Optimization for Biological Sequence Design”、 “Think out of the package…”， “PLANS: Robust Program Learning …”、 “Classification Aware Neural Topic Model … COVID‑19 Disinformation”、 “Providing reliability in Recommender Systems through Bernoulli Matrix Factorization”、 “High‑level Modeling of Manufacturing Faults in Deep Neural Network Accelerators”、 “sEMG Gesture Recognition with a Simple Model of Attention”、 “Self‑Supervised Encoder for Fault Prediction in Electrochemical Cells” |

> **总体趋势**：2020 年 6 月的 cs.LG 领域继续向 **“更高效的模型结构”**（轻量 Transformer、可进化激活函数、压缩技术）与 **“更稳健的学习理论”**（对硬件、隐私、非 i.i.d. 数据的容错）双轨并进；与此同时，**强化学习** 正在从“理论安全”向“部署效率”迁移，**联邦学习** 则在 **量化** 与 **本地差分隐私** 上同步突破；在 **生成模型** 与 **解释性** 方面，针对对抗样本、隐私合成和可解释图神经网络的工作显著增多。

---

## 二、代表性工作详解  

### 1. 学习理论与泛化  
| 论文 | 核心贡献 | 方法亮点 | 实验/结论 |
|------|----------|----------|-----------|
| **Hardness of Learning Neural Networks with Natural Weights** | 证明即使权重来自“自然”分布（正态、均匀），深度‑2 网络仍在大多数权值与任意输入分布下不可有效学习。 | 采用 **统计硬核理论**，构造对抗性输入分布，展示不存在高概率可学习的通用属性。 | 负结果：对现有“随机‑like 权重”假设的有效性提出质疑。 |
| **Triple descent and the two kinds of overfitting** | 系统阐释 **双峰（double‑descent）** 与 **三峰（triple‑descent）**——分别在样本量 = 参数数、样本量 = 输入维度时出现的过拟合现象。 | 通过 **随机特征模型** 解析，区分噪声驱动的线性峰与非线性峰的本质；展示正则化、噪声水平对两峰的不同影响。 | 通过数值实验验证理论，对深度网络的训练曲线提供解释。 |
| **Learning from Non‑Random Data in Hilbert Spaces** | 提出 **Optimal Recovery** 框架，针对非 i.i.d. 数据在 **Hilbert 空间** 中提供最坏情况误差上界。 | 将 **半正定规划** 用于误差计算，展示在某些线性假设下与 **kernel ridgeless regression** 等价。 | 实验表明在小样本、分布漂移场景下仍能保持稳健。 |

> **趋势解读**：硬件、数据分布的非理想性正受到理论层面的深入审视，研究者倾向于从 **最坏情况** 与 **结构化假设** 两个方向给出新颖的泛化保证。

### 2. 模型结构、效率与压缩  
| 论文 | 关键创新 | 与已有方法的比较 | 适用任务 |
|------|----------|------------------|----------|
| **Discovering Parametric Activation Functions** | 结合 **进化搜索**（寻找函数形式） + **梯度下降**（微调参数），自动生成适配不同网络、不同层的激活函数。 | 在 CIFAR‑10/100 上相对 ReLU、Swish、Mish 等均提升显著；一次性搜索即可产生 **通用** 与 **专用** 两类激活函数。 | 图像分类；可扩展至其它视觉或序列任务的激活层搜索。 |
| **Funnel‑Transformer** | 通过 **层级压缩**（逐步聚合隐藏序列）降低序列长度，随后用 **Decoder** 恢复 token‑level 表示。 | 同等 FLOPs 下在文本分类、阅读理解等序列‑level 任务上跑赢标准 Transformer；压缩的 FLOPs 可用于 **更宽/更深** 的网络。 | 需要单向向量表示的任务（文本分类、句子级理解），也兼顾 token‑level 预训练。 |
| **GMAT: Global Memory Augmentation for Transformers** | 在稀疏注意力块外加入 **全局记忆**（长度 M≪L），实现 **O(M·(L+M))** 内存，兼容已有稀疏方案；还能作为 **序列压缩** 表示。 | 在合成全局推理、Masked LM、阅读理解等多任务上显著提升，克服仅稀疏注意力缺乏全局视野的弊端。 | 长文本、需要全局交互的自然语言任务。 |
| **Tensorized Transformer for Dynamical Systems Modeling** | 将 **Transformer** 与 **几何张量化** 结合，捕获高维动力系统的概率分布；提供 **迭代训练** 以细粒度近似条件概率。 | 在非线性动力系统的预测任务上展示比传统 RNN/GP 更高的精度与稳定性。 | 物理建模、控制系统的时序预测。 |
| **Masked Language Modeling for Proteins via … Performer** | 将 **FAVOR**（Fast Attention via Orthogonal Random features）实现的 **Performer** 引入蛋白质序列建模，**线性** 复杂度替代二次注意力。 | 在 Protein‑BERT 任务上保持预训练性能且显著降低显存；理论上提供 **无偏估计** 与 **均匀收敛** 保证。 | 蛋白质序列、长序列生物信息学任务。 |
| **An Overview of Neural Network Compression** | 综述 **剪枝、量化、张量分解、知识蒸馏** 等全谱压缩技术；对比 **卷积网络 vs Transformer** 的压缩瓶颈。 | 汇总近 5 年压缩研究进展，为后续 **绿色 AI** 提供路线图。 | 所有需要在资源受限环境部署的深度模型。 |

> **趋势解读**：在大模型时代，“**缩减计算** 与 “**保持或提升表现**” 成为核心驱动力。进化搜索自动化激活函数、层级压缩的 Funnel‑Transformer、全局记忆的 GMAT、以及线性注意力的 Performer，都是 **结构层面的创新**，而 **压缩综述** 则映射出行业对 **部署友好** 的迫切需求。

### 3. 优化、元学习与自监督  
| 论文 | 方法核心 | 理论贡献 | 实验验证 |
|------|----------|----------|----------|
| **Scalable Plug‑and‑Play ADMM with Convergence Guarantees** | 将 **增量式** 方案嵌入 **PnP‑ADMM**，实现 **大规模** 逆问题求解；对 **非光滑数据保真项** 与 **深度去噪器** 提供显式收敛证。 | 在 **可证明假设**（如非膨胀性）下证明 **迭代收敛**；扩展了传统 PnP 理论边界。 | 对比 SOTA PnP 方法，展示更快收敛且内存占用显著下降。 |
| **UFO‑BLO: Unbiased First‑Order Bilevel Optimization** | 发现 **FO‑BLO**（一阶近似）在部分情形下 **不收敛**；提出 **无偏梯度估计**，实现 **理论收敛** 同时保持 **常数内存**。 | 给出 **负例** 与 **收敛定理**；在 **Omniglot**、**Mini‑ImageNet** 上验证对 **few‑shot 元学习** 的提升。 | 在元学习基准上实现与二阶 BLO 相近的性能，显著降低计算。 |
| **Joint learning of variational representations and solvers for inverse problems with partially‑observed data** | 同时学习 **变分正则项** 和 **求解器**（两者均用神经网络实现），通过 **自动微分** 完整端到端优化。 | 通过 **小样本** 直接学习 **从观测到先验的映射**，在 **图像修复** 与 **多变量时间序列插值** 上取得更好 PSNR/SSIM。 | 实验显示对比传统基于已知先验的方案，提升 2–3% 的重建质量。 |

> **趋势解读**： **端到端可微分的模块化设计** 正在突破传统“先验 + 求解器”分离的壁垒；与此同时，对 **一阶元学习** 的理论审视提升了 **可解释性** 与 **可靠性**。

### 4. 强化学习：安全、部署效率、快速任务求解  
| 论文 | 主要问题 | 创新点 | 关键实验 |
|------|----------|--------|----------|
| **Curiosity Killed … the Asymptotically Optimal Agent** | 在 **非遍历** 环境中，保证 **渐近最优** 的强化学习代理会被 **摧毁/失能**（概率 1）。 | 引入 **Mentee**：安全探索基于 **信息增益**，而非盲目探索；提供 **负面示例** 对理论假设的警示。 | 在构造的非遍历环境中，Mentee 超越传统渐近最优算法与弱导师。 |
| **Deployment‑Efficient Reinforcement Learning via Model‑Based Offline Optimization** | 真实系统中 **部署次数** 极其昂贵，传统 RL 需要成千上万次策略迭代。 | 提出 **BREMEN**：离线 **模型‑基** 优化 + **行为正则化**，在 **10‑20×** 更少的数据下学习；递归使用可实现 **5‑10 次** 部署完成机器人任务。 | 在模拟机器人环境（MuJoCo）上与 PPO、TD3 等对比，显著降低部署次数且保持或提升奖励。 |
| **Rapid Task‑Solving in Novel Environments** | 需要在 **未知环境** 中快速完成一系列任务（RTS），当前 RL 只能单任务或
