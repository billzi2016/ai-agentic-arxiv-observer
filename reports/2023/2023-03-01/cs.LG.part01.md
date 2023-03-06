# 2023-03-01 · cs.LG · Part 1/1

> 论文数：47 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑03‑01 cs.LG 每日研究动态报告  

**数据来源**：本日 arXiv cs.LG 类别共 47 篇论文（标题+摘要）。  
**报告原则**：全部基于摘要原文信息撰写，严格不增删或捏造事实；专有名词、模型、数据集、方法名称均保留英文原文。报告面向非专业读者，兼顾科普性与信息密度。

---

## 一、热点方向总览  

| 方向 | 代表性论文（编号） | 关键技术/关键词 |
|------|-------------------|-----------------|
| **图神经网络与图结构学习** | 2、12、26、28、23 | Asymmetric Learning、Domain/Range‑aware loss、DeepGraph、Graph Diffuser、Lumos |
| **联邦学习 / 隐私保护** | 8、11、13、21、45、46、44 | Slack Federated Adversarial Training、FedScore、FLD、FairDRO、私有估计、后门去偏、Sponge 攻击 |
| **时间序列与序列建模** | 3、16、19、47、10 | DTW‑SiameseNet、TimeMAE、RePAD2、ViT‑ST、LANET |
| **分布式/去中心化训练与优化** | 5、9、20、24、25 | 统一动量框架 (UMP)、遗传算法挑选更新块、深度学习在 EMS/DMS、OmniForce AutoML、AdaSAM |
| **模型鲁棒性与安全** | 7、17、38、41、42、43、18、40、33、31、32 | 变换低秩正则、归因上界、低维子空间对抗、因果效应合成、ELBO 与 diffusion、SAC 收敛、深度 KS‑DFT、功能扩散、洪水映射、XAI 评估、DP‑ML 指南 |
| **强化学习 / 逆向强化学习** | 27、34、22、30、15、29 | LS‑IQ、懒惰 MBRL、ASP、MEGA‑DAgger、Conversational Contextual Bandits、时序分区奖励的 MAB |
| **组合/离散优化与大模型** | 22、28、36、47、40、42、44 | ASP、Graph Diffuser、相对表示、Vision‑Transformer for TS、Functional Diffusion、Diffusion‑ELBO、Sponge 攻击 |
| **自动机器学习 / 大模型协同** | 24、14、35、37、39、41 | OmniForce、药物发现综述、Juno 文档匹配、R‑U‑SURE、Learned‑Context NN、Synthetic Causal Data |
| **其他应用导向** | 1、6、15、18、33、46 | 疫情防控序列学习、需求响应聚类、探索式关键词 Bandits、深度 KS‑DFT、传统机器学习洪水映射、后门去偏 |

> 以上划分并非严格互斥，一篇工作往往跨越多个子主题（例如 8 兼具联邦学习与对抗鲁棒性）。

---

## 二、方向深度解读与代表性工作  

### 1️⃣ 图神经网络（GNN）与图结构学习  

#### 共同挑战  
- **可扩展性**：在大规模图上训练往往受限于对称的节点表示学习，导致显存与计算成本激增。  
- **结构信息缺失**：传统 Message‑Passing GNN（MP‑GNN）只能捕获局部邻居信息，难以建模长程依赖。  
- **语义负样例**：链接预测任务中不区分不同类型的负三元组会削弱模型语义正确性。  

#### 关键论文  

| 编号 | 贡献概述 | 方法亮点 | 实验/数据集 |
|------|----------|----------|-------------|
| **2** “Asymmetric Learning for Graph Neural Network based Link Prediction” | 通过 **asymmetric learning**（头节点使用 GNN，尾节点使用 MLP）突破对称学习导致的 scalability 瓶颈。 | 引入 **row‑wise sampling** 以支撑异构表示的 mini‑batch 训练；首次在 GNN‑LP 中实现不对称学习。 | 在三个大规模真实图数据集上实现 **1.7×–7.3×** 训练加速，准确率几乎无损失。 |
| **12** “Treat Different Negatives Differently” | 将 **Domain/Range 约束**（关系的语义签名）加入链接预测的 loss 中，对不同负样本施加不同权重。 | 在 **TransE、DistMult** 等三大主流 loss 上均加入语义约束；显式提升 **MRR、Hits@10** 与 **Sem@K**。 | 大规模 KG（如 FB15k‑237）实验显示系统性性能提升。 |
| **26** “Are More Layers Beneficial to Graph Transformers?” | 分析 **图 Transformer** 随层数加深出现的 **全局注意力容量消失**（vanishing capacity）问题。 | 设计 **DeepGraph**：在编码中加入 **substructure tokens**，并对关联节点使用 **local attention**，提升全局注意力对关键子结构的聚焦。 | 在多个图基准（如 OGB‑GNN）上实现 SOTA，验证深层 Transformer 可被解锁。 |
| **28** “Diffusing Graph Attention” | 通过 **Graph Diffuser (GD)** 学习 **结构/位置关系**，在 Transformer 注意力中注入图的远程依赖信息。 | GD 采用 **结构感知的注意力加权**，并提供可视化解释；对比 MP‑GNN 与现有 Graph Transformer，显著提升长程交互捕获能力。 | 在 8 项基准（包括化学分子、社交网络）上超越最先进方法。 |
| **23** “Lumos: Heterogeneity‑aware Federated Graph Learning” | 首个 **节点级联邦 GNN** 框架：每个客户端仅拥有自身邻居信息。 | ① **Tree Constructor** 用有限局部结构生成可学习的树形表示；② **MCMC‑based workload balancer** 缓解度数异构导致的计算不均衡。 | 实验显示在节点分类任务上显著提升准确率并大幅削减通信开销。 |

> **趋势洞察**：2023 年上半年，GNN 正在从 **对称、局部** 向 **异构、全局** 迁移；异构学习、结构‑感知注意力以及语义负样本处理成为提升可扩展性与表达力的主流思路。

---

### 2️⃣ 联邦学习、隐私与安全  

#### 共同挑战  
- **数据异构**：各客户端分布差异（统计异质性）导致全局模型收敛困难。  
- **对抗鲁棒性**：在联邦环境中加入 **adversarial training** 常会放大异构性，削弱整体鲁棒性。  
- **公平性**：不同人口或组织群体在模型训练中可能被系统性低估，需要 **group‑fairness** 机制。  
- **后门攻击**：攻击者可通过模型注入后门，破坏全局模型或泄露隐私。  

#### 关键论文  

| 编号 | 关键贡献 | 方法要点 | 实验/结果 |
|------|----------|----------|-----------|
| **8** “Combating Exacerbated Heterogeneity for Robust Models in Federated Learning” | 提出 **Slack Federated Adversarial Training (SFAT)**：在聚合时为每个客户端分配 **slack**，缓解对抗样本导致的异构放大。 | 理论上证明 **松弛目标** 的收敛性；兼容多种对抗训练与联邦优化方法。 | 在多套基准（CIFAR‑10/100、SVHN）以及真实 FL 场景下显著提升鲁棒性。 |
| **11** “FedScore: A privacy‑preserving framework for federated scoring system development” | 构建 **五模块联邦评分系统**（变量排序、变量变换、评分推导、模型选择、模型评估），实现跨机构 **mortality risk** 评分建模。 | 采用 **secure多方计算** 与 **加密聚合**；对比中心化模型，AUC 仅略低于 0.763，方差更小。 | 10 个模拟站点实验验证了可迁移、稳健的跨医院评分构建。 |
| **13** “Mitigating Backdoors in Federated Learning with FLD” | 引入 **Federated Layer Detection (FLD)**：在 **层粒度** 上检测异常模型权重，实现对 **分布式后门** 的细粒度防御。 | 通过 **理论收敛证明** 与 **层级异常分数** 过滤后门模型，兼容任意模型维度。 | 对比现有防御在多种后门（集体触发、隐蔽触发）上几乎完全消除攻击影响，主任务精度影响可忽略。 |
| **21** “Re‑weighting Based Group Fairness Regularization via Classwise Robust Optimization” | 将 **group fairness** 目标嵌入 **distributionally robust optimization (DRO)** 框架，实现 **自动 re‑weight**。 | 通过 **class‑wise DRO** 自动生成公平权重，兼顾 **accuracy‑fairness** 权衡。 | 在多个人口公平基准上持续获得 SOTA，且易于迁移到新任务。 |
| **45** “Subset‑Based Instance Optimality in Private Estimation” | 提出 **instance‑optimal** 的差分隐私估计定义，要求算法在 **任意子集** 上竞争最佳私有基准。 | 给出针对 **均值、分位数、ℓp‑norm** 的私有估计器，理论证明在各种分布假设下匹配或超越现有方法。 | 实验显示在真实数值数据集上取得更低的 MSE 与更紧的隐私-效用权衡。 |
| **46** “Backdoor for Debias: Mitigating Model Bias with Backdoor Attack‑based Artificial Bias” | 将 **backdoor trigger** 视作 **可控的人工偏差**，通过 **knowledge distillation** 把该“逆向 bias”注入模型以抵消原始偏差。 | 使用 **后门触发器生成的人工偏差** 进行 **双向对抗训练**，实现偏差消除且保持安全性。 | 在图像与结构化数据集上显著降低 **bias metrics**，同时保持主任务精度。 |
| **44** “Poster: Sponge ML Model Attacks of Mobile Apps” | 首次在 **移动端** 评估 **Sponge attack**（通过增加推理能耗而不影响预测）的影响。 | 在 Android 设备上测量 **功耗、推理时延**，对比 GPU‑端调查。 | 结果表明攻击在移动端同样可导致显著能耗提升，提示移动联邦学习的安全威胁。 |

> **趋势洞察**：联邦学习正从 **单一隐私保护** 向 **鲁棒安全与公平** 综合演进。**Slack‑based聚合**、**层粒度检测**、**DRO‑公平正则** 与 **后门逆向利用** 成为新兴防御与调节手段。

---

### 3️⃣ 时间序列、序列建模与异常检测  

| 编号 | 任务 & 场景 | 方法核心 | 关键实验 |
|------|------------|----------|----------|
| **3** “DTW‑SiameseNet” | **TTS（文本‑语音）** 中**命名实体** 发音错误检测与纠正 | **Siamese** 网络 + **Dynamic Time Warping (DTW)** + **triplet loss**，实现 **度量学习**；兼具 **隐私‑友好**（本地化） | 在 10 种语言/地区的真实姓名音频上提高发音准确率约 **6 %**。 |
| **16** “TimeMAE” | **自监督时间序列表示学习**（少标签场景） | 将序列划分为 **非重叠子序列**（语义单元），采用 **Decoupled Masked AutoEncoder**（分别编码可见/遮蔽区域），配合 **codeword 分类** 与 **masked representation 回归** 两目标 | 在 5 大数据集上尤其在 **标签稀缺** 与 **迁移学习** 环境中显著超越基线（最高提升 30 %）。 |
| **19** “RePAD2” | **实时、轻量化** 的 **开放式时间序列异常检测** | 在 **RePAD** 基础上改进 **资源占用** 与 **检测精度** 的平衡；采用 **轻量化模型** 与 **增量更新** | 与原 RePAD 与其他在线检测器相比，保持相近检测准确率的同时显著降低内存/CPU 使用。 |
| **47** “Time Series as Images: Vision Transformer for Irregularly Sampled Time Series” | **不规则采样时间序列**（医疗/传感）分类 | 将序列映射为 **线图图像**，使用 **预训练 Vision Transformer**（ViT）直接进行 **图像分类** | 在多项健康与人体活动数据集上，**F1** 提升 42.8 %（相较于专用不规则 TS 方法），且在 **Leave‑Sensors‑Out** 场景下鲁棒性更佳。 |
| **10** “Label Attention Network for Temporal Sets Prediction” | **未来标签集预测**（金融、电子商务） | **LANET**：先对历史事件做 **时间‑集合感知聚合**，再通过 **标签注意力** 捕获标签间交互；兼顾 **因果标签关系** | 在 4 大真实数据集上，**weighted‑F1** 提升最高 **65 %**，显著优于 SOTA。 |

> **趋势洞察**：时间序列研究正从 **点级自监督** 向 **语义单元、跨模态（图像化）** 迁移，并在 **实时轻量化** 与 **多标签时序预测** 两条主线同步推进。

---

### 4️⃣ 分布式/去中心化优化与大规模训练  

| 编号 | 方向 | 方法核心 | 结果亮点 |
|------|------|----------|----------|
| **5** “A Unified Momentum‑based Paradigm of Decentralized SGD for Non‑Convex Models and H
