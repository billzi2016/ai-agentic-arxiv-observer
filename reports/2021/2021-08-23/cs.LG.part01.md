# 2021-08-23 · cs.LG · Part 1/1

> 论文数：34 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑08‑23 cs.LG 研究动态报告**  
（共 34 篇论文）  

---  

## 一、整体热点概览  

1. **联邦学习（Federated Learning, FL）**  
   - 从**灵活参与**（Anarchic FL）到**公平‑隐私三位一体**、**多任务‑混合模型**再到**真实场景安全评估**（UAV、poisoning），形成完整的生态链。  
2. **图机器学习**（Graph Neural Networks, GNN）与**自监督/对比学习**并行发展，出现了**可伸缩的图注意力 MLP**、**自学习的数据增广**以及对 **图卷积原理的可解释化** 的新视角。  
3. **数据增广与少样本学习**在时间序列、张量、图数据等多模态上得到系统化方法（DTWSSE、DAIN、GraphSurgeon），进一步提升模型稳健性。  
4. **高效推理与大规模张量近似**成为硬件受限环境下的关键技术，体现为**量化压缩感知**、**Frequent‑Directions 流式张量 sketch**、**Streaming KRR**、**Fiber‑CUR 加速的 TRPCA**等。  
5. **强化学习（RL）**向**风险感知**、**电网安全**以及**数据收集‑推理分离**的范式转变。  
6. **可解释性、公平性、结构化稀疏**等机器学习伦理与理论工具（BNN 解释、Exclusive Group Lasso）逐步渗透到实际任务中。  

---  

## 二、代表性工作详解  

### 1. 联邦学习新范式与安全公平  

| 论文 | 关键贡献 | 方法亮点 | 实验/结论 |
|------|----------|----------|-----------|
| **Anarchic Federated Learning** (AFL) | 提出“**AFL**”，允许每个工作节点自主决定参与时间和本地迭代步数，解决异构边缘网络的灵活性需求。 | 设计 **AFA‑CD**（跨设备）与 **AFA‑CS**（跨组织）两套 **双向学习率** 的 FedAvg 变体；在 **“anarchic”** 假设下证明收敛速率与传统 FL 同阶并保持 **线性加速** 效应。 | 在真实数据集上验证，AFA 稳定收敛且比传统 FedAvg 更具弹性。 |
| **Federated Learning Meets Fairness and Differential Privacy** | 将 **公平性指标**、**差分隐私** 与 **联邦学习** 同时纳入训练目标，形成统一的伦理框架。 | 在 **Adult、Bank、Dutch** 三个公开数据集上，系统评估 **准确率‑公平‑隐私** 三者的相互影响（“empirical interplay”）。 | 实验证明适度的隐私噪声和公平约束可以在可接受的精度损失下实现。 |
| **Back to the Drawing Board: A Critical Evaluation of Poisoning Attacks on Production Federated Learning** | 系统化 **FL 中的投毒攻击** 威胁模型，重点聚焦 **未靶向投毒**，并针对生产环境进行真实评估。 | 提出 **更强的 data/model 投毒** 手段；对比 **低成本防御**（如异常检测、模型剪枝）在三大基准数据集上的效果。 | 结果显示，即便在没有高级防御的情况下，FL 对未靶向投毒仍表现出 **较强鲁棒性**；提出的攻击在防御开启后效果显著下降。 |
| **Federated Multi‑Task Learning under a Mixture of Distributions** | 设定每个客户端数据分布为 **未知混合模型**，统一解释现有个性化 FL 方法。 | 推导 **联邦 EM‑like** 算法，适用于 **中心化** 与 **全去中心化** 两种架构；通过 **联邦 surrogate 优化框架** 证明收敛性。 | 实验表明相较于 SOTA 个性化 FL，在 **准确率、统计公平性** 上有统一提升。 |
| **Federated Learning for UAV Swarms Under Class Imbalance and Power Consumption Constraints** | 将 FL 引入 **无人机（UAV）群体**，同时考虑 **类别不平衡** 与 **能耗限制**。 | 采用 **领航 UAV + 从属 UAV** 的层次结构；在 **类不平衡** 情况下加权本地损失，并加入 **功耗正则化**。 | 在仿真实验中相比基线方法显著提升 **分类精度**、**能耗效率** 与 **可用 UAV 数量**。 |

**趋势解读**  
- **灵活参与**（AFL）与 **多任务/混合分布** 正在推动 FL 从“统一模型”向“自适应、个性化”进化。  
- **公平‑隐私三合一** 已从理论走向实证，未来可能成为行业标准。  
- **投毒防御** 的误判率低说明 **真实系统更安全**，但仍需在 **高阶攻击**（如协同投毒）上继续探索。  
- **边缘设备（UAV）** 场景显示，**资源感知的 FL** 将成为移动智能的核心技术。  

---

### 2. 图机器学习与自监督创新  

| 论文 | 关键贡献 | 方法亮点 | 实验/结论 |
|------|----------|----------|-----------|
| **Generative and Contrastive Self‑Supervised Learning for Graph Anomaly Detection (SL‑GAD)** | 首次将 **生成式属性回归** 与 **多视图对比学习** 融合用于 **图异常检测**。 | 以目标节点构造 **多子图视图**；生成模块捕获属性异常；对比模块捕获结构异常；两者共同输出异常分数。 | 在 6 大基准图数据集上相对 SOTA 提升显著（>10% F1），验证了属性‑结构双重监督的有效性。 |
| **Graph Attention MLP with Reliable Label Utilization (GAMLP)** | 打破传统 GNN 递归邻域扩张的 **可扩展性瓶颈**，提出 **预计算传播 + 注意力 MLP**。 | 将 **非线性映射** 与 **特征传播** 分离；三层 **可接收不同感受野的注意力** 机制实现 **节点自适应感受域**。 | 在 **ogbn‑papers100M、ogbn‑products、ogbn‑mag** 三大超大规模图上取得 **SOTA** 效果且推理时间大幅下降。 |
| **Integrating Transductive And Inductive Embeddings Improves Link Prediction Accuracy** | 通过 **Node2Vec**（跨网络的 **transductive** 表示）为 **GNN**（inductive）提供强特征初始化，显著提升链路预测。 | 实验覆盖多种 GNN 结构（GCN、GraphSAGE、GAT），统一使用 **Node2Vec** 预训练嵌入。 | 在多数据集上均提升 **AUC/AP** 5‑10%，证明 **Transductive→Inductive** 跨范式的通用价值。 |
| **GraphSurgeon: Jointly Learnable Data Augmentations for Self‑Supervised GNNs** | 首次把 **数据增广策略** 与 **图嵌入学习** 联合优化，摆脱手工增广规则。 | 采用 **可学习的邻接扰动** 与 **后置嵌入空间增广**；基于 **拉普拉斯特征映射的约束优化** 防止平凡解；无需负样本。 | 在 14 个公开图数据集上与 6 大 SOTA 自监督基线持平或更好，且记忆/时间开销显著降低。 |
| **Graph‑LDA: Graph Structure Priors to Improve the Accuracy in Few‑Shot Classification** | 将 **图先验** 融入 **少样本分类**，提出 **单参数** 的 **图‑LDA** 分类模型。 | 采用两类噪声（独立同分布 + 随图算子彩色）建模；推导 **最优贝叶斯判决准则**。 | 在真实少样本数据上相较于传统 **ProtoNet、Meta‑Learner** 提升 3‑7% 的准确率。 |
| **Understanding the Basis of Graph Convolutional Neural Networks via an Intuitive Matched Filtering Approach** | 从 **匹配滤波** 视角系统解释 **GCNN** 的卷积层、ReLU 与池化的工作原理，提供直观教学案例。 | 将 **图拉普拉斯特征** 与 **滤波核** 对齐；说明 **CNN/FCN** 为特例；给出 **数值可视化** 示例。 | 通过实验可视化帮助研究者快速定位 **卷积核** 对应的 **图模式**，提升可解释性。 |
| **Non‑Commutative Convolutional Neural Networks**（论文 5） | 将 **代数信号处理** 拓展至 **非交换卷积**，提供 **稳定性界** 与 **谱表示** 分析。 | 研究 **矩阵多项式** 在 **低维矩阵空间** 中的 **稳定‑选择权衡**；在 **群网络、四元数网络** 上做实验。 | 实验证明在 **扰动** 环境下仍保持 **稳健性**，为 **非欧几里得结构** 的卷积提供理论支撑。 |
| **Relative Entropy‑Regularized Optimal Transport on a Graph**（论文 8） | 在 **随机最短路** 框架下加入 **相对熵正则** 与 **容量约束**，得到 **马尔可夫路由策略**。 | 通过 **变体 Sinkhorn‑type** 算法实现；在 **半监督节点分类** 中表现竞争力。 | 与已有 OT 方法相比，在 **路径可解释性** 与 **约束灵活性** 上更优。 |

**趋势解读**  
- **自监督 + 对比学习** 已成为图异常检测、表征学习的主流方向，**多视图** 与 **生成式监督** 的结合提升了异常捕获能力。  
- **可伸缩图模型**（GAMLP）通过 **预计算传播** 解决了 GNN 的 **邻域膨胀** 问题，适配工业级千万级节点图。  
- **图结构先验**（Graph‑LDA）在 **少样本** 场景表现突出，显示 **先验+贝叶斯** 仍是提升小样本泛化的有效手段。  
- **可学习的数据增广**（GraphSurgeon）展示了 **端到端学习** 在图 SSL 中的潜力，未来可能取代当前经验式增广规则。  
- **理论解释**（匹配滤波、非交换代数）正在帮助社区从“黑盒”转向 **可解释、可设计** 的图卷积框架。  

---

### 3. 数据增广与少样本学习  

| 论文 | 关键贡献 | 方法亮点 | 实验/结论 |
|------|----------|----------|-----------|
| **DTWSSE: Data Augmentation with a Siamese Encoder for Time Series** | 将 **DTW** 作为距离度量，并使用 **Siamese Autoencoder** 将 DTW 隐空间映射到欧氏深特征空间，实现时间序列的插值生成。 | 两阶段：① 采用 **DTW** 计算相似度；② **Siamese Encoder‑Decoder** 完成 **DTW‑欧氏桥接**；用于 **SMOTE** 的插值。 | 在 多个平衡/不平衡 时间序列数据集上提升下游模型 **F1/Accuracy**，对少样本与类别不平衡尤为有效。 |
| **Influence‑guided Data Augmentation for Neural Tensor Completion (DAIN)** | 通过 **影响函数** 评估张量单元重要性，基于 **实体重要度** 进行 **加权抽样** 与 **值预测** 完成张量数据增广。
