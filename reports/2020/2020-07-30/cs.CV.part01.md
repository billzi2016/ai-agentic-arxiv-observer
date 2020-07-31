# 2020-07-30 · cs.CV · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑07‑30 cs.CV 日度研究动态报告**  
（共 43 篇论文，全文基于摘要原文撰写，未作任何捏造或推断）

---

## 1. 当日热点主题概览

| 主题 | 代表性论文（编号） | 方向解读 |
|------|-------------------|----------|
| **弱监督 / 领域自适应** | 4、6、9、12、15、28、29、33、35、38 | 通过图像级标签、关键帧挑选、伪标签、跨域对齐等手段，在标注稀缺或目标域缺失的情况下实现语义分割、姿态估计、目标检测、实例分割等任务。 |
| **少样本 / 零样本学习与模型压缩** | 2、10、11、20、31、37 | 采用 RNN‑增强、网络剪枝、实例筛选、元学习、外部知识图谱、Riemann 流形上的 GCN 等策略，在极少标注甚至零标签的情形下提升模型泛化，同时显著降低参数量与计算成本。 |
| **生成模型及其新应用** | 5、11、14、17、32、34、36 | 包括基于 MPI 的 **DeepMPI**、实例筛选前置、时序纹理 **LDP‑TOP** 检测伪造、人形 **NormalGAN**、无需目标视图监督的 **CORN**、生成规则编辑、对比学习驱动的图像到图像翻译等，体现了生成模型向“可控”“高效”“跨域”方向的快速演进。 |
| **新基准 / 大规模数据集** | 1、5、19、41、8、9 | 首个 **MEFB** 多曝光融合基准、**HumanAct12** 动作数据集、**flexgrid2vec** 图表示学习基准、**GCC** 合成拥挤场景数据集以及用于根系分割的 **MIL‑CAM**，为后续算法提供统一评测平台。 |
| **几何/硬件驱动的视觉技术** | 15、16、21、22、26、27、40、43 | 多智能体强化学习定位 3D 超声平面、基于径向投影的多摄像头标定、视觉分析的 MAUP、层叠非局部点云分割、事件相机双目里程计、古卷轴虚拟展开、字典学习海上漂浮物检测以及全端投影补偿 **CompenNeSt++**，展示了深度学习与传统几何、硬件感知的深度融合趋势。 |

> **总趋势**：2020 年 7 月在计算机视觉社区出现三大并行驱动：① **标注稀缺** → 弱监督、伪标签、跨域学习成为主流；② **模型轻量化** → 通过结构改进、剪枝、实例筛选、深度可分离卷积等手段在保持性能的前提下降低算力；③ **生成模型从“生成”到“控制”** → 通过对抗学习、对比学习、几何约束等手段实现更高保真、可解释的合成内容。

下面对每篇论文进行**逐条解读**，并在同一方向内梳理共性与差异。

---

## 2. 详细论文解读

### 2.1 多曝光图像融合与图像增强

| 编号 | 贡献要点 | 方法特点 | 评测/数据 |
|------|----------|-----------|-----------|
| **[1] Benchmarking and Comparing Multi‑exposure Image Fusion Algorithms** | 首个公开 **MEFB** 基准，包含 100 对多曝光图像、16 种融合算法、20 种评价指标、1600 张融合结果以及完整代码工具箱。 | 提供统一平台用于公平比较、算法有效性筛选。 | 为后续研究提供底层对齐，推动 MEF 向标准化方向发展。 |
| **[30] Heatmap‑based Vanishing Point boosts Lane Detection** | 将 **vanishing point (VP)** 预测视作热图回归任务，融合到基于 **ERFNet** 的车道线分割网络中，实现多任务学习。 | 通过 VP 热图约束提升车道线几何一致性；在 **CULane** 上超越 SOTA。 | 体现了几何先验（VP）在深度分割中的价值。 |

> **共同点**：均利用**几何信息**（曝光对应光照、VP 对道路平行线）来提升基于深度网络的图像恢复/分割质量。  
> **差异**：[1] 侧重 **benchmark 与客观评价**，[30] 侧重 **任务驱动的几何约束融合**。

---

### 2.2 弱监督、伪标签与跨域适应

| 编号 | 任务 | 关键技术 | 数据/实验 |
|------|------|----------|-----------|
| **[4] Domain Adaptive Semantic Segmentation Using Weak Labels** | 语义分割跨域适应 | 在目标域使用 **图像级弱标签**，构建 **weak‑label 分类模块** 与 **类别级对齐**；可在 **UDA** 与 **WDA** 两种设定下工作。 | 在常用城市街景数据集上取得 **SOTA** 提升，并提出新 **WDA** 基准。 |
| **[6] Key Frame Proposal Network for Efficient Pose Estimation in Videos** | 视频姿态估计 | **K‑FPN**（无监督关键帧挑选） + **学习字典** 用于从少量关键帧恢复全序列姿态；提升对遮挡、模糊帧的鲁棒性。 | 在 **Penn Action**、**sub‑JHMDB** 上实现 **SOTA** 精度并显著加速。 |
| **[9] Weakly Supervised Minirhizotron Image Segmentation with MIL‑CAM** | 根系像素级分割（植被） | **Multiple Instance Learning** 与 **Class Activation Map** 结合（MIL‑CAM），对根/土壤像素进行重新加权以缓解极度不平衡。 | 在真实根系数据上超越其他注意力/多实例方法。 |
| **[12] Weakly‑Supervised Cell Tracking via Backward‑and‑Forward Propagation** | 细胞追踪 | 仅使用 **细胞检测坐标**（弱标签），训练 **co‑detection CNN**；提出 **前向‑后向传播** 解析隐式关联。 | 在公开细胞追踪数据集上几乎媲美全监督方法。 |
| **[15] Searching Collaborative Agents for Multi‑plane Localization in 3D Ultrasound** | 3D 超声标准平面定位 | **Multi‑Agent Reinforcement Learning** + **GDAS**（梯度可微架构搜索） + **RNN** 跨平面关系学习。 | 在大规模子宫 3D 超声数据上实现 **≤9°/≤2.4 mm** 的定位误差。 |
| **[28] Unsupervised Disentanglement GAN for Domain Adaptive Person Re‑Identification** | 跨域行人 ReID | 通过 **UD‑GAN** 学习 **身份无关的潜在特征**，在目标无标签域上实现特征解耦。 | 在 **Market1501/DukeMTMC/MSMT17** 上在一半转移任务上提升至 **SOTA**。 |
| **[29] Dense Scene Multiple Object Tracking with Box‑Plane Matching** | 密集场景多目标跟踪 | **Layer‑wise Aggregation Discriminative Model (LADM)** 过滤噪声 detections； **Global Attention Feature Model (GAFM)** 提取外观； **Box‑Plane Matching** 融合运动与外观相似度。 | 在 ACM MM Grand Challenge HiEve 2020 中夺 **第 1 名**。 |
| **[33] LevelSet R‑CNN: A Deep Variational Method for Instance Segmentation** | 实例分割 | 将 **Mask R‑CNN** 特征提取与 **Level‑Set 变分分割** 融合，实现高分辨率、几何约束的掩码输出。 | 在 **COCO** 与 **Cityscapes** 上表现出 **显著** 边界精准提升。 |
| **[35] Perceiving 3D Human‑Object Spatial Arrangements from a Single Image in the Wild** | 单图 3D 人‑物关系恢复 | 引入 **scale loss**（学习物体尺寸分布）、**遮挡‑感知 silhouette re‑projection loss**、**human‑object interaction loss**；无需任何 3D 标注。 | 在自行收集的 “野外” 数据上成功恢复自行车、摩托、冲浪板等大物体与人物的空间布局。 |
| **[38] From A Glance to “Gotcha”: Interactive Facial Image Retrieval with Progressive Relevance Feedback** | 人脸检索 | 基于 **progressive relevance feedback** 的端到端框架，在每轮检索中累积历史反馈，**无需额外标注**。 | 在 **CelebA** 上的排序百分位达到 **99 %**（最佳设置）。 |

**共性**  
- **弱标签或无标注**：利用图像级标签、检测点、关键帧或伪标签实现**自监督/半监督学习**。  
- **跨域/跨场景迁移**：通过伪标签、对齐模块或强化学习在源域已标注、目标域未标注的情形下保持性能。  
- **几何/结构约束**：多数工作在网络内部加入几何先验（如尺度、空间关系、平面定位），提升对稀疏信息的利用。

**差异亮点**  
- **[4]** 提出了 **WDA**（weakly‑supervised domain adaptation）新范式；  
- **[6]** 通过 **字典学习** 实现全序列姿态恢复，突出**全局时序上下文**；  
- **[15]** 将 **NAS** 与 **多智能体 RL** 结合，实现 **一站式** 3D 超声平面定位；  
- **[33]** 把 **变分水平集** 纳入深度管线，兼顾 **高分辨率** 与 **端到端学习**。

---

### 2.3 少样本/零样本学习与模型压缩

| 编号 | 任务 | 方法创新 | 关键实验 |
|------|------|----------|----------|
| **[2] Rethinking Recurrent Neural Networks and Other Improvements for Image Classification** | 图像分类 | 在卷积网络中加入 **RNN 作为额外层**，并构建 **end‑to‑end multimodel ensembles**；训练策略提升至 **SVHN 0.99**、**CIFAR‑100 0.9027**、**CIFAR‑10 0.9852**；在 **Surrey** 数据集创纪录 **0.949**。 | 代码公开，提供可复现平台。 |
| **[10] Hierarchical Action Classification with Network Pruning** | 动作分类 | 结合 **层次分类**、**网络剪枝** 与 **骨骼预处理**；在 **NTU‑RGB+D 60/120**、**NW‑UCLA**、**UTD‑Multimodal** 四大数据集上取得 **相当或更佳** 性能，尤其在 **NTU‑120** 上设 **新基线**。 | 通过大量 **ablation** 验证每一模块贡献。 |
| **[11] Instance Selection for GANs** | GAN 训练数据优化 | 在模型训练前**实例筛选**（基于数据密度），只保留高密度样本，进而**提升样本质量、削减模型容量**、**缩短训练时间**。 | 实验表明可显著提升 **FID**、降低训练迭代数。 |
| **[20] Learning from Few Samples
