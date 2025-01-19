# 2025-01-15 · cs.LG · Part 1/1

> 论文数：60 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑01‑15 cs.LG 研究动态报告**  
（共 60 篇最新论文，按研究热点归类，兼顾每篇核心贡献、方法特点、实验场景与潜在应用）

---

## Ⅰ. 数据属性、元学习与大模型训练效能  
### 1) 关键趋势  
- **数据属性**（尤其是 **Task2Vec** 度量的 **数据多样性**）正逐步被视为提升模型性能的第二大驱动力，仅次于数据规模与模型容量。  
- **元学习**（MAML）在利用数据多样性方面显示出比传统预训练更稳健的优势，提示未来大模型的训练策略可能从 “更多数据” 向 “更丰富的数据结构” 转移。  

### 2) 代表性工作  
| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **[1] Exploring the Efficacy of Meta‑Learning…** | 首次系统性量化 **数据多样性**（Task2Vec）与视觉模型准确率的相关性；在 12 个视觉数据集上对 **MAML** 与普通监督预训练进行对比。 | 通过 **R²=0.15‑0.42** 的相关系数展示多样性对准确率的正向影响；提出 **loss‑diversity** 的次要关联。 | 视觉分类（Omniglot、CIFAR‑FS、Aircraft 等）+ 多模型配置。 |
| **[33] Increasing Batch Size Improves Convergence…** | 通过理论推导证明 **递增批次大小** 能在 **SGD‑Momentum** 中最小化梯度范数的期望，从而加快收敛并降低计算成本。 | 给出 **线性收敛率** 的显式界，并提供 Python 实现。 | 典型深度网络的训练实验，验证批次递增的加速效果。 |

> **科普要点**：如果训练数据“更不一样”（多样），模型学到的知识更通用；而一次喂入太多相似样本会导致学习停滞。  

---

## Ⅱ. 生成式模型与分子/药物设计  
### 1) 关键趋势  
- **连续原子密度场** 与 **神经场（Neural Fields）** 成为 3D 分子生成的新表示；  
- **对比学习** 与 **线图（Line Graph）** 结合提升分子图的语义保持；  
- **相似度量与相对学习**（SQRL）在低数据 regime 中显著提升活性预测；  
- **药物安全（DDI）** 与 **多视图药物表征** 继续向可解释、风险感知方向发展。  

### 2) 代表性工作  
| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **[2] Score‑based 3D molecule generation with neural fields** | 提出 **FuncMol**：基于 **walk‑jump** 采样的连续原子密度场生成模型，可一次性生成全原子 3D 分子。 | 采用 **Langevin MCMC**（walk）+ 单步去噪（jump），实现 **10×** 以上采样加速；无需预设化学结构假设。 | Drug‑like 小分子与宏环肽生成实验。 |
| **[9] Molecular Graph Contrastive Learning with Line Graph** | 通过对 **分子图** 与其 **line graph** 进行对比，保证分子语义完整性。 | 引入 **Edge Attribute Fusion Patch** 与 **双局部对比损失**，解决 “hard negative” 问题。 | 多种分子属性预测基准，显著超越 SOTA view‑generation 方法。 |
| **[45] Similarity‑Quantized Relative Difference Learning** | 将分子活性预测转化为 **相似对的相对差学习**（SQRL），利用预先计算的相似度提升学习信号。 | 在 GNN 与其他网络上加入 **相似度量加权**，在低数据集上实现 **10‑15%** 的准确率提升。 | 公共药物活性数据集 + 企业内部数据。 |
| **[41] VECT‑GAN** | 为制药小样本表设计的 **Variationally Encoded Conditional Tabular GAN**，并在 **ChEMBL** 上预训练。 | 通过 **knowledge distillation** 与 **Tabular‑GAN** 结合，实现 **显著的回归性能提升**。 | 6 大制药数据集的特性预测与新聚合物合成实验。 |
| **[7] DNMDR** | 结合 **动态图网络** 与 **多视图药物表征**（共现 + DDI）实现安全的 **Medication Recommendation**。 | 构建 **加权快照序列**，并在动态图上共享训练；药物表示融合 **分子结构视图** 与 **交互视图**。 | 真实 EHR 数据集，PRAUC、Jaccard、DDI 率均显著领先。 |
| **[30] Digital Phenotyping for Adolescent Mental Health** | 用 **对比预训练 + 有监督微调** 融合主动／被动手机数据，预测多种青少年心理风险。 | 在 **Leave‑One‑Subject‑Out** 设置下，四项任务（SDQ、失眠、自杀意念、饮食障碍）均取得 **0.67‑0.77** 的平衡准确率。 | 103 名英国青少年 14 天数据。 |

> **科普要点**：将分子视为连续的 “密度云” 或 “图‑线图配对”，能够让机器更自然地捕捉化学结构；而“相对差学习”则像是让模型学会“相似药物的活性差不多”，从而在数据稀缺时也不易出错。

---

## Ⅲ. 图神经网络（GNN）与对比学习——解释性、同质性与稀疏标签  
### 1) 关键趋势  
- **同质性（Homophily）** 仍是提升 GNN 表示的核心，尤其在 **异构图** 与 **异质性‑同质性混合** 的现实网络中。  
- **可解释性** 与 **对比学习** 通过 **生成式视图**（掩码、线图、伪负样本过滤）得到显著提升。  
- **少标签** 场景下，利用 **未标节点的同质性信息**（NormProp）可实现几乎无额外标注成本的高性能。  

### 2) 代表性工作  
| 论文 | 核心贡献 | 方法亮点 | 实验/任务 |
|------|----------|----------|-----------|
| **[5] Homophily‑aware Heterogeneous Graph Contrastive Learning** | 引入 **HGMS**：基于 **heterogeneous edge dropping** 与 **多视图自表达**，显式提升异构图的同质性。 | 通过 **自表达矩阵** 生成额外视图并剔除 **false negatives**。 | 多下游任务（节点分类、链接预测）上超越现有对比框架。 |
| **[8] Normalize Then Propagate (NormProp)** | 在 **few‑shot 半监督节点分类** 中，解耦 **向量方向** 与 **欧氏范数**，用同质性正则约束未标节点。 | 给出 **欧氏范数上界** 的理论分析；实现 **低计算复杂度**。 | 多公共图数据集 (Cora、Pubmed 等) 在 1‑%‑5‑% 标注率下 SOTA 表现。 |
| **[9] Molecular Graph Contrastive Learning with Line Graph**（同上） | 通过 **图‑线图对比** 保持分子语义，兼具解释性。 |
| **[31] ARMOR** | 揭示 **数据增强** 能显著削弱 **不可学习样本**（unlearnable examples）的防护效果；提出 **ARMOR** 通过 **非局部模块** 与 **动态步长** 抵御增强。 | 在 4 数据集 + 5 增强方式上，将模型在受保护数据上的准确率压低至 **<10%**。 |
| **[29] Graph Counterfactual Explainable AI via Latent Space Traversal** | 利用 **置换等变 VAE** 在 **潜在空间** 跨越分类边界生成 **图对抗解释**，兼顾结构离散性与属性连续性。 | 在 3 大图数据集上实现更高质量、更稳健的逆向解释。 |
| **[52] Enhancing Graph Representation Learning with Localized Topological Features** | 将 **Persistent Homology** 计算的拓扑特征注入 GNN，提升 **高阶结构** 表达能力。 | 提供 **端到端** 与 **分离式** 两种实现；在节点分类与链接预测上均取得 SOTA。 |
| **[58] Efficient Semi‑Supervised Adversarial Training via Latent Clustering‑Based Data Reduction** | 通过 **k‑means** 与 **guided diffusion** 在潜在空间挑选 **决策边界邻近** 的小规模补充数据，显著降低 SSAT 的数据与计算需求。 | 5‑10× 少量未标数据即可保持原有鲁棒性。 |

> **科普要点**：在社交网络、药物相互作用等图结构中，“相似的节点往往连在一起”，利用这一点可以让模型在只有少量标记的情况下也学好；而通过“生成对比视图”和“潜在空间行走”，我们可以让模型给出人类易懂的解释。

---

## Ⅳ. 联邦学习、持续学习与资源受限的分布式智能  
### 1) 关键趋势  
- **域漂移**（每个客户端拥有不同特征分布）仍是联邦学习的主要瓶颈，**原型学习**（Prototype）在 ** intra‑/inter‑domain** 两层次的融合成为新方向。  
- **资源受限**（算力、存储、标注率）对 **联邦持续学习（FCL）** 与 **分布式多臂赌博** 的可行性提出严峻挑战。  
- **模拟工具**（GLow、Flower）让研究者在 **无中心服务器** 环境下快速验证 **Gossip Learning** 的收敛与鲁棒性。  

### 2) 代表性工作  
| 论文 | 核心贡献 | 方法亮点 | 实验/任务 |
|------|----------|----------|-----------|
| **[4] Mitigating Domain Shift in Federated Learning via Intra‑ and Inter‑Domain Prototypes** | **I²PFL** 同时学习 **intra‑domain**（MixUp‑augmented）与 **inter‑domain**（加权）原型，显著提升跨域全局模型。 | 在 **Digits、Office‑10、PACS** 三大异构数据集上领先 2‑5% 的精度。 |
| **[24] Resource‑Constrained Federated Continual Learning** | 大规模基准评估 **FCL** 在 **存储/算力/标注率** 限制下的表现，发现现有方法几乎失效。 | 强调 **资源依赖** 需要从算法层面重新设计；提供 6 种数据集、两种增量学习场景的基准。 |
| **[57] GLow – A Novel, Flower‑Based Simulated Gossip Learning Strategy** | 将 **Flower** 框架扩展至 **Gossip Learning** 仿真，实现去中心化训练的快速原型评估。 | 在 MNIST、CIFAR‑10 上取得 **0.98 / 0.75** 的准确率，收敛与中心化/联邦方法相近。 |
| **[49] Towards Federated Multi‑Armed Bandit Learning for Content Dissemination using Swarm of UAVs** | 将 **Federated Multi‑Armed Bandit** 与 **UAV 内容缓存** 结合，实现灾区离线用户的动态内容分发。 | 提出 **Selective Caching Algorithm**，在多 UAV 规模实验中显著提升缓存命中率。 |
| **[32] Incrementally Learning Multiple Diverse Data Domains via Multi‑Source Dynamic Expansion Model** | **MSDEM** 使用 **多预训练骨干** 与 **动态可扩展注意力** 处理多源域增量学习，保持正向迁移。 | 在 5 大公开数据集上实现 SOTA 增量学习精度。 |

> **科普要点**：在移动手机、医院或无人机等边缘设备上，数据往往 “各自为政” 且算力有限，传统的“全局聚合 + 大模型”方案难以落地。通过 **原型聚合**、**动态注意力** 与 **轻量化仿真平台**，可以在保持隐私的前提下让分布式系统更聪明。

---

## Ⅴ. 大模型压缩、对齐与可解释性  
### 1) 关键趋势  
- **模型压缩**（共享权重、低精度）与 **对齐/安全**（RLHF‑misalignment、机器忘记）双管齐下，缓解 LLM 部署与监管压力。  
- **对齐误差** 的根源被认作 **Goodhart‑law** 效应，**后视（hindsight）模拟** 成为新型对齐信号。  

### 2) 代表性工作  
| 论文 | 核心贡献 | 方法亮点 | 实验/任务 |
|------|----------|----------|-----------|
| **[12] RLHS: Mitigating Misalignment in RLHF with Hindsight Simulation** | 通过在评估阶段提供 **模拟后果**（hindsight）解除评估者对 AI 预测的依赖，显著降低 RLHF 的系统性误对齐。 | 引入 **RLHS**，结合 **PPO** 与 **DPO**；在 **Marketplace、餐厅推荐、在线课程** 三场景中显著提升 TruthfulQA、HaluEval、TrustLLM 指标。 |
| **[15] SWSC: Shared Weight for Similar Channel** | 用 **K‑Means** 对 LLM 通
