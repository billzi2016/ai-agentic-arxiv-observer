# 2024-07-27 · cs.LG · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑07‑27 **cs.LG** 研究动态报告  
（共 21 篇论文，按主题归类并逐篇解读，兼顾科研前沿与面向非专业读者的科普说明）

---

## 一、热点概览

| 热点方向 | 关注核心 | 代表性论文 |
|---|---|---|
| **图神经网络（GNN）新范式** | 对抗攻击、记忆/忘记、结构异质性、域适应、过平滑等问题的系统化解决方案 | [2]、[3]、[4]、[10]、[15]、[18] |
| **联邦学习与隐私保护** | 在非 IID 环境下的模型协同、差分隐私+安全聚合、局部公平/个性化 | [6]、[11]、[13]、[18] |
| **层次化强化学习** | 像素级观测下的层次政策提升多任务泛化能力 | [1] |
| **高效微调 & 参数高效适配** | LoRA 之外的高秩适配、复数神经网络、概念学习等 | [19]、[12]、[20] |
| **基于物理/时序模型的预测** | 潜在空间迭代、结构化状态空间、异构动力系统、主动推理 | [5]、[8]、[9]、[3]、[21]、[17] |
| **综述、评测与应用驱动** | 大规模基准评测、模型解释性、犯罪预测、聚类算法系统比较 | [16]、[12]、[8] |

下面依次展开，先整体阐述每个方向的共性进展，再逐篇说明各篇论文的创新点、技术路线、实验对象及应用场景。

---

## 二、图神经网络（GNN）新范式  

### 2.1 方向共性
- **图结构的可变性**：真实网络经常出现增删节点、边的情况，传统 GNN 难以在不重新训练的前提下适应。  
- **模型的记忆–遗忘机制**：受人脑记忆系统启发，建立 *graph memory learning* 框架，以“记住新知、忘记旧知”实现持续学习。  
- **对抗鲁棒性**：现有基于 meta‑gradient 的攻击偏向训练节点，导致对未标记节点的攻击效果受限。  
- **跨域迁移**：在源图与目标图分布不同的情况下，传统的 **domain‑invariant** 方法仍受限，出现 **data‑centric** 的图域适配思路。  
- **特征平滑（over‑smoothing）**：深层 GNN 越来越倾向于产生同质化节点表征，需要根本性的聚合机制改进。

### 2.2 代表性论文

| 论文编号 | 创新方法 | 关键技术 | 实验/数据 | 主要结论 |
|---|---|---|---|---|
| **[2] Debiased Graph Poisoning Attack via Contrastive Surrogate Objective** | **Metacon**：使用 **contrastive surrogate loss** 消除 meta‑gradient 对训练节点的偏差 | 通过构造对比式 surrogate 目标，使梯度对**未标记节点**同样敏感；理论分析揭示偏差根源 | 多个标准图数据集（Cora、Citeseer、PubMed 等） | 与已有 meta‑gradient 攻击相比，攻击成功率显著提升，证明去偏对结构攻击至关重要 |
| **[3] Decomposing heterogeneous dynamical systems with graph neural networks** | 把 **异构动力系统** 视为 **图**，让 GNN 同时学习 **交互规则** 与 **潜在异质性** | 简单 GNN 结构 + latent node embeddings 表征不同组件类型；可后处理得到系统分解 | 人造粒子运动、向量场、信号网络仿真 | 成功恢复隐藏的交互方程与组件类别，展示 GNN 在科学发现中的潜力 |
| **[4] Graph Memory Learning: Imitating Lifelong Remembering and Forgetting of Brain Networks** | **BGML** 框架：**多粒度层级渐进学习** + **信息自评所有权机制** | - 通过 **feature‑graph grain learning** 捕获局部细节<br>- 采用 **hierarchical progressive learning** 实现记忆/遗忘平衡<br>- **ownership** 判断新增结构可信度 | 5 类图记忆任务（regular、memory、unlearning、data‑incremental、class‑incremental）在 Cora、PubMed、Computer 等节点分类基准上 | 在所有任务上显著优于传统增量 GNN，验证了“记忆‑遗忘”机制的有效性 |
| **[10] Alleviating Over‑Smoothing via Aggregation over Compact Manifolds** | **ACM**：用 **compact manifolds** 替代传统收缩式聚合，避免特征在深层收敛到单一点 | - 形式化 **contracted aggregation** 的数学属性<br>- 提出 **manifold‑based aggregation** 保持特征分布多样性 | 标准 GNN 基准（Cora、Reddit、ogbn‑products）以及深层 GNN (30+ 层) | 显著缓解 over‑smoothing，层数可扩展至 50+，整体性能优于 SOTA 方法 |
| **[15] Can Modifying Data Address Graph Domain Adaptation?** | **GraphAlign**：从 **数据层面** 生成 **小而可迁移的子图**，仅在该子图上做 ERM | 两条 **数据‑centric 原则**（alignment & rescaling）指导子图构造；理论上证明子图可 tighten UGDA 上界 | 多种跨域图转移任务（例如从 DBLP 到 ACM、PubMed 到 CiteSeer）| 子图占原图 0.25‑1% 时仍能超过最优基线 2.16%（相对）| 
| **[18] Friends in Unexpected Places: Enhancing Local Fairness in Federated Learning through Clustering**（虽然聚焦 FL，但采用 **基于聚类的个性化** 思路，同样适用于 **图数据的公平分配**） | 将 **公平度度量** 融入客户端聚类过程，实现 **局部公平 + 个性化** 双赢 | 在异构客户端设置下，以 **cluster‑aware fairness** 为目标进行客户端划分 | 多个 FL 基准（EMNIST, FEMNIST）| 在不额外公平约束的情况下即提升局部公平，展示聚类在多任务/多域图学习中的潜力 |

#### 小结与趋势
- **对抗与鲁棒**：从“攻击偏向训练节点”到 **contrastive surrogate**，显示了攻击目标的多样化方向；未来可能出现 **防御‑对抗对抗** 框架。
- **记忆/忘记机制**：BGML 的层级记忆机制预示着 **continual graph learning** 将从“增量学习”转向 **可控遗忘**，对大规模在线网络尤为关键。
- **结构化数据生成**：GraphAlign 通过 **数据层面的对齐与重标度** 打通了 **UGDA** 与 **少量子图** 训练的可能性，为 **图数据压缩和高效迁移** 铺路。
- **特征平滑根本解决**：ACM 通过数学上 **非收缩的聚合** 打破了深层 GNN 必然平滑的定理，有望推动 **极深 GNN**（> 100 层）在大图上的实际部署。

---

## 三、联邦学习与隐私保护的最新进展  

### 3.1 方向共性
- **非 IID 客户端**：在真实场景中，各客户端数据分布差异显著；传统 FL 难以收敛或性能下降。  
- **隐私与安全**：差分隐私 (DP) 与安全聚合 (Secure Aggregation) 需要在 **通信次数** 与 **模型实用性** 之间做权衡。  
- **个性化 vs 公平**：单一全局模型往往牺牲 **本地精度** 与 **局部公平**，于是出现 **聚类化个性化** 与 **局部公平** 的交叉研究。  

### 3.2 代表性论文

| 论文编号 | 创新方法 | 关键技术 | 实验/数据 | 主要结论 |
|---|---|---|---|---|
| **[6] A collaborative ensemble construction method for federated random forest** | **协同树生长**：所有客户端共同迭代构造每棵树，而不是独立训练 | - 只在叶结点存 **多数类标签** 以保护隐私<br>- 通过协同分裂实现 **跨客户端数据异构** 捕获 | 多个非 IID 数据集（Synthetic, FEMNIST, Adult）| 在非 IID 情况下显著提升准确率，且通信开销与传统随机森林相当 |
| **[11] Ordered Momentum for Asynchronous SGD** | **Ordered Momentum (OrMo)**：在 **ASGD** 中按迭代顺序组织梯度，再加入动量 | - 理论证明 **不依赖最大延迟** 的收敛性<br>- 支持 **常数和延迟自适应学习率** | 大规模图像分类 (ResNet‑50 on ImageNet) 与 NLP (BERT) | 与普通 ASGD 对比收敛更快，且在异构机器环境下稳健 |
| **[13] On Using Secure Aggregation in Differentially Private Federated Learning with Multiple Local Steps** | 新的 **安全聚合 + 多本地步** 分析框架 | 通过 **隐私预算分配** 与 **误差累加** 的数学上界，证明多本地步仍能保持 **样本级 DP** | FEMNIST、Shakespeare 数据集 | 在相同通信轮数下获得更高的模型精度，证明 **安全聚合** 可与 **多步本地训练** 共存 |
| **[18] Friends in Unexpected Places**（已在图方向中提及） | **聚类‑公平协同**：把公平度作为聚类目标，使同一簇内部公平且精准 | 结合 **局部公平度量** 与 **个性化模型** 的聚类分配 | 多客户端图像分类 (CIFAR‑10) 与文字数据 (Sent140) | 兼顾 **个性化** 与 **局部公平**，在不显式加入公平正则时仍提升公平性 |

#### 小结与趋势
- **协同结构学习**（如 **Collaborative Random Forest**）正从 **模型层面** 向 **训练过程协同** 迁移，提升非 IID 场景的鲁棒性。  
- **安全聚合** 与 **多步本地优化** 的结合突破了“每步一次通信” 的传统限制，为 **大规模 FL**（如移动端）提供了更佳的 **效率‑隐私平衡**。  
- **公平‑个性化交叉** 通过 **聚类** 自然实现，暗示未来的 FL 研究将更多考虑 **多目标优化**（精度、隐私、公平、通信）而非单一指标。

---

## 四、层次化强化学习：从像素到通用控制  

| 论文编号 | 创新方法 | 关键技术 | 实验/数据 | 主要结论 |
|---|---|---|---|---|
| **[1] On the benefits of pixel‑based hierarchical policies for task generalization** | **像素层级策略**：在 **像素观测** 下使用 **多层决策**（高层任务条件 → 低层动作） | - 任务条件化的层级网络<br>- 多任务机器人控制仿真（如抓取、搬运）| 通过 **Simulated multi‑task robotic control**（从像素输入） | 与平坦策略相比：① 训练任务表现提升；② 在相似未见任务上奖励/状态空间泛化更好；③ 微调新任务的样本需求显著下降。提出层级策略是 **跨任务 RL** 的关键设计。 |

#### 小结与趋势
- **层级结构** 在 **高维视觉输入** 中仍能提供显著的 **任务迁移** 利益，突破了过去“层级复杂度不值得” 的传统观念。  
- 该方向的后续可能聚焦 **层级元学习**、**层级策略的自动化分层**，以及 **真实机器人** 上的端到端部署。

---

## 五、模型微调与参数高效适配  

| 论文编号 | 创新方法 | 关键技术 | 实验/数据 | 主要结论 |
|---|---|---|---|---|
| **[19] Parameter‑Efficient Fine‑Tuning via Circular Convolution** | **C³A**：利用 **环形卷积** 实现 **高秩适配**，兼顾计算与显存效率 | - 用 **循环卷积核** 将 LoRA 的低秩矩阵映射为高秩响应<br>- 保持 **矩阵乘法一次化** | GLUE、SuperGLUE、机器翻译、视觉语言 | 在所有基准上均超越 LoRA 及其变体，且显存占用仍低于全参微调 |
| **[12] Comprehensive Survey of Complex‑Valued Neural Networks** | **全景综述**：系统梳理 **复数反向传播** 与 **复数激活函数 (CVAF)** 的最新进展 | - 复数导数、偏导、Cauchy‑Riemann 三种 BP 方案<br>- 分类 **Full‑Complex**, **Split**, **Amplitude‑Phase** 激活 | 涵盖 CVNN 在 **信号处理、无线通信、计算机视觉** 的应用 | 提出 **新一代 CVAF
