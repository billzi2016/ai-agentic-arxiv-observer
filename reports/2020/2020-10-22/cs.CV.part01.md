# 2020-10-22 · cs.CV · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑10‑22 cs.CV 研究动态报告  

**报告目的**：基于当天 arXiv（第 1 部分，共 43 篇）发布的标题与摘要，梳理当日计算机视觉（Computer Vision）领域的热点方向、代表性工作、创新方法及值得关注的趋势。所有阐述均严格依据摘要内容，未经捏造；专有名词、模型、数据集、方法名称均保留原英文形式。

---

## 1. 当日热点方向概览  

| 序号 | 方向 | 关键关键词（摘要中体现） | 典型代表 |
|------|------|--------------------------|----------|
| 1 | **协同感知与车联网感知** | CAV、Cooperative LIDAR Object Detection、Feature Sharing、Bandwidth‑Adaptive、Decentralized Alignment、Volony 数据集 | ① Band**width‑Adaptive Feature Sharing for Cooperative LIDAR Object Detection** |
| 2 | **少样本 / 零样本学习** | Few‑Shot Segmentation、Few‑Shot Object Detection、Generalized Zero‑Shot Learning、Graph‑Based Priors、Manifold‑Based Few‑Shot Recognition | ③ Learning Graph‑Based Priors for GZSL、7 Task‑Adaptive Feature Transformer、23 Restoring Negative Information in Few‑Shot Object Detection、40 Few‑Shot Image Recognition with Manifolds |
| 3 | **隐式 3D 表示与点云处理** | Occupancy Function、Implicit Surface Reconstruction、Meta‑Registration、Frustum‑Based 3D Tracking、Point Cloud Registration | 4 Learning Occupancy Function, 13 3D Meta‑Registration, 14 F‑Siamese Tracker |
| 4 | **高效/可伸缩网络结构** | Scale‑Permuted Backbone、EfficientNet、SpineNet、Compound Scaling、Dynamic Channel Masking、AutoPruning | 6 Efficient Scale‑Permuted Backbone, 36 AutoPruning, 38 LaneATT |
| 5 | **自监督 / 对抗 / 稳健学习** | Self‑Supervised Shadow Removal、Contrastive Learning with Adversarial Examples、Once‑for‑All Adversarial Training、Deep Video Prior、Noise2Same、Self‑Supervised Denoising、Adversarial Training | 21 Self‑Supervised Shadow Removal、27 Once‑for‑All Adversarial Training、34 Noise2Same、39 Contrastive Learning with Adversarial Examples |
| 6 | **弱监督/多任务可解释性** | Class‑Activation Map、Weakly‑Supervised Localization、Weakly‑Supervised Temporal Action Localization、Comprehensive Attention Self‑Distillation、Test‑Time Augmentation | 12 High resolution weakly supervised localization, 20 Two‑Stream Consensus Network, 37 Comprehensive Attention Self‑Distillation, 5 Learning Loss for Test‑Time Augmentation |
| 7 | **生成模型与少样本适配** | Few‑Shot GAN、Few‑Shot Image Reconstruction (QISTA‑Net‑s/n)、Sparse Signal Reconstruction、Generative Adversarial Networks for Unsupervised Segmentation、Few‑Shot GAN | 2 QISTA‑Net, 33 Few‑Shot Adaptation of GANs, 8 GAN based Unsupervised Segmentation |
| 8 | **视频 / 时序信息处理** | Novel View Synthesis from 6‑DoF Pose、Video Temporal Consistency、Deepfake Detection (spatio‑temporal), Action Recognition (2D/3D CNN) | 10 Novel View Synthesis, 28 Blind Video Temporal Consistency, 29 Spatio‑temporal Features for Deepfake Detection, 24 Deep Analysis of CNN‑based Spatio‑temporal Representations |
| 9 | **医学影像与生物特征** | Retina AMD grading (unsupervised), Fingerprint Orientation Estimation, OCT for Iris PAD, Medical CAM, Shadow Removal, Cellular Segmentation | 35 Unsupervised deep learning for AMD, 18 Robust Fingerprint Orientation, 43 Viability of OCT for Iris PAD, 12 Pylon |
| 10| **跨模态 / 多模态交互** | Image‑Text Matching, Gaze‑guided video editing, Augmented Reality for ASD, Text Localization (TLGAN) | 17 Learning Dual Semantic Relations, 31 GAZED, 30 AEGIS, 16 TLGAN |
| 11| **新兴视觉Transformer** | Vision Transformer (ViT) 直接对图像块做注意力 | 32 An Image is Worth 16x16 Words |

从数量来看，**少样本/零样本学习**、**高效网络与资源分配**、以及**自监督/对抗稳健学习**是本轮提交的重点；**点云与隐式3D重建**、**视频时序一致性**、**医学影像弱监督**亦形成数量可观的子方向。

---

## 2. 代表性工作深入解读  

### 2.1 协同感知：带宽自适应特征共享  
**论文**：*Bandwidth‑Adaptive Feature Sharing for Cooperative LIDAR Object Detection*（[1]）  
- **背景**：CAV（Connected and Autonomous Vehicles）需要共享感知信息以克服遮挡与传感器视距限制。  
- **核心贡献**：在原有 **FS‑COD**（Feature‑Sharing Cooperative Object Detection）框架上，引入 **带宽自适应** 机制，使特征共享过程能够根据无线网络实时容量动态调节；并提出 **去中心化共享数据对齐 (decentralized shared data alignment)** 方法，提升多车之间的特征配准精度。  
- **实验**：在 **Volony** 数据集上验证，平均精度（AP）显著优于原 FS‑COD。  

*意义*：首次在协同感知文献中系统地考虑 **通信资源约束** 与 **特征对齐** 双重问题，为车联网感知的实用化提供了可扩展的技术路径。

---

### 2.2 少样本/零样本学习的图结构先验  
**论文**：*Learning Graph‑Based Priors for Generalized Zero‑Shot Learning*（[3]）  
- **核心思路**：在 **GZSL**（Generalized Zero‑Shot Learning）任务中，引入 **标签关系图**，通过 **变分自编码器 (VAE)** 的对齐机制学习一组 **先验分布**，强制嵌入空间遵循图结构。  
- **实验**：在 **CUB** 与 **SUN** 两大基准上超越强基线，证明图结构先验能有效缓解 “seen‑unseen” 偏差。  

*意义*：首次把 **显式图结构** 融入生成式 ZSL 框架，提供了在无样本类别上更可靠的特征生成方式。

---

### 2.3 高效可伸缩 Backbone：Scale‑Permuted + 资源学习  
**论文**：*Efficient Scale‑Permuted Backbone with Learned Resource Distribution*（[6]）  
- **创新**：在 **SpineNet** 的 **scale‑permuted** 设计上，加入 **efficient operations** 与 **compound scaling**；进一步通过 **learned resource distribution**（对每层通道数/计算量进行全局优化）提升整体效率。  
- **结果**：在 **object detection** 上超越基于 **EfficientNet** 的最新模型；在 **分类** 与 **语义分割** 上保持竞争力。  

*意义*：开启了 **非均匀资源分配** 在 **scale‑permuted** 结构中的研究，表明在对算力受限的场景（移动端、嵌入式）仍可取得高精度。

---

### 2.4 自监督影子去除：无需配对数据  
**论文**：*Self‑Supervised Shadow Removal*（[21]）  
- **方法**：利用 **条件遮罩** 构建自监督任务，网络在同一图像上同时学习“去阴影”和“加阴影”。不依赖 **shadow‑free / shadow‑paired** 数据，仅用 **单张含阴影图像** 进行训练。  
- **成效**：在 **ISTD** 与 **USR** 两大数据集上刷新定量与定性指标，成为 **单图像阴影去除** 的新状态‑of‑the‑art。  

*意义*：展示了 **自监督** 在高层次视觉任务（光照校正）中的潜力，突破了传统需要大量人工标注的瓶颈。

---

### 2.5 视频时序一致性：Deep Video Prior  
**论文**：*Blind Video Temporal Consistency via Deep Video Prior*（[28]）  
- **核心**：不依赖大规模标注数据，仅在 **原始‑处理视频对** 上训练 **卷积网络**，利用 **深度视频先验 (Deep Video Prior)** 自动学习时序一致性约束；提出 **迭代重加权** 训练策略应对多模态不一致。  
- **实验**：在 7 种常见视频处理任务（风格迁移、颜色校正等）中均显著优于基于 **光流** 的传统方法。  

*意义*：提供了一种 **盲**（无需显式光流）实现 **时序一致性** 的通用框架，对后期视频增强与编辑具有广泛应用价值。

---

### 2.6 Vision Transformer：纯 Transformer 取代 CNN  
**论文**：*An Image is Worth 16×16 Words: Transformers for Image Recognition at Scale*（[32]）  
- **贡献**：直接对 **图像块 (16×16 patch)** 应用 **Transformer**，在大规模预训练后迁移到 **ImageNet、CIFAR‑100、VTAB** 等中等规模数据集，达到或超越最先进 **CNN** 的精度，同时训练资源显著降低。  

*意义*：标志着 **Transformer** 结构已跨越 NLP，进入 **纯视觉任务** 的可行性阶段，为后续 **ViT‑family** 的快速迭代奠定基石。

---

## 3. 新颖方法全盘盘点（按主题归类）

### 3.1 车联网与感知  
- **[1]** 带宽自适应特征共享 + 去中心化对齐（Volony）。  
- **[38]** LaneATT：基于 anchor 的实时车道检测 + 全局注意力聚合。  

### 3.2 稀疏重建与压缩感知  
- **[2]** QISTA‑Net‑s：基于 **ℓq‑ISTA** 的可解释迭代网络，采用动量加速；  
- **[2]** QISTA‑Net‑n：在 **QISTA** 基础上加入卷积字典，实现 **图像 CS** 重建。  

### 3.3 零样本/少样本学习  
- **[3]** 图结构先验 + VAE（CUB、SUN）。  
- **[7]** Task‑Adaptive Feature Transformer (TAFT) + Deeplab V3+（PASCAL‑5i）。  
- **[23]** 负样本恢复 + RepMet 框架（ImageNet‑LOC、PASCAL VOC）。  
- **[40]** 基于类原型的流形投影与 Markov 链（ImageNet、CUB‑200）。  

### 3.4 隐式 3D 重建 & 点云  
- **[4]** 基于 **PCNN** 的占用函数学习（ShapeNet、McGill）。  
- **[13]** 3D Meta‑Registration：Learner + Meta‑Learner 双层元学习（ModelNet、FlyingThings3D、KITTI）。  
- **[14]** F‑Siamese Tracker：2D Siamese + 3D Frustum + 在线精度验证（KITTI Tracking）。  

### 3.5 生成模型与少样本适配  
- **[8]** GAN‑based 无监督细胞微绒毛分割：宏观 vs 微观对象数匹配实验。  
- **[33]** Few‑Shot GAN (FSGAN)：奇异值适配 + 冻结奇异向量（5‑100 图像）。  
- **[2]** QISTA‑Net‑n：将 **QISTA** 展开并加入卷积层作字典。  

### 3.6 视觉 Transformer  
- **[32]** Vision Transformer (ViT) – 纯 Transformer 对图像块建模。  

### 3.7 弱监督与可解释  
- **[12]** PYLON：高分辨率弱监督定位网络，改进 GAP 与 GN 对 CAM 的负面影响（NIH ChestX‑ray14）。  
- **[20]** Two‑Stream Consensus Network (TSCN)：迭代伪标签更新 + 注意力归一化损失（THUMOS14、ActivityNet）。  
- **[37]** Comprehensive Attention Self‑Distillation (CASD)：多变换、多层注意力聚合，提高 WSOD 一致性（PASCAL VOC, MS‑COCO）。  
- **[5]** 学习损失预测进行实例级测试时增强 (Test‑Time Augmentation)。  

### 3.8 视频／时序处理  
- **[10]** 两阶段网络 (GenNet + RefineNet) 从 **6‑DoF Pose** 合成新视角。  
- **[22]** 基于 **累计时间差分** 的图像序列排序网络（UCF101、DAVIS）。  
- **[24]** 大规模 2D/3D CNN 对比实验，揭示效率提升但精度提升有限。  
- **[28]** Deep Video Prior：盲视频时序一致性。  

### 3.9 医学与生物特征  
- **[12]** PYLON（弱监督定位）。  
- **[18]** 综述指纹方向估计的梯度 vs 深度学习混合趋势。  
- **[21]** 自监督阴影去除（ISTD、USR）。  
- **[35]** 基于 NPID 的无监督 AMD 分级（AREDS）。  
- **[43]** OCT 与传统 NIR/可见光比较，验证在虹膜活体攻击检测上的可行性（VGG19/ResNet50/DenseNet121）。  

### 3.10 对抗与鲁棒性  
- **[27]** Once‑for‑All Adversarial Training (OAT)：模型条件化超参数，实现 “免费” 准确率‑鲁棒性权衡；引入 **dual BN**。  
- **[39]** CLAE：对比学习引入对抗样本，构造更难正负对。  

### 3.11 多模态与交互  
- **[17]** Dual Semantic Relations Attention Network (DSRAN) —— 图注意力同时强化区域‑区域 与 区域‑全局 关系。  
- **[30]** AEGIS：AR 辅助 ASD 用户的实时表情识别（TimeConvNet）。  
- **[31]** GAZED：利用 eye‑gaze 进行宽视角视频编辑的能量最小化模型。  
- **[16]** TLGAN：仅 10 张标注收据图片即可实现高精度文档文字定位。  

### 3.12 其它重要创新
