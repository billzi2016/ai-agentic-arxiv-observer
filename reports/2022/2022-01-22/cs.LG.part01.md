# 2022-01-22 · cs.LG · Part 1/1

> 论文数：18 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑01‑22 cs.LG（机器学习）当天研究动态报告**  
（共 18 篇论文，已全部收录，以下内容全部基于摘要，未进行任何臆断）

---

## Ⅰ. 当日热点方向概览  

| 方向 | 关键议题 | 代表性论文（编号） |
|------|----------|-------------------|
| **弱监督 / 噪声标签学习** | 部分标签学习、特征筛选、解释鲁棒性、分类评价指标 | ① PiCO+、② BMT 生存预测、⑥ 鲁棒反事实、④ 分类度量 |
| **图神经网络与层次结构表征** | 双向图对比学习、层次社区发现、跨站气象图、全局感知的随机游走 | ③ Bi‑CLKT、⑩ Mazi、⑪ HiSTGNN、⑯ GlobalWalk |
| **强化学习与对抗/隐私优化** | 在线核 TD、自然策略梯度二阶近似、差分隐私的 SGDA | ⑤ DP‑SGDA、⑦ OAKTD、⑫ Natural‑PG、⑧ 神经相关性（提供理论支撑） |
| **算力/能效与模型压缩** | 能耗约束的定位、结构化/过滤式剪枝、查询稀疏 Transformer、知识迁移 | ⑨ 可持续定位、⑮ Iterative Activation‑pruning、⑭ GLassoformer、⑱ Edge‑pruning + Knowledge Transfer |
| **多模态医学智能** | 图像‑基因融合、任务关联学习、特征选择 | ⑦ BMT 生存预测（医学） 与 ⑰ MultiCoFusion |
| **其它基础理论** | 分类评估度量、神经元相关性、信息熵估计 | ④ Classification Measures、⑧ Neuronal Correlation |

从整体上看，**“弱监督／噪声标签的学习”** 与 **“图结构的层次表征”** 是两大技术驱动力；与此同时，**隐私保护、能耗约束、模型压缩** 等实际部署需求正日益成为研究热点。

---

## Ⅱ. 代表性工作细分（按方向展开）

### 1. 弱监督 / 噪声标签学习  

| 编号 | 论文标题 | 主要贡献 & 方法 | 任务场景 / 实验 |
|------|----------|------------------|----------------|
| **①** | *PiCO+: Contrastive Label Disambiguation for Robust Partial Label Learning* | - 引入 **对比学习模块** 与 **基于类原型的标签消歧** 两大组成，形成统一框架 **PiCO**；<br>- 从 **EM 视角** 证明两者相互促进。<br>- 针对 **噪声部分标签**（真实标签可能不在候选集）提出 **PiCO+**：利用距离度量挑选干净样本，结合 **半监督对比学习**。 | 在标准 PLL 与 **噪声 PLL** 两类基准上显著超越 SOTA，且在部分实验中已接近全监督上限。 |
| **②** | *Survival Prediction of Children Undergoing Hematopoietic Stem Cell Transplantation…* | - 使用 **Chi‑squared 特征选择** 将 59→11 维；<br>- 通过 **Grid Search CV** 完成 **超参数优化**；<br>- 在 **Synthetic（缺失值插补）** 数据集上训练 7 种经典监督分类器（DT、RF、LogReg、KNN、GB、AdaBoost、XGBoost）。 | 在 80/20 训练‑测试划分上，**11 维特征 + HPO** 达到 **94.73%** 与全特征默认参数相同的精度，同时显著降低计算时间，展示了面向 **儿童骨髓移植** 生存预测的高效诊断系统潜力。 |
| **⑥** | *On the Robustness of Sparse Counterfactual Explanations to Adverse Perturbations* | - 将 **鲁棒性** 建模为 **稀疏反事实** 中 **要变与不变特征** 的两类惩罚；<br>- 设计可直接加入损失的 **鲁棒惩罚项**；<br>- 发布了 **5 套带有特征扰动注释的公开数据集**。 | 实验显示原始稀疏反事实在自然扰动下常失效；加入鲁棒惩罚后，可系统性发现 **鲁棒对策**，且对 **需改变的特征** 的鲁棒性更易实现。 |
| **④** | *Good Classification Measures and How to Find Them* | - 提出 **一系列期望属性**（如对类别不平衡的容忍、对阈值不敏感等）并系统性分析现有度量（Accuracy、F‑measure 等）的满足情况；<br>- 证明 **不可能同时满足所有属性**（不可能性定理）。<br>- 设计 **新族度量**，包括 **Matthews Correlation Coefficient (MCC)** 与 **Symmetric Balanced Accuracy**，前者已知，后者为首次提出。 | 为实际项目提供 **选取/自定义评价指标** 的理论指南，可直接用于 **弱标签、类不平衡** 场景的模型评估。 |

> **共性总结**：上述工作均聚焦 **信息不完整或噪声环境** 下的学习/解释。①、②、⑥ 通过 **特征/标签过滤 + 对比/半监督** 或 **鲁棒正则** 来提升模型的可靠性；④ 则从 **评估层面** 为此类模型提供更合适的度量标准。

### 2. 图神经网络与层次结构表征  

| 编号 | 论文标题 | 方法核心 | 关键创新点 | 实验/数据 |
|------|----------|----------|-----------|-----------|
| **③** | *Bi‑CLKT: Bi‑Graph Contrastive Learning based Knowledge Tracing* | - 构造 **Exercise‑to‑Exercise (E2E)** 子图；<br>- 两层对比学习：**节点级**（练习） + **图级**（概念）。<br>- **联合对比损失**；采用 **RNN** 与 **记忆增强网络** 两种预测层变体。 | 同时学习练习与概念的 **高层语义表示**，克服了仅关注节点细节的局限。 | 在 4 大真实教学记录数据集上显著超越 DKT、FIA、GKT 等基线。 |
| **⑩** | *Joint Learning of Hierarchical Community Structure and Node Representations: An Unsupervised Approach* | - **Mazi**：在 **层次社区** 与 **节点嵌入** 之间形成 **双向循环** 优化；<br>- 每层生成 **节点表征**，反哺原始图表征；<br>- 同时最大化 **Modularity** 与 **表征距离**。 | **一次训练同时得到层次社区划分与多尺度节点向量**，突破了传统“先社区/后表征”或“先表征/后社区”两步流程。 | 在合成与真实图（Link Prediction、Multi‑label Node Classification）上均优于 **HARP、DGI、DeepWalk** 等方法。 |
| **⑪** | *HiSTGNN: Hierarchical Spatio‑temporal Graph Neural Networks for Weather Forecasting* | - **自适应图学习层** + **空间图卷积** 用于 **变量层** 与 **站点层** 双层图；<br>- **Dilated Inception** 结构作为 **门控时序卷积**（长程趋势捕获）；<br>- **动态交互学习** 实现 **双向信息流**。 | 首次在天气预报任务中将 **跨站/跨变量的层次图** 统一建模，实现更丰富的时空关联。 | 在 3 大公开气象数据集上相较 7 种 SOTA 模型误差降低 **4.2%–11.6%**。 |
| **⑯** | *GlobalWalk: Learning Global‑aware Node Embeddings via Biased Sampling* | - 对 **随机游走** 施加 **偏置采样**，倾向于 **语义相似** 的节点；<br>- 仍采用 **Skip‑gram** 目标学习嵌入。 | 将 **全局语义相似性** 融入本地游走序列，缓解传统 DeepWalk 只捕获局部结构的缺陷。 | 实验表明在 **链路预测、节点分类** 多任务上普遍提升全局感知度。 |

> **共性总结**：这些工作均将 **图结构的多层次/多尺度信息** 融入 **对比学习或自适应图构建**，从而提升 **表示的区分度** 与 **下游任务性能**。① 与 ③ 均利用 **对比学习** 促进高层语义；⑩ 与 ⑪ 则通过 **层次社区/跨站变量图** 实现 **结构化全局感知**；⑯ 通过 **采样偏置** 直接在随机游走层面注入全局信息。

### 3. 强化学习、对抗与隐私优化  

| 编号 | 论文标题 | 研究对象 | 主要技术 |
|------|----------|----------|----------|
| **⑤** | *Differentially Private SGDA for Minimax Problems* | **Minimax（凸‑凹、非凸‑强凹）** 问题 | - 将 **DP‑SGDA** 与 **算法稳定性** 相结合，证明在 **弱原始-对偶风险**（凸‑凹）和 **原始风险**（非凸‑强凹）下的 **最优效用上界**；<br>- 首次给出 **非光滑** 情形的 DP‑SGDA 理论；<br>- 实验验证了 **隐私-效用两难** 的实际可行性。 |
| **⑦** | *Online Attentive Kernel‑Based Temporal Difference Learning* | **在线 RL**（连续学习） | - 引入 **稀疏核函数** 代替深网络做 **值函数近似**；<br>- 用 **注意力机制** 控制稀疏程度；<br>- 两时间尺度优化 + 收敛证明；<br>- 在 **MountainCar、Acrobot、CartPole、PuddleWorld** 等任务上优于传统 **OKTD、Tile‑Coding TD**。 |
| **⑫** | *Understanding the Effects of Second‑Order Approximations in Natural Policy Gradient Reinforcement Learning* | **自然策略梯度（NPG）** | - 系统比较 **5 种二阶近似**（Fisher、Gauss‑Newton 等）在 **性能、稳定性、样本效率、计算时间** 上的差异；<br>- 探索 **batch size**、**critic 的自然梯度优化** 等少被关注的超参数；<br>- 实验显示 **改进的二阶近似 + 超参调优** 可提升 **+181%** 的样本效率。 |
| **⑧** | *Neuronal Correlation: a Central Concept in Neural Network* | **深度网络** 的内部统计 | - 把 **神经元相关性**（penultimate layer 之间的相关度）定义为 **可通过权重矩阵直接估计** 的统计量；<br>- 证明其 **与泛化能力、熵估计** 紧密相关；<br>- 提出 **利用层结构强制相关性** 的新方法，为 **鲁棒性/隐私** 研究提供理论支撑。 |

> **共性总结**：本方向聚焦 **提升 RL 的稳定性/效率** 与 **在约束（隐私、计算）下的理论保证**。⑤ 与 ⑦ 将 **对抗/隐私** 与 **在线/核近似** 结合，提供 **收敛/效用分析**；⑫ 则从 **二阶近似** 角度解释了 **自然梯度** 的性能差异；⑈ 为 **网络内部统计（相关性）** 提供了新视角，可进一步用于 **鲁棒性/隐私** 的机制设计。

### 4. 算力/能效、模型压缩与高效推理  

| 编号 | 论文标题 | 解决的能源/算力瓶颈 | 关键技术 |
|------|----------|----------------------|----------|
| **⑨** | *Towards Sustainable Deep Learning for Wireless Fingerprinting Localization* | 深度定位模型的 **碳足迹**（预计每年 6.5×10¹³ 次预测） | - 设计 **轻量化 DL 架构**（保持 98.7% 性能，仅 58% 碳排放）；<br>- 给出 **模型复杂度 → CO₂ 足迹** 的度量方法。 |
| **⑭** | *glassoformer: a query‑sparse transformer for post‑fault power grid voltage prediction* | **Transformer** 的 **自注意力查询量** 高，导致计算/能耗大 | - 在自注意力层加入 **Group Lasso 正则**，稀疏化 **queries**；<br>- 在 **电网故障后电压预测** 任务上取得 **更高精度&更好稳定性**。 |
| **⑮** | *Iterative Activation‑based Structured Pruning* | **结构化剪枝** 在迭代过程中精度下降 | - 发现 **直接迭代 L1‑norm 剪枝**（ILP）效果不佳；<br>- 提出 **Activation‑based**（IAP） 与 **Adaptive IAP**（AIAP），利用 **激活分布** 再剪枝；<br>- 在 **LeNet‑5**（压缩 7.75×、1% 精度损失）与 **ResNet‑50**（1.25×/1.71×）上显著优于 ILP。 |
| **⑱** | *Enabling Deep Learning on Edge Devices through Filter Pruning and Knowledge Transfer* | 在 **边缘** 设备上 **训练/增量学习** 的资源限制 | - **过滤式剪枝**：从 WRN‑28‑10 移除 **99.36% 参数**，仍保持 **>90% Top‑1**（CIFAR‑10）；<br>-
