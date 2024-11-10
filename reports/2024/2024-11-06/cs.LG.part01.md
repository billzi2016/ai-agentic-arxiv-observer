# 2024-11-06 · cs.LG · Part 1/1

> 论文数：69 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑11‑06 **cs.LG** 当日研究动态报告  

> 本报告基于 69 篇当日提交的论文标题与摘要，严格按实录进行归纳与解读。所有模型、数据集、方法名均保留原英文写法，未出现的内容绝不推断。报告分为若干热点方向，每个方向先给出整体趋势概览，随后列出代表性工作，最后指出该方向的创新亮点与可能的后续研究路线。旨在让非专业读者也能快速把握核心贡献，同时为研究者提供高信息密度的技术梳理。

---

## 1. 联邦学习（Federated Learning）与隐私保护  

### 1.1 趋势概览  
- **个性化 VS 全局泛化**：传统 FL 强调全局模型一致性，导致客户端数据异构时出现**灾难性遗忘**；最新工作通过**知识蒸馏**或**标签分布感知**来兼顾个性化与全局泛化。  
- **安全防御**：针对 **梯度重建攻击** 与 **后门/中毒攻击** 提出理论下界驱动的 **最优防御**（噪声、剪枝）以及 **延迟中毒**（通过 Hessian 奇异化实现高度隐蔽）。  
- **实际应用与基准**：围绕 **文档视觉问答（Document VQA）**、**高斯过程/深度网络代理模型** 等真实业务场景，开启了 **隐私‑通信‑效能三位一体** 的系统评估。  

### 1.2 代表性论文  

| 编号 | 题目 | 关键贡献 | 任务/场景 | 数据/评估 |
|------|------|----------|-----------|-----------|
| **[1]** | Towards Personalized Federated Learning via Comprehensive Knowledge Distillation | 引入 **全局模型 + 历史模型** 作为教师，对本地模型进行 **双向知识蒸馏**，缓解灾难性遗忘并提升个性化模型的整体性能。 | 个性化 FL（跨客户端异构数据） | 多个公开数据集的实验表明显著优势。 |
| **[13]** | NeurIPS 2023 Competition: Privacy Preserving Federated Learning Document VQA | 组织 **PFL‑DocVQA** 竞赛，提供真实 **发票图像** 数据集，鼓励在 **差分隐私** 与 **通信压缩** 双重约束下训练文档 VQA 模型。 | 文档 VQA（多模态问答） | 通过 fine‑tune 预训练多模态生成模型完成任务。 |
| **[24]** | Overcoming label shift with target‑aware federated learning | 提出 **FedPALS**，在服务器端利用目标域标签分布进行 **加权聚合**，实现 **标签分布偏移（label shift）** 场景下的无偏更新。 | 图像分类的 FL（目标域标签分布已知） | 在数个图像分类基准上显著优于传统 FL。 |
| **[18]** | Optimal Defenses Against Gradient Reconstruction Attacks | 为 **梯度重建攻击** 推导了 **重建误差下界**，并依据该下界定制 **噪声注入** 与 **梯度剪枝** 的最优防御策略，实现 **隐私‑效用最优平衡**。 | FL 中的梯度泄露防御 | 实验验证防御优于传统 Gradient Noise 与 Pruning。 |
| **[8]** | Can Graph Neural Networks Expose Training Data Properties? An Efficient Risk Assessment Approach | 研究 **图属性推断攻击**，利用 **模型近似**（编辑距离衡量多样性 + 理论误差界）在仅训练少量真实模型的情况下生成大量 **shadow model**，显著提升攻击效率。 | GNN 隐私风险评估 | 在 6 项真实网络任务上提升攻击精度 2.7% / ROC‑AUC 4.1%，速度提升 6.5×。 |
| **[19]** | Deferred Poisoning: Making the Model More Vulnerable via Hessian Singularization | 提出 **延迟中毒（Deferred Poisoning）**：在训练/验证阶段保持正常表现，仅在模型的 **Hessian 奇异化**（高局部曲率）后，使其对微小扰动极度脆弱。 | 深度模型的中毒攻击 | 在图像分类任务上实现高隐蔽性与低鲁棒性。 |
| **[8]** + **[18]** 共同体现了 **“攻击‑防御对策交叉进化”** 的新趋势：从 **理论误差下界** 出发设计防御，从 **模型近似** 提升攻击效率。 |

### 1.3 可能的后续方向  
- 将 **知识蒸馏** 与 **差分隐私** 结合，探索 **蒸馏‑噪声双重防御**；  
- 在 **标签转移** 场景进一步引入 **目标感知的自适应学习率**；  
- 针对 **后门/中毒**，利用 **Hessian 结构** 的可解释性进行主动检测。

---

## 2. 图神经网络（Graph Neural Networks）与图相似/图推理  

### 2.1 趋势概览  
- **表达能力提升**：通过 **源‑目标标识**（Source‑Target Identification）实现对 **动态交互强度**（node affinity）的建模，克服传统 TGNs 只能捕获结构信息的局限。  
- **结构感知加强**：在 **图匹配** 与 **图相似度学习** 中加入 **边特征** 与 **跨图结构感知**（assignment graph convolution），显著提升 GED 回归与相似度评分的准确性。  
- **鲁棒性**：针对 **标签稀疏/噪声**，提出 **粗细划分（Coarse‑Fine）** 与 **图重构** 的双层处理，提高在噪声标签下的半监督节点分类性能。  
- **基准重审**：对 **GAE** 进行系统化调参后发现其在 **链接预测** 上可与最新模型匹敌，提示 **老方法的潜在价值**。  

### 2.2 代表性论文  

| 编号 | 题目 | 关键创新 | 任务/场景 |
|------|------|----------|-----------|
| **[3]** | Enhancing the Expressivity of Temporal Graph Networks through Source‑Target Identification | 证明 **TGNs** 不能表示 **持久预测 / 移动平均**，并通过在每个交互消息中加入 **source‑target ID**（TGNv2）实现这些自回归模型的等价表达，显著提升 **动态节点亲和度预测**。 |
| **[6]** | SEGMN: A Structure‑Enhanced Graph Matching Network for Graph Similarity Learning | 引入 **Dual Embedding Learning**（加入相邻边向量）和 **Structure Perception Matching**（在 assignment graph 上卷积），在 GED 回归任务上领先 SOTA，模块化设计可提升其他基线 up to 25%。 |
| **[17]** | Graph Neural Networks with Coarse‑ and Fine‑Grained Division for Mitigating Label Sparsity and Noise | 采用 **GMM‑based 粗划分** 将标签分为干净/噪声两类，随后通过 **Clean‑label‑oriented link** 将未标节点连到干净标签节点，并在 **细划分** 阶段提供精细监督，显著提升在噪声/稀疏标签下的节点分类鲁棒性。 |
| **[27]** | Reconsidering the Performance of GAE in Link Prediction | 对 **Graph Autoencoders** 进行系统调参与最新技巧融合，证明其在 **ogbl‑ppa** 上达 **Hits@100=78.41%**（SOTA），并提供了提升原因的细粒度分析。 |
| **[42]** | Multi‑branch Spatio‑Temporal Graph Neural Network For Efficient Ice Layer Thickness Prediction | 将 **GraphSAGE** 与 **时间卷积** 组合成多支路结构，专注于 **极地冰层厚度** 预测，较传统 **融合时空 GNN** 在精度与效率上均有提升。 |
| **[48]** | Equivariant Graph Network Approximations of High‑Degree Polynomials for Force Field Prediction | 基于 **SE(3)×Sₙ** 对称性，引入 **PACE**（edge booster + ACE），能够近似更高阶 **等变多项式**，在原子能量/力场基准上实现 **SOTA** 泛化。 |
| **[45]** | Weighted Sobolev Approximation Rates for Neural Networks on Unbounded Domains | 虽非 GNN，但提供 **加权 Sobolev** 框架，解释了 **浅层网络** 在 **无界域** 与 **衰减权** 下的近似速率，为后续 **图结构函数** 的理论分析奠基。 |
| **[25]** (虽为强化学习) 中也使用图结构的 **转移动态**（源‑目标识别）思路进行 **跨域迁移**。 |

### 2.3 可能的后续方向  
- 将 **源‑目标标识** 融入 **跨图匹配**（如 SEGMN）以统一节点亲和度与相似度学习。  
- 对 **边特征** 与 **高阶等变多项式** 进行 **自监督预训练**，提升在 **小样本** 与 **噪声标签** 场景的鲁棒性。  
- 基于 **GAE 重评** 结果，探讨 **轻量化图嵌入** 与 **大规模图推理** 的协同优化。

---

## 3. 时间序列、时空预测与自动化建模  

### 3.1 趋势概览  
- **分解‑集成** 成为提升 **交通流** 与 **多变量时间序列** 预测的核心手段；  
- **模块化 pipeline**（解耦 **缺失值插补** 与 **下游任务**）在 **PyPOTS** 上验证了 **高灵活性** 与 **可复用性**；  
- **多尺度、多模态** 设计（如 **Species Distribution Modeling**）能在 **空间尺度不确定** 时自动学习最优表示；  
- **自动化搜索**（如 **Fully Automated Correlated Time Series Forecasting**, **N‑gram‑speculative decoding**）显著压缩 **搜索/训练时间**，实现 **分钟级** 部署。  

### 3.2 代表性论文  

| 编号 | 题目 | 核心方法 | 重点实验/数据 |
|------|------|----------|----------------|
| **[2]** | An Experimental Study on Decomposition‑Based Deep Ensemble Learning for Traffic Flow Forecasting | 对比 **分解‑基** vs **原始序列** ensemble，证明前者在 3 条交通数据集上表现更佳，但对 **聚合策略** 与 **预测时段** 敏感。 |
| **[34]** | Modular Deep Learning for Multivariate Time‑Series: Decoupling Imputation and Downstream Tasks | 在 **PyPOTS** 框架下，分别评估 **6 种 imputation** 与 **7 种预测** 模型的 **模块化组合**，展示解耦后仍保持高精度并提升可重用性。 |
| **[39]** | Multi‑Scale and Multimodal Species Distribution Modeling | 采用 **late‑fusion** 与 **多尺度特征学习**，在 **GeoLifeCLEF 2023** 基准上证实 **多模态 + 多尺度** 能提升分布预测准确度。 |
| **[63]** | Fully Automated Correlated Time Series Forecasting in Minutes | 提出 **数据驱动的搜索空间裁剪 + 零样本搜索 + 快速参数适配** 三段式自动化框架，在 7 个基准上实现 **SOTA** 精度且搜索时间仅数分钟。 |
| **[64]** | FLEXtime: Filterbank learning to explain time series | 将 **频带滤波器组** 视作解释单元，学习最优频带组合以解释模型预测，显著优于传统基于时间步的显著性图。 |
| **[68]** | SPADE: Split Peak Attention DEcomposition | 通过 **Peak Attention** 与 **masked convolution** 两支路分别处理 **峰值事件** 与 **常规需求**，在全球零售大数据上提升 **后峰期（PPE）** 预测 4.5%。 |
| **[21]**（内容‑风格可辨识）虽聚焦 **跨域无对齐数据**，其 **跨域潜在分布匹配** 方法同样适用于 **多模态时序特征对齐**。 |
| **[20]**（MDLformer）提出 **最小描述长度 (MDL)** 作为搜索目标，可用于 **符号回归**，但其 **MDLformer** 估计器本质上是一种 **时序模型**，对长序列的压缩学习具启发。 |

### 3.3 可能的后续方向  
- 将 **分解‑集成** 与 **多尺度特征** 结合，针对 **季节性/突发性**（如 PE）事件实现更细粒度的 **分支预测**；  
- 在 **模块化 pipeline** 中加入 **自监督预训练**（如 **MDLformer**）提升缺失值插补的表达能力；  
- 进一步探索 **学习‑无‑草稿模型**（N‑
