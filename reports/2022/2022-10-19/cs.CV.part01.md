# 2022-10-19 · cs.CV · Part 1/1

> 论文数：62 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑10‑19 cs.CV 研究动态报告  

**报告撰写原则**  
- 全部内容基于论文摘要，未经增删、杜撰。  
- 专有名词、模型、数据集、算法名称均保留英文原文。  
- 兼顾专业深度与科普可读性，力求让非专业读者也能把握每项工作的核心贡献。  

---

## Ⅰ 热点方向概览

| 方向 | 关键技术/关键词 | 代表论文（摘要） |
|------|----------------|------------------|
| **多模态/跨模态学习** | Vision‑Language Prompt、跨模态注意力、Cross‑modal Fusion、跨域对齐 | CPL(16)、CSCA(17)、XModalViT(30)、CroCo(41)、HAVANA(39) |
| **低成本/弱标签学习** | 伪标签阈值优化、半监督噪声抑制、主动学习、少标注自监督 | (1) Pseudo‑label阈值优化、(24) Pseudo‑label噪声抑制、(36) Active‑learning for imbalanced data、(22) p³VAE、(11) LAVA |
| **实时/高效检测** | YOLO、Centroid tracking、轻量化网络、GPU/CPU 低时延 | (2) Wrong‑Way Vehicle Detection、(31) Pedestrian detection (YOLOv5s)、(29) RLM‑Tracking、(3) Lane detection (22 ms/frame) |
| **视觉定位与导航** | Visual Place Recognition、SLAM、深度完成、全景深度、点云/激光、AR‑benchmark | GSV‑Cities(4)、LaMAR(45)、GraphCSPN(44)、360‑Depth (21)、CroCo(41) |
| **生成/翻译/风格化** | 全身漫画化、OCR‑VQGAN、图像‑文本检索、视觉‑语言对齐、3D 动作生成 | WebtoonMe(12)、OCR‑VQGAN(58)、VTC(50)、PoseGPT(35) |
| **可靠性与安全** | 不确定性传播、对抗攻击检测、后门防御、分布漂移检测 | (15) Comparison score uncertainty、(62) Point‑cloud feature for adversarial attacks、(56) Window‑based shift detection、(55) FedDetect |
| **数据集/基准** | 大规模跨城市/跨场景数据、合成声纳、手套‑手姿态、CAD B‑Rep、OpenEarthMap、Open‑AR benchmark | GSV‑Cities(4)、MC‑hands‑1M(25)、Synthetic Sonar (8)、OpenEarthMap(42)、Open‑AR benchmark LaMAR(45) |

> **总体趋势**：从单一视觉任务向 **多模态、跨域、低标注** 的综合学习迁移；同时对 **实时性、计算效率、鲁棒性** 的需求日益强烈，推动了轻量化模型、硬件‑友好算法以及对 **不确定性/安全** 的系统评估方法的出现。  

---

## Ⅱ 代表性工作细分

下面按技术主题进一步展开，兼顾所有 62 篇论文的核心贡献、方法特点、实验对象与应用场景。

### 1️⃣ 多模态/跨模态对齐与融合  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/数据集 |
|------|------|----------|----------|--------------|
| 16 | **CPL: Counterfactual Prompt Learning for Vision and Language Models** | 首创 **Counterfactual Prompt**：通过最小化非垃圾特征变化构造对比样本，提升 CLIP‑类模型的 few‑shot 泛化。 | 同时利用 **counterfactual 生成** 与 **对比学习**；在推理阶段去掉额外模块，保持轻量。 | CLIP on ImageNet‑7, image‑text retrieval, VQA；在 7 个 unseen 类别上提升 3.55%（相对）。 |
| 17 | **Spatio‑channel Attention Blocks for Cross‑modal Crowd Counting** | 引入 **CSCA** 块，可无缝嵌入任意 RGB、热成像或深度 backbone，实现跨模态计数。 | 两阶段：① 跨模态空间注意捕获全局关联；② 渠道注意自适应聚合。 | RGB‑T 与 RGB‑D 人群计数基准，取得 SOTA。 |
| 30 | **Cross‑Modal Fusion Distillation for Fine‑Grained Sketch‑Based Image Retrieval** | 用 **XModalViT** 融合草图与照片特征，随后通过 **对比‑关系蒸馏** 把多模态知识转移到单模态编码器。 | 采用 Vision Transformer + cross‑attention；蒸馏阶段保留 modality‑specific 信息。 | Shoe‑V2、Chair‑V2、Sketchy 三大细粒度数据集，均刷新 SOTA。 |
| 41 | **CroCo: Self‑Supervised Pre‑training for 3D Vision Tasks by Cross‑View Completion** | 将 **Masked Image Modeling** 拓展为 **跨视图完成**：用另一视角恢复被遮盖的区域，迫使模型学习空间对应。 | 只需两张同场景图像，无需额外标签；在深度估计、光流、相对位姿等任务上均实现竞争性结果。 | KITTI、NYU‑Depth、FlyingThings3D 等 3D 视觉数据。 |
| 39 | **HAVANA: Hard negative‑aware Self‑supervised Contrastive Learning for ALS point clouds** | 通过 **AbsPAN**（基于 k‑means 的正负样本过滤）克服传统对比学习中负样本误判的问题。 | 仅使用 10% 有标签数据即可在 ISPRS ALS 数据集上达到 94% 超监督上限。 | 大规模空中激光扫描点云。 |

> **意义**：这些工作展示了 **跨模态“信息互补”** 已从“抽取统一特征”转向 **保留并融合 modality‑specific 信息**，并通过 **对比/蒸馏/反事实** 等新颖训练策略提升少样本或零样本泛化。

### 2️⃣ 低标注/半监督与伪标签优化  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| 1 | **Non‑iterative optimization of pseudo‑labeling thresholds** | 首次通过 **直接在验证集上最大化 $F_{\beta}$** 来求解伪标签阈值，省去迭代搜索与多轮学生模型训练。 | 只需一次评估即可得到最佳阈值，实验在 COCO/VOC 上的 mAP 与网格搜索持平。 | 多数据集目标检测（COCO、VOC）。 |
| 24 | **Pseudo‑Label Noise Suppression for Semi‑Supervised Semantic Segmentation** | 提出三步噪声控制：① 基于 cow‑pattern 的混合增强；② 基于模型反馈的 **loss weighting**；③ 对低置信度伪标签的系统性过滤与分析。 | 实证证明低置信度伪标签仍有价值，能在 Cityscapes、PASCAL‑VOC 等上超越 SOTA。 | 语义分割 (Cityscapes、PASCAL). |
| 36 | **Active Learning for Imbalanced Civil Infrastructure Data** | 将 **二元判别器** 替代传统 acquisition function，专门针对 **高度不平衡且已有海量标注** 的情况。 | 在 CIFAR‑10 上提升 5%，在自建土木结构数据集上提升 38% 精度。 | 大规模不平衡结构检测数据。 |
| 22 | **Physics‑informed Variational Autoencoders (p³VAE)** | 将 **非可训练物理层** 融入 VAE latent，半监督地对 **环境因素**（光照、噪声等）进行显式建模。 | 在真实/模拟数据上实现更好的外推与可解释的 disentanglement。 | 合成及真实光学数据集。 |
| 11 | **LAVA: Label‑efficient Visual Learning and Adaptation** | 通过 **自监督 + 类语义 grounding** 生成鲁棒伪标签，并采用 **multi‑crop** 生成高质量伪标签，解决 **domain‑shift + class‑shift** 场景。 | 在 ImageNet 半监督、Meta‑dataset 多域 few‑shot上均刷新 SOTA。 | ImageNet、Meta‑dataset (10 个子任务)。 |

> **趋势**：从**“大量标注”**向 **“少标注＋智能伪标签”** 转变，**阈值可直接评估、噪声权重化** 等思路让半监督学习更“即插即用”。  

### 3️⃣ 实时/高效检测与跟踪（交通 & 安全）  

| 编号 | 题目 | 核心贡献 | 方法特点 | 实验/数据 |
|------|------|----------|----------|-----------|
| 2 | **Real‑Time Wrong‑Way Vehicle Detection Based on YOLO & Centroid Tracking** | 结合 **YOLO** 检测与 **Centroid tracking** 完成方向判断，适用于不同光照与天气。 | 端到端三阶段管线，部署成本低、实现简易。 | 多段道路监控视频。 |
| 3 | **Vision‑Based Robust Lane Detection and Tracking** | 引入 **CITR** 改进 Canny 边缘、两步几何验证 (AGC/LGC) 以及 **RHLP** 轨迹更新，实现 97.55% 检测率，耗时 22.33 ms/frame。 | 对低能见度、遮挡、混淆线皆有鲁棒性。 | DSDLDE、SLD 数据集（1080×1920 / 480×720）。 |
| 31 | **A Robust Pedestrian Detection Approach for Autonomous Vehicles** | 对 **YOLOv5s** 在 Caltech 行人数据集上进行专门调参并提供 **数据准备工具箱**。 | 达到 91%+ mAP，实时 70 FPS。 | Caltech Pedestrian。 |
| 29 | **RLM‑Tracking: Online Multi‑Pedestrian Tracking Supported by Relative Location Mapping** | 引入 **Relative Location Mapping** 与 **Target Region Density** 两大子模型，提高检测帧的低置信度利用率，显著提升 HOTA、DF1。 | 兼容现有 MOT 方法，无显著算力负担。 | MOT17、MOT20。 |
| 23 | **Multi‑view Gait Recognition based on Siamese Vision Transformer** | 使用 **Siamese MobileViT** 捕获局部步态特征与全局注意，加入视角关系因子。 | 在 CASIA‑B 上达到 96.4% 识别率。 | CASIA‑B 步态数据。 |
| 33 | **ADPS: Asymmetric Distillation Post‑Segmentation for Image Anomaly Detection** | 采用 **teacher‑student 异构输入**（相同图像不同扰动）进行不对称蒸馏，配合 **Weight Mask Block** 产出细致异常掩模。 | MVTec AD 上 AP 提升 9%，KolektorSDD2 上提升 20%。 | 视觉异常检测基准。 |

> **共性**：**轻量化 backbone + 任务‑专用后处理**（几何约束、相对位置映射等）是提升实时性与鲁棒性的关键。  

### 4️⃣ 视觉定位、地图构建与深度估计  

| 编号 | 题目 | 主要贡献 | 技术要点 | 基准/数据 |
|------|------|----------|----------|-----------|
| 4 | **GSV‑Cities: Toward Appropriate Supervised Visual Place Recognition** | 新建 **40 城市、14 年跨度**、高精定位的大规模 VPR 数据集；提出 **全卷积聚合层** 超越 GeM、NetVLAD、CosPlace。 | 深度度量学习 (triplet、contrastive…) 与新聚合层；在 Pittsburgh、Mapillary‑SLS、SPED、Nordland 上均刷新 SOTA。 |
| 21 | **High‑Resolution Depth Estimation for 360° Panoramas** | 把 **已有全景深度图** 作为统一目标，让每个 perspective depth map **直接配准**，省去全局对齐求解，显著加速且更精细。 | 注册‑+‑融合 pipeline，无需 Poisson blending。 | 360MonoDepth 竞争基准。 |
| 44 | **GraphCSPN: Geometry‑Aware Depth Completion via Dynamic GCNs** | 结合 **CNN** 与 **Graph Convolution**，在 3D 空间中动态更新边权，实现少步高质量稠密深度。 | 动态图 + edge‑attention；在 KITTI、NYU‑Depth‑v2 上 SOTA。 |
| 42 | **OpenEarthMap: Benchmark for Global High‑Resolution Land Cover Mapping** | 2.2 M 分割片段、5000 幅 0.25‑0.5 m 分辨率影像，覆盖 44 国 6 大洲；提供 **跨域适配** 与 **轻量 NAS** 基准。 | 8‑类语义分割；评估 unsupervised domain adaptation。 |
| 45 | **LaMAR: Benchmarking Localization and Mapping for Augmented Reality** | 通过 **激光扫描对齐** 为 AR 轨迹提供亚厘米级 GT，涵盖 **头戴、手持** 多传感器。 | 大规模、真实室外/室内 AR 场景；评估多模态 SLAM。 |
| 27 | **Estimating the coverage in 3D reconstructions of the colon** | 将 **点云分段 + 缺失面积估计** 用于结肠 3D 重建覆盖率评估，误差 3‑6%。 | 合成结肠镜数据 + CT‑ground‑truth。 |
| 20 | **Real Image Super‑Resolution using GAN through modeling of LR and HR process** | 用 **可学习的正弦非线性** 直接学习真实 LR → HR 降解分布，生成更贴近真实噪声的配对训练数据。 | 端到端 GAN，量化验证 SR 在真实降解下的优势。 |

> **共同特征**：**大规模、高质量标注** 的新数据集（GSV‑Cities、OpenEarthMap、LaMAR）推动了 **跨时空、跨传感器** 的视觉定位与深度感知。**图网络、几何约束** 成为提升稀疏‑到‑稠密深度的有效手段。  

### 5️⃣ 生成、风格化与视觉‑语言合成  

| 编号 | 题目 | 创新点 | 方法概览 | 数据/结果 |
|------|------|------|----------|-----------|
| 12 | **WebtoonMe
