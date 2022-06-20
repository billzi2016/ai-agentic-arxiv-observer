# 2022-06-16 · cs.LG · Part 1/1

> 论文数：72 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑06‑16 cs.LG 研究动态报告  
**全文基于当天 72 篇 arXiv 论文的标题与摘要撰写，严格忠实原文，不做任何捏造。**  
下面的报告分为若干 *热点方向*（Graph Learning、Federated Learning、因果/ Bandit、鲁棒性与认证、理论通用性、优化‑导向学习、域泛化、强化学习、AutoML 与元学习、缺失值与插补、无监督检索与主动学习、连续时间模型等），每个方向先给出**共性洞察**，随后逐篇**列出核心贡献、方法特征、实验任务与数据集**，并在结尾点出**值得关注的趋势**。报告面向非专业读者时加入了简要科普解释，帮助理解每项技术背后的“为什么”。

---

## 1. 图表示学习与 Graph Neural Networks (GNN)

### 1.1 共性洞察  
- **对“长程依赖”与“语义保留”需求的重新审视**：传统消息传递 GNN 受 1‑hop 限制，导致在需要跨远距离关联的任务（如化学分子属性、视觉分割等）上表现不佳。作者们通过 **对比学习、长程基准、归一化、压缩** 等手段，显式提升跨节点语义一致性或降低模型复杂度。  
- **从“解释性”到“可压缩性”**：Tree‑Ensemble 压缩、模型压缩的 PRANC、以及解释型树模型（CoTE）表明，**可解释性仍是 GNN 之外的重要需求**，而压缩技术为边缘/联邦环境提供了实际落地路径。  
- **基准化驱动**：出现了 **Long‑Range Graph Benchmark (LRGB)**、**GOOD (Graph OOD Benchmark)**、**MOLGRAPHEVAL** 等数据集，专为评估长程交互、分布外鲁棒性、以及分子图自监督表征的细粒度能力而设计。

### 1.2 代表性工作

| 编号 | 论文 title | 方法核心 | 任务/数据集 | 亮点 |
|------|------------|----------|------------|------|
| **[1]** | *Let Invariant Rationale Discovery Inspire Graph Contrastive Learning* | **RGCL**：在无监督对比学习中生成 *rationale*（显著子图）并据此构造视图。 | MNIST‑Superpixel、MUTAG、化学分子、社交网络 | 通过 **rationale generator** 捕获实例判别关键节点，提升下游 Fine‑tuning 效果。 |
| **[17]** | *Evaluating Self‑Supervised Learning for Molecular Graph Embeddings* | **MOLGRAPHEVAL**：三类 probing 任务（通用图、子结构、嵌入空间）系统评估 GSSL。 | 多种公开分子数据集（如 PCQM‑Contact） | 揭示现有 GSSL 在下游任务与细粒度探测之间的 **评估不一致**。 |
| **[34]** | *Long Range Graph Benchmark* | 提供 **5** 需要跨远距离信息的图数据：PascalVOC‑SP、COCO‑SP、PCQM‑Contact、Peptides‑func、Peptides‑struct。 | 同上 | 通过对比 **MP‑GNN** 与 **Graph Transformer**，验证后者在长程任务上的优势。 |
| **[36]** | *ResNorm: Tackling Long‑tailed Degree Distribution Issue in Graph Neural Networks via Normalization* | **ResNorm**：两步归一化（scale + shift）将节点度分布从长尾 reshape 为正态，兼顾 **over‑smoothing** 的抑制。 | 多个节点分类基准（Cora、PubMed 等） | 通过理论解释说明 **scale** 改善低度节点准确率，**shift** 解决梯度消失。 |
| **[42]** | *On the Surprising Behaviour of node2vec* | 细致实验分析 **node2vec** 对参数、噪声、采样的敏感性，提出稳健使用策略。 | 多种标准图数据 | 证明了 **embedding 稳定性** 需通过超参数调节和后处理提升。 |
| **[65]** | *GOOD: A Graph Out‑of‑Distribution Benchmark* | **GOOD**：针对 **covariate shift** 与 **concept shift** 的 11 套数据集，提供 51 种 OOD 划分。 | Graph & node 预测任务 | 首个系统化 **图 OOD** 基准，展示多数模型在 OOD 场景下的显著性能下降。 |
| **[69]** | *A Robust Stacking Framework for Training Deep Graph Models with Multifaceted Node Features* | 将 **图卷积** 与 **任意 IID 模型**（如 XGBoost、MLP）通过 **bagging‑stacking** 逐层融合。 | 含文本/表格特征的图数据（如 PubMed‑Text） | 有效防止标签泄露、降低过拟合，兼容多种特征模态。 |
| **[8]** | *Explainable Models via Compression of Tree Ensembles* | **CoTE**：把大量决策树转为 **单层决策表**（decision list），利用原始训练集进行压缩。 | 多个关系数据集 | 在保持预测性能的同时提供 **可解释的** 小模型。 |
| **[68]** | *PRANC: Pseudo Random Networks for Compacting deep models* | 通过 **随机冻结的基网络** + **线性混合系数** 重参数化深网络，实现 **≈100×** 参数压缩。 | 图像分类（CIFAR‑10/100、ImageNet） | 仅需要保存 **seed + 系数**，对联邦/边缘部署极具价值。 |

### 1.3 趋势与展望  
1. **长程/全连接注意力** 正在取代仅靠 1‑hop 消息传递，尤其在化学属性预测与视觉分割上表现出更高的 **精度‑复杂度** 权衡。  
2. **解释性与可压缩性** 形成并行需求：CoTE、PRANC、ResNorm 等技术显示，**模型体积、推理速度与解释性** 可以通过结构化压缩或归一化实现共同提升。  
3. **基准驱动**：LRGB、GOOD、MOLGRAPHEVAL 等数据集的出现，预示未来会有 **更细粒度、跨任务的评估**（如对抗、OOD、因果）成为图学习的标准实验流程。  

---

## 2. 联邦学习、隐私与个性化  

### 2.1 共性洞察  
- **隐私目标从“客户端‑DP”转向“样本‑DP”**（尤其在跨组织、**cross‑silo** 场景），因为真实法规关注的是 **数据主体** 而非机构本身。  
- **个性化与正则化的交叉**（如 MR‑MTL、pFedBayes）为 **提升隐私噪声抵抗** 与 **数据异质性适应** 提供了双赢。  
- **通信压缩**（C‑VFL）与 **安全执行**（BlindFL）正成为 **生产级联邦系统** 的必备模块。

### 2.2 代表性工作  

| 编号 | 论文 title | 方法核心 | 任务/数据集 | 亮点 |
|------|------------|----------|------------|------|
| **[7]** | *On Privacy and Personalization in Cross‑Silo Federated Learning* | **silo‑specific sample‑level DP** + **Mean‑Regularized Multi‑Task Learning (MR‑MTL)** | 多种跨组织数据（合成 + 实际） | 证明更强隐私要求激励 **更紧密的协同**，实现显著精度提升。 |
| **[13]** | *BlindFL: Vertical Federated Machine Learning without Peeking into Your Data* | **Federated source layers**（统一稀疏、密集、类别特征）+ **formal privacy proof (ideal‑real simulation)** | 多模态 VFL（金融、广告） | 兼顾 **功能完整性** 与 **安全保障**，防止特征泄露。 |
| **[14]** | *Personalized Federated Learning via Variational Bayesian Inference* | **pFedBayes**：在 **权重不确定性** 上引入 **KL‑约束** 实现个性化。 | MNIST、Fashion‑MNIST、CIFAR‑10（非 i.i.d.） | 理论给出 **最小化上界**，实验显示在小数据场景下 **+11.7%** 提升。 |
| **[31]** | *Using adversarial images to improve outcomes of federated learning for non‑IID data* | 通过 **I‑FGSM** 生成的对抗样本调节 **Weighted FedAvg** 权重 | MNIST、CIFAR‑10 | 对标签偏斜的非 i.i.d. 场景显著提升收敛速度。 |
| **[52]** | *Compressed‑VFL: Communication‑Efficient Learning with Vertically Partitioned Data* | **消息压缩（量化 / top‑k）** + **局部多轮** 更新 | 多机构 VFL 实验 | 证明 **>90%** 通信削减且 **几乎不损失** 精度。 |
| **[33]** | *Fault‑Tolerant Collaborative Inference through the Edge‑PRUNE Framework* | **动态分区 + 早退出**，并在模型层次上加入 **容错拓扑** | 监控/视频推理任务 | 为大规模协同推理提供 **容错与时延** 保障。 |

### 2.3 趋势与展望  
- **样本级 DP** 将成为 **跨组织** 联邦学习的主流安全模型。  
- **个性化正则化**（MR‑MTL、pFedBayes）在 **噪声放大** 环境下显现优势，未来会有更多 **贝叶斯/变分** 方法出现。  
- **压缩通信** 与 **安全特征融合**（BlindFL、C‑VFL）是实现 **大规模 VFL** 的关键技术路径。  

---

## 3. 因果推断、因果 Bandits 与网络结构学习  

| 编号 | 论文 title | 关键技术 | 场景/任务 | 数据/实验 |
|------|------------|----------|----------|-----------|
| **[4]** | *Combinatorial Pure Exploration of Causal Bandits* | 首个 **gap‑dependent、全适应** 算法；针对 **二元广义线性模型 (BGLM)** 与 **一般图** | 以最少轮数找出 **最佳干预集合** | 多项式样本复杂度，匹配下界。 |
| **[30]** | *Learning to Infer Structures of Network Games* | **Transformer‑like** 架构，显式利用 **对称性**，无需求解效用函数 | 从 **均衡行动** 推断 **网络结构** | 合成与真实网络游戏实验，显著优于传统方法。 |
| **[55]** | *Towards Understanding How Machines Can Learn Causal Overhypotheses* | **Causal over‑hypothesis benchmark**（blicket detector 环境） | 评估模型对 **可迁移因果抽象** 的学习能力 | 多种 SOTA 方法在此基准上表现不佳，提示需要新型因果学习框架。 |
| **[62]** | *Empirical Bayesian Approaches for Robust Constraint‑based Causal Discovery under Insufficient Data* | **贝叶斯增强的 MI** 与 **贝叶斯假设似然** 独立性检验 | 在 **样本不足** 环境下提升 **约束式因果发现** | 实验显示 **准确率 & 效率** 均领先于最新方法。 |

**共性洞察**：  
- **从纯探索转向 **自适应+统计效率**（gap‑dependent）以及 **贝叶斯‑增强** 的统计检验，使得因果学习在 **样本稀缺** 场景下更加可行。  
- **深度模型（Transformer）** 已经能够在 **不依赖效用函数** 的情况下学习 **结构**，为经济学、社交网络等实际应用打开新路径。

---

## 4. 对抗鲁棒性、认证与安全  

| 编号 | 论文 title | 方法概述 | 证书/鲁棒目标 | 关键实验 |
|------|------------|----------|----------------|----------|
| **[10]** | *Double Sampling Randomized Smoothing* | **DSRS**：在传统随机平滑之外加入 **第二层采样**，紧化概率上界。 | **ℓ₂** 证书半径提升至 **Θ(√d)**（突破维度诅咒） | MNIST、CIFAR‑10、ImageNet 认证半径均显著提升。 |
| **[41]** | *Catastrophic overfitting can be induced with discriminative non‑robust features* | 通过 **注入非鲁棒特征** 人为诱发 **CO**，分析学习捷径 | 解释 **单步对抗训练** 中 **过度拟合** 机制 | 在 CIFAR‑10 上展示 **显著的 CO** 现象。 |
| **[43]** | *Gradient‑Based Adversarial and Out‑of‑Distribution Detection* | 用 **confounding labels** 生成梯度特征，检测 **对抗 & OOD** 样本 | 无需标签，单一阈值即可检测 | 超越 SOTA 检测方法，适用于多网络结构。 |
| **[40]** | *Noisy Learning for Neural ODEs Acts as a Robustness Locus Widening* | 简单噪声数据增强评估 **Neural ODE** 对 **synthetic shift** 的鲁棒性 | 提出 **新鲁棒性度量** | 验证噪声提升对 ODE 模型的天然鲁棒性。 |
| **[58]** | *Scalable First‑Order Bayesian Optimization via Structured Automatic Differentiation* | 通过 **结构化矩阵运算** 让 **梯度 BO** 在高维 (d≈10⁴) 上可行 | 计算效率提升至 **O(n²d)** | 在合成与真实高维调参任务上表现优。 |

**共性洞察**  
- **“双采样” 与 “噪声学习”** 正在突破 **随机平滑** 的维度限制，提供 **更大 Certified Radius**。  
- **特征重要性/梯度** 也被用于 **无监督检测**，表明 **解释性工具** 可兼作安全防御。  
- **对抗训练的失败模式（CO）** 被细化为 **非鲁棒特征** 的学习捷径，
