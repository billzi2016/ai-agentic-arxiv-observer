# 2019-11-25 · cs.CV · Part 1/1

> 论文数：41 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2019‑11‑25 cs.CV 研究动态报告**  

**一、总体概览**  
本日共收录 41 篇（第 1 / 1 部分）计算机视觉（Computer Vision）论文，涉及 **医学影像配准、姿态迁移、异常检测、表格识别、种族偏差消除、少样本学习、文档超分辨率、植物诊断防过拟合、点云与几何处理、CNN 训练样本分析、跨模态动作识别、面部活体抗欺骗、拥挤场景计数、图像去雨、二值化神经结构搜索、跨物种组织学适配、颜色对抗攻击、快速运动目标跟踪、3D 形状生成与编辑、第一视角交互预测、事件相册识别、循环网络梯度稳定化、可自适应卷积、特征归因、结构化形变、相位对比显微镜分割综述、对称可变形 3D 学习、跨规模 OOD 检测、元学习目标跟踪、意外行为识别、可微分曲面重建、对抗式模型弱点评估、大规模点云语义分割、平移不敏感 CNN、双向形状级联实例分割、遗传二值卷积网络、跨卫星域适应土地覆盖分割、Autoregressive 模型控制生成、鲁棒点云配准**。  

从主题分布来看，**少样本/少量标注学习（Few‑Shot）**、**跨域/跨模态适应（Domain Adaptation）**、**点云/三维几何处理**、**模型公平性与鲁棒性**、以及**高效/轻量网络** 是本批次最为聚集的研究热点。以下章节将对每个方向进行系统梳理，先概括共性技术要点，再逐篇给出核心贡献、方法细节、实验验证以及可能的应用场景。

---

## 二、热点方向与代表性工作

### 1. 少样本学习（Few‑Shot / Few‑Shot Adaptation）

| 论文 | 关键思路 | 亮点 | 实验 |
|------|----------|------|------|
| **Prototype Rectification for Few-Shot Learning** (6) | 在 **transductive** 设置下，用 **标签传播** 消除类内偏差，用 **特征平移** 消除类间偏差，实现原型（prototype）校正。 | 提出理论下界并给出误差分析；在 miniImageNet、tieredImageNet 上分别达到 **70.31% / 81.89% (1‑shot / 5‑shot)**，刷新 SOTA。| 详细消融验证每一步校正的贡献。 |
| **Generalized Adaptation for Few-Shot Learning** (15) | 采用 **闭式基学习器（closed‑form base learner）** 将预训练基模型的参数直接映射到新任务，形成完整的 **二阶段** 适配框架。 | 理论证明闭式解的泛化优势；在 4 项基准上均突破 10% 以上，5‑shot miniImageNet 达 **87.75%**。| 与众多 meta‑learning 方法（MAML、ProtoNet 等）对比，展示显著提升。 |
| **Learning New Tricks from Old Dogs – Inter‑Species, Inter‑Tissue Domain Adaptation for Mitotic Figure Assessment** (18) | 将 **跨物种（狗→人）** 与 **跨组织** 的 **域对抗训练** 视为少样本情境，利用已有动物组织数据提升人类组织的检测精度。 | 在人类乳腺癌数据上提升 **+12.8%** 准确率，证明领域迁移在医学少样本中的潜力。| 四个数据集实验，消融域对抗组件。 |
| **GAC‑GAN: A General Method for Appearance‑Controllable Human Video Motion Transfer** (2) | 虽然核心是视频生成，但通过 **两阶段 GAN** 与 **外观控制条件输入**，实现 **一次训练、多样外观** 的“少样本外观迁移”。 | **SoloDance** 数据集大规模支撑，**ACGAN loss** 与**阴影提取模块** 使外观控制更细致。| 与同类视频迁移方法对比，video‑quality 提升显著。 |

**共性技术要点**  
- **跨任务/跨域的闭式或对抗适配**：通过显式的数学闭式解或对抗损失，把基模型的知识高效迁移。  
- **Transductive 推理**：利用未标记查询样本的结构信息（标签传播、特征平移）来校正原型，显著降低类内/类间偏差。  
- **少样本领域扩展**：医学组织、跨物种数据以及外观迁移等“非传统”少样本场景正受到关注，表明少样本学习已从通用视觉向专业领域渗透。

### 2. 跨域/跨模态适应（Domain / Modality Adaptation）

| 论文 | 适应对象 | 方法核心 | 实验亮点 |
|------|----------|----------|----------|
| **Deep Image‑to‑Video Adaptation and Fusion Networks (DIVAFN)** (12) | **图像 ↔ 视频**（利用关键帧作桥） | 多模态相似度度量 + 语义自编码器约束 | 四大真实数据集上超越 SOTA 域适应与动作识别方法。 |
| **Regularized Fine‑grained Meta Face Anti‑spoofing** (13) | **不同攻击/数据域** | 在 meta‑learning 中加入 **domain knowledge regularization** + **细粒度多域 meta‑学习** | 四个公开活体检测数据集均显著提升泛化。 |
| **Learning New Tricks from Old Dogs** (18)（同上） | 跨种属/跨组织 | **域对抗训练** | 如上，提升跨种属迁移。 |
| **Improving land cover segmentation across satellites using domain adaptation** (39) | 多卫星影像（Sentinel‑2, WorldView‑2, Pleiades‑1） | 基于 **DeepGlobe** 的 **Domain Adaptation** 框架（特征对齐） | 某些地区 **MIoU 提升 20%+**，还能纠正错误标注。 |
| **Scaling Out‑of‑Distribution Detection for Real‑World Settings** (30) | 大规模 **多分类 / 多标签 / 分割** OOD 检测 | 简单 **max‑logit** 检测器在 **Species**, **ImageNet‑21K**, **道路异常** 三大基准上表现最优 | 为大规模 OOD 设立新基准，提供实用 baseline。 |

**共性技术要点**  
- **对抗特征对齐**（Domain Adversarial Training）仍是跨域适配的主流手段，尤其在医学、遥感和跨种属任务中取得明显收益。  
- **元学习与正则化结合**：通过在 meta‑learning 中显式加入领域先验，提升模型对未见攻击或未见场景的鲁棒性。  
- **多模态桥接**：利用 **关键帧**、**语义自编码器** 将图像特征映射到视频空间，实现跨媒体知识传递。  
- **大规模基准**：首次在千类/万类图像及高分辨率语义分割上系统评估 OOD 检测，凸显实用化需求。

### 3. 点云与三维几何处理

| 论文 | 目标 | 方法 | 关键创新 |
|------|------|------|----------|
| **Point Cloud Processing via Recurrent Set Encoding** (9) | 点云特征学习 | **空间划分为平行光束 → 每束点序列化 → 共享 RNN 编码** + 2D CNN 聚合 | **Permutation‑invariant** 且 **高效**（相比 PointNet++ 等） |
| **RandLA‑Net: Efficient Semantic Segmentation of Large‑Scale Point Clouds** (35) | 大规模点云语义分割 | **随机采样** + **局部特征聚合模块**（逐层扩展感受野） | 单卡 **1M 点/秒**，速度提升 **200×**，性能领先 SOTA。 |
| **Robust Feature‑Based Point Registration Using Directional Mixture Model** (41) | 点云刚体配准 | **Kent 分布混合模型** + EM 估计 | 对遮挡、动态物体导致的离群点具有强鲁棒性。 |
| **Nearest Neighbor Sampling of Point Sets using Rays** (10) | 点集抽样、压缩、分析 | **RaySense sketch**：沿多条射线收集最近邻 | 支持 **统计量提取**、**线积分**，为点云大规模分析提供新工具。 |
| **PQ‑NET: A Generative Part Seq2Seq Network for 3D Shapes** (21) | 3D 形状生成 | **Part‑level autoencoder + Seq2Seq 编码‑解码** → 逐部件生成 | 能完成 **形状插值、单视图重建**，在 PartNet 上表现优。 |
| **Unsupervised Learning of Probably Symmetric Deformable 3D Objects from Images in the Wild** (29) | 单视图 3D 重建（无监督） | **自编码器分解为深度、反照率、姿态、光照** + **对称概率图** | 在 **人脸、猫脸、汽车** 上实现监督级别重建，突破无标注限制。 |
| **Shape Reconstruction by Learning Differentiable Surface Representations** (33) | 点云/表面重建 | **可微分表面模块** + **表面法线、曲率约束** 防止 patch 重叠/塌陷 | 在法线估计、曲率恢复上优于 SOTA。 |
| **StructEdit: Learning Structural Shape Variations** (27) | 形状差异（delta）学习 | **Conditional VAE** 专门对 **shape delta** 编码 → 支持 **编辑转移** | 在 PartNet 上实现跨结构编辑，展示“形状差分”新思路。 |

**共性技术要点**  
- **结构化分块+序列化**：将无序点云转化为序列（RNN 编码）或部件序列（Seq2Seq），提升对局部几何的捕获能力。  
- **随机/射线抽样**：在保证速度的前提下，通过 **随机采样**（RandLA‑Net）或 **RaySense**（射线）实现大规模点云的高效处理。  
- **对称与概率建模**：在无监督 3D 重建中引入 **对称概率图** 或 **方向统计模型**，显著提升对不完整/噪声数据的鲁棒性。  
- **可微分表面约束**：直接在网络训练中加入几何约束（法线、曲率），有效防止生成表面碎片化。

### 4. 模型公平性、鲁棒性与安全

| 论文 | 关注问题 | 方法 | 成效 |
|------|----------|------|------|
| **Mitigate Bias in Face Recognition using Skewness‑Aware Reinforcement Learning** (5) | 种族偏差 | **RL‑RBN**：基于 **Deep Q‑learning** 选取不同族群的 **自适应 margin**；提供 **BUPT‑Globalface** 与 **BUPT‑Balancedface** 两套数据集 | 在 **RFW** 上显著降低非白人错误率，提升整体平衡性。 |
| **Attribute Restoration Framework for Anomaly Detection** (3) | 异常检测 | **属性抹除 + 恢复**：擦除关键属性后让网络恢复，恢复误差作为异常度 | 在 ImageNet、MVTec AD、ShanghaiTech 上 AUROC 提升 **最高 10.1%**。 |
| **ColorFool: Semantic Adversarial Colorization** (19) | 对抗攻击可感知性 | **基于语义颜色区间的无约束扰动**（黑盒） | 对 3 大网络、3 数据集的 **成功率、对抗鲁棒性、迁移性** 均领先 5+ 现有方法。 |
| **Adversarial Examiner** (34) | 模型弱点探索 | **动态 adversarial test‑generation**：根据历史测试结果挑选最具破坏性的样本 | 在 ShapeNet 分类上显著放大误差，帮助定位模型薄弱点。 |
| **Identifying Model Weakness with Adversarial Examiner** (34) | 同上 | 同上 | 同上 |
| **Translation Insensitive CNNs** (36) | 小位移不变性 | **Gaussian‑Hermite 基** 近似卷积，将 **平移不敏感** 作为可控属性 | 在去除 stride/pooling 的代价下保持效率，提升对小位移鲁棒性。 |
| **Gating Revisited: Deep Multi‑layer RNNs That Can Be Trained** (24) | RNN 梯度衰减/爆炸 | **STAR** 单元：参数更少、梯度幅度保持 | 允许 **更深 RNN**（>10 层）训练，提升序列建模表现。 |
| **Robust Feature‑Based Point Registration Using Directional Mixture Model** (41) | 点云配准鲁棒性 | **Kent 分布混合 + EM** | 在室内 LiDAR 场景中对遮挡/噪声具有强容错。 |

**共性技术要点**  
- **强化学习与自适应 margin**：在公平性场景中，将 margin 调整问题形式化为 **MDP**，用 **Deep Q‑learning** 自动学习最优策略。  
- **属性恢复**：通过 **属性抹除‑恢复** 的逆任务，迫使网络学习语义化特征，提升异常检测的区分度。  
- **语义约束的对抗**：**ColorFool** 利用颜色语义区间，实现对人类感知友好且迁移性强的对抗样本。  
- **动态测试生成**：**Adversarial Examiner** 用 **测试历史** 引导样本挑选，帮助研发者更高效发现模型极限。

### 5. 高效、轻量化与可解释网络

| 论文 | 目标 | 方法 | 结果 |
|------|------|------|------|
| **Binarized Neural Architecture Search (BNAS)** (17) | 超轻量网络结构搜索 | **可微分 NAS** + **channel sampling** + **operation space reduction** | 在 CIFAR‑10 上 96.53%（仅比 NAS 低 0.7%），搜索速度提升 **40%**。 |
| **Radius Adaptive Convolutional Neural Network (RACNN)** (25) | 内容自适应卷积核大小 | 软决策机制在不同输入区域选择 **不同半径** 卷积 | 参数量与标准 CNN 相近，显著提升推理速度。 |
| **Improving Feature Attribution through Input‑specific Network Pruning** (26) | 解释网络预测 | **针对单个输入的剪枝**，保留对该样本贡献大的神经元，得到更全局的梯度重要性 | 在 ROAR、像素扰动等多项基准上优于传统 Grad‑CAM、SmoothGrad。 |
| **Meta‑Learning Real‑Time Object Tracking with One‑Shot Channel Pruning
