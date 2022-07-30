# 2022-07-25 · cs.LG · Part 1/1

> 论文数：47 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑07‑25 cs.LG 每日研究动态报告**  
（共 47 篇论文，全文中文撰写，专有名词、模型/数据集名称保持英文原文）

---

## Ⅰ. 当日研究热点概览  

| 主题 | 涉及论文（编号） | 主要研究内容 |
|------|-------------------|--------------|
| **大模型训练与硬件加速** | 3, 30, 31, 32, 37, 39, 42 | 大模型并行、内存压缩、稀疏化、近似加速器映射、非线性梯度调制、可保留可训练性的剪枝、科学大数据压缩与共享。 |
| **图神经网络（GNN）及其扩展** | 2, 8, 9, 14, 28 | 异构图蒸馏、子图对比学习、预计算可扩展化、强化学习化学流程合成、医学知识图融合。 |
| **强化学习与元学习** | 13, 14, 15, 18, 25, 33, 38, 46 | 周期性 MDP、层次化流程设计、异步控制元学习、策略自适应动力学模型、终身组合结构学习、零和马尔可夫博弈、半 POMDP 物流调度、无奖励偏好学习。 |
| **自监督 / 对比学习** | 8, 29 | 子图生成 + 最优传输距离的结构对比；对比增强的知识图元学习。 |
| **可解释、可信与公平** | 7, 12, 19, 21, 22, 41, 45 | 信息度量与 Bayes 风险、医学伦理校准、时序数据的维度激活图、校准单类异常检测、基于互信息的对抗鲁棒、p‑DkNN OOD 检测、AutoML 基准公平性评估。 |
| **隐私泄露与恢复** | 27 | 通过分布判别恢复预训练模型中的隐私信息。 |
| **数值方法与传统算法的学习化** | 1, 4, 24, 26, 40 | NN 学习多网格松弛算子、布尔/有限域矩阵分解、拉普拉斯 t‑SNE、熔池热场 CNN 代理、贝叶斯张量分解药物成功率预测。 |
| **新型机器学习理论** | 5, 7, 11, 16, 20, 34, 35, 36, 37, 47 | 哈希筛选的深森林、信息处理等式、域不变特征探索、同态自编码、抽象概念可学习性、等离子体抗菌预测、无敏感属性的 Equalized Odds、时间序列数据集工具包、非线性权值更新、拓扑动力系统解释。 |
| **异常检测、时序建模** | 21, 23, 24, 33, 41 | 校准一类异常检测、Series2Graph 子序列检测、Cluster‑contractive t‑SNE、零和博弈中的策略优化（也兼具异常检测意义）、p‑DkNN。 |

> **总体趋势**：  
> 1. **“大模型”与** **“硬件/系统协同”** 依旧是最热议题。论文 3 系统化归纳了并行、内存、稀疏三大技术路线；30、31、32、37、39 则从算法层面提供了针对近似加速、单步置信度、梯度非线性调制、可训练性保留的具体实现。  
> 2. **图神经网络继续向工具化、可扩展化、可解释化方向渗透**——HIRE（2）提供模型不可知的高阶关系蒸馏，GNN‑Transformation（9）实现“一键预计算”可扩展化，MedML（28）把医学知识图与 GNN 融合，大幅提升预测与解释能力。  
> 3. **强化学习从单一任务向多任务、层次化、元学习、非平稳环境迁移** 发展。特别是 14（化工流程）和 38（集装箱调度）展示了 **RL + 图结构 + 半 POMDP** 的跨领域落地。  
> 4. **可解释性、可信度与公平性** 仍是安全关键：信息处理等式（7）为信息‑风险桥梁提供几何解释；p‑DkNN（41）与 MI‑Robust（22）分别从统计检验和信息论角度加强 OOD 与对抗鲁棒；Equalized Odds（35）在缺失敏感属性时给出上界与校正方法。  

下面对每个热点方向展开，逐篇概括核心贡献、技术要点、实验设置与关键结果，帮助非专业读者快速把握当日前沿。

---

## Ⅱ. 代表性工作深度解读  

### 1. 大模型训练与高效推理  

| 论文 | 关键创新 | 方法细节 | 实验/验证 |
|------|----------|----------|-----------|
| **[3] Dive into Big Model Training** | 首次系统化归纳 **三大训练方法**：并行（data / pipeline / tensor）、内存节约技术、稀疏化设计。并给出完整的文献索引（GitHub）。 | • 训练目标：利用自监督在 Web‑scale 数据上构建超大模型。<br>• 并行：data‑parallel 在样本维度切分，pipeline‑parallel 在层间切分，tensor‑parallel 在张量内部切分。<br>• 内存节约：梯度检查点、混合精度、低位表示。<br>• 稀疏化：结构化稀疏（如 Top‑K）实现“恒定计算成本”下规模提升。 | 论文本身不进行实验，而是提供 **持续更新的论文清单**（GitHub），供社区跟踪最新技术。 |
| **[30] Energy‑efficient DNN Inference on Approximate Accelerators Through Formal Property Exploration** | 提出 **权重‑到‑近似映射的自动化框架**，通过形式化属性探索在 MAC 级别实现 **2× 以上能耗提升**。 | - 采用 **SMT/ILP** 形式化工具探索每个 MAC 单元的近似配置，使全局误差满足设定阈值。<br>- 细粒度映射：每个乘加操作可独立决定是否使用近似单元。 | 在公开的 CNN（ResNet‑18/34）上比基线近似映射方案提升 ≥ 2× 能耗，且误差在 0.5% 以内。 |
| **[31] A novel Deep Learning approach for one‑step Conformal Prediction approximation** | 将 **两步 CP（训练 + 校准）** 合并为 **单步损失函数**，显著降低训练时间。 | - 设计 **Conformal Loss**：直接对输出的 p‑value分布与期望的 CP 分布进行 KL‑散度惩罚。<br>- 支持二分类与多分类任务。 | 在 7 项二分类、5 项多分类基准上 **训练时间下降 86%**，预测有效性（validity）与传统 ACP 差距 ≤ 2%。 |
| **[32] C3‑SL: Circular Convolution‑Based Batch‑Wise Compression for Communication‑Efficient Split Learning** | 首创 **批次级（batch‑wise）特征压缩**，通过 **循环卷积 + 超叠加** 合并多条特征为单条，压缩比 16×，几乎不损失精度。 | - 利用高维特征的 **准正交性**：循环卷积产生相互独立的投影。<br>- 只在特征传输阶段压缩，保持本地前向/反向计算不变。 | CIFAR‑10/100 上 Split‑Learning 方案的 **准确率下降 < 0.3%**，通信量下降 16×，内存占用降低 1152×。 |
| **[37] On the benefits of non‑linear weight updates** | 提出 **梯度非线性变换**（如 sigmoid、tanh）在更新前进行调节，以抑制大梯度、放大小梯度，提升 SNR。 | - 在常用优化器（Adam、SGD）外层插入 **Non‑Linear Function**；实验对比直接梯度、clip、momentum。 | 在图像分类（CIFAR‑10/100）与语言建模（PTB）任务上，收敛速度提升 5‑15%，最终误差降低 0.3‑1%。 |
| **[39] Trainability Preserving Neural Pruning** | 通过 **Gram‑矩阵正则化** 与 **BN 参数正则化** 保持网络可训练性，从而在高剪枝率下仍保持性能。 | - 在剪枝前后加入 **Filter Decorrelation Loss**（最小化过滤器 Gram 矩阵的非对角元素）。<br>- 对 BN 的 scale / bias 加 L2 正则。 | - 在 ResNet‑56/VGG‑19 (CIFAR‑10/100) 上 70% 剪枝仍保持 < 1% 误差升高。<br>- ImageNet‑1K 上 ResNet‑50 49% 剪枝后 Top‑1 下降 < 2%。 |
| **[42] The Bearable Lightness of Big Data** | 实证说明 **有损压缩** 对 **科学 CFD 大规模数据** 的 **语义分割** 任务几乎不影响模型精度，推动公开高保真科学数据集的构建。 | - 采用 **JPEG‑2000 / WebP** 等有损压缩，压缩比 10‑30×。<br>- 在 petascale CFD 生成的 3D 流场上训练 U‑Net。 | - 在压缩后数据上，IoU 下降 < 1.5%，说明深度模型对压缩噪声鲁棒。<br>- 提供 **blastnet** 开源平台供社区上传、下载压缩后科学数据。 |

> **科普解释**：大模型训练需要把“巨大的模型”和“巨量的数据”同时放进显卡的显存里。论文 3 把解决办法分成三类——**并行**（把工作分给多块卡），**省内存**（把中间结果不全部保存）和**稀疏化**（让模型里有很多零，算起来更省力）。30、31、32、37、39 则从**硬件层面**（近似加速器、循环卷积压缩、非线性梯度、保留可训练性）以及**算法层面**（单步置信度、剪枝）提供了落地的技术手段，使得大模型在实际部署时更省电、更快、更省资源。

---

### 2. 图神经网络（GNN）及其跨域应用  

| 论文 | 亮点 | 方法概览 | 数据/实验 |
|------|------|----------|----------|
| **[2] HIRE: Distilling High‑order Relational Knowledge From Heterogeneous Graph Neural Networks** | 首创 **高阶关系蒸馏** 框架，可对任意 HGNN 进行 **plug‑and‑play** 提升。 | - 第一步：**节点级**蒸馏，用 teacher 的 soft‑logits 训练 student。<br>- 第二步：**关系级**蒸馏，使用 teacher 节点嵌入的 **相似度矩阵**（跨类型）作为监督。 | 在 **Alibaba**、**Amazon**、**KDD Cup** 三个真实异构图上，平均提升 **3‑5%** F1，且对多种 HGNN（HAN、RGCN、HetGNN）均有效。 |
| **[8] Generative Subgraph Contrast for Self‑Supervised Graph Representation Learning** | 引入 **最优传输（Wasserstein / Gromov‑Wasserstein）** 作为子图相似度，克服传统 inner‑product 的结构表达不足。 | - 对每个中心节点 **自适应学习邻居权重**，生成 **插值子图**；<br>- 同节点生成 **正样本**，不同节点生成 **负样本**；<br>- 使用 OT 距离构造 **结构化对比损失**。 | 在 Cora、PubMed、PPI 上的节点分类任务，准确率提升 **2‑4%**，对噪声扰动更鲁棒。 |
| **[9] GNN Transformation Framework for Improving Efficiency and Scalability** | 自动将 **非可伸缩 GNN** 转换为 **预计算‑基** 结构，实现 **GPU‑级别的高效预处理**。 | - 将 **局部特征聚合** 从训练循环中抽离，离线在 GPU 上 **批量分块** 预计算邻接矩阵乘积。<br>- 通过 **图划分** 保证每块边数均衡，便于并行。 | 在 **Reddit**, **OGBN‑Arxiv**, **Amazon‑Products** 大图上，训练时间比原始 GraphSAGE、GAT 快 **1.8‑2.5×**，精度几乎不变。 |
| **[14] Flowsheet synthesis through hierarchical reinforcement learning and graph neural networks** | 用 **actor‑critic** RL 结合 **GNN** 表示化学流程图，实现 **离散‑连续混合决策**（单元放置 + 设计变量）。 | - 流程图 → **邻接矩阵 + 节点属性** → **GCN** 处理状态向量。<br>- **层次决策**：高层离散选取单元，低层连续优化操作参数。 | 在包含 **平衡反应、共沸分离、回流** 的实验案例中，6 步内产生 **经济可行** 的完整流程图（成本比手工设计低 12%）。 |
| **[28] MedML: Fusing Medical Knowledge and Machine Learning Models for Early Pediatric COVID‑19 Hospitalization and Severity Prediction** | 融合 **医学知识图** 与 **GNN**，在 **6M+ 医疗概念**
