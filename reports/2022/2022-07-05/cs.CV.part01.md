# 2022-07-05 · cs.CV · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑07‑05 计算机视觉（cs.CV）每日研究动态报告  

**文献总量：73 篇**（第 1/1 部分）  

本报告在严格遵循每篇摘要原文信息的前提下，对同质研究方向进行归类、共性概括，并在每一子方向中挑选出代表性工作、创新要点以及可能的后续趋势。全部专有名词、模型、数据集、方法名称均保留原英文形式，以便读者检索原文。报告面向非专业读者，在每个技术点后提供简要科普解释，帮助快速把握前沿动向。

---  

## 1. 热点方向概览  

| 方向 | 涉及篇数 | 核心主题 | 代表性关键词 |
|------|----------|-----------|--------------|
| **目标检测 / 检索的跨域 / 开放词汇** | 9 | ① 域自适应目标检测（UniDAOD）<br>② 开放词汇多标签分类<br>③ 开放词汇 3D 检测<br>④ 多模态知识迁移 | US‑DAF、MKT、OV‑3DETIC、Universal Domain Adaptive Object Detector |
| **显著性 / Saliency 与解释性** | 5 | Salient Object Detection（RSI‑SOD）<br>Saliency 增强（SESS）<br>可解释模型的层级符号规则 | AGNet、SESS、Hierarchical Symbolic Reasoning、GLANCE |
| **轻量化、模型压缩与实时跟踪** | 4 | UAV 实时跟踪、模型剪枝、轻量化检测、快速姿态估计 | P‑SiamFC++、Rank‑Based Filter Pruning、SiamMask、PatchZero |
| **多模态 / 跨模态对齐** | 7 | 视觉‑语言、图像‑文本、视频‑语言、跨模态检索、语义映射 | MKT、CLEAR、GLANCE、ViLT‑style 的知识蒸馏、CoBEVT |
| **三维感知、点云 & BEV 表示** | 7 | 视觉‑几何（3DPAG、PolarBEV、CoBEVT、OV‑3DETIC）<br>多视角检测、体素重建 | 3DPAG、PolarBEV、CoBEVT、OV‑3DETIC、Multi‑view Detection with Cardboard Human Modeling |
| **生成模型、图像/视频伪造检测与防御** | 6 | 对抗补丁防御、视频伪造检测、GAN 指纹、Stylized NeRF、加速采样 | PatchZero、FCAN‑DCT、RepMix、SNeRF、Accelerating Score‑based Generative Models |
| **自监督 / 半监督 / 开放世界 SSL** | 6 | 联邦自监督视频、开放世界半监督、伪标签、类别发现 | FedVSSL、OpenLDN、Open‑World Semi‑Supervised Learning、Towards Realistic SSL |
| **医学影像与生物特征** | 5 | 骨折检测、指静脉识别、快速 MRI 重建、视网膜疾病多标签、肺部/脑部形状分析 | ORF‑Net、Finger‑Vein Survey、Swin Deformable Attention U‑Net Transformer、Multi‑Label Retinal Disease Classification、CASHformer |
| **数据稀缺、长尾、主动学习、蒸馏** | 5 | 长尾视觉、双分支网络、主动学习一致性、特征蒸馏、归一化改进 | DBN‑Mix、ST‑CoNAL、PKD、Understanding and Improving Group Normalization、Training Dual Branch Network Using Bilateral Mixup |
| **视觉任务新范式（光流、光照、超分辨率）** | 5 | 视频超分辨率与去噪、光照增强、光流、光学遥感 | DP3DF、Deep Parametric 3D Filters、PatchZero（也可归入防御）、Image Amodal Completion Survey、DeepPS2 |
| **交互式/智能系统** | 5 | 虚拟现实透视合成、机器人抓取协同、自动驾驶异常检测、手术技能评估、AI 导航 | NeuralPassthrough、DualAfford、Trajectory‑based Anomaly Detection、Video‑based Surgical Skills Assessment、CLEAR |

> **科普提示**：  
> - **跨域/开放词汇**：指模型在训练时只见到部分类别（源域），但在推理时需要识别新出现的、从未标注过的类别（目标域）。  
> - **显著性（Saliency）**：模型给出的“热图”标记图像中哪些像素最吸引网络注意，常用于解释或弱监督。  
> - **轻量化/实时跟踪**：在算力受限的场景（如无人机、移动端）必须在保持足够精度的同时大幅压缩模型体积或计算量。  

---

## 2. 代表性工作与核心贡献  

### 2.1 目标检测与开放词汇  

| 号 | 标题 | 关键创新 | 任务/数据集 | 亮点 |
|----|------|----------|--------------|------|
| **[1]** | *Attention Guided Network for Salient Object Detection in Optical Remote Sensing Images* | 两阶段：位置增强（语义+上下文注意）+细节精炼（自我精炼 + 逆注意）+ 混合损失（像素/区域/统计） | RSI‑SOD（光学遥感） | 首次针对遥感复杂尺度/形状提出专用注意力网络，显著提升复杂场景下的显著目标定位。 |
| **[2]** | *Universal Domain Adaptive Object Detector* (US‑DAF) | ① Filter Mechanism 抑制私有类负迁移 ② Multi‑Label Scale‑Aware Adapter 对齐尺度 ③ 多场景（Open‑Set / Partial‑Set / Closed‑Set） | Clipart1k、Watercolor | 同时解决 **类别迁移** 与 **尺度迁移** 两大难题，实现 7%+ 相对增益。 |
| **[18]** | *Open‑Vocabulary Multi‑Label Classification via Multi‑Modal Knowledge Transfer* (MKT) | 利用 VLP（Vision‑Language Pre‑training）模型进行跨模态知识蒸馏 + Prompt Tuning + 双流局部/全局特征捕获 | 多标签零样本基准 | 首次在多标签任务上把 **多模态** 知识转移到未见标签，刷新 SOTA。 |
| **[29]** | *Open‑Vocabulary 3D Detection via Image‑level Class and Debiased Cross‑modal Contrastive Learning* (OV‑3DETIC) | ① 伪标签生成（图像‑点云双模态）② 去偏差跨模态对比学习，保持推理时的实时性 | SUN‑RGBD、ScanNet | 将 ImageNet1K 类别映射到点云，实现 **点云开放词汇检测**，显著提升 mAP（+10%). |
| **[30]** | *Multi‑view Detection with Cardboard Human Modeling* | 用射线追踪得到粗略 3D 深度，将行人建模为薄纸盒点云，跨视角聚合 | 多摄像头行人检测基准 | 解决传统 2D‑投影误差，提升跨视角投影的精度。 |
| **[33]** | *PKD: General Distillation Framework for Object Detectors via Pearson Correlation Coefficient* | 通过 Pearson 相关系数对齐老师/学生特征，抑制幅度差异和噪声 | COCO 目标检测 | 兼容 **异构检测器**，在同构/异构场景均提升 4%+ mAP。 |
| **[45]** | *Automatic inspection of cultural monuments using deep and tensor‑based learning on hyperspectral imagery* | Rank‑R 张量学习模型，对高维光谱数据进行缺陷分类，抗过拟合 | UNESCO 文化遗产光谱数据 | 在 **高光谱** 场景中比传统深度网络更稳健。 |
| **[53]** | *CoBEVT: Cooperative Bird's Eye View Semantic Segmentation with Sparse Transformers* | FAX（Fused Axial Attention）稀疏跨视角/跨车协同特征融合 | OPV2V (V2V 感知) | 第1个多车、多摄像头的 **协同 BEV 语义分割** 框架，实时且 SOTA。 |
| **[54]** | *Detecting and Recovering Sequential DeepFake Manipulation* | 构建 **Seq‑DeepFake** 数据集、SeqFakeFormer (Transformer) 将检测视作图像‑序列任务 | Seq‑DeepFake 数据集 | 能够 **逐步定位** 多步脸部编辑操作，开启伪造检测新方向。 |

> **趋势**：跨域/开放词汇检测正从 **单一标签迁移** 向 **多尺度、跨模态、跨视角** 多维度迁移演进。知识蒸馏、对比学习与自监督生成的伪标签是核心技术路线。

### 2.2 显著性（Saliency）与可解释性  

| 号 | 标题 | 创新点 | 实验/数据集 | 价值 |
|----|------|--------|-------------|------|
| **[4]** | *Rank‑Based Filter Pruning for Real‑Time UAV Tracking* | 首次使用 rank‑based 过滤器剪枝 SiamFC++，实现 UAV‑级实时跟踪与精度平衡 | UAV123@10fps、DTB70、UAVDT、Vistrone2018 | 为轻量化跟踪提供 **结构化剪枝** 思路。 |
| **[5]** | *SESS: Saliency Enhancing with Scaling and Sliding* | 多尺度‑滑动窗口融合 + 通道加权融合，对现有显著图方法 **模型无关** 增强 | 对象识别/检测基准 | 解决显著图对 **尺度、重复目标、干扰噪声** 的鲁棒性不足。 |
| **[21]** | *Hierarchical Symbolic Reasoning in Hyperbolic Space for Deep Discriminative Models* | 使用超球几何构建符号层级抽象，生成 **层级符号规则** 而非单层特征重要性 | MNIST、AFHQ | 为 **多层次解释** 提供理论与实现框架。 |
| **[22]** | *GLANCE: Global to Local Architecture‑Neutral Concept‑based Explanations* | 双代理（twin‑surrogate）框架：从 CNN latent 中抽取概念 → 生成因果图 → 局部/全局可视化 | Morpho‑MNIST、FFHQ | 将 **概念层次** 与 **因果图** 结合，实现跨网络结构的解释。 |
| **[41]** | *Improving Semantic Segmentation in Transformers using Hierarchical Inter‑Level Attention* (HILA) | 在层级 Transformer 中加入 Bottom‑Up/Top‑Down 交互，提升低层定位能力 | SegFormer、Swin Transformer | 为 **Transformer** 在语义分割上提供 **细粒度定位** 支持。 |
| **[46]** | *DBN‑Mix: Training Dual Branch Network Using Bilateral Mixup Augmentation for Long‑Tailed Visual Recognition* | 双采样（均匀 + 重平衡）混合增强 + 类别温度标度 | 长尾数据集 | 在 **长尾** 场景下显著提升少数类的召回率。 |
| **[47]** | *Activation Template Matching Loss for Explainable Face Recognition* (ECLoss) | 通过通道激活模板匹配让每个卷积通道对应 **面部部位**，无需额外标注 | 多人脸验证数据 | 兼具 **可解释性** 与 **精度提升**。 |

> **趋势**：解释性从 **像素级热图** 向 **层级符号、概念图、因果结构** 跨模态迁移；同时 **显著图增强** 技术正趋向 **模型无关、可插拔**，方便在现有网络上快速部署。

### 2.3 轻量化、实时跟踪与防御  

| 号 | 标题 | 方法 | 目标 | 结果 |
|----|------|------|------|------|
| **[4]** | Rank‑Based Filter Pruning for Real‑Time UAV Tracking | P‑SiamFC++（剪枝） | UAV 端实时跟踪 | 在四大 UAV 基准上显著超越 SOTA |
| **[38]** | SiamMask: A Framework for Fast Online Object Tracking and Segmentation | 将二值分割任务加入 Siamese 网络，单框初始化 | 实时跟踪 + 分割 | 55 FPS，视频跟踪 SOTA，分割表现亦竞争 |
| **[7]** | PatchZero: Defending against Adversarial Patch Attacks by Detecting and Zeroing the Patch | 像素级补丁检测 + “零化” + 两阶段对抗训练 | 分类、目标检测、视频分类 | 在 ImageNet、PASCAL VOC、UCF101 等均达 SOTA 防御，几乎不影响正常性能 |
| **[52]** | Efficient Spatial‑Temporal Information Fusion for LiDAR‑Based 3D Moving Object Segmentation | 双分支 (空间/时间) + Motion‑guided Attention + 点云稀疏卷积 | LiDAR‑MOS (SemanticKITTI) | IoU 超过现有最佳，在线运行帧率满足传感器实时需求 |
| **[71]** | Query‑Efficient Adversarial Attack Based on Latin Hypercube Sampling | LHS‑BA 用拉丁超立方采样改进边界攻击的梯度估计 | 黑盒攻击 | 同等查询预算下梯度估计更精准，显著减少查询数 |
| **[65]** | Effectivity of super resolution convolutional neural network for the enhancement of land cover classification from medium resolution satellite images | SRCNN 超分辨率提升 LANDSAT‑7 影像分辨率 | 森林覆盖分类 | 与双线性、双三次插值相比，像素误分类率下降显著 |

> **趋势**：**模型压缩** 与 **对抗防御** 正在同一平台上交叉实现（如 PatchZero 直接利用像素级检测与“零化”），而 **实时跟踪** 通过结构化剪枝或加入轻量分割任务（SiamMask）实现 **高帧率 + 多任务**。在 LiDAR 与光谱数据上，**时空特征融合** 仍是突破口。

### 2.4 多模态、跨语言与跨域对齐  

| 号 | 标题 | 关键技术 | 覆盖任务 |
|----|------|----------|----------|
| **[18]** | Open‑Vocabulary Multi‑Label Classification via Multi‑Modal Knowledge Transfer (MKT) | VLP（Vision‑Language Pre‑training）模型蒸馏 + Prompt Tuning + 双流特征 | 多标签零样本分类 |
| **[49]** | CLEAR: Improving Vision‑Language Navigation with Cross‑Lingual, Environment‑Agnostic Representations | 跨语言共享视觉对齐语言嵌入 + 环境无关视觉对齐（对象匹配约束） | VLN（Room‑Across‑Room） |
| **[44]** | Robustness Analysis of Video‑Language Models Against Visual and Language Perturbations | 构建 MSRVTT‑P、YouCook2‑P 两大
