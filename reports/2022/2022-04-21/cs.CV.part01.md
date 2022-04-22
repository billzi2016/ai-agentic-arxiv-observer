# 2022-04-21 · cs.CV · Part 1/1

> 论文数：57 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑04‑21 cs.CV 研究动态报告  

## Ⅰ 热点概览  

| 方向 | 关键趋势 | 代表性技术关键词 |
|------|----------|-------------------|
| 多模态视觉‑语言 & 跨模态检索 | 医疗、遥感、RGB‑D 等场景的 **文本/图像/深度** 融合日趋成熟；对 **局部对齐**、**全局‑局部双向信息** 以及 **自监督对比学习** 的需求凸显。 | 对比学习、跨模态对齐、全局‑局部动态融合、Mask‑Contrastive、文本语义建模 |
| 3D 感知与几何建模 | 从 **单视图 3D 形状重建**、**LiDAR 语义分割**、**6 DoF 位姿** 到 **骨骼‑形体推断**，模型正向从 “图像 → 结构” 迁移；同时 **实时性**、**跨视角鲁棒** 成为评价重点。 | Graph Convolution, Transformer‑Guided CNN, 点‑网格融合、可微 RANSAC、可微渲染 |
| 自监督 / 对比学习的全线渗透 | 对比学习被用于 **医学 V‑L、行人 Re‑ID、遥感检索、视频插值、测试时适配** 等；**层次化/多层次对比**、**伪标签**、**噪声抑制** 技术不断升级。 | MoCo、SimMC、AdaContrast、PreTraM、Fast AdvProp |
| 轻量化、可变位宽 & 高效训练 | 通过 **Fast AdvProp、Arbitrary Bit‑width Network (ABN)、Fast‑AdvProp、Fast‑training + 移除冗余** 等手段，显著压缩算力或加速训练而不牺牲精度。 | 动态量化、层级‑位宽选择、Markov Decision Process、蒸馏 |
| 医学影像与生物语义 | **医学文本‑图像对齐、皮肤分割、乳腺癌 OOD 泛化、医学自监督** 等方向出现 **专用语言模型** 与 **多任务学习**。 | Radiology NLI、Domain‑Invariant GCN、DiRA |
| 公平性、偏差 & 可解释性 | 对 **肤色/种族偏差、BMI 预测偏差**、**神经元覆盖率测试**、**感知可视化** 进行系统评估与改进。 | NDI‑WSOD、负对比学习、Perception Visualization |
| 数据集与基准建设 | 大规模 **面部、遥感、视频、手持肖像、骨骼‑外形** 数据集发布，使得 **大模型训练** 与 **跨域评测** 更加可靠。 | WebFace260M、RSITMD、SVSR‑Set、SmartPortraits、OSSO 数据集、AI City Challenge 2022 |
| 视频/图像增强与超分辨 | **低光增强、非均匀模糊 SR、Stereo‑Video SR、视频插值、视频分解** 等任务在 **自校准、光流、时空自注意** 等新模块驱动下取得突破。 | SCI、Trans‑SVSR、Fast AdvProp、Working‑Memory Video Decomposition、Fast‑AdvProp |

---

## Ⅱ 主题详解与代表论文  

### 1️⃣ 多模态视觉‑语言 & 跨模态检索  

| 论文 | 核心贡献 |
|------|-----------|
| **[1] Making the Most of Text Semantics to Improve Biomedical Vision‑Language Processing** | 构建专属 **Radiology 语言模型**（改进词表＋语义/话语预训练目标），并将其嵌入 **对比学习** 框架；在新发布的 **局部对齐短语标注** 数据集上实现分割/检索多项 SOTA。 |
| **[6] Weakly Aligned Feature Fusion for Multimodal Object Detection** | 提出 **AR‑CNN**：区域特征对齐模块 + RoI jitter + 特征重加权，有效缓解 **位置偏移**（彩色/热/深度）对检测的负面影响；同时发布 **KAIST‑Paired** 多模态标注。 |
| **[8] Remote Sensing Cross‑Modal Text‑Image Retrieval Based on Global and Local Information (GaLR)** | 设计 **MIDF**（多层信息动态融合）与 **DREA**（去噪图卷 + 增强邻接矩阵）融合全局/局部特征；辅以 **多变量重排序 (MR)**，显著提升 RSCTIR 性能。 |
| **[10] Exploring a Fine‑Grained Multiscale Method for Cross‑Modal Remote Sensing Image Retrieval** | 引入 **AMFMN**：多尺度视觉自注意 + 动态三元组损失；并提供 **RSITMD** 细粒度 RS 文本‑图像匹配数据集。 |
| **[12] Physics vs. Learned Priors: Rethinking Camera and Algorithm Design for Task‑Specific Imaging** | 综述物理‑驱动与数据‑驱动相机/算法协同设计趋势，强调 **端到端任务‑导向相机** 的潜在方向。 |
| **[22] Self‑paced Multi‑grained Cross‑modal Interaction Modeling for Referring Expression Comprehension** | 使用 **Transformer‑based 多粒度跨模态注意** 与 **自适应难度学习**，提升语言‑视觉定位的细粒度推理能力。 |
| **[24] Transformer‑Guided Convolutional Neural Network for Cross‑View Geolocalization** | 将 **轻量化 Transformer** 用作 **空间感知重要性生成器**，对 CNN 特征进行全局‑局部融合，实现 94%+ CVUSA 顶‑1 准确率，且参数/速度均优于基准。 |
| **[28] Understanding the Domain Gap in LiDAR Object Detection Networks** | 通过高/低分辨率 LiDAR 数据对齐，明确 **推理域 gap** 与 **训练域 gap** 两种不同表现，为后续 **域自适应** 提供实验依据。 |
| **[30] A New Dataset and Transformer for Stereoscopic Video Super‑Resolution** | 发布 **SVSR‑Set**（71 段 HD 立体视频）并提出 **Trans‑SVSR**：时空卷积自注意 + 光流前馈 + 视差注意（PAM），在立体视频 SR 任务上取得 SOTA。 |
| **[38] Toward Fast, Flexible, and Robust Low‑Light Image Enhancement** | 提出 **Self‑Calibrated Illumination (SCI)** 框架，单块推理即可实现多级光照校准，兼容多种后处理任务（低光人脸检测、夜间分割）。 |
| **[39] A case for using rotation invariant features in state of the art feature matchers** | 用 **Steerable CNN** 替代 LoFTR 主干，实现 **旋转不变**，并保持原有光照/视角匹配性能。 |
| **[40] WebFace260M: A Benchmark for Million‑Scale Deep Face Recognition** | 构建 **260 M（4 M 身份）** 未标注/清洗数据集 **WebFace42M**，并提供 **FRUITS** 时间受限评估协议，显著缩小学术‑工业数据差距，推动大规模人脸识别。 |
| **[41] A Multi‑Person Video Dataset Annotation Method of Spatio‑Temporally Actions** | 提供 **自动化工具链**（ffmpeg → YOLOv5 → DeepSort → 标注），降低生成 **AVA‑style** 多人动作数据集的门槛。 |
| **[42] SmartPortraits: Depth Powered Handheld Smartphone Dataset** | 采集 **1000 条手持手机 + Azure Kinect 深度** 视频，配套 **IMU、对齐标注**，为 **移动端姿态、重建、视图合成** 提供基准。 |
| **[44] HEATGait: Hop‑Extracted Adjacency Technique in Graph Convolution based Gait Recognition** | 在图卷积 **ResGCN** 中加入 **跳数抽取**（Hop‑extraction）以均衡长短程关节关系，提升 CASIA‑B 步态识别 SOTA。 |
| **[45] An Examination of Bias of Facial Analysis based BMI Prediction Models** | 评估 **BMI 预测模型** 在种族/性别上的偏差，发现 **黑人男性误差最低、白人女性最高**，提醒行业关注公平性。 |
| **[46] Share With Thy Neighbors: Single‑View Reconstruction by Cross‑Instance Consistency** | 利用 **跨实例一致性**（progressive conditioning + neighbor reconstruction）实现 **无标注单视图 3D 重建**（UNICORN），在 ShapeNet、Pascal3D+ 等数据上取得新纪录。 |
| **[48] Feature anomaly detection system (FADS) for intelligent manufacturing** | 通过 **预训练 CNN 的卷积激活分布** 建模正常特征，检测异常时直接比较统计偏差，显著提升 Additive Manufacturing 参数变化检测。 |
| **[49] SelfD: Self‑Learning Large‑Scale Driving Policies From the Web** | 使用 **网络视频 + 半监督自训练** 生成 **BEV 规划**，在 nuScenes、Argoverse、Waymo、CARLA 四大基准上提升 24% 以上。 |
| **[50] Future Object Detection with Spatiotemporal Transformers** | 将 **DETR** 扩展为 **时空 Transformer** 并加入 **ego‑motion 编码**，实现对未来帧目标的直接预测，10 ms‑100 ms 预测误差接近 oracle。 |
| **[51] Interactive Segmentation and Visualization for Tiny Objects in Multi‑megapixel Images** | 开发 **网页‑式交互工具**，结合 **HDR 可视化 + 轻量分割模型**，专门用于天文 **Cosmic Ray** 检测，亦可迁移至医学/遥感等细粒度任务。 |
| **[52] Contrastive Test‑Time Adaptation** | 引入 **AdaContrast**：对比学习 + 在线软投票伪标签，能在不访问源数据的情况下实现高效 **测试时适配**，在主要域适配基准上刷新 SOTA。 |
| **[53] The 6th AI City Challenge** | 2022 年 AI City Challenge 包含 **MTMC 车辆追踪、语言检索、驾驶行为分类、零售结账** 四大赛道，展示了 **智能交通** 与 **零售 AI** 的最新应用。 |
| **[54] Monocular Depth Estimation Using Cues Inspired by Biological Vision Systems** | 将 **语义、实例分割 + 物体尺寸先验 + 语言关系嵌入** 注入深度网络，提升 NYUD2 深度预测精度，展示 **生物学启发的显式 cue 融合** 方向。 |
| **[55] PreTraM: Self‑Supervised Pre‑training via Connecting Trajectory and Map** | 对 **轨迹‑HD‑map** 进行 **跨模态对比学习**，提升 AgentFormer、Trajectron++ 在 nuScenes 上的 FDE‑10 约 6%；证明 **地图作为大规模自监督信号** 的有效性。 |
| **[56] DiRA: Discriminative, Restorative, and Adversarial Learning for Self‑supervised Medical Image Analysis** | 首次在医学自监督中统一 **判别、恢复、对抗** 三大学习目标；在跨器官、跨模态任务上均超越 ImageNet‑预训练模型，支持 **小样本标注** 场景。 |
| **[57] Enhancing Core Image Classification Using Generative Adversarial Networks (GANs)** | 将 **Faster‑RCNN / Mask‑RCNN** 用于钻芯检测与孔洞分割，随后用 **GAN+CRA** 完成孔洞填补，最后用纹理分类模型完成 **石油钻芯** 的自动化识别。 |

> **小结**：跨模态融合仍是 2022 年视觉核心之一，**文本语义、局部对齐、跨视角的全局‑局部交互** 成为提升检索/检测质量的关键手段；同时 **自监督对比学习** 被普遍用于 **跨域适配、低标注训练、实时推理**，形成全线技术生态。

---

### 2️⃣ 3D 感知、几何建模与实时部署  

| 论文 | 任务 | 关键技术 |
|------|------|-----------|
| **[2] SimMC: Simple Masked Contrastive Learning of Skeleton Representations for Unsupervised Person Re‑Identification** | 无监督 **骨架 Re‑ID** | **MPC**（掩码原型对比）+ **MIC**（掩码序列内对比），无需标签即可学习判别骨架特征。 |
| **[9] Pixel2Mesh++: 3D Mesh Generation and Refinement from Multi‑View Images** | 多视图 **Mesh 细化** | Graph Convolution + **多视图特征统计** 引导顶点位移；对 **初始网格/相机误差** 有强鲁棒性。 |
| **[17] CPGNet: Cascade Point‑Grid Fusion Network for Real‑Time LiDAR Semantic Segmentation** | **LiDAR 语义分割** 实时化 | **Point‑Grid 融合块** 结合 2D 投影与 3D 点特征；**Transformation Consistency Loss** 消除 TTA 与单次推理差距。 |
| **[25] DGECN: A Depth‑Guided Edge Convolutional Network for End‑to‑End 6D Pose Estimation** | **单目 6DoF 位姿** | **深度‑引导对应提取** + **不确定性加权** + **可微 PnP（边卷）**，实现端到端、拓扑感知的高效位姿估计。 |
| **[27] Learning to Purification for Unsupervised Person Re‑identification** | **无监督 Re‑ID**（特征+标签噪声净化） | 多视角特征融合 → **Cluster Contrast**；教师‑学生 **噪声标签蒸馏**，在 Market‑1501 达到 94.5% Rank‑1。 |
| **[31] Implicit Shape Completion via Adversarial Shape Priors** | 点云 **形状补全** | **Conditional Deep‑SDF** + **PointNet++ 判别器**（对抗先验），实现高保真、姿态不变的完整重建。 |
| **[33] R2‑Trans: Fine‑Grained Visual Categorization with Redundancy Reduction** | **细粒度分类** | **掩码阈值
