# 2024-09-10 · cs.LG · Part 1/1

> 论文数：50 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑09‑10 计算机科学 → 机器学习（cs.LG）每日研究动态报告**  
（共 50 篇论文，全部基于标题与摘要，未加入任何未出现的信息）

---

## 一、热点方向概览

| 序号 | 研究主题 | 涉及论文（标题） |
|------|----------|-------------------|
| 1 | **联邦学习 / 隐私保护** | 1、10、13、42、49 |
| 2 | **图神经网络（异构图、动态图）** | 3、14、30、37 |
| 3 | **时间序列与多变量预测** | 4、11、15、18、50 |
| 4 | **生成模型、对齐与推理** | 7、8、18、20、31、32、40 |
| 5 | **Mixture‑of‑Experts (MoE) 规模化、剪枝、路由** | 6、30、31 |
| 6 | **强化学习 / 采样策略** | 12、16、28、33 |
| 7 | **解释性、可解释模型** | 2、14、17、22、27、34 |
| 8 **深度学习在科学计算 / 物理** | 2、24、25、36、45、46 |
| 9 | **自监督 / 表征学习（对比学习、SSL）** | 1、4、7、29 |
| 10 | **模型压缩、量化、通信效率** | 13、43 |
| 11 | **概率与统计学习新理论** | 21、39、41 |
| 12 | **教育与知识追踪** | 35 |
| 13 | **材料与化学设计** | 12、34、40 |
| 14 | **优化理论 / 对称性** | 19、26、27、31、38 |
| 15 | **大模型对齐与偏好学习** | 20、31、48 |
| … | … | … |

> **总体趋势**：  
> - **隐私与联邦学习**继续向“全参数”与“低通信”双轨并进，出现了对比学习与率约束等新技术。  
> - **图神经网络**在异构图、动态图和跨模态融合上呈现出“元路径 + 对抗”以及“动态专家路由”两大创新方向。  
> - **时间序列**和 **多变量预测** 关注 **变体嵌入（Variate Embedding）**、**强化学习增强的数据增强** 以及 **空间‑时间 Gaussian Process** 等更细粒度的相关建模。  
> - **生成式模型与对齐**从“噪声去除”拓展到“多视角推理”“软偏好标签”以及“材料假设生成”等跨学科任务。  
> - **MoE**的可伸缩性仍是瓶颈，出现了 **结构‑后‑非结构** 两阶段剪枝与 **动态专家分配** 两大思路。  
> - **科学计算**（量子化学、气候动力学、特征值求解）正在借助解释性强的 **可解释机器学习**（如 RBM、可解释树、可解释对比学习）提升可解释度与效率。  

下面按照上述热点，对每篇论文的核心贡献、方法要点、实验场景以及与同方向其他工作之间的差异进行逐条展开说明。

---

## 二、热点方向详细报告

### 1️⃣ 联邦学习 & 隐私保护

| 论文 | 核心贡献 | 方法特点 | 任务/实验 | 亮点对比 |
|------|----------|----------|-----------|----------|
| **1. Contrastive Federated Learning with Tabular Data Silos (CFL)** | 首次在**垂直分割的表格数据**场景下，用对比学习克服**样本错位**而不共享原始数据。 | - 每个 silo 本地学习**对比表征**；<br>- 联邦聚合阶段仅交换 **对比特征**；<br>- 完全保留隐私。 | 在公开的表格数据集上对比传统联邦学习和 **Tabular Contrastive Learning**，表现显著提升。 | 与传统 FL 需要对齐样本不同，CFL 通过 **对比表征** 实现“隐私下对齐”。 |
| **10. Ferret: Federated Full‑Parameter Tuning at Scale for LLMs** | 首个在大语言模型上实现 **全参数** 联邦微调且保持 **通信效率** 的一阶方法。 | - 采用 **共享随机性** 将本地梯度投射到低维子空间；<br>- 低维向量在服务器端重构为完整梯度；<br>- 保证 **快速收敛 & 竞争性能**。 | 大模型（数十亿参数）在多节点模拟的非 IID 数据上，与 PEFT 方法对比，精度几乎不下降且通信量缩减 10‑15×。 | 与现有仅使用 **参数高效微调（PEFT）** 的方案不同，Ferret 直接优化 **全参数**，实现了 **精度‑通信两全**。 |
| **13. Rate‑Constrained Quantization for Communication‑Efficient Federated Learning (RC‑FED)** | 引入 **比特率约束** 的量化机制，使梯度压缩既满足 **失真** 要求，又控制 **编码比特**。 | - 设定 **失真–比特率** 联合优化目标；<br>- 通过 **熵编码**（如 Huffman）实现实际比特率控制；<br>- 提供 **收敛性理论**。 | 在 CIFAR‑10、EMNIST、StackOverflow 等多模态 FL 数据集上，RC‑FED 在同等比特率下的精度高出 2‑5%。 | 传统量化只关注位宽，而 RC‑FED 直接把 **实际通信成本** 纳入目标，是首个 **率约束** 联邦学习框架。 |
| **42. Personalized Federated Learning Techniques: Empirical Analysis** | 对 **10 种主流个性化 FL** 方法进行系统实证比较，重点分析 **收敛速度、资源消耗、鲁棒性**。 | - 大规模实验覆盖多数据切分；<br>- 对比 **本地聚合、微调、多目标学习** 三大类；<br>- 给出 **场景推荐** 表。 | 在 FEMNIST、 Shakespeare、 CelebA 等真实联邦数据集上，提供 **性能-成本** 关系图。 | 为工业落地提供 **选型指南**，补足了以往仅有单一方法评测的空白。 |
| **49. Applied Federated Model Personalisation in the Industrial Domain: A Comparative Study** | 将 **Active Learning、Knowledge Distillation、Local Memorization** 三种个人化策略在 **工业 NG‑IoT** 场景中进行对比。 | - 详细阐述每种策略的 **实现流程** 与 **资源占用**；<br>- 在真实传感器数据上展开 **端‑到‑端** 实验。 | 在本地与联邦两种部署方式下，展示 **精度提升 3‑7%**、**延迟下降 15%** 的效果。 | 与 42 的学术评测不同，49 强调 **工业落地**，提供 **系统实现细节** 与 **代码开源**。 |

**共性总结**  
- **隐私不泄露**仍是首要目标：CFL 通过对比表征、Ferret 通过共享随机性、RC‑FED 通过比特率约束，均在不暴露原始数据的前提下提升效能。  
- **通信开销**是衡量标准：Ferret 与 RC‑FED 分别在 **梯度维度压缩** 与 **比特率控制** 上提供新思路。  
- **实验覆盖**从 **表格数据、文本大模型** 到 **工业 IoT**，显示联邦学习正向多模态、跨行业扩展。

**差异亮点**  
- CFL **针对样本错位**，是唯一聚焦 **垂直分区表格** 的工作。  
- Ferret 是 **全参数** 的第一例，突破了 PEFT 的限制。  
- RC‑FED 引入 **信息论率约束**，把通信成本系统化。  
- 42 与 49 提供 **系统化评测**，分别侧重学术 vs 工业落地。

---

### 2️⃣ 图神经网络（异构图、动态图、元路径）

| 论文 | 核心贡献 | 方法特点 | 数据/实验 | 与同类工作差异 |
|------|----------|----------|----------|----------------|
| **3. MCDGLN: Masked Connection‑based Dynamic Graph Learning Network for Autism Spectrum Disorder** | 首次将 **动态功能连接** 与 **任务专属掩码** 引入脑功能网络，用于 **ASD/TC** 二分类。 | - Sliding‑window切片 BOLD；<br>- **Weighted Edge Aggregation (WEA)** 跨时序卷积；<br>- **Hierarchical GCN (HGCN)** + **Attention‑based Connection Encoder (ACE)**；<br>- 任务掩码降噪。 | ABIDE I（1,035 受试者）上 73.3% 准确率，显著优于纯静态图方法。 | 侧重 **噪声抑制 + 动态掩码**，不同于仅使用静态功能连接的 GNN。 |
| **14. LAMP: Learnable Meta‑Path Guided Adversarial Contrastive Learning for Heterogeneous Graphs** | 解决 **异构图对比学习** 中 **元路径选择不稳定** 的问题。 | - **可学习的 Meta‑Path** 融合多子图；<br>- **对抗式边剪枝** 保持稀疏性；<br>- 对比学习目标最大化 **Meta‑Path 与 Schema 视图差异**。 | 在 HGB 四数据集（ACM, DBLP, IMDB, etc.）上，准确率提升 3‑5%，对噪声更鲁棒。 | 与传统 **固定元路径** 对比学习不同，引入 **可学习+对抗** 双机制。 |
| **30. DA‑MoE: Towards Dynamic Expert Allocation for Mixture‑of‑Experts Models** | 为 **Transformer‑based MoE** 添加 **动态专家路由**，根据 **Transformer Attention 计算的 Token Importance** 决定激活专家数量。 | - 用 Attention 估计 **Token Importance**；<br>- 动态决定 **K (激活专家数)**；<br>- 与 **固定 K** MoE 比，在 GLUE 上提升 1‑2% 并减少计算。 | 在 GLUE、SuperGLUE 基准上实验。 | 与 **结构‑后‑非结构** 剪枝（6）不同，关注 **路由阶段的弹性** 而非后处理剪枝。 |
| **37. EasyST: A Simple Framework for Spatio‑Temporal Prediction** | 将 **复杂 GNN** 知识蒸馏到 **轻量 MLP**，使用 **时空信息瓶颈 + teacher‑bounded 回归** 进行稳健蒸馏。 | - **教师‑学生** 框架；<br>- **Spatial/Temporal Prompt** 为学生提供上下文；<br>- 通过 **信息瓶颈** 去除噪声。 | 在三个城市级时空预测数据集（交通、气象、公共安全）上，效率提升 5‑10×，精度略优于 GNN。 | 与传统 **端到端 GNN** 对比，首创 **Prompt‑驱动的蒸馏**，兼顾 **轻量化** 与 **时空建模**。 |

**共性**  
- **动态图与噪声抑制**是当前图学习的核心难点，MCDGLN 与 EasyST 通过掩码/提示显著提升鲁棒性。  
- **异构图对比学习**需要 **元路径** 的灵活选择，LAMP 提出 **可学习+对抗** 方案。  
- **MoE 路由弹性**（DA‑MoE）展示了在 **Transformer** 体系中，根据 **token importance** 动态调配计算资源的可能性。

**差异亮点**  
- MCDGLN 结合 **功能磁共振** 领域的 **动态 BOLD 切片**，是医学图神经网络的创新案例。  
- LAMP 首次在 **元路径融合层面** 进行 **对抗式稀疏化**，解决了 “稠密融合导致噪声” 的问题。  
- DA‑MoE 与常规 **固定专家数** 的 MoE 相比，实现 **计算节约 + 性能提升** 双赢。  
- EasyST 将 **大模型 GNN 的知识** 通过 **信息瓶颈** 迁移至 **MLP**，为实际部署提供了轻量路径。

---

### 3️⃣ 时间序列、跨变量预测与相关建模

| 论文 | 核心贡献 | 方法要点 | 数据/实验 | 特色 |
|------|----------|----------|----------|------|
| **4. VE: Modeling Multivariate Time Series Correlation with Variate Embedding** | 提出 **Variate Embedding (VE)**，为每个变量学习 **统一、可区分的嵌入**，并结合 **Mixture of Experts (MoE)** 与 **Low‑Rank Adaptation (LoRA)**。 | - 为每个变量生成 **独特嵌入**；<br>- 嵌入与 **MoE+LoRA** 组合，提升表达力且控制参数规模。 | 四个公开多变量数据集（Electricity, Traffic, etc.）上，MAE/RMSE 均下降 5‑8%。 | 能够 **自动聚类/分离** 相关度不同的变量，兼容任意 **CI 预测模型**。 |
| **11. ReAugment: Model Zoo‑Guided RL for Few‑Shot Time Series Augmentation and Forecasting** | 将 **强化学习** 与 **模型集群（Model Zoo）** 结合，实现 **少样本时间序列数据增强**。 | - 保存多种预测模型；<br>- 用 **预测多样性** 识别“易过拟合”样本；<br>- RL 决策 **何时/如何增强** 这些样本。 | 在众多标准和少样本基准上，与传统增强方法对比，RMSE 改进 3‑10%。 | 首次使用 **预测模型多样性** 作为 RL 状态信号，引导针对性增强。 |
| **15. Improving Conditional Level Generation using Automated Validation in Match‑3 Games** | 在 **Match‑3 游戏关卡生成** 中加入 **难度统计** 进行 **条件 VAE** 训练，显著提升生成关卡的 **可解性与质量**。 | - **Conditional VAE** 以 **难度、大小、对称性** 为条件；<br>- 自动化 **验证模块** 过滤不可解关卡。 | 与未条件化模型相比，生成有效关卡比例提升约 **30%**，且保持原有风格。 | 将 **游戏设计** 与 **机器学习验证** 融合，提供 **可控生成** 示例。 |
| **18. What happens to diffusion model likelihood when your model is conditional?** | 系统性探讨 **条件扩散模型（TTS、TTI）** 的 **对数似然** 行为，发现 **条件输入对似然影响微弱**，并指出 **TTS** 似然与文本无关的现象。 | - 对比 **无条件 vs 条件** 扩散模型的 **likelihood**；<br>- 分析 **TTS** 与 **TTI** 两种典型任务。 | 在公开的 **TTS**（LJSpeech）与 **TTI**（COCO‑Captions）数据上实验。 | 揭示了 **扩散模型似然** 在条件任务上的 **不敏感性**，对后续 **评估指标** 设计具警示意义。 |
| **50. Probabilistic Spatiotemporal Modeling of Day‑Ahead Wind Power Generation with Input‑Warped Gaussian Processes** | 为 **日尺度风电功率** 预测构建 **输入扭曲的空间‑时间 Gaussian Process (GP)**，实现 **非平稳
