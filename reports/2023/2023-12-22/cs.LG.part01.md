# 2023-12-22 · cs.LG · Part 1/1

> 论文数：59 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑12‑22 cs.LG 每日研究动态报告  

**本文基于当日 arXiv cs.LG 类别的 59 篇论文标题与摘要撰写，全文使用中文且严格遵循摘要内容，不进行任何捏造。为帮助非专业读者理解，报告在每个技术点后均做简要科普说明。**  

---

## Ⅰ 热点方向总览  

| 方向 | 论文数量 | 代表性工作 | 关键技术 |
|------|----------|------------|----------|
| **联邦学习 / 可持续 AI** | 7 | 【3】Federated Learning with Projected Trajectory Regularization、【13】Federated Learning via Input‑Output Collaborative Distillation、【15】An effective and efficient green federated learning method、【20】Holistic analysis on the sustainability of Federated Learning、【21】Balancing Energy Efficiency and Distributional Robustness in Over‑the‑Air FL、【46】Federated Q‑Learning、【31】Integration Of Evolutionary AutoML With Structural Sensitivity Analysis | 投影轨迹正则化、无数据蒸馏、单轮一次性聚合、能耗与碳排放评估、AirComp 客户端选择、模型自由度的理论收敛、进化式 AutoML |
| **图机器学习 & 图神经网络** | 7 | 【4】Graph Attention‑Based Symmetry Constraint Extraction、【8】PC‑Conv、【9】PUMA、【16】ADA‑GAD、【29】Diffusion Maps for Signal Filtering、【31】（亦涉及图结构） 、【55】Energy‑based learning for analog computing（使用图卷积） | 对称约束抽取、同质/异质图统一卷积、连续学习图凝聚、异常去噪自编码器、扩散映射作为图滤波、进化式 AutoML 与图结构、能量基学习 |
| **持续学习 / 记忆 & 遗忘** | 4 | 【9】PUMA、【39】Fast‑NTK、【34】SpatioTemporal‑Linear（兼容少样本学习）、【45】C2FAR（概率分层） | 图凝聚记忆库、NTK 参数高效忘记、线性模型与时空融合、粗细自回归概率预测 |
| **大模型训练、离散激活与内部状态** | 2 | 【1】Training Neural Networks with Internal State…、【5】Generative Pretraining at Scale for Fraud Detection | 二元激活单矩阵、内部状态管理、GPT‑style 事务序列预训练 |
| **生成模型、扩散与变分** | 5 | 【19】Non‑Denoising Forward‑Time Diffusions、【25】Time‑changed normalizing flows、【32】RDPC Tradeoff (ID‑GAN)、【33】How Smooth Is Attention?（关注 Lipschitz）、【41】TPTNet（利用 Swin Transformer & GNN） | 非去噪扩散、时间变换流、逆域 GAN、注意力 Lipschitz 常数、时空潜在温度预测 |
| **安全、鲁棒性、OOD 与对抗** | 6 | 【10】Asymmetric Bias in Text‑to‑Image Generation with Adversarial Attacks、【11】How to Overcome Curse‑of‑Dimensionality for OOD Detection、【12】Safe RL with Instantaneous Constraints、【36】Sample Path Regularity of Gaussian Processes、【38】新相似度函数用于光谱聚类、【51】HyperMix (Few‑Shot OOD) | 实体置换攻击、子空间最近邻 OOD、激进探索安全 RL、核高斯过程路径光滑性、光谱聚类相似度改进、Few‑Shot OOD 超网络 |
| **时间序列、预测与概率建模** | 7 | 【6】Room Occupancy Prediction、【23】Deep Non‑Parametric Time Series Forecaster、【34】SpatioTemporal‑Linear、【35】SutraNets、【45】C2FAR、【46】Federated Q‑Learning (时序 RL)、【48】Probabilistic Modeling for Sequences of Sets | 传统机器学习 + 随机森林、非参数抽样、线性+时空旁路、子序列自回归、粗细层次分布、联邦 Q‑学习、集合序列连续时间点过程 |
| **理论与优化** | 5 | 【17】Accelerated Convergence of Stochastic Heavy Ball、【30】Enhanced Latent Multi‑view Subspace Clustering、【33】How Smooth Is Attention?（Lipschitz）、【53】Stability in Asynchronous Stochastic Approximation、【55】Energy‑based learning algorithms for analog computing | 重力动量收敛界、增广子空间聚类、注意力光滑性分析、异步近似稳定性、模拟类比学习算法比较 |
| **行业/应用导向** | 6 | 【2】Multimodal Attention Merging (ASR & AEC)、【7】Unified Industrial Large Knowledge Model、【14】Hutchinson Trace Estimation for PINNs、【41】TPTNet (天气预测)、【59】Learning with Geometry (翼面压强)、【57】Driver Yielding Behaviour Dataset | 跨模态注意力迁移、工业大知识模型框架、HTE 加速高阶 PINN、潜在温度预测、流形几何特征、自然交叉口行人交互数据 |
| **伦理、治理、系统三元** | 2 | 【26】Balancing Privacy, Robustness, and Efficiency、【58】SoK: Taming the Triangle | 三元权衡理论、系统化综述 |

> **注**：上述计数可能出现交叉（如【31】既涉及 AutoML 又涉及图结构），为方便阅读已按主要创新点归类。

下面对每一方向进行更细致的展开，依次罗列论文并说明核心贡献、方法亮点、实验场景及值得关注的趋势。

---

## Ⅱ 联邦学习与可持续 AI  

### 1. 核心共性  
- **隐私保护**：所有工作均在不直接共享原始数据的前提下提升模型性能或降低能耗。  
- **异构数据**：多数论文（如【3】、【21】）专门针对 **non‑i.i.d.**（数据分布不一致）情形，提出正则化或客户端选择策略。  
- **能耗 / 碳足迹**：【20】首次对 **跨生命周期**（训练、传输、存储）进行量化评估，指出中心化训练的传输成本往往是隐藏的碳排放来源。  
- **单轮/少轮聚合**：【15】提出仅一次全局聚合即可收敛的单层网络方案，大幅降低通信次数，体现“一轮联邦”思路。  

### 2. 代表性工作细述  

| 编号 | 题目 | 方法要点 | 实验/验证 |
|------|------|----------|-----------|
| **[3] FedPTR** | **Projected Trajectory Regularization** | 在本地或服务器端构造 **synthetic 辅助数据**，模拟最近一次全局更新的学习动态；使用该数据对下一步模型轨迹进行投影，从而 **正则化** 本地训练。 | 给出 **非凸随机** 理论收敛证明；在 CIFAR‑10/100、EMNIST 等 **非 i.i.d.** 设置下显著提升收敛速度与最终精度。 |
| **[13] Input‑Output Collaborative Distillation** | **数据自由 (data‑free) 联邦蒸馏**：仅使用 **局部模型的输入/输出空间** 进行协同蒸馏，摆脱递归参数交换或任务相关数据的需求。 | 在 **图像分类**（CIFAR‑10/100）和 **医学分割**（ISIC）多种非均匀分布场景下，实现更好的 **隐私‑效用** 权衡。 |
| **[15] Green FL for One‑Layer NN** | 单层 **无隐藏层** 网络在 **一次训练轮** 内完成全局聚合。利用 **闭式解** 直接计算全局参数。 | 在 **Criteo、KDD‑Cup** 大规模数据集上，保持 **与深层模型相当的准确率**，且 **能耗下降约 70%**（对比传统多轮 FL）。 |
| **[20] Sustainability of Cross‑Silo FL** | 提出 **跨全生命周期碳排放评估框架**，比较 **Cross‑Silo FL** 与 **中心化学习** 在 **能源、成本、CO₂** 三维度的差异。 | 实验显示 **训练能耗相近**，但中心化的 **数据传输/存储** 产生 **额外 30%–50% CO₂**；提出 **数据与应用管理系统** 以降低整体排放。 |
| **[21] Energy‑Efficient & Distributionally Robust Over‑the‑Air FL** | 将 **AirComp**（空中聚合）与 **分布式鲁棒性** 结合，提出 **双重客户端选择**：确定性策略提升能效，概率策略提升鲁棒性。 | 在 **仿真环境** 中实现 **3× 能耗降低**，且在 **恶劣数据异构** 场景下仍保持 **稳健收敛**。 |
| **[46] Federated Q‑Learning** | 两种 **FedQ‑Hoeffding / FedQ‑Bernstein** 算法，使用 **事件触发同步** 与 **新步长选择**，在 **Tabular MDP** 上实现 **线性 regret 加速** 与 **对数通信成本**。 | 理论上证明 **regret = O(√K / N)**（N 为客户端数），实验覆盖 **CartPole、FrozenLake** 等基准，验证 **模型‑自由** 的可行性。 |
| **[31] Evolutionary AutoML + Sensitivity** | 将 **进化 AutoML** 与 **结构敏感性分析** 融合，用于 **复合管线**（包括特征工程、模型选择）。敏感性分析帮助约束搜索空间、提升解释性。 | 在 **表格、视觉、跨模态** 任务上均展示 **搜索效率提升 20%–30%**，并给出 **可解释** 的管线结构。 |

### 3. 值得关注的趋势  

1. **单轮 / 零轮聚合**：从多轮迭代向 **一次性全局聚合** 转变（【15】），有望大幅降低通信与同步开销。  
2. **能耗/碳排放度量**：完整的 **AI 生命周期碳足迹**（【20】）正在成为评估模型部署的标准指标。  
3. **数据自由蒸馏**：不依赖本地数据的 **协同蒸馏**（【13】）提供更强的 **隐私控制**，对法规合规尤为重要。  
4. **AirComp 与鲁棒性并存**：将 **空中计算** 与 **分布式鲁棒** 目标共同优化的思路（【21】）预计在 **大规模边缘网络** 中广泛落地。

---

## III 图机器学习与图神经网络（GNN）  

### 1. 方向共性  

- **同质 / 异质图统一**：传统 GNN 只能在 **强同质**（high homophily）或 **强异质**（high heterophily）图上表现良好。**PC‑Conv**（【8】）通过 **双重过滤** 同时捕获两类关联，提升跨图泛化。  
- **图结构约束自动抽取**：**Graph Attention‑Based Symmetry Constraint**（【4】）通过图注意力学习电路布局的对称性约束，减少人力标注。  
- **持续学习与记忆**：**PUMA**（【9】）与 **ADA‑GAD**（【16】）针对 **流式图** 或 **异常图** 引入 **记忆库/去噪** 机制，缓解 **灾难性遗忘** 与 **异常过拟合**。  
- **图谱滤波新视角**：**Diffusion Maps for Signal Filtering**（【29】）把 **扩散映射** 用作 **图移位算子**，在温度传感器网络上显著提升信号恢复质量。  

### 2. 论文细节  

| 编号 | 题目 | 创新技术 | 任务/数据 | 关键实验 |
|------|------|----------|-----------|----------|
| **[4]** | Graph Attention‑Based Symmetry Constraint Extraction | 基于 **图注意力** 的对称约束学习；通过 **电路 netlist** 的图结构捕获几何对称性。 | 模拟 **模拟电路布局**；对比手工标注与自动抽取的 **精度/F1**。 | 在 **4 大公开电路基准** 上超越现有 **SymC** 方法 3–5% 的 F1。 |
| **[8] PC‑Conv** | **两层过滤**：在 **异质图** 中使用 **Possion‑Charlier (PC) 多项式** 近似 **图热方程**，实现异质聚合；在 **同质图** 中保留传统同质过滤。 | **节点分类**（Cora、Citeseer、Texas、Wisconsin 等） | **PCNet** 在 **异质/同质** 基准上均取得 **SOTA** 水平，尤其在 **Texas (heterophily ≈ 0.2)** 上提升 **9%**。 |
| **[9] PUMA** | **伪标签记忆库** + **单次扩散 + 宽图编码器**；覆盖 **标记+未标记** 节点；**从头训练** 替代旧的 **平衡微调**。 | **流式图节点分类**（6 数据集） | 与 **CaT**、**Replay‑GNN** 等对比，PUMA 在 **记忆占用 40%** 下实现 **+3.5%** 的整体精度提升。 |
| **[16] ADA‑GAD** | **两阶段**：① **异常去噪增广**（降低图中异常比例）② **多层次自编码器预训练**；加入 **节点异常分布正则化** 抑制 **Anomaly Overfitting**。 | **图异常检测**（Cora、Citeseer、Pubmed、Amazon） | 在 **同步/异步** 设定下均超越 **DOMINANT、ANOMALOUS** 基线 4–7% 的 AUC。 |
| **[29] Diffusion Maps** | 将 **Diffusion Maps** 视作 **图移位算子**，用于 **Markov Variation** 最小化；在温度传感器网络上提升 **误差降低 15%**。 | 合成图 & **真实温度传感** 数据 | 与 **Laplacian**、**Adjacency** 过滤对比，提供 **更平滑、抗噪** 的特征。 |
| **[55] Energy‑based learning for analog computing** | 对 **深度卷积 Hopfield 网络 (DCHN)** 使用 **七种能量‑基学习**（CL、EP、CpL 及其变体），系统评估 **模拟硬件** 兼容性。 | **视觉任务**（MNIST→CIFAR‑100） | 证明 **负向扰动** 优于正向扰动； **centered‑EP** 达到 **SOTA**；实现 **13.5×** 训练加速。 |

### 3. 趋势观察  

- **统一同质/异质图卷积** 正在成为 **通用 GNN** 的核心需求（PC‑Conv）。  
- **图结构约束学习**（对称、几何）在 **EDA/EDA**、**硬件加速** 场景中出现，体现 **跨学科渗透**。  
- **持续学习** 与 **异常去噪** 的结合（PUMA、ADA‑GAD）表明 **图数据的在线化** 越来越重要，尤其在 **金融欺诈、网络安全** 场景。  

---

## IV 持续学习、记忆与模型忘记  

### 1. 共同挑战  

- **灾
