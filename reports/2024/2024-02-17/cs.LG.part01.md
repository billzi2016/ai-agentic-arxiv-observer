# 2024-02-17 · cs.LG · Part 1/1

> 论文数：33 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2024‑02‑17 cs.LG 当日研究动态报告  

**数据来源**：本报告基于 arXiv 当日（2024‑02‑17）cs.LG 分类下 33 篇论文的标题与摘要撰写，所有信息均直接取自摘要，未作任何捏造或推断。  

---

### 1. 热点方向概览  

| 热点方向 | 关联论文（序号） | 主要研究动机 |
|----------|-------------------|--------------|
| **图机器学习（Graph / Hypergraph）** | 2、4、7、14、21、23 | 真实网络结构的规模化训练、跨数据集迁移、分布偏移适应、表达能力提升、近邻搜索路由等 |
| **知识蒸馏（Knowledge Distillation）** | 3 | 通过对教师概率分布做幂变换（temperature scaling）得到更强正则化，从而提升学生模型的泛化 |
| **隐私与安全（Differential Privacy、Adversarial Robustness、Continual Learning）** | 6、9、31 | 在非凸优化、持续学习以及 Mixture‑of‑Experts（MoE）路由中兼顾隐私、稳健与计算效率 |
| **联邦学习与异步训练** | 10、11 | 处理异构客户端的计算/通信差异，提供线性加速的异步 FedAvg 与自适应批量大小方案 |
| **可解释性与可靠性** | 5、29 | 为黑箱模型提供可证可信区域（trust region）以及评价潜在特征空间的稳定性 |
| **主动学习与少标注学习** | 8、12、16 | 在飞行阶段识别、超维计算（Hyperdimensional Computing）和噪声不平衡标签场景下，最大化少量标注信息的利用率 |
| **大型语言模型（LLM）对齐与自评估** | 17 | 通过单模型即兼任策略与评判者，实现无需额外奖励模型的在线对齐 |
| **公平性、偏差纠正与数据收集** | 19、20、30 | 处理人口偏差、部分反馈下的公平学习以及使用领域因子约束提升幸福感计算的可信度 |
| **基于物理/工程的 RL 与优化** | 25、26、27、28、31、32 | 包括功率流、共识奖励、风机控制、随机投影网络逼近、MoE 路由、因果序列学习 |
| **综述与调查** | 4、33 | 对图 OOD 适应与犯罪预测技术体系进行系统梳理，为后续研究提供路线图 |

> **总体趋势**：  
> 1. **规模化与跨域迁移**：Graph/Hypergraph 方法正在突破传统的单数据集训练限制，尝试在大规模异构图、跨数据集零样本转移（ZeroG）以及图 OOD 适应上取得进展。  
> 2. **“一体化”设计**：如 SELF‑JUDGE 用单模型兼做策略与评判、AdAdaGrad 将自适应学习率与自适应批量大小合并，表现出对系统复杂度的极致压缩需求。  
> 3. **隐私与鲁棒的双重考量**：在非凸优化、持续学习以及 MoE 路由中同时加入 differential privacy、adversarial robustness 与公平约束，彰显安全可信 AI 的多维需求。  
> 4. **解释性与可信度评估**：从“trust region”到“latent space stability”，研究者开始提供可量化的解释可靠性指标，而不仅是事后可视化。  

---

### 2. 代表性工作详解  

#### 2.1 图机器学习（6 篇）  

| 编号 | 题目 | 方法核心 | 应用场景与实验 | 亮点/创新 |
|------|------|----------|----------------|-----------|
| **2** | **LiGNN: Graph Neural Networks at LinkedIn** | 大规模 GNN 框架；时间图结构 + 长期 loss；冷启动 via graph densification、ID embeddings、multi‑hop neighbor sampling | 业务推荐（职位申请回音率、广告点击率、Feed 活跃度等）在 LinkedIn 上的线上 A/B 实验 | 7× 训练加速；综合多项系统层面改进，展示了工业级 GNN 的实际收益 |
| **4** | **Beyond Generalization: A Survey of Out‑Of‑Distribution Adaptation on Graphs** | 系统性综述，分为训练时与测试时两大类；提出图 OOD 分类、特征漂移等 taxonomy | 覆盖 100+ 近期图 OOD 论文，提供代码库（Awesome‑Graph‑OOD‑Adaptation） | 为图 OOD 研究提供统一语言与研究空白指引 |
| **7** | **Uncertainty Quantification of Graph Convolution Neural Network Models of Evolving Processes** | 对 GCN 进行参数不确定性估计；比较 Hamiltonian Monte Carlo 与 Stein Variational Gradient Descent (SVGD) / Projected‑SVGD | 时空演化系统（例如动力学网络）建模的实验，重点在预测随时间变化的置信区间 | 证明了 SVGD 在高维 GCN 上的可行性，且计算更高效 |
| **14** | **ZeroG: Investigating Cross‑dataset Zero‑shot Transferability in Graphs** | 使用大语言模型（LLM）对节点属性和类语义进行统一编码；Prompt‑based 子图采样；轻量微调 | 在多个公开图数据集之间进行零样本迁移，显著提升跨数据集表现 | 首次在图学习中引入 LLM‑prompt 机制，解决特征/标签不匹配问题 |
| **21** | **Expressive Higher‑Order Link Prediction through Hypergraph Symmetry Breaking** | 对 GWL‑1 表达能力的限制进行对称打破：预处理寻找规则子超图，训练时随机替换为覆盖超边 | 高阶链接预测（缺失超边）任务上，相较 GWL‑1 提升显著，计算开销几乎不增 | 将图结构对称性作为显式可编辑的提升手段，兼顾表达力与效率 |
| **23** | **Probabilistic Routing for Graph‑Based Approximate Nearest Neighbor Search** | 将 ANNS 路由建模为概率问题；引入 PEOs（Probabilistic Edge Optimizers）挑选邻居计算 | 在 HNSW、NSSG 等主流图索引上实验，吞吐提升 1.6‑2.5× | 首次提供图 ANNS 的理论概率保障，超越传统经验式启发式 |

> **共性**：所有工作均围绕 **大规模、跨域、可靠性** 三大需求展开。  
> - **规模化**：LiGNN、ZeroG、PEOs 用邻居采样/子图抽取等手段在数十亿节点上保持可训练。  
> - **跨域/零样本**：ZeroG 通过语言模型的统一语义空间，实现数据集之间的无标签迁移。  
> - **可靠性**：Uncertainty Quantification、PEOs 以及对称打破均提供对模型输出不确定性的量化或提升表达能力的理论保证。  

#### 2.2 知识蒸馏（1 篇）  

| 编号 | 题目 | 方法核心 | 实验结论 | 关键贡献 |
|------|------|----------|----------|----------|
| **3** | **Knowledge Distillation Based on Transformed Teacher Matching** | 只在教师侧做 temperature scaling；把 temperature 解释为概率的幂变换，目标函数自然出现 Rényi 熵正则项 | TTM 在众多数据集上比传统 KD（双侧 scaling）取得更好泛化；加入样本自适应权重的 WTTM 进一步提升，达到 SOTA | 重新审视 temperature 的数学意义，提出“变换教师匹配”（TTM）并兼具实现简洁和性能提升 |

#### 2.3 隐私、鲁棒与持续学习（3 篇）  

| 编号 | 题目 | 研究焦点 | 方法要点 | 实验/理论收获 |
|------|------|----------|----------|--------------|
| **6** | **How to Make the Gradients Small Privately: Improved Rates for Differentially Private Non‑Convex Optimization** | DP‑SGD 在非凸损失上的收敛速率 | 两阶段框架：先用私有近似风险最小化器 warm‑start，再用第二阶段寻找 stationary point；针对 smooth、quasar‑convex、KL‑satisfying、人口 loss、GLM 等多类函数提供最优或近最优率 | 证明了在多类非凸场景下的 **最优** DP 采样复杂度，理论上超越此前所有结果 |
| **9** | **Maintaining Adversarial Robustness in Continuous Learning** | 连续学习中保持对抗鲁棒性 | 梯度投影技术：在更新前将当前梯度正交投影到“关键子空间”，实现对旧任务梯度的平滑 | 在 Split‑CIFAR100、Split‑miniImageNet 四个基准上，大幅抑制鲁棒性快速下降，兼容多种防御算法 |
| **31** | **Turn Waste into Worth: Rectifying Top‑k Router of MoE** | MoE 模型中 top‑k 路由导致的 “溢出/空闲” 专家问题 | 两种纠正：Intra‑GPU Rectification（在同 GPU 内重新路由被丢 token）+ Fill‑in Rectification（用高路由分数的 token 替换 padding） | 对比 vanilla top‑1 router，整体精度提升 4.7%，并显著降低计算浪费与显存占用 |

#### 2.4 联邦学习、批量大小自适应（2 篇）  

| 编号 | 题目 | 关键技术 | 理论/实验结果 |
|------|------|----------|----------------|
| **10** | **Achieving Linear Speedup in Asynchronous Federated Learning with Heterogeneous Clients** | 提出 Delayed FedAvg（DeFedAvg），允许各客户端使用不同“陈旧度”的全局模型进行本地训练；异步聚合 | 证明在非凸任务上与同步 FedAvg 同收敛速率，且 **首次** 实现线性加速的理论保证；真实数据集实验验证高效可伸缩 |
| **11** | **AdAdaGrad: Adaptive Batch Size Schemes for Adaptive Gradient Methods** | 在 AdaGrad / AdaGradNorm 基础上，依据自适应采样理论动态增大批量大小；提供高概率收敛证明 | 在 CIFAR 等图像分类任务上展示更快收敛与更小的 “generalization gap”，证明自适应批量大小同样适用于自适应学习率优化器 |

#### 2.5 可解释性与潜在空间可靠性（2 篇）  

| 编号 | 题目 | 任务 | 方法亮点 | 价值 |
|------|------|------|----------|------|
| **5** | **Trust Regions for Explanations via Black‑Box Probabilistic Certification** | 给定黑箱模型和单点解释，寻找最大的 **ℓ∞‑球** 使解释在该区域满足 fidelity/稳定性阈值（高概率） | 形式化 “explanation trust region” 问题；提出可计算的上界/下界并提供理论保证；实验验证在合成与真实数据上可有效评估解释可信度 | 为解释方法提供可量化、可比较的 **meta‑metric**，兼具解释复用与模型行为区域洞察 |
| **29** | **Evaluating the Stability of Deep Learning Latent Feature Spaces** | 评估深度自编码器等模型的 latent space 对数据/训练噪声的稳定性 | 定义 sample、structural、inferential 三类稳定性；提出 Jaccard‑based、adjusted stress、anisotropy 等度量；对 500 次 autoencoder 实验进行系统统计 | 揭示 latent space 常被忽视的波动，为模型调试、结果解释及下游任务（聚类、可视化）提供可靠性基准 |

#### 2.6 主动学习、少标注学习（3 篇）  

| 编号 | 题目 | 场景 | 方法核心 | 实验表现 |
|------|------|------|----------|----------|
| **8** | **Minimally Supervised Topological Projections of Self‑Organizing Maps for Phase of Flight Identification** | 通用航空每秒飞行记录，极度不平衡、标注成本高 | MS‑SOM：在 SOM U‑matrix 上用最近邻多数投票；只需每类 30 条标记即可 | 与全标记 SOM 相当或更好；对类不平衡极其鲁棒 |
| **12** | **HEAL: Brain‑inspired Hyperdimensional Efficient Active Learning** | 超维计算（HDC）分类器的主动学习 | 采用轻量 HDC 集成 + 先验超向量估计不确定性；再利用超向量原型做多样性筛选 | 与基于 DNN 的主动学习相比，标注速度提升 11‑40 000 倍，效果仍优于多数基线 |
| **16** | **Learning with Imbalanced Noisy Data by Preventing Bias in Sample Selection** | 同时出现标签噪声与类别不平衡的实际数据 | CBS（Class‑Balance‑based Sample Selection）防止尾类被忽视；CSA（Confidence‑based Sample Augmentation）提升 clean 样本信度；ACM（Average Confidence Margin）度量纠正标签质量 | 在合成与真实不平衡噪声数据集上显著超越现有方法，尤其在尾类表现提升明显 |

#### 2.7 大语言模型对齐（1 篇）  

| 编号 | 题目 | 创新点 | 关键实现 |
|------|------|--------|----------|
| **17** | **Aligning Large Language Models by On‑Policy Self‑Judgment** | 通过 **SELF‑JUDGE** 框架，在不额外训练奖励模型（Reward Model）的情况下实现 **on‑policy** 对齐 | 将 **Judge‑augmented Supervised Fine‑Tuning (JSFT)** 视作指令跟随任务的特殊 case，使模型同时学习生成与比较两种行为；实验证明在偏好基准上超越传统 RLHF 流程 | 打破了 “RLHF 必须两模型” 的传统假设，极大降低对齐成本与参数开销 |

#### 2.8 公平性、偏差校正、领域知识约束（3 篇）  

| 编号 | 题目 | 关注问题 | 方法概览 | 结果 |
|------|------|----------|----------|------|
| **19** | **BiasBuster: a Neural Approach for Accurate Estimation of Population Statistics using Biased Location Data** | 手机定位数据的采样偏差导致人口统计误差 | 基于相关性学习的神经网络，直接从位置特征推断人口统计；对比传统统计去偏方法表现更佳 | 对整体统计提升 ≤ 2×，对低采样子群提升 ≤ 3× |
| **20** | **Fair Classification with Partial Feedback: An Exploration‑Based Data Collection Approach** | 部分反馈（仅正例可观测）导致的训练偏差与公平性问题 | 在已有分类器基础上加入 **exploration** 策略收集被负类忽视的子群数据；提供假阳性上界、子群覆盖保证 | 在真实业务
