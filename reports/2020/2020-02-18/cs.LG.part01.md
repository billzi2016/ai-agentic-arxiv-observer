# 2020-02-18 · cs.LG · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑02‑18 cs.LG 每日研究动态报告**  
（共 45 篇论文，归纳自题目＋摘要，全部信息均直接取自原文，未做任何推断）

---  

## 一、当日热点方向概览  

| 方向 | 涉及篇目（数量） | 主要关注点 |
|------|----------------|------------|
| **对抗攻击与防御** | 1、9、35、41、45 | 黑盒攻击的查询效率、基于结构/随机性的防御、利用 Capsule、Tensor 分解或“跳跃”通道降低攻击成功率 |
| **联邦学习、分布式训练与推理** | 2、7、12、32 | 隐私保护的树模型、分布式推理容错、块循环数据的多模型优化、Local SGD 与 Mini‑batch SGD 的理论比较 |
| **主动学习 / 少标签学习** | 3、40 | 自适应区域划分、利用 HSIC 衡量信息覆盖的批量查询 |
| **图神经网络与结构约束** | 14、16、21、27、31 | 自增强 GNN、G‑不变网络、拉格朗日约束求解、层次聚类、元学习收敛理论 |
| **表示学习、对比学习与自监督** | 4、18、24、28、29、33、34 | 关联图‑编码器 + GMM 检测异常、条件互信息对比损失、局部传播 Lagrangian、双向 ICA、可条件计算的树层、学习稳健度量、单宽层即可保证全局收敛 |
| **可解释性、可公平性** | 11、19、26、45 | 改进 LIME 抽样、校准与平衡错误率兼容、从对抗鲁棒性转移到个体公平、张量低秩预处理提高防御 |
| **模型压缩与量化鲁棒性** | 6、15、22、45 | 在初始化阶段剪枝 (GraSP)、梯度 ℓ₁ 正则化提升量化后精度、“一模型多位宽”鲁棒量化、张量分解去除高频扰动 |
| **强化学习、策略与因果推断** | 5、37、38、39 | 符号网络 (SymNet) 求解关系 MDP、基于超图的策略评估、利用归因学习格兰杰因果、主动域随机化生成任务 curriculum |
| **行业应用与可视化** | 13、42、43、44 | 基于地图的空气污染回归、变分 LSTM 预测交通流、Kernel‑ARMA + Grassmannian 脑网络聚类、机器学习估算功能失效率 |

整体来看，**对抗安全、隐私联邦、少标签学习、结构化图模型以及自监督表示** 是本日最为活跃的子领域，且多数工作都在 **“效率＋可解释/可公平”** 两条主线交叉展开。

---  

## 二、代表性工作详解  

### 1. 对抗攻击与防御  

| 论文 | 关键创新 | 场景/实验 | 结论 |
|------|----------|----------|------|
| **[1] On the Matrix‑Free Generation of Adversarial Perturbations for Black‑Box Attacks** | 采用仅依赖 *输入‑输出* 关系的 **矩阵‑自由** 生成算法，显著降低查询次数；不访问内部梯度或特征。 | 对语义分割 DNN 进行攻击，比较随机噪声 vs 生成扰动的欺骗率。 | 生成扰动比等幅度随机噪声更易欺骗网络，证明实用性。 |
| **[9] Deflecting Adversarial Attacks** | 基于 **Capsule Network** 的三重检测体系；提出 “deflect” 思路，使未检测到的对抗样本在感知上与目标类别相似。 | 人类实验验证未检测攻击的感知标签；对多种防御感知攻击进行测试。 | 检测成功率领先，且未检测样本在视觉上已与目标类一致，实质上不再是“对抗”。 |
| **[35] Towards Query‑Efficient Black‑Box Adversary with Zeroth‑Order Natural Gradient Descent** | 引入 ** zeroth‑order NGD (ZO‑NGD)**：零阶梯度估计 + 二阶自然梯度；提升查询效率。 | 在标准图像分类数据集上与现有黑盒攻击比较。 | 查询次数大幅降低，攻击成功率保持或提升。 |
| **[41] Block Switching: A Stochastic Approach for Deep Learning Security** | 将网络块替换为 **多通道并行**，运行时随机选取激活通道（“Block Switching”），使梯度分布更散。 | 与 SAP 等随机防御对比，评估鲁棒性与准确率下降。 | 防御效果更强，准确率下降幅度更小，兼容其他防御。 |
| **[45] TensorShield: Tensor‑based Defense Against Adversarial Attacks on Images** | 将 **张量分解** 用作预处理，低秩近似剔除高频扰动；对比 Shield‑SLQ 方法。 | 在 ImageNet 上针对 FGSM 攻击评测。 | 防御提升 14% 以上，计算速度保持同量级。 |

**综合趋势**：黑盒攻击正从“一阶梯度”转向 **零阶自然梯度** 与 **查询‑效率**；防御方向则从 **检测** 向 **结构随机化/低秩预处理** 迁移，且开始关注 **感知一致性**（即“deflect”），体现了兼顾安全与可用性的需求。

---

### 2. 联邦学习、分布式训练与推理  

| 论文 | 创新点 | 实验/评估 | 亮点 |
|------|--------|-----------|------|
| **[2] Federated Extra‑Trees with Privacy Preserving** | 将 **Extra‑Trees** 融入联邦学习框架，使用 **本地差分隐私**（local DP）保护数据；无需交换原始样本。 | 公共数据集实验验证精度、效率、鲁棒性；模拟真实的多机构场景。 | 首个将树模型与 DP 融合的可扩展方案，解决 “数据孤岛”。 |
| **[7] ResiliNet: Failure‑Resilient Inference in Distributed Neural Networks** | **Skip hyperconnection**（跨节点跨层跳连） + **failout**（训练时用 dropout 模拟节点失效）提升分布式推理容错。 | 在三个数据集上做消融实验，验证在节点失效情况下仍保持性能。 | 首个专注 **推理** 可靠性的分布式网络方案，填补训练容错空白。 |
| **[12] Distributed Optimization over Block‑Cyclic Data** | 针对 **块循环**（block‑cyclic）非 i.i.d. 客户端数据，提出 **MM‑PSGD** 与 **MC‑PSGD** 两种多模型并行 SGD；收敛率 $O(1/\sqrt{NT})$。 | CIFAR‑10 实验显示比 FedAvg 更高的测试精度，且对关键参数的方差鲁棒。 | 明确刻画 **数据结构偏差**，提供理论与实证兼备的解决方案。 |
| **[32] Is Local SGD Better than Minibatch SGD?** | 系统比较 **Local SGD（FedAvg）** 与 **Minibatch SGD** 的上界；给出 **二次目标** 与 **一般凸目标** 的新上界与下界。 | 对二次函数给出严格优势；对一般凸给出首个超出 minibatch 的保证；提供反例证明两者并非全序。 | 为联邦/分布式社区提供 **精确的理论基线**，帮助判断何时使用 Local SGD。 |

**趋势**：除了 **隐私保护**（DP）外，**数据分布的结构化假设**（块循环）正在被正式建模；同时 **推理阶段的容错** 正受到关注，出现 **skip‑hyperconnection** 与 **随机失效模拟** 等新手段。

---

### 3. 主动学习 / 少标签学习  

| 论文 | 方法 | 关键技术 | 实验 |
|------|------|----------|------|
| **[3] Adaptive Region‑Based Active Learning** | 将输入空间 **自适应划分为若干区域**，每个区域学习独立预测模型；两阶段均主动请求标签。 | 证明了 **泛化误差** 与 **标注复杂度** 的上界；分析划分区域数量的上界。 | 在多真实数据集上显著优于单区域与非自适应基线。 |
| **[40] Information Condensing Active Learning (ICAL)** | 批量主动学习，使用 **Hilbert Schmidt Independence Criterion (HSIC)** 衡量候选批次与未标记集合之间的信息依赖。 | 通过近似矩阵运算实现大规模数据集的可扩展性。 | 在多个图像数据集上相较于最新批量 AL 方法，显著提升模型准确率与负对数似然（NLL）。 |

**亮点**：从 **空间划分**（自适应区域）到 **信息论度量**（HSIC），均致力于 **最大化每一次标注的收益**，体现了 **少标注高效学习** 的持续热度。

---

### 4. 图神经网络与结构约束  

| 论文 | 贡献 | 关键技术 | 评测 |
|------|------|----------|------|
| **[14] Self‑Enhanced GNN (SEG)** | 利用已有 GNN 的 **输出** 对输入拓扑、标签进行自我增强（删去跨类边、加入同类边、标签扩增）。 | 兼容任何 GNN（GCN, GAT, SGC），在半监督节点分类上提升性能。 | 在多个数据集上均实现显著提升。 |
| **[16] A Computationally Efficient Neural Network Invariant to the Action of Symmetry Subgroups** | 为给定 **置换子群 $G \le S_n$** 设计 **$G$‑不变** 转换模块，实现低计算/内存的 $G$‑不变网络。 | 证明 **universality**，展示对比其他 $G$‑不变网络的优势。 | 多种配置实验表明强泛化。 |
| **[21] A Lagrangian Approach to Information Propagation in Graph Neural Networks** | 将 GNN 状态迭代视为 **约束优化**，在 **拉格朗日** 框架中直接求解，省去每个 epoch 的单独迭代。 | 同时搜索权重、节点状态、拉格朗日乘子之 **鞍点**。 | 与主流 GNN 模型对比，展示等效或更好性能。 |
| **[27] Hierarchical Correlation Clustering and Tree Preserving Embedding** | 将 **相关聚类** 扩展为 **层次结构**，并提出 **树保持嵌入** 用于无监督特征学习。 | 兼容正负配对距离，提供最小化极值距离的表征。 | 在若干基准上验证优于传统聚类/嵌入。 |
| **[31] Theoretical Convergence of Multi‑Step Model‑Agnostic Meta‑Learning** | 对 **MAML** 多步内部更新的收敛性进行严谨分析（包括采样与有限和情形）。 | 给出 **$\epsilon$‑精度** 所需的步长与复杂度。 | 为元学习提供首次通用收敛保证。 |

**总体观察**：图模型正从 **结构增强（自增强、对称不变）** 向 **优化理论**（拉格朗日、收敛）迁移，说明 **可解释性、可推广性** 与 **理论可证** 同时受到关注。

---

### 5. 表示学习、对比学习与自监督  

| 论文 | 任务 | 方法核心 | 结果 |
|------|------|----------|------|
| **[4] CADGMM (Correlation‑aware Deep Gaussian Mixture Model)** | 无监督异常检测 | 先构建 **样本关联图** → **双编码器**（图编码 + 特征编码） → GMM 估计密度 → 通过 **能量** 判异常。 | 在真实数据集上明显优于无关联基线。 |
| **[18] Conditional Mutual Information‑based Contrastive Loss for Financial Time Series Forecasting** | 金融时序预测（趋势分类） | 用 **条件互信息** 近似 **对比损失**，训练编码器捕获趋势信息；随后使用轻量分类器。 | 在小数据集上显著提升泛化，缩小过拟合。 |
| **[24] Local Propagation in Constraint‑based Neural Network** | 通过 **约束（Lagrangian）** 训练 NN，局部更新 **并行**，规避梯度弥散。 | 寻找 **权重‑输出‑拉格朗日乘子** 的鞍点，实现完全并行。 | 在浅层与深层网络上均可收敛，提供了与 BP 的自然关联
