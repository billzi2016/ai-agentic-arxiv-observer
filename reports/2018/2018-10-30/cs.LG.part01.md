# 2018-10-30 · cs.LG · Part 1/1

> 论文数：25 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2018‑10‑30 cs.LG 研究动态报告  
（共 25 篇论文，涵盖子集选择、变分推断、持续学习、交通场景预测、类不平衡、聚类、强化学习、注意力机制、图 / 知识图谱、模型压缩、对抗鲁棒、迁移学习等热点）

---

## 1. 本日热点方向概览  

| 方向 | 涉及论文 (编号) | 关键技术关键词 |
|------|----------------|----------------|
| **可微分组合优化 / 子集选择** | 1 | Differentiable Greedy Networks (DGN)、子模函数、梯度训练 |
| **变分推断的方差控制** | 2 | 控制变量 (control variates)、贝叶斯风险最小化、梯度方差 |
| **持续学习评估 & 基线** | 3 | Continual Learning、强基线 (Adagrad、L2 正则、rehearsal) |
| **交通场景联合预测** | 4 | Probabilistic traffic‑scene prediction、层次结构、意图‑运动分解 |
| **类不平衡 & 弱监督** | 5 | Deep over‑sampling、抽象标签、子空间软分离 |
| **聚类集成 (Ensemble Clustering)** | 6 | 随机游走、Cluster‑wise Jaccard、快速相似度传播 |
| **强化学习 – 重要性采样 / 探索** | 7、24 | Relative Importance Sampling (RIS)、Random Network Distillation (RND) |
| **序列 / 注意力模型的改进** | 8、14、17、18 | Shorten Spatial‑spectral RNN、Parallel‑GRU、MAC‑Net、Long Short‑Term Attention (LSTA)、Recurrent Attention Unit (RAU) |
| **对抗鲁棒 & 可验证鲁棒** | 9、15 | Adversary Critic (GAN‑式防御)、Interval Bound Propagation (IBP) |
| **图 / 知识图谱** | 10、23 | Deep Sequential KG (DSKG)、Data‑poisoning 对 Node2vec/DeepWalk |
| **模型压缩** | 22 | DeepTwist (权重扰动) |
| **迁移学习 & 跨域预测** | 11、20、21 | Adaptive Transfer Learning for wind power、Class‑wise Adversarial Domain Adaptation、Divergence Network |
| **医学/情感预测** | 12、25、20 | 深度特征编码情感识别、AML 预后预测 |
| **用户行为规则挖掘** | 13 | Context‑aware rule mining、手机日志 |
| **层次聚类（语音）** | 16 | 多阶段 Agglomerative Hierarchical Clustering、空间管理 |
| **其它** | — | — |

> **整体趋势**：  
> 1. **可微分组合优化** 正在突破传统离散子集选择的不可导限制，向端到端训练靠拢。  
> 2. **方差降低与高效优化**（控制变量、RIS、IBP、RND）成为提升深度学习在高方差环境（变分推断、强化学习、可验证鲁棒性）的核心手段。  
> 3. **注意力机制** 与 **序列建模** 继续渗透到多模态任务（HSI、视觉/语言问答、情感识别），强调“在记忆细胞内部加入注意”。  
> 4. **对抗安全** 与 **可验证鲁棒性** 同时受到关注：一种是用 GAN‑式 critic 学习“看不出差别”的对抗样本，另一种是利用简洁的 IBP 进行可证明的鲁棒训练。  
> 5. **迁移学习** 与 **跨域适配** 已从“权重初始化”升级为 **自适应**、**类级对抗** 的细粒度技术。  
> 6. **大规模评测基准化**（Continual‑Learning‑Benchmark）以及 **模型压缩的易用框架**（DeepTwist）展示了机器学习走向工程化、可复现的需求。

下面对每个方向进行更细致的分组、代表性工作以及各篇的独特贡献进行展开。

---

## 2. 代表性工作详解  

### 2.1 可微分组合优化：**Differentiable Greedy Networks (DGN)**  
**论文 1**  
- **问题背景**：在 FEVER 事实验证任务中，需要从若干候选句子中挑选出一组合适的证据。传统做法对每句单独打分，忽视了**集合信息**（子模函数的“信息增益”）。  
- **核心贡献**：把 **贪心子模优化** 过程“展开”成一个 **计算图**，使其参数可通过梯度下降学习。该网络保留了经典贪心算法的可解释性（每一步的选择都有明确的子模增益），又能端到端联合训练。实验显示在 **precision / recall** 上超越纯离散贪心与常规基线。  
- **意义科普**：把原本只能“硬算”一次的离散算法，转变成“软”版本，让机器能够在训练中自行学习怎样更好地挑选组合，而不是仅靠人为设定的规则。

### 2.2 变分推断的方差控制：**Large Ensembles of Control Variates**  
**论文 2**  
- **问题背景**：变分推断常用 **stochastic gradient**，但梯度噪声大导致收敛慢。**控制变量 (control variates)** 是常用的降噪手段，但过去只考虑单个或少量变量。  
- **技术路线**：系统化列举 **38 种** 已有控制变量的推导方式，提出 **贝叶斯风险最小化** 框架来衡量不同组合对收敛速率的影响，推导出一种 **极其简洁的加权组合规则**（权重比例与方差逆比成正比）。  
- **实验结果**：在若干标准变分模型上，使用 **“大规模控制变量集合”** 的组合比仅使用单一或少量控制变量时，加速收敛约 **2–4 倍**，且误差更低。  

### 2.3 持续学习评估与强基线：**Re‑evaluating Continual Learning Scenarios**  
**论文 3**  
- **背景**：持续学习（Continual Learning）中出现了众多任务划分（Task‑Incremental、Domain‑Incremental、Class‑Incremental），导致各论文难以公平比较。  
- **贡献**：**系统分类** 了全部主要场景，并在 **统一代码框架**（GitHub）下对 **强基线**（Adagrad、L2 正则、naïve rehearsal）与 **最新方法**（EWC、Progress & Compress 等）进行横向实验。  
- **核心发现**：在多数场景下，**简单基线** 已能匹配或超越复杂方法，说明当前基准仍然**偏软**。作者进一步提出 **更难的评测设置**（如更长任务序列、跨任务类别混淆）以推动真正的持续学习突破。  

### 2.4 交通场景联合预测：**Probabilistic Generic Traffic Scene Prediction**  
**论文 4**  
- **任务**：为自动驾驶车辆预测 **多个交互交通参与者** 的连续运动，并给出交互持续时间的预测。  
- **框架结构**：两层层次模型  
  1. **上层**：预测目标车辆的 **意图分布**（转向、加速等）；  
  2. **下层**：基于上层意图，使用 **条件概率模型** 同时生成周围车辆的 **连续轨迹**。  
- **创新点**：  
  - 采用 **概率场** 描述连续运动，输出 **连续而非离散轨迹**，便于后续规划直接使用。  
  - 能预测 **交互持续时间**，帮助车辆提前规划安全距离。  
- **实验**：在真实城市路口数据上验证，显著提升轨迹误差（RMSE）并在交互时长预测上取得可接受误差。

### 2.5 类不平衡与弱监督：**Weak‑supervision for Deep Representation Learning under Class Imbalance**  
**论文 5**  
- **问题**：在 **大类目**（数百甚至上千类）且分布极度不平衡的图像分类中，深度网络的特征学习容易偏向多数类。  
- **方法**：在 **Deep Over‑Sampling Framework** 基础上加入 **自动生成的抽象标签 (abstract‑labels)**，这些标签是类的高层语义（如“动物”“交通工具”），相当于 **弱标签**。  
- **机制**：抽象标签引导 **特征子空间划分**：同一抽象标签的实例被压向同一子空间，从而在 **representation space** 中形成软分离，减轻少数类的压制。  
- **结果**：在 CIFAR‑100、ImageNet‑subset 等不平衡基准上，Top‑1 精度提升 **3–7%**，特别是少数类的召回率提升更为显著。

### 2.6 集成聚类的层次相似度传播：**Enhanced Ensemble Clustering via Fast Propagation of Cluster‑wise Similarities**  
**论文 6**  
- **传统局限**：多数聚类集成方法只在 **对象层面**（pair‑wise co‑occurrence）操作，忽视 **簇层面的多尺度关系**。  
- **核心思路**：  
  1. 将 **基聚类** 看作 **图节点**，利用 **Cluster‑wise Jaccard** 计算初始边权。  
  2. 在该 **Cluster Similarity Graph** 上做 **随机游走**，通过 **传播轨迹** 产生新的 **Cluster‑wise 相似度矩阵**。  
  3. 将得到的相似度映射回 **对象层**，构造 **Enhanced Co‑Association (ECA)** 矩阵，兼顾直接与间接关系。  
- **创新点**：**快速传播**（O(N log N)）而非 O(N²)，并提出两种 **新颖共识函数**。实验在 30+ 数据集上显示 **NMI / ARI** 均优于现有方法。  

### 2.7 强化学习中的重要性采样 & 探索奖励  

#### 2.7.1 **Relative Importance Sampling for off‑Policy Actor‑Critic**（论文 7）  
- **难点**：离策略 (off‑policy) RL 中，目标策略与行为策略的分布差距导致 **高方差** 的 IS 权重。  
- **提出**：**相对重要性采样 (RIS)**，在 IS 权重上加入平滑参数 **β ∈ [0,1]**，形成 **加权混合**（目标 / 行为分布的线性组合），显著降低方差。实现 **RIS‑off‑PAC** 两个网络（actor、critic）均采用此策略。  
- **实验**：在 OpenAI Gym 多项基准及合成任务上，优势 **≥ 5 %** 或持平于最新离线方法（SQ‑learning、TD3 等），且训练更稳定。

#### 2.7.2 **Exploration by Random Network Distillation (RND)**（论文 24）  
- **背景**：深度RL 在稀疏奖励游戏（如 **Montezuma’s Revenge**）上难以探索。  
- **方法**：引入 **固定随机网络** 作为“目标”，训练另一个网络去 **拟合** 其输出。**预测误差** 作为 **探索激励**（intrinsic reward），因为对未知状态预测误差大。  
- **灵活组合**：提出 **自适应权重** 将内在奖励与外在奖励合并。  
- **成果**：在 6 款 Atari 难探索游戏上实现 **人类水平**，首次在 **不使用示例**、**不依赖环境状态信息**的情况下超过平均人类分数。

### 2.8 注意力与序列模型的融合  

| 论文 | 主要模型 | 关键创新 |
|------|----------|----------|
| 8 | **Shorten Spatial‑spectral RNN with Parallel‑GRU (St‑SS‑pGRU)** | 将 **光谱序列** 缩短（shorten）以降低 RNN 长依赖难度；并行 **GRU** 结构融合 **卷积层** 捕获空间上下文。 |
| 14 | **Compositional Attention Networks (MAC Net) for NL‑QA** | 将 **控制单元** 与 **记忆单元** 解耦，循环 **Control‑Memory** 步骤实现多跳推理；在 20 条 bAbI 任务上表现接近人类。 |
| 17 | **Long Short‑Term Attention (LSTA)** | 在 **LSTM** 单元内部加入 **注意力门**，使得记忆细胞在更新时可以聚焦关键时间步；在序列分类/语言模型上优于标准 LSTM。 |
| 18 | **Recurrent Attention Unit (RAU)** | 在 **GRU** 中加入 **attention gate**，实现对序列中“重要位置”的自适应加权；在图像分类、情感分析等多任务上均超出 GRU 基线。 |

- **共性**：所有工作都 **把注意力直接嵌入 RNN 单元内部**，而非仅在网络顶层或外部注意层，实现 **记忆与关注同步**。  
- **差异**：  
  - 8 侧重 **光谱‑空间** 结合，针对 **高光谱影像** 任务；  
  - 14 为 **多模态（视觉‑语言）** 设计的可解释推理框架；  
  - 17、18 为 **通用序列模型**，分别改进 LSTM 与 GRU，强调 **计算效率与可解释性**。  

### 2.9 对抗安全与可验证鲁棒性  

| 论文 | 方法 | 主要贡献 |
|------|------|----------|
| 9 | **Adversary Critic (GAN‑style)** | 将 **对抗攻击生成器** 视为 GAN 的生成器，**批评器** 学会区分普通与对抗样本；训练分类器时，使其对抗样本 **欺骗批评器**，实现更符合人类感知的鲁棒性。实验表明在 MNIST / CIFAR‑10 上防御效果优于传统对抗训练，并通过 MTurk 证实对抗样本对人类同样模糊。 |
| 15 | **Interval Bound Propagation (IBP)** | 通过 **区间传播** 直接对每层神经网络的输出进行上下界计算，以得到 **对抗扰动的上界**；关键在于 **损失函数设计** 与 **学习率调度** 让网络自适应使 IBP 上界紧致。结果在 MNIST、CIFAR‑10、SVHN 以及 **下采样 ImageNet** 上实现 **当前最佳可验证精度**，且训练速度快、实现简单。 |

- **趋势**：对抗防御正从 **经验式对抗训练** 向 **可解释/可验证** 方法转变；GAN‑式批评器提供 **人类感知一致性** 的评估，IBP 则提供 **数学可证** 的安全保证。

### 2.10 图 / 知识图谱方向  

|
