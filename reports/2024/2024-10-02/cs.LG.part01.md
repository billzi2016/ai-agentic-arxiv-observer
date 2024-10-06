# 2024-10-02 · cs.LG · Part 1/1

> 论文数：124 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑10‑02  cs.LG（机器学习）每日研究动态报告**  
（共 124 篇论文，约 10 GB 文字信息）  

---

## Ⅰ. 本日热点方向概览

| 方向 | 涉及篇数 | 代表性标题（序号） | 研究动机/关键问题 |
|------|----------|-------------------|-------------------|
| **① 基于大语言模型（LLM）提升物理/偏微分方程（PDE）求解** | 4 | 1、4、23、24、69、101 | 传统数值求解成本高、对网格/边界条件依赖强；利用 LLM 的文本理解或扩散模型的生成能力，实现 **“文字→物理”** 或 **“潜在扩散→PDE”** 的端到端模拟。 |
| **② 公平性与偏见缓解** | 7 | 2、12、14、21、30、31、110 | 在监督学习、联邦学习、类增量学习、数据生成等场景下，探讨 **标签/子群偏差**、**交叉属性（intersectionality）** 与 **算法投毒** 的影响，并提出新型数据增强、约束优化或去偏算法。 |
| **③ 图神经网络（GNN）与几何/拓扑学习** | 6 | 3、18、25、36、62、76 | 从 **Ollivier‑Ricci 曲率**、**WL色彩细化**、**高阶表达能力**、**可解释图嵌入** 等角度提升 **近邻图、动态图、超图** 的结构捕获与可解释性。 |
| **④ 强化学习（RL）安全、约束与策略优化** | 6 | 7、10、19、54、59、68 | 关注 **状态约束满足的高概率保证**、**能量基策略采样**、**离线价值学习的双射**、**信用分配（credit‑assignment）** 与 **内在动机奖励**。 |
| **⑤ 大模型训练/微调新范式** | 8 | 13、15、16、38、48、51、86、112 | 包括 **策略镜像下降+双重逼近**、**机器遗忘（unlearning）基准**、**稀疏自编码器揭示TD学习**、**全编码器次标记预测（ENTP）**、**全秩低秩训练（Fira）**、**参数感知微调（PEANuT）**、以及 **自我文本识别** 的行为机制。 |
| **⑥ 联邦/分布式学习的理论与系统** | 5 | 9、26、37、91、103 | 探索 **客户端参与相关性**、**概念漂移自适应**、**低秩适配的梯度聚合**、**NTK 在去中心化 FL 中的加速**、**归一化‑自由特征再标定** 等。 |
| **⑦ 生成模型的可靠性与评估** | 5 | 20、57、70、87、124 | OOD 检测与 **典型性估计**、**顺序保守预测（conformal）**、**数学推理奖励模型稳健性**、**预测集对公平性影响**、**生成式奖励模型（GenRM）** 的新方法。 |
| **其余方向**：元学习（38、56）、自监督（32、57）、语言模型解释（43、44、90）、多模态绑定（120）等，均出现若干篇论文，体现本领域的多样化研究趋势。  

---

## Ⅱ. 代表性工作细分解读

> 为避免遗漏，以下按照上述热点方向分块，每篇论文均列出 **核心贡献、方法特点、实验任务/数据集、主要结论**。若同一方向有多篇论文，先给出共性概括，再分别指出差异与亮点。

### 1. LLM 与 PDE‑模拟（序号 1、4、23、24、69、101）

| 序号 | 题目 | 核心贡献 |
|------|------|----------|
| 1 | **Explain Like I'm Five: Using LLMs to Improve PDE Surrogate Models with Text** | - 将 **预训练 LLM（FactFormer 为 backbone）** 与数值信息多模态融合；<br> - 通过 **句子/词向量、标准 tokenizer** 三种文本编码方式，实验 2D 热传导、Burgers、Navier‑Stokes、浅水波四大 PDE 数据集。<br> - 结果显示，仅凭 **初始条件** 与 **文本描述的边界/方程信息**，即可显著提升预测精度。 |
| 4 | **Text2PDE: Latent Diffusion Models for Accessible Physics Simulation** | - 引入 **mesh auto‑encoder** 压缩任意离散网格；<br> - 使用 **潜在扩散模型（latent diffusion）** 直接生成全时空解，避免自回归误差累积；<br> - **文本条件**（text prompt）让语言成为紧凑、可解释的物理控制信号，模型规模可扩展至 ~3 B 参数，实验在均匀/结构化网格上匹配或超越现有神经 PDE 求解器。 |
| 23 | **PhyMPGN: Physics‑encoded Message Passing Graph Network for spatiotemporal PDE systems** | - 将 **GNN** 嵌入 **数值积分器**，针对 **不规则网格** 与 **少量训练数据**；<br> - 设计 **可学习的 Laplace‑Block**（离散 Laplace‑Beltrami）以及 **边界填充**；<br> - 在多套 PDE（扩散、波动等）上实现 SOTA，特别是对 **粗糙非结构化网格** 的鲁棒性。 |
| 24 | **FlashMask: Efficient and Rich Mask Extension of FlashAttention**（虽然主旨是改进注意力掩码，但实现了对 **长序列 PDE 文本** 的高效处理） | - 将 **列稀疏 mask 表示** 线性化内存（O(N)），显著提升长序列（最高 128K token）下的 **FlashAttention** 效率。<br> - 在 **SFT、LoRA、DPO、RM** 等微调任务中提升 1.65‑3.22×吞吐。 |
| 69 | **Leray‑Schauder Mappings for Operator Learning** | - 提出 **Leray‑Schauder 映射** 进行 Banach 空间间的算子学习，理论证明 **通用逼近性**；<br> - 在两大 benchmark 上表现与最先进模型相当，暗示此框架可直接迁移到 PDE‑控制或 **高维算子** 场景。 |
| 101 | **Deep Learning Alternatives of the Kolmogorov Superposition Theorem**（ActNet 在 PINN 中的优势） | - 设计 **ActNet**（基于 KST），在 **Physics‑Informed Neural Networks**（PINN）上对 **低维 PDE** 的求解显著优于 KAN 与传统 MLP，展示了 **函数分解理论** 在物理模拟中的实际价值。 |

**共性概括**：  
- **文本/语言作为物理先验** 已从“嵌入式描述”（1）发展到“全局控制信号”（4），并通过 **扩散或 GNN** 实现 **高效、网格无关** 的时空解生成。  
- **模型规模与可解释性**：从 **数十亿参数的潜在扩散**（4）到 **轻量图网络**（23）形成两条技术路线，满足不同算力与数据稀缺需求。  
- **实验覆盖**：均使用 **公开 PDE 基准**（Navier‑Stokes、Burgers 等）和 **自建网格**，并对 **初始条件、边界条件、物理方程描述** 的文本化处理进行系统对比。

### 2. 公平性、偏差与伦理（序号 2、12、14、21、30、31、110）

| 序号 | 标题 | 关键贡献 |
|------|------|----------|
| 2 | **ProxiMix: Enhancing Fairness with Proximity Samples in Subgroups** | - 将 **线性 Mixup** 与 **新提出的 ProxiMix** 结合，使 **增强样本的标签** 同时保留 **pairwise 与 proximity 关系**；<br> - 在 3 个数据集、3 种模型上验证，同步提升 **预测公平性** 与 **可求逆性（recourse）**。 |
| 12 | **See Me and Believe Me: Causality and Intersectionality in Testimonial Injustice in Healthcare** | - 使用 **FCI（因果发现）** 对医学笔记中的不公词汇进行因果结构构建；<br> - 揭示 **年龄/性别/种族** 等交叉属性如何相互放大 **testimonial injustice**，为公平诊疗提供因果解释路径。 |
| 14 | **HelpSteer2‑Preference: Complementing Ratings with Preferences** | - 公开 **preference** 注解（Bradley‑Terry）以补足已有 **rating（回归）** 数据；<br> - 首次在匹配数据量下对 **Bradley‑Terry 与 Regression** 两类奖励模型进行 **Head‑to‑Head** 对比；<br> - 提出 **混合奖励模型**，在 RewardBench 与 Arena Hard 上分别取得 **94.1 / 85.0** 的榜首成绩。 |
| 21 | **Fair Class‑Incremental Learning using Sample Weighting** | - 分析 **梯度方向冲突** 在 **类增量学习** 中导致敏感子群“灾难性遗忘”；<br> - 通过 **Fairness‑aware Sample Weighting (FSW)** 调整当前任务样本权重，使梯度方向趋向子群方向。实验表明 **准确率‑公平性** 权衡显著改善。 |
| 30 | **Fair4Free: Generating High‑fidelity Fair Synthetic Samples using Data‑Free Distillation** | - **数据自由蒸馏**：教师模型学习 **公平表征**，学生在 **无原始数据** 环境下蒸馏；<br> - 合成的公平样本在 **公平性、效用、质量** 三个指标上均领先 SOTA 5‑12%。 |
| 31 | **Scalable Reinforcement Learning‑based Neural Architecture Search** | - 采用 **RL 代理搜索** 代替单一最优架构输出，验证 **大规模搜索空间** 的可扩展性；<br> - 发现对 **超参数变化** 敏感度较低，但仍需改进鲁棒性。 |
| 110 | **EAB‑FL: Exacerbating Algorithmic Bias through Model Poisoning Attacks in Federated Learning** | - 提出 **EAB‑FL** 攻击，利用 **模型投毒** 增强 **组不公平** 同时保持整体准确率；<br> - 在 3 个数据集上对 **Fairness‑optimized FL** 与 **Secure Aggregation** 均表现出强攻击力。 |

**共性概括**：  
- **多模态公平**：从 **样本层面**（ProxiMix、FSW）到 **模型层面**（HelpSteer2‑Preference、Fair4Free）再到 **系统层面**（EAB‑FL），体现了 **公平性已渗透到数据、模型、系统三层**。  
- **因果分析**（12）为公平性提供 **可解释结构**，与传统统计度量形成互补。  
- **技术创新点**：**近邻/距离感知的 Mixup**、**基于偏好/评分混合的奖励模型**、**数据自由蒸馏** 以及 **对抗性公平投毒**，均在实验上展示了对 **公平度量** 的显著提升或恶化（攻击）。

### 3. 图神经网络、几何/拓扑学习（序号 3、18、25、36、62、76）

| 序号 | 标题 | 贡献要点 |
|------|------|----------|
| 3 | **Recovering Manifold Structure Using Ollivier‑Ricci Curvature** | - **ORC‑ManL** 通过 **Ollivier‑Ricci 曲率** 判断最近邻图中的 “shortcut” 边并进行剪枝；<br> - 在 **流形学习、持久同调、维度估计、单细胞 RNA‑seq 聚类** 上均显著提升。 |
| 18 | **How Hard Is It for Message‑Passing GNNs to Simulate One Weisfeiler‑Lehman Color‑Refinement Step?** | - 给出 **MP‑GNN** 实现 **WL‑color refinement** 的 **层数/消息大小/随机位数** 的下界/上界；<br> - 证明 **oblivious**（参数固定）网络在 **小消息** 与 **浅层** 情况下无法完美模拟；<br> - 但 **随机性 + 大颜色集** 可大幅降低成本。 |
| 25 | **Towards Dynamic Graph Neural Networks with Provably High‑Order Expressive Power** | - 定义 **k‑DW​L**（高阶动态 WL 测试）衡量 DyGNN 表达力，证明现有 DyGNN 只达 **1‑DW​L**；<br> - 提出 **HopeDGN**（聚合中心节点对的历史交互）实现 **2‑DW​L** 表达力，Transformer‑实现版本实验提升 **3.12%**。 |
| 36 | **Verbalized Graph Representation Learning** | - 完全利用 **LLM** 生成 **文本化** 的图结构描述，取代连续向量空间；<br> - 通过 **text‑only** 参数空间实现 **全流程可解释**，在 TAG（文本属性图）上达到竞争性能。 |
| 62 | **Uncertainty Quantification with Bayesian Higher Order ReLU KANs** | - 在 **Higher‑Order KAN** 上加入 **贝叶斯推理**，实现 **epistemic / aleatoric** 双重不确定度估计；<br> - 通过 **闭式后验**（Laplace approx）在 **一维函数** 与 **随机 PDE** 上验证。 |
| 76 | **TopER: Topological Embeddings in Graph Representation Learning** | - 将 **Persistent Homology** 的 **Evolution Rate** 直接转化为 **低维**（2‑3 维）嵌入；<br> - 在 **分子、社交、生态** 图任务中保持 SOTA，同时提供 **可视化解释**。 |

**共性概括**：  
- **从几何/拓扑到可解释**：**Ollivier‑Ricci 曲率**（3）和 **Persistent Homology/TopER**（76）把 **连续几何信息** 融入离散图；而 **Verbalized Graph**（36）则把 **语言解释** 直接绑定到图结构，实现“全解释”。  
- **表达能力理论化**：**MP‑GNN vs WL**（18）和 **DyGNN 高阶表达**（25）提供了 **层数、消息宽度、随机位数** 的严谨界限，帮助设计 **更强的 GNN 架构**。  

### 4. 强化学习安全、约束与策略（序号 7、10、19、54、59、68）

| 序号 | 题目 | 核心创新 |
|------|------|----------|
| 7 | **Stochastic Gradient Descent with Adaptive Data** | - 引入 **policy‑induced data mixing time** 概念，给出 **非 i.i.d.** 数据流下 SGD 的收敛条件；<br> - 用 **Lyapunov** 分析对 **排队/库存管理** 等 OR 场景进行收敛速率证明，亦适用于 **actor‑critic** 的样本复杂度分析。 |
| 10 | **Absolute State‑wise Constrained Policy Optimization (ASCPO)** | - 在 **模型自由** 环境下实现 **高概率** 的 **状态约束** 满足；<br> - 通过 **概率上界** 与 **置信区间** 约束，对 **机器人 locomotion** 多任务实验显示显著优势。 |
| 19 | **Sampling from Energy‑based Policies using Diffusion** | - 将 **负 Q‑函数** 视为能量函数，提出
