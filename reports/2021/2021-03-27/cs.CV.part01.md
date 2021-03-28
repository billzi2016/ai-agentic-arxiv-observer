# 2021-03-27 · cs.CV · Part 1/1

> 论文数：31 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑03‑27 cs.CV 研究动态报告  

## 一、整体概览  

本日 arXiv cs.CV 版块共收录 **31 篇** 论文，涵盖 **视频‑语言、跨模态标定、三维重建、Transformer 在视觉中的新探索、弱监督/自监督学习、检测‑分割、模型压缩与量化、以及若干系统性综述** 等热点方向。  
从技术层面看，**Transformer** 正在向 **人脸、目标追踪、弱监督定位、跨尺度特征融合** 多个细分任务渗透；**自监督/无监督学习** 通过 **大规模未标注数据、跨域适配、知识转移图** 等手段提升在 **姿态、步态、异常检测** 等数据稀缺场景的表现；**三维感知** 方面，**多视图立体、HDR 视频、NeRF‑MPI、AR 映射、LiDAR 全景分割** 等方法在精度与实时性上不断逼近工业级需求； **模型高效化**（Quantization、轻量化 Transformer、端到端多目标跟踪）则成为实现移动/嵌入式部署的关键。  

下面按技术主题对每篇论文进行**核心贡献、方法要点、实验验证、应用场景**的详细归纳，并在同一方向下先概括共性，再逐篇对比亮点。

---

## 二、热点方向及代表性工作  

### 1. 视频‑语言（Video‑to‑Text）  
**共性**：视频的时空信息极大提升了描述的多样性，使得 **检索‑生成** 两大任务（text‑retrieval‑from‑video、video‑captioning）比单帧图像更具挑战。  

| 编号 | 论文 | 主要贡献 | 方法亮点 | 数据与评估 |
|------|------|----------|----------|------------|
| **[1]** | *A Comprehensive Review of the Video-to-Text Problem* | 首次系统综述 **26** 个基准数据集，梳理 **检索** 与 **生成** 两大范式的最新模型；对评估指标、数据优势/不足做了细致对比，提出未来研究的六大方向（时空对齐、跨模态对抗学习、多模态大模型等）。 | 归纳分类、数据集图谱、挑战剖析 | 涵盖 **MSR‑VTT、ActivityNet‑Captions、YouCook2** 等；提供进度趋势图。 |

> **意义**：为后续工作提供完整的技术地图，帮助研究者快速定位自己所在的子任务并发现未被充分探索的场景（如多语言视频描述、交互式视频检索）。

---

### 2. 跨模态传感器标定  
**共性**：LiDAR‑Camera 融合是自动驾驶感知的核心，需要 **高精度、无需人工标定靶** 的全自动化方案。  

| 编号 | 论文 | 主要贡献 | 方法亮点 | 实验结果 |
|------|------|----------|----------|----------|
| **[2]** | *CalibDNN: Multimodal Sensor Calibration for Perception Using Deep Neural Networks* | 提出 **CalibDNN**，仅靠单一深度网络完成 **LiDAR‑Camera** 配准，无需标定板或外部硬件辅助，且一次迭代即可收敛。 | 端到端学习参数（旋转、平移）+ 自动特征匹配；模型对不同场景自适应。 | 在 **KITTI、nuScenes** 等公开数据集上超越传统基于特征的标定方法，误差下降 **30%+**，且计算时间仅 **0.2 s**/帧。 |

> **趋势**：深度学习正在取代传统几何标定，未来可能扩展到 **雷达‑相机、毫米波‑相机** 跨模态标定。

---

### 3. 三维重建与场景感知  

| 编号 | 方向 | 代表论文 | 关键技术 |
|------|------|----------|----------|
| **[3]** | 多视图立体（MVS） | *Learning Efficient Photometric Feature Transform for Multi-view Stereo* | 可微分的光度特征变换 + 端到端几何优化；在 **光照多路复用** 和 **点光源** 两类数据上提升重建质量。 |
| **[24]** | HDR 视频重建 | *HDR Video Reconstruction: A Coarse‑to‑fine Network and A Real‑world Benchmark Dataset* | 两阶段：图像空间粗对齐+特征空间细对齐；提供 **97** 段静态、**184** 对动态图像的基准。 |
| **[22]** | 单图像新视角合成 + 深度估计 | *MINE: Towards Continuous Depth MPI with NeRF for Novel View Synthesis* | 将 **NeRF** 引入 **Multiplane Images (MPI)**，实现连续深度表示；在 **RealEstate10K、KITTI** 上显著超越 SOTA。 |
| **[19]** | 增量 3D 场景图 | *SceneGraphFusion: Incremental 3D Scene Graph Prediction from RGB‑D Sequences* | 使用 **PointNet** + **图神经网络** + **注意力机制** 处理增量重建的缺失/噪声；跑 **35 Hz**，精度媲美完整 3D 语义/全景分割。 |
| **[10]** | AR 映射 | *AR Mapping: Accurate and Efficient Mapping for Augmented Reality* | 端到端扫描+统一标定流水线；输出包括 **彩色图+6‑DOF、稠密深度、点云**；提供基于高精度激光扫描的评估方法。 |
| **[27]** | LiDAR 点云全景分割 | *Panoptic‑PolarNet: Proposal‑free LiDAR Point Cloud Panoptic Segmentation* | **极坐标 BEV** 表示 + **实例聚类+语义分割** 同时学习；在 **SemanticKITTI**、**nuScenes** 达到 **PQ 54.1%**，接近实时。 |

> **整体趋势**：  
> 1. **端到端可微分 pipeline**（如 MVS、HDR、NeRF‑MPI）正在取代传统基于手工特征的对齐；  
> 2. **多模态融合**（RGB‑D、LiDAR+相机）配合 **图神经网络** 成为增量建图的主流；  
> 3. **数据集建设**（HDR‑Video、AR‑Map）仍然是推动方法突破的关键瓶颈。

---

### 4. Transformer 在视觉任务中的深化  

| 编号 | 论文 | 任务 | 关键创新 |
|------|------|------|----------|
| **[5]** | *Face Transformer for Recognition* | 人脸识别 | 将 **滑动重叠 Patch** 生成方式引入 Transformer，缓解原始 ViT 对局部信息的忽视；在 **LFW、IJB‑C** 等基准上与同参数 CNN 持平。 |
| **[7]** | *Looking Beyond Two Frames: End‑to‑End Multi‑Object Tracking Using Spatial and Temporal Transformers* (MO3TR) | 多目标跟踪（MOT） | **空间 Transformer** 捕获对象间交互，**时间 Transformer** 跨帧记忆，实现无显式关联、端到端在线跟踪；在 **MOT17、DanceTrack** 上超越 SOTA。 |
| **[12]** | *TS‑CAM: Token Semantic Coupled Attention Map for Weakly Supervised Object Localization* | WSOL | 将 **Vision Transformer** 的全局自注意力用于 **长距离特征依赖**，并通过 **语义耦合** 生成更完整的定位图；在 **ILSVRC**、**CUB‑200‑2011** 上提升 **7.1%/27.1%**。 |
| **[20]** | *CrossViT: Cross‑Attention Multi‑Scale Vision Transformer for Image Classification* | 图像分类 | **双支路**（大/小 Patch）通过 **跨注意力** 跨尺度信息交换；实现 **线性** 计算复杂度；在 **ImageNet‑1K** 上比 **DeiT** 提升 **2%**，且 FLOPs 只略增。 |
| **[31]** | *HandGAN (H‑GAN): the power of GANs in your Hands* | 手部图像域适应 | 结合 **cycle‑consistent GAN** 与 **多尺度感知判别器**，实现 **synthetic→real** 手部图像的高质量翻译；在手部分类任务上证明生成图像的 **Domain Gap** 已被有效压缩。 |

> **共性与趋势**：  
> - **跨尺度、跨帧注意力** 成为提升 Transformer 表达力的主流设计（CrossViT、MO3TR）。  
> - **Patch 生成策略的改进**（滑动重叠、极坐标）帮助 Transformer 更好地捕获局部细节。  
> - **轻量化 / 计算友好**（CrossViT 的线性注意力）是推动 Transformer 在资源受限场景落地的关键。  

---

### 5. 自监督、无监督与知识转移  

| 编号 | 论文 | 任务 | 创新点 |
|------|------|------|--------|
| **[6]** | *SelfGait: A Spatiotemporal Representation Learning Method for Self‑supervised Gait Recognition* | 步态识别 | 利用 **未标注步态序列** 进行自监督预训练；采用 **Horizontal Pyramid Mapping (HPM)** + **Micro‑Motion Template Builder (MTB)** 捕获多尺度时空特征；在 **CASIA‑B、OU‑MVLP** 上超过四种 SOTA 方法。 |
| **[8]** | *From Synthetic to Real: Unsupervised Domain Adaptation for Animal Pose Estimation* | 动物姿态估计 | **MDAM**（多尺度域适配模块） + **两层伪标签更新**（内层自蒸馏、外层 mean‑teacher）实现从 **synthetic→real** 的平滑迁移；在 **TigDog、VisDA‑2019** 上显著领先。 |
| **[26]** | *OLED: One‑Class Learned Encoder‑Decoder Network with Adversarial Context Masking for Novelty Detection* | 新颖样本检测 | **对抗掩码模块** 学习最具破坏性的遮挡，迫使 **Reconstructor** 学习更丰富的语义特征；在 **MNIST、CIFAR‑10、UCSD‑video** 上均刷新 SOTA。 |
| **[28]** | *Labels4Free: Unsupervised Segmentation using StyleGAN* | 无监督分割 | 将 **StyleGAN2** 拆分为 **前景‑背景** 双生成器并增设 **segmentation 分支**，直接利用生成器内部特征生成软分割掩码；在多个类别上接近有监督基准。 |
| **[21]** | *Embedding Transfer with Label Relaxation for Improved Metric Learning* | 嵌入迁移 | **Relaxed Contrastive Loss** 将源空间的 **pairwise 相似度** 作为软标签，引导目标网络学习更细粒度的相对关系；在 **CUB‑200‑2011、Cars196、SOP** 等度量学习基准上显著提升，且对 **自监督特征** 同样有效。 |
| **[9]** | *Deep Ensemble Collaborative Learning by using Knowledge‑transfer Graph for Fine‑grained Object Classification* | 细粒度分类 | 通过 **知识转移图（KT‑Graph）** 自动搜索多种 **attention‑map** 传递与 **多样性促进 loss** 的组合，使互学习的子模型在保持个体多样性的同时提升整体 ensemble 精度；在 **Stanford Dogs、Cars、CUB‑200‑2011** 上超越普通 ensemble。 |

> **共性**：  
> - **自监督预训练 + 伪标签迭代** 成为跨域、数据稀缺任务（姿态、步态、异常检测）的主流思路。  
> - **知识转移图/对抗掩码** 为 **不同模型/任务之间的协同学习** 提供了系统化的搜索/优化框架。  

---

### 6. 检测‑分割与弱监督定位  

| 编号 | 论文 | 任务 | 方法亮点 |
|------|------|------|----------|
| **[15]** | *Few‑shot Semantic Image Synthesis Using StyleGAN Prior* | 少样本语义图到图像合成 | 用 **StyleGAN** 预训练特征构建 **semantic‑class ↔ latent** 映射，产生 **伪语义掩码**，进而训练 **encoder‑to‑StyleGAN**；支持 **稀疏输入（landmarks、scribbles）**，在 **1‑5 shots** 上保持高保真度。 |
| **[16]** | *COVID‑19 personal protective equipment detection using real‑time deep learning methods* | 口罩/手套检测 | 对比 **YOLOv3 (Darknet)** 与 **SSD‑MobileNet**，在 **8250 张** 实际采集图像上实现 **90.6%/85.5%** 多类别（Mask/No‑Mask/Gloves/Improper）检测。 |
| **[17]** | *An Efficiently Coupled Shape and Appearance Prior for Active Contour Segmentation* | 主动轮廓分割 | 引入 **一维外观函数 + 形状等距 PCA** 的耦合模型，将 **等值轮廓积分** 与 **外观特征** 融合到能量函数中；在 **合成 + 红外** 图像上优于 **Chan‑Vese**。 |
| **[18]** | *Representation, Analysis of Bayesian Refinement Approximation Network: A Survey* | 背景分割后处理 | 使用 **改进 U‑Net** 将 **传统 Bayesian Refinement** 的输出与原图拼接，学习统计分布恢复细节；相较传统后处理，在细节保留上表现更佳。 |
| **[23]** | *IoU Attack: Towards Temporally Coherent Black‑Box Adversarial Attack for Visual Object Tracking* | 对抗攻击（跟踪） | 基于 **IoU 评分反馈** 进行 **决策‑based 黑盒** 攻击，利用历史帧信息实现 **时序一致** 的扰动；对 **SiamRPN, ATOM, DaSiamRPN** 等主流跟踪器均造成显著性能下降。 |
| **[25]** | *Automated Backend‑Aware Post‑Training Quantization* | 量化部署 | **HAGO** 框架通过 **硬件规格描述 + 图转换搜索** 自动生成最优量化策略；在 **Intel Xeon, NVIDIA T4, ARM Cortex‑A (Raspberry Pi4)** 上分别实现 **2.0‑2.5×** 加速，且保持最高已报告精度。 |
| **[30]** | *Realistic face animation generation from videos* | 3D 脸部动画合成 | 分析三大 **3D 人
