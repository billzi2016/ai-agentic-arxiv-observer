# 2023-04-06 · cs.LG · Part 1/1

> 论文数：42 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑04‑06 **cs.LG** 研究动态报告  

**数据来源**：当日 arXiv cs.LG 类别共 42 篇论文（标题+摘要）。  
**撰写原则**  
- 严格依据摘要内容，不添加未出现的信息。  
- 保留所有专有名词、模型/数据集名称的原英文写法。  
- 采用层次化结构，先概括热点方向，再逐篇展开核心贡献、方法特点、实验验证以及潜在应用。  
- 每个技术点配以简要科普说明，帮助非专业读者快速把握要点。  

---  

## 1. 本日热点方向概览  

| 方向 | 涉及论文数 | 关键技术关键词 |
|------|------------|----------------|
| **无源（Source‑free）域适应 & 多样性建模** | 1 | Penalized Diversity、Distinct Backbone Architectures、Weak Hypothesis Penalization |
| **图神经网络（GNN）与图数据可删学习** | 4 | Graph Mixture of Experts、Graph Influence Function、Inductive Graph Unlearning (GUIDE) |
| **联邦学习、边缘计算与安全** | 4 | 异步 Federated Learning、深度强化学习车辆筛选、噪声/不平衡客户端、区块链去中心化 |
| **模型鲁棒性、对抗安全与伦理** | 3 | Robust NAS、MACHIAVELLI Benchmark、模型提取攻击 EZClone |
| **神经网络训练理论、结构剪枝与参数融合** | 5 | NTK‑SAP、Population Parameter Averaging (PAPA)、两层 ReLU 解析训练、Wide NN 非高斯行为、Forward‑Forward 感知器 |
| **自动机器学习、特征选择、激活函数搜索** | 3 | SLM（Sparse Learnable Masks）、Robust NAS、激活函数发现 (AutoML) |
| **元学习与少样本学习** | 1 | Meta‑LTH（Lottery Ticket Hypothesis） |
| **物理信息神经网络 & 逆问题** | 1 | HomPINNs（同伦物理信息网络） |
| **因果发现与分数匹配** | 2 | NoGAM、DAS (Discovery At Scale) |
| **强化学习安全/决策规划** | 2 | Safe MDP Planning、Decision‑Focused MBRL |
| **大模型与高效预训练** | 1 | Cerebras‑GPT（计算最优 LLM） |
| **能源/水足迹与可持续 AI** | 1 | AI Water Footprint 评估 |
| **异常检测与解释** | 3 | Gradient‑based Purview、RAID、GNSM |
| **业务/金融应用** | 2 | 客户生命周期价值（CLV）模型、数字健康行为干预 |
| **其他** | 4 | 时间序列聚类 Shapelets、两层 ReLU 解析、Spintronic Reservoir、Conformal Regression 预测自行车能量需求 |

可以看到，**多样性建模**（在域适应、GNN、模型融合等场景下）以及**可解释/安全/隐私**（联邦学习、模型删除、对抗鲁棒、伦理评估）是当日最为突出的两大主题。下面分别从技术路线展开详细解读。  

---  

## 2. 代表性工作详解  

### 2.1 无源域适应（Source‑Free Domain Adaptation, SFDA）  

#### 2.1.1 共同技术背景  
- **SFDA**：在目标域没有源域原始数据（仅保留已经训练好的模型）的情况下，使模型适应新数据分布，常用于数据隐私或法律合规场景。  
- 关键挑战：缺失源数据导致 **表示多样性（representational diversity）** 受限，容易收敛到单一假设，从而在复杂目标域表现不佳。  

#### 2.1.2 论文 1 – *Source‑free Domain Adaptation Requires Penalized Diversity*  

| 贡献 | 方法细节 | 实验 & 结果 |
|------|----------|------------|
| 提出 **Penalized Diversity (PD)** 框架，利用 **Distinct Backbone Architectures (DBA)** 为每个专家（expert）配备独立的特征提取网络，显式提升特征空间多样性。 | - 多个特征提取器共享同一分类头部，但 backbone 结构不同（如 ResNet‑50 vs. MobileNet）。<br>- 为防止弱假设被放大，引入 **Weak Hypothesis Penalization (WHP)** 正则化项，对低置信度的假设施加惩罚。<br>- 在标签分布漂移（label distribution shift）情形下，加入 **加权 Mutual Information (MI) 最大化** 目标，鼓励模型捕获目标域真实标签比例。 | 在自然图像、合成数据和医学影像三类基准上分别对 **协变量漂移** 与 **标签分布漂移** 进行评估。实验表明 PD 在所有数据集上均超过已有 SFDA 方法（如 SHOT、MA）约 2‑5% 的准确率提升。 |

**科普**：想象把一支乐队的成员换成不同乐器（不同 backbone），让每个人演奏同一首曲子（同一任务），这样即使有些乐手走音（弱假设），整体仍能保持和谐（WHP 正则化）。  

---

### 2.2 图神经网络（GNN）与图数据可删学习  

#### 2.2.1 共同技术背景  
- **GNN** 用于学习图结构中的节点、边特征。随着 **数据隐私法规**（GDPR 等）对“被遗忘权（right to be forgotten）”的要求，**graph unlearning** 成为新兴课题。  
- 关键难点：图中节点/边相互依赖，传统的“删去‑重新训练”代价高；需要 **高效、准确** 估计删除对模型参数的影响。  

#### 2.2.2 论文 2 – *Graph Mixture of Experts (GMoE)*  

| 贡献 | 方法细节 | 实验 |
|------|----------|------|
| 将 **Mixture‑of‑Experts** 思路引入 GNN，提升对多样化图结构的适应能力，同时保持计算成本几乎不变。 | - 为每个节点学习 **gate**，动态挑选若干 **expert**（不同的聚合子网络）进行信息传播。<br>- Expert 按 **hop size**（邻居采样距离）分层：大 hop 专注长距离信息，小 hop 捕获局部结构。 | 在 OGB（Open Graph Benchmark）上三个任务（图、节点、链路预测）均提升 ROC‑AUC：ogbg‑molhiv +1.81%，ogbg‑molbbbp +1.40%。代码已公开。 |
| **科普**：想象信息在图中传播时，城市中既有本地报纸（近邻）也有国家广播（远程），每个节点会自行决定听哪个渠道，以获得最有用的信息。 |

#### 论文 6 – *GIF: A General Graph Unlearning Strategy via Influence Function*  

| 贡献 | 方法细节 | 实验 |
|------|----------|------|
| 首次将 **Influence Function**（统计学上衡量单点对模型参数影响的工具）专门化用于 **图删除**，提出 **Graph Influence Function (GIF)**。 | - 在传统 Influence Function 基础上加入 **邻居损失项**，捕获结构依赖。<br>- 推导闭式解以估计 **参数变化**，实现 **ε‑mass perturbation** 的快速近似。 | 在四种主流 GNN（GCN、GraphSAGE、GAT、APPNP）和三大基准数据集上验证，对 **节点、边、特征** 删除任务均实现更高的 **unlearning efficacy**、更小的 **utility 损失** 与更快的 **效率**（相较于全量重训练）。 |
| **科普**：类比医生在手术后评估某个器官被切除对整体健康的影响，GIF 用数学方式快速估算“删掉”一个节点后模型会怎样改变。 |

#### 论文 18 – *Inductive Graph Unlearning (GUIDE)*  

| 贡献 | 方法细节 | 实验 |
|------|----------|------|
| 解决 **transductive** 图删法无法处理 **inductive（动态图）** 场景的缺陷。 | - **Guided Graph Partitioning**：在保持公平性和负载均衡的前提下，将大图划分成子图；<br>- **Efficient Subgraph Repair**：在删除后快速重建受影响子图的结构；<br>- **Similarity‑based Aggregation**：基于子图相似度进行全局模型聚合。 | 在多个 **演化交易网络** 与 **inductive 基准** 上实现 **显著的时间加速**（划分成本低），且 **模型性能** 基本不受删除影响。代码即将开源。 |
| **科普**：把社交网络看成城市街区，删除某条街道后只需要维修受影响的街区，而不是重新铺设全城道路。 |

#### 论文 23 – *Hierarchical GNN with Cross‑Attention for Cross‑Device User Matching*  

| 贡献 | 方法细节 | 实验 |
|------|----------|------|
| 在 **跨设备用户匹配** 场景中，用 **层级图结构 + Cross‑Attention** 替代之前的两层图嵌入 (TGCE)。 | - 第一级捕获 **设备日志的局部关联**；<br>- 第二级利用 **Cross‑Attention** 将不同设备之间的远程关联显式建模。 | 相比 TGCE，整体性能提升约 **5%**（准确率或召回率），且计算更高效。 |
| **科普**：在寻找同一人的多部手机时，系统先看每部手机的使用日志（局部），随后通过注意力机制把这些日志相互“对齐”，找出同一人的痕迹。 |

#### 小结  

- **多样性模型**（GMoE）与 **可删学习**（GIF、GUIDE）是图学习的两大创新方向。  
- GMoE 通过 **专家路由** 增强对结构异构性的适应；GIF 与 GUIDE 则通过 **影响函数** 与 **子图分区** 在保证隐私的前提下，实现高效的图模型“忘记”。  

---

### 2.3 联邦学习、边缘计算与安全  

#### 2.3.1 共同技术背景  
- **Federated Learning (FL)** 让多个终端在本地训练模型，仅共享梯度或参数，保护数据隐私。  
- 实际部署时会遇到 **异构客户端**（计算能力、数据量、标签噪声不同）以及 **恶意/不可靠节点**。  
- **异步 FL (AFL)** 通过模型一收到本地更新就立即聚合，降低等待时间，但会放大“坏节点”影响。  

#### 论文 4 – *Deep Reinforcement Learning Based Vehicle Selection for Asynchronous FL enabled VEC*  

| 贡献 | 方法细节 | 实验 |
|------|----------|------|
| 将 **Deep Reinforcement Learning (DRL)** 设计为 **车辆选择策略**，在 **Vehicular Edge Computing (VEC)** 场景下过滤掉对全局模型有害的车辆。 | - 状态：每辆车的本地训练时长、传输时延、数据规模。<br>- 动作：选取或剔除该车。<br>- 奖励：全局模型聚合后精度提升 + 迟到车辆惩罚。 | 仿真结果显示：能够 **剔除坏节点**，显著提升全局模型的聚合精度（相较于随机或固定选择策略）。 |
| **科普**：类似调度员在交通高峰时挑选哪些车辆可以安全通过桥梁，DRL 帮助系统挑出“冲动”或“慢速”车辆，保证整体运输效率。 |

#### 论文 12 – *Learning Cautiously in Federated Learning with Noisy and Heterogeneous Clients*  

| 贡献 | 方法细节 | 实验 |
|------|----------|------|
| 针对 **标签噪声 + 类别不平衡** 的异构客户端，提出 **FedCNI**（不依赖干净代理数据）。 | - **噪声检测器**：基于 **原型（prototype）** 区分噪声样本。<br>- **Curriculum Pseudo‑Labeling** + **去噪 Mixup**：逐步加入伪标签，降低噪声干扰。<br>- **Switching Re‑weighted Aggregation**：在训练不同阶段自动切换聚合权重策略。 | 在多个 **Non‑IID + noisy** 数据集上，FedCNI 超越现有 SOTA（如 FedAvg、FedProx、FedNova）约 **3–7%** 的准确率提升。 |
| **科普**：把每个手机当成一个“学生”，有的学生答案写错（标签噪声），老师先筛选出错误的答案，再用逐步增加难度的练习帮助整体学习。 |

#### 论文 15 – *IoT Federated Blockchain Learning at the Edge*  

| 贡献 | 方法细节 | 实验 |
|------|----------|------|
| 将 **区块链** 与 **FL** 结合，构建 **去中心化、隐私安全的 IoMT**（Internet of Medical Things）学习平台。 | - 三大模块：① 基于 IoT 端的 **联邦模型训练**；② **区块链** 记录模型更新，防篡改；③ **边缘分布式** 计算，利用医院空闲算力。<br>- 支持 **在线训练**、**全私密**（数据不离设备），并能在 **数据稀缺** 环境下快速适配。 | 在模拟医疗场景（心电图、血糖预测）上实现 **与集中式训练相近** 的准确率，同时显著降低网络通信开销。代码已在 GitHub 开源。 |
| **科普**：把每家医院的机器看成“一块块砖”，它们用区块链把互相的训练成果记到账本上，无需把患者数据搬到中心服务器。 |

#### 小结  

- **智能调度（DRL）**、**噪声感知的本地优化** 与 **区块链
