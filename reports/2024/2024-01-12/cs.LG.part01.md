# 2024-01-12 · cs.LG · Part 1/1

> 论文数：28 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑01‑12 cs.LG 研究动态报告**  
（共 28 篇论文，涵盖公平决策、知识蒸馏、医疗智能、可靠性量化、联邦学习、图神经网络、自动机器学习、强化学习等热点）

---

## 1. 动态系统中的公平与个性化决策  
### 1.1 共同关注点  
- **动态环境**：传统公平机器学习假设数据分布是固定的；这些工作把**序列决策**、**用户行为随时间演化**纳入建模。  
- **马尔可夫决策过程 (MDP)**：统一的数学框架，用来描述决策对后续分布的影响。  
- **个体化 VS 监管约束**：在医疗、自动驾驶等高风险场景，需要在**少量可解释政策**与**个性化需求**之间取得平衡。

### 1.2 代表性论文  

| 论文 | 关键贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|------------|
| **[1] Striking a Balance in Fairness for Dynamic Systems Through Reinforcement Learning** | 首次在 **MDP** 上系统化**传统公平**（如 Demographic Parity）与**长期公平**的冲突，提出兼顾二者的 RL 框架。 | 同时使用 **pre‑processing**（数据层面）和 **in‑processing**（策略层面）两种手段；通过 **多目标强化学习** 在效用与公平之间寻找 Pareto 前沿。 | 3 个真实业务案例（信贷、招聘、调度）验证了 **效用‑公平‑长期收益** 的三方平衡。 |
| **[9] Personalized Reinforcement Learning with a Budget of Policies** | 引入 **represented MDP (r‑MDP)**：用 **有限代表策略集合** 为大规模用户提供个性化；用 **K‑means** 思想进行用户‑策略匹配。 | 两种 **深度 RL** 算法：①基于策略梯度的 **代表策略学习**，②基于 **策略聚类** 的 **预算分配**；理论上给出 **社会福利** 的上界。 | 在模拟医疗与自动驾驶环境中，展示即使策略预算仅为 5‑10% 也能实现 **显著个性化** 与 **高总效用**。 |
| **[27] Open RAN LSTM Traffic Prediction and Slice Management using Deep Reinforcement Learning** | 把 **LSTM** 预测与 **分布式深度强化学习 (DDRL)** 融合到 **Open RAN (ORAN)** 切片管理中，形成 **prediction rApp + control xApp** 双层结构。 | 通过 **分布式 Actor‑Critic** 共享经验，利用 **预测 rApp** 为 RL 决策提供未来流量信息。 | 仿真表现出 **QoS 违规率** 降低约 40%，展示在 5G/6G 场景下 **实时切片调度** 的可行性。 |

### 1.3 趋势解读  
- **MDP‑基准化**：未来可能出现统一的 **公平‑RL 基准库**，帮助研究者比较 **短期效用** 与 **长期公平** 的权衡。  
- **策略预算**概念将渗透到 **监管合规** 和 **资源受限** 的实际系统中，尤其在 **医疗** 与 **车联网**。  
- **预测‑决策闭环**（如 LSTM → DRL）已被证实提升 **网络切片**、**流量调度** 的鲁棒性，预计在 **边缘计算** 场景继续深化。

---

## 2. 知识蒸馏与跨域迁移  

| 论文 | 主要贡献 | 方法细节 | 实验要点 |
|------|----------|----------|----------|
| **[2] An Empirical Investigation into the Effect of Parameter Choices in Knowledge Distillation** | 大规模 **13 个数据集、4 类 NLP 任务、3 种学生规模** 的系统实验，首次量化 **KD 参数**（MSE vs KL‑divergence等）对学生性能的整体影响。 | 通过 **网格搜索** 与 **统一实验平台**，提出一种 **跨任务、跨模型** 的 **单一最优配置**，显著降低了调参成本。 | 结果表明 **KL‑divergence** 在多数任务上略优；提供 **可复用的基准配置** 供后续工作直接使用。 |
| **[22] Direct Distillation between Different Domains (4Ds)** | 提出 **一阶段** 知识蒸馏跨域方案，摆脱传统 **两阶段（先域适应后蒸馏）** 的高计算开销与误差累积。 | 设计 **基于 Fourier 变换的可学习适配器** 将 **域不变** 与 **域特定** 知识分离；使用 **fusion‑activation** 将不变知识直接注入学生网络。 | 在 **DomainNet、Office‑Home** 等四大基准上，4Ds 超越最先进的 **UDA‑KD** 组合，且训练时间降低 **≈30%**。 |

### 2.1 趋势解读
- **跨域蒸馏**已从“先对齐后蒸馏”转向“同步适配”，预计会出现更多 **频域/空间域混合适配器**（如 Fourier、Wavelet）。  
- 大规模 **参数敏感性实验**（如[2]）为 **KD 工程化** 提供了统一的 **配置指南**，有望催生 **KD 自动调参工具**。

---

## 3. 医疗/生物信息学中的知识驱动机器学习  

### 3.1 综述与方法框架  
- **[3] Knowledge‑Informed Machine Learning for Cancer Diagnosis and Prognosis: A review** 系统回顾了 **临床、影像、分子、治疗** 四类癌症数据，并梳理了 **本体、路径、文献图谱** 等 **知识表示形式**（图、规则、嵌入）以及 **前置、嵌入、后置** 三类融合策略。为后续工作提供了 **统一概念图谱**。

### 3.2 关键技术论文  

| 论文 | 任务 | 创新点 |
|------|------|--------|
| **[11] Optimizing Feature Selection for Binary Classification with Noisy Labels: A Genetic Algorithm Approach** | 在 **噪声标签** 环境下的 **二分类**（乳腺癌、ADNI） | 提出 **Noise‑Aware Multi‑Objective Feature Selection GA (NMFS‑GA)**，同时优化 **准确率** 与 **解释性**（特征数）。实验显示在 **噪声比例 30%** 时仍保持 **>5%** 的准确率提升。 |
| **[12] Treatment‑Aware Hyperbolic Representation Learning for Causal Effect Estimation with Social Networks** | **因果效应（ITE）估计**，利用社交网络结构 | 首次在 **双曲空间**（Poincaré ball）中学习隐藏混杂因子；加入 **Treatment‑Aware 关系识别模块**，捕获同治疗邻居的相似性。实验在 **CiteSeer‑T** 与 **Synthetic Scale‑Free** 数据集上显著超越 Euclidean GNN 基线。 |
| **[17] SeizNet: An AI‑enabled Implantable Sensor Network System for Seizure Prediction** | **癫痫发作预测**（iEEG + ECG） | 端侧 **深度模型** 通过 **模型压缩 + 低功耗推理** 实现 **99%** 准确率；采用 **多模态融合** 与 **个体化校准**，显著优于单模态或全局模型。 |
| **[26] Analyses and Concerns in Precision Medicine: A Statistical Perspective** | **精准医学** 中统计方法的全景综述 | 从 **预测模型、机器学习、可视化** 三大维度阐述 **多源 EHR/基因组** 数据的统计挑战；强调 **隐私/伦理** 与 **AI/ML 融合** 的未来方向。 |
| **[28] Minimally Supervised Learning using Topological Projections in Self‑Organizing Maps** | **参数预测**（工业、医学）在 **标签极少** 情境 | 先在 **未标记数据** 上训练 **SOM**，再用少量标记点在 **U‑matrix** 上进行 **拓扑最短路径投影**；在 **电力系统、医学诊断** 数据上显著优于 **线性回归、GP、深度网络**。 |

### 3.3 趋势解读  
- **知识融合**（本体/图谱）与 **深度表征** 的融合正从 **后置校正** 向 **前置、嵌入式** 迁移，尤其在 **因果推断** 与 **癌症诊断** 场景。  
- **双曲空间** 正成为处理 **尺度自由**（scale‑free）网络的首选嵌入方式；未来可能出现 **混合欧—双曲 GNN**。  
- **极少标签学习**（SOM + 拓扑投影）展示了 **半监督/自监督** 在高成本医学标注中的潜力。

---

## 4. 可靠性与不确定性量化  

| 论文 | 目标 | 方法 |
|------|------|------|
| **[4] Uncertainty quantification for probabilistic machine learning in earth observation using conformal prediction** | 为 **Earth Observation (EO)** 提供 **后验** 不确定性估计，提升决策可信度。 | 将 **模型无关的 Conformal Prediction** 集成到 **Google Earth Engine (GEE)** 工作流，支持 **回归/分类**（Dynamic World、GEDI 等），并提供 **Python / GEE 插件**。实验表明置信区间覆盖率接近 **95%**，且计算开销与原模型相当。 |

### 4.1 趋势解读  
- **Conformal Prediction** 正从学术工具转向 **行业平台**（如 GEE），预计在 **遥感监测、气候预警** 中成为标准配套。  
- **模型不可知** 的不确定性估计将与 **可解释性**、**公平性** 共同构成 **可信 AI** 的三大基石。

---

## 5. 联邦学习与分布式表征  

| 论文 | 场景 | 创新点 |
|------|------|--------|
| **[5] Heterogeneous LoRA for Federated Fine‑tuning of On‑Device Foundation Models** | **On‑Device FM**（≤ 10 B 参数）在 **数据/系统异构** 环境下的微调 | 提出 **HetLoRA**：在客户端使用 **不同秩的 LoRA**，通过 **自剪枝** 与 **稀疏加权聚合** 实现 **快速收敛** 与 **更佳精度**；实验在 **NLU & CV** 任务上超越同质 LoRA。 |
| **[16] CCFC: Bridging Federated Clustering and Contrastive Learning** | **联邦聚类**（高维数据） | 首创 **Cluster‑Contrastive** 表征学习模块，之后在 **联邦聚合** 中使用 **对比损失**；显著提升 **NMI**（最高提升 0.4155），并具备 **设备失效容错** 能力。 |

### 5.1 趋势解读  
- **参数高效微调**（LoRA、HetLoRA）将成为 **移动端/边缘** 设备上 **大模型** 的主流方案。  
- **对比学习** 正被引入 **联邦聚类** 与 **联邦表征学习** 中，以解决 **高维非标记数据** 的聚类挑战。

---

## 6. 图神经网络与动态图学习  

### 6.1 统一主题  
- **动态图 (Dynamic Graph)** 与 **自监督多任务** 正成为提升 **图嵌入质量** 的热点。  
- **评测基准缺失**（如[13]）已被明确指出，推动统一 **benchmark 框架** 的需求。

### 6.2 代表性工作  

| 论文 | 贡献 |
|------|------|
| **[6] Improving Graph Convolutional Networks with Transformer Layer in social‑based items recommendation** | 在 GCN 之上加入 **Transformer 编码器**，利用 **自注意力** 重排列特征空间，提升 **链接预测** 效果。 |
| **[13] A General Benchmark Framework is Dynamic Graph Neural Network Need** | 系统阐述 **动态图学习** 评测缺陷，呼吁建立 **统一基准**（包括时间切片、结构演变、下游任务）。 |
| **[14] Every Node is Different: Dynamically Fusing Self‑Supervised Tasks for Attributed Graph Clustering** | 通过 **门控网络** 为每个节点学习 **SSL 任务权重**，实现 **DyFSS**；在 5 个数据集上相较于多任务 SSL 提升 **8.66%** 的聚类准确率。 |
| **[21] Deep Manifold Graph Auto‑Encoder for Attributed Graph Embedding** | 引入 **Manifold VAE/AE**，在潜在空间保持 **Geodesic 相似度**，解决 **嵌入聚类** 中的 **crowding** 问题，实验表明在 **节点分类、链接预测** 上显著领先。 |
| **[18] Block Majorization Minimization with Extrapolation and Application to β‑NMF** | 虽聚焦 **非负矩阵分解**，但提出的 **BMMe** 框架可视为 **块式图模型** 的高效求解器，为 **动态图的稀疏表示** 提供潜在工具。 |

### 6.3 趋势解读  
- **Transformer 与 GCN 融合** 正在突破 **局部聚合瓶颈**，预测推荐系统中的 **社交关联**。  
- **自监督任务动态加权**（DyFSS）展示了 **节点异质性** 在聚类中的重要性，预计会出现 **更细粒度的任务调度器**。  
- **统一基准** 的呼声将推动社区组织 **Dynamic Graph Leaderboard**，促进公平比较。

---

## 7. 自动机器学习、元学习与优化加速  

| 论文 | 方向 | 关键技术 |
|------|------|----------|
| **[7] Automated Machine Learning for Positive‑Unlabelled Learning** | PU‑learning 自动化 | 两种 Auto‑ML 系统：**BO‑Auto‑PU**（贝叶斯优化） & **EBO‑Auto‑PU**（进化+贝叶斯混合），在 **60** 组 PU 数据集上显著优于手工方法。 |
| **[8] Batch‑ICL: Effective, Efficient, and Order‑Agnostic In‑Context Learning** | 大语言模型 ICL | 将 ICL 视为 **元优化**，提出 **Batch‑ICL**：对每个示例做 **1‑shot 前向**，聚合 **meta‑gradients**，消除示例顺序敏感；在多任务基准上超越大多数排序。 |
| **[15] Identifying Policy Gradient Subspaces
