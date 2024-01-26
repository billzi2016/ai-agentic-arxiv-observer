# 2024-01-22 · cs.LG · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑01‑22 cs.LG 研究动态报告  

**总览**  
本日 cs.LG 类别共收录 48 篇论文，涵盖 **联邦学习 / 隐私保护、图神经网络、连续学习、模型压缩与鲁棒性、可解释性、异常检测、跨模态评估** 以及 **医疗、材料、交通、调度等行业应用** 等多个热点。下面按照研究主题进行归类，先概览共性趋势，再逐篇给出核心贡献、方法亮点与实验侧重点，帮助非专业读者快速把握当日的科研前沿。

---

## 1. 联邦学习与隐私保护  
### 1.1 共同挑战  
- **资源受限**（计算、内存、通信）在边缘设备上普遍存在。  
- **拓扑异构**：各客户端子图结构差异导致传统同构假设失效。  
- **数据隐私**：跨机构协作必须避免原始数据泄露。  
- **模型聚合效率**：在异构或“懒惰”客户端上保留收敛速度是关键。

### 1.2 代表性工作  

| 编号 | 论文标题 | 核心贡献与创新 | 任务/实验 |
|------|----------|----------------|-----------|
| **1** | **Resource‑efficient Layer‑wise Federated Self‑supervised Learning** | 提出 **LW‑FedSSL**：分层训练使每次只激活模型的单层，显著降低 **GFLOPs、内存、通信**（分别 4.20×、3.34×、5.07×）。同时给出 **Prog‑FedSSL** 进阶方案，适用于资源略宽松的场景。 | 多模型 (ViT、ResNet) 在 CIFAR‑10 / ImageNet‑sub 任务的对标实验。 |
| **12** | **Attention on Personalized Clinical Decision Support System: Federated Learning Approach** | 将 **Seq2Seq + Attention** 融入 **FL** 框架，实现“患者隐私安全+可演化” 的临床决策支持。支持跨医院增量学习，无需中心化数据。 | MIMIC‑III 真实临床记录的预测实验，展示比单机模型更高的准确率。 |
| **13** | **AdaFGL: A New Paradigm for Federated Node Classification with Topology Heterogeneity** | 引入 **结构 Non‑iid split** 概念，提出两阶段 **AdaFGL**：①全局知识提取 ②本地子图个性化微调。对 **同质** 与 **异质** 拓扑均显著提升（+3.24% / +5.57%）。 | 12 公开图基准（Cora, Pubmed, ogbn‑arxiv 等）采用社区划分和结构异构划分评估。 |
| **14** | **FedGTA: Topology‑aware Averaging for Federated Graph Learning** | 设计 **拓扑感知局部平滑置信度** 与 **混合邻居特征** 融合的聚合规则，兼顾 **可扩展性**（在 ogbn‑papers100M 上成功跑通）。 | 12 大规模子图数据集（Louvain、Metis 划分）实验，显示比 FedAvg、FedProx 速度提升 30% 以上。 |
| **20** | **Privacy‑Preserving Data Fusion for Traffic State Estimation: A Vertical Federated Learning Approach** | 首次在 **垂直 FL** 设定下结合 **Physics‑Informed** 损失（FedTSE‑PI），实现多方（市政、移动运营商）协同 **TSE**，且不泄露原始流量数据。 | 实验使用北京、上海真实道路传感数据，准确率与全局 Oracle 差距 < 2%。 |
| **34** | **TurboSVM‑FL: Boosting Federated Learning through SVM Aggregation for Lazy Clients** | 在客户端仅跑几轮本地训练的 **lazy** 场景，引入 **SVM‑based选择性聚合 + max‑margin 正则**，显著加速收敛且不增加客户端负担。 | FEMNIST、CelebA、Shakespeare 三套非 i.i.d. 数据，收敛轮数下降 40%+，精度提升 1‑2%。 |
| **45** | **Efficient Collaborations through Weight‑Driven Coalition Dynamics in Federated Learning Systems** | 用 **模型权重欧氏距离** 形成 **coalition**，并通过 **barycenter** 聚合，提升同质/异质数据分布下的通信效率与收敛速度。 | IoT 仿真 (1000 设备) 对比 FedAvg，通信量下降 35%，准确率提升 2.1%。 |

### 1.3 趋势解读  
- **层级/渐进训练**（LW‑FedSSL、Prog‑FedSSL）正成为解决边缘资源瓶颈的主流思路。  
- **拓扑感知与结构异构** 的研究（AdaFGL、FedGTA）凸显了 FGL 必须突破传统同构图假设，未来可能出现统一的“结构‑非 i.i.d.” 标准划分。  
- **垂直 FL + 物理模型**（FedTSE‑PI）展示了跨域数据融合的可行路径，预示着 **AI‑for‑Physics** 在隐私敏感行业的快速落地。  
- **轻量聚合策略**（TurboSVM‑FL、Weight‑Driven Coalitions）表明在资源极端受限的场景，聚合算法本身的“智慧”往往比改进客户端模型更具性价比。

---

## 2. 自监督、对比学习与自标签生成  

| 编号 | 论文标题 | 关键点 |
|------|----------|--------|
| **1** | **Resource‑efficient Layer‑wise Federated Self‑supervised Learning** | 将 **SSL** 与 **FL** 结合，层级方式降低资源消耗。 |
| **2** | **Next Visit Diagnosis Prediction via Medical Code‑Centric Multimodal Contrastive EHR Modelling with Hierarchical Regularisation** | **NECHO**：以 **medical code** 为核心，采 **双模态对比学习**（代码‑临床笔记），并利用 **医学本体层级正则** 捕获层次结构。实验在 **MIMIC‑III** 上显著提升预测准确率。 |
| **22** | **Self‑Labeling the Job Shop Scheduling Problem** | **SLIM**：利用 **Pointer Network** 生成多解，选取目标函数最优者作伪标签进行自监督迭代。JSP、TSP 上超越传统启发式与最新学习模型。 |
| **5** | **P2DT: Mitigating Forgetting in task‑incremental Learning with progressive prompt Decision Transformer** | 在 **Decision Transformer** 基础上 **逐步追加 decision token**，实现任务‑增量强化学习的防忘记。 |
| **6** | **INCPrompt: Task‑Aware incremental Prompting for Rehearsal‑Free Class‑incremental Learning** | **任务感知 Prompt** + **自适应 key‑learner**，在不使用 rehearsal 的前提下完成类增量学习。 |

### 2.1 趋势  
- **对比学习围绕关键实体**（如 medical code）正逐渐替代传统的全局对比，提升了 **异构数据** 的利用效率。  
- **自标签循环** 已从视觉迁移到 **组合优化**（SLIM），表明 **生成式模型 + 伪标签** 能在缺乏标注的离散问题上发挥价值。  
- **Prompt‑based 增量学习**（P2DT、INCPrompt）显示出在 **大模型** 环境下避免灾难性遗忘的潜力，尤其适用于 **连续决策** 与 **类别增量** 场景。

---

## 3. 图神经网络（GNN）与图数据处理的前沿  
### 3.1 综述与评测  
| 编号 | 论文标题 | 精要 |
|------|----------|------|
| **10** | **Graph Condensation: A Survey** | 对 **GC**（图压缩）进行系统划分：**有效性、泛化、效率、公平、鲁棒性** 五大评价维度，并提供 **开源库**（GitHub）。 |
| **15** | **Towards Effective and General Graph Unlearning via Mutual Evolution** | **MEGU**：通过 **预测‑与‑删除能力共同进化**，在 **节点 / 边 / 特征** 级别实现高效图 **unlearning**（训练时间省 159.8×）。 |
| **13**, **14** 已在 **联邦学习** 部分详细讨论（拓扑异构）。 |
| **16** | **ADA‑GNN: Atom‑Distance‑Angle Graph Neural Network for Crystal Material Property Prediction** | 引入 **双尺度邻居划分**（远程距离 + 近邻角度），实现 **属性与结构分离处理**，在两大材料基准上创 **SOTA**。 |
| **17** | **LightDiC: A Simple yet Effective Approach for Large‑scale Digraph Representation Learning** | 基于 **磁拉普拉斯** 的 **离线预处理**，实现 **大规模有向图**（ogbn‑papers100M）上 **低参数、快训练** 的 DiGNN。 |
| **21** | **Learning to Approximate Adaptive Kernel Convolution on Graphs** | **自适应扩散核**，通过闭式导数学习每个节点的 **卷积尺度**，解决 GNN **过平滑** 问题，且在 **Alzheimer 脑网络** 上展示医学意义。 |
| **33** | **Tensor‑view Topological Graph Neural Network** | 融合 **persistent homology** 与 **tensor 变换**，设计 **TTL** 层并给出 **误差上界**，在 20+ 基准上领先 20%+。 |
| **34**（TurboSVM‑FL）虽主要是 FL，但使用 **SVM** 作为 **类嵌入** 聚合，对 **图分类** 场景同样适用。 |
| **29** | **Scaling Face Interaction Graph Networks to Real World Scenes** | 通过 **内存高效图模拟** + **NeRF‑based 感知接口** 将 **合成学习的图模拟** 迁移到真实场景，解决 **感知‑到‑图** 的跨域难题。 |

### 3.2 共性技术趋势  
1. **图压缩/凝聚**（GC）与 **高效图学习**（LightDiC、Tensor‑view GNN）正同步推进，目标是 **在保持表达力的同时降低存储/计算**。  
2. **结构‑感知的自适应卷积**（Adaptive Kernel, Dual‑scale ADA‑GNN）在 **防止过平滑** 与 **捕获长程依赖** 方面表现突出。  
3. **图 Unlearning**（MEGU）响应 GDPR 等隐私法规，提供 **快速删除** 能力，已从 **对抗训练** 转向 **双目标协同进化**。  
4. **有向图的专用模型**（LightDiC）首次在 **大规模公开有向图** 上实现 **近似线性** 训练时间，预示有向网络研究的快速成熟。  
5. **跨域感知接口**（NeRF+Graph）展示了 **视觉‑图结合** 的新范式，为自动驾驶、机器人感知提供了可扩展的图模拟平台。

---

## 4. 连续学习与 Prompt‑Based 增量学习  
| 编号 | 论文标题 | 亮点 |
|------|----------|------|
| **5** | **P2DT: Mitigating Forgetting in task‑incremental Learning with progressive prompt Decision Transformer** | **Decision Transformer** + **任务专属 prompt**，在离线 RL 与在线 RL 场景中显著降低遗忘。 |
| **6** | **INCPrompt: Task‑Aware incremental Prompting for Rehearsal‑Free Class‑incremental Learning** | **Adaptive key‑learner** 捕获任务相关信息，**任务感知 Prompt** 兼顾通用知识与任务专属信息。 |
| **31** | **Integrating Statistical Significance and Discriminative Power in Pattern Discovery** | 虽非传统 CL，但在 **triclustering** 中引入 **统计显著 + 判别力** 双重约束，为 **监督式增量模式发现** 提供新思路。 |

### 4.1 趋势  
- **Prompt** 已从 **NLP** 迁移到 **RL、分类增量**，成为 **低成本、无回放** 的防忘记方案。  
- **Decision Transformer** 框架的 **prompt‑augmentation** 让 **生成式策略** 能在新任务中快速适配，实现 **任务增量** 与 **知识保留** 的双赢。  

---

## 5. 模型压缩、能效与鲁棒性（Edge 场景）  
| 编号 | 论文标题 | 关键技术 |
|------|----------|-----------|
| **4** | **Zero‑Space Cost Fault Tolerance for Transformer‑based Language Models on ReRAM** | **可微结构剪枝 + 权重复制投票 + MSB 嵌入**，在 **ReRAM** 上实现 **零存储额外空间** 的容错。 |
| **35** | **Robustness to distribution shifts of compressed networks for edge devices** | 对比 **剪枝、蒸馏、后训练量化**，发现 **蒸馏+量化** 在 **domain shift / 对抗** 下最稳健。 |
| **36** | **Momentum‑SAM: Sharpness Aware Minimization without Computational Overhead** | 把 **SAM** 的锐度正则转化为 **动量方向**，保持 **SGD/Adam** 计算成本不变。 |
| **37** | **The Dimension Strikes Back with Gradients: Generalization of Gradient Methods in Stochastic Convex Optimization** | 证明 **GD/SGD**
