# 2023-12-14 · cs.LG · Part 1/1

> 论文数：70 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2023‑12‑14 cs.LG 每日研究动态报告  
**统计**：本日共收录 70 篇论文，覆盖 **模型校准、图神经网络、持续学习、基础模型 (LLM / foundation model)、强化学习、生成模型、隐私与安全、硬件/系统加速、数据合成与增强、图划分/社区检测** 等多个热点方向。下面按照技术主题组织，先概览每个热点的共性趋势，再对每篇论文给出核心贡献、方法要点、实验场景以及可能的影响。

---

### 1️⃣ 模型校准与不确定性评估  
| 编号 | 论文标题 | 核心贡献 & 方法 | 任务/实验 | 亮点 |
|------|----------|----------------|-----------|------|
| 1 | **Estimating calibration error under label shift without labels** | 在 **label‑shift** 环境下仅凭 **source‑side** 有标签数据，利用 **importance re‑weighting** 对目标分布的 **Calibration Error (CE)** 进行一致且渐近无偏估计。 | 多种真实数据集、不同标签移位强度 | 首次在无目标标签的情况下给出 CE 的可解释估计，突破了传统 CE 需要目标标签的假设。 |
| 2 | **Consistent and Asymptotically Unbiased Estimation of Proper Calibration Errors** | 提出统一的 **proper calibration error** 与 **refinement** 估计框架；引入 **Kullback–Leibler calibration error**（对应交叉熵），证明 **refinement 与 f‑divergence** 的等价性，说明 **信息单调性** 不依赖于具体得分规则。 | 多模型、多数据集对比 | 强调选择后置校准方法应依据目标校准误差，而非“一刀切”。 |
| 11 | **Privacy Amplification by Iteration for ADMM with (Strongly) Convex Objective Functions** | 将 **Balle 等 2019** 的耦合框架扩展到 **梯度 ADMM**；通过自定义范数处理 **非膨胀映射**，证明 **隐私随迭代次数线性/指数放大**（对强凸函数指数增长）。 | 合成数据、凸/强凸目标函数 | 给出一种在 **分布式优化** 场景下 **迭代放大隐私** 的理论与实验支持。 |
| 61 | **Well‑calibrated Confidence Measures for Multi‑label Text Classification with a Large Number of Labels** | 通过 **Inductive Conformal Prediction (ICP)** 的 **Label Powerset (LP)** 方案，提出 **高效子集剔除** 技术，克服 **$10^{16}$** 组合空间的计算瓶颈。 | 3 语种文本数据集，BERT / word2vec 分类器 | 在保持 **严格 CP 保证** 的前提下，显著加速多标签置信度预测，可推广至大规模标签情形。 |
| 20 | **Managing the unknown: a survey on Open Set Recognition and tangential areas** | 系统化综述 **Open Set Recognition (OSR)**，并梳理其与 **continual learning、OOD 检测、novelty detection、uncertainty estimation** 的关联，指出 **评估基准、理论缺口**。 | 文献调研 | 为后续研究提供统一视角与未解决问题（如跨域 OSR、评估标准化）。 |

**趋势**：  
- **从单一指标向统一理论框架迁移**（如 proper scoring rule、Bregman 散度），强调 **一致性、无偏性**。  
- **无标签/弱监督校准** 逐渐成为实际部署的核心需求（标签迁移、跨域部署）。  
- **隐私放大与校准的交叉** 开始出现，提示在 **联邦/分布式** 场景中同步考虑两者。

---

### 2️⃣ 图神经网络（GNN）与图结构学习  
| 编号 | 论文标题 | 核心贡献 & 方法 | 实验/数据 |
|------|----------|----------------|-----------|
| 4 | **Towards Inductive Robustness: Distilling and Fostering Wave‑induced Resonance in Transductive GCNs Against Graph Adversarial Attacks** | 揭示 **GCN 信息传递 ≡ 拉普拉斯波动**，证明 **三层 MP** 产生 **节点‑边共振**，进而设计 **Graph Resonance‑fostering Network (GRN)**，实现 **归纳**（对未见节点）鲁棒性。 | 多种攻击 (Meta‑attack, Nettack) |
| 7 | **Permutation‑Invariant Graph Partitioning: How Graph Neural Networks Capture Structural Interactions?** | 将 **graph partitioning** 与 **graph isomorphism** 建立理论联系，提出 **Graph Partitioning Neural Networks (GPNNs)**，在 **expressivity 与复杂度** 上提供明确权衡。 | 多图基准 |
| 8 | **CAT: A Causally Graph Attention Network for Trimming Heterophilic Graph** | 引入 **因果效应 (Total Effect)** 估计 **Distraction Effect (DE)**，通过 **剪枝高 DE 邻居** 改善 **GAT** 在 **异质图** 上的分类。 | 7 个异质数据集 |
| 13 | **Gradient Informed Proximal Policy Optimization** | 将 **可微环境的解析梯度** 融入 **PPO**，通过 **α‑policy** 动态调节解析梯度的 **方差/偏差**，在 **函数优化、物理仿真、交通控制** 上取得优势。 | 多任务基准 |
| 19 | **Learning from Polar Representation: An Extreme‑Adaptive Model for Long‑Term Time Series Forecasting** (虽是时间序列，但使用 **极坐标学习** 捕捉极端事件，方法可迁移至 **图时间序列** 场景 |  |  |
| 27 | **Global Rewards in Multi‑Agent Deep Reinforcement Learning for Autonomous Mobility on Demand Systems** | 在 **MADRL** 中引入 **全局奖励 + 反事实基线**，显著提升 **车辆调度** 效率。 | 真实出行数据 |
| 31 | **BiPFT: Binary Pre‑trained Foundation Transformer with Low‑rank Estimation of Binarization Residual Polynomials** | 首个 **二值化** 预训练 **Transformer**，通过 **低秩残差多项式** 逼近 **自注意力**，实现 **56× 运算、28× 内存** 节省。 | GLUE、GLUE‑style 任务 |
| 32 | **EAT: Towards Long‑Tailed Out‑of‑Distribution Detection** | 通过 **多 Abstention 类** 与 **Tail‑class 镶嵌** （在 OOD 图像上叠加 tail 数据）提升 **长尾 OOD** 检测。 | CIFAR‑10‑LT、ImageNet‑LT |
| 33 | **What's Next? Predicting Hamiltonian Dynamics from Discrete Observations of a Vector Field** | 比较 **Hamiltonian‑aware** 与 **通用** 方法，展示 **Hamiltonian 信息** 能显著提升 **长时间预测** 与 **样本效率**。 | 合成物理系统 |
| 43 | **Graph Neural Networks with Diverse Spectral Filtering** | 设计 **DSF 框架**：**全局 + 局部** 两类谱滤波权重，实现 **节点特异滤波**，在 **GPR‑GNN、BernNet、JacobiConv** 上提升 **4.9%**。 | 10 个基准 |
| 44 | **On The Expressivity of Recurrent Neural Cascades** | 证明 **RNC**（无循环的递归网络）在 **正权、tanh/sgn** 激活下只能表示 **星形正则语言**，但通过 **组实现** 可覆盖 **全部正则语言**。 | 理论分析 |
| 45 | **ReCoRe: Regularized Contrastive Representation Learning of World Model** | 将 **对比学习 + 介入不变正则化** 融入 **world model**，提升 **视觉导航** 的 **样本效率** 与 **OOD 泛化**。 | iGibson、Gibson |
| 46 | **Coevolutionary Algorithm for Building Robust Decision Trees under Minimax Regret** | 采用 **coevolution** 进化 **DT** 与 **扰动特征**，支持 **minimax regret** 与 **高维噪声** 场景。 | 20 数据集 |
| 47 | **COMBHelper: A Neural Approach to Reduce Search Space for Graph Combinatorial Problems** | 使用 **GNN + KD + Boosting** 预筛选 **关键节点**，加速传统 **近似/启发式** 算法 **≥2×**。 | 多图组合优化 |
| 50 | **Split‑Ensemble: Efficient OOD‑aware Ensemble via Task and Model Splitting** | 将 **多任务划分** 视作 **相互 OOD**，在 **ResNet‑18** 上实现 **不增算力** 的 **准确率 & OOD 检测** 提升。 | CIFAR‑10/100、Tiny‑ImageNet |
| 53 | **Improved Algorithm for Deep Active Learning under Imbalance via Optimal Separation** | **DIRECT** 将不平衡分类的 **分离边界** 1‑维化，兼顾 **标签噪声**，在 **60%** 以上标注成本下降的同时保持鲁棒性。 | 多不平衡数据集 |
| 55 | **Let's do the time‑warp‑attend: Learning topological invariants of dynamical systems** | 用 **卷积注意力 + 拓扑不变量** 学习 **Hopf 分岔** 边界，可迁移到 **单细胞基因表达** 中的 **分化/增殖** 轨迹。 | 合成动力学、单细胞数据 |
| 57 | **TinyGSM: achieving >80% on GSM8k with small language models** | 通过 **12.3M** 高质量合成数学数据 (**TinyGSM**) 与 **生成‑验证双模型**，1.3B 模型突破 **80%** 门槛。 | GSM8K |
| 58 | **Helping or Herding? Reward Model Ensembles Mitigate but do not Eliminate Reward Hacking** | 发现 **reward model 结构/预训练种子** 多样性可缓解 **reward hacking**，但仍会出现 **同质错误**；提供 **定量** 与 **质性** 分析。 | 基于 Llama‑2、RLHF 流程 |
| 59 | **Random resistive memory‑based deep extreme point learning machine for unified visual processing** | **硬件‑软件协同** 设计 **DEPLM**，利用 **随机阻变存储** 实现 **多模态点云/图像/激光** 统一处理，能耗提升 **数十倍**。 | 多模态基准 |
| 60 | **Weight subcloning: direct initialization of transformers using larger pretrained ones** | **重量子克隆**：先对大模型 **神经元重要性** 排序剪枝嵌入维度，再 **块级截断** 生成小模型初始化，实现 **4×** 训练加速。 | Vision Transformer、语言模型 |
| 62 | **A Hierarchical Nearest Neighbour Approach to Contextual Bandits** | 在 **metric‑space contextual bandit** 中通过 **层级最近邻** 消除 **决策边界附近的高 regret**，保持原算法 **极低计算成本**。 | 合成 & 实际上下文数据 |
| 64 | **DSS: A Diverse Sample Selection Method to Preserve Knowledge in Class‑Incremental Learning** | **多样性约束** 的样本挑选策略，提升 **CIL** 记忆库质量，显著超越 SOTA。 | CIFAR‑100、ImageNet‑Subset |
| 65 | **RTRA: Rapid Training of Regularization‑based Approaches in Continual Learning** | 用 **自然梯度** 优化 **EWC** 正则项，大幅提升训练速度，验证于 **iFood251**。 |  |
| 66 | **Exploiting Symmetric Temporally Sparse BPTT for Efficient RNN Training** | **Delta RNN** 在 **反向传播** 中同步利用 **时间稀疏**，实现 **≈80%** 矩阵运算削减，硬件加速 **2‑10×**。 | Fluent Speech Commands |
| 67 | **Unbiasing Enhanced Sampling on a High‑dimensional Free Energy Surface with Deep Generative Model** | 用 **score‑based diffusion** 估计 **高维 CV** 分布，显著提升 **TAMD** 采样的 **无偏重构** 效率。 | 分子动力学实验 |
| 68 | **Data‑Adaptive Dimensional Analysis for Accurate Interpolation and Extrapolation in Computer Experiments** | 将 **Buckingham Pi 定理** 与 **统计 DA** 融合，自动搜索 **有效无量纲变量**，在 **外推** 上实现 **显著误差降低**。 | 多物理仿真数据 |
| 69 | **Future‑proofing geotechnics workflows: accelerating problem‑solving with large language models** | 通过 **LLM + 多模态** 辅助，完成 **地下工程** 数据分析、报告生成等任务，展示 **人‑机协同** 潜力。 | workshop 实验 |
| 70 | **Transduce: learning transduction grammars for string transformation** | 基于 **抽象转导文法** 的程序合成框架，在 **1‑2 示例** 下实现 **高成功率**，突破传统 **强归纳偏置** 需求。 | 合成字符串任务 |

（注：表格中仅列出与 GNN、图结构或相关的论文；其他方向的论文亦在后续章节详细说明。）

**共性与趋势**  
1. **解释性与因果分析**：CAT、GRN、GPNN、Successor Heads 等工作通过 **因果效应** 或 **语义解释** 来提升模型在 **异构/对抗** 环境下的鲁棒性。  
2. **高效训练与硬件协同**：MaxK‑GNN、DEPLM、Weight Subcloning、Delta RNN、GPU‑kernel（MaxK‑GNN）等展示 **算法‑系统共设计** 能把 **训练/推理** 速度提升
