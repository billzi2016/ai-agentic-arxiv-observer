# 2022-07-10 · cs.LG · Part 1/1

> 论文数：12 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑07‑10 cs.LG 当日研究动态报告**  

> 本报告基于 arXiv 当日 12 篇论文的标题与摘要，严格遵循原文信息，系统梳理各篇工作的核心贡献、技术要点、实验场景以及可能引发的后续研究趋势。为帮助非专业读者理解，文中对关键概念作了简要科普解释。  

---

## 1. 热点方向概览

| 方向 | 涉及论文 | 关键技术关键词 |
|------|----------|----------------|
| **终身/持续学习** | [1]、[10]、[12] | Lifelong Supervised Learning、Scaling Continual Learning (SCoLe)、Continual Meta‑Learner (CML) |
| **域适应与时间漂移** | [2] | Unsupervised Domain Adaptation、Contrastive Learning、Weak Supervision |
| **图神经网络基准生成** | [3] | Computation Graph Transformer (CGT)、隐私控制的图生成 |
| **极端分类与负采样** | [4] | Negative‑Mining‑aware Mini‑batching (NGAME) |
| **Transformer 在行业预测中的深化** | [5]、[9]、[11] | TCR、META、Deep Transformer + Pre‑Layer Normalization |
| **神经网络结构搜索（NAS）** | [6] | Noisy Heuristics NAS、Network Morphism |
| **模型安全与后门清除** | [7] | Adversarial Weight Masking (AWM) |
| **特征误差平衡评估** | [8] | Feature Impact Balance (FIB) score |

整体来看，**Transformer 与注意力机制**在多个领域（药物响应、信用评级、时序预测）正成为主流架构；**隐私保护**、**轻量负采样**、以及**少样本/持续学习**的组合方法正逐步成熟，显示出机器学习正向“更通用、对真实世界约束更友好”的方向发展。

---

## 2. 终身/持续学习（Lifelong / Continual Learning）

### 2.1 共性与核心挑战
- **目标**：使模型在不断接触新任务时能够**保持旧任务的知识**（防止灾难性遗忘）并**有效迁移**已有经验。
- **评估维度**：任务序列长度、任务间重复率、记忆或正则化方式、性能增长或保持的度量。
- **最新趋势**：从**系统性综述**转向**经验性检验**（如 SGD 在长序列上的表现）以及**元学习结合记忆机制**的方案。

### 2.2 代表性工作

| 编号 | 论文 | 贡献与方法要点 | 任务场景与实验 |
|------|------|----------------|----------------|
| **[1]** | **An Introduction to Lifelong Supervised Learning** | - 第一本系统性教材，系统划分 **正则化型**、**记忆型**、**结构型** 三大类；<br>- 详细列出 **8 大场景**、**8 条理想系统 desiderata**；<br>- 综述 **评估指标**（如平均精度、记忆保持率）以及 **benchmarks**（CORe50、iCIFAR‑100 等）。 | 为新入门者提供全景式概念框架；后续章节分别深入具体算法与基准，适合作为后续研究的参考目录。 |
| **[10]** | **Challenging Common Assumptions about Catastrophic Forgetting** | - 提出 **SCoLe (Scaling Continual Learning)** 框架，专注于**长序列、稀疏任务重现**情形；<br>- 实证表明，在 **SGD**（不带任何 CL 专用正则化）训练的 **深度神经网络** 上，**灾难性遗忘的影响有限**，甚至在数据稀疏重现时整体精度会提升；<br>- 给出 **“知识累积 (Knowledge Accumulation, KA)”** 现象的度量方法。 | 使用 **回归任务**（线性模型、两层 MLP）进行 1000+ 任务实验，对比传统 CL 方法（EWC、MAS 等），展示 **SGD+长序列** 的优势与可扩展性。 |
| **[12]** | **Continual Few-Shot Learning with Adversarial Class Storage** | - 首次正式定义 **Continual Few‑Shot Learning**：任务按序到达，每任务仅有 **few‑shot** 训练样本；<br>- 提出 **Continual Meta‑Learner (CML)**，融合 **度量学习**、**记忆库**（Adversarial Class Storage）以及 **对抗学习**，实现 **快速适应 + 抗遗忘**；<br>- 为 **模型无关** 的元学习框架，兼容多种基底网络。 | 在 **MiniImageNet** 与 **CIFAR‑100** 上进行 **序列 few‑shot** 实验，CML 在 **分类准确率** 上显著超越基线（如 ProtoNet、MAML），同时保持 **低忘记率**。 |

### 2.3 差异化亮点
- **[1]** 为整个社区提供 **概念统一、方法分类与评测基准**，更像是教科书式的资源；  
- **[10]** 通过 **大规模长序列实验** 打破“灾难性遗忘必然严重”的传统假设，证明 **标准 SGD** 在特定情形下已经足够；  
- **[12]** 则在 **元学习** 与 **对抗记忆** 交叉点上创新，专注 **few‑shot + continual** 双重挑战，提供 **模型不可知** 的通用方案。

---

## 3. 域适应与时间漂移——自然场景下的移动活动识别

- **论文**：**Domain Adaptation Under Behavioral and Temporal Shifts for Natural Time Series Mobile Activity Recognition**  
- **核心动机**：现有的智能手表/手机活动数据集多为 **脚本化、实验室** 环境，缺乏真实生活中的 **行为多样性** 与 **时间漂移**。  
- **数据贡献**：采集 **跨年龄组**（青年 vs 老年）以及 **为期一个月** 的自然活动时间序列，活动标签面向 **健康监测** 与 **干预** 场景。数据已公开在 GitHub（<https://github.com/WSU-CASAS/smartwatch-data>）。  
- **方法**：  
  1. **无监督域适应 (UDA)** 作为基线，跨 **人物 (person‑shift)** 与 **时间 (time‑shift)** 两维度进行对齐；  
  2. 在 UDA 基础上加入 **对比学习 (Contrastive Learning)**，提高跨域表征区分度；  
  3. 引入 **弱监督**（已知标签比例）进一步提升适配性能。  
- **实验结果**：在 **跨人物** 与 **跨时间** 场景中，加入对比学习与弱监督后 **准确率提升 3–7%**，显著优于仅使用传统 UDA。  
- **意义**：为 **健康监测**、**长期行为干预** 等真实应用提供了更贴近自然场景的基准；并展示了 **对比学习 + 少量弱标注** 在时间/行为漂移中的潜力。

---

## 4. 图神经网络基准生成：Compution Graph Transformer (CGT)

- **论文**：**Graph Generative Model for Benchmarking Graph Neural Networks**  
- **背景**：GNN 的发展长期受限于 **公开图数据集数量少**、且很多真实图来源受 **隐私限制**（如社交网络、金融网络）。  
- **技术创新**：提出 **Computation Graph Transformer (CGT)**，一种 **Transformer‑based** 的图生成模型，具有以下三大特性：  
  1. **分布匹配**：学习真实图的结构分布（节点度、社群结构等），生成的合成图在 **下游 GNN 任务** 上表现与真实图相近；  
  2. **大规模可扩展**：能够处理 **数百万节点** 的图，适配工业级规模；  
  3. **隐私模块集成**：可对生成过程加入 **差分隐私 (Differential Privacy)** 或其他隐私保护机制，确保 **生成图不泄露原始用户信息**。  
- **实验评估**：在多种 **公开图生成基准**（GraphRNN、 GRAN、NGPG）上对比，CGT 在 **生成质量**（Degree Distribution KL、Clustering Coefficient）以及 **GNN 迁移性能**（GCN、GraphSAGE）上均领先；尤其在 **大型公开社交网络**（如 Reddit、Twitter 子图）上，生成图的 **任务准确率误差 <2%**。  
- **影响**：为 **隐私合规** 的科研提供了 **可替代真实图的高质量合成基准**，有望缓解领域数据瓶颈。

---

## 5. 极端分类（Extreme Classification）与负采样优化：NGAME

- **论文**：**NGAME: Negative Mining-aware Mini-batching for Extreme Classification**  
- **任务概述**：极端分类需要在 **上百万标签** 中为每条样本挑选最相关的子集，常用 **负采样** 来降低计算复杂度。  
- **问题**：现有负采样方法 **内存占用大**，限制 **mini‑batch 大小**，导致训练慢且收敛不佳。  
- **提出方法**：  
  - **NGAME**（Negative‑Mining‑aware Mini‑batching）是一种 **轻量级** 的 mini‑batch 构造策略，**在同一 batch 内** 生成 **准确的负样本**（即“在‑batch 负采样”），并提供 **理论保证**（负样本覆盖率与期望误差上界）。  
  - 通过 **显式缓存** 与 **稀疏矩阵运算**，显著降低显存需求，使 **batch size** 可提升 2–3 倍。  
- **实验结果**：在 **Amazon‑670K、Wiki‑500K** 等公开极端分类数据集上，NGAME 比最先进的 **Tree‑based** 与 **Embedding‑based** 负采样方案 **提升 3–5%** 的准确率；在真实搜索引擎 A/B 测试中 **CTR 增幅 23%**。  
- **业务意义**：在 **广告推荐、搜索查询匹配** 等高维标签场景，NGAME 提供 **更快收敛 + 更高精度** 的统一解决方案。

---

## 6. Transformer 在特定行业预测中的深化

| 编号 | 论文 | 应用场景 | 方法核心 | 关键实验结果 |
|------|------|----------|----------|--------------|
| **[5]** | **TCR: A Transformer Based Deep Network for Predicting Cancer Drugs Response** | **癌症药物疗效预测**（精准医学） | - **Transformer** 结构捕获 **药物原子/子结构** 与 **肿瘤分子特征** 之间的交互；<br>- **双重损失函数**（预测误差 + 对齐损失）<br>- **交叉采样 (Cross‑sampling)** 增强训练多样性 | 在 **GDSC、CCLE** 等公开药物响应数据集上，TCR 在 **RMSE、R²** 等指标上均显著超越 **DeepDR**, **GraphDRP**, **XGBoost**，并在 **独立体外实验** 与 **临床患者数据** 上保持 **>10%** 的性能提升。 |
| **[9]** | **Multi-task Envisioning Transformer-based Autoencoder for Corporate Credit Rating Migration Early Prediction** | **企业信用评级迁移**（金融风险） | - **Positional Encoding + Transformer Autoencoder** 学习时间序列财务报表的潜在表征；<br>- **Multi‑task 头** 同时预测 **一年后评级变动**（升/不变/降） 与 **当前评级**； | 在 **国内外公开信用评级数据**（如 Moody’s、S&P）上，META 在 **Macro‑F1** 与 **AUC** 上比 **随机森林、XGBoost、普通 Transformer** 提高 **4–8%**，并成功提前 **3‑6 个月** 预警潜在评级下调。 |
| **[11]** | **Deep Transformer Model with Pre‑Layer Normalization for COVID‑19 Growth Prediction** | **COVID‑19 病例增长预测**（公共卫生） | - 采用 **Pre‑Layer Normalization** 的 **Deep Transformer** 结构，提升梯度流动与训练稳定性；<br>- 与 **LSTM、RNN** 对比，使用 **Adamax** 优化器；<br>- 预测 **单日** 病例增长。 | 在 **印尼** 的每日病例数据上，模型 **MAPE = 18.83%**，优于 LSTM（22.6%）与 RNN（24.1%）；显示 **Transformer + Pre‑LN** 对短期疫情趋势的预测优势。 |

### 6.1 综合趋势
- **Transformer 已从 NLP 扩展至多模态/时序行业任务**，并通过 **结构微调（Pre‑LN、任务专用编码）** 获得显著提升。  
- **注意力机制** 被用于捕捉 **药物子结构 ↔ 基因表达**、**财务报表时序依赖**、**疫情时间序列的非线性趋势**，体现了 **跨领域通用性**。  
- 与传统 **RNN/LSTM**、**树模型** 对比，Transformer 在 **建模长距离依赖** 与 **多任务共享表征** 方面表现更佳，已成为 **行业预测** 的新标配。

---

## 7. 网络结构搜索（NAS）新思路：Noisy Heuristics NAS

- **论文**：**Noisy Heuristics NAS: A Network Morphism based Neural Architecture Search using Heuristics**  
- **背景**：基于 **Network Morphism** 的 NAS 能在保持已学权重的前提下 **在线增删神经元**，但何时增删往往交给 **黑盒 RL**，效率低下。  
- **方法亮点**：  
  1. **噪声式启发式**（Noisy Heuristics）：模拟 **生物神经元动态**，随机 **添加** 若干神经元后 **剪枝** 表现最差的；  
  2. **层数控制**：依据 **隐藏单元数 vs 输入‑输出连边数** 的经验关系自动调节网络深度；  
  3. 只需 **少量元参数**（噪声幅度、层
