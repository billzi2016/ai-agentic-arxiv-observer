# 2023-12-21 · cs.LG · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑12‑21 cs.LG 研究动态报告  

**数据来源**：当日 arXiv cs.LG 类别第 1 页（共 48 篇）所有论文的标题与摘要。  
**撰写原则**  

- 只依据摘要内容进行阐述，杜绝任何推测或杜撰。  
- 专有名词、模型、数据集、方法名保持原文（英文）不翻译。  
- 对每篇论文的核心贡献、方法特点、任务场景、实验验证或应用方向均进行概括。  
- 同一研究方向的论文先概括共性，再逐篇指出差异与亮点。  
- 结构化呈现：热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势。  
- 文中穿插科普解释，使非专业读者也能把握技术要点。  

---  

## 一、热点方向概览  

1. **联邦学习（Federated Learning）与缺失/异构模态**  
   - 多篇工作聚焦在 **数据隐私** 与 **通信受限** 环境下，如何在客户端数据分布不一致（Non‑IID）或模态缺失的情况下保持全局模型性能。  
2. **图神经网络与结构一致性**  
   - 图分类、知识图谱推理、图对比学习等任务中，**拓扑差异** 与 **生成模式** 的对齐问题日益突出。  
3. **模型优化、泛化与鲁棒性**  
   - 包括 **Sharpness‑Aware Minimization** 的改进、**梯度正则化**、**差分隐私梯度优化**、以及 **主动学习** 中的采样策略。  
4. **安全、对抗与因果解释**  
   - 对抗样本、后门攻击、因果视角下的对抗与反事实生成得到持续关注。  
5. **大模型压缩与高效训练**  
   - **稀疏训练**、**弹性子网选择**、**梯度裁剪**等技术用于在边缘或移动设备上实现 **快速、低能耗** 的模型训练与推理。  
6. **物理约束的机器学习**  
   - 将 **波动方程**、**折叠分叉** 等物理规律嵌入到表征学习、时序预测等任务中，以提升解释性与可靠性。  
7. **生成模型与扩散技术**  
   - **Diffusion** 在 **结构化数据的反事实生成**、**奖励学习**、以及 **教学材料** 中的科普化展示。  

---  

## 二、代表性工作详解  

### 1. 联邦学习与缺失模态  

| 论文 | 关键贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **[1] Multimodal Federated Learning with Missing Modality via Prototype Mask and Contrast** | 在 FedAvg 框架中引入 **prototype library**，用原型掩码模拟缺失模态，实现训练/测试阶段的 **uni‑modality inference**。 | - 通过原型构造 **task‑calibrated loss**；<br>- 在本地训练中加入 **prototype‑based proximal term** 以降低漂移；<br>- 兼容任意模态缺失比例。 | 在 50% 模态缺失情况下，推理准确率提升 **3.7%**；单模态推断提升 **23.8%**。 |
| **[10] Peer‑to‑Peer Learning + Consensus with Non‑IID Data** | 发现 P2P‑DL 中 **model drift** 会导致 test 性能在本地训练与 consensus 之间剧烈振荡。提出 **P2PL‑with‑Affinity** 消减振荡，无额外通信开销。 | - 通过衡量 **客户端间参数相似度**（Affinity）指导同步步长；<br>- 在 Non‑IID 环境下提升收敛平稳性。 | 在标准图像/文本基准上对比原始 P2P‑DL，显著降低性能波动。 |
| **[11] Topology Learning for Heterogeneous Decentralized Federated Learning over Unreliable D2D Networks** | 对 **D2D‑UDP** 环境下的链路失效、数据异构进行理论收敛分析，定义 **unreliable links‑aware neighborhood discrepancy**，据此学习通信拓扑。 | - 通过 **ToLRDUL** 同时考虑 **表示差异** 与 **不可靠链路**；<br>- 以 **最大化邻居相似度** 为目标进行拓扑优化。 | 在 feature‑skew 与 label‑skew 两类不均衡实验中，加速收敛并提升测试精度。 |
| **[19] Sparse Training for Federated Learning with Regularized Error Correction** | 设计 **FLARE**：在稀疏训练中通过 **regularized embeddings** 的累计拉取解决 **staleness**，实现 **10×** 以上稀疏度提升。 | - 结合 **error‑corrected sparsification** 与 **regularized pulling**；<br>- 兼容任意模型结构，提供开源实现。 | 在复杂模型上实现更高稀疏度的同时，保持或提升全局精度。 |
| **[24] Fed‑CO₂: Cooperation of Online and Offline Models for Severe Data Heterogeneity in Federated Learning** | 首次在同一框架中统一 **label‑distribution skew** 与 **feature‑skew**：在线模型共享全局知识，离线模型在本地捕获专属特征。 | - ** intra‑client** 与 **inter‑client** 知识转移机制；<br>- 理论收敛分析（简化情形）。 | 在众多个性化 FL 基线上实现显著性能提升，尤其在双重异构情况下。 |
| **[34] DCFL: Non‑IID awareness Data Condensation aided Federated Learning** | 将 **数据凝炼（Dataset Condensation）** 与 **CKA‑guided client分组** 结合，实现在隐私约束下的 **跨客户端数据互补**。 | - 使用 **CKA** 将相似客户端聚类；<br>- 将凝炼后的**共享子集**分发给同组客户端；<br>- 结合 **数据增强** 与 **过滤** 进一步提升效率。 | 在 MNIST、FashionMNIST、SVHN、CIFAR‑10 等常用 FL 基准上取得竞争性表现。 |
| **[15] TraceFL: Interpretability‑Driven Debugging in Federated Learning via Neuron Provenance** | 提出 **神经元溯源** 机制，实现对 **全局模型预测** 的细粒度客体归因，定位负责错误预测的具体客户端。 | - 动态量化 **全局模型每层神经元重要性**；<br>- 将重要神经元映射回 **各客户端对应权重**；<br>- 支持 GPT 等大模型。 | 在 6 个数据集（含医学影像）上 99% 的定位准确率，首次在 FL 场景实现通用调试。 |

#### 共性与趋势  
- **原型／表示库**（[1]、[11]）与 **拓扑学习**（[11]）是应对 **模态缺失/链路不可靠** 的新思路，均通过在全局层面构造 **额外约束** 来降低本地漂移。  
- **数据凝炼**（[34]）与 **稀疏训练**（[19]）体现了 **通信压缩** 与 **计算节约** 的双向需求，且均提供 **理论收敛保证**。  
- **模型解释**（[15]）与 **协同知识转移**（[24]）表明，**可解释性** 与 **个性化学习** 正在成为联邦学习的关键突破口。  

---

### 2. 图神经网络、图对齐与结构一致性  

| 论文 | 关键贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **[3] Domain Adaptive Graph Classification** | 引入 **Dual Adversarial Graph Representation Learning (DAGRL)**，利用 **图卷积分支** 与 **图核分支** 双路并行，配合 **自适应扰动** 实现源‑目标域对齐。 | - 双分支分别捕获**隐式**（GCN）与**显式**（kernel）图语义；<br>- **双重对抗** 结构减小域差异。 | 在多样化图分类基准上显著提升跨域准确率。 |
| **[7] Fine‑tuning Graph Neural Networks by Preserving Graph Generative Patterns** | 通过 **G‑Tuning** 保持 **下游图的生成模式 (graphon)**，在微调时逼近 **graphon bases** 的线性组合，从而缓解结构偏移。 | - 从 **graphon理论** 出发，证明 **graphon bases** 存在性并可高效学习；<br>- 用 **线性系数** 近似原始 graphon，避免昂贵重构。 | 在 **in‑domain** 与 **out‑of‑domain** 迁移实验中分别提升 **0.5% / 2.6%**。 |
| **[9] Anchoring Path for Inductive Relation Prediction in Knowledge Graphs** | 提出 **Anchoring Path Sentence Transformer (APST)**，通过 **搜索式描述检索** 与 **路径合理性评估** 将 **Anchoring Paths (APs)** 与 **Closed Paths (CPs)** 同时输入 **Sentence Transformer**。 | - 兼顾 **闭合路径** 与 **非闭合锚定路径** 的信息；<br>- 统一句子编码框架实现 **解释性** 与 **高效预测**。 | 在 3 大公开 KG 数据集的 36 项实验中取得 **SOTA**（30 项）表现。 |
| **[12] Structure‑Aware Path Inference for Neural Finite State Transducers** | 训练三种 **自回归近似模型**（均带 **lookahead**），其中最高级模型利用 **FST 图结构** 来构造 **future‑path 图**，用于 **重要性采样**。 | - 将 **图结构信息** 融入 **提案分布**；<br>- 在人工设定的困难任务上表现突出。 | 在人工任务外，简化模型仍表现更佳，验证 **结构感知** 并非总是最优。 |
| **[29] Upper Bounding Barlow Twins: A Novel Filter for Multi‑Relational Clustering** | 基于 **Barlow Twins** 的理论上界设计 **图滤波器**，提升 **多层图** 的关联信息融合，用于 **多关系聚类**。 | - 通过 **负半定内积** 推导 **上界滤波器**；<br>- 结合 **简单聚类架构** 达到 **SOTA**。 | 四个基准数据集均取得最优聚类指标。 |
| **[35] Hierarchical Topology Isomorphism Expertise Embedded Graph Contrastive Learning** | 将 **层次拓扑同构专长** 通过 **知识蒸馏** 融入 **图对比学习（GCL）**，提升在 **节点特征同质** 情形下的判别能力。 | - **图‑层** 与 **子图‑层** 两级同构知识；<br>- 插件式设计，可直接增强任意 GCL 模型。 | 在多个真实图基准上分别提升 **0.23%（无监督） / 0.43%（迁移）**。 |
| **[30] WellFactor: Patient Profiling using Integrative Embedding of Healthcare Data** | 利用 **约束低秩近似** 与 **任务标签约束** 将多源健康数据（结构化记录、网页交互）统一嵌入，支持 **即时新增患者** 的嵌入。 | - 兼顾 **稀疏性** 与 **标签信息**；<br>- **增量嵌入** 不需全局重训练。 | 在真实医疗数据上提升 **分类、聚类、相似度搜索** 的效果。 |

#### 共性与趋势  
- **结构感知**（[12]、[35]）和 **生成模式保持**（[7]）是解决 **结构漂移** 的两大思路：一种通过 **图本身的约束**，另一通过 **统计生成模型（graphon）**。  
- **双路/双分支**（[3]）以及 **多源路径融合**（[9]）显示在 **异构信息融合** 时，**显式与隐式视角的并行学习** 能显著提升鲁棒性。  
- **理论驱动的过滤/上界设计**（[29]）为 **图神经网络** 提供了 **可解释的数学依据**，预示未来的图学习将更倾向于 **可证明的优化目标**。  

---

### 3. 优化、泛化与鲁棒性  

| 论文 | 关键贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **[4] CR‑SAM: Curvature Regularized Sharpness‑Aware Minimization** | 在 SAM 基础上引入 **normalized Hessian trace** 作为正则，兼顾 **训练/测试** 两端曲率；提供 **有限差分并行** 计算方式。 | - **Curvature Regularizer** 缓解单步梯度上升失效；<br>- **PAC‑Bayes** 理论证明可降低泛化误差。 | 在 CIFAR、ImageNet 上对 **ResNet / ViT** 均提升分类性能。 |
| **[5] The Truth is in There: Improving Reasoning in Language Models with Layer‑Selective Rank Reduction** | 提出 **LASER**：在已训练 LLM 上 **选择性降秩** 高层权重，提升推理表现且不增参数。 | - **后训练** 操作，无需额外数据；<br>- 广泛实验显示对多模型、多数据集均有效。 | 在多语言、推理任务上显著提升准确率，提供 **降秩机制解释**。 |
| **[6] Automatic Curriculum Learning with Gradient Reward Signals** | 将 **梯度范数** 作为教师模型的奖励信号，引导 **自动课程学习**（ACL）在 DRL 环境中动态调整难度。 | - 梯度范数捕捉学习进度的细粒度信息；<br>- 在 **PointMaze、AntMaze、AdroitHandRelocate** 上
