# 2022-06-07 · cs.LG · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2022‑06‑07  cs.LG 每日研究动态报告  

**总览**：本日共收录 73 篇 cs.LG（机器学习）论文。依据摘要可将工作划分为 12 大研究方向，以下按照 **热点方向 → 代表性工作 → 具体方法亮点 → 未来趋势** 的结构进行详细解读，力求让非专业读者也能把握每篇工作的核心贡献。

---

### 1️⃣ 时序数据、序列建模与鲁棒性  

| 编号 | 论文标题 | 核心贡献 & 方法 | 任务/实验 | 亮点 |
|------|----------|----------------|-----------|------|
| **[1]** | Robust Time Series Dissimilarity Measure for Outlier Detection and Periodicity Detection | 提出 **RobustDTW**：在 DTW 基础上交替估计时间趋势（Temporal Graph Trend Filtering）并优化时间扭曲；采用多层分辨率框架实现 **O(N·log N)** 级别的加速。 | 用于 **异常序列检测** 与 **周期性发现**；在真实数据集上超越多种 DTW 变体。 | 兼顾噪声/异常鲁棒性与实时计算需求。 |
| **[9]** | Adaptive Weighted Nonnegative Matrix Factorization for Robust Feature Representation | 设计 **自适应权重** 机制：① “模糊加权” ② “熵正则加权”，在迭代更新中降低对噪声点的敏感度。 | 在噪声数据集上验证特征表达的稳健性。 | 与传统基于慢增长相似度的 Robust NMF 完全不同的加权思路，算法形式简洁。 |
| **[37]** | On the balance between the training time and interpretability of neural ODE for time series modelling | 分析 **Neural ODE** 在时间序列上的解释性与训练成本；证明其训练时间不亚于（甚至高于）传统 AR/LSTM；并给出 **线性化 + ODE 组合** 的新视角。 | 与常用自回归、LSTM 对比实验。 | 为实践中是否采用 Neural ODE 给出理论与经验准则。 |
| **[57]** | DeepCAVE: An Interactive Analysis Tool for Automated Machine Learning | 提供 **AutoML 可视化审计**（交互式图表、表格、文字报告），帮助用户理解搜索过程与异常。 | 通过对 AutoML 运行日志的可视化，演示在点击预测任务上定位异常。 | 将 AutoML 从“黑盒”转为可审计、可解释的系统。 |
| **[73]** | DeepTPI: Test Point Insertion with Deep Reinforcement Learning | 将 **图神经网络 (GNN)** 与 **Deep Q‑Learning** 结合，学习在电路图中选择插入测试点的策略，显著提升 LBIST 覆盖率。 | 基于真实电路的实验显示优于商业 DFT 工具。 | 把强化学习直接用于硬件可测性设计，展示跨域 RL 的可行性。 |

**趋势**：  
- **鲁棒度** 与 **实时性** 双向驱动新距离度量（RobustDTW、加权 NMF）。  
- 对 **解释性 vs 计算成本** 的权衡（Neural ODE）得到更系统的认识。  
- **强化学习** 正在渗透硬件设计与测试等传统工程领域，形成新的应用场景。

---

### 2️⃣ 图学习、解释与公平  

| 编号 | 论文标题 | 核心贡献 & 方法 | 任务/实验 | 亮点 |
|------|----------|----------------|-----------|------|
| **[2]** | GRETEL: A unified framework for Graph Counterfactual Explanation Evaluation | 搭建 **GRETEL**：可插拔的评估平台，统一管理真实/合成图、模型、解释方法以及评估指标，实现跨方法、跨数据的可复现对比。 | 整合多种 GCE 方法，展示对比实验。 | 促进 **Open Science** 与解释方法标准化。 |
| **[3]** | Saliency Cards: A Framework to Characterize and Compare Saliency Methods | 提出 **Saliency Cards**：对 25 篇方法、33 评估指标进行结构化文档化，归纳 **10 项属性**（方法论、敏感性、感知性），并通过 9 轮访谈验证其在科研与工业中的实用价值。 | 基于用户访谈评估卡片的可读性与选型帮助。 | 为解释方法的 **系统化选型** 提供了“说明书”。 |
| **[23]** | Fooling Explanations in Text Classifiers | 开发 **TextExplanationFooler (TEF)**：对文本输入进行不可感知的微扰，使多种解释方法（Grad‑CAM、Integrated Gradients 等）输出大幅变化、而模型预测保持不变；进一步给出 **半通用攻击**。 | 在 5 大文本分类数据集、3 种 DNN 与 3 种 Transformer 上评估。 | 揭示 **解释的脆弱性**，提示部署前必须进行鲁棒性验证。 |
| **[27]** | From Attribution Maps to Human‑Understandable Explanations through Concept Relevance Propagation | 引入 **Concept Relevance Propagation (CRP)**：在局部归因图的基础上，利用概念层级（Concept Atlases）解释“**what**”与“**where**”。 | 在图像分类、细粒度任务上展示概念组合与子空间定量分析。 | 将局部归因与全局概念桥接，提升解释的可读性。 |
| **[49]** | Improving Fairness in Graph Neural Networks via Mitigating Sensitive Attribute Leakage | 观察 **特征传播** 会泄露敏感属性，提出 **FairVGNN**：① 基于特征相关性进行 **敏感‑相关特征遮蔽**；② 对编码器权重进行自适应截断。 | 在真实图数据集上验证公平性‑效用折中。 | 把 **属性泄露机制** 明确化并用遮蔽策略缓解。 |
| **[26]** | FairVFL: A Fair Vertical Federated Learning Framework with Contrastive Adversarial Learning | 在 **Vertical Federated Learning** 场景中，先在每个平台本地学习 **去敏感** 表征，再聚合；通过 **对抗学习 + 对比学习** 去除偏差与隐私信息。 | 在三真实数据集上提升公平性且保持隐私。 | 将 **公平表示学习** 与 **联邦隐私保护** 融合。 |

**趋势**：  
- **解释方法的系统化文档（Saliency Cards）** 与 **统一评估平台（GRETEL）** 正在推动解释研究从碎片化走向可比性和可重复性。  
- **公平性** 与 **隐私** 双重约束在图模型（GNN、VFL）中日益重要，出现 **属性泄露检测 + 对抗/对比学习** 的成熟方案。  
- 对 **解释鲁棒性**（TEF）进行攻击实验，提醒社区在安全敏感场景必须同步研制防御。

---

### 3️⃣ 知识图谱嵌入（KGE）  

| 编号 | 论文标题 | 核心贡献 & 方法 | 任务/实验 | 亮点 |
|------|----------|----------------|-----------|------|
| **[4]** | Confidence‑aware Self‑Semantic Distillation on Knowledge Graph Embedding | 提出 **CSD**：在 **低维** KGE 训练过程中，利用 **自蒸馏**（从前一次迭代的嵌入中抽取软标签）并通过 **语义模块** 估计知识可信度，避免预训练 teacher 的高成本。 | 在 6 种 KGE 主干、4 数据集上验证显著提升。 | 通过 **自监督蒸馏** 提升低维 KGE 的效果，计算成本低。 |

**趋势**：自蒸馏已经从视觉迁移到 **结构化知识图谱**，未来可能出现更多 **自律式压缩** 的嵌入学习方案。

---

### 4️⃣ 网络剪枝、压缩与稀疏  

| 编号 | 论文标题 | 核心贡献 & 方法 | 任务/实验 | 亮点 |
|------|----------|----------------|-----------|------|
| **[5]** | Recall Distortion in Neural Network Pruning and the Undecayed Pruning Algorithm | 通过 **Recall Intensification Effect** 解释剪枝对 **少数类 Recall** 的放大/削弱；提出 **Undecayed Pruning** 在中等剪枝率下可产生 **去放大** 效果。 | 对多数据集、不同模型、不同剪枝率进行统计分析。 | 揭示剪枝对 **类别不平衡** 的细粒度影响。 |
| **[65]** | Neural Network Compression via Effective Filter Analysis and Hierarchical Pruning | 基于 **梯度矩阵奇异值分析** 给出 **最大压缩率上界**，随后设计 **层次化剪枝** 在不超出该上界的前提下实现极致压缩。 | 在多种 CNN 上实验，压缩率相同情况下精度最高。 | 提供 **理论上限 + 实践层次剪枝** 的完整闭环。 |
| **[45]** | On the Role of Discount Factor in Offline Reinforcement Learning | 虽主体聚焦 offline RL，但指出 **折扣因子 γ** 同时承担 **正则化** 与 **悲观** 两大功能，对 **剪枝后模型的保守性** 具有启示。 | 在 D4RL 等基准上系统实验。 | 为 **剪枝后策略保守性调参** 提供理论依据。 |

**趋势**：对 **细粒度性能失衡**（如 Recall）和 **理论压缩极限** 的关注提升，剪枝不再单纯追求 FLOPs，而是兼顾 **公平性、鲁棒性**。

---

### 5️⃣ 分布漂移、稳健学习与 OOD  

| 编号 | 论文标题 | 核心贡献 & 方法 | 任务/实验 | 亮点 |
|------|----------|----------------|-----------|------|
| **[6]** | Enhancing Distributional Stability among Sub‑populations | 引入 **Distributional Stability**（在子群体间的预测机制稳定度）概念；提出 **Stable Risk Minimization (SRM)**，在 **Y|X** 迁移下提升稳健性。 | 在真实 OOD 数据上验证效果。 | 为 **子群体层面 OOD** 提供可学习的目标函数。 |
| **[24]** | Risk Measures and Upper Probabilities: Coherence and Stratification | 将 **光谱风险度量 / Choquet 积分** 视为 **上概率** 的分层；提供理论刻画并在机器学习任务中展示 **不确定性度量** 的优势。 | 实验展示在噪声标签、分布漂移场景中的表现。 | 为 **风险感知学习** 打下新数学基础。 |
| **[20]** | Privacy Amplification via Shuffled Check‑Ins | 提出 **shuffled check‑in** 协议：客户端独立随机决定是否参与，利用 **Rènyi DP** 实现更紧的隐私放大。 | 通过数值方法评估 Gaussian 等通用机制的隐私预算。 | 将 **参与随机化** 引入分布式 DP，降低对服务器的信任需求。 |
| **[22]** | Introspective Experience Replay: Look Back When Surprised | 在 RL 中引入 **Introspective‑Experience Replay (IER)**：在 **惊讶事件** 前向回采样，基于 **逆经验回放 (RER)** 理论实现对神经网络的偏差降低。 | 在多任务 RL 基准上优于 UER、PER、HER。 | 将 **惊讶感知** 融入经验回放，提高采样效率。 |

**趋势**：对 **子群体/子任务的稳健性**（SRM、Distributional Stability）与 **隐私放大**（shuffled check‑in）交叉研究正在兴起。未来可能出现 **分布感知 + 隐私感知** 的统一框架。

---

### 6️⃣ 差分隐私、用户级与主体级保护  

| 编号 | 论文标题 | 核心贡献 & 方法 | 任务/实验 | 亮点 |
|------|----------|----------------|-----------|------|
| **[7]** | Algorithms for bounding contribution for histogram estimation under user‑level privacy | 在 **用户级 DP** 场景下，设计算法在 **有界/无界域** 给出 **贡献阈值** 的近似最优（2‑近似 / 对数近似），并分析 **剪枝偏差** 可在弱分布假设下降低。 | 在真实与合成数据上验证理论。 | 为 **异构用户贡献** 提供高效上界选择。 |
| **[39]** | Subject Membership Inference Attacks in Federated Learning | 提出两种 **黑盒** 主体级成员推断攻击（每轮模型访问/仅最终模型），在跨组织 FL 场景中实验验证攻击强度。 | 大规模合成与真实联邦配置实验；评估 DP 防御。 | 将 **隐私威胁层级** 从记录/用户提升到 **主体**，填补研究空白。 |
| **[70]** | Subject Granular Differential Privacy in Federated Learning | 设计 **LocalGroupDP** 与 **HiGradAvgDP** 两种算法，实现 **主体级 DP**（group DP）在本地 FL 的直接应用；分析 **水平组合** 导致的隐私累积。 | 在 FEMNIST、Shakespeare 上评估效能与隐私。 | 将 **主体级 DP** 与 **FL 训练** 紧耦合，提供实际可用方案。 |
| **[46]** | Group privacy for personalized federated learning | 使用 **d‑privacy (metric privacy)** 在 **个人化 FL** 中实现 **群体隐私**，兼顾 **公平性** 与 **个性化**。 | 理论证明 + 实验验证。 | 结合 **度量隐私** 与 **个性化需求**，拓展 FL 隐私边界。 |

**趋势**：从 **用户级** 向 **主体级**（跨组织、多条记录）隐私保护迁移，算法层面出现 **贡献限制、随机参与、分层 DP** 等新思路；同时对 **公平性** 与 **个性化** 的兼顾成为新需求。

---

### 7️⃣ 多臂老虎机、决策理论与新变体  

| 编号 | 论文标题 | 核心贡献 & 方法 | 任务/实验 | 亮点 |
|------|----------|----------------|-----------|------|
| **[8]** | The Survival Bandit Problem | 定义 **Survival‑MAB (S‑MAB)**：若累计奖励跌破阈值，则实验被迫中止；提出 **Pareto‑optimal** 策略，分解为 **无破产 regret** 与
